<h1>Character Animation: Walk Cycle dan Facial</h1>
<h2>Daftar Bab Buku 08</h2>
<p><strong>Batas Cakupan:</strong> Animasi karakter (walk/run cycle, idle, akting, facial animation: blendshape/shape key, FACS, lip sync, serta squash &amp; stretch); aplikasi (game, film, iklan); perangkat industri (Blender, Maya). Tidak membahas rigging dasar dan skinning (Buku 07), simulasi kain/rambut/fluida (Buku 09), motion capture dan retargeting (Buku 10), serta lighting dan rendering (Buku 11).</p>
<details>
<summary><h2>Bab 1: Ruang Lingkup Animasi Karakter, Gaya, dan Pipa Produksi</h2></summary>
<p><strong>Catatan:</strong> Menetapkan batas cakupan Buku 08 terhadap Buku 07 dan 09–11, laju frame produksi, spektrum gaya karakter, serta tata kelola aset rigged.</p>
<details>
<summary><h3>A. Peta Cakupan Walk Cycle dan Facial terhadap Buku Terkait</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memisahkan fokus animasi karakter (lokomosi, idle, akting, wajah, lip sync) dari rigging dasar, simulasi fisika, mocap, dan rendering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan fokus animasi karakter (lokomosi, idle, akting, wajah, lip sync) dari rigging dasar, simulasi fisika, mocap, dan rendering.</p>
<h4>Poin bahasan</h4><ul><li>Buku 08 berfokus penuh pada menghidupkan karakter yang sudah ter-rig: walk/run cycle, idle, transisi, facial animation, FACS, dan lip sync di Blender maupun Maya.</li><li>Menghemat waktu revisi lintas divisi dengan mencegah animator mengedit geometri/skinning dasar secara liar di dalam file shot.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas cakupan (scope boundary): kontrak editorial yang memetakan topik inti Buku 08 versus prasyarat Buku 07 (rigging FK/IK, skinning) dan lanjutan Buku 09 (kain/rambut/fluida), Buku 10 (mocap/retargeting), serta Buku 11 (lighting/rendering).</p>
<h4>Rumus &amp; prosedur</h4><p>Audit lingkup produksi: (1) pastikan aset memiliki rig kontrol siap pakai; (2) kerjakan lokomosi dan akting di file animasi terpisah; (3) serahkan hasil baked ke pipa engine atau simulasi sekunder.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada proyek iklan 15 detik, animator menerima rig karakter <code>hero_rig_v03.blend</code> (Buku 07). Animator menghasilkan 3 klip: <code>idle</code> (96 frame), <code>walk</code> (24 frame), dan <code>talk</code> (180 frame) pada 24 FPS (total 300 frame = 12,5 detik aktif + 2,5 detik end-card). Latihan: Klasifikasikan empat tugas berikut ke nomor buku yang tepat: (a) memperbaiki bobot bahu saat menekuk, (b) merancang senyum Duchenne AU6+AU12, (c) simulasi jubah tertiup angin, (d) retarget data BVH.</p>
<h4>Batas Cakupan</h4><p>Bila rig belum memiliki kontrol <em>squash-and-stretch</em> atau <em>jaw</em>, eskalasikan ke rigger sebelum tahap <em>blocking</em>; jangan memodifikasi tulang deform di file animasi.</p>
<h4>Keterkaitan</h4><p>Meneruskan aset hasil rigging dan skinning Buku 07 menuju tahap akting dan ekspresi. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Mencampur perbaikan <em>weight painting</em> di file shot sehingga setiap perubahan model memaksa pengulangan seluruh klip.</p>
</details>
<details>
<summary><h3>B. Laju Frame (FPS), Tempo Akting, dan Anggaran Klip</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menentukan FPS standar film, iklan, dan game serta menghitung jumlah frame siklus dari durasi target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan FPS standar film, iklan, dan game serta menghitung jumlah frame siklus dari durasi target.</p>
<h4>Poin bahasan</h4><ul><li>Laju frame mengontrol resolusi waktu gerak; pemilihan 24, 30, atau 60 FPS memengaruhi jumlah frame <em>blocking</em> dan ukuran berkas runtime.</li><li>Memastikan tempo langkah seragam ketika tim animator berkolaborasi lintas target media (cutscene film 24 FPS vs gameplay 60 FPS).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju frame (FPS, frames per second): jumlah gambar atau sampel pose per detik; durasi klip <code>T = N / FPS</code> dengan <code>N</code> jumlah frame aktif (tidak termasuk frame loop duplikat di ujung).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung frame siklus: <code>N_siklus = round(T_siklus × FPS)</code>. Untuk animasi <em>on twos</em> di film 24 FPS, frekuensi pose efektif adalah 12 pose/detik; di game real-time wajib <em>on ones</em> (30 atau 60 FPS) agar respons input tajam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Walk cycle standar berlangsung <code>T = 1,0</code> detik. Pada 24 FPS butuh <code>24</code> frame aktif (frame 1–25 dengan pose 25 = pose 1). Pada 30 FPS butuh <code>30</code> frame aktif; pada 60 FPS butuh <code>60</code> frame aktif. Latihan: Sebuah lari cepat memiliki durasi satu siklus penuh 0,6 detik. Hitung jumlah frame aktif pada 24 FPS dan 60 FPS, lalu tentukan nomor frame duplikat penutup loop.</p>
<h4>Batas Cakupan</h4><p>Untuk game mobile berdaya rendah, klip diekspor pada 30 FPS lalu diinterpolasi secara linear/kuaternion oleh engine pada layar 60 Hz.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar penentuan <em>contact frame</em> di Bab 3 dan penandaan <em>waveform</em> audio di Bab 12. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menghitung frame 1 sampai 24 lalu menyalin pose 1 ke frame 24 sehingga terjadi jeda 2 frame identik saat loop diputar.</p>
</details>
<details>
<summary><h3>C. Spektrum Gaya: Realistis, Stylized, dan Kartun</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyesuaikan amplitudo pose, timing, dan deformasi antara gaya realistis, stylized, dan kartun klasik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan amplitudo pose, timing, dan deformasi antara gaya realistis, stylized, dan kartun klasik.</p>
<h4>Poin bahasan</h4><ul><li>Keberhasilan karakter bergantung pada konsistensi gaya: <em>overshoot</em> dan <em>squash-and-stretch</em> besar cocok di kartun tetapi terasa aneh di drama realistis.</li><li>Menjaga kesatuan visual antar-animator dalam produksi seri atau game indie multi-karakter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Spektrum gaya animasi: skala penekanan fisik mulai dari <em>realistis</em> (ekspresi halus, konservasi volume ketat), <em>stylized</em> (siluet kuat, <em>exaggeration</em> 15–30%), hingga <em>kartun</em> (<em>smear frame</em>, peregangan ekstrem &gt; 40%).</p>
<h4>Rumus &amp; prosedur</h4><p>Kaidah kalibrasi gaya: (1) tetapkan persentase <em>exaggeration</em> maksimum di <em>style guide</em>; (2) kunci batas <em>squash-and-stretch</em> tulang; (3) sesuaikan tajamnya <em>ease-in/ease-out</em> di Graph Editor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada gaya realistis, tinggi panggul (<em>hip bob</em>) saat jalan berkisar <code>2–4%</code> dari tinggi karakter (pada karakter 170 cm berarti <code>3,4–6,8 cm</code>). Pada kartun, angka itu lazim diperbesar menjadi <code>8–12%</code> (<code>13,6–20,4 cm</code>). Latihan: Karakter stylized memiliki tinggi 150 cm. Tentukan rentang <em>hip bob</em> wajar bila rasio gaya ditetapkan 6–8% dari tinggi badan.</p>
<h4>Batas Cakupan</h4><p>Uji satu klip <em>walk</em> dan satu ekspresi kaget di <em>turntable</em> tim sebelum memproduksi seluruh daftar klip.</p>
<h4>Keterkaitan</h4><p>Memandu batas <em>squash-and-stretch</em> di Bab 2.A serta skala ekspresi FACS di Bab 11. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Mencampur lari kartun <em>smear frame</em> ekstrem dengan ekspresi wajah kaku ala simulasi realistis.</p>
</details>
<details>
<summary><h3>D. Persiapan Aset Rigged dari Buku 07 di Blender dan Maya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memeriksa kelayakan rig melalui sistem referensi/linking dan tes rentang gerak (<em>ROM test</em>) sebelum animasi dimulai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kelayakan rig melalui sistem referensi/linking dan tes rentang gerak (<em>ROM test</em>) sebelum animasi dimulai.</p>
<h4>Poin bahasan</h4><ul><li>File animasi wajib memisahkan rig sumber (referenced/linked) dari kunci gerak agar pembaruan rig tidak merusak pekerjaan animator.</li><li>Mencegah kerusakan permanen akibat mengedit mesh atau rig langsung di dalam puluhan file shot berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Linking / Referencing: mekanisme memuat rig dari file eksternal secara baca-saja (<em>read-only</em>) dengan <em>override</em> lokal pada kanal kontrol animasi (<code>Library Override</code> di Blender, <code>File Reference</code> di Maya).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur <em>preflight</em>: (1) verifikasi skala dunia 1,0 dan orientasi depan; (2) jalankan tes ROM 10 frame (buka rahang penuh, angkat lengan 180°, tekuk lutut 130°); (3) sembunyikan koleksi tulang deformasi (<code>DEF</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada karakter setinggi 1,75 m di Blender (<code>+Z up</code>, <code>1 unit = 1 m</code>), jika file terimpor dengan skala <code>0,01</code>, <em>root motion</em> 1,2 m/s terbaca <code>0,012 unit/s</code> sehingga langkah terlihat diam di tempat. Latihan: Susun daftar periksa 5 poin saat membuka rig baru untuk memastikan kanal rotasi Quaternion/Euler dan <em>rotation order</em> tidak menyebabkan <em>gimbal lock</em> di bahu.</p>
<h4>Batas Cakupan</h4><p>Jika rig dipakai di Blender sekaligus Maya, kunci konvensi nama kontrol dan rentang <em>limit rotation</em> di dokumen <em>rig spec</em>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan keluaran akhir Buku 07 langsung ke alur produksi Bab 3–17. Sumber: Blender Manual (Library Overrides &amp; Armatures) &amp; Autodesk Maya Documentation (File Referencing).</p>
<h4>Kesalahan umum</h4><p>Melakukan <em>Append</em> lokal tanpa <em>Link/Reference</em> sehingga perbaikan bug rig di minggu ke-3 tidak otomatis masuk ke shot lama.</p>
</details>
<details>
<summary><h3>E. Penamaan Klip, Versi, dan Struktur Berkas Animasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menerapkan konvensi penamaan klip dan folder agar integrasi ke state machine engine serta review tim bebas konflik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan konvensi penamaan klip dan folder agar integrasi ke state machine engine serta review tim bebas konflik.</p>
<h4>Poin bahasan</h4><ul><li>Struktur nama yang konsisten mempercepat pelacakan revisi, otomatisasi skrip ekspor, dan pemetaan <em>state</em> di Unity/Unreal.</li><li>Memudahkan pipeline CI/CD ekspor glTF/FBX otomatis tanpa salah menimpa klip produksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konvensi penamaan klip: pola <code>&lt;karakter&gt;_&lt;aksi&gt;_&lt;varian&gt;_v&lt;NN&gt;</code> dalam huruf kecil tanpa spasi (mis. <code>hero_walk_tired_v03</code>), dilengkapi <em>action/take</em> yang rapi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan versi: (1) simpan <em>milestone</em> terpisah (<code>_blocking</code>, <code>_spline</code>, <code>_polish</code>); (2) jangan pernah menimpa versi yang sudah lolos <em>review</em>; (3) catat jumlah frame aktif dan mode loop di metadata.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu karakter memiliki 6 klip: <code>hero_idle_loop_v02</code> (120f), <code>hero_walk_fwd_v04</code> (24f), <code>hero_run_fwd_v03</code> (16f), <code>hero_turn_l90_v01</code> (18f), <code>hero_talk_greet_v02</code> (96f), dan <code>hero_stop_v01</code> (14f). Total durasi pada 24 FPS = <code>288 / 24 = 12,0 detik</code>. Latihan: Buat nama berkas baku untuk revisi ke-5 tahap <em>polish</em> klip lari mundur karakter bernama <code>npc_guard</code>.</p>
<h4>Batas Cakupan</h4><p>Tambahkan sufiks <code>_rm</code> untuk <em>root motion</em> dan <code>_ip</code> untuk <em>in-place</em> agar programmer engine tidak keliru memasang klip.</p>
<h4>Keterkaitan</h4><p>Mendukung integrasi <em>state machine</em> di Bab 16 dan ekspor batch di Bab 17. Sumber: Unity / Unreal Engine Documentation (Animation Pipeline &amp; Naming).</p>
<h4>Kesalahan umum</h4><p>Memakai nama ambigu seperti <code>walk_final_FINAL2_revisi.blend</code> yang menyulitkan pelacakan versi yang telah disetujui.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Squash &amp; Stretch, Antisipasi, dan Bahasa Silhouette</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip klasik penguat daya hidup karakter 3D: konservasi volume, antisipasi, follow-through, kejelasan siluet, dan kontras tempo.</p>
<details>
<summary><h3>A. Konservasi Volume pada Squash &amp; Stretch 3D</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menjaga volume karakter tetap konstan saat mengalami pemipihan atau peregangan di sumbu vertikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga volume karakter tetap konstan saat mengalami pemipihan atau peregangan di sumbu vertikal.</p>
<h4>Poin bahasan</h4><ul><li>Berbeda dari gambar 2D bebas, model 3D akan tampak mengembang atau mengempis tidak wajar jika skala sumbu tidak saling mengkompensasi.</li><li>Memberi kesan elastisitas otot dan bobot pada <em>down pose</em> lari, lompat kartun, dan <em>recoil</em> pukulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konservasi volume isometrik: syarat <code>s_x × s_y × s_z = 1</code>; bila karakter meregang sepanjang sumbu vertikal <code>s_y</code>, maka skala horizontal simetris wajib <code>s_x = s_z = 1 / sqrt(s_y)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pasangan skala: <code>s_xz = s_y^(-0,5)</code>. Untuk mencegah artefak <em>shear</em> pada tulang anak, terapkan <em>squash-and-stretch</em> melalui kontrol khusus rig, bukan <em>non-uniform scale</em> langsung di tulang deform berantai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat mendarat dari lompatan, batang tubuh dipipihkan menjadi <code>s_y = 0,80</code>. Maka <code>s_x = s_z = 1 / sqrt(0,80) = 1 / 0,8944 ≈ 1,118</code>. Cek volume: <code>1,118 × 1,118 × 0,80 ≈ 1,000</code> (konstan). Latihan: Saat tolakan ke atas, torso meregang hingga <code>s_y = 1,25</code>. Hitung nilai <code>s_x</code> dan <code>s_z</code> yang mempertahankan volume tepat 100%.</p>
<h4>Batas Cakupan</h4><p>Pada gaya realistis, batasi <code>s_y ∈ [0,96, 1,04]</code>; pada kartun ekstrem dapat diperluas hingga <code>[0,70, 1,40]</code>.</p>
<h4>Keterkaitan</h4><p>Diaplikasikan kembali pada kompresi benturan lari di Bab 5.C dan pipi/rahang elastis di Bab 9. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menurunkan <code>s_y = 0,7</code> sambil membiarkan <code>s_x = s_z = 1,0</code>, membuat karakter terlihat kehilangan 30% massa secara ajaib.</p>
</details>
<details>
<summary><h3>B. Antisipasi dan Pelepasan Energi Gerak</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membangun gerak persiapan berlawanan arah (<em>anticipation</em>) sebelum aksi utama agar gerakan mudah dibaca penonton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun gerak persiapan berlawanan arah (<em>anticipation</em>) sebelum aksi utama agar gerakan mudah dibaca penonton.</p>
<h4>Poin bahasan</h4><ul><li>Gerak tanpa antisipasi terasa mendadak dan kehilangan kekuatan; antisipasi mengarahkan mata penonton ke arah aksi berikutnya.</li><li>Sangat vital pada serangan game agar pemain memiliki jendela baca (<em>telegraphing</em>) sebelum menerima kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Antisipasi (anticipation): fase pra-aksi dengan perpindahan atau rotasi berlawanan terhadap vektor aksi utama, umumnya berdurasi <code>15–25%</code> dari total durasi ketukan aksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi arah impuls utama; (2) sisipkan pose <em>coil</em> berlawanan (jongkok sebelum lompat, tarik bahu sebelum lempar); (3) lepaskan dengan akselerasi tajam (<em>fast out</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aksi lompatan penuh berdurasi 32 frame (24 FPS). Alokasi proporsional: 7 frame antisipasi jongkok (<code>21,9%</code>), 16 frame fase udara (<code>50%</code>), dan 9 frame pendaratan/pemulihan (<code>28,1%</code>). Total = <code>32 frame</code>. Latihan: Karakter memukul dalam 20 frame (30 FPS). Rancang pembagian frame antara antisipasi tarik tangan, <em>strike</em> cepat, dan <em>follow-through</em>.</p>
<h4>Batas Cakupan</h4><p>Pada game aksi kompetitif, jaga <em>anticipation</em> cukup singkat (4–8 frame pada 60 FPS) agar respons kontrol tetap terasa gesit.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi akting <em>acting beat</em> di Bab 15 dan kedipan antisipatif di Bab 10.C. Sumber: Preston Blair (1994), <em>Cartoon Animation</em>.</p>
<h4>Kesalahan umum</h4><p>Membuat <em>anticipation</em> terlalu panjang dan lambat pada aksi darurat seperti menghindar panah sehingga terasa tidak meyakinkan.</p>
</details>
<details>
<summary><h3>C. Follow-Through dan Overlapping Action pada Anggota Tubuh</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menghilangkan kesan kaku robotik dengan memberi jeda waktu (<em>phase offset</em>) pada bagian tubuh yang mengikuti gerak inti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan kesan kaku robotik dengan memberi jeda waktu (<em>phase offset</em>) pada bagian tubuh yang mengikuti gerak inti.</p>
<h4>Poin bahasan</h4><ul><li>Bagian tubuh tidak pernah berhenti serentak; pinggul bergerak lebih dulu, disusul dada, bahu, lengan atas, lengan bawah, tangan, hingga aksesori.</li><li>Membuat gerak tampak memiliki massa, kelenturan otot, dan kelembaman alami.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Overlapping action (aksi tumpang tindih): keterlambatan fase (<code>Δt</code> atau jumlah frame offset) antara penggerak utama (<em>driver</em>, mis. panggul) dan bagian pengikut (<em>driven</em>, mis. pergelangan tangan atau kepala).</p>
<h4>Rumus &amp; prosedur</h4><p>Pola offset standar: <code>t_dada = t_panggul + 1f</code>, <code>t_lengan = t_panggul + 2f</code>, <code>t_tangan = t_panggul + 3–4f</code> (pada 24 FPS). Gunakan <code>Drag</code> saat percepatan dan <code>Overshoot + Settle</code> saat berhenti.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter berhenti dari lari di frame 10 (24 FPS), panggul berhenti di frame 10, dada sedikit condong maju hingga frame 12 (+2f), kepala mengangguk hingga frame 14 (+4f), dan ujung tangan baru stabil di frame 16 (+6f). Latihan: Terapkan <em>offset</em> berurutan pada rantai 3 segmen tulang ekor sepanjang siklus 24 frame dan hitung pergeseran fase dalam satuan derajat (1 frame = 15°).</p>
<h4>Batas Cakupan</h4><p>Bila memakai <em>curve shift</em> untuk offset loop, pastikan kurva tetap memiliki <em>wrap-around</em> mulus antara frame akhir dan awal.</p>
<h4>Keterkaitan</h4><p>Diterapkan pada torsi bahu-panggul di Bab 3.C dan sinkronisasi rahang-bibir di Bab 13.C. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Mengunci seluruh kontrol tubuh pada keyframe yang persis sama sehingga karakter bergerak seperti balok kayu tunggal.</p>
</details>
<details>
<summary><h3>D. Kejelasan Silhouette dan Line of Action dari Kamera Utama</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menguji pose kunci dalam siluet hitam solid dan garis aksi (<em>line of action</em>) agar maksud karakter terbaca seketika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji pose kunci dalam siluet hitam solid dan garis aksi (<em>line of action</em>) agar maksud karakter terbaca seketika.</p>
<h4>Poin bahasan</h4><ul><li>Pose yang tampak keren dari sudut kerja bebas (<em>perspective viewport</em>) bisa tampak membingungkan bila dilihat dari kamera penonton.</li><li>Meningkatkan keterbacaan visual <em>gameplay</em> dan kejelasan penceritaan emosional film dalam kurang dari 0,5 detik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Line of action: kurva imajiner tunggal (berbentuk <code>C</code>, <code>S</code>, atau diagonal lurus) yang menyatukan arah tulang belakang, pinggul, dan anggota tubuh utama; siluet (<em>silhouette</em>) adalah kontur luar hitam polos karakter tanpa detail tekstur.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji siluet: (1) kunci tampilan ke kamera produksi; (2) matikan pencahayaan/tampilkan warna datar hitam; (3) pastikan ruang negatif (<em>negative space</em>) memisahkan lengan dari torso dan tungkai kiri dari kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>wide shot</em> karakter setinggi 200 piksel di layar, jarak celah tangan dari pinggang minimal <code>8–12 px</code> (4–6% tinggi tubuh) agar tidak menyatu menjadi gumpalan hitam saat dilihat sekilas. Latihan: Evaluasi dua pose berjalan dari sudut kamera 3/4 depan dan identifikasi satu titik <em>tangent</em> yang menutupi garis aksi.</p>
<h4>Batas Cakupan</h4><p>Pada animasi <em>game</em> isometrik, uji siluet dari sudut kamera atas (45°–60°), bukan hanya dari sejajar mata.</p>
<h4>Keterkaitan</h4><p>Berkaitan langsung dengan <em>Golden Pose</em> dan <em>staging</em> kamera di Bab 15. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kedua tangan bersilang tepat di depan dada pada pose penting sehingga gestur jari sama sekali tidak terbaca.</p>
</details>
<details>
<summary><h3>E. Moving Hold, Stagger, dan Kontras Tempo</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menjaga karakter tetap hidup saat berhenti (<em>moving hold</em>) dan menghindari ritme gerak yang datar dan monoton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga karakter tetap hidup saat berhenti (<em>moving hold</em>) dan menghindari ritme gerak yang datar dan monoton.</p>
<h4>Poin bahasan</h4><ul><li>Pause yang benar-benar beku selama lebih dari 8–10 frame membuat karakter 3D terlihat mati seperti patung (<em>freezing</em>).</li><li>Menciptakan <em>comic timing</em> tajam di iklan dan kedalaman emosional dramatis pada adegan dialog.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Moving hold: jeda pose yang tetap memiliki pergeseran mikro halus (napas, sedikit kemiringan kepala, atau pelambatan kurva <code>0,5–2%</code> amplitudo) selama durasi tahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan kontras tempo: gabungkan segmen cepat (2–4 frame) dengan tahan halus (10–20 frame) alih-alih memberi durasi sama rata (mis. semua aksi 12 frame). Pada <em>Graph Editor</em>, beri kemiringan sangat landai pada segmen <em>hold</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada jeda 16 frame setelah menoleh (24 FPS), posisi kepala berubah halus dari rotasi <code>Y = 38°</code> (frame 12) ke <code>Y = 40°</code> (frame 28) — laju <code>0,125°/frame</code> — cukup untuk mencegah kesan membeku. Latihan: Rancang urutan tempo 4 ketukan (cepat-tahan-cepat-pelan) pada total 48 frame untuk adegan karakter kaget lalu lega.</p>
<h4>Batas Cakupan</h4><p>Pada game 60 FPS, kombinasikan <em>moving hold</em> dengan sedikit <em>noise</em> pernapasan berfrekuensi rendah (0,2–0,3 Hz).</p>
<h4>Keterkaitan</h4><p>Menghubungkan prinsip tempo ke perancangan <em>idle cycle</em> di Bab 6 dan <em>acting beat</em> di Bab 15. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tangen <code>Flat/Auto</code> absolut yang membuat nilai transformasi benar-benar datar dan karakter tampak <em>hang</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Walk Cycle Klasik: Empat Pose Kunci dan Mekanika Langkah</h2></summary>
<p><strong>Catatan:</strong> Membedah anatomi empat pose kunci Richard Williams, mekanika roll kaki anti-sliding, counter-rotation bahu, jalur figure-eight panggul, dan audit loop.</p>
<details>
<summary><h3>A. Anatomi Empat Pose Kunci: Contact, Down, Passing, dan Up</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyusun empat pose utama pada setengah siklus langkah (satu langkah tunggal) untuk mendapatkan ritme jalan yang kokoh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun empat pose utama pada setengah siklus langkah (satu langkah tunggal) untuk mendapatkan ritme jalan yang kokoh.</p>
<h4>Poin bahasan</h4><ul><li>Empat pose kunci Richard Williams membentuk kerangka universal seluruh variasi walk cycle manusia maupun karakter bipedal.</li><li>Menjadi standar baku pembuatan klip lokomosi pertama dalam seluruh portofolio animator karakter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus jalan standar: 2 langkah penuh (kiri lalu kanan) dengan 8 pose kunci simetris: <code>Contact → Down → Passing → Up</code> untuk kaki kanan, dilanjutkan cerminan persis untuk kaki kiri hingga kembali ke <code>Contact</code> penutup.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembagian waktu klasik 24 FPS (1 detik/siklus): <code>Contact</code> di frame <code>1</code>, <code>Down</code> di <code>4</code>, <code>Passing</code> di <code>7</code>, <code>Up</code> di <code>10</code>, <code>Contact (mirror)</code> di <code>13</code>, <code>Down</code> di <code>16</code>, <code>Passing</code> di <code>19</code>, <code>Up</code> di <code>22</code>, <code>Contact (penutup)</code> di <code>25</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>walk</code> 24 frame (1,0 s/siklus), jarak antar-pose kunci adalah tepat <code>3 frame</code> (<code>0,125 s</code>). Tinggi panggul terendah terjadi di <code>Down</code> (frame 4 &amp; 16), sedangkan tertinggi terjadi di <code>Up</code> (frame 10 &amp; 22). Latihan: Susun daftar nomor frame keempat pose kunci + cerminannya untuk <em>walk cycle</em> cepat berdurasi 16 frame (24 FPS).</p>
<h4>Batas Cakupan</h4><p>Untuk langkah cepat (16–18 frame/siklus), geser <code>Down</code> dan <code>Up</code> ±1 frame sesuai bobot tanpa mengubah urutan empat pose.</p>
<h4>Keterkaitan</h4><p>Dasar langsung untuk variasi berat badan dan kepribadian pada Bab 4 serta lari pada Bab 5. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menaruh pose terendah tepat di <code>Passing</code> padahal seharusnya tubuh mulai naik melewati kaki tumpu, sehingga langkah terasa kempis.</p>
</details>
<details>
<summary><h3>B. Ketinggian Panggul, Roll Kaki, dan Pencegahan Foot Sliding</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengontrol transisi <em>heel-strike → flat → ball-roll → toe-off</em> dengan kurva linear pada fase kontak agar telapak bebas selip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengontrol transisi <em>heel-strike → flat → ball-roll → toe-off</em> dengan kurva linear pada fase kontak agar telapak bebas selip.</p>
<h4>Poin bahasan</h4><ul><li>Foot sliding adalah cacat paling mudah terdeteksi penonton; penyebab utamanya adalah kurva interpolasi <code>Bezier</code> melengkung saat kaki menempel di lantai.</li><li>Menjaga karakter terasa menapak berat di tanah pada <em>gameplay</em> dan bebas efek 'berjalan di atas es'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Foot sliding (selip kaki): perbedaan kecepatan horizontal antara telapak kaki tumpu dan kecepatan laju karakter/lantai saat fase kontak (<code>v_foot ≠ -v_ground</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada <em>in-place walk</em> sepanjang <code>L_langkah</code> meter per setengah siklus (<code>T_half</code>), kecepatan mundur kaki tumpu di lantai wajib konstan: <code>v_slide = L_langkah / T_half</code>. Gunakan interpolasi <code>LINEAR</code> pada sumbu translasi depan-belakang kaki selama menempel di lantai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Panjang satu langkah <code>L = 0,75 m</code> dan satu siklus penuh 24 frame (24 FPS) sehingga <code>T_half = 12/24 = 0,5 s</code>. Kecepatan konstan telapak di lantai adalah <code>0,75 / 0,5 = 1,50 m/s</code> (atau <code>0,0625 m/frame</code>). Latihan: Hitung kecepatan geser per frame untuk <em>in-place walk</em> dengan <code>L = 0,90 m</code> pada 30 FPS dan siklus penuh 30 frame.</p>
<h4>Batas Cakupan</h4><p>Selalu aktifkan <em>foot roll</em> di kontrol rig terdedikasi (pivot tumit → bola kaki → ujung jari) alih-alih menggeser IK secara manual tiap frame.</p>
<h4>Keterkaitan</h4><p>Berinteraksi langsung dengan pilihan <em>in-place vs root motion</em> di Bab 4.D. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Meninggalkan tangen <code>Auto-Clamped</code> pada sumbu maju-mundur kaki saat menyentuh tanah sehingga kaki melaju lalu mengerem sendiri.</p>
</details>
<details>
<summary><h3>C. Ayunan Lengan, Counter-Rotation Bahu, dan Torsi Tulang Belakang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menerapkan rotasi berlawanan (<em>contra-rotation</em>) antara panggul dan bahu agar keseimbangan sudut tubuh tetap terjaga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan rotasi berlawanan (<em>contra-rotation</em>) antara panggul dan bahu agar keseimbangan sudut tubuh tetap terjaga.</p>
<h4>Poin bahasan</h4><ul><li>Saat kaki kanan maju membawa sisi kanan panggul ke depan, bahu kanan secara alami berputar ke belakang untuk menetralkan momentum sudut.</li><li>Menghasilkan jalan manusiawi yang rileks; absennya <em>counter-rotation</em> langsung membuat karakter tampak kaku atau sedang baris-berbaris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Counter-rotation: sudut torsi berlawanan fase (<code>Δψ ≈ -θ_pelvis</code>) antara sumbu yaw panggul dan sumbu yaw tulang dada (<em>chest</em>), dipadukan sedikit kemiringan lateral (<em>roll/tilt</em>).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan proporsi: bila panggul berotasi yaw <code>+10°</code> (sisi kanan maju), putar dada sekitar <code>-8°</code> hingga <code>-12°</code> (bahu kiri maju), lalu jaga kepala hampir stabil (<code>±2°</code>). Ayunan lengan maksimum terjadi saat <code>Contact</code> (±1–2f <em>overlap</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>Contact</code> kanan (frame 1), panggul yaw <code>+10°</code> dan roll <code>-4°</code> (sisi kiri turun), dada yaw <code>-10°</code> dan roll <code>+4°</code>, lengan kiri maju <code>+30°</code> dan lengan kanan mundur <code>-25°</code>. Latihan: Karakter membawa tas berat di tangan kanan. Jelaskan perubahan amplitudo ayunan lengan kanan dan <em>tilt</em> bahu dibandingkan jalan normal.</p>
<h4>Batas Cakupan</h4><p>Sisipkan <em>delay</em> 1–2 frame pada ayunan lengan bawah/pergelangan tangan agar terlihat lemas mengikuti bahu.</p>
<h4>Keterkaitan</h4><p>Diterapkan pula pada lari bertorsi kuat di Bab 5 dan jalan pincang asimetris di Bab 4.C. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Memutar panggul dan bahu ke arah yang sama secara bersamaan (<em>robotic pacing</em>).</p>
</details>
<details>
<summary><h3>D. Jalur Arc Panggul (Figure-Eight) dan Pergeseran Berat Lateral</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membentuk jalur ayunan angka delapan (<em>figure-eight</em>) panggul yang menggabungkan translasi vertikal (bob) dan lateral (sway).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membentuk jalur ayunan angka delapan (<em>figure-eight</em>) panggul yang menggabungkan translasi vertikal (bob) dan lateral (sway).</p>
<h4>Poin bahasan</h4><ul><li>Berat badan tidak boleh menggantung di garis tengah kosong; panggul wajib bergeser ke atas kaki tumpu setiap kali salah satu kaki terangkat.</li><li>Menghindari kesan karakter meluncur di atas rel kereta yang lurus dan tidak punya perpindahan beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jalur figure-eight: lintasan 3D pusat massa (panggul) di bidang depan (<code>X-Y</code>/<code>X-Z</code>) hasil gabungan pergeseran lateral (<code>sway</code>, 1 siklus/siklus jalan) dan naik-turun vertikal (<code>bob</code>, 2 siklus/siklus jalan).</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio frekuensi: <code>f_bob = 2 × f_sway</code>. Puncak pergeseran lateral kanan terjadi di sekitar <code>Passing</code> kanan (frame 7), titik tengah di <code>Contact</code> (frame 1 &amp; 13), dan puncak kiri di <code>Passing</code> kiri (frame 19).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika amplitudo <em>sway</em> lateral <code>±3,5 cm</code> dan amplitudo <em>bob</em> vertikal <code>±4,0 cm</code> (karakter 170 cm), maka koordinat <code>(x, z)</code> panggul membentuk lintasan mulus dengan lebar total <code>7,0 cm</code> dan tinggi total <code>8,0 cm</code>. Latihan: Gambar/tuliskan tabel koordinat <code>(x, z)</code> panggul pada frame 1, 4, 7, 10, 13, 16, 19, dan 22 dengan <code>sway = ±3 cm</code> dan <code>bob = ±5 cm</code>.</p>
<h4>Batas Cakupan</h4><p>Periksa jalur <em>motion trail</em> panggul dari tampilan depan dan samping secara bergantian sebelum beralih ke <em>polish</em> jari.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan kalibrasi kurva vertikal terbalik saat berlari di Bab 5.C. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Melakukan <em>mirror</em> nilai translasi lateral dengan tanda yang sama sehingga kedua langkah bergeser ke sisi kanan saja.</p>
</details>
<details>
<summary><h3>E. Audit Loop Walk Cycle dengan Copy-Mirror Pose dan Pre/Post Infinity</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memastikan sambungan akhir-ke-awal siklus mulus tanpa sentakan kecepatan (<em>pop/hitch</em>) menggunakan ekstensi kurva periodik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan sambungan akhir-ke-awal siklus mulus tanpa sentakan kecepatan (<em>pop/hitch</em>) menggunakan ekstensi kurva periodik.</p>
<h4>Poin bahasan</h4><ul><li>Loop yang tampak rapi pada frame 1–24 sering menyentak di frame 24→1 karena kemiringan tangen ujung tidak sejajar.</li><li>Menghilangkan <em>stutter</em> periodik yang sangat mengganggu pada karakter pemain yang berjalan terus-menerus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pre/Post Infinity Cycle (Cycles Modifier): mode ekstrapolasi kurva yang mengulang data keyframe sebelum frame awal dan sesudah frame akhir untuk mengevaluasi kontinuitas kecepatan (<code>C¹</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) pastikan pose <code>N+1</code> identik dengan pose <code>1</code> (termasuk sudut rotasi &amp; bobot); (2) aktifkan <em>Cycles Modifier</em> / <em>Cycle Infinity</em> di Graph Editor; (3) putar rentang <code>3×</code> panjang siklus untuk melihat ada tidaknya lonjakan tangen di sambungan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika posisi kaki kiri di frame 1 adalah <code>0,375 m</code> dan di frame 25 adalah <code>0,375 m</code>, maka tangen masuk frame 1 dan tangen keluar frame 25 wajib memiliki kemiringan identik (<code>-0,0625 m/frame</code>). Latihan: Uji apa yang terjadi bila <code>render/export range</code> di-set <code>1–25</code> alih-alih <code>1–24</code> untuk siklus 24 frame pada saat diputar berulang di game engine.</p>
<h4>Batas Cakupan</h4><p>Gunakan <code>Cycle with Offset</code> pada <em>root</em> bila memeriksa <em>root motion</em> agar perpindahan karakter terus maju tanpa melompat mundur.</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan validasi <em>loop</em> di <em>BlendSpace</em> Bab 16.B dan rubrik audit Bab 18.A. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menyetel tangen frame awal/akhir ke <code>Flat</code> sehingga karakter sempat berhenti sepersekian detik setiap satu langkah penuh.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Variasi Walk Cycle, Kepribadian, dan In-Place vs Root Motion</h2></summary>
<p><strong>Catatan:</strong> Membahas modifikasi timing/spacing untuk berat badan, bahasa tubuh emosi, asimetri/pincang, perbandingan in-place vs root motion, serta navigasi medan.</p>
<details>
<summary><h3>A. Memodifikasi Timing dan Spacing untuk Berat Badan Berbeda</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengubah karakter massa (ringan, normal, berat/raksasa) melalui durasi siklus, waktu kontak ganda, dan kedalaman <em>down pose</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah karakter massa (ringan, normal, berat/raksasa) melalui durasi siklus, waktu kontak ganda, dan kedalaman <em>down pose</em>.</p>
<h4>Poin bahasan</h4><ul><li>Massa besar menghasilkan kelembaman tinggi: langkah lebih jarang, telapak lebih lama di tanah, dan tubuh merendah lebih dalam saat menumpu beban.</li><li>Membuat pemain langsung mengenali bobot musuh (ringan/lincah vs tank/berat) hanya dari pola langkahnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio double support: persentase durasi siklus ketika kedua telapak kaki menyentuh tanah bersamaan. Karakter ringan memiliki rasio rendah (<code>~10–15%</code>), sedangkan karakter berat tinggi (<code>~25–35%</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Skala durasi sederhana berdasarkan tinggi kaki/skala karakter: <code>T_baru ≈ T_dasar × sqrt(S)</code> (pendekatan pendulum). Untuk karakter berat, tambah jeda 1–2 frame di <code>Down</code> dan perkecil <em>Up</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter normal (<code>S = 1,0</code>) berjalan 1 siklus dalam 24 frame (1,0 s). Karakter raksasa (<code>S = 2,25</code>, tinggi 2,25×) diperkirakan butuh <code>T ≈ 1,0 × sqrt(2,25) = 1,50 s</code> (<code>36 frame</code> pada 24 FPS). Latihan: Hitung perkiraan durasi 1 siklus jalan untuk karakter kecil setinggi <code>0,64×</code> dari karakter standar 24 frame.</p>
<h4>Batas Cakupan</h4><p>Tambahkan sedikit <em>camera shake</em> atau <em>impact dust event</em> tepat pada frame <code>Down</code> untuk mempertegas berat karakter raksasa.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip <em>timing/spacing</em> dari Bab 1–2 ke dalam lokomosi produksi. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Mempercepat kecepatan putar animasi karakter normal 0,5× untuk membuat raksasa tanpa menambah jeda berat di <code>Down</code>.</p>
</details>
<details>
<summary><h3>B. Bahasa Tubuh Kepribadian: Percaya Diri, Lelah, dan Mengendap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menerjemahkan sifat emosional ke dalam parameter konkret: kemiringan tulang belakang, posisi kepala, dan bukaan dada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan sifat emosional ke dalam parameter konkret: kemiringan tulang belakang, posisi kepala, dan bukaan dada.</p>
<h4>Poin bahasan</h4><ul><li>Emosi karakter paling jelas terbaca dari postur inti (<em>torso/chest</em>) dan ritme kepala bahkan sebelum penonton melihat ekspresi wajah.</li><li>Menghidupkan karakter NPC sehingga kota/dunia game tidak terlihat seperti klon yang berjalan dengan animasi seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter kepribadian jalan: himpunan variabel postur utama meliputi <code>spine_pitch</code> (bungkuk/tegak), <code>head_pitch</code> (tunduk/tengadah), <code>stride_length</code>, <code>arm_swing</code>, dan <code>chest_yaw</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan dasar: (1) <em>percaya diri</em>: dada terbuka (<code>+5°</code>), dagu naik, langkah lebar; (2) <em>lelah</em>: bahu turun, punggung bungkuk (<code>-12°</code>), kaki menyeret pendek; (3) <em>mengendap (sneak)</em>: lutut ditekuk rendah, badan condong depan, tempo lambat dan <code>toe-first</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Perbandingan <code>stride</code> dan <em>timing</em> (24 FPS): jalan <em>normal</em> = <code>0,75 m / 12f</code>; <em>percaya diri</em> = <code>0,88 m / 13f</code> (mantap); <em>lelah</em> = <code>0,52 m / 16f</code> (berat); <em>sneak</em> = <code>0,60 m / 18f</code> (hati-hati dengan tahan di <code>Passing</code>). Latihan: Rancang tabel 4 parameter postur untuk kepribadian <em>gugup/terburu-buru</em> dan jelaskan bentuk kurva vertikal panggulnya.</p>
<h4>Batas Cakupan</h4><p>Pada <em>sneak</em>, geser momen kontak dari <em>heel-strike</em> menjadi <em>ball/toe-strike</em> agar terasa sunyi tanpa hentakan tumit.</p>
<h4>Keterkaitan</h4><p>Menghubungkan bahasa tubuh makro ke ekspresi mikro wajah di Bab 11 dan 14. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Hanya mengganti ekspresi wajah senang/sedih tanpa mengubah postur bahu dan tulang belakang sama sekali.</p>
</details>
<details>
<summary><h3>C. Asimetri Halus, Pincang (Limp), dan Variasi Gaya Natural</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memecah simetri sempurna menjadi siklus asimetris untuk karakter cedera, pincang, atau sekadar lebih manusiawi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah simetri sempurna menjadi siklus asimetris untuk karakter cedera, pincang, atau sekadar lebih manusiawi.</p>
<h4>Poin bahasan</h4><ul><li>Copy-mirror menghasilkan efisiensi tinggi, tetapi manusia nyata hampir selalu memiliki perbedaan halus antar-sisi kiri dan kanan.</li><li>Menambah realisme naratif bagi karakter yang baru terluka dalam pertempuran (<em>low-HP walk</em> di game).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Walk cycle asimetris (limp): siklus jalan dengan durasi langkah berbeda (<code>T_kiri ≠ T_kanan</code>) serta kedalaman tumpu berbeda untuk melindungi kaki yang cedera.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus rasio limp: <code>T_total = T_sehat + T_cedera</code>, dengan <code>T_sehat &gt; T_cedera</code> (tubuh segera meninggalkan kaki yang sakit). Alihkan berat badan menjauh dari kaki cedera dan tambah kemiringan bahu untuk kompensasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus total 30 frame (24 FPS), kaki kiri sehat menumpu <code>18 frame</code> (60%) sementara kaki kanan cedera hanya menumpu <code>12 frame</code> (40%) dengan tinggi <code>Up</code> lebih rendah 30%. Latihan: Tentukan berapa frame masing-masing langkah untuk karakter pincang sedang dengan rasio <code>58%:42%</code> pada siklus 24 frame.</p>
<h4>Batas Cakupan</h4><p>Untuk variasi sehat alami, cukup tambahkan perbedaan kecil <code>±5%</code> pada rotasi bahu atau kemiringan kepala di separuh kedua.</p>
<h4>Keterkaitan</h4><p>Menggunakan prinsip <em>looping</em> Bab 3.E tanpa memaksa <em>copy-mirror</em> penuh di separuh kedua. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Membuat <em>T_cedera</em> lebih lama dari <em>T_sehat</em>, yang justru memberi kesan karakter sangat nyaman bertumpu di kaki sakit.</p>
</details>
<details>
<summary><h3>D. Perbandingan Walk Cycle In-Place vs Root Motion</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memilih arsitektur perpindahan karakter yang tepat berdasarkan kebutuhan game engine, jaringan <em>multiplayer</em>, atau film.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih arsitektur perpindahan karakter yang tepat berdasarkan kebutuhan game engine, jaringan <em>multiplayer</em>, atau film.</p>
<h4>Poin bahasan</h4><ul><li>Keputusan <em>in-place</em> vs <em>root motion</em> memengaruhi cara programmer mengendalikan kecepatan karakter, fisika, dan replikasi jaringan.</li><li>Mencegah <em>foot sliding</em> sistemik dan memperlancar serah terima antara animator dan <em>gameplay programmer</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>In-place: karakter berjalan di titik asal <code>(0,0,0)</code> sementara kecepatan maju dikendalikan oleh kode engine; Root Motion: tulang <code>Root</code> menyimpan perpindahan aktual per frame yang diekstrak engine untuk menggerakkan kapsul fisika.</p>
<h4>Rumus &amp; prosedur</h4><p>Kesesuaian: (1) pilih <em>in-place</em> untuk game kompetitif responsif dan <em>BlendSpace</em> cepat; (2) pilih <em>root motion</em> untuk animasi <em>cinematic</em>, aksi <em>lunge</em>/serangan maju, atau game dengan realisme pijakan kaki tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada klip <code>walk</code> 24 frame dengan panjang siklus <code>1,50 m</code>, <em>in-place</em> memiliki <code>root_y(1)=0, root_y(25)=0</code> dan programmer menyetel <code>speed = 1,50 m/s</code>. Pada <em>root motion</em>, <code>root_y(1)=0</code> dan <code>root_y(25)=1,50 m</code>. Latihan: Jelaskan konsekuensi jika klip <em>root motion</em> yang berpindah <code>1,50 m</code> diekspor ke game yang juga menambahkan translasi skrip <code>1,50 m/s</code> (<em>double movement</em>).</p>
<h4>Batas Cakupan</h4><p>Bila perlu kedua mode, animasikan dalam <em>root motion</em> agar bebas selip, lalu buat skrip <em>bake</em> versi <em>in-place</em> saat ekspor.</p>
<h4>Keterkaitan</h4><p>Terkait erat dengan pencegahan <em>foot sliding</em> Bab 3.B dan pengaturan <em>BlendSpace</em> Bab 16.B. Sumber: Unreal Engine / Unity Documentation (Root Motion vs In-Place).</p>
<h4>Kesalahan umum</h4><p>Lupa mencentang opsi ekstrak <em>Root Motion</em> di Unity/Unreal sehingga karakter melompat kembali ke posisi awal setiap akhir siklus.</p>
</details>
<details>
<summary><h3>E. Navigasi Walk Cycle di Tanjakan, Turunan, dan Tikungan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyesuaikan kemiringan tubuh, panjang langkah, dan sudut tumpu kaki saat karakter menaiki tangga, menuruni lereng, atau berbelok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan kemiringan tubuh, panjang langkah, dan sudut tumpu kaki saat karakter menaiki tangga, menuruni lereng, atau berbelok.</p>
<h4>Poin bahasan</h4><ul><li>Kaki dan torso tidak tetap horizontal di medan miring; pusat massa wajib selalu jatuh di atas bidang tumpu kaki.</li><li>Meningkatkan kualitas <em>layer</em> animasi pada game petualangan 3D dan <em>IK foot placement</em> runtime.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Adaptasi kemiringan (slope adaptation): koreksi sudut <code>torso_pitch</code>, <code>stride_length</code>, dan rotasi pergelangan kaki berdasarkan sudut lereng <code>α</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kaidah medan: (1) <em>tanjakan</em> (<code>+α</code>): condongkan torso ke depan, perpendek langkah, tekuk lutut lebih tinggi saat <code>Passing</code>; (2) <em>turunan</em> (<code>-α</code>): condongkan torso sedikit ke belakang untuk mengerem, tekuk lutut lebih dalam saat <code>Contact</code>; (3) <em>tikungan</em>: miringkan (<em>bank</em>) badan ke arah dalam tikungan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat menaiki lereng <code>20°</code> dengan kecepatan <code>1,2 m/s</code>, langkah umumnya memendek sekitar <code>15–20%</code> (dari <code>0,75 m</code> menjadi <code>~0,60 m</code>) dan tulang belakang condong maju <code>+10°</code> hingga <code>+14°</code>. Latihan: Tentukan sudut kompensasi pergelangan kaki saat kaki menempel datar pada lereng turunan <code>-15°</code>.</p>
<h4>Batas Cakupan</h4><p>Untuk game modern, sediakan 3 klip dasar (datar, tanjakan, turunan) lalu padukan dengan <em>procedural foot IK</em>.</p>
<h4>Keterkaitan</h4><p>Melengkapi sistem <em>BlendSpace 2D</em> arah-dan-kecepatan pada Bab 16.B. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menggunakan klip <em>walk</em> datar langsung di tangga curam sehingga jari kaki menembus anak tangga dan tumit melayang.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Run Cycle, Sprint, dan Fase Melayang (Airborne)</h2></summary>
<p><strong>Catatan:</strong> Membahas perbedaan mekanis jalan vs lari (airborne phase), condong tubuh dan push-off, jalur vertikal panggul terbalik, smudge/smear kartun, dan blending kecepatan.</p>
<details>
<summary><h3>A. Perbedaan Mekanis Jalan vs Lari: Double Support vs Airborne</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membedakan ciri kinematika dasar lari yang memiliki fase melayang (kedua kaki di udara) dan tidak pernah memiliki <em>double support</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan ciri kinematika dasar lari yang memiliki fase melayang (kedua kaki di udara) dan tidak pernah memiliki <em>double support</em>.</p>
<h4>Poin bahasan</h4><ul><li>Lari bukan sekadar jalan yang dipercepat; transisi ke lari mengubah struktur dukungan tubuh dari <em>selalu menapak</em> menjadi <em>tolakan–melayang–mendarat</em>.</li><li>Memastikan animasi lari terasa bertenaga dan tidak seperti orang berjalan tergesa-gesa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fase melayang (airborne / flight phase): selang waktu ketika kedua telapak kaki sama-sama tidak menyentuh lantai (<code>y_kiri &gt; 0</code> dan <code>y_kanan &gt; 0</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan 4 pose lari standar (16 frame / 24 FPS): <code>Contact/Strike (1) → Down/Absorb (3) → Push-Off/Launch (5) → Airborne/Passing (7)</code> lalu cerminan di <code>9, 11, 13, 15</code>, kembali ke <code>17</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus lari <code>16 frame</code> (24 FPS, <code>0,67 s</code>), fase melayang terjadi 2× (sekitar frame 6–8 dan 14–16), mencakup <code>~25%</code> dari total durasi siklus. Latihan: Susun urutan frame kunci untuk <em>jogging</em> santai 20 frame (30 FPS) dan tandai rentang frame <em>airborne</em>.</p>
<h4>Batas Cakupan</h4><p>Untuk <em>jogging</em> pelan, fase <em>airborne</em> cukup 1 frame di tiap langkah; untuk <em>sprint</em> penuh dapat mencapai 2–3 frame.</p>
<h4>Keterkaitan</h4><p>Berkontras langsung dengan struktur <em>double support</em> pada Bab 3.A. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menjaga satu kaki selalu menyentuh lantai sepanjang klip lari sehingga hasilnya terbaca seperti jalan cepat (<em>speed walk</em>).</p>
</details>
<details>
<summary><h3>B. Condong Tubuh (Forward Lean) dan Ekstensi Push-Off</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengatur sudut condong depan dan garis lurus pendorong dari ujung kaki belakang hingga kepala saat bertolak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur sudut condong depan dan garis lurus pendorong dari ujung kaki belakang hingga kepala saat bertolak.</p>
<h4>Poin bahasan</h4><ul><li>Saat berlari, pusat massa karakter bergerak melewati titik tumpu ke depan sehingga setiap langkah menangkap tubuh sekaligus memantulkannya lagi.</li><li>Menciptakan ilusi kecepatan horizontal yang meyakinkan bahkan pada kamera <em>treadmill</em> (<em>in-place</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Garis dorong (<em>push-off line</em>): garis lurus diagonal dari titik ujung jari kaki pendorong, melewati pergelangan, lutut, panggul, hingga tulang belakang bagian atas saat fase <code>Push-Off</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Sudut condong rata-rata: <em>jog</em> <code>5°–10°</code>, <em>run</em> <code>15°–20°</code>, <em>sprint</em> <code>25°–35°</code> ke depan. Semakin cepat laju lari, semakin dalam sudut tekukan siku (<code>~90°</code> ke bawah) dan semakin kuat ekstensi lutut belakang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>sprint</em> (kecepatan 7 m/s), torso condong <code>+28°</code> depan, lutut pendorong terbuka hingga <code>~170°</code> (hampir lurus penuh), sementara lutut kaki depan terangkat tinggi membentuk sudut pinggul <code>~85°</code>. Latihan: Ukur sudut garis dorong pada karakter <em>run</em> standar dan jelaskan apa yang terjadi bila titik panggul berada di belakang ujung kaki tolakan.</p>
<h4>Batas Cakupan</h4><p>Tambahkan sedikit gerak <em>pitch</em> kepala yang tetap menatap lurus ke depan agar karakter tidak terlihat menunduk ke aspal.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep <em>Line of Action</em> dari Bab 2.D. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Membiarkan tubuh tegak 0° saat <em>sprint</em> sehingga gaya dorong terlihat lemah dan tidak atletis.</p>
</details>
<details>
<summary><h3>C. Jalur Vertikal Panggul Terbalik dan Kompresi Benturan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membalik posisi tinggi-rendah panggul dibanding jalan: titik tertinggi terjadi saat <em>airborne</em> dan terendah saat <em>absorption</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membalik posisi tinggi-rendah panggul dibanding jalan: titik tertinggi terjadi saat <em>airborne</em> dan terendah saat <em>absorption</em>.</p>
<h4>Poin bahasan</h4><ul><li>Pada walk cycle, panggul paling tinggi di <code>Passing</code> (kaki lurus menopang); pada run cycle, panggul paling tinggi justru di udara (<code>Airborne</code>).</li><li>Memberi nuansa elastis dan energi kinetik nyata yang membuat karakter tidak tampak mengambang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kurva vertikal lari terbalik: minimum lokal terjadi pada pose <code>Down/Absorb</code> (pengereman benturan satu kaki), lalu melesat mencapai maksimum lokal di tengah fase <code>Airborne</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek amplitudo vertikal: <code>Δz_run</code> biasanya <code>1,5–2,5×</code> lebih besar dibanding <code>Δz_walk</code>. Di Graph Editor, pastikan puncak <em>airborne</em> berbentuk parabola membulat (gravitasi), sedangkan lembah <em>absorb</em> tajam namun tidak memantul kaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada karakter 170 cm, bila <em>walk bob</em> <code>4 cm</code>, maka <em>run bounce</em> berkisar <code>7–10 cm</code> (mis. <code>z = -5 cm</code> saat <em>absorb</em> dan <code>z = +4 cm</code> saat puncak <em>airborne</em>). Latihan: Gambarkan skema kurva tinggi panggul (sumbu Z) sepanjang 16 frame untuk <em>run</em> vs 24 frame untuk <em>walk</em> dan tandai titik ekstremnya.</p>
<h4>Batas Cakupan</h4><p>Saat mendarat dari <em>airborne</em>, sisipkan sedikit <em>delay</em> 1 frame pada kepala dan lengan agar guncangan benturan terasa.</p>
<h4>Keterkaitan</h4><p>Menerapkan hukum <em>squash-and-stretch</em> vertikal dari Bab 2.A secara alami melalui tekukan lutut dan panggul. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Menempatkan puncak panggul tepat saat kaki mendarat sehingga tubuh terasa terseret tanpa tenaga pantul.</p>
</details>
<details>
<summary><h3>D. Sprint Kartun, Smear Frame, dan Multiple Extremes</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menerapkan teknik klasik kartun untuk kecepatan ultra-tinggi: <em>smear</em>, <em>multiple arms/legs</em>, dan siklus 8–10 frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan teknik klasik kartun untuk kecepatan ultra-tinggi: <em>smear</em>, <em>multiple arms/legs</em>, dan siklus 8–10 frame.</p>
<h4>Poin bahasan</h4><ul><li>Ketika siklus lari lebih pendek dari 10 frame (24 FPS), mata tidak lagi mampu mengurai setiap pose kaki sehingga butuh aksen optik seperti <em>smear</em>.</li><li>Memberikan sensasi energi eksplosif pada proyek iklan, serial anak, dan <em>stylized action game</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Smear frame: distorsi peregangan mesh atau duplikasi geometri 1 frame yang menghubungkan dua pose ekstrem berjauhan guna meniru <em>motion blur</em> alami di gaya kartun.</p>
<h4>Rumus &amp; prosedur</h4><p>Teknik sprint 24 FPS: gunakan siklus 8–12 frame (<code>0,33–0,50 s</code>), pertahankan condong depan ekstrem (<code>&gt; 35°</code>), dan aktifkan <em>smear</em> tepat di frame perpindahan kaki tercepat (hanya selama 1 frame).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>sprint</em> kartun 8 frame (24 FPS), kaki berpindah <code>~1,8 m</code> dalam <code>4 frame</code> (<code>0,167 s</code> = <code>10,8 m/s</code>). Tanpa <em>smear</em> atau <em>motion blur</em>, animasi terlihat berkedip (<em>strobing</em>). Latihan: Tentukan kapan sebaiknya menggunakan <em>smear geometry</em> manual vs <em>motion blur</em> render kamera pada iklan bergaya kartun 3D.</p>
<h4>Batas Cakupan</h4><p>Pastikan <em>smear mesh</em> memiliki flag visibilitas biner (aktif hanya 1 frame) agar tidak muncul di <em>in-between</em> engine 60 FPS.</p>
<h4>Keterkaitan</h4><p>Merujuk langsung pada gaya <em>kartun</em> di Bab 1.C dan teknik peregangan Bab 2.A. Sumber: Preston Blair (1994), <em>Cartoon Animation</em>.</p>
<h4>Kesalahan umum</h4><p>Membiarkan <em>smear</em> terlihat selama 3–4 frame berturut-turut sehingga karakter tampak meleleh permanen.</p>
</details>
<details>
<summary><h3>E. Variasi Jog, Run, Sprint dan Blending Kecepatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyelaraskan fase kaki antar-klip (<em>phase sync</em>) agar perpindahan dari jalan ke lari ke sprint di game engine mulus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan fase kaki antar-klip (<em>phase sync</em>) agar perpindahan dari jalan ke lari ke sprint di game engine mulus.</p>
<h4>Poin bahasan</h4><ul><li>Transisi antara dua siklus yang fase awalnya berbeda akan memicu kaki berputar silang atau melompat saat engine melakukan <em>cross-fade</em>.</li><li>Kunci utama menghasilkan <em>locomotion blend</em> mulus pada game third-person AAA.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sinkronisasi fase (phase synchronization): penyamaan titik mulai pose standar pada seluruh klip lokomosi (mis. frame 0% selalu <code>Contact</code> kaki kanan, frame 50% selalu <code>Contact</code> kaki kiri).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pemetaan: (1) pastikan durasi dinormalisasi <code>[0, 1]</code>; (2) tambahkan <em>Sync Marker</em> (<code>RightFootDown</code>, <code>LeftFootDown</code>); (3) sesuaikan rasio kecepatan gerak target: <code>v_walk ≈ 1,5 m/s</code>, <code>v_jog ≈ 3,0 m/s</code>, <code>v_run ≈ 5,0 m/s</code>, <code>v_sprint ≈ 7,5 m/s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter bertransisi di antara <code>v_jog = 3,0 m/s</code> (20f) dan <code>v_run = 5,0 m/s</code> (16f) pada nilai <code>v = 4,0 m/s</code> (<code>α = 0,5</code>), engine memadukan durasi menjadi <code>18 frame</code> dengan fase kaki kanan tepat sama-sama di <code>0%</code>. Latihan: Hitung bobot pencampuran <code>α</code> untuk kecepatan aktual <code>v = 6,0 m/s</code> di antara <code>run</code> (5,0 m/s) dan <code>sprint</code> (7,5 m/s).</p>
<h4>Batas Cakupan</h4><p>Uji hasil <em>blending</em> pada nilai tengah <code>α = 0,5</code> langsung di viewport sebelum menganggap aset selesai.</p>
<h4>Keterkaitan</h4><p>Dihubungkan langsung dengan implementasi <em>BlendSpace 1D/2D</em> di Bab 16.B. Sumber: Unreal Engine / Unity Documentation (BlendSpace &amp; Sync Markers).</p>
<h4>Kesalahan umum</h4><p>Mengekspor <code>walk</code> dimulai dari <code>Contact Kanan</code> sementara <code>run</code> dimulai dari <code>Passing Kiri</code> sehingga kaki saling silang saat <em>blend</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Idle Cycle, Napas, Weight Shift, dan Transisi Lokomosi</h2></summary>
<p><strong>Catatan:</strong> Membahas pernapasan organik, pergeseran berat halus, kedipan dan fidget non-repetitif, transisi start/stop, serta turn-in-place.</p>
<details>
<summary><h3>A. Siklus Napas Organik: Dada, Bahu, dan Tulang Belakang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menghidupkan karakter yang diam berdiri melalui gerak pernapasan bertahap yang memiliki jeda alami antara inhalasi dan ekshalasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghidupkan karakter yang diam berdiri melalui gerak pernapasan bertahap yang memiliki jeda alami antara inhalasi dan ekshalasi.</p>
<h4>Poin bahasan</h4><ul><li>Karakter yang tidak bernapas langsung terbaca seperti boneka plastik; napas menjadi fondasi seluruh <em>idle cycle</em>.</li><li>Membuat adegan diam dialog, layar pemilihan karakter, dan menu utama game terasa bernyawa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus napas normal: pola ritmis dengan rasio inhalasi : ekshalasi : jeda ≈ <code>40% : 45% : 15%</code>, berdurasi <code>3,5–5,0 detik</code> per napas saat santai (12–17 napas/menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Koordinasi tulang: (1) dada mengembang dan sedikit terangkat (<code>+2°</code> s/d <code>+4°</code> pitch); (2) bahu naik 1–2 cm dengan <em>delay</em> 2–3 frame; (3) kepala melakukan sedikit koreksi balik agar pandangan tetap lurus ke target.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>idle</em> 4 detik (96 frame @ 24 FPS): inhalasi frame <code>1–38</code> (38f), tahan puncak <code>38–42</code> (4f), ekshalasi <code>42–84</code> (42f), jeda santai <code>84–96</code> (12f). Latihan: Sesuaikan rasio dan durasi satu siklus napas untuk karakter yang baru selesai <em>sprint</em> (terengah-engah, ~40 napas/menit).</p>
<h4>Batas Cakupan</h4><p>Tambahkan <em>offset</em> 3 frame pada <em>head stabilizer</em> agar mata karakter tidak ikut mengangguk naik-turun saat menarik napas.</p>
<h4>Keterkaitan</h4><p>Dasar utama untuk <em>moving hold</em> Bab 2.E dan akting tenang Bab 15. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menggerakkan naik-turun seluruh bahu dan tulang belakang secara simetris seperti pompa mekanis berirama sinus sempurna.</p>
</details>
<details>
<summary><h3>B. Weight Shift dan Micro-Adjustment saat Berdiri</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menghindari postur patung dengan memindahkan titik tumpu berat secara halus dari kaki kanan ke kiri setiap beberapa detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari postur patung dengan memindahkan titik tumpu berat secara halus dari kaki kanan ke kiri setiap beberapa detik.</p>
<h4>Poin bahasan</h4><ul><li>Manusia jarang berdiri dengan berat 50:50 sempurna lebih dari beberapa detik; secara refleks pinggul bergeser ke satu kaki (<em>contrapposto</em>).</li><li>Mencegah karakter terlihat membosankan dan mengulang-ulang gerak kecil terlalu cepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Weight shift (pergeseran beban): perpindahan proyeksi pusat massa (panggul) ke satu sisi kaki tumpu sambil melonggarkan lutut dan menurunkan bahu sisi berlawanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Komposisi <em>contrapposto</em>: bila beban berpindah ke kaki kanan, panggul sedikit miring naik di kanan (<code>roll +4°</code>), dada mengkompensasi miring turun di kanan (<code>roll -3°</code>), dan lutut kiri menekuk santai sedikit ke depan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam klip <em>idle</em> panjang <code>240 frame</code> (10 detik @ 24 FPS), karakter bertumpu di kanan (<code>f1–80</code>), bergeser lembut selama <code>f80–120</code> (1,67 s), lalu bertumpu di kiri (<code>f120–210</code>), dan kembali ke awal (<code>f210–240</code>). Latihan: Tentukan pasangan sudut <em>roll</em> panggul dan dada ketika karakter menumpu berat ke kaki kiri agar kepala tetap lurus.</p>
<h4>Batas Cakupan</h4><p>Pastikan kaki yang tidak menahan beban tetap memiliki <em>contact</em> datar atau ujung jari menempel agar tidak melayang.</p>
<h4>Keterkaitan</h4><p>Berkontribusi pada estetika pose <em>acting beat</em> di Bab 15.B. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Menggeser panggul ke samping tanpa menekuk lutut bebas sehingga kedua kaki tampak kaku dan meluncur.</p>
</details>
<details>
<summary><h3>C. Kedipan Mata Alami, Saccade, dan Fidget Non-Repetitif</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memecah repetisi mekanis pada <em>idle</em> menggunakan variasi interval kedip mata, gerakan lirik mata (<em>saccade</em>), dan <em>fidget</em> acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah repetisi mekanis pada <em>idle</em> menggunakan variasi interval kedip mata, gerakan lirik mata (<em>saccade</em>), dan <em>fidget</em> acak.</p>
<h4>Poin bahasan</h4><ul><li>Jika kedipan mata selalu muncul tepat setiap 2,0 detik dalam loop, penonton segera sadar karakter hanyalah program berulang.</li><li>Menjaga kesan natural karakter NPC dan protagonis selama pemain diam membaca dialog atau peta.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saccade: lonjakan gerak mata cepat antar titik fokus (<code>20–50 ms</code>) yang terjadi bahkan saat seseorang menatap satu objek; fidget: gerak kecil opsional (merapikan kerah, menggaruk leher) yang dipicu secara acak terpisah dari <em>base idle</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola produksi: (1) simpan <em>base idle</em> murni (napas + <em>weight shift</em>); (2) buat 2–4 klip <em>fidget</em> terpisah berdurasi 1–3 detik; (3) biarkan engine memicu <em>fidget</em> secara acak tiap <code>8–20 detik</code> dan kedipan tiap <code>3–6 detik</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>idle</em> 5 detik (120 frame @ 24 FPS), tempatkan 1 kedip normal (<code>f34–38</code>, 4f) dan 1 <em>double-blink</em> ringan atau variasi di klip <em>overlay</em> terpisah. Latihan: Hitung peluang pengulangan yang terasa mekanis bila satu klip <em>idle</em> berisi batuk setiap 4 detik dibanding sistem <em>random trigger</em> 12–25 detik.</p>
<h4>Batas Cakupan</h4><p>Jangan membakar <em>fidget</em> dramatis (seperti menguap lebar) langsung ke dalam loop 4 detik <em>base idle</em>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kontrol mata di sini dengan bahasan detail <em>eye darts</em> pada Bab 10. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Memasukkan gerak menggaruk kepala ke dalam <em>idle</em> utama 3 detik sehingga karakter terlihat gelisah berulang kali.</p>
</details>
<details>
<summary><h3>D. Transisi Idle-ke-Walk (Start) dan Walk-ke-Idle (Stop)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa merancang klip jembatan akselerasi dan deselerasi sehingga karakter tidak langsung 'meledak' berjalan dalam 1 frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang klip jembatan akselerasi dan deselerasi sehingga karakter tidak langsung 'meledak' berjalan dalam 1 frame.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa klip <em>start/stop</em>, perpindahan instan dari <em>idle</em> ke <em>walk</em> terasa ringan, patah, dan kehilangan bobot tubuh.</li><li>Meningkatkan bobot (<em>game feel</em>) dan kualitas <em>cutscene</em> ketika karakter mulai bergerak atau berhenti di depan lawan bicara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klip transisi (<em>start/stop</em>): animasi jembatan yang memindahkan pusat massa dari titik diam seimbang menuju momentum <code>v_walk</code> (<em>start</em>), atau sebaliknya meredam momentum hingga stabil (<em>stop</em>).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan <em>Start</em> (12–16f @ 24 FPS): condongkan tubuh/pinggul ke depan lebih dulu (antisipasi jatuh 3–4f), baru dorong kaki pertama hingga mencapai pose <code>Contact</code>. Urutan <em>Stop</em> (14–20f): kaki pengerem menapak lebih kuat, tubuh sedikit <em>overshoot</em> ke depan, lalu <em>settle</em> ke pose <em>idle</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>Start</em> 12 frame menuju jalan <code>1,5 m/s</code>, frame 1–4 memiliki kecepatan <code>~0,2 m/s</code> (mulai miring), frame 4–9 melaju <code>~0,9 m/s</code>, dan frame 9–12 menyamai <code>1,5 m/s</code> tepat pada <em>Contact</em> kiri. Latihan: Gambarkan profil kecepatan (sumbu Y) terhadap waktu untuk <em>Stop</em> 16 frame yang memiliki <em>overshoot</em> kecil sebelum berhenti total di <code>0 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Untuk game responsif cepat, izinkan pemain membatalkan (<em>cancel</em>) akhir klip <em>stop</em> kembali ke <em>start</em>.</p>
<h4>Keterkaitan</h4><p>Menyambungkan <em>idle</em> Bab 6 dengan <em>walk</em> Bab 3 serta <em>state machine</em> Bab 16.A. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menempatkan kaki <em>start</em> langsung di udara pada frame ke-2 tanpa pergeseran panggul ke depan terlebih dahulu.</p>
</details>
<details>
<summary><h3>E. Turn-in-Place (90° dan 180°) dengan Inersia Pinggul-Kepala</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menggerakkan karakter berputar di tempat (<code>90°</code> atau <code>180°</code>) mengikuti urutan alami mata → kepala → bahu → panggul → kaki.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggerakkan karakter berputar di tempat (<code>90°</code> atau <code>180°</code>) mengikuti urutan alami mata → kepala → bahu → panggul → kaki.</p>
<h4>Poin bahasan</h4><ul><li>Memutar kapsul karakter secara instan di tempat tanpa langkah kaki membuat sepatu karakter tampak berputar seperti gasing.</li><li>Menjadikan orientasi NPC menghadap pemain saat diajak bicara terasa sangat sinematik dan berbobot.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Turn-in-place: klip rotasi <em>yaw</em> karakter di tempat dengan titik pangkal tetap, umumnya diproduksi dalam 4 varian (<code>L90</code>, <code>R90</code>, <code>L180</code>, <code>R180</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan inersia putaran: (1) mata &amp; kepala menoleh ke arah target (<code>t0</code>); (2) dada/bahu mulai berputar (<code>t0 + 2–3f</code>); (3) panggul mengikuti (<code>t0 + 4f</code>); (4) kaki melangkah memutar secara berurutan (kaki luar lalu kaki dalam); (5) seluruh tubuh <em>settle</em> di sudut target.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada klip <code>turn_r90</code> 18 frame (24 FPS): kepala mulai berputar di frame 1 dan sampai <code>90°</code> di frame 10; dada <code>f4–14</code>; panggul <code>f5–15</code>; langkah kaki kanan <code>f5–11</code> dan penyesuaian kaki kiri <code>f10–17</code>. Latihan: Rancang urutan <em>frame</em> untuk <code>turn_l180</code> 24 frame dengan 2 langkah kaki sedang.</p>
<h4>Batas Cakupan</h4><p>Aktifkan <em>root rotation</em> pada klip <em>turn-in-place</em> jika engine mendukung agar orientasi akhir tersinkron tepat tanpa selip.</p>
<h4>Keterkaitan</h4><p>Menggunakan mekanika <em>overlapping action</em> Bab 2.C dan menjadi salah satu <em>state</em> utama di Bab 16.A. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Memutar tulang <code>Root</code> 90° secara serempak sejak frame 1 sementara kedua telapak kaki terkunci lurus ke depan.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Anatomi Wajah, Blendshape/Shape Key, dan Arsitektur Kontrol</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur otot ekspresi, matematika morph target/blendshape beserta limitasi liniernya, corrective combo shape, pemisahan kiri-kanan, dan hierarki kontrol wajah.</p>
<details>
<summary><h3>A. Kelompok Otot Ekspresi Utama dan Lipatan Kulit Alami</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memetakan otot penggerak utama wajah (<em>frontalis</em>, <em>corrugator</em>, <em>orbicularis oculi/oris</em>, <em>zygomaticus</em>, <em>depressor</em>) ke arah lipatan kulit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan otot penggerak utama wajah (<em>frontalis</em>, <em>corrugator</em>, <em>orbicularis oculi/oris</em>, <em>zygomaticus</em>, <em>depressor</em>) ke arah lipatan kulit.</p>
<h4>Poin bahasan</h4><ul><li>Ekspresi realistis tidak hanya menarik sudut bibir; otot wajah menekan lemak dan kulit sehingga membentuk kerutan tegak lurus terhadap arah tarikan otot.</li><li>Mencegah ekspresi karakter terlihat seperti topeng karet yang hanya meregangkan kulit tanpa volume pipi atau kerutan alis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Arah lipatan ekspresi: garis kerutan selalu terbentuk tegak lurus (<code>90°</code>) terhadap serat otot yang berkontraksi (mis. otot <em>frontalis</em> menarik vertikal → kerutan dahi horizontal).</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan lima otot inti: (1) <em>frontalis</em> → naik alis; (2) <em>corrugator supercilii</em> → kerut tengah alis; (3) <em>orbicularis oculi</em> → menyipit mata &amp; <em>crow's feet</em>; (4) <em>zygomaticus major</em> → tarik sudut bibir ke atas-luar (senyum); (5) <em>depressor anguli oris</em> → tarik sudut bibir ke bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter tersenyum tulus, otot <em>zygomaticus major</em> mengangkat sudut bibir <code>~1,0–1,4 cm</code> ke atas-samping sekaligus mendorong pipi ke atas sehingga kelopak bawah ikut menyipit (<em>crow's feet</em>). Latihan: Sebutkan arah garis kerutan kulit yang muncul ketika otot <em>corrugator</em> berkontraksi saat karakter marah atau bingung.</p>
<h4>Batas Cakupan</h4><p>Pada karakter stylized atau kartun, sederhanakan jumlah kerutan namun tetap pertahankan perubahan volume pipi dan bentuk siluet alis.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan anatomis untuk pemetaan Action Unit FACS pada Bab 11. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mencetak lipatan dahi vertikal saat alis naik (seharusnya horizontal), membuat anatomi ekspresi terasa janggal.</p>
</details>
<details>
<summary><h3>B. Matematika Morph Target / Blendshape dan Limitasi Linier</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memahami rumus penjumlahan <em>delta vertex</em> pada blendshape serta keterbatasan lintasan lurus saat rotasi rahang atau kelopak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami rumus penjumlahan <em>delta vertex</em> pada blendshape serta keterbatasan lintasan lurus saat rotasi rahang atau kelopak.</p>
<h4>Poin bahasan</h4><ul><li>Blendshape memindahkan setiap vertex dari pose netral (<code>P_0</code>) ke target (<code>P_k</code>) di sepanjang garis lurus, bukan busur melingkar.</li><li>Mendorong penggunaan tulang rotasi atau <em>in-between shape key</em> untuk gerak melingkar demi mencegah klip bola mata.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Morph target (blendshape / shape key): deformasi mesh berbasis vektor perpindahan <code>ΔP_k = P_k - P_0</code> dengan bobot <code>w_k ∈ [0, 1]</code>, dirumuskan sebagai <code>P(w) = P_0 + Σ w_k · ΔP_k</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Limitasi linier: saat membuka rahang atau menutup kelopak mata (yang sejatinya berupa rotasi busur sudut <code>θ</code>), interpolasi garis lurus <code>P_0 + 0,5·ΔP</code> memendekkan jarak ke poros (<code>cos(θ/2)</code>), menyebabkan dagu mengecil atau kelopak menembus bola mata di bobot <code>0,5</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika rahang berotasi <code>θ = 40°</code> dengan panjang <code>r = 10 cm</code>, pada titik tengah <code>w = 0,5</code> perpindahan linier menempatkan ujung dagu pada radius <code>r·cos(20°) = 9,397 cm</code> — menyusut <code>~6%</code> (<code>0,60 cm</code>) dibanding busur asli. Latihan: Hitung persentase penyusutan radius di titik tengah <code>w = 0,5</code> untuk kelopak mata yang berotasi <code>60°</code> dari terbuka ke tertutup penuh.</p>
<h4>Batas Cakupan</h4><p>Pada format glTF 2.0, bobot blendshape diekspor sebagai array kanal <code>weights</code> dengan satu nilai skalar per target.</p>
<h4>Keterkaitan</h4><p>Langsung memotivasi pendekatan <em>in-between</em> (Bab 7.C) dan <em>hybrid bone+blendshape</em> (Bab 8.B). Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Memakai satu shape key <code>blink</code> linier dari terbuka penuh ke tertutup penuh tanpa <em>in-between</em> sehingga kelopak memotong kornea di tengah kedip.</p>
</details>
<details>
<summary><h3>C. In-Between Shape Key dan Corrective Combo Shape</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengatasi penyusutan linier dengan <em>in-between</em> dan memperbaiki benturan ekstrem saat dua ekspresi aktif bersamaan menggunakan <em>combo shape</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatasi penyusutan linier dengan <em>in-between</em> dan memperbaiki benturan ekstrem saat dua ekspresi aktif bersamaan menggunakan <em>combo shape</em>.</p>
<h4>Poin bahasan</h4><ul><li>Kombinasi dua shape kuat seperti <code>smile</code> + <code>mouthOpen</code> hampir selalu menggelembung atau menipiskan pipi jika hanya dijumlahkan secara mentah.</li><li>Menghasilkan lipatan pipi dan sudut bibir bersih pada akting <em>close-up</em> film maupun dialog game AAA.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Corrective combo shape (PSD, pose-space deformation): shape key tambahan yang hanya aktif sebanding dengan hasil kali bobot pemicunya, misalnya <code>w_combo = w_A × w_B</code> (atau <code>min(w_A, w_B)</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) aktifkan <code>w_A = 1</code> dan <code>w_B = 1</code> bersamaan; (2) pahat (<em>sculpt</em>) mesh perbaikan <code>P_target</code>; (3) simpan delta koreksi <code>ΔP_combo = P_target - (P_0 + ΔP_A + ΔP_B)</code>; (4) ikat bobotnya dengan driver <code>w_A * w_B</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>smile = 0,8</code> dan <code>jawOpen = 0,5</code>, maka aktivasi <em>combo shape</em> <code>smile_jawOpen_fix</code> adalah <code>0,8 × 0,5 = 0,40</code>. Ketika salah satu bobot <code>0</code>, <em>combo shape</em> otomatis nonaktif (<code>0,0</code>). Latihan: Hitung bobot korektif <code>browUp_blink_fix</code> ketika <code>browUp = 1,0</code> dan <code>blink = 0,7</code> memakai rumus perkalian vs rumus <code>min</code>.</p>
<h4>Batas Cakupan</h4><p>Untuk game mobile beranggaran ketat, batasi <em>combo shape</em> pada 5–8 pasangan paling sering bertabrakan (<code>smile+jawOpen</code>, <code>funnel+jawOpen</code>, <code>blink+browDown</code>).</p>
<h4>Keterkaitan</h4><p>Melengkapi struktur blendshape Bab 7.B sebelum dibatasi anggarannya di Bab 8.E. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Memahat koreksi tanpa mengurangkan kontribusi <code>ΔP_A + ΔP_B</code> sehingga deformasi pipi terlipat dua kali lipat (<em>double deformation</em>).</p>
</details>
<details>
<summary><h3>D. Pemisahan Kiri-Kanan (Split Shape) dan Konvensi Penamaan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memecah ekspresi simetris menjadi sisi kiri (<code>_L</code>) dan kanan (<code>_R</code>) agar animator dapat menciptakan asimetri emosional yang hidup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah ekspresi simetris menjadi sisi kiri (<code>_L</code>) dan kanan (<code>_R</code>) agar animator dapat menciptakan asimetri emosional yang hidup.</p>
<h4>Poin bahasan</h4><ul><li>Wajah manusia hampir tidak pernah bergerak 100% simetris; pemisahan <em>left/right</em> sangat penting untuk ekspresi ragu, sinis, atau senyum miring.</li><li>Memudahkan animator menyusun ekspresi <em>sneer</em>, kerlingan mata, dan variasi emosi campuran tanpa membuat dua kali lipat sculpt manual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Split shape (masking pemisahan sisi): pembagian satu shape simetris <code>S</code> menjadi <code>S_L</code> dan <code>S_R</code> menggunakan <em>vertex group/falloff</em> garis tengah bertransisi halus agar memenuhi <code>S_L + S_R = S</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan: gunakan transisi bobot halus (kurva <em>smoothstep</em> lebar <code>1–2</code> <em>edge loop</em>) melintasi sumbu tengah <code>x = 0</code> sehingga saat <code>S_L = 1</code> dan <code>S_R = 1</code> tidak muncul garis patah tajam maupun tonjolan ganda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada konvensi ARKit/game standar, <code>mouthSmileLeft</code> dan <code>mouthSmileRight</code> memakai <em>suffix</em> eksplisit; karakter sinis cukup mengaktifkan <code>mouthSmileLeft = 0,65</code> dan <code>mouthSmileRight = 0,05</code>. Latihan: Jelaskan cacat visual di hidung dan tengah bibir atas jika pemisahan <code>L/R</code> memakai batas tegas <code>x &gt; 0</code> tanpa <em>soft falloff</em>.</p>
<h4>Batas Cakupan</h4><p>Pastikan selalu menyimpan nama <em>basis/master shape</em> netral dan tidak mencampur urutan penamaan <code>Left/_L/l_</code> dalam satu proyek.</p>
<h4>Keterkaitan</h4><p>Mendukung asimetri bibir Bab 9.E dan pemetaan standar ARKit Bab 11.E. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Memakai perspektif kamera penonton alih-alih sisi anatomis karakter sehingga label <code>Left</code> dan <code>Right</code> tertukar di engine.</p>
</details>
<details>
<summary><h3>E. Hierarki Kontrol Wajah: Rahang, Bibir, Mata, dan Alis</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengorganisasi kontrol <em>UI picker / on-face controllers</em> ke dalam lapisan besar-ke-kecil yang intuitif bagi animator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengorganisasi kontrol <em>UI picker / on-face controllers</em> ke dalam lapisan besar-ke-kecil yang intuitif bagi animator.</p>
<h4>Poin bahasan</h4><ul><li>Rig wajah yang efisien mengikuti alur berpikir Jason Osipa: kunci gerak besar (kepala &amp; rahang) lebih dulu, baru bentuk mulut, mata, alis, dan detail kecil.</li><li>Mempercepat kecepatan <em>blocking</em> dialog dan ekspresi hingga 2–3× serta mempermudah pembersihan F-Curve.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Arsitektur kontrol bertingkat: lapisan (1) primer/siluet (kepala, rahang, kelopak); (2) sekunder/ekspresi (sudut bibir, alis, pipi); (3) tersier/<em>tweak</em> (lipatan hidung, posisi tepat sudut mulut).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema kontrol 2D (<em>Joystick/Board</em> Osipa): <code>Mouth_Board</code> dengan sumbu vertikal <code>Smile(+) / Frown(-)</code> dan horizontal <code>Wide(+) / Narrow(-)</code>; pisahkan papan <em>sync</em> dialog dari kontrol <em>tweak</em> supaya animator mudah mengedit kurva di Graph Editor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membentuk bunyi 'O' sambil tersenyum tipis, animator menggeser <code>Jaw = -0,4</code> (buka), <code>Wide/Narrow = -0,8</code> (mengerucut), dan <code>Smile/Frown = +0,2</code> (sudut naik) — cukup 3 kanal alih-alih 25 slider. Latihan: Kelompokkan 8 kontrol berikut ke lapisan primer, sekunder, atau tersier: <code>jaw</code>, <code>head</code>, <code>eye_aim</code>, <code>cheek_puff</code>, <code>brow_inner_L</code>, <code>lip_tweak_corner_R</code>, <code>blink_L</code>, <code>mouth_wide</code>.</p>
<h4>Batas Cakupan</h4><p>Tambahkan tombol/atribut <code>Reset Facial</code> yang mengembalikan seluruh kanal ekspresi ke pose netral dalam 1 klik.</p>
<h4>Keterkaitan</h4><p>Diterapkan langsung pada dua kanal utama Osipa di Bab 12.D. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menumpuk 60+ <em>tweak bone</em> kecil di atas bibir dengan ukuran identik sehingga animator bingung memilih kontrol utama saat <em>blocking</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Topologi Wajah, Aliran Loop, dan Rigging Wajah Ringan</h2></summary>
<p><strong>Catatan:</strong> Membahas edge loop konsentris mata/mulut, pendekatan hybrid tulang+blendshape, sticky lips, rigging lidah/gigi, dan anggaran data wajah untuk game.</p>
<details>
<summary><h3>A. Edge Loop Konsentris Mata, Mulut, dan Garis Nasolabial</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memastikan topologi mesh wajah mengalir melingkar mengikuti otot agar ekspresi tidak pecah (<em>pinching</em>) saat terdeformasi kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan topologi mesh wajah mengalir melingkar mengikuti otot agar ekspresi tidak pecah (<em>pinching</em>) saat terdeformasi kuat.</p>
<h4>Poin bahasan</h4><ul><li>Kualitas animasi wajah sangat dibatasi oleh arah aliran poligon; tanpa loop konsentris, kelopak dan bibir akan berkerut menyilang.</li><li>Mencegah robekan shading dan artefak bayangan hitam di sudut mata/bibir saat <em>close-up</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Edge loop fungsional: rangkaian poligon segi empat (<em>quad</em>) tertutup yang mengelilingi rongga mata (<em>periorbital loop</em>), mulut (<em>perioral loop</em>), serta lipatan pipi-hidung (<em>nasolabial loop</em>).</p>
<h4>Rumus &amp; prosedur</h4><p>Standar minimum: minimal <code>12–16</code> segmen melingkar di sekitar mulut dan <code>10–14</code> segmen di kelopak mata untuk <em>game</em>, serta <code>24+</code> segmen untuk <em>close-up film</em>. Tempatkan titik bintang (<em>5-pole</em>) di area deformasi rendah seperti tulang pipi luar atau dahi samping.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat sudut bibir ditarik naik <code>1,2 cm</code> untuk senyum lebar, <em>nasolabial loop</em> yang menyambung dari sayap hidung mengitari mulut memungkinkan kulit terlipat mulus di satu jalur <em>edge</em> tanpa artefak zigzag segitiga. Latihan: Evaluasi di mana posisi <em>pole</em> yang aman dan area mana yang wajib bebas segitiga (<em>tri</em>) pada karakter game dialog.</p>
<h4>Batas Cakupan</h4><p>Gunakan kepadatan poligon lebih tinggi tepat di bibir dalam (<em>vermilion border</em>) agar <em>roll-in</em> bibir tidak terlihat bersudut patah.</p>
<h4>Keterkaitan</h4><p>Syarat utama sebelum memahat <em>blendshape</em> pada Bab 7 dan mekanika bibir Bab 9. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menempatkan <em>edge loop</em> grid kotak-kotak lurus seperti dinding batu di sekitar mulut sehingga bibir merobek menyilang saat membentuk 'O'.</p>
</details>
<details>
<summary><h3>B. Pendekatan Hybrid: Tulang Rahang/Mata + Blendshape Ekspresi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menggabungkan keunggulan rotasi busur tulang untuk rahang/mata dengan kelenturan pahatan blendshape untuk ekspresi otot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan keunggulan rotasi busur tulang untuk rahang/mata dengan kelenturan pahatan blendshape untuk ekspresi otot.</p>
<h4>Poin bahasan</h4><ul><li>Tulang sangat efisien dan bebas penyusutan linier untuk engsel (<code>jaw</code>, <code>eyeball</code>, <code>eyelid</code>, <code>tongue</code>), sedangkan blendshape unggul untuk lipatan organik kulit.</li><li>Standar industri utama pada hampir semua game modern (Unreal MetaHuman, Unity) dan film animasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rig wajah hybrid: arsitektur gabungan di mana transformasi kaku/berbusur dikendalikan tulang deformasi (<code>DEF_jaw</code>, <code>DEF_eye_L/R</code>, <code>DEF_tongue</code>) dan perubahan permukaan kulit dikendalikan blendshape.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembagian peran optimal: (1) tulang: rahang, bola mata, kelopak utama (opsional), lidah, leher; (2) blendshape: senyum, cemberut, kerut hidung, alis, <em>cheek puff</em>, dan <em>corrective</em> sudut mulut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rahang membuka <code>35°</code> via rotasi tulang <code>DEF_jaw</code> (menjaga volume dagu <code>100%</code> di setiap sudut), lalu kombinasi <em>blendshape</em> <code>mouthStretch</code> (<code>w=0,3</code>) menjaga ketegangan kulit pipi tetap rapi. Latihan: Bandingkan jumlah kanal dan kualitas gerak saat menutup kelopak mata memakai tulang berporos pusat bola mata vs blendshape tunggal linier.</p>
<h4>Batas Cakupan</h4><p>Untuk game mobile ultra-ringan, dapat menggunakan <em>bone-only facial rig</em> (12–20 tulang) guna menghemat memori vertex.</p>
<h4>Keterkaitan</h4><p>Mengatasi kelemahan lintasan linier blendshape yang dianalisis pada Bab 7.B. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menggunakan blendshape murni untuk memutar bola mata ke kiri/kanan sehingga bola mata gepeng saat melirik ekstrem.</p>
</details>
<details>
<summary><h3>C. Sticky Lips dan Pemisahan Bibir Atas-Bawah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menciptakan efek bibir yang saling menempel sejenak (<em>zipper/sticky</em>) di tengah atau tepi saat mulut baru mulai terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menciptakan efek bibir yang saling menempel sejenak (<em>zipper/sticky</em>) di tengah atau tepi saat mulut baru mulai terbuka.</p>
<h4>Poin bahasan</h4><ul><li>Pada manusia nyata, bibir tidak selalu membuka serentak dari tepi ke tepi; kelembapan membuat bibir berpisah secara bertahap dari tengah ke samping atau sebaliknya.</li><li>Meningkatkan realisme mikro pada adegan <em>close-up</em> dialog film dan iklan karakter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sticky lips (zipper lips): mekanisme <em>constraint/driver</em> yang menempelkan pasangan bibir atas-bawah pada posisi tengah (<code>t_mid</code>) meskipun rahang sudah mulai membuka, disertai faktor lepasan <code>zip ∈ [0, 1]</code> kiri/kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus pencampuran posisi bibir: <code>y_atas = lerp(y_rahang_atas, y_mid, zip_x)</code> dan <code>y_bawah = lerp(y_rahang_bawah, y_mid, zip_x)</code> untuk tiap kolom titik bibir <code>x</code>. Membuka <code>zip</code> dari tengah memberi nuansa artikulasi 'B/P/M' realistis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ketika karakter mengucapkan kata 'PA', rahang mulai turun di frame 1 (<code>10%</code>), tetapi <code>sticky_center</code> menahan bibir tetap tertutup selama <code>2 frame</code> hingga tekanan lepas mendadak di frame 3 — memberi aksen letupan 'P' kuat. Latihan: Rancang urutan pembukaan <code>sticky</code> kiri, tengah, dan kanan selama 4 frame untuk senyum menyeringai sinis sambil bicara.</p>
<h4>Batas Cakupan</h4><p>Jika rig tidak memiliki kontrol <em>sticky</em>, tiru efeknya secara manual dengan <em>tweak</em> bibir tengah menahan 1–2 frame setelah rahang turun.</p>
<h4>Keterkaitan</h4><p>Berinteraksi langsung dengan konsonan plosif 'P/B/M' pada lip sync Bab 12. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Membuka bibir secara kaku bersamaan dengan rahang dari frame pertama sehingga kata 'MAMA' terlihat mengambang tanpa tekanan bibir.</p>
</details>
<details>
<summary><h3>D. Rigging Lidah, Gigi, dan Volume Rongga Mulut</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengatur posisi relatif gigi atas (statis terhadap tengkorak), gigi bawah (mengikuti rahang), dan rantai lidah 3–4 segmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur posisi relatif gigi atas (statis terhadap tengkorak), gigi bawah (mengikuti rahang), dan rantai lidah 3–4 segmen.</p>
<h4>Poin bahasan</h4><ul><li>Mulut tanpa gigi dan lidah yang benar akan terlihat seperti lubang hitam kosong ketika karakter berbicara atau tertawa lebar.</li><li>Memberi detail artikulasi akurat pada konsonan 'L', 'T', 'D', 'N', dan 'TH' di shot <em>close-up</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Struktur rongga mulut internal: <code>upper_teeth</code> terikat tulang kepala (<code>DEF_head</code>), <code>lower_teeth</code> dan <code>tongue_root</code> terikat tulang rahang (<code>DEF_jaw</code>), dengan <em>oral cavity/inner mouth bag</em> tertutup rapat.</p>
<h4>Rumus &amp; prosedur</h4><p>Rig lidah standar: rantai <code>3–4</code> tulang FK (<code>base</code>, <code>mid</code>, <code>tip</code>) plus kontrol <code>width/curl</code>. Pastikan <code>lower_teeth</code> tidak menembus pipi saat rahang bergeser lateral (<code>jaw_side</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada konsonan 'L' dan 'TH', ujung lidah (<code>tongue_tip</code>) terangkat <code>~35°–45°</code> menyentuh pangkal gigi atas, sedangkan rahang hanya membuka tipis <code>~8°–12°</code>. Latihan: Jelaskan kesalahan fatal bila gigi atas ikut di-parent ke tulang rahang (<code>DEF_jaw</code>) saat karakter membuka mulut.</p>
<h4>Batas Cakupan</h4><p>Saat kamera jauh (<em>wide shot</em>), animasi lidah dapat disederhanakan hanya aktif pada bunyi vokal terbuka besar ('A/O') dan 'L'.</p>
<h4>Keterkaitan</h4><p>Melengkapi sistem <em>jaw kinematics</em> di Bab 9.A dan artikulasi konsonan Bab 13.C. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Membiarkan bagian belakang mulut berlubang terbuka sehingga cahaya tembus dari tengkuk karakter ketika rahang terbuka lebar.</p>
</details>
<details>
<summary><h3>E. Anggaran Blendshape dan Kompresi Data Wajah untuk Game</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menghitung memori VRAM dan biaya <em>vertex shader</em> dari jumlah blendshape agar performa game tetap stabil pada 30/60 FPS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung memori VRAM dan biaya <em>vertex shader</em> dari jumlah blendshape agar performa game tetap stabil pada 30/60 FPS.</p>
<h4>Poin bahasan</h4><ul><li>Setiap blendshape menambah data <em>delta</em> posisi/normal per vertex yang harus disimpan di memori dan dihitung GPU tiap frame.</li><li>Memastikan karakter kerumunan (<em>crowd NPC</em>) di game tidak menghabiskan RAM/VRAM atau menurunkan FPS di konsol genggam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Estimasi memori morph target: <code>Mem ≈ N_shapes × N_vert_wajah × 12 byte</code> (untuk <code>vec3</code> posisi <em>float32</em>; kalikan 2× bila menyertakan normal delta).</p>
<h4>Rumus &amp; prosedur</h4><p>Prinsip optimasi: (1) pisahkan mesh kepala/wajah dari tubuh (<em>material/mesh split</em>) agar blendshape tidak memindai ribuan vertex sepatu/baju; (2) buang <em>delta</em> nol (<em>sparse storage</em> di glTF/engine); (3) pangkas jumlah shape ke anggaran target (mobile: 15–30, PC/konsol: 52 ARKit+).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter memiliki kepala <code>4.000 vertex</code> dan <code>52</code> blendshape ARKit. Memori posisi <em>float32</em> penuh ≈ <code>52 × 4.000 × 12 B = 2.496.000 B</code> (<code>2,50 MB</code>, desimal). Jika disatukan dengan tubuh <code>20.000 vertex</code>, membengkak <code>5×</code> menjadi <code>12,48 MB</code>. Latihan: Hitung penghematan memori (dalam MB) jika karakter 12.000 vertex dipecah sehingga 35 blendshape wajah hanya memengaruhi 3.000 vertex kepala.</p>
<h4>Batas Cakupan</h4><p>Untuk NPC jauh (<em>LOD2/LOD3</em>), matikan <em>blendshape</em> wajah sepenuhnya dan ganti dengan tulang rahang sederhana.</p>
<h4>Keterkaitan</h4><p>Diterapkan kembali pada tahap optimasi ekspor glTF/FBX di Bab 16.E dan 17.A. Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Menyimpan 60 blendshape ekspresi pada satu mesh tunggal <em>full-body</em> 30.000 vertex sehingga GPU menghitung ulang kaki setiap kali karakter berkedip.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Mekanika Rahang, Bibir, Pipi, dan Asimetri Mulut</h2></summary>
<p><strong>Catatan:</strong> Membahas kinematika rahang (rotasi+translasi), wide vs narrow bibir, lip roll-in/out, volume pipi/puff, serta asimetri sneer.</p>
<details>
<summary><h3>A. Kinematika Rahang: Engsel Rotasi dan Translasi Maju-Bawah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mensimulasikan gerak buka rahang nyata yang memadukan rotasi engsel di <em>condyle</em> dengan sedikit luncuran maju-bawah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mensimulasikan gerak buka rahang nyata yang memadukan rotasi engsel di <em>condyle</em> dengan sedikit luncuran maju-bawah.</p>
<h4>Poin bahasan</h4><ul><li>Rahang manusia tidak berputar di satu poros pintu kaku di bawah telinga; saat membuka lebar, sendi <em>temporomandibular (TMJ)</em> sedikit bergeser maju.</li><li>Membuat teriakan, tawa lepas, dan bunyi vokal terbuka ('AA/AW') terlihat kuat dan anatomis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kinematika rahang majemuk: bukaan kecil (<code>0°–15°</code>) didominasi rotasi murni; bukaan lebar (<code>&gt; 20°</code>) menyertakan translasi maju (<code>+0,3–0,8 cm</code> pada skala manusia) serta sedikit pergeseran lateral (<code>±0,4 cm</code>) untuk gaya mengunyah/akting.</p>
<h4>Rumus &amp; prosedur</h4><p>Penempatan pivot: letakkan pangkal tulang <code>DEF_jaw</code> di dekat lubang telinga bagian depan-bawah (sendi TMJ), bukan tepat di tengah dagu atau ujung tengkuk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada karakter dewasa, buka rahang maksimum untuk teriak (<code>~32°</code>) disertai translasi maju <code>+0,5 cm</code> sehingga jarak antar gigi seri atas dan bawah terbuka sekitar <code>4,2–4,8 cm</code> tanpa dagu menembus leher. Latihan: Jelaskan perbedaan siluet dagu dan lipatan leher jika pivot <code>DEF_jaw</code> salah diletakkan terlalu dekat dengan bagian depan dagu.</p>
<h4>Batas Cakupan</h4><p>Selalu beri kunci <em>jaw translation</em> sedikit terlambat (<code>+1f</code>) atau hanya saat bukaan melewati <code>50%</code>.</p>
<h4>Keterkaitan</h4><p>Salah satu dari dua kanal primer dalam metode dialog Jason Osipa (Bab 12.D). Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Membiarkan rahang membuka terlalu jauh ke belakang sehingga menekan kulit leher dan menciptakan lipatan dagu ganda aneh.</p>
</details>
<details>
<summary><h3>B. Pelebaran (Wide) vs Pengerucutan (Narrow/Funnel) Bibir</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menguasai sumbu bentuk bibir utama yang membedakan vokal senyum lebar ('EE/IH') dan vokal membulat maju ('OO/UW/W').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguasai sumbu bentuk bibir utama yang membedakan vokal senyum lebar ('EE/IH') dan vokal membulat maju ('OO/UW/W').</p>
<h4>Poin bahasan</h4><ul><li>Perubahan bentuk horizontal bibir memberikan kontras visual paling kuat dalam membaca dialog bahkan tanpa suara.</li><li>Membuat <em>lip sync</em> tetap terbaca jelas meski kamera berada agak jauh atau dilihat dari sudut tiga perempat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sumbu Wide–Narrow: rentang deformasi horizontal dan kedepan-belakang bibir antara <code>Wide</code> (sudut bibir ditarik lebar tipis ke samping, 'EE') dan <code>Narrow/Funnel</code> (sudut bibir merapat dan memajukan bibir seperti corong, 'OO').</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan kanal: perlakukan <code>Wide/Narrow</code> terpisah dari <code>Jaw Open</code>. Saat mengucapkan 'WOAH', bibir tetap di <code>Narrow</code> sambil <code>Jaw</code> turun membuka lalu bergeser perlahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kata 'YOU' (<code>y-oo</code>), sudut bibir menyempit dari netral <code>100%</code> menjadi <code>~55%</code> lebar sambil ujung bibir maju <code>+1,2 cm</code> ke depan (<em>protrusion</em>). Latihan: Urutkan posisi <code>Wide/Narrow</code> (<code>-1</code> sempit s/d <code>+1</code> lebar) dan <code>Jaw</code> (<code>0</code> tutup s/d <code>1</code> buka) untuk mengucapkan kata 'WE-OH-EE'.</p>
<h4>Batas Cakupan</h4><p>Pada suara 'W/OO', pastikan bibir maju (<em>push out</em>) dan tidak sekadar memipih rata ke dalam gigi.</p>
<h4>Keterkaitan</h4><p>Menjadi sumbu kedua pada sistem <em>Osipa Mouth Board</em> di Bab 12.D. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menggerakkan <code>Wide</code> dan <code>Narrow</code> melalui dua slider terpisah yang tidak saling meniadakan sehingga keduanya bisa bernilai <code>1,0</code> bersamaan.</p>
</details>
<details>
<summary><h3>C. Roll Bibir Masuk (Roll-In) dan Keluar (Roll-Out)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menganimasikan perputaran tepi bibir ke dalam (<em>lip tuck/roll-in</em> untuk konsonan 'F/V/M') dan ke luar (<em>pout/roll-out</em> untuk cemberut/kiss).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganimasikan perputaran tepi bibir ke dalam (<em>lip tuck/roll-in</em> untuk konsonan 'F/V/M') dan ke luar (<em>pout/roll-out</em> untuk cemberut/kiss).</p>
<h4>Poin bahasan</h4><ul><li>Menggerakkan bibir hanya ke atas-bawah membuat konsonan 'F/V' terlihat seperti bibir terpotong rata, bukan tergulung ke gigi.</li><li>Menciptakan perbedaan tajam antar-konsonan bibir sehingga akting dialog tampak profesional dan artikulatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lip roll: rotasi kelengkungan bibir mengelilingi sumbu <em>vermilion border</em> — <code>Roll-In</code> menyembunyikan permukaan dalam bibir ke arah gigi, <code>Roll-Out</code> membalik bagian basah bibir ke depan.</p>
<h4>Rumus &amp; prosedur</h4><p>Aplikasi viseme: (1) konsonan <code>F/V</code>: gulung <code>lower_lip_roll_in</code> (<code>0,6–0,9</code>) dan angkat hingga menyentuh tepi gigi atas; (2) konsonan <code>B/P/M</code>: gulung ringan kedua bibir ke dalam (<code>0,3–0,5</code>) sambil merapat; (3) ekspresi <em>pout/kiss</em>: <code>roll_out</code> (<code>0,7–1,0</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kata 'FIVE', terdapat 2 puncak <code>lower_lip_roll_in</code>: saat konsonan 'F' awal (<code>0,85</code>) dan 'V' akhir (<code>0,70</code>), diselingi bukaan rahang vokal 'AI' (<code>0,65</code>). Latihan: Bedakan posisi bibir atas dan bawah antara konsonan 'B' (tekanan dua bibir) dan konsonan 'V' (bibir bawah menyentuh gigi atas).</p>
<h4>Batas Cakupan</h4><p>Jika rig memiliki <em>tweak</em> bibir tipis/tebal, pasangkan sedikit kompresi vertikal saat bibir menggulung masuk (<em>lip press</em>).</p>
<h4>Keterkaitan</h4><p>Mendukung pemetaan viseme detail pada Bab 12.A dan koartikulasi Bab 13.A. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Lupa menempelkan bibir bawah ke gigi atas saat <code>F/V</code>, membuat huruf tersebut terbaca seperti 'H' atau 'A' terbuka.</p>
</details>
<details>
<summary><h3>D. Volume Pipi, Puff, dan Respons terhadap Ekspresi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menjaga pipi ikut bereaksi terhadap dorongan sudut bibir (senyum), tarikan rahang (menguap), atau udara (<em>cheek puff</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga pipi ikut bereaksi terhadap dorongan sudut bibir (senyum), tarikan rahang (menguap), atau udara (<em>cheek puff</em>).</p>
<h4>Poin bahasan</h4><ul><li>Pipi yang mati kaku saat mulut tersenyum lebar membuat karakter tampak seperti mengalami kelumpuhan wajah atau memakai topeng keras.</li><li>Menyempurnakan kesan volume elastis wajah di bawah pencahayaan <em>rim light</em> dan <em>side key light</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompresi/ekspansi pipi: perubahan volume daging pipi di antara tulang zigomatik dan sudut rahang, dipicu oleh tekanan sudut mulut (<code>cheek_raise</code>), bukaan rahang lebar (<code>cheek_stretch</code>), atau udara (<code>cheek_puff</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungan gerak: setiap peningkatan <code>smile</code> (<code>0 → 1</code>) wajib mendorong <code>cheek_raise</code> sekitar <code>0,4–0,8×</code> agar lipatan nasolabial terbentuk alami; sebaliknya, saat <code>jawOpen</code> penuh, pipi sedikit tertarik menipis ke dalam (<em>hollow</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter menggembungkan pipi menahan tawa (<em>puff</em>), kedua sisi pipi mengembang keluar <code>~1,0–1,5 cm</code> sambil bibir terkunci rapat (<code>roll_in = 0,4</code>, <code>mouth_press = 0,8</code>). Latihan: Jelaskan perubahan kontur pipi ketika karakter menghisap pipi ke dalam (<em>cheek suck</em>) sambil mengerutkan bibir.</p>
<h4>Batas Cakupan</h4><p>Hubungkan sebagian <code>cheek_raise</code> ke driver otomatis dari <code>smile</code> namun sisakan kontrol <em>offset</em> manual untuk akting halus.</p>
<h4>Keterkaitan</h4><p>Berkaitan langsung dengan pembedaan senyum Duchenne (AU6+AU12) di Bab 11.B. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mengangkat pipi tanpa batas saat mulut terbuka lebar sehingga muncul benjolan daging tidak wajar di bawah mata.</p>
</details>
<details>
<summary><h3>E. Asimetri Bibir, Sneer, dan Ekspresi Sinis/Ragu</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memecah kesimetrisan pose wajah untuk membangun ekspresi kompleks seperti jijik sebelah (<em>sneer</em>), ragu, sinis, dan senyum miring.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah kesimetrisan pose wajah untuk membangun ekspresi kompleks seperti jijik sebelah (<em>sneer</em>), ragu, sinis, dan senyum miring.</p>
<h4>Poin bahasan</h4><ul><li>Simetri murni tampak formal dan kaku; asimetri kecil (<code>10–30%</code>) seketika memberi karakter niat batin, subteks, dan kepribadian.</li><li>Membuat adegan dialog film dan <em>cutscene</em> game sarat subteks emosional tanpa perlu menambah kalimat naskah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekspresi asimetris: penerapan bobot berbeda antara kontrol kiri dan kanan (mis. <code>mouth_shift_L/R</code>, <code>upper_lip_raiser_L</code> / <em>sneer</em>), atau menggeser seluruh bentuk mulut sedikit ke satu sisi pipi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) geser <em>mass</em> mulut <code>±0,3–0,6 cm</code> ke sisi yang aktif berbicara/tersenyum; (2) kombinasikan satu sisi <em>sneer</em> (<code>AU9/AU10</code>) dengan alis sisi sama turun tipis; (3) imbangi dengan sedikit kemiringan kepala berlawanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ekspresi sinis (<em>smirk</em>), atur <code>mouthSmileLeft = 0,70</code>, <code>mouthSmileRight = 0,05</code>, <code>mouthShift = +0,35</code> (kiri), <code>browInnerUpRight = 0,30</code>, dan <code>headRoll = -5°</code>. Latihan: Rancang 4 parameter asimetri untuk ekspresi <em>jijik menahan bau tak sedap</em> pada sudut kamera 3/4.</p>
<h4>Batas Cakupan</h4><p>Pada karakter kartun, perkuat pergeseran lateral mulut (<em>mouth slide</em>) ke arah kamera agar profil samping tetap sangat ekspresif.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan <em>split shapes</em> dari Bab 7.D dan mengarah ke <em>mixed emotions</em> Bab 14.C. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menggunakan ekspresi simetris penuh pada setiap reaksi terkejut, ragu, dan marah sehingga wajah terasa seperti stiker digital.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Animasi Mata, Kelopak, Alis, dan Fokus Pandang</h2></summary>
<p><strong>Catatan:</strong> Membahas eye darts anti-dead-stare, fleshy eye, kedipan ekspresif, kontrol alis, serta dilasi pupil dan squint untuk shot close-up.</p>
<details>
<summary><h3>A. Arah Pandang (Eye Darts) dan Mencegah Dead Stare</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menjaga mata karakter tampak berpikir dan sadar lingkungan melalui lonjakan pandang cepat (<em>eye darts</em>) dan perpindahan fokus antar-mata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga mata karakter tampak berpikir dan sadar lingkungan melalui lonjakan pandang cepat (<em>eye darts</em>) dan perpindahan fokus antar-mata.</p>
<h4>Poin bahasan</h4><ul><li>Mata adalah titik pusat perhatian penonton; bila mata diam menatap lurus selama lebih dari 2 detik, karakter langsung tampak kosong (<em>dead stare</em>).</li><li>Menghidupkan karakter seketika dalam adegan berpikir, ragu, atau mendengarkan dialog lawan bicara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Eye dart (saccade): perpindahan rotasi bola mata yang sangat cepat (<code>1–2 frame</code> @ 24 FPS) antar dua titik fokus tanpa interpolasi <em>ease-in/out</em> lambat.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola interpolasi: gunakan kurva <em>step-like</em> tajam (transisi 1–2 frame) lalu tahan di target selama <code>12–48 frame</code> (0,5–2,0 s). Saat menatap wajah lawan bicara di <em>close-up</em>, lompatkan fokus bolak-balik secara halus antara mata kiri dan kanan lawan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dialog 4 detik (96 frame @ 24 FPS), bola mata berpindah 3×: menatap mata kiri lawan (<code>f1–30</code>), lompat 1f ke mata kanan (<code>f31–58</code>), turun singkat ke mulut (<code>f59–70</code>), lalu kembali ke mata kiri (<code>f71–96</code>). Latihan: Tentukan berapa frame transisi rotasi bola mata yang paling wajar untuk perpindahan sudut pandang <code>15°</code> pada 24 FPS dan 60 FPS.</p>
<h4>Batas Cakupan</h4><p>Pada <em>aim constraint</em>, pastikan target mata cukup jauh (minimal 1–2 meter untuk dialog) agar mata tidak tampak juling (<em>cross-eyed</em>).</p>
<h4>Keterkaitan</h4><p>Menjadi syarat utama sebelum melakukan <em>audit close-up</em> pada Bab 18.B. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menggerakkan bola mata dengan kurva <em>Bezier</em> lambat selama 12 frame sehingga mata terasa melayang tidak fokus seperti mengantuk.</p>
</details>
<details>
<summary><h3>B. Fleshy Eye: Pelacakan Otomatis Kelopak terhadap Bola Mata</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengaitkan sedikit gerak kelopak atas dan bawah ke rotasi bola mata agar kulit di sekitar mata terasa melekat lembut pada kornea.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan sedikit gerak kelopak atas dan bawah ke rotasi bola mata agar kulit di sekitar mata terasa melekat lembut pada kornea.</p>
<h4>Poin bahasan</h4><ul><li>Kornea mata menonjol sedikit melengkung; saat bola mata melihat ke atas, kelopak atas terdorong naik; saat melihat ke bawah, kelopak atas ikut turun menutup sebagian iris.</li><li>Meningkatkan realisme wajah pada setiap <em>eye dart</em> tanpa membebani animator membuat kunci kelopak ganda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fleshy eye (eyelid follow): kopling otomatis (via driver/constraint) di mana rotasi kelopak mengikuti <code>20%–50%</code> rotasi pitch bola mata (mis. kelopak atas mengikuti lebih kuat saat melihat ke bawah).</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio standar: saat bola mata turun <code>-20°</code>, kelopak atas ikut turun <code>-10°</code> s/d <code>-14°</code> dan kelopak bawah turun <code>-4°</code> s/d <code>-6°</code>. Pertahankan lapisan <em>offset</em> manual agar animator tetap bisa mengedit <em>blink</em> atau mata melotot.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika koefisien <code>eyelid_follow = 0,45</code> dan karakter mendongakkan bola mata <code>+18°</code> ke atas, kelopak atas otomatis terangkat <code>+8,1°</code> untuk memperlihatkan bagian bawah iris secara alami. Latihan: Jelaskan mengapa mata karakter tampak melotot menyeramkan bila fitur <em>fleshy eye</em> dimatikan saat karakter melihat lurus ke bawah.</p>
<h4>Batas Cakupan</h4><p>Pastikan rotasi kelopak memiliki <em>clamp</em> agar kelopak tidak menembus masuk ke soket alis saat karakter melirik ekstrem ke atas.</p>
<h4>Keterkaitan</h4><p>Melengkapi arsitektur rig hybrid Bab 8.B dan mencegah artefak <em>dead stare</em> Bab 10.A. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menyalakan <code>fleshy eye</code> 100% sehingga kelopak menempel mati mengikuti mata tanpa jeda atau ruang ekspresi.</p>
</details>
<details>
<summary><h3>C. Kedipan Ekspresif: Cepat, Lembut, dan Antisipatif</h3></summary>
<p><strong>Catatan:</strong> Memeriksa merancang variasi durasi dan kurva kedipan sesuai emosi serta memanfaatkan kedipan sebagai jembatan transisi arah pandang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang variasi durasi dan kurva kedipan sesuai emosi serta memanfaatkan kedipan sebagai jembatan transisi arah pandang.</p>
<h4>Poin bahasan</h4><ul><li>Manusia jarang berkedip simetris lambat; kelopak menutup jauh lebih cepat daripada saat membuka kembali.</li><li>Menjadikan kedipan bukan sekadar jadwal biologis, melainkan alat penekanan akting dan pemindah fokus penonton.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Struktur kedip asimetris (normal): fase menutup cepat (<code>1–2 frame</code>), fase tahan tertutup (<code>0–1 frame</code>), dan fase membuka lebih lembut (<code>3–5 frame</code>) pada 24 FPS.</p>
<h4>Rumus &amp; prosedur</h4><p>Klasifikasi kedip (24 FPS): (1) <em>normal</em>: <code>5–7 frame</code> total; (2) <em>kaget/waspada</em>: <code>3–4 frame</code> tajam; (3) <em>mengantuk/sedih</em>: <code>10–16 frame</code> lambat dengan tahan tertutup 4–6 frame. Sisipkan <em>anticipation blink</em> saat karakter menoleh cepat &gt; <code>30°</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kedip normal 6 frame (24 FPS): <code>f1</code> terbuka (<code>0%</code>), <code>f2</code> setengah tutup (<code>60%</code>), <code>f3</code> tertutup rapat (<code>100%</code>), <code>f4</code> mulai buka (<code>65%</code>), <code>f5</code> (<code>25%</code>), <code>f6</code> terbuka penuh (<code>0%</code>). Latihan: Rancang kurva persentase penutupan kelopak untuk kedip mengantuk 14 frame (24 FPS) dan kedip kaget 3 frame.</p>
<h4>Batas Cakupan</h4><p>Jika memungkinkan, tambahkan jeda halus <code>1 frame</code> antara kelopak mata kiri dan kanan pada ekspresi kartun yang jenaka.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung sebagai jembatan transisi emosi pada Bab 14.B. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Membuat kedipan simetris lambat (5 frame menutup, 5 frame membuka) sehingga karakter selalu terlihat seperti sedang mengantuk berat.</p>
</details>
<details>
<summary><h3>D. Kontrol Alis: Inner, Outer, Furrow, dan Makna Emosional</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memecah pergerakan alis menjadi bagian dalam (<em>inner</em>), tengah (<em>mid</em>), dan luar (<em>outer</em>) untuk membangun nuansa emosi presisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah pergerakan alis menjadi bagian dalam (<em>inner</em>), tengah (<em>mid</em>), dan luar (<em>outer</em>) untuk membangun nuansa emosi presisi.</p>
<h4>Poin bahasan</h4><ul><li>Satu tombol alis naik-turun saja tidak cukup membedakan antara <em>terkejut</em>, <em>sedih memohon</em>, dan <em>marah tajam</em>.</li><li>Memperjelas emosi karakter dari jarak <em>medium shot</em> hingga <em>wide shot</em> bahkan saat mulut tertutup diam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Segmen kontrol alis: <code>brow_inner</code> (ekspresi cemas/sedih bila naik, marah bila turun), <code>brow_mid/arch</code> (lengkung terkejut), <code>brow_outer</code> (skeptis/menggoda), dan <code>brow_furrow</code> (lipatan kerut vertikal tengah).</p>
<h4>Rumus &amp; prosedur</h4><p>Tiga arketipe cepat: (1) <em>Sedih/Cemas</em>: <code>inner</code> naik <code>+0,8</code>, <code>outer</code> turun <code>-0,4</code>; (2) <em>Marah</em>: <code>inner</code> turun <code>-0,8</code> + <code>furrow</code> <code>+0,9</code>, <code>outer</code> naik ringan <code>+0,2</code>; (3) <em>Terkejut</em>: seluruh segmen naik merata <code>+0,9</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengubah ekspresi <em>netral</em> menjadi <em>khawatir</em>, cukup naikkan <code>browInnerUp_L/R = 0,75</code>, turunkan <code>browOuterDown_L/R = 0,30</code>, dan aktifkan <code>browFurrow = 0,25</code>. Latihan: Bandingkan kombinasi <code>brow_inner</code> dan <code>brow_outer</code> antara ekspresi <em>takut</em> dan <em>marah</em>.</p>
<h4>Batas Cakupan</h4><p>Geser sedikit <em>drag</em> 1 frame pada alis ketika kepala menunduk cepat agar terasa lentur dan hidup.</p>
<h4>Keterkaitan</h4><p>Sejalan langsung dengan kode Action Unit alis <code>AU1</code>, <code>AU2</code>, dan <code>AU4</code> pada Bab 11. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Menaikkan seluruh alis dalam satu garis lurus datar saat karakter sedih sehingga terbaca sebagai terkejut ringan.</p>
</details>
<details>
<summary><h3>E. Dilasi Pupil, Squint, dan Ketajaman Fokus Close-Up</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menambah detail mikro penyempitan mata bawah (<em>squint</em>) dan ukuran pupil untuk shot <em>close-up</em> dramatis film dan iklan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambah detail mikro penyempitan mata bawah (<em>squint</em>) dan ukuran pupil untuk shot <em>close-up</em> dramatis film dan iklan.</p>
<h4>Poin bahasan</h4><ul><li>Kelopak mata bawah yang menyipit ringan (<em>squint</em>) adalah pembeda utama antara tatapan bingung/tajam dan tatapan datar tak bernyawa.</li><li>Mengangkat kualitas <em>hero shot</em> iklan produk dan adegan klimaks film animasi ke level sinematik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Squint: pengangkatan kelopak bawah (<code>AU6/AU7</code>) dan pengecilan ringan celah mata untuk menandakan fokus intens, kecurigaan, terpapar cahaya silau, atau tawa tulus.</p>
<h4>Rumus &amp; prosedur</h4><p>Penggunaan ukuran pupil (jika rig mendukung): perkecil <code>10–25%</code> saat terkejut/panik/terpapar cahaya terang; perbesar <code>15–30%</code> saat jatuh cinta/kagum/ruangan gelap. Gunakan <em>squint</em> <code>0,2–0,4</code> sebagai tanda karakter sedang berpikir keras.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>close-up</em> karakter mencurigai lawan bicara, kombinasi <code>lowerLidRaise = 0,45</code>, <code>browDown = 0,35</code>, <code>pupilScale = 0,90</code>, dan <code>headTilt = -4°</code> langsung terbaca sebagai tatapan menyelidik tajam. Latihan: Tentukan bagaimana Anda membedakan tatapan <em>fokus tajam</em> vs <em>sinis menahan tawa</em> memakai kontrol <em>squint</em> dan <em>brow_inner</em>.</p>
<h4>Batas Cakupan</h4><p>Di game <em>wide/third-person</em>, perubahan ukuran pupil hampir tidak terlihat — fokuskan anggaran ke <em>squint</em> dan siluet alis.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembedaan senyum Duchenne (AU6) di Bab 11.B. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mengangkat kelopak bawah terlalu tinggi hingga menutup lebih dari 50% pupil tanpa alasan emosi kuat, membuat karakter tampak menyeringai sakit.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Sistem FACS (Action Units) dan Enam Emosi Dasar</h2></summary>
<p><strong>Catatan:</strong> Membahas konsep Facial Action Coding System (AU), pembedaan senyum Duchenne vs sosial, serta resep enam emosi dasar dan pemetaan ARKit.</p>
<details>
<summary><h3>A. Pengantar FACS dan Penomoran Action Unit (AU) Kunci</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menggunakan bahasa anatomi objektif FACS untuk mendeskripsikan ekspresi wajah tanpa bias subjektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan bahasa anatomi objektif FACS untuk mendeskripsikan ekspresi wajah tanpa bias subjektif.</p>
<h4>Poin bahasan</h4><ul><li>Alih-alih berkata 'alisnya terlihat sedih', FACS mengurai ekspresi menjadi nomor gerak otot baku (<em>Action Unit</em> / AU) yang dapat diukur lintas budaya.</li><li>Menjadi kamus komunikasi universal antara sutradara, rigger wajah, dan tim animator.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Action Unit (AU): kode standar Paul Ekman untuk kontraksi satu atau sekelompok kecil otot wajah spesifik (mis. <code>AU1</code>: <em>Inner Brow Raiser</em>, <code>AU4</code>: <em>Brow Lowerer</em>, <code>AU6</code>: <em>Cheek Raiser</em>, <code>AU12</code>: <em>Lip Corner Puller</em>, <code>AU26</code>: <em>Jaw Drop</em>).</p>
<h4>Rumus &amp; prosedur</h4><p>Skala intensitas FACS (A–E): <code>A</code> = jejak samar (<code>~10–20%</code>), <code>B</code> = ringan (<code>~30–40%</code>), <code>C</code> = jelas/sedang (<code>~50–65%</code>), <code>D</code> = kuat (<code>~75–85%</code>), <code>E</code> = maksimum ekstrem (<code>~95–100%</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ekspresi fokus heran singkat dapat dicatat secara objektif sebagai <code>AU1C + AU2B + AU4B</code> (alis dalam naik jelas, alis luar naik ringan, tengah alis berkerut ringan). Latihan: Terjemahkan kode <code>AU6D + AU12E + AU25C</code> ke dalam deskripsi visual ekspresi wajah karakter.</p>
<h4>Batas Cakupan</h4><p>Tambahkan notasi <code>L/R</code> (mis. <code>L12C</code>) untuk mencatat ekspresi asimetris yang hanya muncul di satu sisi wajah.</p>
<h4>Keterkaitan</h4><p>Memetakan otot dari Bab 7.A langsung ke resep ekspresi Bab 11.B–E. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan istilah emosi ('sedih') dengan kode otot saat merancang <em>blendshape</em>, membuat shape sulit dipakai ulang untuk emosi campuran.</p>
</details>
<details>
<summary><h3>B. Emosi Bahagia (Senyum Duchenne) vs Senyum Sosial</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membedakan senyum tulus (<em>Duchenne smile</em>) dari senyum sopan/palsu (<em>social/Pan Am smile</em>) hanya dari keterlibatan otot mata (<code>AU6</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan senyum tulus (<em>Duchenne smile</em>) dari senyum sopan/palsu (<em>social/Pan Am smile</em>) hanya dari keterlibatan otot mata (<code>AU6</code>).</p>
<h4>Poin bahasan</h4><ul><li>Senyum yang hanya menarik sudut bibir (<code>AU12</code>) terasa dingin, sopan kaku, atau palsu; senyum tulus selalu mengaktifkan pipi dan kerutan sudut mata (<code>AU6</code>).</li><li>Sangat berguna untuk menciptakan <em>acting subtext</em> (mis. karakter tersenyum sopan sambil menyembunyikan rasa kesal).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Senyum Duchenne: kombinasi <code>AU6</code> (<em>Cheek Raiser / Orbicularis Oculi</em>) + <code>AU12</code> (<em>Lip Corner Puller / Zygomaticus Major</em>), sering disertai <code>AU25</code> (bibir sedikit terbuka) saat tertawa.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pembeda: (1) <em>tulus</em>: <code>AU6 = 0,6–0,9</code>, <code>AU12 = 0,7–1,0</code>, sudut mata menyipit lembut; (2) <em>palsu/sopan</em>: <code>AU6 = 0,0–0,1</code>, <code>AU12 = 0,5–0,8</code>, mata tetap terbuka lebar netral.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada iklan produk minuman, karakter yang tersenyum dengan <code>AU12 = 0,8</code> tanpa <code>AU6</code> tampak seperti memaksakan senyum; menaikkan <code>AU6 = 0,65</code> dan <code>AU25 = 0,25</code> seketika mengubahnya menjadi tawa puas yang hangat. Latihan: Rancang dua <em>pose</em> berbeda dengan <code>AU12 = 0,75</code> yang satu terasa tulus dan yang satunya terasa <em>dipaksakan</em>.</p>
<h4>Batas Cakupan</h4><p>Pada <em>subtle smile</em>, jaga <code>AU6</code> tetap rendah (<code>0,15–0,25</code>) agar tidak terlihat seperti mata sedang menahan silau.</p>
<h4>Keterkaitan</h4><p>Melengkapi peran <em>squint</em> Bab 10.E dan pipi Bab 9.D. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mengunci mata terbuka lebar dan datar sementara mulut tersenyum selebar mungkin (<em>creepy smile</em>).</p>
</details>
<details>
<summary><h3>C. Emosi Sedih, Takut, dan Terkejut: Perbedaan AU Atas-Bawah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membedakan tiga emosi yang sama-sama menaikkan alis dalam (<code>AU1</code>) dengan memeriksa <code>AU4</code>, <code>AU5</code>, <code>AU15</code>, dan <code>AU20</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan tiga emosi yang sama-sama menaikkan alis dalam (<code>AU1</code>) dengan memeriksa <code>AU4</code>, <code>AU5</code>, <code>AU15</code>, dan <code>AU20</code>.</p>
<h4>Poin bahasan</h4><ul><li>Pemula sering membuat ekspresi <em>takut</em> dan <em>terkejut</em> terlihat hampir identik; kuncinya ada pada kerutan alis (<code>AU4</code>) dan tarikan mulut horizontal (<code>AU20</code>).</li><li>Menjamin ekspresi emosional karakter terbaca tepat oleh audiens internasional tanpa ambiguitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resep tiga emosi inti Ekman:</p><ul><li><em>Sedih</em>: <code>AU1 + AU4 + AU15</code> (alis dalam naik miring segitiga, sudut bibir turun).</li><li><em>Takut</em>: <code>AU1 + AU2 + AU4 + AU5 + AU20 + AU26</code> (alis naik &amp; menyatu, mata melotot, bibir ditarik tegang menyamping).</li><li><em>Terkejut</em>: <code>AU1 + AU2 + AU5 + AU26</code> (alis naik melengkung tinggi <strong>tanpa</strong> kerut <code>AU4</code>, rahang jatuh rileks).</li></ul>
<h4>Rumus &amp; prosedur</h4><p>Aturan pemisah cepat: periksa apakah ada <code>AU4</code> (kerut alis tengah) dan <code>AU20</code> (tarik bibir tegang horizontal). Jika <strong>tidak ada</strong>, itu <em>terkejut</em>; jika <strong>ada</strong>, itu <em>takut</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam adegan pintu terbanting, karakter mengalami <em>terkejut</em> (<code>f1–12</code>: <code>AU1+2+5+26</code> tanpa <code>AU4</code>), lalu setelah melihat sosok di balik pintu berubah menjadi <em>takut</em> (<code>f15–40</code>: <code>AU4</code> aktif <code>0,7</code> dan bibir ditarik melebar <code>AU20 = 0,6</code>). Latihan: Identifikasi 2 AU utama yang membedakan wajah <em>cemas sedih</em> dari <em>terkejut murni</em>.</p>
<h4>Batas Cakupan</h4><p>Untuk gaya kartun, <em>terkejut</em> dapat memakai durasi <code>AU26</code> lebar + <em>squash-and-stretch</em> vertikal wajah selama 2–3 frame.</p>
<h4>Keterkaitan</h4><p>Berlanjut pada teknik transisi cepat antar-emosi di Bab 14.B. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Memasukkan <code>AU4</code> tinggi ke dalam pose <em>terkejut bahagia</em> sehingga wajah terlihat ketakutan atau terancam.</p>
</details>
<details>
<summary><h3>D. Emosi Marah dan Jijik: Kompresi Tengah Wajah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyusun emosi intens bervalensi negatif (<em>anger</em> &amp; <em>disgust</em>) melalui penyempitan alis, kerutan hidung, dan penekanan bibir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun emosi intens bervalensi negatif (<em>anger</em> &amp; <em>disgust</em>) melalui penyempitan alis, kerutan hidung, dan penekanan bibir.</p>
<h4>Poin bahasan</h4><ul><li>Kedua emosi ini sama-sama mengerutkan area tengah wajah (<em>glabella</em> &amp; <em>bridge of nose</em>), tetapi dibedakan oleh ketegangan mata vs angkatan bibir atas.</li><li>Membangun karakter antagonis atau reaksi komedi yang tegas dan mudah dibedakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resep marah &amp; jijik Ekman:</p><ul><li><em>Marah</em>: <code>AU4 + AU5 + AU7 + AU23/24</code> (alis turun tajam, tatapan menajam, bibir menipis tertekan rapat — atau <code>AU25+26</code> bila berteriak).</li><li><em>Jijik</em>: <code>AU9 + AU10 + AU15/16</code> (hidung mengkerut tajam, bibir atas terangkat menyingkap gigi atas).</li></ul>
<h4>Rumus &amp; prosedur</h4><p>Pembeda cepat: <code>AU9</code> (<em>Nose Wrinkler</em>) adalah penanda khas <em>jijik</em>; <code>AU4 + AU7</code> dengan bibir tertekan keras (<code>AU23</code>) menandakan <em>marah</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk <em>marah dingin</em> (<em>quiet anger</em>), gunakan <code>AU4 = 0,85</code>, <code>AU7 = 0,60</code>, <code>AU23 = 0,70</code> (bibir mengatup kencang). Untuk <em>teriak marah</em>, buka <code>AU26 = 0,80</code> dengan <code>AU10 = 0,50</code>. Latihan: Susun kombinasi AU untuk ekspresi <em>menjijikkan sekaligus sedikit marah</em> saat karakter menemukan sesuatu yang busuk dan sengaja diletakkan.</p>
<h4>Batas Cakupan</h4><p>Padukan <em>marah</em> dengan kepala sedikit menunduk (<code>pitch -10°</code>) agar alis tampak lebih menekan bola mata.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan kontrol <em>sneer</em> dan lipatan hidung pada Bab 9.E. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mengangkat sudut alis tengah saat marah sehingga karakter terlihat memelas sedih alih-alih mengancam.</p>
</details>
<details>
<summary><h3>E. Pemetaan AU ke Blendshape ARKit/Standard Game Engine</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyelaraskan kode anatomi FACS dengan 52 nama blendshape standar Apple ARKit / Unity / Unreal agar kompatibel dengan <em>facial tracker</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan kode anatomi FACS dengan 52 nama blendshape standar Apple ARKit / Unity / Unreal agar kompatibel dengan <em>facial tracker</em>.</p>
<h4>Poin bahasan</h4><ul><li>Sebagian besar pipeline game modern memakai standar penamaan 52 blendshape ARKit sebagai jembatan antar-aplikasi maupun <em>live mocap</em> ponsel.</li><li>Mempercepat integrasi aset karakter dengan <em>iPhone Live Link Face</em> maupun library <em>retargeting</em> wajah di Buku 10.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel pemetaan AU→ARKit: konversi fungsional dari kode Ekman ke nama blendshape engine (mis. <code>AU1</code> → <code>browInnerUp</code>, <code>AU4</code> → <code>browDownLeft/Right</code>, <code>AU6</code> → <code>cheekSquintLeft/Right</code>, <code>AU9</code> → <code>noseSneerLeft/Right</code>, <code>AU12</code> → <code>mouthSmileLeft/Right</code>, <code>AU26</code> → <code>jawOpen</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) kunci daftar nama tepat (<em>case-sensitive</em>) sesuai spesifikasi target engine; (2) petakan bobot AU <code>[0, 1]</code> tanpa mengubah arah sumbu; (3) sediakan <em>fallback</em> jika engine hanya memakai subset 15–20 blendshape.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memicu senyum Duchenne penuh pada karakter berbasis ARKit, kirimkan 4 kanal simultan: <code>cheekSquintLeft = 0,7</code>, <code>cheekSquintRight = 0,7</code>, <code>mouthSmileLeft = 0,85</code>, <code>mouthSmileRight = 0,85</code>. Latihan: Petakan 4 kode AU berikut ke nama blendshape ARKit pasangannya: <code>AU15</code>, <code>AU20</code>, <code>AU25</code>, <code>AU2</code>. </p>
<h4>Batas Cakupan</h4><p>Tetap simpan <code>combo corrective</code> terpisah di rig DCC atau sebagai <em>pose-space corrective</em> engine di luar 52 nama dasar.</p>
<h4>Keterkaitan</h4><p>Menjembatani Buku 08 menuju alur <em>facial mocap</em> di Buku 10 serta ekspor <em>morph weights</em> di Bab 17.A. Sumber: Apple Developer Documentation, <em>ARKit Face Tracking (ARFaceAnchor.BlendShapeLocation)</em>.</p>
<h4>Kesalahan umum</h4><p>Salah eja satu huruf kapital (mis. <code>jawopen</code> alih-alih <code>jawOpen</code>) sehingga <em>binding</em> Live Link atau <em>glTF morph name</em> gagal terhubung.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Lip Sync Dasar: Fonem, Viseme, dan Sinkronisasi Audio</h2></summary>
<p><strong>Catatan:</strong> Membahas perbedaan fonem vs viseme, membaca waveform audio, aturan lead 1–2 frame, dua kanal utama Osipa, kontras dialog, dan audit mute.</p>
<details>
<summary><h3>A. Perbedaan Fonem (Bunyi) vs Viseme (Bentuk Visual Mulut)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengelompokkan puluhan bunyi bahasa (<em>fonem</em>) menjadi himpunan bentuk visual mulut (<em>viseme</em>) yang ringkas dan efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan puluhan bunyi bahasa (<em>fonem</em>) menjadi himpunan bentuk visual mulut (<em>viseme</em>) yang ringkas dan efisien.</p>
<h4>Poin bahasan</h4><ul><li>Penonton tidak perlu satu bentuk bibir unik untuk setiap huruf; banyak bunyi berbeda terlihat identik di depan kamera (mis. <code>P</code>, <code>B</code>, dan <code>M</code> semuanya menutup bibir rapat).</li><li>Menyederhanakan kerja <em>lip sync</em> tanpa mengorbankan keterbacaan artikulasi penonton.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fonem: satuan bunyi terkecil bahasa (mis. ~40–44 fonem di Inggris, ~30–34 di Indonesia); Viseme: kelompok fonem yang menghasilkan bentuk bibir/rahang visual serupa (biasanya disederhanakan menjadi <code>8–12</code> viseme utama).</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompok viseme praktis: (1) <code>BMP</code> (tutup rapat), (2) <code>FV</code> (bibir bawah ke gigi atas), (3) <code>TH/L/N/T/D</code> (ujung lidah), (4) <code>S/Z/C</code> (gigi rapat tipis), (5) <code>OO/W/U</code> (corong maju), (6) <code>EE/I</code> (lebar tipis), (7) <code>AA/A</code> (rahang terbuka lebar), (8) <code>O/OH</code> (bulat terbuka), (9) <code>Rest</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kalimat Indonesia 'Bapak membawa bola' memiliki 16 huruf, tetapi pada kanal bibir utama diawali 3 hentakan <em>viseme</em> <code>BMP</code> ('B', 'p', 'm', 'b') yang harus menutup rapat diselingi vokal terbuka 'a' dan bulat 'o'. Latihan: Uraikan kata 'PUSTAKA' menjadi urutan viseme berurutan beserta perkiraan status rahang (tutup/sedang/lebar).</p>
<h4>Batas Cakupan</h4><p>Untuk iklan berbahasa Indonesia, perhatikan pengucapan vokal terbuka jernih ('A/I/U/E/O') yang lebih tegas ketimbang reduksi vokal bahasa Inggris.</p>
<h4>Keterkaitan</h4><p>Menggunakan mekanika rahang, bibir, dan lidah dari Bab 8–9 serta menjadi dasar koartikulasi di Bab 13. Sumber: Preston Blair (1994), <em>Cartoon Animation</em>.</p>
<h4>Kesalahan umum</h4><p>Memaksa setiap huruf ejaan tertulis menjadi satu <em>pose</em> mulut penuh sehingga karakter tampak mengunyah berlebihan (<em>letter-by-letter flapping</em>).</p>
</details>
<details>
<summary><h3>B. Membaca Waveform Audio dan Menandai Ketukan Vokal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menempatkan penanda waktu (<em>markers/dope sheet</em>) tepat pada puncak energi vokal dan jeda konsonan menggunakan <em>waveform</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan penanda waktu (<em>markers/dope sheet</em>) tepat pada puncak energi vokal dan jeda konsonan menggunakan <em>waveform</em>.</p>
<h4>Poin bahasan</h4><ul><li>Telinga dapat tertipu bila hanya menebak waktu dialog; visualisasi <em>waveform</em> memperlihatkan awal suku kata, jeda napas, dan konsonan letup secara presisi.</li><li>Menghasilkan ritme dialog yang sinkron sempurna dengan intonasi aktor pengisi suara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waveform audio: grafik amplitudo tekanan suara terhadap waktu. Puncak lebar berulang menunjukkan huruf vokal (<em>A, I, U, E, O</em>); celah datar tipis sebelum lonjakan tajam sering menandai konsonan plosif (<code>P, B, T, K</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur <em>audio breakdown</em>: (1) impor audio uncompressed <code>.wav</code> (48 kHz / 16-bit); (2) atur <em>audio scrubbing</em> aktif; (3) tandai suku kata bertekanan (<em>stress syllable</em>) dan puncak vokal dengan <em>Timeline Marker</em>; (4) catat semua jeda diam (<code>&gt; 6 frame</code>) untuk tempat mulut menutup santai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada klip dialog 2,0 detik (48 frame @ 24 FPS) 'A-yo ma-ju!', puncak vokal berada di <code>f6</code> ('A'), <code>f14</code> ('yo'), <code>f26</code> ('ma'), dan <code>f35</code> ('ju'), dengan jeda pendek di <code>f20–23</code> untuk menutup bibir 'm'. Latihan: Jelaskan perbedaan tampilan <em>waveform</em> antara bunyi desis 'S' (berfrekuensi tinggi merata) dan bunyi letup 'P' (jeda senyap pendek disusul lonjakan tajam).</p>
<h4>Batas Cakupan</h4><p>Pastikan tidak ada <em>audio offset</em> pada <em>sequencer</em> dan gunakan codec WAV (bukan MP3) agar <em>scrubbing</em> per frame akurat.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung sebelum menerapkan <em>frame lead</em> pada Bab 12.C. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menganimasikan dialog menggunakan file MP3 yang mengalami <em>encoder padding</em> sehingga sinkronisasi meleset 1–2 frame saat dirender.</p>
</details>
<details>
<summary><h3>C. Aturan Antisipasi Audio: Frame Lead 1–2 Frame</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menggeser pose visual mulut lebih awal <code>1–2 frame</code> sebelum bunyi terdengar agar persepsi mata-telinga terasa tepat sinkron.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggeser pose visual mulut lebih awal <code>1–2 frame</code> sebelum bunyi terdengar agar persepsi mata-telinga terasa tepat sinkron.</p>
<h4>Poin bahasan</h4><ul><li>Secara biologis, otot mulut membentuk pose lebih dulu sepersekian detik sebelum gelombang suara keluar dari rongga mulut dan otak memproses visual sedikit lebih lambat dari pendengaran.</li><li>Menghilangkan kesan dialog tampak terlambat seperti film sulih suara (<em>bad dubbing</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frame lead (visual anticipation): penempatan <em>keyframe</em> pose mulut <code>1–2 frame</code> (pada 24 FPS ≈ <code>40–83 ms</code>) lebih awal dibanding puncak gelombang audio terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan praktis: (1) untuk 24 FPS: geser visual <strong><code>1–2 frame</code> lebih awal</strong>; (2) untuk 30 FPS: <code>2 frame</code> lebih awal; (3) untuk 60 FPS: <code>3–4 frame</code> lebih awal. Khusus untuk bunyi tutup bibir <code>B/P/M</code>, tutup bibir <code>1–2 frame</code> sebelum suara meletus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika lonjakan bunyi 'PA' pada <em>waveform</em> dimulai di frame <code>20</code> (24 FPS), letakkan pose bibir menutup rapat di frame <code>18</code>–<code>19</code>, lalu buka vokal 'A' tepat saat suara mencapai puncak di frame <code>20</code>–<code>21</code>. Latihan: Puncak vokal 'O' berada di frame 45 pada proyek 30 FPS. Di frame berapakah Anda menempatkan puncak pose visual bibir 'O'?</p>
<h4>Batas Cakupan</h4><p>Setelah selesai <em>lip sync</em>, uji juga dengan menggeser audio <code>0 frame</code> vs <code>-1 frame</code> dalam pemutaran <em>real-time</em> untuk kalibrasi gaya studio.</p>
<h4>Keterkaitan</h4><p>Memperkuat hubungan antara <em>waveform</em> Bab 12.B dan <em>timing offset</em> organ wajah Bab 13.C. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menaruh pose mulut terbuka tepat di belakang puncak suara (<em>lagging</em>) sehingga karakter tampak terus membuka mulut setelah bunyi berhenti.</p>
</details>
<details>
<summary><h3>D. Dua Kanal Utama Osipa: Bukaan Rahang dan Lebar/Maju Bibir</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyusun fondasi lip sync cepat dan bersih dengan memisahkan kurva <code>Open/Close</code> (rahang) dan <code>Wide/Narrow</code> (bibir) seperti metode Jason Osipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun fondasi lip sync cepat dan bersih dengan memisahkan kurva <code>Open/Close</code> (rahang) dan <code>Wide/Narrow</code> (bibir) seperti metode Jason Osipa.</p>
<h4>Poin bahasan</h4><ul><li>Kesalahan terbesar pemula adalah memadukan seluruh otot wajah sekaligus; memisahkan rahang (<code>Open</code>) dan lebar bibir (<code>Wide/Narrow</code>) memungkinkan 80% dialog selesai dengan rapi.</li><li>Membuat proses <em>lip sync</em> sangat cepat direvisi tanpa merusak sinkronisasi vertikal ketika sutradara meminta perubahan bentuk bibir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode dua kanal Osipa: dekomposisi gerak bicara menjadi (1) kanal vertikal <code>Open/Close</code> (energi vokal &amp; suku kata) dan (2) kanal horizontal <code>Wide/Narrow</code> (bentuk vokal <code>'EE'</code> vs <code>'OO'</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur kerja 2 <em>pass</em>: <em>Pass 1</em> — animasikan <strong>hanya</strong> <code>Jaw Open</code> mengikuti volume/ritme suku kata (<em>stress</em>); <em>Pass 2</em> — animasikan <code>Wide/Narrow</code> melintasi puncak-puncak vokal (<code>W/OO</code> vs <code>EE/I</code>); <em>Pass 3</em> — tambahkan konsonan kunci (<code>BMP</code>, <code>FV</code>, lidah).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kata 'HELLO' (2 suku kata) pada kanal Osipa: <code>Open</code> naik di 'HE' (<code>0,4</code>), sedikit turun di 'LL' (<code>0,2</code>), lalu naik di 'LO' (<code>0,6</code>); sementara <code>Wide/Narrow</code> bergeser dari netral (<code>+0,1</code>) menjadi bulat maju (<code>-0,7</code>) tepat menjelang 'O'. Latihan: Tuliskan kurva sederhana (nilai <code>0–1</code> untuk <code>Open</code> dan <code>-1 s/d +1</code> untuk <code>Wide/Narrow</code>) untuk frasa 'A-KU PU-LANG'.</p>
<h4>Batas Cakupan</h4><p>Gunakan kurva berbeda durasi antara <code>Open</code> (bergerak cepat mengikuti suku kata) dan <code>Wide/Narrow</code> (lebih mengalir halus di antara kata).</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan kontrol <em>Mouth Board</em> Bab 7.E dan sumbu Bab 9.B secara langsung. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menjatuhkan <code>Jaw Open</code> dan <code>Wide/Narrow</code> ke nol (<code>0</code>) di antara setiap kata seolah-olah karakter berhenti bicara penuh setiap suku kata.</p>
</details>
<details>
<summary><h3>E. Menyusun Kontras Dinamis pada Dialog Cepat dan Berbisik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyesuaikan amplitudo bukaan mulut berdasarkan volume dan emosi suara: berbisik, bicara santai, hingga berteriak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan amplitudo bukaan mulut berdasarkan volume dan emosi suara: berbisik, bicara santai, hingga berteriak.</p>
<h4>Poin bahasan</h4><ul><li>Mulut yang selalu membuka 100% pada bisikan membuat dialog terlihat lebay; dinamika volume harus tercermin langsung di amplitudo rahang.</li><li>Menghasilkan dialog berirama yang enak dilihat dan tidak membuat mata penonton kelelahan (<em>visual chatter</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kontras dinamika lip sync: penskalaan bukaan rahang (<code>Jaw Open</code>) proporsional terhadap energi suara — bisik (<code>15–30%</code>), santai (<code>40–60%</code>), tegas/seru (<code>70–90%</code>), teriak penuh (<code>95–100%</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Penekanan (<em>accent/hit</em>): di setiap kalimat hanya ada <code>1–2</code> kata kunci (<em>stressed word</em>) yang berhak mendapat bukaan maksimum; kata penghubung kecil (<em>dan, di, yang</em>) dijaga lebih rapat agar tidak menciptakan <em>chattering</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kalimat 'Ini rahasia... <strong>jangan</strong> beri tahu siapa pun!', kata 'rahasia' (bisik) cukup memakai <code>Jaw = 0,25</code> dengan sedikit lebih banyak bentuk bibir <code>Wide/Narrow</code>; kata '<strong>jangan</strong>' mendapat aksen <code>Jaw = 0,75</code>. Latihan: Pilih satu kata paling bertekanan dari kalimat 'Saya tidak percaya dia pergi kemarin' dan jelaskan alokasi bukaan rahangnya.</p>
<h4>Batas Cakupan</h4><p>Saat berbisik, kurangi <em>Jaw Open</em> tetapi pertahankan ketegasan bentuk bibir (<code>Wide/Narrow</code> &amp; <code>FV</code>) agar suara lirih tetap terbaca.</p>
<h4>Keterkaitan</h4><p>Mengarah langsung ke pemangkasan <em>over-articulation</em> pada Bab 13.B. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Memberikan amplitudo penuh sama besar pada setiap suku kata sehingga dagu bergerak naik-turun monoton seperti boneka kayu.</p>
</details>
<details>
<summary><h3>F. Audit Lip Sync dengan Mode Mute dan Tampak Tiga Perempat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menguji kejelasan baca dialog tanpa bantuan suara (<em>mute test</em>) dan memastikan bentuk bibir maju tetap terbaca dari sudut 3/4 dan samping.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kejelasan baca dialog tanpa bantuan suara (<em>mute test</em>) dan memastikan bentuk bibir maju tetap terbaca dari sudut 3/4 dan samping.</p>
<h4>Poin bahasan</h4><ul><li>Sering kali animasi mulut terasa lumayan di depan kamera <em>front</em> hanya karena telinga mengisi kekurangannya; tes <em>mute</em> memaksa kebenaran visual.</li><li>Menemukan kesalahan artikulasi halus jauh lebih cepat sebelum masuk tahap render final.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mute test: peninjauan ulang <em>lip sync</em> dengan audio dimatikan guna memeriksa apakah siluet <code>BMP</code>, <code>FV</code>, <code>OO</code>, dan aksen suku kata masih masuk akal secara visual.</p>
<h4>Rumus &amp; prosedur</h4><p>Tiga sudut wajib audit: (1) kamera produksi utama; (2) <em>tampak 3/4</em> (cek <em>protrusion</em> bibir <code>OO/W</code>); (3) <em>tampak samping murni</em> (cek dagu tidak menembus leher dan bibir bawah benar menyentuh gigi atas pada <code>FV</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat dilihat dari sudut 3/4 tanpa suara, kata 'WAH' yang tidak memajukan bibir (<code>protrusion = 0</code>) akan terbaca seperti 'AH' biasa; menambahkan dorongan maju <code>+1,0 cm</code> membuatnya jelas terbaca 'W'. Latihan: Susun daftar periksa 4 poin saat menjalankan <em>mute test</em> sebelum mempresentasikan klip dialog pada <em>review</em> harian.</p>
<h4>Batas Cakupan</h4><p>Putar juga klip pada kecepatan <code>0,5×</code> untuk menangkap <em>popping</em> 1 frame yang terlewat pada putaran normal.</p>
<h4>Keterkaitan</h4><p>Menjadi komponen utama rubrik audit wajah pada Bab 18.B. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Hanya memeriksa animasi mulut dari kamera ortogonal depan (<em>front view</em>) dengan volume <em>speaker</em> penuh.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Polishing Lip Sync, Koartikulasi, dan Transisi Halus</h2></summary>
<p><strong>Catatan:</strong> Membahas koartikulasi antar-fonem, menghindari over-articulation, timing offset rahang-bibir-lidah, pembersihan F-Curve, dan integrasi aksen kepala.</p>
<details>
<summary><h3>A. Koartikulasi: Pengaruh Vokal Sebelum dan Sesudah Konsonan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menjaga kelancaran bicara dengan membiarkan bentuk bibir vokal mendatang mulai terbentuk sejak konsonan sebelumnya diucapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga kelancaran bicara dengan membiarkan bentuk bibir vokal mendatang mulai terbentuk sejak konsonan sebelumnya diucapkan.</p>
<h4>Poin bahasan</h4><ul><li>Saat berbicara nyata, otot wajah tidak menunggu satu bunyi selesai 100% baru bersiap untuk bunyi berikutnya; bentuk bibir saling menumpuk (<em>blend</em>).</li><li>Mengubah <em>lip sync</em> kaku mekanis menjadi ucapan cair dan alami seperti aktor manusia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koartikulasi (coarticulation): tumpang tindih artikulatoris di mana bentuk visual suatu vokal (mis. bibir membulat <code>'OO'</code>) memengaruhi konsonan netral di sekitarnya (seperti <code>'T'</code>, <code>'S'</code>, atau <code>'R'</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan eksekusi: (1) geser kunci <code>Wide/Narrow</code> vokal lebih awal <code>2–4 frame</code> melintasi konsonan yang tidak mengunci bentuk bibir (<code>T/D/N/K/G/S</code>); (2) hanya potong bentuk vokal bila ada konsonan bibir wajib (<code>BMP</code>, <code>FV</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kata 'S<strong>OO</strong>N', bibir sudah mulai membulat maju (<code>Narrow = -0,7</code>) sejak konsonan 'S' diucapkan, berbeda jauh dengan 'S<strong>EE</strong>N' di mana bibir sudah melebar (<code>Wide = +0,6</code>) sejak 'S'. Latihan: Jelaskan perbedaan bentuk bibir pada huruf 'K' dalam kata 'KUKU' versus kata 'KIKI' akibat koartikulasi.</p>
<h4>Batas Cakupan</h4><p>Uji ucapan frasa yang sama di depan cermin tanpa suara untuk melihat bagaimana bibir sudah mengantisipasi vokal berikutnya.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan hasil <em>two-channel pass</em> dari Bab 12.D. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Mengembalikan bibir ke pose netral <code>0</code> setiap kali melewati konsonan 'T/D/S' di antara dua vokal bulat.</p>
</details>
<details>
<summary><h3>B. Menghindari Over-Articulation pada Suku Kata Lemah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memangkas <em>keyframe</em> berlebihan pada dialog cepat agar mulut tidak bergetar (<em>chattering</em>) atau tampak mengunyah karet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memangkas <em>keyframe</em> berlebihan pada dialog cepat agar mulut tidak bergetar (<em>chattering</em>) atau tampak mengunyah karet.</p>
<h4>Poin bahasan</h4><ul><li>Suku kata tak bertekanan sering kali hampir tidak terlihat pada wajah asli; menaruh pose penuh di setiap fonem justru menghancurkan realisme.</li><li>Meningkatkan keterbacaan visual sekaligus menghemat waktu <em>polish</em> dan jumlah keyframe ekspor game.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Over-articulation: kesalahan <em>lip sync</em> berupa pemberian bukaan rahang dan bentuk bibir ekstrem yang setara pada seluruh suku kata cepat, termasuk suku kata lemah atau reduksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Filter pemangkasan (<em>pruning rule</em>): pada kecepatan bicara normal (4–6 suku kata/detik), <strong>prioritaskan</strong>: (1) <code>BMP</code> &amp; <code>FV</code> wajib tampil; (2) puncak suku kata bertekanan; (3) abaikan/gabungkan konsonan lemah yang berdurasi <code>&lt; 2 frame</code> (24 FPS).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada frasa cepat 'untuk membuat itu' (berdurasi 22 frame @ 24 FPS ≈ <code>0,9 s</code>), hanya perlu <code>~4–5</code> puncak rahang jelas alih-alih 16 gerakan penuh per huruf. Latihan: Identifikasi mana saja konsonan yang wajib dipertahankan dan mana yang boleh dilebur pada dialog cepat 'Cepat ambilkan bukuku di meja'.</p>
<h4>Batas Cakupan</h4><p>Pada karakter iklan anak atau kartun, toleransi <em>articulation</em> lebih tinggi (~15–20% lebih tegas) tetapi tetap pertahankan jeda diam.</p>
<h4>Keterkaitan</h4><p>Tindak lanjut langsung dari kontras dinamis Bab 12.E. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Memasukkan <em>keyframe</em> rahang membuka-menutup tiap 2 frame pada dialog cepat sehingga dagu bergetar tak wajar.</p>
</details>
<details>
<summary><h3>C. Timing Offset antara Rahang, Bibir, Pipi, dan Lidah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memberikan sedikit perbedaan waktu (<em>offset</em>) antar-organ wajah agar tidak semua bagian berhenti tepat pada frame yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan sedikit perbedaan waktu (<em>offset</em>) antar-organ wajah agar tidak semua bagian berhenti tepat pada frame yang sama.</p>
<h4>Poin bahasan</h4><ul><li>Sama seperti lengan dan tangan, bagian lunak wajah memiliki kelembaman berbeda dibanding tulang rahang yang keras.</li><li>Membuat tekstur lembut kulit wajah terasa elastis pada shot <em>close-up</em> resolusi tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Face overlapping action: selisih waktu respons (<code>±1–2 frame</code> pada 24 FPS) di antara penggerak utama (tulang rahang) dan jaringan lunak pengikut (tepi bibir, daging pipi, ujung lidah).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan umum: rahang memimpin saat membuka (<code>t0</code>), tepi bibir mengikuti atau sedikit <em>drag</em> (<code>t0 + 1f</code>), dan pipi mengendap terakhir (<code>t0 + 1–2f</code>). Untuk <code>BMP</code>, bibir dapat menutup mendahului rahang sebesar <code>1 frame</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter membentak kata 'NO!', rahang turun mencapai maksimum di frame <code>10</code>, sudut bibir membulat tegas di frame <code>11</code>, dan jaringan pipi sedikit bergetar <em>settle</em> hingga frame <code>13</code>. Latihan: Rancang urutan offset frame untuk <code>jaw</code>, <code>lips</code>, dan <code>eyebrows</code> ketika karakter tiba-tiba tertawa lepas 'HA!' pada 24 FPS.</p>
<h4>Batas Cakupan</h4><p>Hindari <em>offset</em> lebih dari <code>2 frame</code> pada konsonan cepat karena bisa menimbulkan kesan suara terlambat (<em>out of sync</em>).</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip <em>overlapping action</em> Bab 2.C khusus untuk anatomi kepala. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Mengunci seluruh kontrol wajah (rahang, bibir, pipi, alis) dalam satu garis vertikal <em>keyframe</em> di Dope Sheet.</p>
</details>
<details>
<summary><h3>D. Pembersihan F-Curve Lip Sync dan Kontrol Overshoot</h3></summary>
<p><strong>Catatan:</strong> Memeriksa merapikan kurva animasi wajah di Graph Editor untuk menghilangkan lonjakan liar (<em>spikes</em>), goyangan berlebih (<em>overshoot</em>), dan <em>tangent kink</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merapikan kurva animasi wajah di Graph Editor untuk menghilangkan lonjakan liar (<em>spikes</em>), goyangan berlebih (<em>overshoot</em>), dan <em>tangent kink</em>.</p>
<h4>Poin bahasan</h4><ul><li>Animasi wajah yang dipenuhi keyframe padat sering mengalami <em>overshoot</em> tersembunyi di antara frame ketika memakai tangen <code>Auto-Clamped</code> atau <code>Spline</code> biasa.</li><li>Mencegah <em>mesh clipping</em>, <em>jitter</em>, dan membengkaknya ukuran berkas animasi di game engine.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Overshoot F-Curve: nilai kurva yang melampaui target ekstrem (mis. bobot <code>blink &gt; 1,0</code> atau <code>&lt; 0,0</code>) akibat kemiringan tangen berlebih sebelum berbalik arah.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah <em>cleanup</em>: (1) hapus <em>keyframe</em> redundan yang tidak mengubah bentuk visual; (2) periksa seluruh kanal <em>blendshape</em> selalu berada di rentang legal <code>[0,0, 1,0]</code>; (3) gunakan <code>Auto-Clamped</code> pada titik ekstrem dan <code>Linear/Vector</code> pada hentakan <code>BMP</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika bobot <code>mouthClose</code> berayun dari <code>0,0</code> (<code>f10</code>) ke <code>1,0</code> (<code>f12</code>) lalu kembali ke <code>0,0</code> (<code>f14</code>), tangen <code>Spline</code> tak terjepit dapat melambung hingga <code>1,18</code> di <code>f12,5</code> — memicu bibir saling menembus berlebihan. Latihan: Sebutkan batas nilai legal yang wajib dijaga oleh <em>clamping</em> saat mengekspor kanal <em>morph target weights</em> ke format glTF 2.0.</p>
<h4>Batas Cakupan</h4><p>Pada Blender, gunakan tombol <code>Clean Keyframes</code> dengan toleransi kecil lalu periksa ulang semua konsonan <code>BMP</code> agar tidak ikut terhapus.</p>
<h4>Keterkaitan</h4><p>Berkaitan langsung dengan <em>keyframe reduction</em> pada Bab 16.E. Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kurva <em>blendshape</em> bernilai negatif (<code>-0,2</code>) sehingga bentuk mulut terdistorsi aneh ke arah sebaliknya.</p>
</details>
<details>
<summary><h3>E. Integrasi Kepala, Leher, dan Aksen Kalimat pada Lip Sync</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyelaraskan anggukan kepala, miring leher, dan tarikan napas dengan penekanan kata (<em>vocal stress</em>) agar dialog terasa penuh perasaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan anggukan kepala, miring leher, dan tarikan napas dengan penekanan kata (<em>vocal stress</em>) agar dialog terasa penuh perasaan.</p>
<h4>Poin bahasan</h4><ul><li>Bahkan <em>lip sync</em> paling sempurna pun akan tampak seperti boneka <em>ventriloquist</em> jika kepala dan leher membeku diam saat bicara.</li><li>Menyatukan animasi bibir dengan akting seluruh tubuh sehingga dialog benar-benar memikat penonton.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vocal accent (aksen kepala): pergerakan mikro leher/kepala (<em>pitch</em> angguk ringan <code>3°–8°</code>, <em>roll</em> miring <code>2°–6°</code>, atau dorongan maju kecil) yang terjadi sinkron dengan suku kata paling bertekanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola sinkronisasi: (1) <em>antisipasi</em> sebelum kalimat panjang: tarik napas ringan + kepala naik <code>+2°</code>; (2) <em>hit</em> tepat di kata kunci (atau <code>1 frame</code> lebih awal): angguk turun/miring; (3) <em>follow-through</em>: lepaskan lembut saat kalimat berakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kalimat 'Ini <strong>benar-benar</strong> gila!', kepala naik tipis di 'Ini' (<code>pitch +3°</code>), lalu mengangguk tegas dua kali di '<strong>benar</strong>' (<code>-4°</code>) dan '<strong>benar</strong>' (<code>-6°</code>) diiringi naiknya alis (<code>AU1+2</code>). Latihan: Tandai satu aksen kepala dan satu gerak alis pada kalimat 'Tunggu dulu, kamu yakin mau pergi sekarang?'.</p>
<h4>Batas Cakupan</h4><p>Jangan menggoyang kepala pada setiap suku kata; batasi maksimal 1–2 aksen kuat per kalimat panjang agar tetap elegan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan <em>lip sync</em> Bab 12–13 langsung dengan <em>acting beat</em> pada Bab 15. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Menggerakkan bibir sangat aktif sementara leher dan bahu terkunci kaku seperti patung museum.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Transisi Ekspresi Wajah dan Lapisan Emosi Campuran</h2></summary>
<p><strong>Catatan:</strong> Membahas layering ekspresi di atas lip sync, jembatan transisi memakai kedipan, emosi campuran, micro-expressions, dan audit keterbacaan jarak.</p>
<details>
<summary><h3>A. Melapisi Ekspresi Dasar di Atas Lip Sync Tanpa Konflik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memisahkan kanal emosi (alis, mata, pipi, sudut senyum dasar) dari kanal bicara (rahang, <code>Wide/Narrow</code>, konsonan) memakai <em>Animation Layers</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan kanal emosi (alis, mata, pipi, sudut senyum dasar) dari kanal bicara (rahang, <code>Wide/Narrow</code>, konsonan) memakai <em>Animation Layers</em>.</p>
<h4>Poin bahasan</h4><ul><li>Jika ekspresi marah dan artikulasi bicara ditulis pada lapisan kurva tunggal, setiap revisi emosi mengharuskan animator menata ulang seluruh dialog.</li><li>Memungkinkan sutradara meminta revisi 'buat dia terdengar lebih cemas saat mengucapkan baris ini' dalam hitungan menit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Animation layering (additive layer): penumpukan lapisan gerak terpisah — lapisan dasar (<em>Base</em>) memegang <code>lip sync</code>, lapisan atas (<em>Additive/Override</em>) menambahkan ekspresi emosional (<code>smile</code>, <code>angry brow</code>, <code>squint</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan aman: (1) biarkan <code>AU1/2/4/5/6/7/9</code> bebas di lapisan emosi; (2) pada bibir, batasi lapisan emosi hingga <code>30–50%</code> ketika dialog aktif agar tidak mengunci bukaan <code>jawOpen</code> atau <code>BMP</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter mengucapkan kata 'Halo!' sambil marah. Lapisan <em>Base</em> menjalankan <em>lip sync</em> 'Halo!', sementara lapisan <em>Additive</em> menambah <code>browDown = 0,8</code>, <code>squint = 0,5</code>, dan <code>mouthFrown = 0,3</code> tanpa merusak bukaan 'a' atau 'o'. Latihan: Jelaskan konflik yang terjadi bila lapisan emosi mengunci <code>mouthClose = 0,9</code> (<em>Override</em>) sementara karakter sedang mengucapkan vokal 'A' terbuka.</p>
<h4>Batas Cakupan</h4><p>Di Blender gunakan <em>NLA Tracks (Add)</em>; di Maya gunakan <em>Animation Layer (Additive)</em>.</p>
<h4>Keterkaitan</h4><p>Menerapkan arsitektur lapisan Bab 7.E ke adegan dialog kompleks. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Menumpuk ekspresi marah 100% di bibir sehingga karakter bicara dengan mulut hampir tertutup dan tidak terbaca.</p>
</details>
<details>
<summary><h3>B. Jembatan Transisi Emosi Menggunakan Kedipan dan Gerak Kepala</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menghindari perubahan ekspresi mendadak yang tampak 'bocor' (<em>morphing</em>) dengan menyembunyikan perubahan di balik kedipan mata atau gerak kepala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari perubahan ekspresi mendadak yang tampak 'bocor' (<em>morphing</em>) dengan menyembunyikan perubahan di balik kedipan mata atau gerak kepala.</p>
<h4>Poin bahasan</h4><ul><li>Manusia jarang mengganti ekspresi wajah dalam garis lurus mekanis; perubahan pikiran hampir selalu ditandai oleh satu kedip cepat atau peralihan pandang.</li><li>Menciptakan momen perubahan batin (<em>thought process</em>) yang meyakinkan pada <em>close-up</em> film animasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transisi tersamarkan (<em>blink bridge</em>): teknik menempatkan perubahan pose alis, tatapan mata, dan awal emosi baru tepat ketika kelopak mata menutup penuh (<code>100%</code>), sehingga penonton merasakan pergeseran pikiran yang alami.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan transisi 10–14 frame (24 FPS): (1) mulai gerak kepala/tutup kelopak (<code>f1–3</code>); (2) saat mata tertutup (<code>f3–4</code>), ubah target <em>eye dart</em> dan mulai geser alis ke emosi baru; (3) buka kelopak (<code>f5–8</code>) sudah membawa ekspresi baru; (4) selesaikan senyum/mulut (<code>f8–12</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter berubah dari <em>sedih</em> menjadi <em>terkejut lega</em> dalam 12 frame: pada <code>f3–4</code> mata menutup penuh, <code>AU1+4</code> (sedih) dilepas sambil <code>AU6+12</code> (lega) mulai masuk, dan saat mata terbuka di <code>f7</code> tatapan langsung bersinar ke arah lawan. Latihan: Gambarkan <em>timeline</em> 14 frame untuk perpindahan dari emosi <em>curiga</em> ke <em>kagum</em> memanfaatkan <em>blink bridge</em>.</p>
<h4>Batas Cakupan</h4><p>Jangan selalu mengganti ekspresi dalam 1 garis lurus berdurasi sama; beri <em>offset</em> agar mata bereaksi 1–2 frame lebih dulu dibanding bibir.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan variasi durasi kedipan Bab 10.C dan resep emosi Bab 11. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Melakukan <em>cross-fade</em> linear semua blendshape wajah selama 20 frame tanpa gerak mata atau kepala sehingga wajah terlihat seperti sedang <em>morphing</em>.</p>
</details>
<details>
<summary><h3>C. Emosi Campuran (Bittersweet, Sarcasm, dan Nervous Smile)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa meracik ekspresi berlapis yang menunjukkan dua perasaan bertentangan sekaligus — mis. bibir tersenyum sementara alis tetap sedih/cemas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Meracik ekspresi berlapis yang menunjukkan dua perasaan bertentangan sekaligus — mis. bibir tersenyum sementara alis tetap sedih/cemas.</p>
<h4>Poin bahasan</h4><ul><li>Karakter tiga dimensi yang menarik jarang hanya 100% senang atau 100% sedih; konflik batin di wajah justru membuat penonton terikat secara emosional.</li><li>Meningkatkan kualitas penceritaan naratif dan <em>acting subtext</em> pada film pendek maupun <em>cutscene</em> RPG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Emosi campuran (<em>blended/masked emotion</em>): kombinasi asinkron antara ekspresi bagian atas wajah (mata &amp; alis, lebih sulit dipalsukan) dan bagian bawah wajah (mulut, lebih mudah dikontrol secara sadar).</p>
<h4>Rumus &amp; prosedur</h4><p>Tiga resep populer: (1) <em>Bittersweet</em> (senyum haru/sedih): alis <code>AU1+4 = 0,55</code> (sedih) + mulut <code>AU12 = 0,50</code> (senyum tipis) tanpa <code>AU6</code> penuh; (2) <em>Sarcasm</em> (sarkasme): <code>AU12_L = 0,6</code>, <code>AU12_R = 0,1</code>, alis satu naik (<code>AU2_R = 0,5</code>); (3) <em>Nervous Smile</em>: <code>AU12+20 = 0,65</code> + <code>AU1+2 = 0,4</code> + <code>eye dart</code> cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter mencoba meyakinkan temannya 'Aku baik-baik saja kok...' sambil menyembunyikan kekecewaan, tahan <code>browInnerUp = 0,55</code> (jujur/sedih) sementara <code>mouthSmile = 0,50</code> (palsu/sopan, <code>AU6 = 0,05</code>). Latihan: Rancang kombinasi kode AU bagian atas dan bagian bawah wajah untuk ekspresi <em>senyum lega namun masih sedikit gugup</em>.</p>
<h4>Batas Cakupan</h4><p>Padukan dengan arah pandang mata yang menghindar sejenak untuk memperkuat nuansa tidak tulus pada <em>nervous smile</em>.</p>
<h4>Keterkaitan</h4><p>Menggabungkan konsep <em>senyum sosial</em> Bab 11.B dengan asimetri Bab 9.E. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Mencampur semua AU kedua emosi dengan bobot 100% penuh (<code>AU4=1,0 + AU12=1,0 + AU26=1,0</code>) sehingga wajah terdistorsi kacau.</p>
</details>
<details>
<summary><h3>D. Ekspresi Mikro (Micro-Expressions) dan Reaksi Tertahan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyisipkan kilasan emosi sejati yang sangat singkat (<code>4–12 frame</code>) sebelum karakter menutupinya kembali dengan ekspresi sosial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyisipkan kilasan emosi sejati yang sangat singkat (<code>4–12 frame</code>) sebelum karakter menutupinya kembali dengan ekspresi sosial.</p>
<h4>Poin bahasan</h4><ul><li>Menurut riset Paul Ekman, emosi terpendam sering bocor selama seperlima hingga setengah detik sebelum kontrol sadar mengambil alih.</li><li>Memberi petunjuk halus (<em>foreshadowing</em>) tentang motif asli karakter antagonis atau misteri dalam cerita.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekspresi mikro (<em>micro-expression</em>): kemunculan ekspresi involuntari berdurasi sangat pendek (<code>1/25</code> hingga <code>1/5</code> detik, atau <strong><code>2–6 frame</code></strong> @ 24 FPS) pada satu atau beberapa AU kunci (mis. kilasan jijik <code>AU9</code> atau marah <code>AU4</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bangun pose dasar netral/sopan; (2) sisipkan puncak kilasan AU tersembunyi selama <code>3–5 frame</code> tepat setelah pemicu dialog; (3) kembalikan cepat ke pose sosial disertai gerak <em>eye dart</em> atau menelan ludah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lawan bicara memuji dengan kalimat beracun. Pada <code>f15–19</code> (4 frame ≈ <code>0,17 s</code>), karakter menampakkan kilasan jijik (<code>AU9 = 0,45</code>, <code>AU10_L = 0,35</code>), lalu langsung kembali tersenyum sopan (<code>AU12 = 0,55</code>) di <code>f21</code>. Latihan: Jelaskan mengapa <em>micro-expression</em> berdurasi 3 frame cocok untuk kamera <em>close-up</em> film tetapi sulit terbaca pada <em>wide shot</em> game.</p>
<h4>Batas Cakupan</h4><p>Pastikan <em>micro-expression</em> muncul tepat <strong>setelah</strong> karakter mendengar kata pemicu (reaksi alami membutuhkan jeda ~4–8 frame).</p>
<h4>Keterkaitan</h4><p>Berakar langsung pada literatur FACS Paul Ekman di Bab 11. Sumber: Ekman, Friesen &amp; Hager (2002), <em>FACS</em>.</p>
<h4>Kesalahan umum</h4><p>Menahan <em>micro-expression</em> terlalu lama (&gt; 20 frame) sehingga berubah menjadi ekspresi penuh yang eksplisit dan menghilangkan nuansa halus.</p>
</details>
<details>
<summary><h3>E. Audit Keterbacaan Ekspresi dari Jarak Close-Up hingga Wide Shot</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyesuaikan intensitas pose wajah berdasarkan ukuran bingkai kamera (<em>shot framing</em>) agar emosi tidak hilang di layar jauh atau berlebihan di jarak dekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan intensitas pose wajah berdasarkan ukuran bingkai kamera (<em>shot framing</em>) agar emosi tidak hilang di layar jauh atau berlebihan di jarak dekat.</p>
<h4>Poin bahasan</h4><ul><li>Intensitas ekspresi <code>0,3</code> yang sempurna pada <em>extreme close-up</em> akan sama sekali tidak terlihat pada <em>wide shot</em> di mana kepala hanya sebesar 40 piksel.</li><li>Mencegah revisi mahal akibat animator memoles detail mikro yang tak terlihat di kamera akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skala keterbacaan berbasis jarak: hubungan terbalik antara ukuran bingkai kepala di layar (<em>screen height %</em>) dan skala amplitudo/ketegasan ekspresi yang dibutuhkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Panduan skala: (1) <em>Close-Up (CU)</em>: wajah 50–80% layar → intensitas halus <code>0,25–0,65</code>, fokus pada mata, pupil, dan <em>micro-expression</em>; (2) <em>Medium Shot (MS)</em>: wajah 15–30% layar → intensitas <code>0,6–0,85</code>, perjelas alis dan rahang; (3) <em>Wide Shot (WS)</em>: kepala &lt; 10% layar → andalkan <strong>siluet tubuh</strong> (Bab 2.D) dan pose alis/mulut ekstrem.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada iklan <em>banner</em> mobile berukuran kecil (<code>320 px</code> lebar), karakter yang hanya memiliki <code>browUp = 0,3</code> tampak datar; menaikkannya ke <code>0,85</code> disertai angkatan bahu memastikan pesan kaget terbaca seketika. Latihan: Tentukan bagian tubuh/wajah mana yang paling efektif membawa emosi sedih pada <em>wide shot</em> vs <em>extreme close-up</em>.</p>
<h4>Batas Cakupan</h4><p>Selalu evaluasi hasil <em>playblast</em> pada jendela kecil (<em>thumbnail size</em>) untuk memastikan emosi tetap terbaca jelas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ukuran <em>framing</em> kamera <em>staging</em> (Bab 15.E) dengan audit akhir (Bab 18.B). Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Menerapkan ekspresi <em>wide shot</em> ekstrem (<code>AU26=1,0</code>, mata melotot penuh) di dalam adegan <em>close-up</em> drama sehingga terasa berlebihan (<em>overacting</em>).</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Akting Karakter, Acting Beat, dan Staging</h2></summary>
<p><strong>Catatan:</strong> Membahas perencanaan acting beat dari naskah, thumbnailing &amp; Golden Pose, alur stepped blocking ke spline polish, pencegahan twinning, dan staging kamera.</p>
<details>
<summary><h3>A. Merencanakan Acting Beat dari Naskah dan Audio</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memecah satu adegan dialog menjadi unit-unit perubahan niat atau pikiran (<em>acting beats</em>) sebelum menyentuh kontrol rig.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah satu adegan dialog menjadi unit-unit perubahan niat atau pikiran (<em>acting beats</em>) sebelum menyentuh kontrol rig.</p>
<h4>Poin bahasan</h4><ul><li>Akting yang buruk biasanya terjadi karena animator langsung menggerakkan kontrol dari frame 1 tanpa memahami apa yang <em>sedang dipikirkan</em> karakter.</li><li>Menciptakan penceritaan karakter yang terstruktur, tajam, dan tidak terasa seperti gerakan acak tak bermakna.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Acting beat: segmen kecil adegan yang ditandai satu niat, emosi, atau fokus utama karakter; setiap <em>beat</em> baru dimulai saat terjadi perubahan pikiran, pemicu eksternal, atau kata kunci penting.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis satu kata kerja aktif per <em>beat</em> (mis. <em>menilai</em>, <em>meremehkan</em>, <em>panik</em>, <em>memaafkan</em>); (2) tandai frame pergantian <em>beat</em> di <em>timeline</em>; (3) pastikan pose tubuh dan arah pandang berubah jelas di setiap pergantian <em>beat</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Shot 6 detik (144 frame @ 24 FPS) dibagi menjadi 3 <em>beat</em>: <code>f1–48</code> (<em>menunggu bosan</em>), <code>f49–96</code> (<em>mendengar bunyi aneh / waspada</em>), <code>f97–144</code> (<em>terkejut lalu menghindar</em>). Latihan: Pecahlah dialog 1 kalimat 'Oh, ini hadiahmu... tunggu, kenapa bunyinya berdetak?' menjadi 2 <em>acting beat</em> beserta perubahan posturnya.</p>
<h4>Batas Cakupan</h4><p>Kurangi jumlah <em>beat</em> pada shot pendek (&lt; 3 detik): satu <em>beat</em> kuat lebih mudah dibaca penonton dibanding tiga <em>beat</em> terburu-buru.</p>
<h4>Keterkaitan</h4><p>Menjadi peta utama sebelum tahap <em>thumbnailing</em> Bab 15.B dan integrasi aksen kepala Bab 13.E. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Mengubah pose karakter setiap 12 frame tanpa perubahan pikiran internal sehingga penonton bingung membaca maksud adegan.</p>
</details>
<details>
<summary><h3>B. Thumbnailing, Referensi Video, dan Pemilihan Golden Pose</h3></summary>
<p><strong>Catatan:</strong> Memeriksa merekam referensi akting diri sendiri dan membuat sketsa cepat (<em>thumbnails</em>) untuk menemukan <em>Golden Pose</em> paling kuat di setiap <em>beat</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merekam referensi akting diri sendiri dan membuat sketsa cepat (<em>thumbnails</em>) untuk menemukan <em>Golden Pose</em> paling kuat di setiap <em>beat</em>.</p>
<h4>Poin bahasan</h4><ul><li>Referensi video bukan untuk disalin mentah (<em>rotoscope</em>), melainkan untuk menangkap timing bobot alami, <em>micro-pause</em>, dan asimetri yang sering luput dari imajinasi.</li><li>Menghemat banyak jam revisi di 3D karena seluruh komposisi masalah <em>staging</em> diselesaikan lebih awal di atas kertas/video.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Golden pose (key storytelling pose): satu pose puncak pada setiap <em>acting beat</em> yang bila difoto diam sudah sanggup menceritakan emosi dan situasi adegan tanpa suara maupun gerak.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pra-produksi shot: (1) rekam 3–5 <em>take</em> referensi video dari sudut kamera shot; (2) pilih <em>take</em> dengan ritme terbaik; (3) buat sketsa <em>thumbnail</em> 3–5 pose kunci; (4) verifikasi kejelasan siluet dan <em>line of action</em> setiap <em>Golden Pose</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk adegan karakter menyadari dompetnya hilang, <em>Golden Pose</em> puncak menampilkan tubuh membeku sedikit miring, satu tangan meraba saku kosong, bahu terangkat tegang, dan mata membelalak ke bawah. Latihan: Evaluasi perbedaan kualitas pose antara hasil menyalin video mentah vs memperkuat <em>line of action</em> dan siluet sebesar <code>20–30%</code>.</p>
<h4>Batas Cakupan</h4><p>Gunakan overlay transparan atau jendela <em>image plane</em> di viewport saat <em>blocking</em> untuk membandingkan ritme berat referensi dengan rig.</p>
<h4>Keterkaitan</h4><p>Menerapkan uji siluet dan <em>Line of Action</em> dari Bab 2.D langsung pada adegan akting. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Langsung melakukan <em>blocking</em> di Blender/Maya tanpa referensi maupun sketsa sehingga pose akhir terasa klise dan kaku.</p>
</details>
<details>
<summary><h3>C. Alur Kerja Stepped Blocking hingga Spline Polish</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menjaga kendali penuh atas pose dan timing melalui tahapan disiplin: <em>Blocking → Breakdowns → Spline → Polish</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga kendali penuh atas pose dan timing melalui tahapan disiplin: <em>Blocking → Breakdowns → Spline → Polish</em>.</p>
<h4>Poin bahasan</h4><ul><li>Melompat langsung ke kurva <em>Bezier/Spline</em> sejak awal membuat karakter tampak mengapung (<em>floaty</em>) dan menyulitkan evaluasi keputusan timing.</li><li>Standar kerja seluruh studio animasi besar (Pixar, DreamWorks, AAA game cinematics) untuk menjaga konsistensi kualitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stepped blocking: mode interpolasi <code>CONSTANT</code> (tangga datar) di mana setiap pose kunci bertahan diam tanpa pergerakan <em>in-between</em>, memungkinkan evaluasi murni pada komposisi, siluet, dan ritme <em>acting beat</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Empat tahap baku: (1) <strong>Blocking</strong> (<code>Stepped</code>): kunci pose utama &amp; <em>Golden Pose</em>; (2) <strong>Blocking Plus / Breakdowns</strong> (<code>Stepped</code>): sisipkan pose <em>passing/anticipation/arcs</em>; (3) <strong>Spline</strong> (<code>Auto-Clamped</code>): ubah ke interpolasi mulus dan perbaiki <em>timing/drift</em> di Graph Editor; (4) <strong>Polish</strong>: rapikan <em>arcs</em>, <em>overlapping</em>, jari, <em>eye darts</em>, dan lip sync halus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada shot 120 frame (5 detik @ 24 FPS), tahap <em>Blocking</em> hanya memiliki ~8–10 pose kunci; <em>Breakdowns</em> menambah ~12–15 pose penentu busur; barulah dikonversi ke <em>Spline</em> setelah sutradara menyetujui <em>playblast stepped</em>. Latihan: Sebutkan risiko utama bila Anda memindahkan kurva ke mode <em>Spline</em> terlalu dini sebelum pose <em>anticipation</em> dan <em>settle</em> disetujui.</p>
<h4>Batas Cakupan</h4><p>Beri tanda warna berbeda pada keyframe <em>Golden Pose</em> (mis. kuning), <em>Breakdown</em> (hijau), dan <em>Polish</em> (biru) di Dope Sheet.</p>
<h4>Keterkaitan</h4><p>Berkorelasi langsung dengan pembersihan F-Curve Bab 13.D dan <em>motion trail</em> busur. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menganimasikan secara <em>straight-ahead</em> langsung dalam mode <em>Spline</em> untuk adegan dialog kompleks hingga timing berantakan.</p>
</details>
<details>
<summary><h3>D. Kontras Pose (Twinning Prevention) dan Berat Emosional</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memutus kesimetrisan tangan/kaki kiri-kanan (<em>twinning</em>) serta menciptakan kontras vertikal-horizontal untuk memperkuat emosi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memutus kesimetrisan tangan/kaki kiri-kanan (<em>twinning</em>) serta menciptakan kontras vertikal-horizontal untuk memperkuat emosi.</p>
<h4>Poin bahasan</h4><ul><li>Manusia jarang mengangkat kedua tangan tepat sejajar ke tinggi yang sama sambil berdiri lurus simetris; pose kembar (<em>twinning</em>) langsung terasa buatan dan membosankan.</li><li>Membuat <em>acting shot</em> terlihat alami, penuh kepribadian, dan enak dipandang meski diam di satu frame.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Twinning: kesalahan komposisi di mana kedua sisi tubuh (lengan, bahu, kaki, alis) melakukan bentuk, sudut, dan <em>timing</em> identik secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tiga cara memutus <em>twinning</em>: (1) <em>offset</em> posisi &amp; ketinggian (satu tangan di pinggang, satu sedikit menunjuk); (2) <em>offset</em> waktu (<code>2–4 frame</code> selisih mulai bergerak antara tangan kiri dan kanan); (3) miringkan poros bahu berlawanan dengan garis panggul (<em>contrapposto</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat karakter berkata 'Aku tidak tahu!', alih-alih mengangkat kedua telapak tangan serempak setinggi dada, angkat bahu/tangan kanan lebih tinggi (<code>+8 cm</code>) dan mulai <code>3 frame</code> lebih awal dibanding tangan kiri. Latihan: Berikan 3 modifikasi konkret untuk memperbaiki pose berdiri simetris kaku dengan kedua tangan mengepal tepat di samping paha.</p>
<h4>Batas Cakupan</h4><p>Pengecualian disengaja: gunakan <em>twinning</em> hanya untuk adegan robotik, komedi terkejut militeristik, atau efek cermin yang memang diniatkan.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep asimetri wajah Bab 9.E dan <em>contrapposto</em> Bab 6.B. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Menyalin seluruh pose lengan kiri ke lengan kanan dengan tombol <em>Paste Mirrored</em> pada adegan akting emosional.</p>
</details>
<details>
<summary><h3>E. Staging Kamera, Arah Pandang Layar, dan Keterbacaan Shot</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menempatkan kamera, jarak focal length, dan arah pandang karakter agar aksi utama menjadi pusat perhatian tunggal tanpa gangguan visual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan kamera, jarak focal length, dan arah pandang karakter agar aksi utama menjadi pusat perhatian tunggal tanpa gangguan visual.</p>
<h4>Poin bahasan</h4><ul><li>Pose terbaik sekalipun akan gagal jika tertutup tiang properti, berada di tepi gelap, atau terpotong pada sudut pandang yang membingungkan.</li><li>Menyatukan kerja animator dengan bahasa sinematografi sehingga hasil akhir tampil layaknya film produksi studio.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Staging &amp; Eyeline: penataan kamera, komposisi subjek, dan arah garis pandang karakter (<em>eyeline</em>) terhadap sumbu layar (<code>rule of thirds</code>, ruang pandang/<em>lead room</em>) agar fokus penonton selalu terarah ke subjek penting.</p>
<h4>Rumus &amp; prosedur</h4><p>Prinsip praktis: (1) sisakan <em>lead room</em> di sisi arah karakter melihat; (2) hormati <em>180-degree rule</em> pada dialog dua karakter agar posisi kiri-kanan tidak melompat terbalik; (3) pilih <em>focal length</em> <code>50–85 mm</code> untuk <em>close-up</em> wajah (menghindari distorsi hidung akibat lensa <em>wide</em> <code>24 mm</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter A berada di kiri layar menatap ke kanan; Karakter B wajib diletakkan menghadap ke kiri layar sehingga garis pandang keduanya bertemu secara visual dan jelas sedang berdialog. Latihan: Jelaskan mengapa <em>close-up</em> karakter menggunakan lensa <code>20 mm</code> dapat merusak proporsi wajah dan ekspresi alis yang sudah dipoles rapi.</p>
<h4>Batas Cakupan</h4><p>Hindari garis latar belakang (tiang, sudut jendela) memotong tepat menembus kepala karakter (<em>tangent</em>).</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan audit jarak keterbacaan ekspresi Bab 14.E. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Menaruh karakter di tepi kanan layar sambil menatap keluar ke kanan sehingga tidak ada ruang bernapas (<em>short-sighted framing</em>).</p>
</details>
</details>
<details>
<summary><h2>Bab 16: State Machine, Blending, dan Optimasi Animasi di Game Engine</h2></summary>
<p><strong>Catatan:</strong> Membahas perancangan state machine, BlendSpace 1D/2D, layer masking tubuh atas/bawah, animation events, serta optimasi runtime/LOD.</p>
<details>
<summary><h3>A. Merancang State Machine: Idle, Walk, Run, Jump, dan Emote</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyusun peta status animasi (<em>state machine</em>) beserta kondisi transisi dan durasi <em>cross-fade</em> untuk mengendalikan karakter di game.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun peta status animasi (<em>state machine</em>) beserta kondisi transisi dan durasi <em>cross-fade</em> untuk mengendalikan karakter di game.</p>
<h4>Poin bahasan</h4><ul><li>Klip animasi tunggal tidak berguna di game sampai diikat dalam logika transisi yang mencegah loncatan pose kasar antar aksi.</li><li>Menghilangkan celah miskomunikasi saat animator menyerahkan daftar klip ke <em>gameplay programmer</em> (Unity Animator / Unreal AnimBP).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Animation State Machine (ASM): graf berarah di mana setiap <em>node</em> adalah status klip/blend (<code>Idle</code>, <code>Walk</code>, <code>Run</code>, <code>Turn</code>, <code>Jump</code>, <code>Emote</code>), dan setiap <em>panah</em> adalah aturan transisi bersyarat (mis. <code>speed &gt; 0.1</code>, <code>isGrounded == false</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Parameter transisi: (1) tetapkan durasi <em>blend/cross-fade</em> wajar (<code>0,10–0,25 s</code> untuk lokomosi, <code>0,05–0,10 s</code> untuk serangan cepat); (2) gunakan <em>Exit Time</em> hanya untuk aksi satu-kali (<em>non-loop</em> seperti <code>Start</code>, <code>Stop</code>, <code>Emote</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transisi <code>Idle → Walk</code> memakai syarat <code>speed &gt; 0,1 m/s</code> dengan <em>blend</em> <code>0,15 s</code>; <code>Walk → Idle</code> memakai syarat <code>speed &lt; 0,05 m/s</code> (histeresis <code>0,05 m/s</code> mencegah osilasi berkedip di ambang batas). Latihan: Rancang 4 <em>state</em> dan kondisi transisi (termasuk <em>hysteresis</em>) untuk sistem <em>Idle ↔ Walk ↔ Run ↔ Stop</em>.</p>
<h4>Batas Cakupan</h4><p>Selalu sediakan status <code>Fallback / Recover</code> menuju <code>Idle</code> agar karakter tidak pernah macet di satu klip <em>Emote</em>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan klip <em>start/stop/turn</em> Bab 6.D–E dan <em>in-place vs root motion</em> Bab 4.D. Sumber: Unity &amp; Unreal Engine Documentation (Animation State Machine).</p>
<h4>Kesalahan umum</h4><p>Memasang ambang <code>Idle → Walk</code> di <code>0,1</code> dan <code>Walk → Idle</code> tepat di <code>0,1</code> tanpa <em>hysteresis</em> sehingga karakter berkedip cepat di antara dua klip.</p>
</details>
<details>
<summary><h3>B. BlendSpace 1D/2D untuk Lokomosi Multi-Arah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menginterpolasi mulus antara kecepatan (<code>1D</code>) maupun gabungan kecepatan dan arah gerak (<code>2D</code>: maju, mundur, <em>strafe</em> kiri/kanan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menginterpolasi mulus antara kecepatan (<code>1D</code>) maupun gabungan kecepatan dan arah gerak (<code>2D</code>: maju, mundur, <em>strafe</em> kiri/kanan).</p>
<h4>Poin bahasan</h4><ul><li>Pada game modern, karakter jarang hanya berjalan lurus di satu kecepatan; <em>BlendSpace</em> memadukan beberapa klip dasar menjadi ratusan variasi arah secara otomatis.</li><li>Menghasilkan pergerakan karakter halus responsif untuk game RPG, <em>shooter</em>, maupun <em>open-world</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>BlendSpace: ruang parameter kontinu (<code>1D</code>: sumbu <code>Speed</code>; <code>2D</code>: sumbu <code>Velocity_X</code>, <code>Velocity_Y</code> atau <code>Speed + Direction</code>) yang menghitung bobot interpolasi antar klip <em>anchor</em> terdekat secara <em>real-time</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat wajib klip <em>BlendSpace</em>: (1) semua klip menggunakan mode konsisten (umumnya <em>in-place</em>); (2) <strong>sinkronisasi fase</strong> (<em>Sync Markers</em>) sama (mis. frame 0% selalu <code>Contact Kanan</code>); (3) arah sumbu depan semua klip sama (<code>+Z</code> atau <code>+Y</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: <em>BlendSpace 2D</em> dasar memiliki 9 titik <em>anchor</em>: <code>Idle</code> <code>(0,0)</code>, plus 4 arah <em>walk</em> (<code>±1,5 m/s</code>) dan 4 arah <em>run</em> (<code>±5,0 m/s</code>). Saat pemain menekan maju-kanan diagonal pada <code>3,2 m/s</code>, engine memadukan 4 klip terdekat secara kontinu. Latihan: Hitung jumlah minimum klip <em>walk/run</em> yang diperlukan untuk membuat <em>BlendSpace 2D</em> <em>8-directional</em> penuh tanpa celah <em>foot cross</em>.</p>
<h4>Batas Cakupan</h4><p>Bila jarak antara klip <code>walk</code> dan <code>run</code> terlalu jauh, sisipkan titik <em>jog</em> di tengah untuk menjaga akurasi posisi lutut dan lengan.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip <em>phase sync</em> Bab 5.E dan pencegahan <em>foot sliding</em> Bab 3.B. Sumber: Unreal Engine &amp; Unity Documentation (Blend Spaces &amp; Blend Trees).</p>
<h4>Kesalahan umum</h4><p>Memasukkan klip <code>strafe</code> yang belum tersinkronisasi fase sehingga kedua kaki saling bertabrakan ketika pemain berjalan diagonal.</p>
</details>
<details>
<summary><h3>C. Layer Masking: Menggabungkan Lokomosi Bawah dan Ekspresi/Aksi Atas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memakai <em>avatar/bone mask</em> untuk memutar animasi melambai, menembak, atau berbicara di tubuh bagian atas sementara kaki tetap berlari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai <em>avatar/bone mask</em> untuk memutar animasi melambai, menembak, atau berbicara di tubuh bagian atas sementara kaki tetap berlari.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa <em>layer masking</em>, animator terpaksa membuat klip kombinasi terpisah untuk setiap aksi (<code>Walk+Wave</code>, <code>Run+Wave</code>, <code>Idle+Wave</code>), melipatgandakan beban kerja secara eksponensial.</li><li>Menghemat lebih dari 50% biaya produksi klip animasi karakter pada game skala menengah–besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Layer masking (upper/lower body split): pemisahan pengaruh animasi menggunakan daftar bobot tulang (<em>bone mask</em>) — lapisan dasar menggerakkan panggul &amp; kaki, lapisan atas menimpa tulang <code>Spine</code>, bahu, lengan, kepala, dan <em>blendshape</em> wajah.</p>
<h4>Rumus &amp; prosedur</h4><p>Rancangan topeng umum: mulai <em>upper body mask</em> dari tulang <code>Spine_01/02</code> ke atas (biarkan <code>Hips/Pelvis</code> tetap di lapisan bawah agar <em>hip bob</em> berjalan normal); atur <em>mesh/morph mask</em> khusus untuk lapisan <em>facial/lip sync</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan <code>4</code> klip lokomosi (<code>Idle, Walk, Run, Sneak</code>) × <code>5</code> aksi atas (<code>Wave, Drink, Point, Talk, Salute</code>) membutuhkan <code>20</code> klip bila digabung manual, tetapi cukup <code>4 + 5 = 9</code> klip bila memakai <em>layer masking</em>. Latihan: Tuliskan daftar tulang yang harus dimasukkan (<code>weight = 1</code>) dan dikecualikan (<code>weight = 0</code>) pada <em>bone mask</em> untuk ekspresi berbicara sambil berlari.</p>
<h4>Batas Cakupan</h4><p>Gunakan transisi halus <code>0,15 s</code> saat mengaktifkan/mematikan bobot <em>mask</em> lengan agar tangan tidak menyentak.</p>
<h4>Keterkaitan</h4><p>Paralel dengan konsep <em>animation layering</em> wajah pada Bab 14.A. Sumber: Unreal Engine &amp; Unity Documentation (Layered Blend &amp; Avatar Mask).</p>
<h4>Kesalahan umum</h4><p>Memasukkan tulang <code>Hips/Pelvis</code> ke dalam <em>upper-body mask</em> sehingga pinggul membeku saat karakter melambai sambil berjalan.</p>
</details>
<details>
<summary><h3>D. Animation Events (Footstep, Audio Dialog, dan VFX Trigger)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyisipkan penanda waktu presisi di dalam klip untuk memicu suara langkah kaki, partikel debu, atau sinkronisasi dialog audio.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyisipkan penanda waktu presisi di dalam klip untuk memicu suara langkah kaki, partikel debu, atau sinkronisasi dialog audio.</p>
<h4>Poin bahasan</h4><ul><li>Memicu suara langkah kaki dengan <em>timer</em> acak di kode sering meleset dari momen sepatu benar-benar menyentuh tanah; <em>Animation Event</em> mengikat pemicu tepat ke frame kontak.</li><li>Menyatukan respons audio, visual, dan animasi karakter sehingga terasa solid dan imersif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Animation Event (Anim Notify): metadata penanda <em>timestamp</em> atau nomor frame di dalam klip animasi yang memanggil <em>callback</em> kode (audio, VFX, hitbox) tepat saat animasi melewati frame tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Penempatan wajib: (1) <code>Footstep_R</code> tepat pada frame <code>Contact</code> kanan; (2) <code>Footstep_L</code> pada frame <code>Contact</code> kiri; (3) <code>Voice_Start</code> selaras dengan <em>frame lead</em> dialog; (4) <code>Dust_Land</code> pada frame <code>Down/Absorb</code> pendaratan lari/lompat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>walk</code> 24 frame (24 FPS, indeks <em>1-based</em>: <code>t = (f-1)/24</code>), tempatkan <code>Footstep_R</code> di frame <code>1</code> (<code>0,000 s</code>) dan <code>Footstep_L</code> di frame <code>13</code> (<code>0,500 s</code>). Bila kecepatan <em>playback</em> dinaikkan <code>1,2×</code>, engine otomatis mempercepat jarak suara langkah secara tepat. Latihan: Tentukan nomor frame pemicu <code>Footstep</code> dan <code>VFX_PushDust</code> pada siklus lari 16 frame (24 FPS).</p>
<h4>Batas Cakupan</h4><p>Beri nama event seragam di seluruh karakter (<code>EV_Step_L</code>, <code>EV_Step_R</code>) supaya satu sistem audio engine bisa membaca semuanya.</p>
<h4>Keterkaitan</h4><p>Terintegrasi langsung dengan penentuan pose <em>Contact</em> Bab 3.A dan <em>waveform</em> Bab 12.B. Sumber: Unreal Engine &amp; Unity Documentation (Anim Notify &amp; Animation Events).</p>
<h4>Kesalahan umum</h4><p>Menaruh event <code>Footstep</code> di frame <code>Passing</code> (ketika satu kaki melayang) sehingga bunyi sepatu terdengar tidak sinkron.</p>
</details>
<details>
<summary><h3>E. Optimasi Runtime: Keyframe Reduction, Kompresi, dan LOD Animasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menekan penggunaan RAM, ukuran file paket game, dan beban CPU evaluasi tulang tanpa merusak kontak kaki atau ketajaman <em>lip sync</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan penggunaan RAM, ukuran file paket game, dan beban CPU evaluasi tulang tanpa merusak kontak kaki atau ketajaman <em>lip sync</em>.</p>
<h4>Poin bahasan</h4><ul><li>Ratusan klip hasil <em>bake</em> rapat 60 FPS yang mengandung ribuan keyframe datar redundan akan memakan puluhan megabyte memori secara sia-sia.</li><li>Menjaga FPS tinggi dan waktu muat (<em>loading time</em>) cepat pada platform mobile, konsol, maupun web (<em>WebGL/WebGPU</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keyframe reduction (curve decimation): algoritma pemangkasan <em>keyframe</em> redundan dengan toleransi galat posisi (<code>ε_pos</code>, mis. <code>0,001 m</code>) dan rotasi (<code>ε_rot</code>, mis. <code>0,1°</code>), ditambah kompresi <em>quaternion</em> (48-bit <em>smallest three</em>) dan <em>LOD</em> evaluasi tulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi LOD animasi game: <code>LOD0</code> (&lt; 10 m) — evaluasi penuh 60 Hz + wajah &amp; jari; <code>LOD1</code> (10–25 m) — evaluasi 30 Hz + tanpa <em>tweak</em> jari/lidah; <code>LOD2</code> (&gt; 25 m) — evaluasi 10–15 Hz + matikan seluruh <em>blendshape</em> wajah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu klip <em>talk</em> 10 detik (600 frame @ 60 FPS) dengan 60 tulang (rotasi kuaternion saja: <code>4 float/tulang</code>) + 52 <em>morph weights</em> menghasilkan <code>(60×4 + 52) × 600 = 175.200</code> sampel <em>float</em>. Setelah <em>keyframe reduction</em> (<code>ε_rot = 0,1°</code>, <em>sparse morph</em>) + kuantisasi 16-bit, ukuran data menyusut hingga <code>~70–85%</code>. Latihan: Jelaskan bagian tubuh mana yang paling aman diberi toleransi galat kompresi lebih besar dan mana yang paling sensitif (<em>foot sliding</em>).</p>
<h4>Batas Cakupan</h4><p>Selalu kunci toleransi lebih ketat (<code>ε</code> kecil) pada tulang <code>Root</code>, <code>Foot_IK</code>, dan <code>Jaw</code> agar pijakan serta dialog tidak goyah.</p>
<h4>Keterkaitan</h4><p>Melengkapi optimasi anggaran blendshape wajah dari Bab 8.E dan ekspor kuantisasi Bab 17.A. Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan kompresi agresif seragam di semua tulang sehingga telapak kaki yang seharusnya diam di lantai tampak bergetar (<em>jitter</em>).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Ekspor dan Validasi Pipa: glTF 2.0, FBX, Alembic, dan USD</h2></summary>
<p><strong>Catatan:</strong> Membahas ekspor glTF 2.0 (skeleton+morph target), FBX untuk Unity/Unreal, Alembic/USD untuk film/iklan, baking rig ke deform, dan checklist re-import test.</p>
<details>
<summary><h3>A. Ekspor glTF 2.0: Animasi Skeleton dan Morph Target Weights</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengonfigurasi ekspor glTF 2.0/GLB yang memuat hierarki tulang deformasi sekaligus array bobot <em>morph target</em> wajah dalam satu berkas standar web/game.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi ekspor glTF 2.0/GLB yang memuat hierarki tulang deformasi sekaligus array bobot <em>morph target</em> wajah dalam satu berkas standar web/game.</p>
<h4>Poin bahasan</h4><ul><li>glTF 2.0 adalah standar terbuka modern yang mendukung animasi <code>translation</code>, <code>rotation</code> (quaternion), <code>scale</code>, dan kanal <code>weights</code> untuk ekspresi wajah.</li><li>Standar utama pengiriman karakter 3D interaktif ke WebGL, Three.js, Godot, Babylon.js, serta AR/VR modern.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kanal weights glTF 2.0: array skalar datar per <em>timestamp</em> yang memetakan bobot setiap <em>morph target</em> (sesuai urutan indeks <em>primitive mesh</em>) tanpa menyimpan ulang geometri penuh di tiap frame.</p>
<h4>Rumus &amp; prosedur</h4><p>Pengaturan ekspor wajib: (1) pastikan sumbu <code>+Y Up</code>, satuan <code>meter</code>; (2) centang <em>Deform Bones Only</em> &amp; <em>Limit Weights to 4</em>; (3) aktifkan <em>Shape Keys / Morph Targets</em> dan <em>Animation Weights</em>; (4) pilih sampler <code>LINEAR</code> (hasil <em>bake</em> rapat) atau <code>CUBICSPLINE</code> (sparse).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada karakter wajah dengan <code>52</code> <em>morph target</em>, satu sampel <em>keyframe</em> kanal <code>weights</code> menyimpan <code>52 × 4 B = 208 byte</code> (<em>float32</em>). Untuk klip 10 detik @ 30 FPS (300 frame), total data <em>raw</em> kanal wajah hanyalah <code>~62,4 KB</code>. Latihan: Hitung ukuran <em>raw</em> kanal <code>weights</code> (dalam KB) untuk klip <em>emote</em> 4 detik pada 24 FPS dengan <code>30</code> blendshape aktif.</p>
<h4>Batas Cakupan</h4><p>Gunakan ekstensi <code>EXT_meshopt_compression</code> atau kuantisasi untuk memangkas ukuran berkas <code>.glb</code> bagi aplikasi web.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan langsung anggaran blendshape Bab 8.E dan pemetaan nama ARKit Bab 11.E. Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Lupa mencentang opsi ekspor <em>Shape Keys</em> atau membiarkan modifier <em>Subdivision Surface</em> aktif tanpa di-<em>apply</em> sehingga semua ekspresi wajah hilang.</p>
</details>
<details>
<summary><h3>B. Ekspor FBX untuk Unity dan Unreal Engine</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyetel konvensi sumbu, skala, <code>Add Leaf Bones</code>, dan pemisahan <em>mesh</em> vs <em>anim-only</em> saat mengekspor ke Unity/Unreal via FBX.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyetel konvensi sumbu, skala, <code>Add Leaf Bones</code>, dan pemisahan <em>mesh</em> vs <em>anim-only</em> saat mengekspor ke Unity/Unreal via FBX.</p>
<h4>Poin bahasan</h4><ul><li>FBX tetap menjadi jembatan industri paling umum antara Blender/Maya dengan Unity dan Unreal Engine, namun rentan error skala dan rotasi bila opsi ekspornya keliru.</li><li>Memastikan integrasi halus antara tim DCC dan programmer engine tanpa perlu mengedit ulang ratusan <em>import setting</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Profil ekspor FBX terpisah: metode memisahkan berkas <code>SK_Character.fbx</code> (<em>mesh + skin + morph target</em> tanpa animasi) dari berkas <code>A_Walk.fbx</code>, <code>A_Talk.fbx</code> (<em>armature deform + animasi</em> tanpa geometri ulang).</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi standar: (1) skala <code>1,0</code> (pastikan <code>Apply Transform</code>); (2) <strong>matikan</strong> <code>Add Leaf Bones</code> agar tidak menambah tulang sampah di ujung jari/kepala; (3) cocokkan sumbu depan/atas target (Unreal: <code>-Y/-X</code> forward sesuai <em>importer</em>, Unity: <code>-Z forward, +Y up</code>); (4) pastikan <em>Bake Animation</em> mencakup rentang aktif saja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memisahkan <code>SK_Hero.fbx</code> (15 MB) dari 10 klip <code>A_*.fbx</code> (masing-masing ~0,8 MB) menghasilkan total <code>23 MB</code>, dibanding menyatukan mesh ke setiap klip (<code>10 × 15,8 MB = 158 MB</code>) — hemat <code>85,4%</code> ukuran sumber. Latihan: Sebutkan 3 masalah umum yang muncul di Unity/Unreal bila opsi <code>Add Leaf Bones</code> dibiarkan aktif saat ekspor dari Blender.</p>
<h4>Batas Cakupan</h4><p>Di Blender, aktifkan <em>Only Deform Bones</em> saat ekspor FBX agar kontrol <code>CTRL/MCH/IK</code> tidak ikut masuk ke <em>skeleton asset</em> engine.</p>
<h4>Keterkaitan</h4><p>Melengkapi integrasi <em>State Machine</em> dan <em>BlendSpace</em> di Bab 16. Sumber: Autodesk FBX Documentation &amp; Unity/Unreal FBX Import Guide.</p>
<h4>Kesalahan umum</h4><p>Mengekspor seluruh adegan beserta lampu dan kamera ke dalam file karakter FBX sehingga hierarki prefab engine kotor.</p>
</details>
<details>
<summary><h3>C. Alembic (.abc) dan USD untuk Pipa Film dan Iklan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memilih format cache geometri (<em>Alembic</em>) atau deskripsi adegan berlapis (<em>OpenUSD</em>) ketika targetnya adalah <em>render offline</em> film dan iklan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih format cache geometri (<em>Alembic</em>) atau deskripsi adegan berlapis (<em>OpenUSD</em>) ketika targetnya adalah <em>render offline</em> film dan iklan.</p>
<h4>Poin bahasan</h4><ul><li>Pada produksi film dan iklan yang bebas batasan shader real-time, geometri penuh beserta deformasi otot kompleks, <em>corrective sculpt</em>, dan simulasi kain sering diekspor sebagai <em>cache</em> vertex.</li><li>Memungkinkan departemen <em>lighting/compositing</em> me-render ribuan frame bebas <em>bug rig</em> atau perbedaan versi <em>plugin</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alembic (<code>.abc</code>): format <em>point-cache</em> yang membekukan posisi akhir setiap vertex mesh per frame (bebas <em>rig/constraint</em>); USD (<code>.usd/.usda/.usdc</code>): kerangka <em>composition</em> berlapis modern yang menyimpan hierarki aset, animasi, material, dan <em>override</em> shot.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pakai: (1) gunakan <strong>Alembic</strong> untuk transfer <em>geometry cache</em> tunggal dari animasi ke departemen <em>lighting/FX</em>; (2) gunakan <strong>USD</strong> untuk kolaborasi multi-departemen (Layout → Animasi → Simulasi → Lighting) tanpa saling menimpa file sumber.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Karakter film <code>25.000 vertex</code> berdurasi <code>120 frame</code> (5 detik @ 24 FPS) diekspor ke Alembic <em>float32</em>: ukuran posisi mentah ≈ <code>25.000 × 12 B × 120 = 36 MB</code> (lebih kecil setelah kompresi Ogawa). Latihan: Bandingkan kelebihan Alembic vs FBX saat mengirimkan animasi karakter kompleks dengan <em>lattice deformer</em> khusus ke departemen <em>lighting</em>.</p>
<h4>Batas Cakupan</h4><p>Sertakan selalu <code>2–5 frame pre-roll</code> di awal ekspor Alembic bila file tersebut akan menjadi input simulasi kain atau rambut.</p>
<h4>Keterkaitan</h4><p>Menjembatani hasil akhir animasi Buku 08 menuju simulasi kain/rambut Buku 09 dan <em>lighting/rendering</em> Buku 11. Sumber: Alembic (Ogawa) Specification &amp; Alliance for OpenUSD Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengirim <em>mesh</em> yang sedang diubah jumlah vertex-nya (<em>topology change</em>) ke departemen FX tanpa memberi tahu bahwa <em>point velocity</em> akan rusak.</p>
</details>
<details>
<summary><h3>D. Baking Animasi Wajah dan Tubuh dari Rig Kontrol ke Deform</h3></summary>
<p><strong>Catatan:</strong> Memeriksa membekukan seluruh efek constraint IK, driver ekspresi, <em>combo shape</em>, dan <em>animation layer</em> menjadi keyframe lokal bersih sebelum ekspor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membekukan seluruh efek constraint IK, driver ekspresi, <em>combo shape</em>, dan <em>animation layer</em> menjadi keyframe lokal bersih sebelum ekspor.</p>
<h4>Poin bahasan</h4><ul><li>Engine game dan format <code>.abc/.glb/.fbx</code> tidak dapat menjalankan <em>expression/driver Python</em>, <em>NLA layer</em>, maupun constraint khusus Blender/Maya.</li><li>Langkah wajib terakhir yang menjamin 'apa yang dilihat di viewport DCC = apa yang tampil di runtime/render'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bake Action / Visual Keying: evaluasi menyeluruh seluruh matriks dunia dan bobot <em>shape key</em> akhir pada setiap frame (<code>1..N</code>) lalu menuliskan hasilnya langsung ke tulang <code>DEF</code> dan kanal bobot <em>mesh</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) <strong>duplikat/backup</strong> file kerja asli sebelum <em>bake</em>; (2) aktifkan <em>Visual Keying</em> &amp; <em>Clear Constraints</em> pada rentang frame tepat klip; (3) pastikan bobot <em>morph target/shape key</em> (termasuk yang digerakkan <em>driver</em>!) ikut di-<em>bake</em> ke <em>Action</em> mesh; (4) hapus tulang kontrol sebelum ekspor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada klip <code>hero_talk_greet</code> 96 frame (24 FPS), <em>driver</em> <code>combo_smile_jawOpen = smile * jawOpen</code> di-<em>bake</em> menjadi <code>96</code> keyframe nilai skalar murni sehingga tampil identik di Unreal/Three.js tanpa perlu skrip driver. Latihan: Jelaskan gejala yang terlihat di game engine bila Anda hanya melakukan <em>bake</em> pada tulang <em>armature</em> namun lupa melakukan <em>bake</em> pada kanal <em>shape key</em> wajah.</p>
<h4>Batas Cakupan</h4><p>Gunakan skrip Python batch untuk meng-<em>bake</em> ulang seluruh 10+ klip sekaligus apabila rigger memperbaiki satu <em>weight painting</em>.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan prinsip pemisahan <em>layer</em> wajah (Bab 14.A) dan <em>combo shape</em> (Bab 7.C). Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Menekan <em>Save</em> setelah menjalankan <code>Bake + Clear Constraints</code> menimpa file kerja asli sehingga seluruh kontrol animasi hilang permanen.</p>
</details>
<details>
<summary><h3>E. Checklist Re-Import Test dan Verifikasi Bebas Artefak Pasca-Ekspor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa melakukan uji impor ulang berkas ekspor di proyek kosong baru untuk menangkap error sumbu, jumlah tulang, durasi, dan bobot wajah sebelum serah terima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan uji impor ulang berkas ekspor di proyek kosong baru untuk menangkap error sumbu, jumlah tulang, durasi, dan bobot wajah sebelum serah terima.</p>
<h4>Poin bahasan</h4><ul><li>Jangan pernah mengasumsikan file ekspor berhasil hanya karena tombol 'Export' selesai tanpa pesan <em>error</em> merah.</li><li>Menghapus 90% bolak-balik revisi teknis antara animator dan tim <em>integration/technical artist</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Re-import test (<em>round-trip validation</em>): pengujian memuat kembali file <code>.glb/.fbx/.abc</code> hasil ekspor ke dalam scene kosong baru (bebas material/cache lama) guna memverifikasi kesesuaian 1:1 dengan adegan sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>Lima parameter wajib lulus: (1) skala &amp; sumbu atas benar (<code>+Y/+Z</code>); (2) jumlah tulang tepat sesuai <code>DEF</code> (bebas <em>leaf bone</em> tak diinginkan); (3) panjang frame &amp; FPS persis sama; (4) <em>walk</em> bebas selip lantai &amp; <em>loop</em> mulus; (5) seluruh <em>blendshape</em> wajah &amp; <em>lip sync</em> bergerak normal tanpa vertex tertarik ke <code>(0,0,0)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat re-import <code>hero_talk_v04.glb</code> di <em>Khronos glTF Validator</em> dan Blender kosong, terdeteksi <code>0 error</code>, skala <code>1,000</code>, <code>42 tulang DEF</code>, <code>52 morph targets</code>, dan durasi tepat <code>4,000 s</code> (96 frame @ 24 FPS). Latihan: Sebutkan 2 penyebab paling sering apabila ada satu ujung sudut bibir karakter tertarik lurus ke koordinat dunia <code>(0,0,0)</code> saat dibuka di engine.</p>
<h4>Batas Cakupan</h4><p>Simpan hasil tangkapan layar <em>viewport re-import</em> atau laporan JSON validator bersama catatan rilis paket aset.</p>
<h4>Keterkaitan</h4><p>Menjadi gerbang QC teknis sebelum rubrik artistik final pada Bab 18. Sumber: Khronos Group, <em>glTF 2.0 Specification</em>.</p>
<h4>Kesalahan umum</h4><p>Mengimpor file hasil ekspor kembali ke dalam file kerja asli yang masih memuat rig sumber sehingga bug tidak terdeteksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Audit Kualitas, Pemecahan Masalah, dan Studi Kasus Maskot 10 Detik</h2></summary>
<p><strong>Catatan:</strong> Membahas rubrik audit walk/run dan facial/lip sync, diagnostik masalah umum, studi kasus end-to-end maskot 10 detik, serta serah terima ke Buku 09–11.</p>
<details>
<summary><h3>A. Rubrik Audit Kualitas Walk/Run Cycle (Keseimbangan, Arc, dan Berat)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengevaluasi kualitas klip lokomosi secara objektif memakai rubrik 5 kriteria terukur sebelum disetujui masuk produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kualitas klip lokomosi secara objektif memakai rubrik 5 kriteria terukur sebelum disetujui masuk produksi.</p>
<h4>Poin bahasan</h4><ul><li>Kritik subjektif seperti 'jalannya kurang enak' tidak dapat ditindaklanjuti; rubrik terukur mengubah revisi menjadi daftar perbaikan konkret.</li><li>Mempercepat proses <em>daily review</em> di studio dan membantu animator belajar mandiri dengan standar industri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rubrik lokomosi (skor 0–2 per aspek, maks 10): (1) <em>Kontak &amp; Anti-Sliding</em>, (2) <em>Berat &amp; Bob/Bounce Vertikal</em>, (3) <em>Counter-Rotation Bahu–Panggul</em>, (4) <em>Kejelasan Arc &amp; Silhouette</em>, (5) <em>Kontinuitas Loop (C¹)</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambang lulus produksi: skor total minimal <strong><code>8/10</code></strong> tanpa ada satu pun aspek bernilai <code>0</code>. Setiap aspek bernilai <code>1</code> wajib disertai nomor frame dan nama tulang yang harus diperbaiki.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Review klip <code>npc_walk_v02</code>: Kontak = <code>2</code>, Berat = <code>2</code>, Counter-Rotation = <code>1</code> (bahu kaku di f1–12), Arc = <code>2</code>, Loop = <code>1</code> (sentakan kecil f24→1). Total = <code>8/10</code> — perbaiki <em>yaw</em> dada + tangen sambungan <code>f1/f25</code> sebelum rilis. Latihan: Nilai sebuah klip <em>run</em> yang kakinya masih menyentuh lantai bersama selama 2 frame dan jelaskan kriteria mana yang mendapat skor <code>0</code>.</p>
<h4>Batas Cakupan</h4><p>Jalankan audit pada tampilan <em>front</em>, <em>side</em>, <em>3/4</em>, dan <em>silhouette hitam</em> agar tidak ada cacat tersembunyi.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh kaidah mekanis Bab 3–6 ke dalam satu alat ukur kualitas. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Meloloskan klip <em>walk</em> hanya karena bagus dari <em>side view</em> tanpa memeriksa pergeseran berat lateral (<em>figure-eight</em>) dari depan.</p>
</details>
<details>
<summary><h3>B. Rubrik Audit Kualitas Facial Animation dan Lip Sync</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menilai kejelasan akting wajah dan akurasi sinkronisasi dialog memakai rubrik objektif berbasis <em>mute test</em>, <em>eye darts</em>, dan <em>FACS</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kejelasan akting wajah dan akurasi sinkronisasi dialog memakai rubrik objektif berbasis <em>mute test</em>, <em>eye darts</em>, dan <em>FACS</em>.</p>
<h4>Poin bahasan</h4><ul><li>Kualitas wajah diukur dari kejujuran emosi dan presisi waktu, bukan sekadar banyaknya jumlah gerakan mulut.</li><li>Menjamin standar konsisten pada proyek yang melibatkan beberapa animator wajah sekaligus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rubrik wajah (skor 0–2 per aspek, maks 10): (1) <em>Akurasi Lip Sync &amp; Frame Lead</em>, (2) <em>Koartikulasi &amp; Bebas Chattering</em>, (3) <em>Keaslian Emosi (FACS / Duchenne)</em>, (4) <em>Mata, Eye Darts &amp; Fleshy Eye</em>, (5) <em>Integrasi Kepala &amp; Blink Bridge</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: putar klip <strong>3 kali</strong>: (a) <em>normal dengan audio</em>, (b) <em>mute test</em> (tanpa suara), dan (c) <em>frame-by-frame / 0,5×</em> di sekitar konsonan <code>BMP</code>/<code>FV</code> dan pergantian <em>acting beat</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Shot dialog <code>hero_greet_v03</code>: Lip Sync = <code>2</code>, Koartikulasi = <code>2</code>, Emosi = <code>1</code> (<code>AU6</code> kurang kuat pada senyum), Mata = <code>2</code>, Kepala = <code>2</code>. Total = <code>9/10</code> — cukup naikkan <code>cheekSquint</code> <code>+0,3</code> untuk lulus penuh. Latihan: Rancang 3 pertanyaan evaluasi cepat ketika menonton <em>mute test</em> sebuah klip iklan berdurasi 5 detik.</p>
<h4>Batas Cakupan</h4><p>Pada <em>wide shot</em> game, geser bobot penilaian ke arah <em>siluet kepala/alis</em> dan turunkan penalti untuk detail lidah mikro.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh kaidah teknis Bab 7–15 ke dalam satu <em>gatekeeper</em> produksi. Sumber: Jason Osipa (2010), <em>Stop Staring</em>, ed. 3 (Wiley/Sybex).</p>
<h4>Kesalahan umum</h4><p>Hanya menilai akting wajah dari <em>frame</em> diam terbaik tanpa memutar keseluruhan ritme transisi dan <em>eye darts</em>.</p>
</details>
<details>
<summary><h3>C. Diagnostik Masalah Umum: Foot Sliding, Popping, dan Chattering</h3></summary>
<p><strong>Catatan:</strong> Memeriksa memetakan gejala cacat animasi paling umum langsung ke akar penyebab matematis/rigging beserta langkah perbaikan tercepatnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan gejala cacat animasi paling umum langsung ke akar penyebab matematis/rigging beserta langkah perbaikan tercepatnya.</p>
<h4>Poin bahasan</h4><ul><li>Mengetahui cara mendiagnosis <em>popping</em> atau <em>chattering</em> dalam hitungan detik menghemat jam kerja berulang saat mendekati tenggat produksi.</li><li>Menjadi panduan pemecahan masalah cepat (<em>troubleshooting cheat-sheet</em>) bagi tim animator junior maupun senior.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel diagnostik cepat: (1) <em>Foot Sliding</em> → tangen <code>Bezier</code> pada fase kontak / ketidaksesuaian kecepatan <code>v_root</code>; (2) <em>Knee Popping</em> → jarak target IK mendekati/melampaui <code>R_max</code> (<code>L_1 + L_2</code>); (3) <em>Mouth Chattering</em> → <em>over-articulation</em> suku kata lemah atau ketiadaan koartikulasi; (4) <em>Dead Stare</em> → tidak ada <em>eye dart</em> &gt; 2 s; (5) <em>Loop Hitch</em> → kemiringan tangen ujung <code>f1</code> ≠ <code>fN+1</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur isolasi: periksa (1) Graph Editor kanal terkait, (2) kecepatan dan skala <em>root</em>, (3) batas ekstensi IK, dan (4) kurva bobot <em>blendshape</em> di rentang <code>[0, 1]</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lutut kanan menyentak lurus mendadak (<em>knee pop</em>) di frame 10 saat <em>walk</em>. Pengukuran menunjukkan jarak panggul–pergelangan kaki mencapai <code>100,4%</code> panjang kaki; menurunkan panggul <code>1,5 cm</code> di frame 9–11 langsung melunakkan tekukan menjadi <code>97%</code> dan menghilangkan <em>pop</em>. Latihan: Sebutkan 2 penyebab mungkin ketika sebuah klip dialog tampak seolah-olah audio dan gambar tidak sinkron sebesar <code>3 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Catat temuan baru ke <em>production wiki</em> tim agar kesalahan serupa tidak terulang pada proyek berikutnya.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh mitigasi kesalahan dari Bab 3, 5, 10, 12, 13, dan 17. Sumber: Richard Williams (2009), <em>The Animator's Survival Kit</em>.</p>
<h4>Kesalahan umum</h4><p>Menambah lebih banyak <em>keyframe</em> di atas area yang <em>popping</em> sehingga masalah justru terkunci makin sulit diperbaiki.</p>
</details>
<details>
<summary><h3>D. Studi Kasus End-to-End: Maskot 10 Detik (Idle → Walk → Stop → Bicara)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa merangkai seluruh materi Buku 08 ke dalam satu proyek utuh berdurasi 10 detik (240 frame @ 24 FPS) dari persiapan aset hingga ekspor tervalidasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkai seluruh materi Buku 08 ke dalam satu proyek utuh berdurasi 10 detik (240 frame @ 24 FPS) dari persiapan aset hingga ekspor tervalidasi.</p>
<h4>Poin bahasan</h4><ul><li>Studi kasus terpadu membuktikan keterhubungan antara <em>idle</em>, lokomosi, transisi, akting, ekspresi FACS, <em>lip sync</em>, dan validasi ekspor <code>.glb/.fbx</code>.</li><li>Dapat langsung digunakan sebagai proyek portofolio unggulan animator karakter 3D yang menampilkan lokomosi sekaligus akting wajah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Struktur jadwal shot 240 frame (10,0 s @ 24 FPS): <code>f1–48</code> (<em>Idle</em> bernapas + <em>blink</em> + <em>eye dart</em>), <code>f49–64</code> (<em>Start</em> akselerasi 16f), <code>f65–136</code> (<em>Walk</em> 3 siklus penuh 24f/siklus), <code>f137–156</code> (<em>Stop</em> deselerasi 20f + <em>settle</em>), <code>f157–240</code> (<em>Talk/Acting</em> 3,5 s menyapa penonton dengan <em>blink bridge</em>, senyum Duchenne <code>AU6+AU12</code>, <em>lip sync</em> <code>frame lead -1f</code>, dan <em>vocal accent</em> kepala).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan eksekusi: (1) <em>preflight &amp; ROM test</em> rig; (2) <em>blocking stepped</em> 5 segmen + <em>Golden Pose</em>; (3) konversi <em>spline</em> + anti-<em>sliding</em> &amp; <em>figure-eight</em>; (4) <em>two-channel lip sync</em> Osipa + koartikulasi; (5) <em>layer</em> emosi FACS; (6) <em>rubrik audit</em> (skor ≥ 8/10); (7) <em>bake visual keying</em> &amp; <em>re-import test</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada segmen bicara <code>f157–240</code> ('Halo! Selamat datang!'), <code>f157–162</code> berupa <em>anticipation blink</em> + tarik napas; <code>f163–180</code> 'Ha-lo!' dengan gelombang tangan (cegah <em>twinning</em> dengan bahu kiri sedikit mundur); <code>f181–240</code> 'Se-la-mat da-tang!' diakhiri senyum hangat <code>AU6=0,7, AU12=0,85</code> dalam <em>moving hold</em>. Latihan: Hitung total frame yang dialokasikan untuk <em>walk</em> bila Anda ingin karakter menempuh jarak <code>4,50 m</code> pada kecepatan <code>1,50 m/s</code> (24 FPS), lalu sesuaikan batas akhir klip 10 detik tersebut.</p>
<h4>Batas Cakupan</h4><p>Untuk target game real-time, pecah 10 detik tersebut menjadi 5 klip modular (<code>idle</code>, <code>start</code>, <code>walk_loop</code>, <code>stop</code>, <code>talk_greet</code>) lalu satukan kembali di <em>State Machine</em> engine.</p>
<h4>Keterkaitan</h4><p>Menyatukan secara utuh Bab 1 hingga Bab 17 dalam satu alur produksi lengkap. Sumber: Eric Goldberg (2008), <em>Character Animation Crash Course!</em>.</p>
<h4>Kesalahan umum</h4><p>Mengerjakan dialog <em>lip sync</em> secara rinci terlebih dahulu sebelum posisi akhir berhenti karakter (<em>stop settle</em>) terkunci.</p>
</details>
<details>
<summary><h3>E. Serah Terima Produksi dan Jembatan ke Buku 09–11</h3></summary>
<p><strong>Catatan:</strong> Memeriksa menyusun paket serah terima bersih (<em>handoff package</em>) berisi berkas baked, laporan QC, dan metadata bagi divisi fisika sekunder, mocap, serta rendering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun paket serah terima bersih (<em>handoff package</em>) berisi berkas baked, laporan QC, dan metadata bagi divisi fisika sekunder, mocap, serta rendering.</p>
<h4>Poin bahasan</h4><ul><li>Pekerjaan animator baru benar-benar tuntas ketika divisi hilir dapat langsung memuat aset tanpa menanyakan ulang lokasi file, jumlah frame, atau FPS.</li><li>Menutup siklus produksi animasi karakter secara profesional sesuai standar studio modern.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Paket serah terima (handoff package): kumpulan terstruktur mencakup berkas animasi <em>baked</em> (<code>.glb</code>/<code>.fbx</code>/<code>.abc</code>), lembar metadata (nama klip, FPS, <code>frame_range</code>, mode loop, status <em>root motion</em>), dan skor rubrik audit akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Integrasi lintas buku: (1) <strong>Buku 09 (Simulasi Fisika)</strong>: ekspor <em>point-cache</em> dengan <code>5–10 frame pre-roll</code> untuk simulasi kain/rambut/fluida; (2) <strong>Buku 10 (Mocap &amp; Retargeting)</strong>: selaraskan penamaan tulang dan <em>52 ARKit blendshapes</em> agar kompatibel dengan <em>retargeting</em>; (3) <strong>Buku 11 (Lighting &amp; Rendering)</strong>: kunci kamera, <em>eyeline</em>, dan <em>bounding box</em> gerak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Paket rilis akhir <code>maskot_v1.0/</code> berisi <code>SK_Maskot.fbx</code>, 4 berkas <code>A_*.fbx</code>, <code>maskot_showcase_10s.glb</code>, <code>maskot_cache_preroll.abc</code> (<code>f-5..240</code>), dan <code>manifest.json</code> (<code>fps=24</code>, <code>total_bones=46</code>, <code>morphs=52</code>, <code>audit_score=9/10</code>). Latihan: Susun daftar 5 kolom wajib dalam dokumen <code>manifest.json</code> / <em>handover sheet</em> untuk tim <em>lighting</em> dan tim <em>game programmer</em>.</p>
<h4>Batas Cakupan</h4><p>Pastikan folder kerja sementara (<code>_wip</code>, <code>_test</code>, <em>backup</em> lama) dibersihkan dari paket rilis akhir agar tidak membingungkan divisi lain.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan penutup dari Buku 08 menuju Buku 09, 10, dan 11 dalam seri Animasi 3D. Sumber: Khronos Group, <em>glTF 2.0 Specification</em>; Alembic (Ogawa) Specification &amp; Alliance for OpenUSD Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan file mentah <code>.blend</code>/<code>.ma</code> berisi puluhan <em>layer</em> dan <em>driver</em> tanpa catatan <em>frame range</em> ataupun hasil <em>re-import test</em>.</p>
</details>
</details>