<h1>Blueprint Buku 25 — Video Coding: H.264, HEVC, dan AV1</h1>
<p>Cabang: Ilmu Komputer — Grafika, Antarmuka, dan Multimedia (Pengolahan Citra dan Video). Buku ini membahas standar dan arsitektur pengodean video modern secara menyeluruh, meliputi H.264/AVC, HEVC/H.265, dan AV1; struktur GOP, I/P/B/IDR frame, estimasi gerak; kontrol laju bitrate (CBR, VBR, CRF, two-pass, VBV/HRD); evaluasi kualitas (PSNR, SSIM, VMAF, BD-Rate); pengemasan kontainer (NAL, fMP4, MPEG-TS); protokol streaming adaptif (HLS RFC 8216, MPEG-DASH ISO/IEC 23009-1, CMAF, Low-Latency); hingga praktik industri YouTube, Netflix, dan platform streaming Indonesia.</p>
<p>Batas Cakupan Buku: Fokus utama adalah video coding terapan, standar codec (H.264/AVC, HEVC/H.265, AV1), protokol distribusi streaming adaptif, serta operasional encoding di industri. Buku ini tidak membahas teori informasi dan pembuktian kompresi data murni yang sudah tercakup pada Buku 17–21 rumpun Teori Informasi dan Kompresi Data.</p>
<p>Konvensi Penulisan: Seluruh uraian menggunakan Bahasa Indonesia baku dengan format angka Indonesia (titik untuk pemisah ribuan dan koma untuk desimal). Setiap subbab memuat contoh perhitungan numerik unik, soal latihan kontekstual, dan sitasi sumber primer terverifikasi.</p>

<h2>Daftar Bab Buku 25</h2>
<p>Bab 1: Peta Video Coding Modern dan Evolusi Standar (H.264, HEVC, AV1) (6 subbab)</p>
<p>Bab 2: Representasi Video Digital, Subsampling Chroma YCbCr, dan Laju Data Mentah (5 subbab)</p>
<p>Bab 3: Arsitektur Hibrida Video Codec: Prediksi, Transformasi, dan Loop Filter (5 subbab)</p>
<p>Bab 4: Struktur GOP serta Tipe Frame I, P, B, dan IDR (5 subbab)</p>
<p>Bab 5: Estimasi Gerak (Motion Estimation) dan Kompensasi Gerak (Motion Compensation) (5 subbab)</p>
<p>Bab 6: H.264/AVC: Macroblock, Prediksi Intra 4x4/16x16, dan Multi-Reference (5 subbab)</p>
<p>Bab 7: H.264/AVC: Transformasi Integer 4x4, Kuantisasi QP, CAVLC/CABAC, dan Deblocking (5 subbab)</p>
<p>Bab 8: HEVC/H.265: Struktur CTU, Coding Unit (CU), PU, dan TU Quadtree (5 subbab)</p>
<p>Bab 9: HEVC/H.265: Prediksi Intra 35-Mode, Merge Mode, AMVP, dan Filter SAO (5 subbab)</p>
<p>Bab 10: AV1: Superblock, Partisi Fleksibel, Prediksi Intra/Inter Lanjutan, dan Compound (5 subbab)</p>
<p>Bab 11: AV1: Transformasi Adaptif, Kuantisasi, CDEF, Loop Restoration, dan Film Grain (5 subbab)</p>
<p>Bab 12: Kontrol Laju Bitrate: CBR, VBR, CRF, Two-Pass, dan Model Buffer VBV/HRD (5 subbab)</p>
<p>Bab 13: Evaluasi Kualitas Video: PSNR, SSIM, VMAF, dan Kurva BD-Rate (5 subbab)</p>
<p>Bab 14: Perbandingan Kompresi, Kompleksitas, Lisensi, dan Dukungan Hardware (H.264 vs HEVC vs AV1) (5 subbab)</p>
<p>Bab 15: Kontainer Media, NAL Unit, Fragmented MP4 (fMP4), dan Paketisasi MPEG-TS (5 subbab)</p>
<p>Bab 16: Protokol Adaptive Bitrate Streaming: HTTP Live Streaming (HLS / RFC 8216) (5 subbab)</p>
<p>Bab 17: Protokol Adaptive Bitrate Streaming: MPEG-DASH (ISO/IEC 23009-1) dan CMAF (5 subbab)</p>
<p>Bab 18: Arsitektur Ladder ABR, Algoritma Klien, dan Praktik Platform (YouTube, Netflix, Streaming Indonesia) (5 subbab)</p>
<p>Bab 19: Operasional Encoder, Optimasi Biaya CDN, Tren Video Coding, dan Daftar Pustaka Utama (5 subbab)</p>

