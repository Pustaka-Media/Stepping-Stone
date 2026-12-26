<h1>Blueprint Buku 26 — Video Editing: Timeline dan Compositing</h1>

<h2>Daftar Bab Buku 26</h2>
<p><strong>Batas Cakupan:</strong> Video editing non-linear (timeline, cut, transition, color grading, ACES), compositing digital (Porter-Duff, green screen, keying, rotoscoping, tracking), perbandingan perangkat lunak (Adobe Premiere Pro, DaVinci Resolve, VEGAS Pro), aplikasi (film, iklan, YouTube), serta praktik industri pascaproduksi Indonesia. TIDAK membahas pemodelan atau animasi 3D (dibahas pada Buku 07–11, rumpun Animasi 3D) dan TIDAK mengulang teori kodek video tingkat bit (dibahas pada Buku 25).</p>

<details open><summary><h2>Bab 1: Peta Video Editing, Pipeline Pascaproduksi, dan Prinsip Dasar Narasi</h2></summary>
<p><strong>Catatan:</strong> Memetakan kedudukan video editing non-linear, tahapan offline-online, teori penyuntingan Murch, kontinuitas visual, peran tim, dan batas cakupan buku.</p>
<details open><summary><h3>A. Definisi dan Kedudukan Video Editing Non-Linear (NLE)</h3></summary>
<p><strong>Catatan:</strong> Fondasi konsep NLE berbasis akses acak terhadap media digital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan konsep penyuntingan video non-linear dan perbedaannya terhadap penyuntingan pita linear menurut Dancyger (2026).</p>
<h4>Poin bahasan</h4>
<p>Pengertian NLE non-destruktif; struktur metadata daftar sunting (EDL); peran media sumber dan proyek; keunggulan iterasi cepat dibanding sistem pita analog.</p>
<h4>Definisi &amp; notasi</h4>
<p>NLE adalah sistem yang memetakan penunjuk waktu (pointer) in-point (t_in) dan out-point (t_out) ke berkas media sumber tanpa menulis ulang piksel asli (Dancyger, 2026). Durasi klip aktif: d = t_out - t_in.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Impor klip ke bin proyek. 2) Catat t_in dan t_out setiap potongan. 3) Susun segmen secara berurutan pada timeline tanpa merusak berkas mentah. 4) Simpan referensi sebagai proyek ringan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klip wawancara berdurasi 120,0 detik dipotong pada t_in = 18,5 detik dan t_out = 43,5 detik, sehingga d = 43,5 - 18,5 = 25,0 detik; ukuran berkas proyek hanya beberapa kilobita meski sumber 4,2 GB (Dancyger, 2026). Latihan: Hitung durasi klip hasil trim dengan t_in = 00:01:12,4 dan t_out = 00:02:05,9 serta rasio pemakaian terhadap klip asli 180,0 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip NLE digital; tidak membahas mekanika pita seluloid atau splicing kimia.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar arsitektur timeline pada Bab 3 dan pertukaran metadata pada Bab 15.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menghapus klip dari timeline otomatis menghapus berkas video mentah dari media penyimpanan.</p>
</details>
<details open><summary><h3>B. Alur Kerja Offline dan Online Editing</h3></summary>
<p><strong>Catatan:</strong> Pemisahan tahap kreatif beresolusi ringan dari penyelesaian akhir beresolusi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur kerja offline-online yang efisien untuk menjaga kelancaran timeline sekaligus kualitas master akhir (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Ingest dan backup aturan 3-2-1; pembuatan proxy offline; picture lock; conform ke media kamera asli (OCF); finishing color grading, VFX, dan audio.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio efisiensi penyimpanan offline: r = S_proxy / S_ocf, dengan S_proxy ukuran proxy dan S_ocf ukuran Original Camera Files dalam GB (Okun et al., 2025). Picture lock mengunci jumlah frame dan timecode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gandakan OCF ke tiga salinan terverifikasi checksum. 2) Transkode proxy berbitrendah dengan nama file serta timecode identik. 3) Sunting hingga picture lock. 4) Lakukan relink/conform ke OCF untuk grading dan compositing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek film pendek memiliki OCF 800 GB; transkode ke ProRes Proxy menghasilkan S_proxy = 96 GB, sehingga r = 96 / 800 = 0,12 atau hemat 88,0% ruang disk kerja (Okun et al., 2025). Latihan: Sebuah iklan memiliki OCF 240 GB dan proxy 30 GB; hitung rasio kompresi ruang serta sisa kapasitas SSD 512 GB setelah mencadangkan 15,0% ruang bebas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup spesifikasi perangkat keras jaringan SAN/NAS tingkat pusat data.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung ke proxy workflow pada Bab 2.D dan picture lock bioskop pada Bab 17.A.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan relink ke media asli tanpa mencocokkan jumlah kanal audio dan timecode sehingga sinkronisasi bergeser.</p>
</details>
<details open><summary><h3>C. Prinsip Rule of Six Walter Murch</h3></summary>
<p><strong>Catatan:</strong> Enam kriteria hierarkis dalam menentukan titik potong (cut point) yang efektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pembobotan enam kriteria Murch untuk mengevaluasi keputusan pemotongan gambar secara objektif (Murch, 2001).</p>
<h4>Poin bahasan</h4>
<p>Urutan prioritas: Emosi (51%), Cerita (23%), Ritme (10%), Jejak Mata (7%), Bidang Dua Dimensi (5%), dan Ruang Tiga Dimensi (4%); kompromi saat tidak semua terpenuhi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total bobot: W = 0,51 + 0,23 + 0,10 + 0,07 + 0,05 + 0,04 = 1,00 (Murch, 2001). Skor cut dapat dimodelkan sebagai S = jumlah(w_i dikali s_i) untuk evaluasi rubrik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nilai setiap opsi titik potong pada skala 0–10 untuk keenam kriteria. 2) Kalikan dengan bobot Murch. 3) Prioritaskan emosi dan cerita di atas kontinuitas ruang kecil bila terjadi konflik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Opsi A memperoleh skor (9; 8; 7; 6; 5; 4) sehingga S_A = 0,51(9)+0,23(8)+0,10(7)+0,07(6)+0,05(5)+0,04(4) = 4,59+1,84+0,70+0,42+0,25+0,16 = 7,96; Opsi B dengan (6; 7; 8; 9; 9; 9) menghasilkan S_B = 3,06+1,61+0,80+0,63+0,45+0,36 = 6,91, maka Opsi A unggul (Murch, 2001). Latihan: Hitung skor Murch untuk cut dengan nilai kriteria (8; 9; 6; 5; 4; 3) dan bandingkan dengan ambang batas 7,50.</p>
<h4>Batas Cakupan</h4>
<p>Mengkaji kriteria penyuntingan naratif; tidak membahas psikologi klinis persepsi visual.</p>
<h4>Keterkaitan</h4>
<p>Dipakai sebagai landasan evaluasi teknik cut pada Bab 4.A dan rubrik capstone Bab 19.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengorbankan puncak emosi aktor hanya demi menyamakan posisi cangkir di latar belakang.</p>
</details>
<details open><summary><h3>D. Continuity Editing, Aturan 180 Derajat, dan Match on Action</h3></summary>
<p><strong>Catatan:</strong> Menjaga orientasi spasial penonton saat berpindah antar-sudut kamera.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan sumbu aksi 180 derajat dan aturan 30 derajat untuk mencegah disorientasi visual penonton (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Garis imajiner (line of action); aturan sudut kamera minimal 30 derajat; eyeline match; shot-reverse-shot; cara sah melintasi sumbu (cutaway atau gerakan kamera kontinu).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika posisi sudut kamera pertama adalah theta_1 dan kedua theta_2 pada sisi yang sama, syarat anti-jump-cut memenuhi |theta_2 - theta_1| >= 30 derajat dan tetap dalam rentang [0, 180] derajat relatif terhadap sumbu aksi (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gambar sumbu aksi antara dua subjek. 2) Tempatkan semua kamera pada satu sisi setengah lingkaran. 3) Verifikasi perubahan sudut >= 30 derajat dan kesesuaian arah pandang (eyeline). 4) Gunakan shot netral bila wajib berpindah sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamera A berada di sudut 25 derajat dan Kamera B di 70 derajat pada sisi sumbu yang sama; selisih |70 - 25| = 45 derajat (>= 30 derajat) sehingga potongan mulus tanpa jump cut (Dancyger, 2026). Latihan: Jika Kamera 1 berada pada 40 derajat, tentukan apakah Kamera 2 pada 58 derajat memenuhi aturan 30 derajat dan hitung besar kekurangannya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tata bahasa visual klasik; tidak membahas koreografi sinematografi pencahayaan lokasi.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan teknik match cut pada Bab 4.A dan multicam switching pada Bab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan dua kamera di sisi berlawanan dari sumbu dialog sehingga dua karakter tampak menatap ke arah yang sama.</p>
</details>
<details open><summary><h3>E. Perbandingan Peran Editor, Colorist, dan Compositor</h3></summary>
<p><strong>Catatan:</strong> Pembagian tanggung jawab teknis serta titik serah terima antar-spesialis pascaproduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kompetensi inti, keluaran berkas, dan kontrak serah terima antara offline editor, colorist, dan compositor VFX (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Tanggung jawab offline/online editor; tanggung jawab colorist (primer/sekunder/deliverable); tanggung jawab compositor (keying/roto/integrasi); alur handoff EDL/XML dan EXR plate.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio alokasi waktu pascaproduksi tipikal: T_total = T_edit + T_vfx + T_color + T_qc. Persentase beban kerja tiap divisi adalah p_i = (T_i / T_total) dikali 100% (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan deliverables tiap peran sebelum produksi dimulai. 2) Tetapkan handle frame (misal 8–12 frame) pada setiap cut VFX. 3) Gunakan penamaan shot baku seperti SH010_COMP_v003.exr.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah iklan 30 detik membutuhkan T_edit = 16 jam, T_vfx = 28 jam, T_color = 12 jam, dan T_qc = 4 jam, sehingga T_total = 60 jam; porsi VFX adalah (28 / 60) dikali 100% = 46,7% (Okun et al., 2025). Latihan: Untuk film pendek dengan alokasi 40, 32, 20, dan 8 jam, hitung persentase waktu tiap peran dan total jam orang bila ditangani 2 editor.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas peran inti visual pascaproduksi; tidak mencakup manajemen kontrak hukum bakat.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka kerja kolaborasi pada Bab 15.E dan estimasi tim Indonesia pada Bab 18.E.</p>
<h4>Kesalahan umum</h4>
<p>Menyerahkan klip VFX tanpa handle frame sehingga editor tidak memiliki ruang untuk menyesuaikan transisi.</p>
</details>
<details open><summary><h3>F. Batas Cakupan terhadap Animasi 3D dan Video Coding</h3></summary>
<p><strong>Catatan:</strong> Demarkasi tegas topik buku ini agar tidak tumpang tindih dengan buku seri lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan ranah video editing dan compositing 2D dari pemodelan/animasi 3D serta kompresi bit kodek (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Posisi Buku 26 di rumpun Pengolahan Citra dan Video; perbedaan render pass 3D yang diterima compositor vs pembuatan aset 3D (Buku 07–11); perbedaan pemilihan preset ekspor vs perancangan kodek H.264/HEVC/AV1 (Buku 25).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam pipeline, compositor menerima citra hasil render berkanal float L_total = L_diffuse + L_specular + L_emission beserta kanal alfa (Brinkmann, 2008), tanpa membangun topologi mesh 3D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Buku 07–11 untuk modeling, rigging, dan simulasi 3D. 2) Gunakan Buku 25 untuk matematika DCT/HEVC/AV1. 3) Gunakan Buku 26 untuk merakit timeline, color grading, keying, serta integrasi 2D/plate.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah shot komposit menerima 3 pass EXR 16-bit half-float beresolusi 1920 kali 1080 (2.073.600 piksel); setiap pass RGBA (8 byte/piksel) berukuran 2.073.600 dikali 8 = 16.588.800 byte atau 15,82 MiB tanpa kompresi, total 3 pass = 47,46 MiB/frame (Brinkmann, 2008). Latihan: Hitung ukuran total per frame untuk 4 pass RGBA 32-bit float (16 byte/piksel) pada resolusi 3840 kali 2160.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang derivasi wavelet, entropy coding, ataupun algoritma ray tracing 3D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan demarkasi di setiap Bab dan dirujuk kembali pada katalog referensi Bab 19.E.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan optimasi topologi poligon 3D atau modifikasi matriks kuantisasi HEVC ke dalam tahap offline editing.</p>
</details>
</details>

<details open><summary><h2>Bab 2: Timecode, Laju Bingkai, dan Manajemen Proyek</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan standar alamat waktu SMPTE ST 12-1, mekanisme drop-frame, konversi laju bingkai, arsitektur proxy, serta taksonomi folder proyek.</p>
<details open><summary><h3>A. Standar SMPTE ST 12-1 dan Pengalamatan Frame</h3></summary>
<p><strong>Catatan:</strong> Struktur kode waktu jam-menit-detik-frame untuk sinkronisasi lintas perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung indeks frame absolut dari alamat timecode SMPTE ST 12-1 non-drop-frame (SMPTE ST 12-1, 2014).</p>
<h4>Poin bahasan</h4>
<p>Format HH:MM:SS:FF; peran user bits; perbedaan tanda titik dua (NDF) vs titik koma (DF); keunikan setiap alamat bingkai pada media.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk laju nominal F fps (non-drop-frame), nomor frame absolut dari 00:00:00:00 adalah N = ((H dikali 3600 + M dikali 60 + S) dikali F) + f, dengan f dalam [0, F - 1] (SMPTE ST 12-1, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca nilai H, M, S, dan f dari metadata. 2) Konversi durasi ke total detik. 3) Kalikan dengan F lalu tambahkan sisa bingkai f. 4) Lakukan operasi balik menggunakan pembagian bulat dan modulo.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada F = 25 fps, timecode 01:02:10:15 menghasilkan total detik = 3600 + 120 + 10 = 3730 detik; maka N = (3730 dikali 25) + 15 = 93.265 frame (SMPTE ST 12-1, 2014). Latihan: Ubah timecode 00:45:20:18 pada 24 fps menjadi nomor frame absolut dan kembalikan lagi untuk memverifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada format NDF standar; aspek kelistrikan sinyal LTC/VITC pada kabel SDI tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mendasari akurasi pemotongan pada Bab 3.B dan sinkronisasi jam-sync pada Bab 5.A.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pemisah titik dua untuk proyek 29,97 DF sehingga pembaca perangkat salah menginterpretasikan durasi tayang.</p>
</details>
<details open><summary><h3>B. Drop-Frame (DF) vs Non-Drop-Frame (NDF) pada 29,97 fps</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi penyimpangan 3,6 detik per jam antara laju nyata 30/1,001 dan hitungan 30 fps.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung besar drift waktu nyata serta jumlah label frame yang dilewati pada skema drop-frame SMPTE (SMPTE ST 12-1, 2014).</p>
<h4>Poin bahasan</h4>
<p>Penyebab drift NTSC 1,001; aturan melewati label :00 dan :01 setiap menit kecuali menit kelipatan 10; tidak ada bingkai video yang benar-benar dibuang; dampak pada durasi iklan siaran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Laju aktual 29,97 fps adalah 30 / 1,001 = 29,97003 fps. Dalam 1 jam (3600 detik), drift NDF sebesar delta_f = 3600 dikali (30 - 30/1,001) = 107,89 frame atau sekitar 108 frame = 3,6 detik (SMPTE ST 12-1, 2014). Skema DF melewati 2 label pada 54 menit non-kelipatan-10: 54 dikali 2 = 108 label.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah laju target 29,97 atau 59,94 fps. 2) Aktifkan mode Drop-Frame untuk siaran berbatas waktu nyata. 3) Lewati label frame 00 dan 01 (00–03 untuk 59,94 DF) pada menit yang tidak habis dibagi 10.</p>
<h4>Contoh &amp; latihan</h4>
<p>Durasi tayangan NDF 01:00:00:00 pada 29,97 fps memuat 108.000 frame sehingga waktu putar sebenarnya adalah 108.000 / (30/1,001) = 3.603,6 detik (selisih lebih lama 3,6 detik) (SMPTE ST 12-1, 2014). Latihan: Hitung jumlah label yang dilewati selama 25 menit pada mode 29,97 DF serta sisa selisih drift terhadap jam dinding.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas aritmetika pengalamatan label; tidak membahas modifikasi sinyal analog NTSC.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat penyerahan iklan televisi lokal pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira drop-frame membuang gambar video secara fisik dari berkas rekaman.</p>
</details>
<details open><summary><h3>C. Conform Laju Bingkai (23,976 / 24 / 25 / 50 / 59,94 fps)</h3></summary>
<p><strong>Catatan:</strong> Penyesuaian laju bingkai untuk keperluan slow motion maupun kompatibilitas standar siaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung faktor perlambatan (slow motion) dan perubahan durasi saat melakukan interpretasi laju bingkai (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan interpret footage vs frame blending/optical flow; standar bioskop 24 fps vs PAL/Indonesia 25 fps vs NTSC 29,97 fps; efek pulldown 3:2; perubahan nada audio saat conform.</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor kecepatan putar hasil conform dari laju rekam F_rec ke laju timeline F_tl adalah k = F_tl / F_rec. Durasi baru D_new = D_rec / k = D_rec dikali (F_rec / F_tl) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan F_tl standar distribusi (misal 25 fps untuk TV Indonesia). 2) Untuk slow motion mulus, rekam pada kelipatan integer (50 atau 100 fps). 3) Lakukan interpret footage tanpa interpolasi frame.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klip berdurasi D_rec = 12,0 detik direkam pada F_rec = 50 fps lalu di-conform ke timeline F_tl = 25 fps; faktor kecepatan k = 25 / 50 = 0,50 sehingga durasi baru D_new = 12,0 / 0,50 = 24,0 detik (Okun et al., 2025). Latihan: Klip 8,0 detik direkam pada 120 fps dan diputar pada timeline 24 fps; hitung faktor k dan durasi akhir klip.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup konversi format interlaced lapangan ke progresif tingkat driver GPU.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan retiming dan optical flow pada Bab 4.E.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan klip 30 fps ke timeline 25 fps dengan membuang setiap frame keenam sehingga menimbulkan gerakan tersendat (judder).</p>
</details>
<details open><summary><h3>D. Arsitektur Proxy Workflow dan Perhitungan Bandwidth Disk</h3></summary>
<p><strong>Catatan:</strong> Menjamin pemutaran real-time multi-stream pada penyimpanan terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung bitrate agregat serta kapasitas penyimpanan yang dibutuhkan untuk alur kerja proxy (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan kodek intra-frame ringan (ProRes Proxy, DNxHR LB); resolusi setengah/seperempat; aturan penamaan file identik; perhitungan kebutuhan throughput NVMe/RAID untuk multicam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Throughput minimum untuk N aliran video simultan berbitrate B Mbps adalah R_min = N dikali (B / 8) MB/detik, ditambah margin keamanan 30%: R_req = 1,3 dikali R_min (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan jumlah stream simultan N (misal 4 kamera multicam). 2) Ukur bitrate proxy per stream B dalam Mbps. 3) Hitung R_req dan bandingkan dengan kecepatan baca sekuensial drive kerja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebanyak N = 4 stream proxy 1080p ProRes Proxy memiliki B = 45 Mbps per stream; R_min = 4 dikali (45 / 8) = 22,5 MB/detik, sehingga R_req = 1,3 dikali 22,5 = 29,25 MB/detik (Brinkmann, 2008). Latihan: Hitung throughput aman untuk 6 kamera RAW 4K berbitrate 600 Mbps per stream dan tentukan apakah SSD SATA 550 MB/detik mencukupi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain jaringan Fibre Channel atau konfigurasi server storage skala studio besar.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan efisiensi offline-online dari Bab 1.B dan berkaitan dengan bottleneck I/O Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Membuat proxy dengan kodek inter-frame Long-GOP berat yang justru membebani CPU saat scrubbing maju-mundur.</p>
</details>
<details open><summary><h3>E. Struktur Folder Proyek, Penamaan Bin, dan Metadata</h3></summary>
<p><strong>Catatan:</strong> Standarisasi arsip agar proyek mudah dilanjutkan oleh editor lain lintas perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang hierarki direktori media, konvensi penamaan klip, dan skema backup 3-2-1 yang bebas tautan rusak (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Struktur folder bernomor (01_PROYEK, 02_FOOTAGE, 03_AUDIO, 04_GRAFIK, 05_VFX, 06_EKSPOR); penamaan tanggal ISO (YYYYMMDD); metadata scene-shot-take; checklist media offline.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas cadangan total dengan aturan 3-2-1 (3 salinan data) dan pertumbuhan revisi proyek g per minggu selama T minggu: S_total = 3 dikali S_base dikali (1 + g dikali T) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat template folder induk sebelum ingest. 2) Cegah spasi dan karakter khusus pada nama file. 3) Sinkronkan struktur bin NLE dengan folder sistem berkas. 4) Lakukan pencatatan reel, scene, dan take pada kolom metadata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek komersial memiliki S_base = 120 GB dengan pertumbuhan revisi ekspor dan VFX g = 0,10 per minggu selama T = 4 minggu; kebutuhan total 3 salinan adalah S_total = 3 dikali 120 dikali (1 + 0,40) = 504 GB (Okun et al., 2025). Latihan: Hitung kebutuhan ruang arsip 3 salinan untuk proyek film 450 GB dengan pertumbuhan 0,08 per minggu selama 5 minggu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada organisasi berkas proyek lokal/kolaborasi kecil; tidak membahas perangkat lunak DAM enterprise.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah proses relink/pertukaran XML/AAF pada Bab 15.E dan pengelolaan versi klien Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh aset audio atau grafik yang diunduh di folder Downloads tanpa menyalinnya ke struktur folder proyek utama.</p>
</details>
</details>

