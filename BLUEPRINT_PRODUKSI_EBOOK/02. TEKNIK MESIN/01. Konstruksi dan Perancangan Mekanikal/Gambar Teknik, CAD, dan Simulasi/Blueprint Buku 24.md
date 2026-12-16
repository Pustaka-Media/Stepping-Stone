<h1>Dokumentasi dan Manajemen Data Teknik: Format Pertukaran, Revisi, dan PDM</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Format pertukaran data (STEP, IGES, DXF, STL, PDF/3D PDF) dan interoperabilitasnya; format dan administrasi perubahan (ECR/ECN, versioning, arsip, dan rilis dokumen), sedangkan gerbang keputusan dan persetujuan bisnis perubahan produk dibahas di Buku 69 (Konstruksi dan Perancangan Mekanikal); manajemen data produk (PDM) tingkat pengantar (vault, check-in/check-out, pengendalian akses, dan ketertelusuran gambar). TIDAK membahas keputusan bisnis perubahan produk (Buku 69), migrasi PDM/PLM tingkat enterprise, keamanan siber tingkat lanjut, maupun migrasi sistem warisan.</p>

<details>
<summary>Ringkasan Daftar Bab (Bab 1 sampai Bab 21)</summary>
<ul>
<li>Bab 1: Format Pertukaran Data STEP, IGES, DXF, dan STL serta Interoperabilitasnya</li>
<li>Bab 2: PDF dan 3D PDF sebagai Media Rilis Gambar yang Tidak Dapat Diedit</li>
<li>Bab 3: Engineering Change Request (ECR) dan Engineering Change Notice (ECN) Tingkat Administrasi</li>
<li>Bab 4: Penomoran Versi dan Revisi Dokumen Gambar serta Model Digital</li>
<li>Bab 5: Status Rilis Dokumen: Draf, Ditinjau, Dirilis, dan Usang</li>
<li>Bab 6: Manajemen Data Produk (PDM) Tingkat Pengantar: Vault dan Check-In Check-Out</li>
<li>Bab 7: Pengendalian Akses Berkas Teknik menurut Peran Pengguna</li>
<li>Bab 8: Arsip dan Ketertelusuran Gambar dari Revisi Pertama sampai Terakhir</li>
<li>Bab 9: Register Revisi dan Riwayat Perubahan pada Kop Gambar Digital</li>
<li>Bab 10: Penamaan Berkas Teknik yang Konsisten dalam Satu Organisasi Kecil</li>
<li>Bab 11: Cadangan Berkas dan Bencana Kehilangan Data Gambar Tingkat Pengantar</li>
<li>Bab 12: Kesalahan Mengirim Revisi Lama ke Bengkel dan Pencegahannya</li>
<li>Bab 13: Paket Rilis Produksi: Isi, Daftar Periksa, dan Tanda Tangan Persetujuan Administrasi</li>
<li>Bab 14: Hubungan Administrasi Perubahan dengan Gerbang Keputusan Buku 69</li>
<li>Bab 15: Studi Penutup: Alur Satu Perubahan Ukuran Flensa dari ECR sampai Rilis Ulang</li>
<li>Bab 16: Format Netral untuk Pemasok Luar dan Pemeriksaan Hasil Konversinya</li>
<li>Bab 17: Masa Simpan Arsip Gambar Produk yang Sudah Tidak Diproduksi</li>
<li>Bab 18: Jejak Audit Digital dan Persetujuan Elektronik Dokumen Teknik Sekilas</li>
<li>Bab 19: Penyerahan Paket Data Teknik ke Pemasok Beserta Daftar Berkasnya</li>
<li>Bab 20: Pengarsipan Model Netral bersama Gambar PDF sebagai Pasangan Rilis Abadi</li>
<li>Bab 21: Latihan Menyusun Register Revisi untuk Paket Gambar Pompa Kecil</li>
</ul>
</details>

<details>
<summary><h2>Bab 1: Format Pertukaran Data STEP, IGES, DXF, dan STL serta Interoperabilitasnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan format, pemeriksaan berkas, dan pencatatan pertukaran data teknik.</p>
<details><summary><h3>A. STEP AP242 dan Identitas Berkas Model</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pertukaran model 3D dan metadata yang dapat dikelola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan dasar berkas STEP sebelum diserahkan.</p>
<h4>Poin bahasan</h4><p>AP242; geometri dan PMI; satuan; identitas model</p>
<h4>Definisi &amp; notasi</h4><p>STEP ialah format pertukaran data produk; AP242 mendukung representasi teknik 3D terkelola. Identitas dicatat sebagai nomor dokumen dan revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nomor-revisi; ekspor AP242; buka ulang pada aplikasi penerima; verifikasi satuan, geometri, dan PMI terhadap sumber.</p>
<h4>Contoh &amp; latihan</h4><p>Model BRK-410, revisi C, diekspor dalam mm; latihan: cocokkan jumlah komponen dan anotasi PMI pada berkas hasil.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas pemodelan CAD rinci dalam Buku 22/23 atau keputusan bisnis dan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil ekspor menjadi masukan untuk kendali revisi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap berkas berhasil dibuat berarti seluruh atribut dan PMI ikut terbawa.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022).</p>
</details>
<details><summary><h3>B. IGES untuk Kurva dan Permukaan dalam Arsip Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencatatan risiko kehilangan struktur saat memakai IGES.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan pemeriksaan minimum untuk berkas IGES yang diterima.</p>
<h4>Poin bahasan</h4><p>kurva dan permukaan; entitas geometri; satuan; hubungan ke dokumen sumber</p>
<h4>Definisi &amp; notasi</h4><p>IGES ialah format pertukaran data grafis teknik yang dapat membawa entitas geometri. Berkas sumber harus ditautkan ke nomor dokumen dan revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ekstensi dan ukuran berkas; impor ke aplikasi penerima; bandingkan profil dan dimensi kunci; catat selisih terhadap toleransi gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Profil pelat P-208, revisi B, memiliki lebar nominal 36 mm; latihan: impor berkas dan laporkan deviasi lebar maksimum terhadap gambar.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menguraikan desain CAD Buku 22/23 maupun kebijakan bisnis dan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Catatan hasil impor melengkapi rekaman penerimaan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap permukaan yang tampak utuh pasti memiliki topologi dan atribut sesuai sumber.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); Stark (2020).</p>
</details>
<details><summary><h3>C. DXF untuk Geometri Gambar dan Lapisan Terkendali</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pertukaran gambar 2D dan konsistensi lapisan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga keterlacakan DXF terhadap gambar teknik yang disetujui.</p>
<h4>Poin bahasan</h4><p>geometri 2D; nama lapisan; skala; satuan dan versi berkas</p>
<h4>Definisi &amp; notasi</h4><p>DXF ialah format pertukaran gambar CAD. Lapisan adalah pengelompokan entitas; nama dan tujuan lapisan dicatat dalam aturan pertukaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan unit dan skala; ekspor geometri yang disepakati; buka pada aplikasi penerima; ukur dimensi acuan dan cocokkan lapisan dengan daftar kendali.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat dudukan DWG-731, revisi 04, memiliki jarak lubang 82 mm; latihan: periksa jarak pada DXF dan pastikan lapisan DIM tidak hilang.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas kaidah penyusunan gambar Buku 22/23 atau pengambilan keputusan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Nama dokumen, status, dan revisi hasil pemeriksaan dicatat mengikuti subbab E.</p>
<h4>Kesalahan umum</h4><p>Melupakan unit saat ekspor sehingga ukuran hasil impor berubah.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 11442 (2006).</p>
</details>
<details><summary><h3>D. STL untuk Prototipe dan Verifikasi Mesh</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeriksaan mesh STL sebelum pembuatan prototipe.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan mesh sesuai kebutuhan proses dan model acuan.</p>
<h4>Poin bahasan</h4><p>faset segitiga; skala; normal permukaan; toleransi kordal</p>
<h4>Definisi &amp; notasi</h4><p>STL merepresentasikan permukaan sebagai faset segitiga dan tidak menjadi pengganti model parametrik. Toleransi kordal ialah jarak maksimum mesh terhadap permukaan acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan satuan dan toleransi kordal; ekspor mesh; periksa lubang, orientasi normal, dan skala; bandingkan ukuran utama dengan model acuan.</p>
<h4>Contoh &amp; latihan</h4><p>Rumah sensor HS-56 diekspor dengan toleransi kordal 0,08 mm; latihan: ukur panjang hasil impor dan catat selisihnya dari nominal 124 mm.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas perancangan produk Buku 22/23 atau keputusan bisnis dan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Rekaman hasil verifikasi mesh mengikuti aturan serah-terima pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengira mesh STL menyimpan fitur parametrik dan riwayat desain.</p>
<p><strong>Sumber:</strong> Stark (2020); ISO 11442 (2006).</p>
</details>
<details><summary><h3>E. Paket Pertukaran, Validasi, dan Riwayat Revisi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada prosedur serah-terima lintas format yang dapat diaudit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat paket pertukaran yang jelas sumber, status, dan hasil validasinya.</p>
<h4>Poin bahasan</h4><p>manifest berkas; revisi; pemeriksaan penerima; arsip keluaran</p>
<h4>Definisi &amp; notasi</h4><p>Paket pertukaran terdiri atas berkas netral, manifest, dan bukti pemeriksaan. Revisi menunjukkan status dokumen menurut aturan pengendalian yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan nomor-revisi-format; hitung berkas dan cocokkan manifest; validasi ukuran atau atribut kunci; simpan hasil, tanggal, dan pihak pemeriksa.</p>
<h4>Contoh &amp; latihan</h4><p>Paket VAL-900 revisi F berisi 2 STEP, 1 DXF, dan 1 PDF; latihan: cocokkan daftar isi dengan manifest dan tandai berkas yang tidak tercatat.</p>
<h4>Batas Cakupan</h4><p>Bab ini membatasi diri pada dokumentasi pertukaran, bukan keputusan bisnis Buku 69 atau konfigurasi PDM enterprise.</p>
<h4>Keterkaitan</h4><p>Prosedur ini menyatukan pemeriksaan STEP, IGES, DXF, dan STL pada subbab A sampai D.</p>
<h4>Kesalahan umum</h4><p>Mengirim berkas tanpa revisi, satuan, atau bukti validasi yang dapat ditelusuri.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ASME Y14.35 (2014).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: PDF dan 3D PDF sebagai Media Rilis Gambar yang Tidak Dapat Diedit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyiapan, pemeriksaan, dan pengendalian PDF serta 3D PDF sebagai salinan rilis yang menjaga konsistensi dokumentasi teknik.</p>

<details><summary><h3>A. Penetapan PDF sebagai Salinan Rilis Terkendali</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan salinan rilis dari berkas kerja yang dapat diedit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan PDF sebagai representasi rilis yang tertelusur, bukan pengganti berkas sumber.</p>
<h4>Poin bahasan</h4><p>hubungan PDF dengan CAD sumber; identitas dokumen; status rilis; akses salinan terkendali</p>
<h4>Definisi &amp; notasi</h4><p>Salinan rilis ialah representasi untuk distribusi, sedangkan berkas sumber tetap menjadi dasar perubahan. Status R berarti dirilis.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kode dokumen, revisi, status, dan sumber; ekspor PDF; cocokkan isi dengan sumber; setujui dan arsipkan hanya setelah pemeriksaan lulus.</p>
<h4>Contoh &amp; latihan</h4><p>Dokumen BRK-041, revisi C, status R, diterbitkan sebagai PDF dari CAD; latihan: telusuri PDF ke berkas sumber dan catat hasil pemeriksaan.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas pemodelan CAD dalam Buku 22 atau kebijakan pengelolaan perusahaan dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Subbab D membahas hubungan antara revisi dan berkas rilis.</p>
<h4>Kesalahan umum</h4><p>Menganggap PDF sebagai berkas sumber yang aman dari segala bentuk penyuntingan.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ISO 7200:2004.</p>
</details>

<details><summary><h3>B. Pemeriksaan Halaman, Skala, dan Blok Judul PDF</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada pemeriksaan keterbacaan dan konsistensi identitas pada lembar gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap halaman PDF menyajikan informasi teknis dan identitas dokumen secara terbaca.</p>
<h4>Poin bahasan</h4><p>ukuran media; orientasi lembar; skala cetak; kolom blok judul</p>
<h4>Definisi &amp; notasi</h4><p>Skala 1:n menyatakan satu satuan pada gambar mewakili n satuan pada benda. Kolom blok judul mencakup identitas dokumen yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa jumlah dan urutan halaman; cocokkan ukuran lembar; ukur garis uji; bandingkan kode dan revisi dengan daftar rilis. Terima jika seluruh pemeriksaan sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Pada lembar A3 skala 1:5, garis nominal 50 mm harus tercetak 10 mm; latihan: periksa skala dan blok judul pada ekspor uji.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kaidah pembuatan gambar yang menjadi bahasan Buku 22.</p>
<h4>Keterkaitan</h4><p>Subbab A menetapkan status PDF, sedangkan subbab E membahas pemeriksaan arsip.</p>
<h4>Kesalahan umum</h4><p>Menganggap tampilan layar cukup untuk membuktikan skala cetak dan keterbacaan.</p>
<p><strong>Sumber:</strong> ISO 7200:2004; ISO 11442:2006.</p>
</details>

<details><summary><h3>C. Profil PDF/A untuk Arsip Teknik Jangka Panjang</h3></summary>
<p><strong>Catatan:</strong> Fokusnya ialah memilih profil arsip dan memverifikasi berkas PDF hasil ekspor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan PDF yang memenuhi profil arsip sesuai kebutuhan dokumentasi teknik.</p>
<h4>Poin bahasan</h4><p>PDF/A-1; PDF/A-4e; font tertanam; validasi berkas</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A ialah keluarga format PDF untuk pelestarian dokumen. PDF/A-4e mendukung kebutuhan berkas teknik, termasuk kandungan rekayasa sesuai spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan profil; ekspor dengan font dan sumber daya yang diperlukan; jalankan validator; simpan laporan validasi bersama berkas. Lulus bila profil dan berkas dinyatakan valid.</p>
<h4>Contoh &amp; latihan</h4><p>Arsip spesifikasi SP-208 memakai PDF/A-1 untuk dokumen 2D; latihan: validasi satu berkas dan catat profil serta hasil pemeriksaan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan masa retensi atau kebijakan arsip enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Subbab F menguraikan pemeriksaan tambahan untuk konten 3D.</p>
<h4>Kesalahan umum</h4><p>Menyamakan ekstensi .pdf dengan bukti bahwa berkas telah memenuhi profil PDF/A.</p>
<p><strong>Sumber:</strong> ISO 19005-1:2005; ISO 19005-4:2020.</p>
</details>

<details><summary><h3>D. Pengikatan PDF pada Revisi dan Riwayat Rilis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas keterkaitan revisi gambar, catatan perubahan, dan salinan PDF yang diterbitkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin PDF dapat ditelusuri ke revisi dan keputusan perubahan yang benar.</p>
<h4>Poin bahasan</h4><p>kode revisi; catatan perubahan; tanggal berlaku; penarikan salinan lama</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah identitas keadaan dokumen setelah perubahan terkendali. Urutan revisi mengikuti aturan organisasi, bukan asumsi pembaca.</p>
<h4>Rumus &amp; prosedur</h4><p>Ajukan perubahan; tinjau dan setujui; naikkan revisi sesuai aturan; terbitkan PDF baru; tandai salinan sebelumnya usang. Verifikasi kecocokan revisi pada daftar rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Katup K-77 berpindah dari revisi 02 ke 03 setelah perubahan diameter 18 mm menjadi 20 mm; latihan: periksa apakah catatan perubahan dan PDF sama-sama menunjukkan revisi 03.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas identifikasi revisi dokumen, bukan alur rekayasa perubahan dalam Buku 23.</p>
<h4>Keterkaitan</h4><p>Subbab A menjelaskan status salinan rilis yang diikat pada revisi.</p>
<h4>Kesalahan umum</h4><p>Menerbitkan PDF baru tanpa memperbarui revisi atau menarik salinan yang telah usang.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014; ISO 11442:2006.</p>
</details>

<details><summary><h3>E. Pemeriksaan Integritas dan Jejak Distribusi PDF</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah membuktikan kesamaan berkas dan mencatat distribusi salinan rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi perubahan berkas setelah persetujuan dan menjaga jejak distribusinya.</p>
<h4>Poin bahasan</h4><p>nilai hash; tanda tangan digital; daftar penerima; rekaman penggantian</p>
<h4>Definisi &amp; notasi</h4><p>Hash adalah nilai ringkas yang dihitung dari isi berkas untuk membandingkan integritasnya. SHA-256 merupakan salah satu algoritme hash.</p>
<h4>Rumus &amp; prosedur</h4><p>Bekukan PDF yang disetujui; hitung SHA-256; catat nilai, revisi, dan waktu; distribusikan salinan; hitung ulang saat verifikasi. Cocok bila nilai hash identik.</p>
<h4>Contoh &amp; latihan</h4><p>PDF MAN-562 revisi B memiliki hash SHA-256 yang dicatat saat rilis; latihan: bandingkan hash arsip dengan salinan penerima dan catat hasilnya.</p>
<h4>Batas Cakupan</h4><p>Pengelolaan hak akses organisasi dan pilihan bisnis PDM enterprise berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Subbab D menetapkan revisi yang harus dicatat dalam jejak distribusi.</p>
<h4>Kesalahan umum</h4><p>Menganggap hash saja membuktikan identitas penyetuju atau kewenangan penerbit.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; Stark, 2020.</p>
</details>

<details><summary><h3>F. 3D PDF Berbasis PRC untuk Rilis Model Terpilih</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penyertaan representasi 3D dalam PDF dan verifikasi kecocokannya dengan model rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendistribusikan tampilan 3D yang dapat ditinjau tanpa menggantikan data model terkendali.</p>
<h4>Poin bahasan</h4><p>format PRC; tampilan dan struktur; atribut model; keterbatasan geometri ringkas</p>
<h4>Definisi &amp; notasi</h4><p>PRC adalah format representasi produk yang dapat digunakan untuk konten 3D dalam PDF. Model tertanam tidak otomatis menjadi sumber rekayasa yang sah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih model dan revisinya; ekspor PRC ke PDF; buka pada pembaca yang mendukung 3D; periksa orientasi, komponen, dan atribut; cocokkan kode serta revisi dengan rekaman rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan R-310 revisi D diekspor dengan 46 komponen; latihan: cocokkan jumlah komponen dan orientasi tampilan terhadap rekaman model yang disetujui.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pertukaran model STEP AP242 secara rinci yang menjadi bahasan Buku 22.</p>
<h4>Keterkaitan</h4><p>Subbab C membahas profil PDF/A, sedangkan subbab E membahas integritas berkas rilis.</p>
<h4>Kesalahan umum</h4><p>Menganggap tampilan 3D PDF menjamin seluruh atribut dan ketepatan model sumber tetap terpelihara.</p>
<p><strong>Sumber:</strong> ISO 14739-1:2014; ISO 10303-242:2022.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Engineering Change Request (ECR) dan Engineering Change Notice (ECN) Tingkat Administrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencatatan, pengendalian, penerbitan, dan penelusuran ECR serta ECN dalam dokumentasi teknik dan PDM.</p>

<details><summary><h3>A. Identitas ECR dan Kelengkapan Rekaman Permintaan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada identitas unik dan kelengkapan administrasi ECR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap permintaan perubahan dapat dikenali dan ditelusuri sejak diterima.</p>
<h4>Poin bahasan</h4><p>nomor ECR unik; pemohon dan tanggal; dokumen terdampak; alasan serta bukti pendukung</p>
<h4>Definisi &amp; notasi</h4><p>ECR adalah rekaman usulan perubahan, bukan izin pelaksanaan. Format nomor dapat ditetapkan organisasi, misalnya ECR-26-0041.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat pemohon dan tanggal; tautkan nomor dokumen serta revisi; lampirkan alasan dan bukti; periksa semua bidang wajib sebelum status menjadi “terdaftar”.</p>
<h4>Contoh &amp; latihan</h4><p>ECR-26-0041 meminta koreksi catatan material pada D-440, revisi C. Latihan: periksa apakah pemohon, alasan, dan lampiran foto telah tercatat.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur rekaman administrasi, bukan metode perancangan teknis dalam Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Rekaman ini menjadi masukan penilaian dampak pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengubah ECR menjadi instruksi kerja sebelum ada persetujuan yang berwenang.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>

<details><summary><h3>B. Tautan Dampak ECR ke Dokumen dan Berkas Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Fokus pada daftar dampak dokumen yang terhubung dengan satu ECR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan dokumen dan berkas pertukaran yang perlu ditinjau sebelum keputusan perubahan.</p>
<h4>Poin bahasan</h4><p>gambar teknik; model STEP; daftar komponen; salinan PDF terkendali</p>
<h4>Definisi &amp; notasi</h4><p>Matriks dampak memetakan ECR ke objek informasi terkait. Status tinjauan dapat dicatat sebagai belum diperiksa, terdampak, atau tidak terdampak.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil daftar objek tertaut; catat revisi yang sedang berlaku; minta pemeriksaan tiap pemilik dokumen; verifikasi tidak ada objek wajib yang terlewat sebelum ECR diteruskan.</p>
<h4>Contoh &amp; latihan</h4><p>ECR-26-0058 menautkan model AP242 M-208 revisi 6 dan gambar G-208 revisi F. Latihan: tandai objek yang perlu tinjauan bila dimensi antarmuka berubah 2 mm.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur daftar dan status dokumen, bukan analisis desain dalam Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Hasil pemetaan menjadi bahan administrasi keputusan ECN pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menautkan berkas tanpa mencatat revisi atau status keberlakuannya.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022), STEP AP242 Edition 3: Managed model-based 3D engineering; ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>C. Rekaman Peninjauan dan Otorisasi Penerbitan ECN</h3></summary>
<p><strong>Catatan:</strong> Fokus pada bukti administratif bahwa perubahan telah ditinjau dan diotorisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan ECN hanya diterbitkan dengan keputusan dan otorisasi yang tercatat.</p>
<h4>Poin bahasan</h4><p>peran peninjau; hasil keputusan; tanggal persetujuan; rekaman alasan penundaan atau penolakan</p>
<h4>Definisi &amp; notasi</h4><p>ECN adalah pemberitahuan terkendali tentang perubahan yang disetujui. Kolom keputusan mencatat hasil, pihak berwenang, dan tanggalnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kelengkapan tinjauan; catat keputusan dan otoritas; tetapkan nomor ECN; verifikasi seluruh persetujuan wajib sebelum status “diterbitkan”.</p>
<h4>Contoh &amp; latihan</h4><p>ECR-26-0063 disetujui pada 14 Mei 2026 oleh dua fungsi yang diwajibkan prosedur; ECN-26-0017 diterbitkan setelah rekaman lengkap. Latihan: temukan bukti yang kurang bila tanggal persetujuan kosong.</p>
<h4>Batas Cakupan</h4><p>Bab ini menjelaskan bukti administrasi, bukan keputusan bisnis PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>ECN yang disahkan mengarahkan pencatatan revisi pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menerbitkan ECN dengan nama peninjau tetapi tanpa keputusan atau tanggal.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management (Volume 1), 4th ed., Springer.</p>
</details>

