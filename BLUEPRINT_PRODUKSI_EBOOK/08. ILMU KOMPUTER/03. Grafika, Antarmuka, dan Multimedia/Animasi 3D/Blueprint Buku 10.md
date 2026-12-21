<h1>Motion Capture: Mocap dan Retargeting</h1>
<h2>Daftar Bab Buku 10</h2>
<p><strong>Batas Cakupan:</strong> Alur kerja motion capture (optical, inertial/IMU, video-based markerless, facial HMC/ARKit), pra-produksi panggung, format C3D/BVH/FBX, solving kerangka, cleanup (gap fill, filter, Euler unwrap), penguncian kontak lantai, retargeting lintas proporsi (HumanIK, UE5 IK Retargeter, Unity Humanoid, Blender), motion matching, serta etika dan QA pipeline. Prasyarat: rigging dasar (Buku 07) dan animasi karakter (Buku 08). Di luar cakupan: simulasi kain/rambut/fluida (Buku 09) dan lighting/rendering (Buku 11).</p>
<details>
<summary><h2>Bab 1: Peta Cakupan dan Evolusi Motion Capture</h2></summary>
<p><strong>Catatan:</strong> Menetapkan batas cakupan Buku 10 terhadap Buku 07–09 dan 11, sejarah rotoscoping hingga mocap modern, serta arsitektur pipeline tangkap gerak.</p>
<details>
<summary><h3>A. Posisi Motion Capture terhadap Rigging, Keyframe, dan Simulasi</h3></summary>
<p><strong>Catatan:</strong> Pemetaan batas disiplin mocap dari rigging dasar, animasi keyframe, simulasi fisika, dan rendering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan lingkup kerja mocap (akuisisi, cleanup, retargeting, dan integrasi karakter) di pipeline produksi 3D.</p>
<h4>Poin bahasan</h4><ul><li>Mocap memproses rekaman performa aktor nyata menjadi data kerangka 3D yang dipasang ke rig dari Buku 07.</li><li>Berbeda dengan animasi keyframe penuh (Buku 08), animator mocap berfokus pada penyuntingan kurva, retargeting, dan layering.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alur pipeline: Stage Capture → Solve/Cleanup → Retargeting → Polish Layering → Simulasi (Buku 09) → Rendering (Buku 11).</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan tahap perekaman mentah, pembersihan data, dan penyuntingan artistik menjadi layer terpisah agar non-destruktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sesi rekaman <code>30 take</code> masing-masing <code>20 s</code> pada <code>120 Hz</code> menghasilkan <code>30 × 20 × 120 = 72.000 frame</code> data mentah sebelum pemangkasan. Latihan: Hitung jumlah frame mentah untuk <code>15 take</code> × <code>12 s</code> pada <code>60 Hz</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemetaan 'Posisi Motion Capture terhadap Rigging, Keyframe, dan Simulasi' terhadap Buku 07–09 dan 11; perbandingan teknologi sensor dibahas pada Bab 1B.</p>
<h4>Keterkaitan</h4><p>Meneruskan aset siap animasi dari Buku 07 (rigging/skinning) dan Buku 08 (animasi karakter) menuju Bab 1B (Perbandingan Teknologi: Optical, Inertial, dan Video-Based). Sumber: Menache (2011), Understanding Motion Capture for Computer Animation, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Jangan langsung memoles pose karakter di atas data mentah tanpa memisahkan layer koreksi.</p>
</details>
<details>
<summary><h3>B. Perbandingan Teknologi: Optical, Inertial, dan Video-Based</h3></summary>
<p><strong>Catatan:</strong> Ringkasan karakteristik sensor kamera inframerah, IMU, dan ekstraksi pose berbasis AI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan akurasi spasial, kerentanan oklusi, portabilitas, dan biaya operasional tiga keluarga mocap utama.</p>
<h4>Poin bahasan</h4><ul><li>Optical marker-based sangat presisi (sub-milimeter) namun terikat volume studio dan rawan oklusi garis pandang.</li><li>Inertial (IMU) bebas oklusi dan portabel luar ruang, tetapi rentan drift posisi global seiring waktu.</li><li>Video-based markerless memakai visi komputer sehingga hemat perangkat, namun akurasi tangan/kaki lebih rendah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju sampel umum: Optical <code>120–240 Hz</code>, Inertial <code>60–240 Hz</code>, Video-based <code>30–60 Hz</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih sistem berdasarkan kebutuhan shot: akrobatik/multi-aktor → Optical; lokasi luar ruang → Inertial; previz cepat → Video-based.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengambilan gerak <code>10 s</code> pada optical <code>240 Hz</code> menyimpan <code>2.400 sampel</code> (<code>4×</code> lebih rapat dibanding <code>60 Hz</code>). Latihan: Sebutkan 1 skenario di mana inertial lebih unggul daripada optical.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Perbandingan Teknologi: Optical, Inertial, dan Video-Based'; rincian 'Posisi Motion Capture terhadap Rigging, Keyframe, dan Simulasi' telah ditutup pada Bab 1A, sedangkan kelanjutan menuju 'Kapan Menggunakan Mocap vs Keyframe Manual' dibahas pada Bab 1C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1A (Posisi Motion Capture terhadap Rigging, Keyframe, dan Simulasi) dan menjadi landasan langsung bagi Bab 1C (Kapan Menggunakan Mocap vs Keyframe Manual). Sumber: Menache (2011), Understanding Motion Capture, ed. 2; Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Jangan mengasumsikan video-based markerless langsung siap pakai untuk close-up dialog tanpa pembersihan.</p>
</details>
<details>
<summary><h3>C. Kapan Menggunakan Mocap vs Keyframe Manual</h3></summary>
<p><strong>Catatan:</strong> Kriteria keputusan ekonomis dan artistik untuk memilih tangkap gerak atau animasi tangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kompleksitas performa, gaya visual, dan waktu revisi sebelum menyewa studio mocap.</p>
<h4>Poin bahasan</h4><ul><li>Mocap unggul pada gerak manusia natural, dialog panjang, koreografi pertarungan, dan ratusan klip game.</li><li>Keyframe manual tetap lebih cepat dan ekspresif untuk karakter kartun ekstrem atau gerak non-manusia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio biaya per detik jadi: <code>(Biaya Studio + Cleanup) / Detik_Final</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan mocap untuk gerakan dasar realistis (blocking cepat), lalu selaraskan gaya dan timing lewat keyframe tambahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Produksi game membutuhkan <code>120</code> klip gerak (rata-rata <code>4 s</code> = <code>480 s</code>); menyewa sesi mocap 2 hari sering jauh lebih hemat dibanding 480 detik animasi keyframe murni. Latihan: Sebutkan 2 alasan tidak memakai mocap untuk karakter naga terbang bergaya kartun.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kapan Menggunakan Mocap vs Keyframe Manual'; rincian 'Perbandingan Teknologi: Optical, Inertial, dan Video-Based' telah ditutup pada Bab 1B, sedangkan kelanjutan menuju 'Satuan Ruang, Sumbu Koordinat, dan Konvensi Timecode' dibahas pada Bab 1D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1B (Perbandingan Teknologi: Optical, Inertial, dan Video-Based) dan menjadi landasan langsung bagi Bab 1D (Satuan Ruang, Sumbu Koordinat, dan Konvensi Timecode). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menggunakan mocap untuk karakter non-biped ekstrem sehingga waktu cleanup melebihi waktu animasi manual.</p>
</details>
<details>
<summary><h3>D. Satuan Ruang, Sumbu Koordinat, dan Konvensi Timecode</h3></summary>
<p><strong>Catatan:</strong> Standarisasi origin dunia, skala meter/centimeter, dan sinkronisasi waktu SMPTE antar perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan data kamera, audio, dan facial HMC tersinkron presisi dalam satu acuan waktu.</p>
<h4>Poin bahasan</h4><ul><li>Timecode SMPTE (mis. <code>24</code> atau <code>30 FPS</code>) menyamakan awal take antara kamera referensi, audio, dan optical.</li><li>Clap/T-pose di awal tiap take berfungsi sebagai cadangan sinkronisasi manual bila sinyal genlock terputus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Format SMPTE: <code>HH:MM:SS:FF</code>; pada <code>24 FPS</code>, 1 detik terdiri dari <code>24 frame</code> (<code>FF = 00–23</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci origin lantai (<code>Y = 0</code> atau <code>Z = 0</code>) dan catat offset sumbu sebelum memulai sesi pengambilan gerak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>24 FPS</code>, selisih timecode <code>00:01:02:12</code> ke <code>00:01:05:00</code> sama dengan <code>2 s + 12 frame = 60 frame</code> (<code>2,5 s</code>). Latihan: Hitung jumlah frame antara <code>00:00:10:06</code> dan <code>00:00:14:18</code> pada <code>24 FPS</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Satuan Ruang, Sumbu Koordinat, dan Konvensi Timecode'; rincian 'Kapan Menggunakan Mocap vs Keyframe Manual' telah ditutup pada Bab 1C, sedangkan kelanjutan menuju 'Arsitektur Pipeline Studio Mocap dari Pra-Produksi hingga Engine' dibahas pada Bab 1E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1C (Kapan Menggunakan Mocap vs Keyframe Manual) dan menjadi landasan langsung bagi Bab 1E (Arsitektur Pipeline Studio Mocap dari Pra-Produksi hingga Engine). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Membiarkan perangkat optical berjalan di <code>120 Hz</code> tanpa sinkronisasi frame rate ke audio <code>48 kHz</code> memicu drift bibir.</p>
</details>
<details>
<summary><h3>E. Arsitektur Pipeline Studio Mocap dari Pra-Produksi hingga Engine</h3></summary>
<p><strong>Catatan:</strong> Alur kerja end-to-end mencakup perencanaan daftar tembakan (shot list), rekaman, QA, dan distribusi aset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun struktur folder dan status persetujuan data agar tidak tertukar antar departemen.</p>
<h4>Poin bahasan</h4><ul><li>Setiap take harus memiliki ID unik yang memuat nama adegan, nomor shot, dan nomor percobaan.</li><li>Data mentah (raw) disimpan read-only sebagai arsip bila terjadi kesalahan retargeting di kemudian hari.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Struktur nama: <code>{scene}_{shot}_{char}_{take}_{stage}.{ext}</code> (mis. <code>sc01_sh04_hero_t03_clean.fbx</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan 4 gerbang status: <em>Raw</em> → <em>Solved</em> → <em>Cleaned</em> → <em>Retargeted/Approved</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan <code>3</code> tahap file (raw, clean, retarget) untuk <code>40</code> take berukuran rata-rata <code>5 MB</code> memerlukan <code>600 MB</code>. Latihan: Rancang daftar metadata minimal untuk berkas tracking log di panggung mocap.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Arsitektur Pipeline Studio Mocap dari Pra-Produksi hingga Engine'; rincian 'Satuan Ruang, Sumbu Koordinat, dan Konvensi Timecode' telah ditutup pada Bab 1D, sedangkan kelanjutan menuju 'Prinsip Triangulasi Multi-Kamera Inframerah' dibahas pada Bab 2A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1D (Satuan Ruang, Sumbu Koordinat, dan Konvensi Timecode) dan menjadi landasan langsung bagi Bab 2A (Prinsip Triangulasi Multi-Kamera Inframerah). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menghapus berkas <code>.c3d</code> mentah setelah ekspor FBX sehingga kehilangan sumber bila perlu re-solve kerangka baru.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Optical Motion Capture: Hardware, Marker, dan Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip triangulasi kamera inframerah, marker pasif vs aktif, tata letak marker tubuh penuh, kalibrasi volume, dan penanganan oklusi.</p>
<details>
<summary><h3>A. Prinsip Triangulasi Multi-Kamera Inframerah</h3></summary>
<p><strong>Catatan:</strong> Rekonstruksi koordinat 3D marker dari sekumpulan citra 2D kamera tersinkronisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan syarat minimal visibilitas dua kamera untuk menghitung posisi 3D marker secara unik.</p>
<h4>Poin bahasan</h4><ul><li>Setiap kamera menangkap proyeksi 2D titik pantul inframerah pada sensor CMOS berkecepatan tinggi.</li><li>Titik potong sinar pandang dari minimal 2 kamera menghasilkan koordinat <code>(X, Y, Z)</code> di ruang dunia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model proyeksi pinhole: <code>s [u, v, 1]ᵀ = K [R | t] [X, Y, Z, 1]ᵀ</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang kamera mengelilingi volume tangkap pada ketinggian berbeda agar tiap marker selalu terlihat minimal 3–4 kamera.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan <code>12</code> kamera beresolusi <code>4 MP</code> pada <code>120 Hz</code>, jarak kerja efektif <code>4–6 m</code> umumnya mencapai akurasi spasial <code>< 1 mm</code>. Latihan: Mengapa 3 kamera lebih aman dibanding 2 kamera saat aktor berputar?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Prinsip Triangulasi Multi-Kamera Inframerah'; rincian 'Arsitektur Pipeline Studio Mocap dari Pra-Produksi hingga Engine' telah ditutup pada Bab 1E, sedangkan kelanjutan menuju 'Marker Pasif (Retro-Reflektif) vs Marker Aktif (LED)' dibahas pada Bab 2B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1E (Arsitektur Pipeline Studio Mocap dari Pra-Produksi hingga Engine) dan menjadi landasan langsung bagi Bab 2B (Marker Pasif (Retro-Reflektif) vs Marker Aktif (LED)). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan satu garis kamera sejajar menyebabkan kedalaman (sumbu Z) sulit dihitung akurat.</p>
</details>
<details>
<summary><h3>B. Marker Pasif (Retro-Reflektif) vs Marker Aktif (LED)</h3></summary>
<p><strong>Catatan:</strong> Perbedaan sifat optik, manajemen daya, dan keandalan identifikasi ID marker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih jenis marker yang tepat untuk sesi aktor tunggal, multi-aktor, atau interaksi properti.</p>
<h4>Poin bahasan</h4><ul><li>Marker pasif memantulkan cahaya IR kamera tanpa baterai, sehingga ringan dan bebas kabel.</li><li>Marker aktif (LED) memancarkan ID berkedip terprogram sehingga mengurangi risiko tertukarnya label (marker swap).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diameter marker tubuh standar: <code>12,5–19 mm</code>; wajah/jari: <code>3–6 mm</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan marker pasif ukuran 14 mm untuk pakaian ketat penuh dan pertimbangkan marker aktif bila 4+ aktor bergulat dekat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu aktor tubuh penuh memakai <code>39–53</code> marker pasif; untuk <code>3</code> aktor sekaligus diperlukan hingga <code>159</code> marker aktif di volume. Latihan: Sebutkan 1 kelemahan fisik marker aktif pada adegan berguling di lantai.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Marker Pasif (Retro-Reflektif) vs Marker Aktif (LED)'; rincian 'Prinsip Triangulasi Multi-Kamera Inframerah' telah ditutup pada Bab 2A, sedangkan kelanjutan menuju 'Penempatan Marker Tubuh Penuh dan Prop (Markerset)' dibahas pada Bab 2C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2A (Prinsip Triangulasi Multi-Kamera Inframerah) dan menjadi landasan langsung bagi Bab 2C (Penempatan Marker Tubuh Penuh dan Prop (Markerset)). Sumber: Menache (2011), Understanding Motion Capture, ed. 2; Vicon/OptiTrack Docs.</p>
<h4>Kesalahan umum</h4><p>Memasang marker pasif terlalu kecil (<code>4 mm</code>) pada kamera jarak <code>8 m</code> membuat titik gagal terdeteksi.</p>
</details>
<details>
<summary><h3>C. Penempatan Marker Tubuh Penuh dan Prop (Markerset)</h3></summary>
<p><strong>Catatan:</strong> Posisi anatomis penempatan marker pada penanda tulang keras guna meminimalkan goyangan kulit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang markerset asimetris agar solver otomatis mengenali sisi kiri dan kanan aktor dengan cepat.</p>
<h4>Poin bahasan</h4><ul><li>Marker ditempel di area tulang dekat permukaan (bahu, siku, pergelangan, panggul, lutut, pergelangan kaki).</li><li>Asimetri halus (mis. 1 marker offset di punggung atas) mencegah solver terbalik kiri-kanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kumpulan marker kaku (rigid body cluster) minimal terdiri atas <code>3</code> marker non-kolinear (umumnya <code>4</code> marker).</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam <em>Range of Motion (ROM)</em> setiap aktor di awal sesi untuk mengkalibrasi panjang tulang dan offset marker.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Panggul membutuhkan <code>4</code> marker (ASIS kiri/kanan, PSIS kiri/kanan) agar posisi dan orientasi akar (root) tetap stabil meski 1 marker tertutup. Latihan: Mengapa penempatan marker di perut lunak menghasilkan derau berlebih?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Penempatan Marker Tubuh Penuh dan Prop (Markerset)'; rincian 'Marker Pasif (Retro-Reflektif) vs Marker Aktif (LED)' telah ditutup pada Bab 2B, sedangkan kelanjutan menuju 'Kalibrasi Volume, Wand Calibration, dan L-Frame' dibahas pada Bab 2D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2B (Marker Pasif (Retro-Reflektif) vs Marker Aktif (LED)) dan menjadi landasan langsung bagi Bab 2D (Kalibrasi Volume, Wand Calibration, dan L-Frame). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Meletakkan seluruh marker secara simetris sempurna sehingga solver mudah menukar lengan kiri dan kanan.</p>
</details>
<details>
<summary><h3>D. Kalibrasi Volume, Wand Calibration, dan L-Frame</h3></summary>
<p><strong>Catatan:</strong> Prosedur pemetaan parameter intrinsik/ekstrinsik kamera serta penetapan titik origin panggung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan kalibrasi harian hingga galat rata-rata re-proyeksi berada di bawah ambang produksi.</p>
<h4>Poin bahasan</h4><ul><li><em>Wand waving</em> mengestimasi distorsi lensa dan posisi relatif seluruh kamera.</li><li><em>L-Frame</em> menetapkan titik nol koordinat dunia dan bidang lantai datar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Galat re-proyeksi (RMS residual) ideal: <code>< 0,5 px</code> (atau galat dunia <code>< 1 mm</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalibrasi ulang setiap kali satu kamera tersenggol, suhu ruangan berubah tajam, atau sebelum sesi hari baru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>1</code> dari <code>16</code> kamera mengalami residual <code>2,4 px</code> akibat tersenggol kabel, re-kalibrasi mengembalikan residual rata-rata ke <code>0,28 px</code>. Latihan: Apa dampak kemiringan L-frame <code>1°</code> terhadap ketinggian kaki aktor sejauh <code>5 m</code> dari origin?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kalibrasi Volume, Wand Calibration, dan L-Frame'; rincian 'Penempatan Marker Tubuh Penuh dan Prop (Markerset)' telah ditutup pada Bab 2C, sedangkan kelanjutan menuju 'Sumber Noise Optik: Pantulan, Oklusi, dan Marker Swap' dibahas pada Bab 2E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2C (Penempatan Marker Tubuh Penuh dan Prop (Markerset)) dan menjadi landasan langsung bagi Bab 2E (Sumber Noise Optik: Pantulan, Oklusi, dan Marker Swap). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Memulai sesi penuh tanpa memvalidasi ketinggian lantai hasil L-frame sehingga seluruh klip melayang atau tenggelam.</p>
</details>
<details>
<summary><h3>E. Sumber Noise Optik: Pantulan, Oklusi, dan Marker Swap</h3></summary>
<p><strong>Catatan:</strong> Mitigasi gangguan lingkungan seperti jam tangan mengilap, lantai licin, dan tabrakan garis pandang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan panggung bebas pantulan inframerah dan mengaudit data saat dua marker berpapasan rapat.</p>
<h4>Poin bahasan</h4><ul><li>Pantulan cahaya luar atau logam menciptakan <em>ghost marker</em> palsu di citra 2D.</li><li>Oklusi terjadi saat aktor memeluk properti atau aktor lain menutupi pandangan kamera.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masking kamera menghilangkan piksel pantulan statis permanen sebelum perekaman dimulai.</p>
<h4>Rumus &amp; prosedur</h4><p>Tutup jendela, pakai lantai matte, minta aktor melepas perhiasan mengilap, dan jalankan <em>camera masking</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Oklusi <code>18 frame</code> pada pergelangan tangan di <code>120 Hz</code> setara celah <code>0,15 s</code> yang masih mudah diinterpolasi kurva; oklusi <code>2 s</code> memerlukan pemulihan manual atau referensi video. Latihan: Sebutkan 2 penyebab terjadinya <em>marker swap</em> saat adegan pertarungan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Sumber Noise Optik: Pantulan, Oklusi, dan Marker Swap'; rincian 'Kalibrasi Volume, Wand Calibration, dan L-Frame' telah ditutup pada Bab 2D, sedangkan kelanjutan menuju 'Komponen Sensor IMU: Akselerometer, Giroskop, dan Magnetometer' dibahas pada Bab 3A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2D (Kalibrasi Volume, Wand Calibration, dan L-Frame) dan menjadi landasan langsung bagi Bab 3A (Komponen Sensor IMU: Akselerometer, Giroskop, dan Magnetometer). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Memakai properti logam polos tanpa lakban matte saat merekam adegan pedang atau perisai.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Inertial Motion Capture (IMU) dan Sensor Fusion</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cara kerja akselerometer/giroskop/magnetometer, filter orientasi (Kalman/Madgwick), kompensasi drift, dan pemakaian lapangan.</p>
<details>
<summary><h3>A. Komponen Sensor IMU: Akselerometer, Giroskop, dan Magnetometer</h3></summary>
<p><strong>Catatan:</strong> Penggabungan tiga jenis sensor MEMS untuk menaksir orientasi 3D tiap segmen tubuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran masing-masing sensor dalam membaca percepatan, kecepatan sudut, dan arah utara magnetik.</p>
<h4>Poin bahasan</h4><ul><li>Giroskop responsif terhadap rotasi cepat namun mengalami <em>drift</em> ketika diintegrasikan terus-menerus.</li><li>Akselerometer mengukur arah gravitasi (untuk pitch/roll statis) dan magnetometer mengacu ke medan magnet bumi (yaw).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Integrasi sudut dasar: <code>q_{n+1} = q_n + 0,5 Δt (q_n ⊗ [0, ω])</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang unit IMU di pusat segmen tubuh memakai strap kuat guna mengurangi getaran jaringan lunak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bias giroskop kecil <code>0,1 °/s</code> yang tak terkompensasi akan menghasilkan penyimpangan sudut <code>6°</code> setelah <code>1 menit</code> (<code>60 s</code>) dan <code>30°</code> setelah <code>5 menit</code>. Latihan: Hitung drift sudut setelah <code>2 menit</code> bila bias <code>0,25 °/s</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Komponen Sensor IMU: Akselerometer, Giroskop, dan Magnetometer'; rincian 'Sumber Noise Optik: Pantulan, Oklusi, dan Marker Swap' telah ditutup pada Bab 2E, sedangkan kelanjutan menuju 'Sensor Fusion: Complementary Filter, Madgwick, dan Kalman' dibahas pada Bab 3B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2E (Sumber Noise Optik: Pantulan, Oklusi, dan Marker Swap) dan menjadi landasan langsung bagi Bab 3B (Sensor Fusion: Complementary Filter, Madgwick, dan Kalman). Sumber: Menache (2011), Understanding Motion Capture, ed. 2; Xsens MVN Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan magnetometer di dekat rangka baja panggung tanpa mengkalibrasi gangguan magnetik lokal.</p>
</details>
<details>
<summary><h3>B. Sensor Fusion: Complementary Filter, Madgwick, dan Kalman</h3></summary>
<p><strong>Catatan:</strong> Penyatuan data sensor berfrekuensi tinggi dan rendah menjadi estimasi quaternion stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan trade-off akurasi dan beban komputasi antara filter komplementer dan Extended Kalman Filter (EKF).</p>
<h4>Poin bahasan</h4><ul><li>Filter komplementer menggabungkan keluaran giroskop jangka pendek dengan koreksi gravitasi jangka panjang.</li><li>Kalman/EKF memodelkan kovarians derau sensor sehingga lebih tahan lonjakan percepatan tubuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bentuk skalar komplementer: <code>θ = α (θ_prev + ω Δt) + (1 - α) θ_acc</code> dengan <code>α ≈ 0,96–0,99</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan reset orientasi cepat (N-pose/T-pose) di awal setiap take baru sebelum merekam aksi panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>α = 0,98</code>, tiap sampel <code>100 Hz</code> mengambil <code>98%</code> prediksi giroskop halus dan mengoreksi <code>2%</code> drift memakai referensi akselerometer. Latihan: Apa akibatnya bila <code>α</code> disetel terlalu kecil (mis. <code>0,5</code>) saat aktor berlari kencang?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Sensor Fusion: Complementary Filter, Madgwick, dan Kalman'; rincian 'Komponen Sensor IMU: Akselerometer, Giroskop, dan Magnetometer' telah ditutup pada Bab 3A, sedangkan kelanjutan menuju 'Rekonstruksi Translasi Global dan Masalah Drift Posisi' dibahas pada Bab 3C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3A (Komponen Sensor IMU: Akselerometer, Giroskop, dan Magnetometer) dan menjadi landasan langsung bagi Bab 3C (Rekonstruksi Translasi Global dan Masalah Drift Posisi). Sumber: Xsens MVN Documentation; Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Memakai filter tanpa kompensasi percepatan linier sehingga lompatan membuat sumbu vertikal miring.</p>
</details>
<details>
<summary><h3>C. Rekonstruksi Translasi Global dan Masalah Drift Posisi</h3></summary>
<p><strong>Catatan:</strong> Estimasi perpindahan posisi akar (root) tanpa referensi kamera eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan model kontak kaki (Zero-Velocity Update / ZUPT) untuk menahan pergeseran posisi lantai.</p>
<h4>Poin bahasan</h4><ul><li>IMU tidak memiliki GPS ruang dalam untuk mengetahui posisi absolut aktor.</li><li>Saat telapak kaki menjejak diam di lantai, kecepatan kaki dianggap nol untuk mengoreksi akumulasi error.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip ZUPT: bila <code>|ω_kaki| < ω_th</code> dan <code>||a_kaki| - g| < a_th</code> → kunci posisi kontak lantai.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk shot menuntut posisi absolut tepat (mis. aktor duduk di kursi fisik tertentu), gabungkan IMU dengan pelacak optik/vive tracker.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa ZUPT, drift translasi aktor berjalan <code>30 s</code> dapat mencapai <code>0,5–1,5 m</code> dari posisi sebenarnya. Latihan: Sebutkan 2 situasi gerakan di mana asumsi ZUPT dapat gagal.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Rekonstruksi Translasi Global dan Masalah Drift Posisi'; rincian 'Sensor Fusion: Complementary Filter, Madgwick, dan Kalman' telah ditutup pada Bab 3B, sedangkan kelanjutan menuju 'Gangguan Feromagnetik dan Prosedur Kalibrasi Lapangan' dibahas pada Bab 3D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3B (Sensor Fusion: Complementary Filter, Madgwick, dan Kalman) dan menjadi landasan langsung bagi Bab 3D (Gangguan Feromagnetik dan Prosedur Kalibrasi Lapangan). Sumber: Xsens MVN Documentation; Menache (2011).</p>
<h4>Kesalahan umum</h4><p>Menganggap aktor berdiri di atas kendaraan bergerak tetap memenuhi asumsi kecepatan dunia nol.</p>
</details>
<details>
<summary><h3>D. Gangguan Feromagnetik dan Prosedur Kalibrasi Lapangan</h3></summary>
<p><strong>Catatan:</strong> Identifikasi area besi, kabel listrik tinggi, dan beton bertulang yang mengacaukan arah yaw.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan pemeriksaan lingkungan magnetik serta kalibrasi N-pose/berjalan sebelum pengambilan gambar.</p>
<h4>Poin bahasan</h4><ul><li>Besi di bawah lantai atau struktur truss logam melengkungkan garis medan magnet bumi.</li><li>Salah arah yaw membuat karakter berjalan miring atau saling menabrak pada shot multi-aktor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kekuatan medan magnet bumi normal umumnya berada di kisaran <code>25–65 µT</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pindahkan posisi aktor menjauhi tiang baja utama atau aktifkan mode <em>gyro-only/yaw correction</em> bila gangguan tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua aktor memakai setelan IMU di dekat rangka panggung mengalami selisih orientasi yaw <code>12°</code> sehingga saat berjabat tangan kedua lengan meleset <code>15 cm</code>. Latihan: Jelaskan tujuan langkah <em>walk calibration</em> pada sesi IMU.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Gangguan Feromagnetik dan Prosedur Kalibrasi Lapangan'; rincian 'Rekonstruksi Translasi Global dan Masalah Drift Posisi' telah ditutup pada Bab 3C, sedangkan kelanjutan menuju 'Kelebihan Setelan IMU untuk Shooting Luar Ruang dan Multi-Lokasi' dibahas pada Bab 3E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3C (Rekonstruksi Translasi Global dan Masalah Drift Posisi) dan menjadi landasan langsung bagi Bab 3E (Kelebihan Setelan IMU untuk Shooting Luar Ruang dan Multi-Lokasi). Sumber: Xsens MVN Documentation; Rokoko Studio Documentation.</p>
<h4>Kesalahan umum</h4><p>Merekam seluruh hari tanpa mengecek arah pandang kedua aktor di aplikasi pemantau real-time.</p>
</details>
<details>
<summary><h3>E. Kelebihan Setelan IMU untuk Shooting Luar Ruang dan Multi-Lokasi</h3></summary>
<p><strong>Catatan:</strong> Strategi produksi ringan untuk syuting lapangan, ruang sempit, atau produksi independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merencanakan durasi baterai, perekaman on-body, dan sinkronisasi kamera referensi di luar studio.</p>
<h4>Poin bahasan</h4><ul><li>Perekaman langsung ke kartu SD/baterai pinggang menghindari putusnya sinyal Wi-Fi di area luas.</li><li>Ideal untuk dokumenter, olahraga, dan aksi di tangga atau dalam kabin kendaraan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggaran baterai rata-rata <code>4–6 jam</code> aktif per muatan penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan bank daya cadangan, strap anti-selip, dan kamera aksi kecil yang menyorot seluruh tubuh aktor sebagai referensi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Syuting luar ruang <code>1 aktor</code> dengan perekaman internal (<code>60 Hz</code>) hanya membutuhkan <code>1 laptop</code> review dan <code>1 asisten</code> kamera, memangkas biaya sewa panggung optik hingga >60%. Latihan: Susun daftar cek lapangan untuk sesi IMU outdoor 4 jam.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kelebihan Setelan IMU untuk Shooting Luar Ruang dan Multi-Lokasi'; rincian 'Gangguan Feromagnetik dan Prosedur Kalibrasi Lapangan' telah ditutup pada Bab 3D, sedangkan kelanjutan menuju 'Ekstraksi Pose 2D ke 3D dari Video Tunggal vs Multi-Kamera' dibahas pada Bab 4A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3D (Gangguan Feromagnetik dan Prosedur Kalibrasi Lapangan) dan menjadi landasan langsung bagi Bab 4A (Ekstraksi Pose 2D ke 3D dari Video Tunggal vs Multi-Kamera). Sumber: Rokoko Studio Documentation; Xsens MVN Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan streaming Wi-Fi langsung di area penuh interferensi tanpa menyalakan perekaman cadangan lokal.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Video-Based (Markerless) dan Facial Performance Capture</h2></summary>
<p><strong>Catatan:</strong> Membahas estimasi pose berbasis visi komputer, HMC wajah, pemetaan blendshape ARKit/FACS, serta batasan akurasi tanpa marker.</p>
<details>
<summary><h3>A. Ekstraksi Pose 2D ke 3D dari Video Tunggal vs Multi-Kamera</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan jaringan saraf (deep learning) untuk menebak posisi sendi langsung dari piksel RGB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kualitas kedalaman (depth) hasil video tunggal terhadap rekonstruksi multi-sudut pandang.</p>
<h4>Poin bahasan</h4><ul><li>Video monokuler mudah dijalankan di ponsel namun memiliki ambiguitas kedalaman sumbu Z.</li><li>Multi-kamera tersinkronisasi menghilangkan ambiguitas kedalaman dan oklusi samping.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Confidence score per sendi <code>c_i ∈ [0,1]</code> dipakai untuk menginterpolasi frame oklusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam dengan pencahayaan merata, latar kontras terhadap pakaian aktor, dan sudut kamera setinggi dada (hindari lensa ultra-wide).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan <code>3</code> kamera <code>60 FPS</code> pada sudut <code>0°</code>, <code>+60°</code>, dan <code>-60°</code> memangkas error posisi pergelangan secara signifikan dibanding <code>1</code> kamera tunggal. Latihan: Mengapa pakaian longgar hitam polos menyulitkan estimasi pose markerless?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Ekstraksi Pose 2D ke 3D dari Video Tunggal vs Multi-Kamera'; rincian 'Kelebihan Setelan IMU untuk Shooting Luar Ruang dan Multi-Lokasi' telah ditutup pada Bab 3E, sedangkan kelanjutan menuju 'Head-Mounted Camera (HMC) untuk Tangkap Wajah' dibahas pada Bab 4B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3E (Kelebihan Setelan IMU untuk Shooting Luar Ruang dan Multi-Lokasi) dan menjadi landasan langsung bagi Bab 4B (Head-Mounted Camera (HMC) untuk Tangkap Wajah). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan video referensi beresolusi rendah dan penuh motion blur untuk ekstraksi pose akhir.</p>
</details>
<details>
<summary><h3>B. Head-Mounted Camera (HMC) untuk Tangkap Wajah</h3></summary>
<p><strong>Catatan:</strong> Perakitan helm kamera mikro di depan wajah aktor agar ekspresi terekam meski kepala berputar bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jarak lensa, sudut tangkap, dan kenyamanan aktor selama sesi dialog panjang.</p>
<h4>Poin bahasan</h4><ul><li>HMC menjaga skala wajah relatif tetap terhadap kamera sehingga akurasi ekspresi mikro sangat tinggi.</li><li>Pengait helm harus kokoh agar kamera tidak bergeser saat aktor mengangguk cepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resolusi standar HMC: <code>1080p</code> pada <code>60 FPS</code> dengan lampu LED lembut terarah.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam pose kalibrasi wajah (<em>ROM facial</em>: netral, alis naik, kerut dahi, senyum lebar, rahang buka, O/U) di awal tiap sesi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: HMC yang bergeser <code>5 mm</code> ke bawah selama adegan berlari langsung menciptakan offset palsu pada bukaan rahang dan kelopak mata. Latihan: Mengapa aktor wajib melakukan pose netral kembali di tengah sesi panjang?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Head-Mounted Camera (HMC) untuk Tangkap Wajah'; rincian 'Ekstraksi Pose 2D ke 3D dari Video Tunggal vs Multi-Kamera' telah ditutup pada Bab 4A, sedangkan kelanjutan menuju 'Facial Tracking Berbasis ARKit (52 Blendshapes) vs Rig FACS' dibahas pada Bab 4C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4A (Ekstraksi Pose 2D ke 3D dari Video Tunggal vs Multi-Kamera) dan menjadi landasan langsung bagi Bab 4C (Facial Tracking Berbasis ARKit (52 Blendshapes) vs Rig FACS). Sumber: Menache (2011), Understanding Motion Capture, ed. 2; Apple ARKit Documentation.</p>
<h4>Kesalahan umum</h4><p>Memasang lampu LED HMC terlalu terang hingga menyilaukan mata aktor dan memicu kedipan paksa.</p>
</details>
<details>
<summary><h3>C. Facial Tracking Berbasis ARKit (52 Blendshapes) vs Rig FACS</h3></summary>
<p><strong>Catatan:</strong> Pemetaan langsung dari hasil tangkap ponsel TrueDepth ke kanal ekspresi wajah produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami perbedaan bobot 52 shape key ARKit dan konversinya ke rig wajah kompleks film.</p>
<h4>Poin bahasan</h4><ul><li>Apple ARKit mengeluarkan 52 bobot ternormalisasi <code>[0,1]</code> pada <code>60 Hz</code> secara real-time.</li><li>Rig film biasanya memecah lebih lanjut kontrol otot FACS untuk menjaga kualitas lipatan kulit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemetaan linier contoh: <code>rig_smile_L = clamp(w_mouthSmileLeft × gain_L + offset_L, 0, 1)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu lakukan kalibrasi netral per aktor (mengurangi bias bentuk rahang/alis asli aktor) sebelum retargeting ke karakter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika pose netral aktor secara alami menghasilkan <code>browDownLeft = 0,12</code>, kurangi offset <code>0,12</code> agar karakter tidak terlihat terus mengernyit. Latihan: Hitung nilai keluaran bila <code>w_raw = 0,62</code>, <code>offset = 0,12</code>, dan <code>gain = 1,2</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Facial Tracking Berbasis ARKit (52 Blendshapes) vs Rig FACS'; rincian 'Head-Mounted Camera (HMC) untuk Tangkap Wajah' telah ditutup pada Bab 4B, sedangkan kelanjutan menuju 'Penangkapan Gerak Jari (Hand Mocap): Gloves vs Optical' dibahas pada Bab 4D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4B (Head-Mounted Camera (HMC) untuk Tangkap Wajah) dan menjadi landasan langsung bagi Bab 4D (Penangkapan Gerak Jari (Hand Mocap): Gloves vs Optical). Sumber: Apple Developer Documentation (ARKit Face Tracking).</p>
<h4>Kesalahan umum</h4><p>Menerapkan bobot ARKit aktor dewasa langsung ke karakter anak/stilisasi tanpa penyesuaian gain per kanal.</p>
</details>
<details>
<summary><h3>D. Penangkapan Gerak Jari (Hand Mocap): Gloves vs Optical</h3></summary>
<p><strong>Catatan:</strong> Strategi merekam artikulasi 20+ derajat kebebasan per tangan untuk interaksi objek dekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan sarung tangan sensor (data gloves) dengan marker mini optik di punggung jari.</p>
<h4>Poin bahasan</h4><ul><li>Marker mini di jari sangat rentan oklusi saat tangan mengepal atau memegang gelas.</li><li>Data gloves bebas oklusi namun ketebalannya sedikit mengurangi kepekaan sentuhan aktor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Satu tangan memiliki <code>5</code> jari × <code>3</code> ruas utama + pergelangan (minimal <code>15–20</code> sendi aktif).</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan marker tangan kecil hanya untuk adegan close-up hero; pada shot medium gunakan pose genggaman (grip library) di DCC.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambah <code>10</code> marker jari per tangan (<code>20</code> total) pada <code>2</code> aktor meningkatkan beban labeling sebesar <code>40</code> titik ekstra. Latihan: Kapan data tangan sebaiknya di-keyframe manual daripada direkam mocap?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Penangkapan Gerak Jari (Hand Mocap): Gloves vs Optical'; rincian 'Facial Tracking Berbasis ARKit (52 Blendshapes) vs Rig FACS' telah ditutup pada Bab 4C, sedangkan kelanjutan menuju 'Kualitas Data Markerless dan Strategi Post-Processing' dibahas pada Bab 4E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4C (Facial Tracking Berbasis ARKit (52 Blendshapes) vs Rig FACS) dan menjadi landasan langsung bagi Bab 4E (Kualitas Data Markerless dan Strategi Post-Processing). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua jari harus selalu direkam penuh meski karakter hanya memegang pedang dalam genggaman statis.</p>
</details>
<details>
<summary><h3>E. Kualitas Data Markerless dan Strategi Post-Processing</h3></summary>
<p><strong>Catatan:</strong> Identifikasi artefak khas video AI seperti jitter sendi, kaki melayang, dan pemendekan tulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan smoothing selektif serta penguncian kontak kaki agar layak dipakai untuk previsualisasi atau indie game.</p>
<h4>Poin bahasan</h4><ul><li>Prediksi tiap frame secara independen oleh model 2D/3D memicu getaran frekuensi tinggi.</li><li>Panjang tulang hasil estimasi dapat berubah-ubah antar frame jika tidak dikunci ke kerangka tetap.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Panjang segmen dikunci konstan: <code>p_child = p_parent + L_fixed × d̂</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan filter low-pass (Butterworth/Gaussian) lalu lakukan perbaikan kontak kaki di Blender/MotionBuilder.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika estimasi tulang paha berfluktuasi antara <code>42 cm</code> dan <code>46 cm</code>, konversi ke rotasi lokal saja dengan panjang tulang karakter tetap menghilangkan efek melar. Latihan: Sebutkan 3 tanda visual yang langsung membedakan mocap video mentah dari mocap studio optik.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kualitas Data Markerless dan Strategi Post-Processing'; rincian 'Penangkapan Gerak Jari (Hand Mocap): Gloves vs Optical' telah ditutup pada Bab 4D, sedangkan kelanjutan menuju 'Casting Aktor Mocap dan Kecocokan Proporsi' dibahas pada Bab 5A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4D (Penangkapan Gerak Jari (Hand Mocap): Gloves vs Optical) dan menjadi landasan langsung bagi Bab 5A (Casting Aktor Mocap dan Kecocokan Proporsi). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan posisi translasi sendi mentah hasil AI langsung pada rig yang mengunci panjang tulang.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Pra-Produksi dan Pengarahan Sesi Motion Capture</h2></summary>
<p><strong>Catatan:</strong> Membahas persiapan teknis dan artistik sebelum hari rekaman: pemilihan aktor, daftar shot, tata panggung, properti dummy, dan log sesi.</p>
<details>
<summary><h3>A. Casting Aktor Mocap dan Kecocokan Proporsi</h3></summary>
<p><strong>Catatan:</strong> Pertimbangan rasio panjang lengan/tungkai aktor terhadap karakter digital target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih aktor yang proporsinya mendekati karakter agar retargeting memerlukan koreksi minimal.</p>
<h4>Poin bahasan</h4><ul><li>Selisih tinggi atau rasio lengan-ke-torso ekstrem mempersulit interaksi tangan-dengan-tubuh (self-contact).</li><li>Kemampuan gerak fisik (stunt, tari, pantomim) sering lebih penting daripada kemiripan wajah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio proporsi kunci: <code>R_tinggi = H_karakter / H_aktor</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan proporsi tubuh sedekat mungkin (usahakan <code>0,85 ≤ R_tinggi ≤ 1,15</code>) terutama untuk shot interaksi dua aktor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika karakter berjarak tinggi <code>2,10 m</code> diperankan aktor <code>1,75 m</code> (<code>R = 1,20</code>), jangkauan tangan ke pinggang atau meja perlu dikompensasi saat retargeting. Latihan: Hitung <code>R_tinggi</code> untuk karakter <code>1,55 m</code> dengan aktor <code>1,70 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Casting Aktor Mocap dan Kecocokan Proporsi'; rincian 'Kualitas Data Markerless dan Strategi Post-Processing' telah ditutup pada Bab 4E, sedangkan kelanjutan menuju 'Shot List, Storyboard, dan Daftar Siklus Game' dibahas pada Bab 5B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4E (Kualitas Data Markerless dan Strategi Post-Processing) dan menjadi landasan langsung bagi Bab 5B (Shot List, Storyboard, dan Daftar Siklus Game). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan proporsi bahu dan panggul saat merekam adegan pelukan dua karakter.</p>
</details>
<details>
<summary><h3>B. Shot List, Storyboard, dan Daftar Siklus Game</h3></summary>
<p><strong>Catatan:</strong> Perencanaan daftar gerak spesifik, termasuk pose awal/akhir dan durasi jeda transisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun daftar rekaman terurut berdasarkan pergantian setelan properti agar waktu studio optimal.</p>
<h4>Poin bahasan</h4><ul><li>Kelompokkan adegan berdasarkan aktor dan properti yang sama agar tidak buang waktu bongkar pasang set.</li><li>Untuk game, wajib rencanakan pose transisi standar (mis. <em>idle</em>) sebagai jembatan antar klip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Estimasi waktu panggung: <code>T_sesi = Σ (N_shot × T_rata2_per_shot) + T_setup + T_kalibrasi</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan minimal <code>2–3 detik</code> jeda netral di awal dan akhir setiap take untuk memudahkan pemotongan dan blending.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: <code>60</code> klip dengan rata-rata <code>4 menit</code> (termasuk briefing & ulang take) membutuhkan <code>240 menit = 4 jam</code> aktif + <code>1 jam</code> kalibrasi/istirahat = <code>5 jam</code>. Latihan: Hitung estimasi durasi untuk <code>45</code> klip × <code>3,5 menit</code> ditambah <code>75 menit</code> persiapan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Shot List, Storyboard, dan Daftar Siklus Game'; rincian 'Casting Aktor Mocap dan Kecocokan Proporsi' telah ditutup pada Bab 5A, sedangkan kelanjutan menuju 'Properti Dummy, Markah Lantai, dan Pengukuran Ruang Nyata' dibahas pada Bab 5C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5A (Casting Aktor Mocap dan Kecocokan Proporsi) dan menjadi landasan langsung bagi Bab 5C (Properti Dummy, Markah Lantai, dan Pengukuran Ruang Nyata). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Memesan panggung studio tanpa mengurutkan prioritas shot kritis sehingga take penting tertinggal saat waktu habis.</p>
</details>
<details>
<summary><h3>C. Properti Dummy, Markah Lantai, dan Pengukuran Ruang Nyata</h3></summary>
<p><strong>Catatan:</strong> Penyesuaian dimensi kursi, tangga, dan senjata dummy agar cocok persis dengan lingkungan 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur tinggi kursi, lebar pintu, dan panjang gagang properti untuk mencegah kaki/tangan menembus objek 3D.</p>
<h4>Poin bahasan</h4><ul><li>Properti kayu/busa ringan harus memiliki ukuran dan titik pegang sama persis dengan aset 3D final.</li><li>Lakban penanda lantai membantu aktor berhenti di titik koordinat sesuai kamera virtual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Toleransi ukuran properti ideal: <code>±1–2 cm</code> dari model CAD/3D.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang marker tracking pada properti bergerak (kursi, pedang, cangkir) agar posisinya terekam sinkron dengan aktor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kursi dummy di studio setinggi <code>45 cm</code> sementara model kursi di game <code>52 cm</code>, saat retargeting bokong aktor akan tenggelam <code>7 cm</code> ke dudukan. Latihan: Jelaskan mengapa pintu atau tembok di panggung sebaiknya memakai rangka tipis (wireframe) tanpa panel penuh.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Properti Dummy, Markah Lantai, dan Pengukuran Ruang Nyata'; rincian 'Shot List, Storyboard, dan Daftar Siklus Game' telah ditutup pada Bab 5B, sedangkan kelanjutan menuju 'Pengarahan Aktor, Briefing Keamanan, dan Stamina' dibahas pada Bab 5D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5B (Shot List, Storyboard, dan Daftar Siklus Game) dan menjadi landasan langsung bagi Bab 5D (Pengarahan Aktor, Briefing Keamanan, dan Stamina). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Memakai properti dinding papan masif yang menutup pandangan kamera inframerah dari pinggang ke bawah.</p>
</details>
<details>
<summary><h3>D. Pengarahan Aktor, Briefing Keamanan, dan Stamina</h3></summary>
<p><strong>Catatan:</strong> Teknik komunikasi sutradara agar gerak aktor terbaca jelas di karakter 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberi arahan pose siluet, jeda akting, serta memastikan panggung aman dari bahaya jatuh.</p>
<h4>Poin bahasan</h4><ul><li>Aktor tanpa kostum asli cenderung melebihkan gerak pelan atau menyentuh tubuh lebih dekat dari ketebalan armor 3D.</li><li>Pakaian tebal karakter (bahu baja/jubah) harus disimulasikan memakai bantalan busa agar tangan tidak menembus bahu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas kelelahan: sisipkan istirahat singkat <code>5–10 menit</code> tiap <code>60 menit</code> koreografi berat.</p>
<h4>Rumus &amp; prosedur</h4><p>Arahkan aktor untuk melihat tampilan real-time avatar di layar monitor agar langsung memahami ketebalan karakter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memberi bantalan busa setebal <code>8 cm</code> di bahu aktor mencegah lengan menembus armor ksatria di <code>90%</code> take tempur. Latihan: Sebutkan 2 risiko keamanan saat aktor mengenakan helm HMC dalam adegan lari cepat.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pengarahan Aktor, Briefing Keamanan, dan Stamina'; rincian 'Properti Dummy, Markah Lantai, dan Pengukuran Ruang Nyata' telah ditutup pada Bab 5C, sedangkan kelanjutan menuju 'Pencatatan Tracking Log (Script Supervisor Mocap)' dibahas pada Bab 5E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5C (Properti Dummy, Markah Lantai, dan Pengukuran Ruang Nyata) dan menjadi landasan langsung bagi Bab 5E (Pencatatan Tracking Log (Script Supervisor Mocap)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Memaksa aktor melakukan adegan aksi penuh berulang kali tanpa pemanasan atau matras pengaman.</p>
</details>
<details>
<summary><h3>E. Pencatatan Tracking Log (Script Supervisor Mocap)</h3></summary>
<p><strong>Catatan:</strong> Dokumentasi pilihan take terbaik (circle take), catatan teknis, dan masalah oklusi di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisi tabel log digital secara langsung saat take selesai agar proses cleanup langsung fokus ke take terpilih.</p>
<h4>Poin bahasan</h4><ul><li>Hanya 20–30% take yang biasanya terpilih untuk masuk tahap cleanup penuh.</li><li>Catatan singkat seperti 'kaki kiri geser di f120' menghemat jam kerja operator pascaproduksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kolom wajib log: <code>Take_ID, Timecode_In/Out, Status (OK/Select/NG), Notes, Prop_Used</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai take <em>Select</em> di panggung sesudah sutradara dan operator mengonfirmasi data tidak mengalami oklusi berat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>100</code> take yang direkam dalam satu hari, menandai <code>35</code> take sebagai <em>Select</em> memangkas waktu cleanup hingga <code>65%</code>. Latihan: Buat format baris contoh untuk 1 take adegan melompat melewati meja.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pencatatan Tracking Log (Script Supervisor Mocap)'; rincian 'Pengarahan Aktor, Briefing Keamanan, dan Stamina' telah ditutup pada Bab 5D, sedangkan kelanjutan menuju 'Format C3D: Data Marker Mentah dan Analog' dibahas pada Bab 6A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5D (Pengarahan Aktor, Briefing Keamanan, dan Stamina) dan menjadi landasan langsung bagi Bab 6A (Format C3D: Data Marker Mentah dan Analog). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengakhiri sesi rekaman tanpa mencatat take mana yang disetujui sutradara.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Format Berkas dan Struktur Data Motion Capture</h2></summary>
<p><strong>Catatan:</strong> Membedah anatomi berkas C3D (point cloud mentah), BVH (hierarki & rotasi), FBX, dan glTF/USD beserta konversi sumbu dan FPS.</p>
<details>
<summary><h3>A. Format C3D: Data Marker Mentah dan Analog</h3></summary>
<p><strong>Catatan:</strong> Standar biner untuk menyimpan lintasan 3D marker, residual, dan sinyal analog tersinkronisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca isi blok data C3D untuk kebutuhan re-solve kerangka di luar aplikasi perekam awal.</p>
<h4>Poin bahasan</h4><ul><li>C3D menyimpan koordinat <code>(X, Y, Z)</code> tiap marker mentah (bukan sudut rotasi tulang).</li><li>Cocok untuk arsip jangka panjang dan riset biomekanika maupun studio film besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran titik sederhana per frame (float32): <code>N_marker × 16 B</code> (X, Y, Z + residual/flag).</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan berkas <code>.c3d</code> sebagai master arsip sebelum diubah menjadi kerangka tulang (BVH/FBX).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sesi dengan <code>50</code> marker selama <code>10 s</code> pada <code>240 Hz</code> (<code>2.400 frame</code>) membutuhkan data titik sekitar <code>50 × 2.400 × 16 B = 1.920.000 B</code> (<code>1,92 MB</code> desimal). Latihan: Hitung ukuran data titik untuk <code>40</code> marker × <code>1.200 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Format C3D: Data Marker Mentah dan Analog'; rincian 'Pencatatan Tracking Log (Script Supervisor Mocap)' telah ditutup pada Bab 5E, sedangkan kelanjutan menuju 'Format BVH (Biovision Hierarchy): HIERARCHY dan MOTION' dibahas pada Bab 6B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5E (Pencatatan Tracking Log (Script Supervisor Mocap)) dan menjadi landasan langsung bagi Bab 6B (Format BVH (Biovision Hierarchy): HIERARCHY dan MOTION). Sumber: C3D Specification (Motion Lab Systems); Menache (2011).</p>
<h4>Kesalahan umum</h4><p>Menganggap file <code>.c3d</code> dapat langsung diimpor ke state machine game engine tanpa proses solving tulang.</p>
</details>
<details>
<summary><h3>B. Format BVH (Biovision Hierarchy): HIERARCHY dan MOTION</h3></summary>
<p><strong>Catatan:</strong> Anatomi berkas teks sederhana untuk pertukaran hierarki tulang dan urutan rotasi Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menginspeksi serta mendiagnosis urutan sumbu Euler, offset tulang, dan frame time pada file BVH.</p>
<h4>Poin bahasan</h4><ul><li>Bagian <code>HIERARCHY</code> mendefinisikan pohon sendi, <code>OFFSET</code>, dan daftar <code>CHANNELS</code>.</li><li>Bagian <code>MOTION</code> memuat angka baris-demi-frame dan <code>Frame Time</code> dalam detik.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>Frame Time = 1 / FPS</code>; jumlah kolom per baris = total <code>CHANNELS</code> seluruh sendi.</p>
<h4>Rumus &amp; prosedur</h4><p>Buka BVH di editor teks saat terjadi masalah arah rotasi untuk memverifikasi urutan seperti <code>Zrotation Xrotation Yrotation</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kerangka <code>1 root</code> (6 kanal) + <code>22 sendi</code> (3 kanal masing-masing) memiliki total <code>6 + 66 = 72</code> angka per baris frame. Untuk <code>120 frame</code> pada <code>30 FPS</code> (<code>Frame Time: 0.033333</code>), terdapat <code>8.640</code> nilai numerik. Latihan: Hitung jumlah kanal untuk <code>1 root</code> + <code>50 sendi</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Format BVH (Biovision Hierarchy): HIERARCHY dan MOTION'; rincian 'Format C3D: Data Marker Mentah dan Analog' telah ditutup pada Bab 6A, sedangkan kelanjutan menuju 'Format FBX untuk Ekspor Studio dan Game Engine' dibahas pada Bab 6C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6A (Format C3D: Data Marker Mentah dan Analog) dan menjadi landasan langsung bagi Bab 6C (Format FBX untuk Ekspor Studio dan Game Engine). Sumber: Biovision Hierarchy (BVH) Format Specification; Kitagawa & Windsor (2008).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan urutan rotasi Euler per sendi saat mengonversi BVH ke quaternion di kode kustom.</p>
</details>
<details>
<summary><h3>C. Format FBX untuk Ekspor Studio dan Game Engine</h3></summary>
<p><strong>Catatan:</strong> Standar pertukaran industri yang membawa kerangka, mesh, animation take, dan blendshape.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi opsi ekspor FBX (sumbu, skala, FPS, baking, dan tanpa deformasi tak perlu).</p>
<h4>Poin bahasan</h4><ul><li>FBX mendukung banyak animation take dalam satu berkas serta orientasi sumbu otomatis.</li><li>Dapat menyimpan kurva animasi murni (animation-only FBX) tanpa menduplikasi mesh karakter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekspor animation-only memangkas ukuran file dan mempercepat proses impor massal ke Unity/Unreal.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan <em>Bake Animation</em> pada FPS tetap, pilih <em>Binary FBX</em>, dan matikan ekspor kamera/lampu kecuali diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu klip lari <code>60 frame</code> dengan mesh <code>40.000</code> segitiga berukuran <code>12 MB</code>; mengekspor tulang saja menurunkan ukuran menjadi sekitar <code>0,4 MB</code> (hemat <code>96,7%</code>). Latihan: Sebutkan 2 masalah umum jika opsi <em>Apply Transform</em> tidak dicek saat ekspor FBX.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Format FBX untuk Ekspor Studio dan Game Engine'; rincian 'Format BVH (Biovision Hierarchy): HIERARCHY dan MOTION' telah ditutup pada Bab 6B, sedangkan kelanjutan menuju 'Konversi Sumbu Koordinat (Y-Up vs Z-Up) dan Handedness' dibahas pada Bab 6D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6B (Format BVH (Biovision Hierarchy): HIERARCHY dan MOTION) dan menjadi landasan langsung bagi Bab 6D (Konversi Sumbu Koordinat (Y-Up vs Z-Up) dan Handedness). Sumber: Autodesk FBX Documentation; Unreal Engine Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengimpor FBX berisi skala <code>100</code> ke Unreal lalu mengira seluruh bone offset rusak.</p>
</details>
<details>
<summary><h3>D. Konversi Sumbu Koordinat (Y-Up vs Z-Up) dan Handedness</h3></summary>
<p><strong>Catatan:</strong> Penyelarasan orientasi antara Maya, Blender, MotionBuilder, Unity, dan Unreal Engine.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan matriks konversi sumbu tanpa membalik urutan rotasi atau menukar kiri/kanan.</p>
<h4>Poin bahasan</h4><ul><li>Maya/Unity/glTF memakai konvensi <code>Y-up</code> (Maya/glTF right-handed, Unity left-handed).</li><li>Blender memakai <code>Z-up</code> right-handed; Unreal Engine memakai <code>Z-up</code> left-handed.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rotasi Y-up ke Z-up (right-handed): putar <code>+90°</code> di sekitar sumbu X: <code>(x, y, z) → (x, -z, y)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji selalu arah hadap karakter (depan = +Z/+X/+Y) memakai satu klip pendek berjalan lurus sebelum konversi massal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Titik <code>(1, 2, 3)</code> pada Y-up yang diputar <code>+90°</code> sekitar X berpindah ke <code>(1, -3, 2)</code> di Z-up. Latihan: Ke manakah vektor atas <code>(0, 1, 0)</code> berpindah setelah rotasi tersebut?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Konversi Sumbu Koordinat (Y-Up vs Z-Up) dan Handedness'; rincian 'Format FBX untuk Ekspor Studio dan Game Engine' telah ditutup pada Bab 6C, sedangkan kelanjutan menuju 'Sampling Ulang (Resampling) Laju Frame: 120 Hz ke 24/30/60 FPS' dibahas pada Bab 6E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6C (Format FBX untuk Ekspor Studio dan Game Engine) dan menjadi landasan langsung bagi Bab 6E (Sampling Ulang (Resampling) Laju Frame: 120 Hz ke 24/30/60 FPS). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Membalik skala menjadi <code>-1</code> pada satu sumbu untuk membetulkan orientasi karena memicu normal terbalik dan gimbal terbalik.</p>
</details>
<details>
<summary><h3>E. Sampling Ulang (Resampling) Laju Frame: 120 Hz ke 24/30/60 FPS</h3></summary>
<p><strong>Catatan:</strong> Pengurangan kepadatan keyframe dari perangkat tangkap cepat ke standar produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan resampling menggunakan interpolasi SLERP quaternion agar tidak muncul pembalikan sumbu.</p>
<h4>Poin bahasan</h4><ul><li>Merekam di 120 Hz memberi informasi tumbukan tajam yang tetap berguna sebelum diturunkan ke 24/30/60 FPS.</li><li>Hati-hati terhadap pemotongan frekuensi (aliasing) saat menurunkan laju frame.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio decimasi: <code>step = FPS_sumber / FPS_tujuan</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Filter derau frekuensi tinggi terlebih dahulu pada laju asli, baru lakukan resample ke frame rate target (24/30/60 FPS).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan <code>120 Hz</code> ke <code>30 FPS</code> berarti menyimpan <code>1</code> dari tiap <code>4</code> sampel (pangkas <code>75%</code> jumlah keyframe). Latihan: Hitung persentase pengurangan keyframe saat menurunkan <code>240 Hz</code> ke <code>60 FPS</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Sampling Ulang (Resampling) Laju Frame: 120 Hz ke 24/30/60 FPS'; rincian 'Konversi Sumbu Koordinat (Y-Up vs Z-Up) dan Handedness' telah ditutup pada Bab 6D, sedangkan kelanjutan menuju 'Labeling Marker dan Template Aktor (Skeleton Definition)' dibahas pada Bab 7A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6D (Konversi Sumbu Koordinat (Y-Up vs Z-Up) dan Handedness) dan menjadi landasan langsung bagi Bab 7A (Labeling Marker dan Template Aktor (Skeleton Definition)). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Menginterpolasi sudut Euler secara linier melewati batas <code>±180°</code> yang memicu putaran mendadak 360°.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Solving Kerangka dan Kalibrasi Aktor</h2></summary>
<p><strong>Catatan:</strong> Membahas penerjemahan titik cloud marker menjadi hierarki sendi (labeling, rigid body, T-pose/ROM, dan estimasi panjang tulang).</p>
<details>
<summary><h3>A. Labeling Marker dan Template Aktor (Skeleton Definition)</h3></summary>
<p><strong>Catatan:</strong> Pemberian identitas anatomis unik pada tiap titik 3D hasil rekonstruksi optik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun template skeleton sekali pakai dan mengaudit label yang tertukar (swap).</p>
<h4>Poin bahasan</h4><ul><li>Auto-labeling mencocokkan jarak pasangan marker di panggung terhadap template aktor.</li><li>Satu label yang tertukar di bahu dapat memelintir seluruh lengan selama puluhan frame.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pola penamaan konsisten memakai awalan sisi: <code>L_Shoulder, R_Shoulder, L_Elbow</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi seluruh label pada frame <em>T-pose</em> awal, lalu putar cepat seluruh klip sambil memantau lonjakan garis warna.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika jarak marker bahu ke siku <code>30 cm</code> tiba-tiba melonjak ke <code>65 cm</code> selama <code>1 frame</code>, hampir pasti terjadi swap dengan marker panggul atau aktor lain. Latihan: Sebutkan 2 cara mencegah swap saat dua karakter bersalaman.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Labeling Marker dan Template Aktor (Skeleton Definition)'; rincian 'Sampling Ulang (Resampling) Laju Frame: 120 Hz ke 24/30/60 FPS' telah ditutup pada Bab 6E, sedangkan kelanjutan menuju 'Estimasi Panjang Tulang dan Pusat Sendi (Joint Center)' dibahas pada Bab 7B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6E (Sampling Ulang (Resampling) Laju Frame: 120 Hz ke 24/30/60 FPS) dan menjadi landasan langsung bagi Bab 7B (Estimasi Panjang Tulang dan Pusat Sendi (Joint Center)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menyimpan hasil solve tanpa memperbaiki satu marker yang tertukar selama 5 frame di tengah dialog.</p>
</details>
<details>
<summary><h3>B. Estimasi Panjang Tulang dan Pusat Sendi (Joint Center)</h3></summary>
<p><strong>Catatan:</strong> Penentuan lokasi titik putar sendi internal (seperti engsel bahu dan panggul) dari marker kulit luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai gerakan putar ROM untuk memperkirakan pusat rotasi anatomis sebenarnya.</p>
<h4>Poin bahasan</h4><ul><li>Marker berada di kulit luar, sedangkan poros putar tulang berada beberapa sentimeter di dalam.</li><li>Gerakan lingkaran lengan dan ayunan kaki selama kalibrasi ROM memungkinkan fitting pusat bola sendi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan jari-jari estimasi: <code>e_center = |r_estimasi - r_sebenarnya|</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Minta aktor melakukan gerakan putar pinggul, lutut, dan bahu secara perlahan tanpa membungkuk berlebihan saat ROM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pergeseran marker kulit paha sebesar <code>3 cm</code> terhadap pusat sendi panggul menghasilkan selisih jarak kaki hingga <code>5–6 cm</code> bila radius sendi tidak dikalibrasi. Latihan: Mengapa gerakan fleksi-ekstensi siku lebih mudah diestimasi dibanding bahu?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Estimasi Panjang Tulang dan Pusat Sendi (Joint Center)'; rincian 'Labeling Marker dan Template Aktor (Skeleton Definition)' telah ditutup pada Bab 7A, sedangkan kelanjutan menuju 'T-Pose vs A-Pose sebagai Pose Referensi Kalibrasi' dibahas pada Bab 7C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7A (Labeling Marker dan Template Aktor (Skeleton Definition)) dan menjadi landasan langsung bagi Bab 7C (T-Pose vs A-Pose sebagai Pose Referensi Kalibrasi). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Memakai panjang tulang standar (generic template) tanpa menyesuaikan tinggi badan aktor nyata.</p>
</details>
<details>
<summary><h3>C. T-Pose vs A-Pose sebagai Pose Referensi Kalibrasi</h3></summary>
<p><strong>Catatan:</strong> Perbandingan posisi lengan terentang horizontal dan miring ke bawah untuk solving bahu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pose referensi yang sesuai dengan persyaratan retargeting MotionBuilder, Unreal, dan Unity.</p>
<h4>Poin bahasan</h4><ul><li>T-pose (lengan horizontal 90°) memudahkan deteksi orientasi sumbu dunia.</li><li>A-pose (lengan turun 30°–45°) lebih natural terhadap struktur otot bahu dan meminimalkan deformasi ketiak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih sudut lengan umum T-pose vs A-pose adalah sekitar <code>30°–45°</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kerangka sumber mocap dan karakter target dicocokkan ke pose referensi yang sama persis sebelum mengaktifkan retargeter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika sumber memakai A-pose <code>40°</code> namun retargeter mengira T-pose <code>0°</code>, kedua lengan karakter akan terangkat kaku <code>40°</code> sepanjang seluruh animasi. Latihan: Sebutkan 2 ciri T-pose yang baik saat aktor direkam di panggung.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'T-Pose vs A-Pose sebagai Pose Referensi Kalibrasi'; rincian 'Estimasi Panjang Tulang dan Pusat Sendi (Joint Center)' telah ditutup pada Bab 7B, sedangkan kelanjutan menuju 'Solving Prop dan Rigid Body Tracking' dibahas pada Bab 7D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7B (Estimasi Panjang Tulang dan Pusat Sendi (Joint Center)) dan menjadi landasan langsung bagi Bab 7D (Solving Prop dan Rigid Body Tracking). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Membiarkan siku menekuk ke belakang (hyperextended) atau telapak tangan miring acak saat T-pose kalibrasi.</p>
</details>
<details>
<summary><h3>D. Solving Prop dan Rigid Body Tracking</h3></summary>
<p><strong>Catatan:</strong> Pelacakan posisi dan orientasi 6 DOF properti kaku memakai sekumpulan marker non-kolinear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan titik pivot model properti 3D dengan sistem koordinat lokal marker cluster.</p>
<h4>Poin bahasan</h4><ul><li>Minimal 3 marker non-kolinear mendefinisikan bidang lokal unik; 4–5 marker memberi redundansi bila 1 tertutup.</li><li>Titik pegang pedang atau cangkir diukur terhadap jarak dari marker cluster.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi dunia prop: <code>T_prop = T_cluster × T_offset</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam prop diam di atas lantai bersama penanda ukur sebelum aksi untuk menetapkan <code>T_offset</code> yang presisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jarak offset <code>0,45 m</code> dari gagang ke ujung pedang memperbesar error rotasi cluster <code>1°</code> menjadi pergeseran ujung pedang sekitar <code>0,45 × sin(1°) ≈ 7,85 mm</code>. Latihan: Hitung pergeseran ujung tongkat sepanjang <code>1,2 m</code> akibat error sudut <code>2°</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Solving Prop dan Rigid Body Tracking'; rincian 'T-Pose vs A-Pose sebagai Pose Referensi Kalibrasi' telah ditutup pada Bab 7C, sedangkan kelanjutan menuju 'Koreksi Orientasi Sendi (Joint Orient & Roll Axis)' dibahas pada Bab 7E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7C (T-Pose vs A-Pose sebagai Pose Referensi Kalibrasi) dan menjadi landasan langsung bagi Bab 7E (Koreksi Orientasi Sendi (Joint Orient & Roll Axis)). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menempatkan 3 marker properti dalam satu garis lurus (kolinear) sehingga sudut puntir (roll) tak terdefinisi.</p>
</details>
<details>
<summary><h3>E. Koreksi Orientasi Sendi (Joint Orient & Roll Axis)</h3></summary>
<p><strong>Catatan:</strong> Penyeragaman arah sumbu putar lokal seluruh rantai tulang agar tidak memicu gimbal lock.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaudit orientasi sumbu primer dan sekunder tulang sebelum mengekspor ke DCC/engine.</p>
<h4>Poin bahasan</h4><ul><li>Salah satu sumbu (biasanya X atau Y) mengarah lurus sepanjang tulang menuju child.</li><li>Konsistensi arah sumbu memudahkan operasi mirroring animasi kiri-ke-kanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konvensi sumbu konsisten mengurangi kebutuhan matriks kompensasi saat blending klip.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tampilan sumbu lokal pada seluruh tulang utama dan perbaiki orientasi yang berputar terbalik di lutut/siku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menukar sumbu lokal <code>Y</code> dan <code>Z</code> di tulang paha kiri membuat mirroring siklus jalan kanan-ke-kiri memutar lutut ke belakang. Latihan: Sebutkan 1 keuntungan praktis menyamakan orientasi <em>finger chain</em> dengan sumbu lentur jari.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Koreksi Orientasi Sendi (Joint Orient & Roll Axis)'; rincian 'Solving Prop dan Rigid Body Tracking' telah ditutup pada Bab 7D, sedangkan kelanjutan menuju 'Pengisian Celah Oklusi (Gap Filling): Linier, Spline, dan Rigid' dibahas pada Bab 8A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7D (Solving Prop dan Rigid Body Tracking) dan menjadi landasan langsung bagi Bab 8A (Pengisian Celah Oklusi (Gap Filling): Linier, Spline, dan Rigid). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Mengubah joint orient setelah animasi sudah di-bake tanpa memproses ulang seluruh kurva rotasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Pembersihan Data (Mocap Cleanup): Gap Filling dan Filtering</h2></summary>
<p><strong>Catatan:</strong> Membahas pengisian celah oklusi, perbaikan spike/pop, penghalusan kurva (Butterworth/Savitzky-Golay), dan penghapusan gimbal flip.</p>
<details>
<summary><h3>A. Pengisian Celah Oklusi (Gap Filling): Linier, Spline, dan Rigid</h3></summary>
<p><strong>Catatan:</strong> Pemilihan metode interpolasi celah marker berdasarkan durasi oklusi dan konteks segmen tubuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambal hilangnya data marker dengan mempertahankan kelengkungan lintasan alami.</p>
<h4>Poin bahasan</h4><ul><li>Interpolasi linier hanya aman untuk celah sangat pendek (1–5 frame) karena meratakan kurva kecepatan.</li><li>Spline kubik baik untuk celah sedang; <em>rigid/pattern fill</em> memakai marker tetangga di tulang yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan interpolasi linier: <code>p(t) = p_0 + ((t - t_0)/(t_1 - t_0))(p_1 - p_0)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritaskan <em>rigid fill</em> untuk marker panggul/kepala yang punya 3+ tetangga kaku, baru spline untuk pergelangan tangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Celah <code>12 frame</code> saat tangan bergerak melengkung di atas bahu: interpolasi linier memotong lurus lintasan ke dalam bahu, sedangkan spline/pattern fill mempertahankan busur luarnya. Latihan: Kapan <em>rigid fill</em> tidak boleh dipakai?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pengisian Celah Oklusi (Gap Filling): Linier, Spline, dan Rigid'; rincian 'Koreksi Orientasi Sendi (Joint Orient & Roll Axis)' telah ditutup pada Bab 7E, sedangkan kelanjutan menuju 'Deteksi dan Penghapusan Spike / Popping' dibahas pada Bab 8B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7E (Koreksi Orientasi Sendi (Joint Orient & Roll Axis)) dan menjadi landasan langsung bagi Bab 8B (Deteksi dan Penghapusan Spike / Popping). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengisi celah 100 frame dengan garis lurus sehingga karakter meluncur kaku melintasi ruangan.</p>
</details>
<details>
<summary><h3>B. Deteksi dan Penghapusan Spike / Popping</h3></summary>
<p><strong>Catatan:</strong> Identifikasi lonjakan percepatan tak wajar akibat salah label atau gangguan kilat inframerah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan frame outlier secara otomatis memakai ambang kecepatan sudut atau akselerasi.</p>
<h4>Poin bahasan</h4><ul><li>Lonjakan 1–2 frame muncul sebagai garis vertikal tajam pada Graph Editor.</li><li>Umumnya lebih cepat menghapus key outlier lalu menginterpolasi ulang daripada meredam seluruh klip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deteksi lonjakan: <code>|a_t| = |p_{t+1} - 2p_t + p_{t-1}| / Δt² > a_max</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tampilan kurva turunan (kecepatan/percepatan) untuk menandai seluruh lonjakan tajam sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika posisi marker bergerak <code>0,01 m/frame</code> lalu tiba-tiba meloncat <code>0,25 m</code> dalam <code>1 frame</code> pada <code>120 Hz</code>, kecepatannya terbaca <code>30 m/s</code> — jelas merupakan spike data. Latihan: Berapa kecepatan pada contoh yang sama bila laju rekam <code>60 Hz</code>?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Deteksi dan Penghapusan Spike / Popping'; rincian 'Pengisian Celah Oklusi (Gap Filling): Linier, Spline, dan Rigid' telah ditutup pada Bab 8A, sedangkan kelanjutan menuju 'Filter Penghalusan Kurva: Moving Average, Gaussian, dan Butterworth' dibahas pada Bab 8C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8A (Pengisian Celah Oklusi (Gap Filling): Linier, Spline, dan Rigid) dan menjadi landasan langsung bagi Bab 8C (Filter Penghalusan Kurva: Moving Average, Gaussian, dan Butterworth). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Menerapkan filter smoothing global kuat untuk menekan 1 spike sehingga seluruh gerak tajam lain ikut lembek.</p>
</details>
<details>
<summary><h3>C. Filter Penghalusan Kurva: Moving Average, Gaussian, dan Butterworth</h3></summary>
<p><strong>Catatan:</strong> Penghilangan derau frekuensi tinggi tanpa menghilangkan dinamika hentakan gerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur frekuensi potong (cutoff frequency) filter low-pass berdasarkan karakteristik aksi.</p>
<h4>Poin bahasan</h4><ul><li><em>Moving average</em> sederhana mudah dipakai tetapi memperpendek puncak gerakan cepat.</li><li><em>Butterworth</em> orde rendah dengan pass bolak-balik (zero-phase) menjaga ketepatan waktu puncak gerak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frekuensi gerak manusia umumnya dominan di <code>0,5–8 Hz</code> (cutoff filter khas: <code>6–12 Hz</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan filter lebih lembut pada pergelangan/tangan saat pukulan cepat dan sedikit lebih kuat pada segmen torso yang bergetar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memfilter sinyal lari dengan cutoff <code>3 Hz</code> memotong detail hentakan langkah cepat sehingga gerak terasa melayang, sedangkan cutoff <code>8–10 Hz</code> membersihkan getaran mikro tanpa kehilangan energi. Latihan: Mengapa filter zero-phase tidak menggeser waktu puncak gerak?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Filter Penghalusan Kurva: Moving Average, Gaussian, dan Butterworth'; rincian 'Deteksi dan Penghapusan Spike / Popping' telah ditutup pada Bab 8B, sedangkan kelanjutan menuju 'Euler Filter dan Pencegahan Gimbal Flip' dibahas pada Bab 8D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8B (Deteksi dan Penghapusan Spike / Popping) dan menjadi landasan langsung bagi Bab 8D (Euler Filter dan Pencegahan Gimbal Flip). Sumber: Parent (2012), Computer Animation, ed. 3; Menache (2011).</p>
<h4>Kesalahan umum</h4><p>Menerapkan filter yang sama kuatnya di seluruh tubuh sehingga hentakan tinju dan langkah lari kehilangan ketegasan.</p>
</details>
<details>
<summary><h3>D. Euler Filter dan Pencegahan Gimbal Flip</h3></summary>
<p><strong>Catatan:</strong> Perbaikan lompatan sudut <code>±360°</code> yang tampak tenang di tiap keyframe tetapi merusak motion blur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan Euler unwrap/filter agar kurva rotasi tetap kontinu sebelum rendering atau blending.</p>
<h4>Poin bahasan</h4><ul><li>Sudut <code>+179°</code> dan <code>-179°</code> mewakili orientasi berdekatan namun dipisahkan selisih <code>358°</code> di kurva Euler.</li><li>Lompatan tersebut merusak interpolasi frame antara (subframe motion blur) dan game blending.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Unwrap: pilih kandidat <code>θ_k + 360n</code> yang meminimalkan jarak <code>|θ_k' - θ_{k-1}'|</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu jalankan <em>Euler Filter</em> pada seluruh sendi terpilih setelah mengimpor BVH/FBX atau sesudah retargeting.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rotasi berubah dari <code>175°</code> → <code>-178°</code>; Euler unwrap mengubah <code>-178°</code> menjadi <code>182°</code> sehingga selisih turun dari <code>353°</code> menjadi <code>7°</code>. Latihan: Ubah urutan <code>[170°, -175°, -165°]</code> menjadi bentuk kontinu.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Euler Filter dan Pencegahan Gimbal Flip'; rincian 'Filter Penghalusan Kurva: Moving Average, Gaussian, dan Butterworth' telah ditutup pada Bab 8C, sedangkan kelanjutan menuju 'Preservasi Berat dan Kontak Saat Cleanup' dibahas pada Bab 8E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8C (Filter Penghalusan Kurva: Moving Average, Gaussian, dan Butterworth) dan menjadi landasan langsung bagi Bab 8E (Preservasi Berat dan Kontak Saat Cleanup). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Membiarkan lompatan 360° di kurva rotasi lalu hanya membetulkannya di frame render dengan mematikan motion blur.</p>
</details>
<details>
<summary><h3>E. Preservasi Berat dan Kontak Saat Cleanup</h3></summary>
<p><strong>Catatan:</strong> Menjaga agar proses penghalusan tidak menghapus detail hentakan tumit atau perpindahan berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa hasil cleanup bersama klip mentah sebagai pembanding berdampingan (ghost overlay).</p>
<h4>Poin bahasan</h4><ul><li>Cleanup berlebihan membuat aktor terasa meluncur seperti robot atau boneka di dalam air.</li><li>Area sekitar kontak kaki dan genggaman tangan wajib diamati frame-demi-frame.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih toleransi simpangan rata-rata cleanup terhadap raw idealnya dijaga <code>< 1–2 cm</code> pada sendi utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan skeleton raw warna abu-abu di bawah skeleton clean warna biru untuk langsung melihat kehilangan tenaga gerak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memangkas puncak percepatan hentakan kaki sebesar <code>35%</code> karena over-filtering menghilangkan kesan berat karakter saat mendarat dari lompatan. Latihan: Sebutkan 2 tanda visual data mocap yang mengalami over-smoothing.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Preservasi Berat dan Kontak Saat Cleanup'; rincian 'Euler Filter dan Pencegahan Gimbal Flip' telah ditutup pada Bab 8D, sedangkan kelanjutan menuju 'Pembersihan Data Jari dan Gangguan Properti' dibahas pada Bab 8F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8D (Euler Filter dan Pencegahan Gimbal Flip) dan menjadi landasan langsung bagi Bab 8F (Pembersihan Data Jari dan Gangguan Properti). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menghapus karakter mikro (pergeseran bahu halus, anggukan alami) hanya demi membuat kurva tampak mulus.</p>
</details>
<details>
<summary><h3>F. Pembersihan Data Jari dan Gangguan Properti</h3></summary>
<p><strong>Catatan:</strong> Penanganan khusus getaran halus dan kehilangan data pada segmen kecil berjarak rapat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisolasi layer cleanup tangan dan prop dari rantai lengan utama agar tidak merusak ritme ayunan.</p>
<h4>Poin bahasan</h4><ul><li>Marker kecil pada jari sering bertukar (swap) atau menghilang sesaat di belakang telapak tangan.</li><li>Mengunci pose genggaman standar (grip preset) selama frame memegang sering jauh lebih bersih dibanding memaksa auto-fill.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang praktis: gunakan smoothing terpisah dengan cutoff <code>4–6 Hz</code> khusus jari agar tidak bergetar.</p>
<h4>Rumus &amp; prosedur</h4><p>Salin pose genggaman bersih dari frame terdekat, lalu blend keluar saat jari kembali bergerak bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selama adegan menggenggam botol <code>90 frame</code>, membekukan kurva jari dan hanya menggerakkan pergelangan menghemat <code>75%</code> waktu cleanup tangan. Latihan: Sebutkan 2 tanda visual swap pada marker ibu jari dan telunjuk.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pembersihan Data Jari dan Gangguan Properti'; rincian 'Preservasi Berat dan Kontak Saat Cleanup' telah ditutup pada Bab 8E, sedangkan kelanjutan menuju 'Deteksi Fase Tumpu (Stance Phase) vs Fase Ayun (Swing Phase)' dibahas pada Bab 9A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8E (Preservasi Berat dan Kontak Saat Cleanup) dan menjadi landasan langsung bagi Bab 9A (Deteksi Fase Tumpu (Stance Phase) vs Fase Ayun (Swing Phase)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menjalankan gap fill agresif pada seluruh jari tanpa mengaudit arah tekukan ruas tulang tengah.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Koreksi Kontak Lantai dan Pencegahan Foot Sliding</h2></summary>
<p><strong>Catatan:</strong> Membahas deteksi fase tumpu (stance phase), penguncian IK kaki, pemulihan posisi panggul, serta kontak tangan pada properti.</p>
<details>
<summary><h3>A. Deteksi Fase Tumpu (Stance Phase) vs Fase Ayun (Swing Phase)</h3></summary>
<p><strong>Catatan:</strong> Identifikasi otomatis rentang frame di mana telapak kaki seharusnya terkunci diam di tanah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan ambang ketinggian dan kecepatan telapak untuk memisahkan kontak diam dari langkah ayun.</p>
<h4>Poin bahasan</h4><ul><li>Foot sliding terjadi ketika kaki masih bergerak beberapa sentimeter saat menempel lantai.</li><li>Analisis dilakukan terpisah untuk tumit (heel) dan ujung jari kaki (toe).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indikasi stance: <code>y_foot < y_floor + ε_h</code> dan <code>|v_foot| < ε_v</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Beri tanda (marker/flag) pada setiap interval stance untuk menjadi jangkar penguncian IK.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika tumit menyentuh tanah pada <code>f10</code>, telapak datar <code>f14–f28</code>, dan ujung jari lepas di <code>f34</code>, jangkar lantai berpindah mulus dari tumit ke jari kaki. Latihan: Jelaskan mengapa mengunci satu titik saja di tengah kaki menyebabkan artefak tumit menembus lantai.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Deteksi Fase Tumpu (Stance Phase) vs Fase Ayun (Swing Phase)'; rincian 'Pembersihan Data Jari dan Gangguan Properti' telah ditutup pada Bab 8F, sedangkan kelanjutan menuju 'Penguncian Posisi Kaki dengan IK (Foot Locking)' dibahas pada Bab 9B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8F (Pembersihan Data Jari dan Gangguan Properti) dan menjadi landasan langsung bagi Bab 9B (Penguncian Posisi Kaki dengan IK (Foot Locking)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menerapkan penguncian kaki saat aktor sebenarnya sedang berjalan mundur di atas treadmill atau menaiki tangga.</p>
</details>
<details>
<summary><h3>B. Penguncian Posisi Kaki dengan IK (Foot Locking)</h3></summary>
<p><strong>Catatan:</strong> Penerapan Inverse Kinematics dua-tulang untuk menahan pergelangan kaki tepat di titik tumpu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengunci posisi dunia kaki selama fase kontak lalu melepaskannya bertahap ke mode ayun.</p>
<h4>Poin bahasan</h4><ul><li>Posisi kontak dihitung sebagai rata-rata atau posisi awal tumpuan di sumbu datar (X, Z) dengan <code>Y = 0</code>.</li><li>Pelepasan (blend out) 3–6 frame mencegah lonjakan lutut (knee pop) mendadak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bobot IK: <code>w_IK = 1,0</code> selama kontak penuh; <code>0,0</code> saat melayang.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahankan jarak maksimum panggul-ke-kaki di bawah <code>98%</code> panjang total paha+betis agar lutut tidak mengunci lurus kaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika panjang paha <code>45 cm</code> + betis <code>45 cm = 90 cm</code>, membatasi jarak maksimum pinggul-pergelangan ke <code>88,2 cm</code> (<code>98%</code>) menghindari efek <em>knee snapping</em>. Latihan: Hitung jarak aman maksimum jika total panjang kaki karakter <code>100 cm</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Penguncian Posisi Kaki dengan IK (Foot Locking)'; rincian 'Deteksi Fase Tumpu (Stance Phase) vs Fase Ayun (Swing Phase)' telah ditutup pada Bab 9A, sedangkan kelanjutan menuju 'Kompensasi Ketinggian Lantai dan Penyesuaian Panggul' dibahas pada Bab 9C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9A (Deteksi Fase Tumpu (Stance Phase) vs Fase Ayun (Swing Phase)) dan menjadi landasan langsung bagi Bab 9C (Kompensasi Ketinggian Lantai dan Penyesuaian Panggul). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kaki mengunci lurus sempurna (100% ekstensi) yang memicu bunyi/tampilan hentakan lutut kasar.</p>
</details>
<details>
<summary><h3>C. Kompensasi Ketinggian Lantai dan Penyesuaian Panggul</h3></summary>
<p><strong>Catatan:</strong> Menurunkan panggul sedikit bila karakter target lebih pendek atau jarak kaki melampaui jangkauan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeimbangkan offset vertikal panggul agar kedua kaki tetap menempel tanpa menembus tanah.</p>
<h4>Poin bahasan</h4><ul><li>Penguncian kaki tanpa menyesuaikan tinggi panggul menyebabkan lutut selalu tertarik lurus atau kaki terangkat.</li><li>Menjaga ketinggian pusat massa tetap mulus mencegah goyangan vertikal buatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika jarak panggul-ke-tumpuan <code>d > 0,98 L_leg</code>, turunkan panggul sebesar <code>Δy = d - 0,98 L_leg</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan penyesuaian tinggi panggul secara halus memakai filter di sekitar batas rentang kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter membentangkan langkah lebar dengan jarak <code>93 cm</code> pada kaki <code>90 cm</code>, menurunkan panggul sekitar <code>4,8 cm</code> (<code>93 - 88,2</code>) mengembalikan tekukan lutut wajar. Latihan: Apa dampak menurunkan panggul hanya pada 1 frame kontak?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kompensasi Ketinggian Lantai dan Penyesuaian Panggul'; rincian 'Penguncian Posisi Kaki dengan IK (Foot Locking)' telah ditutup pada Bab 9B, sedangkan kelanjutan menuju 'Mengatasi Foot Sliding Akibat Retargeting Beda Tinggi' dibahas pada Bab 9D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9B (Penguncian Posisi Kaki dengan IK (Foot Locking)) dan menjadi landasan langsung bagi Bab 9D (Mengatasi Foot Sliding Akibat Retargeting Beda Tinggi). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menggeser seluruh kerangka ke bawah secara konstan sehingga saat melompat kaki tetap menempel tanah.</p>
</details>
<details>
<summary><h3>D. Mengatasi Foot Sliding Akibat Retargeting Beda Tinggi</h3></summary>
<p><strong>Catatan:</strong> Penyesuaian kecepatan translasi akar (root speed) mengikuti rasio panjang tungkai target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menskalakan perpindahan horizontal root karakter agar langkah kaki selaras dengan tanah.</p>
<h4>Poin bahasan</h4><ul><li>Jika karakter pendek memakai translasi root aktor tinggi tanpa penskalaan, setiap langkahnya akan meluncur jauh.</li><li>Penyesuaian rasio <code>L_leg_target / L_leg_source</code> menjaga kecepatan langkah tetap proporsional.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>p_root_target = p_root_source × (L_leg_target / L_leg_source)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan penskalaan translasi root sebelum menerapkan kunci kontak IK terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aktor memiliki panjang kaki <code>0,90 m</code> melangkah <code>1,80 m</code> per detik; karakter berpanjang kaki <code>0,60 m</code> (rasio <code>0,667</code>) harus melaju <code>1,20 m/s</code> agar tidak selip. Latihan: Hitung kecepatan root yang tepat untuk karakter berkaki <code>1,08 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Mengatasi Foot Sliding Akibat Retargeting Beda Tinggi'; rincian 'Kompensasi Ketinggian Lantai dan Penyesuaian Panggul' telah ditutup pada Bab 9C, sedangkan kelanjutan menuju 'Penguncian Kontak Tangan dan Genggaman Properti' dibahas pada Bab 9E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9C (Kompensasi Ketinggian Lantai dan Penyesuaian Panggul) dan menjadi landasan langsung bagi Bab 9E (Penguncian Kontak Tangan dan Genggaman Properti). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menskalakan rotasi sendi bersamaan dengan translasi root ketika hanya panjang tulang yang berbeda.</p>
</details>
<details>
<summary><h3>E. Penguncian Kontak Tangan dan Genggaman Properti</h3></summary>
<p><strong>Catatan:</strong> Penanganan interaksi tangan dengan meja, gagang pintu, atau karakter lain agar tidak melayang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan space switching sementara (constraint parent ke prop) selama fase memegang.</p>
<h4>Poin bahasan</h4><ul><li>Selama tangan memegang benda kaku, posisi relatif tangan terhadap benda harus konstan.</li><li>Gunakan blend in/out 4–8 frame saat tangan mulai menggenggam dan melepaskan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi tangan relatif prop: <code>T_hand_in_prop = T_prop⁻¹ × T_hand</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci tangan dengan <em>parent constraint</em> ke prop selama frame pegang, lalu bake kembali ke kontrol IK tangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter memegang cangkir selama <code>f50–f140</code>; membekukan <code>T_hand_in_prop</code> pada <code>f52</code> dan menjaga bobot <code>1,0</code> hingga <code>f138</code> menjamin cangkir tak bergeser sedikit pun. Latihan: Sebutkan 2 risiko jika bobot constraint berubah dari 0 ke 1 dalam 1 frame.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Penguncian Kontak Tangan dan Genggaman Properti'; rincian 'Mengatasi Foot Sliding Akibat Retargeting Beda Tinggi' telah ditutup pada Bab 9D, sedangkan kelanjutan menuju 'Definisi Retargeting: Memindahkan Gerak Antar Proporsi' dibahas pada Bab 10A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9D (Mengatasi Foot Sliding Akibat Retargeting Beda Tinggi) dan menjadi landasan langsung bagi Bab 10A (Definisi Retargeting: Memindahkan Gerak Antar Proporsi). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menyunting posisi tangan di ruang dunia secara manual frame demi frame ketika properti sedang bergerak.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Konsep dan Matematika Dasar Retargeting Karakter</h2></summary>
<p><strong>Catatan:</strong> Membahas pemetaan struktur tulang berbeda, retargeting rotasi lokal vs ruang dunia, kompensasi pose referensi, dan batas anatomi.</p>
<details>
<summary><h3>A. Definisi Retargeting: Memindahkan Gerak Antar Proporsi</h3></summary>
<p><strong>Catatan:</strong> Konsep dasar transfer performa dari kerangka sumber (aktor) ke kerangka target (karakter).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan transfer posisi langsung (raw position) dari retargeting berbasis rotasi dan proporsi.</p>
<h4>Poin bahasan</h4><ul><li>Menyalin posisi sendi mentah merusak bentuk anatomi karakter target karena panjang tulangnya berbeda.</li><li>Retargeting mempertahankan ekspresi rotasi/orientasi serta menormalisasi jarak translasi root.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip transfer lokal: <code>R_target_world = R_source_world × R_offset</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi pasangan tulang yang sama maknanya (source↔target mapping) meski penamaan berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memetakan <code>mixamorig:Hips</code> (sumber) ke <code>pelvis</code> (target) memungkinkan satu perpustakaan klip dipakai oleh 20 desain karakter berbeda. Latihan: Mengapa tulang tambahan (mis. tulang pelengkap armor) tidak perlu dipetakan dari mocap?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Definisi Retargeting: Memindahkan Gerak Antar Proporsi'; rincian 'Penguncian Kontak Tangan dan Genggaman Properti' telah ditutup pada Bab 9E, sedangkan kelanjutan menuju 'Retargeting Ruang Lokal vs Ruang Dunia (World-Space Rotation)' dibahas pada Bab 10B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9E (Penguncian Kontak Tangan dan Genggaman Properti) dan menjadi landasan langsung bagi Bab 10B (Retargeting Ruang Lokal vs Ruang Dunia (World-Space Rotation)). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Menyalin skala kerangka aktor ke karakter target yang akhirnya membuat wajah dan bahu target gepeng.</p>
</details>
<details>
<summary><h3>B. Retargeting Ruang Lokal vs Ruang Dunia (World-Space Rotation)</h3></summary>
<p><strong>Catatan:</strong> Cara kerja offset orientasi saat sumbu istirahat kedua kerangka berbeda arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung quaternion selisih antara pose referensi sumber dan target.</p>
<h4>Poin bahasan</h4><ul><li>Jika orientasi sumbu istirahat kedua rig berbeda, penyalinan sudut lokal langsung akan memutar lengan ke arah salah.</li><li>Perhitungan melalui ruang dunia (melibatkan pose T/A referensi) menghilangkan ketergantungan nama sumbu.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>Δq_ref = q_source_ref⁻¹ ⊗ q_target_ref</code>; evaluasi: <code>q_target(t) = q_source(t) ⊗ Δq_ref</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Bekukan pose referensi kedua kerangka dalam posisi serupa, hitung <code>Δq_ref</code> satu kali, lalu terapkan ke seluruh frame.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika sumbu istirahat bahu sumber mengarah ke <code>+X</code> dan target ke <code>+Z</code> (selisih <code>90°</code> di sumbu Y), <code>Δq_ref</code> menyimpan rotasi <code>-90°</code> agar kedua lengan selalu menunjuk arah dunia sama. Latihan: Apa jadinya bila kedua karakter tidak berada dalam pose referensi serupa saat <code>Δq_ref</code> dihitung?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Retargeting Ruang Lokal vs Ruang Dunia (World-Space Rotation)'; rincian 'Definisi Retargeting: Memindahkan Gerak Antar Proporsi' telah ditutup pada Bab 10A, sedangkan kelanjutan menuju 'Normalisasi Proporsi Tulang dan Pemetaan Rantai Tulang Belakang' dibahas pada Bab 10C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10A (Definisi Retargeting: Memindahkan Gerak Antar Proporsi) dan menjadi landasan langsung bagi Bab 10C (Normalisasi Proporsi Tulang dan Pemetaan Rantai Tulang Belakang). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Memaksa menyamakan orientasi tulang karakter game yang sudah punya ratusan animasi lama.</p>
</details>
<details>
<summary><h3>C. Normalisasi Proporsi Tulang dan Pemetaan Rantai Tulang Belakang</h3></summary>
<p><strong>Catatan:</strong> Strategi memetakan aktor dengan 3 segmen tulang belakang ke karakter dengan 4 atau 5 segmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membagi total rotasi kelengkungan torso secara proporsional ke seluruh segmen tulang belakang target.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan jumlah tulang belakang (spine) dan leher sangat umum antar studio.</li><li>Mengabaikan 1 tulang belakang membuat bahu kaku atau memicu tekukan berlebih di pinggang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembagian sudut merata pada <code>N</code> ruas: <code>θ_i = θ_total / N</code> (atau berbobot dari bawah ke atas).</p>
<h4>Rumus &amp; prosedur</h4><p>Distribusi bobot umum: pinggang bawah <code>30%</code>, tengah <code>40%</code>, dada atas <code>30%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aktor membungkuk total <code>45°</code> pada <code>3</code> ruas (masing-masing <code>15°</code>); saat dipindah ke karakter <code>5</code> ruas, tiap ruas menerima <code>9°</code> agar siluet lengkungan tetap halus. Latihan: Hitung pembagian sudut jika total bungkuk <code>40°</code> dibagi berbobot <code>20% / 30% / 50%</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Normalisasi Proporsi Tulang dan Pemetaan Rantai Tulang Belakang'; rincian 'Retargeting Ruang Lokal vs Ruang Dunia (World-Space Rotation)' telah ditutup pada Bab 10B, sedangkan kelanjutan menuju 'Kompensasi Self-Intersection pada Karakter Lebar atau Gemuk' dibahas pada Bab 10D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10B (Retargeting Ruang Lokal vs Ruang Dunia (World-Space Rotation)) dan menjadi landasan langsung bagi Bab 10D (Kompensasi Self-Intersection pada Karakter Lebar atau Gemuk). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Membuang seluruh gerak tulang tengah sehingga karakter membungkuk patah seperti papan di satu sendi.</p>
</details>
<details>
<summary><h3>D. Kompensasi Self-Intersection pada Karakter Lebar atau Gemuk</h3></summary>
<p><strong>Catatan:</strong> Penyesuaian sudut abduksi bahu dan paha ketika tubuh target lebih besar dari aktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambahkan offset sudut keluar serta batas jangkauan agar tangan tidak menembus pinggul/perut.</p>
<h4>Poin bahasan</h4><ul><li>Aktor bertubuh ramping dapat menempelkan lengan lurus ke sisi panggul.</li><li>Karakter berbaju besi atau berbadan besar memerlukan jarak ekstra agar tangan tidak masuk ke dalam tubuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Offset bahu sederhana: <code>θ_shoulder_out ← θ_shoulder_out + θ_clearance</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan layer koreksi aditif kecil pada klavikula/bahu dan uji saat aktor menyilangkan tangan di dada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambah offset abduksi bahu <code>+8°</code> memberi ruang ekstra sekitar <code>5 cm</code> pada lengan sepanjang <code>36 cm</code> sehingga bebas menembus armor pinggang. Latihan: Sebutkan 2 risiko bila offset abduksi ditambahkan tanpa memeriksa adegan tepuk tangan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kompensasi Self-Intersection pada Karakter Lebar atau Gemuk'; rincian 'Normalisasi Proporsi Tulang dan Pemetaan Rantai Tulang Belakang' telah ditutup pada Bab 10C, sedangkan kelanjutan menuju 'Kualitas Retargeting pada Karakter Stilisasi (Chibi / Monster)' dibahas pada Bab 10E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10C (Normalisasi Proporsi Tulang dan Pemetaan Rantai Tulang Belakang) dan menjadi landasan langsung bagi Bab 10E (Kualitas Retargeting pada Karakter Stilisasi (Chibi / Monster)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengecilkan ketebalan otot karakter target demi menyesuaikan rekaman aktor kurus.</p>
</details>
<details>
<summary><h3>E. Kualitas Retargeting pada Karakter Stilisasi (Chibi / Monster)</h3></summary>
<p><strong>Catatan:</strong> Adaptasi proporsi ekstrem (kepala besar, kaki pendek, lengan panjang) tanpa merusak keterbacaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur bobot retargeting IK vs FK untuk mempertahankan jangkauan tangan dan kontak kaki.</p>
<h4>Poin bahasan</h4><ul><li>Semakin jauh proporsi dari manusia realistis, semakin besar porsi penyuntingan manual yang dibutuhkan.</li><li>Tulang lengan yang sangat panjang cenderung mengayun berlebihan bila hanya menyalin rotasi sudut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada karakter chibi, translasi root sering diskalakan lebih kecil sambil menaikkan amplitudo bob vertikal agar tetap lincah.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan retargeting sebagai <em>blocking pass</em> cepat, lalu haluskan timing dan pose ekstrem memakai layer keyframe.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter chibi memiliki kaki hanya <code>35%</code> tinggi badan (vs <code>50%</code> pada aktor); mengunci langkah dengan IK + mengurangi langkah horizontal <code>30%</code> mencegah kaki terpelintir. Latihan: Kapan gerak kepala karakter berkepala besar perlu dikurangi gain rotasinya?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kualitas Retargeting pada Karakter Stilisasi (Chibi / Monster)'; rincian 'Kompensasi Self-Intersection pada Karakter Lebar atau Gemuk' telah ditutup pada Bab 10D, sedangkan kelanjutan menuju 'Arsitektur Full-Body IK (HumanIK / Control Rig)' dibahas pada Bab 11A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10D (Kompensasi Self-Intersection pada Karakter Lebar atau Gemuk) dan menjadi landasan langsung bagi Bab 11A (Arsitektur Full-Body IK (HumanIK / Control Rig)). Sumber: Menache (2011); Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Menerapkan hasil retargeting mentah 1:1 pada monster empat kaki atau makhluk kartun ekstrem.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Retargeting Lanjutan dengan Full-Body IK dan Constraints</h2></summary>
<p><strong>Catatan:</strong> Membahas solver HumanIK/IK Retargeter, penguncian efektor tangan-kaki, pencocokan jangkauan, dan kompensasi gerak ruang kerja.</p>
<details>
<summary><h3>A. Arsitektur Full-Body IK (HumanIK / Control Rig)</h3></summary>
<p><strong>Catatan:</strong> Pemisahan antara skeleton sumber, karakter perantara (effector rig), dan kerangka deformasi target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur bobot Reach T (translasi) dan Reach R (rotasi) untuk mempertahankan kontak penting saat retargeting.</p>
<h4>Poin bahasan</h4><ul><li>Full-Body IK memungkinkan menarik pergelangan tangan ke target dunia sembari bahu dan tulang belakang ikut menyesuaikan.</li><li>Efektor kaki dan tangan dapat diberi bobot berbeda sesuai konteks adegan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter utama efektor: <code>Reach T ∈ [0,1]</code> dan <code>Reach R ∈ [0,1]</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Setel <code>Reach T = 1,0</code> pada telapak kaki saat berdiri di lantai dan <code>0,0–0,3</code> pada tangan yang berayun bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter membungkuk mengambil kotak, menyetel <code>Reach T = 1,0</code> pada tangan kanan menarik torso target tepat ke posisi kotak meski lengan target lebih pendek <code>8 cm</code>. Latihan: Jelaskan mengapa menyetel <code>Reach T = 1,0</code> di seluruh tubuh sekaligus membuat pose kaku.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Arsitektur Full-Body IK (HumanIK / Control Rig)'; rincian 'Kualitas Retargeting pada Karakter Stilisasi (Chibi / Monster)' telah ditutup pada Bab 10E, sedangkan kelanjutan menuju 'Retargeting Multi-Aktor dan Interaksi Kontak' dibahas pada Bab 11B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10E (Kualitas Retargeting pada Karakter Stilisasi (Chibi / Monster)) dan menjadi landasan langsung bagi Bab 11B (Retargeting Multi-Aktor dan Interaksi Kontak). Sumber: Autodesk MotionBuilder HumanIK Documentation.</p>
<h4>Kesalahan umum</h4><p>Memakai karakter perantara dengan bone roll berbeda tanpa mengaktifkan auto-alignment di awal.</p>
</details>
<details>
<summary><h3>B. Retargeting Multi-Aktor dan Interaksi Kontak</h3></summary>
<p><strong>Catatan:</strong> Penanganan adegan pelukan, jabat tangan, atau pertarungan dua karakter dengan tinggi berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan titik temu bersama (shared contact anchor) untuk mempertahankan kontak kedua karakter.</p>
<h4>Poin bahasan</h4><ul><li>Jika dua aktor berjarak sama tinggi lalu dipindahkan ke karakter berbeda tinggi, tangan mereka langsung meleset.</li><li>Titik kontak ruang dunia dipilih di tengah atau mengikuti karakter berprioritas lebih tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik kontak kompromi: <code>p_kontak = lerp(p_A, p_B, w)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci posisi tangan kedua karakter pada <code>p_kontak</code> memakai parent constraint sementara saat frame interaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter tinggi (<code>1,95 m</code>) berjabat tangan dengan karakter pendek (<code>1,55 m</code>); menempatkan titik kontak pada tinggi <code>1,00 m</code> membuat kedua siku membentuk sudut nyaman tanpa saling tembus. Latihan: Sebutkan 2 contoh interaksi multi-aktor yang gagal bila hanya memakai FK retargeting.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Retargeting Multi-Aktor dan Interaksi Kontak'; rincian 'Arsitektur Full-Body IK (HumanIK / Control Rig)' telah ditutup pada Bab 11A, sedangkan kelanjutan menuju 'IK Retargeter di Unreal Engine 5' dibahas pada Bab 11C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11A (Arsitektur Full-Body IK (HumanIK / Control Rig)) dan menjadi landasan langsung bagi Bab 11C (IK Retargeter di Unreal Engine 5). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Meretarget dua aktor secara terpisah tanpa memutar ulang kedua karakter bersamaan dalam satu scene review.</p>
</details>
<details>
<summary><h3>C. IK Retargeter di Unreal Engine 5</h3></summary>
<p><strong>Catatan:</strong> Alur kerja IK Rig, penentuan Retarget Chains, dan perbandingan pose otomatis di Unreal Engine 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi rantai tulang (Spine, LeftArm, RightLeg) serta strategi <em>Translation Mode</em> di UE5.</p>
<h4>Poin bahasan</h4><ul><li>Unreal Engine 5 memisahkan definisi rantai tulang (<em>IK Rig</em>) dari aturan transfer (<em>IK Retargeter</em>).</li><li>Mode translasi <em>Globally Scaled</em> menyesuaikan tinggi langkah secara otomatis sesuai rasio pinggul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rantai minimal humanoid: <code>Root, Spine, Head, Left/Right Arm, Left/Right Leg, Left/Right Fingers</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah pose istirahat sumber/target di <em>Edit Retarget Pose</em> hingga tumpang tindih sudut bahu/lengan tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>PelvisHeight_target / PelvisHeight_source = 1,12</code>, mode <em>Globally Scaled</em> otomatis menaikkan tinggi langkah <code>12%</code> sehingga karakter jangkung tidak menekuk lutut permanen. Latihan: Jelaskan perbedaan mode translasi <em>None</em> vs <em>Globally Scaled</em> pada tulang panggul.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'IK Retargeter di Unreal Engine 5'; rincian 'Retargeting Multi-Aktor dan Interaksi Kontak' telah ditutup pada Bab 11B, sedangkan kelanjutan menuju 'Humanoid Avatar Retargeting di Unity' dibahas pada Bab 11D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11B (Retargeting Multi-Aktor dan Interaksi Kontak) dan menjadi landasan langsung bagi Bab 11D (Humanoid Avatar Retargeting di Unity). Sumber: Unreal Engine Documentation (IK Rig & IK Retargeter).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan <em>Root Motion</em> settings saat meretarget klip lari yang akan dipakai di game.</p>
</details>
<details>
<summary><h3>D. Humanoid Avatar Retargeting di Unity</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan ruang otot ternormalisasi (Muscle Space) Unity untuk berbagi animasi lintas karakter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kerangka ke profil Unity Humanoid dan mengatur batas rentang sendi otot.</p>
<h4>Poin bahasan</h4><ul><li>Unity mengonversi rotasi tulang menjadi nilai otot ternormalisasi <code>[-1, +1]</code>.</li><li>Memungkinkan satu klip berjalan dipakai di ratusan karakter indie tanpa konfigurasi berulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>w_muscle ∈ [-1, 1]</code> memetakan rentang anatomis minimum hingga maksimum per sendi.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi seluruh tulang wajib berwarna hijau di jendela <em>Configure Avatar</em> dan aktifkan <em>Foot IK</em> pada state Animator.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Nilai <code>LeftUpperLeg Front-Back = +0,5</code> mengayunkan kaki depan secara proporsional baik untuk ksatria tinggi maupun karakter pendek. Latihan: Apa dampak bila tulang <em>Chest</em> dibiarkan kosong pada avatar Unity?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Humanoid Avatar Retargeting di Unity'; rincian 'IK Retargeter di Unreal Engine 5' telah ditutup pada Bab 11C, sedangkan kelanjutan menuju 'Retargeting di Blender (Auto-Rig Pro / Rokoko / Constraints)' dibahas pada Bab 11E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11C (IK Retargeter di Unreal Engine 5) dan menjadi landasan langsung bagi Bab 11E (Retargeting di Blender (Auto-Rig Pro / Rokoko / Constraints)). Sumber: Unity Documentation (Humanoid Animation Retargeting).</p>
<h4>Kesalahan umum</h4><p>Menggunakan mode <em>Humanoid</em> pada karakter dengan proporsi sangat aneh atau lebih dari dua kaki.</p>
</details>
<details>
<summary><h3>E. Retargeting di Blender (Auto-Rig Pro / Rokoko / Constraints)</h3></summary>
<p><strong>Catatan:</strong> Pemetaan kerangka mocap ke rig produksi Blender (Rigify/custom) memakai constraint dan baking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan pose istirahat selaras, mengonfigurasi tulang pemetaan, dan mem-bake ke layer kontrol FK/IK.</p>
<h4>Poin bahasan</h4><ul><li>Mocap masuk ke tulang deformasi sementara animator bekerja di kontrol Rigify/custom.</li><li>Proses baking memindahkan hasil constraint ke keyframe bersih lalu melepas constraint sumber.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan kerja: Impor BVH/FBX → Match Rest Pose → Map Bone List → Bake to Control Rig → Clean/Polish.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan <em>Visual Keying</em> dan aktifkan opsi <em>Overwrite Current Action</em> pada salinan baru (jaga aksi asli).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memetakan <code>24</code> tulang inti BVH ke Rigify dan mem-bake <code>240 frame</code> pada <code>30 FPS</code> membutuhkan waktu di bawah <code>10 detik</code> di workstation standar. Latihan: Mengapa constraint sumber harus dimatikan setelah baking ke kontrol rig?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Retargeting di Blender (Auto-Rig Pro / Rokoko / Constraints)'; rincian 'Humanoid Avatar Retargeting di Unity' telah ditutup pada Bab 11D, sedangkan kelanjutan menuju 'Animation Layers (Override vs Additive)' dibahas pada Bab 12A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11D (Humanoid Avatar Retargeting di Unity) dan menjadi landasan langsung bagi Bab 12A (Animation Layers (Override vs Additive)). Sumber: Blender Manual (Armature Constraints & Bake Action).</p>
<h4>Kesalahan umum</h4><p>Membiarkan constraint retarget aktif terus saat animator mencoba memodifikasi keyframe tangan secara manual.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Penyuntingan Non-Destruktif, Blending, dan Polishing</h2></summary>
<p><strong>Catatan:</strong> Membahas Animation Layers, pemotongan dan penggabungan klip (motion stitching), retiming, serta penyesuaian akting artistik di atas data mocap.</p>
<details>
<summary><h3>A. Animation Layers (Override vs Additive)</h3></summary>
<p><strong>Catatan:</strong> Pengubahan pose atau offset sudut tanpa menghancurkan kurva mocap asli di layer dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan koreksi teknis (offset bahu, lutut) dari polesan artistik (kepala menoleh, kepalan tangan).</p>
<h4>Poin bahasan</h4><ul><li>Layer dasar (Base) menyimpan data mocap bersih bersifat read-only.</li><li>Layer <em>Additive</em> menambahkan selisih rotasi (mis. <code>+10°</code> bahu) sementara <em>Override</em> mengganti penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Evaluasi additive: <code>q_final = q_base ⊗ q_add^w</code> dengan bobot <code>w ∈ [0,1]</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan keyframe nol di awal dan akhir rentang koreksi agar offset hanya aktif saat dibutuhkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter perlu menoleh <code>20°</code> ke kiri pada <code>f50–f90</code>; buat layer additive dengan bobot <code>0→1</code> pada <code>f42–f50</code>, tahan <code>f50–f90</code>, lalu turun <code>1→0</code> pada <code>f90–f98</code>. Latihan: Sebutkan 2 keuntungan menggunakan additive layer dibandingkan mengubah base curve langsung.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Animation Layers (Override vs Additive)'; rincian 'Retargeting di Blender (Auto-Rig Pro / Rokoko / Constraints)' telah ditutup pada Bab 11E, sedangkan kelanjutan menuju 'Pemotongan dan Penggabungan Klip (Motion Stitching / Blending)' dibahas pada Bab 12B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11E (Retargeting di Blender (Auto-Rig Pro / Rokoko / Constraints)) dan menjadi landasan langsung bagi Bab 12B (Pemotongan dan Penggabungan Klip (Motion Stitching / Blending)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menumpuk 10 layer koreksi tanpa memberi nama deskriptif sehingga sulit melacak sumber konflik pose.</p>
</details>
<details>
<summary><h3>B. Pemotongan dan Penggabungan Klip (Motion Stitching / Blending)</h3></summary>
<p><strong>Catatan:</strong> Penyambungan dua take terpisah menjadi satu sekuens mulus tanpa lompatan posisi atau kecepatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan root transform di titik transisi lalu menjalankan cross-fade bobot antar kedua klip.</p>
<h4>Poin bahasan</h4><ul><li>Menempelkan dua klip secara acak memicu lompatan koordinat panggul dan arah hadap.</li><li>Area tumpang tindih (overlap) 10–24 frame cukup mulus untuk transisi berdiri/berjalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>p_blend(t) = (1 - α(t)) p_A(t) + α(t) p_B(t)</code> dengan kurva smoothstep <code>α(u) = 3u² - 2u³</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selaraskan posisi X/Z dan arah yaw <em>root</em> Klip B agar menumpuk persis di posisi akhir Klip A sebelum cross-fade.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transisi <code>16 frame</code> pada <code>30 FPS</code> (<code>0,53 s</code>) antara <em>walk</em> dan <em>stop</em> memberi nilai <code>α = 0,5</code> di tengah overlap (<code>frame 8</code>). Latihan: Hitung nilai smoothstep <code>α(0,25)</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pemotongan dan Penggabungan Klip (Motion Stitching / Blending)'; rincian 'Animation Layers (Override vs Additive)' telah ditutup pada Bab 12A, sedangkan kelanjutan menuju 'Membuat Loop Seamless dari Rekaman Mocap Linear' dibahas pada Bab 12C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12A (Animation Layers (Override vs Additive)) dan menjadi landasan langsung bagi Bab 12C (Membuat Loop Seamless dari Rekaman Mocap Linear). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Melakukan cross-fade saat kedua kaki berada di fase berlawanan sehingga kaki kiri menyatu meluncur melewati kaki kanan.</p>
</details>
<details>
<summary><h3>C. Membuat Loop Seamless dari Rekaman Mocap Linear</h3></summary>
<p><strong>Catatan:</strong> Pengubahan rekaman berjalan lurus 3 detik menjadi siklus berulang mulus untuk game.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih dua frame dengan pose/fase identik lalu meratakan selisih posisi dan kecepatan ujung ke awal.</p>
<h4>Poin bahasan</h4><ul><li>Siklus ideal dimulai dan berakhir di fase kontak tumit kaki yang sama persis.</li><li>Pergeseran horizontal root dapat dikunci ke 0 (<em>in-place</em>) atau diekstrak menjadi <em>root motion</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih loop <code>Δq = q_end⁻¹ ⊗ q_start</code> dikompensasikan halus sepanjang siklus.</p>
<h4>Rumus &amp; prosedur</h4><p>Pangkas tepat pada kontak kaki kiri → satu langkah penuh kanan → satu frame sebelum kontak kiri berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus jalan <code>30 frame</code> (<code>1,0 s @ 30 FPS</code>), frame <code>1</code> hingga <code>30</code> membentuk loop utuh; jangan menyalin pose frame <code>1</code> ke frame <code>30</code> agar tidak diam 2 frame berturut-turut. Latihan: Apa ciri visual bila klip jalan kurang kompensasi rotasi di titik sambung?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Membuat Loop Seamless dari Rekaman Mocap Linear'; rincian 'Pemotongan dan Penggabungan Klip (Motion Stitching / Blending)' telah ditutup pada Bab 12B, sedangkan kelanjutan menuju 'Retiming dan Penekanan Tempo Akting' dibahas pada Bab 12D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12B (Pemotongan dan Penggabungan Klip (Motion Stitching / Blending)) dan menjadi landasan langsung bagi Bab 12D (Retiming dan Penekanan Tempo Akting). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Memotong klip hanya berdasarkan jumlah frame bulat tanpa memeriksa kesamaan fase langkah kiri dan kanan.</p>
</details>
<details>
<summary><h3>D. Retiming dan Penekanan Tempo Akting</h3></summary>
<p><strong>Catatan:</strong> Mempercepat atau memperlambat bagian tertentu rekaman agar terasa lebih tegas dan sinematik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kurva time-warp non-linier tanpa merusak kecepatan kontak kaki yang sudah terkunci.</p>
<h4>Poin bahasan</h4><ul><li>Gerak nyata manusia kadang terasa datar saat dipindahkan ke layar 3D.</li><li>Mempercepat pukulan 10–15% dan menambah jeda antisipasi 2–4 frame meningkatkan daya baca aksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemetaan waktu: <code>t_eval = f_warp(t_out)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan retiming sebelum penguncian akhir kontak kaki atau pastikan seluruh frame kontak ikut terskala proporsional.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mempercepat rentang ayunan pedang <code>12 frame</code> menjadi <code>9 frame</code> (<code>1,33×</code> lebih cepat) sambil menahan pose antisipasi <code>3 frame</code> lebih lama membuat total durasi tetap <code>15 frame</code> namun jauh lebih bertenaga. Latihan: Jelaskan mengapa interpolasi SLERP wajib dipakai saat memperlambat mocap <code>0,5×</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Retiming dan Penekanan Tempo Akting'; rincian 'Membuat Loop Seamless dari Rekaman Mocap Linear' telah ditutup pada Bab 12C, sedangkan kelanjutan menuju 'Menghilangkan Efek 'Floaty' dan Menambah Exaggeration' dibahas pada Bab 12E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12C (Membuat Loop Seamless dari Rekaman Mocap Linear) dan menjadi landasan langsung bagi Bab 12E (Menghilangkan Efek 'Floaty' dan Menambah Exaggeration). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menggeser keyframe satu sendi saja (mis. bahu) saat retiming sehingga gerak tangan terpisah dari berat badan.</p>
</details>
<details>
<summary><h3>E. Menghilangkan Efek 'Floaty' dan Menambah Exaggeration</h3></summary>
<p><strong>Catatan:</strong> Polesan akhir untuk memberikan kesan berat, energi, dan karakter khas pada performa mocap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menajamkan kurva penurunan panggul saat mendarat, memperjelas siluet, dan menambah follow-through.</p>
<h4>Poin bahasan</h4><ul><li>Kombinasi filtering dan retargeting cenderung mengikis kontras gerak ekstrem.</li><li>Layer polish kecil di tulang belakang, kepala, dan siku sering cukup menghidupkan seluruh klip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Periksa siluet pose puncak (golden poses) tiap <code>15–30 frame</code> pada sudut kamera final.</p>
<h4>Rumus &amp; prosedur</h4><p>Perdalam sedikit turunnya panggul saat berat berpindah dan tahan posisi ekstrem 1–2 frame ekstra untuk keterbacaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambah <code>-3 cm</code> kompresi vertikal panggul dan <code>+6°</code> kemiringan torso ke depan saat karakter mendarat dari lompatan langsung mengembalikan kesan bobot. Latihan: Sebutkan 2 perbedaan antara <em>mocap cleanup</em> dan <em>mocap polishing</em>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Menghilangkan Efek 'Floaty' dan Menambah Exaggeration'; rincian 'Retiming dan Penekanan Tempo Akting' telah ditutup pada Bab 12D, sedangkan kelanjutan menuju 'Mirroring Gerak dan Pembuatan Variasi Klip Cepat' dibahas pada Bab 12F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12D (Retiming dan Penekanan Tempo Akting) dan menjadi landasan langsung bagi Bab 12F (Mirroring Gerak dan Pembuatan Variasi Klip Cepat). Sumber: Menache (2011); Kitagawa & Windsor (2008).</p>
<h4>Kesalahan umum</h4><p>Menganggap mocap 'sudah selesai' begitu bebas spike tanpa pernah memeriksa kejelasan siluet di kamera shot.</p>
</details>
<details>
<summary><h3>F. Mirroring Gerak dan Pembuatan Variasi Klip Cepat</h3></summary>
<p><strong>Catatan:</strong> Pencerminan animasi kiri-ke-kanan untuk menggandakan aset belokan dan serangan game secara efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembalikan sumbu simetris pada skeleton terstandar tanpa memicu rotasi sendi terbalik.</p>
<h4>Poin bahasan</h4><ul><li>Satu rekaman menghindar ke kiri dapat dicerminkan menjadi menghindar ke kanan dalam hitungan detik.</li><li>Wajib memverifikasi apakah orientasi lokal tulang kiri dan kanan simetris atau terbalik tanda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi cermin bidang YZ (sumbu X dibalik): <code>(x, y, z) → (-x, y, z)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji hasil mirroring pada lutut, siku, dan posisi senjata di tangan dominan; perbaiki offset kecil bila karakter tidak simetris.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>8</code> rekaman gerakan mengelak satu arah, mirroring otomatis langsung menghasilkan <code>16</code> klip lengkap kiri/kanan. Latihan: Mengapa pedang yang berada di tangan kanan perlu penyesuaian manual saat klip dicerminkan?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Mirroring Gerak dan Pembuatan Variasi Klip Cepat'; rincian 'Menghilangkan Efek 'Floaty' dan Menambah Exaggeration' telah ditutup pada Bab 12E, sedangkan kelanjutan menuju 'In-Place vs Root Motion pada Animasi Game' dibahas pada Bab 13A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12E (Menghilangkan Efek 'Floaty' dan Menambah Exaggeration) dan menjadi landasan langsung bagi Bab 13A (In-Place vs Root Motion pada Animasi Game). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Mencerminkan klip pada rig asimetris tanpa memisahkan rotasi tulang properti/sarung senjata.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Root Motion, State Machine, dan Integrasi Game Engine</h2></summary>
<p><strong>Catatan:</strong> Membahas ekstraksi root motion vs in-place, penanda sync marker langkah kaki, anim notifies, dan pemakaian di Unreal/Unity.</p>
<details>
<summary><h3>A. In-Place vs Root Motion pada Animasi Game</h3></summary>
<p><strong>Catatan:</strong> Perbedaan penggerak karakter berbasis kapsul skrip dan penggerak berbasis data translasi tulang akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metode pergerakan yang tepat untuk kontrol responsif platformer atau bobot realistis game aksi.</p>
<h4>Poin bahasan</h4><ul><li><em>In-place</em> mengunci posisi horizontal root di nol; kecepatan karakter sepenuhnya diatur kode game.</li><li><em>Root motion</em> memindahkan kapsul kolisi mengikuti gerak sebenarnya di animasi sehingga minim foot sliding.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kecepatan rata-rata root motion: <code>v_avg = Δp_root / T_clip</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan <em>in-place</em> untuk lari/jalan omnidirectional responsif dan <em>root motion</em> untuk serangan kombo, roll, atau panjat tebing.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klip serangan maju berpindah <code>1,6 m</code> selama <code>0,8 s</code> → kecepatan rata-rata <code>2,0 m/s</code>. Memakai root motion menjamin kaki tak pernah selip selama ayunan. Latihan: Sebutkan 1 kelemahan root motion pada game kompetitif multipemain.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'In-Place vs Root Motion pada Animasi Game'; rincian 'Mirroring Gerak dan Pembuatan Variasi Klip Cepat' telah ditutup pada Bab 12F, sedangkan kelanjutan menuju 'Ekstraksi Arah dan Kecepatan Root untuk BlendSpace' dibahas pada Bab 13B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12F (Mirroring Gerak dan Pembuatan Variasi Klip Cepat) dan menjadi landasan langsung bagi Bab 13B (Ekstraksi Arah dan Kecepatan Root untuk BlendSpace). Sumber: Unreal Engine Documentation (Root Motion); Unity Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan root motion di klip yang sebenarnya dirancang in-place sehingga karakter terus bergetar di tempat.</p>
</details>
<details>
<summary><h3>B. Ekstraksi Arah dan Kecepatan Root untuk BlendSpace</h3></summary>
<p><strong>Catatan:</strong> Penataan klip jalan/lari multi-arah ke dalam ruang parametrik 2D berbasis kecepatan dan sudut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan gerak tiap klip untuk memastikan posisi sampel BlendSpace akurat.</p>
<h4>Poin bahasan</h4><ul><li>BlendSpace menginterpolasi animasi secara mulus berdasarkan input kecepatan pemain.</li><li>Salah menaruh nilai kecepatan memicu ketidaksesuaian tempo langkah (ice skating).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koordinat sampel 2D: <code>(v_x, v_y) = (v cos θ, v sin θ)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur jarak perpindahan satu siklus penuh setiap klip (maju, mundur, strafe kiri/kanan) sebelum memasukkannya ke BlendSpace.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klip <em>walk forward</em> menempuh <code>1,4 m</code> dalam <code>1,0 s</code> (<code>140 cm/s</code> di UE5) dan <em>run forward</em> menempuh <code>4,2 m</code> dalam <code>0,7 s</code> (<code>600 cm/s</code>). Latihan: Hitung kecepatan dalam <code>cm/s</code> bila klip strafe menempuh <code>1,8 m</code> dalam <code>0,9 s</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Ekstraksi Arah dan Kecepatan Root untuk BlendSpace'; rincian 'In-Place vs Root Motion pada Animasi Game' telah ditutup pada Bab 13A, sedangkan kelanjutan menuju 'Sync Groups dan Penanda Langkah Kaki (Foot Sync Markers)' dibahas pada Bab 13C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13A (In-Place vs Root Motion pada Animasi Game) dan menjadi landasan langsung bagi Bab 13C (Sync Groups dan Penanda Langkah Kaki (Foot Sync Markers)). Sumber: Unreal Engine Documentation (Blend Spaces).</p>
<h4>Kesalahan umum</h4><p>Mencampur klip dengan jumlah langkah berbeda dalam satu BlendSpace tanpa menyelaraskan sync marker kaki.</p>
</details>
<details>
<summary><h3>C. Sync Groups dan Penanda Langkah Kaki (Foot Sync Markers)</h3></summary>
<p><strong>Catatan:</strong> Penyelarasan fase langkah kiri dan kanan saat BlendSpace berpindah dari jalan ke lari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasang marker <code>LeftFootDown</code> dan <code>RightFootDown</code> agar kaki tidak melangkah terbalik di transisi.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa sync marker, perpindahan dari walk (kaki kiri maju) ke run (kaki kanan maju) membuat kaki menyilang janggal.</li><li>Sync group memaksa seluruh klip dalam satu grup berputar pada fraksi siklus fase yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tandai minimal 2 peristiwa simetris per siklus: kontak tumit kiri dan kontak tumit kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang marker tepat di frame tumbukan kaki pertama terhadap lantai untuk setiap klip lokomosi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus jalan <code>30 frame</code>, <code>LeftFoot</code> ditaruh di <code>f1</code> dan <code>RightFoot</code> di <code>f16</code>; pada lari <code>20 frame</code>, <code>LeftFoot</code> di <code>f1</code> dan <code>RightFoot</code> di <code>f11</code>. Latihan: Tentukan frame marker untuk siklus jog <code>24 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Sync Groups dan Penanda Langkah Kaki (Foot Sync Markers)'; rincian 'Ekstraksi Arah dan Kecepatan Root untuk BlendSpace' telah ditutup pada Bab 13B, sedangkan kelanjutan menuju 'Anim Notifies / Animation Events untuk Audio dan VFX' dibahas pada Bab 13D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13B (Ekstraksi Arah dan Kecepatan Root untuk BlendSpace) dan menjadi landasan langsung bagi Bab 13D (Anim Notifies / Animation Events untuk Audio dan VFX). Sumber: Unreal Engine Documentation (Animation Sync Groups).</p>
<h4>Kesalahan umum</h4><p>Meletakkan sync marker di frame melayang tertinggi alih-alih frame kontak lantai.</p>
</details>
<details>
<summary><h3>D. Anim Notifies / Animation Events untuk Audio dan VFX</h3></summary>
<p><strong>Catatan:</strong> Pemicuan suara langkah kaki, debu, atau jendela aktif serangan langsung dari timeline klip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyinkronkan kode gameplay dan efek audiovisual tepat pada frame kontak animasi.</p>
<h4>Poin bahasan</h4><ul><li>Hardcoding timer audio di skrip rentan meleset begitu kecepatan klip diubah.</li><li>Animation Event menempel pada frame animasi sehingga tetap presisi walau di-playrate <code>0,8×</code> atau <code>1,2×</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Contoh jendela serangan: <code>AttackStart (f12) → ActiveHitbox (f12–f18) → Recovery (f18–f30)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan notifikasi suara langkah kaki sekaligus dengan sync marker kontak tumit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika animasi tebasan <code>30 frame @ 30 FPS</code> dipercepat <code>1,25×</code>, durasinya menjadi <code>0,8 s</code> dan event hitbox di <code>f12</code> otomatis terpicu di <code>0,32 s</code> (bukan lagi <code>0,40 s</code>). Latihan: Sebutkan 3 kegunaan event selain audio langkah.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Anim Notifies / Animation Events untuk Audio dan VFX'; rincian 'Sync Groups dan Penanda Langkah Kaki (Foot Sync Markers)' telah ditutup pada Bab 13C, sedangkan kelanjutan menuju 'Kompresi Animasi untuk Anggaran Memori dan Bandwidth' dibahas pada Bab 13E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13C (Sync Groups dan Penanda Langkah Kaki (Foot Sync Markers)) dan menjadi landasan langsung bagi Bab 13E (Kompresi Animasi untuk Anggaran Memori dan Bandwidth). Sumber: Unity Animation Events & Unreal Anim Notifies Docs.</p>
<h4>Kesalahan umum</h4><p>Menempatkan event penting tepat di frame terakhir klip yang berisiko terpotong saat transisi state machine.</p>
</details>
<details>
<summary><h3>E. Kompresi Animasi untuk Anggaran Memori dan Bandwidth</h3></summary>
<p><strong>Catatan:</strong> Pengurangan ukuran data ratusan klip mocap tanpa merusak kontak kaki atau kestabilan bahu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metode pengurangan keyframe, kuantisasi quaternion, dan toleransi error per tulang.</p>
<h4>Poin bahasan</h4><ul><li>Ratusan klip mocap 60 FPS dapat membengkakkan ukuran build game hingga ratusan megabita.</li><li>Skema <em>ACL (Animation Compression Library)</em> atau kompresi kurva Unreal memotong ukuran hingga >80%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kompresi: <code>CR = Ukuran_Raw / Ukuran_Terkompresi</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan toleransi error posisi sangat ketat pada ujung kaki/tangan dan sedikit lebih longgar pada tulang ujung jari.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Perpustakaan <code>200</code> klip berukuran mentah <code>400 MB</code> yang dikompresi dengan rasio <code>10:1</code> hanya memakan <code>40 MB</code> RAM saat dimuat penuh. Latihan: Hitung ukuran akhir bila rasio kompresi <code>8:1</code> diterapkan pada <code>240 MB</code> data.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kompresi Animasi untuk Anggaran Memori dan Bandwidth'; rincian 'Anim Notifies / Animation Events untuk Audio dan VFX' telah ditutup pada Bab 13D, sedangkan kelanjutan menuju 'Keterbatasan State Machine Tradisional vs Motion Matching' dibahas pada Bab 14A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13D (Anim Notifies / Animation Events untuk Audio dan VFX) dan menjadi landasan langsung bagi Bab 14A (Keterbatasan State Machine Tradisional vs Motion Matching). Sumber: Unreal Engine Animation Compression Documentation.</p>
<h4>Kesalahan umum</h4><p>Menerapkan kompresi terlalu agresif pada animasi dialog sehingga kelopak mata dan bibir terlihat patah-patah.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Motion Matching dan Animasi Berbasis Data Modern</h2></summary>
<p><strong>Catatan:</strong> Menguraikan konsep pose database, pencarian tetangga terdekat (k-NN), fitur lintasan masa depan, dan keunggulan dibanding state machine klasik.</p>
<details>
<summary><h3>A. Keterbatasan State Machine Tradisional vs Motion Matching</h3></summary>
<p><strong>Catatan:</strong> Alasan studio game AAA beralih ke pencarian pose langsung pada database mocap besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan biaya perawatan puluhan transisi manual dengan satu indeks pencarian kontinu.</p>
<h4>Poin bahasan</h4><ul><li>Menambah 1 variasi arah atau transisi baru pada state machine dapat menggandakan jumlah panah transisi.</li><li>Motion matching mencari frame paling cocok langsung dari rekaman mentah besar tanpa grafik transisi rumit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pertumbuhan pasangan transisi penuh untuk <code>N</code> state: <code>N × (N - 1)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertimbangkan motion matching bila proyek memiliki >15–30 menit rekaman gerak kontinu yang bersih dan seragam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: State machine <code>12 state</code> memiliki potensi hingga <code>132</code> transisi pasangan; database motion matching <code>20 menit @ 30 FPS</code> menyimpan <code>36.000 pose</code> yang dicari langsung lewat satu vektor fitur. Latihan: Hitung jumlah pose pada database <code>15 menit @ 60 FPS</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Keterbatasan State Machine Tradisional vs Motion Matching'; rincian 'Kompresi Animasi untuk Anggaran Memori dan Bandwidth' telah ditutup pada Bab 13E, sedangkan kelanjutan menuju 'Konstruksi Pose Database dan Vektor Fitur (Feature Vector)' dibahas pada Bab 14B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13E (Kompresi Animasi untuk Anggaran Memori dan Bandwidth) dan menjadi landasan langsung bagi Bab 14B (Konstruksi Pose Database dan Vektor Fitur (Feature Vector)). Sumber: Unreal Engine Motion Matching Documentation.</p>
<h4>Kesalahan umum</h4><p>Menggunakan motion matching pada proyek kecil yang hanya punya 5 klip gerak pendek karena hasilnya akan sering tersendat.</p>
</details>
<details>
<summary><h3>B. Konstruksi Pose Database dan Vektor Fitur (Feature Vector)</h3></summary>
<p><strong>Catatan:</strong> Representasi ringkas setiap frame menggunakan posisi/kecepatan kaki dan lintasan root masa depan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dimensi fitur penting agar pencarian pose tetap cepat dan tepat sasaran.</p>
<h4>Poin bahasan</h4><ul><li>Fitur umum mencakup: posisi & kecepatan kaki kiri/kanan relatif root, kecepatan pinggul, dan prediksi posisi/arah <code>+0,2 s, +0,4 s, +0,6 s</code>.</li><li>Fitur yang dinormalisasi mencegah satu besaran (mis. cm vs m/s) mendominasi jarak Euclidean.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi biaya pencarian: <code>Cost(i) = Σ w_k × ((f_{i,k} - f_{query,k}) / σ_k)²</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Beri bobot lebih besar pada kecepatan kaki dan arah lintasan masa depan agar transisi belokan tetap responsif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Vektor fitur <code>21</code> float32 per pose (<code>84 B</code>) untuk <code>36.000</code> pose hanya memakan <code>3,024 MB</code> RAM indeks pencarian. Latihan: Hitung ukuran indeks untuk <code>100.000</code> pose dengan <code>24</code> float32.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Konstruksi Pose Database dan Vektor Fitur (Feature Vector)'; rincian 'Keterbatasan State Machine Tradisional vs Motion Matching' telah ditutup pada Bab 14A, sedangkan kelanjutan menuju 'Inertialization Blending untuk Transisi Instan' dibahas pada Bab 14C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14A (Keterbatasan State Machine Tradisional vs Motion Matching) dan menjadi landasan langsung bagi Bab 14C (Inertialization Blending untuk Transisi Instan). Sumber: Unreal Engine Motion Matching Documentation.</p>
<h4>Kesalahan umum</h4><p>Melupakan fitur kecepatan kaki sehingga pencarian bisa melompat dari kaki maju ke kaki mundur pada posisi sama.</p>
</details>
<details>
<summary><h3>C. Inertialization Blending untuk Transisi Instan</h3></summary>
<p><strong>Catatan:</strong> Metode blending berbasis inersia polinomial yang menggantikan cross-fade ganda mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa inertialization hanya mengevaluasi satu animasi aktif setelah titik potong.</p>
<h4>Poin bahasan</h4><ul><li>Cross-fade klasik harus mengevaluasi dua klip penuh secara bersamaan sepanjang durasi transisi.</li><li>Inertialization menyimpan selisih posisi/kecepatan saat switch lalu meluruhkannya halus menuju klip baru.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat peluruhan: selisih <code>x(0) = x_A - x_B</code> meluruh menuju <code>0</code> dalam <code>t_blend ≈ 0,15–0,25 s</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasangkan motion matching dengan inertialization agar lompatan pose antar-klip tetap lembut dengan biaya CPU rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>10</code> karakter di layar, evaluasi satu animasi aktif + peluruhan inersia menghemat hampir <code>50%</code> waktu evaluasi pose dibanding cross-fade dua klip terus-menerus. Latihan: Sebutkan 1 kelemahan inertialization jika jarak pose awal terlalu ekstrem.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Inertialization Blending untuk Transisi Instan'; rincian 'Konstruksi Pose Database dan Vektor Fitur (Feature Vector)' telah ditutup pada Bab 14B, sedangkan kelanjutan menuju 'Pencatatan Sesi Khusus untuk Database Motion Matching' dibahas pada Bab 14D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14B (Konstruksi Pose Database dan Vektor Fitur (Feature Vector)) dan menjadi landasan langsung bagi Bab 14D (Pencatatan Sesi Khusus untuk Database Motion Matching). Sumber: Unreal Engine Inertialization Documentation.</p>
<h4>Kesalahan umum</h4><p>Memasang durasi blend terlalu lama (>0,5 s) sehingga respons input pemain terasa lambat seperti berlumpur.</p>
</details>
<details>
<summary><h3>D. Pencatatan Sesi Khusus untuk Database Motion Matching</h3></summary>
<p><strong>Catatan:</strong> Perbedaan gaya pengambilan gerak 'dance card' kontinu dibanding klip satuan terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merencanakan variasi kecepatan, belokan tajam, start/stop, dan berjalan mundur secara mengalir.</p>
<h4>Poin bahasan</h4><ul><li>Database membutuhkan cakupan luas atas semua variasi gerak agar tidak terjadi lompatan panjang.</li><li>Aktor direkam berjalan/berlari membentuk angka delapan, zig-zag, berhenti mendadak, dan berbalik 180°.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cakupan target: <code>idle ↔ walk ↔ jog ↔ sprint</code> + sudut belok <code>±45°, ±90°, ±180°</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Jaga gaya fisik dan kecepatan langkah aktor tetap konsisten di sepanjang hari rekaman untuk menghindari perbedaan tempo.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu sesi 'dance card' selama <code>6 menit</code> tanpa putus pada <code>60 FPS</code> menghasilkan <code>21.600 frame</code> transisi alami yang nyaris mustahil diproduksi satu per satu. Latihan: Mengapa klip dengan emosi berbeda (mis. pincang vs sehat) harus dipisah tag/database-nya?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pencatatan Sesi Khusus untuk Database Motion Matching'; rincian 'Inertialization Blending untuk Transisi Instan' telah ditutup pada Bab 14C, sedangkan kelanjutan menuju 'Kualitas, Batas Memori, dan Tag Filter Kontekstual' dibahas pada Bab 14E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14C (Inertialization Blending untuk Transisi Instan) dan menjadi landasan langsung bagi Bab 14E (Kualitas, Batas Memori, dan Tag Filter Kontekstual). Sumber: Unreal Engine Motion Matching Documentation.</p>
<h4>Kesalahan umum</h4><p>Mencampur rekaman dua aktor dengan panjang langkah sangat jauh berbeda ke dalam satu indeks pencarian tanpa normalisasi.</p>
</details>
<details>
<summary><h3>E. Kualitas, Batas Memori, dan Tag Filter Kontekstual</h3></summary>
<p><strong>Catatan:</strong> Penggunaan tag seperti 'Crouch', 'Injured', atau 'Combat' untuk mempersempit ruang pencarian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola anggaran memori database besar dengan kompresi serta pembagian schema pencarian.</p>
<h4>Poin bahasan</h4><ul><li>Database tak terbatas sulit dimuat di platform mobile atau konsol memori kecil.</li><li>Tag kontekstual mencegah pose cedera muncul saat karakter sehat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pruning frame statis/duplikat atau pencarian tiap <code>N</code> frame (<code>0,05–0,1 s</code>) menekan biaya CPU.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa biaya evaluasi database secara berkala dan aktifkan filter tag berdasarkan status gameplay.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan frekuensi evaluasi pencarian dari tiap frame (<code>60 Hz</code>) ke <code>15 Hz</code> (tiap 4 frame) memangkas biaya CPU pencarian hingga <code>75%</code> tanpa menurunkan responsivitas terasa. Latihan: Sebutkan 2 kasus di mana motion matching tetap memerlukan state machine sederhana di atasnya.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kualitas, Batas Memori, dan Tag Filter Kontekstual'; rincian 'Pencatatan Sesi Khusus untuk Database Motion Matching' telah ditutup pada Bab 14D, sedangkan kelanjutan menuju 'Kalibrasi Pose Netral dan Retargeting Proporsional Wajah' dibahas pada Bab 15A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14D (Pencatatan Sesi Khusus untuk Database Motion Matching) dan menjadi landasan langsung bagi Bab 15A (Kalibrasi Pose Netral dan Retargeting Proporsional Wajah). Sumber: Unreal Engine Motion Matching Documentation.</p>
<h4>Kesalahan umum</h4><p>Menjalankan query k-NN penuh ke ratusan ribu pose di setiap frame tanpa struktur indeks akselerasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Facial Mocap Retargeting dan Integrasi Lip Sync</h2></summary>
<p><strong>Catatan:</strong> Membahas pemetaan hasil tangkap wajah HMC/ARKit ke karakter stilisasi, penghalusan kedipan, sinkronisasi audio, dan kombinasi layer dialog.</p>
<details>
<summary><h3>A. Kalibrasi Pose Netral dan Retargeting Proporsional Wajah</h3></summary>
<p><strong>Catatan:</strong> Penyelarasan ekspresi awal aktor dengan karakter berstruktur tulang wajah berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoreksi offset rahang, kelopak mata, dan alis agar karakter diam tampak benar-benar netral.</p>
<h4>Poin bahasan</h4><ul><li>Bentuk mata sipit/bulat atau rahang panjang aktor akan terbawa sebagai bias bila tak dinormalkan.</li><li>Setiap kanal blendshape sebaiknya memiliki kurva <em>bias + scale + clamp</em> sendiri.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>w_target = clamp((w_actor - b_neutral) × s_gain, 0, 1)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan profil kalibrasi JSON terpisah untuk setiap aktor yang memerankan karakter yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika aktor pada pose netral memiliki <code>eyeBlinkLeft = 0,08</code> dan saat berkedip penuh <code>0,92</code>, pemetaan <code>(w - 0,08) / (0,92 - 0,08)</code> merentangkan rentang kerja tepat ke <code>0,0–1,0</code>. Latihan: Hitung nilai ternormalisasi jika <code>w = 0,50</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kalibrasi Pose Netral dan Retargeting Proporsional Wajah'; rincian 'Kualitas, Batas Memori, dan Tag Filter Kontekstual' telah ditutup pada Bab 14E, sedangkan kelanjutan menuju 'Pembersihan Jitter Kelopak Mata dan Gerak Bola Mata' dibahas pada Bab 15B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14E (Kualitas, Batas Memori, dan Tag Filter Kontekstual) dan menjadi landasan langsung bagi Bab 15B (Pembersihan Jitter Kelopak Mata dan Gerak Bola Mata). Sumber: Apple Developer Documentation (ARKit Face Tracking).</p>
<h4>Kesalahan umum</h4><p>Menyalin nilai mentah ARKit langsung ke karakter berhidung/bermulut besar tanpa menyesuaikan batas buka rahang.</p>
</details>
<details>
<summary><h3>B. Pembersihan Jitter Kelopak Mata dan Gerak Bola Mata</h3></summary>
<p><strong>Catatan:</strong> Stabilitas mikro ekspresi di area sensitif tempat penonton paling fokus menatap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghaluskan getaran halus pelacakan wajah tanpa menghilangkan kedipan cepat yang natural.</p>
<h4>Poin bahasan</h4><ul><li>Kedipan alami hanya berlangsung sekitar <code>4–8 frame @ 24 FPS</code>; filter terlalu kuat dapat menghapusnya.</li><li>Gaze/eye dart yang gemetar langsung merusak rasa percaya (uncanny valley).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan filter adaptif atau deadzone kecil (<code>|Δw| < 0,01</code>) pada pose diam.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa gerak bola mata secara dekat dan kunci arah tatap (<em>look-at target</em>) bila pelacakan mata aktor tidak akurat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambah deadzone <code>0,015</code> dan smoothing ringan (window <code>3 frame</code>) menghapus getaran bibir saat aktor diam tanpa memperlambat bukaan mulut dialog. Latihan: Mengapa kedipan mata sebaiknya di-key ulang manual jika rekaman HMC berisik?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pembersihan Jitter Kelopak Mata dan Gerak Bola Mata'; rincian 'Kalibrasi Pose Netral dan Retargeting Proporsional Wajah' telah ditutup pada Bab 15A, sedangkan kelanjutan menuju 'Menyelaraskan Facial Mocap dengan Audio Dialog' dibahas pada Bab 15C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15A (Kalibrasi Pose Netral dan Retargeting Proporsional Wajah) dan menjadi landasan langsung bagi Bab 15C (Menyelaraskan Facial Mocap dengan Audio Dialog). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menerapkan filter low-pass kuat pada seluruh wajah secara seragam sehingga bentuk konsonan 'B/P/M' tidak pernah menutup rapat.</p>
</details>
<details>
<summary><h3>C. Menyelaraskan Facial Mocap dengan Audio Dialog</h3></summary>
<p><strong>Catatan:</strong> Sinkronisasi track suara 48 kHz terhadap stream facial 60 Hz agar konsonan tepat di puncak gelombang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi dan menggeser offset frame akibat latensi perekam atau konversi frame rate.</p>
<h4>Poin bahasan</h4><ul><li>Keterlambatan visual mulut >2 frame (<code>~83 ms @ 24 FPS</code>) mulai terasa tidak sinkron oleh penonton.</li><li>Pergeseran lip sync 1–2 frame lebih awal (lead) sering terbaca lebih natural.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Offset waktu: <code>Δt = Δframe / FPS</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan momen letupan konsonan 'P', 'B', atau suara tepuk tangan (clap) untuk mengunci sinkronisasi kedua track.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika suara tepukan terjadi di <code>t = 1,250 s</code> dan mulut/tangan di video HMC di frame <code>32 @ 24 FPS</code> (<code>1,333 s</code>), geser track facial mundur <code>2 frame</code> (<code>-83 ms</code>). Latihan: Hitung offset milidetik dari selisih <code>3 frame @ 30 FPS</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Menyelaraskan Facial Mocap dengan Audio Dialog'; rincian 'Pembersihan Jitter Kelopak Mata dan Gerak Bola Mata' telah ditutup pada Bab 15B, sedangkan kelanjutan menuju 'Menggabungkan Body Mocap dan Facial Mocap' dibahas pada Bab 15D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15B (Pembersihan Jitter Kelopak Mata dan Gerak Bola Mata) dan menjadi landasan langsung bagi Bab 15D (Menggabungkan Body Mocap dan Facial Mocap). Sumber: Kitagawa & Windsor (2008); Menache (2011).</p>
<h4>Kesalahan umum</h4><p>Mengonversi video HMC dari <code>59,94 FPS</code> ke <code>60 FPS</code> tanpa resync audio pada dialog panjang.</p>
</details>
<details>
<summary><h3>D. Menggabungkan Body Mocap dan Facial Mocap</h3></summary>
<p><strong>Catatan:</strong> Penyatuan dua stream rekaman berbeda perangkat ke dalam satu karakter utuh di shot final.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan orientasi leher/kepala dari tubuh selaras dengan posisi wajah tanpa menimpa kontrol.</p>
<h4>Poin bahasan</h4><ul><li>Tubuh biasanya memakai optical/IMU sementara wajah memakai HMC atau ARKit secara terpisah.</li><li>Timecode atau clap marker menyatukan kedua stream sebelum disuntikkan ke rig.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hierarki kontrol: <code>Body Rig (kepala/leher) → Facial Rig/Blendshapes (otot wajah)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan ekspor facial hanya mengunci kanal blendshape/tulang wajah agar tidak menimpa rotasi leher dari body mocap.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rekaman body berjalan di <code>120 Hz</code> dan facial di <code>60 Hz</code> sama-sama di-resample ke <code>24 FPS</code> dengan patokan timecode <code>01:00:05:00</code> sebelum digabung. Latihan: Sebutkan 1 masalah yang timbul jika stream wajah ikut menimpa rotasi tulang kepala body mocap.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Menggabungkan Body Mocap dan Facial Mocap'; rincian 'Menyelaraskan Facial Mocap dengan Audio Dialog' telah ditutup pada Bab 15C, sedangkan kelanjutan menuju 'Polesan Artistik: Melebihkan Emosi di Atas Facial Mocap' dibahas pada Bab 15E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15C (Menyelaraskan Facial Mocap dengan Audio Dialog) dan menjadi landasan langsung bagi Bab 15E (Polesan Artistik: Melebihkan Emosi di Atas Facial Mocap). Sumber: Menache (2011); Apple ARKit Documentation.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan kedua stream sebelum membersihkan drift yaw atau sinkronisasi clap awal.</p>
</details>
<details>
<summary><h3>E. Polesan Artistik: Melebihkan Emosi di Atas Facial Mocap</h3></summary>
<p><strong>Catatan:</strong> Penggunaan layer aditif di alis, sudut bibir, dan pipi untuk menyelaraskan gaya animasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memoles ketajaman pose puncak wajah agar terbaca jelas pada karakter 3D.</p>
<h4>Poin bahasan</h4><ul><li>Hasil mocap wajah mentah sering terasa lebih datar daripada rekaman asli aktor karena hilangnya kerut kulit mikro.</li><li>Menambah <code>15–25%</code> gain pada alis dan sudut senyum menghidupkan ekspresi pada karakter stilisasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Layer aditif wajah: <code>w_final = clamp(w_mocap + w_polish, 0, 1)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tinjau ulang dialog pada tampilan tanpa warna (siluet/clay shader) untuk mengecek keterbacaan emosi utama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan puncak <code>browInnerUp</code> dari <code>0,45</code> ke <code>0,65</code> saat momen sedih memperjelas perubahan emosi pada jarak shot medium. Latihan: Sebutkan 2 area wajah yang paling sering kehilangan intensitas pada karakter 3D stilisasi.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Polesan Artistik: Melebihkan Emosi di Atas Facial Mocap'; rincian 'Menggabungkan Body Mocap dan Facial Mocap' telah ditutup pada Bab 15D, sedangkan kelanjutan menuju 'Batch Retargeting dan Ekspor Massal dengan Python' dibahas pada Bab 16A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15D (Menggabungkan Body Mocap dan Facial Mocap) dan menjadi landasan langsung bagi Bab 16A (Batch Retargeting dan Ekspor Massal dengan Python). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Meningkatkan seluruh bobot wajah sekaligus secara membabi buta hingga bentuk mulut bertabrakan ekstrem.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Otomasi Pipeline, Batch Processing, dan QA Mocap</h2></summary>
<p><strong>Catatan:</strong> Membahas skrip pemrosesan massal Python untuk cleanup/retargeting ratusan klip, deteksi anomali otomatis, dan standar serah terima aset.</p>
<details>
<summary><h3>A. Batch Retargeting dan Ekspor Massal dengan Python</h3></summary>
<p><strong>Catatan:</strong> Otomasi konversi puluhan hingga ratusan klip mocap menggunakan skrip headless DCC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang pipeline konsisten: impor → euler filter → retarget → bake → ekspor animation-only FBX.</p>
<h4>Poin bahasan</h4><ul><li>Mengklik manual 150 klip rawan salah pengaturan frame rate atau salah nama file.</li><li>Skrip batch membaca daftar manifest JSON/CSV sehingga mudah diulang bila ada revisi rig.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Estimasi penghematan: <code>T_manual = N × 4 mnt</code> vs <code>T_batch = T_skrip + N × 10 dtk</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji skrip pada 3 klip sampel yang berbeda panjang terlebih dahulu sebelum menjalankan seluruh folder.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memproses <code>120</code> klip secara manual memakan <code>480 menit = 8 jam</code>; lewat skrip batch (<code>10 dtk/klip</code>) selesai dalam <code>20 menit</code>. Latihan: Hitung penghematan waktu untuk <code>200</code> klip.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Batch Retargeting dan Ekspor Massal dengan Python'; rincian 'Polesan Artistik: Melebihkan Emosi di Atas Facial Mocap' telah ditutup pada Bab 15E, sedangkan kelanjutan menuju 'Audit Otomatis: Deteksi Flip, Spike, dan Kaki Selip' dibahas pada Bab 16B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15E (Polesan Artistik: Melebihkan Emosi di Atas Facial Mocap) dan menjadi landasan langsung bagi Bab 16B (Audit Otomatis: Deteksi Flip, Spike, dan Kaki Selip). Sumber: Blender Python API / Autodesk MotionBuilder Python Docs.</p>
<h4>Kesalahan umum</h4><p>Menjalankan skrip batch yang langsung menimpa folder rilis final tanpa menyimpan log kesalahan per file.</p>
</details>
<details>
<summary><h3>B. Audit Otomatis: Deteksi Flip, Spike, dan Kaki Selip</h3></summary>
<p><strong>Catatan:</strong> Skrip validasi numerik untuk menandai klip bermasalah sebelum ditinjau animator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung metrik lonjakan kecepatan, diskontinuitas sudut >180°, dan pergeseran kontak lantai.</p>
<h4>Poin bahasan</h4><ul><li>Pemeriksaan manual 100% klip di sesi besar sering melewatkan spike 1 frame.</li><li>Laporan otomatis JSON/CSV langsung mengurutkan klip dari skor error tertinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang awal flag QA: <code>|Δθ| > 90°/frame</code>, <code>|Δv_foot| > ε</code> saat <code>y_foot ≈ 0</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gabungkan validator dengan status warna (Hijau: lolos, Kuning: cek minor, Merah: wajib cleanup).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>85</code> klip dalam satu paket kiriman vendor, validator otomatis langsung menandai <code>6</code> klip memiliki lonjakan sudut <code>>180°</code> dan <code>2</code> klip memiliki offset lantai <code>+8 cm</code>. Latihan: Tentukan 2 ambang batas QA untuk klip dialog.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Audit Otomatis: Deteksi Flip, Spike, dan Kaki Selip'; rincian 'Batch Retargeting dan Ekspor Massal dengan Python' telah ditutup pada Bab 16A, sedangkan kelanjutan menuju 'Manajemen Metadata, Penamaan Versi, dan Aset Pustaka' dibahas pada Bab 16C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16A (Batch Retargeting dan Ekspor Massal dengan Python) dan menjadi landasan langsung bagi Bab 16C (Manajemen Metadata, Penamaan Versi, dan Aset Pustaka). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Menganggap lolos skrip QA otomatis berarti klip sudah lolos tinjauan kualitas artistik dan siluet.</p>
</details>
<details>
<summary><h3>C. Manajemen Metadata, Penamaan Versi, dan Aset Pustaka</h3></summary>
<p><strong>Catatan:</strong> Pengorganisasian ribuan klip gerak dalam perpustakaan studio agar mudah dicari dan dipakai ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan taksonomi nama terstruktur mencakup karakter, jenis aksi, kecepatan, arah, dan versi.</p>
<h4>Poin bahasan</h4><ul><li>Nama file seperti <code>jalan_baru_fix2.fbx</code> menghambat pencarian dan rawan tertukar.</li><li>Tag metadata memudahkan kurasi dataset motion matching dan pengelompokan proyek.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pola standar: <code>{char}_{category}_{action}_{dir}_{speed}_{ver}.fbx</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan thumbnail GIF atau playblast pendek di samping file FBX agar animator dapat melihat gerak tanpa mengimpor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: <code>hero_loco_walk_fwd_loop_v03.fbx</code> langsung menjelaskan karakter, kategori, jenis aksi, arah, status loop, dan versi. Latihan: Buat nama baku untuk klip lari menyamping kiri tanpa loop versi pertama.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Manajemen Metadata, Penamaan Versi, dan Aset Pustaka'; rincian 'Audit Otomatis: Deteksi Flip, Spike, dan Kaki Selip' telah ditutup pada Bab 16B, sedangkan kelanjutan menuju 'Standar Serah Terima (Handoff) ke Tim Gameplay dan CFX' dibahas pada Bab 16D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16B (Audit Otomatis: Deteksi Flip, Spike, dan Kaki Selip) dan menjadi landasan langsung bagi Bab 16D (Standar Serah Terima (Handoff) ke Tim Gameplay dan CFX). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengubah skema penamaan di tengah produksi tanpa menyediakan pemetaan migrasi.</p>
</details>
<details>
<summary><h3>D. Standar Serah Terima (Handoff) ke Tim Gameplay dan CFX</h3></summary>
<p><strong>Catatan:</strong> Daftar periksa kelengkapan berkas saat menyerahkan klip final ke departemen hilir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan skala, FPS, root motion, sync marker, dan catatan camera cut terdokumentasi rapi.</p>
<h4>Poin bahasan</h4><ul><li>Tim CFX (Buku 09) membutuhkan frame pre-roll sebelum shot aktif untuk menenangkan kain dan rambut.</li><li>Tim game membutuhkan kepastian apakah translasi root sudah di-bake atau dikunci di nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Paket serah terima: <code>FBX/ABC + playblast 1080p + JSON metadata + changelog</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan minimal <code>24 frame</code> pre-roll bersih atau T-pose transisi di depan frame mulai untuk shot film.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klip berdurasi <code>120 frame</code> untuk departemen CFX diekspor pada rentang <code>f-24</code> hingga <code>f120</code> (total <code>144 frame</code>) agar jubah tidak meledak di frame 1. Latihan: Sebutkan 2 data wajib di catatan serah terima ke tim gameplay.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Standar Serah Terima (Handoff) ke Tim Gameplay dan CFX'; rincian 'Manajemen Metadata, Penamaan Versi, dan Aset Pustaka' telah ditutup pada Bab 16C, sedangkan kelanjutan menuju 'Review Playblast dan Persetujuan Berjenjang' dibahas pada Bab 16E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16C (Manajemen Metadata, Penamaan Versi, dan Aset Pustaka) dan menjadi landasan langsung bagi Bab 16E (Review Playblast dan Persetujuan Berjenjang). Sumber: Alliance for OpenUSD Documentation; Autodesk FBX Docs.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan klip final dengan nama tulang yang telah diubah tanpa pemberitahuan ke tim animator/engineer.</p>
</details>
<details>
<summary><h3>E. Review Playblast dan Persetujuan Berjenjang</h3></summary>
<p><strong>Catatan:</strong> Alur peninjauan visual cepat dari operator mocap ke lead animator hingga sutradara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menampilkan overlay metrik teknis (nomor frame, timecode, nama take, status) pada video review.</p>
<h4>Poin bahasan</h4><ul><li>Review berdampingan (kamera referensi aktor di kiri, avatar 3D di kanan) mempercepat penemuan kehilangan akting.</li><li>Satu putaran catatan jelas menghemat beberapa iterasi cleanup berulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Format review: MP4 H.264 <code>1280×720</code> pada FPS produksi (<code>24/30/60</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan burn-in <code>Take_ID | Frame | Timecode | Status</code> pada pojok video playblast.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memutar berdampingan rekaman referensi panggung dengan karakter retarget langsung memperlihatkan jeda akting <code>4 frame</code> yang sempat terhapus filter. Latihan: Mengapa kamera review sebaiknya tidak memakai efek depth-of-field atau motion blur saat mengecek kontak kaki?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Review Playblast dan Persetujuan Berjenjang'; rincian 'Standar Serah Terima (Handoff) ke Tim Gameplay dan CFX' telah ditutup pada Bab 16D, sedangkan kelanjutan menuju 'Integrasi Version Control untuk Aset Mocap Besar' dibahas pada Bab 16F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16D (Standar Serah Terima (Handoff) ke Tim Gameplay dan CFX) dan menjadi landasan langsung bagi Bab 16F (Integrasi Version Control untuk Aset Mocap Besar). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi kualitas cleanup hanya dari sudut kamera sempit yang menyembunyikan kontak lantai kedua kaki.</p>
</details>
<details>
<summary><h3>F. Integrasi Version Control untuk Aset Mocap Besar</h3></summary>
<p><strong>Catatan:</strong> Pengelolaan berkas biner FBX/C3D menggunakan Git LFS atau Perforce agar riwayat revisi terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan berkas metadata teks (manifest, log QA) dari biner animasi besar dalam repositori tim.</p>
<h4>Poin bahasan</h4><ul><li>Menyimpan ratusan megabita FBX mentah langsung di Git standar memperlambat operasi clone dan pull.</li><li>Penguncian berkas (file locking) mencegah dua operator menimpa revisi cleanup yang sama secara bersamaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skema: teks/JSON di repositori utama; biner <code>.fbx/.c3d/.abc</code> dilacak melalui Git LFS atau Perforce.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis pesan commit jelas yang memuat <code>Take_ID</code> dan ringkasan perbaikan (mis. 'Fix foot-lock f45-f70').</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Folder <code>500</code> klip FBX berukuran <code>1,2 GB</code> dikelola dengan LFS sehingga ukuran checkout indeks skrip tetap di bawah <code>10 MB</code>. Latihan: Sebutkan 1 keuntungan <em>file locking</em> saat tim cleanup terdiri dari 4 orang.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Integrasi Version Control untuk Aset Mocap Besar'; rincian 'Review Playblast dan Persetujuan Berjenjang' telah ditutup pada Bab 16E, sedangkan kelanjutan menuju 'Studi Kasus 1: Film Pendek Drama (Optical + HMC)' dibahas pada Bab 17A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16E (Review Playblast dan Persetujuan Berjenjang) dan menjadi landasan langsung bagi Bab 17A (Studi Kasus 1: Film Pendek Drama (Optical + HMC)). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Mengirim revisi klip final berulang kali lewat aplikasi chat tanpa nomor versi atau log perubahan.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Produksi: Studio Film, Game, dan Iklan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh tahapan mocap dari perencanaan hingga serah terima dalam tiga skenario nyata dengan rincian angka dan solusi risiko.</p>
<details>
<summary><h3>A. Studi Kasus 1: Film Pendek Drama (Optical + HMC)</h3></summary>
<p><strong>Catatan:</strong> Penggabungan tangkap tubuh optik dan wajah HMC untuk shot dialog emosional dua karakter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merencanakan kalibrasi, sinkronisasi timecode, retargeting proporsi berbeda, dan polesan akting.</p>
<h4>Poin bahasan</h4><ul><li>Dua aktor merekam 6 menit dialog dengan 12 kamera optik (120 Hz) dan HMC (60 FPS).</li><li>Data diturunkan ke 24 FPS untuk tahap layout, animasi polish, CFX (Buku 09), dan lighting (Buku 11).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total frame mentah per aktor: <code>360 s × 120 Hz = 43.200 frame</code> → setelah pilih 90 s final @ 24 FPS = <code>2.160 frame</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih circle take dari log → cleanup optik & C3D → solve wajah HMC → sinkronisasi clap → retarget & polish additive.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika tahap cleanup & retargeting rata-rata memakan <code>120 frame/jam</code>, maka <code>2.160 frame</code> dialog 1 aktor membutuhkan sekitar <code>18 jam</code> kerja operator. Latihan: Hitung total jam kerja bila 2 aktor ditangani paralel tanpa saling tunggu.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Studi Kasus 1: Film Pendek Drama (Optical + HMC)'; rincian 'Integrasi Version Control untuk Aset Mocap Besar' telah ditutup pada Bab 16F, sedangkan kelanjutan menuju 'Studi Kasus 2: Game Aksi Dunia Terbuka (Ratusan Klip)' dibahas pada Bab 17B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16F (Integrasi Version Control untuk Aset Mocap Besar) dan menjadi landasan langsung bagi Bab 17B (Studi Kasus 2: Game Aksi Dunia Terbuka (Ratusan Klip)). Sumber: Menache (2011); Kitagawa & Windsor (2008).</p>
<h4>Kesalahan umum</h4><p>Merekam seluruh dialog dengan tangan aktor menutup wajah secara terus-menerus sehingga HMC terhalang.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Game Aksi Dunia Terbuka (Ratusan Klip)</h3></summary>
<p><strong>Catatan:</strong> Pembangunan pustaka lokomosi, serangan kombo, dan database motion matching untuk 60 FPS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur alur batch retargeting, ekstraksi root motion, sync marker, dan kompresi ACL.</p>
<h4>Poin bahasan</h4><ul><li>Target: 180 klip aksi + 25 menit data motion matching pada 60 FPS.</li><li>Seluruh klip memakai standar penamaan otomatis dan QA validator sebelum masuk build engine.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran mentah estimasi: <code>120.000 frame × 60 sendi × 16 B ≈ 115,2 MB</code> (sebelum indeks dan kompresi).</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam sesi dance card → batch solve/clean → tag database & sync marker → kompresi & profiling memori di engine.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemotongan <code>15%</code> frame diam tak terpakai di awal/akhir tiap take memangkas sekitar <code>18.000 frame</code> (hemat <code>17,3 MB</code> mentah). Latihan: Sebutkan 2 metrik yang dipantau saat uji coba motion matching di konsol.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Studi Kasus 2: Game Aksi Dunia Terbuka (Ratusan Klip)'; rincian 'Studi Kasus 1: Film Pendek Drama (Optical + HMC)' telah ditutup pada Bab 17A, sedangkan kelanjutan menuju 'Studi Kasus 3: Iklan Cepat dengan Setelan IMU + Video' dibahas pada Bab 17C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17A (Studi Kasus 1: Film Pendek Drama (Optical + HMC)) dan menjadi landasan langsung bagi Bab 17C (Studi Kasus 3: Iklan Cepat dengan Setelan IMU + Video). Sumber: Unreal Engine Motion Matching & Compression Docs.</p>
<h4>Kesalahan umum</h4><p>Mengimpor seluruh take gagal ke database pencarian yang akhirnya membuat karakter bergetar saat berlari.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Iklan Cepat dengan Setelan IMU + Video</h3></summary>
<p><strong>Catatan:</strong> Solusi anggaran hemat dan waktu produksi singkat (5 hari) di lokasi luar ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan setelan IMU portabel di lokasi nyata dan polesan cepat di Blender/Unreal.</p>
<h4>Poin bahasan</h4><ul><li>Shooting dilakukan di area gudang semi-terbuka dekat tiang baja sehingga magnetometer wajib diaudit.</li><li>Penyelarasan kontak lantai dilakukan langsung lewat foot-locking dan layer additive.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jadwal padat: Hari 1 (setup & rekam), Hari 2 (cleanup), Hari 3 (retarget & polish), Hari 4–5 (CFX/render).</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan perekaman on-body, uji gangguan magnetik 5 menit sebelum syuting, dan rekam video referensi 60 FPS samping.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghemat waktu sewa studio optik dengan IMU lapangan memangkas biaya akuisisi dari sekitar <code>60%</code> total anggaran menjadi <code>20%</code>, memberi ruang lebih untuk tahap render dan koreksi warna. Latihan: Tentukan 2 risiko terbesar saat syuting IMU dekat rel atau struktur baja.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Studi Kasus 3: Iklan Cepat dengan Setelan IMU + Video'; rincian 'Studi Kasus 2: Game Aksi Dunia Terbuka (Ratusan Klip)' telah ditutup pada Bab 17B, sedangkan kelanjutan menuju 'Studi Kasus 4: Previsualisasi Cepat Menggunakan Markerless AI' dibahas pada Bab 17D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17B (Studi Kasus 2: Game Aksi Dunia Terbuka (Ratusan Klip)) dan menjadi landasan langsung bagi Bab 17D (Studi Kasus 4: Previsualisasi Cepat Menggunakan Markerless AI). Sumber: Xsens MVN Documentation; Rokoko Studio Documentation.</p>
<h4>Kesalahan umum</h4><p>Menjadwalkan render final di hari yang sama dengan pengambilan gerak tanpa menyisakan waktu cleanup kontak kaki.</p>
</details>
<details>
<summary><h3>D. Studi Kasus 4: Previsualisasi Cepat Menggunakan Markerless AI</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan rekaman smartphone 60 FPS untuk memvalidasi blocking kamera sebelum menyewa studio.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi video latihan sutradara menjadi blok animasi kasar di Blender dalam hitungan jam.</p>
<h4>Poin bahasan</h4><ul><li>Akurasi markerless tidak setara optik, namun sudah sangat cukup untuk menguji komposisi lensa dan timing shot.</li><li>Mengurangi biaya ulang take di panggung mocap sesungguhnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbandingan kecepatan: previsualisasi markerless selesai <code>10×</code> lebih cepat daripada menjadwalkan sesi panggung penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam aktor dengan pakaian kontras dan lantai rata, ekstrak BVH kasar, retarget ke proxy rig, lalu atur kamera.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>15 shot</code> yang diuji lewat previz markerless, <code>4 shot</code> ternyata terlalu sempit bagi jangkauan kamera sehingga diubah sebelum sesi studio berbayar dimulai. Latihan: Sebutkan 2 batas kualitas yang membuat hasil markerless harus diganti mocap/keyframe saat final.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Studi Kasus 4: Previsualisasi Cepat Menggunakan Markerless AI'; rincian 'Studi Kasus 3: Iklan Cepat dengan Setelan IMU + Video' telah ditutup pada Bab 17C, sedangkan kelanjutan menuju 'Analisis Biaya dan ROI Pipeline Mocap' dibahas pada Bab 17E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17C (Studi Kasus 3: Iklan Cepat dengan Setelan IMU + Video) dan menjadi landasan langsung bagi Bab 17E (Analisis Biaya dan ROI Pipeline Mocap). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Memakai data mentah markerless untuk adegan aksi close-up yang menuntut kontak jari dan tumpuan kaki presisi.</p>
</details>
<details>
<summary><h3>E. Analisis Biaya dan ROI Pipeline Mocap</h3></summary>
<p><strong>Catatan:</strong> Perbandingan total biaya kepemilikan antara sewa studio, pembelian perangkat IMU, dan outsourcing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung titik impas (break-even) investasi perangkat internal versus jasa vendor per hari.</p>
<h4>Poin bahasan</h4><ul><li>Biaya terbesar mocap sering bukan pada hari rekaman, melainkan pada jam kerja cleanup dan retargeting.</li><li>Pemilihan mitra dengan pipeline QA rapi memangkas biaya tersembunyi revisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik impas unit: <code>N_sesi_impas = Biaya_Beli_Alat / (Biaya_Sewa_Per_Sesi - Biaya_Op_Internal)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan biaya pemeliharaan tahunan, lisensi perangkat lunak solve, dan waktu belajar tim ke perhitungan ROI.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika setelan IMU internal berharga <code>10</code> satuan biaya, sewa vendor <code>2,5</code> satuan/sesi, dan biaya operasional internal <code>0,5</code> satuan/sesi, maka titik impas tercapai pada <code>10 / (2,5 - 0,5) = 5 sesi</code>. Latihan: Hitung titik impas bila biaya sewa vendor turun ke <code>1,75</code> satuan/sesi.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Analisis Biaya dan ROI Pipeline Mocap'; rincian 'Studi Kasus 4: Previsualisasi Cepat Menggunakan Markerless AI' telah ditutup pada Bab 17D, sedangkan kelanjutan menuju 'Diagnosis Drift Translasi dan Rotasi (IMU)' dibahas pada Bab 18A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17D (Studi Kasus 4: Previsualisasi Cepat Menggunakan Markerless AI) dan menjadi landasan langsung bagi Bab 18A (Diagnosis Drift Translasi dan Rotasi (IMU)). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Membeli perangkat keras mahal tanpa mengalokasikan waktu operator untuk kalibrasi, perawatan, dan cleanup data.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Pemecahan Masalah Teknis dan Troubleshooting Mocap</h2></summary>
<p><strong>Catatan:</strong> Panduan diagnosis cepat untuk artefak paling umum: drift yaw, marker hilang massal, kaki melayang, gimbal lock, dan desinkronisasi.</p>
<details>
<summary><h3>A. Diagnosis Drift Translasi dan Rotasi (IMU)</h3></summary>
<p><strong>Catatan:</strong> Identifikasi sumber pergeseran arah hadap atau melayang perlahan pada rekaman sensor inersia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan error kalibrasi magnetik lokal dari bias giroskop termal.</p>
<h4>Poin bahasan</h4><ul><li>Bias giroskop bertambah seiring pemanasan sensor dalam 10–15 menit pertama penggunaan.</li><li>Gangguan besi di satu sudut ruangan membuat aktor mulai melenceng hanya saat melintasi zona tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji cepat: minta aktor berputar <code>360°</code> lalu kembali ke titik dan arah semula; catat selisih sudut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tunggu 5 menit pemanasan sensor, lakukan kalibrasi ulang di zona tengah bebas baja, dan reset heading tiap take panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika sudut kembali melenceng <code>18°</code> setelah 1 menit jalan lurus di area tertentu, tandai area lantai tersebut sebagai zona interferensi magnetik. Latihan: Langkah koreksi apa yang dilakukan di pascaproduksi bila yaw terlanjur melenceng linier?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Diagnosis Drift Translasi dan Rotasi (IMU)'; rincian 'Analisis Biaya dan ROI Pipeline Mocap' telah ditutup pada Bab 17E, sedangkan kelanjutan menuju 'Pemulihan Take dengan Oklusi Berat (Optical)' dibahas pada Bab 18B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17E (Analisis Biaya dan ROI Pipeline Mocap) dan menjadi landasan langsung bagi Bab 18B (Pemulihan Take dengan Oklusi Berat (Optical)). Sumber: Xsens MVN Documentation.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengoreksi drift yaw yang tidak linier hanya dengan memutar rotasi root secara konstan di frame pertama.</p>
</details>
<details>
<summary><h3>B. Pemulihan Take dengan Oklusi Berat (Optical)</h3></summary>
<p><strong>Catatan:</strong> Prosedur penyelamatan data saat properti besar menutupi seluruh bagian tubuh depan selama beberapa detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan pattern fill, pencerminan simetris, atau animasi keyframe jembatan.</p>
<h4>Poin bahasan</h4><ul><li>Saat lebih dari 30% marker di satu lengan hilang bersamaan selama >1 detik, solver otomatis cenderung gagal.</li><li>Bila aksi penting, penutupan manual berbasis video referensi sering lebih cepat daripada mencoba auto-fill.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas praktis auto-fill spline: aman di <code>≤ 0,3 s</code> (<code>≤ 36 frame @ 120 Hz</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan video referensi samping, set keyframe di pose ekstrem oklusi pada layer override, lalu blend kembali ke data bersih.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada adegan jatuh selama <code>1,5 s</code> yang tertutup meja, merekonstruksi <code>4</code> pose kunci di atas layer IK memakai video referensi lebih rapi daripada membiarkan solver menebak lintasan. Latihan: Mengapa kamera referensi HD sangat wajib menyala selama sesi optik?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pemulihan Take dengan Oklusi Berat (Optical)'; rincian 'Diagnosis Drift Translasi dan Rotasi (IMU)' telah ditutup pada Bab 18A, sedangkan kelanjutan menuju 'Perbaikan Karakter Melayang, Tenggelam, dan Skala Salah' dibahas pada Bab 18C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18A (Diagnosis Drift Translasi dan Rotasi (IMU)) dan menjadi landasan langsung bagi Bab 18C (Perbaikan Karakter Melayang, Tenggelam, dan Skala Salah). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Memaksa auto-fill spline menebak gerakan putar cepat 360° saat tangan tertutup total selama 2 detik.</p>
</details>
<details>
<summary><h3>C. Perbaikan Karakter Melayang, Tenggelam, dan Skala Salah</h3></summary>
<p><strong>Catatan:</strong> Pelacakan asal kesalahan vertikal pada tahap kalibrasi L-frame, tinggi panggul, atau skala FBX.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah masalah berada pada offset lantai sumber, skala impor 100×, atau pose retargeting.</p>
<h4>Poin bahasan</h4><ul><li>Offset konstan (mis. selalu melayang +10 cm di semua frame) biasanya berasal dari kesalahan titik pivot/offset lantai.</li><li>Offset yang berubah saat jongkok/melompat biasanya berasal dari kesalahan rasio panjang kaki.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji cepat: periksa koordinat Y/Z terendah telapak kaki pada frame diam (<code>target ≈ 0,00 m</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan tinggi kotak pembatas (bounding box) karakter sumber dan target sebelum mengutak-atik kurva root.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika karakter selalu tenggelam tepat <code>4,5 cm</code> di seluruh klip meski saat berdiri diam, tambahkan offset vertikal <code>+4,5 cm</code> pada layer root additive. Latihan: Bagaimana membedakan masalah skala impor <code>100×</code> dari salah kalibrasi panjang kaki?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Perbaikan Karakter Melayang, Tenggelam, dan Skala Salah'; rincian 'Pemulihan Take dengan Oklusi Berat (Optical)' telah ditutup pada Bab 18B, sedangkan kelanjutan menuju 'Mengatasi Tangan dan Lengan Terpelintir (Twist/Flip)' dibahas pada Bab 18D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18B (Pemulihan Take dengan Oklusi Berat (Optical)) dan menjadi landasan langsung bagi Bab 18D (Mengatasi Tangan dan Lengan Terpelintir (Twist/Flip)). Sumber: Menache (2011); Autodesk FBX Documentation.</p>
<h4>Kesalahan umum</h4><p>Menggeser posisi mesh di luar kerangka tulang sehingga pusat rotasi kaki tidak lagi berada di tumit/ujung jari.</p>
</details>
<details>
<summary><h3>D. Mengatasi Tangan dan Lengan Terpelintir (Twist/Flip)</h3></summary>
<p><strong>Catatan:</strong> Identifikasi salah urutan rotasi Euler, roll axis terbalik, atau twist bone yang tidak dibagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan Euler filter dan memverifikasi pembagian sudut putar lengan bawah (forearm twist).</p>
<h4>Poin bahasan</h4><ul><li>Rotasi lengan bawah ekstrem (<code>>90°</code>) menyebabkan efek 'permen terpelintir' (candy wrapper) bila tak ada twist bone.</li><li>Sumbu Euler yang mendekati ±90° pada sumbu tengah memicu gimbal lock.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembagian twist umum: <code>50%</code> di pergelangan/tulang twist luar, <code>50%</code> di tengah lengan bawah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan twist bone tidak dipetakan langsung ke rotasi mocap utama melainkan digerakkan oleh constraint persentase.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memutar telapak tangan <code>120°</code> hanya pada 1 tulang pergelangan membuat pergelangan gepeng; membaginya menjadi <code>60°/60°</code> pada 2 tulang twist menjaga volume tetap bulat. Latihan: Sebutkan 2 tanda visual gimbal lock di Graph Editor.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Mengatasi Tangan dan Lengan Terpelintir (Twist/Flip)'; rincian 'Perbaikan Karakter Melayang, Tenggelam, dan Skala Salah' telah ditutup pada Bab 18C, sedangkan kelanjutan menuju 'Daftar Periksa Audit Akhir Sebelum Rilis Klip' dibahas pada Bab 18E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18C (Perbaikan Karakter Melayang, Tenggelam, dan Skala Salah) dan menjadi landasan langsung bagi Bab 18E (Daftar Periksa Audit Akhir Sebelum Rilis Klip). Sumber: Parent (2012), Computer Animation, ed. 3.</p>
<h4>Kesalahan umum</h4><p>Menghapus keyframe tiap 2 frame di area terpelintir tanpa membetulkan diskontinuitas 360° terlebih dahulu.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Audit Akhir Sebelum Rilis Klip</h3></summary>
<p><strong>Catatan:</strong> Prosedur verifikasi menyeluruh atas 6 indikator kesehatan klip mocap final.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap klip memenuhi standar teknis dan artistik sebelum disatukan ke produksi.</p>
<h4>Poin bahasan</h4><ul><li>Enam poin cek: (1) bebas spike/pop, (2) Euler kontinu bebas flip, (3) kontak lantai stabil tanpa selip, (4) bebas self-intersection berat, (5) FPS/skala/nama tepat, (6) root motion sesuai spesifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang siap rilis: skor <code>6/6</code> untuk klip Hero; tidak ada cacat pada poin (1), (2), dan (3).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat status lulus tiap klip di spreadsheet pelacak atau sistem aset produksi beserta nama peninjau.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klip <code>hero_idle_01</code> lulus 5 poin tetapi gagal poin (3) karena telapak kiri bergeser <code>2,5 cm</code> dalam <code>10 frame</code>; status ditahan di <em>In Review</em> hingga IK foot-lock selesai. Latihan: Rancang daftar periksa 4 poin khusus untuk klip facial dialog.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Daftar Periksa Audit Akhir Sebelum Rilis Klip'; rincian 'Mengatasi Tangan dan Lengan Terpelintir (Twist/Flip)' telah ditutup pada Bab 18D, sedangkan kelanjutan menuju 'Hak Performa Aktor dan Persetujuan Penggunaan Ulang' dibahas pada Bab 19A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18D (Mengatasi Tangan dan Lengan Terpelintir (Twist/Flip)) dan menjadi landasan langsung bagi Bab 19A (Hak Performa Aktor dan Persetujuan Penggunaan Ulang). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Meluluskan klip dengan foot sliding minor karena menganggap penonton hanya melihat wajah karakter.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Etika, Hak Cipta Performa, dan Keamanan Data Mocap</h2></summary>
<p><strong>Catatan:</strong> Membahas kontrak persetujuan aktor, hak atas rekaman gerak dan kemiripan digital, perlindungan dataset mentah, serta standar industri.</p>
<details>
<summary><h3>A. Hak Performa Aktor dan Persetujuan Penggunaan Ulang</h3></summary>
<p><strong>Catatan:</strong> Kejelasan hukum mengenai siapa yang berhak memakai rekaman gerak di luar proyek awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun ruang lingkup lisensi penggunaan rekaman mocap untuk sekuel, DLC, atau aset toko.</p>
<h4>Poin bahasan</h4><ul><li>Data gerak manusia dan ekspresi wajah merekam identitas fisik serta gaya akting unik aktor.</li><li>Kontrak produksi modern membedakan hak pakai untuk satu judul dari hak distribusi ke pustaka umum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klausul wajib kontrak: <code>Durasi Lisensi, Media Distribusi, Hak Derivatif, dan Larangan/Izin Latih AI</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Dokumentasikan izin tertulis setiap aktor sebelum menyimpan klip mereka ke dalam repositori aset reusable studio.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memakai rekaman tarian aktor dari proyek iklan untuk melatih model AI game baru tanpa klausul izin khusus berisiko memicu sengketa hukum. Latihan: Sebutkan 2 hal yang wajib ditulis jelas saat menyewa aktor stunt mocap.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Hak Performa Aktor dan Persetujuan Penggunaan Ulang'; rincian 'Daftar Periksa Audit Akhir Sebelum Rilis Klip' telah ditutup pada Bab 18E, sedangkan kelanjutan menuju 'Penggunaan Data Mocap untuk Pelatihan Model AI' dibahas pada Bab 19B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18E (Daftar Periksa Audit Akhir Sebelum Rilis Klip) dan menjadi landasan langsung bagi Bab 19B (Penggunaan Data Mocap untuk Pelatihan Model AI). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua rekaman di studio otomatis bebas diperjualbelikan ulang sebagai paket aset komersial.</p>
</details>
<details>
<summary><h3>B. Penggunaan Data Mocap untuk Pelatihan Model AI</h3></summary>
<p><strong>Catatan:</strong> Pertimbangan privasi, kredit kreator, dan tata kelola saat membangun dataset motion synthesis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kebijakan kurasi data yang transparan dan mematuhi izin eksplisit pemilik rekaman.</p>
<h4>Poin bahasan</h4><ul><li>Model generatif gerak membutuhkan ribuan jam data mocap berkualitas tinggi.</li><li>Penggunaan dataset publik (seperti CMU Graphics Lab) tetap wajib mematuhi ketentuan atribusi/lisensi masing-masing.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aturan kurasi: catat <code>source_license</code> dan <code>consent_ai_training (Ya/Tidak)</code> pada setiap entri dataset.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan folder dataset penelitian internal yang berizin eksplisit dari proyek klien komersial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>50 jam</code> arsip mocap studio, hanya <code>18 jam</code> yang mencantumkan izin eksplisit untuk pelatihan AI; <code>32 jam</code> sisanya dikunci keluar dari skrip training. Latihan: Sebutkan 1 perbedaan antara dataset mocap publik riset dan rekaman komersial berbayar.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Penggunaan Data Mocap untuk Pelatihan Model AI'; rincian 'Hak Performa Aktor dan Persetujuan Penggunaan Ulang' telah ditutup pada Bab 19A, sedangkan kelanjutan menuju 'Keamanan Arsip Data Mentah dan Kontrol Akses' dibahas pada Bab 19C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19A (Hak Performa Aktor dan Persetujuan Penggunaan Ulang) dan menjadi landasan langsung bagi Bab 19C (Keamanan Arsip Data Mentah dan Kontrol Akses). Sumber: Carnegie Mellon University (CMU) Motion Capture Database Documentation.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan seluruh arsip proyek klien ke dalam satu dataset pelatihan model AI internal tanpa audit kontrak.</p>
</details>
<details>
<summary><h3>C. Keamanan Arsip Data Mentah dan Kontrol Akses</h3></summary>
<p><strong>Catatan:</strong> Perlindungan file C3D, video referensi wajah aktor, dan scan 3D dari kebocoran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembatasan akses berbasis peran dan pencadangan terenkripsi pada server arsip.</p>
<h4>Poin bahasan</h4><ul><li>Video referensi HMC menampilkan wajah asli aktor secara dekat sehingga termasuk data pribadi sensitif.</li><li>Kontrol akses memastikan hanya departemen relevan (mocap/cleanup/animasi) yang mengunduh bahan mentah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skema cadangan aman <code>3-2-1</code>: 3 salinan, 2 media berbeda, 1 lokasi di luar kantor (terenkripsi).</p>
<h4>Rumus &amp; prosedur</h4><p>Hapus akses sementara vendor lepas segera setelah tahap cleanup atau retargeting selesai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan arsip HMC terenkripsi di penyimpanan lokal + cadangan cloud privat berizin ketat meminimalkan risiko kebocoran sebelum film dirilis. Latihan: Mengapa video referensi panggung perlu diberi watermark ID vendor?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Keamanan Arsip Data Mentah dan Kontrol Akses'; rincian 'Penggunaan Data Mocap untuk Pelatihan Model AI' telah ditutup pada Bab 19B, sedangkan kelanjutan menuju 'Transparansi Kredit dan Kolaborasi Aktor-Animator' dibahas pada Bab 19D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19B (Penggunaan Data Mocap untuk Pelatihan Model AI) dan menjadi landasan langsung bagi Bab 19D (Transparansi Kredit dan Kolaborasi Aktor-Animator). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Membagikan tautan folder video HMC aktor secara publik tanpa sandi atau batas masa berlaku.</p>
</details>
<details>
<summary><h3>D. Transparansi Kredit dan Kolaborasi Aktor-Animator</h3></summary>
<p><strong>Catatan:</strong> Pengakuan kontribusi ganda antara performa aktor mocap dan polesan animator 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga komunikasi kreatif sejak tahap pre-produksi hingga kredit akhir produksi.</p>
<h4>Poin bahasan</h4><ul><li>Karakter digital yang ikonik lahir dari sinergi antara akting aktor, cleanup teknis, dan polesan animator.</li><li>Penghargaan kredit yang adil memperkuat reputasi studio dan hubungan dengan komunitas aktor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Standar pencantuman peran: <code>Motion Capture Performer, Mocap TD/Cleanup, Lead Animator</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan cuplikan behind-the-scenes dengan izin aktor untuk memamerkan kolaborasi performa dan teknologi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengundang aktor mocap menonton hasil render kasar sebelum sesi tambahan membantu aktor menyempurnakan gestur karakter. Latihan: Sebutkan 2 alasan mengapa istilah 'motion capture menggantikan animator' keliru di praktik studio.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Transparansi Kredit dan Kolaborasi Aktor-Animator'; rincian 'Keamanan Arsip Data Mentah dan Kontrol Akses' telah ditutup pada Bab 19C, sedangkan kelanjutan menuju 'Kepatuhan K3 dan Kesejahteraan Aktor di Panggung' dibahas pada Bab 19E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19C (Keamanan Arsip Data Mentah dan Kontrol Akses) dan menjadi landasan langsung bagi Bab 19E (Kepatuhan K3 dan Kesejahteraan Aktor di Panggung). Sumber: Menache (2011), Understanding Motion Capture, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan peran cleanup dan retargeting dalam daftar kredit produksi film atau game.</p>
</details>
<details>
<summary><h3>E. Kepatuhan K3 dan Kesejahteraan Aktor di Panggung</h3></summary>
<p><strong>Catatan:</strong> Pencegahan cedera muskuloskeletal dan kelelahan saat mengenakan perlengkapan mocap ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas durasi kerja, pemeriksaan lantai bebas kabel, dan prosedur penanganan darurat.</p>
<h4>Poin bahasan</h4><ul><li>Ruang panggung mocap yang redup dengan banyak tripod kamera meningkatkan risiko tersandung.</li><li>Pakaian ketat berbahan sintetis dan helm HMC menambah beban panas dan leher.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pedoman aman: kabel terlindung ramp karet, matras jatuh untuk aksi lompat, dan jeda hidrasi berkala.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi panggung 10 menit sebelum aktor masuk dan sediakan area pendingin di luar volume kamera.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Membatasi pemakaian helm HMC berat maksimal <code>45 menit</code> berturut-turut sebelum istirahat leher <code>10 menit</code> mencegah kelelahan dan pergeseran posisi kamera. Latihan: Susun 4 poin keselamatan dasar di panggung mocap optik.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Kepatuhan K3 dan Kesejahteraan Aktor di Panggung'; rincian 'Transparansi Kredit dan Kolaborasi Aktor-Animator' telah ditutup pada Bab 19D, sedangkan kelanjutan menuju 'Peta Integrasi Materi Buku 10' dibahas pada Bab 20A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19D (Transparansi Kredit dan Kolaborasi Aktor-Animator) dan menjadi landasan langsung bagi Bab 20A (Peta Integrasi Materi Buku 10). Sumber: Kitagawa & Windsor (2008), MoCap for Artists.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kabel daya kamera melintang bebas di jalur lari aktor tanpa pelindung lantai.</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Sintesis, Tren Masa Depan, dan Proyek Akhir Mocap</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh alur tangkap gerak dan retargeting, perkembangan AI motion synthesis, serta rancangan proyek akhir terpadu.</p>
<details>
<summary><h3>A. Peta Integrasi Materi Buku 10</h3></summary>
<p><strong>Catatan:</strong> Ringkasan benang merah dari akuisisi sensor hingga integrasi real-time game engine dan film.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan hubungan antar bab dan keputusan kunci pada tiap gerbang alur kerja mocap.</p>
<h4>Poin bahasan</h4><ul><li>Keberhasilan mocap tidak hanya ditentukan oleh mahalnya kamera, tetapi oleh disiplin pra-produksi, cleanup, dan retargeting.</li><li>Buku 10 menjadi jembatan antara rigging/akting (Buku 07–08) dengan simulasi (Buku 09) dan rendering (Buku 11).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lima pilar: <code>Capture → Solve → Cleanup → Retarget/Polish → Integrate/QA</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi ulang titik lemah pipeline di setiap akhir proyek agar sesi berikutnya lebih hemat jam kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghemat <code>10 menit</code> persiapan prop dan T-pose di panggung dapat memangkas hingga <code>4 jam</code> kerja cleanup manual di pascaproduksi. Latihan: Pilih 3 pilar terpenting bagi proyek game indie beranggaran terbatas.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Peta Integrasi Materi Buku 10'; rincian 'Kepatuhan K3 dan Kesejahteraan Aktor di Panggung' telah ditutup pada Bab 19E, sedangkan kelanjutan menuju 'Neural Motion Synthesis dan In-Betweening Berbasis AI' dibahas pada Bab 20B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19E (Kepatuhan K3 dan Kesejahteraan Aktor di Panggung) dan menjadi landasan langsung bagi Bab 20B (Neural Motion Synthesis dan In-Betweening Berbasis AI). Sumber: Menache (2011); Kitagawa & Windsor (2008).</p>
<h4>Kesalahan umum</h4><p>Berinvestasi besar di hardware kamera sementara mengabaikan waktu pelatihan operator cleanup dan retargeting.</p>
</details>
<details>
<summary><h3>B. Neural Motion Synthesis dan In-Betweening Berbasis AI</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan model deep learning untuk menjembatani celah pose panjang dan variasi gaya otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kelebihan dan batas model generatif gerak (seperti diffusion/phase-functioned networks).</p>
<h4>Poin bahasan</h4><ul><li>Neural motion in-betweening dapat menghasilkan transisi alami antara dua pose kunci berjauhan.</li><li>Style transfer memungkinkan mengubah gaya jalan 'normal' menjadi 'lelah' atau 'sombong' tanpa merekam ulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trade-off: inferensi cepat dan variasi kaya, namun terkadang muncul foot sliding mikro yang tetap butuh IK lock.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan AI motion tools untuk blocking cepat atau variasi NPC latar, lalu audit kontak kaki pada karakter utama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Model in-betweening mengisi celah <code>60 frame</code> (<code>2 s @ 30 FPS</code>) dengan transisi berat badan realistis dalam hitungan detik, menghemat waktu blocking animator. Latihan: Sebutkan 1 kelemahan model generatif saat diminta interaksi dengan properti fisik tertentu.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Neural Motion Synthesis dan In-Betweening Berbasis AI'; rincian 'Peta Integrasi Materi Buku 10' telah ditutup pada Bab 20A, sedangkan kelanjutan menuju 'Real-Time Performance Capture untuk Virtual Production' dibahas pada Bab 20C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 20A (Peta Integrasi Materi Buku 10) dan menjadi landasan langsung bagi Bab 20C (Real-Time Performance Capture untuk Virtual Production). Sumber: Holden, Komura & Saito (2017), Phase-Functioned Neural Networks for Character Control (SIGGRAPH 2017).</p>
<h4>Kesalahan umum</h4><p>Mengganti seluruh sesi rekaman hero dengan output mentah AI tanpa pemeriksaan kontak dan fisika dasar.</p>
</details>
<details>
<summary><h3>C. Real-Time Performance Capture untuk Virtual Production</h3></summary>
<p><strong>Catatan:</strong> Siaran langsung gerak aktor dan wajah ke karakter 3D di dalam panggung LED/Unreal Live Link.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga latensi total end-to-end tetap rendah agar sutradara dapat mengarahkan kamera virtual secara langsung.</p>
<h4>Poin bahasan</h4><ul><li>Virtual production menggabungkan mocap optik/IMU, Live Link facial, dan camera tracking dalam satu waktu nyata.</li><li>Latensi rendah membuat interaksi antara sutradara, kamera fisik, dan karakter digital terasa responsif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggaran latensi ideal: <code>T_total = T_capture + T_solve + T_retarget + T_render ≤ 100 ms</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Optimalkan rig real-time (hindari deformer berat) dan kunci seluruh perangkat ke satu master timecode generator (PTP/Genlock).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>T_capture = 8 ms</code>, <code>T_solve = 12 ms</code>, <code>T_retarget = 5 ms</code>, dan <code>T_render = 33 ms</code> (30 FPS), latensi total adalah <code>58 ms</code> (responsif untuk live directing). Latihan: Hitung latensi total bila <code>T_render</code> melonjak ke <code>80 ms</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Real-Time Performance Capture untuk Virtual Production'; rincian 'Neural Motion Synthesis dan In-Betweening Berbasis AI' telah ditutup pada Bab 20B, sedangkan kelanjutan menuju 'Pertanyaan Terbuka: Markerless Akurasi Tinggi dan Generalisasi' dibahas pada Bab 20D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 20B (Neural Motion Synthesis dan In-Betweening Berbasis AI) dan menjadi landasan langsung bagi Bab 20D (Pertanyaan Terbuka: Markerless Akurasi Tinggi dan Generalisasi). Sumber: Unreal Engine Live Link Documentation; Menache (2011).</p>
<h4>Kesalahan umum</h4><p>Menjalankan simulasi kain offline beriterasi tinggi di dalam scene Live Link real-time.</p>
</details>
<details>
<summary><h3>D. Pertanyaan Terbuka: Markerless Akurasi Tinggi dan Generalisasi</h3></summary>
<p><strong>Catatan:</strong> Tantangan riset terkini pada tangkap gerak tanpa setelan khusus di pencahayaan bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi batas teknologi saat ini agar pembaca kritis terhadap klaim pemasaran vendor.</p>
<h4>Poin bahasan</h4><ul><li>Menghilangkan oklusi di keramaian multi-aktor dan merekam ketegangan otot halus hanya dari kamera biasa masih menjadi topik riset.</li><li>Generalisasi pose ekstrem (senam, bela diri cepat) tanpa kesalahan rotasi jari tetap menantang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Arah riset aktif: multi-view neural reconstruction, physics-informed pose estimation, dan hybrid IMU+vision.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap alat markerless baru dengan tes standar pribadi (jalan cepat, lompat, jongkok, silang tangan).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Alat markerless yang akurat di klip berjalan lurus depan kamera sering kali gagal saat aktor berputar cepat 180° atau berjongkok menyamping. Latihan: Susun 4 skenario uji stres (stress test) untuk membandingkan dua layanan video mocap.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada 'Pertanyaan Terbuka: Markerless Akurasi Tinggi dan Generalisasi'; rincian 'Real-Time Performance Capture untuk Virtual Production' telah ditutup pada Bab 20C, sedangkan kelanjutan menuju 'Proyek Akhir Terpadu: Pipeline Mocap ke Game/Film' dibahas pada Bab 20E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 20C (Real-Time Performance Capture untuk Virtual Production) dan menjadi landasan langsung bagi Bab 20E (Proyek Akhir Terpadu: Pipeline Mocap ke Game/Film). Sumber: Parent (2012), Computer Animation, ed. 3; Mehta et al. (2017), VNect: Real-time 3D Human Pose Estimation with a Single RGB Camera (ACM SIGGRAPH 2017).</p>
<h4>Kesalahan umum</h4><p>Mempercayai video demo pemasaran yang sudah dipoles manual sebagai bukti kualitas keluaran mentah alat.</p>
</details>
<details>
<summary><h3>E. Proyek Akhir Terpadu: Pipeline Mocap ke Game/Film</h3></summary>
<p><strong>Catatan:</strong> Tugas puncak membangun paket animasi lengkap dari data mentah hingga karakter siap produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan akuisisi/impor BVH/C3D, cleanup, foot locking, retargeting lintas proporsi, dan ekspor final.</p>
<h4>Poin bahasan</h4><ul><li>Pilih salah satu jalur: (A) klip dialog 10 detik + facial untuk film pendek, atau (B) set 6 klip lokomosi loop + transisi untuk game engine.</li><li>Wajib menyerahkan playblast perbandingan raw vs final serta laporan audit QA 6 poin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Target output: <code>0</code> flip/spike, pergeseran kaki saat stance <code>< 1 cm</code>, FPS konsisten, metadata serah terima lengkap.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan 5 tahap berurutan: (1) audit & impor data mentah, (2) gap fill & filter, (3) retargeting & foot-lock, (4) additive polish, (5) validasi QA & ekspor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Paket akhir jalur game (6 klip: idle, walk, run, jump, stop, turn 180°) total <code>450 frame @ 30 FPS</code> diekspor dalam 6 file animation-only FBX (total ukuran <code>< 5 MB</code>) lengkap dengan tabel sync marker. Latihan: Buat jadwal pengerjaan 5 hari untuk menyelesaikan proyek akhir pilihan Anda.</p>
<h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada integrasi akhir 'Proyek Akhir Terpadu: Pipeline Mocap ke Game/Film'; simulasi fisika lanjut (Buku 09) serta pencahayaan/rendering (Buku 11) berada di luar buku ini.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi sejak Bab 20D (Pertanyaan Terbuka: Markerless Akurasi Tinggi dan Generalisasi) hingga paket animasi final untuk tahap simulasi (Buku 09) dan rendering (Buku 11). Sumber: Kitagawa & Windsor (2008); Menache (2011); Parent (2012).</p>
<h4>Kesalahan umum</h4><p>Menyerahkan file scene akhir yang masih berisi constraint aktif tanpa baking bersih dan tanpa laporan QA.</p>
</details>
</details>