<details open><summary><h2>Bab 3: Arsitektur Timeline Non-Linear dan Organisasi Track</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur track berlapis, resolusi pengeditan sub-frame audio, nested sequence, empat mode trim dasar, dan protokol marker review.</p>
<details open><summary><h3>A. Hierarki Track Video, Audio, dan Multicam</h3></summary>
<p><strong>Catatan:</strong> Penataan lapisan timeline secara konsisten guna mempercepat navigasi dan revisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang skema penomoran serta pengelompokan track video dan audio pada proyek multi-lapis (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Aturan tumpukan video (V1 base/A-roll, V2 B-roll, V3 efek/overlay, V4 grafik/subtitle); pemisahan audio (A1–A2 dialog, A3–A4 ambience, A5–A6 SFX, A7–A8 musik); warna label (track color) dan patching.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah maksimum jalur aktif pada satu titik waktu: L_aktif = jumlah(v_i) + jumlah(a_j). Rasio keterbacaan visual berkurang saat L_aktif melampaui kapasitas tampilan layar tanpa track height kompak (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan peran track video dan audio secara ketat sejak awal. 2) Gunakan track patching untuk mencegah penimpaan tak sengaja. 3) Kunci track yang telah disetujui klien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah dokumenter memakai V1 untuk wawancara, V2 untuk B-roll, V3 untuk arsip foto, V4 untuk lower thirds (4 video) serta 2 track dialog, 2 ambience, 2 SFX, dan 2 musik (8 audio), sehingga L_aktif = 4 + 8 = 12 track terstruktur (Dancyger, 2026). Latihan: Rancang pembagian minimal 10 track (video dan audio) untuk video ulasan produk YouTube beserta fungsi spesifik tiap jalur.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrosesan DSP audio surround 7.1.4 Dolby Atmos.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat manajemen track audio pada Bab 5.B dan hierarki grafika gerak Bab 14.A.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan dialog, musik latar, dan efek suara secara acak pada track audio yang sama sehingga menyulitkan proses mixing.</p>
</details>
<details open><summary><h3>B. Indeks Sampel Audio vs Kode Waktu Video (Sub-frame Editing)</h3></summary>
<p><strong>Catatan:</strong> Mengatasi keterbatasan grid frame video saat memotong suara napas atau konsonan tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung resolusi waktu satu frame video dibandingkan satu sampel audio 48 kHz (SMPTE ST 12-1, 2014).</p>
<h4>Poin bahasan</h4>
<p>Ukuran langkah kuantisasi grid frame (1/F detik) vs grid sampel audio (1/f_s detik); alasan fitur Show Audio Time Units dipakai untuk memotong dialog; batasan gerak visual tetap per frame.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah sampel audio dalam 1 frame video: n_s = f_s / F. Pada audio standar video f_s = 48.000 Hz dan laju F fps, resolusi sub-frame audio adalah n_s kali lebih halus dibanding batas frame gambar (SMPTE ST 12-1, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Aktifkan tampilan satuan waktu audio di timeline saat membersihkan dialog. 2) Geser titik potong suara tepat di persilangan nol (zero-crossing) untuk mencegah klik. 3) Kembalikan ke tampilan frame untuk pemotongan gambar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada timeline 25 fps dengan audio 48.000 Hz, n_s = 48.000 / 25 = 1.920 sampel per frame (durasi 1 frame = 40,0 ms, sedangkan 1 sampel = 20,83 mikrodetik) (SMPTE ST 12-1, 2014). Latihan: Hitung jumlah sampel audio per frame serta durasi 1 frame dalam milidetik pada proyek 24 fps dengan laju sampel 48 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teori konversi analog-ke-digital Nyquist pada tingkat rangkaian elektronik.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemotongan J-cut/L-cut pada Bab 4.B dan pencegahan klik audio Bab 16.D.</p>
<h4>Kesalahan umum</h4>
<p>Memotong suku kata dialog hanya mengikuti grid frame video sehingga awal kata terpotong atau menyisakan suara klik.</p>
</details>
<details open><summary><h3>C. Nested Sequence dan Compound Clip</h3></summary>
<p><strong>Catatan:</strong> Mengemas beberapa layer kompleks menjadi satu klip induk yang rapi dan modular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan manfaat serta risiko resolusi saat menggunakan nested sequence atau compound clip (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Konsep pre-compositing dan encapsulation; penerapan satu efek stabilisasi atau LUT ke seluruh rangkaian klip; risiko pemangkasan transformasi (rasterization) serta kesulitan ekspor XML/AAF ke software lain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika sequence induk beresolusi W_p dikali H_p dan nested sequence di dalamnya beresolusi W_n dikali H_n, faktor skala batas resolusi adalah s = min(W_p / W_n, H_p / H_n); pembesaran di atas s = 1,0 menurunkan ketajaman (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kelompokkan segmen kompleks (misal split-screen 4 panel) ke dalam nested sequence. 2) Pastikan resolusi nested >= resolusi ekspor akhir. 3) Lakukan flatten atau un-nest sebelum ekspor AAF/XML untuk colorist.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sequence induk 3840 kali 2160 memuat nested sequence 1920 kali 1080; faktor s = 3840 / 1920 = 2,00, artinya setiap teks dan efek di dalamnya ter-upscale 200% sehingga tampak kabur (Brinkmann, 2008). Latihan: Hitung faktor upscale jika klip 4K di-nest di dalam sequence 1080p lalu diperbesar 150% pada timeline 4K.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur shader node internal Fusion atau After Effects pre-comp 3D.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan pertukaran timeline XML/AAF pada Bab 15.E dan optimasi render cache Bab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyerahkan timeline penuh nested sequence yang belum di-flatten ke tim audio atau colorist sehingga gagal dibaca.</p>
</details>
<details open><summary><h3>D. Mode Trim Presisi: Slip, Slide, Ripple, dan Roll Edit</h3></summary>
<p><strong>Catatan:</strong> Mengatur ritme dan durasi klip tanpa menciptakan celah kosong atau merusak sinkronisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan perubahan titik in/out dan dampaknya terhadap total durasi timeline pada empat mode trim dasar (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Ripple Edit (mengubah panjang 1 klip dan total durasi); Roll Edit (menggeser titik potong antara 2 klip, total durasi tetap); Slip Edit (menggeser isi sumber di dalam 1 klip, posisi tetap); Slide Edit (menggeser posisi klip di antara 2 tetangga).</p>
<h4>Definisi &amp; notasi</h4>
<p>Misal tiga klip berurutan berdurasi d_1, d_2, d_3 (total D = d_1 + d_2 + d_3). Pada Ripple delta terhadap d_2: D_baru = D + delta. Pada Roll delta di batas klip 1-2: d_1' = d_1 + delta, d_2' = d_2 - delta, sehingga D_baru = D (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Roll untuk menyempurnakan timing aksi tanpa menggeser musik akhir. 2) Gunakan Slip untuk memperbaiki momen reaksi aktor. 3) Gunakan Ripple dengan track sync-lock aktif agar audio tetap sejajar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga klip berdurasi d_1 = 40, d_2 = 60, d_3 = 50 frame (D = 150 frame). Roll Edit sebesar delta = +12 frame di batas klip 1–2 menghasilkan d_1' = 52 frame, d_2' = 48 frame, d_3' = 50 frame, dengan total tetap 150 frame (Dancyger, 2026). Latihan: Hitung durasi ketiga klip serta total timeline setelah Ripple Edit sebesar -18 frame pada klip 2 dan Slide Edit sebesar +10 frame pada klip 2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada logika matematika pemangkasan; pintasan keyboard spesifik berbeda antar aplikasi NLE.</p>
<h4>Keterkaitan</h4>
<p>Mendukung penyusunan tempo narasi pada Bab 4.A dan efisiensi kerja editor profesional Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Ripple Edit tanpa menyalakan sync-lock pada track musik sehingga seluruh klip audio bergeser keluar sinkron.</p>
</details>
<details open><summary><h3>E. Marker, Chapter Metadata, dan Protokol Review Klien</h3></summary>
<p><strong>Catatan:</strong> Mengelola catatan revisi berbasis timecode secara akurat tanpa komunikasi ambigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun konvensi marker berkode warna dan format daftar revisi timecode yang siap diekspor ke platform video (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan timeline marker vs clip marker; kode warna berdasarkan divisi (Merah: revisi klien, Biru: VFX, Hijau: audio, Kuning: musik); ekspor daftar chapter YouTube dari marker.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan revisi per menit tayangan: rho_rev = N_marker / (D_menit). Nilai rho_rev yang menurun drastis dari versi v1 ke v3 menandakan konvergensi menuju picture lock (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tempelkan marker pada posisi frame pasti lengkap dengan deskripsi aksi. 2) Ekspor file CSV/TXT untuk arsip persetujuan. 3) Verifikasi seluruh marker merah terselesaikan sebelum status picture lock.</p>
<h4>Contoh &amp; latihan</h4>
<p>Iklan 1,5 menit (90 detik) memiliki 18 marker revisi pada draf v1 (rho_rev = 18 / 1,5 = 12,0 revisi/menit) lalu turun menjadi 3 marker pada v3 (rho_rev = 2,0 revisi/menit), turun sebesar 83,3% (Dancyger, 2026). Latihan: Hitung kepadatan revisi dan persentase penurunan untuk video YouTube 12 menit dengan 42 revisi pada v1 dan 6 revisi pada v2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fitur cloud review berbayar milik vendor tertentu secara komersial.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan manajemen versi klien pada Bab 17.D dan penandaan chapter YouTube Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim daftar revisi hanya berupa tangkapan layar tanpa mencantumkan timecode dan nomor versi ekspor.</p>
</details>
</details>

<details open><summary><h2>Bab 4: Teknik Cut, Ritme, dan Transisi Visual</h2></summary>
<p><strong>Catatan:</strong> Menguraikan variasi potongan gambar, tumpang tindih audio J-cut/L-cut, fungsi transisi matematis, interpolasi kurva Bezier, dan retiming.</p>
<details open><summary><h3>A. Hard Cut, Match Cut, dan Jump Cut</h3></summary>
<p><strong>Catatan:</strong> Mengatur energi emosional dan kepadatan informasi melalui laju pergantian shot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih jenis potongan visual yang selaras dengan genre serta mengukur ritme melalui Average Shot Length (ASL) (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Hard cut sebagai fondasi; match cut bentuk/aksi/suara; jump cut untuk efek kompresi waktu atau energi vlog; perhitungan metrik ASL untuk menganalisis tempo adegan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Average Shot Length: ASL = D_total / N_shot, dengan D_total durasi adegan (detik) dan N_shot jumlah potongan shot di dalamnya (Dancyger, 2026). Semakin kecil ASL, semakin cepat tempo visual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi fungsi naratif adegan (aksi cepat vs dialog reflektif). 2) Gunakan hard cut pada titik gerakan (cut on action). 3) Hitung ASL tiap babak untuk memastikan kurva tempo meningkat menuju klimaks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Adegan dialog berdurasi 96 detik tersusun dari 16 shot menghasilkan ASL = 96 / 16 = 6,0 detik/shot; adegan kejar-kejaran 60 detik dengan 40 shot menghasilkan ASL = 60 / 40 = 1,5 detik/shot (Dancyger, 2026). Latihan: Sebuah trailer 150 detik ditargetkan memiliki ASL 2,5 detik/shot; hitung jumlah shot minimum yang harus disusun.</p>
<h4>Batas Cakupan</h4>
<p>Analisis ASL bersifat kuantitatif; penilaian artistik tetap merujuk pada emosi dan cerita.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan prinsip Murch dari Bab 1.C dan menjadi acuan hook 3 detik YouTube Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan efek transisi berlebihan pada setiap cut sehingga memecah konsentrasi penonton dari alur cerita.</p>
</details>
<details open><summary><h3>B. J-Cut dan L-Cut Berbasis Audio (Split Edit)</h3></summary>
<p><strong>Catatan:</strong> Menciptakan aliran percakapan dan perpindahan lokasi yang organik tanpa terasa kaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendesain split edit J-cut dan L-cut dengan menghitung durasi lead/lag audio yang proporsional (Murch, 2001).</p>
<h4>Poin bahasan</h4>
<p>J-cut (audio klip berikutnya masuk lebih dahulu); L-cut (audio klip sebelumnya bertahan lebih lama); penyamaran pergantian lokasi; ritme percakapan alami mengikuti reaksi pendengar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada laju F fps, durasi offset J-cut dihitung t_J = n_lead / F detik; offset L-cut t_L = n_lag / F detik (Murch, 2001). Umumnya nilai praktis berada pada rentang 0,5 hingga 2,5 detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan tautan (unlink) video dan audio pada titik potong. 2) Tarik ujung audio klip masuk ke kiri (J-cut) atau klip keluar ke kanan (L-cut). 3) Pasangkan crossfade audio pendek (4–8 frame) agar perpindahan halus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada proyek 24 fps, suara ombak pantai masuk n_lead = 36 frame sebelum gambar pantai muncul; waktu antisipasi J-cut adalah t_J = 36 / 24 = 1,50 detik (Murch, 2001). Latihan: Hitung jumlah frame yang harus ditarik ke kanan untuk menghasilkan L-cut berdurasi 1,80 detik pada timeline 25 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrosesan reverberasi ruang untuk efek suara atmosferik.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan tampilan sub-frame audio Bab 3.B dan membantu kehalusan dialog multicam Bab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Memotong audio dan video secara lurus bersamaan di setiap pergantian pembicara sehingga dialog terdengar mekanis.</p>
</details>
<details open><summary><h3>C. Cross Dissolve, Dip to Black, dan Wipe Matematis</h3></summary>
<p><strong>Catatan:</strong> Representasi piksel dari transisi optis klasik untuk menandai elipsis waktu atau perpindahan bab.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai piksel campuran selama durasi transisi cross dissolve dan dip to black (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Makna semantik dissolve (berlalunya waktu singkat) vs dip to black (pergantian babak); kebutuhan handle frame pada kedua klip; rumus interpolasi linear dan smoothstep.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk frame indeks i dalam transisi berdurasi N frame dengan parameter t = i / (N - 1) di [0, 1], piksel cross dissolve adalah C(t) = (1 - t) dikali A + t dikali B. Pada wipe horizontal di lebar W, batas x_cut = t dikali W (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan kedua klip memiliki handle frame minimal N/2 di masing-masing sisi. 2) Terapkan interpolasi linear untuk fade konstan atau smoothstep t^2(3 - 2t) untuk awal/akhir lembut. 3) Verifikasi tidak ada flash frame di akhir transisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel klip A memiliki luminansi 0,80 dan klip B bernilai 0,20 dalam cross dissolve 25 frame (t di indeks i = 18 adalah 18 / 24 = 0,75); maka C(0,75) = (1 - 0,75)(0,80) + 0,75(0,20) = 0,20 + 0,15 = 0,35 (Brinkmann, 2008). Latihan: Hitung nilai piksel C(t) saat t = 0,40 jika A = 0,90 dan B = 0,30, serta nilai bobot menggunakan fungsi smoothstep.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada transisi 2D optis; transisi berbasis simulasi partikel 3D berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Dasar matematis blending ini berlanjut ke aljabar Porter-Duff pada Bab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan dissolve pada klip tanpa handle frame sehingga software mengulang (freeze) frame terakhir secara diam-diam.</p>
</details>
<details open><summary><h3>D. Kurva Keyframe dan Easing Kubik Bezier</h3></summary>
<p><strong>Catatan:</strong> Mengendalikan akselerasi dan deselerasi animasi properti agar gerak terasa alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung posisi nilai properti gerak menggunakan interpolasi kubik Bezier satu dimensi (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Interpolasi linear vs ease-in/ease-out; pengaruh handle tangen terhadap kecepatan (speed graph) dan nilai (value graph); pencegahan overshoot yang tidak diinginkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kurva Bezier kubik dengan titik kontrol P_0, P_1, P_2, P_3 dievaluasi pada t di [0, 1]: B(t) = (1 - t)^3 P_0 + 3(1 - t)^2 t P_1 + 3(1 - t) t^2 P_2 + t^3 P_3 (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pasang keyframe awal P_0 dan akhir P_3. 2) Atur pegangan tangen P_1 dan P_2 untuk membentuk profil perlambatan halus. 3) Periksa kurva kecepatan agar tidak terjadi lonjakan tajam di batas keyframe.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gerak posisi X dimulai dari P_0 = 0,0 ke P_3 = 100,0 piksel dengan P_1 = 0,0 dan P_2 = 100,0 (ease-in-out simetris). Pada t = 0,50: B(0,50) = 0,125(0) + 0,375(0) + 0,375(100) + 0,125(100) = 50,0 piksel; pada t = 0,25: B(0,25) = 0 + 0 + 3(0,75)(0,0625)(100) + (0,015625)(100) = 15,63 piksel (Brinkmann, 2008). Latihan: Hitung B(0,75) untuk titik kontrol yang sama dan bandingkan dengan interpolasi linear (75,0).</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada animasi keyframe 2D dalam timeline; tidak mencakup rigging kinematika invers 3D.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada grafika gerak dan lower thirds pada Bab 14.A serta tracking mask Bab 9.B.</p>
<h4>Kesalahan umum</h4>
<p>Memakai keyframe linear pada seluruh elemen grafis sehingga pergerakan teks berhenti mendadak seperti robot.</p>
</details>
<details open><summary><h3>E. Speed Ramp, Optical Flow, dan Retiming</h3></summary>
<p><strong>Catatan:</strong> Mengubah kecepatan putar klip secara dinamis serta mengevaluasi artefak interpolasi piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih metode interpolasi frame (frame sampling, frame blending, optical flow) dan menghitung jumlah frame baru hasil retiming (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Time remapping dengan kurva kecepatan; cara kerja estimasi vektor gerak (optical flow); potensi artefak warping pada gerakan cepat atau oklusi; kombinasi motion blur sintetis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika klip sepanjang N_src frame diputar pada faktor kecepatan rata-rata v (v < 1 melambat, v > 1 cepat), jumlah frame keluaran adalah N_out = N_src / v. Bila v = 0,40, sebanyak 60% frame adalah frame sintetis (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan transisi kecepatan dengan rentang ramp halus 10–15 frame. 2) Gunakan optical flow hanya pada klip dengan latar bersih dan minim motion blur ekstrem. 3) Periksa tiap frame transisi untuk mendeteksi distorsi tangan atau tepi objek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klip berdurasi 5,0 detik pada 30 fps (N_src = 150 frame) diperlambat menjadi v = 0,50; jumlah frame keluaran N_out = 150 / 0,50 = 300 frame (10,0 detik) sehingga 150 frame harus disintesis atau diulang (Okun et al., 2025). Latihan: Klip 60 fps sepanjang 240 frame diretime menjadi v = 0,25 pada timeline 60 fps; hitung durasi akhir dan jumlah frame sintetis.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup derivasi matematis algoritma Lucas-Kanade atau jaringan saraf dalam interpolasi video.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan materi conform laju bingkai pada Bab 2.C dan pencegahan artefak Bab 16.D.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan optical flow pada klip berkecepatan rana lambat yang penuh motion blur sehingga memunculkan artefak meleleh.</p>
</details>
</details>

<details open><summary><h2>Bab 5: Sinkronisasi Audio-Video dan Multicam Editing</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik sinkronisasi gelombang suara dan timecode, manajemen elemen audio, pengukuran loudness LUFS, alur multicam, serta koreksi audio drift.</p>
<details open><summary><h3>A. Sinkronisasi Waveform dan Timecode Jam-Sync</h3></summary>
<p><strong>Catatan:</strong> Menyatukan video kamera dengan perekam audio eksternal secara akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan keandalan sinkronisasi berbasis korelasi gelombang suara terhadap timecode jam-sync (SMPTE ST 12-1, 2014).</p>
<h4>Poin bahasan</h4>
<p>Prinsip korelasi silang waveform; keterbatasan waveform pada lokasi bising atau jarak mikrofon jauh; peran perangkat timecode generator (tentacle/lockit); penggunaan slate/clapperboard sebagai cadangan visual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika sumber suara berjarak d meter dari kamera dengan kecepatan bunyi di udara c = 343 m/detik, keterlambatan akustik adalah delta_t = d / 343 detik; pada laju F fps, pergeseran frame delta_f = delta_t dikali F (SMPTE ST 12-1, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan jam-sync seluruh kamera dan perekam audio di awal hari produksi. 2) Tetap gunakan clapperboard pada setiap take sebagai acuan visual. 3) Gunakan sinkronisasi waveform hanya bila audio scratch kamera cukup jernih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mikrofon kamera berjarak d = 17,15 meter dari pembicara, sedangkan lavalier menempel di kerah; selisih kedatangan suara adalah delta_t = 17,15 / 343 = 0,050 detik atau 50 ms, setara 1,25 frame pada 25 fps (SMPTE ST 12-1, 2014). Latihan: Hitung selisih keterlambatan waktu dan jumlah frame pada 24 fps bila kamera berada 24,01 meter dari narasumber.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada proses sinkronisasi pascaproduksi; tidak membahas desain elektronik antena nirkabel.</p>
<h4>Keterkaitan</h4>
<p>Membangun di atas struktur SMPTE ST 12-1 pada Bab 2.A untuk keperluan multicam Bab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perbedaan kecepatan rambat bunyi pada pengambilan gambar jarak jauh sehingga menyinkronkan audio eksternal dengan suara scratch yang terlambat.</p>
</details>
<details open><summary><h3>B. Pengelolaan Track Dialog, Ambience, dan SFX</h3></summary>
<p><strong>Catatan:</strong> Memisahkan elemen bunyi ke dalam kategori bus agar mudah diatur dinamika dan ekspornya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang hierarki bus audio terpisah (D, M, E) untuk mendukung mixing cepat dan penyerahan M&amp;E (Music &amp; Effects) (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan Dialogue, Ambience/Room Tone, Sound Effects, dan Music; penggunaan submix bus atau stem; peran room tone untuk menutup potongan dialog yang hening; manfaat stem M&amp;E untuk sulih suara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada mixing linier, sinyal keluaran stereo adalah penjumlahan berbobot Y = g_D D + g_A A + g_S S + g_M M dengan penguatan linier g = 10^(L_dB / 20) (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Arahkan seluruh track dialog ke bus DX, efek ke SFX, musik ke MX. 2) Tambahkan room tone kontinu di bawah seluruh potongan dialog. 3) Ekspor stem terpisah untuk kemudahan revisi lokalisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tingkat musik latar diturunkan sebesar L_dB = -12 dB terhadap level dialog, penguatan liniernya adalah g_M = 10^(-12 / 20) = 10^(-0,6) = 0,251 atau 25,1% amplitudo asli (Dancyger, 2026). Latihan: Hitung faktor amplitudo linier untuk penurunan volume ambience sebesar -18 dB dan -6 dB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada organisasi timeline NLE; mastering akustik ruang bioskop Dolby berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas manajemen track Bab 3.A dan menjadi landasan standar loudness YouTube Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Tidak merekam dan memasang room tone sehingga jeda antar-kalimat narasumber terdengar putus-putus secara mencolok.</p>
</details>
<details open><summary><h3>C. Audio Ducking Otomatis dan Loudness Metering (LUFS)</h3></summary>
<p><strong>Catatan:</strong> Menjaga keterbacaan dialog di atas musik sekaligus memenuhi ambang kenyaringan platform digital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengatur parameter sidechain ducking dan memverifikasi target loudness terintegrasi dalam satuan LUFS (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Konsep LUFS (Loudness Units relative to Full Scale) vs dBFS peak; target umum YouTube (-14 LUFS) dan siaran TV Indonesia (-24 LKFS/LUFS); rasio, threshold, attack, dan release ducking dialog.</p>
<h4>Definisi &amp; notasi</h4>
<p>Koreksi penguatan (gain trim) yang diperlukan dari pengukuran saat ini L_cur ke target L_tgt adalah delta_G = L_tgt - L_cur dB, dengan batas puncak sejati (True Peak) umumnya &lt;= -1,0 dBTP (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ukur integrated loudness seluruh timeline dari awal hingga akhir. 2) Terapkan sidechain ducking pada bus musik yang dipicu bus dialog. 3) Sesuaikan limiter True Peak pada -1,0 dBTP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Draf video YouTube terukur pada L_cur = -18,5 LUFS dengan True Peak -4,2 dBTP; untuk mencapai target L_tgt = -14,0 LUFS, diperlukan delta_G = -14,0 - (-18,5) = +4,5 dB sehingga puncak baru mencapai -4,2 + 4,5 = +0,3 dBTP (melebihi -1,0 dBTP, wajib dipasang limiter) (Van Hurkman, 2014). Latihan: Hitung delta_G dan perkiraan True Peak baru bila L_cur = -21,0 LUFS, puncak -6,5 dBTP, dan target siaran TV -24,0 LUFS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain filter analog kompresor studio atau algoritma perseptual K-weighting secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung pada alur entrega YouTube (Bab 17.C) dan penyiaran Indonesia (Bab 18.A).</p>
<h4>Kesalahan umum</h4>
<p>Menilai kenyaringan hanya dari meter puncak (peak) tanpa mengukur nilai terintegrasi LUFS sehingga volume terdengar jauh lebih pelan dari video lain.</p>
</details>
<details open><summary><h3>D. Multicam Switching dan Pengaturan Sudut Kamera</h3></summary>
<p><strong>Catatan:</strong> Menyunting rekaman banyak kamera secara langsung layaknya siaran langsung televisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun grup multicam yang terkalibrasi serta menjaga kontinuitas warna antar-sudut kamera (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengelompokan kamera berdasarkan timecode atau audio; mode live cut menggunakan angka keyboard; penentuan sumber audio utama agar tidak ikut berpindah-pindah; penyempurnaan potongan pasca-switching.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk N sudut kamera dengan durasi tayang T_total, rata-rata waktu tampil per sudut bila pergantian merata adalah T_rata = T_total / K_cut. Rasio beban I/O proxy meningkat linier sebanding dengan N (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sinkronkan semua sudut ke dalam satu klip multicam. 2) Kunci sumber audio ke mikrofon utama atau perekam eksternal. 3) Lakukan pass pertama pergantian sudut secara real-time. 4) Rapikan titik potong dengan Roll Edit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sesi podcast 3 kamera berdurasi 45 menit (2.700 detik) memiliki 180 pergantian sudut; rata-rata durasi tiap sudut adalah T_rata = 2.700 / 180 = 15,0 detik/shot (Dancyger, 2026). Latihan: Hitung berapa kali pergantian sudut dibutuhkan pada wawancara 20 menit agar rata-rata durasi tiap sudut tepat 8,0 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup konfigurasi perangkat switcher video perangkat keras SDI untuk produksi siaran langsung.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan bandwidth proxy dari Bab 2.D dan aturan kontinuitas 180 derajat dari Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan audio ikut berpindah setiap kali mengganti sudut kamera sehingga kualitas suara berubah-ubah antara lavalier dan mikrofon kamera.</p>
</details>
<details open><summary><h3>E. Audio Drift 48 kHz vs 44,1 kHz dan Metode Koreksinya</h3></summary>
<p><strong>Catatan:</strong> Mendiagnosa dan memperbaiki pergeseran sinkronisasi bertahap pada rekaman berdurasi panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung besar pergeseran waktu (audio drift) akibat ketidaksesuaian laju sampel atau perbedaan clock kristal (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Penyebab drift: salah pengaturan 44,1 kHz vs 48 kHz, osilator kristal murah, dan ketidaksesuaian 0,1% NTSC (48.000 vs 48.048 Hz); gejala tepat di awal lalu melenceng di akhir; metode koreksi stretch waktu presisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada ketidakcocokan clock 0,1% (faktor 1,001), pergeseran selama durasi T detik adalah delta_t = T dikali (1 - 1/1,001) atau sekitar 0,000999 dikali T detik (Okun et al., 2025). Persentase koreksi panjang klip: p_fix = (T_target / T_audio) dikali 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan posisi puncak clap awal dan clap akhir. 2) Hitung selisih waktu total delta_t. 3) Terapkan rate stretch atau resample dengan koreksi nada (pitch preserve) hingga ujung akhir kembali tepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rekaman seminar 60 menit (3.600 detik) mengalami drift clock NTSC 0,1%; selisih di menit ke-60 mencapai delta_t = 3.600 dikali (1 - 1/1,001) = 3,596 detik atau sekitar 90 frame pada 25 fps (Okun et al., 2025). Latihan: Jika audio berdurasi 1.801,8 detik sementara video tepat 1.800,0 detik, hitung persentase skala waktu yang harus diterapkan agar keduanya sinkron.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penanganan di perangkat lunak NLE; tidak membahas desain kalibrasi master word clock perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik sinkronisasi pada Bab 5.A dan checklist QC pada Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Memotong dan menggeser ulang audio secara manual di setiap kalimat alih-alih memperbaiki akar rasio laju sampelnya.</p>
</details>
</details>