<details><summary><h3>D. Konsistensi Revisi pada ECN dan Dokumen Teknik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencatatan revisi dokumen yang diubah melalui ECN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga kesesuaian antara ECN, identitas revisi, dan dokumen yang diterbitkan.</p>
<h4>Poin bahasan</h4><p>revisi lama dan baru; catatan perubahan; tanggal berlaku; keterkaitan antarberkas</p>
<h4>Definisi &amp; notasi</h4><p>Revisi mengidentifikasi keadaan dokumen yang dikendalikan. Notasi revisi mengikuti aturan organisasi dan harus konsisten pada rekaman serta berkas terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat revisi saat ini; tetapkan revisi tujuan sesuai prosedur; perbarui catatan perubahan; cocokkan metadata dan isi sebelum pelepasan.</p>
<h4>Contoh &amp; latihan</h4><p>ECN-26-0024 mengubah gambar P-731 dari revisi 02 ke 03 dan mencatat pembaruan lubang berdiameter 8 mm. Latihan: cocokkan nomor ECN dengan blok revisi pada PDF.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur rekaman revisi, bukan penentuan teknis toleransi dalam Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Revisi yang cocok menjadi syarat pengendalian berkas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengubah berkas terbit tanpa memperbarui identitas revisi dan catatan perubahan.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents; ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>E. Paket ECN dan Pengendalian Salinan PDF Teknik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengemasan dan pemeriksaan salinan digital yang diterbitkan bersama ECN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan paket ECN memuat berkas yang benar, terbaca, dan sesuai status penerbitannya.</p>
<h4>Poin bahasan</h4><p>manifest berkas; format PDF; tautan ke sumber terkendali; pemeriksaan kelengkapan paket</p>
<h4>Definisi &amp; notasi</h4><p>Manifest adalah daftar berkas dalam paket penerbitan beserta identitas dan revisinya. PDF/A mendukung pelestarian dokumen, tetapi tidak menggantikan pengendalian revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun manifest; cocokkan nama dan revisi; periksa berkas dapat dibuka serta terbaca; verifikasi jumlah berkas aktual sama dengan jumlah pada manifest.</p>
<h4>Contoh &amp; latihan</h4><p>Paket ECN-26-0032 berisi 5 berkas, termasuk PDF/A-4e untuk gambar K-912 revisi B. Latihan: bandingkan manifest dengan 4 berkas yang diterima dan catat kekurangannya.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur paket dokumentasi, bukan kebijakan retensi enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Manifest paket mendukung distribusi terkendali pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap format arsip PDF membuktikan bahwa berkas merupakan revisi yang berlaku.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), PDF/A-4e for Engineering; ISO 19005-1 (2005), PDF/A-1.</p>
</details>

<details><summary><h3>F. Distribusi ECN dan Bukti Penerimaan Penerima</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencatatan penerima dan status distribusi ECN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan siapa menerima pemberitahuan dan berkas perubahan, serta kapan penerimaan dicatat.</p>
<h4>Poin bahasan</h4><p>daftar distribusi; kanal pengiriman; waktu pengiriman; bukti penerimaan atau kegagalan</p>
<h4>Definisi &amp; notasi</h4><p>Daftar distribusi mencatat penerima yang ditetapkan untuk suatu ECN. Status terkirim tidak dengan sendirinya berarti penerima telah mengakui penerimaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan penerima; kirim tautan atau paket terkendali; catat waktu dan status; tindak lanjuti kegagalan serta verifikasi semua penerima wajib tercatat.</p>
<h4>Contoh &amp; latihan</h4><p>ECN-26-0049 dikirim kepada 12 penerima; 11 tercatat menerima dalam 24 jam. Latihan: buat daftar tindak lanjut untuk satu penerima yang gagal menerima.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas bukti distribusi, bukan alur persetujuan bisnis PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Catatan distribusi menjadi bukti penutupan administrasi pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Mencatat pengiriman massal tanpa mengidentifikasi penerima dan status masing-masing.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management (Volume 1), 4th ed., Springer.</p>
</details>

<details><summary><h3>G. Penutupan ECR dan Jejak Audit Perubahan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penutupan rekaman dan kemudahan penelusuran riwayat perubahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup ECR setelah status dokumen, distribusi, dan bukti pendukung diperiksa.</p>
<h4>Poin bahasan</h4><p>status akhir; tautan ECR-ECN; bukti pelepasan; riwayat perubahan yang dapat ditelusuri</p>
<h4>Definisi &amp; notasi</h4><p>Jejak audit menghubungkan permintaan, keputusan, dokumen revisi, dan distribusi. Status akhir dapat berupa selesai, ditolak, atau dibatalkan sesuai prosedur.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa keputusan; cocokkan ECN dan revisi terbit; pastikan bukti distribusi tersimpan; ubah status akhir hanya jika kriteria penutupan terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>ECR-26-0086 ditutup setelah ECN-26-0051, gambar revisi H, dan bukti penerimaan 7 penerima tertaut. Latihan: identifikasi tautan yang hilang bila rekaman hanya memuat ECN.</p>
<h4>Batas Cakupan</h4><p>Bab ini mencakup jejak dokumentasi, bukan tata kelola PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Penutupan mengakhiri alur administrasi yang dimulai pada subbab A.</p>
<h4>Kesalahan umum</h4><p>Menutup ECR hanya karena ECN telah dibuat, tanpa memeriksa bukti penerbitan dan distribusi.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; ISO 14739-1 (2014), 3D use of Product Representation Compact (PRC) format (3D PDF).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penomoran Versi dan Revisi Dokumen Gambar serta Model Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas identitas, perubahan, dan pertukaran revisi gambar teknik serta model digital.</p>

<details><summary><h3>A. Skema Identitas Dokumen dan Revisi pada PDM</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemisahan nomor dokumen, revisi, dan status dalam rekaman PDM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan identitas konsisten agar berkas dan rekaman PDM merujuk objek yang sama.</p>
<h4>Poin bahasan</h4><p>Nomor dokumen unik; kode revisi; status penerbitan; metadata blok judul</p>
<h4>Definisi &amp; notasi</h4><p>Nomor dokumen mengidentifikasi objek terkendali, sedangkan revisi menandai perubahan yang disahkan. Notasi contoh: nomor DRW-4102, revisi B, status Released.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun nomor objek; tetapkan revisi awal; isi metadata wajib; periksa keunikan nomor dan kecocokan blok judul dengan rekaman PDM.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar DRW-4102 berstatus Released pada revisi B. Latihan: periksa apakah nama berkas, blok judul, dan rekaman PDM menunjukkan identitas yang sama.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas metadata dokumen, bukan keputusan bisnis atau arsitektur PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Skema ini menjadi dasar pengendalian perubahan pada subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Menganggap nomor revisi sebagai pengganti nomor dokumen menyebabkan berkas berbeda tertukar.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ISO 7200 (2004).</p>
</details>

<details><summary><h3>B. Urutan Revisi dan Penerbitan Gambar Terkendali</h3></summary>
<p><strong>Catatan:</strong> Fokus pada urutan revisi dan bukti perubahan gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga riwayat perubahan gambar dapat ditelusuri dan diverifikasi.</p>
<h4>Poin bahasan</h4><p>Revisi berurutan; uraian perubahan; persetujuan penerbitan; penarikan salinan lama</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah tingkat perubahan terkendali pada dokumen; riwayat revisi mencatat identitas, alasan, tanggal, dan otorisasi. Contoh urutan: 0, 1, 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat usulan perubahan; evaluasi dampak; setujui revisi berikutnya; terbitkan dan arsipkan salinan terdahulu. Verifikasi tanda tangan atau rekaman otorisasi dan kecocokan indeks revisi.</p>
<h4>Contoh &amp; latihan</h4><p>DRW-8820 berubah dari revisi 2 ke 3 setelah toleransi lubang diubah dari ±0,2 mm menjadi ±0,1 mm. Latihan: susun entri riwayat dan daftar pihak yang perlu diberi tahu.</p>
<h4>Batas Cakupan</h4><p>Uraian ini mengatur revisi dokumen, bukan analisis desain lintas-disiplin Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Prosedur ini memakai identitas pada subbab A dan mendukung pengemasan berkas pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menerbitkan revisi tanpa memperbarui uraian perubahan melemahkan keterlacakan.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014); ISO 11442 (2006).</p>
</details>

<details><summary><h3>C. Versi Model 3D dan Kesetaraan Data STEP AP242</h3></summary>
<p><strong>Catatan:</strong> Fokus pada versi model asli dan pertukaran geometri serta informasi produk melalui STEP AP242.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan versi model yang diterima sesuai dengan data yang disetujui untuk pertukaran.</p>
<h4>Poin bahasan</h4><p>Identitas model; ekspor AP242; atribut produk; pemeriksaan hasil impor</p>
<h4>Definisi &amp; notasi</h4><p>Versi model mencatat keadaan berkas kerja, sedangkan revisi menunjukkan perubahan formal yang disahkan. Paket pertukaran dapat memuat model 3D dan atribut terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci model sumber; ekspor AP242; impor pada sistem tujuan; bandingkan jumlah komponen, satuan, dan atribut wajib. Terima bila pemeriksaan geometri dan metadata memenuhi kriteria proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Model ASM-730 versi 12 diekspor dalam milimeter; pemeriksaan penerima menemukan 46 komponen, sama dengan sumber. Latihan: catat hasil pemeriksaan satuan dan atribut nomor bagian.</p>
<h4>Batas Cakupan</h4><p>Bab ini membatasi diri pada kendali pertukaran, bukan pemodelan atau perhitungan rekayasa Buku 22 dan Buku 23.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan menjadi masukan penetapan status penerbitan di subbab B.</p>
<h4>Kesalahan umum</h4><p>Menyamakan nomor versi berkas dengan revisi formal dapat membuat model kerja dianggap telah disahkan.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022).</p>
</details>

<details><summary><h3>D. Paket PDF Teknik dan Pengendalian Berkas Turunan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penerbitan PDF teknik dan hubungannya dengan dokumen sumber.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga PDF terbitan tetap dapat dibaca dan tertaut ke revisi sumber yang benar.</p>
<h4>Poin bahasan</h4><p>PDF/A-4e; representasi 3D; metadata berkas; pemeriksaan berkas turunan</p>
<h4>Definisi &amp; notasi</h4><p>Berkas turunan adalah keluaran yang dibuat dari dokumen sumber, bukan rekaman revisi pengganti. PDF/A-4e mendukung dokumen teknik yang memuat konten rekayasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor dari sumber terkendali; tetapkan nama dan revisi; validasi profil dan tampilan; cocokkan metadata serta halaman dengan sumber. Simpan hasil validasi bersama paket terbitan.</p>
<h4>Contoh &amp; latihan</h4><p>PDF-A-219 revisi C berukuran 18 MB memuat gambar dan tampilan model; validasi memastikan 7 halaman dan nomor revisi C. Latihan: cocokkan halaman pertama dengan rekaman sumber.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur berkas terbitan, bukan keputusan bisnis Buku 69 tentang platform enterprise.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan identitas subbab A pada salinan yang dibagikan kepada penerima.</p>
<h4>Kesalahan umum</h4><p>Mengganti PDF tanpa memeriksa revisi sumber dapat menyebarkan salinan yang kedaluwarsa.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020); ISO 14739-1 (2014).</p>
</details>

<details><summary><h3>E. Rekonsiliasi Revisi dan Serah Terima Paket Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencocokan manifest, berkas, dan status sebelum paket diserahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi risiko paket pertukaran tidak lengkap atau memuat revisi yang tidak seragam.</p>
<h4>Poin bahasan</h4><p>Manifest paket; pasangan gambar-model; nilai hash; bukti penerimaan</p>
<h4>Definisi &amp; notasi</h4><p>Manifest mencatat berkas, revisi, format, dan status yang diserahkan. Nilai hash SHA-256 membantu mendeteksi perubahan isi berkas setelah paket dibuat.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor daftar berkas; bandingkan revisi dengan rekaman PDM; hitung dan catat hash; serahkan paket dan minta konfirmasi penerima. Verifikasi bahwa berkas wajib lengkap dan hash cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Paket P-056 memuat 3 berkas: DRW-56 revisi D, model STEP revisi D, dan PDF revisi D; hash PDF cocok pada kedua pihak. Latihan: buat manifest dan tandai satu berkas yang revisinya tidak sesuai.</p>
<h4>Batas Cakupan</h4><p>Rekonsiliasi ini mencakup serah terima teknis, bukan tata kelola keputusan bisnis atau PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggabungkan rekaman revisi B, pemeriksaan model C, dan berkas turunan D.</p>
<h4>Kesalahan umum</h4><p>Memeriksa nama berkas saja tanpa membandingkan revisi dan isi tidak cukup untuk membuktikan kesesuaian.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Status Rilis Dokumen: Draf, Ditinjau, Dirilis, dan Usang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan status, alur persetujuan, dan kendali pertukaran dokumen teknik sepanjang siklus revisi.</p>
<details><summary><h3>A. Status Draf pada Berkas CAD dan Paket Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penandaan draf agar tidak disalahartikan sebagai dokumen resmi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah penggunaan berkas yang belum disetujui untuk fabrikasi atau instalasi.</p>
<h4>Poin bahasan</h4><p>Penanda status pada metadata; ruang kerja penulis; paket CAD dan PDF; larangan distribusi produksi</p>
<h4>Definisi &amp; notasi</h4><p>Draf adalah status sebelum pemeriksaan formal. Notasi status: DRF; revisi awal dapat ditulis P01.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan: buat berkas di ruang kerja; isi ID dan revisi; tandai setiap lembar “DRAF”; validasi bahwa status belum dirilis sebelum ekspor paket.</p>
<h4>Contoh &amp; latihan</h4><p>Model KX-410, revisi P01, diekspor ke PDF dengan tanda DRAF. Latihan: periksa metadata model dan PDF, lalu catat dua lokasi penanda status.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas pembuatan geometri sebagaimana Buku 22 atau keputusan bisnis dan arsitektur PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Subbab ini menjadi masukan bagi pemeriksaan formal pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengirim PDF draf tanpa penanda yang terlihat membuat penerima berisiko menggunakannya sebagai instruksi kerja.</p>
<p><strong>Sumber:</strong> ISO 11442:2006, Technical product documentation - Document management; ISO 7200:2004, Data fields in title blocks and document headers.</p>
</details>
<details><summary><h3>B. Pemeriksaan Teknis dan Status Ditinjau</h3></summary>
<p><strong>Catatan:</strong> Fokus pada bukti pemeriksaan sebelum dokumen berpindah ke tahap persetujuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan isi, keterkaitan berkas, dan kelengkapan metadata telah diperiksa.</p>
<h4>Poin bahasan</h4><p>Daftar periksa; pemeriksa independen; catatan temuan; status tinjauan</p>
<h4>Definisi &amp; notasi</h4><p>Ditinjau berarti pemeriksaan tercatat, bukan izin penggunaan. Notasi: REVW, dengan hasil lulus atau perlu perbaikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ID, revisi, satuan, dan referensi; cocokkan lembar dengan model; catat temuan dan penanggung jawab; verifikasi penutupan seluruh temuan kritis sebelum meneruskan.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar PL-208, skala 1:5, memiliki satu temuan toleransi 0,2 mm yang belum ditutup. Latihan: tandai paket tetap REVW dan tulis bukti yang diperlukan untuk menutup temuan.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur dokumentasi teknis, bukan metode analisis desain Buku 22 atau tata kelola PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan menjadi prasyarat persetujuan rilis pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Status ditinjau kerap dianggap sebagai persetujuan rilis meskipun temuan belum ditutup.</p>
<p><strong>Sumber:</strong> ISO 11442:2006, Technical product documentation - Document management; ASME Y14.35:2014, Revision of Engineering Drawings and Associated Documents.</p>
</details>
<details><summary><h3>C. Persetujuan dan Rilis Dokumen Terkendali</h3></summary>
<p><strong>Catatan:</strong> Fokus pada otorisasi rilis dan identifikasi salinan yang berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan bukti persetujuan dan versi dokumen yang boleh digunakan.</p>
<h4>Poin bahasan</h4><p>Otorisasi; tanggal berlaku; tanda tangan; distribusi salinan terkendali</p>
<h4>Definisi &amp; notasi</h4><p>Dirilis adalah status yang memberi izin penggunaan sesuai tujuan yang ditetapkan. Notasi: REL; catat revisi dan tanggal berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan pemeriksaan selesai; otorisasi oleh peran berwenang; tetapkan revisi dan tanggal; terbitkan paket terkunci serta rekam penerima. Verifikasi bahwa ID, revisi, dan isi paket cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Spesifikasi VN-77 revisi 03 dirilis 12-06-2024 untuk pengadaan, bukan produksi. Latihan: susun tiga metadata wajib pada notifikasi rilis.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas kendali dokumen, bukan keputusan pengadaan dalam Buku 69 atau pemodelan produk Buku 22.</p>
<h4>Keterkaitan</h4><p>Aturan revisi pada subbab D menjaga konsistensi rilis berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menetapkan tanggal rilis tanpa membatasi tujuan penggunaan dapat memicu pemakaian di luar otorisasi.</p>
<p><strong>Sumber:</strong> ISO 11442:2006, Technical product documentation - Document management; ISO 7200:2004, Data fields in title blocks and document headers.</p>
</details>
<details><summary><h3>D. Revisi, Penggantian, dan Jejak Perubahan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada identitas revisi dan keterlacakan perubahan antar-rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan pengguna dapat membedakan revisi baru dari revisi yang telah digantikan.</p>
<h4>Poin bahasan</h4><p>Skema revisi; ringkasan perubahan; hubungan pengganti; riwayat persetujuan</p>
<h4>Definisi &amp; notasi</h4><p>Revisi mengidentifikasi keadaan dokumen yang terkendali. Gunakan nomor berurutan, misalnya 01, 02, 03, tanpa menimpa rekaman lama.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat revisi baru; jelaskan perubahan dan alasannya; periksa dampak pada dokumen terkait; setujui dan tautkan revisi pengganti. Verifikasi urutan revisi tanpa duplikasi ID.</p>
<h4>Contoh &amp; latihan</h4><p>DW-552 berubah dari 02 ke 03 karena diameter lubang naik dari 8 mm menjadi 10 mm. Latihan: tulis ringkasan perubahan dan dokumen terkait yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur riwayat dokumen, bukan keputusan desain Buku 22 maupun konfigurasi PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Riwayat revisi menjadi dasar penandaan usang dalam subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas tanpa menaikkan revisi memutus hubungan antara perubahan dan bukti persetujuannya.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014, Revision of Engineering Drawings and Associated Documents; ISO 11442:2006, Technical product documentation - Document management.</p>
</details>
<details><summary><h3>E. Penarikan Status dan Penandaan Dokumen Usang</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencegahan pemakaian dokumen yang sudah tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi dokumen yang ditarik, digantikan, atau tidak lagi berlaku.</p>
<h4>Poin bahasan</h4><p>Status usang; tautan ke pengganti; pembatasan akses; retensi rekaman</p>
<h4>Definisi &amp; notasi</h4><p>Usang berarti tidak boleh dipakai untuk pekerjaan baru, tetapi rekamannya dapat dipertahankan. Notasi: OBS; cantumkan tanggal dan alasan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan alasan penarikan; tandai rekaman OBS; tautkan revisi pengganti bila ada; tarik salinan aktif dari titik distribusi. Verifikasi pencarian ID hanya menampilkan status dan pengganti yang benar.</p>
<h4>Contoh &amp; latihan</h4><p>Instruksi MT-19 revisi 4 ditarik setelah revisi 5 berlaku pada 01-09-2023. Latihan: buat pemberitahuan penarikan dengan ID, revisi, alasan, dan pengganti.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kebijakan retensi korporat Buku 69 atau membahas isi teknis produk Buku 22.</p>
<h4>Keterkaitan</h4><p>Penandaan usang diterapkan pula pada paket pertukaran dalam subbab F.</p>
<h4>Kesalahan umum</h4><p>Menghapus berkas usang tanpa mempertahankan jejaknya menghilangkan bukti konfigurasi terdahulu.</p>
<p><strong>Sumber:</strong> ISO 11442:2006, Technical product documentation - Document management; ASME Y14.35:2014, Revision of Engineering Drawings and Associated Documents.</p>
</details>
<details><summary><h3>F. Status Rilis pada Paket STEP dan PDF Teknik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada konsistensi status dokumen ketika data dipertukarkan lintas sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga keterkaitan status, revisi, dan identitas pada berkas netral serta dokumen visual.</p>
<h4>Poin bahasan</h4><p>STEP AP242; PDF teknik; metadata paket; pemeriksaan manifest</p>
<h4>Definisi &amp; notasi</h4><p>Paket pertukaran adalah kumpulan berkas dan metadata untuk penerima tertentu. Manifest mencatat nama, ID, revisi, status, dan format.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor model dan dokumen; susun manifest; cocokkan ID, revisi, dan status tiap berkas; buka sampel hasil impor. Kriteria lulus: tidak ada berkas tanpa pasangan metadata.</p>
<h4>Contoh &amp; latihan</h4><p>Paket unit hidraulik H-31 berisi AP242 revisi 07 dan PDF/A-4e revisi 07, status REL. Latihan: temukan ketidaksesuaian jika manifest mencatat PDF revisi 06.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pertukaran dan status berkas, bukan pemodelan 3D Buku 22 atau rancangan integrasi PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Gunakan aturan rilis subbab C dan aturan usang subbab E saat menyusun paket.</p>
<h4>Kesalahan umum</h4><p>Mengirim model terbaru bersama PDF dari revisi lama tanpa mendeteksi selisihnya menimbulkan konflik konfigurasi.</p>
<p><strong>Sumber:</strong> ISO 10303-242:2022, STEP AP242 Edition 3: Managed model-based 3D engineering; ISO 19005-4:2020, PDF/A-4e for Engineering.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Manajemen Data Produk (PDM) Tingkat Pengantar: Vault dan Check-In Check-Out</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan vault PDM, pengendalian revisi, dan alur check-in check-out dokumen teknik.</p>