<details open>
<summary><h2>Bab 1: Peta Video Coding Modern dan Evolusi Standar (H.264, HEVC, AV1)</h2></summary>
<p><strong>Catatan:</strong> Memetakan sejarah, sasaran efisiensi laju-distorsi, serta ekosistem standardisasi ITU-T, ISO/IEC, dan Alliance for Open Media.</p>
<details open>
<summary><h3>A. Mengapa Kompresi Video Mutlak Diperlukan dalam Jaringan Modern</h3></summary>
<p><strong>Catatan:</strong> Menghitung selisih ekstrem antara laju data video mentah dan kapasitas jaringan distribusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan laju bit video mentah Full HD/4K terhadap kapasitas jaringan seluler dan broadband serta mengidentifikasi empat redundansi utama (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Empat jenis redundansi video: spasial, temporal, perseptual (HVS), dan statistik; kebutuhan pengurangan laju bit ratusan kali lipat; ruang lingkup standar terhadap encoder vs decoder.</p>
<h4>Definisi &amp; notasi</h4>
<p>Video coding adalah proses menghilangkan redundansi spasial, temporal, dan perseptual dari urutan frame video guna memadatkan laju bit dengan distorsi visual terkendali (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kompresi CR = R_mentah / R_terkompresi; penghematan bandwidth = (1 - R_terkompresi / R_mentah) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Video RGB 24-bit resolusi 1920x1080 pada 30 fps memiliki laju data mentah 1.920 x 1.080 x 24 x 30 = 1.492.992.000 bps (1,493 Gbps). Jika dikodekan dengan H.264 menjadi 5 Mbps (5.000.000 bps), maka rasio kompresinya 1.492,99 / 5 = 298,6 : 1 dan penghematan bandwidth mencapai 99,67%. Latihan: Hitung laju data mentah (Gbps) dan rasio kompresi untuk video RGB 24-bit 1280x720 pada 60 fps yang dikodekan menjadi 4 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian batas entropi Shannon secara teoretis yang berada pada seri Teori Informasi Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembuka seluruh seri Buku 25 dan terhubung langsung ke perhitungan YCbCr Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap standar video coding menentukan algoritma encoder secara kaku, padahal standar hanya membakukan sintaks bitstream dan proses decoder.</p>
</details>
<details open>
<summary><h3>B. Lompatan Efisiensi H.264/AVC (2003) terhadap MPEG-2</h3></summary>
<p><strong>Catatan:</strong> Membahas lahirnya standar kolaborasi JVT yang menjadi tulang punggung video web selama dua dekade.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi inovasi inti H.264/AVC yang menghasilkan penghematan ~50% bitrate terhadap MPEG-2 pada kualitas setara (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Kolaborasi ITU-T VCEG dan ISO/IEC MPEG membentuk JVT; pemisahan Video Coding Layer (VCL) dan Network Abstraction Layer (NAL); pengenalan prediksi intra terarah, transformasi integer 4x4, CABAC, dan filter deblocking in-loop.</p>
<h4>Definisi &amp; notasi</h4>
<p>H.264/AVC (Advanced Video Coding) adalah standar pengodean video hibrida berorientasi blok yang dirancang untuk efisiensi kompresi tinggi sekaligus ramah terhadap jaringan paket IP (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan praktis efisiensi: R_H264 kira-kira 0,5 x R_MPEG2 pada PSNR atau kualitas subjektif setara (penurunan bitrate 45–50%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kanal siaran HDTV MPEG-2 membutuhkan 12 Mbps untuk video 1080i. Dengan migrasi ke H.264/AVC pada kualitas perseptual setara (penghematan 50%), laju bit turun menjadi 6 Mbps sehingga satu transponder satelit berkapasitas 36 Mbps yang semula menampung 3 kanal kini dapat memuat 6 kanal HD. Latihan: Tentukan berapa banyak kanal video yang dapat ditampung pada tautan 100 Mbps bila tiap kanal MPEG-2 10 Mbps diganti ke H.264 dengan penghematan 45%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perluasan MVC (Multiview) atau SVC (Scalable) H.264 secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembahasan teknis macroblock H.264 pada Bab 6 dan Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan H.264 dengan format berkas MP4, padahal H.264 adalah codec video sedangkan MP4 adalah kontainer media.</p>
</details>
<details open>
<summary><h3>C. Transisi ke HEVC/H.265 (2013) untuk Era UHD 4K dan 8K</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan arsitektur fleksibel HEVC untuk resolusi tinggi dan pemrosesan paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan sasaran desain HEVC/H.265 dan penghematan laju bitnya relatif terhadap H.264/AVC (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Kolaborasi JCT-VC untuk menggandakan efisiensi kompresi; pergeseran dari macroblock tetap 16x16 ke CTU fleksibel hingga 64x64; dukungan paralelisasi Tile dan WPP; target resolusi 4K/8K dan HDR 10-bit.</p>
<h4>Definisi &amp; notasi</h4>
<p>HEVC (High Efficiency Video Coding / H.265) adalah standar video generasi penerus H.264 yang menargetkan pengurangan laju bit hingga sekitar 50% pada kualitas visual serupa, khususnya pada video beresolusi tinggi (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi bitrate HEVC: R_HEVC kira-kira (0,50 sampai 0,60) x R_H264 untuk konten 1080p–4K dengan kualitas perseptual setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Film 4K yang dikodekan dengan H.264 High Profile memerlukan sekitar 32 Mbps agar bebas artefak. Menggunakan HEVC Main 10 dengan penghematan 45%, bitrate dapat ditekan menjadi 32 x 0,55 = 17,6 Mbps. Untuk durasi film 2 jam (7.200 detik), ukuran berkas turun dari 28,8 GB menjadi 15,84 GB. Latihan: Hitung ukuran berkas (dalam GB, basis 1000 MB = 1 GB) film berdurasi 90 menit pada H.264 15 Mbps vs HEVC dengan penghematan 40%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar penerus VVC/H.266 secara mendalam di luar catatan tren Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar struktur CTU/CU/PU/TU HEVC pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penghematan 50% HEVC selalu tercapai pada video resolusi rendah 360p, padahal keuntungan terbesar muncul di resolusi HD/4K.</p>
</details>
<details open>
<summary><h3>D. Lahirnya AV1 (2018) dari Alliance for Open Media</h3></summary>
<p><strong>Catatan:</strong> Membahas dorongan industri atas codec bebas royalti dan daya saing kompresi terhadap HEVC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan model lisensi terbuka AV1 dari skema paten H.264/HEVC serta merangkum sasaran efisiensi AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Latar belakang fragmentasi lisensi paten HEVC; pembentukan Alliance for Open Media (AOMedia) oleh Google, Apple, Netflix, Amazon, Mozilla, Meta, dan lainnya; integrasi alat riset VP10, Daala, dan Thor; keunggulan BD-rate ~30% terhadap libvpx/VP9 dan x264/x265 di bitrate rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>AV1 (AOMedia Video 1) adalah codec video sumber terbuka dan bebas royalti yang dikembangkan untuk distribusi video internet berkualitas tinggi dengan efisiensi kompresi melampaui VP9 dan HEVC (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya distribusi per terabyte: Hemat = (R_lama - R_AV1) / R_lama x Biaya_CDN_lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan OTT mengirim 10.000 TB video per bulan menggunakan H.264 dengan biaya CDN Rp1.200 per GB (Rp12.000.000.000 total). Jika migrasi ke AV1 menekan bitrate rata-rata 50% sehingga trafik turun menjadi 5.000 TB, biaya CDN menjadi Rp6.000.000.000/bulan (hemat Rp6 miliar sebelum memperhitungkan biaya compute encoding). Latihan: Jika sebuah platform menghabiskan Rp4 miliar/bulan untuk trafik video HEVC, berapa penghematan kotor bulanan jika AV1 menurunkan rata-rata bitrate sebesar 25%?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek hukum kontrak paten pool secara mendetail di luar gambaran ekosistem lisensi; pemodelan TCO lengkap yang menggabungkan biaya compute encoding, penyimpanan, dan egress CDN dibahas pada Bab 19.B.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani perbandingan ekonomi streaming Bab 14 dan detail alat coding AV1 Bab 10–11.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan codec bebas royalti berarti tanpa biaya implementasi sama sekali; beban komputasi encoding AV1 justru jauh lebih tinggi.</p>
</details>
<details open>
<summary><h3>E. Hierarki Sintaks Bitstream: Sequence, GOP, Picture, Slice, dan Blok</h3></summary>
<p><strong>Catatan:</strong> Menyajikan struktur lapisan data dari tingkat urutan video utuh hingga piksel individual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan hubungan antara Sequence Parameter Set (SPS), Picture Parameter Set (PPS), GOP, slice, dan blok pengodean (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Peran metadata SPS (resolusi, profile, level) dan PPS (QP awal, mode entropi); pembagian frame menjadi slice independen untuk ketahanan galat; unit pengodean dasar macroblock (H.264), CTU (HEVC), dan superblock (AV1).</p>
<h4>Definisi &amp; notasi</h4>
<p>Hierarki sintaks bitstream adalah susunan bersarang header dan payload data video yang memungkinkan decoder mem-parsing, menyinkronkan, dan mendekode frame secara terstruktur (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah unit makro pada frame W x H dengan ukuran blok B x B: N_blok = ceil(W / B) x ceil(H / B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk video 1920x1080, jumlah macroblock H.264 (16x16) adalah ceil(1920/16) x ceil(1080/16) = 120 x 68 = 8.160 macroblock (tinggi efektif di-pad ke 1.088). Pada HEVC dengan CTU 64x64, jumlah CTU adalah ceil(1920/64) x ceil(1080/64) = 30 x 17 = 510 CTU (16 kali lebih sedikit unit root). Latihan: Hitung jumlah macroblock 16x16 dan CTU 64x64 untuk resolusi video 1280x720.</p>
<h4>Batas Cakupan</h4>
<p>Detail pengemasan byte-stream Annex B vs length-prefixed dibahas lebih lengkap pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengantar GOP Bab 4 dan struktur CTU HEVC Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pembulatan ke atas (ceil) saat menghitung jumlah blok untuk tinggi 1080 yang bukan kelipatan 16 maupun 64.</p>
</details>
<details open>
<summary><h3>F. Peran Profile, Level, dan Tier dalam Interoperabilitas Decoder</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara industri menjamin video dapat diputar mulus pada chip decoder yang beragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan fungsi Profile (fitur alat coding) vs Level (batas resolusi, frame rate, dan bitrate) pada H.264 dan HEVC (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Profile membatasi subset algoritma (Baseline/Main/High di H.264; Main/Main 10 di HEVC); Level membatasi laju sampel piksel per detik, ukuran memori DPB, dan bitrate maksimum; Tier Main vs High di HEVC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Profile adalah himpunan alat kompresi yang diizinkan pada sebuah bitstream, sedangkan Level menetapkan batas atas kapasitas komputasi dan memori yang wajib didukung decoder (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laju sampel luma per detik: Laju_sampel = W x H x fps; harus <= MaxLumaSR milik Level yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Video 1920x1080 pada 60 fps memerlukan laju sampel 1.920 x 1.080 x 60 = 124.416.000 sampel/detik. Pada H.264, Level 4.0 hanya mendukung maksimum 62.914.560 sampel/detik (1080p30), sehingga diperlukan minimal Level 4.2 (133.693.440 sampel/detik). Latihan: Hitung laju sampel luma per detik untuk video 3840x2160 pada 30 fps dan 60 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci seluruh tabel batas bitrate puluhan level codec satu per satu.</p>
<h4>Keterkaitan</h4>
<p>Menyambung parameter pemilihan codec untuk perangkat klien pada Bab 14 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim video 1080p60 dengan tag profil Level 4.0 sehingga decoder perangkat keras ponsel lama menolak memutar video.</p>
</details>
</details>

<details open>
<summary><h2>Bab 2: Representasi Video Digital, Subsampling Chroma YCbCr, dan Laju Data Mentah</h2></summary>
<p><strong>Catatan:</strong> Membahas pemisahan luminansi-krominansi, pola subsampling 4:4:4/4:2:2/4:2:0, bit depth 8-bit vs 10-bit, dan ruang warna HDR.</p>
<details open>
<summary><h3>A. Ruang Warna YCbCr dan Konversi Standar BT.709 / BT.2020</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan pemisahan komponen terang (luma) dari komponen warna (chroma).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan konversi linear piksel RGB ke YCbCr menggunakan koefisien Rec.709 (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Kepekaan mata manusia jauh lebih tinggi terhadap luminansi daripada krominansi; perbedaan matriks warna SD (BT.601), HD (BT.709), dan UHD/HDR (BT.2020); rentang limited range (16–235) vs full range (0–255).</p>
<h4>Definisi &amp; notasi</h4>
<p>YCbCr adalah ruang warna yang memisahkan sinyal kecerahan luma (Y) dari dua sinyal selisih warna chroma biru (Cb) dan merah (Cr) untuk mempermudah pengurangan resolusi warna (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Full-range BT.709: Y = 0,2126*R + 0,7152*G + 0,0722*B; Cb = 128 - 0,1146*R - 0,3854*G + 0,5000*B; Cr = 128 + 0,5000*R - 0,4542*G - 0,0458*B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi piksel hijau murni R=0, G=255, B=0 dengan BT.709 full-range: Y = 0,7152 x 255 = 182,38 (dibulatkan 182); Cb = 128 - 0,3854 x 255 = 128 - 98,28 = 29,72 (30); Cr = 128 - 0,4542 x 255 = 128 - 115,82 = 12,18 (12). Hijau mendominasi kecerahan luma jauh melampaui biru. Latihan: Hitung nilai Y, Cb, dan Cr full-range BT.709 untuk piksel biru murni R=0, G=0, B=255.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi monitor fisik atau manajemen profil ICC layar.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat subsampling chroma Subbab 2.B dan pemrosesan HDR Subbab 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengkodekan video HD menggunakan matriks warna BT.601 sehingga warna merah dan hijau tampak bergeser di pemutar.</p>
</details>
<details open>
<summary><h3>B. Pola Subsampling Chroma: 4:4:4, 4:2:2, dan 4:2:0</h3></summary>
<p><strong>Catatan:</strong> Menghitung penghematan bit langsung sebesar 50% melalui pengurangan sampel warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah sampel total per piksel dan penghematan laju data untuk format 4:4:4, 4:2:2, dan 4:2:0 (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Arti tiga angka J:a:b; format 4:4:4 (tanpa pengurangan), 4:2:2 (setengah resolusi horizontal), dan 4:2:0 (setengah horizontal dan setengah vertikal); kecocokan 4:2:0 untuk distribusi konsumen vs 4:2:2 untuk produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Chroma subsampling adalah teknik mengodekan bidang chroma (Cb, Cr) pada resolusi spasial lebih rendah dibanding bidang luma (Y) memanfaatkan keterbatasan ketajaman warna mata manusia (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran relatif terhadap 4:4:4 (3 sampel/piksel): 4:2:2 = 2 sampel/piksel (hemat 33,33%); 4:2:0 = 1,5 sampel/piksel (hemat 50%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu frame 1920x1080 8-bit: pada 4:4:4 membutuhkan 1.920 x 1.080 x 3 = 6.220.800 byte (6,22 MB). Pada 4:2:0, luma berukuran 1.920 x 1.080 (2.073.600 byte), sedangkan Cb dan Cr masing-masing 960 x 540 (518.400 byte), total 3.110.400 byte (hemat tepat 50%). Latihan: Hitung total byte per frame 3840x2160 8-bit pada format 4:2:2 dan 4:2:0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas lokasi posisi sampel chroma (cosited vs interstitial) secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengurangan ukuran blok chroma pada macroblock H.264 Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan subsampling 4:2:0 untuk rekaman layar berisi teks kecil berwarna merah di atas latar hitam sehingga tepi teks tampak berbayang.</p>
</details>
<details open>
<summary><h3>C. Kedalaman Bit 8-bit vs 10-bit dan Pencegahan Color Banding</h3></summary>
<p><strong>Catatan:</strong> Membahas dampak presisi kuantisasi luminansi terhadap kehalusan gradasi dan efisiensi kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan jumlah tingkat abu-abu, ukuran frame mentah, serta manfaat coding internal 10-bit terhadap artefak banding (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>8-bit menghasilkan 256 level per kanal vs 10-bit menghasilkan 1.024 level (4 kali lipat kehalusan); fenomena color banding pada langit malam; alasan pengodean 10-bit sering lebih efisien pada HEVC/AV1 meski masukan 8-bit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bit depth menyatakan jumlah bit yang digunakan untuk merepresentasikan satu sampel luma atau chroma, yang menentukan jumlah tingkat intensitas diskret serta rentang dinamis bebas banding (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah level diskret L = 2^b; ukuran byte video mentah 4:2:0 = W x H x 1,5 x (b / 8) x fps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada video 1920x1080 4:2:0 pada 30 fps, laju data mentah 8-bit adalah 1.920 x 1.080 x 1,5 x 1 x 30 = 93.312.000 byte/detik (746,50 Mbps). Jika dinaikkan ke 10-bit (1,25 byte/sampel), laju mentah naik 25% menjadi 116.640.000 byte/detik (933,12 Mbps), namun presisi prediksi internal mengurangi residu pembulatan. Latihan: Hitung laju data mentah dalam Mbps untuk video 3840x2160 4:2:0 10-bit pada 60 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemetaan tone-mapping dari HDR 10-bit ke SDR 8-bit.</p>
<h4>Keterkaitan</h4>
<p>Menyambung profil HEVC Main 10 pada Bab 8 dan dukungan HDR pada AV1 Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengira video 10-bit otomatis menghasilkan berkas terkompresi 25% lebih besar, padahal pada adegan gradasi halus encoder sering justru menghemat bitrate.</p>
</details>
<details open>
<summary><h3>D. Frame Rate, Progressive vs Interlaced, dan Telecine</h3></summary>
<p><strong>Catatan:</strong> Membahas pemindaian temporal video dan implikasinya terhadap kompresi modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan efisiensi pengodean frame progresif (30p/60p) vs interlaced (60i) serta konsekuensi artefak sisir (combing) (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Video progresif menangkap seluruh garis bersamaan vs interlaced membagi field ganjil dan genap; beban 60 fps dibanding 24/30 fps terhadap kebutuhan bitrate; keputusan desain HEVC dan AV1 yang berfokus penuh pada video progresif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemindaian progresif menggambar seluruh baris piksel satu frame secara berurutan pada satu waktu tangkap, sedangkan pemindaian interlaced memisahkan baris ganjil dan genap ke dalam dua field berbeda waktu (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Interval antar frame progresif: delta_t = 1 / fps (dalam detik); kenaikan laju bit empiris 30p -> 60p sekitar 1,3x–1,6x (bukan 2x berkat korelasi temporal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada video 24 fps, durasi satu frame adalah 1 / 24 = 41,67 ms, sedangkan pada 60 fps menyusut menjadi 1 / 60 = 16,67 ms. Jika video 1080p30 dikodekan pada 5 Mbps, menaikkan laju bingkai menjadi 1080p60 umumnya menaikkan kebutuhan bitrate ke sekitar 6,5–8 Mbps karena jarak antar frame lebih pendek sehingga residu gerak mengecil. Latihan: Tentukan selisih durasi antar frame (ms) antara video 25 fps (PAL) dan 50 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma deinterlacing adaptif spasial-temporal di perangkat TV.</p>
<h4>Keterkaitan</h4>
<p>Menyambung jarak antar frame untuk estimasi gerak Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menggandakan bitrate dua kali lipat secara otomatis saat beralih dari 30 fps ke 60 fps tanpa memperhitungkan korelasi temporal tinggi.</p>
</details>
<details open>
<summary><h3>E. Dynamic Range: SDR vs HDR (PQ/HLG) dan Gamut Warna Lebar</h3></summary>
<p><strong>Catatan:</strong> Membahas fungsi transfer elektro-optik HDR dan informasi metadata statis/dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan karakteristik kurva gamma SDR, PQ (ST 2084), dan HLG serta pentingnya signalling metadata warna pada bitstream (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Rentang luminansi SDR (~100 nit) vs HDR (1.000–10.000 nit); fungsi transfer Perceptual Quantizer (PQ) berbasis kurva kepekaan Barten dan Hybrid Log-Gamma (HLG) kompatibel siaran; penandaan VUI (Video Usability Information) color primaries, transfer, dan matrix.</p>
<h4>Definisi &amp; notasi</h4>
<p>High Dynamic Range (HDR) memperluas rentang luminansi dan kedalaman warna video digital melalui kurva transfer non-linear khusus (PQ atau HLG) serta gamut warna lebar BT.2020 (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kontras linier = L_maks / L_min; pada SDR 0,1–100 nit adalah 1.000:1, sedangkan HDR 0,005–1.000 nit mencapai 200.000:1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah televisi HDR mampu menghasilkan kecerahan puncak 1.000 nit dengan tingkat hitam 0,005 nit, rasio kontras dinamisnya adalah 1.000 / 0,005 = 200.000 : 1 (dibanding SDR 100 / 0,1 = 1.000 : 1, meningkat 200 kali lipat). Untuk menampung rentang ini tanpa banding, codec HEVC Main 10 atau AV1 Main 10 wajib menggunakan 10-bit. Latihan: Hitung rasio kontras dinamis untuk layar OLED HDR dengan luminansi hitam 0,001 nit dan puncak 800 nit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail spesifikasi eksklusif Dolby Vision dual-layer.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kebutuhan bit depth 10-bit Subbab 2.C dan signalling pada SPS/VUI Bab 1.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim video HDR 10-bit tanpa menyertakan metadata transfer PQ/HLG sehingga pemutar menampilkannya pucat dan kusam.</p>
</details>
</details>

<details open>
<summary><h2>Bab 3: Arsitektur Hibrida Video Codec: Prediksi, Transformasi, dan Loop Filter</h2></summary>
<p><strong>Catatan:</strong> Membedah diagram blok standar yang sama-sama digunakan oleh H.264, HEVC, dan AV1.</p>
<details open>
<summary><h3>A. Diagram Blok Closed-Loop Hybrid Codec (Encoder vs Decoder)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan encoder menyertakan decoder internal di dalam umpan balik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi umpan balik rekonstruksi lokal pada encoder untuk mencegah drift antara encoder dan decoder (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Jalur maju: input - prediksi -> residu -> transformasi -> kuantisasi -> pengodean entropi; jalur rekonstruksi lokal: dekuantisasi -> invers transformasi + prediksi -> loop filter -> Decoded Picture Buffer (DPB); kesamaan referensi menghilangkan akumulasi galat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur hibrida closed-loop menggabungkan prediksi spasial/temporal dengan pengodean transformasi residu, di mana encoder selalu memakai frame hasil rekonstruksi terkuantisasi sebagai referensi frame berikutnya (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Residu: r = f - p; Rekonstruksi: f_topi = p + IDCT(IQ(Q(DCT(r)))); Galat frame: e = f - f_topi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan piksel asli f = 100 dan nilai prediksi p = 92, sehingga residu r = 8. Setelah transformasi dan kuantisasi kasar, residu yang pulih r_topi = 6. Decoder merekonstruksi f_topi = 92 + 6 = 98. Encoder wajib menyimpan 98 (bukan 100) di DPB sebagai referensi frame berikutnya agar selisih 2 tidak menumpuk menjadi drift di seluruh GOP. Latihan: Jika f = 150, p = 138, dan residu terkuantisasi pulih menjadi 10, hitung nilai rekonstruksi f_topi dan galat lokal e.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas open-loop temporal filtering yang digunakan khusus oleh pre-processor AV1.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka acuan bagi seluruh rincian H.264 (Bab 6–7), HEVC (Bab 8–9), dan AV1 (Bab 10–11).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frame asli belum terkompresi sebagai referensi prediksi di encoder sehingga terjadi drift parah pada pemutaran decoder.</p>
</details>
<details open>
<summary><h3>B. Prediksi Spasial (Intra) vs Temporal (Inter)</h3></summary>
<p><strong>Catatan:</strong> Membedakan dua mekanisme utama pengurangan energi residu sebelum transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih mode intra atau inter berdasarkan ukuran residu (SAE/SSE) serta biaya bit pensinyalan (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Prediksi intra mengekstrapolasi piksel tetangga yang sudah didekode pada frame sama; prediksi inter meminjam blok dari frame referensi sebelumnya/sesudahnya via vektor gerak; keunggulan inter pada adegan statis atau pan lambat; perpindahan ke intra saat pergantian adegan (scene cut).</p>
<h4>Definisi &amp; notasi</h4>
<p>Prediksi intra memanfaatkan korelasi spasial dalam satu frame yang sama, sedangkan prediksi inter memanfaatkan korelasi temporal antar frame berurutan melalui kompensasi gerak (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran energi residu SAD (Sum of Absolute Differences) = sum |f(x,y) - p(x,y)|; biaya RDO J = D + lambda * R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah blok 4x4, total SAD prediksi intra terukur 160 dengan overhead 8 bit, sedangkan prediksi inter terukur 40 dengan overhead 14 bit. Dengan faktor Lagrange lambda = 12, biaya RDO intra adalah 160 + 12(8) = 256, sedangkan biaya RDO inter adalah 40 + 12(14) = 208. Encoder memilih mode inter karena J lebih kecil. Latihan: Tentukan mode terpilih jika SAD intra = 110 (6 bit), SAD inter = 80 (15 bit), dan lambda = 10.</p>
<h4>Batas Cakupan</h4>
<p>Detail jumlah mode arah spesifik (9 vs 35 vs 56 mode) dibahas di Bab 6, 9, dan 10.</p>
<h4>Keterkaitan</h4>
<p>Menyambung optimasi rate-distortion Subbab 3.E.</p>
<h4>Kesalahan umum</h4>
<p>Memilih mode hanya berdasarkan distorsi terkecil (SAD terendah) tanpa memperhitungkan biaya bit pensinyalan vektor gerak.</p>
</details>
<details open>
<summary><h3>C. Transformasi Blok dan Kuantisasi Berbasis QP</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara residu spasial diubah menjadi koefisien frekuensi dan dipangkas menurut parameter kualitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung hubungan antara perubahan nilai Quantization Parameter (QP) terhadap ukuran langkah kuantisasi Qstep (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Pemadatan energi transformasi integer (pengurangan biaya dari DCT floating-point); definisi QP (0–51 pada H.264/HEVC, 0–255 qindex pada AV1); sifat logaritmik Qstep yang berlipat ganda setiap kenaikan QP sebesar 6.</p>
<h4>Definisi &amp; notasi</h4>
<p>Quantization Parameter (QP) adalah indeks kontrol kehilangan informasi yang mengatur lebar langkah pembagi koefisien transformasi; nilai QP kecil menjaga ketajaman detail sedangkan QP besar meningkatkan kompresi (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada H.264 dan HEVC: Qstep(QP) kira-kira 0,625 x 2^(QP/6) (setiap +6 QP menggandakan Qstep; setiap +1 QP menaikkan ~12,25%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada H.264, saat QP = 24, Qstep bernilai 0,625 x 2^(24/6) = 0,625 x 16 = 10,0. Ketika QP dinaikkan 6 langkah ke QP = 30, Qstep berlipat dua menjadi 20,0. Akibatnya, koefisien residu 35 yang semula terkuantisasi menjadi round(35/10) = 4 kini menjadi round(35/20) = 2 (pengurangan detail setengahnya). Latihan: Hitung nilai Qstep pada QP = 18 dan QP = 36 menggunakan rumus pendekatan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci matriks skala normalisasi transformasi spesifik H.264/HEVC.</p>
<h4>Keterkaitan</h4>
<p>Menyambung mekanisme kontrol laju CRF dan CBR pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengira skala QP bersifat linear (menganggap QP 30 memiliki kualitas setengah dari QP 15), padahal hubungannya eksponensial.</p>
</details>
<details open>
<summary><h3>D. Pengodean Entropi Lossless dan In-Loop Filtering</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan tahap akhir pemadatan bit tanpa kehilangan serta penghalusan artefak batas blok di dalam loop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan fungsi pengodean entropi (CAVLC/CABAC/ANS) dan peran in-loop filter (deblocking, SAO, CDEF) (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pemetaan simbol sintaks dan koefisien kuantisasi ter-run-length menjadi bitstream biner rapat; sifat lossless pengodean entropi; perbaikan kualitas visual sekaligus referensi prediksi berkat filter in-loop di dalam umpan balik encoder.</p>
<h4>Definisi &amp; notasi</h4>
<p>In-loop filtering adalah rangkaian filter pemrosesan citra (seperti deblocking dan SAO) yang dijalankan di dalam umpan balik codec untuk meredam artefak kompresi sebelum frame disimpan sebagai referensi (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laju bit total blok: R_total = R_header + R_prediksi + R_residu (semua dipadatkan oleh pengode entropi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah blok 16x16 membutuhkan 6 bit header, 18 bit vektor gerak, dan 12 bit koefisien residu setelah CABAC (total 36 bit). Tanpa pengodean entropi adaptif konteks, simbol yang sama dalam format tetap mungkin membutuhkan 54 bit. Penghematan entropi mencapai (54 - 36)/54 = 33,33% tanpa menambah distorsi sedikit pun. Latihan: Jika total bit satu frame sebelum CABAC adalah 120.000 bit dan sesudah CABAC menjadi 96.000 bit, hitung persentase penghematan lossless.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas teori matematis rinci Arithmetic Coding/rANS yang masuk seri Teori Informasi.</p>
<h4>Keterkaitan</h4>
<p>Menyambung bahasan CAVLC/CABAC Bab 7 dan CDEF/Loop Restoration AV1 Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan deblocking filter demi kecepatan ringan tanpa menyadari artefak kotak akan ikut menular ke frame P dan B berikutnya.</p>
</details>
<details open>
<summary><h3>E. Optimasi Rate-Distortion (RDO) dan Pengali Lagrange</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara encoder modern memutuskan mode terbaik secara matematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan pemilihan mode blok optimal menggunakan fungsi biaya Lagrangian J = D + lambda * R (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Masalah minimasi distorsi D dengan batas anggaran bit R; penulisan ulang tanpa kendala menggunakan pengali Lagrange lambda; ketergantungan lambda pada nilai QP^2; biaya komputasi RDO di dalam encoder kompleks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rate-Distortion Optimization (RDO) adalah metode keputusan di dalam encoder yang menyeimbangkan galat rekonstruksi (D) dan jumlah bit pengodean (R) untuk memaksimalkan efisiensi kompresi keseluruhan (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>J = D + lambda * R; hubungan empiris H.264: lambda_MODE = 0,85 x 2^((QP - 12)/3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada QP = 24, pengali Lagrange bernilai lambda = 0,85 x 2^((24-12)/3) = 0,85 x 16 = 13,6. Bandingkan tiga kandidat mode blok: Mode A (D=180, R=10 -> J=316), Mode B (D=90, R=16 -> J=307,6), dan Mode C (D=60, R=25 -> J=400). Encoder memilih Mode B karena menghasilkan biaya Lagrangian J paling rendah (307,6). Latihan: Hitung nilai lambda pada QP = 30 dan tentukan mode terbaik di antara Mode X (D=300, R=6) dan Mode Y (D=150, R=10).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan kalkulus variasi kurva operasional laju-distorsi kontinu.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada setiap keputusan partisi CU HEVC (Bab 8) dan superblock AV1 (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Mengira parameter lambda bernilai konstan untuk semua QP; saat QP tinggi (bitrate ketat), lambda ikut membesar agar encoder lebih memprioritaskan hemat bit.</p>
</details>
</details>

<details open>
<summary><h2>Bab 4: Struktur GOP serta Tipe Frame I, P, B, dan IDR</h2></summary>
<p><strong>Catatan:</strong> Membahas urutan pengodean vs tampilan, ketergantungan referensi antar frame, serta dampak ukuran GOP terhadap seeking dan efisiensi.</p>
<details open>
<summary><h3>A. Karakteristik Frame I (Intra), P (Predicted), dan B (Bi-Predicted)</h3></summary>
<p><strong>Catatan:</strong> Membedakan efisiensi bit dan peran referensi ketiga tipe frame fundamental.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan ukuran bit rata-rata dan arah referensi frame I, P, dan B dalam satu urutan video (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Frame I hanya memakai prediksi spasial (terbesar, mendukung akses acak); Frame P memakai referensi ke belakang (menengah); Frame B memakai referensi dua arah masa lalu dan masa depan (terkecil, menuntut reordering).</p>
<h4>Definisi &amp; notasi</h4>
<p>Frame I dikodekan mandiri tanpa merujuk frame lain, frame P merujuk satu atau lebih frame sebelumnya, sedangkan frame B menggabungkan prediksi dari frame sebelum dan sesudahnya (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran relatif tipikal per frame: I : P : B kira-kira 1 : 0,35 : 0,15 (bervariasi menurut gerak adegan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu frame I berukuran 120 KB, frame P sekitar 42 KB, dan frame B sekitar 18 KB, maka satu pola GOP pendek I-B-B-P-B-B-P-B-B-P (1 I, 3 P, 6 B = 10 frame) memakan 120 + 3(42) + 6(18) = 354 KB (rata-rata 35,4 KB/frame). Jika semua frame dikodekan sebagai I-frame, totalnya 1.200 KB (3,39 kali lebih boros). Latihan: Hitung total ukuran dan rata-rata KB/frame untuk GOP 8 frame (1 I, 3 P, 4 B) bila ukuran I = 100 KB, P = 30 KB, dan B = 12 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas B-frame hierarkis piramida secara mendalam hingga Subbab 4.E.</p>
<h4>Keterkaitan</h4>
<p>Menyambung mekanisme segmentasi HLS/DASH pada Bab 16 dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengira B-frame tidak pernah boleh dijadikan referensi oleh frame lain; pada H.264/HEVC modern, B-frame referensi sangat lazim digunakan.</p>
</details>
<details open>
<summary><h3>B. Closed GOP vs Open GOP dan Peran Frame IDR</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan implikasi akses acak, perpindahan bitrate adaptif (ABR), dan integritas segmen streaming.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan frame I biasa vs IDR (Instantaneous Decoder Refresh) serta menjelaskan mengapa Closed GOP wajib untuk streaming adaptif (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>IDR membersihkan Decoded Picture Buffer (DPB) sehingga frame sesudahnya dilarang merujuk ke masa lalu; Open GOP membolehkan leading B-frame merujuk ke GOP sebelumnya (lebih hemat bit namun merusak segmentasi switching); kewajiban alignment IDR pada segmen HLS/DASH.</p>
<h4>Definisi &amp; notasi</h4>
<p>Closed GOP menjamin tidak ada ketergantungan prediksi lintas batas GOP karena diawali frame IDR, sedangkan Open GOP mengizinkan frame tertentu di awal GOP merujuk ke frame akhir GOP sebelumnya (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi GOP (detik) = Ukuran_GOP_frame / fps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada video 30 fps dengan panjang segmen streaming HLS 2 detik, encoder wajib menempatkan IDR frame setiap 2 x 30 = 60 frame secara tetap (Closed GOP, keyint=60, scenecut=0). Jika encoder menaruh IDR secara acak akibat deteksi pergantian adegan tanpa penyelarasan, pemutar dapat gagal beralih resolusi mulus di batas 2 detik. Latihan: Tentukan jarak IDR (dalam frame) untuk Closed GOP berdurasi segmen 4 detik pada video 25 fps dan 60 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail penandaan CRA/BLA khusus pada HEVC secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat wajib pembagian segmen HLS (Bab 16) dan MPEG-DASH (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Memakai Open GOP pada ladder ABR sehingga terjadi glitch gambar hijau sesaat saat klien berpindah resolusi.</p>
</details>
<details open>
<summary><h3>C. Display Order (POC) vs Coding Order (DTS/PTS) dan Latensi</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa frame masa depan harus dikirim dan didekode lebih dulu dari frame B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ulang urutan pengodean (DTS) dari urutan tampilan (PTS) untuk pola I-B-B-P dan menghitung latensi reordering (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan Presentation Time Stamp (PTS) dan Decoding Time Stamp (DTS); Picture Order Count (POC) untuk melacak posisi tampilan; penundaan buffer minimal akibat jumlah B-frame berurutan (bframes).</p>
<h4>Definisi &amp; notasi</h4>
<p>Display order adalah urutan waktu frame ditampilkan ke layar, sedangkan coding order adalah urutan frame dienkode dan dikirim agar frame referensi selalu tiba sebelum frame yang membutuhkannya (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Latensi reordering minimal kira-kira = (N_B_maks) / fps (untuk B berurutan non-piramida) atau kedalaman piramida / fps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk urutan tampilan I0, B1, B2, P3, B4, B5, P6 pada 30 fps, frame P3 harus dikodekan sebelum B1 dan B2. Maka coding order menjadi: I0, P3, B1, B2, P6, B4, B5. Dengan 2 B-frame berurutan, decoder mengalami penundaan reordering minimal sebesar 2 / 30 = 66,7 ms (tidak cocok untuk game cloud ultra-low latency tanpa mode zero-delay). Latihan: Tuliskan coding order lengkap untuk urutan tampilan I0, B1, B2, B3, P4, B5, B6, B7, P8.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kompensasi latensi jaringan TCP/QUIC di luar latensi codec.</p>
<h4>Keterkaitan</h4>
<p>Menyambung timestamp kontainer MP4 dan MPEG-TS pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan DTS selalu lebih besar atau sama dengan PTS; dalam kehadiran B-frame, frame referensi memiliki DTS lebih awal dari PTS.</p>
</details>
<details open>
<summary><h3>D. Trade-off Panjang GOP terhadap Efisiensi Bitrate dan Seeking</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi pilihan GOP pendek (live/interactive) vs GOP panjang (VOD hemat penyimpanan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dampak frekuensi IDR frame terhadap lonjakan overhead bitrate total serta waktu pencarian (seeking) terburuk (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>GOP pendek (0,5–2 detik) mempercepat seeking, mengurangi zapping delay, namun menaikkan overhead I-frame; GOP panjang (4–10 detik) sangat efisien pada konten VOD namun memperlambat lompatan waktu pemutaran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Trade-off panjang GOP adalah keseimbangan antara efisiensi kompresi keseluruhan (menginginkan IDR jarang) dan responsivitas akses acak serta pemulihan galat jaringan (menginginkan IDR sering) (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead I-frame relatif per GOP sepanjang G: O_I = S_I / (S_I + (G - 1) * S_inter_rata).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan ukuran rata-rata I-frame = 150 KB dan rata-rata P/B-frame = 20 KB. Pada GOP pendek G = 30 (1 detik di 30 fps), total GOP adalah 150 + 29(20) = 730 KB (rata-rata 24,33 KB/frame; porsi I-frame 20,55%). Pada GOP panjang G = 150 (5 detik di 30 fps), totalnya 150 + 149(20) = 3.130 KB (rata-rata 20,87 KB/frame; turun 14,2%). Latihan: Hitung rata-rata KB/frame dan persentase porsi I-frame pada GOP G = 60 dan G = 300 menggunakan angka I = 150 KB dan P/B = 20 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyisipan IDR adaptif khusus deteksi scene cut.</p>
<h4>Keterkaitan</h4>
<p>Menyambung penetapan durasi segmen ABR platform YouTube dan Netflix Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memakai GOP 10 detik untuk siaran langsung interaktif berlatensi rendah sehingga penonton menunggu lama saat mulai memutar.</p>
</details>
<details open>
<summary><h3>E. Hierarchical B-Frames (Dyadic Pyramid) dan Keyframe Alt-Ref AV1</h3></summary>
<p><strong>Catatan:</strong> Membahas struktur GOP bertingkat modern yang meningkatkan efisiensi kompresi temporal secara signifikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja struktur temporal pyramid level 0–3 dan pengalokasian QP bertingkat di dalam GOP (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pemberian QP lebih rendah (kualitas lebih tinggi) pada frame level dasar piramida yang paling banyak dirujuk; penggunaan frame B non-referensi hanya pada tingkat daun tertinggi; konsep Alt-Ref Frame (ARF) tak-ditampilkan pada AV1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hierarchical B-frames menyusun frame B dalam beberapa lapisan ketergantungan temporal seperti piramida biner sehingga encoder dapat mengalokasikan kualitas lebih tinggi pada referensi utama (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk struktur mini-GOP dyadic ukuran 2^k (misalnya 8 atau 16), jumlah lapisan temporal = k + 1 (termasuk frame kunci level 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada mini-GOP ukuran 8 (frame 0 hingga 8), frame kunci level 0 berada di indeks 0 dan 8 (QP paling kecil, misalnya QP = 22). Level 1 adalah frame B4 (merujuk 0 & 8, QP = 24). Level 2 adalah B2 dan B6 (QP = 26). Level 3 adalah daun B1, B3, B5, B7 (QP = 28, tidak dirujuk frame lain). Pengalokasian QP bertingkat ini meningkatkan efisiensi tanpa menambah bitrate total. Latihan: Tentukan posisi indeks frame dan penetapan tingkat level (0–4) untuk struktur piramida dyadic mini-GOP ukuran 16.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rincian sintaks scalability layer ID HEVC.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pengodean temporal filtering dan ARF di AV1 Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan QP seragam ke seluruh frame di dalam mini-GOP sehingga bit terbuang pada frame daun yang tidak pernah dirujuk.</p>
</details>
</details>

<details open>
<summary><h2>Bab 5: Estimasi Gerak (Motion Estimation) dan Kompensasi Gerak (Motion Compensation)</h2></summary>
<p><strong>Catatan:</strong> Membahas pencarian blok terbaik, metrik pencocokan, akurasi sub-piksel, dan biaya komputasi estimasi gerak.</p>
<details open>
<summary><h3>A. Block Matching dan Vektor Gerak (Motion Vector)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan model translasi blok piksel dari frame referensi menuju frame saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung vektor gerak (mv_x, mv_y) dan energi residu SAD/SSE pada pencarian blok sederhana (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Asumsi translasi objek kaku dalam satu blok kecil; jendela pencarian (search range) [-R, +R]; kelebihan SAD dibanding MSE (tanpa perkalian); pengodean selisih vektor gerak (MVD = MV - MVP).</p>
<h4>Definisi &amp; notasi</h4>
<p>Block matching mencari posisi blok paling mirip pada frame referensi dalam rentang pencarian tertentu dan menyimpan perpindahannya sebagai vektor gerak dua dimensi (mv_x, mv_y) (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>SAD(u, v) = sum_x sum_y |F_k(x, y) - F_(k-1)(x + u, y + v)|; MVD = MV - MVP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah blok 16x16 memiliki 256 piksel. Jika kandidat vektor gerak (u, v) = (2, -1) menghasilkan selisih absolut rata-rata 3 per piksel, maka SAD = 256 x 3 = 768. Kandidat (0, 0) memiliki SAD = 1.420. Karena 768 < 1.420 dan selisih bit vektor kecil, encoder memilih (2, -1). Jika prediktor MV dari tetangga adalah MVP = (2, 0), maka selisih yang benar-benar dikodekan hanya MVD = (0, -1). Latihan: Hitung MVD jika vektor gerak aktual adalah (-5, 3) dan vektor prediktor tetangga adalah (-3, 4).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optical flow rapat berbasis piksel untuk visi komputer.</p>
<h4>Keterkaitan</h4>
<p>Menyambung mekanisme prediksi inter H.264 Bab 6 dan Merge/AMVP HEVC Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengodekan koordinat absolut vektor gerak tanpa mengurangkan prediktor tetangga (MVP) sehingga biaya header membengkak.</p>
</details>
<details open>
<summary><h3>B. Pencarian Penuh (Full Search) vs Algoritma Cepat (Diamond & Hexagon)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan beban komputasi eksak terhadap heuristik pencarian cepat praktis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah titik kandidat pencarian pada Full Search vs pencarian cepat Diamond/Hexagon (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Full Search memeriksa seluruh (2R + 1)^2 lokasi (lambat, optimal); Diamond Search (DS) dan Hexagon Search (HEX) memanfaatkan bias gerak pusat; pengurangan evaluasi hingga > 95% dengan penurunan kualitas minimal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma pencarian gerak cepat membatasi evaluasi titik kandidat pada pola geometris adaptif untuk menghindari beban komputasi kuadratik dari Full Search (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kandidat Full Search per blok = (2R + 1)^2; operasi SAD absolut per frame = N_blok x B^2 x (2R + 1)^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada rentang pencarian R = 16 piksel, Full Search mengevaluasi (2 x 16 + 1)^2 = 33^2 = 1.089 titik kandidat per blok. Untuk video 1920x1080 (8.160 blok 16x16), jumlah evaluasi total mencapai 8.160 x 1.089 = 8.886.240 pencocokan blok per frame. Algoritma Hexagon Search rata-rata hanya memeriksa ~25 titik/blok, memangkas komputasi sebesar (1.089 - 25)/1.089 = 97,70%. Latihan: Hitung jumlah kandidat Full Search per blok dan total untuk seluruh frame 1280x720 (3.600 blok 16x16) jika R = 32 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimalisasi SIMD AVX2 atau akselerasi GPU khusus motion estimation.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbedaan waktu encoding antar preset x264/x265/SVT-AV1 Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan search range terlalu sempit (misalnya R = 4) pada video olahraga bergerak cepat sehingga estimasi gerak gagal melacak objek.</p>
</details>
<details open>
<summary><h3>C. Estimasi Gerak Sub-Piksel: Half-Pel dan Quarter-Pel (qpel)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana interpolasi presisi seperempat piksel menekan residu tepi tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung peningkatan jumlah kisi pencarian dan peran filter interpolasi separuh/seperempat piksel pada H.264/HEVC (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Pergerakan kamera nyata jarang tepat kelipatan integer piksel; filter 6-tap Wiener pada H.264 (half-pel) dan 8-tap DCT-IF pada HEVC (luma qpel); kompromi tambahan memori vs pengurangan energi residu signifikan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sub-pixel motion estimation memperhalus posisi vektor gerak hingga pecahan setengah atau seperempat piksel melalui filter interpolasi spasial agar batas tepi objek bergerak sejajar presisi (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Satu satuan integer piksel = 4 satuan qpel (presisi 0,25 piksel); pada AV1 mendukung hingga 1/8 piksel (8 satuan per piksel penuh).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tepi objek bergeser sejauh 2,75 piksel ke kanan dan -1,25 piksel ke bawah. Dalam pengodean vektor qpel integer, nilai yang disimpan adalah (mv_x, mv_y) = (2,75 x 4, -1,25 x 4) = (11, -5). Pada pengodean 1/8-pel AV1, nilainya (22, -10), membutuhkan 1 bit tambahan per komponen untuk presisi ekstra. Latihan: Konversikan pergeseran (-3,5, 4,25) piksel ke dalam unit integer qpel (1/4-pel) dan 1/8-pel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan koefisien polinomial filter Wiener 6-tap/8-tap secara analitis penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyambung presisi vektor gerak pada HEVC Bab 9 dan AV1 Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengira vektor gerak sub-piksel selalu lebih buruk karena membutuhkan lebih banyak bit; pengurangan residu transformasi jauh melampaui biaya 2 bit pecahan.</p>
</details>
<details open>
<summary><h3>D. Weighted Prediction untuk Transisi Fade-In dan Fade-Out</h3></summary>
<p><strong>Catatan:</strong> Membahas penskalaan luminansi linier pada prediksi inter agar transisi pencahayaan tidak memaksa I-frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung residu sebelum dan sesudah penerapan weighted prediction pada adegan perubahan kecerahan global (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Kegagalan block matching murni pada adegan fade-to-black atau kilatan cahaya; rumus linier p_baru = w * p + o; penghematan besar saat transisi film.</p>
<h4>Definisi &amp; notasi</h4>
<p>Weighted prediction memodifikasi blok hasil kompensasi gerak dengan faktor pengali (w) dan offset (o) guna mengikuti perubahan kecerahan global tanpa menumpuk residu transformasi (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>p_w(x, y) = clip(round(w * p(x, y) + o), 0, 255).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah adegan mengalami fade-out 50% (setiap piksel frame kini bernilai setengah dari frame referensi). Pada satu blok datar bernilai referensi p = 180 dan aktual f = 90, prediksi biasa menghasilkan residu besar 90 - 180 = -90 di seluruh frame. Dengan weighted prediction (w = 0,5, o = 0), prediksi berubah menjadi 0,5 x 180 = 90 sehingga residu langsung turun menjadi 0. Latihan: Tentukan nilai prediksi dan residu untuk piksel aktual f = 135 terhadap referensi p = 200 bila digunakan w = 0,6 dan o = 10.</p>
<h4>Batas Cakupan</h4>
<p>Hanya efektif untuk perubahan kecerahan global atau per-slice, bukan bayangan lokal tajam.</p>
<h4>Keterkaitan</h4>
<p>Menyambung fitur lanjutan inter coding H.264/HEVC Bab 6 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bahwa weighted prediction pada H.264 Main/High berbeda dukungan sintaksnya dengan Baseline Profile.</p>
</details>
<details open>
<summary><h3>E. Occlusion, Disocclusion, dan Kegagalan Model Translasi</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi keterbatasan kompensasi gerak translasi murni saat objek berputar atau tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kondisi munculnya area terbuka baru (disocclusion), rotasi, dan zoom yang memaksa partisi kecil atau mode intra (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Kegagalan model translasi murni pada rotasi, zoom, dan bayangan bergerak; fenomena area baru terbuka di balik objek (disocclusion) yang tidak punya kecocokan di masa lalu; peran B-frame referensi masa depan dan model affine/warped motion AV1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Disocclusion adalah kemunculan piksel latar baru di frame saat ini yang sebelumnya tertutup objek di frame referensi sehingga tidak dapat diprediksi secara translasi dari masa lalu (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model transformasi affine 2D (6 parameter): x' = a*x + b*y + t_x; y' = c*x + d*y + t_y (melampaui translasi 2 parameter t_x, t_y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat kamera melakukan zoom-in seragam sebesar 10% dari pusat frame, piksel pada koordinat (x, y) = (200, 100) dari pusat berpindah ke (220, 110) — selisih (+20, +10), sedangkan piksel di (-200, 100) berpindah ke (-220, 110) — selisih (-20, +10). Prediksi translasi tunggal gagal mewakili kedua sisi sekaligus, sedangkan model affine 6 parameter memprediksi keduanya secara eksak. Latihan: Hitung perpindahan vektor (dx, dy) untuk koordinat (150, -80) dari pusat pada zoom-out 20% (skala 0,8).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi solver affine non-linear penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi fitur warped motion dan compound prediction AV1 pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penambahan resolusi pencarian translasi semata dapat menyelesaikan galat rotasi dan zoom kamera.</p>
</details>
</details>

<details open>
<summary><h2>Bab 6: H.264/AVC: Macroblock, Prediksi Intra 4x4/16x16, dan Multi-Reference</h2></summary>
<p><strong>Catatan:</strong> Membedah struktur pengodean dasar H.264/AVC dari pemecahan macroblock 16x16 hingga prediksi spasial dan referensi banyak frame.</p>
<details open>
<summary><h3>A. Anatomi Macroblock 16x16 dan Pohon Partisi Inter (16x16 hingga 4x4)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pembagian macroblock untuk menyesuaikan ukuran blok terhadap kompleksitas gerak lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan seluruh opsi partisi inter macroblock H.264 (16x16, 16x8, 8x16, 8x8, dan sub-8x8) serta jumlah vektor gerak maksimumnya (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Ukuran luma 16x16 dan chroma 8x8 (format 4:2:0); pembagian macroblock menjadi 1, 2, atau 4 partisi; pembagian lanjutan sub-macroblock 8x8 menjadi 8x4, 4x8, atau 4x4; batas maksimum 16 vektor gerak per macroblock.</p>
<h4>Definisi &amp; notasi</h4>
<p>Macroblock adalah unit pemrosesan dasar berukuran 16x16 sampel luma (beserta dua blok chroma 8x8 pada 4:2:0) di dalam standar H.264/AVC (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total vektor gerak (MV) per macroblock jika seluruh 4 blok 8x8 dipecah menjadi 4x4: 4 x 4 = 16 MV (hingga 32 MV pada B-slice dua arah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah macroblock berlatar dinding statis, encoder cukup memakai satu partisi 16x16 (1 vektor gerak). Sebaliknya, pada tepi pemain sepak bola yang bergerak cepat di depan papan iklan, encoder memecah macroblock menjadi empat blok 8x8, dan salah satunya dibagi lagi menjadi empat blok 4x4 sehingga menghasilkan 3 + 4 = 7 vektor gerak unik. Latihan: Tentukan jumlah total partisi dan vektor gerak satu arah jika dua blok 8x8 tetap utuh, satu dipecah menjadi dua blok 8x4, dan satu lagi dipecah menjadi empat blok 4x4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perluasan ukuran blok 32x32/64x64 yang baru hadir pada HEVC Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menyambung blok matching Bab 5 dan menjadi pembanding terhadap struktur quadtree HEVC Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira macroblock H.264 selalu memiliki satu vektor gerak saja.</p>
</details>
<details open>
<summary><h3>B. Prediksi Intra Luma 4x4 (9 Mode Arah) dan Intra 16x16</h3></summary>
<p><strong>Catatan:</strong> Membahas ekstrapolasi piksel batas kiri dan atas untuk meredam residu spasial frame I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan 9 mode arah prediksi Intra 4x4 dan 4 mode Intra 16x16 (vertical, horizontal, DC, plane) pada H.264/AVC (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Intra 4x4 untuk daerah bertekstur/tepi tajam (1 DC + 8 arah sudut seperti vertikal, horizontal, diagonal down-left/right); Intra 16x16 untuk daerah halus; Intra 8x8 eksklusif High Profile; prediksi mode paling mungkin (MPM) untuk menghemat bit header.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prediksi intra terarah H.264 memprediksi setiap piksel di dalam blok dengan mengekstrapolasi sampel batas atas dan kiri yang sudah lebih dulu direkonstruksi sepanjang sudut arah tertentu (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mode 2 (DC) pada blok 4x4: p(x, y) = round((sum 4 piksel atas + sum 4 piksel kiri) / 8); untuk mode sudut vertikal p(x, y) = sampel_atas[x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan 4 piksel batas atas adalah A=[100, 104, 108, 112] dan 4 piksel batas kiri adalah L=[96, 92, 88, 84]. Nilai prediksi mode DC adalah round((424 + 360) / 8) = round(784 / 8) = 98. Untuk mode vertikal, setiap baris blok 4x4 diisi [100, 104, 108, 112]. Jika piksel baris pertama aktual adalah [101, 103, 107, 112], residu mode vertikal hanya [+1, -1, -1, 0] (SAD baris = 3), jauh lebih kecil daripada mode DC. Latihan: Hitung nilai prediksi mode DC jika A = [60, 62, 64, 66] dan L = [58, 60, 62, 64].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prediksi intra sudut halus 35 mode HEVC yang dikaji pada Bab 9.A.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan intra vs inter Bab 3.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan sampel batas kanan atau bawah yang belum didekode pada pemindaian raster kiri-ke-kanan, atas-ke-bawah.</p>
</details>
<details open>
<summary><h3>C. Multi-Reference Motion Compensation dan Decoded Picture Buffer (DPB)</h3></summary>
<p><strong>Catatan:</strong> Membahas penggunaan hingga 16 frame referensi untuk menangani gerak berulang dan oklusi sesaat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kebutuhan memori Decoded Picture Buffer (DPB) berdasarkan resolusi dan jumlah frame referensi (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Penyimpanan beberapa frame sebelumnya dalam DPB (indeks ref_idx); keunggulan saat objek sempat tertutup lalu muncul kembali atau getaran kamera; dampak ukuran memori DPB terhadap batas Level H.264.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multi-reference motion compensation mengizinkan setiap partisi inter memilih frame referensi optimal dari daftar beberapa frame yang sudah didekode di dalam Decoded Picture Buffer (DPB) (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran memori DPB 4:2:0 8-bit = N_ref x W x H x 1,5 byte (dibulatkan sesuai alokasi padding macroblock).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada video 1920x1080 4:2:0 8-bit (padding tinggi ke 1.088), satu frame referensi memakan 1.920 x 1.088 x 1,5 = 3.133.440 byte (3,13 MB). Jika encoder menggunakan 4 frame referensi aktif, kebutuhan DPB dasar sebesar 4 x 3,13 = 12,53 MB. Level 4.1 membatasi ukuran DPB maksimum sehingga hanya mampu menampung sekitar 4 referensi untuk 1080p. Latihan: Hitung kebutuhan memori DPB minimum (MB) untuk video 1280x720 4:2:0 8-bit dengan 6 frame referensi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skema long-term reference frame khusus konferensi video.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pembahasan batas Level H.264 pada Bab 1.F.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan 16 frame referensi pada 1080p tanpa memeriksa apakah Level perangkat keras target mengizinkan DPB sebesar itu.</p>
</details>
<details open>
<summary><h3>D. Mode SKIP, Direct Mode, dan Penghematan Overhead Gerak</h3></summary>
<p><strong>Catatan:</strong> Membahas cara H.264 mengodekan daerah diam atau bergerak seragam hampir tanpa biaya bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan syarat pengaktifan mode SKIP pada P-slice dan Direct Mode pada B-slice serta penghematan bitnya (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Mode P_Skip tidak mengirim vektor gerak maupun koefisien residu (menyalin prediksi median MVP langsung); Direct Mode temporal/spasial pada B-slice menurunkan MV dua arah dari frame referensi; dominasi SKIP pada latar belakang statis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mode SKIP adalah pengodean hemat ekstrem pada H.264 di mana seluruh macroblock direkonstruksi langsung dari prediksi vektor gerak tanpa menyertakan selisih vektor maupun data residu transformasi (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan bit blok SKIP: R_skip kira-kira 1 bit/macroblock (run-length di CAVLC/flag di CABAC) vs puluhan bit untuk P_16x16 normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada video presentasi kuliah 1080p (8.160 macroblock), 85% layar (6.936 macroblock) berupa papan tulis diam. Jika 6.936 blok tersebut dikodekan sebagai SKIP (~1 bit/blok), totalnya hanya ~6.936 bit (0,87 KB/frame). Bandingkan bila dikodekan normal rata-rata 40 bit/blok yang menghabiskan 277.440 bit (34,68 KB/frame, 40 kali lebih boros). Latihan: Hitung penghematan byte per frame jika 70% dari 3.600 macroblock video 720p beralih dari 35 bit/blok ke mode SKIP 1 bit/blok.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perluasan Merge Mode yang lebih umum pada HEVC Bab 9.B.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengodean vektor gerak diferensial Bab 5.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mode SKIP selalu menghasilkan vektor gerak (0, 0); sebenarnya SKIP menggunakan vektor prediktor median (MVP) yang bisa tidak nol.</p>
</details>
<details open>
<summary><h3>E. FMO, Slice Groups, dan Ketahanan Galat Transmisi H.264</h3></summary>
<p><strong>Catatan:</strong> Membahas pemisahan frame menjadi slice independen untuk membatasi dampak kehilangan paket jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi multi-slice dan Flexible Macroblock Ordering (FMO) dalam mencegah perambatan galat (error propagation) (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Pecah frame menjadi slice agar satu paket UDP/RTP hilang hanya merusak sebagian frame; FMO pola papan catur (checkerboard) memudahkan error concealment tetangga; trade-off penurunan efisiensi kompresi akibat pemutusan prediksi lintas slice.</p>
<h4>Definisi &amp; notasi</h4>
<p>Slice adalah segmen mandiri di dalam satu frame H.264 yang tidak boleh menggunakan prediksi intra atau vektor gerak dari slice lain, sehingga dapat didekode terpisah bila terjadi kehilangan paket (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran payload rata-rata per slice untuk jaringan MTU 1.500 byte (dikurangi header IP/UDP/RTP ~40–60 byte) <= 1.400 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah I-frame berukuran 42 KB dikirim melalui jaringan VoIP/RTP dengan batas MTU 1.400 byte per paket. Jika seluruh I-frame dijadikan satu slice tunggal, hilangnya 1 paket dari 30 paket dapat merusak seluruh sisa frame. Dengan membagi I-frame menjadi 30 slice berukuran <= 1.400 byte, kehilangan 1 paket hanya memengaruhi 1/30 = 3,33% area frame. Latihan: Tentukan jumlah slice minimum agar sebuah P-frame 18,5 KB muat ke dalam paket bermuatan maksimum 1.200 byte.</p>
<h4>Batas Cakupan</h4>
<p>FMO jarang dipakai pada streaming berbasis TCP/HTTP (HLS/DASH) karena paket yang hilang otomatis dikirim ulang oleh TCP.</p>
<h4>Keterkaitan</h4>
<p>Menyambung struktur paketisasi NAL unit Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan puluhan slice per frame pada streaming VOD HTTP yang tidak memerlukan ketahanan paket hilang UDP sehingga membuang efisiensi kompresi.</p>
</details>
</details>

<details open>
<summary><h2>Bab 7: H.264/AVC: Transformasi Integer 4x4, Kuantisasi QP, CAVLC/CABAC, dan Deblocking</h2></summary>
<p><strong>Catatan:</strong> Membedah jalur transformasi eksak, pengodean entropi adaptif, serta filter deblocking in-loop H.264/AVC.</p>
<details open>
<summary><h3>A. Transformasi Integer 4x4 Berbasis DCT dan Hadamard DC</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan H.264 mengganti DCT 8x8 floating-point dengan transformasi integer 4x4 bebas mismatch.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung keluaran forward transformasi integer 4x4 H.264 menggunakan hanya penjumlahan dan geser bit (bit-shift) (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Eliminasi perbedaan hasil (IDCT mismatch) antar chip decoder; pengurangan artefak dering (ringing) pada tepi tajam; transformasi Hadamard 4x4 sekunder untuk koefisien DC pada mode Intra 16x16 dan 2x2 untuk DC chroma.</p>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi integer 4x4 H.264 adalah pendekatan rasional DCT yang menggunakan matriks elemen integer kecil agar seluruh operasi perkalian cukup dieksekusi dengan penjumlahan, pengurangan, dan pergeseran bit biner (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks inti C_f = [[1, 1, 1, 1], [2, 1, -1, -2], [1, -1, -1, 1], [1, -2, 2, -1]]; Y = C_f * X * C_f^T (faktor skala diserap ke kuantisasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji vektor baris residu datar X_baris = [4, 4, 4, 4]^T. Perkalian C_f * X_baris menghasilkan: baris 1 = 16 (DC), baris 2 = 0, baris 3 = 0, baris 4 = 0. Tidak ada satu pun operasi floating-point atau pembagian yang dilakukan, dan seluruh energi tepat berkumpul di komponen DC. Latihan: Hitung hasil perkalian C_f * [10, 8, 6, 4]^T secara eksak.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas varian transformasi integer 8x8 yang tersedia di High Profile.</p>
<h4>Keterkaitan</h4>
<p>Menyambung dasar teori DCT dari Buku 24 menuju optimasi perangkat keras video.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keluaran C_f * X * C_f^T langsung merupakan magnitudo DCT ortonormal tanpa faktor normalisasi yang diserap ke tahap kuantisasi.</p>
</details>
<details open>
<summary><h3>B. Kuantisasi Integer, Faktor MF/V, dan Pengaturan QP 0–51</h3></summary>
<p><strong>Catatan:</strong> Membahas implementasi kuantisasi H.264 yang menyatukan skala normalisasi transformasi ke dalam tabel periodik mod 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja pembulatan kuantisasi bebas pembagian menggunakan matriks pengali MF dan bit-shift qbits (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Penggabungan faktor skala transformasi PF ke dalam tabel periodik QP mod 6 (hanya 6 baris tabel!); penggunaan offset pembulatan f (1/3 untuk intra, 1/6 untuk inter) untuk bias zona nol; penurunan langsung ke bit-shift kanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kuantisasi integer H.264 memadatkan koefisien transformasi menggunakan perkalian tabel skalar MF(QP mod 6) dan pergeseran bit kanan qbits = 15 + floor(QP / 6) guna menghindari operasi pembagian perangkat keras yang mahal (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Z = sign(W) x ((|W| x MF + f) >> qbits); dekuantisasi: W' = Z x V x 2^(floor(QP / 6)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan QP = 18 (QP mod 6 = 0, floor(18/6) = 3, maka qbits = 18). Untuk posisi DC (0,0) pada mode Intra, nilai MF = 13.107 dan offset f = 2^18 / 3 = 87.381. Jika koefisien transformasi W = 200, maka (200 x 13.107 + 87.381) >> 18 = (2.621.400 + 87.381) / 262.144 = 2.708.781 >> 18 = 10. Latihan: Hitung nilai Z untuk koefisien W = -120 pada kondisi QP = 18, posisi (0,0), mode Intra yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas penggunaan custom quantization scaling matrices pada High Profile.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat eksponensial Qstep terhadap QP pada Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bias zona nol (dead-zone) yang lebih lebar pada mode inter (f = 1/6) dibanding intra (f = 1/3).</p>
</details>
<details open>
<summary><h3>C. Pengodean Entropi CAVLC (Baseline Profile)</h3></summary>
<p><strong>Catatan:</strong> Membahas pengodean panjang variabel adaptif konteks yang ringan untuk perangkat berdaya rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan komponen sintaks CAVLC (coeff_token, trailing_ones, levels, total_zeros, run_before) pada blok 4x4 (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Eksploitasi banyaknya deretan angka nol dan angka +/-1 di akhir pemindaian zig-zag; pemilihan tabel VLC adaptif berdasarkan jumlah koefisien tak-nol blok tetangga (nC); efisiensi komputasi tinggi dibanding CABAC.</p>
<h4>Definisi &amp; notasi</h4>
<p>CAVLC (Context-Adaptive Variable-Length Coding) adalah metode pengodean entropi lossless H.264 yang menyusun koefisien blok 4x4 secara mundur dari frekuensi tinggi ke rendah menggunakan kode Huffman adaptif konteks (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan pengodean 5 elemen CAVLC: coeff_token -> tanda trailing_ones -> nilai level tersisa -> total_zeros -> run_before.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah zig-zag scan, blok 4x4 memiliki deretan koefisien [0, 3, -1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]. Total koefisien tak-nol adalah 3, dan terdapat 2 angka +/-1 berurutan di ujung akhir (trailing_ones = 2). Jumlah angka nol di antara koefisien pertama dan terakhir yang tak-nol (total_zeros) adalah 1 (indeks 0) + 2 (indeks 3,4) = 3. Latihan: Tentukan total_coeffs, trailing_ones, dan total_zeros untuk deretan [2, 0, -1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0].</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyalin tabel bit lookup CAVLC lengkap yang panjang.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding efisiensi langsung terhadap CABAC pada Subbab 7.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan penyandian level CAVLC secara maju dari DC ke AC tinggi, padahal CAVLC mengodekannya mundur.</p>
</details>
<details open>
<summary><h3>D. Pengodean Entropi CABAC (Main dan High Profile)</h3></summary>
<p><strong>Catatan:</strong> Membahas pengodean aritmetika biner adaptif konteks yang menghemat 9–14% bitrate dibanding CAVLC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tiga tahapan pipeline CABAC (binarization, context modeling, binary arithmetic coding) serta keunggulan efisiensi bitnya (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Binarisasi simbol sintaks (unary, truncated unary, Exp-Golomb); pemodelan konteks adaptif yang memperbarui probabilitas secara real-time per simbol; aritmetika biner cepat M-coder; selisih efisiensi 9–14% dibanding CAVLC.</p>
<h4>Definisi &amp; notasi</h4>
<p>CABAC (Context-Adaptive Binary Arithmetic Coding) adalah metode pengodean entropi utama H.264/HEVC yang memetakan simbol sintaks ke biner lalu mengompresinya memakai model probabilitas adaptif (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan rata-rata CABAC terhadap CAVLC: R_CABAC kira-kira (0,86 sampai 0,91) x R_CAVLC pada kualitas video setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aliran video 1080p yang dikodekan H.264 Baseline (CAVLC) membutuhkan bitrate 6,0 Mbps untuk mencapai PSNR 38 dB. Ketika dialihkan ke Main Profile dengan CABAC aktif (penghematan tipikal 12%), bitrate turun menjadi 6,0 x 0,88 = 5,28 Mbps pada PSNR yang sama — menghemat 0,72 Mbps (324 MB per jam tayangan). Latihan: Hitung penghematan ukuran berkas per 2 jam film bila bitrate 8 Mbps (CAVLC) turun 10% menggunakan CABAC.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas paralelisasi cabac-bypass atau sub-bitstream HEVC.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan kecepatan parsing entropi terhadap ANS di AV1 Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Baseline Profile (CAVLC) untuk streaming VOD modern karena mengira semua ponsel masih tidak mendukung CABAC.</p>
</details>
<details open>
<summary><h3>E. In-Loop Deblocking Filter dan Nilai Boundary Strength (Bs)</h3></summary>
<p><strong>Catatan:</strong> Membahas mekanisme peredaman garis batas kotak 4x4 dan 16x16 tanpa mengaburkan tepi objek nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan nilai Boundary Strength (Bs = 0..4) serta membedakan batas blok semu vs tepi objek asli berdasarkan ambang alpha/beta (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Lima tingkat kekuatan filter Bs (0 = tanpa filter, 4 = filter terkuat pada tepi intra macroblock); perbandingan gradien piksel lintas batas |p0 - q0| < alpha terhadap ambang QP; perlindungan tepi objek asli.</p>
<h4>Definisi &amp; notasi</h4>
<p>In-loop deblocking filter H.264 adalah filter adaptif yang dijalankan pada setiap batas blok 4x4 dan 16x16 untuk menghaluskan artefak blocking akibat kuantisasi kasar sembari menjaga ketajaman tepi objek sejati (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat pengaktifan filter (untuk Bs > 0): |p0 - q0| < alpha(QP) DAN |p1 - p0| < beta(QP) DAN |q1 - q0| < beta(QP).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suatu batas blok vertikal dengan QP = 26, ambang batas misalnya alpha = 15 dan beta = 6. Misalkan piksel di kiri batas [p1, p0] = [100, 102] dan di kanan [q0, q1] = [110, 111]. Cek gradien: |102 - 110| = 8 < 15, |100 - 102| = 2 < 6, dan |111 - 110| = 1 < 6. Seluruh syarat terpenuhi, sehingga disimpulkan ini adalah artefak batas blok dan filter diaktifkan. Bila q0 = 150 (|102 - 150| = 48 >= 15), itu adalah tepi objek asli sehingga tidak dikaburkan. Latihan: Tentukan apakah deblocking aktif untuk [p1, p0] = [50, 58] dan [q0, q1] = [66, 67] bila alpha = 15 dan beta = 6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tabel parameter offset deblocking (deblock alpha:beta) khusus tuning x264 film grain.</p>
<h4>Keterkaitan</h4>
<p>Menyambung konsep loop filtering HEVC (SAO) Bab 9.D dan CDEF AV1 Bab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus deblocking filter tanpa memahami perannya sebagai pembersih frame referensi di dalam loop DPB.</p>
</details>
</details>

<details open>
<summary><h2>Bab 8: HEVC/H.265: Struktur CTU, Coding Unit (CU), PU, dan TU Quadtree</h2></summary>
<p><strong>Catatan:</strong> Membedah revolusi partisi rekursif fleksibel HEVC yang menggantikan macroblock tetap 16x16 H.264.</p>
<details open>
<summary><h3>A. Coding Tree Unit (CTU) dan Partisi Quadtree Rekursif</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pembagian blok besar 64x64 secara adaptif hingga 8x8 mengikuti kompleksitas visual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan peran CTU/CTB terhadap macroblock H.264 serta menghitung kedalaman pohon quadtree CU (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>CTU terdiri dari 1 CTB luma (16x16, 32x32, atau umumnya 64x64) dan 2 CTB chroma (8x8, 16x16, atau 32x32); pembagian quadtree rekursif menggunakan flag split_cu_flag; penghematan besar di latar polos video 4K.</p>
<h4>Definisi &amp; notasi</h4>
<p>Coding Tree Unit (CTU) adalah unit pengodean akar pada HEVC yang dapat berukuran hingga 64x64 piksel luma dan dipecah secara rekursif menjadi Coding Unit (CU) yang lebih kecil sesuai struktur quadtree (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran sisi CU pada kedalaman d (dengan CTU = 64x64): S_d = 64 / 2^d (d=0 -> 64, d=1 -> 32, d=2 -> 16, d=3 -> 8).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah area langit biru mulus seluas 64x64 di dalam frame 4K cukup direpresentasikan sebagai 1 buah CU 64x64 (memerlukan hanya 1 header mode), menggantikan 16 macroblock 16x16 terpisah pada H.264 (menghemat 15/16 = 93,75% overhead blok). Jika terdapat sudut bangunan rumit, satu kuadran 32x32 dapat dipecah menjadi 4 blok 16x16, dan satu di antaranya menjadi 4 blok 8x8. Latihan: Jika satu CTU 64x64 memiliki 3 blok 32x32 utuh dan kuadran keempat dipecah seluruhnya menjadi blok 8x8, berapa total leaf CU yang terbentuk?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas partisi MTT/QTBT (Quadtree plus Binary/Ternary Tree) milik penerus VVC/H.266.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan jumlah blok terhadap H.264 pada Bab 1.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua CTU pada video 4K otomatis berukuran 64x64 tanpa memperhatikan opsi konfigurasi encoder CTU 32x32.</p>
</details>
<details open>
<summary><h3>B. Pemisahan Konsep CU (Keputusan), PU (Prediksi), dan TU (Transformasi)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan arsitektur modular tiga lapis HEVC yang memisahkan unit keputusan, prediksi, dan transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan perbedaan fungsi CU, Prediction Unit (PU), dan Transform Unit (TU) serta aturan nesting di dalamnya (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>CU sebagai wadah keputusan intra/inter; PU sebagai wadah vektor gerak atau mode intra (mencakup Asymmetric Motion Partitioning / AMP); TU sebagai wadah transformasi residu berbasis Residual Quadtree (RQT) hingga ukuran 32x32.</p>
<h4>Definisi &amp; notasi</h4>
<p>HEVC memisahkan tiga konsep yang dahulu menyatu di macroblock H.264 menjadi CU (pembagian wilayah), PU (struktur prediksi spasial/temporal), dan TU (ukuran blok transformasi dan kuantisasi residu) (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran maksimum TU <= ukuran CU (dibatasi 32x32); ukuran TU dapat melintasi batas PU inter dalam satu CU yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah CU inter berukuran 32x32 yang melintasi batas garis miring antara objek bergerak dan latar diam, encoder memilih 2 PU asimetris (24x32 dan 8x32). Untuk mengodekan residunya, encoder dapat membagi TU menjadi 4 blok 16x16 secara independen tanpa terikat garis pemisah PU 24/8. Latihan: Sebutkan berapa jumlah maksimum TU berukuran 4x4 yang bisa muat di dalam satu CU berukuran 16x16.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembatasan khusus chroma TU 4x4 minimum pada format 4:2:0.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemahaman Transformasi 32x32 dan DST 4x4 Subbab 8.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan batas Transform Unit (TU) selalu identik dengan batas Prediction Unit (PU).</p>
</details>
<details open>
<summary><h3>C. Asymmetric Motion Partitioning (AMP) pada Prediksi Inter</h3></summary>
<p><strong>Catatan:</strong> Membahas pemecahan blok tidak seimbang (1:3 dan 3:1) untuk mengikuti tepi objek nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan seluruh 8 mode partisi PU inter HEVC termasuk 4 mode AMP (2NxnU, 2NxnD, nLx2N, nRx2N) (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Mode simetris: 2Nx2N, 2NxN, Nx2N, NxN (hanya CU terkecil); mode asimetris AMP: potongan seperempat atas/bawah/kiri/kanan pada CU >= 16x16; pengurangan residu di sekitar garis batas objek ramping.</p>
<h4>Definisi &amp; notasi</h4>
<p>Asymmetric Motion Partitioning (AMP) memungkinkan pemisahan sebuah CU inter menjadi dua persegi panjang tak-simetris dengan rasio luas 1:3 atau 3:1 untuk membatasi gerak objek tanpa memaksa pembagian quadtree lebih dalam (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dimensi AMP pada CU ukuran 2N x 2N: horizontal = (2N x N/2) + (2N x 3N/2); vertikal = (N/2 x 2N) + (3N/2 x 2N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada CU berukuran 32x32 (2N = 32, N = 16), mode asimetris nLx2N membaginya menjadi strip kiri ramping 8x32 (luas 256 piksel = 25%) dan blok kanan besar 24x32 (luas 768 piksel = 75%). Hal ini menghemat biaya pohon quadtree dibanding harus memecah seluruh 32x32 menjadi empat blok 16x16. Latihan: Tentukan ukuran piksel kedua partisi PU pada mode 2NxnD untuk sebuah CU berukuran 64x64.</p>
<h4>Batas Cakupan</h4>
<p>Mode AMP tidak diizinkan untuk CU berukuran 8x8 karena keterbatasan overhead pensinyalan.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan partisi blok kompleks milik AV1 Bab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mode AMP dapat diterapkan pada prediksi intra; AMP hanya berlaku untuk prediksi inter.</p>
</details>
<details open>
<summary><h3>D. Transformasi Integer Multi-Ukuran (4x4 hingga 32x32) dan DST 4x4</h3></summary>
<p><strong>Catatan:</strong> Membahas keunggulan transformasi besar 32x32 untuk area halus dan DST khusus untuk residu intra 4x4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan ukuran blok transformasi HEVC (4x4, 8x8, 16x16, 32x32) dan alasan penggunaan DST pada blok intra luma 4x4 (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Core DCT integer untuk 4x4 hingga 32x32; keunggulan 32x32 pada konten 4K mulus; pengenalan Discrete Sine Transform (DST-VII) khusus intra luma 4x4 karena galat prediksi intra cenderung membesar menjauhi batas referensi; transform skip mode untuk teks layar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Residual Quadtree (RQT) HEVC mengizinkan pemilihan ukuran transformasi adaptif mulai 4x4 hingga 32x32 serta penggunaan DST 4x4 untuk memaksimalkan pemadatan energi residu intra dekat batas referensi (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan biaya perkalian naif DCT 1D per baris: 4x4 = 16 ops vs 32x32 = 1.024 ops (dioptimalkan dengan butterfly menjadi lebih ringan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah blok residu langit 32x32 hanya memiliki 1 koefisien DC dan sedikit energi frekuensi rendah pada DCT 32x32, sedangkan pada 64 blok terpisah 4x4 harus mengirim 64 koefisien DC berbeda. Pada blok tepi intra 4x4, residu di piksel terjauh (baris ke-4) secara statistik lebih besar daripada baris ke-1 dekat referensi; DST yang fungsi basisnya memuncak menjauhi nol memadatkan energi ini lebih efektif dibanding DCT. Latihan: Berapa banyak blok DCT 4x4 yang setara luasnya dengan satu buah blok DCT 32x32?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan matriks ortogonal eksak 32x32 HEVC secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyambung penggunaan transformasi non-persegi ADST/TX pada AV1 Bab 11.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira DST 4x4 dipakai pada seluruh blok inter 4x4; HEVC hanya memakai DST 4x4 pada blok intra luma 4x4.</p>
</details>
<details open>
<summary><h3>E. Paralelisasi Decoding: Tiles dan Wavefront Parallel Processing (WPP)</h3></summary>
<p><strong>Catatan:</strong> Membahas mekanisme desain HEVC agar decoder multi-core mampu memutar video 4K/8K real-time.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan dan kompromi efisiensi kompresi antara Slice, Tiles, dan WPP pada HEVC (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Tiles membagi frame menjadi kisi kolom x baris CTU persegi panjang independen; WPP membolehkan tiap baris CTU diproses paralel dengan jeda 2 CTU dari baris di atasnya (menjaga konteks CABAC); keuntungan WPP tanpa pemutusan prediksi spasial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Wavefront Parallel Processing (WPP) adalah teknik paralelisasi HEVC yang mengizinkan decoding multi-thread per baris CTU sambil mewarisi state probabilitas CABAC dari CTU kedua pada baris tepat di atasnya (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kisi Tile C kolom x R baris, jumlah total tile = C x R; overhead WPP umumnya < 1% bitrate vs ~2–5% pada Tiles kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah frame 4K (3840x2160) terdiri atas 60 kolom x 34 baris CTU 64x64. Dengan WPP pada prosesor 8-core, baris ke-1 mulai di t=0, baris ke-2 mulai setelah baris 1 menyelesaikan 2 CTU (t=2), baris ke-3 mulai di t=4, dan seterusnya sehingga 8 thread dapat bekerja hampir bersamaan tanpa memutus korelasi tepi vertikal seperti Tiles. Latihan: Jika video 4K dibagi menjadi 4 kolom x 2 baris Tiles sama rata, berapa ukuran masing-masing tile dalam jumlah CTU 64x64 (dengan tinggi CTU 34)?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi pemrograman multi-threading OpenMP/pthreads.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan paralelisasi tile/frame-parallel pada AV1 Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Membagi video resolusi kecil 720p menjadi 16 tiles sehingga efisiensi kompresi anjlok akibat terlalu banyak batas independen.</p>
</details>
</details>

<details open>
<summary><h2>Bab 9: HEVC/H.265: Prediksi Intra 35-Mode, Merge Mode, AMVP, dan Filter SAO</h2></summary>
<p><strong>Catatan:</strong> Membahas peningkatan drastis akurasi prediksi sudut, penyederhanaan pensinyalan gerak, serta filter pasca-deblocking Sample Adaptive Offset.</p>
<details open>
<summary><h3>A. Prediksi Intra 35-Mode: Planar, DC, dan 33 Arah Sudut</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan peningkatan resolusi sudut prediksi intra hampir 4 kali lipat dibanding H.264.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan fungsi mode Planar, DC, serta 33 mode sudut (2–34) dan aturan Most Probable Modes (MPM) HEVC (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Mode Planar (0) mencegah artefak kontur pada gradasi mulus; mode DC (1) untuk area rata; 33 mode sudut (2–34) untuk menangkap tepi miring halus; daftar 3 kandidat MPM dari blok kiri dan atas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prediksi intra HEVC menggunakan 35 mode luma (Planar, DC, dan 33 sudut arah) untuk memprediksi struktur tekstur dan tepi miring pada blok berukuran 4x4 hingga 32x32 secara jauh lebih halus daripada H.264 (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah bit rata-rata pensinyalan mode intra: jika masuk 3 MPM = ~2–3 bit; jika di luar 3 MPM (sisa 32 mode) = 5 bit tetap (2^5 = 32).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada blok 16x16 di daerah langit senja bergradasi halus, mode Planar melakukan interpolasi bilinear menggunakan empat sudut batas sehingga energi residu turun drastis dibanding mode DC yang seragam. Untuk menandakan mode intra terpilih di luar 3 MPM, sisa 32 mode tepat membutuhkan tepat 5 bit tetap (32 = 2^5), sehingga encoder selalu menghemat 2–3 bit setiap kali mode cocok dengan MPM tetangga. Latihan: Jika 60% dari 1.000 blok intra masuk daftar MPM (rata-rata 2,5 bit) dan 40% di luar MPM (5 bit tetap + 1 bit flag = 6 bit), hitung total bit pensinyalan mode intra frame tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perluasan 65 mode sudut intra yang diperkenalkan oleh VVC/H.266.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan langsung terhadap 9 mode intra H.264 pada Bab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira blok chroma selalu harus menggunakan seluruh 35 pencarian mode sendiri; chroma HEVC cukup memilih 5 mode termasuk Derived Mode (DM) dari luma.</p>
</details>
<details open>
<summary><h3>B. Merge Mode dan Penurunan Vektor Gerak Otomatis</h3></summary>
<p><strong>Catatan:</strong> Membahas mekanisme pewarisan seluruh parameter gerak dari kandidat spasial maupun temporal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja daftar 5 kandidat Merge (spasial A1, B1, B0, A0, B2 dan temporal TMVP) tanpa mengirim MVD (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Penyempurnaan drastis dari SKIP/Direct H.264; konstruksi daftar kandidat hingga 5 posisi (merge_idx 0–4); penyalinan otomatis MV dan indeks referensi; penghematan besar header gerak pada area objek besar bergerak seragam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Merge Mode adalah teknik prediksi inter HEVC di mana sebuah PU mewarisi vektor gerak dan indeks frame referensi penuh dari salah satu kandidat tetangga spasial atau temporal cukup dengan mengirim indeks pendek (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya indeks merge menggunakan truncated unary binarization: indeks 0 = 1 bit, 1 = 2 bit, 2 = 3 bit, 3 = 4 bit, 4 = 4 bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah mobil melaju horizontal melewati 20 blok PU bersebelahan. Blok pertama membayar 16 bit untuk vektor gerak aktualnya. Kesembilan belas blok berikutnya cukup memilih kandidat Merge indeks 0 (tetangga kiri, 1 bit masing-masing). Total biaya 19 blok berikutnya hanya 19 bit alih-alih 19 x 16 = 304 bit (hemat 93,75%). Latihan: Hitung total bit header indeks merge untuk 10 blok berturut-turut apabila lima blok memakai indeks 0, tiga blok memakai indeks 1, dan dua blok memakai indeks 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aturan deduplikasi detail antar semua pasangan koordinat tetangga.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengembangan lebih lanjut mode SKIP H.264 Bab 6.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Merge Mode hanya berlaku ketika residu transformasi bernilai nol; jika residu nol disebut Merge Skip, sedangkan dengan residu tetap boleh memakai Merge.</p>
</details>
<details open>
<summary><h3>C. AMVP (Advanced Motion Vector Prediction)</h3></summary>
<p><strong>Catatan:</strong> Membahas prediksi vektor gerak eksplisit ketika blok tidak cukup cocok menggunakan Merge Mode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan mekanisme AMVP (mengirim MVD + 1-bit indeks dari 2 kandidat) terhadap Merge Mode (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Penyusunan 2 kandidat prediktor MVP terbaik (spasial kiri/atas dan kolokasi temporal TMVP); pengiriman indeks 1 bit (mvp_idx) dan selisih vektor gerak (MVD); fleksibilitas saat objek berubah kecepatan atau arah.</p>
<h4>Definisi &amp; notasi</h4>
<p>AMVP (Advanced Motion Vector Prediction) adalah mekanisme pengodean vektor gerak eksplisit pada HEVC yang memilih prediktor terbaik dari dua kandidat guna meminimalkan besar selisih vektor gerak (MVD) (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>MV_aktual = MVP[mvp_idx] + MVD; jika dua kandidat MV berasal dari frame referensi berjarak berbeda, dilakukan penskalaan temporal MV_skala = MV x (td_saat_ini / td_tetangga).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan kandidat temporal berasal dari frame berjarak td_tetangga = 2 frame dengan vektor MV = (12, 4). Jika frame referensi blok saat ini hanya berjarak td_saat_ini = 1 frame (setengah jarak), maka TMVP diskalakan linier menjadi (12, 4) x (1/2) = (6, 2). Jika gerak aktual adalah (7, 2), maka MVD yang dikirim hanya (+1, 0). Latihan: Hitung hasil penskalaan TMVP bila kandidat tetangga memiliki MV = (-16, 8) dengan jarak td_tetangga = 4 dan jarak frame saat ini td_saat_ini = 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi aritmetika fixed-point pembagian penskalaan TMVP pada level bit.</p>
<h4>Keterkaitan</h4>
<p>Menyambung dasar pengurangan MVD Bab 5.A.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara jumlah kandidat daftar Merge Mode (maksimum 5) dengan AMVP (maksimum 2).</p>
</details>
<details open>
<summary><h3>D. Sample Adaptive Offset (SAO) sebagai Loop Filter Kedua</h3></summary>
<p><strong>Catatan:</strong> Membahas penambahan atau pengurangan offset piksel kecil guna menekan artefak ringing setelah deblocking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan mekanisme Band Offset (BO) dan Edge Offset (EO) pada filter SAO HEVC (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Dijalankan setelah deblocking filter di dalam loop DPB; klasifikasi piksel ke 4 kategori tepi (EO: 0°, 90°, 45°, 135°) atau 32 pita intensitas (BO); penjumlahan offset integer kecil (-7 hingga +7) untuk memulihkan bentuk tepi dan menekan ringing.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sample Adaptive Offset (SAO) adalah filter in-loop kedua pada HEVC yang mengklasifikasikan piksel hasil deblocking lalu menambahkan offset koreksi kecil untuk mengurangi artefak ringing dan banding intensitas (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>p_sao = clip(p_deblock + offset[kategori], 0, 2^b - 1); kategori EO membandingkan piksel tengah c dengan dua tetangga a dan b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kasus Edge Offset (EO) horizontal di sekitar puncak lokal (misalnya c = 105, a = 100, b = 101), karena c > a dan c > b, piksel c masuk kategori puncak (peak). Kuantisasi kasar sering membesarkan lonjakan puncak akibat efek Gibbs/ringing, sehingga encoder menyetel offset = -2 agar p_sao = 105 - 2 = 103 (mendekati nilai asli). Latihan: Tentukan apakah piksel tengah c = 42 dengan tetangga a = 45 dan b = 46 merupakan lembah (valley) atau puncak (peak), serta apakah offset koreksinya cenderung positif atau negatif.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas Adaptive Loop Filter (ALF) milik VVC/H.266.</p>
<h4>Keterkaitan</h4>
<p>Menyambung deblocking filter Bab 7.E dan filter CDEF AV1 Bab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira SAO menggantikan deblocking filter; SAO selalu dijalankan sesudah deblocking filter selesai.</p>
</details>
<details open>
<summary><h3>E. Parameter Encoding Praktis HEVC (x265) dan Dukungan Main 10</h3></summary>
<p><strong>Catatan:</strong> Membahas pengaruh konfigurasi preset serta keuntungan kualitas coding 10-bit pada encoder HEVC nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menginterpretasikan parameter utama x265 (CTU size, max-tu, SAO, aq-mode, Main 10) dan dampaknya pada rasio kualitas-waktu (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Pilihan profile Main (8-bit) vs Main 10 (10-bit, kini didukung luas perangkat keras 4K); efek parameter deblock/sao terhadap ketajaman film grain (opsi no-sao untuk menjaga detail halus); konsep Adaptive Quantization (aq-mode) untuk mengalokasikan bit ke area gelap/polos.</p>
<h4>Definisi &amp; notasi</h4>
<p>Adaptive Quantization (AQ) mendistribusikan ulang QP secara lokal antar CTU di dalam satu frame agar area gelap dan tekstur halus tidak kehilangan detail akibat alokasi bit terlalu fokus pada tepi kontras tinggi (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>QP_CTU = QP_frame + Delta_QP_AQ (nilai Delta negatif menurunkan QP untuk melindungi daerah gelap/polos).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada frame dengan QP dasar 22, area ledakan terang diberi Delta_QP_AQ = +3 (menjadi QP 25 karena mata kurang peka detail di noise terang), sementara area bayangan wajah yang gelap diberi Delta_QP_AQ = -3 (menjadi QP 19) agar bebas artefak blocking dan banding. Latihan: Jika QP dasar frame adalah 24 dan suatu CTU memiliki variansi sangat rendah sehingga aq-mode menetapkan Delta_QP_AQ = -4, hitung nilai Qstep relatifnya dibanding CTU biasa pada QP 24.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas daftar lengkap seluruh ratusan parameter CLI x265.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kontrol laju VBR/CRF Bab 12 dan perbandingan encoder Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan SAO agresif pada konten ber-film-grain tinggi di bitrate besar sehingga tekstur halus tampak seperti dicuci (plastic/wax look).</p>
</details>
</details>

<details open>
<summary><h2>Bab 10: AV1: Superblock, Partisi Fleksibel, Prediksi Intra/Inter Lanjutan, dan Compound</h2></summary>
<p><strong>Catatan:</strong> Membedah lompatan desain codec sumber terbuka AV1 yang memperluas ukuran blok hingga 128x128 dan memperkaya prediksi non-translasi.</p>
<details open>
<summary><h3>A. Superblock 128x128 dan 10 Pola Partisi Pohon Rekursif</h3></summary>
<p><strong>Catatan:</strong> Membahas struktur partisi superblock AV1 yang jauh melampaui quadtree murni HEVC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan sepuluh opsi partisi rekursif pada superblock AV1 (hingga 128x128) dibanding empat arah quadtree HEVC (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Superblock 64x64 atau 128x128 (4 kali luas CTU 64x64); 10 tipe partisi: NONE, HORZ, VERT, SPLIT, HORZ_A, HORZ_B, VERT_A, VERT_B, HORZ_4, VERT_4; kemampuan membelah blok 1:4 horizontal/vertikal untuk tepi memanjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Superblock AV1 adalah blok pengodean akar berukuran hingga 128x128 piksel yang dapat dibagi secara fleksibel menggunakan sepuluh pola partisi simetris, T-shape, dan 4-way persegi panjang (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Luas satu superblock 128x128 = 16.384 piksel = 4 x CTU HEVC 64x64 = 64 x macroblock H.264 16x16.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada video 4K (3840x2160), jumlah superblock 128x128 hanya ceil(3840/128) x ceil(2160/128) = 30 x 17 = 510 superblock. Bandingkan dengan HEVC CTU 64x64 yang mencapai 60 x 34 = 2.040 CTU, serta H.264 macroblock 16x16 yang mencapai 240 x 135 = 32.400 macroblock. Pengurangan jumlah akar hingga 63,5x dibanding H.264 sangat menghemat overhead pada area latar besar. Latihan: Hitung jumlah superblock 128x128 pada video resolusi 8K (7680x4320).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi tree search cepat libaom/SVT-AV1.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan evolusi ukuran blok dari H.264 (Bab 6) dan HEVC (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap AV1 hanya memakai partisi quadtree seperti HEVC; pola HORZ_4 dan T-shape adalah ciri khas penting AV1.</p>
</details>
<details open>
<summary><h3>B. Prediksi Intra Lanjutan AV1: 56 Mode Sudut, Paeth, dan CfL</h3></summary>
<p><strong>Catatan:</strong> Membahas inovasi prediksi warna dari luminansi (Chroma from Luma) dan perluasan mode sudut intra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja prediksi Chroma from Luma (CfL), Paeth predictor, dan 56 mode sudut intra pada AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>8 mode arah dasar + 6 delta sudut halus (= 56 sudut); Paeth predictor (memilih tetangga kiri, atas, atau kiri-atas terdekat terhadap gradien linear); Chroma from Luma (CfL) yang memprediksi Cb/Cr secara linear dari piksel luma hasil rekonstruksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Chroma from Luma (CfL) adalah alat prediksi intra unik AV1 yang memanfaatkan korelasi kuat antara struktur tepi luma (Y) dan chroma (Cb/Cr) dengan memodelkan sinyal AC chroma sebagai fungsi linear luma (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>C_pred(x, y) = alpha * (Y_recon(x, y) - Y_DC) + C_DC; Paeth memilih kandidat dengan jarak terkecil terhadap (L + T - TL).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji rumus Paeth pada piksel tetangga kiri L = 120, atas T = 100, dan kiri-atas TL = 95. Nilai taksiran dasar p = L + T - TL = 120 + 100 - 95 = 125. Bandingkan jarak absolut: |125 - 120| = 5 (kiri), |125 - 100| = 25 (atas), |125 - 95| = 30 (kiri-atas). Karena paling dekat ke L, Paeth memilih 120. Latihan: Tentukan nilai keluaran prediksi Paeth apabila L = 80, T = 110, dan TL = 70.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prediksi Palette Mode dan IntraBC khusus konten layar di luar ulasan singkat.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengembangan intra 35-mode HEVC Bab 9.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mode CfL dapat dihitung sebelum bidang luma direkonstruksi; CfL wajib menunggu nilai luma blok tersebut tersedia.</p>
</details>
<details open>
<summary><h3>C. Prediksi Inter AV1: Referensi Multi-Tipe (7 Frame) dan Warped Motion</h3></summary>
<p><strong>Catatan:</strong> Membahas perluasan pool referensi dan model kompensasi gerak affine lokal untuk rotasi serta zoom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan ketujuh nama frame referensi AV1 serta menjelaskan keunggulan Local/Global Warped Motion dibanding translasi murni (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>7 slot referensi bernama (LAST, LAST2, LAST3, GOLDEN, BWDREF, ALTREF2, ALTREF); kemampuan memilih hingga 2 referensi sekaligus; Global Warped Motion (untuk pan/zoom kamera) dan Local Warped Motion (mengestimasi matriks affine dari MV blok tetangga tanpa biaya bit tambahan).</p>
<h4>Definisi &amp; notasi</h4>
<p>Warped motion compensation AV1 memperkirakan parameter transformasi affine 2D lokal dari vektor gerak blok tetangga yang sudah didekode guna menangani rotasi, shear, dan penskalaan objek secara efisien (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Koordinat sampling affine: x' = a*x + b*y + c; y' = d*x + e*y + f (dengan pembatasan shear/skala ringan agar stabil).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji titik piksel (x, y) = (100, 50) di bawah model transformasi affine dengan parameter rotasi kecil a = 0,9986, b = -0,0523, c = 2,0, d = 0,0523, e = 0,9986, f = -1,0. Posisi referensi menjadi x' = 0,9986(100) - 0,0523(50) + 2,0 = 99,86 - 2,615 + 2,0 = 99,245 dan y' = 0,0523(100) + 0,9986(50) - 1,0 = 5,23 + 49,93 - 1,0 = 54,160. Pergeseran lokalnya adalah (dx, dy) = (-0,755, +4,160), berbeda dari model translasi murni yang hanya memberi (+2,0, -1,0) di seluruh blok. Latihan: Hitung koordinat (x', y') dan pergeseran (dx, dy) untuk titik (80, -40) dengan parameter affine a = 1,02, b = 0, c = 1,5, d = 0, e = 1,02, f = -0,5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan least-squares matriks SVD untuk estimasi parameter affine di encoder.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan model translasi murni yang dianalisis pada Bab 5.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ALTREF frame adalah frame yang ditampilkan langsung ke layar penonton; ALTREF adalah frame referensi masa depan tersembunyi (show_frame = 0).</p>
</details>
<details open>
<summary><h3>D. Compound Prediction: Wedge Masking dan Difference-Weighted Blending</h3></summary>
<p><strong>Catatan:</strong> Membahas penggabungan dua blok referensi menggunakan masker diagonal halus dibanding rata-rata kaku 50/50.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja compound inter-inter (wedge, diff-weighted) dan compound intra-inter pada AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Keterbatasan B-frame rata-rata 50/50 pada tepi objek yang baru menutup latar; Wedge blending dengan masker garis miring halus; Difference-weighted compound memberi bobot lebih besar ke referensi yang perbedaannya selaras; Inter-intra blending untuk tepi objek baru muncul.</p>
<h4>Definisi &amp; notasi</h4>
<p>Compound prediction lanjutan AV1 menggabungkan dua sinyal prediksi menggunakan peta bobot spasial non-seragam m(x, y) di antara 0 dan 1 alih-alih rata-rata kaku 0,5 (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>p_komposit(x, y) = m(x, y) * p_0(x, y) + (1 - m(x, y)) * p_1(x, y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada satu piksel tepi objek bergerak di dalam blok wedge, masker bernilai m = 0,75. Jika referensi latar masa lalu memberi p_0 = 200 dan referensi objek masa depan memberi p_1 = 80, maka prediksi komposit menghasilkan 0,75(200) + 0,25(80) = 150 + 20 = 170, jauh lebih presisi pada transisi tepi dibanding rata-rata 50/50 (140). Latihan: Hitung p_komposit apabila masker bobot bernilai m = 0,25, p_0 = 160, dan p_1 = 40.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyalin kamus 16 pola sudut wedge resmi spesifikasi AV1.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengembangan lanjutan dari B-frame klasik Bab 4.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mode compound hanya boleh menggabungkan dua prediksi inter; AV1 juga mendukung compound inter-intra.</p>
</details>
<details open>
<summary><h3>E. Dynamic Reference Motion Vector (DRMV) dan OBMC</h3></summary>
<p><strong>Catatan:</strong> Membahas prediksi vektor gerak temporal canggih serta Overlapped Block Motion Compensation (OBMC).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja OBMC untuk menghapus patahan batas blok gerak dan keunggulan DRMV dibanding AMVP (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Pengurutan dan pemeringkatan hingga 8 kandidat MV spasial-temporal di DRMV; Overlapped Block Motion Compensation (OBMC) yang memadukan prediksi blok tetangga secara halus di dekat tepi batas untuk meredam artefak blocking antar blok gerak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Overlapped Block Motion Compensation (OBMC) meredam ketidakmulusan batas blok inter dengan memadukan prediksi vektor gerak blok saat ini dan vektor gerak blok tetangga atas/kiri di pita tepi perbatasan (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>p_obmc(x, y) = w(x, y) * p_cur(x, y) + (1 - w(x, y)) * p_tetangga(x, y) di mana w menurun halus mendekati batas blok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di garis batas tepat sebelah tepi atas sebuah blok, piksel baris 0 diberi bobot OBMC w = 0,625 terhadap blok sendiri dan 0,375 terhadap vektor tetangga atas. Jika p_cur = 120 dan p_atas = 144, prediksi OBMC menghasilkan 0,625(120) + 0,375(144) = 75 + 54 = 129, menghilangkan lompatan tajam 24 tingkat intensitas di garis perbatasan. Latihan: Hitung nilai prediksi OBMC bila w = 0,75, p_cur = 80, dan p_kiri = 100.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci bobot penuh setiap lebar pita OBMC untuk semua ukuran blok 8x8 hingga 128x128.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengembangan AMVP HEVC Bab 9.C dan deblocking filter Bab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan OBMC pada semua batas dalam frame tanpa menyadari biayanya yang tinggi pada encoding berkecepatan tinggi.</p>
</details>
</details>

<details open>
<summary><h2>Bab 11: AV1: Transformasi Adaptif, Kuantisasi, CDEF, Loop Restoration, dan Film Grain</h2></summary>
<p><strong>Catatan:</strong> Membedah jalur transformasi persegi panjang, pengodean entropi multi-simbol ANS, dua filter lanjutan pasca-deblocking, serta sintesis film grain.</p>
<details open>
<summary><h3>A. Transformasi Persegi Panjang hingga 64x64 dan Kombinasi DCT/ADST/FlipADST</h3></summary>
<p><strong>Catatan:</strong> Membahas variasi kernel transformasi AV1 yang menyesuaikan arah energi residu secara independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan 16 kombinasi transformasi 2D AV1 (DCT, ADST, FlipADST, Identity) dan keunggulan blok persegi panjang hingga 64x64 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Ukuran transformasi dari 4x4 hingga 64x64 termasuk persegi panjang (16x64, 32x8, dll.); 4 basis 1D (DCT, ADST untuk residu dekat batas kiri/atas, FlipADST untuk batas kanan/bawah, IDTX untuk tepi tajam teks); penggabungan independen baris x kolom.</p>
<h4>Definisi &amp; notasi</h4>
<p>AV1 menyediakan 16 kombinasi transformasi 2D terpisah berbasis DCT, ADST (Asymmetric Discrete Sine Transform), FlipADST, dan Identity (IDTX) yang dapat diterapkan hingga ukuran 64x64 (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total kombinasi kernel 2D = 4 pilihan horizontal x 4 pilihan vertikal = 16 jenis (TX_TYPE).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada blok transformasi besar 64x64 terdapat 64 x 64 = 4.096 posisi koefisien penuh. Karena AV1 membatasi keluaran non-nol pada kuadran 32x32 frekuensi rendah (32 x 32 = 1.024 koefisien), sebanyak 4.096 - 1.024 = 3.072 koefisien frekuensi tinggi (75%) otomatis dianggap nol tanpa perlu dikodekan. Untuk blok intra persegi panjang 16x32 dengan referensi batas atas dan kiri, encoder memilih pasangan ADST x ADST untuk menekan energi residu tinggi. Latihan: Hitung jumlah koefisien yang otomatis di-nolkan dan persentasenya pada blok 32x64 bila keluaran non-nol dibatasi hingga ukuran 32x32.</p>
<h4>Batas Cakupan</h4>
<p>Pada blok 64x64, AV1 hanya mengizinkan kombinasi DCT_DCT dan membatasi koefisien non-nol pada kuadran 32x32 frekuensi rendah.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan transformasi integer H.264 Bab 7.A dan DST 4x4 HEVC Bab 8.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira AV1 selalu menerapkan transformasi penuh pada seluruh 4.096 koefisien di dalam blok 64x64.</p>
</details>
<details open>
<summary><h3>B. Pengodean Entropi Multi-Simbol (M-ary Arithmetic Coding)</h3></summary>
<p><strong>Catatan:</strong> Membahas peningkatan throughput decoder melalui pengodean hingga 16 simbol sekaligus per operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan mekanisme pengodean aritmetika biner (CABAC) terhadap multi-simbol M-ary arithmetic coding di AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Batas throughput CABAC akibat ketergantungan bit-demi-bit serial; pengodean multi-simbol AV1 (M hingga 16 simbol per panggilan); tabel CDF (Cumulative Distribution Function) 15-bit yang diperbarui adaptif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multi-symbol arithmetic coding AV1 menyandikan satu simbol dari alfabet hingga 16 kemungkinan dalam satu siklus pembaruan probabilitas, mengurangi jumlah operasi serial dibanding CABAC biner (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika rata-rata 1 simbol memerlukan k bit biner pada CABAC (misalnya 3–4 siklus bit), pengodean M-ary (M <= 16) memproses simbol tersebut dalam 1 siklus pembaruan CDF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pengodean tipe partisi superblock yang memiliki 10 pilihan simbol, CABAC biner mungkin memerlukan rata-rata 3,2 operasi kode aritmetika serial per superblock. Dengan multi-simbol AV1 (M = 10), seluruh pilihan partisi dikodekan sekaligus dalam 1 operasi tunggal (memangkas siklus parsing sekitar 3,2 kali). Latihan: Jika suatu elemen sintaks memiliki 12 nilai berbeda yang rata-rata membutuhkan 3,6 bin pada kode biner, berapa rasio pengurangan siklus serial oleh pengodean multi-simbol 1-tahap?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi aritmetika biner Daala/Range Coder level bit secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pembahasan CABAC H.264/HEVC pada Bab 7.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira AV1 menggunakan rANS penuh pada spesifikasi finalnya; rancangan akhir AV1 menggunakan M-ary range arithmetic coding (turunan Daala).</p>
</details>
<details open>
<summary><h3>C. Constrained Directional Enhancement Filter (CDEF)</h3></summary>
<p><strong>Catatan:</strong> Membahas filter penghilang artefak dering (ringing) yang sadar arah tepi setelah deblocking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja filter CDEF 2 tahap (deteksi arah + filter non-linear bersyarat) pada blok 8x8 AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Berjalan setelah deblocking filter di dalam loop DPB; deteksi 1 dari 8 arah sudut tepi pada setiap blok 8x8; penggunaan tap primer sejajar tepi dan tap sekunder tegak lurus tepi; pembatasan nilai deviasi dengan fungsi constrain() agar tepi tajam tidak kabur.</p>
<h4>Definisi &amp; notasi</h4>
<p>CDEF (Constrained Directional Enhancement Filter) adalah filter in-loop AV1 yang menekan artefak ringing di sepanjang tepi objek dengan merata-ratakan piksel sejajar arah tepi sekaligus membatasi perubahan piksel berbeda ekstrem (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>constrain(d, S, D) = sign(d) x max(0, min(|d|, max(0, S - floor(|d| / 2^shift)))) dengan shift = max(0, floor(log2(S)) - D) untuk S > 0; nilai piksel akhir p_cdef = p + round((sum_i w_i x constrain(d_i, S, D)) / 16).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil parameter kekuatan S = 16 dan peredam D = 3 (shift = 4 - 3 = 1, pembagi 2^1 = 2) pada piksel tengah p = 100. Untuk tetangga sejajar tepi bernilai 104 (d_1 = +4), evaluasi constrain(+4, 16, 3) = min(4, max(0, 16 - 2)) = +4. Untuk tetangga tegak lurus lintas tepi bernilai 180 (d_2 = +80), evaluasi constrain(+80, 16, 3) = min(80, max(0, 16 - 40)) = 0. Jika kedua tetangga sejajar bernilai 104 dengan bobot w = 2 masing-masing (dan sisanya 0), pembaruan menjadi p_cdef = 100 + round((2x4 + 2x4)/16) = 100 + 1 = 101. Latihan: Hitung nilai constrain(+10, 16, 3) dan constrain(-36, 16, 3) dengan rumus pembatas yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi tabel bobot 12-tap lengkap spesifikasi CDEF.</p>
<h4>Keterkaitan</h4>
<p>Menyambung peran filter kedua SAO pada HEVC Bab 9.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan kekuatan CDEF maksimum pada bitrate tinggi sehingga tekstur detail halus di dekat tepi ikut tergerus.</p>
</details>
<details open>
<summary><h3>D. Loop Restoration Filter: Dual Self-Guided dan Wiener Filter</h3></summary>
<p><strong>Catatan:</strong> Membahas filter in-loop ketiga AV1 yang memulihkan ketajaman piksel pasca-CDEF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan fungsi Wiener filter 7x7 terpisah dan Dual Self-Guided (SGR) restoration filter pada loop terakhir AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Dijalankan sesudah CDEF dalam unit blok besar 64x64 hingga 256x256; Wiener Filter mengirim bobot koefisien simetris untuk menajamkan kembali blur kuantisasi; Dual Self-Guided Restoration Filter (SGR) memadukan dua filter edge-preserving berbasis variansi lokal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Loop Restoration adalah tahap penyaringan in-loop terakhir AV1 yang memulihkan tekstur dan meredam blur hasil deblocking/CDEF menggunakan Wiener filter atau Dual Self-Guided filter terpisah (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>SGR Restoration memadukan dua keluaran filter x_1 dan x_2: x_rest = x_cdef + alpha * (x_1 - x_cdef) + beta * (x_2 - x_cdef).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suatu piksel, nilai pasca-CDEF adalah x_cdef = 110, keluaran filter pertama x_1 = 116, dan keluaran filter kedua x_2 = 108. Bila encoder memilih bobot alpha = 0,5 dan beta = 0,25, maka nilai hasil pemulihan akhir adalah 110 + 0,5(116 - 110) + 0,25(108 - 110) = 110 + 3 - 0,5 = 112,5 (dibulatkan 113). Latihan: Hitung x_rest jika x_cdef = 80, x_1 = 88, x_2 = 76, alpha = 0,25, dan beta = 0,5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyelesaian sistem persamaan linier Yule-Walker/normal untuk mencari bobot Wiener di encoder.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi rangkaian 3 loop filter berurutan AV1 (Deblocking -> CDEF -> Loop Restoration).</p>
<h4>Kesalahan umum</h4>
<p>Mengira Wiener filter AV1 merusak sifat bit-exact decoder; bobot filter dan aritmetika fixed-point dibakukan penuh oleh spesifikasi.</p>
</details>
<details open>
<summary><h3>E. Film Grain Synthesis: Penghematan Bitrate Masif pada Konten Sinema</h3></summary>
<p><strong>Catatan:</strong> Membahas strategi unik AV1 menghapus derau film acak sebelum encoding lalu menyintesisnya kembali di decoder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alur denoising + pemodelan AR film grain + sintesis decoder serta dampak penghematan bitratenya pada layanan OTT seperti Netflix (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Derau film grain bersifat acak sehingga sangat mahal untuk dikompresi codec biasa; penghapusan grain pada encoder, ekstraksi parameter model autoregressive (AR) dan kurva skala intensitas ke metadata bitstream, lalu re-sintesis di layar pemutar; penghematan bitrate hingga 25–40%.</p>
<h4>Definisi &amp; notasi</h4>
<p>Film Grain Synthesis (FGS) adalah fitur standar AV1 yang menghapus derau tekstur film sebelum pengodean lalu memulihkannya kembali di sisi decoder berdasarkan parameter statistik ringan (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan total bersih: Hemat = (R_dengan_grain - R_tanpa_grain - R_metadata_FGS) / R_dengan_grain x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah film layar lebar 4K dengan film grain lebat memerlukan 16 Mbps di AV1 tanpa FGS agar tekstur tidak hancur. Setelah grain dihapus sementara dan disintesis ulang lewat metadata FGS (ukuran metadata hanya ~2 kbps = 0,002 Mbps), bitrate video bersih turun menjadi 10,5 Mbps. Penghematan bersihnya mencapai (16 - 10,502) / 16 = 34,36%. Latihan: Hitung persentase penghematan bitrate jika film 1080p ber-grain 6,5 Mbps turun menjadi 4,4 Mbps dengan metadata FGS sebesar 5 kbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma estimasi parameter AR Luma/Chroma secara baris kode.</p>
<h4>Keterkaitan</h4>
<p>Menyambung studi kasus optimasi Netflix dan platform streaming pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan film grain synthesis berlebihan pada animasi 2D bersih sehingga permukaan gambar datar tampak berbintik tidak alami.</p>
</details>
</details>

<details open>
<summary><h2>Bab 12: Kontrol Laju Bitrate: CBR, VBR, CRF, Two-Pass, dan Model Buffer VBV/HRD</h2></summary>
<p><strong>Catatan:</strong> Membahas strategi alokasi anggaran bit agar kualitas video konsisten sekaligus mematuhi keterbatasan bandwidth dan buffer decoder.</p>
<details open>
<summary><h3>A. Constant Bitrate (CBR) vs Variable Bitrate (VBR)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan stabilitas bandwidth saluran terhadap konsistensi kualitas visual antar adegan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih mode CBR atau VBR serta menghitung fluktuasi kualitas pada adegan tenang vs aksi cepat (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>CBR menjaga laju bit konstan (cocok siaran satelit/live dengan kanal tetap, namun memboroskan bit di adegan diam dan menurunkan kualitas di adegan aksi); VBR mengalokasikan bit tinggi saat aksi dan rendah saat tenang (ideal untuk VOD).</p>
<h4>Definisi &amp; notasi</h4>
<p>Constant Bitrate (CBR) memaksa laju bit mendekati target tetap setiap jendela waktu singkat, sedangkan Variable Bitrate (VBR) mengizinkan laju bit berubah dinamis mengikuti kompleksitas adegan (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran berkas CBR murni = Bitrate_target (bps) x Durasi (detik) / 8 (byte).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah acara bincang-bincang 1 jam (3.600 detik) dikodekan CBR 4 Mbps sehingga ukurannya tepat 4.000.000 x 3.600 / 8 = 1.800.000.000 byte (1,8 GB). Dengan VBR rata-rata 2,5 Mbps (turun ke 1,2 Mbps saat pembicara diam dan naik ke 6 Mbps saat cuplikan video), ukuran berkas menyusut menjadi 1,125 GB (hemat 37,5%) dengan kualitas aksi justru lebih tajam. Latihan: Hitung ukuran berkas (GB) video 45 menit dengan CBR 6 Mbps vs VBR rata-rata 4,2 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi CBR stuffing bit (null packets) pada multiplexer MPEG-TS.</p>
<h4>Keterkaitan</h4>
<p>Menyambung model buffer VBV/HRD pada Subbab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai CBR ketat tanpa buffer memadai pada konten VOD sehingga adegan ledakan mengalami blocky parah sementara adegan hitam membuang bit.</p>
</details>
<details open>
<summary><h3>B. Constant Rate Factor (CRF) dan Pengaturan Kualitas Perseptual</h3></summary>
<p><strong>Catatan:</strong> Membahas mode kontrol laju satu-lintasan (single-pass) paling populer untuk produksi VOD modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja CRF (x264/x265) dan Constrained Quality (AV1) serta aturan praktis perubahan skala CRF (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan CRF vs CQP (CRF menaikkan QP saat gerak cepat agar lebih efisien secara perseptual); skala x264/x265 (0–51, sweet spot 18–26) vs SVT-AV1 (0–63, sweet spot 24–38); aturan perubahan ukuran file ~2x per 6 angka CRF.</p>
<h4>Definisi &amp; notasi</h4>
<p>Constant Rate Factor (CRF) adalah mode kontrol laju adaptif yang menargetkan konsistensi kualitas perseptual dengan menaikkan atau menurunkan QP secara otomatis berdasarkan kompleksitas gerak dan kontras spasial (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan empiris x264/x265: menurunkan CRF sebesar 6 kira-kira menggandakan bitrate (2x); menaikkan CRF sebesar 6 kira-kira memangkas bitrate menjadi setengah (0,5x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah video dokumenter yang dikodekan dengan x264 CRF 23 menghasilkan bitrate rata-rata 4,0 Mbps. Jika editor menginginkan ketajaman jauh lebih tinggi pada CRF 17 (turun 6 poin), bitrate diperkirakan naik 2x menjadi sekitar 8,0 Mbps. Sebaliknya, pada CRF 29 (naik 6 poin), bitrate turun menjadi sekitar 2,0 Mbps dengan penurunan detail jelas. Latihan: Jika encoding x265 CRF 22 menghasilkan berkas 1,6 GB, perkirakan ukuran berkas kira-kira pada CRF 28 dan CRF 16.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi target CRF per judul pada sistem cloud encoding otomatis.</p>
<h4>Keterkaitan</h4>
<p>Menyambung penggabungan mode CRF dengan batas puncak VBV (capped CRF) Subbab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka CRF antara x264, x265, dan SVT-AV1 memiliki arti kualitas perseptual yang identik.</p>
</details>
<details open>
<summary><h3>C. Two-Pass Encoding dan Alokasi Bit Optimal Lintas Film</h3></summary>
<p><strong>Catatan:</strong> Membahas alasan lintasan ganda menghasilkan efisiensi laju-distorsi lebih baik pada target ukuran berkas tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi Pass 1 (analisis kompleksitas dan statistik) dan Pass 2 (alokasi QP global) pada Two-Pass VBR (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Pass 1 mengumpulkan statistik kompleksitas, motion, dan scenecut ke log file; Pass 2 membagi total anggaran bit secara proporsional agar adegan awal yang rumit tidak kehabisan jatah (atau sebaliknya); perbandingan biaya waktu compute vs single-pass ABR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Two-pass encoding adalah proses pengodean dua tahap di mana tahap pertama memetakan kompleksitas seluruh video dan tahap kedua mendistribusikan anggaran bitrate secara optimal lintas seluruh durasi (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran bit total: B_total = R_target x Durasi; alokasi bit tiap adegan proporsional terhadap bobot kompleksitasnya: B_i = B_total x (C_i / sum C_j).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klip 20 detik dibagi dua adegan sama panjang (10 detik tenang C_1 = 1 dan 10 detik aksi C_2 = 4) dengan target rata-rata 5 Mbps (total anggaran 100 Mbit). Pada two-pass VBR, adegan tenang menerima 100 x (1/5) = 20 Mbit (2 Mbps) dan adegan aksi menerima 100 x (4/5) = 80 Mbit (8 Mbps). Sebaliknya, single-pass ABR sering terlambat menaikkan bit saat adegan aksi baru dimulai. Latihan: Distribusikan anggaran 180 Mbit pada tiga adegan dengan bobot kompleksitas C = [2, 3, 4].</p>
<h4>Batas Cakupan</h4>
<p>Tidak dapat digunakan pada siaran langsung (live streaming) karena frame masa depan belum tersedia.</p>
<h4>Keterkaitan</h4>
<p>Menyambung optimasi bitrate ladder Netflix Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Memakai mode two-pass pada siaran langsung atau mengira CRF memerlukan two-pass (CRF sudah adaptif dalam 1 pass).</p>
</details>
<details open>
<summary><h3>D. Model Buffer VBV (Video Buffering Verifier) dan HRD</h3></summary>
<p><strong>Catatan:</strong> Membahas mekanisme pencegahan buffer underflow/overflow pada pemutar dan jaringan terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung parameter maxrate dan bufsize VBV serta mendeteksi kondisi buffer underflow/overflow (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Pasangan parameter vbv-maxrate (kecepatan pengisian maksimum dari jaringan) dan vbv-bufsize (kapasitas penyangga decoder); risiko buffering/rebuffering akibat underflow; teknik capped CRF (CRF + maxrate + bufsize) untuk streaming web.</p>
<h4>Definisi &amp; notasi</h4>
<p>Video Buffering Verifier (VBV) atau Hypothetical Reference Decoder (HRD) adalah model matematis penyangga decoder yang menjamin lonjakan bitrate sesaat pada aliran video tidak melampaui kecepatan jaringan maupun kapasitas memori pemutar (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kondisi buffer setelah frame ke-n (interval 1/fps): B_n = clip(B_(n-1) + R_in / fps - S_n, 0, B_maks); underflow terjadi jika B_(n-1) + R_in/fps < S_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan maxrate jaringan R_in = 6 Mbps pada 30 fps (masuk 200 kbit/frame) dan bufsize B_maks = 12 Mbit (2 detik). Saat awal pemutaran, buffer terisi 6 Mbit. Jika muncul satu I-frame aksi sangat besar berukuran S_n = 1.500 kbit, maka sisa buffer adalah 6.000 + 200 - 1.500 = 4.700 kbit (aman, tidak underflow). Namun jika 5 frame berturut-turut masing-masing berukuran 1.500 kbit, buffer langsung habis (rebuffering). Latihan: Tentukan sisa buffer setelah 1 frame berukuran 900 kbit bila B_(n-1) = 1.000 kbit, R_in = 3 Mbps, dan fps = 25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi buffer sisi klien ABR berbasis estimasi throughput TCP.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kendala bandwidth saluran pada protokol HLS/DASH Bab 16–17.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel bufsize lebih kecil daripada satu frame I besar sehingga kualitas I-frame terpotong sangat kasar.</p>
</details>
<details open>
<summary><h3>E. Per-Title Encoding dan Optimasi Kompleksitas Konten</h3></summary>
<p><strong>Catatan:</strong> Membahas pergeseran dari tangga bitrate statis menuju penyesuaian bitrate khusus tiap judul film.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alasan kartun 2D vs film aksi membutuhkan kurva bitrate-resolusi yang berbeda (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Kelemahan fixed bitrate ladder (memboroskan bit pada animasi sederhana dan kekurangan bit pada film aksi penuh partikel); prinsip per-title encoding dan per-shot encoding (convex hull curve); penghematan masif penyimpanan dan CDN Netflix/YouTube.</p>
<h4>Definisi &amp; notasi</h4>
<p>Per-title encoding menyesuaikan pasangan resolusi dan bitrate optimal secara khusus untuk setiap video berdasarkan kompleksitas spasial-temporal kontennya, alih-alih memakai tangga bitrate seragam untuk semua judul (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Convex hull memilih titik (R, VMAF) yang memaksimalkan kualitas VMAF untuk setiap tingkat bitrate R di antara semua resolusi kandidat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah kartun 2D sederhana, resolusi 1080p sudah mencapai kualitas sangat tinggi (VMAF 95) pada bitrate hanya 1,5 Mbps. Dengan tangga statis yang memaksa 1080p di 5,8 Mbps, platform membuang 4,3 Mbps (74,1% pemborosan). Sebaliknya, pada film aksi penuh debu, 1080p di 5,8 Mbps hanya mencapai VMAF 82 sehingga memerlukan 7,5 Mbps agar setara. Latihan: Jika sebuah platform menayangkan 1.000 jam kartun tersebut dengan menghemat rata-rata 4 Mbps per tayangan, hitung total data (GB, basis desimal) yang dihemat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi algoritma klasifikasi pembelajaran mesin untuk memprediksi convex hull secara instan.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perancangan ABR ladder Bab 18.B dan metrik VMAF Bab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu tangga bitrate 1080p = 5 Mbps yang sama persis untuk seluruh katalog animasi, podcast video, dan olahraga.</p>
</details>
</details>

<details open>
<summary><h2>Bab 13: Evaluasi Kualitas Video: PSNR, SSIM, VMAF, dan Kurva BD-Rate</h2></summary>
<p><strong>Catatan:</strong> Membahas metrik objektif pembanding kualitas codec dari selisih piksel sederhana hingga pemodelan perseptual modern.</p>
<details open>
<summary><h3>A. Metrik MSE dan PSNR: Perhitungan, Kekuatan, dan Kelemahannya</h3></summary>
<p><strong>Catatan:</strong> Membahas metrik objektif klasik berbasis galat kuadrat piksel serta alasan ketidaksesuaiannya dengan persepsi mata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung MSE, PSNR luma/chroma gabungan (Y-PSNR / YUV-PSNR), dan mengidentifikasi kelemahan korelasi perseptual PSNR (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Rumus MSE dan PSNR (skala dB); konvensi bobot YUV-PSNR = (6*Y + U + V)/8; rentang umum video (30–40 dB baik, > 40 dB sangat baik); kegagalan PSNR saat video sedikit digeser 1 piksel atau diberi blur halus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peak Signal-to-Noise Ratio (PSNR) adalah metrik distorsi matematis berbasis logaritma perbandingan kuadrat nilai piksel maksimum terhadap Mean Squared Error (MSE) antar frame asli dan rekonstruksi (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>PSNR = 10 x log10((2^b - 1)^2 / MSE); YUV-PSNR = (6*PSNR_Y + PSNR_U + PSNR_V) / 8.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk video 8-bit (nilai puncak 255, kuadrat 65.025) dengan MSE luma sebesar 16, nilai PSNR_Y = 10 x log10(65.025 / 16) = 10 x log10(4.064,06) = 36,09 dB. Jika PSNR_U = 41 dB dan PSNR_V = 42 dB, maka YUV-PSNR gabungan adalah (6 x 36,09 + 41 + 42) / 8 = (216,54 + 83) / 8 = 37,44 dB. Latihan: Hitung PSNR_Y untuk video 8-bit jika MSE luma sebesar 40, dan hitung kembali bila MSE turun menjadi 10.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perluasan APSNR atau XPSNR yang mengompensasi sensitivitas lokal.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan kompresi berbasis BD-Rate pada Subbab 13.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan PSNR tunggal sebagai tolok ukur kepuasan penonton padahal film yang lebih tajam namun sedikit bergeser bisa berskor PSNR lebih buruk.</p>
</details>
<details open>
<summary><h3>B. SSIM dan MS-SSIM: Mengukur Luminansi, Kontras, dan Struktur</h3></summary>
<p><strong>Catatan:</strong> Membahas metrik kualitas berbasis struktur visual yang jauh lebih dekat dengan persepsi mata dibanding PSNR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tiga komponen pengukur kesamaan SSIM (luminansi, kontras, struktur) serta rentang nilainya (0 hingga 1) (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Evaluasi pada jendela lokal (biasanya 8x8 atau 11x11 Gaussian); pemisahan faktor luminansi (rata-rata), kontras (simpangan baku), dan struktur (kovariansi); pengenalan MS-SSIM multi-skala; nilai 1,0 = identik sempurna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Structural Similarity Index (SSIM) mengukur kualitas video dengan membandingkan kemiripan luminansi, kontras, dan struktur lokal antara jendela frame asli dan terkompresi (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>SSIM(x, y) = ((2*mu_x*mu_y + C1)*(2*sigma_xy + C2)) / ((mu_x^2 + mu_y^2 + C1)*(sigma_x^2 + sigma_y^2 + C2)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan pada suatu patch lokal terukur mu_x = 100, mu_y = 98, sigma_x = 20, sigma_y = 18, dan kovariansi sigma_xy = 340 dengan C1 = 6,5 dan C2 = 58,5. Pembilang = (19.606,5) x (738,5) = 14.479.400,25. Penyebut = (19.610,5) x (782,5) = 15.345.216,25. Maka SSIM = 14.479.400,25 / 15.345.216,25 = 0,9436 (sangat mirip secara struktural). Latihan: Jika mu_x = mu_y = 120, sigma_x = sigma_y = 15, dan sigma_xy = 225 (identik sempurna), tunjukkan bahwa nilai SSIM tepat bernilai 1,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi MS-SSIM bobot 5-skala secara detail.</p>
<h4>Keterkaitan</h4>
<p>Menyambung metrik gabungan VMAF Subbab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan skor SSIM dari dua ukuran jendela atau resolusi tampilan yang berbeda seakan berada pada skala identik.</p>
</details>
<details open>
<summary><h3>C. VMAF (Video Multimethod Assessment Fusion)</h3></summary>
<p><strong>Catatan:</strong> Membahas metrik industri streaming standar Netflix yang memadukan fitur visual dengan model machine learning.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fitur utama VMAF (VIF, DLM, temporal motion), interpretasi skor 0–100, dan efek resolusi layar (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Pengembangan Netflix untuk mencerminkan korelasi tinggi terhadap penilaian manusia (MOS); penggabungan fitur Visual Information Fidelity (VIF), Detail Loss Metric (DLM), dan selisih gerak antar frame; perbedaan model 1080p vs 4K vs ponsel; rentang praktis VMAF >= 93 dianggap nyaris tak terlihat cacatnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>VMAF adalah metrik kualitas video perseptual berbasis pembelajaran mesin (SVM) yang menggabungkan beberapa fitur kualitas spasial dan temporal menjadi satu skor 0 hingga 100 sesuai persepsi penonton (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan keputusan industri: beda VMAF sebesar ~6 poin kira-kira setara dengan 1 tingkat Just Noticeable Difference (JND) bagi mayoritas penonton.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tangga ABR 1080p, sebuah video yang dikodekan 3,0 Mbps menghasilkan VMAF 82, 4,5 Mbps menghasilkan VMAF 90, dan 6,0 Mbps menghasilkan VMAF 94. Menaikkan bitrate ke 10 Mbps hanya menaikkan VMAF ke 96 (+2 poin, jauh di bawah ambang 1 JND = 6 poin). Oleh karena itu, platform menghentikan rung puncak 1080p pada 6,0 Mbps untuk menghemat 40% biaya bandwidth tanpa menurunkan pengalaman visual. Latihan: Tentukan rung mana yang sudah mengalami diminishing returns bila 720p memberi skor VMAF: 1 Mbps=74, 2 Mbps=86, 3 Mbps=93, 4 Mbps=95,5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas versi VMAF-NEG (No Enhancement Gain) secara teknis mendalam.</p>
<h4>Keterkaitan</h4>
<p>Digunakan sebagai tolok ukur pada kurva BD-Rate Subbab 13.D dan tangga ABR Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan skor VMAF video 720p secara langsung tanpa melakukan penskalaan ulang ke resolusi tampilan target (misalnya 1080p) terlebih dahulu.</p>
</details>
<details open>
<summary><h3>D. Bjøntegaard Delta Rate (BD-Rate) dan BD-PSNR</h3></summary>
<p><strong>Catatan:</strong> Membahas standar ilmiah paling adil untuk membandingkan efisiensi kompresi dua codec di empat titik bitrate.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara membaca angka BD-Rate negatif/positif dan menghitung selisih efisiensi rata-rata antara dua codec (Sullivan et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Evaluasi minimal 4 titik QP berbeda (misalnya 22, 27, 32, 37); interpolasi kurva kubik log-bitrate terhadap kualitas (PSNR/VMAF); arti BD-Rate negatif (misal -35% berarti hemat 35% bitrate pada kualitas sama) dan BD-PSNR positif (+1,5 dB pada bitrate sama).</p>
<h4>Definisi &amp; notasi</h4>
<p>BD-Rate (Bjøntegaard Delta Rate) mengukur persentase selisih rata-rata laju bit antara dua kurva laju-distorsi codec pada rentang kualitas objektif yang sama melalui integrasi interpolasi polinomial kubik (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>BD-Rate = (10^(rata-rata selisih log10(R)) - 1) x 100%; nilai negatif = codec uji lebih hemat bit daripada jangkar (anchor).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat membandingkan x265 terhadap jangkar x264 pada 4 titik kualitas PSNR yang sama, hasil integrasi kurva menunjukkan rata-rata selisih log10(R) sebesar -0,2218. Maka BD-Rate = (10^(-0,2218) - 1) x 100% = (0,600 - 1) x 100% = -40,0%, artinya x265 menghemat rata-rata 40% bitrate dibanding x264 pada PSNR identik. Latihan: Hitung persentase BD-Rate apabila rata-rata selisih log10(R) antara AV1 dan jangkar HEVC adalah -0,1549.</p>
<h4>Batas Cakupan</h4>
<p>Interpolasi kubik BD-Rate dapat tidak akurat bila rentang kualitas kedua codec tidak tumpang tindih dengan baik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar seluruh perbandingan objektif H.264 vs HEVC vs AV1 pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan dua codec hanya pada satu titik bitrate lalu mengklaim salah satu codec selalu unggul di seluruh rentang kualitas.</p>
</details>
<details open>
<summary><h3>E. Uji Subjektif MOS (Mean Opinion Score) dan Standar ITU-R BT.500</h3></summary>
<p><strong>Catatan:</strong> Membahas standar pengujian manusia sebagai rujukan tertinggi kebenaran kualitas visual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang skenario uji subjektif ACR/DSIS dan menghitung nilai rata-rata MOS beserta selang kepercayaan (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Skala MOS 1–5 (1 = buruk, 5 = sangat baik); metode DSIS (Double Stimulus Impairment Scale) dan DCR/ACR; kebutuhan lingkungan ruangan terkendali dan minimal 15–24 penilai non-ahli; validasi metrik objektif terhadap MOS via korelasi Pearson/Spearman.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mean Opinion Score (MOS) adalah nilai rata-rata penilaian kualitas visual subjektif dari panel pengamat manusia pada skala 1 hingga 5 berdasarkan protokol baku seperti ITU-R BT.500 (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>MOS = (1 / N) x sum_(i=1)^N skor_i; simpangan baku s digunakan menghitung rentang kepercayaan 95%: CI = 1,96 x s / sqrt(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah uji panel 16 penilai terhadap klip AV1 1080p 2,5 Mbps, diperoleh distribusi nilai: 8 orang memberi skor 4, 6 orang memberi skor 5, dan 2 orang memberi skor 3. Maka MOS = (8x4 + 6x5 + 2x3) / 16 = (32 + 30 + 6) / 16 = 68 / 16 = 4,25 (antara Baik dan Sangat Baik). Latihan: Hitung skor MOS bila 20 pengamat memberikan: 4 skor 5, 10 skor 4, 5 skor 3, dan 1 skor 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengujian pairwise comparison Bradley-Terry secara statistik mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi ground truth kalibrasi metrik VMAF Subbab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap skor MOS 4,2 dari 4 orang insinyur video di layar laptop sudah mewakili penonton awam di TV ruang tamu.</p>
</details>
</details>

<details open>
<summary><h2>Bab 14: Perbandingan Kompresi, Kompleksitas, Lisensi, dan Dukungan Hardware (H.264 vs HEVC vs AV1)</h2></summary>
<p><strong>Catatan:</strong> Membahas pertukaran menyeluruh di antara ketiga codec utama dari sisi efisiensi, biaya encoding, royalti paten, dan akselerasi silikon.</p>
<details open>
<summary><h3>A. Perbandingan Efisiensi Kompresi Lintas Resolusi (360p hingga 4K)</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi persentase penghematan bitrate nyata pada masing-masing kelas resolusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan perkiraan penghematan BD-Rate H.264, HEVC, dan AV1 pada resolusi mobile rendah hingga UHD 4K (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Keunggulan kecil blok besar pada 360p/480p dibanding 1080p/4K; estimasi industri BD-Rate: HEVC ~-35% sampai -45% vs H.264, AV1 ~-20% sampai -30% vs HEVC (atau -50% vs H.264); perbedaan perilaku pada konten animasi, live-action, dan screencast.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan efisiensi lintas resolusi mengukur bagaimana penghematan bitrate relatif antara H.264, HEVC, dan AV1 berubah sesuai ukuran frame dan jenis konten video (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika HEVC menghemat a% dari H.264 dan AV1 menghemat b% dari HEVC, faktor sisa AV1 terhadap H.264 = (1 - a) x (1 - b).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan pada film 4K, HEVC menghemat 40% terhadap H.264 (sisa 0,60), dan AV1 menghemat 25% terhadap HEVC (sisa 0,75). Maka faktor bitrate AV1 terhadap H.264 adalah 0,60 x 0,75 = 0,45 — setara penghematan gabungan 55%. Untuk film H.264 20 Mbps, HEVC membutuhkan ~12 Mbps dan AV1 hanya ~9 Mbps. Latihan: Jika H.264 membutuhkan 12 Mbps dan HEVC menghemat 35% sementara AV1 menghemat 20% lagi dari HEVC, hitung perkiraan bitrate HEVC dan AV1.</p>
<h4>Batas Cakupan</h4>
<p>Angka efisiensi aktual bervariasi tergantung implementasi encoder (x264 vs x265 vs SVT-AV1) dan preset kecepatan.</p>
<h4>Keterkaitan</h4>
<p>Menyambung ekonomi CDN pada Bab 1.D dan Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira rasio penghematan AV1 selalu identik di semua genre video; screencast teks sangat diuntungkan oleh Palette/IntraBC AV1.</p>
</details>
<details open>
<summary><h3>B. Beban Komputasi Encoding dan Decoding (Software vs Hardware)</h3></summary>
<p><strong>Catatan:</strong> Membahas pertukaran kecepatan encoding CPU/GPU terhadap penurunan laju bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan faktor kelambatan encoding software dan kebutuhan siklus CPU decoding antar H.264, HEVC, dan AV1 (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Biaya encoding software: HEVC (x265) ~3x–6x lebih lambat dari H.264 (x264); AV1 (libaom) dapat 10x–30x lebih lambat (encoder modern SVT-AV1 memangkas jarak tersebut melalui preset); biaya daya baterai ponsel saat decoding software AV1 tanpa silikon khusus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kompleksitas komputasi codec mengukur total siklus prosesor, konsumsi daya, dan kebutuhan memori yang diperlukan untuk mengeksekusi proses encoding maupun decoding video secara real-time (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu encoding total (detik) = (Durasi_video x FPS_video) / Kecepatan_encoding_fps; biaya compute = Waktu_jam x Tarif_server_per_jam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah video berdurasi 60 menit pada 30 fps memiliki 108.000 frame. Pada server yang sama, x264 memproses 60 fps (selesai 30 menit), x265 memproses 15 fps (selesai 120 menit), dan AV1 preset lambat memproses 3 fps (selesai 600 menit = 10 jam). Jika tarif server cloud Rp10.000/jam, biaya encoding tunggalnya berturut-turut Rp5.000, Rp20.000, dan Rp100.000. Latihan: Hitung waktu encoding (menit) dan biaya compute (Rp) untuk film 90 menit 24 fps pada kecepatan encoder 12 fps dan tarif server Rp12.000/jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membandingkan benchmark chip ASIC khusus seperti Google Argos VCU atau NVIDIA NVENC.</p>
<h4>Keterkaitan</h4>
<p>Menyambung analisis titik impas (break-even) compute vs bandwidth CDN pada Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengaktifkan AV1 untuk seluruh video berpenonton rendah (long-tail UGC) sehingga biaya compute justru jauh melampaui penghematan CDN.</p>
</details>
<details open>
<summary><h3>C. Lanskap Paten, Royalti, dan Risiko Lisensi (MPEG LA, Access Advance, AOMedia)</h3></summary>
<p><strong>Catatan:</strong> Membahas perbedaan mendasar ekosistem komersial tertutup vs konsorsium bebas royalti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan risiko biaya royalti dan struktur pool lisensi antara H.264/AVC, HEVC/H.265, dan AV1 (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>H.264 berada di bawah satu pool utama (Via LA / MPEG LA) yang stabil dan matang; HEVC terpecah dalam beberapa pool paten (Access Advance, Via LA, Velos Media/lainnya) yang sempat menghambat adopsi web; AV1 bebas royalti di bawah lisensi paten AOMedia 1.0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fragmentasi lisensi paten terjadi ketika paten esensial standar suatu codec tersebar pada beberapa lembaga pengelola berbeda sehingga menimbulkan ketidakpastian biaya royalti bagi pembuat browser dan layanan streaming (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total biaya kepemilikan codec (TCO) = Biaya_Encoding + Biaya_CDN + Biaya_Lisensi_dan_Royalti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi ilustratif TCO tahunan untuk layanan distribusi ke 1.000.000 pengguna: misalkan skenario codec A memerlukan biaya encoding Rp200.000.000, biaya CDN Rp5.000.000.000, dan biaya lisensi/royalti ilustratif Rp800.000.000, sehingga TCO = Rp6.000.000.000. Skenario codec bebas royalti B (royalti Rp0) menaikkan biaya encoding menjadi Rp900.000.000 tetapi menekan CDN menjadi Rp3.800.000.000, menghasilkan TCO = 900 + 3.800 + 0 = Rp4.700.000.000 (hemat Rp1,3 miliar/tahun atau 21,67%). Latihan: Hitung TCO kedua skenario apabila biaya CDN codec A turun menjadi Rp3.500.000.000 dan codec B menjadi Rp2.900.000.000 sementara biaya encoding dan royalti tetap.</p>
<h4>Batas Cakupan</h4>
<p>Uraian bersifat edukatif teknis ekosistem industri dan bukan nasihat hukum paten.</p>
<h4>Keterkaitan</h4>
<p>Menyambung latar belakang pembentukan Alliance for Open Media pada Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira royalti codec hanya berlaku pada pembuat hardware TV dan tidak pernah memengaruhi keputusan browser atau aplikasi streaming.</p>
</details>
<details open>
<summary><h3>D. Ekosistem Dukungan Hardware Decoding di Ponsel, Smart TV, dan Browser</h3></summary>
<p><strong>Catatan:</strong> Membahas realitas kompatibilitas perangkat klien yang menentukan kapan sebuah codec aman dikirim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan kesiapan hardware decoder H.264, HEVC, dan AV1 serta dampak ketidakcocokan terhadap fallback codec (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>H.264 didukung ~99,9% seluruh perangkat di dunia (aman sebagai fallback universal); HEVC sangat kuat di iOS/macOS, Apple TV, Smart TV 4K modern, dan Windows/Android flagship; AV1 didukung native di Android 10+, Chrome/Firefox/Edge modern, iPhone 15 Pro+, serta chip TV/GPU generasi baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hardware video decoding menggunakan sirkuit ASIC khusus pada SoC/GPU untuk mendekode bitstream video secara real-time dengan konsumsi daya baterai jauh lebih rendah daripada CPU umum (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan efektif platform = sum_(segmen perangkat yang mendukung hardware/software lancar) Pangsa_Pengguna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah platform streaming di Indonesia memiliki 65% pengguna ponsel Android kelas menengah-lama (hanya hardware H.264), 25% Android baru/iOS terbaru (dukungan HEVC/AV1), dan 10% Smart TV 4K (dukungan HEVC + AV1), maka platform wajib tetap mempertahankan ladder H.264 untuk melayani 65% pengguna tanpa panas berlebih, sembari menyajikan AV1/HEVC hanya bagi 35% perangkat yang mampu. Latihan: Hitung persentase trafik yang dapat dihemat total jika 40% pengguna mendukung AV1 dengan penghematan bitrate 45% dibanding H.264.</p>
<h4>Batas Cakupan</h4>
<p>Persentase adopsi perangkat keras berubah setiap tahun seiring siklus pergantian ponsel pengguna.</p>
<h4>Keterkaitan</h4>
<p>Menyambung strategi multi-codec ladder pada platform streaming Indonesia Bab 18.D.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus aliran H.264 sepenuhnya dengan asumsi seluruh browser modern mendukung AV1 tanpa menguji konsumsi baterai ponsel lawas.</p>
</details>
<details open>
<summary><h3>E. Matriks Keputusan Pemilihan Codec Berdasarkan Skenario Industri</h3></summary>
<p><strong>Catatan:</strong> Merangkum pemilihan H.264 vs HEVC vs AV1 untuk VOD, live, konferensi video, dan arsip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih codec optimal beserta konfigurasi target berdasarkan kendala latensi, perangkat, anggaran CDN, dan resolusi (Sze et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Live event universal / kompatibilitas mutlak -> H.264; siaran UHD 4K/HDR di Smart TV & ekosistem Apple -> HEVC Main 10; VOD berskala masif di web/Android modern -> AV1 (dengan fallback H.264); konferensi video latensi rendah -> H.264/VP9/AV1 hardware.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks keputusan codec memetakan skenario aplikasi nyata terhadap codec video paling ekonomis dan kompatibel berdasarkan batas latensi, daya perangkat, dan volume tayangan (Sze et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan titik impas jumlah tayangan (N_impas) untuk membenarkan codec mahal: N_impas = (Biaya_Enc_baru - Biaya_Enc_lama) / (Hemat_CDN_per_tayangan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan encoding ulang satu film 1 jam ke AV1 memakan biaya tambahan compute Rp80.000 dibanding H.264. Jika setiap tayangan penuh AV1 menghemat data sebesar 1,2 GB dengan biaya CDN Rp800/GB (hemat Rp960 per tayangan), maka titik impas tercapai pada N_impas = 80.000 / 960 = 83,3 (dibulatkan 84 tayangan). Video dengan ratusan ribu tayangan sangat menguntungkan memakai AV1, sedangkan video dengan hanya 5 tayangan cukup memakai H.264. Latihan: Hitung jumlah tayangan titik impas apabila tambahan biaya encoding Rp150.000 dan penghematan CDN per tayangan Rp1.250.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan faktor biaya penyimpanan ekstra duplikasi multi-codec yang dikaji pada Bab 19.B.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh temuan Bab 14 sebelum masuk ke pengemasan kontainer Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Memilih satu codec tunggal untuk semua jenis konten tanpa menghitung titik impas tayangan.</p>
</details>
</details>

<details open>
<summary><h2>Bab 15: Kontainer Media, NAL Unit, Fragmented MP4 (fMP4), dan Paketisasi MPEG-TS</h2></summary>
<p><strong>Catatan:</strong> Membahas cara bitstream mentah video dibungkus, diberi penanda waktu, dan disiapkan untuk transmisi HTTP streaming.</p>
<details open>
<summary><h3>A. Pemisahan Video Coding Layer (VCL) vs Network Abstraction Layer (NAL)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan struktur pembungkusan bitstream H.264/HEVC dalam unit NAL yang ramah jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan isi VCL NAL unit (slice data) dan non-VCL NAL unit (SPS, PPS, SEI, AUD) beserta format Annex B vs AVCC/HVCC (Wiegand et al., 2003).</p>
<h4>Poin bahasan</h4>
<p>Header NAL unit 1 byte (H.264) atau 2 byte (HEVC); start code 0x000001 / 0x00000001 (Annex B untuk siaran/MPEG-TS) vs awalan panjang byte (AVCC/HVCC untuk MP4); emulation prevention byte (0x03) agar start code tidak muncul tidak sengaja di payload.</p>
<h4>Definisi &amp; notasi</h4>
<p>Network Abstraction Layer (NAL) adalah lapisan pembungkus H.264/HEVC yang memformat data terkompresi VCL dan parameter dekoding non-VCL ke dalam paket unit yang mudah dipetakan ke beragam jaringan atau kontainer (Wiegand et al., 2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Format Annex B: [0x00 0x00 0x00 0x01][NAL Header][Payload]; Format AVCC: [4-byte Length][NAL Header][Payload].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aliran Annex B H.264, jika deretan byte data payload kebetulan membentuk urutan terlarang 0x00 0x00 0x01, encoder wajib menyisipkan emulation prevention byte 0x03 menjadi 0x00 0x00 0x03 0x01 agar decoder tidak salah mengiranya sebagai awal NAL unit baru. Saat masuk ke tahap dekoding, byte 0x03 dibuang kembali. Latihan: Ubah urutan payload mentah [0x00, 0x00, 0x00, 0x45] menjadi urutan yang aman terhadap start-code emulation pada format Annex B.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci struktur OBU (Open Bitstream Unit) milik AV1 secara level bit.</p>
<h4>Keterkaitan</h4>
<p>Menyambung hierarki SPS/PPS Bab 1.E dan pengemasan fMP4/MPEG-TS Subbab 15.C–D.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan bitstream Annex B langsung ke dalam kontainer MP4 tanpa mengonversi start code menjadi panjang 4-byte.</p>
</details>
<details open>
<summary><h3>B. Struktur Kontainer MP4 (ISOBMFF): Box ftyp, moov, dan mdat</h3></summary>
<p><strong>Catatan:</strong> Membahas anatomi atom/box MP4 tradisional serta pentingnya penempatan moov di awal berkas (faststart).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi box ftyp, moov, mdat dan alasan teknik faststart wajib bagi pemutaran video web (ISO/IEC 14496-12, 2026).</p>
<h4>Poin bahasan</h4>
<p>Konsep box berformat [size (4 byte)][type (4 karakter)][data]; ftyp (kompatibilitas merek); moov (indeks waktu, offset byte, metadata SPS/PPS); mdat (payload data video/audio mentah); masalah playback tertunda jika moov berada di akhir berkas.</p>
<h4>Definisi &amp; notasi</h4>
<p>ISOBMFF (MP4) adalah format kontainer media berbasis struktur box bersarang yang menyimpan data audio/video terkompresi di dalam box mdat beserta tabel indeks pemutaran di dalam box moov (ISO/IEC 14496-12, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran minimal sebuah box standar = 8 byte (4 byte uint32 ukuran + 4 byte FourCC tipe box).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas MP4 sederhana tersusun dari 1 box ftyp (24 byte termasuk header 8 byte), 1 box mdat sebesar 99.500.000 byte (payload + header 8 byte), dan 1 box moov sebesar 500.000 byte yang membungkus 25 sub-box indeks. Total overhead header dasar untuk ketiga box utama dan 25 sub-box tersebut adalah (3 + 25) x 8 = 224 byte. Dengan opsi faststart yang memindahkan moov tepat sesudah ftyp, pemutar cukup mengunduh 24 + 500.000 = 500.024 byte awal (0,50% ukuran file) untuk langsung menampilkan frame pertama tanpa menunggu HTTP Range tambahan. Latihan: Hitung total overhead header dasar (byte) bila sebuah kontainer MP4 memiliki 4 box tingkat atas dan 36 sub-box standar berukuran header 8 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas seluruh sub-box metadata iTunes/ID3 atau DRM PSSH secara lengkap.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat pemahaman Fragmented MP4 (fMP4) pada Subbab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mengganti ekstensi .mkv menjadi .mp4 otomatis mengubah struktur box atau codec di dalamnya.</p>
</details>
<details open>
<summary><h3>C. Fragmented MP4 (fMP4): init.mp4, moof, dan mdat untuk Streaming</h3></summary>
<p><strong>Catatan:</strong> Membahas modifikasi MP4 menjadi potongan segmen mandiri yang kompatibel untuk HLS dan MPEG-DASH sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan MP4 biasa terhadap Fragmented MP4 (fMP4) dan menghitung overhead per segmen fragmen (ISO/IEC 14496-12, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan header inisialisasi (init.mp4 berisi ftyp + moov kosong) dari segmen media (pasangan moof + mdat); penghapusan ketergantungan pada satu moov raksasa; kunci penyatuan format segmen HLS & DASH (CMAF).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fragmented MP4 (fMP4) memecah indeks media MP4 ke dalam potongan-potongan header lokal (moof) yang dipasangkan dengan data media (mdat) sehingga setiap segmen dapat diunduh, dicache, dan diputar secara mandiri (ISO/IEC 14496-12, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah fragmen segmen VOD = ceil(Durasi_total / Durasi_segmen); overhead rata-rata box moof sekitar 0,5–2 KB per segmen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah video berdurasi 30 menit (1.800 detik) dikemas menjadi segmen fMP4 berdurasi 4 detik, menghasilkan 1.800 / 4 = 450 segmen media ditambah 1 berkas init.mp4 (~800 byte). Jika rata-rata header moof sebesar 1,2 KB per segmen, total overhead indeks fMP4 adalah 450 x 1,2 = 540 KB (hanya 0,06% pada video 900 MB). Latihan: Hitung jumlah segmen dan total overhead moof (KB) bila video 2 jam dikemas dalam segmen fMP4 2 detik dengan rata-rata moof 1,5 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci parsing level byte tabel trun/tfdt di dalam moof.</p>
<h4>Keterkaitan</h4>
<p>Menyambung langsung ke standar penyatuan CMAF pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengunduh segmen media fMP4 (.m4s) secara terpisah dan mencoba memutarnya tanpa terlebih dahulu menyatukan init.mp4.</p>
</details>
<details open>
<summary><h3>D. MPEG-2 Transport Stream (MPEG-TS): Paket 188 Byte dan Overhead</h3></summary>
<p><strong>Catatan:</strong> Membahas format kontainer tradisional siaran TV dan HLS generasi awal yang tahan gangguan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan struktur paket 188 byte MPEG-TS (header 4 byte + payload 184 byte) dan menghitung persentase overhead-nya (ISO/IEC 13818-1, 2019).</p>
<h4>Poin bahasan</h4>
<p>Ukuran paket tetap 188 byte dengan sync byte 0x47; multiplexing PAT, PMT, dan aliran PES video/audio melalui PID; keandalan tinggi di saluran siaran berisiko error namun overhead lebih besar (~5–10%) dibanding fMP4.</p>
<h4>Definisi &amp; notasi</h4>
<p>MPEG-2 Transport Stream (MPEG-TS) adalah kontainer streaming yang membungkus video, audio, dan tabel pensinyalan (PAT/PMT) ke dalam paket berukuran tetap 188 byte untuk ketahanan siaran dan penyinkronan waktu (ISO/IEC 13818-1, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead header dasar TS = 4 / 188 = 2,13% (belum termasuk PES header, adaptation field, PAT/PMT, dan stuffing byte akhir).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mengangkut payload murni sebesar 1.000.000 byte (1 MB), diperlukan ceil(1.000.000 / 184) = 5.435 paket MPEG-TS. Ukuran total yang terkirim adalah 5.435 x 188 = 1.021.780 byte — overhead header tetap sebesar 21.780 byte (2,18%), dan setelah ditambah header PES serta tabel PAT/PMT umumnya mencapai 5–8%. Inilah alasan industri modern beralih dari TS ke fMP4 yang ber-overhead < 1%. Latihan: Hitung jumlah paket MPEG-TS dan total byte terpakai untuk mengangkut payload video sebesar 500.000 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem enkripsi CSA/BISS siaran satelit.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding efisiensi langsung terhadap segmen fMP4 pada HLS Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan segmen MPEG-TS (.ts) untuk mendistribusikan video AV1; AV1 secara resmi dikemas di dalam fMP4/CMAF atau WebM/MKV.</p>
</details>
<details open>
<summary><h3>E. Sinkronisasi Audio-Video: DTS, PTS, Timescale, dan Drift</h3></summary>
<p><strong>Catatan:</strong> Membahas mekanisme penyelarasan jam pemutaran antara trek video dan audio terkompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi nilai PTS/DTS menggunakan timescale kontainer dan menghitung potensi drift audio-video (ISO/IEC 14496-12, 2026; ISO/IEC 13818-1, 2019).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan jam referensi umum timescale 90.000 Hz pada MPEG-TS dan MP4 video; konversi frame rate pecahan NTSC (29,97 fps = 30.000/1.001); perbedaan durasi frame video (33,37 ms) vs frame audio AAC (1.024/48.000 = 21,33 ms); pencegahan lip-sync drift.</p>
<h4>Definisi &amp; notasi</h4>
<p>Timescale adalah resolusi detak jam integer per detik yang digunakan kontainer media untuk menyimpan timestamp DTS dan PTS tanpa galat pembulatan floating-point (ISO/IEC 14496-12, 2026; ISO/IEC 13818-1, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Interval tick PTS per frame = timescale / fps; pada MPEG-TS timescale = 90.000 Hz.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk video 30 fps dengan timescale 90.000 Hz, jarak PTS antar frame tepat bernilai 90.000 / 30 = 3.000 tick. Untuk audio AAC-LC 48 kHz (1.024 sampel per frame), durasi satu frame audio adalah 1.024 / 48.000 = 21,333 ms atau 1.920 tick (90.000 x 1.024 / 48.000). Bila video 29,97 fps salah ditandai sebagai 30 fps, dalam 1 jam (3.600 detik) akan terjadi drift sebesar 3,6 detik (audio dan gambar meleset jauh). Latihan: Hitung interval tick PTS per frame untuk video 24 fps dan 60 fps pada timescale 90.000 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penjadwalan kompensasi NTP/PTP pada siaran live multi-kamera.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengurutan DTS/PTS B-frame Bab 4.C dan segmentasi ABR Bab 16–17.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan 29,97 fps menjadi 30 fps di header kontainer sehingga sinkronisasi bibir meleset perlahan pada video berdurasi panjang.</p>
</details>
</details>

<details open>
<summary><h2>Bab 16: Protokol Adaptive Bitrate Streaming: HTTP Live Streaming (HLS / RFC 8216)</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur manifest M3U8, segmen media, dukungan fMP4, enkripsi, dan evolusi Low-Latency HLS.</p>
<details open>
<summary><h3>A. Arsitektur Master Playlist (Multivariant) dan Media Playlist M3U8</h3></summary>
<p><strong>Catatan:</strong> Membedakan daftar indeks variasi bitrate terhadap daftar segmen waktu pada HLS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan struktur sintaks dan peran tag #EXT-X-STREAM-INF, #EXT-X-TARGETDURATION, dan #EXTINF sesuai RFC 8216 (Pantos & May, 2017).</p>
<h4>Poin bahasan</h4>
<p>File teks UTF-8 berbasis HTTP biasa (ramah cache CDN); Master Playlist (kini disebut Multivariant Playlist) mendefinisikan daftar varian BANDWIDTH, RESOLUTION, CODECS; Media Playlist mendaftar URL segmen dan durasinya.</p>
<h4>Definisi &amp; notasi</h4>
<p>HTTP Live Streaming (HLS) adalah protokol pengiriman video adaptif berbasis HTTP yang membagi tayangan menjadi segmen pendek dan mendeskripsikannya melalui berkas daftar putar M3U8 (Pantos & May, 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan RFC 8216: setiap nilai durasi #EXTINF yang dibulatkan ke bilangan bulat terdekat wajib <= #EXT-X-TARGETDURATION.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Media Playlist memiliki segmen berdurasi 3,84 detik, 4,00 detik, dan 4,12 detik. Nilai #EXT-X-TARGETDURATION harus ditetapkan minimal 4 (bukan 3) karena pembulatan terdekat 4,12 adalah 4; jika muncul satu segmen berdurasi 4,60 detik (dibulatkan 5), maka playlist melanggar RFC 8216 bila TARGETDURATION masih 4. Latihan: Tentukan nilai minimum #EXT-X-TARGETDURATION bila durasi segmen berturut-turut adalah 5,90 detik, 6,05 detik, dan 6,52 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas seluruh daftar 30+ tag opsional spesifikasi HLS versi terbaru.</p>
<h4>Keterkaitan</h4>
<p>Menyambung syarat Closed GOP IDR Alignment pada Bab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan tag CODECS kosong atau salah pada #EXT-X-STREAM-INF sehingga pemutar gagal memilih antara varian H.264 dan HEVC.</p>
</details>
<details open>
<summary><h3>B. Transisi Segmen MPEG-TS (.ts) ke Fragmented MP4 (.m4s) di HLS</h3></summary>
<p><strong>Catatan:</strong> Membahas penambahan dukungan fMP4 di HLS untuk menghemat overhead dan menyatukan penyimpanan dengan DASH.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan tag #EXT-X-MAP pada HLS fMP4 serta keunggulan byte-range dan penyatuan format (Pantos & May, 2017).</p>
<h4>Poin bahasan</h4>
<p>Pengenalan #EXT-X-MAP:URI=init.mp4 untuk memuat header inisialisasi; dukungan HEVC di ekosistem Apple (wajib fMP4, bukan .ts); pengurangan overhead paket dari ~5–8% (.ts) menjadi < 1% (.m4s).</p>
<h4>Definisi &amp; notasi</h4>
<p>HLS berbasis fMP4 menggantikan segmen MPEG-TS tradisional dengan potongan Fragmented MP4 yang diawali header inisialisasi tunggal melalui tag #EXT-X-MAP (Pantos & May, 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan penyimpanan duplikat bila 1 set berkas fMP4 melayani HLS dan DASH sekaligus = 50% (tanpa menyimpan salinan .ts terpisah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah platform memiliki pustaka VOD sebesar 40 TB dalam format HLS (.ts) dan 40 TB dalam format DASH (.m4s) (total 80 TB). Dengan beralih ke segmen fMP4 tunggal dan menyertakan #EXT-X-MAP pada manifest M3U8, penyimpanan menyusut drastis menjadi 40 TB (hemat 40 TB/bulan) ditambah efisiensi cache CDN yang meningkat dua kali lipat. Latihan: Hitung penghematan overhead jaringan (GB) per 100 TB video bersih apabila beralih dari kontainer MPEG-TS (overhead 6%) ke fMP4 (overhead 0,8%).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dukungan pemutar browser lawas yang hanya mengerti .ts.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan MPEG-TS vs fMP4 pada Bab 15.C–D.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan tag #EXT-X-VERSION:7 atau lebih tinggi saat menyajikan segmen fMP4 di HLS.</p>
</details>
<details open>
<summary><h3>C. Enkripsi Segmen HLS: AES-128, SAMPLE-AES, dan FairPlay DRM</h3></summary>
<p><strong>Catatan:</strong> Membahas pengamanan distribusi konten video berbayar pada ekosistem HLS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan mekanisme enkripsi penuh AES-128 CBC, enkripsi sampel selektif SAMPLE-AES, dan manajemen lisensi DRM (Pantos & May, 2017).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan tag #EXT-X-KEY (METHOD=NONE, AES-128, SAMPLE-AES); kelemahan keamanan AES-128 murni bila kunci dikirim polos via HTTPS tanpa DRM; integrasi Apple FairPlay Streaming (FPS) melalui skema kunci CBCS.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tag #EXT-X-KEY pada HLS menentukan metode enkripsi dan lokasi kunci dekripsi bagi segmen media untuk melindungi konten dari pengunduhan dan redistribusi tanpa izin (Pantos & May, 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skema enkripsi pola parsial CBCS (MPEG-CENC) umum: 1 blok 16-byte dienkripsi, 9 blok berikutnya dibiarkan terbuka (pola 1:9) untuk meringankan beban perangkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pola enkripsi parsial CBCS 1:9, hanya 1 dari setiap 10 blok 16-byte pada payload video yang dienkripsi (10% data). Untuk film 4K berbitrate 15 Mbps, chip decoder hanya perlu mendekripsi rata-rata 1,5 Mbps beban AES sehingga hemat baterai dan tetap melindungi tayangan dari penyalinan langsung. Latihan: Hitung laju data rata-rata (Mbps) yang melewati mesin dekripsi AES untuk aliran 8 Mbps dengan pola CBCS 1:9.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas protokol pertukaran sertifikat KSM FairPlay secara baris kode.</p>
<h4>Keterkaitan</h4>
<p>Menyambung interoperabilitas DRM lintas HLS/DASH (CBCS) pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap enkripsi AES-128 di HLS sudah setara keamanannya dengan DRM perangkat keras (Widevine L1 / FairPlay).</p>
</details>
<details open>
<summary><h3>D. Strategi Cache CDN, Durasi Segmen, dan Latensi Start-Up HLS</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana panjang segmen memengaruhi waktu mulai putar, frekuensi permintaan HTTP, dan latensi live.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung latensi siaran langsung standar HLS (aturan 3 segmen) dan jumlah permintaan HTTP per jam tayangan (Pantos & May, 2017).</p>
<h4>Poin bahasan</h4>
<p>Aturan umum pemutar live menyimpan 3 segmen di buffer sebelum memutar (segmen 6 detik -> latensi minimum ~18 detik + proses encoding); lonjakan request HTTP/detik bila segmen diperpendek ke 1 detik; keseimbangan ukuran segmen 2–4 detik untuk VOD/live modern.</p>
<h4>Definisi &amp; notasi</h4>
<p>Latensi end-to-end HLS adalah selisih waktu antara kejadian nyata di kamera siaran dan tampilnya frame tersebut di layar penonton, yang sangat ditentukan oleh ukuran segmen dan kedalaman buffer awal pemutar (Pantos & May, 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Latensi minimum live HLS standar kira-kira = (N_buffer x Durasi_segmen) + T_encode_dan_distribusi; jumlah request HTTP per jam = 3.600 / Durasi_segmen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada siaran langsung HLS dengan segmen 6 detik dan buffer awal 3 segmen, latensi pemutar minimal 3 x 6 = 18 detik (ditambah encoding/CDN ~4 detik -> total 22 detik). Jumlah permintaan HTTP dari satu penonton per jam adalah 3.600 / 6 = 600 request. Jika segmen dipersingkat menjadi 2 detik, latensi turun menjadi ~10 detik, tetapi beban request CDN melonjak 3x menjadi 1.800 request/jam per penonton. Latihan: Hitung jumlah request HTTP per jam untuk 100.000 penonton serentak jika durasi segmen adalah 4 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimalisasi konfigurasi HTTP/2 push atau CDN origin shielding.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kebutuhan Low-Latency HLS Subbab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Memangkas segmen HLS menjadi 0,5 detik pada siaran berskala ratusan ribu penonton tanpa menyiapkan infrastruktur request/detik CDN.</p>
</details>
<details open>
<summary><h3>E. Low-Latency HLS (LL-HLS): Partial Segments dan Blocking Playlist Reload</h3></summary>
<p><strong>Catatan:</strong> Membahas mekanisme pemangkasan latensi live HLS menjadi 2–4 detik tanpa mengorbankan efisiensi cache CDN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja #EXT-X-PART (sub-segmen parsial), preload hints, dan blocking playlist reload pada LL-HLS (Pantos & May, 2017).</p>
<h4>Poin bahasan</h4>
<p>Pemecahan segmen penuh 4 detik menjadi bagian kecil (part) 0,2–0,5 detik; pengiriman partial segment begitu selesai dienkode tanpa menunggu GOP penuh; pemangkasan polling berulang lewat HTTP blocking reload; latensi mendekati siaran TV kabel (2–4 detik).</p>
<h4>Definisi &amp; notasi</h4>
<p>Low-Latency HLS (LL-HLS) memperluas spesifikasi HLS standar menggunakan partial segments dan mekanisme penahanan permintaan playlist di server agar penonton dapat memutar tayangan langsung dengan latensi di bawah 4 detik (Pantos & May, 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah part per segmen = Durasi_segmen / Durasi_part.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pertandingan sepak bola live dengan segmen induk 4 detik dan ukuran part 0,4 detik, setiap segmen terdiri atas 4 / 0,4 = 10 partial segments. Penonton yang baru bergabung cukup menunggu unduhan 2–3 part (~1,2 detik) dibanding menunggu 3 segmen penuh (12 detik), sehingga teriakan gol tidak tertinggal terlalu jauh dari siaran TV. Latihan: Tentukan jumlah partial segment per segmen bila durasi segmen 6 detik dan durasi part 0,5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas protokol alternatif WebRTC yang mencapai latensi < 500 ms.</p>
<h4>Keterkaitan</h4>
<p>Sejajar dengan Low-Latency DASH (LL-DASH) yang dikaji pada Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira LL-HLS menghilangkan kewajiban segmen penuh; segmen induk penuh tetap wajib dibuat untuk pemutar lama dan akses acak.</p>
</details>
</details>

<details open>
<summary><h2>Bab 17: Protokol Adaptive Bitrate Streaming: MPEG-DASH (ISO/IEC 23009-1) dan CMAF</h2></summary>
<p><strong>Catatan:</strong> Membahas standar terbuka internasional MPEG-DASH, struktur XML MPD, penyatuan format CMAF, serta latensi rendah chunked transfer.</p>
<details open>
<summary><h3>A. Struktur Hierarki MPD XML: Period, AdaptationSet, dan Representation</h3></summary>
<p><strong>Catatan:</strong> Membedah dokumen manifest XML MPEG-DASH yang bersifat agnostik terhadap codec.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan fungsi elemen Period, AdaptationSet, dan Representation pada berkas MPD sesuai ISO/IEC 23009-1 (ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>Manifest XML (.mpd) yang fleksibel dan standar terbuka ISO/IEC; Period membagi garis waktu (misalnya konten utama vs jeda iklan); AdaptationSet mengelompokkan trek (video, audio bahasa Indonesia, subtitle); Representation memuat variasi bitrate/resolusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Media Presentation Description (MPD) adalah dokumen manifest XML standar MPEG-DASH yang menjelaskan struktur temporal, pilihan bahasa, codec, serta lokasi URL seluruh segmen media adaptif (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total aliran media dalam 1 AdaptationSet video = jumlah elemen Representation di dalamnya (misalnya 6–8 tangga bitrate).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tayangan film berdurasi 90 menit dipecah menjadi 1 Period utama berisi 3 AdaptationSet: video (6 Representation dari 360p hingga 4K), audio Indonesia (2 Representation AAC 64/128 kbps), dan subtitle teks (2 bahasa). Total kombinasi variasi video dan audio yang dapat dipilih klien adalah 6 x 2 = 12 kombinasi adaptif. Latihan: Jika suatu acara memiliki 2 Period, di mana tiap Period punya 1 AdaptationSet video (5 rung) dan 1 AdaptationSet audio (3 bahasa), berapa total Representation yang tercantum di MPD?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas seluruh atribut opsional XLink atau dynamic event stream.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan struktur manifest terhadap M3U8 HLS pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap MPEG-DASH memaksa penggunaan satu codec tertentu; MPD DASH sepenuhnya agnostik codec (mendukung H.264, HEVC, VP9, dan AV1).</p>
</details>
<details open>
<summary><h3>B. Mekanisme SegmentTemplate, SegmentList, dan SegmentBase</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tiga cara penunjukan URL segmen media di dalam dokumen MPD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih metode pengalamatan segmen MPD (SegmentTemplate berpola $Number$/$Time$ vs SegmentBase byte-range) sesuai skenario VOD/live (ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>SegmentList (mendaftar seluruh URL satu per satu, boros ukuran MPD); SegmentTemplate (memakai pola string kompak seperti seg_$Number$.m4s, ideal untuk siaran langsung); SegmentBase (satu berkas fMP4 utuh dengan indeks sidx untuk byte-range HTTP).</p>
<h4>Definisi &amp; notasi</h4>
<p>SegmentTemplate pada MPEG-DASH menggunakan pola URL terparametrisasi untuk menyingkat ukuran dokumen MPD tanpa harus menuliskan ratusan hingga ribuan URL segmen satu per satu (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada SegmentTemplate dengan timescale T dan duration D, durasi satu segmen (detik) = D / T.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sebuah video berdurasi 2 jam (7.200 detik) dengan segmen 4 detik (1.800 segmen), penulisan dengan SegmentList memakan 1.800 baris URL (sekitar ~120 KB XML per rung). Dengan SegmentTemplate, cukup 1 baris pola media=chunk_$RepresentationID$_$Number$.m4s dengan duration=48000 dan timescale=12000 (48.000/12.000 = 4,0 detik), memangkas ukuran MPD menjadi < 3 KB. Latihan: Tentukan durasi segmen (detik) bila SegmentTemplate menggunakan timescale=90000 dan duration=180000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rincian struktur binary box sidx (Segment Index).</p>
<h4>Keterkaitan</h4>
<p>Menyambung perhitungan ukuran header fMP4 Bab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan SegmentList pada siaran langsung 24 jam sehingga dokumen MPD membengkak hingga megabita setiap kali dimuat ulang.</p>
</details>
<details open>
<summary><h3>C. CMAF (Common Media Application Format) dan Penyatuan HLS-DASH</h3></summary>
<p><strong>Catatan:</strong> Membahas standar pengemasan fMP4 tunggal yang dapat dilayani manifest HLS dan DASH secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arsitektur CMAF (single storage, dual manifest) dan syarat mode enkripsi tunggal CBCS untuk DRM lintas platform (ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penyatuan potongan segmen fMP4 (.m4s / .cmfv) untuk Apple/HLS dan Android/Web/DASH; penghematan biaya penyimpanan hingga 50% dan peningkatan cache hit ratio CDN; adopsi enkripsi bersama CBCS pada Widevine, PlayReady, dan FairPlay.</p>
<h4>Definisi &amp; notasi</h4>
<p>CMAF (Common Media Application Format) adalah standar pengemasan segmen berbasis Fragmented MP4 yang memungkinkan satu berkas media fisik diakses secara serentak oleh manifest HLS (.m3u8) maupun MPEG-DASH (.mpd) (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peningkatan rasio cache hit efektif berasal dari penggabungan trafik dua pool permintaan menjadi satu URL segmen fisik di CDN.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya, server origin menyimpan 20 TB untuk HLS-TS (CENC/CBCS) dan 20 TB untuk DASH-fMP4 (CENC/CCTR). Saat migrasi ke CMAF berbasis fMP4 + enkripsi tunggal CBCS, satu kumpulan segmen 20 TB saja cukup melayani kedua jenis manifest (hemat 50% storage) dan permintaan iPhone serta Android terhadap menit yang sama langsung mengenai objek cache CDN yang identik. Latihan: Hitung penghematan biaya penyimpanan bulanan bila tarif storage Rp350/GB/bulan dan katalog duplikat awal berukuran 100 TB (50 TB HLS + 50 TB DASH).</p>
<h4>Batas Cakupan</h4>
<p>Perangkat Android sangat lawas (< Android 5) mungkin tidak mendukung mode enkripsi CBCS.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan pembahasan HLS Bab 16 dan DASH Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengira CMAF adalah codec video baru; CMAF adalah format kontainer/pengemasan segmen yang bisa berisi H.264, HEVC, maupun AV1.</p>
</details>
<details open>
<summary><h3>D. Low-Latency DASH (LL-DASH) dengan Chunked Transfer Encoding</h3></summary>
<p><strong>Catatan:</strong> Membahas pengiriman chunk CMAF kecil menggunakan HTTP/1.1 Chunked Transfer Encoding atau HTTP/2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja CMAF chunking dan peran parameter availabilityTimeOffset pada LL-DASH untuk mencapai latensi 2–3 detik (ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengiriman potongan mini (chunk ~0,2 detik) di dalam satu segmen panjang 2–4 detik selagi encoder masih bekerja; penggunaan HTTP Chunked Transfer Encoding (CTE) agar klien tidak perlu menunggu segmen selesai penuh; perbandingan terhadap LL-HLS.</p>
<h4>Definisi &amp; notasi</h4>
<p>Low-Latency DASH memanfaatkan CMAF chunked encoding dan HTTP Chunked Transfer Encoding agar segmen yang sedang dibentuk dapat segera dikirimkan ke pemutar sedikit demi sedikit untuk memangkas latensi live (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika durasi chunk = t_c, maka frame pertama tiba kira-kira dalam t_c + t_jaringan (bukan durasi segmen penuh t_s).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada siaran olahraga dengan segmen 4 detik, tanpa LL-DASH pemutar baru mulai mengunduh setelah detik ke-4. Dengan chunk 200 ms (20 chunk per segmen) dan CTE, chunk pertama sudah dikirim keluar server pada milidetik ke-200 sehingga latensi keseluruhan dapat ditekan ke sekitar 2,5 detik. Latihan: Tentukan jumlah chunk per segmen jika durasi segmen induk 3 detik dan durasi masing-masing chunk 250 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas masalah pengukuran estimasi bandwidth TCP akibat chunk kecil yang jeda-jeda (idle gaps).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi bahasan Low-Latency HLS Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap chunk CMAF di LL-DASH wajib diawali frame I (IDR); hanya chunk pertama dalam segmen yang wajib dimulai IDR.</p>
</details>
<details open>
<summary><h3>E. Multi-DRM (Widevine, PlayReady, FairPlay) dan Pemutaran EME/MSE</h3></summary>
<p><strong>Catatan:</strong> Membahas integrasi pemutar browser modern menggunakan Media Source Extensions dan Encrypted Media Extensions.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan pasangan DRM utama per ekosistem perangkat dan peran MSE/EME dalam pemutaran adaptif DASH di browser (ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>MSE (Media Source Extensions) memungkinkan JavaScript (dash.js / Shaka Player / hls.js) menyuapi buffer video secara dinamis; EME (Encrypted Media Extensions) menjadi jembatan browser ke CDM DRM (Google Widevine di Chrome/Android, Microsoft PlayReady di Edge/Smart TV, Apple FairPlay di Safari/iOS).</p>
<h4>Definisi &amp; notasi</h4>
<p>MSE dan EME adalah API standar web W3C yang masing-masing bertugas mengatur pemasukan segmen video adaptif dinamis ke tag video HTML5 dan menangani dekripsi DRM secara aman di dalam browser (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kebutuhan kunci tunggal dengan skema CBCS: 1 kunci konten (CEK) didistribusikan melalui 3 server lisensi (Widevine, PlayReady, FairPlay).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan skema enkripsi bersama CBCS, sebuah platform menyimpan 1 salinan video 10 GB yang dilindungi 1 kunci CEK (128 bit = 16 byte) dan melayani 3 sistem DRM melalui 3 server lisensi (Widevine, PlayReady, FairPlay). Bandingkan dengan arsitektur lama tanpa CBCS yang harus menyimpan 3 salinan video terenkripsi terpisah (3 x 10 GB = 30 GB). Penghematan penyimpanan media mencapai 20 GB (66,67%), sementara tambahan ukuran metadata PSSH untuk 3 sistem DRM pada init.mp4 hanya sekitar 3 x 350 = 1.050 byte. Latihan: Hitung penghematan penyimpanan total (TB) untuk pustaka 50 TB apabila 3 varian DRM terpisah disatukan menjadi 1 berkas CBCS dengan tambahan metadata PSSH 1,2 KB per judul untuk 5.000 judul.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi server lisensi DRM atau manajemen rotasi kunci dinamis.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengemasan enkripsi CBCS Bab 16.C dan Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira browser Chrome dapat memutar file manifest .mpd secara langsung tanpa pustaka pemutar JavaScript berbasis MSE.</p>
</details>
</details>

<details open>
<summary><h2>Bab 18: Arsitektur Ladder ABR, Algoritma Klien, dan Praktik Platform (YouTube, Netflix, Streaming Indonesia)</h2></summary>
<p><strong>Catatan:</strong> Membahas perancangan tangga resolusi/bitrate, logika adaptasi jaringan pemutar, serta studi arsitektur platform global dan nasional.</p>
<details open>
<summary><h3>A. Algoritma Adaptasi Klien ABR: Throughput-Based vs Buffer-Based (BOLA)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara pemutar memutuskan kapan harus naik atau turun resolusi di tengah fluktuasi jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan mekanisme pengambilan keputusan ABR berbasis estimasi throughput, berbasis occupancy buffer seperti BOLA, dan pendekatan hibrida (Spiteri et al., 2020).</p>
<h4>Poin bahasan</h4>
<p>Throughput-based (mengukur kecepatan unduh segmen terakhir lalu menyisakan margin keamanan 20–30%); Buffer-based (BBA/BOLA, memilih rung semata dari isi detik buffer untuk mencegah rebuffering); risiko osilasi kualitas naik-turun cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma ABR sisi klien memantau kondisi jaringan atau tingkat kepenuhan buffer pemutar secara berkelanjutan guna memilih varian kualitas tertinggi yang dapat diunduh tanpa menimbulkan jeda rebuffering; contoh klasik berbasis buffer adalah BOLA yang menggunakan optimasi Lyapunov (Spiteri et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan pemilihan throughput konservatif: R_pilih <= alpha x Throughput_terukur (dengan faktor keamanan alpha sekitar 0,7–0,8).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan tersedia tangga bitrate [0,5; 1,0; 2,5; 4,5; 8,0] Mbps. Kecepatan unduh segmen terakhir terukur 4,2 Mbps. Dengan faktor keamanan alpha = 0,75, kapasitas aman pemutar adalah 4,2 x 0,75 = 3,15 Mbps. Oleh karena itu, klien memilih rung 2,5 Mbps (bukan memaksa 4,5 Mbps yang berisiko macet). Latihan: Tentukan rung yang dipilih dari tangga [0,6; 1,2; 2,4; 4,8; 8,0] Mbps bila throughput terukur 6,0 Mbps dan alpha = 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan teorema Lyapunov penuh pada algoritma BOLA.</p>
<h4>Keterkaitan</h4>
<p>Menyambung model buffer sisi encoder VBV Bab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih rung yang tepat sama dengan throughput rata-rata tanpa margin keamanan sehingga fluktuasi kecil langsung memicu buffering.</p>
</details>
<details open>
<summary><h3>B. Desain Bitrate Ladder Tradisional vs Per-Title (Studi Netflix)</h3></summary>
<p><strong>Catatan:</strong> Membahas prinsip penskalaan resolusi bertingkat dan inovasi per-title/per-shot Netflix.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan rasio kenaikan antar rung pada tangga bitrate tradisional (1,5x–2x) terhadap pendekatan dynamic optimizer Netflix (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Struktur tangga klasik (misal 240p/400k, 360p/800k, 480p/1,5M, 720p/3M, 1080p/5,8M, 4K/15M); aturan rasio antar rung ~1,5x–2x agar tidak terlalu rapat atau melompat kasar; penerapan per-shot encoding dan AV1 FGS oleh Netflix.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bitrate ladder adalah himpunan bertingkat kombinasi resolusi dan laju bit yang dihasilkan encoder untuk menyediakan pilihan kualitas adaptif bagi pemutar ABR di beragam kondisi koneksi (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio langkah antar rung berdekatan: k_i = R_(i+1) / R_i (biasanya dijaga di rentang 1,4 hingga 2,0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tangga 5 tingkat: 400 kbps, 750 kbps, 1.400 kbps, 2.600 kbps, dan 4.800 kbps. Hitung rasio tiap langkah: 750/400 = 1,88; 1.400/750 = 1,87; 2.600/1.400 = 1,86; 4.800/2.600 = 1,85. Seluruh langkah konsisten di sekitar 1,86x sehingga perpindahan kualitas terasa halus saat bandwidth naik atau turun. Latihan: Evaluasi rasio antar rung pada tangga [500, 1.000, 3.500, 4.000] kbps dan jelaskan celah desainnya.</p>
<h4>Batas Cakupan</h4>
<p>Angka konfigurasi produksi internal Netflix berubah terus mengikuti generasi codec baru.</p>
<h4>Keterkaitan</h4>
<p>Menyambung per-title encoding Bab 12.E dan metrik VMAF Bab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan dua rung berdekatan dengan rasio hanya 1,1x (misal 4,0 Mbps dan 4,4 Mbps) yang memboroskan storage tanpa beda visual nyata.</p>
</details>
<details open>
<summary><h3>C. Skala Raksasa dan Pipeline Multi-Codec YouTube</h3></summary>
<p><strong>Catatan:</strong> Membahas tantangan pengunggahan masif, pemilihan codec adaptif menurut popularitas video, dan peran VCU ASIC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan strategi pembagian beban encoding YouTube (H.264 cepat untuk unggahan awal, VP9/AV1 untuk video populer) (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Penyediaan H.264 sebagai prioritas publikasi cepat dan fallback universal; konversi lanjutan ke VP9 dan AV1 untuk video dengan trafik tinggi agar biaya bandwidth egress turun; penggunaan chip akselerator khusus (Video Coding Unit) di pusat data.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pipeline transcoding bertingkat berbasis popularitas memprioritaskan codec berbiaya encoding rendah (H.264) bagi seluruh video baru, lalu mengalokasikan codec berefisiensi tinggi (VP9/AV1) hanya untuk video bervolume tonton besar (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distribusi beban Pareto (80/20): sebagian kecil video populer menyumbang porsi mayoritas total trafik bandwidth egress.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah platform video menerima 10.000 video baru per hari. Jika 10% video teratas (1.000 video) menyumbang 85% dari total jam tayang harian, maka melakukan transcoding AV1 hanya pada 10% video tersebut sudah meraih 85% potensi penghematan CDN dengan hanya 10% beban biaya server encoding AV1. Latihan: Jika 20% video terpopuler menyumbang 80% trafik bandwidth dan AV1 menghemat 45% trafik dari H.264, hitung penghematan trafik total platform secara keseluruhan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengklaim metrik internal rahasia YouTube terkini di luar literatur publik.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perhitungan titik impas (break-even) Bab 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan seluruh video berpenonton sangat kecil langsung dienkode ke seluruh profil AV1 4K saat baru diunggah.</p>
</details>
<details open>
<summary><h3>D. Tantangan dan Arsitektur Streaming di Indonesia</h3></summary>
<p><strong>Catatan:</strong> Membahas adaptasi tangga ABR terhadap variasi jaringan seluler 4G/5G kepulauan, dominasi mobile, dan biaya egress lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang strategi bitrate ladder dan pemilihan codec HLS/AV1 yang realistis bagi profil jaringan seluler dan perangkat beragam (Pantos & May, 2017; Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Dominasi konsumsi lewat ponsel Android (beragam spesifikasi SoC dan kapasitas kuota data sensitif); variasi kecepatan jaringan antar kota besar dan wilayah kepulauan/rural; pentingnya rung rendah tangguh (240p–360p di 250–500 kbps) dan mode hemat kuota; pemanfaatan edge CDN lokal (Jakarta, Surabaya, Makassar, Medan).</p>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur streaming regional Indonesia dalam praktik rekayasa jaringan adaptif menyesuaikan tangga ABR HLS/DASH dan codec efisien (Pantos & May, 2017; Han et al., 2021) terhadap dominasi perangkat Android beragam, variasi kecepatan 4G/5G kepulauan, dan sensitivitas kuota data pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konsumsi kuota per jam tayangan (MB/jam) = (Bitrate_kbps / 8) x 3.600 / 1.000 = 0,45 x Bitrate_kbps (basis desimal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang penonton menonton pertandingan sepak bola 2 jam melalui jaringan seluler. Pada rung 720p H.264 (2.500 kbps), kuota yang terpakai per jam adalah 0,45 x 2.500 = 1.125 MB (2,25 GB untuk 2 jam). Dengan mengaktifkan mode hemat kuota 360p HEVC/AV1 (~400 kbps), konsumsi turun menjadi 0,45 x 400 = 180 MB/jam (0,36 GB total, hemat 84% kuota). Latihan: Hitung pemakaian kuota data (GB) selama 90 menit tayangan pada bitrate 1.800 kbps dan 600 kbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencantumkan tarif komersial paket operator telekomunikasi yang fluktuatif.</p>
<h4>Keterkaitan</h4>
<p>Menyambung distribusi dukungan hardware perangkat Indonesia pada Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus rung 240p/360p dan memulai tangga dari 720p 2,5 Mbps sehingga penonton di area sinyal lemah mengalami buffering terus-menerus.</p>
</details>
<details open>
<summary><h3>E. Telemetri Kualitas Pengalaman (QoE): VST, Rebuffer Ratio, dan ASL</h3></summary>
<p><strong>Catatan:</strong> Membahas indikator kinerja utama pemutaran video nyata di sisi pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung Video Start Time (VST), Rebuffer Ratio, dan Average Stream Bitrate dari log pemutaran klien (ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>Video Start Time / Time-to-First-Frame (target < 1,5–2 detik); Rebuffer Ratio (target < 0,5–1% dari total waktu putar); Average Stream Bitrate / resolusi; korelasi kuat rebuffer terhadap rasio penonton menutup aplikasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Quality of Experience (QoE) mengukur kepuasan nyata penonton terhadap layanan streaming melalui telemetri sisi klien seperti waktu mulai putar, frekuensi tersendat, dan kualitas bitrate rata-rata (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rebuffer Ratio (%) = (Total_durasi_rebuffering / Total_durasi_sesi_nonton) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sesi menonton berlangsung selama 1.200 detik (20 menit) dan mengalami 3 kejadian jeda buffering masing-masing 2,4 detik, 1,8 detik, dan 3,0 detik (total 7,2 detik). Maka Rebuffer Ratio = (7,2 / 1.200) x 100% = 0,60%. Jika durasi buffering melonjak menjadi 24 detik (2,0%), tingkat penghentian tayangan oleh penonton biasanya naik drastis. Latihan: Hitung Rebuffer Ratio (%) apabila sebuah tayangan 45 menit (2.700 detik) mengalami total jeda buffering sebesar 16,2 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi protokol telemetri CMCD (Common Media Client Data) secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyambung evaluasi algoritma ABR klien Subbab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau rata-rata skor VMAF offline encoder tanpa mengukur Rebuffer Ratio nyata di jaringan seluler penonton.</p>
</details>
</details>

<details open>
<summary><h2>Bab 19: Operasional Encoder, Optimasi Biaya CDN, Tren Video Coding, dan Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Membahas praktik operasional FFmpeg, model biaya total cloud streaming, gambaran penerus VVC/AV2, serta katalog rujukan primer.</p>
<details open>
<summary><h3>A. Praktik Konfigurasi Pipeline Transcoding Produksi (FFmpeg)</h3></summary>
<p><strong>Catatan:</strong> Membahas prinsip penyelarasan parameter penting agar segmen ABR siap produksi dan bebas artefak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi konsistensi flag kunci encoder (keyint, min-keyint, no-scenecut, profile/level, pixel format yuv420p) untuk ladder ABR (Richardson, 2010).</p>
<h4>Poin bahasan</h4>
<p>Penyelarasan GOP antar seluruh rung (misal keyint=60, no-scenecut pada 30 fps untuk segmen 2 detik); penetapan format warna eksplisit yuv420p (menghindari keluaran 4:4:4 yang gagal diputar browser); penggunaan tag faststart untuk MP4 progresif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi transcoding siap produksi memastikan seluruh varian resolusi pada tangga ABR memiliki batas IDR selaras, format piksel kompatibel luas, serta parameter VBV terkendali (Richardson, 2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan penyelarasan GOP: keyint = min-keyint = round(fps x Durasi_segmen); aktifkan flag disable-scenecut (scenecut=0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sebuah siaran 29,97 fps (pembulatan 30 fps) dengan target segmen 4 detik, seluruh 5 varian ladder (360p hingga 1080p) wajib memakai keyint = 120, min-keyint = 120, dan scenecut = 0. Apabila varian 720p lupa diberi scenecut = 0 sehingga ia menyisipkan IDR di frame 87, maka klien yang berpindah dari 720p ke 1080p pada detik ke-4 tidak menemukan batas IDR yang cocok. Latihan: Tentukan nilai keyint tetap yang seragam untuk seluruh rung ABR bila video berdurasi segmen 3 detik berjalan pada 60 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyalin skrip bash produksi lengkap atau konfigurasi Kubernetes/worker cloud.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan syarat Closed GOP Bab 4.B dan format warna yuv420p Bab 2.B.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan format piksel otomatis FFmpeg menghasilkan yuv444p saat input berupa rekaman layar PNG sehingga Safari dan ponsel gagal memutar video.</p>
</details>
<details open>
<summary><h3>B. Ekonomi Streaming: Analisis Biaya Compute Encoding vs Penyimpanan vs CDN</h3></summary>
<p><strong>Catatan:</strong> Membahas pemodelan biaya menyeluruh untuk memutuskan strategi transcoding optimal pada skala bisnis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung total biaya bulanan (Total Cost of Ownership) sebuah layanan VOD dari komponen compute, storage, dan egress CDN (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Biaya sekali bayar (encoding compute) vs biaya berulang bulanan (storage) vs biaya variabel per penonton (egress CDN); dominasi biaya CDN pada video populer vs dominasi biaya compute pada video long-tail.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemodelan TCO streaming membandingkan jumlah biaya komputasi transcoding, biaya penyimpanan multi-codec, dan biaya distribusi egress CDN untuk menentukan konfigurasi codec paling ekonomis (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>TCO_bulanan = Biaya_Compute_Enc + (Total_GB_Storage x Tarif_Storage) + (Total_GB_Egress x Tarif_CDN).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah video kuliah 1 jam disimpan dengan ukuran 2 GB (H.264) atau 1 GB (AV1). Misalkan biaya encode H.264 = Rp5.000, AV1 = Rp45.000, tarif storage Rp300/GB/bulan, dan tarif CDN Rp1.000/GB. Untuk 1.000 tayangan sebulan: H.264 berbiaya 5.000 + 600 + 2.000.000 = Rp2.005.600; AV1 berbiaya 45.000 + 300 + 1.000.000 = Rp1.045.300 (hemat Rp960.300/bulan!). Sebaliknya, jika hanya ditonton 10 kali, H.264 = Rp25.600 jauh lebih murah dibanding AV1 = Rp55.300. Latihan: Hitung TCO kedua codec pada contoh tersebut untuk skenario tepat 50 tayangan penuh dalam satu bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tarif cloud/CDN dalam contoh bersifat ilustratif; harga kontrak enterprise nyata sangat bervariasi menurut volume.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan kompleksitas dan titik impas Bab 14.B dan Bab 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan biaya egress CDN dalam evaluasi pemilihan codec padahal komponen tersebut menyumbang > 80% tagihan platform populer.</p>
</details>
<details open>
<summary><h3>C. Transisi ke Generasi Berikutnya: VVC/H.266, AV2, dan Neural Compression</h3></summary>
<p><strong>Catatan:</strong> Memberikan konteks arah perkembangan standar video pasca-HEVC dan AV1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan secara ringkas posisi VVC/H.266 dan arah riset AV2 terhadap H.264/HEVC/AV1 tanpa melampaui batas cakupan buku (Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>VVC (Versatile Video Coding / H.266, 2020) menargetkan ~30–50% hemat bitrate atas HEVC melalui partisi QT+MTT dan 65 mode intra sudut; upaya AOMedia pada generasi penerus AV2; keterbatasan adopsi awal berupa biaya lisensi dan kebutuhan perangkat keras baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Generasi codec penerus seperti VVC/H.266 melanjutkan arsitektur blok hibrida dengan struktur partisi lebih kompleks dan alat prediksi baru guna melayani kebutuhan 4K/8K, VR 360°, serta konten layar (Han et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aproksimasi efisiensi berurutan terhadap MPEG-2: H.264 (~50%), HEVC (~25–30%), AV1 (~20–25%), VVC (~15–20% dari bitrate MPEG-2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tayangan UHD 4K yang secara hipotetis memerlukan 60 Mbps pada MPEG-2 dapat ditekan menjadi ~30 Mbps pada H.264, ~16,5 Mbps pada HEVC, ~12,5 Mbps pada AV1, dan mendekati ~9,5–10 Mbps pada VVC generasi awal. Namun karena dukungan chip decoder hardware VVC belum merata, AV1 dan HEVC tetap menjadi pilihan produksi utama saat ini. Latihan: Jika suatu layanan menggunakan HEVC 12 Mbps dan penerusnya memangkas bitrate sebesar 35%, berapa perkiraan bitrate barunya?</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mendalam VVC dan video compression berbasis jaringan saraf (deep learning) berada di luar cakupan Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menyambung linimasa evolusi standar video sejak Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Segera meninggalkan AV1 dan HEVC untuk produksi web publik hanya karena codec baru sudah dirilis secara spesifikasi di atas kertas.</p>
</details>
<details open>
<summary><h3>D. Checklist Verifikasi Pra-Publikasi Aliran Video Produksi</h3></summary>
<p><strong>Catatan:</strong> Merangkum daftar pemeriksaan teknis wajib sebelum sebuah katalog atau siaran live dibuka ke publik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kesesuaian metadata warna, alignment GOP/segmen, batas bitrate VBV, sinkronisasi audio-video, dan fallback codec (Pantos & May, 2017; ISO/IEC, 2026).</p>
<h4>Poin bahasan</h4>
<p>Uji keselarasan IDR antar rung ABR; uji playback di perangkat nyata (Safari iOS, Chrome Android, Smart TV); validasi tag CODECS/BANDWIDTH pada manifest M3U8/MPD; verifikasi subtitle/audio multi-bahasa; uji degradasi jaringan lambat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Checklist verifikasi pra-publikasi adalah serangkaian pemeriksaan kepatuhan standar dan kualitas pengalaman sebelum aliran video adaptif dialirkan ke jutaan pengguna akhir (ISO/IEC, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan aman deklarasi BANDWIDTH manifest: BANDWIDTH_manifest >= rata-rata segmen terberat (peak bandwidth) agar pemutar tidak salah mengira jalur mencukupi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada satu rung 1080p dengan target VBR rata-rata 4,5 Mbps, satu segmen aksi terberat terukur memiliki bitrate puncak 6,2 Mbps. Jika manifest M3U8/MPD mencantumkan BANDWIDTH=4500000, pemutar bisa tetap memilih rung tersebut pada koneksi 5,0 Mbps dan mengalami buffering. Oleh sebab itu, tag BANDWIDTH ditetapkan ke 6200000 sementara AVERAGE-BANDWIDTH tetap 4500000. Latihan: Tentukan nilai BANDWIDTH puncak dan AVERAGE-BANDWIDTH yang tepat jika rata-rata 720p adalah 2,2 Mbps dan segmen terberat berukuran 1.250 KB untuk durasi 4 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup pengujian keamanan penetrasi aplikasi pemutar atau autentikasi token URL CDN.</p>
<h4>Keterkaitan</h4>
<p>Merangkum operasional seluruh rantai codec dan protokol Bab 15–18.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi atribut BANDWIDTH pada manifest menggunakan rata-rata seluruh video dibanding bitrate puncak segmen terberat.</p>
</details>
<details open>
<summary><h3>E. Daftar Pustaka Utama dan Rujukan Standar Resmi Buku 25</h3></summary>
<p><strong>Catatan:</strong> Menyajikan katalog lengkap 10 literatur primer, makalah ilmiah, dan spesifikasi standar internasional terverifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan seluruh 10 rujukan utama yang menjadi landasan teoretis dan praktis Buku 25 beserta keterkaitan babnya (Wiegand et al., 2003; Sullivan et al., 2012; Han et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Pembagian rujukan ke dalam tiga pilar: standar H.264/AVC, standar HEVC/H.265, codec AV1, dan protokol streaming adaptif (HLS RFC 8216 & MPEG-DASH ISO/IEC 23009-1).</p>
<h4>Definisi &amp; notasi</h4>
<p>Daftar pustaka utama menjamin setiap definisi, angka efisiensi, struktur blok, dan sintaks protokol dalam Buku 25 bersandar pada literatur ilmiah dan dokumen spesifikasi resmi yang dapat diverifikasi silang (Sullivan et al., 2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar Pustaka Utama: (1) Wiegand, T., Sullivan, G. J., Bjontegaard, G., & Luthra, A. (2003), Overview of the H.264/AVC Video Coding Standard, IEEE Trans. CSVT 13(7), 560-576. (2) Richardson, I. E. (2010), The H.264 Advanced Video Compression Standard, 2nd Ed., Wiley, ISBN 978-0-470-51692-8. (3) Sullivan, G. J., Ohm, J.-R., Han, W.-J., & Wiegand, T. (2012), Overview of the High Efficiency Video Coding (HEVC) Standard, IEEE Trans. CSVT 22(12), 1649-1668, DOI 10.1109/TCSVT.2012.2221191. (4) Sze, V., Budagavi, M., & Sullivan, G. J. (Eds.) (2014), High Efficiency Video Coding (HEVC): Algorithms and Architectures, Springer, ISBN 978-3-319-06894-7. (5) Han, J., Li, B., Mukherjee, D., et al. (2021), A Technical Overview of AV1, Proc. IEEE 109(9), 1435-1462, DOI 10.1109/JPROC.2021.3058584. (6) Pantos, R., & May, W. (2017), HTTP Live Streaming (HLS), IETF RFC 8216. (7) ISO/IEC (2026), Information technology — Dynamic adaptive streaming over HTTP (DASH) — Part 1, ISO/IEC 23009-1:2026 (6th Ed., menggantikan ISO/IEC 23009-1:2022 5th Ed.). (8) ISO/IEC (2026), Information technology — Coding of audio-visual objects — Part 12: ISO base media file format (ISOBMFF/MP4/fMP4), ISO/IEC 14496-12:2026. (9) ISO/IEC (2019), Information technology — Generic coding of moving pictures and associated audio information — Part 1: Systems (MPEG-2 TS), ISO/IEC 13818-1:2019. (10) Spiteri, K., Urgaonkar, R., & Sitaraman, R. K. (2020), BOLA: Near-Optimal Bitrate Adaptation for Online Videos, IEEE/ACM Trans. Networking, DOI 10.1109/TNET.2020.2996964.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk memverifikasi struktur box fMP4, insinyur merujuk langsung ke ISO/IEC 14496-12:2026; untuk paket 188 byte MPEG-TS merujuk ISO/IEC 13818-1:2019; sedangkan untuk algoritma adaptasi buffer BOLA merujuk Spiteri et al. (2020). Dari 10 rujukan utama tersebut, komposisi standar resmi (4 dokumen: RFC 8216, DASH, ISOBMFF, MPEG-2 TS) terhadap buku teks dan makalah ilmiah IEEE/ACM (6 publikasi) adalah 4 : 6 (40% standar, 60% literatur akademik). Latihan: Kelompokkan kesepuluh rujukan utama tersebut ke dalam lima kategori bahasan: H.264, HEVC, AV1, Kontainer Media, dan Adaptive Streaming.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup dokumen draf internal prastandardisasi yang belum disahkan secara resmi.</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian 19 bab Video Coding: H.264, HEVC, dan AV1.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip angka klaim efisiensi codec dari blog pemasaran tanpa memverifikasi makalah IEEE atau spesifikasi standar primer.</p>
</details>
</details>