<details open><summary><h2>Bab 6: Representasi Citra Digital untuk Color Grading dan Compositing</h2></summary>
<p><strong>Catatan:</strong> Membahas normalisasi floating-point RGBA, kedalaman bit dan banding, subsampling chroma, rasio aspek piksel, serta format intermediate pascaproduksi.</p>
<details open><summary><h3>A. Kanal RGB, Alfa, dan Normalisasi Floating-Point [0, 1]</h3></summary>
<p><strong>Catatan:</strong> Mengubah bilangan bulat kode warna menjadi rentang desimal agar operasi matematika akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menormalisasi nilai piksel integer ke domain floating-point [0, 1] serta memahami rentang nilai di atas 1,0 pada HDR (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Representasi 4 kanal (R, G, B, A); alasan pipeline VFX memakai float 16/32-bit; penanganan nilai super-white (> 1,0) dan negatif saat transformasi warna; pencegahan pemotongan dini (early clipping).</p>
<h4>Definisi &amp; notasi</h4>
<p>Normalisasi dari bilangan bulat b-bit (I_max = 2^b - 1) ke nilai float f adalah f = I / I_max; operasi balik I = round(f dikali I_max) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca nilai integer kanal RGB. 2) Bagi dengan 255 (8-bit) atau 1023 (10-bit). 3) Lakukan pencampuran atau perkalian gain di domain float tanpa membatasi ke 1,0 hingga tahap output display.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra 10-bit (I_max = 1.023), nilai kode I = 614 memiliki nilai float normalisasi f = 614 / 1.023 = 0,6002; bila eksposur dinaikkan 1 stop (dikali 2), nilainya menjadi 1,2004 yang tetap utuh di float namun akan terpotong ke 1,0 di integer (Brinkmann, 2008). Latihan: Normalisasi piksel 8-bit RGB (180; 120; 60) ke rentang [0, 1] dan hitung hasil konversinya pada ruang 10-bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail struktur register IEEE-754 half-float tingkat biner.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar perhitungan aljabar Porter-Duff pada Bab 10.A dan kurva ACES pada Bab 7.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan dua warna langsung dalam rentang integer 0–255 sehingga hasilnya meluap (overflow) menjadi putih penuh.</p>
</details>
<details open><summary><h3>B. Kedalaman Bit (8/10/12-bit) dan Artefak Banding</h3></summary>
<p><strong>Catatan:</strong> Mengukur ketahanan gradasi warna terhadap pemrosesan color grading ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah tingkat kuantisasi warna dan menjelaskan munculnya banding pada footage 8-bit (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan 256, 1.024, dan 4.096 tingkat per kanal; total kombinasi warna 24-bit vs 30-bit vs 36-bit; alasan profil Log membutuhkan minimal 10-bit; solusi dithering/debanding ringan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kedalaman b bit per kanal RGB, jumlah tingkat per kanal adalah L = 2^b dan total kombinasi warna adalah C = (2^b)^3 = 2^(3b) (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa spesifikasi bit kamera sebelum memilih profil Log. 2) Hindari tarikan kontras ekstrem pada gradasi langit 8-bit. 3) Tambahkan noise/dither sangat halus (0,5%) bila banding tetap terlihat saat ekspor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Citra 8-bit memiliki L = 256 tingkat (C = 16.777.216 warna), sedangkan 10-bit memiliki L = 1.024 tingkat (C = 1.073.741.824 warna, tepat 64 kali lebih rapat dibanding 8-bit) (Van Hurkman, 2014). Latihan: Hitung jumlah tingkat per kanal, total kombinasi warna, serta rasio kepadatan warna antara citra 12-bit dan 10-bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas psikofisika JND (Just Noticeable Difference) sistem penglihatan manusia secara klinis.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan kualitas keying Bab 11.A dan gradasi Log Bab 7.B.</p>
<h4>Kesalahan umum</h4>
<p>Merekam profil S-Log3 dengan kamera 8-bit lalu melakukan peregangan kontras kuat hingga langit muncul garis tangga (banding).</p>
</details>
<details open><summary><h3>C. Subsampling Chroma 4:4:4, 4:2:2, dan 4:2:0</h3></summary>
<p><strong>Catatan:</strong> Memahami kompresi resolusi warna terhadap ketajaman tepi objek pada green screen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penghematan data dan resolusi efektif kanal chroma pada skema 4:4:4, 4:2:2, dan 4:2:0 (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan luminansi (Y) dan krominansi (Cb, Cr); arti rasio blok 4 piksel lebar kali 2 baris; dampak 4:2:0 pada tepi rambut di green screen; keunggulan 4:2:2 dan 4:4:4 untuk VFX.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio jumlah sampel (Y + Cb + Cr) terhadap mode penuh 4:4:4 (24 sampel per blok 4 kali 2): untuk 4:2:2 adalah (8+4+4)/24 = 2/3 (66,7%); untuk 4:2:0 adalah (8+2+2)/24 = 1/2 (50,0%) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih rekaman minimal 4:2:2 10-bit untuk kebutuhan green screen dan color grading berat. 2) Bila terpaksa memakai 4:2:0, terapkan chroma blur/antialiasing lembut sebelum mengekstrak matte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Frame 1920 kali 1080 pada skema 4:2:0 menyimpan kanal Y sebesar 1920 kali 1080 (2.073.600 sampel), sedangkan masing-masing kanal Cb dan Cr hanya 960 kali 540 (518.400 sampel), yaitu seperempat resolusi piksel luma (Brinkmann, 2008). Latihan: Hitung resolusi kanal Cb dan Cr serta total sampel YCbCr pada video 3840 kali 2160 berskema 4:2:2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas detail tata letak penyimpanan planar YV12/NV12 di memori GPU.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keterbatasan tepi matting pada Bab 11.A dan pemilihan format intermediate Bab 6.E.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan chroma keying agresif pada video 4:2:0 sehingga tepi bahu dan rambut menghasilkan blok gerigi berwarna hijau.</p>
</details>
<details open><summary><h3>D. Rasio Aspek Piksel (PAR), DAR, dan Anamorphic Desqueeze</h3></summary>
<p><strong>Catatan:</strong> Mencegah distorsi gambar gepeng atau melar ketika menggabungkan berbagai format kamera.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung hubungan antara Storage Aspect Ratio (SAR), Pixel Aspect Ratio (PAR), dan Display Aspect Ratio (DAR) (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Piksel persegi (PAR = 1,0) vs piksel non-persegi (misal lensa anamorphic 1,33x atau 2,0x); resolusi tampilan efektif setelah desqueeze; crop/letterbox vs stretch saat ekspor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan dasar rasio aspek: DAR = SAR dikali PAR, dengan SAR = W_px / H_px (Brinkmann, 2008). Lensa anamorphic faktor k memiliki PAR = k sehingga lebar tampilan efektif W_eff = W_px dikali k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi apakah klip direkam dengan lensa spherical (PAR = 1,0) atau anamorphic (PAR = 1,33; 1,5; atau 2,0). 2) Atur interpret footage sesuai faktor desqueeze. 3) Verifikasi bentuk lingkaran di layar tetap bulat sempurna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rekaman open-gate 4:3 berukuran 2880 kali 2160 (SAR = 1,333) menggunakan lensa anamorphic 1,8x (PAR = 1,80) menghasilkan DAR = 1,333 dikali 1,80 = 2,40:1, setara resolusi tampilan 5184 kali 2160 (Brinkmann, 2008). Latihan: Hitung DAR dan lebar tampilan efektif untuk footage 1920 kali 1080 yang direkam dengan lensa anamorphic 1,33x.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada geometri rasio aspek digital; tidak membahas optika desain kaca silinder lensa anamorphic.</p>
<h4>Keterkaitan</h4>
<p>Mendukung konversi multi-rasio iklan (16:9, 9:16, 1:1) pada Bab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor footage anamorphic tanpa menerapkan faktor desqueeze sehingga wajah aktor tampak terjepit vertikal.</p>
</details>
<details open><summary><h3>E. Format Intermediate: ProRes, DNxHR, dan Urutan OpenEXR</h3></summary>
<p><strong>Catatan:</strong> Pemilihan kodek pascaproduksi agar siklus decode-render berulang tidak menurunkan kualitas gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kebutuhan ukuran berkas dan membandingkan fungsi Apple ProRes, Avid DNxHR, serta urutan OpenEXR (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Intra-frame vs inter-frame pada editing; varian ProRes (Proxy, LT, 422, 422 HQ, 4444); varian DNxHR (LB, SQ, HQ, HQX, 444); keunggulan OpenEXR 16-bit linear untuk pertukaran VFX.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran berkas video intermediate berbitrate konstan/rata-rata B (Mbps) untuk durasi T detik adalah S_GB = (B dikali T) / (8 dikali 1.000) GB (basis desimal) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan ProRes Proxy/DNxHR LB untuk editing offline. 2) Gunakan ProRes 422 HQ/DNxHR HQX untuk master color grading. 3) Gunakan OpenEXR 16-bit half-float (kompresi ZIP/PIZ) untuk seluruh plate VFX dan compositing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Master film berdurasi 10 menit (600 detik) diekspor ke ProRes 422 HQ 1080p24 (~176 Mbps); ukuran berkas sekitar S_GB = (176 dikali 600) / 8.000 = 13,20 GB (Okun et al., 2025). Latihan: Hitung perkiraan ukuran berkas dalam GB untuk iklan 60 detik pada bitrate ProRes 4444 4K sekitar 1.320 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail algoritma kompresi entropi wavelet DWAA internal pada OpenEXR.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan bandwidth proxy pada Bab 2.D dan standar ekspor master Bab 17.E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan H.264 sebagai berkas perantara berulang kali antara editor, colorist, dan compositor sehingga terjadi generation loss.</p>
</details>
</details>

<details open><summary><h2>Bab 7: Ruang Warna, Log Encoding, dan Manajemen Warna ACES</h2></summary>
<p><strong>Catatan:</strong> Mengulas standar gamut Rec. 709/DCI-P3/Rec. 2020, kurva Log kamera, ruang warna ACES (AP0/AP1), interpolasi 3D LUT, dan pipeline IDT-RRT-ODT.</p>
<details open><summary><h3>A. Gamut Warna Rec. 709, DCI-P3, dan Rec. 2020</h3></summary>
<p><strong>Catatan:</strong> Perbandingan cakupan kromatisitas warna untuk web, bioskop digital, dan televisi HDR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan koordinat primer, titik putih (white point), serta cakupan spektrum warna standar Rec. 709, DCI-P3, dan Rec. 2020 (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Diagram kromatisitas CIE 1931; titik putih D65 vs DCI; persentase cakupan CIE 1931 (Rec. 709 sekitar 35,9%, DCI-P3 sekitar 45,5%, Rec. 2020 sekitar 75,8%); risiko warna terlalu jenuh bila salah tag gamut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rumus transformasi luminansi linier Rec. 709: Y_709 = 0,2126 R + 0,7152 G + 0,0722 B, sedangkan Rec. 2020: Y_2020 = 0,2627 R + 0,6780 G + 0,0593 B (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cocokkan target ruang warna keluaran sejak awal proyek (Rec. 709 untuk web/TV HD, DCI-P3 untuk bioskop). 2) Aktifkan color management agar gamut dikonversi otomatis tanpa clipping. 3) Hindari memaksa materi DCI-P3 ke layar Rec. 709 tanpa pemetaan gamut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel hijau murni linier (0,0; 1,0; 0,0) memiliki luminansi Y_709 = 0,7152 di Rec. 709 namun Y_2020 = 0,6780 di Rec. 2020; selisih relatifnya adalah (0,7152 - 0,6780) / 0,7152 = 5,2% (Van Hurkman, 2014). Latihan: Hitung nilai Y_709 dan Y_2020 untuk piksel oranye (0,80; 0,40; 0,10).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi pascaproduksi; tidak membahas pengukuran spektroradiometer layar laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan validasi broadcast legal pada Bab 9.E dan pengiriman DCP bioskop Bab 17.A.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan grading pada monitor P3 tanpa konversi ke Rec. 709 sehingga video terlihat pucat dan pudar ketika diunggah ke YouTube.</p>
</details>
<details open><summary><h3>B. Kurva Log (S-Log3, C-Log, LogC) vs Gamma Display 2,4</h3></summary>
<p><strong>Catatan:</strong> Mengemas rentang dinamis lebar kamera sinema ke dalam nilai kode 10-bit secara efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alasan kurva logaritmik mengalokasikan lebih banyak bit pada area bayangan dibanding kurva linier (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan scene-referred (Log) vs display-referred (Gamma 2,4/sRGB); pemetaan abu-abu tengah 18%; konsep stop cahaya; kebutuhan normalisasi awal sebelum grading kreatif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hubungan rentang dinamis linier dalam stop (S) adalah DR = log_2(L_max / L_min). Pada kurva gamma display sederhana: V_out = V_in^(1 / gamma), dengan nilai gamma referensi Rec. 709 studio sekitar 2,4 (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi profil Log asli kamera dari metadata klip. 2) Tempatkan konversi Log ke ruang kerja (atau CST/IDT) sebelum penyesuaian kreatif. 3) Jaga eksposur abu-abu 18% sesuai spesifikasi pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sensor kamera mampu menangkap rasio cahaya L_max / L_min = 16.384:1; rentang dinamisnya adalah DR = log_2(16.384) = 14,0 stop. Pada display gamma 2,4, input V_in = 0,18 menghasilkan V_out = 0,18^(1/2,4) = 0,4895 (Van Hurkman, 2014). Latihan: Hitung rentang dinamis dalam stop untuk rasio kontras 4.096:1 dan nilai keluaran display untuk V_in = 0,50 pada gamma 2,4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memuat tabel lookup biner hak milik pabrikan kamera tertentu secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman ACEScc/ACEScct pada Bab 7.C dan analisis waveform IRE Bab 8.A.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan LUT kreatif langsung ke footage Log tanpa transformasi ruang warna dasar sehingga kulit terlihat kusam atau pecah.</p>
</details>
<details open><summary><h3>C. Arsitektur ACES: AP0, AP1, ACEScg, dan ACEScct</h3></summary>
<p><strong>Catatan:</strong> Menyatukan berbagai merek kamera ke dalam satu standar manajemen warna industri film.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan fungsi gamut primer AP0 dan AP1 serta ruang kerja ACES2065-1, ACEScg, dan ACEScct (SMPTE ST 2065-1, 2021).</p>
<h4>Poin bahasan</h4>
<p>ACES2065-1 (AP0 linear, arsip/pertukaran); ACEScg (AP1 linear, compositing/VFX); ACEScct (AP1 quasi-log dengan toe, color grading); titik putih acuan CIE (0,32168; 0,33767); dukungan 30 stop eksposur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi ruang AP0 ke AP1 dinyatakan dengan perkalian matriks 3 kali 3: v_AP1 = T_RA1 dikali v_AP0. Abu-abu 18% pada ACES2065-1 dipetakan tepat ke RGB (0,18; 0,18; 0,18) (SMPTE ST 2065-1, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Simpan file arsip EXR dalam ACES2065-1 (AP0). 2) Lakukan keying dan blending VFX pada ACEScg (AP1 linear). 3) Lakukan color grading pada ACEScct agar respon lift-gamma-gain terasa akrab bagi colorist.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ACEScc (untuk nilai lin_AP1 >= 2^(-15) berlaku ACEScc = (log_2(lin_AP1) + 9,72) / 17,52, sedangkan cabang log_2(2^(-16) + lin_AP1 dikali 0,5) hanya berlaku untuk 0 < lin_AP1 < 2^(-15)), nilai linear AP1 sebesar lin_AP1 = 0,18 diubah menjadi ACEScc = (log_2(0,18) + 9,72) / 17,52 = (-2,4739 + 9,72) / 17,52 = 0,4136; sedangkan putih 1,0 menjadi (0 + 9,72) / 17,52 = 0,5548 (SMPTE ST 2065-1, 2021). Latihan: Hitung nilai ACEScc untuk piksel dengan lin_AP1 = 0,50 menggunakan rumus logaritmik yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Mengacu pada standar SMPTE ST 2065-1:2021; fitur tambahan ACES 2.0 dibahas secara konseptual tanpa kode transformasi CTL lengkap.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka kerja manajemen warna untuk seluruh pipeline Bab 7.E dan compositing Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mencampurkan file ACEScg dan sRGB mentah di satu node graph tanpa konversi ruang warna sehingga bayangan tampak sangat gelap.</p>
</details>
<details open><summary><h3>D. 3D LUT (Look-Up Table) dan Interpolasi Trilinear</h3></summary>
<p><strong>Catatan:</strong> Pemetaan warna non-linear cepat melalui kubus tiga dimensi terdiskretisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah titik kisi (lattice) serta kebutuhan memori dari berkas 3D LUT biner/teks (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan 1D LUT (kurva per kanal terpisah) vs 3D LUT (interaksi silang R-G-B); ukuran kubus umum 17^3, 33^3, dan 65^3; interpolasi trilinear vs tetrahedral; batas input [0, 1] yang dapat memotong highlight.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah 3D LUT beresolusi N titik per sumbu memiliki total simpul V = N^3. Jika setiap simpul menyimpan 3 nilai float 32-bit (12 byte), ukuran data mentahnya adalah S_B = 12 dikali N^3 byte (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan 33^3 sebagai titik keseimbangan akurasi dan ukuran untuk grading harian. 2) Tempatkan koreksi eksposur dan keseimbangan putih sebelum node LUT. 3) Hindari memotong data HDR dengan memasukkan sinyal mentah ke LUT display.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kubus 3D LUT berukuran N = 33 memuat V = 33^3 = 35.937 simpul sehingga ukuran mentah 3-kanal float adalah 12 dikali 35.937 = 431.244 byte (sekitar 421,1 KiB) (Van Hurkman, 2014). Latihan: Hitung jumlah simpul dan ukuran data mentah untuk 3D LUT berukuran 65^3 serta rasionya terhadap ukuran 17^3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup optimasi interpolasi tetrahedral pada kode shader HLSL/CUDA.</p>
<h4>Keterkaitan</h4>
<p>Berperan pada emulasi film Bab 9.D dan koreksi pratinjau on-set.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan node koreksi kontras sesudah LUT sehingga data highlight yang sudah terpotong di dalam LUT tidak dapat dipulihkan.</p>
</details>
<details open><summary><h3>E. Pipeline Color Management: IDT, RRT, dan ODT</h3></summary>
<p><strong>Catatan:</strong> Alur transformasi standar dari kamera heterogen hingga berbagai perangkat tayang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang rantai transformasi warna Input Device Transform (IDT), Reference Rendering Transform (RRT), dan Output Device Transform (ODT) (SMPTE ST 2065-1, 2021).</p>
<h4>Poin bahasan</h4>
<p>Fungsi IDT (menyatukan ARRI, Sony, RED ke ACES); ruang kerja tengah untuk VFX dan grading; fungsi RRT (pemetaan nada sinematik); fungsi ODT (keluaran Rec. 709, P3-D65, atau HDR PQ ST 2084).</p>
<h4>Definisi &amp; notasi</h4>
<p>Secara fungsional, warna keluaran tampilan C_disp merupakan komposisi berurutan: C_disp = ODT(RRT(Grade(VFX(IDT(C_cam))))) (SMPTE ST 2065-1, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan IDT sesuai kamera, profil Log, dan gamut rekaman. 2) Lakukan VFX di linear AP1 dan grading di ACEScct. 3) Ganti hanya blok ODT saat menghasilkan deliverable tambahan (misal dari Rec. 709 ke HDR PQ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Produksi multi-kamera menggabungkan 3 kamera berbeda (Sony, Canon, ARRI) dan 2 target tayang (Rec. 709 dan P3-D65); tanpa ACES dibutuhkan 3 dikali 2 = 6 konversi manual, sedangkan dengan ACES hanya 3 IDT + 2 ODT = 5 blok standar terisolasi (SMPTE ST 2065-1, 2021). Latihan: Hitung selisih jumlah transformasi bila terdapat 5 tipe kamera dan 4 standar target distribusi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyusunan file XML AMF (ACES Metadata File) tingkat skrip otomatis.</p>
<h4>Keterkaitan</h4>
<p>Meringkas arsitektur manajemen warna sebelum masuk ke teknik praktis Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Color Management tingkat proyek sekaligus memasang node CST/LUT duplikat secara manual sehingga terjadi transformasi ganda (double LUT).</p>
</details>
</details>

<details open><summary><h2>Bab 8: Color Correction Primer dan Analisis Scope</h2></summary>
<p><strong>Catatan:</strong> Membahas pembacaan Waveform, Vectorscope, RGB Parade, operator Lift-Gamma-Gain serta ASC CDL, dan strategi shot matching lintas kamera.</p>
<details open><summary><h3>A. Waveform Monitor dan Pemetaan Nilai IRE</h3></summary>
<p><strong>Catatan:</strong> Membaca distribusi kecerahan gambar secara objektif tanpa tertipu kecerahan monitor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menginterpretasikan sumbu vertikal dan horizontal pada Waveform monitor untuk menjaga eksposur aman (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Skala 0 hingga 100 IRE (video legal) vs 0 hingga 1023 (10-bit full); pemetaan sumbu X ke posisi kiri-kanan gambar; indikasi bayangan hancur (crushed black) dan highlight pecah (clipped white).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan kode video legal 10-bit (rentang 64–940) ke skala persentase IRE: IRE = ((I_10 - 64) / (940 - 64)) dikali 100 = ((I_10 - 64) / 876) dikali 100 (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Amati bagian paling gelap (jangan jatuh rata di 0 IRE kecuali siluet). 2) Pastikan area terang penting tidak mendatar (clipping) di 100 IRE. 3) Tempatkan eksposur warna kulit umum di sekitar 50–70 IRE sesuai pencahayaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode 10-bit legal I_10 = 502 menghasilkan IRE = ((502 - 64) / 876) dikali 100 = (438 / 876) dikali 100 = 50,0 IRE (tepat di tengah eksposur) (Van Hurkman, 2014). Latihan: Hitung nilai IRE untuk kode legal I_10 = 283 dan kode 10-bit untuk titik target 70,0 IRE.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada luma Waveform Rec. 709; skala nit absolut ST 2084 untuk HDR disinggung sebagai perluasan.</p>
<h4>Keterkaitan</h4>
<p>Berpasangan dengan RGB Parade pada Bab 8.C dan validasi siaran Bab 9.E.</p>
<h4>Kesalahan umum</h4>
<p>Menilai eksposur hanya dari tampilan mata pada layar laptop yang tingkat kecerahannya berubah sesuai cahaya ruangan.</p>
</details>
<details open><summary><h3>B. Vectorscope dan Garis Warna Kulit (Skin Tone Line)</h3></summary>
<p><strong>Catatan:</strong> Mengukur rona (hue) dan kejenuhan (saturation) warna secara presisi pada bidang polar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi keakuratan warna kulit dan keseimbangan saturasi menggunakan Vectorscope (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Koordinat polar (sudut = hue, radius = saturasi); enam target primer/sekunder (R, Mg, B, Cy, G, Yl); garis indikator warna kulit (~123 derajat di antara merah dan kuning); koreksi rona kehijauan/magenta.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam ruang CbCr yang dinormalisasi terhadap pusat netral (0, 0), sudut hue adalah theta = atan2(Cr, Cb) dan intensitas saturasi proporsional dengan radius r = akar(Cb^2 + Cr^2) (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Isolasi area kulit subjek menggunakan mask atau crop sementara. 2) Amati arah vektor pada Vectorscope terhadap Skin Tone Line. 3) Putar hue atau sesuaikan tint/midtone hingga vektor mengarah sejajar garis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika titik warna kulit terukur pada (Cb = -0,10; Cr = +0,15), maka radius r = akar((-0,10)^2 + (0,15)^2) = akar(0,0325) = 0,180 dan sudut theta = atan2(0,15; -0,10) = 123,7 derajat (sangat dekat dengan garis acuan warna kulit) (Van Hurkman, 2014). Latihan: Hitung radius r dan sudut hue theta untuk piksel warna dengan Cb = +0,12 dan Cr = -0,16.</p>
<h4>Batas Cakupan</h4>
<p>Garis kulit hanya berfungsi sebagai patokan keseimbangan warna alami, bukan standar warna kulit rasial mutlak.</p>
<h4>Keterkaitan</h4>
<p>Membantu penyetelan HSL Qualifier pada Bab 9.A dan isolasi green screen Bab 11.A.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan semua warna melampaui kotak target 75% pada Vectorscope sehingga gambar tampak terlalu jenuh (oversaturated).</p>
</details>
<details open><summary><h3>C. RGB Parade dan Penyeimbangan White Balance</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi bias warna (color cast) pada shadow, midtone, maupun highlight secara terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis selisih tinggi kanal R, G, dan B pada RGB Parade untuk menetralkan area putih dan abu-abu (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Tampilan tiga waveform terpisah (Merah, Hijau, Biru); tanda color cast hangat (R tinggi, B rendah) atau dingin (B tinggi, R rendah); penyeimbangan hitam netral di Lift dan putih netral di Gain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selisih ketidakseimbangan putih antar-kanal pada area referensi netral diukur dari rentang delta_WB = max(R, G, B) - min(R, G, B). Target white balance netral sempurna adalah delta_WB = 0 (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari objek netral (dinding putih, abu-abu, atau bayangan pekat) di dalam adegan. 2) Bandingkan ketinggian kanal R, G, B pada RGB Parade. 3) Geser color wheel Lift untuk menyeimbangkan bawah dan Gain untuk puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Area dinding putih menunjukkan bacaan RGB Parade sebesar R = 82 IRE, G = 76 IRE, dan B = 68 IRE; ketidakseimbangan delta_WB = 82 - 68 = 14 IRE dengan bias hangat kemerahan. Untuk menetralkan ke rata-rata 75,3 IRE, kanal R diturunkan 6,7 IRE dan B dinaikkan 7,3 IRE (Van Hurkman, 2014). Latihan: Tentukan arah bias warna dan koreksi tiap kanal untuk bacaan RGB (54; 60; 72) IRE.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konversi suhu warna Kelvin secara spektral dari lampu tungsten/LED.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi koreksi eksposur Bab 8.A sebelum masuk ke shot matching Bab 8.E.</p>
<h4>Kesalahan umum</h4>
<p>Menyeimbangkan warna hanya memakai satu slider Temperature global sehingga warna putih benar namun bayangan berubah biru.</p>
</details>
<details open><summary><h3>D. Operator Lift-Gamma-Gain vs ASC CDL (Slope-Offset-Power)</h3></summary>
<p><strong>Catatan:</strong> Perbandingan model matematika koreksi warna primer untuk konsistensi lintas perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung transformasi nilai piksel menggunakan formula ASC CDL (Slope, Offset, Power) dan prinsip Lift-Gamma-Gain (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Pengaruh Lift (bayangan), Gamma (midtone), dan Gain (sorotan) yang saling tumpang tindih; tiga parameter standar ASC CDL (Slope, Offset, Power) plus Saturation; portabilitas CDL lintas kamera dan studio.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rumus baku ASC CDL pada kanal warna c di [0, 1] adalah: c_out = clamp((c_in dikali s + o)^p, 0, 1), dengan s = Slope, o = Offset, dan p = Power (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan koreksi eksposur kasar dengan Gain/Slope. 2) Atur titik hitam dengan Lift/Offset. 3) Bentuk kontras midtone dengan Gamma/Power. 4) Simpan nilai CDL dalam file metadata bila perlu dikirim ke tim VFX.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel c_in = 0,40 diproses dengan ASC CDL s = 1,20, o = -0,05, dan p = 0,90; nilai linear awal 0,40 dikali 1,20 - 0,05 = 0,43, lalu dipangkatkan 0,43^(0,90) = 0,468 (Van Hurkman, 2014). Latihan: Hitung c_out untuk piksel c_in = 0,60 dengan s = 0,95, o = 0,02, dan p = 1,20.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas manipulasi matriks warna 3 kali 3 untuk color mixer tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Digunakan dalam pertukaran look ACEScct pada Bab 7.C dan shot matching Bab 8.E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai parameter Offset terlalu besar sehingga menaikkan titik hitam menjadi kabut abu-abu datar (washed out).</p>
</details>
<details open><summary><h3>E. Normalisasi Eksposur dan Strategi Shot Matching</h3></summary>
<p><strong>Catatan:</strong> Menyelaraskan tampilan warna antar-shot yang direkam pada waktu atau sudut berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan alur pencocokan shot (shot matching) berbasis hero shot dan perbandingan layar terbagi (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan hero shot sebagai patokan adegan; penggunaan fitur split-screen/wipe perbandingan; penyesuaian berurutan (1. Eksposur/Kontras, 2. White Balance, 3. Saturasi); pemeriksaan konsistensi sepanjang urutan edit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selisih rata-rata luminansi antara shot target mu_tgt dan hero shot mu_hero adalah delta_L = mu_hero - mu_tgt; koreksi proporsional kasar dapat didekati dengan faktor Gain k = mu_hero / mu_tgt (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Selesaikan grade primer pada satu hero shot representatif. 2) Bandingkan shot tetangga berdampingan menggunakan wipe. 3) Samakan titik hitam dan puncak putih lebih dulu sebelum warna kulit. 4) Tinjau ulang dengan memutar adegan secara utuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hero shot memiliki luminansi kulit rata-rata mu_hero = 62 IRE sementara shot balasan hanya mu_tgt = 50 IRE; selisih delta_L = +12 IRE dan rasio penyesuaian awal k = 62 / 50 = 1,24 (sekitar +0,31 stop) (Van Hurkman, 2014). Latihan: Hitung delta_L dan faktor Gain awal jika hero shot bernilai 54 IRE dan shot target 72 IRE.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada konsistensi teknis adegan; penciptaan suasana artistik dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari koreksi primer Bab 8 ke grading sekunder kreatif Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Langsung memasang look kreatif berbeda pada tiap shot sebelum keduanya diseimbangkan secara primer.</p>
</details>
</details>