<details><summary><h3>A. Struktur Vault dan Identitas Dokumen Teknik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penyimpanan terpusat dan identitas berkas dalam vault.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dokumen teknik agar dapat dikenali dan ditemukan secara konsisten.</p>
<h4>Poin bahasan</h4><p>vault terpusat; kode dokumen; metadata wajib; relasi berkas turunan</p>
<h4>Definisi &amp; notasi</h4><p>Vault adalah repositori terkendali untuk data produk. ID dokumen mengacu pada identitas unik, sedangkan metadata menjelaskan berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan pola ID; isi metadata minimum; unggah berkas ke lokasi proyek; verifikasi keunikan ID dan keterbacaan berkas.</p>
<h4>Contoh &amp; latihan</h4><p>Dokumen P-2041 diberi jenis “gambar” dan proyek “Pompa”; latihan: daftarkan dua berkas terkait dengan ID berbeda.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas pengelolaan dokumen, bukan format pertukaran yang menjadi fokus Buku 22 dan 23.</p>
<h4>Keterkaitan</h4><p>Struktur vault menjadi dasar check-in pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengunggah berkas tanpa ID unik membuat pencarian dan penelusuran relasi tidak andal.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ISO 7200:2004.</p>
</details>

<details><summary><h3>B. Metadata, Status, dan Hak Akses pada Vault</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan metadata, status dokumen, dan pembatasan akses dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan dokumen memiliki informasi minimum dan hanya diubah oleh pihak berwenang.</p>
<h4>Poin bahasan</h4><p>pemilik dokumen; status siklus kerja; kelompok pengguna; catatan perubahan</p>
<h4>Definisi &amp; notasi</h4><p>Status menunjukkan tahap dokumen, misalnya kerja atau dirilis. Hak akses menentukan tindakan baca, ubah, atau setujui.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan peran; petakan hak minimum; isi pemilik dan status; uji akses dengan akun tiap peran dan catat hasilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada berkas S-880, perancang boleh mengubah draf, sedangkan pemeriksa hanya membaca; latihan: buat matriks akses untuk tiga peran.</p>
<h4>Batas Cakupan</h4><p>Pengaturan di sini bersifat operasional, bukan keputusan bisnis atau rancangan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Status dan hak akses mendukung alur persetujuan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Memberikan hak ubah kepada semua pengguna meningkatkan risiko perubahan tanpa kendali.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; Stark, Product Lifecycle Management, Volume 1, edisi ke-4, 2020.</p>
</details>

<details><summary><h3>C. Check-In: Penguncian, Unggah, dan Validasi Berkas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan check-in untuk menyimpan perubahan ke vault secara terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merekam perubahan dokumen beserta metadata dan relasi berkasnya.</p>
<h4>Poin bahasan</h4><p>penguncian sementara; unggah versi kerja; pemeriksaan kelengkapan; catatan check-in</p>
<h4>Definisi &amp; notasi</h4><p>Check-in adalah penyerahan perubahan lokal ke repositori PDM. Kunci edit mencegah perubahan serentak pada objek yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil kunci; ubah berkas; isi ringkasan perubahan; unggah lalu verifikasi status, ukuran, dan relasi sebelum melepas kunci.</p>
<h4>Contoh &amp; latihan</h4><p>Model V-316 diunggah ulang dengan ukuran 18,6 MB setelah revisi lubang Ø12 mm; latihan: lakukan check-in dan cocokkan berkas lokal dengan vault.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini tidak menetapkan aturan pertukaran model STEP yang dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Check-in menghasilkan versi yang dapat ditinjau pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Menutup sesi tanpa memastikan unggahan selesai dapat meninggalkan versi lokal yang berbeda dari vault.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; Stark, Product Lifecycle Management, Volume 1, edisi ke-4, 2020.</p>
</details>

<details><summary><h3>D. Check-Out: Pengambilan Versi dan Kendali Perubahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pengambilan dokumen dan pencegahan konflik edit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengambil versi yang tepat sebelum pekerjaan lokal dimulai.</p>
<h4>Poin bahasan</h4><p>pemilihan revisi; status kunci; salinan kerja; sinkronisasi sebelum edit</p>
<h4>Definisi &amp; notasi</h4><p>Check-out adalah pengambilan salinan terkendali dari vault untuk digunakan. Revisi menunjukkan tingkat perubahan yang ditetapkan organisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari ID; pilih revisi berstatus berlaku; lakukan check-out; pastikan nomor revisi dan pemegang kunci sesuai sebelum mengedit.</p>
<h4>Contoh &amp; latihan</h4><p>Katup K-57 memiliki revisi C yang berlaku, sementara B telah digantikan; latihan: ambil C dan catat nama pemegang kunci.</p>
<h4>Batas Cakupan</h4><p>Aturan check-out ini tidak menggantikan ketentuan revisi gambar pada Buku 23.</p>
<h4>Keterkaitan</h4><p>Hasil check-out menjadi masukan proses check-in pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengedit salinan lama tanpa memeriksa status revisi dapat menghasilkan perubahan pada dasar yang tidak berlaku.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ASME Y14.35:2014.</p>
</details>

<details><summary><h3>E. Revisi, Versi, dan Jejak Riwayat Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan versi kerja dari revisi yang dikendalikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga identitas perubahan dan riwayat dokumen tetap dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>versi internal; revisi resmi; alasan perubahan; tautan ke versi sebelumnya</p>
<h4>Definisi &amp; notasi</h4><p>Versi dapat bertambah selama pekerjaan berlangsung, sedangkan revisi menandai perubahan resmi menurut aturan organisasi. Riwayat merekam siapa, kapan, dan apa yang berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat revisi asal; tulis alasan perubahan; simpan versi baru; verifikasi urutan riwayat dan tautan ke dokumen pengganti.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar DR-772 berubah dari revisi 02 ke 03 setelah toleransi alur diubah menjadi ±0,15 mm; latihan: tulis alasan dan tautan revisi sebelumnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menjelaskan pencatatan PDM, bukan penetapan kebijakan revisi organisasi pada Buku 23.</p>
<h4>Keterkaitan</h4><p>Riwayat revisi mendukung pemeriksaan status pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas tanpa mencatat alasan perubahan memutus jejak audit.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014; ISO 7200:2004.</p>
</details>

<details><summary><h3>F. Alur Persetujuan dan Pelepasan Dokumen PDM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum perpindahan dokumen dari draf ke status rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan dokumen diperiksa dan disetujui sebelum digunakan sebagai acuan.</p>
<h4>Poin bahasan</h4><p>status draf; pemeriksaan teknis; persetujuan berwenang; penandaan rilis</p>
<h4>Definisi &amp; notasi</h4><p>Rilis adalah penetapan dokumen sebagai acuan yang boleh digunakan. Alur kerja merekam urutan tugas dan hasil pemeriksaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Ajukan dokumen; periksa isi dan metadata; catat persetujuan atau koreksi; rilis setelah semua pemeriksaan wajib lulus.</p>
<h4>Contoh &amp; latihan</h4><p>Spesifikasi SP-091 untuk tekanan 2,4 MPa menunggu persetujuan mutu; latihan: tentukan status dan tindakan jika pemeriksa meminta koreksi.</p>
<h4>Batas Cakupan</h4><p>Alur ini mencakup kendali dokumen, bukan persetujuan investasi atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Rilis memakai metadata subbab B dan riwayat subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap unggahan sebagai persetujuan dapat menyebabkan penggunaan dokumen yang belum dirilis.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ISO 7200:2004.</p>
</details>

<details><summary><h3>G. Pertukaran Berkas Turunan dan Pemeriksaan Konsistensi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenalkan pengelolaan berkas turunan bersama model sumber dalam PDM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga hubungan model sumber dengan berkas visual atau arsip yang dibagikan.</p>
<h4>Poin bahasan</h4><p>model sumber; PDF teknik; format netral; keterkaitan dan pemeriksaan hasil</p>
<h4>Definisi &amp; notasi</h4><p>Berkas turunan dibuat dari data sumber untuk penggunaan tertentu. Relasi sumber-turunan mencatat asal dan revisi yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan revisi sumber; hasilkan berkas turunan; catat format dan asal; buka berkas lalu cocokkan identitas serta revisinya.</p>
<h4>Contoh &amp; latihan</h4><p>Model M-408 revisi D menghasilkan PDF/A-4e berukuran 6,2 MB; latihan: verifikasi label revisi pada PDF terhadap model sumber.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas kendali berkas, sedangkan spesifikasi pertukaran STEP dan PRC dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan turunan melengkapi validasi check-in pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menyimpan PDF tanpa relasi ke model sumber menyulitkan pembuktian kesesuaian revisi.</p>
<p><strong>Sumber:</strong> ISO 19005-4:2020; ISO 10303-242:2022; ISO 14739-1:2014.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pengendalian Akses Berkas Teknik menurut Peran Pengguna</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemberian, pembatasan, dan pemeriksaan akses berkas teknik berdasarkan peran serta status dokumen.</p>

<details><summary><h3>A. Matriks Peran dan Hak Akses pada PDM</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah pemetaan peran pengguna ke tindakan yang diizinkan pada berkas teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan hak akses konsisten dengan tanggung jawab kerja dan prinsip hak minimum.</p>
<h4>Poin bahasan</h4><p>peran pemilik dokumen dan pemeriksa; izin baca, ubah, setujui, ekspor; pewarisan hak pada folder; pemisahan tugas</p>
<h4>Definisi &amp; notasi</h4><p>RBAC adalah kendali akses berbasis peran; R menyatakan peran, O objek, dan P izin. Akses diberikan bila pasangan (R,O) memiliki P yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan peran; petakan tugas ke izin; tetapkan izin pada kelas dokumen; uji akses positif dan negatif. Verifikasi bahwa setiap izin memiliki pemilik dan alasan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada berkas P-4102, perancang boleh mengubah, pemeriksa hanya membaca, dan administrator mengelola akun. Latihan: susun matriks izin untuk model CAD dan lembar inspeksi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur izin berkas, bukan rancangan arsitektur PDM enterprise atau keputusan bisnis dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Matriks peran menjadi dasar pengendalian revisi pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Memberi hak administrator kepada semua pengguna demi kemudahan kerja mengabaikan prinsip hak minimum.</p>
<p><strong>Sumber:</strong> ISO 11442:2006, Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>

<details><summary><h3>B. Hak Ubah dan Persetujuan Revisi Dokumen</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah membatasi perubahan dan persetujuan menurut status revisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah perubahan tanpa wewenang dan menjaga keterlacakan revisi dokumen.</p>
<h4>Poin bahasan</h4><p>status draf dan rilis; penguncian berkas; pemeriksaan independen; catatan alasan perubahan</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah identitas perubahan yang dikendalikan; status D berarti draf dan R berarti rilis. Hak ubah tidak otomatis memberi hak menyetujui.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat salinan kerja; catat perubahan; minta pemeriksaan pihak berwenang; rilis revisi baru dan kunci revisi lama. Verifikasi nomor revisi, persetujuan, serta riwayat sebelum publikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar BR-208, revisi C, diubah untuk toleransi lubang dari ±0,20 mm menjadi ±0,10 mm; penyetuju berbeda dari pengubah. Latihan: tentukan izin untuk revisi D.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kendali revisi berkas, bukan aturan penyajian revisi pada Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Proses ini menggunakan matriks peran pada subbab A dan mendukung paket pertukaran pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas rilis tanpa menaikkan identitas revisi memutus jejak perubahan.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014, Revision of Engineering Drawings and Associated Documents; ISO 11442:2006, Technical product documentation - Document management.</p>
</details>

<details><summary><h3>C. Akses Terkendali pada Paket Pertukaran STEP dan PDF</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah pengaturan akses saat berkas teknik disiapkan untuk pertukaran data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan penerima memperoleh berkas yang tepat tanpa membuka akses berlebihan ke sumber internal.</p>
<h4>Poin bahasan</h4><p>daftar berkas dan tujuan; izin ekspor; pemeriksaan metadata; pembatasan akses penerima</p>
<h4>Definisi &amp; notasi</h4><p>Paket pertukaran adalah kumpulan berkas yang disetujui untuk dikirim; manifest mencatat nama, revisi, format, dan nilai hash tiap berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih berkas rilis; susun manifest; ekspor STEP AP242 atau PDF yang disetujui; kirim melalui kanal berizin. Verifikasi jumlah berkas, hash, penerima, dan revisi terhadap manifest.</p>
<h4>Contoh &amp; latihan</h4><p>Paket EX-731 memuat 6 berkas AP242, masing-masing revisi B, untuk pemasok; model sumber tetap hanya-baca. Latihan: cocokkan manifest dengan paket yang diterima.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengendalikan akses dan verifikasi paket, bukan pemodelan pertukaran data yang dibahas dalam Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Aturan hak ekspor mengikuti subbab A, sedangkan status berkas mengikuti subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengirim berkas kerja alih-alih berkas rilis dapat membocorkan data yang belum disetujui.</p>
<p><strong>Sumber:</strong> ISO 10303-242:2022, STEP AP242 Edition 3; ISO 19005-4:2020, PDF/A-4e for Engineering.</p>
</details>

<details><summary><h3>D. Perlindungan Berkas Visualisasi dan Dokumen Rilis</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah membatasi penggunaan dokumen visualisasi dan keluaran rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur akses baca, cetak, dan distribusi dokumen sesuai kebutuhan penerima.</p>
<h4>Poin bahasan</h4><p>PDF teknik dan 3D PDF; metadata identitas dokumen; izin unduh dan cetak; pemeriksaan kelengkapan tampilan</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A-4e mendukung dokumen teknik terarsip; PRC adalah format representasi 3D untuk PDF. Izin tampilan tidak menggantikan kendali atas berkas sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>Hasilkan keluaran dari revisi rilis; periksa identitas pada blok judul; tetapkan penerima dan izin; uji buka serta tampilan. Verifikasi nomor dokumen, revisi, dan keterbacaan halaman.</p>
<h4>Contoh &amp; latihan</h4><p>PDF 3D V-955 memuat model katup 2,4 kg dan dibagikan kepada 3 pemeriksa dengan izin baca saja. Latihan: periksa metadata dan daftar penerima sebelum distribusi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kontrol dokumen keluaran, bukan keputusan bisnis distribusi atau pengelolaan PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Validasi revisi pada subbab B perlu dilakukan sebelum keluaran dibuat dan dibagikan.</p>
<h4>Kesalahan umum</h4><p>Menganggap pembatasan cetak pada PDF sebagai pengganti pembatasan akses berkas sumber adalah keliru.</p>
<p><strong>Sumber:</strong> ISO 19005-4:2020, PDF/A-4e for Engineering; ISO 14739-1:2014, 3D use of Product Representation Compact (PRC) format; ISO 7200:2004, Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>E. Pencatatan Akses dan Pemeriksaan Kepatuhan Berkas</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah pencatatan aktivitas pengguna dan peninjauan hak akses berkala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi akses tidak sesuai dan menyediakan bukti pemeriksaan yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>log baca dan ubah; identitas pengguna dan waktu; peninjauan akun tidak aktif; tindak lanjut anomali</p>
<h4>Definisi &amp; notasi</h4><p>Log akses adalah rekaman aktivitas terhadap objek; setiap entri memuat pengguna, tindakan, objek, waktu, dan hasil. Anomali adalah aktivitas yang menyimpang dari izin atau pola kerja yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan pencatatan; tinjau log per periode; cocokkan tindakan dengan matriks izin; dokumentasikan dan tindak lanjuti penyimpangan. Verifikasi kelengkapan entri dan penutupan setiap temuan.</p>
<h4>Contoh &amp; latihan</h4><p>Log 14-06 mencatat 27 unduhan berkas M-662 oleh akun sementara dalam 8 menit; bekukan akun dan periksa otorisasi. Latihan: klasifikasikan tindakan baca, ubah, dan ekspor dalam log sampel.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan pemeriksaan operasional, bukan kebijakan keamanan enterprise atau keputusan bisnis dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Log digunakan untuk menguji hak pada subbab A dan kepatuhan proses revisi pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mencatat nama berkas tanpa identitas pengguna, waktu, dan tindakan membuat bukti audit tidak memadai.</p>
<p><strong>Sumber:</strong> ISO 11442:2006, Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Arsip dan Ketertelusuran Gambar dari Revisi Pertama sampai Terakhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengarsipan, identitas revisi, dan bukti ketertelusuran gambar teknik.</p>

<details><summary><h3>A. Identitas Revisi pada Header Gambar dan PDM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan data minimum untuk membedakan setiap terbitan gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap berkas terhubung ke nomor dokumen, revisi, dan status yang tepat.</p>
<h4>Poin bahasan</h4><p>Nomor dokumen unik; kode revisi; tanggal terbit; penanggung jawab</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah identitas perubahan terbitan terkendali. Notasi contoh: DWG-4102, Rev C, status Released.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa nomor dokumen, naikkan kode revisi sesuai aturan, catat tanggal dan penyetuju, lalu verifikasi kecocokan header dengan metadata PDM.</p>
<h4>Contoh &amp; latihan</h4><p>DWG-4102 Rev C terbit 2025-03-12 menggantikan Rev B; latihan: temukan metadata yang tidak cocok pada header Rev C yang masih bertanggal 2025-02-20.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas identitas dokumentasi, bukan pengelolaan data enterprise atau keputusan bisnis dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Aturan identitas ini menjadi dasar urutan perubahan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengganti nama berkas tanpa memperbarui kode revisi dan rekaman PDM memutus keterkaitan terbitan.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ASME Y14.35 (2014).</p>
</details>

<details><summary><h3>B. Riwayat Revisi dan Hubungan Berkas Turunan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum cara menjaga urutan perubahan gambar beserta berkas turunannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merekonstruksi perubahan dari revisi awal hingga revisi yang berlaku.</p>
<h4>Poin bahasan</h4><p>Revisi pendahulu dan penerus; alasan perubahan; relasi gambar-model; status usang</p>
<h4>Definisi &amp; notasi</h4><p>Relasi turunan menghubungkan dokumen induk dengan berkas yang dibuat darinya. Gunakan ID stabil, misalnya MOD-8821 → DWG-8821.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat revisi asal, revisi tujuan, alasan, dan berkas terdampak; validasi tiap tautan; tandai salinan lama sebagai superseded, bukan menghapusnya.</p>
<h4>Contoh &amp; latihan</h4><p>MOD-8821 Rev 04 menghasilkan DWG-8821 Rev D setelah lubang Ø8 mm dipindah 12 mm; latihan: susun rantai dari Rev A hingga D.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur jejak dokumen, bukan format pertukaran model yang dibahas dalam Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Riwayat yang tersusun memudahkan pembuktian pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menghapus revisi lama membuat alasan dan dampak perubahan tidak dapat ditelusuri.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014); ISO 11442 (2006).</p>
</details>

<details><summary><h3>C. Paket Arsip Netral STEP AP242 dan PDF</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan isi paket arsip untuk mempertahankan model dan representasi gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan paket yang dapat dibuka dan diperiksa tanpa bergantung pada aplikasi asal.</p>
<h4>Poin bahasan</h4><p>STEP AP242; PDF/A; berkas sumber; manifest dan hash</p>
<h4>Definisi &amp; notasi</h4><p>Manifest mencatat nama, revisi, format, ukuran, dan hash berkas. AP242 mendukung pertukaran data rekayasa 3D terkelola.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor model ke AP242, buat PDF/A yang sesuai kebutuhan, catat berkas dalam manifest, hitung SHA-256, lalu uji buka dan cocokkan hash.</p>
<h4>Contoh &amp; latihan</h4><p>Paket VAL-77 Rev 2 memuat STEP 18,6 MB dan PDF 2,1 MB; latihan: hitung ulang hash setelah menyalin arsip ke media kedua.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pertukaran dan arsip berkas, bukan pemodelan rinci Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Manifest paket menjadi masukan pemeriksaan integritas pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Ekstensi yang benar tidak menjamin isi berkas valid atau dapat dibuka.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); ISO 19005-4 (2020); ISO 19005-1 (2005).</p>
</details>

<details><summary><h3>D. Pemeriksaan Integritas dan Retensi Arsip Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pemeriksaan berkala agar arsip tetap utuh dan terbaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi kerusakan, kehilangan, atau perubahan berkas yang tidak tercatat.</p>
<h4>Poin bahasan</h4><p>Hash kriptografis; salinan terpisah; uji pemulihan; jadwal retensi</p>
<h4>Definisi &amp; notasi</h4><p>Hash adalah sidik digital berkas; H₀ dan H₁ menyatakan hash saat arsip dibuat dan diperiksa. Kecocokan hash menunjukkan berkas tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat H₀, simpan salinan terpisah, hitung H₁ berkala, bandingkan H₀=H₁, lalu pulihkan salinan jika gagal dan dokumentasikan insiden.</p>
<h4>Contoh &amp; latihan</h4><p>ARS-205 Rev F berukuran 640 MB memiliki hash berbeda setelah pemindahan; latihan: bandingkan salinan cadangan dan catat hasil uji pemulihan.</p>
<h4>Batas Cakupan</h4><p>Retensi dibahas sebagai kendali arsip teknis, bukan kebijakan bisnis PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan mendukung bukti audit yang dijelaskan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyimpan hash pada media yang sama saja tidak melindungi bukti dari kehilangan serentak.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); Stark (2020).</p>
</details>

<details><summary><h3>E. Bukti Persetujuan dan Ketertelusuran Terbitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan perubahan teknis dengan pemeriksaan dan persetujuan terbitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan bukti siapa yang mengubah, memeriksa, dan menyetujui gambar.</p>
<h4>Poin bahasan</h4><p>Log perubahan; identitas pemeriksa; cap waktu; status penerbitan</p>
<h4>Definisi &amp; notasi</h4><p>Jejak audit adalah rekaman berurutan atas tindakan dokumen. Setiap entri memuat ID pengguna, waktu, tindakan, dan objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan permintaan perubahan ke revisi, catat pengubah, rekam hasil pemeriksaan, minta persetujuan berwenang, lalu pastikan status Released terkunci.</p>
<h4>Contoh &amp; latihan</h4><p>ECN-318 mengubah toleransi slot menjadi 0,2 mm pada DR-318 Rev 5; latihan: cocokkan waktu persetujuan dengan log penerbitan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menjelaskan bukti dokumentasi, bukan persetujuan investasi atau keputusan bisnis pada Buku 69.</p>
<h4>Keterkaitan</h4><p>Rekaman persetujuan melengkapi rantai revisi pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Kolom nama tanpa waktu, tindakan, dan objek perubahan tidak cukup sebagai jejak audit.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014); ISO 11442 (2006).</p>
</details>

<details><summary><h3>F. Peninjauan Arsip 3D PDF dan Serah Terima Paket</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas validasi paket serah terima yang menyertakan representasi 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan penerima memperoleh berkas, metadata, dan tampilan teknis yang konsisten.</p>
<h4>Poin bahasan</h4><p>3D PDF berbasis PRC; anotasi; manifest serah terima; pemeriksaan penerima</p>
<h4>Definisi &amp; notasi</h4><p>PRC adalah format representasi ringkas untuk penggunaan 3D dalam PDF. Paket serah terima mengikat model, gambar, dan daftar berkas pada satu revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor 3D PDF, cek orientasi dan anotasi, cocokkan revisi dengan manifest, kirim paket, lalu minta penerima mengonfirmasi buka dan kelengkapan.</p>
<h4>Contoh &amp; latihan</h4><p>PKT-604 Rev 7 berisi PDF 3D PRC 9,4 MB dan STEP 31 MB; latihan: periksa bahwa keduanya menunjukkan konfigurasi poros 45 mm yang sama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini berfokus pada pemeriksaan serah terima, bukan desain model dalam Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Konfirmasi penerima menutup siklus arsip yang dimulai dari identitas revisi pada subbab A.</p>
<h4>Kesalahan umum</h4><p>Menganggap tampilan PDF 3D sebagai pengganti berkas model netral dapat menghilangkan data yang diperlukan penerima.</p>
<p><strong>Sumber:</strong> ISO 14739-1 (2014); ISO 10303-242 (2022).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Register Revisi dan Riwayat Perubahan pada Kop Gambar Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas identitas revisi, pencatatan perubahan, dan keterlacakan kop gambar digital dalam alur dokumentasi dan PDM.</p>

<details><summary><h3>A. Identitas Revisi dalam Kop Gambar Digital</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah konsistensi kode revisi pada kop, berkas, dan register dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan identitas revisi yang unik dan mudah ditelusuri.</p>
<h4>Poin bahasan</h4><p>kode revisi; nomor dokumen; status penerbitan; kesesuaian metadata</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah identitas keadaan dokumen yang diterbitkan. Notasi R menunjukkan kode revisi, misalnya R03.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa nomor dokumen; tetapkan kode R baru; samakan kode pada kop dan nama berkas; verifikasi kecocokan sebelum penerbitan.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar BRK-204, revisi R03, menggantikan R02 pada berkas PDF dan STEP. Latihan: cocokkan kode revisi pada tiga salinan dokumen.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur pencatatan revisi, bukan pemodelan geometri Buku 22 atau aturan gambar Buku 23.</p>
<h4>Keterkaitan</h4><p>Identitas ini menjadi masukan bagi subbab B tentang isi register revisi.</p>
<h4>Kesalahan umum</h4><p>Mengubah kode pada kop tanpa memperbarui metadata berkas menyebabkan identitas dokumen tidak konsisten.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>B. Struktur Register Revisi dan Kolom Wajib</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum kolom register yang mendukung pelacakan riwayat revisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan catatan terstruktur untuk setiap penerbitan revisi.</p>
<h4>Poin bahasan</h4><p>nomor dokumen; kode revisi; tanggal; uraian perubahan</p>
<h4>Definisi &amp; notasi</h4><p>Register revisi ialah daftar terkendali yang menghubungkan dokumen dengan seluruh penerbitannya. Kolom minimum: ID, R, tanggal, pengubah, uraian, dan status.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat satu baris per revisi; isi seluruh kolom wajib; tautkan berkas terkendali; periksa kelengkapan dan keunikan pasangan ID-R.</p>
<h4>Contoh &amp; latihan</h4><p>Dokumen PIP-771, R2, tanggal 2025-02-14, mencatat perubahan diameter 18 mm menjadi 20 mm. Latihan: susun baris register untuk revisi R3 dari catatan perubahan yang diberikan.</p>
<h4>Batas Cakupan</h4><p>Register teknis ini bukan keputusan biaya atau portofolio bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Kolom register menjadi dasar pemeriksaan dampak pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Uraian seperti “diperbarui” tidak menjelaskan perubahan yang dapat diverifikasi.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>

<details><summary><h3>C. Klasifikasi Perubahan dan Dampak Teknis</h3></summary>
<p><strong>Catatan:</strong> Fokusnya ialah membedakan perubahan desain, koreksi dokumentasi, dan dampak terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan uraian revisi menyebutkan objek dan dampak perubahan.</p>
<h4>Poin bahasan</h4><p>geometri; spesifikasi; anotasi; dokumen turunan</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan teknis mengubah persyaratan atau representasi produk, sedangkan koreksi administratif tidak mengubah maksud teknis. Δ menandai selisih antara keadaan lama dan baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi elemen terdampak; bandingkan nilai lama dan baru; telusuri dokumen turunan; catat hasil verifikasi serta status dampaknya.</p>
<h4>Contoh &amp; latihan</h4><p>Katup K-88 berubah tekanan uji dari 1,6 MPa menjadi 1,8 MPa; lembar uji terkait perlu ditinjau. Latihan: klasifikasikan perubahan nomor catatan tanpa perubahan spesifikasi.</p>
<h4>Batas Cakupan</h4><p>Penilaian ini mencatat dampak teknis, bukan otorisasi desain Buku 23 atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil klasifikasi dicatat pada revisi dan alasan penerbitan di subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap koreksi dimensi sebagai perubahan editorial dapat melewatkan pemeriksaan dokumen turunan.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents.</p>
</details>

<details><summary><h3>D. Uraian Perubahan yang Dapat Diaudit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara menulis alasan perubahan secara spesifik dan ringkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat catatan perubahan yang dapat dipahami tanpa menafsirkan ulang maksud penulis.</p>
<h4>Poin bahasan</h4><p>lokasi perubahan; kondisi lama; kondisi baru; alasan dan bukti</p>
<h4>Definisi &amp; notasi</h4><p>Uraian audit menyatakan objek, perubahan, dan alasan yang dapat ditelusuri. Format ringkas: lokasi | lama → baru | dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan lokasi; tulis nilai lama dan baru beserta satuan; sebutkan dasar perubahan; tautkan bukti atau permintaan perubahan; tinjau keterbacaan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada DWG-530, slot B-B: lebar 6,0 mm menjadi 6,5 mm, untuk menyelaraskan dengan ECO-118. Latihan: ubah catatan “lubang diperbaiki” menjadi uraian terukur.</p>
<h4>Batas Cakupan</h4><p>Bab ini menetapkan mutu catatan, bukan prosedur persetujuan perubahan Buku 23.</p>
<h4>Keterkaitan</h4><p>Uraian yang disetujui ditampilkan dalam register pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Alasan tanpa lokasi atau nilai pembanding menyulitkan audit perubahan.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents.</p>
</details>

<details><summary><h3>E. Sinkronisasi Revisi antara PDF, STEP, dan PDM</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menjaga keselarasan identitas revisi pada berkas pertukaran dan catatan PDM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah berkas berbeda mengaku sebagai penerbitan revisi yang sama tanpa pemeriksaan.</p>
<h4>Poin bahasan</h4><p>metadata berkas; identitas revisi; relasi gambar-model; validasi paket</p>
<h4>Definisi &amp; notasi</h4><p>Paket pertukaran adalah kumpulan berkas yang diterbitkan bersama. ID dan R harus cocok pada metadata, register, dan manifest paket.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor berkas terkendali; catat nama, format, dan revisi; bandingkan metadata dengan manifest; verifikasi berkas dapat dibuka dan relasinya benar.</p>
<h4>Contoh &amp; latihan</h4><p>Paket AX-92 R5 memuat PDF dan STEP; metadata STEP menunjukkan R4, sehingga paket ditahan. Latihan: periksa manifest tiga berkas dengan kode revisi berbeda.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas pertukaran dokumen, bukan konfigurasi PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Validasi paket mendukung pembekuan penerbitan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Nama berkas yang benar tidak membuktikan metadata internalnya telah diperbarui.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022), STEP AP242 Edition 3: Managed model-based 3D engineering.</p>
</details>

<details><summary><h3>F. Pembekuan, Penerbitan, dan Arsip Revisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pengendalian salinan terbit dan pemeliharaan bukti penerbitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan revisi yang telah diterbitkan tetap dapat dibuktikan dan dibedakan dari draf.</p>
<h4>Poin bahasan</h4><p>status dokumen; salinan terbit; arsip; pemeriksaan integritas</p>
<h4>Definisi &amp; notasi</h4><p>Pembekuan menandai berkas final yang tidak boleh ditimpa. Hash berkas dapat dipakai sebagai sidik integritas, bukan sebagai pengganti persetujuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan status final; simpan salinan terbit; catat hash dan waktu; uji pemulihan arsip serta cocokkan hasilnya dengan register.</p>
<h4>Contoh &amp; latihan</h4><p>PDF PR-046 R7 berukuran 2,4 MB diarsipkan dengan SHA-256 dan tanggal 2025-06-03. Latihan: cocokkan hash berkas hasil pemulihan dengan catatan arsip.</p>
<h4>Batas Cakupan</h4><p>Pengarsipan ini berfokus pada bukti dokumen, bukan kebijakan retensi perusahaan Buku 69.</p>
<h4>Keterkaitan</h4><p>Status arsip menjadi bukti bagi pemeriksaan dan audit pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Menimpa salinan terbit menghilangkan bukti keadaan revisi sebelumnya.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), PDF/A-4e for Engineering.</p>
</details>

<details><summary><h3>G. Audit Konsistensi dan Penelusuran Riwayat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan register, kop, dan berkas arsip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji apakah riwayat revisi dapat ditelusuri dari permintaan perubahan hingga berkas terbit.</p>
<h4>Poin bahasan</h4><p>kelengkapan jejak; urutan revisi; konsistensi metadata; bukti penerbitan</p>
<h4>Definisi &amp; notasi</h4><p>Jejak audit ialah rangkaian bukti yang menghubungkan perubahan, persetujuan, register, dan salinan terbit. N menunjukkan jumlah ketidakcocokan yang ditemukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih sampel; telusuri ID dan revisi ke sumber perubahan; cocokkan kop dengan register dan metadata; laporkan N serta tindak lanjut. Kriteria lulus: N = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Audit gambar FAN-318 R6 menemukan satu PDF berkode R5, sehingga N = 1 dan penerbitan perlu dikoreksi. Latihan: telusuri dua revisi dari permintaan hingga arsip.</p>
<h4>Batas Cakupan</h4><p>Audit ini memeriksa rekaman dokumentasi, bukan audit sistem mutu Buku 22 atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil audit menutup siklus yang dimulai dari identitas revisi pada subbab A.</p>
<h4>Kesalahan umum</h4><p>Memeriksa kop saja tanpa membandingkan register dan berkas tidak membuktikan keterlacakan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Penamaan Berkas Teknik yang Konsisten dalam Satu Organisasi Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan nama berkas agar dokumen teknik mudah dikenali, ditukar, dan dikendalikan revisinya.</p>

<details><summary><h3>A. Skema Nama Berkas untuk Identitas Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan susunan unsur nama berkas yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan pola nama yang menghubungkan berkas dengan proyek, jenis dokumen, dan nomor unik.</p>
<h4>Poin bahasan</h4><p>kode proyek; jenis dokumen; nomor urut; pemisah unsur</p>
<h4>Definisi &amp; notasi</h4><p>Nama berkas ialah identitas berkas digital, bukan pengganti metadata. Pola: PROY-JENIS-NNNN.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan kamus kode; susun unsur menurut pola; batasi karakter ke huruf kapital, angka, dan tanda hubung; verifikasi setiap unsur terhadap daftar proyek dan jenis dokumen.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: gambar proyek pompa memakai P17-GAM-0042.pdf. Latihan: bentuk nama berkas untuk laporan uji proyek P18 dengan nomor 0031.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas konvensi lokal, bukan format pertukaran pada Buku 22 atau 23 maupun keputusan bisnis dan PDM enterprise pada Buku 69.</p>
<h4>Keterkaitan</h4><p>Pola ini menjadi dasar pengaturan ekstensi pada subbab B dan revisi pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mencampur nama pelanggan, lokasi, dan singkatan bebas membuat identitas berkas sulit ditafsirkan.</p>
<p><strong>Sumber:</strong> ISO 7200:2004, Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>B. Kode Jenis Dokumen dan Ekstensi Berkas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur kode jenis dokumen serta ekstensi yang sesuai dengan isi berkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah tafsir fungsi dokumen dan ketidaksesuaian antara nama dengan format berkas.</p>
<h4>Poin bahasan</h4><p>kamus kode; format asli; format distribusi; validasi ekstensi</p>
<h4>Definisi &amp; notasi</h4><p>Kode jenis menyatakan fungsi dokumen, sedangkan ekstensi menyatakan format berkas. Contoh kode: LAP untuk laporan dan MOD untuk model.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun daftar kode; tetapkan format yang diizinkan per jenis; ekspor untuk distribusi bila perlu; periksa ekstensi dan kemampuan membuka berkas sebelum penerbitan.</p>
<h4>Contoh &amp; latihan</h4><p>Model katup proyek V06 diberi nama V06-MOD-0107.step, sedangkan lembar tinjau PDF/A-4e diberi V06-LAP-0108.pdf. Latihan: tentukan kode dan ekstensi bagi gambar CAD asli.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memilih ekstensi secara operasional, bukan menetapkan skema pertukaran Buku 22 atau 23 dan bukan merancang PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Aturan format ini melengkapi pola identitas subbab A dan mendukung distribusi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengubah ekstensi secara manual tanpa mengonversi isi tidak mengubah format berkas.</p>
<p><strong>Sumber:</strong> ISO 19005-4:2020, PDF/A-4e for Engineering; ISO 10303-242:2022, STEP AP242 Edition 3.</p>
</details>

<details><summary><h3>C. Penanda Revisi dan Status Penerbitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan revisi terkendali dari salinan kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan pengguna dapat mengenali versi yang berlaku tanpa mengira status berkas.</p>
<h4>Poin bahasan</h4><p>kode revisi; status dokumen; riwayat perubahan; berkas superseded</p>
<h4>Definisi &amp; notasi</h4><p>Revisi menandai perubahan terkendali, sedangkan status menunjukkan tahap pemakaian. Gunakan pola nama ...-Rnn untuk revisi angka dua digit.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari R00; naikkan satu angka setiap revisi yang disetujui; catat ringkasan perubahan; tandai revisi lama sebagai digantikan; cocokkan nama dengan register revisi sebelum distribusi.</p>
<h4>Contoh &amp; latihan</h4><p>Sketsa J31-DET-0026-R02.dwg menjadi R03 setelah diameter poros berubah dari 18 mm menjadi 20 mm. Latihan: tentukan tindakan bila berkas R02 masih tercetak di bengkel.</p>
<h4>Batas Cakupan</h4><p>Pengendalian revisi ini berlaku untuk praktik organisasi kecil, bukan kebijakan enterprise Buku 69 atau pembahasan pertukaran Buku 22 dan 23.</p>
<h4>Keterkaitan</h4><p>Penanda revisi melengkapi metadata pada subbab D dan mencegah salah distribusi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengganti revisi pada nama tanpa memperbarui register dan isi dokumen menimbulkan ketidakcocokan.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014, Revision of Engineering Drawings and Associated Documents; ISO 11442:2006, Technical product documentation - Document management.</p>
</details>

<details><summary><h3>D. Nama Berkas dan Metadata pada Header Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyelaraskan nama berkas dengan identitas yang tercantum di dalam dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi risiko berkas terlepas dari nomor dokumen, judul, atau revisinya.</p>
<h4>Poin bahasan</h4><p>nomor dokumen; judul; tanggal; pemeriksaan silang</p>
<h4>Definisi &amp; notasi</h4><p>Metadata ialah atribut yang menjelaskan dokumen, baik pada header maupun register. Nomor dokumen harus tetap unik meskipun nama berkas berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi nomor dan judul; tetapkan revisi dan tanggal; cocokkan header dengan nama berkas; verifikasi nomor unik di register sebelum persetujuan.</p>
<h4>Contoh &amp; latihan</h4><p>Formulir kalibrasi K09-FRM-0014-R01.pdf harus memuat nomor K09-FRM-0014, revisi R01, dan tanggal 2025-02-14. Latihan: periksa berkas yang header-nya menyatakan R00.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas identifikasi dokumen, bukan format pertukaran Buku 22 atau 23 maupun arsitektur PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan silang ini menggunakan skema subbab A dan menguatkan kendali revisi subbab C.</p>
<h4>Kesalahan umum</h4><p>Menyalin berkas lalu hanya mengganti nama dapat menyisakan nomor atau revisi lama di header.</p>
<p><strong>Sumber:</strong> ISO 7200:2004, Data fields in title blocks and document headers; ISO 11442:2006, Technical product documentation - Document management.</p>
</details>

<details><summary><h3>E. Aturan Penyimpanan dan Pertukaran Berkas Tim</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan penamaan bersama alur penyimpanan dan serah terima sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga satu sumber berkas terkendali dan mengurangi duplikasi yang membingungkan.</p>
<h4>Poin bahasan</h4><p>folder bersama; izin akses; paket serah terima; pemeriksaan berkas</p>
<h4>Definisi &amp; notasi</h4><p>Folder terkendali ialah lokasi bersama dengan aturan akses dan pencadangan. Berkas kerja diberi penanda WORK hanya di area kerja, bukan pada terbitan resmi.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan berkas kerja di folder proyek; tinjau nama dan isi; pindahkan berkas disetujui ke folder terbit; catat penerima dan tanggal; verifikasi jumlah serta keterbacaan berkas.</p>
<h4>Contoh &amp; latihan</h4><p>Paket serah terima proyek S52 berisi 6 berkas resmi, termasuk S52-LST-0009-R04.xlsx; daftar paket mencatat 6 dari 6 berkas terbuka. Latihan: cocokkan isi paket dengan daftar sebelum mengirim.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini untuk tim kecil, bukan implementasi PDM enterprise Buku 69 atau spesifikasi pertukaran model Buku 22 dan 23.</p>
<h4>Keterkaitan</h4><p>Alur ini menerapkan kode subbab B, revisi subbab C, dan metadata subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengirim tautan ke folder kerja tanpa daftar isi dapat membuat penerima memakai berkas belum disetujui.</p>
<p><strong>Sumber:</strong> Stark (2020), Product Lifecycle Management, Volume 1, 4th ed., Springer; ISO 11442:2006, Technical product documentation - Document management.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Cadangan Berkas dan Bencana Kehilangan Data Gambar Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencadangan, pemulihan, dan verifikasi berkas gambar serta rekaman PDM pada tingkat pengantar.</p>

<details><summary><h3>A. Kebijakan Cadangan Revisi Gambar di PDM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cakupan berkas dan frekuensi cadangan untuk dokumen teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin revisi gambar yang disetujui dapat dipulihkan dari salinan terkelola.</p>
<h4>Poin bahasan</h4><p>cakupan CAD, PDF dan metadata; jadwal cadangan; pemisahan salinan; penanggung jawab</p>
<h4>Definisi &amp; notasi</h4><p>Cadangan adalah salinan terpisah untuk pemulihan. RPO menyatakan kehilangan data maksimum yang dapat diterima dalam waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan cakupan dan RPO; jadwalkan salinan; simpan salinan di lokasi terpisah; uji pemulihan dan cocokkan revisi serta checksum.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk gambar P-204 revisi C, RPO 24 jam berarti cadangan harian; latih pemulihan satu berkas dan catat waktu serta hasil verifikasi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas strategi bisnis enterprise atau keputusan investasi PDM.</p>
<h4>Keterkaitan</h4><p>Kebijakan ini menjadi dasar prosedur pemulihan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyimpan semua salinan pada perangkat atau lokasi yang sama membuatnya rentan terhadap satu kejadian kehilangan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>

<details><summary><h3>B. Paket Pertukaran CAD dan Metadata untuk Cadangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyoroti kelengkapan berkas pertukaran dan identitas dokumen dalam cadangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan paket pertukaran dapat ditelusuri dan dibuka kembali setelah pemulihan.</p>
<h4>Poin bahasan</h4><p>berkas sumber dan netral; nomor dokumen; revisi dan status; daftar isi paket</p>
<h4>Definisi &amp; notasi</h4><p>Paket pertukaran memuat berkas model, gambar, dan data identifikasi terkait. AP242 adalah skema pertukaran data produk berbasis STEP.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar berkas; catat nomor, revisi, dan format; ekspor paket; verifikasi jumlah, ukuran, serta keterbukaan berkas dan kecocokan metadata.</p>
<h4>Contoh &amp; latihan</h4><p>Paket AX-731 revisi B berisi STEP AP242 dan PDF; latih pemeriksaan daftar isi terhadap dua berkas sebelum paket diserahkan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan pemodelan CAD lanjutan sebagaimana materi teknis Buku 22 atau Buku 23.</p>
<h4>Keterkaitan</h4><p>Identitas paket yang konsisten mendukung pemeriksaan integritas pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu berkas netral sebagai pengganti metadata revisi dapat memutus keterlacakan.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022), STEP AP242 Edition 3: Managed model-based 3D engineering; ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>C. Integritas Cadangan PDF Teknik dan Berkas 3D</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pemeriksaan integritas berkas setelah disalin atau dipindahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi berkas rusak atau berubah tanpa sengaja selama proses pencadangan.</p>
<h4>Poin bahasan</h4><p>checksum; ukuran dan jumlah berkas; validasi format; pemeriksaan tampilan</p>
<h4>Definisi &amp; notasi</h4><p>Checksum adalah nilai ringkas untuk membandingkan isi berkas. Kecocokan checksum membantu mendeteksi perubahan, tetapi bukan bukti kebenaran desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat checksum sumber; salin berkas; hitung checksum salinan; bandingkan nilai, lalu buka berkas untuk memastikan format dan tampilan terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>PDF 18,6 MB untuk D-518 menghasilkan checksum SHA-256 yang sama sebelum dan sesudah salin; latih membandingkan nilai pada dua lokasi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan toleransi desain atau prosedur validasi produk dalam Buku 22 dan Buku 23.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan ini menjadi bukti penerimaan cadangan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Memeriksa nama dan ukuran saja tidak menjamin isi berkas identik.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), PDF/A-4e for Engineering; ISO 14739-1 (2014), 3D use of Product Representation Compact (PRC) format (3D PDF).</p>
</details>

<details><summary><h3>D. Riwayat Revisi dan Pemulihan Versi Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan cadangan berkas dengan catatan revisi terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memulihkan versi yang benar tanpa menimpa riwayat perubahan gambar.</p>
<h4>Poin bahasan</h4><p>identitas revisi; status penerbitan; catatan perubahan; salinan versi lama</p>
<h4>Definisi &amp; notasi</h4><p>Revisi menunjukkan keadaan dokumen yang dikendalikan. Riwayat perubahan mencatat alasan, tanggal, dan otorisasi setiap penerbitan.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi nomor dan revisi; tahan berkas yang rusak; pulihkan salinan; bandingkan riwayat dan status; dokumentasikan hasil tanpa menghapus versi sebelumnya.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar V-092 revisi 07 terhapus dari ruang kerja; latih memulihkan revisi 06 dari cadangan dan menandainya sebagai versi terdahulu, bukan terbitan aktif.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kendali dokumen, bukan keputusan bisnis PDM enterprise sebagaimana Buku 69.</p>
<h4>Keterkaitan</h4><p>Catatan revisi yang utuh membantu menentukan versi pada prosedur pemulihan subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas aktif dengan cadangan lama tanpa pemeriksaan status dapat menerbitkan revisi keliru.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents; ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>