<details open><summary><h2>Bab 9: Color Grading Sekunder dan Estetika Sinematik</h2></summary>
<p><strong>Catatan:</strong> Menguraikan isolasi HSL Qualifier, Power Window dan mask tracking, kurva warna spesifik, palet look sinematik, serta validasi legal siaran.</p>
<details open><summary><h3>A. HSL Qualifier dan Isolasi Kanal Warna</h3></summary>
<p><strong>Catatan:</strong> Memilih rentang rona, saturasi, dan kecerahan tertentu untuk modifikasi lokal tanpa memengaruhi seluruh bingkai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung serta menyetel jendela batas Hue, Saturation, dan Luminance guna membentuk matte seleksi yang bersih (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Kombinasi tiga syarat seleksi (H, S, L); peran softness/feathering tepi agar tidak bergerigi; teknik denoise dan blur radius pada matte; batasan HSL pada footage 4:2:0 8-bit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi keanggotaan halus satu dimensi untuk parameter x dengan pusat x_0, lebar setengah w, dan tepi transisi d dapat dimodelkan m(x) = clamp(1 - max(0, |x - x_0| - w) / d, 0, 1); matte gabungan M = m_H dikali m_S dikali m_L (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Aktifkan mode highlight untuk melihat matte hitam-putih. 2) Persempit jendela H, S, dan L hingga hanya objek target yang putih. 3) Tambahkan softness dan denoise matte agar transisi warna organik saat bergerak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seleksi warna kulit memakai m_H = 0,90, m_S = 0,80, dan m_L = 0,85 pada area pipi sehingga bobot matte gabungan M = 0,90 dikali 0,80 dikali 0,85 = 0,612 (61,2% efek grading diterapkan di piksel tersebut) (Van Hurkman, 2014). Latihan: Hitung bobot matte M untuk piksel dengan m_H = 0,95, m_S = 0,50, dan m_L = 0,70, lalu tentukan efek gabungan bila kekuatan grade diturunkan ke 80%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada seleksi HSL 2D; isolasi berbasis kedalaman/AI segmentasi modern dibahas sebagai pelengkap praktis.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi metode power window pada Bab 9.B dan persiapan logika matte Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menarik kontras atau saturasi tajam pada hasil HSL Qualifier di footage 8-bit tanpa feathering sehingga memunculkan noise berkedip (chattering).</p>
</details>
<details open><summary><h3>B. Power Window, Tracking Mask, dan Feathering</h3></summary>
<p><strong>Catatan:</strong> Mengarahkan perhatian mata penonton ke subjek utama menggunakan gradien dan bentuk geometri terlacak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendesain vignetting halus dan power window terlacak untuk membentuk kedalaman cahaya (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Bentuk lingkaran, poligon, dan gradien linear; pengaturan inside vs outside feathering; penggunaan tracker planar otomatis untuk mengunci mask ke wajah; pembuatan vignette non-destruktif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Model atenuasi vignette radial pada jarak ternormalisasi r di [0, 1] dari pusat jendela: g(r) = 1 - k dikali r^p, dengan k kekuatan penggelapan tepi dan p kelengkungan jatuh cahaya (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tempatkan jendela oval menutupi wajah atau objek fokus. 2) Perlebar softness/feathering hingga batas tepi tidak lagi kasatmata. 3) Jalankan tracking maju-mundur dan perbaiki keyframe jika objek sempat tertutup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan k = 0,25 dan p = 2,0, intensitas cahaya di tengah (r = 0) adalah 1,00, di jarak tengah (r = 0,50) menjadi 1 - 0,25(0,25) = 0,9375, dan di sudut terjauh (r = 1,0) menjadi 0,75 (turun 25%) (Van Hurkman, 2014). Latihan: Hitung faktor cahaya g(r) pada r = 0,60 dan r = 0,80 untuk vignette berparameter k = 0,30 dan p = 2,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup teknik rotoscoping frame-demi-frame detail yang dibahas penuh pada Bab 12.A.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan tracking planar dari Bab 13.C dan kurva Bezier dari Bab 4.D.</p>
<h4>Kesalahan umum</h4>
<p>Membuat vignette dengan tepi terlalu keras sehingga penonton langsung sadar ada bingkai hitam di sudut layar.</p>
</details>
<details open><summary><h3>C. Kurva Hue vs Hue, Hue vs Sat, dan Lum vs Sat</h3></summary>
<p><strong>Catatan:</strong> Mengendalikan pergeseran warna spesifik serta desaturasi bayangan/highlight secara halus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan keluarga kurva warna sekunder untuk memperbaiki penyimpangan warna dedaunan, kulit, atau langit tanpa artefak matte (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Hue vs Hue (menggeser rona tertentu); Hue vs Sat (mengurangi kejenuhan warna mencolok); Hue vs Lum (menggelapkan langit biru); Lum vs Sat (menjaga hitam pekat dan putih terang tetap netral).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika saturasi awal suatu piksel S_in dikalikan faktor kurva Lum vs Sat f_sat(L) pada luminansi L, saturasi keluaran adalah S_out = S_in dikali f_sat(L). Pada area bayangan pekat (L &lt; 0,10), target ideal f_sat mendekati 0 (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan pipet warna untuk menaruh tiga titik kontrol di sekitar rona target pada kurva. 2) Geser hanya titik tengah secara perlahan. 3) Turunkan saturasi pada ujung hitam dan putih memakai kurva Lum vs Sat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel hijau baju terlalu mencolok dengan S_in = 0,82; kurva Hue vs Sat menurunkan faktor menjadi f_sat = 0,65 sehingga saturasi baru S_out = 0,82 dikali 0,65 = 0,533 (turun 35%) (Van Hurkman, 2014). Latihan: Hitung S_out bila piksel merah memiliki S_in = 0,90 dan kurva Lum vs Sat menerapkan f_sat = 0,40 pada area bayangan.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kurva 2D standar NLE/Resolve; pemetaan warna berbasis 3D volume LUT berada di Bab 7.D.</p>
<h4>Keterkaitan</h4>
<p>Alternatif lebih bersih dibanding HSL Qualifier (Bab 9.A) untuk footage terkompresi berat.</p>
<h4>Kesalahan umum</h4>
<p>Menarik satu titik di kurva Hue vs Hue tanpa mengunci titik jangkar di kiri-kanannya sehingga warna kulit ikut bergeser.</p>
</details>
<details open><summary><h3>D. Palet Look: Teal-Orange, Bleach Bypass, dan Film Emulation</h3></summary>
<p><strong>Catatan:</strong> Membangun bahasa warna tematik yang memperkuat suasana naratif film atau iklan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis keseimbangan warna komplementer dan simulasi respons emulsi film analog secara terukur (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Harmoni komplementer 180 derajat pada roda warna (teal-orange); ciri kontras tinggi dan saturasi rendah pada bleach bypass; halation, roll-off highlight, dan grain emulsi film; menjaga konsistensi warna kulit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada roda warna 360 derajat, pasangan komplementer tepat berjarak 180 derajat: H_comp = (H + 180) mod 360. Bila warna kulit berada di sekitar 30–35 derajat (jingga hangat), komplementernya adalah 210–215 derajat (teal/biru kehijauan) (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari dasar normalisasi yang rapi dan kontras kuat. 2) Dorong shadow sedikit ke arah teal dan jaga midtone/kulit tetap hangat di jingga. 3) Tambahkan kurva roll-off lembut di highlight dan grain halus jika dibutuhkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Warna kunci baju pahlawan adalah jingga-kuning pada sudut H = 40 derajat; warna komplementer ideal untuk latar belakang adalah H_comp = (40 + 180) mod 360 = 220 derajat (biru teal), sedangkan warna split-complementary berada pada 220 plus-minus 30 derajat yaitu 190 dan 250 derajat (Van Hurkman, 2014). Latihan: Tentukan pasangan komplementer dan split-complementary untuk rona dasar hijau zamrud di sudut H = 145 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi estetik digital; tidak membahas proses kimia pencucian pita seluloid di laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan seluruh alat dari Bab 8 dan Bab 9.A–C pada proyek capstone Bab 19.A.</p>
<h4>Kesalahan umum</h4>
<p>Mendorong warna teal ke bayangan dan jingga ke kulit secara berlebihan hingga gigi dan mata karakter ikut berwarna biru atau kuning.</p>
</details>
<details open><summary><h3>E. Validasi Broadcast Legal (Gamut dan Luma Clamping)</h3></summary>
<p><strong>Catatan:</strong> Memastikan hasil akhir video aman ditayangkan pada stasiun televisi maupun platform streaming.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pembatasan sinyal (soft clipping/legalizing) agar tidak melanggar ambang batas siaran ITU/EBU (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Rentang legal 8-bit (16–235 luma, 16–240 chroma) dan 10-bit (64–940 luma); perbedaan hard clip vs soft clip untuk mencegah detail highlight rata; pemeriksaan laporan QC otomatis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase piksel yang melebihi ambang legal dihitung sebagai p_err = (N_out / N_total) dikali 100%, dengan N_out jumlah piksel di bawah 64 atau di atas 940 pada 10-bit legal (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa Waveform dan RGB Parade untuk menemukan lonjakan di luar 0–100 IRE. 2) Aktifkan broadcast safe limiter atau gunakan soft-clip roll-off pada node terakhir. 3) Jalankan verifikasi ulang sebelum ekspor master.</p>
<h4>Contoh &amp; latihan</h4>
<p>Frame 1920 kali 1080 (N_total = 2.073.600 piksel) memiliki N_out = 41.472 piksel highlight di atas 940 pada 10-bit; persentase pelanggaran legal adalah p_err = (41.472 / 2.073.600) dikali 100% = 2,00% sehingga wajib di-soft-clip (Van Hurkman, 2014). Latihan: Hitung jumlah maksimum piksel yang boleh melampaui batas jika toleransi QC stasiun TV ditetapkan 0,50% untuk frame 3840 kali 2160.</p>
<h4>Batas Cakupan</h4>
<p>Merujuk pada pedoman legalisasi luma/gamut siaran umum; detail metadata Dolby Vision tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan checklist QC pada Bab 16.E dan standar penyiaran Indonesia Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Menyerahkan master dengan saturasi merah menyala di luar gamut siaran sehingga ditolak oleh sistem QC otomatis stasiun televisi.</p>
</details>
</details>

<details open><summary><h2>Bab 10: Aljabar Compositing dan Kanal Alfa Porter-Duff</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan landasan matematis compositing digital karya Porter dan Duff, premultiplication, operator komposit dasar, mode blending, dan akumulasi error.</p>
<details open><summary><h3>A. Representasi RGBA dan Operator Over</h3></summary>
<p><strong>Catatan:</strong> Persamaan fundamental untuk menumpuk elemen foreground transparan di atas background.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung warna dan alfa hasil penggabungan dua citra menggunakan operator Over dari Porter &amp; Duff (1984).</p>
<h4>Poin bahasan</h4>
<p>Konsep kanal alfa sebagai cakupan piksel (coverage) dalam [0, 1]; definisi operator Over untuk warna premultiplied; perhitungan alfa gabungan; sifat non-komutatif operator Over.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk foreground premultiplied (C_a, alpha_a) di atas background premultiplied (C_b, alpha_b): C_o = C_a + C_b dikali (1 - alpha_a) dan alpha_o = alpha_a + alpha_b dikali (1 - alpha_a) (Porter &amp; Duff, 1984).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan kedua citra berada di ruang linear dan berstatus premultiplied. 2) Evaluasi warna gabungan C_o di tiap kanal RGB. 3) Hitung alfa baru alpha_o bila lapisan akan ditumpuk kembali di atas layer lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Foreground premultiplied memiliki (C_a = 0,48; alpha_a = 0,60) diletakkan di atas background opak (C_b = 0,25; alpha_b = 1,00); maka C_o = 0,48 + 0,25(1 - 0,60) = 0,48 + 0,10 = 0,58 dan alpha_o = 0,60 + 1,00(0,40) = 1,00 (Porter &amp; Duff, 1984). Latihan: Hitung C_o dan alpha_o bila (C_a = 0,30; alpha_a = 0,40) ditempatkan di atas (C_b = 0,50; alpha_b = 0,75).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perumusan 2D per piksel; penggabungan berbasis depth buffer 3D (deep compositing) dibahas ringkas sebagai konsep.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi persamaan matting Smith &amp; Blinn pada Bab 11.B.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk citra straight alpha dengan rumus Over premultiplied sehingga tepi semi-transparan terlihat terlalu terang atau gelap.</p>
</details>
<details open><summary><h3>B. Premultiplied Alpha vs Straight (Unassociated) Alpha</h3></summary>
<p><strong>Catatan:</strong> Mencegah munculnya garis tepi hitam (black halo) atau putih terang saat melakukan koreksi warna pada elemen transparan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi secara tepat antara representasi straight alpha dan premultiplied alpha sebelum dan sesudah color correction (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan asosiasi alfa (C_pre = C_str dikali alpha); alasan color grading wajib dilakukan pada kondisi unpremultiplied; risiko pembagian dengan nol saat alpha = 0; pencocokan interpretasi file saat impor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konversi maju: C_pre = C_str dikali alpha. Konversi balik (unpremultiply): C_str = C_pre / alpha untuk alpha &gt; 0, dan C_str = 0 bila alpha = 0 (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan unpremultiply sebelum menerapkan node warna (terutama Lift/Offset). 2) Terapkan penyesuaian warna pada elemen foreground. 3) Lakukan premultiply kembali sebelum menggabungkannya dengan operator Over.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel asap berwarna putih abu-abu premultiplied (C_pre = 0,20; alpha = 0,25) memiliki warna straight sebenarnya C_str = 0,20 / 0,25 = 0,80. Jika diberi Offset +0,10 tanpa unpremultiply lalu ditumpuk, tepi area transparan (alpha = 0) akan berubah menjadi kabut abu-abu (0,10) yang mengotori latar (Brinkmann, 2008). Latihan: Hitung nilai C_str dari C_pre = 0,18 dan alpha = 0,30, lalu lakukan premultiply kembali setelah warna straight dinaikkan 20%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengaturan header PNG/TIFF non-standar pada peramban web lama.</p>
<h4>Keterkaitan</h4>
<p>Kritis dalam integrasi render pass 3D dan edge wrap pada Bab 12.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah eksposur atau offset elemen CGI ber-alfa tanpa urutan unpremultiply → color grade → premultiply.</p>
</details>
<details open><summary><h3>C. Operator In, Out, Atop, dan Xor</h3></summary>
<p><strong>Catatan:</strong> Memanipulasi area tumpang tindih dua bentuk secara aljabar untuk kebutuhan masking kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung hasil piksel dari operator In, Out, Atop, dan Xor sesuai tabel fraksi Porter &amp; Duff (1984).</p>
<h4>Poin bahasan</h4>
<p>Fungsi tiap operator: In (memotong A dengan bentuk B), Out (membuang bagian A yang tertutup B), Atop (menggambar A hanya di dalam siluet B), Xor (menampilkan area tidak bertumpuk); pemetaan istilah Track Matte di NLE.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alfa premultiplied (alpha_a, alpha_b): F_A pada In = alpha_b, F_B = 0; Out: F_A = 1 - alpha_b, F_B = 0; Atop: F_A = alpha_b, F_B = 1 - alpha_a; Xor: F_A = 1 - alpha_b, F_B = 1 - alpha_a; C_o = F_A C_a + F_B C_b (Porter &amp; Duff, 1984).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan peran logis layer A (isi/fill) dan layer B (mask/matte). 2) Pilih operator sesuai kebutuhan geometri irisan. 3) Verifikasi hasil alfa keluaran pada tampilan kanal Alpha.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan (C_a = 0,60; alpha_a = 0,80) dan (C_b = 0,30; alpha_b = 0,50). Operator In menghasilkan C_o = 0,50(0,60) = 0,30 dan alpha_o = 0,50(0,80) = 0,40. Operator Xor menghasilkan C_o = 0,50(0,60) + 0,20(0,30) = 0,36 dan alpha_o = 0,40 + 0,10 = 0,50 (Porter &amp; Duff, 1984). Latihan: Hitung C_o dan alpha_o untuk operator Out dan Atop menggunakan pasangan piksel yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada 4 operator komposit utama di luar Over; varian Clear/Src/Dst bersifat trivial.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan fungsi Track Matte dan Garbage/Holdout Matte pada Bab 12.B dan Bab 14.B.</p>
<h4>Kesalahan umum</h4>
<p>Menukar urutan input A dan B pada operator In atau Out sehingga tekstur hilang alih-alih terpotong mengikuti bentuk teks.</p>
</details>
<details open><summary><h3>D. Mode Blending: Multiply, Screen, Add (Plus), dan Overlay</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan efek cahaya, bayangan, debu, serta tekstur optis tanpa perlu membuat kanal alfa manual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih dan menghitung nilai piksel keluaran dari empat mode blending utama pada ruang linier (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Multiply (menggelapkan/menyatukan bayangan); Screen (mencerahkan tanpa melebihi 1,0); Add/Plus (simulasi cahaya fisik lens flare &amp; api); Overlay (kombinasi Multiply dan Screen berpusat di 0,5).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai normalisasi A dan B di [0, 1]: Multiply = A dikali B; Screen = A + B - A dikali B; Add = A + B; Overlay = 2AB bila B &lt; 0,5, atau 1 - 2(1 - A)(1 - B) bila B &gt;= 0,5 (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Multiply untuk menempatkan bayangan/tekstur kertas di atas gambar. 2) Gunakan Add (di ruang linear) atau Screen (di ruang gamma) untuk api, percikan, dan lens flare. 3) Gunakan Overlay untuk penguatan kontras tekstur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada nilai A = 0,60 dan B = 0,40: Multiply = 0,24; Screen = 0,60 + 0,40 - 0,24 = 0,76; Add = 1,00; Overlay (karena B &lt; 0,5) = 2(0,60)(0,40) = 0,48 (Brinkmann, 2008). Latihan: Hitung nilai Multiply, Screen, Add, dan Overlay untuk A = 0,70 dan B = 0,80.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan kedua layer sudah berada di resolusi dan ruang warna yang cocok.</p>
<h4>Keterkaitan</h4>
<p>Dipakai secara luas saat menyatukan efek partikel, grain (Bab 12.D), dan transisi optis (Bab 4.C).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan mode Add pada ruang gamma sRGB dengan latar non-hitam sehingga area bayangan terlihat pudar dan memutih.</p>
</details>
<details open><summary><h3>E. Penggabungan Multi-Layer dan Akumulasi Kesalahan Kuantisasi</h3></summary>
<p><strong>Catatan:</strong> Mengelola urutan komputasi dan kedalaman bit saat menumpuk puluhan layer komposit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung akumulasi transmisi alfa berantai dan memahami penurunan presisi jika dijalankan di ruang 8-bit (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Aturan asosiatif vs urutan layer; transmisi cahaya sisa pada N lapisan transparan; akumulasi rounding error integer 8-bit; keuntungan menjaga node graph tetap di 32-bit float.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika N lapisan identik masing-masing memiliki opasitas alpha sama besar, alfa gabungan total adalah alpha_total = 1 - (1 - alpha)^N (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan seluruh kalkulasi multi-layer pada pipeline internal 16/32-bit float. 2) Konsolidasikan operasi warna linier yang berurutan untuk mengurangi beban memori. 3) Lakukan kuantisasi ke 8/10-bit hanya di node akhir ekspor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebanyak N = 5 lapisan kabut tipis masing-masing memiliki alpha = 0,20; opasitas gabungan total adalah alpha_total = 1 - (1 - 0,20)^5 = 1 - 0,32768 = 0,6723 (67,2%) (Brinkmann, 2008). Latihan: Hitung berapa lapisan kabut beropasitas alpha = 0,15 yang dibutuhkan agar opasitas gabungan melewati 50,0%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup optimasi graf komputasi GPU tingkat kernel.</p>
<h4>Keterkaitan</h4>
<p>Menutup fondasi aljabar Bab 10 sebelum memasuki pemisahan latar green screen pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pre-render berulang kali ke file 8-bit di antara setiap lapisan sehingga gradasi lembut memunculkan garis banding.</p>
</details>
</details>

<details open><summary><h2>Bab 11: Keying, Green Screen, dan Blue Screen Matting</h2></summary>
<p><strong>Catatan:</strong> Membahas pemilihan layar hijau/biru, persamaan matting Smith &amp; Blinn, algoritma color-difference Vlahos, despill, dan tata cahaya studio.</p>
<details open><summary><h3>A. Fisika Green Screen vs Blue Screen dan Sensor Bayer</h3></summary>
<p><strong>Catatan:</strong> Memilih warna latar chroma key berdasarkan sensor kamera, warna kulit, dan kostum subjek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan rasio sensitivitas sensor Bayer dan risiko color spill antara layar hijau dan biru (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Pola RGGB sensor kamera digital (50% piksel hijau); luminansi hijau yang lebih tinggi (~71,5%) untuk pencahayaan rendah; risiko spill lebih kecil pada blue screen untuk syuting malam; pemisahan warna dari kulit manusia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontribusi kanal warna pada sensor pola Bayer 2 kali 2 adalah P_G = 2/4 = 50%, P_R = 1/4 = 25%, dan P_B = 1/4 = 25%. Semakin besar resolusi kanal, semakin sedikit noise kuantisasi saat keying (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan green screen untuk syuting siang terang, pakaian biru/denim, dan kamera digital 4:2:0/4:2:2. 2) Gunakan blue screen untuk adegan malam, kostum hijau, atau subjek dengan rambut pirang sangat tipis yang rentan spill hijau.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada frame 3840 kali 2160 (8.294.400 piksel sensor Bayer), jumlah fotositus hijau adalah 0,50 dikali 8.294.400 = 4.147.200 situs, dua kali lipat dibanding fotositus biru (2.073.600 situs) (Brinkmann, 2008). Latihan: Hitung jumlah fotositus merah, hijau, dan biru pada sensor kamera 1920 kali 1080 dan jelaskan implikasinya pada noise blue screen.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kimia pigmen cat chroma studio atau tekstil kain muslin.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pembahasan subsampling chroma 4:2:2 pada Bab 6.C dan analisis warna kulit Bab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyuruh aktor memakai jaket hijau limau atau kacamata berpantulan kuat saat syuting di depan layar hijau.</p>
</details>
<details open><summary><h3>B. Persamaan Matting Smith dan Blinn (1996)</h3></summary>
<p><strong>Catatan:</strong> Formulasi aljabar formal untuk memisahkan subjek semi-transparan dari latar belakang ber-warna konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis mengapa masalah matting bersifat underdetermined (3 persamaan, 4 variabel) dan cara menyelesaikannya (Smith &amp; Blinn, 1996).</p>
<h4>Poin bahasan</h4>
<p>Variabel yang diketahui (warna komposit C, warna latar backing C_k); empat variabel tak diketahui (R_f, G_f, B_f, alpha); solusi triangulasi (dua latar berbeda) vs asumsi warna latar murni.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan matting: C = C_f + (1 - alpha) C_k, dengan C = (R, G, B) warna observasi, C_f = (R_f, G_f, B_f) foreground premultiplied, C_k warna backing, dan alpha dalam [0, 1] (Smith &amp; Blinn, 1996).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ukur warna latar murni C_k dari area kosong frame. 2) Terapkan batasan atau model foreground (misal keying color-difference) untuk menurunkan nilai alpha. 3) Rekonstruksi warna foreground bebas latar C_f = C - (1 - alpha) C_k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada backing hijau murni C_k = (0,0; 1,0; 0,0) dan asumsi piksel tepi netral G_f = R_f = B_f dengan observasi C = (0,40; 0,70; 0,40), maka dari kanal G: 0,70 = 0,40 + (1 - alpha)(1,0) sehingga 1 - alpha = 0,30 atau alpha = 0,70 (Smith &amp; Blinn, 1996). Latihan: Dengan C_k = (0,0; 0,90; 0,0) dan C = (0,30; 0,75; 0,30) untuk subjek abu-abu netral, hitung nilai alpha dan persentase transparansi tepi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perumusan piksel tunggal; metode deep learning matting modern berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Membangun langsung dari operator Over Porter-Duff pada Bab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keying hanyalah memotong piksel biner 0 atau 1 sehingga seluruh helai rambut tipis dan motion blur hilang.</p>
</details>
<details open><summary><h3>C. Color-Difference Keying (Metode Petro Vlahos)</h3></summary>
<p><strong>Catatan:</strong> Teknik industri klasik untuk mengekstrak matte lembut beserta bayangan alami pada layar hijau/biru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai transparansi alfa menggunakan rumus color-difference Vlahos pada piksel tepi semi-transparan (Smith &amp; Blinn, 1996).</p>
<h4>Poin bahasan</h4>
<p>Konsep selisih kanal primer (G) terhadap maksimum kanal sekunder (R, B); penyetelan parameter a_1 dan a_2 ala Ultimatte; keunggulan menjaga rambut halus dan asap dibanding keyer HSL sederhana.</p>
<h4>Definisi &amp; notasi</h4>
<p>Formula Vlahos untuk layar hijau (dimodifikasi ke format linear [0, 1]): alpha = clamp(1 - a_1 dikali (G - a_2 dikali max(R, B)), 0, 1), dengan nilai awal tipikal a_1 = 1,0 dan a_2 = 1,0 (Smith &amp; Blinn, 1996).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan pengambilan matte lunak (soft matte) dari inti opak (core matte). 2) Atur a_2 agar warna kulit tetap penuh (alpha = 1). 3) Sesuaikan a_1 untuk memulihkan kerapatan detail rambut tipis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel tepi rambut memiliki nilai (R = 0,32; G = 0,62; B = 0,28) dengan parameter a_1 = 1,5 dan a_2 = 1,0. Karena max(R, B) = 0,32, maka G - a_2 max(R, B) = 0,30; sehingga alpha = clamp(1 - 1,5(0,30), 0, 1) = 0,55 (Smith &amp; Blinn, 1996). Latihan: Hitung nilai alpha untuk piksel (R = 0,25; G = 0,80; B = 0,20) dengan a_1 = 1,2 dan a_2 = 1,0.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan penyederhanaan model Vlahos klasik; implementasi paten keyer komersial memiliki koefisien adaptif tambahan.</p>
<h4>Keterkaitan</h4>
<p>Dipadukan dengan despill pada Bab 11.D dan manipulasi core/garbage matte pada Bab 12.B.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu keyer agresif tunggal untuk latar belakang yang pencahayaannya tidak rata sehingga area wajah menjadi semi-transparan.</p>
</details>
<details open><summary><h3>D. Spill Suppression dan Despill Kanal Hijau</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan pantulan cahaya hijau atau biru dari kulit, pakaian, dan tepi rambut subjek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pemotongan kelebihan kanal hijau menggunakan metode batas rata-rata dan maksimum (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Sumber color spill (pantulan difus layar ke subjek); rumus despill clamp G ke max(R, B) vs average(R, B); kompensasi penurunan luminansi agar kulit tidak menjadi ungu/magenta atau gelap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Despill rata-rata: G_new = min(G, (R + B) / 2). Untuk menjaga kecerahan tetap stabil, selisih kelebihan hijau E = max(0, G - G_new) dapat dikembalikan ke kanal luminansi/netral sesuai faktor k (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Duplikasi plate asli: satu jalur untuk mengekstrak matte, satu jalur terpisah untuk despill. 2) Terapkan pembatasan kanal hijau (average atau double red average). 3) Kompensasi sedikit luminansi dan rona hangat pada kulit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel kulit terkena pantulan hijau sehingga terbaca (R = 0,68; G = 0,74; B = 0,32). Rata-rata R dan B adalah (0,68 + 0,32) / 2 = 0,50; maka G_new = min(0,74; 0,50) = 0,50 dengan kelebihan hijau terbuang E = 0,24 (Brinkmann, 2008). Latihan: Hitung nilai G_new dengan metode average dan metode max(R, B) untuk piksel (R = 0,56; G = 0,82; B = 0,40).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada despill algoritmik kanal RGB; teknik pewarnaan ulang artistik menggunakan hue curve berada di Bab 9.C.</p>
<h4>Keterkaitan</h4>
<p>Diperlukan sebelum proses color matching foreground ke background pada Bab 12.E.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan despill pada node yang sama sebelum keyer sehingga keyer kehilangan sinyal hijau yang dibutuhkan untuk menarik matte.</p>
</details>
<details open><summary><h3>E. Pencahayaan Studio, Jarak Subjek, dan Clean Plate</h3></summary>
<p><strong>Catatan:</strong> Menurunkan beban kerja compositing sejak di lokasi syuting melalui geometri ruang dan pencahayaan merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jarak aman subjek terhadap layar hijau serta toleransi keseragaman pencahayaan studio (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Jarak minimal subjek 2–3 meter dari layar untuk meredam spill; pencahayaan terpisah antara layar dan aktor; sudut rana 180 derajat untuk mengurangi motion blur berlebih; pengambilan clean plate kosong tanpa aktor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum kuadrat terbalik untuk intensitas pantulan cahaya layar ke subjek: I_2 / I_1 = (d_1 / d_2)^2. Memperbesar jarak d dari 1 m ke 3 m menurunkan intensitas pantulan menjadi 1/9 (11,1%) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ukur keseragaman layar dengan Waveform/false color (target variasi &lt;= 0,5 stop di seluruh bidang). 2) Jauhkan subjek minimal 2,5 m dari kain hijau. 3) Rekam 5 detik clean plate dengan kamera terkunci setelah aktor keluar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aktor berdiri pada jarak d_1 = 1,0 meter dari layar hijau lalu dimundurkan ke d_2 = 2,5 meter, rasio intensitas spill yang mengenai punggung aktor turun menjadi (1,0 / 2,5)^2 = 0,16 atau berkurang sebesar 84,0% (Okun et al., 2025). Latihan: Hitung persentase pengurangan intensitas pantulan bila jarak subjek dinaikkan dari 1,2 meter menjadi 3,0 meter.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada parameter teknis untuk keberhasilan keyer; tata artistik pencahayaan sinematografi penuh tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pengambilan shot proyek capstone green screen pada Bab 19.A.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan aktor tepat 0,5 meter menempel ke kain hijau berkerut sehingga bayangan tajam dan spill ekstrem merusak tepi rambut.</p>
</details>
</details>

<details open><summary><h2>Bab 12: Rotoscoping, Manipulasi Matte, dan Edge Integration</h2></summary>
<p><strong>Catatan:</strong> Membahas kurva rotoscoping, manajemen garbage/holdout/core matte, operasi morfologi tepi serta light wrap, match grain, dan integrasi warna.</p>
<details open><summary><h3>A. Kurva Bezier/B-Spline dan Strategi Keyframe Rotoscoping</h3></summary>
<p><strong>Catatan:</strong> Memisahkan objek bergerak secara manual pada adegan tanpa green screen atau saat keyer gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teknik pemecahan anggota tubuh dan strategi keyframe biner (divide-and-conquer) untuk meminimalkan jumlah keyframe (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Keunggulan kurva B-Spline (tidak ada handle sudut yang patah) vs Bezier; memecah bentuk kompleks menjadi bagian kaku (kepala, lengan atas, lengan bawah); strategi keyframe di titik ekstrem gerakan; estimasi waktu kerja.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan metode biner pada rentang N frame, iterasi titik tengah memeriksa frame awal, akhir, tengah (N/2), lalu seperempat (N/4, 3N/4). Estimasi waktu roto: T_jam = (N_frame dikali S_bentuk) / R_kecepatan (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Analisis gerakan dan tentukan titik ekstrem (pose puncak). 2) Buat spline terpisah untuk tiap segmen anatomis kaku. 3) Pasang keyframe di tengah-tengah rentang hanya bila kurva mulai meleset. 4) Sesuaikan motion blur sesuai shutter angle.</p>
<h4>Contoh &amp; latihan</h4>
<p>Shot berdurasi 4 detik pada 25 fps (100 frame) memiliki 12 segmen bentuk roto; bila rata-rata produktivitas compositor 60 bentuk-frame per jam, estimasi beban kerja adalah T_jam = (100 dikali 12) / 60 = 20,0 jam kerja (Brinkmann, 2008). Latihan: Hitung perkiraan jam kerja roto untuk shot 3 detik pada 24 fps dengan 8 segmen bentuk pada laju 48 bentuk-frame per jam.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rotoscoping manual terstruktur; segmentasi otomatis berbasis model AI dijelaskan sebagai percepatan awal yang tetap butuh QC tepi.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan interpolasi kurva dari Bab 4.D dan melengkapi keying Bab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar satu kurva raksasa melingkupi seluruh tubuh aktor dan memasang keyframe di setiap satu frame sehingga tepi matte bergetar.</p>
</details>
<details open><summary><h3>B. Garbage Matte, Holdout Matte, dan Core Matte</h3></summary>
<p><strong>Catatan:</strong> Memisahkan area buangan, pelindung objek foreground, dan inti padat subjek dalam satu pohon node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merakit operasi aljabar himpunan (union/max dan difference) untuk menggabungkan tiga jenis matte secara bersih (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Garbage matte (menghapus lampu, tiang, tepi studio di luar layar hijau); Holdout matte (memulihkan area kostum atau mata yang tidak sengaja bolong); Core matte (memastikan bagian dalam tubuh 100% opak alpha = 1).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kombinasi matte akhir: M_final = clamp(max(M_soft, M_core, M_holdout) dikali M_garbage, 0, 1), dengan seluruh nilai berada di [0, 1] (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan garbage matte kasar untuk membuang objek studio di luar layar hijau. 2) Gunakan soft matte khusus pada tepi rambut dan bahu. 3) Lapisi core matte sedikit lebih kecil di dalam siluet agar tubuh padat tanpa lubang transparan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada satu piksel di dalam bahu subjek, soft keyer memberi M_soft = 0,88, core matte memberi M_core = 1,00, holdout = 0,00, dan piksel berada di dalam garbage matte (M_garbage = 1,00); maka M_final = max(0,88; 1,00; 0,00) dikali 1,00 = 1,00 (Brinkmann, 2008). Latihan: Hitung M_final bila pada piksel latar luar lampu studio didapatkan M_soft = 0,45, M_core = 0,00, M_holdout = 0,00, dan M_garbage = 0,00.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perpaduan matte 2D dalam node graph compositing.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan logika operator Porter-Duff dari Bab 10.C dan keying Vlahos dari Bab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan satu node keyer menghilangkan tiang lampu di luar kain hijau sehingga kualitas tepi rambut subjek ikut tergerus.</p>
</details>
<details open><summary><h3>C. Erode, Dilate, Feather, dan Light Wrap</h3></summary>
<p><strong>Catatan:</strong> Menyempurnakan ketebalan tepi matte serta mensimulasikan pantulan cahaya latar yang memeluk siluet subjek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung efek operasi erosi/dilasi tepi dan intensitas cahaya bocor (light wrap) di perbatasan foreground-background (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Operasi morfologi erode (mempersempit matte untuk membuang garis hijau) vs dilate; feathering/blur halus; prinsip fisik light wrap (cahaya latar terang bocor melingkari tepi subjek melalui difraksi lensa).</p>
<h4>Definisi &amp; notasi</h4>
<p>Matte pita tepi untuk light wrap dibentuk dari selisih alfa asli M dan alfa ter-erosi r piksel M_e: M_edge = clamp(M - M_e, 0, 1). Warna komposit akhir ditambah kontribusi wrap: C_out = C_comp + k_w dikali M_edge dikali Blur(C_bg) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hindari erode berlebihan yang membuat jari tampak kurus atau kaku. 2) Buat light wrap hanya pada area latar yang lebih terang dari subjek. 3) Gunakan mode Screen/Add lembut dengan radius blur sesuai kekuatan cahaya latar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel tepi bahu memiliki M_edge = 0,60, latar belakang ter-blur bernilai Blur(C_bg) = 0,85, warna komposit awal C_comp = 0,30, dan kekuatan wrap k_w = 0,40; maka C_out = 0,30 + 0,40 dikali 0,60 dikali 0,85 = 0,30 + 0,204 = 0,504 (Brinkmann, 2008). Latihan: Hitung nilai C_out pada piksel tepi dengan C_comp = 0,22, M_edge = 0,50, Blur(C_bg) = 0,90, dan k_w = 0,25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup simulasi difraksi lensa fisik 3D berbasis kernel PSF terukur.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan normalisasi alpha Bab 10.B dan integrasi warna Bab 12.E.</p>
<h4>Kesalahan umum</h4>
<p>Memasang light wrap terlalu kuat pada latar belakang gelap sehingga subjek dikelilingi garis cahaya buatan yang tampak palsu.</p>
</details>
<details open><summary><h3>D. Match Grain dan Pemodelan Noise Sensor</h3></summary>
<p><strong>Catatan:</strong> Menyatukan tekstur noise antar-lapisan agar elemen grafis atau latar bersih tidak tampak seperti stiker tempelan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis simpangan baku noise per kanal RGB dan menyesuaikan profil grain pada elemen foreground/background (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Mengapa gambar digital murni atau hasil denoise tampak palsu; pengukuran deviasi standar noise di area rata (flat patch); perbedaan noise kanal R, G, dan B (biasanya biru paling berisik); penggunaan teknik degrain lalu regrain akhir.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika latar belakang memiliki simpangan baku noise sigma_bg dan elemen komposit sudah di-degrain (sigma = 0), penambahan noise Gaussian independen beramplitudo sigma_add menghasilkan total sigma_out = akar(sigma_cg^2 + sigma_add^2) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih area abu-abu atau langit rata pada plate utama untuk mengukur noise tiap kanal R, G, B. 2) Bersihkan noise sementara hanya untuk keperluan keying (degrain). 3) Terapkan grain baru yang identik di akhir compositing agar seluruh layer menyatu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Plate kamera memiliki noise kanal biru sigma_bg = 0,025 sedangkan elemen grafis CGI masih memiliki residu noise sigma_cg = 0,015; maka tambahan noise yang dibutuhkan agar setara adalah sigma_add = akar(0,025^2 - 0,015^2) = akar(0,000400) = 0,020 (Okun et al., 2025). Latihan: Hitung sigma_add yang diperlukan bila sigma_bg = 0,030 dan elemen latar memiliki sigma_cg = 0,018.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pencocokan tekstur grain 2D; algoritma restorasi arsip film fisik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menutup integrasi visual bersama light wrap Bab 12.C dan pencocokan warna Bab 12.E.</p>
<h4>Kesalahan umum</h4>
<p>Menempelkan elemen CGI super mulus di atas plate kamera ISO tinggi tanpa menambahkan grain sehingga langsung terlihat artifisial.</p>
</details>
<details open><summary><h3>E. Color Matching Foreground ke Background</h3></summary>
<p><strong>Catatan:</strong> Menyamakan titik hitam (black level), titik putih, arah cahaya, dan suhu warna agar komposit tampak difoto di lokasi yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penyesuaian lift/offset dan gain berbasis nilai black point serta white point latar belakang (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Aturan emas integrasi: black point subjek tidak boleh lebih gelap dari bayangan terjauh di latar; pencocokan saturasi sesuai kedalaman atmosfer; verifikasi kontras per kanal R, G, B secara terpisah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan linier rentang warna foreground dari [B_fg, W_fg] ke target latar [B_bg, W_bg]: C_match = B_bg + (C_fg - B_fg) dikali ((W_bg - B_bg) / (W_fg - B_fg)) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca nilai RGB piksel paling gelap pada bayangan latar (misal lewat pipet) lalu sejajarkan black point subjek. 2) Sesuaikan white point dengan sumber cahaya dominan adegan. 3) Tambahkan kabut/haze tipis bila subjek berada jauh dari kamera.</p>
<h4>Contoh &amp; latihan</h4>
<p>Foreground memiliki B_fg = 0,02 dan W_fg = 0,90 sementara bayangan jauh latar berada pada B_bg = 0,08 dan puncak W_bg = 0,84. Untuk piksel wajah C_fg = 0,46, hasilnya C_match = 0,08 + (0,46 - 0,02) dikali (0,76 / 0,88) = 0,08 + 0,38 = 0,460 (Brinkmann, 2008). Latihan: Hitung C_match untuk area jaket hitam C_fg = 0,05 menggunakan parameter black/white point yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pencocokan radiometrik 2D dasar; relighting berbasis normal map 3D berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pembacaan RGB Parade dari Bab 8.C dan melengkapi pipeline matting Bab 11–12.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan warna hitam baju subjek jatuh ke 0,00 pekat padahal bayangan atmosfer di latar belakang hanya sepekat 0,07.</p>
</details>
</details>