<details><summary><h3>E. Prosedur Pemulihan Berkas Gambar setelah Kehilangan Data</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memandu respons dasar saat berkas teknik hilang atau tidak dapat dibuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memulihkan berkas dengan aman dan mencatat hasilnya untuk pemeriksaan berikutnya.</p>
<h4>Poin bahasan</h4><p>isolasi lokasi terdampak; penentuan versi; pemulihan terbatas; verifikasi dan pencatatan</p>
<h4>Definisi &amp; notasi</h4><p>Pemulihan adalah pengembalian data dari salinan yang tersedia. Titik pemulihan mengacu pada waktu cadangan yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Hentikan perubahan pada lokasi terdampak; pilih cadangan yang sesuai; pulihkan ke lokasi sementara; verifikasi nomor, revisi, dan keterbukaan sebelum mengganti berkas kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Model BR-440 hilang setelah sinkronisasi pukul 16.20; pulihkan cadangan 15.00 ke folder uji, lalu catat selisih waktu dan status berkas.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mencakup respons forensik atau keputusan pemulihan bisnis lintas perusahaan.</p>
<h4>Keterkaitan</h4><p>Langkah ini menggunakan kebijakan subbab A dan catatan revisi subbab D.</p>
<h4>Kesalahan umum</h4><p>Memulihkan langsung di atas lokasi terdampak dapat menghilangkan bukti atau salinan yang masih berguna.</p>
<p><strong>Sumber:</strong> Stark (2020), Product Lifecycle Management (Volume 1), 4th ed., Springer.</p>
</details>

<details><summary><h3>F. Uji Pemulihan dan Bukti Cadangan dalam Rekaman PDM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan uji pemulihan berkala dan pencatatan bukti dalam pengelolaan dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan cadangan dapat dipakai dan hasil uji dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>sampel uji; log pemulihan; pemeriksaan revisi; tindakan koreksi</p>
<h4>Definisi &amp; notasi</h4><p>Uji pemulihan adalah simulasi pengembalian sampel dari cadangan. Log mencatat waktu, berkas, hasil, dan pemeriksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih sampel; pulihkan ke lokasi uji; verifikasi checksum dan metadata; simpan log serta tindak lanjut. Kriteria lulus: berkas terbuka dan identitasnya cocok dengan catatan PDM.</p>
<h4>Contoh &amp; latihan</h4><p>Uji berkas LT-860 revisi D berukuran 42 MB; latih mencatat tanggal, checksum, hasil buka, dan nama pemeriksa dalam rekaman uji.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi bukti pada kendali dokumen, bukan rancangan PDM enterprise atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Log uji melengkapi prosedur pemulihan subbab E dan kebijakan cadangan subbab A.</p>
<h4>Kesalahan umum</h4><p>Mencatat bahwa cadangan berhasil dibuat tanpa menguji pemulihan tidak membuktikan berkas dapat digunakan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management (Volume 1), 4th ed., Springer.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Mengirim Revisi Lama ke Bengkel dan Pencegahannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian revisi dan paket data agar bengkel hanya menerima dokumen yang berlaku.</p>

<details><summary><h3>A. Status Efektif Revisi pada Daftar Dokumen</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah memastikan daftar dokumen menunjukkan revisi yang sah untuk pekerjaan tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan satu sumber kebenaran untuk status revisi sebelum dokumen diterbitkan.</p>
<h4>Poin bahasan</h4><p>kode dan revisi; status draf atau rilis; tanggal berlaku; daftar dokumen terotorisasi</p>
<h4>Definisi &amp; notasi</h4><p>Revisi efektif ialah revisi berstatus rilis yang berlaku pada tanggal dan lingkup kerja tertentu. Notasi: Rn = tingkat revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kode dokumen; cocokkan Rn dengan daftar induk; pastikan status rilis dan tanggal berlaku; verifikasi tanda persetujuan sebelum kirim.</p>
<h4>Contoh &amp; latihan</h4><p>Daftar induk menetapkan DW-4107 R03 berlaku 14 Mei, sedangkan R02 ditarik. Latihan: tandai revisi yang boleh dipakai untuk pekerjaan 16 Mei.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pemeriksaan status dokumen, bukan aturan desain Buku 22/23 atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Status efektif menjadi masukan bagi pemeriksaan paket pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap nomor revisi tertinggi otomatis sah tanpa memeriksa status dan tanggal berlaku.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ASME Y14.35:2014.</p>
</details>

<details><summary><h3>B. Paket Terbit dan Daftar Isi Pengiriman</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah mengunci isi paket sebelum file diserahkan ke bengkel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah file tertinggal, tertukar, atau tercampur antara revisi saat penerbitan.</p>
<h4>Poin bahasan</h4><p>manifest paket; nama file konsisten; jumlah berkas; identitas penerima</p>
<h4>Definisi &amp; notasi</h4><p>Manifest ialah daftar terkendali berisi kode, revisi, nama file, dan status tiap berkas. N adalah jumlah berkas yang direncanakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat manifest; ekspor berkas dari sumber rilis; cocokkan jumlah aktual dengan N; verifikasi revisi dan buka berkas sampel sebelum kirim.</p>
<h4>Contoh &amp; latihan</h4><p>Paket JOB-628 berisi 6 berkas, tetapi manifest mencatat 7; pengiriman ditahan. Latihan: susun pemeriksaan untuk paket 4 lembar PDF dan 2 model STEP.</p>
<h4>Batas Cakupan</h4><p>Manifest paket bukan rancangan struktur PDM enterprise Buku 69 maupun spesifikasi desain Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Manifest yang benar memudahkan verifikasi format pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengirim folder tanpa manifest sehingga bengkel tidak dapat memastikan kelengkapan paket.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ISO 7200:2004.</p>
</details>

<details><summary><h3>C. Konsistensi Revisi antara PDF dan Model STEP</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menyamakan identitas revisi pada gambar dan model pertukaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah bengkel membuat komponen dari model yang berbeda revisi dengan gambar rilis.</p>
<h4>Poin bahasan</h4><p>atribut model; blok judul; nomor komponen; format netral; pemeriksaan silang</p>
<h4>Definisi &amp; notasi</h4><p>Pasangan konsisten memiliki kode komponen dan revisi sama pada PDF serta STEP. ΔR menyatakan selisih tingkat revisi pasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kode; bandingkan revisi pada metadata dan blok judul; pastikan ΔR = 0; buka model dan PDF untuk memastikan keduanya terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>PDF BR-225 R05 dipasangkan dengan STEP BR-225 R04, maka ΔR ≠ 0 dan paket ditolak. Latihan: periksa pasangan C-19 R02 dalam dua format.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa pertukaran data, bukan validasi toleransi desain Buku 22/23 atau arsitektur PDM Buku 69.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan pasangan melengkapi kontrol manifest pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap nama file yang sama membuktikan isi model dan gambar memiliki revisi serupa.</p>
<p><strong>Sumber:</strong> ISO 10303-242:2022; ISO 14739-1:2014; ISO 7200:2004.</p>
</details>

<details><summary><h3>D. Penarikan Revisi Usang dari Titik Kerja</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menarik salinan lama yang sudah telanjur tersedia di bengkel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghentikan penggunaan revisi usang pada mesin, papan kerja, dan folder lokal.</p>
<h4>Poin bahasan</h4><p>pemberitahuan perubahan; daftar penerima; karantina salinan; bukti pemusnahan atau penarikan</p>
<h4>Definisi &amp; notasi</h4><p>Salinan terkendali ialah salinan yang penerima dan statusnya dapat ditelusuri. Ttarik ialah batas waktu penarikan yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi penerima R01; kirim pemberitahuan R02; minta konfirmasi penarikan sebelum Ttarik; catat salinan yang dikarantina dan verifikasi di titik kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rakitan AX-72, R01 ditarik dalam 2 jam setelah R02 rilis; operator mengarantina 3 cetakan. Latihan: buat daftar bukti penarikan untuk dua stasiun kerja.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini mengatur salinan operasional, bukan keputusan produksi Buku 69 atau isi teknis Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Bukti penarikan menjadi dasar penutupan insiden pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Mengirim revisi baru tanpa memberi instruksi jelas untuk menghentikan penggunaan revisi lama.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014; ISO 11442:2006.</p>
</details>

<details><summary><h3>E. Kendali Nama Berkas dan Metadata Revisi</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah mencegah identitas revisi hilang ketika file disalin atau diubah nama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga keterlacakan dokumen melalui nama berkas dan metadata yang selaras.</p>
<h4>Poin bahasan</h4><p>pola nama; atribut revisi; larangan nama ambigu; pemeriksaan metadata</p>
<h4>Definisi &amp; notasi</h4><p>Pola nama adalah susunan tetap kode, revisi, dan ekstensi. Contoh notasi: KODE_Rnn.ext.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan pola; cocokkan nama dengan metadata; tolak nama seperti final-terbaru; uji berkas hasil ekspor terhadap daftar rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Nama yang diterima: HX301_R07.pdf; “HX301_final2.pdf” ditolak karena revisi tak terbaca. Latihan: ubah nama berkas model P-88 revisi 11 ke pola terkendali.</p>
<h4>Batas Cakupan</h4><p>Aturan ini mengendalikan identifikasi berkas, bukan pengembangan skema PDM enterprise Buku 69 atau desain Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Metadata yang konsisten mendukung pengarsipan paket pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan nama file saja tanpa mencocokkan atribut revisi di dalam dokumen.</p>
<p><strong>Sumber:</strong> ISO 7200:2004; ISO 11442:2006.</p>
</details>

<details><summary><h3>F. Arsip Paket Rilis dan Bukti Penerimaan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menyimpan paket yang benar-benar diterima bengkel beserta bukti serah terima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memungkinkan rekonstruksi paket yang dikirim saat terjadi sengketa atau kesalahan produksi.</p>
<h4>Poin bahasan</h4><p>salinan rilis; tanggal dan penerima; bukti penerimaan; format arsip</p>
<h4>Definisi &amp; notasi</h4><p>Arsip rilis ialah rekaman paket beserta manifest dan konfirmasi penerima. tKirim adalah waktu paket diserahkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan paket final; sertakan manifest; rekam tKirim dan penerima; pastikan arsip dapat dibuka serta isinya cocok dengan bukti penerimaan.</p>
<h4>Contoh &amp; latihan</h4><p>Paket PR-903 dikirim 08.40 kepada bengkel B-4 dan diterima 08.47; arsip memuat 5 PDF dan konfirmasi. Latihan: tentukan rekaman minimum untuk paket 9 berkas.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas arsip transaksi dokumen, bukan kebijakan retensi bisnis Buku 69 atau isi desain Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Arsip menjadi bukti untuk analisis dan tindakan koreksi pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Menyimpan berkas sumber terbaru, bukan salinan persis yang dikirim kepada bengkel.</p>
<p><strong>Sumber:</strong> ISO 19005-4:2020; ISO 11442:2006.</p>
</details>

<details><summary><h3>G. Tanggap Insiden dan Pencegahan Pengiriman Ulang</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menangani pengiriman revisi lama dan mencegah kejadian serupa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membatasi dampak kesalahan, mengidentifikasi penyebab, dan memverifikasi tindakan koreksi.</p>
<h4>Poin bahasan</h4><p>hentikan pekerjaan; identifikasi lot terdampak; analisis jalur file; uji tindakan koreksi</p>
<h4>Definisi &amp; notasi</h4><p>Insiden revisi ialah penggunaan atau pengiriman dokumen yang tidak efektif. Tanggap awal adalah waktu dari deteksi sampai instruksi penghentian.</p>
<h4>Rumus &amp; prosedur</h4><p>Hentikan pekerjaan; cocokkan dokumen dan produk terdampak; telusuri jalur pengiriman; terapkan koreksi dan uji bahwa paket berikutnya hanya memuat revisi rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Kesalahan mengirim VN-08 R06, bukan R07, terdeteksi setelah 12 menit; bengkel menahan 4 unit. Latihan: susun urutan tindakan untuk insiden serupa pada dokumen las.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menangani koreksi pengiriman, bukan keputusan penerimaan bisnis Buku 69 atau evaluasi desain Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Analisis insiden menggunakan bukti penarikan pada subbab D dan arsip pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Memperbaiki file tanpa menghentikan pekerjaan dan menelusuri salinan yang telah diterima.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014; Stark, 2020, <em>Product Lifecycle Management</em>, edisi ke-4.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Paket Rilis Produksi: Isi, Daftar Periksa, dan Tanda Tangan Persetujuan Administrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan isi, pemeriksaan, dan persetujuan administratif paket rilis produksi.</p>
<details><summary><h3>A. Manifest Paket Rilis dan Identitas Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pencatatan berkas rilis agar identitas dan revisinya dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin setiap berkas dalam paket memiliki identitas, revisi, format, dan status yang jelas.</p>
<h4>Poin bahasan</h4><p>Nomor dokumen; revisi berlaku; format netral dan asli; manifest serta checksum</p>
<h4>Definisi &amp; notasi</h4><p>Manifest adalah daftar terkendali isi paket. Notasi <code>R</code> menyatakan revisi dan <code>H</code> menyatakan nilai hash berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nomor, revisi, nama berkas, format, ukuran, dan hash; cocokkan dengan rekaman PDM; verifikasi hash setelah ekspor; terima bila seluruh berkas cocok dengan manifest.</p>
<h4>Contoh &amp; latihan</h4><p>Manifest <code>PR-410</code> mencatat <code>DR-410-02</code>, revisi C, STEP AP242, 18,4 MB; latihan: validasi hash berkas setelah pemindahan ke repositori rilis.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur manifest, bukan skema pertukaran rinci pada Buku 22/23 atau tata kelola PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Manifest menjadi dasar pemeriksaan teknis pada subbab B dan pengarsipan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan nama berkas tanpa revisi membuat berkas lama mudah tertukar dengan keluaran resmi.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ISO 10303-242 (2022).</p>
</details>
<details><summary><h3>B. Verifikasi Berkas Netral dan PDF Rilis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan kesesuaian berkas pertukaran sebelum paket disetujui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan berkas netral dan visualisasi rilis dapat dibuka serta sesuai dengan data terkendali.</p>
<h4>Poin bahasan</h4><p>Validasi STEP; pemeriksaan geometri; keterbacaan PDF; kecocokan metadata</p>
<h4>Definisi &amp; notasi</h4><p>Berkas netral memindahkan representasi produk lintas sistem. AP242 adalah skema STEP untuk pertukaran data produk, termasuk model 3D terkelola.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa versi skema; buka berkas pada penampil independen; bandingkan jumlah komponen dan dimensi acuan; cocokkan nomor serta revisi pada PDF; lulus bila tidak ada selisih kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Model <code>ASM-725</code> memiliki 42 komponen dan jarak sumbu 126,0 mm; hasil impor menunjukkan 41 komponen, sehingga rilis ditahan. Latihan: buat catatan selisih impor.</p>
<h4>Batas Cakupan</h4><p>Validasi format dibatasi pada keluaran paket, bukan pemodelan CAD Buku 22/23 atau keputusan arsitektur PDM Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil verifikasi berkas menjadi bukti untuk daftar periksa pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap berkas berhasil diekspor sebagai bukti bahwa geometri dan metadata telah benar.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); ISO 19005-4 (2020); ISO 14739-1 (2014).</p>
</details>
<details><summary><h3>C. Daftar Periksa Kelengkapan dan Kriteria Tahan Rilis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan pemeriksaan berbasis bukti sebelum paket bergerak ke persetujuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah paket yang tidak lengkap atau memiliki ketidaksesuaian terbuka diteruskan untuk rilis.</p>
<h4>Poin bahasan</h4><p>Gambar dan model; daftar komponen; spesifikasi terkait; status ketidaksesuaian</p>
<h4>Definisi &amp; notasi</h4><p>Butir wajib adalah keluaran yang disyaratkan untuk jenis rilis tertentu. Rasio kelengkapan <code>K = n_lulus / n_wajib × 100%</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan butir wajib; tautkan setiap butir ke bukti; hitung K; tahan rilis jika K kurang dari 100% atau ada ketidaksesuaian kritis terbuka.</p>
<h4>Contoh &amp; latihan</h4><p>Paket <code>RL-208</code> memiliki 11 dari 12 butir lulus, sehingga K = 91,7%; sertifikat material belum ada. Latihan: identifikasi pemilik dan bukti penutup butir tersebut.</p>
<h4>Batas Cakupan</h4><p>Daftar ini mengendalikan kelengkapan dokumentasi, bukan persetujuan desain Buku 22/23 maupun keputusan bisnis PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Butir yang lulus menjadi dasar pencatatan persetujuan administratif pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menandai butir selesai tanpa menunjuk bukti yang dapat diperiksa ulang.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); Stark (2020).</p>
</details>
<details><summary><h3>D. Alur Tanda Tangan dan Rekaman Persetujuan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan rekaman persetujuan administratif yang mengikat paket pada revisi tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merekam pihak, waktu, cakupan, dan status persetujuan secara dapat telusur.</p>
<h4>Poin bahasan</h4><p>Pembuat paket; pemeriksa dokumen; pejabat berwenang; identitas revisi yang disetujui</p>
<h4>Definisi &amp; notasi</h4><p>Tanda tangan persetujuan adalah rekaman otorisasi, bukan pengganti verifikasi teknis. Status dapat berupa <code>Menunggu</code>, <code>Disetujui</code>, atau <code>Ditolak</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci manifest; catat peran dan identitas penanda tangan; rekam waktu serta keputusan; terbitkan hanya jika semua peran wajib menyetujui manifest yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Rilis <code>ECN-583</code> revisi F disetujui pemeriksa pada 14.20 UTC, tetapi kolom pengendali dokumen kosong; latihan: tentukan status paket dan rekaman yang harus dilengkapi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas otorisasi administrasi, bukan keputusan kelayakan desain Buku 22/23 atau matriks kewenangan enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Persetujuan yang lengkap mengizinkan pengarsipan paket sesuai subbab E.</p>
<h4>Kesalahan umum</h4><p>Menerima tanda tangan tanpa mengikatnya pada revisi dan manifest tertentu.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ISO 7200 (2004).</p>
</details>
<details><summary><h3>E. Pengarsipan Paket dan Bukti Ketertelusuran</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan pengemasan arsip rilis agar dapat ditemukan dan diverifikasi kemudian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga paket terbit tetap utuh, terbaca, dan tertaut ke rekaman persetujuannya.</p>
<h4>Poin bahasan</h4><p>Repositori terkendali; indeks paket; format arsip; uji pengambilan kembali</p>
<h4>Definisi &amp; notasi</h4><p>Arsip rilis adalah salinan terkunci dari berkas dan bukti persetujuan. Retensi <code>T</code> mengikuti kebijakan organisasi dan persyaratan kontrak yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan paket dan manifest; tetapkan akses baca serta pemilik; uji buka berkas dan cocokkan hash; catat lokasi serta hasil uji; arsip diterima bila seluruh berkas dapat diverifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Paket <code>LOT-091</code> berukuran 640 MB disimpan dengan PDF/A-4e; uji tiga berkas sampel berhasil. Latihan: susun indeks yang memetakan nomor dokumen ke lokasi arsip.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur arsip paket rilis, bukan rancangan kebijakan retensi Buku 69 atau isi teknis gambar Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Arsip menutup alur dari manifest subbab A hingga persetujuan subbab D.</p>
<h4>Kesalahan umum</h4><p>Menyimpan hanya tautan ke ruang kerja yang masih dapat berubah, bukan salinan rilis terkunci.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020); ISO 19005-1 (2005); ISO 11442 (2006).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Hubungan Administrasi Perubahan dengan Gerbang Keputusan Buku 69</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kendali revisi dan pertukaran data teknik dengan bukti yang diperlukan pada gerbang keputusan Buku 69.</p>

<details><summary><h3>A. Paket Perubahan AP242 untuk Gerbang Keputusan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ialah kelengkapan paket model AP242 sebelum perubahan diajukan ke gerbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan model dan metadata perubahan dapat ditelusuri serta diperiksa sebelum keputusan.</p>
<h4>Poin bahasan</h4><p>identitas model; revisi sumber dan tujuan; relasi berkas; bukti validasi</p>
<h4>Definisi &amp; notasi</h4><p>Paket perubahan memuat model, metadata, dan catatan perubahan; ΔR menandai perpindahan revisi. AP242 mendukung pertukaran data produk terkelola.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nomor dokumen dan revisi; ekspor AP242; periksa identitas serta kelengkapan entitas; cocokkan hasil impor dengan sumber. Lulus bila identitas, revisi, dan pemeriksaan skema sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Model BRK-410 berubah dari C ke D; lubang Ø12 mm dipindah 3 mm. Latihan: periksa apakah paket memuat model D, ringkasan perubahan, dan hasil validasi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pertukaran model, bukan evaluasi desain Buku 22/23 atau persetujuan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Paket ini menjadi masukan pemeriksaan revisi pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengirim geometri tanpa identitas revisi membuat keputusan tidak dapat ditautkan ke konfigurasi yang tepat.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022).</p>
</details>

<details><summary><h3>B. Jejak Revisi Dokumen pada Catatan Perubahan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ialah konsistensi nomor revisi, status, dan riwayat dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga agar alasan dan dampak perubahan dapat ditelusuri dari dokumen terkendali.</p>
<h4>Poin bahasan</h4><p>kode revisi; uraian perubahan; tanggal berlaku; relasi dokumen terdampak</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah identitas keadaan dokumen yang dikendalikan; CR adalah permintaan perubahan. Riwayat harus membedakan dokumen usulan dan dokumen berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan CR; identifikasi dokumen terdampak; tetapkan revisi tujuan; catat alasan dan tanggal; verifikasi silang daftar perubahan dengan berkas terbit. Kriteria lulus: tidak ada revisi yatim atau konflik status.</p>
<h4>Contoh &amp; latihan</h4><p>DWG-208 revisi 07 menjadi 08 karena toleransi alur berubah dari ±0,20 mm menjadi ±0,15 mm. Latihan: susun satu baris riwayat yang mencantumkan CR dan dokumen terkait.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur administrasi dokumen, bukan penentuan kelayakan teknis Buku 22/23 atau pilihan investasi Buku 69.</p>
<h4>Keterkaitan</h4><p>Jejak revisi menyediakan bukti yang diringkas dalam paket keputusan subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengubah berkas tanpa memperbarui riwayat menyebabkan salinan terkendali dan catatan keputusan berbeda.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014); ISO 11442 (2006).</p>
</details>

<details><summary><h3>C. Distribusi PDF Teknik sebagai Bukti Terkendali</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ialah penerbitan PDF teknik yang konsisten dengan sumber dan status revisinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin berkas visual yang ditinjau pada gerbang dapat diidentifikasi dan diperiksa.</p>
<h4>Poin bahasan</h4><p>format arsip; sumber penerbitan; metadata revisi; pemeriksaan tampilan</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A-4e adalah format untuk pelestarian dokumen teknik; checksum mengidentifikasi isi berkas. Status terbit harus selaras dengan rekaman PDM.</p>
<h4>Rumus &amp; prosedur</h4><p>Terbitkan PDF dari sumber terkendali; sematkan identitas dokumen dan revisi; periksa font, lapisan, serta tampilan; rekam checksum dan tautkan ke CR. Lulus bila berkas terbuka dan metadata cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Spesifikasi SP-77 revisi 2 diterbitkan sebagai PDF/A-4e, 18 halaman, checksum SHA-256 direkam. Latihan: bandingkan revisi pada halaman judul dengan rekaman PDM.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas representasi dokumen, bukan analisis teknis Buku 22/23 atau keputusan komersial Buku 69.</p>
<h4>Keterkaitan</h4><p>Berkas terkendali melengkapi model pertukaran pada subbab A dan bukti gerbang pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap PDF hasil ekspor sebagai sumber utama tanpa mengaitkannya ke dokumen PDM menimbulkan ambiguitas.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020); ISO 11442 (2006).</p>
</details>

<details><summary><h3>D. Data Blok Judul sebagai Kunci Identitas Gerbang</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ialah penggunaan medan blok judul untuk mencocokkan berkas dengan rekaman perubahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi risiko keputusan merujuk pada dokumen atau revisi yang keliru.</p>
<h4>Poin bahasan</h4><p>nomor dokumen; judul; revisi; tanggal dan pihak penerbit</p>
<h4>Definisi &amp; notasi</h4><p>Medan blok judul mengidentifikasi dokumen pada lembar gambar; kunci identitas K dapat dinyatakan sebagai nomor dokumen + revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil K dari PDM; baca K pada berkas; cocokkan judul dan tanggal; tahan berkas bila ada selisih. Verifikasi lulus jika seluruh medan wajib sesuai rekaman terkendali.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar VAL-19 revisi F bertanggal 2025-02-14 tercatat dalam CR-615. Latihan: temukan perbedaan bila blok judul pada lembar 2 masih menunjukkan revisi E.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas identifikasi dokumen, bukan perhitungan desain Buku 22/23 atau kriteria keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Kunci identitas ini mendukung pemeriksaan konsistensi pada subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan nama berkas saja tidak cukup karena nama dapat berubah tanpa mengubah identitas terkendali.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 11442 (2006).</p>
</details>

<details><summary><h3>E. Matriks Bukti Perubahan untuk Gerbang Buku 69</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ialah pemetaan bukti administrasi perubahan ke pemeriksaan gerbang keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan dasar telusur agar pengambil keputusan menilai paket yang lengkap dan berstatus jelas.</p>
<h4>Poin bahasan</h4><p>CR dan alasan; dokumen terdampak; status verifikasi; keputusan serta tindak lanjut</p>
<h4>Definisi &amp; notasi</h4><p>Matriks bukti menghubungkan klaim perubahan dengan dokumen pendukung dan statusnya; Gk menyatakan gerbang ke-k, bukan hasil teknis desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan klaim perubahan; tautkan setiap klaim ke bukti; tandai status verifikasi; kirim matriks ke Gk. Kriteria siap: seluruh klaim wajib memiliki bukti, pemilik, dan status.</p>
<h4>Contoh &amp; latihan</h4><p>CR-902 mengganti seal pompa; matriks memuat model revisi H, lembar inspeksi 6 baris, dan status uji bocor pada 4 bar. Latihan: tandai bukti yang belum cukup untuk diajukan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menata bukti administratif, bukan menggantikan penilaian teknis Buku 22/23 atau kewenangan keputusan Buku 69.</p>
<h4>Keterkaitan</h4><p>Matriks menggabungkan jejak revisi subbab B dan paket pertukaran subbab A.</p>
<h4>Kesalahan umum</h4><p>Mencatat status “disetujui” tanpa menunjuk pemeriksa dan bukti membuat keputusan sulit diaudit.</p>
<p><strong>Sumber:</strong> Stark (2020); ISO 11442 (2006).</p>
</details>

<details><summary><h3>F. Model 3D PDF dan Arsip Keputusan yang Dapat Ditelusuri</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ialah mempertahankan keterkaitan antara representasi 3D, dokumen, dan catatan keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan berkas visual 3D yang disimpan tetap terkait dengan revisi dan keputusan yang melandasinya.</p>
<h4>Poin bahasan</h4><p>PRC dan 3D PDF; identitas revisi; lampiran keputusan; akses arsip</p>
<h4>Definisi &amp; notasi</h4><p>PRC ialah format representasi kompak untuk data 3D; 3D PDF dapat memuat representasi tersebut. ID keputusan menghubungkan arsip ke gerbang terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor representasi dari model terkendali; sematkan ID dokumen dan revisi; tautkan ke catatan gerbang; uji pembukaan dan identitas model. Lulus bila tautan, revisi, dan isi visual terkonfirmasi.</p>
<h4>Contoh &amp; latihan</h4><p>Perumahan sensor SNS-31 revisi B disimpan sebagai 3D PDF 7,8 MB, tertaut ke keputusan G3-118. Latihan: telusuri ID tersebut ke rekaman PDM dan pastikan revisi cocok.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur keterlacakan arsip, bukan fungsi PDM enterprise Buku 69 atau keputusan desain Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Arsip menutup siklus bukti yang dibentuk pada subbab A dan dirangkum pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Memisahkan 3D PDF dari ID keputusan dan revisi membuat arsip sulit diverifikasi di kemudian hari.</p>
<p><strong>Sumber:</strong> ISO 14739-1 (2014); Stark (2020).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Studi Penutup: Alur Satu Perubahan Ukuran Flensa dari ECR sampai Rilis Ulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri satu perubahan dimensi flensa melalui rekaman, pertukaran, pemeriksaan, dan rilis ulang data teknik.</p>
<details><summary><h3>A. ECR dan Identitas Perubahan pada PDM</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pembentukan permintaan perubahan yang tertaut ke objek data terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merekam alasan dan lingkup perubahan flensa sebelum pekerjaan desain dimulai.</p>
<h4>Poin bahasan</h4><p>nomor ECR unik; objek terdampak; alasan teknis; keterlacakan pemohon</p>
<h4>Definisi &amp; notasi</h4><p>ECR adalah permintaan perubahan rekayasa; ID menunjuk rekaman PDM yang tidak boleh ambigu.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat ECR, tautkan nomor komponen dan revisi aktif, uraikan kondisi awal serta usulan, lalu periksa kelengkapan sebelum diteruskan.</p>
<h4>Contoh &amp; latihan</h4><p>ECR-26-041 mengusulkan diameter luar flensa 120 mm menjadi 126 mm pada komponen FL-204 Rev B. Latihan: catat alasan, pemohon, dan dokumen terdampak.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas rekaman teknis, bukan persetujuan bisnis Buku 69 atau konfigurasi PDM enterprise.</p>
<h4>Keterkaitan</h4><p>ECR menjadi masukan bagi pemeriksaan dampak pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengubah berkas desain tanpa menautkannya ke ECR membuat asal-usul perubahan tidak terlacak.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), <em>Technical product documentation - Document management</em>; Stark (2020), <em>Product Lifecycle Management</em>, edisi ke-4.</p>
</details>
<details><summary><h3>B. Analisis Dampak Revisi dan Baseline Dokumen</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penetapan berkas, daftar komponen, dan revisi yang terkena perubahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan baseline terkendali yang menjadi titik awal perubahan.</p>
<h4>Poin bahasan</h4><p>daftar dokumen terdampak; relasi komponen; revisi aktif; salinan referensi</p>
<h4>Definisi &amp; notasi</h4><p>Baseline adalah kumpulan identitas dan revisi yang dipakai sebagai acuan. Relasi induk-anak menunjukkan keterkaitan rakitan dan komponennya.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil struktur produk aktif, telusuri komponen FL-204, catat gambar dan model terkait, lalu cocokkan setiap revisi dengan rekaman PDM.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rakitan AX-80 Rev D, baseline mencatat FL-204 Rev B dan gambar DWG-204 Rev C. Latihan: susun daftar dua dokumen terdampak dan revisinya.</p>
<h4>Batas Cakupan</h4><p>Uraian tidak menetapkan struktur PDM enterprise Buku 69 maupun kebijakan pertukaran Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Baseline ini menjadi masukan pemodelan dan ekspor pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap revisi komponen dan revisi gambar selalu sama dapat menyebabkan acuan keliru.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ISO 7200 (2004), <em>Data fields in title blocks and document headers</em>.</p>
</details>
<details><summary><h3>C. Pembaruan Model dan Pertukaran STEP AP242</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perubahan geometri dan paket pertukaran model yang dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan model hasil perubahan mewakili dimensi yang disetujui untuk ditinjau.</p>
<h4>Poin bahasan</h4><p>parameter model; satuan; ekspor AP242; identitas berkas</p>
<h4>Definisi &amp; notasi</h4><p>AP242 adalah skema STEP untuk pertukaran data rekayasa berbasis model. OD menyatakan diameter luar dalam milimeter.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah parameter OD, regenerasi model, validasi geometri dan satuan, ekspor AP242, lalu bandingkan properti ekspor dengan sumber model.</p>
<h4>Contoh &amp; latihan</h4><p>Model FL-204 mengubah OD 126 mm menjadi 132 mm; ekspor diberi nama FL-204_R1_AP242.stp. Latihan: verifikasi OD dan satuan pada berkas ekspor.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menguraikan rancangan ulang skema pertukaran Buku 22/23 atau pemodelan enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Model pertukaran ini diperiksa bersama gambar pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Ekspor dengan satuan berbeda dari model sumber dapat menghasilkan dimensi yang tampak benar tetapi bernilai salah.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022), <em>STEP AP242 Edition 3: Managed model-based 3D engineering</em>.</p>
</details>
<details><summary><h3>D. Pembaruan Gambar, Toleransi, dan Identitas Lembar</h3></summary>
<p><strong>Catatan:</strong> Fokus pada konsistensi dimensi gambar, toleransi, dan kolom identifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan perubahan ukuran secara jelas pada dokumen gambar terkendali.</p>
<h4>Poin bahasan</h4><p>dimensi nominal; toleransi; blok judul; penandaan revisi</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi 148 ±0,2 mm menetapkan batas 147,8 sampai 148,2 mm. Blok judul memuat identitas dokumen dan revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbarui dimensi, periksa toleransi dan satuan, cocokkan nomor serta revisi dengan PDM, lalu tinjau keterbacaan dan konsistensi terhadap model.</p>
<h4>Contoh &amp; latihan</h4><p>DWG-517 Rev F mengubah jarak lingkar baut menjadi 148 ±0,2 mm. Latihan: hitung batas bawah dan atas, lalu periksa blok judul.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas standar desain flensa atau tata kelola pertukaran data pada Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Gambar dan model yang konsisten menjadi paket untuk verifikasi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Memperbarui geometri tanpa memperbarui dimensi dan riwayat revisi membuat gambar tidak dapat diandalkan.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ASME Y14.35 (2014), <em>Revision of Engineering Drawings and Associated Documents</em>.</p>
</details>
<details><summary><h3>E. Verifikasi Paket PDF/A dan Model 3D</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeriksaan keterbacaan dan kesesuaian paket untuk peninjauan teknis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan berkas rilis dapat dibuka dan isinya sesuai dengan dokumen terkendali.</p>
<h4>Poin bahasan</h4><p>PDF/A; visualisasi 3D; metadata; pemeriksaan silang</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A-4e mendukung konten teknik dalam format arsip. PRC adalah format representasi 3D yang dapat digunakan dalam PDF 3D.</p>
<h4>Rumus &amp; prosedur</h4><p>Hasilkan PDF, periksa validitas format dan metadata, cocokkan tampilan dengan gambar terkendali, lalu verifikasi model tertanam bila digunakan.</p>
<h4>Contoh &amp; latihan</h4><p>Paket RV-08 memuat PDF/A-4e untuk DWG-517 Rev F dan tampilan PRC; OD tertera 132 mm. Latihan: periksa revisi pada PDF dan nilai OD pada tampilan.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan kebijakan arsip enterprise Buku 69 atau spesifikasi pertukaran umum Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Hasil verifikasi mendukung persetujuan formal pada subbab F.</p>
<h4>Kesalahan umum</h4><p>PDF yang terlihat benar belum membuktikan bahwa metadata dan model tertanam sesuai revisi.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), <em>PDF/A-4e for Engineering</em>; ISO 14739-1 (2014), <em>3D use of Product Representation Compact (PRC) format</em>.</p>
</details>
<details><summary><h3>F. Persetujuan ECR dan Pembentukan Rilis</h3></summary>
<p><strong>Catatan:</strong> Fokus pada bukti pemeriksaan dan pengendalian status sebelum distribusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah paket yang telah diverifikasi menjadi rilis terkendali.</p>
<h4>Poin bahasan</h4><p>rekaman persetujuan; status dokumen; daftar rilis; penguncian berkas</p>
<h4>Definisi &amp; notasi</h4><p>Rilis adalah status dokumen yang disahkan untuk penggunaan terkendali. Revisi baru harus dapat dibedakan dari revisi terdahulu.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi bukti pemeriksaan, catat persetujuan sesuai prosedur, tetapkan revisi dan status, lalu bekukan paket serta daftar berkas rilis.</p>
<h4>Contoh &amp; latihan</h4><p>ECR-26-052 disetujui untuk FL-611 Rev C; paket berisi gambar DOC-611 Rev D dan model STEP. Latihan: buat daftar berkas beserta status rilisnya.</p>
<h4>Batas Cakupan</h4><p>Alur ini tidak menggantikan keputusan bisnis Buku 69 atau pengaturan hak akses PDM enterprise.</p>
<h4>Keterkaitan</h4><p>Rilis terkendali menjadi sumber pembaruan distribusi pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Mendistribusikan berkas sebelum status dan revisinya ditetapkan berisiko memakai data yang belum disahkan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ASME Y14.35 (2014); Stark (2020).</p>
</details>
<details><summary><h3>G. Rilis Ulang, Penarikan Salinan, dan Jejak Audit</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggantian paket lama dan keterlacakan rilis baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin pengguna menerima revisi terbaru dan riwayat perubahan tetap dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>pemberitahuan distribusi; penarikan salinan; tautan revisi; jejak audit</p>
<h4>Definisi &amp; notasi</h4><p>Rilis ulang menggantikan paket terdahulu dengan revisi yang lebih baru. Jejak audit merekam tindakan dan waktu pada rekaman perubahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Terbitkan paket baru, beri tahu penerima, tandai salinan lama tidak berlaku, catat bukti penggantian, lalu pastikan tautan ECR dan revisi tetap utuh.</p>
<h4>Contoh &amp; latihan</h4><p>FL-730 Rev A digantikan Rev B setelah diameter bore berubah dari 42 mm menjadi 45 mm; pemberitahuan RN-730-02 dikirim kepada 6 penerima. Latihan: catat penerimaan dan status salinan lama.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan kebijakan distribusi enterprise Buku 69 atau format pertukaran khusus Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Alur ECR sampai rilis ulang merangkum keterkaitan subbab A sampai F.</p>
<h4>Kesalahan umum</h4><p>Mengirim revisi baru tanpa menandai salinan lama dapat membuat dua versi dipakai bersamaan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ASME Y14.35 (2014); Stark (2020).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Format Netral untuk Pemasok Luar dan Pemeriksaan Hasil Konversinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan format netral, pemetaan data, dan pemeriksaan berkas teknik dari pemasok luar.</p>
<details><summary><h3>A. Menetapkan Profil Pertukaran STEP AP242</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada penetapan isi dan persyaratan berkas STEP sebelum pertukaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan profil AP242 yang sesuai dengan kebutuhan geometri, struktur produk, dan informasi teknik.</p>
<h4>Poin bahasan</h4><p>geometri 3D; struktur rakitan; PMI; unit dan sistem koordinat</p>
<h4>Definisi &amp; notasi</h4><p>STEP AP242 adalah skema pertukaran data produk berbasis ISO 10303-242. PMI berarti informasi manufaktur produk yang ditanamkan pada model.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat versi skema, unit, dan ruang lingkup data; sepakati fitur yang wajib dipertahankan; ekspor berkas; verifikasi kelengkapan struktur dan PMI. Lulus bila semua persyaratan profil terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Pemasok mengirim rakitan BRK-410 dalam milimeter dengan 18 komponen dan 6 anotasi PMI. Latihan: susun daftar periksa penerimaan untuk satu rakitan serupa.</p>
<h4>Batas Cakupan</h4><p>Bab ini membatasi pembahasan pada pertukaran berkas, bukan pemilihan pemasok atau keputusan bisnis dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Profil ini menjadi dasar pemetaan atribut pada Subbab B dan pemeriksaan model pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap ekstensi STEP saja menjamin kesesuaian versi skema dan kelengkapan data.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022), STEP AP242 Edition 3.</p>
</details>
<details><summary><h3>B. Memetakan Atribut Dokumen dan Data Produk</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemetaan identitas dokumen serta atribut produk antara sistem pemasok dan penerima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga keterlacakan identitas, status, dan atribut dokumen selama konversi atau pemindahan data.</p>
<h4>Poin bahasan</h4><p>nomor dokumen; judul dan bahasa; status penerbitan; satuan atribut</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan atribut menghubungkan kolom sumber dengan kolom tujuan. Kunci dokumen adalah pengenal unik yang membedakan satu rekaman dari rekaman lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel sumber-ke-tujuan; tetapkan aturan format dan nilai kosong; konversikan rekaman; bandingkan jumlah rekaman dan nilai kunci. Verifikasi lulus jika jumlah cocok dan tidak ada kunci duplikat.</p>
<h4>Contoh &amp; latihan</h4><p>Dokumen VAL-208 memuat 12 atribut; kolom pemasok “DocNo” dipetakan ke “NomorDokumen”. Latihan: petakan tiga kolom identitas dari berkas pemasok dan tandai aturan nilai kosong.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menangani pertukaran metadata dokumen, bukan rancangan skema PDM enterprise yang dibahas dalam Buku 23.</p>
<h4>Keterkaitan</h4><p>Pemetaan metadata melengkapi persyaratan format pada Subbab A dan mendukung pemeriksaan berkas pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengubah format nomor atau status tanpa mempertahankan nilai asal untuk audit.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 11442 (2006).</p>
</details>
<details><summary><h3>C. Menyiapkan PDF Teknik yang Dapat Diarsipkan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada pemeriksaan berkas PDF teknik untuk penggunaan dan penyimpanan jangka panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan berkas PDF hasil pemasok dapat dibuka, dibaca, dan memenuhi profil arsip yang disepakati.</p>
<h4>Poin bahasan</h4><p>profil PDF/A; font tertanam; lampiran teknik; keterbacaan gambar</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A adalah profil PDF untuk pelestarian dokumen elektronik. PDF/A-4e mendukung konten teknik, termasuk model 3D tertanam sesuai ketentuan profil.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi profil yang diminta; validasi berkas dengan pemeriksa PDF/A; buka pada pembaca yang disetujui; cocokkan halaman, lampiran, dan font. Terima bila validasi profil berhasil dan konten terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>PDF gambar P-771 berisi 9 halaman dan satu lampiran model PRC. Latihan: catat hasil validasi, jumlah halaman, dan keberhasilan membuka lampiran.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kepatuhan berkas, bukan kebijakan retensi arsip organisasi dalam Buku 22.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan PDF menjadi bukti penerimaan yang dicatat bersama status revisi pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyamakan berkas yang dapat dibuka dengan berkas yang sudah tervalidasi terhadap profil arsip.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020); ISO 19005-1 (2005); ISO 14739-1 (2014).</p>
</details>
<details><summary><h3>D. Memeriksa Geometri dan Isi Model Hasil Konversi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pemeriksaan teknis atas model netral dibandingkan model sumber yang disetujui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan kehilangan geometri, perubahan ukuran, atau kerusakan struktur akibat konversi.</p>
<h4>Poin bahasan</h4><p>jumlah komponen; dimensi acuan; orientasi; permukaan dan celah</p>
<h4>Definisi &amp; notasi</h4><p>Deviasi dimensi adalah selisih absolut antara ukuran hasil konversi dan ukuran acuan. Simbol ΔL menyatakan selisih panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa satuan dan sumbu; bandingkan jumlah komponen; ukur dimensi acuan; hitung ΔL = |Lhasil - Lacuan|. Terima bila ΔL ≤ toleransi yang ditetapkan dan seluruh komponen wajib hadir.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dimensi acuan 250,00 mm dan hasil 250,03 mm, ΔL = 0,03 mm; batas proyek 0,05 mm, sehingga ukuran lulus. Latihan: ukur dua dimensi lain pada model hasil konversi.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak menggantikan verifikasi desain atau keputusan pelepasan produk dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Gunakan profil pertukaran Subbab A dan catat ketidaksesuaian bersama bukti penerimaan pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Memeriksa satu ukuran saja lalu menyimpulkan seluruh geometri telah terjaga.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022).</p>
</details>
<details><summary><h3>E. Mengendalikan Revisi dan Bukti Penerimaan Berkas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pencatatan revisi sumber, hasil konversi, dan keputusan pemeriksaan berkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap hasil konversi tertaut pada revisi sumber dan rekaman pemeriksaannya.</p>
<h4>Poin bahasan</h4><p>identitas revisi; status pemeriksaan; hubungan sumber-turunan; bukti persetujuan</p>
<h4>Definisi &amp; notasi</h4><p>Revisi menunjukkan identitas perubahan dokumen menurut aturan pengendaliannya. Rekaman konversi mencatat berkas sumber, berkas keluaran, alat, tanggal, dan hasil pemeriksaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nomor dan revisi sumber; buat keluaran dengan tautan ke sumber; jalankan pemeriksaan; rekam hasil dan pemeriksa. Terima hanya jika identitas revisi cocok dan seluruh pemeriksaan wajib berstatus lulus.</p>
<h4>Contoh &amp; latihan</h4><p>DWG-560 revisi C dikonversi menjadi STEP-560-C; pemeriksaan mencatat 14 komponen dan status lulus. Latihan: buat rekaman konversi untuk revisi D dan tandai berkas revisi C sebagai superseded.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mencakup kendali revisi pada pertukaran, bukan konfigurasi atau tata kelola PDM enterprise dalam Buku 23.</p>
<h4>Keterkaitan</h4><p>Rekaman penerimaan merangkum hasil metadata Subbab B, validasi Subbab C, dan pemeriksaan model Subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas lama tanpa mencatat revisi sumber, hubungan berkas, dan hasil pemeriksaan.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014); ISO 11442 (2006).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Masa Simpan Arsip Gambar Produk yang Sudah Tidak Diproduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penetapan, pengendalian, dan verifikasi masa simpan arsip gambar setelah produk dihentikan.</p>