<details open><summary><h2>Bab 13: Motion Tracking, Stabilisasi, dan Planar Tracking</h2></summary>
<p><strong>Catatan:</strong> Membahas pelacakan titik 1/2-titik, stabilisasi 2D beserta faktor crop, homografi planar 3x3, corner pin, serta diagnosa drift dan oklusi.</p>
<details open><summary><h3>A. Point Tracking 1-Titik dan 2-Titik (Translasi, Rotasi, Skala)</h3></summary>
<p><strong>Catatan:</strong> Melacak fitur kontras tinggi di layar untuk menempelkan teks, logo, atau efek pada objek bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pergeseran translasi, sudut rotasi, dan faktor skala dari pergerakan dua titik pelacak (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Anatomi search box dan pattern box; 1-titik hanya melacak translasi (X, Y); 2-titik melacak translasi, rotasi, dan skala seragam; kriteria pemilihan fitur (sudut tajam, kontras tinggi, bebas pantulan).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua titik pelacak P_1 = (x_1, y_1) dan P_2 = (x_2, y_2), vektor penghubung v = (dx, dy) = (x_2 - x_1, y_2 - y_1). Panjang segmen L = akar(dx^2 + dy^2), sudut theta = atan2(dy, dx), sehingga skala s = L_t / L_0 dan rotasi delta_theta = theta_t - theta_0 (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih dua titik berjarak cukup jauh pada bidang kaku yang sama. 2) Sesuaikan search region dengan kecepatan gerak antar-frame. 3) Jalankan tracking lalu periksa kurva grafik posisi untuk mencari lonjakan galat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada frame awal, L_0 = 100,0 piksel dan theta_0 = 0,0 derajat. Pada frame t, P_1 = (200, 150) dan P_2 = (280, 210) sehingga dx = 80, dy = 60, L_t = akar(6400 + 3600) = 100,0 piksel (s = 1,00) dan theta_t = atan2(60, 80) = 36,87 derajat (Brinkmann, 2008). Latihan: Hitung faktor skala s dan sudut rotasi delta_theta bila P_1 = (100, 100) dan P_2 = (220, 190) terhadap posisi awal L_0 = 100,0 dan theta_0 = 0,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup camera solver 3D (matchmove) untuk rekonstruksi awan titik ruang tiga dimensi.</p>
<h4>Keterkaitan</h4>
<p>Mendasari stabilisasi 2D pada Bab 13.B dan menempelkan elemen grafis pada Bab 14.A.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan kotak pelacak pada objek bergerak yang melintas di depan latar belakang (titik persilangan semu) sehingga tracking langsung melenceng.</p>
</details>
<details open><summary><h3>B. Stabilisasi 2D dan Kompensasi Crop Factor</h3></summary>
<p><strong>Catatan:</strong> Meredam guncangan kamera genggam dengan menerapkan kebalikan gerak serta memperbesar bingkai guna menutup tepi hitam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase pembesaran (zoom/crop factor) minimum untuk menghilangkan celah kosong akibat stabilisasi translasi (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Prinsip invers transformasi; perataan kurva gerak (smoothing window) untuk mempertahankan panning disengaja; kompensasi zoom agar batas kosong hitam tertutup; konsekuensi penurunan ketajaman saat crop besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika frame beresolusi W kali H digeser maksimum sejauh |dx_max| horizontal dan |dy_max| vertikal selama proses stabilisasi, faktor pembesaran minimum adalah S_min = max(W / (W - 2|dx_max|), H / (H - 2|dy_max|)) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Analisis stabilisasi terlebih dahulu tanpa langsung menaikkan skala. 2) Periksa frame dengan pergeseran ekstrem. 3) Atur smoothing secukupnya agar gerakan tampak alami dan crop factor tetap rendah (idealnya &lt;= 1,10).</p>
<h4>Contoh &amp; latihan</h4>
<p>Video 1920 kali 1080 mengalami guncangan maksimum |dx_max| = 48 piksel dan |dy_max| = 27 piksel; maka rasio horizontal 1920 / (1920 - 96) = 1920 / 1824 = 1,0526 dan vertikal 1080 / (1080 - 54) = 1080 / 1026 = 1,0526, sehingga zoom minimum 105,3% (Okun et al., 2025). Latihan: Hitung zoom minimum S_min untuk frame 3840 kali 2160 dengan guncangan maksimum |dx_max| = 120 piksel dan |dy_max| = 90 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada stabilisasi 2D translasi/rotasi; koreksi distorsi rolling shutter tingkat baris CMOS dibahas ringkas pada diagnosa.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan batas resolusi rescale pada Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Memakai stabilisasi otomatis beragresivitas tinggi pada kamera dengan rolling shutter parah sehingga muncul efek gambar bergoyang seperti jeli (warp).</p>
</details>
<details open><summary><h3>C. Planar Tracking dan Matriks Homografi 3x3</h3></summary>
<p><strong>Catatan:</strong> Melacak keseluruhan bidang datar bertekstur (papan iklan, layar ponsel, dinding) melampaui keterbatasan titik tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan konsep derajat kebebasan (8 DoF) dan struktur matriks homografi planar 3 kali 3 untuk perspektif (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Keunggulan planar tracking terhadap oklusi parsial dan noise; empat derajat gerak (translasi, rotasi, skala, skew, perspektif); syarat minimal 4 pasangan titik non-kolinear; aplikasi pada Mocha/Fusion.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks homografi 3 kali 3 memetakan koordinat homogen p = [x, y, 1]^T ke p' = H p dengan H memiliki 9 elemen namun berskala bebas sehingga hanya 8 derajat kebebasan (DoF). Dibutuhkan minimal 4 titik karena 4 dikali 2 persamaan = 8 persamaan (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gambar area poligon menutupi bidang datar yang tidak terhalang objek bergerak lain. 2) Hindari menggabungkan dua bidang berbeda sudut (misal dinding dan lantai). 3) Periksa hasil menggunakan grid referensi planar (planar surface).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah bidang permukaan papan reklame tertutup sebagian oleh pejalan kaki pada 20% luas area dengan 100 titik fitur internal, masih tersisa 80 titik fitur valid (jauh di atas syarat minimum 4 titik) sehingga solusi homografi tetap stabil (Brinkmann, 2008). Latihan: Tentukan berapa tambahan persamaan yang tersedia sebagai redundansi anti-noise jika terdapat 12 pasangan titik korespondensi untuk menghitung matriks homografi 8 DoF.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup penurunan aljabar algoritma Direct Linear Transform (DLT) SVD secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penggerak utama penggantian layar pada Bab 13.D dan tracking mask pada Bab 9.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar spline planar tracking hingga meluber keluar sudut objek ke latar belakang jauh sehingga perspektif menjadi melintir.</p>
</details>
<details open><summary><h3>D. Corner Pin dan Teknik Screen Replacement</h3></summary>
<p><strong>Catatan:</strong> Menempelkan grafik antarmuka baru secara realistis di atas layar ponsel, televisi, atau papan reklame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan alur screen replacement lengkap dari tracking corner pin hingga pengembalian pantulan cahaya asli (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Pemetaan 4 sudut (Corner Pin); penambahan motion blur cocok dengan kamera; penciptaan ulang refleksi kaca layar (mode Screen/Add dari plate asli yang digelapkan); rotoscoping jari yang melintas di depan layar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata pergeseran galat posisi sudut (reprojection error) dari 4 sudut terlacak p_i terhadap titik ukur sebenarnya q_i adalah E_rms = akar((1/4) dikali jumlah(||p_i - q_i||^2)) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan planar track pada bingkai kaku layar dan ekspor data 4 sudut (Corner Pin). 2) Pastikan resolusi grafik pengganti sesuai rasio layar asli. 3) Lapisi pantulan layar asli menggunakan mode Screen dan tambahkan mask jari di lapisan teratas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Galat jarak 4 sudut hasil corner pin masing-masing adalah 0,4; 0,6; 0,5; dan 0,7 piksel; maka kuadrat rata-ratanya (0,16 + 0,36 + 0,25 + 0,49) / 4 = 0,315 sehingga E_rms = akar(0,315) = 0,56 piksel (sub-piksel, sangat tajam) (Okun et al., 2025). Latihan: Hitung nilai E_rms untuk galat 4 sudut sebesar 0,8; 1,2; 0,6; dan 1,0 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penggantian bidang datar 2D; permukaan melengkung tabung atau deformasi kain berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan planar tracking (Bab 13.C), mode Screen (Bab 10.D), dan roto jari (Bab 12.A).</p>
<h4>Kesalahan umum</h4>
<p>Menutup layar kaca ponsel dengan grafik padat tanpa mengembalikan refleksi cahaya ruangan sehingga layar tampak seperti kertas tempelan.</p>
</details>
<details open><summary><h3>E. Diagnosa Drift, Motion Blur, dan Oklusi Saat Tracking</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi penyebab umum kegagalan pelacakan otomatis serta prosedur pemulihannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosa sumber pergeseran (drift) pada kurva tracking dan memperbaiki lonjakan dengan interpolasi manual (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Akar masalah drift (pola berubah akibat pencahayaan, paralaks, motion blur, oklusi); teknik tracking maju lalu mundur dari frame paling jelas; penggunaan offset titik pelacak (offset tracking); penghalusan kurva kecepatan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akumulasi galat drift acak tiap frame dengan simpangan baku sigma_f selama N frame tumbuh sebagai sigma_tot = sigma_f dikali akar(N) (model random walk) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika objek akan tertutup sementara, hentikan tracking sebelum oklusi lalu aktifkan offset tracking pada fitur berjarak sama. 2) Untuk motion blur berat, turunkan ambang kecocokan pola atau kunci manual di frame paling tajam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila pelacak mengalami ketidakpastian posisi sigma_f = 0,25 piksel per frame selama N = 100 frame tanpa koreksi jangkar, akumulasi simpangan posisi mencapai sigma_tot = 0,25 dikali akar(100) = 2,50 piksel (sudah tampak melayang secara visual) (Brinkmann, 2008). Latihan: Hitung akumulasi sigma_tot untuk sigma_f = 0,15 piksel per frame pada shot 144 frame.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup perbaikan tracking berbasis sensor IMU giroskop eksternal kamera.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kontrol mutu stabilisasi Bab 13.B dan checklist QC Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan pelacak otomatis menebak posisi saat objek benar-benar tertutup orang lewat sehingga keyframe rusak permanen.</p>
</details>
</details>

<details open><summary><h2>Bab 14: Grafika Gerak 2D, Tipografi, dan Lower Thirds</h2></summary>
<p><strong>Catatan:</strong> Membahas transformasi matriks 2D, masking dan track matte, area aman judul/aksi, standar subtitle dan kecepatan baca CPS, serta template MOGRT/Macro.</p>
<details open><summary><h3>A. Hierarki Layer, Anchor Point, dan Transformasi Matriks 2D</h3></summary>
<p><strong>Catatan:</strong> Mengendalikan rotasi, skala, dan posisi elemen grafis menggunakan sistem koordinat bersarang (parenting).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung posisi akhir suatu titik menggunakan transformasi matriks 2D dengan pergeseran anchor point (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Urutan transformasi SRT (Scale, Rotate, Translate); fungsi anchor point sebagai pusat putar; parenting layer untuk animasi majemuk; menjaga teks tetap tajam melalui rasterisasi vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk merotasi titik P = (x, y) sebesar sudut theta terhadap anchor point A = (x_a, y_a): x' = x_a + (x - x_a) cos(theta) - (y - y_a) sin(theta) dan y' = y_a + (x - x_a) sin(theta) + (y - y_a) cos(theta) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pindahkan anchor point ke engsel atau pusat geometri objek sebelum menganimasikan skala/rotasi. 2) Hubungkan elemen teks ke shape latar belakang (parenting) agar dapat digeser bersama. 3) Gunakan kurva easing Bab 4.D.</p>
<h4>Contoh &amp; latihan</h4>
<p>Titik P = (150, 100) diputar 90 derajat berlawanan jarum jam terhadap anchor A = (100, 100) (cos 90 = 0, sin 90 = 1): x' = 100 + (50)(0) - (0)(1) = 100 dan y' = 100 + (50)(1) + (0)(0) = 150 (Brinkmann, 2008). Latihan: Hitung posisi akhir titik P = (200, 120) jika diputar 90 derajat terhadap anchor point A = (160, 120).</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada transformasi 2D afin; matriks proyeksi 3D kamera berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kurva keyframe Bezier pada Bab 4.D dan membantu pembuatan lower thirds Bab 14.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah ukuran lapisan grafis tanpa menempatkan anchor point di tengah sehingga teks membesar sambil bergeser menjauhi garis tepi.</p>
</details>
<details open><summary><h3>B. Masking Bentuk dan Track Matte (Alpha vs Luma Matte)</h3></summary>
<p><strong>Catatan:</strong> Memunculkan teks dari garis tak terlihat atau mengisi tipografi dengan rekaman video.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih dan menerapkan Alpha Matte serta Luma Matte untuk keperluan animasi grafika gerak (Porter &amp; Duff, 1984).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan Alpha Matte (memakai transparansi layer mask) vs Luma Matte (memakai kecerahan hitam-putih layer mask); mode Inverted Matte; animasi reveal teks dari balik bidang bentuk; efisiensi layer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada Luma Matte, bobot keluaran di tiap piksel ditentukan oleh luminansi mask M_L di [0, 1] sehingga C_out = M_L dikali C_fill; pada Inverted Alpha Matte digunakan M_inv = 1 - alpha_mask (Porter &amp; Duff, 1984).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Letakkan shape persegi panjang tepat di samping atau di bawah posisi akhir teks. 2) Atur teks menggunakan Alpha Matte mengacu ke shape tersebut. 3) Animasikan teks meluncur masuk ke dalam area matte untuk efek muncul bersih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Teks berwarna putih penuh (C_fill = 1,00) diisi tekstur video bergradien dengan Luma Matte bernilai M_L = 0,35 pada bagian atas dan M_L = 0,90 pada bagian bawah; maka nilai keluaran atas adalah 0,35 dan bawah 0,90 (Porter &amp; Duff, 1984). Latihan: Hitung keluaran C_out jika mask berupa Inverted Alpha dengan alpha_mask = 0,72 diterapkan pada C_fill = 0,80.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada masking 2D NLE; rotoscoping organik multi-frame dibahas pada Bab 12.A.</p>
<h4>Keterkaitan</h4>
<p>Aplikasi langsung dari operator In/Out Porter-Duff pada Bab 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggerakkan teks dan shape secara bersamaan padahal seharusnya shape diam sebagai bingkai batas reveal.</p>
</details>
<details open><summary><h3>C. Lower Thirds, Title Safe, dan Action Safe Margin</h3></summary>
<p><strong>Catatan:</strong> Menjaga keterbacaan identitas narasumber dan mencegah teks terpotong di berbagai layar perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung batas koordinat piksel area aman judul (Title Safe 80%) dan area aman aksi (Action Safe 90%) (SMPTE ST 12-1, 2014).</p>
<h4>Poin bahasan</h4>
<p>Sejarah overscan televisi tabung hingga batas antarmuka TikTok/Reels; standar Action Safe (90% frame, margin 5% per sisi) dan Title Safe (80% frame, margin 10% per sisi); durasi tampil ideal lower thirds (4–6 detik); hierarki tipografi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk frame beresolusi W kali H, margin horizontal Title Safe (10% tiap sisi) adalah m_x = 0,10 W dan margin vertikal adalah m_y = 0,10 H; rentang koordinat X aman berada di [0,10 W, 0,90 W] (SMPTE ST 12-1, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nyalakan panduan Safe Margins pada jendela preview NLE. 2) Pastikan seluruh teks lower thirds berada di dalam kotak Title Safe 80%. 3) Beri kontras tinggi antara teks dan latar (misal kotak bayangan atau opacity bar 70%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada resolusi 1920 kali 1080, margin Title Safe kiri-kanan sebesar m_x = 0,10 dikali 1920 = 192 piksel dan atas-bawah m_y = 0,10 dikali 1080 = 108 piksel; sehingga lebar efektif area teks aman adalah 1920 - 384 = 1.536 piksel (SMPTE ST 12-1, 2014). Latihan: Hitung margin Action Safe (5% per sisi) dan dimensi area aman aksi dalam piksel untuk video 3840 kali 2160.</p>
<h4>Batas Cakupan</h4>
<p>Pedoman overlay antarmuka platform media sosial (UI safe zone vertikal 9:16) dirinci lebih lanjut pada Bab 17.B.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan distribusi iklan multi-rasio Bab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan nomor telepon atau nama narasumber terlalu menempel ke sudut bawah sehingga tertutup progress bar atau ikon aplikasi.</p>
</details>
<details open><summary><h3>D. Subtitle SRT/WebVTT dan Kecepatan Baca (CPS)</h3></summary>
<p><strong>Catatan:</strong> Menyusun takarir aksesibel yang nyaman dibaca mata tanpa tertinggal oleh alur dialog.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung Characters Per Second (CPS) dan batas baris maksimum pada format subtitle SRT dan WebVTT (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Struktur blok waktu file SRT vs WebVTT; batas aman kecepatan baca 17–20 CPS (dewasa) dan maksimal 42 karakter per baris (2 baris); penempatan pemenggalan kalimat berdasarkan jeda sintaksis alami.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan baca subtitle: CPS = N_karakter / (t_out - t_in), dengan N_karakter mencakup huruf, spasi, dan tanda baca (Dancyger, 2026). Syarat ideal umum adalah CPS &lt;= 20 karakter/detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Transkripsikan dialog lengkap dan bagi menjadi frasa bermakna (maks 2 baris). 2) Verifikasi nilai CPS tidak melampaui 20. 3) Hindari memisahkan artikel atau preposisi di akhir baris pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Baris subtitle berisi 54 karakter (termasuk spasi) dan ditampilkan selama 3,0 detik; nilai CPS = 54 / 3,0 = 18,0 karakter/detik sehingga masih nyaman dibaca (Dancyger, 2026). Latihan: Sebuah kalimat sepanjang 84 karakter harus ditampilkan dengan batas CPS maksimum 20; hitung durasi tayang minimum yang diperlukan dalam detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada format teks berwaktu SRT/WebVTT; styling animasi karaoke kata-per-kata ala konten pendek dibahas di Bab 17.C.</p>
<h4>Keterkaitan</h4>
<p>Mendukung standar aksesibilitas platform YouTube (Bab 17.C) dan OTT Indonesia (Bab 18.A).</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan satu paragraf panjang berdurasi 2 detik ke dalam satu blok subtitle sehingga penonton tidak sempat membaca sambil menonton gambar.</p>
</details>
<details open><summary><h3>E. Ekspor Template Motion Graphics (MOGRT dan Fusion Macro)</h3></summary>
<p><strong>Catatan:</strong> Membungkus elemen desain berulang menjadi template yang dapat diubah teksnya secara cepat oleh editor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang parameter kontrol eksternal pada template MOGRT/Fusion Macro untuk menjaga konsistensi merek (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan properti yang diekspos (teks nama, jabatan, warna aksen, slider durasi); fitur responsive design time (intro/outro terkunci saat klip ditarik); efisiensi waktu produksi serial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu pembuatan N grafis lower thirds dengan waktu manual t_man dan waktu pakai template t_tpl (termasuk biaya awal pembuatan t_setup): H_hemat = N dikali t_man - (t_setup + N dikali t_tpl) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Rancang satu master lower third yang fleksibel untuk nama pendek maupun panjang. 2) Ekspor sebagai MOGRT (ekosistem Adobe) atau Macro (DaVinci Resolve). 3) Kunci zona animasi masuk/keluar agar durasi mudah ditarik di timeline.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembuatan manual butuh t_man = 15 menit/grafis, pembuatan template butuh t_setup = 60 menit, dan pengisian template butuh t_tpl = 2 menit. Untuk N = 20 grafis, penghematan waktu H_hemat = 20(15) - (60 + 20(2)) = 300 - 100 = 200 menit (3,33 jam) (Okun et al., 2025). Latihan: Hitung titik impas (jumlah grafis N minimum agar template mulai menghemat waktu) untuk parameter t_man = 12, t_setup = 45, dan t_tpl = 3 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman skrip Expression JavaScript atau Lua tingkat lanjut di dalam template.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan produktivitas agensi iklan dan produksi serial lokal pada Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Tidak membatasi kotak pembungkus teks pada template sehingga nama narasumber yang panjang meluber keluar layar.</p>
</details>
</details>