<details><summary><h3>A. Penetapan Pemicu Masa Simpan dalam PDM</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah merekam awal periode simpan secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan tanggal pemicu yang dapat diaudit pada rekaman PDM.</p>
<h4>Poin bahasan</h4><p>Tanggal penghentian produksi; status siklus hidup; keterkaitan nomor produk dan gambar; jejak persetujuan</p>
<h4>Definisi &amp; notasi</h4><p>Pemicu simpan, t₀, ialah tanggal resmi status produk berubah menjadi dihentikan; status tersebut harus berasal dari alur persetujuan terkendali.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat keputusan penghentian; tautkan produk ke seluruh nomor dokumen dan revisi; tetapkan t₀ dari rekaman persetujuan; verifikasi identitas serta cap waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Produk RX-41 dihentikan pada 12-03-2024, sehingga t₀ tercatat pada tanggal itu. Latihan: telusuri satu produk dan cocokkan t₀ dengan notulen persetujuannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan metadata arsip, bukan keputusan bisnis penghentian yang dibahas dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Pemicu ini menjadi dasar penghitungan periode pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tanggal unggah berkas sebagai pengganti tanggal keputusan penghentian.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>

<details><summary><h3>B. Penghitungan Tenggat dan Pemicu Perpanjangan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menghitung tenggat dengan aturan masa simpan yang terdokumentasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan tanggal tinjau atau pemusnahan yang konsisten dari t₀.</p>
<h4>Poin bahasan</h4><p>Periode simpan; kalender hari atau tahun; penangguhan pemusnahan; tanggal tinjau ulang</p>
<h4>Definisi &amp; notasi</h4><p>R ialah periode simpan yang disahkan organisasi; T ialah tenggat hitung, dengan T = t₀ + R. Ketentuan hukum dan kontrak dapat mengharuskan periode lebih panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan R menurut kebijakan berlaku; hitung T dari t₀ dengan konvensi kalender yang tercatat; periksa penahanan hukum atau kontrak; verifikasi hasil oleh pemilik arsip sebelum tindakan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk gambar DV-208, t₀ = 05-06-2021 dan R = 10 tahun, maka T = 05-06-2031, kecuali ada penahanan. Latihan: hitung T untuk berkas yang R-nya 7 tahun.</p>
<h4>Batas Cakupan</h4><p>Aturan ini mengelola tanggal arsip, bukan tafsir kewajiban hukum khusus yang dibahas dalam Buku 22 dan 23.</p>
<h4>Keterkaitan</h4><p>Tanggal hasil hitung digunakan untuk klasifikasi dan penyimpanan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap tenggat otomatis memberi izin pemusnahan tanpa pemeriksaan penahanan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>

<details><summary><h3>C. Paket Arsip dan Keterbacaan Format Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menjaga berkas gambar, model, dan konteksnya tetap dapat dibaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyimpan paket teknis yang utuh dan dapat diverifikasi sepanjang masa simpan.</p>
<h4>Poin bahasan</h4><p>PDF/A untuk representasi dokumen; STEP AP242 untuk data model; relasi gambar-model; checksum dan manifest</p>
<h4>Definisi &amp; notasi</h4><p>Paket arsip ialah berkas serta metadata yang diperlukan untuk menafsirkan dan memeriksa dokumen. Hash berfungsi mendeteksi perubahan bit, bukan membuktikan kebenaran desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor representasi tetap; sertakan berkas pertukaran dan manifest; hitung hash SHA-256 tiap berkas; uji buka dan cocokkan hash saat ingest serta pemeriksaan berkala.</p>
<h4>Contoh &amp; latihan</h4><p>Paket KX-731 memuat PDF/A-4e dan STEP AP242 berukuran 84 MB; hash manifest cocok saat ingest. Latihan: validasi satu paket dan catat berkas yang gagal dibuka.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pengemasan serta format, bukan pertukaran data operasional yang diuraikan dalam Buku 23.</p>
<h4>Keterkaitan</h4><p>Paket yang lolos pemeriksaan menjadi dasar pengelolaan revisi pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap berkas PDF saja selalu memuat seluruh informasi model dan keterkaitannya.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), PDF/A-4e for Engineering; ISO 10303-242 (2022), STEP AP242 Edition 3.</p>
</details>

<details><summary><h3>D. Riwayat Revisi dan Identitas Gambar Beku</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah mempertahankan identitas revisi terakhir dan riwayat perubahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan pengguna arsip dapat mengenali revisi yang berlaku saat produk dihentikan.</p>
<h4>Poin bahasan</h4><p>Kode revisi; tanggal rilis; status persetujuan; hubungan revisi pengganti</p>
<h4>Definisi &amp; notasi</h4><p>Revisi beku ialah revisi rilis terakhir pada tanggal penghentian, bukan berkas yang kebetulan paling baru diunggah. Riwayat perubahan menghubungkan identitas dokumen dengan keputusan rilis.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil revisi berstatus rilis pada t₀; cocokkan nomor, revisi, dan tanggal pada blok judul; simpan riwayat persetujuan; verifikasi bahwa revisi draf tidak menggantikan revisi beku.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar BR-095 revisi C dirilis 18-09-2022; revisi D masih draf saat penghentian. Latihan: periksa rekaman PDM dan tentukan revisi yang harus masuk paket arsip.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur rekaman revisi, bukan kebijakan revisi lintas perusahaan dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Identitas revisi beku digunakan dalam indeks dan temu balik pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengarsipkan revisi draf terbaru tanpa memeriksa status rilis.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents; ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>E. Indeks Temu Balik dan Bukti Integritas Arsip</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menemukan arsip berdasarkan identitas yang stabil dan membuktikan integritasnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendukung temu balik cepat tanpa mengubah berkas sumber.</p>
<h4>Poin bahasan</h4><p>Nomor dokumen dan produk; revisi; format serta lokasi; log akses dan pemeriksaan integritas</p>
<h4>Definisi &amp; notasi</h4><p>Indeks arsip ialah metadata pencarian yang menunjuk ke paket terkendali. ID dokumen, revisi, dan checksum menjadi kunci pemeriksaan, bukan nama berkas saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun indeks dari metadata PDM; uji pencarian dengan ID dan revisi; hitung ulang hash berkas yang diminta; catat hasil, pengguna, dan waktu akses.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk gambar MF-662 revisi B, pencarian indeks menemukan paket 3 berkas; SHA-256 berkas PDF cocok dengan manifest. Latihan: temukan revisi yang diminta dan rekam hasil pemeriksaan hash.</p>
<h4>Batas Cakupan</h4><p>Indeks ini terbatas pada arsip teknis, bukan tata kelola data enterprise PDM yang dibahas dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Hasil temu balik dan pemeriksaan menjadi masukan persetujuan tindakan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan nama berkas yang dapat berubah tanpa menguji ID, revisi, dan hash.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>

<details><summary><h3>F. Otorisasi Pemusnahan dan Penahanan Arsip</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah memastikan pemusnahan hanya berlangsung setelah pemeriksaan dan persetujuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah penghapusan arsip yang masih diperlukan atau sedang ditahan.</p>
<h4>Poin bahasan</h4><p>Daftar kandidat; pemeriksaan penahanan; persetujuan berwenang; bukti pemusnahan</p>
<h4>Definisi &amp; notasi</h4><p>Penahanan ialah instruksi untuk menunda pemusnahan, misalnya karena sengketa atau kewajiban kontrak. Arsip hanya menjadi kandidat tindakan setelah tenggat tercapai dan pemeriksaan penahanan selesai.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekstrak kandidat dengan T yang tercapai; periksa penahanan hukum, kontrak, dan kebutuhan layanan; minta persetujuan pejabat berwenang; laksanakan tindakan dan catat ID, tanggal, serta bukti.</p>
<h4>Contoh &amp; latihan</h4><p>Arsip QZ-514 mencapai tenggat 30-11-2025, tetapi ditahan untuk klaim garansi hingga 30-04-2026; pemusnahan ditunda. Latihan: tandai kandidat lain yang memerlukan pemeriksaan penahanan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur kontrol arsip, bukan keputusan bisnis atau tata kelola PDM enterprise dalam Buku 69.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir menggunakan tenggat subbab B serta bukti indeks subbab E.</p>
<h4>Kesalahan umum</h4><p>Menghapus berkas segera setelah tanggal tenggat tanpa persetujuan dan pemeriksaan penahanan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Jejak Audit Digital dan Persetujuan Elektronik Dokumen Teknik Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencatatan perubahan, persetujuan elektronik, dan keterlacakan dokumen dalam pengelolaan data teknik.</p>

<details><summary><h3>A. Identitas Peristiwa pada Jejak Audit PDM</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencatatan peristiwa dokumen yang dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan unsur minimum rekaman audit untuk setiap perubahan dokumen.</p>
<h4>Poin bahasan</h4><p>identitas pengguna; waktu tercatat; objek dan revisi; tindakan serta hasil</p>
<h4>Definisi &amp; notasi</h4><p>Peristiwa audit adalah rekaman tindakan atas objek PDM. Kunci peristiwa: ID, pengguna, waktu UTC, objek, tindakan, hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat ID unik, identitas terautentikasi, waktu UTC, objek/revisi, tindakan, dan hasil; buat rekaman hanya-tambah; verifikasi kelengkapan dan urutan waktu.</p>
<h4>Contoh &amp; latihan</h4><p>PDM mencatat EVT-00481, pengguna U17, dokumen BRK-210 rev C, dan perubahan metadata pukul 09.14 UTC. Latihan: telusuri rekaman untuk perubahan rev C.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur rekaman dokumen, bukan strategi enterprise PDM Buku 69 atau keputusan bisnis Buku 22/23.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar korelasi persetujuan pada subbab C dan pemeriksaan integritas pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Mencatat nama pengguna tanpa objek, revisi, atau hasil tindakan membuat peristiwa sulit ditelusuri.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>

<details><summary><h3>B. Pencatatan Revisi dan Riwayat Dokumen Teknik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada hubungan revisi, alasan perubahan, dan dokumen yang diterbitkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga riwayat revisi tetap konsisten antara rekaman PDM dan dokumen teknik.</p>
<h4>Poin bahasan</h4><p>kode revisi; alasan perubahan; status penerbitan; hubungan revisi lama-baru</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah penanda keadaan dokumen yang dikendalikan. Relasi A→B menunjukkan perubahan dari revisi A ke revisi B.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi dokumen; catat revisi asal dan tujuan; rekam alasan serta otorisasi; terbitkan revisi baru setelah pemeriksaan kecocokan identitas dan status.</p>
<h4>Contoh &amp; latihan</h4><p>VAL-083 rev 04 menjadi rev 05 setelah perubahan toleransi poros dari ±0,20 mm ke ±0,15 mm. Latihan: susun entri riwayat yang menyebut alasan dan status penerbitan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kebijakan komersial Buku 22/23 maupun arsitektur enterprise PDM Buku 69.</p>
<h4>Keterkaitan</h4><p>Riwayat revisi menyediakan konteks bagi persetujuan elektronik pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas tanpa mempertahankan relasi revisi memutus keterlacakan perubahan.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents; ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>

<details><summary><h3>C. Alur Persetujuan Elektronik pada Siklus Rilis</h3></summary>
<p><strong>Catatan:</strong> Fokus pada urutan tinjau, persetujuan, dan rilis dokumen teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan rilis hanya dilakukan setelah peran wajib memberi keputusan yang terekam.</p>
<h4>Poin bahasan</h4><p>penetapan peran; urutan tinjau; keputusan setuju atau tolak; gerbang rilis</p>
<h4>Definisi &amp; notasi</h4><p>Persetujuan elektronik adalah keputusan yang terkait dengan identitas, objek, revisi, dan waktu. Status alur: draf → ditinjau → disetujui → dirilis.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan pemeriksa dan pemberi persetujuan; kirim revisi terkunci; catat keputusan tiap peran; izinkan rilis bila seluruh persetujuan wajib berstatus setuju dan objek tetap sama.</p>
<h4>Contoh &amp; latihan</h4><p>Rilis P-440 rev D memerlukan 2 pemeriksa dan 1 pemberi persetujuan; ketiganya menyetujui sebelum pukul 16.00. Latihan: tentukan tindakan bila satu pemeriksa menolak.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kendali alur dokumen, bukan keputusan bisnis Buku 22/23 atau rancangan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Keputusan alur merujuk identitas revisi subbab B dan dicatat sebagai peristiwa subbab A.</p>
<h4>Kesalahan umum</h4><p>Persetujuan yang tidak terikat pada revisi tertentu dapat keliru diterapkan pada berkas lain.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>

<details><summary><h3>D. Pengikatan Persetujuan ke Berkas Pertukaran Teknik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengaitan keputusan dengan representasi dokumen yang dipertukarkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah persetujuan terpisah dari berkas teknik yang benar-benar diterima atau diterbitkan.</p>
<h4>Poin bahasan</h4><p>identitas paket; nama dan format berkas; nilai hash; manifest pertukaran</p>
<h4>Definisi &amp; notasi</h4><p>Manifest adalah daftar objek dalam paket pertukaran. Hash berkas, misalnya SHA-256, dipakai untuk membandingkan integritas salinan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun manifest berisi ID, revisi, format, dan hash; hitung hash berkas; ikat persetujuan pada manifest; hitung ulang saat penerimaan dan verifikasi kecocokan.</p>
<h4>Contoh &amp; latihan</h4><p>Paket X-19 memuat CAD-312 rev B sebagai STEP AP242; hash penerimaan cocok dengan manifest. Latihan: periksa paket bila satu karakter hash berbeda.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menangani integritas pertukaran, bukan keputusan bisnis Buku 22/23 atau pengadaan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Manifest memperluas keterlacakan subbab A dan memastikan persetujuan subbab C terkait berkas yang tepat.</p>
<h4>Kesalahan umum</h4><p>Nama berkas yang sama tidak membuktikan isi berkas identik.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022), STEP AP242 Edition 3: Managed model-based 3D engineering; ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>

<details><summary><h3>E. Arsip Bukti Persetujuan dalam PDF Teknik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengarsipan representasi PDF dan bukti persetujuannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga dokumen visual dan rekaman persetujuan dapat diperiksa kembali.</p>
<h4>Poin bahasan</h4><p>profil PDF arsip; metadata dokumen; lampiran bukti; pemeriksaan keterbacaan</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A adalah profil PDF untuk pengarsipan. Metadata perlu mengidentifikasi nomor dokumen, revisi, tanggal, dan status.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor PDF dengan profil yang ditetapkan; isi metadata identitas; simpan rekaman persetujuan terkait; validasi berkas dan keterbacaan teks/gambar sebelum arsip diterima.</p>
<h4>Contoh &amp; latihan</h4><p>Skema-72 rev F diarsipkan sebagai PDF/A-4e, ukuran 8,6 MB, dengan rekaman persetujuan AP-662. Latihan: periksa kecocokan nomor dokumen dan revisi pada metadata.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada arsip dokumen, bukan strategi bisnis Buku 22/23 atau layanan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Arsip PDF menyimpan representasi yang dirujuk manifest pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengarsipkan PDF tanpa metadata revisi menyulitkan pencarian dan pembuktian konteks.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), PDF/A-4e for Engineering; ISO 19005-1 (2005), PDF/A-1.</p>
</details>

<details><summary><h3>F. Persetujuan pada Model 3D dan Representasi PRC</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengaitan persetujuan dengan model 3D dan representasi turunannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan model yang disetujui dapat dibedakan dari tampilan atau ekspor yang berubah.</p>
<h4>Poin bahasan</h4><p>ID model; revisi dan konfigurasi; ekspor 3D; hubungan model-representasi</p>
<h4>Definisi &amp; notasi</h4><p>Representasi PRC adalah format untuk penggunaan 3D dalam PDF. ID model dan revisi menandai sumber yang ditinjau.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci ID model, revisi, dan konfigurasi; buat ekspor PRC/PDF; catat relasi sumber-turunan; bandingkan metadata dan tampilan penting sebelum menerima persetujuan.</p>
<h4>Contoh &amp; latihan</h4><p>Impeller IM-605 rev 2, konfigurasi C7, diekspor ke PDF 3D PRC; pemeriksa menandai celah 1,2 mm. Latihan: verifikasi bahwa revisi model pada rekaman sama dengan sumber ekspor.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan keputusan bisnis Buku 22/23 atau tata kelola PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Relasi model-ekspor melengkapi manifest pertukaran pada subbab D dan arsip pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyetujui tampilan 3D tanpa mencatat revisi dan konfigurasi sumber mengaburkan konteks tinjauan.</p>
<p><strong>Sumber:</strong> ISO 14739-1 (2014), 3D use of Product Representation Compact (PRC) format (3D PDF); ISO 10303-242 (2022), STEP AP242 Edition 3: Managed model-based 3D engineering.</p>
</details>

<details><summary><h3>G. Verifikasi Integritas dan Pemulihan Jejak Audit</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeriksaan kelengkapan log dan pemulihan rekaman audit dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi celah, perubahan tak sah, atau kehilangan rekaman dalam jejak audit.</p>
<h4>Poin bahasan</h4><p>urutan peristiwa; kontrol akses; pencadangan log; rekonsiliasi objek</p>
<h4>Definisi &amp; notasi</h4><p>Integritas audit berarti rekaman tetap lengkap dan konsisten. Selisih waktu antarkejadian dinyatakan Δt.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor log per periode; cocokkan jumlah peristiwa dengan indeks; periksa urutan waktu dan hak akses; pulihkan dari salinan cadangan; verifikasi jumlah serta rentang waktu hasil pemulihan.</p>
<h4>Contoh &amp; latihan</h4><p>Log mesin uji UT-31 menunjukkan jeda 27 menit pada 12 Mei; cadangan terakhir mencakup pukul 10.00. Latihan: rekonsiliasi rentang 10.00–10.27 dengan catatan objek.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi audit dokumen teknik, bukan keputusan bisnis Buku 22/23 atau rancangan PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menguji rekaman peristiwa subbab A serta hubungan persetujuan dan revisi pada subbab B-C.</p>
<h4>Kesalahan umum</h4><p>Cadangan yang tidak pernah diuji pemulihannya belum membuktikan bahwa jejak audit dapat dipulihkan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management, Volume 1, edisi ke-4.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Penyerahan Paket Data Teknik ke Pemasok Beserta Daftar Berkasnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan, pemeriksaan, dan penerimaan paket data teknik oleh pemasok.</p>
<details><summary><h3>A. Manifest Paket dan Identitas Berkas</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah pencatatan berkas agar isi paket dapat dilacak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin setiap berkas teridentifikasi dan sesuai ruang lingkup penyerahan.</p>
<h4>Poin bahasan</h4><p>Nomor dokumen dan judul; revisi dan status; format serta ukuran berkas; pemilik dan tanggal penerbitan</p>
<h4>Definisi &amp; notasi</h4><p>Manifest adalah daftar terkendali seluruh berkas dalam satu paket. ID, REV, dan STATUS menyatakan identitas, revisi, dan status dokumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan berkas, cocokkan ID dan revisinya dengan sumber PDM, catat format dan ukuran, lalu verifikasi jumlah entri sama dengan jumlah berkas aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Paket PKT-031 memuat 12 berkas, termasuk DRW-4107 REV C; latihan: susun manifest untuk 6 berkas dan tandai satu entri yang tidak cocok.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur daftar penyerahan, bukan kebijakan dokumentasi umum Buku 22 atau keputusan bisnis PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Manifest menjadi dasar pemeriksaan format pada subbab B dan penerimaan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mencatat nama berkas tanpa nomor dokumen dan revisi membuat identitasnya ambigu.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; ISO 7200:2004.</p>
</details>
<details><summary><h3>B. Pemilihan Format Pertukaran Model dan Gambar</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah kecocokan format dengan kebutuhan teknis pemasok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan data dapat dibuka dan digunakan tanpa kehilangan informasi yang disyaratkan.</p>
<h4>Poin bahasan</h4><p>Model netral STEP AP242; gambar PDF/A; PDF 3D berbasis PRC; perangkat dan versi aplikasi penerima</p>
<h4>Definisi &amp; notasi</h4><p>Format pertukaran menetapkan cara data dikodekan untuk dibaca lintas sistem. AP242 mendukung pertukaran model teknik terkelola, sedangkan PDF/A ditujukan untuk preservasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan kebutuhan penerima, pilih format, ekspor dari sumber terkendali, lalu buka dan periksa geometri, anotasi, serta satuan. Lulus bila isi wajib terbaca dan tidak ada kesalahan ekspor.</p>
<h4>Contoh &amp; latihan</h4><p>Model katup V-220 diserahkan sebagai STEP AP242 2022 dan gambar sebagai PDF/A-4e; latihan: pilih format untuk pemasok yang hanya membutuhkan gambar 2D arsip.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas format pertukaran, bukan interoperabilitas umum Buku 23 atau keputusan investasi PDM Buku 69.</p>
<h4>Keterkaitan</h4><p>Pemilihan format diterapkan pada berkas yang tercatat di manifest subbab A.</p>
<h4>Kesalahan umum</h4><p>Menganggap ekstensi berkas saja membuktikan bahwa konten dan anotasinya utuh.</p>
<p><strong>Sumber:</strong> ISO 10303-242:2022; ISO 19005-4:2020; ISO 14739-1:2014.</p>
</details>
<details><summary><h3>C. Konsistensi Revisi dan Status Penerbitan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah pemasok memakai dokumen usang atau belum disetujui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyerahkan revisi yang disahkan dan konsisten di seluruh berkas terkait.</p>
<h4>Poin bahasan</h4><p>Urutan revisi; status rilis; hubungan gambar dan model; penarikan revisi terdahulu</p>
<h4>Definisi &amp; notasi</h4><p>Revisi menandai perubahan terkendali pada dokumen; status RELEASED menunjukkan izin penggunaan untuk tujuan yang ditetapkan. Notasi REV B berarti revisi B.</p>
<h4>Rumus &amp; prosedur</h4><p>Tarik daftar rilis dari PDM, cocokkan revisi setiap berkas, periksa keterkaitan model-gambar, lalu keluarkan revisi lama dari paket. Verifikasi semua dokumen berstatus rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan ASM-582 REV D mengacu pada gambar DRW-582 REV D; latihan: temukan konflik bila model tercatat REV D tetapi gambar REV C.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur konsistensi revisi paket, bukan tata kelola perubahan Buku 22 atau keputusan bisnis PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Status dan revisi yang benar dicantumkan pada manifest subbab A dan diperiksa saat penerimaan di subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengirim revisi terbaru tanpa memastikan seluruh referensi terkait juga telah diperbarui.</p>
<p><strong>Sumber:</strong> ASME Y14.35:2014; ISO 11442:2006.</p>
</details>
<details><summary><h3>D. Integritas Berkas dan Paket Transmisi</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menjaga berkas tetap utuh selama pemindahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi perubahan atau kerusakan berkas antara sumber dan penerima.</p>
<h4>Poin bahasan</h4><p>Arsip paket; nilai hash; kanal transfer; pencatatan waktu dan pengirim</p>
<h4>Definisi &amp; notasi</h4><p>Hash adalah nilai ringkas untuk membandingkan integritas berkas. SHA-256 menghasilkan nilai 256 bit yang berubah bila konten berkas berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat arsip hanya dari berkas rilis, hitung SHA-256, kirim melalui kanal yang disetujui, lalu minta penerima menghitung ulang hash. Terima bila nilai sebelum dan sesudah identik.</p>
<h4>Contoh &amp; latihan</h4><p>Arsip PKT-084.zip berukuran 48 MB memiliki hash SHA-256 yang sama pada kedua sisi; latihan: bandingkan hash setelah satu byte berkas uji diubah.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mencakup integritas paket, bukan keamanan siber menyeluruh Buku 23 atau keputusan bisnis PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Paket yang integritasnya terverifikasi diteruskan ke proses penerimaan subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengirim nilai hash tanpa memastikan penerima membandingkannya dengan berkas yang diterima.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; Stark, Product Lifecycle Management, edisi ke-4, 2020.</p>
</details>
<details><summary><h3>E. Konfirmasi Penerimaan dan Penutupan Penyerahan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan paket diterima dan dapat digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup penyerahan dengan bukti penerimaan, hasil pemeriksaan, dan tindak lanjut yang jelas.</p>
<h4>Poin bahasan</h4><p>Kelengkapan berkas; keterbacaan; hasil validasi; catatan pengecualian</p>
<h4>Definisi &amp; notasi</h4><p>Penerimaan teknis adalah konfirmasi bahwa paket lengkap dan dapat dibuka sesuai kebutuhan. NCR adalah catatan ketidaksesuaian yang memerlukan tindakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Penerima cocokkan manifest, buka berkas, periksa revisi dan isi wajib, lalu kirim tanda terima atau NCR. Tutup penyerahan bila seluruh butir lulus atau pengecualian memiliki pemilik dan tenggat.</p>
<h4>Contoh &amp; latihan</h4><p>Pemasok menerima 27 dari 27 berkas paket LOT-906, tetapi satu PDF tidak dapat dibuka; latihan: catat NCR dan tetapkan bukti penutupan yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur penerimaan paket, bukan proses pengadaan Buku 22 atau keputusan bisnis PDM enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Konfirmasi penerimaan menutup alur dari manifest subbab A hingga verifikasi integritas subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap konfirmasi unduh sebagai bukti bahwa berkas telah diperiksa dan dapat digunakan.</p>
<p><strong>Sumber:</strong> ISO 11442:2006; Stark, Product Lifecycle Management, edisi ke-4, 2020.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Pengarsipan Model Netral bersama Gambar PDF sebagai Pasangan Rilis Abadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan, pemeriksaan, dan pemeliharaan pasangan model netral serta gambar PDF dalam arsip rilis.</p>