<details open><summary><h2>Bab 15: Perbandingan Perangkat Lunak: Premiere Pro, DaVinci Resolve, dan Vegas Pro</h2></summary>
<p><strong>Catatan:</strong> Membandingkan arsitektur layer-based vs node-based, karakteristik Premiere Pro, Resolve, dan Vegas Pro, serta protokol pertukaran timeline.</p>
<details open><summary><h3>A. Arsitektur Layer-Based vs Node-Based dalam Compositing dan Grading</h3></summary>
<p><strong>Catatan:</strong> Memahami dua paradigma pemrosesan visual yang menentukan fleksibilitas alur kerja kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kompleksitas penelusuran alur data serta kemampuan percabangan antara model tumpukan layer dan graf node (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Representasi tumpukan vertikal (After Effects/Premiere) vs graf berarah asiklik/DAG (Resolve/Fusion/Nuke); kemudahan penggunaan ulang cabang node (branching); visualisasi jalur premultiply/mask yang transparan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika satu sumber gambar diolah menjadi k variasi cabang yang saling berbagi praproses bersama, model layer sering membutuhkan duplikasi sumber sebanyak k kali, sedangkan model node cukup menyimpan 1 simpul induk dengan k garis keluaran (rasio reduksi sumber 1 : k) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan arsitektur layer-based untuk animasi grafika gerak linier cepat dan proyek sederhana. 2) Gunakan arsitektur node-based untuk color grading bertingkat, keying kompleks, dan komposit multi-cabang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah shot green screen memakai 1 plate asli untuk 4 keperluan paralel (core key, soft hair key, despill, dan tracking); di model layer dibutuhkan 4 duplikasi track (beban referensi 4x), sedangkan di model node cukup 1 node MediaIn bercabang ke 4 node (Brinkmann, 2008). Latihan: Bandingkan jumlah duplikasi node sumber untuk 1 plate yang digunakan oleh 6 operasi paralel pada kedua paradigma dan jelaskan dampaknya saat mengganti file sumber.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada paradigma arsitektur perangkat lunak; tidak membahas antarmuka spesifik versi terbaru setiap vendor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar evaluasi perbandingan tiga perangkat lunak utama pada Bab 15.B–D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sistem node lebih sulit tanpa mencoba memetakannya sebagai diagram alir kiri-ke-kanan yang jelas.</p>
</details>
<details open><summary><h3>B. Karakteristik dan Ekosistem Adobe Premiere Pro</h3></summary>
<p><strong>Catatan:</strong> Menilai kelebihan, batasan, dan peran Premiere Pro dalam alur kerja agensi dan kolaborasi lintas aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kesesuaian Adobe Premiere Pro untuk proyek editorial, motion graphics, dan kolaborasi tim (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Integrasi native Dynamic Link dengan After Effects, Audition, dan Photoshop; kelengkapan template MOGRT; ekosistem plugin pihak ketiga luas; keterbatasan color grading node dibanding Resolve; skema lisensi langganan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Evaluasi kecocokan perangkat lunak dapat memakai skor berbobot S = jumlah(w_i dikali n_i) pada dimensi stabilitas, kolaborasi ekosistem, kecepatan edit, grading, dan biaya total (TCO) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Manfaatkan Productions panel untuk tim editorial multi-editor. 2) Hindari menumpuk terlalu banyak Dynamic Link berat tanpa render-and-replace. 3) Gunakan ekspor XML ke Resolve jika color grading membutuhkan kontrol node penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam evaluasi proyek agensi dengan bobot (ekosistem 0,30; kecepatan edit 0,25; VFX/MOGRT 0,20; grading 0,15; biaya 0,10), bila Premiere Pro mendapat skor (9; 8; 9; 7; 6), maka S = 2,70 + 2,00 + 1,80 + 1,05 + 0,60 = 8,15 (Okun et al., 2025). Latihan: Hitung skor total Premiere Pro untuk proyek film independen jika bobot biaya diubah menjadi 0,30 dan ekosistem menjadi 0,10 dengan skor kriteria tetap.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi bersifat teknis dan arsitektural, bukan iklan komersial atau ulasan harga promosi musiman.</p>
<h4>Keterkaitan</h4>
<p>Dibandingkan langsung dengan DaVinci Resolve (Bab 15.C) dan VEGAS Pro (Bab 15.D).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan Dynamic Link langsung dari 20 komposisi After Effects berat sekaligus di timeline hingga memicu penurunan performa playback drastis.</p>
</details>
<details open><summary><h3>C. Karakteristik dan Pipeline Terintegrasi DaVinci Resolve</h3></summary>
<p><strong>Catatan:</strong> Mengkaji keunggulan all-in-one Cut, Edit, Fusion, Color, Fairlight, dan Deliver dalam satu basis data proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi efisiensi pipeline terintegrasi DaVinci Resolve untuk color grading, compositing node Fusion, dan editing (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Keunggulan node-based color grading &amp; ACES native; halaman Fusion untuk compositing/keying; audio Fairlight; kolaborasi basis data PostgreSQL; kurva belajar dan kebutuhan GPU VRAM besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu konversi file roundtrip per revisi proyek: bila ekspor-impor XML/conform membutuhkan t_rt menit dan terjadi R siklus revisi, waktu terhemat adalah T_hemat = R dikali t_rt (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan halaman Cut untuk perakitan cepat dan Edit untuk pemangkasan presisi. 2) Pindah ke Fusion tanpa merender intermediate file untuk shot green screen. 3) Lakukan grading akhir pada Color dengan Color Management aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu iklan memiliki R = 5 siklus revisi antara editor dan colorist; bila roundtrip XML antar-aplikasi rata-rata menghabiskan t_rt = 22 menit per siklus, maka bekerja di satu proyek Resolve menghemat T_hemat = 5 dikali 22 = 110 menit (1 jam 50 menit) (Van Hurkman, 2014). Latihan: Hitung penghematan waktu selama 12 proyek tahunan jika tiap proyek mengalami 4 siklus revisi dengan waktu roundtrip 18 menit.</p>
<h4>Batas Cakupan</h4>
<p>Menyebutkan perbedaan konseptual versi gratis vs Studio secara umum tanpa mencantumkan harga lisensi berubah-ubah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman node-based Bab 15.A dan pipeline ACES Bab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan ratusan node denoising dan efek Fusion pada GPU VRAM kecil (misal 4 GB) sehingga software mengalami crash saat ekspor.</p>
</details>
<details open><summary><h3>D. Karakteristik dan Alur Kerja Cepat VEGAS Pro</h3></summary>
<p><strong>Catatan:</strong> Menilai efisiensi penyuntingan berbasis track-event yang populer pada produksi konten cepat dan ekosistem Windows.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi skenario terbaik serta batasan ekosistem VEGAS Pro untuk video editing cepat (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Antarmuka geser-dan-campur (crossfade otomatis saat klip tumpang tindih); alur audio/video sangat intuitif; efisiensi sumber daya perangkat menengah; keterbatasan dukungan pipeline Hollywood (ACES/EXR kompleks) dibanding Resolve.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu pembuatan crossfade tumpang tindih N buah transisi pada antarmuka otomatis (t_auto) dibandingkan manual (t_man): efisiensi rasio r_e = t_man / t_auto (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan fitur overlap-to-crossfade untuk mempercepat perakitan wawancara atau dokumentasi acara. 2) Pisahkan proyek finishing berat melalui ekspor intermediate ProRes/DNxHR bila akan dilanjutkan di aplikasi lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada perakitan video dokumenter 40 transisi, penarikan manual butuh t_man = 8 detik per transisi (total 320 detik), sedangkan fitur overlap otomatis hanya t_auto = 2 detik (total 80 detik), sehingga rasio efisiensi r_e = 320 / 80 = 4,0x lebih cepat (Dancyger, 2026). Latihan: Hitung waktu yang dihemat untuk video dengan 75 transisi menggunakan parameter t_man = 6 detik dan t_auto = 1,5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada posisi teknis alur kerja Windows; tidak membahas ulasan antarmuka plugin pihak ketiga secara spesifik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemetaan tiga perangkat lunak inti pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan proyek format native tertutup VEGAS saat harus berkolaborasi langsung dengan rumah pascaproduksi lintas sistem operasi (macOS/Linux).</p>
</details>
<details open><summary><h3>E. Pertukaran Timeline: XML, AAF, EDL, dan OpenTimelineIO</h3></summary>
<p><strong>Catatan:</strong> Menjamin struktur potongan timeline berpindah utuh antar-perangkat lunak editing, color, dan audio.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih format pertukaran timeline yang tepat serta meminimalkan elemen yang hilang saat proses conform (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>EDL CMX 3600 (sangat dasar, satu track video); FCPXML/XML (memuat banyak track &amp; transisi dasar); AAF (standar penyerahan timeline audio + handle ke Pro Tools/Fairlight); OpenTimelineIO (OTIO, standar pertukaran modern berbasis JSON).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat keberhasilan conform otomatis: p_ok = (N_cocok / N_total) dikali 100%, dengan N_cocok jumlah klip yang langsung terhubung benar dan N_total jumlah klip pada timeline referensi (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sederhanakan timeline (flatten video ke 1–2 track, matikan efek non-esensial, render grafik). 2) Ekspor XML untuk color grading dan AAF (plus handle 48 frame) untuk audio. 3) Sertakan video referensi ber-timecode terbakar (BITC) sebagai acuan visual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Timeline film memuat N_total = 420 klip; pasca-impor XML di Resolve, 411 klip langsung terhubung akurat dan 9 klip gagal karena efek speed ramp kompleks, sehingga p_ok = (411 / 420) dikali 100% = 97,86% (9 klip disinkronkan manual memakai video BITC) (Okun et al., 2025). Latihan: Hitung persentase conform dan jumlah klip yang perlu dicek manual jika 94,5% dari 600 klip berhasil terhubung otomatis.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup penulisan parser kode Python khusus untuk OpenTimelineIO.</p>
<h4>Keterkaitan</h4>
<p>Menjadi protokol serah terima antar-peran (Bab 1.E) dan penyelesaian offline-online (Bab 1.B).</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor file XML dengan nama klip duplikat (misal 'C0001.MP4' dari beberapa kartu kamera berbeda) sehingga Conform mengaitkan gambar ke hari syuting yang salah.</p>
</details>
</details>

<details open><summary><h2>Bab 16: Optimasi Kinerja, Render Cache, dan Troubleshooting</h2></summary>
<p><strong>Catatan:</strong> Membahas identifikasi bottleneck perangkat keras, manajemen render cache dan scratch disk, estimasi waktu render, perbaikan artefak, serta audit QC pra-ekspor.</p>
<details open><summary><h3>A. Identifikasi Bottleneck CPU, GPU VRAM, RAM, dan I/O NVMe</h3></summary>
<p><strong>Catatan:</strong> Menemukan komponen penghambat utama ketika playback timeline tersendat atau render melambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis pemanfaatan CPU, GPU, RAM, dan laju baca disk untuk menetapkan prioritas upgrade atau optimasi proyek (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Gejala bottleneck CPU (decoding kodek H.264/HEVC tanpa akselerasi perangkat keras); bottleneck GPU VRAM (grading 4K, denoise, Fusion crash); bottleneck I/O (multicam bitrate tinggi); beban RAM pada caching.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu eksekusi frame tunggal pada pipeline berurutan dibatasi oleh tahap paling lambat (teori rantai bottleneck): T_frame = max(T_io, T_decode_cpu, T_fx_gpu, T_encode) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pantau Task Manager atau Activity Monitor saat memutar segmen paling berat. 2) Identifikasi komponen yang menyentuh 95–100%. 3) Turunkan resolusi playback ke 1/2 atau buat proxy/render cache sesuai komponen penghambat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat memutar timeline 4K ber-denoise, tercatat T_io = 6 ms, T_decode_cpu = 12 ms, T_fx_gpu = 55 ms, dan T_encode = 8 ms; laju playback maksimum adalah 1.000 / 55 = 18,18 fps (gagal mencapai 25 fps karena GPU bottleneck) (Okun et al., 2025). Latihan: Hitung laju playback maksimum (fps) dan tentukan komponen penghambat utama bila T_io = 48 ms, T_decode_cpu = 18 ms, T_fx_gpu = 22 ms, dan T_encode = 10 ms.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnosa beban perangkat lunak NLE; tidak membahas overclocking hardware atau spesifikasi motherboard.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan analisis bandwidth I/O proxy pada Bab 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Menambah kapasitas RAM sementara penyebab tersendatnya timeline adalah GPU VRAM yang penuh saat menjalankan temporal noise reduction.</p>
</details>
<details open><summary><h3>B. Smart Rendering, Render Cache, dan Manajemen Scratch Disk</h3></summary>
<p><strong>Catatan:</strong> Menghindari perhitungan ulang frame yang tidak berubah dengan memanfaatkan cache berkecepatan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kapasitas cache sementara yang dibutuhkan untuk proyek beresolusi HD hingga 4K pada NVMe scratch disk (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan cache warna/efek (user/smart cache) vs file hasil render-and-replace; penempatan scratch disk terpisah dari OS drive; jadwal pembersihan cache proyek lama untuk menjaga performa SSD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk durasi segmen efek T_cache detik pada F fps dan ukuran per frame S_frame MB (kodek intermediate), kapasitas cache S_total = T_cache dikali F dikali S_frame / 1.024 GB (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Arahkan lokasi render cache ke SSD NVMe khusus. 2) Pilih format cache yang seimbang (ProRes Proxy/DNxHR LB saat offline, 422 HQ saat online). 3) Bersihkan cache proyek yang sudah berstatus arsip.</p>
<h4>Contoh &amp; latihan</h4>
<p>Segmen VFX berdurasi T_cache = 120 detik pada F = 25 fps (3.000 frame) disimpan dalam cache 1080p dengan S_frame = 6,5 MB/frame; kebutuhan ruang cache adalah S_total = (3.000 dikali 6,5) / 1.024 = 19,04 GB (Brinkmann, 2008). Latihan: Hitung ukuran render cache dalam GB untuk segmen 90 detik pada 30 fps dengan ukuran cache 4K sebesar 18,0 MB/frame.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup konfigurasi RAID hardware tingkat server studio.</p>
<h4>Keterkaitan</h4>
<p>Mendukung efisiensi nested sequence pada Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan render cache menumpuk di partisi sistem C: hingga ruang kosong di bawah 5% sehingga kecepatan tulis SSD turun drastis.</p>
</details>
<details open><summary><h3>C. Perhitungan Waktu Render dan Percepatan Multi-Node</h3></summary>
<p><strong>Catatan:</strong> Memperkirakan jadwal pengiriman ekspor akhir dan mengevaluasi kelayakan pemecahan render ke beberapa komputer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung estimasi waktu render total serta percepatan (speedup) memakai hukum Amdahl pada render multi-komputer (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Faktor penentu durasi render (kompleksitas node, noise reduction, motion blur, resolusi); render sequence gambar (EXR/PNG) untuk keamanan terhadap crash; batas percepatan akibat proses serial (encoding/audio mix).</p>
<h4>Definisi &amp; notasi</h4>
<p>Total waktu render N_frame dengan laju r_render detik/frame adalah T_tot = (N_frame dikali r_render) / 60 menit. Percepatan paralel (Hukum Amdahl) untuk porsi paralel P pada M node adalah S = 1 / ((1 - P) + P / M) (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan uji render sampel 50 frame paling berat untuk mengukur r_render nyata. 2) Gunakan urutan gambar EXR bila shot rentan gagal di tengah jalan. 3) Tambahkan cadangan waktu 25% untuk potensi perbaikan QC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Shot berdurasi 20 detik pada 25 fps (N_frame = 500 frame) membutuhkan r_render = 4,8 detik/frame; total waktu tunggal T_tot = (500 dikali 4,8) / 60 = 40,0 menit. Bila P = 0,80 dijalankan pada M = 4 mesin, percepatan S = 1 / (0,20 + 0,80 / 4) = 2,50x sehingga waktu turun menjadi 16,0 menit (Okun et al., 2025). Latihan: Hitung waktu render tunggal untuk 900 frame pada 3,2 detik/frame dan waktu paralel dengan P = 0,90 pada M = 5 node.</p>
<h4>Batas Cakupan</h4>
<p>Model Amdahl mengabaikan jeda transfer jaringan antar-node untuk skala studi kasus sederhana.</p>
<h4>Keterkaitan</h4>
<p>Digunakan untuk menyusun jadwal proyek komersial dan film Indonesia pada Bab 18.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor shot VFX berat langsung ke satu berkas MP4 sehingga satu kali crash di frame 98% memaksa mengulang render dari awal.</p>
</details>
<details open><summary><h3>D. Diagnosa Artefak: Flash Frame, Banding, dan Audio Pop</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi cacat teknis tersembunyi yang sering lolos dari pemeriksaan terburu-buru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosa akar penyebab serta langkah perbaikan untuk flash frame, duplikasi frame, macroblocking, dan audio pop (Van Hurkman, 2014).</p>
<h4>Poin bahasan</h4>
<p>Flash frame (celah 1 frame hitam antar-klip atau salah titik potong transisi); duplicate/freeze frame; artefak deinterlace (combing); audio pop akibat pemotongan tidak di titik zero-crossing.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada laju F = 25 fps, satu flash frame hanya berlangsung t = 1 / 25 = 0,040 detik (40 ms); pada 50 fps hanya 20 ms sehingga mudah terlewat saat preview sambil sibuk tanpa pemeriksaan frame-demi-frame di titik cut (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lompati setiap titik edit menggunakan tombol Next Edit sambil memeriksa layar penuh. 2) Pasang crossfade audio pendek (2–4 frame) pada setiap sambungan dialog tanpa room tone. 3) Verifikasi tidak ada frame hitam di akhir timeline.</p>
<h4>Contoh &amp; latihan</h4>
<p>Video berdurasi 3 menit memiliki 90 titik cut; jika pemeriksaan teliti frame-demi-frame memakan 4 detik per titik cut, total waktu audit adalah 90 dikali 4 = 360 detik (6,0 menit) untuk mencegah biaya revisi dan ekspor ulang puluhan menit (Van Hurkman, 2014). Latihan: Hitung durasi satu flash frame dalam milidetik pada proyek 24 fps dan 60 fps, serta waktu audit untuk 135 titik cut pada kecepatan 3 detik/cut.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada artefak editorial/pascaproduksi; artefak kuantisasi kodek tingkat bit dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pencegahan audio klik Bab 3.B dan banding kedalaman bit Bab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengecek video hasil ekspor dengan menggeser playhead cepat (scrubbing) sehingga flash frame 40 ms lolos ke klien.</p>
</details>
<details open><summary><h3>E. Daftar Periksa Audit Quality Control (QC) Pra-Ekspor</h3></summary>
<p><strong>Catatan:</strong> Standarisasi pemeriksaan akhir menyeluruh sebelum master diserahkan kepada klien atau platform tayang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun daftar periksa QC teknis dan kreatif berbasis skor kelulusan sebelum pengiriman file akhir (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Verifikasi video (resolusi, laju bingkai, PAR, gamut/legal luma, tidak ada offline media); verifikasi audio (LUFS, True Peak, sinkronisasi bibir, tidak ada pop/clipping); verifikasi teks (ejaan nama, CPS subtitle, safe margin).</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor kelayakan QC: Q = (N_lulus / N_item) dikali 100%, dengan syarat mutlak zero critical failure (0 flash frame, 0 media offline, 0 salah eja nama klien) agar status berbunyi Siap Kirim (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Putar file hasil ekspor final dari awal hingga akhir (bukan timeline NLE) pada pemutar referensi. 2) Tandai seluruh item checklist teknis dan naratif. 3) Simpan log laporan QC bersama berkas master arsip.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek iklan melewati 25 butir QC wajib; ditemukan 2 butir minor belum terpenuhi (catatan penamaan file dan batas CPS 21 pada satu blok subtitle) sehingga Q = (23 / 25) dikali 100% = 92,0% dan harus diperbaiki menjadi 100% sebelum pengiriman (Okun et al., 2025). Latihan: Susun contoh bobot 10 butir QC kritis untuk iklan 30 detik dan hitung skor akhir bila 1 butir audio True Peak gagal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada QC internal studio pascaproduksi; sertifikasi laboratorium QC formal seperti Netflix Post Technology Alliance disinggung sebagai rujukan.</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar mutu dari Bab 2 hingga Bab 16 sebelum masuk ke aplikasi industri Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap proyek selesai begitu progress bar render mencapai 100% tanpa menonton ulang berkas hasil ekspor.</p>
</details>
</details>

<details open><summary><h2>Bab 17: Aplikasi Industri: Film, Iklan Komersial, dan YouTube</h2></summary>
<p><strong>Catatan:</strong> Membahas alur pengiriman film bioskop (DCP), adaptasi multi-rasio iklan komersial, optimasi retensi dan loudness YouTube, manajemen versi, dan arsip master.</p>
<details open><summary><h3>A. Alur Film Bioskop: Picture Lock, DCP, dan Standar DCI</h3></summary>
<p><strong>Catatan:</strong> Prosedur finishing pascaproduksi menuju paket penayangan resmi bioskop digital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan komponen paket DCP (Digital Cinema Package) serta menghitung kebutuhan ruang penyimpanan film panjang (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Signifikansi picture lock; struktur folder DCP (JPEG2000 XYZ 12-bit, audio PCM 24-bit 48 kHz, file XML CPL/PKL/ASSETMAP); resolusi DCI 2K (2048 kali 1080) dan 4K (4096 kali 2160); batas bitrate maksimum DCI 250 Mbps.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran maksimum paket video DCP berdurasi T menit dengan bitrate rata-rata B Mbps adalah S_GB = (B dikali T dikali 60) / 8.000 GB (basis desimal), belum termasuk kanal audio PCM tidak terkompresi (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Konversi ruang warna dari Rec. 709 atau P3 ke CIE XYZ 12-bit. 2) Verifikasi laju bingkai tepat 24,00 fps. 3) Buat paket DCP tak terenkripsi untuk uji layar bioskop sebelum penguncian KDM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Film panjang berdurasi T = 100 menit dienkode ke DCP dengan bitrate video rata-rata B = 160 Mbps; ukuran video saja mencapai S_GB = (160 dikali 100 dikali 60) / 8.000 = 120,0 GB (Okun et al., 2025). Latihan: Hitung ukuran video DCP dalam GB untuk film pendek berdurasi 18 menit pada bitrate 125 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup manajemen kunci kriptografi KDM (Key Delivery Message) tingkat distributor teater.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan ruang warna DCI-P3 (Bab 7.A) dan kontrak picture lock (Bab 1.B).</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor DCP langsung pada 23,976 fps alih-alih 24,00 fps sehingga ditolak server proyektor bioskop.</p>
</details>
<details open><summary><h3>B. Iklan Komersial: Adaptasi Multi-Rasio (16:9, 9:16, dan 1:1)</h3></summary>
<p><strong>Catatan:</strong> Mengemas ulang satu kampanye video induk menjadi berbagai ukuran layar secara efisien tanpa memotong subjek utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung area potongan (crop) dan rasio kehilangan bidang pandang saat mengonversi master 16:9 ke 9:16 vertikal dan 1:1 persegi (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Strategi shooting open-gate atau penandaan guide vertikal di monitor kamera; penggunaan Auto Reframe berbasis pelacakan subjek; penyesuaian ukuran tipografi serta zona aman UI TikTok/Reels/Shorts.</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat frame 16:9 beresolusi W kali H di-crop vertikal penuh menjadi 9:16 tanpa letterbox, lebar yang dipertahankan adalah W_crop = H dikali (9 / 16). Fraksi area horizontal yang terbuang adalah p_loss = (1 - W_crop / W) dikali 100% (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Siapkan master horizontal 16:9 lengkap dengan clean feed tanpa teks. 2) Duplikasi sequence ke rasio 9:16 dan 1:1, lalu lakukan reframing per shot agar mata subjek selalu seimbang. 3) Tempatkan ulang logo dan call-to-action di luar area ikon aplikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Frame master 16:9 berukuran 3840 kali 2160 di-crop ke 9:16 (tinggi tetap 2160); lebar tersisa W_crop = 2160 dikali (9 / 16) = 1.215 piksel, sehingga bidang horizontal yang terbuang mencapai p_loss = (1 - 1.215 / 3840) dikali 100% = 68,36% (Dancyger, 2026). Latihan: Hitung lebar tersisa dan persentase area yang terbuang bila frame 1920 kali 1080 (16:9) di-crop menjadi rasio persegi 1:1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada geometri reframing dan safe zone; strategi pembelian media periklanan digital berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan perhitungan rasio aspek Bab 6.D dan Title Safe Bab 14.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah rasio sequence 16:9 menjadi 9:16 secara otomatis tanpa meninjau shot berdua sehingga salah satu narasumber terpotong keluar layar.</p>
</details>
<details open><summary><h3>C. Konten YouTube: Retensi, Hook 3 Detik, dan Loudness -14 LUFS</h3></summary>
<p><strong>Catatan:</strong> Menyelaraskan ritme penyuntingan dan standar teknis audio-visual untuk mengoptimalkan keterlibatan penonton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kurva retensi penonton dan menyesuaikan ritme cut, teks pembuka, serta target loudness platform YouTube (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Struktur hook 3–15 detik pertama (janji visual jelas, minimal intro logo panjang); pola pattern interrupt setiap 15–30 detik; pengoptimalan subtitle interaktif; target audio -14 LUFS dengan True Peak -1,0 dBTP; penandaan chapter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase penurunan penonton awal (drop-off rate) dari detik 0 ke detik 30: D_30 = (1 - R_30 / R_0) dikali 100%, dengan R_t persentase penonton bertahan pada detik ke-t (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai video langsung pada momen puncak atau pertanyaan inti di 3 detik pertama. 2) Sisipkan B-roll, zoom halus, atau teks kunci secara berkala untuk menjaga momentum visual. 3) Normalisasi audio ke -14 LUFS sebelum ekspor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada draf video lama, retensi di detik ke-30 hanya R_30 = 48% (D_30 = 52% meninggalkan video). Setelah intro logo 12 detik dipangkas dan diganti hook visual langsung, retensi naik menjadi R_30 = 66% (D_30 = 34%, perbaikan absolut 18 poin persentase) (Dancyger, 2026). Latihan: Hitung persentase drop-off serta rasio penonton bertahan pada menit ke-5 jika retensi turun dari 100% menjadi 42%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip editorial dan teknis ekspor; rahasia algoritma rekomendasi internal YouTube bersifat dinamis dan tidak diklaim mutlak.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan ASL dari Bab 4.A, ducking/LUFS dari Bab 5.C, dan subtitle CPS dari Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Memasang bumper animasi logo berdurasi 10 detik sebelum menyebutkan topik video sehingga separuh penonton langsung berpindah video.</p>
</details>
<details open><summary><h3>D. Pengelolaan Versi Proyek dan Persetujuan Klien</h3></summary>
<p><strong>Catatan:</strong> Mencegah kekacauan revisi dan memastikan jejak persetujuan akhir terdokumentasi rapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan konvensi penomoran versi semantik (v01_ROUGH, v02_FINE, v03_LOCK, v04_MASTER) beserta batas putaran revisi (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Skema nama file standar: KLIEN_PROYEK_TANGGAL_VERSI_STATUS; pembedaan rough cut, fine cut, picture lock, dan master final; duplikasi timeline sebelum melakukan revisi besar agar perubahan mudah dibandingkan atau dibatalkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total jam ekstra akibat revisi tak terkendali (scope creep) dihitung sebagai T_ekstra = max(0, R_aktual - R_kontrak) dikali t_revisi, dengan R_kontrak batas revisi yang disepakati (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Selalu gandakan sequence lama dan naikkan nomor versi sebelum mulai memperbaiki catatan klien. 2) Simpan arsip file proyek dengan suffix tanggal ISO. 3) Kunci status picture lock melalui konfirmasi tertulis sebelum masuk ke grading dan VFX.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kontrak iklan mencakup R_kontrak = 2 putaran revisi gratis dengan waktu rata-rata t_revisi = 4,5 jam/putaran; bila terjadi R_aktual = 5 putaran revisi, maka muncul beban kerja tambahan T_ekstra = (5 - 2) dikali 4,5 = 13,5 jam di luar estimasi awal (Okun et al., 2025). Latihan: Hitung tambahan jam kerja dan persentase pembengkakan jika jadwal awal 40 jam lalu muncul 4 revisi tambahan masing-masing 3,5 jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup penyusunan klausul hukum kontrak perdata atau sengketa hak cipta.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan marker review Bab 3.E dan estimasi kapasitas tim Bab 18.E.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan berkas dengan nama 'FINAL_REVISI_FIX_BANGET.mp4' sambil menimpa sequence lama sehingga versi sebelumnya tidak dapat dipulihkan.</p>
</details>
<details open><summary><h3>E. Ekspor Master Arsip vs Delivery Codec</h3></summary>
<p><strong>Catatan:</strong> Memisahkan berkas induk berkualitas tertinggi untuk masa depan dari berkas ringan khusus unggahan web.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan spesifikasi ekspor pasangan file (Mezzanine Master + Clean Feed + Delivery MP4) serta total ruang arsipnya (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Konsep Master Arsip (ProRes 422 HQ/DNxHR HQX) tanpa watermark; Clean Feed (tanpa teks/lower thirds/subtitle agar mudah di-lokalisasi); Delivery Codec (H.264/HEVC MP4 sesuai batas bitrate platform).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas paket serah terima lengkap: S_paket = S_master + S_clean + S_delivery + S_stems, seluruhnya dihitung dalam GB desimal (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ekspor master arsip penuh terlebih dahulu dari timeline final. 2) Matikan track teks/grafis untuk mengekspor clean feed. 3) Gunakan master arsip sebagai sumber pengkodean versi delivery MP4 (bukan me-render ulang efek berat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Iklan 60 detik menghasilkan S_master = 1,35 GB (ProRes 422 HQ), S_clean = 1,35 GB, S_delivery = 0,09 GB (H.264 12 Mbps), dan S_stems = 0,14 GB (WAV 24-bit), sehingga S_paket = 2,93 GB per bahasa (Okun et al., 2025). Latihan: Hitung total kapasitas paket arsip untuk dokumenter 30 menit bila S_master = 39,6 GB, S_clean = 39,6 GB, S_delivery = 2,7 GB, dan S_stems = 3,1 GB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengoptimalan parameter x264/x265 tingkat lanjut yang dirujuk ke Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kodek intermediate Bab 6.E dan checklist QC Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menyimpan versi MP4 kompresi rendah untuk web dan menghapus proyek asli sehingga ketika diminta versi layar lebar atau tanpa teks tidak tersedia sumber berkualitas.</p>
</details>
</details>

<details open><summary><h2>Bab 18: Konteks dan Aplikasi Industri Pascaproduksi Indonesia</h2></summary>
<p><strong>Catatan:</strong> Membahas standar penyiaran TV dan OTT Indonesia, alur kerja rumah produksi/agensi lokal, kolaborasi remote antar-kota, lisensi aset, dan estimasi biaya tim.</p>
<details open><summary><h3>A. Standar Penyiaran Televisi dan Platform OTT di Indonesia</h3></summary>
<p><strong>Catatan:</strong> Menyesuaikan spesifikasi teknis pengiriman konten agar lolos sensor dan sistem kontrol mutu stasiun TV maupun OTT lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi parameter teknis standar siaran PAL/HD Indonesia (25 fps, -24 LUFS, gamut legal) untuk pengiriman iklan dan program (SMPTE ST 12-1, 2014).</p>
<h4>Poin bahasan</h4>
<p>Laju bingkai baku Indonesia 25 fps (50i/50p untuk siaran tertentu); target loudness terintegrasi -24 LKFS/LUFS dengan toleransi plus-minus 1–2 LU; kepatuhan rentang legal Rec. 709; persyaratan subtitle Bahasa Indonesia pada OTT.</p>
<h4>Definisi &amp; notasi</h4>
<p>Toleransi loudness siaran: nilai terukur L_meas sah apabila |L_meas - (-24,0)| &lt;= 1,0 LUFS (yaitu rentang -25,0 hingga -23,0 LUFS) dengan True Peak &lt;= -2,0 dBTP (Van Hurkman, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Siapkan sequence pada 25 fps sejak awal jika klien menargetkan stasiun TV nasional. 2) Terapkan loudness normalization sesuai pedoman stasiun/OTT. 3) Verifikasi berkas subtitle SRT/WebVTT Bahasa Indonesia serta clean feed.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah program dokumenter untuk televisi nasional terukur pada L_meas = -22,4 LUFS; selisih |-22,4 - (-24,0)| = 1,6 LUFS melebihi toleransi plus-minus 1,0 LUFS sehingga wajib diturunkan minimal 0,6 dB (idealnya 1,6 dB ke -24,0 LUFS) (Van Hurkman, 2014). Latihan: Tentukan apakah hasil pengukuran -24,8 LUFS dan -21,9 LUFS lolos toleransi plus-minus 1,0 LUFS beserta penyesuaian gain-nya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada parameter teknis file video/audio; prosedur administrasi lulus sensor lembaga regulasi tidak dibahas sebagai nasihat hukum.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan loudness metering Bab 5.C dan validasi broadcast legal Bab 9.E.</p>
<h4>Kesalahan umum</h4>
<p>Menyusun proyek iklan TV nasional pada 30 fps lalu mengonversi paksa ke 25 fps di menit terakhir sehingga gerakan pan terlihat tersendat.</p>
</details>
<details open><summary><h3>B. Alur Kerja Rumah Produksi dan Agensi Kreatif Lokal</h3></summary>
<p><strong>Catatan:</strong> Memetakan dinamika cepat produksi iklan digital, company profile, dan konten merek di Indonesia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang jadwal kerja berlapis (offline, online, revisi, master) yang realistis menghadapi tenggat waktu singkat industri kreatif lokal (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Karakteristik produksi cepat (fast turnaround); peran produser/account executive sebagai jembatan revisi klien; pembuatan draf watermark sebelum pelunasan; pengelolaan aset grafis merek (brand guideline).</p>
<h4>Definisi &amp; notasi</h4>
<p>Porsi waktu cadangan jadwal (buffer) adalah B_persen = (T_buffer / T_total) dikali 100%, idealnya 15–20% guna menyerap revisi mendadak klien sebelum jadwal tayang (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan jadwal penguncian offline cut sebelum menjanjikan tanggal akhir online grading/VFX. 2) Gunakan template lower thirds (MOGRT/Macro) untuk mempercepat varian regional. 3) Arsipkan persetujuan revisi per tahap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek video kampanye memiliki total waktu pengerjaan T_total = 10 hari kerja: 2 hari ingest &amp; offline, 2 hari revisi, 3 hari online VFX/color/audio, 1 hari QC &amp; ekspor, dan T_buffer = 2 hari; porsi buffer adalah (2 / 10) dikali 100% = 20,0% (Okun et al., 2025). Latihan: Hitung alokasi hari efektif dan jumlah hari buffer jika total tenggat 15 hari kerja dengan target cadangan 15%.</p>
<h4>Batas Cakupan</h4>
<p>Mencerminkan praktik manajemen umum rumah produksi dan agensi tanpa mengacu pada data internal perusahaan tertentu.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan efisiensi template Bab 14.E dan manajemen versi Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyetujui tanggal tayang publik di hari yang sama dengan tenggat offline cut tanpa menyediakan waktu cadangan untuk QC dan revisi.</p>
</details>
<details open><summary><h3>C. Kolaborasi Remote Antar-Kota dan Estimasi Bandwidth Unggah</h3></summary>
<p><strong>Catatan:</strong> Menghitung kelayakan waktu transfer berkas video antar-editor dan colorist di berbagai kota di Indonesia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung waktu unggah berkas proxy, XML, maupun master video berdasarkan kecepatan koneksi internet riil (Brinkmann, 2008).</p>
<h4>Poin bahasan</h4>
<p>Strategi mengirim proxy ringan atau hard disk fisik via kurir kilat untuk OCF terabyte; efisiensi pengiriman XML/AAF plus relink lokal; risiko latensi dan gagal unggah pada koneksi tidak stabil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu unggah teoritis berkas berukuran S_GB gigabyte pada kecepatan unggah riil R_Mbps megabit/detik (dengan efisiensi efektif eta = 0,80 akibat overhead TCP/jaringan): T_menit = (S_GB dikali 8.000) / (R_Mbps dikali eta dikali 60) (Brinkmann, 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan waktu unggah online vs waktu kirim fisik drive untuk OCF besar. 2) Kompres proxy terlebih dahulu dan sertakan checksum MD5/SHA-256. 3) Gunakan pengunduh/pengunggah yang mendukung fitur resume.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berkas master ProRes berukuran S_GB = 12,0 GB diunggah ke cloud menggunakan koneksi R_Mbps = 50 Mbps (eta = 0,80); maka T_menit = (12,0 dikali 8.000) / (50 dikali 0,80 dikali 60) = 96.000 / 2.400 = 40,0 menit (Brinkmann, 2008). Latihan: Hitung waktu unggah dalam jam untuk pengiriman folder OCF 150 GB pada kecepatan unggah 80 Mbps (eta = 0,80) dan nilai kapan opsi pengiriman drive fisik lebih efisien.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kalkulasi transfer data; konfigurasi keamanan VPN atau server NAS pribadi tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan efisiensi proxy Bab 2.D dan pertukaran XML/AAF Bab 15.E.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengunggah footage RAW 4K ratusan GB ke cloud lewat koneksi rumah berkecepatan unggah rendah di malam sebelum deadline.</p>
</details>
<details open><summary><h3>D. Manajemen Lisensi Musik, Font, dan Stock Footage</h3></summary>
<p><strong>Catatan:</strong> Menjaga proyek komersial dan kanal YouTube terbebas dari klaim hak cipta maupun teguran monetisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendokumentasikan asal lisensi, wilayah cakupan, dan durasi izin pakai seluruh aset pihak ketiga di dalam lembar cue sheet (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan lisensi personal/editorial vs komersial/iklan berbayar; penyusunan Music Cue Sheet (judul lagu, komposer, durasi masuk-keluar, sumber lisensi); verifikasi lisensi font komersial; pemisahan aset proyek agar tidak salah pakai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase kepatuhan aset proyek: K_lisensi = (N_tercatat / N_total) dikali 100%, dengan target wajib 100% sebelum proyek diserahkan untuk tayang komersial (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Unduh dan simpan sertifikat lisensi (PDF) ke dalam folder proyek 03_AUDIO atau 04_GRAFIK. 2) Catat seluruh aset pada tabel cue sheet lengkap dengan timecode pemakaian. 3) Hindari memakai lagu berhak cipta untuk versi iklan meski hanya 3 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Iklan digital memakai 12 aset eksternal (3 musik, 4 SFX, 3 stock footage, 2 font berbayar); baru 10 aset yang menyimpan bukti lisensi komersial sehingga K_lisensi = (10 / 12) dikali 100% = 83,3% dan belum aman untuk dipublikasikan (Dancyger, 2026). Latihan: Hitung durasi total pemakaian musik berlisensi pada satu video bila tiga potongan dipakai dari 00:00:05–00:00:40, 00:01:10–00:01:55, dan 00:02:30–00:03:00.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan kerangka manajemen dokumentasi produksi, bukan nasihat hukum pengacara kekayaan intelektual.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi checklist QC pra-ekspor pada Bab 16.E dan pengiriman platform Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan font gratis untuk pemakaian pribadi atau musik tren media sosial tanpa izin komersial ke dalam materi iklan berbayar klien.</p>
</details>
<details open><summary><h3>E. Estimasi Tarif, Jadwal, dan Kapasitas Tim Pascaproduksi Indonesia</h3></summary>
<p><strong>Catatan:</strong> Menghitung kelayakan anggaran, jam orang (man-days), serta margin kerja bagi editor lepas maupun studio kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun model perhitungan biaya proyek pascaproduksi berdasarkan komponen tenaga kerja, perangkat, lisensi, dan cadangan revisi (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Komponen biaya langsung (tarif harian editor/colorist/compositor, sewa storage/plugin) dan biaya tidak langsung (overhead listrik, depresiasi GPU, margin risiko); perbedaan model harga per menit video vs per hari kerja (man-day).</p>
<h4>Definisi &amp; notasi</h4>
<p>Total estimasi harga proyek: H_jual = ((C_tenaga + C_aset + C_overhead) dikali (1 + m_margin)), dengan C_tenaga = jumlah(D_i dikali R_i) untuk durasi hari D_i dan tarif harian R_i (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pecah ruang lingkup pekerjaan menjadi jumlah hari per peran (Bab 1.E). 2) Tambahkan biaya lisensi musik/stock dan overhead studio. 3) Tetapkan margin keuntungan yang wajar dan tuliskan batasan revisi pada penawaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Model ilustratif proyek iklan 30 detik: editor 3 hari (Rp1.200.000/hari = Rp3.600.000), colorist 1 hari (Rp2.000.000), compositor 2 hari (Rp1.500.000/hari = Rp3.000.000), sehingga C_tenaga = Rp8.600.000; ditambah C_aset = Rp900.000 dan C_overhead = Rp1.000.000 (total biaya Rp10.500.000). Dengan margin 20%, H_jual = Rp10.500.000 dikali 1,20 = Rp12.600.000 (Okun et al., 2025). Latihan: Hitung harga penawaran dengan angka ilustratif berbeda: editor 4 hari (Rp1.000.000/hari), colorist 2 hari (Rp1.800.000/hari), biaya aset Rp1.200.000, overhead Rp800.000, dan margin 25%.</p>
<h4>Batas Cakupan</h4>
<p>Seluruh nominal rupiah bersifat contoh pemodelan ilustratif, bukan patokan tarif resmi asosiasi atau pasar daerah tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan pembagian peran Bab 1.E, buffer jadwal Bab 18.B, dan batasan revisi Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Menawarkan harga borongan tetap tanpa merinci jumlah putaran revisi dan durasi akhir sehingga margin habis oleh pekerjaan ekstra.</p>
</details>
</details>

<details open><summary><h2>Bab 19: Sintesis Proyek Akhir, Portofolio, dan Katalog Referensi</h2></summary>
<p><strong>Catatan:</strong> Merangkum proyek capstone terpadu, rubrik penilaian objektif, pengembangan showreel portofolio, serta katalog lengkap referensi primer dan standar resmi.</p>
<details open><summary><h3>A. Proyek Capstone 1: Film Pendek Green Screen dan Color Grading</h3></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh keterampilan timeline, ACES/Log, keying, integrasi tepi, dan audio mixing dalam satu karya utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengerjakan proyek film pendek 90–120 detik dengan minimal 3 shot green screen terintegrasi penuh serta konsistensi color grading (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Alur end-to-end: struktur folder &amp; proxy → offline cut &amp; J/L-cut → picture lock → ACES/color management → keying Vlahos + despill + light wrap + match grain → grading look konsisten → audio -14 LUFS → QC &amp; ekspor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bobot komponen evaluasi Capstone 1: Editorial &amp; Ritme (25%), Color Management &amp; Grading (25%), Compositing &amp; Keying (30%), Audio &amp; QC Ekspor (20%), total = 100% (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Siapkan minimal 3 plate green screen 4:2:2 10-bit beserta clean plate. 2) Eksekusi seluruh tahapan mulai dari ingest hingga ekspor master ProRes dan delivery MP4. 3) Lampirkan dokumentasi node tree dan tangkapan layar Waveform/Vectorscope.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika peserta memperoleh skor (Editorial 88; Color 84; Comp 80; Audio/QC 92), nilai akhir berbobot adalah 0,25(88) + 0,25(84) + 0,30(80) + 0,20(92) = 22,0 + 21,0 + 24,0 + 18,4 = 85,4 (predikat Sangat Baik) (Okun et al., 2025). Latihan: Hitung nilai akhir berbobot jika skor keempat komponen masing-masing adalah 78, 86, 82, dan 90.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada integrasi 2D/plate dan color grading; tidak mewajibkan pembuatan aset CGI 3D dari nol.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan seluruh kompetensi utama Bab 1 hingga Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menempelkan LUT kreatif sebelum membersihkan spill hijau dan menyamakan black point foreground terhadap latar belakang.</p>
</details>
<details open><summary><h3>B. Proyek Capstone 2: Paket Iklan Multi-Platform (16:9, 9:16, 1:1)</h3></summary>
<p><strong>Catatan:</strong> Melatih keterampilan adaptasi komersial cepat, tipografi aman, template reusable, dan kepatuhan lisensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan satu set paket iklan 30 detik siap tayang di tiga rasio layar lengkap dengan lower thirds template dan cue sheet lisensi (Dancyger, 2026).</p>
<h4>Poin bahasan</h4>
<p>Versi master 16:9 (YouTube/web), versi vertikal 9:16 (Reels/TikTok/Shorts), versi persegi 1:1 (feed); pembuatan 1 template MOGRT/Macro; subtitle SRT CPS &lt;= 20; laporan QC dan cue sheet lengkap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu rata-rata adaptasi satu versi rasio tambahan harus di bawah 25% dari waktu pengerjaan master awal: T_adapt &lt;= 0,25 dikali T_master (Dancyger, 2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kunci master 16:9 berdurasi tepat 30,00 detik (750 frame pada 25 fps). 2) Buat duplikasi 9:16 dan 1:1 lalu atur reframing serta batas aman UI. 3) Lampirkan paket ekspor (Master + Clean Feed + Delivery + SRT + Cue Sheet).</p>
<h4>Contoh &amp; latihan</h4>
<p>Master 16:9 membutuhkan T_master = 12,0 jam; target adaptasi cepat per rasio tambahan adalah T_adapt &lt;= 0,25 dikali 12,0 = 3,0 jam sehingga total pengerjaan tiga rasio tidak melebihi 18,0 jam (Dancyger, 2026). Latihan: Hitung target batas waktu adaptasi untuk 2 rasio tambahan apabila waktu master awal adalah 16,0 jam.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada produksi teknis paket iklan; tidak mencakup strategi kampanye pemasangan iklan berbayar.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan materi Bab 14 (grafika/subtitle), Bab 17.B (multi-rasio), dan Bab 18.D (lisensi).</p>
<h4>Kesalahan umum</h4>
<p>Menyertakan musik atau font tanpa dokumentasi lisensi komersial pada paket penyerahan iklan klien.</p>
</details>
<details open><summary><h3>C. Rubrik Evaluasi Objektif Kualitas Edit, Grade, dan Comp</h3></summary>
<p><strong>Catatan:</strong> Mengubah penilaian pascaproduksi yang sering subjektif menjadi kriteria terukur dan dapat diaudit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan matriks rubrik kuantitatif untuk menilai karya video editing, color grading, dan compositing secara konsisten (Murch, 2001).</p>
<h4>Poin bahasan</h4>
<p>Lima dimensi utama: Ritme &amp; Emosi (Murch), Kontinuitas Teknis, Akurasi Eksposur &amp; Warna (Scope), Integrasi Tepi/Grain Komposit, serta Kepatuhan Audio &amp; QC; skala 1–4 beserta ambang batas kelulusan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor kelayakan terstandar dihitung sebagai persentase S_pct = (Jumlah skor aktual / Skor maksimum) dikali 100%, dengan ambang lulus produksi minimal S_pct &gt;= 80,0% dan tidak ada dimensi bernilai 1 (gagal kritis) (Murch, 2001).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nilai setiap dimensi secara terpisah sambil memeriksa Scope dan pemutaran penuh. 2) Catat timecode pasti untuk setiap perbaikan. 3) Lakukan re-evaluasi hingga seluruh dimensi mencapai minimal skor 3 dari 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah portofolio dinilai pada 5 dimensi berskala 1–4 (maksimum 20 poin) dengan perolehan skor (4; 3; 4; 3; 3) = 17 poin; maka S_pct = (17 / 20) dikali 100% = 85,0% dan memenuhi syarat siap produksi (Murch, 2001). Latihan: Hitung S_pct untuk perolehan skor (4; 2; 3; 3; 2) dan identifikasi dua dimensi yang paling mendesak diperbaiki.</p>
<h4>Batas Cakupan</h4>
<p>Rubrik membantu penilaian teknis-struktural; nuansa artistik sutradara tetap menjadi keputusan akhir kreatif.</p>
<h4>Keterkaitan</h4>
<p>Mengoperasionalkan prinsip Rule of Six (Bab 1.C) dan checklist QC (Bab 16.E).</p>
<h4>Kesalahan umum</h4>
<p>Memberi masukan umum seperti 'kurang enak dilihat' tanpa mengaitkannya dengan dimensi scope, ritme, atau timecode spesifik.</p>
</details>
<details open><summary><h3>D. Pengembangan Karier dan Penyusunan Portofolio Showreel</h3></summary>
<p><strong>Catatan:</strong> Menampilkan kemampuan terbaik secara ringkas untuk menarik klien agensi, rumah produksi, maupun platform global.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang showreel berdurasi 60–90 detik lengkap dengan breakdown sebelum-sesudah (before/after wipe) untuk colorist dan compositor (Okun et al., 2025).</p>
<h4>Poin bahasan</h4>
<p>Durasi optimal showreel (60–90 detik); urutan shot terbaik di 10 detik pertama; teknik breakdown wipe untuk compositing dan color grading; pencantuman keterangan peran tepat di tiap shot; etika kredit tim.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kepadatan showreel: jika durasi total 75 detik memuat 25 cuplikan karya terbaik, rata-rata panjang tampil per cuplikan adalah ASL = 75 / 25 = 3,0 detik/shot (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih hanya 5–8 proyek terbaik (kualitas mengalahkan kuantitas). 2) Letakkan shot terkuat di pembuka 5–10 detik pertama. 3) Sertakan teks kecil di sudut bawah berisi peran Anda, perangkat lunak, dan tahun produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Showreel berdurasi 60 detik menampilkan 20 shot dengan ASL = 3,0 detik; alokasi waktu breakdown before/after 3 shot VFX masing-masing 4 detik memakan 12 detik (20,0% durasi total reel) (Okun et al., 2025). Latihan: Rancang pembagian durasi 75 detik untuk showreel compositor yang berisi 1 shot pembuka kuat, 3 breakdown before/after, dan montage penutup.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur kurasi teknis portofolio; tidak membahas strategi pemasaran agensi atau pajak penghasilan.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan karya hasil Capstone 1 (Bab 19.A) dan Capstone 2 (Bab 19.B).</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan seluruh karya awal tanpa seleksi hingga showreel membengkak menjadi 5 menit dan membuat perekrut berhenti menonton di detik ke-15.</p>
</details>
<details open><summary><h3>E. Katalog Referensi Primer dan Standar Resmi</h3></summary>
<p><strong>Catatan:</strong> Daftar lengkap buku teks primer, makalah ilmiah fundamental, dan spesifikasi standar internasional yang mendasari seluruh isi buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan acuan pustaka terverifikasi yang dapat dirujuk pembaca untuk pendalaman teori maupun standar industri pascaproduksi.</p>
<h4>Poin bahasan</h4>
<p>Klasifikasi sumber: buku teks editorial, buku teks color grading, buku teks compositing/VFX, makalah fundamental SIGGRAPH, serta standar resmi SMPTE.</p>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh sitasi inline (Penulis, Tahun) pada Bab 1 hingga Bab 19 merujuk secara konsisten ke 9 sumber primer berikut: total N_ref = 9 pustaka utama terverifikasi (Okun et al., 2025).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Brinkmann, R. (2008). The Art and Science of Digital Compositing (ed. ke-2). Morgan Kaufmann/Elsevier. ISBN 978-0-12-370638-6. 2) Okun, J. A., Zwerman, S., &amp; Thurmond O'Neal, S. (Eds.) (2025). The VES Handbook of Visual Effects (ed. ke-4). Routledge/Taylor &amp; Francis. ISBN 978-1-032-85369-7. 3) Dancyger, K. (2026). The Technique of Film and Video Editing: History, Theory, and Practice (ed. ke-7). Routledge. ISBN 978-1-032-84979-9. 4) Murch, W. (2001). In the Blink of an Eye: A Perspective on Film Editing (ed. ke-2). Silman-James Press. ISBN 978-1-879505-62-9. 5) Van Hurkman, A. (2014). Color Correction Handbook: Professional Techniques for Video and Cinema (ed. ke-2). Peachpit Press. ISBN 978-0-321-92966-2. 6) Porter, T., &amp; Duff, T. (1984). Compositing Digital Images. ACM SIGGRAPH Computer Graphics, 18(3), 253–259. DOI 10.1145/964965.808606. 7) Smith, A. R., &amp; Blinn, J. F. (1996). Blue Screen Matting. Proceedings of ACM SIGGRAPH 96, 259–268. DOI 10.1145/237170.237263. 8) SMPTE ST 12-1 (2014). Time and Control Code. Society of Motion Picture and Television Engineers. 9) SMPTE ST 2065-1 (2021). Academy Color Encoding Specification (ACES). Society of Motion Picture and Television Engineers.</p>
<h4>Contoh &amp; latihan</h4>
<p>Total sebaran referensi terverifikasi dalam buku ini terdiri atas 5 buku teks utama (55,6%), 2 makalah fundamental SIGGRAPH (22,2%), dan 2 spesifikasi standar resmi SMPTE (22,2%), sehingga 5 + 2 + 2 = 9 sumber primer (Okun et al., 2025). Latihan: Pilih satu subbab dari Bab 10 atau Bab 11 lalu telusuri kembali persamaan matematis utamanya pada makalah asli Porter &amp; Duff (1984) atau Smith &amp; Blinn (1996).</p>
<h4>Batas Cakupan</h4>
<p>Hanya mencantumkan literatur primer dan standar terbuka yang telah terverifikasi secara bibliografis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi sumber rujukan tunggal untuk seluruh 19 bab dan 96 subbab Buku 26.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip artikel blog anonim atau tutorial tidak terverifikasi sebagai sumber kebenaran persamaan matematis compositing atau standar warna siaran.</p>
</details>
</details>