<details><summary><h3>A. Identitas Pasangan Rilis STEP dan PDF</h3></summary>
<p><strong>Catatan:</strong> Fokus pada identitas bersama dan keterlacakan dua berkas rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin model netral dan gambar PDF merujuk pada produk serta revisi yang sama.</p>
<h4>Poin bahasan</h4><p>ID produk dan revisi; nomor dokumen; hubungan model-gambar; manifest rilis</p>
<h4>Definisi &amp; notasi</h4><p>Pasangan rilis adalah model dan gambar yang disetujui dalam satu konteks revisi. Kunci pasangan K = ID produk + revisi + ID rilis.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat K; tetapkan nama berkas unik; catat kedua berkas dalam manifest; verifikasi ID, revisi, dan status persetujuan sebelum penguncian.</p>
<h4>Contoh &amp; latihan</h4><p>Produk BRK-410 revisi C memiliki model BRK-410_C.stp dan gambar BRK-410_C.pdf pada rilis RLS-026. Latihan: susun manifest untuk produk lain dan tandai kolom wajibnya.</p>
<h4>Batas Cakupan</h4><p>Bab ini mengatur identitas arsip, bukan kebijakan enterprise PDM atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Manifest pada subbab ini menjadi dasar pemeriksaan integritas di subbab B.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan berkas dengan revisi berbeda dalam satu rilis tanpa penanda ketidaksesuaian.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); ISO 7200 (2004).</p>
</details>

<details><summary><h3>B. Validasi Pertukaran Geometri STEP AP242</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kelengkapan dan keterbacaan model netral sebelum pengarsipan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan berkas STEP AP242 dapat dibuka dan mempertahankan informasi geometri yang disyaratkan.</p>
<h4>Poin bahasan</h4><p>Skema pertukaran; satuan dan orientasi; geometri solid; laporan validasi</p>
<h4>Definisi &amp; notasi</h4><p>STEP AP242 adalah format pertukaran data produk berbasis ISO 10303-242. n adalah jumlah komponen yang diharapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor AP242; impor ke penampil independen; bandingkan jumlah komponen dan satuan; catat hasil serta versi alat. Terima bila jumlah aktual = n dan tidak ada galat geometri kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Model katup VLV-208 berisi 17 komponen dalam mm; impor menunjukkan 17 komponen dan tidak ada badan terbuka. Latihan: periksa berkas uji dengan satuan inci dan dokumentasikan selisihnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas validasi pertukaran, bukan pemodelan CAD Buku 22 atau aturan gambar Buku 23.</p>
<h4>Keterkaitan</h4><p>Hasil validasi dicatat pada manifest pasangan di subbab A.</p>
<h4>Kesalahan umum</h4><p>Menganggap ekspor berhasil sebagai bukti bahwa geometri dan satuan sudah benar.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022).</p>
</details>

<details><summary><h3>C. PDF/A Teknik dan Keterbacaan Gambar</h3></summary>
<p><strong>Catatan:</strong> Fokus pada preservasi tampilan serta informasi penting dalam gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan gambar yang tetap dapat dibaca dan diperiksa dalam jangka panjang.</p>
<h4>Poin bahasan</h4><p>Profil PDF/A; font tertanam; lapisan dan anotasi; pemeriksaan visual</p>
<h4>Definisi &amp; notasi</h4><p>PDF/A adalah profil PDF untuk preservasi dokumen. PDF/A-4e mendukung konten teknik, sedangkan pemilihan profil mengikuti kebutuhan arsip.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor PDF; validasi profil; periksa font, teks, simbol, dan lembar; cocokkan nomor serta revisi dengan manifest. Terima hanya jika validasi lulus dan seluruh lembar terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar P-771 revisi D berisi 6 lembar; validasi PDF/A-4e lulus, tetapi simbol diameter pada lembar 4 hilang. Latihan: tentukan tindakan koreksi dan bukti pemeriksaan yang disimpan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kaidah perancangan gambar Buku 23 atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>PDF yang lolos pemeriksaan dipasangkan dengan model pada subbab A.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan status PDF/A tanpa memeriksa isi visual dan teks gambar.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020); ISO 19005-1 (2005).</p>
</details>

<details><summary><h3>D. Manifest, Hash, dan Bukti Integritas</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pembuktian bahwa berkas arsip tidak berubah sejak rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi perubahan berkas dan mengikatnya pada identitas rilis.</p>
<h4>Poin bahasan</h4><p>Daftar berkas; ukuran dan format; hash kriptografis; rekam waktu rilis</p>
<h4>Definisi &amp; notasi</h4><p>Hash adalah ringkasan digital berkas untuk pemeriksaan integritas. H(f) menyatakan hash berkas f, misalnya SHA-256.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung H untuk setiap berkas; simpan nama, ukuran, revisi, dan nilai hash dalam manifest; lindungi manifest; hitung ulang saat pengambilan. Terima bila H awal = H saat diperiksa.</p>
<h4>Contoh &amp; latihan</h4><p>Rilis AX-900 revisi B menyimpan STEP 8,4 MB dan PDF 1,2 MB; hash PDF berubah setelah penyalinan. Latihan: susun langkah karantina dan pencatatan insiden.</p>
<h4>Batas Cakupan</h4><p>Ini prosedur integritas arsip, bukan rancangan infrastruktur PDM enterprise atau keputusan bisnis Buku 69.</p>
<h4>Keterkaitan</h4><p>Manifest menggabungkan hasil identifikasi subbab A dan validasi subbab B-C.</p>
<h4>Kesalahan umum</h4><p>Menyimpan hash tanpa mengikatnya pada ID rilis dan nama berkas yang jelas.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); Stark (2020).</p>
</details>

<details><summary><h3>E. Revisi, Persetujuan, dan Penggantian Rilis</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemisahan rilis historis dari revisi pengganti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempertahankan riwayat revisi tanpa menimpa pasangan rilis yang telah disahkan.</p>
<h4>Poin bahasan</h4><p>Identitas revisi; status persetujuan; rujukan pengganti; catatan perubahan</p>
<h4>Definisi &amp; notasi</h4><p>Revisi menunjukkan status perubahan dokumen, bukan nama berkas sementara. Rilis superseded tetap disimpan sebagai rekaman historis.</p>
<h4>Rumus &amp; prosedur</h4><p>Ajukan perubahan; tinjau model dan PDF bersama; setujui revisi baru; terbitkan pasangan dan manifest baru; tautkan rilis lama sebagai digantikan. Verifikasi tidak ada berkas lama yang tertimpa.</p>
<h4>Contoh &amp; latihan</h4><p>Poros SHA-62 berpindah dari revisi 02 ke 03 setelah diameter berubah dari 24 mm menjadi 26 mm. Latihan: buat catatan perubahan dan hubungan rilis lama-baru.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kendali dokumen, bukan keputusan bisnis Buku 69 atau konfigurasi PDM enterprise.</p>
<h4>Keterkaitan</h4><p>Setiap revisi baru harus mengulang validasi STEP dan PDF pada subbab B-C.</p>
<h4>Kesalahan umum</h4><p>Mengganti berkas lama dengan revisi baru sambil mempertahankan manifest lama.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014); ISO 11442 (2006).</p>
</details>

<details><summary><h3>F. Paket Arsip, Pengambilan, dan Pemeriksaan Berkala</h3></summary>
<p><strong>Catatan:</strong> Fokus pada struktur paket dan uji pemulihan pasangan rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan pasangan rilis dapat ditemukan, dibuka, dan diverifikasi kembali.</p>
<h4>Poin bahasan</h4><p>Struktur direktori; metadata minimum; salinan terkelola; uji pengambilan</p>
<h4>Definisi &amp; notasi</h4><p>Paket arsip mencakup berkas model, PDF, manifest, dan bukti persetujuan. T adalah jadwal pemeriksaan berkala yang ditetapkan organisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun paket per ID rilis; simpan pada lokasi terkelola; uji pengambilan sesuai T; buka berkas dan hitung ulang hash; catat hasil. Lulus bila semua berkas tersedia, hash cocok, dan dokumen terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>Paket casing CS-145 revisi F dipulihkan dari arsip setelah 36 bulan; berkas lengkap dan hash cocok. Latihan: rancang daftar periksa uji pengambilan untuk paket lain.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menentukan arsitektur PDM enterprise atau kebijakan retensi korporat Buku 69.</p>
<h4>Keterkaitan</h4><p>Uji pengambilan memverifikasi manifest subbab D dan status revisi subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengarsipkan berkas tanpa menguji pemulihan dan keterbacaan setelah penyimpanan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006); Stark (2020).</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Latihan Menyusun Register Revisi untuk Paket Gambar Pompa Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan register revisi yang konsisten untuk paket gambar pompa kecil.</p>
<details><summary><h3>A. Menetapkan Identitas Dokumen dan Kolom Register</h3></summary>
<p><strong>Catatan:</strong> Fokus pada identitas unik dan metadata minimum setiap gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kolom register yang memungkinkan dokumen dikenali dan ditelusuri.</p>
<h4>Poin bahasan</h4><p>nomor dokumen; judul dan jenis dokumen; revisi dan status; tanggal serta penanggung jawab</p>
<h4>Definisi &amp; notasi</h4><p>Register adalah daftar terkendali dokumen dalam satu paket. ID menunjukkan identitas dokumen, sedangkan Rev menunjukkan revisinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat ID, judul, Rev, status, tanggal, dan penyetuju; periksa ID unik; cocokkan kolom dengan blok judul; pastikan tidak ada nilai wajib kosong.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: P-120-DWG-001, “Rumah pompa”, Rev A. Latihan: buat kolom register untuk enam gambar dengan ID berbeda.</p>
<h4>Batas Cakupan</h4><p>Bab ini membatasi metadata pada register, bukan aturan pemodelan Buku 22 atau klasifikasi produk Buku 23.</p>
<h4>Keterkaitan</h4><p>Kolom ini menjadi dasar pengendalian revisi pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan judul sebagai pengganti ID unik membuat dokumen sulit ditelusuri.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004), Data fields in title blocks and document headers; ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>
<details><summary><h3>B. Menentukan Urutan dan Status Revisi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada urutan revisi dan makna status penerbitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan revisi berikutnya tanpa menimpa riwayat yang telah diterbitkan.</p>
<h4>Poin bahasan</h4><p>skema huruf atau angka; status draf dan terbit; revisi aktif; larangan penggunaan salinan usang</p>
<h4>Definisi &amp; notasi</h4><p>Revisi adalah penanda perubahan dokumen terkendali. Status “Terbit” menunjukkan dokumen disahkan untuk penggunaan sesuai tujuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan skema yang disepakati; pertahankan revisi terbit terakhir; naikkan penanda saat perubahan disetujui; verifikasi urutan dan status sebelum distribusi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: P-120-DWG-004 berubah dari Rev 02 ke Rev 03 setelah lubang baut digeser 4 mm. Latihan: tentukan revisi dan status untuk satu draf yang belum disetujui.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan keputusan bisnis Buku 69 tentang otorisasi organisasi.</p>
<h4>Keterkaitan</h4><p>Skema revisi yang ditetapkan dipakai untuk pencatatan alasan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menerbitkan perubahan dengan penanda lama mengaburkan versi yang berlaku.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents; ISO 11442 (2006), Technical product documentation - Document management.</p>
</details>
<details><summary><h3>C. Mencatat Alasan dan Ringkasan Perubahan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada catatan perubahan yang ringkas, spesifik, dan dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan setiap revisi dengan perubahan teknis yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>lokasi perubahan; alasan teknis; dampak pada dokumen terkait; identitas pengusul dan pemeriksa</p>
<h4>Definisi &amp; notasi</h4><p>Catatan perubahan merangkum apa yang berubah dan mengapa. Nomor zona atau penunjuk fitur membantu menemukan perubahan pada gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi fitur; tulis kondisi lama dan baru; sebutkan alasan serta dampak; cocokkan catatan dengan tanda revisi pada gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: P-120-DWG-007 Rev B, zona C3, diameter port buang berubah dari 18 mm menjadi 20 mm untuk menyamai sambungan. Latihan: tulis catatan perubahan untuk pemindahan penyangga 6 mm.</p>
<h4>Batas Cakupan</h4><p>Bab ini mencatat alasan teknis, bukan analisis desain mendalam Buku 22.</p>
<h4>Keterkaitan</h4><p>Catatan ini menjadi masukan pemeriksaan konsistensi lintas dokumen pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Catatan “diperbarui” tanpa lokasi dan alasan tidak mendukung audit.</p>
<p><strong>Sumber:</strong> ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents; ISO 7200 (2004), Data fields in title blocks and document headers.</p>
</details>
<details><summary><h3>D. Memeriksa Konsistensi Antarlembar dan Daftar Komponen</h3></summary>
<p><strong>Catatan:</strong> Fokus pada dampak revisi terhadap lembar dan daftar komponen terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan ketidaksesuaian sebelum paket gambar diterbitkan.</p>
<h4>Poin bahasan</h4><p>rujukan antarlembar; nomor komponen; dimensi antarmuka; daftar gambar terdampak</p>
<h4>Definisi &amp; notasi</h4><p>Dokumen terkait adalah dokumen yang merujuk atau bergantung pada informasi yang berubah. Matriks dampak mencatat hubungan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai objek yang berubah; telusuri rujukan; bandingkan nomor dan nilai teknis; catat hasil lulus atau temuan dan tutup temuan sebelum rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: revisi impeler P-120-DWG-012 mengubah nomor komponen dari 31-08 menjadi 31-09; periksa lembar rakitan dan daftar komponen. Latihan: buat daftar dua dokumen terdampak perubahan poros 12 mm.</p>
<h4>Batas Cakupan</h4><p>Bab ini memeriksa keterkaitan dokumen, bukan klasifikasi atau struktur produk Buku 23.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan dipakai untuk memilih berkas pertukaran pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Memperbarui gambar utama tanpa menyelaraskan daftar komponen menyebabkan paket saling bertentangan.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management (Volume 1), 4th ed., Springer.</p>
</details>
<details><summary><h3>E. Menyiapkan Berkas Pertukaran dan Bukti Terbit</h3></summary>
<p><strong>Catatan:</strong> Fokus pada berkas yang dibagikan dan kecocokannya dengan register.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan penerima memperoleh berkas yang benar, terbaca, dan terlacak.</p>
<h4>Poin bahasan</h4><p>format netral; nama berkas; paket terbit; bukti pemeriksaan</p>
<h4>Definisi &amp; notasi</h4><p>Berkas pertukaran membawa representasi dokumen ke sistem atau pihak lain. Paket terbit mengikat berkas pada ID dan revisi register.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor format yang disepakati; cocokkan nama dan revisi; buka berkas untuk pemeriksaan visual; arsipkan hasil pemeriksaan bersama catatan distribusi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: P-120-DWG-015 Rev C diekspor sebagai PDF/A-4e dan STEP AP242 untuk geometri impeler berdiameter 86 mm. Latihan: susun daftar berkas bagi satu gambar rakitan dan satu model.</p>
<h4>Batas Cakupan</h4><p>Bab ini membatasi pertukaran pada berkas, bukan implementasi PDM enterprise.</p>
<h4>Keterkaitan</h4><p>Daftar berkas terbit digunakan saat mengarsipkan riwayat pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Nama berkas yang tidak memuat revisi meningkatkan risiko penggunaan salinan keliru.</p>
<p><strong>Sumber:</strong> ISO 19005-4 (2020), PDF/A-4e for Engineering; ISO 10303-242 (2022), STEP AP242 Edition 3: Managed model-based 3D engineering.</p>
</details>
<details><summary><h3>F. Mengarsipkan Riwayat Revisi dan Salinan Usang</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeliharaan jejak perubahan dan pemisahan versi lama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga bukti revisi sebelumnya tanpa mencampurkannya dengan dokumen aktif.</p>
<h4>Poin bahasan</h4><p>riwayat revisi; lokasi arsip; status digantikan; hak akses dan temu balik</p>
<h4>Definisi &amp; notasi</h4><p>Salinan usang adalah berkas yang telah digantikan oleh revisi lebih baru. Arsip mempertahankan rekaman terdahulu untuk penelusuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan berkas terbit dan catatannya; ubah status versi lama menjadi digantikan; batasi akses sesuai prosedur; uji temu balik berdasarkan ID dan revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: P-120-DWG-019 Rev 1 digantikan Rev 2 setelah ketebalan pelat berubah dari 3,0 mm menjadi 3,5 mm. Latihan: tentukan data minimum untuk menemukan kembali Rev 1.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas arsip paket, bukan kebijakan retensi enterprise Buku 69.</p>
<h4>Keterkaitan</h4><p>Arsip yang tertib mendukung audit register pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Menghapus versi terdahulu menghilangkan bukti dasar keputusan revisi.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; Stark (2020), Product Lifecycle Management (Volume 1), 4th ed., Springer.</p>
</details>
<details><summary><h3>G. Mengaudit Register dan Menutup Latihan Paket Pompa</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeriksaan akhir register sebagai dasar rilis paket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap dokumen paket memiliki identitas, revisi, status, dan bukti yang sesuai.</p>
<h4>Poin bahasan</h4><p>kelengkapan kolom; konsistensi revisi; temuan terbuka; persetujuan dan tanggal rilis</p>
<h4>Definisi &amp; notasi</h4><p>Audit register adalah pemeriksaan sistematis atas daftar dan berkas pendukung. Temuan adalah ketidaksesuaian yang harus ditutup sebelum rilis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dokumen terdaftar dan berkas tersedia; cocokkan ID serta revisi; catat temuan dan penanggung jawab; rilis hanya jika temuan kritis = 0 dan penyetuju tercatat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: paket P-120 berisi 8 dokumen, tetapi satu PDF bertanda Rev D sementara register menyatakan Rev C. Latihan: tandai paket lulus atau gagal dan tulis tindakan koreksi.</p>
<h4>Batas Cakupan</h4><p>Bab ini menetapkan pemeriksaan paket latihan, bukan keputusan bisnis Buku 69 atau konfigurasi PDM enterprise.</p>
<h4>Keterkaitan</h4><p>Audit menggabungkan identitas, perubahan, pertukaran, dan arsip dari subbab A sampai F.</p>
<h4>Kesalahan umum</h4><p>Menganggap jumlah berkas cocok sebagai bukti bahwa revisinya juga benar.</p>
<p><strong>Sumber:</strong> ISO 11442 (2006), Technical product documentation - Document management; ASME Y14.35 (2014), Revision of Engineering Drawings and Associated Documents.</p>
</details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>ASME Y14.35. (2014). <em>Revision of Engineering Drawings and Associated Documents</em>. American Society of Mechanical Engineers.</li>
<li>ISO 7200. (2004). <em>Technical product documentation - Data fields in title blocks and document headers</em>. International Organization for Standardization.</li>
<li>ISO 10303-242. (2022). <em>Industrial automation systems and integration - Product data representation and exchange - Part 242: Application protocol: Managed model-based 3D engineering</em> (Edition 3). International Organization for Standardization.</li>
<li>ISO 11442. (2006). <em>Technical product documentation - Document management</em>. International Organization for Standardization.</li>
<li>ISO 14739-1. (2014). <em>Document management - 3D use of Product Representation Compact (PRC) format - Part 1: PRC 10001</em>. International Organization for Standardization.</li>
<li>ISO 19005-1. (2005). <em>Document management - Electronic document file format for long-term preservation - Part 1: Use of PDF 1.4 (PDF/A-1)</em>. International Organization for Standardization.</li>
<li>ISO 19005-4. (2020). <em>Document management - Electronic document file format for long-term preservation - Part 4: Use of PDF 2.0 (PDF/A-4)</em>. International Organization for Standardization.</li>
<li>Stark, J. (2020). <em>Product Lifecycle Management (Volume 1): 21st Century Paradigm for Product Realisation</em> (4th ed.). Springer.</li>
</ul>
