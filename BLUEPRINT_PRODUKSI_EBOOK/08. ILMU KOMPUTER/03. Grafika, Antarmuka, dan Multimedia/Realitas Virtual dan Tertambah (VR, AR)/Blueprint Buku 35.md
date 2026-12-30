<h1>Blueprint Buku 35 — WebXR: VR/AR di Browser</h1>

<h2>Daftar Bab Buku 35</h2>
<p><strong>Batas Cakupan:</strong> Pengembangan realitas virtual dan tertambah berbasis peramban menggunakan WebXR Device API dan WebXR Augmented Reality Module, termasuk fondasi WebGL 2.0, shader GLSL ES 3.00 dan PBR, arsitektur WebGPU dan WGSL, komputasi GPU, standar aset glTF 2.0 (Draco dan KTX2), kerangka Three.js, Babylon.js, A-Frame, komponen model-viewer lintas platform (AR Quick Look dan Scene Viewer), WebXR Layers, optimasi anggaran bingkai dan memori GPU, e-commerce 3D, serta aplikasi WebXR industri. TIDAK membahas detail perangkat keras VR native, optik headset, dan cybersickness tingkat lanjut (dibahas di Buku 33), TIDAK membahas algoritma SLAM internal dan deteksi bidang ponsel native ARCore/ARKit (dibahas di Buku 34), TIDAK mengulas studi kasus domain luas medis atau pendidikan non-web (dibahas di Buku 36), dan TIDAK membahas Metaverse atau aset kripto/NFT (dibahas di Buku 37).</p>

<details open><summary><h2>Bab 1: Peta Ekosistem WebXR dan Arsitektur Peramban Imersif</h2></summary>
<p><strong>Catatan:</strong> Membahas evolusi WebVR ke WebXR, arsitektur proses peramban, dan peran lapisan runtime XR.</p>
<details open><summary><h3>A. Evolusi dari WebVR menuju Standar WebXR Device API</h3></summary>
<p><em>Menjelaskan alasan transisi dari API VR khusus ke API gabungan VR dan AR berbasis W3C.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami sejarah konsolidasi standar web imersif dan posisi WebXR terhadap perangkat keras modern (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Transisi dari WebVR 1.1 ke WebXR Device API; penyatuan mode inline, immersive-vr, dan immersive-ar; pemisahan modul inti dan modul tambahan seperti hit-test dan hand-input; dukungan lintas peramban Chromium, Firefox, dan Safari.</p>
<h4>Definisi &amp; notasi</h4>
<p>WebXR Device API adalah antarmuka JavaScript standar yang menyediakan akses sensor pose, layar stereoskopis, dan pengendali spasial melalui objek navigator.xr.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur dukungan dasar mengikuti evaluasi kapasitas perangkat: dukungan = navigator.xr.isSessionSupported(mode), dengan mode berupa 'inline', 'immersive-vr', atau 'immersive-ar'.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah tim mengukur latensi transisi halaman katalog ke sesi VR pada 4 perangkat: WebVR lawas memerlukan rata-rata 420 ms dengan 3 cabang kode khusus, sedangkan WebXR unified membutuhkan 290 ms dengan 1 basis kode, menghemat 130 ms atau 31,0%. Latihan: Hitung persentase penghematan waktu inisialisasi jika waktu muat WebVR adalah 500 ms dan WebXR adalah 325 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi driver headset native berbasis OpenXR yang telah dibahas pada Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi Bab 2 tentang siklus hidup sesi dan Bab 5 tentang modul AR.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan browser seluler tanpa dukungan WebXR native otomatis memiliki fitur immersive-ar tanpa memeriksa isSessionSupported.</p>
</details>
<details open><summary><h3>B. Lapisan Arsitektur Peramban, Compositor, dan Runtime XR</h3></summary>
<p><em>Memetakan perjalanan perintah rendering dari thread JavaScript ke layar headset atau ponsel.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan peran thread utama, WebGL/WebGPU command buffer, compositor peramban, dan runtime OS (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan thread JavaScript dengan proses GPU terisolasi; peran XR Compositor dalam menggabungkan lapisan web dan lingkungan nyata; jembatan OpenXR/ARCore/ARKit di sisi sistem operasi; pengelolaan sinkronisasi V-Sync.</p>
<h4>Definisi &amp; notasi</h4>
<p>XR Compositor adalah subsistem peramban yang menerima tekstur hasil rendering aplikasi dan menggabungkannya dengan distorsi lensa atau umpan kamera sebelum tampil di layar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total waktu bingkai (ms) = waktu_JS + waktu_submit_GPU + waktu_komposit. Agar mulus pada 90 Hz, total wajib tidak melampaui 1.000 / 90 = 11,11 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aplikasi WebXR 72 Hz (anggaran 13,89 ms), waktu_JS tercatat 3,2 ms, waktu_submit_GPU 6,8 ms, dan waktu_komposit 2,1 ms. Total waktu adalah 12,1 ms sehingga tersisa ruang aman 1,79 ms. Latihan: Tentukan sisa anggaran bingkai pada laju 90 Hz jika waktu_JS 2,8 ms, waktu_submit_GPU 5,4 ms, dan waktu_komposit 1,9 ms.</p>
<h4>Batas Cakupan</h4>
<p>Rincian optik Fresnel dan reprojection asynchronous native tidak dibahas ulang di sini.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan Bab 15 tentang lapisan komposisi dan optimasi anggaran bingkai.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur hanya durasi fungsi requestAnimationFrame tanpa menghitung biaya waktu_komposit di sisi runtime.</p>
</details>
<details open><summary><h3>C. Perbandingan Kemampuan Inline, Immersive-VR, dan Immersive-AR</h3></summary>
<p><em>Mengklasifikasikan tiga mode sesi utama WebXR berdasarkan isolasi layar dan pelacakan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih mode sesi paling tepat sesuai konteks aplikasi katalog 3D, tur virtual, atau pratinjau ruang (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Mode inline yang berjalan di dalam kanvas halaman biasa tanpa izin tambahan; mode immersive-vr dengan latar belakang buram (opaque); mode immersive-ar dengan pencampuran alpha-blend atau additive.</p>
<h4>Definisi &amp; notasi</h4>
<p>XREnvironmentBlendMode bernilai opaque untuk VR tertutup, alpha-blend untuk AR passthrough video, dan additive untuk layar optik transparan seperti kacamata AR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konsumsi piksel stereoskopis = 2 x lebar_mata x tinggi_mata x laju_bingkai. Mode inline monokular hanya memakai 1 x lebar_kanvas x tinggi_kanvas x laju_bingkai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Headset dengan resolusi 1.832 x 1.920 piksel per mata pada 72 Hz memproses 2 x 1.832 x 1.920 x 72 = 506.511.360 piksel/detik (506,5 megapiksel/detik). Bandingkan dengan inline 1.280 x 720 pada 60 Hz sebesar 55.296.000 piksel/detik. Latihan: Hitung megapiksel/detik untuk mode immersive-vr 1.440 x 1.600 per mata pada 90 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas perbandingan komersial spesifikasi headset di luar parameter tampilan WebXR.</p>
<h4>Keterkaitan</h4>
<p>Mendasari Bab 5 untuk blending AR dan Bab 17 untuk transisi e-commerce 3D.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa mode immersive-ar pada headset VR opaque tanpa menyediakan fallback ke inline atau immersive-vr.</p>
</details>
<details open><summary><h3>D. Matriks Kompatibilitas Peramban dan Strategi Fallback Progresif</h3></summary>
<p><em>Menyusun strategi deteksi fitur agar aplikasi tetap berguna di desktop, Android, dan iOS.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang pola progressive enhancement untuk menjangkau perangkat tanpa dukungan WebXR penuh (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Deteksi navigator.xr sebelum menampilkan tombol Masuk XR; perbedaan dukungan antara Chrome Android (WebXR AR penuh) dan Safari iOS (AR Quick Look berbasis USDZ); fallback kontrol orbit 2D pada desktop.</p>
<h4>Definisi &amp; notasi</h4>
<p>Progressive enhancement adalah pendekatan perancangan antarmuka yang menjamin fungsi dasar tetap berjalan di semua peramban sambil mengaktifkan fitur imersif saat perangkat mendukung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan efektif pengguna = P(WebXR_langsung) + P(fallback_AR_native) + P(viewer_3D_inline). Jumlah ketiga segmen harus mendekati 100% pengunjung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 10.000 pengunjung e-commerce, 42% memakai Android Chrome (WebXR), 31% memakai iOS Safari (AR Quick Look), dan 27% memakai desktop (viewer 3D inline). Tanpa fallback, 58% pengunjung (5.800 orang) gagal melihat produk. Dengan fallback lengkap, cakupan mencapai 100% (10.000 orang). Latihan: Jika trafik terdiri dari 35% WebXR, 40% iOS Safari, dan 25% desktop, berapa jumlah pengguna dari 8.000 kunjungan yang tertahan jika hanya mendukung WebXR?</p>
<h4>Batas Cakupan</h4>
<p>Detail pembuatan berkas USDZ native Apple tidak dibahas mendalam; cukup antarmuka ekspornya.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan Bab 14 tentang model-viewer dan Quick Look.</p>
<h4>Kesalahan umum</h4>
<p>Menyembunyikan pratinjau 3D sama sekali ketika navigator.xr bernilai undefined.</p>
</details>
<details open><summary><h3>E. Standar Pendamping: WebXR Modules, glTF 2.0, dan WebGPU</h3></summary>
<p><em>Memetakan bagaimana berbagai spesifikasi W3C dan Khronos saling melengkapi di ekosistem web 3D.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami pembagian tugas antara API pelacakan (WebXR), API grafika (WebGL/WebGPU), dan format aset (glTF 2.0) (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Hubungan modular WebXR Core dengan WebXR AR Module, Hit-Test, Anchors, Hand Input, dan Layers; peran glTF 2.0 (ISO/IEC 12113:2022) sebagai format aset runtime; posisi WebGPU menggantikan keterbatasan WebGL.</p>
<h4>Definisi &amp; notasi</h4>
<p>glTF 2.0 adalah format publikasi aset 3D berbasis JSON dan biner (.glb) yang dirancang untuk ukuran muat kecil dan decoding cepat langsung ke buffer GPU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran paket total = ukuran_js_engine + ukuran_glb_terkompresi + ukuran_tekstur_ktx2. Penghematan relatif = (ukuran_awal - ukuran_akhir) / ukuran_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah paket adegan awalnya berisi OBJ 18,4 MB dan PNG 24,0 MB (total 42,4 MB). Setelah konversi ke glTF 2.0 dengan Draco dan KTX2, ukuran turun menjadi 2,1 MB geometri dan 3,5 MB tekstur (total 5,6 MB), menghemat 86,8%. Latihan: Hitung persentase penghematan jika model FBX 25,0 MB dan tekstur 15,0 MB dioptimalkan menjadi total 4,8 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan artistik di Blender secara rinci, melainkan kontrak ekspor ke web.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 1 dengan Bab 6, Bab 8, dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim berkas OBJ atau FBX mentah langsung ke klien produksi WebXR tanpa konversi ke glTF 2.0.</p>
</details>
</details>

<details open><summary><h2>Bab 2: Inisialisasi Sesi WebXR Device API dan Keamanan Konteks</h2></summary>
<p><strong>Catatan:</strong> Menguraikan persyaratan HTTPS, gestur aktivasi pengguna, negosiasi fitur, dan penanganan akhir sesi.</p>
<details open><summary><h3>A. Persyaratan Secure Context, HTTPS, dan Kebijakan Izin</h3></summary>
<p><em>Menjelaskan mengapa peramban mengunci sensor spasial hanya pada asal yang aman.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme keamanan origin dan izin Permissions Policy untuk WebXR di situs produksi maupun iframe (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Kewajiban HTTPS (atau localhost saat pengembangan); header Permissions-Policy xr-spatial-tracking; delegasi izin pada elemen iframe dengan atribut allow; isolasi lintas asal (cross-origin).</p>
<h4>Definisi &amp; notasi</h4>
<p>Secure Context adalah lingkungan peramban yang memuat halaman melalui HTTPS atau localhost sehingga diizinkan mengakses sensor sensitif seperti kamera dan pelacak pose.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat akses API = (isSecureContext == true) AND (permissionsPolicy.allows('xr-spatial-tracking') == true).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam uji coba staging pada 120 sesi, 18 sesi gagal karena iframe tidak menyertakan allow='xr-spatial-tracking' (15,0%), dan 6 sesi gagal karena diakses lewat HTTP IP LAN (5,0%). Tingkat kegagalan akibat konfigurasi keamanan mencapai 20,0%. Latihan: Jika 250 sesi uji mencatat 35 kegagalan akibat iframe tanpa atribut allow, berapa persen kegagalan tersebut?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas konfigurasi sertifikat TLS tingkat server web secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi seluruh bab implementasi API mulai Bab 2.B hingga Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menyematkan demo WebXR dalam iframe pihak ketiga tanpa mendeklarasikan allow='xr-spatial-tracking'.</p>
</details>
<details open><summary><h3>B. Transient User Activation dan Alur Permintaan Sesi</h3></summary>
<p><em>Merancang alur tombol masuk XR yang mematuhi kebijakan aktivasi peramban.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani navigator.xr.requestSession secara benar tanpa ditolak oleh SecurityError (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Alasan larangan auto-enter ke mode immersive saat halaman dimuat; jendela waktu transient activation dari event klik atau sentuh; pola UI tombol yang berubah status berdasarkan ketersediaan sesi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Transient User Activation adalah status sementara pada jendela peramban yang menandakan pengguna baru saja berinteraksi langsung melalui klik, ketukan, atau tombol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu jeda aman pemanggilan requestSession = t_panggil - t_klik, yang umumnya wajib berada di bawah ambang kedaluwarsa aktivasi peramban (sekitar 5.000 ms).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika halaman menunggu pengunduhan model 3D sebesar 4,2 MB melalui jaringan 5 Mbps (waktu unduh ~6,72 detik) sebelum memanggil requestSession, aktivasi pengguna kedaluwarsa pada detik ke-5. Solusinya adalah meminta sesi terlebih dahulu baru memuat model. Latihan: Pada koneksi 8 Mbps, berapa detik waktu unduh berkas 6,0 MB (48 megabit) dan apakah aman dipanggil sebelum requestSession?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain antarmuka tombol CSS secara estetis.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan Bab 14 tentang interaksi klik pada komponen model-viewer.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan pemanggilan async fetch() berdurasi panjang di antara event klik dan requestSession.</p>
</details>
<details open><summary><h3>C. Negosiasi requiredFeatures dan optionalFeatures pada requestSession</h3></summary>
<p><em>Memilah fitur wajib agar aplikasi tidak gagal total di perangkat kelas menengah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun descriptor fitur sesi yang tangguh terhadap variasi kemampuan perangkat (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan kegagalan keras requiredFeatures dengan degradasi halus optionalFeatures; daftar fitur umum seperti local-floor, bounded-floor, hit-test, dom-overlay, dan hand-tracking; inspeksi enabledFeatures sesudah sesi aktif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Feature Descriptor adalah larik string pada opsi requestSession yang meminta izin akses modul WebXR tertentu secara wajib maupun opsional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Probabilitas keberhasilan sesi = produk peluang dukungan tiap fitur di requiredFeatures. Memindahkan fitur non-kritis ke optionalFeatures menaikkan tingkat keberhasilan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika fitur local-floor didukung 95% perangkat dan hand-tracking hanya 40%, menaruh keduanya di requiredFeatures menghasilkan tingkat keberhasilan 0,95 x 0,40 = 38,0%. Memindahkan hand-tracking ke optionalFeatures mengembalikan keberhasilan ke 95,0%. Latihan: Hitung peluang keberhasilan jika requiredFeatures memuat 3 fitur independen dengan dukungan 90%, 85%, dan 50%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas izin khusus modul eksperimental di luar spesifikasi W3C stabil.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan Bab 4 (hand-input) dan Bab 5 (hit-test, anchors).</p>
<h4>Kesalahan umum</h4>
<p>Menaruh fitur tambahan seperti dom-overlay atau light-estimation di dalam requiredFeatures.</p>
</details>
<details open><summary><h3>D. Siklus Hidup XRSession, VisibilityState, dan Event 'end'</h3></summary>
<p><em>Mengelola perubahan status sesi saat pengguna menekan tombol sistem atau melepas headset.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani transisi visible, visible-blurred, hidden, serta pembersihan memori saat event end terjadi (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan state visible dan visible-blurred (misalnya saat dialog sistem muncul); penghentian loop animasi ketika sesi berstatus hidden; pelepasan buffer WebGL dan pendengar event saat sesi berakhir.</p>
<h4>Definisi &amp; notasi</h4>
<p>visibilityState adalah properti XRSession yang menginformasikan apakah konten aplikasi sedang terlihat penuh, buram oleh UI sistem, atau disembunyikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan daya GPU saat pause = (daya_aktif - daya_idle) x durasi_hidden / 3.600 (Wh).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat pengguna membuka menu sistem selama 120 detik, menghentikan rendering memangkas daya GPU ponsel dari 3,6 W ke 0,4 W, menghemat (3,6 - 0,4) x 120 / 3.600 = 0,1067 Wh. Latihan: Berapa Wh daya yang dihemat jika rendering dijeda selama 180 detik dengan penurunan daya dari 4,0 W ke 0,5 W?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen termal tingkat kernel OS.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan Bab 16 tentang pembersihan memori GPU dan Bab 19 tentang pengujian stabilitas.</p>
<h4>Kesalahan umum</h4>
<p>Melanjutkan rendering penuh ketika visibilityState bernilai hidden sehingga memicu panas berlebih dan menguras baterai.</p>
</details>
<details open><summary><h3>E. Penanganan Context Lost, Pemulihan Error, dan Telemetri Sesi</h3></summary>
<p><em>Membangun mekanisme pemulihan elegan saat driver GPU mereset konteks grafis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendeteksi webglcontextlost dan memulihkan sesi tanpa membekukan layar pengguna (Matsuda &amp; Lea, 2013).</p>
<h4>Poin bahasan</h4>
<p>Event webglcontextlost dan webglcontextrestored; pemanggilan event.preventDefault() agar pemulihan diizinkan; pola pencatatan kode error seperti NotSupportedError, SecurityError, dan InvalidStateError; telemetri anonim.</p>
<h4>Definisi &amp; notasi</h4>
<p>Context Lost adalah kondisi ketika driver GPU menghentikan konteks WebGL karena kehabisan memori atau reset sistem sehingga semua tekstur dan shader harus dibuat ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kegagalan sesi = jumlah_sesi_gagal / total_percobaan_sesi x 100%. Target produksi sehat berada di bawah 2,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Selama 1 minggu tercatat 4.000 percobaan masuk XR, dengan 32 error NotSupportedError, 14 SecurityError, dan 10 webglcontextlost. Total kegagalan adalah 56 atau 1,40%. Latihan: Hitung persentase kegagalan jika dari 2.500 percobaan terdapat 25 NotSupportedError, 15 SecurityError, dan 20 context lost.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas platform analitik berbayar tertentu.</p>
<h4>Keterkaitan</h4>
<p>Terhubung ke Bab 19 tentang pemantauan dan diagnostik WebXR.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memanggil event.preventDefault() pada listener webglcontextlost sehingga browser tidak pernah memicu pemulihan konteks.</p>
</details>
</details>

<details open><summary><h2>Bab 3: Ruang Referensi, Pelacakan Pose, dan Matriks Transformasi XR</h2></summary>
<p><strong>Catatan:</strong> Membedah sistem koordinat 6DoF, jenis XRReferenceSpace, quaternion, dan transformasi rigid.</p>
<details open><summary><h3>A. Hierarki Ruang Referensi: viewer, local, local-floor, dan bounded-floor</h3></summary>
<p><em>Menentukan titik asal koordinat dunia virtual sesuai kebutuhan VR duduk, berdiri, atau skala ruangan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih XRReferenceSpace yang tepat agar posisi mata dan lantai virtual sesuai dunia nyata (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Sistem koordinat tangan kanan (+Y atas, -Z depan, +X kanan) dalam satuan meter; perbedaan viewer (3DoF/kepala), local (asal mata), local-floor (asal lantai), bounded-floor (batas ruangan poligon), dan unbounded.</p>
<h4>Definisi &amp; notasi</h4>
<p>XRReferenceSpace adalah kerangka koordinat dunia yang relatif terhadap titik asal tertentu dengan orientasi tetap saat sesi dimulai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketinggian kamera dalam mode local-floor = h_mata_pengguna (meter); pada mode local, tinggi lantai virtual biasanya digeser sebesar -h_fallback (misalnya -1,6 m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada mode local-floor, sensor melaporkan posisi mata pada (0,25 m; 1,68 m; -0,40 m). Jika pengguna membungkuk sehingga mata turun 0,52 m, koordinat Y baru adalah 1,16 m di atas lantai. Latihan: Tentukan koordinat Y mata jika posisi awal 1,72 m dan pengguna naik ke panggung virtual setinggi 0,45 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma SLAM internal perangkat yang menghasilkan pose lantai (dibahas di Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Mendasari Bab 5 tentang penempatan anchor AR di lantai.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ruang referensi local namun menganggap Y=0 sebagai permukaan lantai.</p>
</details>
<details open><summary><h3>B. Representasi XRRigidTransform: Vektor Posisi dan Quaternion</h3></summary>
<p><em>Menghindari gimbal lock dalam komputasi orientasi kepala dan pengendali 3D.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonversi dan mengalikan transformasi rigid memakai posisi 3D dan quaternion satuan (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Komponen position (x, y, z, w=1) dan orientation quaternion (x, y, z, w); normalisasi quaternion agar panjang vektor bernilai 1; akses matriks kolom-mayor 4x4 melalui transform.matrix; inverse transform.</p>
<h4>Definisi &amp; notasi</h4>
<p>Quaternion satuan q = (x, y, z, w) memenuhi x^2 + y^2 + z^2 + w^2 = 1 dan merepresentasikan rotasi 3D sebesar sudut theta terhadap sumbu unit u.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk rotasi sudut theta terhadap sumbu Y: q = (0, sin(theta/2), 0, cos(theta/2)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk memutar objek 90 derajat (pi/2 rad) terhadap sumbu Y, theta/2 = 45 derajat. Maka sin(45) = 0,7071 dan cos(45) = 0,7071, menghasilkan quaternion (0; 0,7071; 0; 0,7071) dengan norma 0,7071^2 + 0,7071^2 = 1,0000. Latihan: Hitung komponen quaternion untuk rotasi 60 derajat terhadap sumbu Y.</p>
<h4>Batas Cakupan</h4>
<p>Penurunan aljabar Clifford dan Hamilton lengkap tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada Bab 4 (orientasi pointer) dan Bab 11 (sinkronisasi objek Three.js).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan sudut Euler secara langsung dari sensor orientasi sehingga memicu gimbal lock saat pitch mendekati +-90 derajat.</p>
</details>
<details open><summary><h3>C. Loop Bingkai requestAnimationFrame dan Pengambilan XRViewerPose</h3></summary>
<p><em>Mengsinkronkan pembacaan pose dengan prediksi waktu tampil compositor.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan XRFrame loop yang akurat tanpa menggunakan window.requestAnimationFrame standar (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan session.requestAnimationFrame dengan window.requestAnimationFrame; pengambilan pose menggunakan frame.getViewerPose(refSpace); penanganan nilai null saat pelacakan hilang sementara; perulangan views.</p>
<h4>Definisi &amp; notasi</h4>
<p>XRViewerPose adalah struktur data pose yang menyimpan posisi kepala beserta daftar XRView (satu untuk mata kiri dan satu untuk mata kanan pada mode stereoskopis).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap view i dalam pose.views, matriks pandang adalah V_i = inverse(view.transform.matrix) dan matriks proyeksi adalah P_i = view.projectionMatrix.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua mata dengan jarak antar-pupil (IPD) 64 mm (0,064 m) menghasilkan posisi lokal mata kiri x = -0,032 m dan mata kanan x = +0,032 m. Pergeseran horizontal ini menciptakan paralaks stereoskopis. Latihan: Tentukan koordinat X lokal kedua mata bagi pengguna dengan IPD 68 mm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mekanisme eye-tracking fungsional untuk foveated rendering native.</p>
<h4>Keterkaitan</h4>
<p>Menjadi inti loop rendering pada Bab 6 (WebGL) dan Bab 11 (Three.js).</p>
<h4>Kesalahan umum</h4>
<p>Memakai window.requestAnimationFrame yang tidak tersinkronisasi dengan laju segar headset.</p>
</details>
<details open><summary><h3>D. Offset Ruang Referensi dan Mekanisme Teleportasi Spasial</h3></summary>
<p><em>Memindahkan posisi virtual pengguna secara nyaman tanpa memicu mabuk gerak.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan getOffsetReferenceSpace untuk pergerakan snap-turn dan teleportasi (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan referenceSpace.getOffsetReferenceSpace(offsetTransform); perbedaan rotasi instan (snap-turn) dengan rotasi kontinu; arah balik inverse transform saat menggeser asal ruang referensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>getOffsetReferenceSpace menghasilkan ruang referensi turunan baru dengan transformasi relatif terhadap ruang induk tanpa mengubah data pelacakan fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menggeser pengguna sejauh vektor t = (dx, 0, dz), offset ruang referensi yang diterapkan pada XRReferenceSpace adalah inverse(t) = (-dx, 0, -dz).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengguna berdiri di posisi fisik lokal (0,4; 1,6; -0,2) dan melakukan teleportasi sejauh +3,0 m di sumbu X dan -4,5 m di sumbu Z. Offset ruang referensi baru bernilai (-3,0; 0; 4,5) sehingga posisi dunia efektif pengguna menjadi (3,4; 1,6; -4,7). Latihan: Hitung offset ruang referensi baru jika pengguna ingin berpindah dari (0, 0, 0) ke (2,5; 0; -6,0).</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi psikofisika cybersickness akibat vestibulo-ocular conflict dibahas lebih dalam di Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar interaksi navigasi lantai pada Bab 12 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan translasi positif ke getOffsetReferenceSpace sehingga dunia tampak bergerak ke arah yang berlawanan dari niat pengguna.</p>
</details>
<details open><summary><h3>E. Reset Pelacakan dan Pemulihan Event 'reset'</h3></summary>
<p><em>Menangani peristiwa ketika perangkat mereset titik asal koordinat dunia.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merespons XRReferenceSpaceEvent 'reset' agar objek virtual tetap berada pada lokasi logis (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penyebab event reset seperti re-center headset atau kehilangan fitur visual; membaca properti transform pada event reset; memperbarui offset ruang referensi atau anchor terkait.</p>
<h4>Definisi &amp; notasi</h4>
<p>Event reset dipicu oleh runtime XR ketika hubungan antara titik asal ruang referensi dan lingkungan fisik mengalami lonjakan diskontinu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pergeseran diskret = jarak Euclidean antara posisi sebelum dan sesudah reset: d = sqrt((x2-x1)^2 + (y2-y1)^2 + (z2-z1)^2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum reset, meja virtual berada pada jarak 1,20 m; pasca reset, koordinatnya melompat dari (0,0; 0,0; -1,20) ke (0,15; 0,0; -0,95). Jarak lonjakan adalah sqrt(0,15^2 + 0,25^2) = 0,292 m (29,2 cm). Latihan: Hitung jarak lonjakan jika koordinat berubah dari (1,0; 0,0; -2,0) ke (1,3; 0,4; -2,0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas filter Kalman internal sensor IMU.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan persistensi posisi di Bab 5 (Anchors).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan listener event reset sehingga tombol UI atau produk AR tiba-tiba melayang menjauh dari jangkauan pengguna.</p>
</details>
</details>

<details open><summary><h2>Bab 4: Masukan Pengendali, Pelacakan Tangan, dan Interaksi Raycast</h2></summary>
<p><strong>Catatan:</strong> Menguraikan input sources WebXR, gamepad mapping, raycasting 3D, dan hand tracking 25 sendi.</p>
<details open><summary><h3>A. Model XRInputSource: targetRaySpace, gripSpace, dan targetRayMode</h3></summary>
<p><em>Membedakan asal sinar penunjuk dari pusat genggaman pengendali fisik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memanfaatkan targetRaySpace untuk memilih objek dan gripSpace untuk merender model 3D pengendali (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Tiga mode targetRayMode utama: tracked-pointer, gaze, dan screen; perbedaan pose targetRaySpace dan gripSpace; properti handedness (left, right, none); event selectstart, selectend, dan select.</p>
<h4>Definisi &amp; notasi</h4>
<p>XRInputSource mewakili sumber interaksi seperti pengendali VR genggam, ketukan layar ponsel AR, atau pandangan kepala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sinar interaksi parametrik pada ruang dunia: p(t) = o + t x d, dengan o adalah posisi targetRaySpace, d adalah vektor arah -Z lokal yang ditransformasikan, dan t &ge; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sinar berasal dari o = (0,2; 1,3; -0,1) dengan arah satuan d = (0; 0; -1). Objek panel berjarak tepat pada bidang z = -2,6 m, sehingga t = (-2,6 - (-0,1)) / (-1) = 2,5 m. Latihan: Tentukan nilai parameter t bila asal sinar di z = -0,2 m, arah d = (0; 0; -1), dan panel berada pada z = -3,4 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rancangan mekanis tombol pengendali headset tertentu.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada seluruh modul interaksi di Bab 11 (Three.js) dan Bab 12 (Babylon.js).</p>
<h4>Kesalahan umum</h4>
<p>Menempelkan sinar raycast ke gripSpace sehingga arah penunjukan meleset dari sudut ergonomis pergelangan tangan.</p>
</details>
<details open><summary><h3>B. Pemetaan Gamepad Standard xr-standard dan Event Masukan</h3></summary>
<p><em>Membaca tombol pemicu, grip, joystick analog, dan umpan balik getaran.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengakses inputSource.gamepad secara aman untuk navigasi dan manipulasi objek (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Indeks tombol profil xr-standard (0=trigger, 1=squeeze, 3=thumbstick); nilai analog buttons[i].value (0 sampai 1); sumbu axes[2] dan axes[3] untuk pergerakan thumbstick; deadzone untuk mencegah drift.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deadzone adalah ambang batas magnitudo di sekitar titik nol joystick yang nilainya dipaksa menjadi 0 untuk mengabaikan derau mekanis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi normalisasi deadzone r_out = 0 jika |r| &lt; d, selain itu r_out = sign(r) x (|r| - d) / (1 - d).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan deadzone d = 0,15, pembacaan thumbstick mentah r = 0,49 menghasilkan keluaran (0,49 - 0,15) / (1 - 0,15) = 0,34 / 0,85 = 0,40. Jika r = 0,10, keluaran dipaksa menjadi 0. Latihan: Hitung nilai keluaran untuk r = -0,575 dengan deadzone d = 0,15.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas protokol Bluetooth HID pengendali di luar API WebXR.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi navigasi offset pada Bab 3.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan indeks tombol selalu seragam tanpa memeriksa inputSource.gamepad.mapping.</p>
</details>
<details open><summary><h3>C. Interaksi Layar Sentuh dan Transient Input pada AR Seluler</h3></summary>
<p><em>Menangani ketukan layar ponsel untuk memanipulasi objek AR dengan nyaman.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memproses inputSource sementara (transient) dengan targetRayMode 'screen' pada aplikasi AR seluler (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Sifat sementara input screen yang hanya muncul selama jari menyentuh layar; event inputsourceschange; penerjemahan koordinat layar ke sinar dunia; gestur cubit dan putar dengan dua jari.</p>
<h4>Definisi &amp; notasi</h4>
<p>Transient Input Source adalah XRInputSource yang diciptakan saat ketukan dimulai dan langsung dihapus ketika jari dilepas dari layar sentuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasi koordinat perangkat (NDC) dari klik piksel (px, py) pada layar (W, H): x_ndc = 2 x px / W - 1, y_ndc = 1 - 2 x py / H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada layar ponsel 1.080 x 2.400 piksel, ketukan pada (540; 600) menghasilkan x_ndc = 2(540)/1.080 - 1 = 0,00 dan y_ndc = 1 - 2(600)/2.400 = +0,50. Latihan: Hitung nilai (x_ndc, y_ndc) untuk ketukan di (270; 1.800) pada layar 1.080 x 2.400 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengolahan gestur sentuh kompleks CSS di luar kanvas WebXR.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung ke Bab 5 tentang hit-test berbasis ketukan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan referensi object transient XRInputSource di dalam larik global setelah event selectend selesai.</p>
</details>
<details open><summary><h3>D. Modul WebXR Hand Input dan Anatomi 25 Sendi Tangan</h3></summary>
<p><em>Menggunakan pelacakan tangan tanpa pengendali untuk interaksi alami seperti mencubit.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami struktur 25 sendi (XRHand) dan cara menghitung gestur cubit (pinch) secara numerik (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Daftar 25 sendi mulai wrist hingga thumb-tip dan pinky-finger-tip; pemanggilan frame.getJointPose(joint, refSpace); pembacaan radius sendi untuk fisika sentuh; deteksi jarak ujung jempol dan telunjuk.</p>
<h4>Definisi &amp; notasi</h4>
<p>XRHand adalah objek pemetaan yang menyimpan referensi 25 titik sendi pada satu tangan untuk pelacakan artikulasi real-time.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jarak cubit d_pinch = ||p_thumb_tip - p_index_tip||. Gestur cubit aktif ketika d_pinch &lt; tau_masuk (misalnya 0,018 m) dan lepas ketika d_pinch &gt; tau_keluar (0,028 m) menggunakan histeresis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ujung jempol berada di (0,10; 1,20; -0,35) m dan telunjuk di (0,11; 1,21; -0,34) m. Jarak Euclidean = sqrt(0,01^2 + 0,01^2 + 0,01^2) = 0,0173 m (17,3 mm), memicu status cubit karena di bawah 18 mm. Latihan: Hitung jarak cubit jika kedua ujung jari terpaut delta (0,012; 0,016; 0,000) m dan tentukan apakah status cubit aktif.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma jaringan saraf pendeteksi tangan internal headset.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan ergonomi aplikasi pelatihan industri pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu ambang jarak tunggal tanpa histeresis sehingga event cubit bergetar cepat (chattering).</p>
</details>
<details open><summary><h3>E. Haptik, Umpan Balik Multisensori, dan Aksesibilitas Interaksi</h3></summary>
<p><em>Menambahkan konfirmasi getaran dan isyarat visual-audio saat raycast menyentuh objek.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memicu actuator.pulse() serta merancang feedback visual/audio saat tombol virtual aktif (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>API hapticActuators[0].pulse(intensity, durationMs); pembatasan durasi getaran singkat (15–40 ms) agar hemat daya; perubahan warna kursor reticle saat hover; dukungan navigasi alternatif bagi pengguna non-controller.</p>
<h4>Definisi &amp; notasi</h4>
<p>Umpan balik multisensori adalah kombinasi isyarat visual, auditori, dan haptik yang mengonfirmasi keberhasilan aksi pengguna dalam ruang tanpa hambatan fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Energi relatif getaran per sesi ≈ frekuensi_klik x (intensitas x durasi_ms).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika aplikasi memberikan getaran 0,6 intensitas selama 25 ms sebanyak 80 klik dalam satu sesi, indeks beban haptik adalah 80 x 0,6 x 25 = 1.200 unit-ms. Memendekkan durasi ke 15 ms menurunkannya ke 720 unit-ms (hemat 40,0%). Latihan: Hitung penghematan indeks haptik jika intensitas diturunkan dari 0,8 ke 0,5 pada 50 klik berdurasi 20 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat sarung tangan haptik khusus.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 19 tentang standar aksesibilitas WebXR.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan pulsa haptik terus-menerus di setiap frame saat raycast melayang di atas tombol (hover) daripada hanya saat transisi masuk.</p>
</details>
</details>

<details open><summary><h2>Bab 5: Modul AR WebXR: Hit-Test, Anchor, dan Pencampuran Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Membedah kemampuan penempatan objek virtual stabil di dunia nyata menggunakan WebXR AR Module.</p>
<details open><summary><h3>A. Konfigurasi immersive-ar dan Pencampuran Lingkungan Transparan</h3></summary>
<p><em>Memastikan kanvas transparan menyatu rapi di atas umpan kamera dunia nyata.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami perilaku alpha-blend dan additive compositor pada sesi immersive-ar (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Pengaturan alpha: true pada konteks WebGL/WebGPU; pembersihan buffer warna dengan nilai alfa 0,0; perbedaan alpha-blend pada ponsel passthrough dengan additive pada kacamata optik; penghapusan skybox buram.</p>
<h4>Definisi &amp; notasi</h4>
<p>alpha-blend compositor menggabungkan piksel virtual ke atas latar kamera nyata dengan rumus C_akhir = alpha x C_virtual + (1 - alpha) x C_kamera.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pencampuran additive pada kacamata tembus pandang, C_akhir = C_virtual + C_kamera sehingga warna hitam murni (0, 0, 0) tampak sepenuhnya transparan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ponsel alpha-blend dengan piksel meja virtual C_virtual = (0,8; 0,4; 0,2) dan alpha = 0,75 di atas lantai kamera (0,4; 0,4; 0,4), nilai akhir kanal merah adalah 0,75(0,8) + 0,25(0,4) = 0,70. Latihan: Hitung nilai akhir ketiga kanal RGB jika C_virtual = (0,6; 0,2; 0,0), alpha = 0,50, dan C_kamera = (0,2; 0,6; 0,8).</p>
<h4>Batas Cakupan</h4>
<p>Akses langsung piksel kamera mentah (raw camera access) dibahas secara terbatas demi privasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat tampilan realistis untuk e-commerce 3D di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan clearColor dengan alfa 1,0 sehingga layar AR tertutup warna hitam atau abu-abu pekat.</p>
</details>
<details open><summary><h3>B. Hit-Test API: Penempatan Objek di Permukaan Nyata</h3></summary>
<p><em>Memproyeksikan sinar penunjuk ke geometri bidang hasil estimasi sensor perangkat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuat XRHitTestSource dan menampilkan indikator penempatan (reticle) real-time (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Permintaan requestHitTestSource untuk penempatan berbasis kamera/viewer dan requestHitTestSourceForTransientInput untuk ketukan layar; pembacaan frame.getHitTestResults(source); orientasi reticle sejajar normal bidang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hit-Test adalah kueri geometris yang mengembalikan daftar titik potong antara sinar virtual dengan representasi permukaan dunia nyata yang dikenali sistem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normal bidang n dihitung dari sumbu +Y lokal matriks pose hasil hit-test. Sudut kemiringan terhadap gravitasi = arccos(n_y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hasil hit-test menghasilkan komponen normal n_y = 0,985. Sudut kemiringan permukaan adalah arccos(0,985) = 9,94 derajat, yang masih tergolong bidang datar layak untuk furnitur. Jika n_y = 0,12, kemiringannya 83,1 derajat (dinding vertikal). Latihan: Hitung sudut kemiringan bidang jika n_y = 0,866 dan tentukan apakah tergolong lantai datar atau dinding.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma estimasi bidang berbasis feature points internal ARCore/ARKit (Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Menjadi inti alur interaksi AR pada Bab 14 (model-viewer) dan Bab 17 (pratinjau produk).</p>
<h4>Kesalahan umum</h4>
<p>Tidak memanggil hitTestSource.cancel() saat objek selesai diletakkan sehingga kueri raycast terus membebani CPU tiap bingkai.</p>
</details>
<details open><summary><h3>C. WebXR Anchors untuk Stabilitas Posisi Jangka Panjang</h3></summary>
<p><em>Menjaga objek tetap menempel di meja meski estimasi ruang perangkat berubah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuat XRAnchor dari hasil hit-test maupun pose ruang referensi (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan menaruh objek di koordinat ruang statis versus mengikatkannya ke XRAnchor; pembuatan anchor via hitResult.createAnchor() atau frame.createAnchor(); pembacaan frame.getAnchorPose(); pembersihan dengan anchor.delete().</p>
<h4>Definisi &amp; notasi</h4>
<p>XRAnchor adalah titik acuan terkelola yang posisinya terus diperbarui secara otomatis oleh sistem pelacakan seiring meningkatnya akurasi peta lingkungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat geser (drift) tanpa anchor tumbuh rata-rata e(t) ≈ k x t, sedangkan anchor meredam lonjakan peta saat relokalisasi terjadi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam uji berjalan 5 meter lalu kembali ke meja, objek statis bergeser 14,5 cm (0,145 m) dari sudut meja. Setelah diikat ke XRAnchor, galat posisi akhir turun menjadi 2,8 cm (0,028 m), membaik sebesar 80,7%. Latihan: Hitung persentase penurunan galat jika drift turun dari 18,0 cm menjadi 4,5 cm.</p>
<h4>Batas Cakupan</h4>
<p>Persistensi anchor lintas sesi (cloud anchor) memerlukan backend tambahan di luar spesifikasi inti.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan stabilitas AR dengan panduan inspeksi industri pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Membuat puluhan anchor baru tanpa menghapus anchor lama sehingga mencapai batas kuota memori runtime XR.</p>
</details>
<details open><summary><h3>D. DOM Overlay pada Sesi Immersive-AR</h3></summary>
<p><em>Menampilkan tombol HTML dan label harga standar langsung di atas tampilan AR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengaktifkan fitur dom-overlay agar UI web tetap interaktif tanpa harus menggambar semua teks ke kanvas 3D (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi optionalFeatures: ['dom-overlay'] beserta domOverlay: ( root: elemen ); penanganan event beforexrselect agar klik tombol HTML tidak memicu penempatan objek AR; pertimbangan keterbacaan kontras.</p>
<h4>Definisi &amp; notasi</h4>
<p>DOM Overlay adalah mekanisme WebXR yang menampilkan sub-pohon elemen HTML biasa di atas lapisan komposisi WebGL pada sesi AR seluler.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kontras keterbacaan WCAG = (L1 + 0,05) / (L2 + 0,05), dengan target minimal 4,5:1 untuk teks antarmuka kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tombol putih (luminansi relatif L1 = 1,00) di atas latar semi-transparan gelap (L2 = 0,10) menghasilkan rasio kontras (1,05) / (0,15) = 7,0:1, lulus uji keterbacaan AAA. Latihan: Hitung rasio kontras teks gelap (L2 = 0,05) di atas latar abu-abu muda (L1 = 0,55).</p>
<h4>Batas Cakupan</h4>
<p>DOM Overlay umumnya tidak tersedia di headset VR penuh kecuali implementasi khusus.</p>
<h4>Keterkaitan</h4>
<p>Sangat penting bagi antarmuka e-commerce 3D di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh overlay tombol tanpa memanggil event.preventDefault() pada beforexrselect sehingga klik tombol malah memicu hit-test.</p>
</details>
<details open><summary><h3>E. Estimasi Pencahayaan WebXR dan Depth Sensing</h3></summary>
<p><em>Menyesuaikan arah bayangan serta oklusi objek virtual dengan ruangan asli.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara memanfaatkan XRLightProbe dan WebXR Depth Sensing API untuk realisme AR (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Estimasi arah cahaya utama dan intensitas lewat requestLightProbe(); spherical harmonics untuk refleksi lingkungan; pembacaan tekstur kedalaman per piksel CPU/GPU untuk oklusi tangan atau meja; mitigasi resolusi depth rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Depth Sensing API menyediakan peta jarak dari kamera ke setiap titik permukaan nyata dalam satuan meter guna mendukung oklusi dan fisika kontak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi nilai mentah depth 16-bit (d_raw) ke meter: jarak_m = d_raw x depthInfo.rawValueToMeters.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan rawValueToMeters = 0,001 (milimeter), nilai piksel d_raw = 1.850 berarti jarak permukaan nyata tepat 1,85 m. Jika objek virtual pada piksel yang sama berjarak 2,30 m, piksel virtual wajib disembunyikan (teroklusi). Latihan: Tentukan apakah objek virtual berjarak 1,40 m terlihat atau teroklusi jika d_raw = 1.120 dan rawValueToMeters = 0,001.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas pelatihan jaringan monocular depth estimation di luar konsumsi API WebXR.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan shader PBR pada Bab 7 dan konfigurasi pencahayaan Three.js Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan pengujian oklusi depth penuh tanpa memperhatikan derau tepi pada perangkat tanpa sensor LiDAR/ToF.</p>
</details>
</details>

<details open><summary><h2>Bab 6: Fondasi WebGL 2.0 untuk Rendering Stereoskopis WebXR</h2></summary>
<p><strong>Catatan:</strong> Membahas konteks kompatibel XR, XRWebGLLayer, VAO, instancing, dan viewport ganda.</p>
<details open><summary><h3>A. Pembuatan Konteks WebGL 2.0 dengan xrCompatible</h3></summary>
<p><em>Menginisialisasi konteks grafis yang diizinkan merender langsung ke perangkat keras XR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami alasan kewajiban xrCompatible dan pemanggilan makeXRCompatible() (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengaktifan flag xrCompatible: true saat memanggil canvas.getContext('webgl2'); pemulihan via gl.makeXRCompatible() bila headset disambungkan belakangan; pengaturan preserveDrawingBuffer false dan antialias; penanganan multisampling.</p>
<h4>Definisi &amp; notasi</h4>
<p>xrCompatible adalah atribut konteks WebGL yang meminta driver GPU mengikat konteks tersebut pada adaptor grafis yang sama dengan perangkat XR aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran framebuffer warna RGBA8 tanpa MSAA per mata = lebar_mata x tinggi_mata x 4 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu mata 1.600 x 1.600 piksel dalam format RGBA8 memakan 1.600 x 1.600 x 4 = 10.240.000 byte (9,77 MiB). Untuk dua mata (stereoskopis) beserta buffer depth 24-bit+stencil 8-bit (4 byte/piksel), total mencapai 4 x 9,77 MiB = 39,06 MiB. Latihan: Hitung ukuran memori (MiB) buffer warna RGBA8 stereoskopis untuk resolusi 1.280 x 1.440 piksel per mata.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas WebGL 1.0 warisan yang mulai ditinggalkan ekosistem XR modern.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi rendering Bab 7 (shader PBR) dan Bab 11 (Three.js).</p>
<h4>Kesalahan umum</h4>
<p>Membuat konteks WebGL di GPU terintegrasi pada laptop dual-GPU tanpa memanggil makeXRCompatible() sehingga layar headset hitam.</p>
</details>
<details open><summary><h3>B. Konfigurasi XRWebGLLayer dan Pemetaan Viewport Stereoskopis</h3></summary>
<p><em>Membagi framebuffer tunggal menjadi wilayah gambar kiri dan kanan secara efisien.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengikat XRWebGLLayer ke session.updateRenderState dan mengatur gl.viewport per mata (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan objek new XRWebGLLayer(session, gl, opsi); pembacaan baseLayer.framebuffer dan baseLayer.getViewport(view); penggunaan framebufferScaleFactor untuk menyesuaikan ketajaman versus kecepatan bingkai; pengosongan buffer tunggal sebelum loop mata.</p>
<h4>Definisi &amp; notasi</h4>
<p>XRWebGLLayer adalah lapisan rendering standar yang memetakan framebuffer WebGL ke compositor WebXR beserta konfigurasi viewport tiap mata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah piksel setelah penskalaan = (s x W) x (s x H) = s^2 x W x H, dengan s adalah framebufferScaleFactor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menurunkan framebufferScaleFactor dari 1,0 ke 0,8 menurunkan jumlah piksel yang harus di-shade sebesar 1 - 0,8^2 = 36,0%. Pada layar 2.000 x 2.000 per mata, beban turun dari 4,00 megapiksel menjadi 2,56 megapiksel per mata. Latihan: Hitung persentase pengurangan piksel jika framebufferScaleFactor diubah dari 1,0 menjadi 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas multi-layer lanjutan seperti QuadLayer dan CylinderLayer (dibahas di Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan optimasi anggaran bingkai di Bab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil gl.clear() di dalam loop per mata sehingga hasil render mata kiri terhapus ketika mata kanan digambar.</p>
</details>
<details open><summary><h3>C. Vertex Array Objects (VAO), Buffer, dan Stride Memori</h3></summary>
<p><em>Menata geometri vertex secara kompak agar alur transfer CPU ke GPU minimal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun buffer interleaved dan memanfaatkan VAO di WebGL 2.0 (Matsuda &amp; Lea, 2013).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan VAO untuk menyimpan konfigurasi atribut posisi, normal, dan UV; penggunaan buffer interleaved dibanding buffer terpisah; penghitungan byte offset dan stride; pemanfaatan index buffer Uint16Array vs Uint32Array.</p>
<h4>Definisi &amp; notasi</h4>
<p>Stride adalah jarak dalam byte antara awal satu vertex dan awal vertex berikutnya dalam buffer memori interleaved.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran vertex interleaved = (3 posisi + 3 normal + 2 UV) x 4 byte float32 = 32 byte/vertex. Total VBO = N_vertex x 32 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Model kursi dengan 12.500 vertex memakai buffer interleaved 12.500 x 32 = 400.000 byte (390,6 KiB). Jika menggunakan 36.000 indeks Uint16 (2 byte), ukuran IBO hanya 72.000 byte (70,3 KiB), total 460,9 KiB. Latihan: Hitung ukuran VBO dalam KiB untuk mesh 20.000 vertex dengan atribut posisi (12 B), normal (12 B), tangent (16 B), dan UV (8 B).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas kompresi atribut kuantisasi di tingkat berkas (dibahas di Bab 10.C).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan manajemen memori GPU pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil bindAttribLocation dan vertexAttribPointer berulang kali tiap objek alih-alih cukup mengikat satu VAO.</p>
</details>
<details open><summary><h3>D. Instanced Drawing untuk Pengulangan Objek Spasial</h3></summary>
<p><em>Menggambar ratusan objek serupa seperti rak gudang atau pohon hanya dalam satu draw call.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan drawElementsInstanced dan vertexAttribDivisor untuk memangkas overhead CPU (Matsuda &amp; Lea, 2013).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan drawElements biasa dengan drawElementsInstanced; penggunaan buffer atribut per-instans (divisor = 1) untuk matriks model atau warna; pengurangan panggilan validasi driver WebGL.</p>
<h4>Definisi &amp; notasi</h4>
<p>Instanced Drawing adalah teknik rendering yang menggambar banyak salinan geometri identik dalam satu panggilan GPU dengan transformasi berbeda per salinan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penurunan draw call = N_objek - 1 (untuk satu geometri identik). Jika overhead 1 draw call adalah 0,04 ms CPU, penghematan = (N_objek - 1) x 0,04 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Adegan pabrik memuat 240 palet identik. Dengan draw call terpisah, waktu submit CPU mencapai 240 x 0,04 = 9,60 ms (menggerus 86% anggaran 90 Hz). Dengan 1 instanced draw call, biaya CPU turun ke 0,04 ms (hemat 9,56 ms). Latihan: Hitung waktu submit CPU yang dihemat jika 150 lampu lorong digabung menjadi 1 instanced draw call pada overhead 0,05 ms per draw call.</p>
<h4>Batas Cakupan</h4>
<p>Tidak cocok untuk objek dengan topologi geometri berbeda-beda.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik kunci optimasi adegan industri di Bab 16.B dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan instancing pada objek transparan tanpa mengurutkan ulang urutan render dari belakang ke depan.</p>
</details>
<details open><summary><h3>E. Ekstensi OVR_multiview2 untuk Menggambar Dua Mata Sekaligus</h3></summary>
<p><em>Memangkas pekerjaan vertex shader hingga separuh pada perangkat yang mendukung multiview.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara kerja render stereoskopis single-pass dengan ekstensi OVR_multiview2 (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Masalah duplikasi pekerjaan CPU/vertex pada rendering dua-lintasan (two-pass); penggunaan framebuffer array 2D dengan dua lapisan mata; pemanfaatan gl_ViewID_OVR di vertex shader untuk memilih matriks pandang-proyeksi kiri/kanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multiview Rendering adalah teknik satu lintasan yang mengarahkan geometri yang sama ke dua lapisan framebuffer stereoskopis secara bersamaan di GPU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan panggilan vertex shader ≈ 50% dan overhead CPU ≈ 40–48% karena seluruh perintah draw cukup dikirim satu kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Adegan dengan 600 draw call membutuhkan 1.200 draw call dalam mode two-pass (24,0 ms CPU pada 0,02 ms/call). Memakai OVR_multiview2 memangkasnya kembali menjadi 600 draw call atau 12,0 ms CPU (hemat 50,0%). Latihan: Jika GPU memproses 1,8 juta segitiga per mata dengan biaya vertex 4,2 ms per pass, estimasikan penghematan waktu vertex shader apabila multiview memangkas overhead geometri sebesar 45%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak tersedia di semua GPU seluler kelas bawah sehingga tetap perlu jalur fallback two-pass.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan WebGPU multiview eksperimental pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan multiview tanpa memeriksa apakah ekstensi OVR_multiview2 tersedia di konteks perangkat.</p>
</details>
</details>

<details open><summary><h2>Bab 7: Shader GLSL ES 3.00 dan Pencahayaan Berbasis Fisik (PBR)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan shader vertex/fragment, model Cook-Torrance BRDF, IBL, dan tone mapping.</p>
<details open><summary><h3>A. Arsitektur Vertex dan Fragment Shader di GLSL ES 3.00</h3></summary>
<p><em>Menyusun alur transformasi ruang lokal ke klip dan pewarnaan piksel yang bersih.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis shader GLSL ES 3.00 lengkap dengan qualifier presisi optimal untuk GPU seluler (Matsuda &amp; Lea, 2013).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan qualifier highp, mediump, dan lowp; penggunaan in/out menggantikan attribute/varying; uniform buffer objects (UBO) untuk berbagi matriks kamera antar-shader; aturan layout(location = n).</p>
<h4>Definisi &amp; notasi</h4>
<p>GLSL ES 3.00 adalah bahasa shader bawaan WebGL 2.0 yang mengeksekusi transformasi vertex dan kalkulasi warna fragmen secara paralel di GPU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasi titik lokal p ke ruang klip: p_clip = P x V x M x p, dengan M matriks model, V matriks pandang, dan P matriks proyeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada GPU seluler tile-based, mengganti komputasi normal dan warna dari highp (32-bit float) ke mediump (16-bit half float) melipatgandakan throughput ALU hingga 2x lipat untuk operasi warna. Untuk 1.000.000 fragmen, waktu shading warna turun dari 4,4 ms menjadi 2,3 ms (hemat 47,7%). Latihan: Jika perubahan presisi menurunkan waktu fragment shader dari 5,8 ms menjadi 3,4 ms, hitung persentase percepatannya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas geometry shader atau tessellation yang tidak tersedia pada WebGL 2.0.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembandingan sintaks WGSL pada Bab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan mediump pada posisi dunia adegan besar sehingga memicu artefak getaran (jitter) pada koordinat jauh.</p>
</details>
<details open><summary><h3>B. Model PBR Metallic-Roughness dan Persamaan Cook-Torrance</h3></summary>
<p><em>Menghitung pantulan permukaan yang konsisten secara fisik di berbagai sudut pandang.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami komponen D, F, dan G pada BRDF mikrofaset Cook-Torrance (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Komponen difus Lambertian dan spekular mikrofaset; fungsi distribusi normal GGX (D); pendekatan Schlick untuk pantulan Fresnel (F); fungsi geometri Smith (G); konservasi energi antara difus dan spekular.</p>
<h4>Definisi &amp; notasi</h4>
<p>BRDF (Bidirectional Reflectance Distribution Function) adalah fungsi rasio radiansi pantulan terhadap iradiansi datang untuk pasangan arah cahaya dan pandang tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Suku spekular Cook-Torrance: f_spec = (D x F x G) / (4 x max(n dot v, eps) x max(n dot l, eps)). Pendekatan Fresnel Schlick: F(h, v) = F0 + (1 - F0) x (1 - h dot v)^5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk dielektrik standar (plastik/kayu) dengan F0 = 0,04 pada sudut datang miring di mana h dot v = 0,20, maka (1 - 0,20)^5 = 0,80^5 = 0,32768. Nilai Fresnel menjadi F = 0,04 + 0,96(0,32768) = 0,3546 (pantulan naik hampir 9x lipat). Latihan: Hitung nilai Fresnel Schlick untuk F0 = 0,04 pada sudut tegak lurus (h dot v = 1,00) dan sudut sangat miring (h dot v = 0,10).</p>
<h4>Batas Cakupan</h4>
<p>Subsurface scattering dan anisotropi kompleks tidak diuraikan mendalam.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan spesifikasi material glTF 2.0 pada Bab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pencampuran warna difus dan spekular tanpa konservasi energi sehingga permukaan logam terlihat terlalu terang.</p>
</details>
<details open><summary><h3>C. Image-Based Lighting (IBL) dengan Cubemap dan PMREM</h3></summary>
<p><em>Memberikan refleksi lingkungan alami pada produk 3D menggunakan peta lingkungan HDR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memanfaatkan peta iradiansi difus dan pre-filtered radiance map untuk refleksi spekular realistis (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan iradiansi difus dengan peta radiansi spekular ber-mipmap menurut roughness; penggunaan Lookup Table (LUT) BRDF 2D split-sum approximation; ukuran optimal PMREM di peramban seluler (256x256 atau 512x512).</p>
<h4>Definisi &amp; notasi</h4>
<p>PMREM (Prefiltered Mipmapped Radiance Environment Map) adalah tekstur cubemap berjenjang tempat setiap tingkat mipmap menyimpan konvolusi cahaya untuk tingkat kekasaran permukaan tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah piksel cubemap berformat RGBA16F (8 byte/piksel) = 6 x sisi^2 x 8 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peta cubemap sisi 256 piksel RGBA16F memakan 6 x 256^2 x 8 = 3.145.728 byte (3,00 MiB) untuk level 0. Dengan rantai mipmap penuh (faktor 4/3), total memori sekitar 4,00 MiB. Pada sisi 1.024, memori melonjak 16x menjadi 64,00 MiB. Latihan: Hitung ukuran memori level 0 (dalam MiB) untuk cubemap RGBA16F dengan panjang sisi 512 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Pembuatan peta HDR di ruang studio fotografi fisik berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Sangat krusial bagi akurasi tampilan material logam di e-commerce 3D Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memuat file .hdr mentah berukuran 4K langsung ke VRAM ponsel yang terbatas hanya untuk refleksi produk kecil.</p>
</details>
<details open><summary><h3>D. Ruang Warna Linear, Koreksi Gamma, dan Khronos PBR Neutral Tone Mapper</h3></summary>
<p><em>Menjaga akurasi warna produk agar tidak tampak pucat atau terlalu kontras di layar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan konversi sRGB-ke-linear, pencahayaan linear, dan tone mapping netral (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Mengapa kalkulasi pencahayaan wajib berada di ruang linear; perbedaan ACES Filmic yang menggeser saturasi dengan Khronos PBR Neutral yang menjaga warna merek; konversi akhir linear ke sRGB.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tone Mapping adalah pemetaan rentang dinamis tinggi (HDR) hasil rendering ke rentang dinamis standar (LDR 0–1) agar detail terang dan gelap tetap terlihat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aproksimasi gamma sRGB ke linear untuk nilai ternormalisasi c: c_lin = c^2,2; konversi balik linear ke sRGB: c_srgb = c_lin^(1/2,2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Nilai piksel tekstur abu-abu sRGB c = 0,50 memiliki nilai linear 0,50^2,2 = 0,2176 (bukan 0,50). Jika pengembang lupa mendekode sRGB, permukaan tampil 2,3x lebih terang dari seharusnya. Latihan: Hitung nilai linear untuk warna merek sRGB c = 0,70 dan c = 0,20.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen profil ICC percetakan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat utama kalibrasi warna e-commerce 3D pada Bab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan penanda sRGB pada tekstur normal map atau roughness map sehingga perhitungan normal dan kekasaran rusak.</p>
</details>
<details open><summary><h3>E. Teknik Optimasi Shader Seluler: Early-Z dan Pengurangan Branching</h3></summary>
<p><em>Menghindari pemborosan siklus ALU pada fragmen yang tersembunyi di belakang objek lain.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara mengurangi overdraw dan branch divergence pada GPU peramban (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Urutan gambar objek buram dari depan ke belakang untuk memaksimalkan Early-Z culling; bahaya instruksi discard yang mematikan optimasi Early-Z di beberapa GPU seluler; mengganti if-else dengan mix/step/smoothstep.</p>
<h4>Definisi &amp; notasi</h4>
<p>Overdraw adalah rasio jumlah piksel yang ditulis oleh fragment shader terhadap total piksel layar yang benar-benar terlihat di hasil akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio overdraw = total_fragmen_diproses / jumlah_piksel_layar. Nilai ideal adegan padat di ponsel WebXR adalah &le; 2,0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada adegan 1.280 x 720 (921.600 piksel), jika penghitung profil mencatat 3.686.400 pemanggilan fragment shader, maka rasio overdraw adalah 4,0x. Menghapus 3 lapisan partikel transparan yang menumpuk menurunkannya ke 1,6x. Latihan: Hitung rasio overdraw jika layar 1.600 x 1.600 memproses 7.680.000 fragmen.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat keras profiler proprietary vendor tertentu di tingkat mikroarsitektur.</p>
<h4>Keterkaitan</h4>
<p>Menopang teknik manajemen memori dan performa pada Bab 15 dan Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan alpha-tested foliage dengan kata kunci discard di seluruh permukaan tanpa mempertimbangkan biaya Early-Z.</p>
</details>
</details>

<details open><summary><h2>Bab 8: Arsitektur WebGPU dan Bahasa Shader WGSL untuk Grafika Web Modern</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan API GPU generasi baru yang memetakan langsung Vulkan, Metal, dan Direct3D 12.</p>
<details open><summary><h3>A. Arsitektur Adapter, Device, Queue, dan Command Encoder</h3></summary>
<p><em>Memahami perbedaan model state eksplisit WebGPU dibandingkan state machine global WebGL.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan siklus inisialisasi GPUAdapter, GPUDevice, GPUQueue, dan GPURenderPassEncoder (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Permintaan navigator.gpu.requestAdapter() dan adapter.requestDevice(); penciptaan command buffer secara eksplisit tanpa state global tersembunyi; keamanan memori GPU dan validasi asinkron; pengiriman batch via device.queue.submit().</p>
<h4>Definisi &amp; notasi</h4>
<p>WebGPU adalah API grafika dan komputasi web standar W3C yang menyediakan pemetaan efisien ke API native modern seperti Vulkan, Metal, dan Direct3D 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu validasi per draw call pada WebGPU turun signifikan dibanding WebGL: biaya_cpu_total ≈ biaya_encode_awal + N_draw x biaya_per_draw_rendah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada adegan dengan 3.000 objek dinamis, validasi state WebGL memakan 18,0 ms CPU (0,006 ms/draw). Dengan GPURenderBundle di WebGPU, pencatatan ulang hanya memakan 2,7 ms CPU (0,0009 ms/draw), menghemat 85,0% waktu CPU. Latihan: Hitung penghematan waktu CPU jika 2.000 objek dinamis turun dari 0,007 ms/draw di WebGL ke 0,001 ms/draw di WebGPU.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman API native Vulkan atau Metal secara langsung.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan untuk Bab 9 (komputasi GPU dan migrasi WebGL ke WebGPU).</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan WebGPU selalu tersedia di seluruh versi peramban lawas tanpa fallback otomatis ke WebGL 2.0.</p>
</details>
<details open><summary><h3>B. Bahasa Shader WGSL: Struktur Tipe, Atribut, dan Binding Group</h3></summary>
<p><em>Menulis shader grafika dan komputasi yang aman dan deterministik dalam WGSL.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami sintaks dasar WGSL, sistem tipe ketat, dan pengelompokan resource via @group dan @binding (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Sintaks mirip Rust pada WGSL (fn, let, var, struct); penggunaan @vertex, @fragment, dan @compute; deklarasi @group(g) @binding(b); keselarasan memori std140/uniform buffer 16-byte.</p>
<h4>Definisi &amp; notasi</h4>
<p>WGSL (WebGPU Shading Language) adalah bahasa shader resmi pendamping WebGPU yang dirancang agar mudah diterjemahkan ke SPIR-V, MSL, dan HLSL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan padding struct uniform: ukuran struct harus kelipatan dari alignment terbesar anggotanya (16 byte untuk vec4f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sebuah struct uniform berisi vec3f posisi (12 byte) diikuti f32 skala (4 byte), total tepat 16 byte tanpa padding terbuang. Namun jika urutan dibalik dan ditambah vec4f warna, compiler menyisipkan padding 12 byte sehingga ukuran membengkak dari 32 menjadi 48 byte. Latihan: Tentukan ukuran total struct uniform berisi dua vec3f yang diletakkan berurutan tanpa diselingi skalar f32.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan shader GLSL untuk dikompilasi manual ke WGSL lewat alat pihak ketiga.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 7.A (perbandingan dengan GLSL ES 3.00).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyelaraskan offset uniform buffer ke kelipatan 16 byte sehingga nilai float di shader terbaca nol atau tergeser.</p>
</details>
<details open><summary><h3>C. Pipeline Render Imutabel dan GPURenderBundle</h3></summary>
<p><em>Mengunci state rendering lebih awal untuk menghilangkan lonjakan frame (stutter).</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat meminimalkan biaya pergantian pipeline dan merekam perintah statis dengan GPURenderBundle (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Kompilasi GPURenderPipeline asinkron dengan createRenderPipelineAsync(); manfaat objek pipeline imutabel dibanding validasi draw-time WebGL; perekaman ulang urutan draw call melalui GPURenderBundleEncoder.</p>
<h4>Definisi &amp; notasi</h4>
<p>GPURenderPipeline adalah objek imutabel yang membundel shader, tata letak vertex, mode blending, serta konfigurasi depth-stencil sebelum bingkai dirender.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan shader stutter = rasio kompilasi di belakang layar / total pipeline baru yang dibutuhkan selama sesi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada adegan ruang pamer dengan 24 material unik, kompilasi sinkron menyebabkan jeda beku 38 ms per material (total 912 ms stutter). Memakai createRenderPipelineAsync saat layar loading memangkas stutter saat interaksi menjadi 0 ms. Latihan: Hitung total waktu beku yang dihindari jika 18 pipeline masing-masing memakan 25 ms kompilasi sinkron dipindahkan ke fase pemuatan awal.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas caching binary shader di tingkat sistem operasi peramban.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan optimasi performa adegan Three.js/Babylon.js modern pada Bab 11 dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Membuat objek GPURenderPipeline baru di dalam loop requestAnimationFrame setiap kali ada objek berubah warna.</p>
</details>
<details open><summary><h3>D. Bind Groups, Resource Layout, dan Manajemen Memori Buffer</h3></summary>
<p><em>Mengatur pengikatan tekstur, sampler, dan uniform buffer berdasarkan frekuensi pembaruan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membagi bind group secara hierarkis (per-bingkai, per-material, per-objek) guna meminimalkan overhead (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pola pemisahan @group(0) untuk matriks kamera global, @group(1) untuk tekstur material, dan @group(2) untuk transformasi objek; penggunaan usage flags seperti GPUBufferUsage.UNIFORM dan COPY_DST; pembaruan data via queue.writeBuffer().</p>
<h4>Definisi &amp; notasi</h4>
<p>GPUBindGroup adalah himpunan referensi resource (buffer, tekstur, sampler) yang diikat bersama ke slot pipeline agar pertukaran state cepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah pembaruan bind group per bingkai turun dari O(N_objek) menjadi O(N_material) saat tekstur diurutkan menurut material.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Adegan memiliki 400 objek yang berbagi 10 material. Tanpa pengelompokan bind group, terjadi 400 pergantian grup tekstur per frame. Dengan mengurutkan menurut material, pergantian grup material turun menjadi 10 kali (hemat 97,5%). Latihan: Hitung pengurangan pergantian grup material bila 600 mesh berbagi 15 material.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas allocator memori manual tingkat Vulkan VMA.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pengelolaan memori efisien pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Menyatukan matriks kamera dan transformasi setiap objek di satu bind group tunggal sehingga seluruh grup harus dibangun ulang tiap draw call.</p>
</details>
<details open><summary><h3>E. Status Integrasi WebGPU dengan WebXR dan Strategi Dual-Backend</h3></summary>
<p><em>Menyiapkan kode grafika yang memanfaatkan WebGPU sambil menjaga kompatibilitas WebXR WebGL.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami status integrasi proyeksi WebGPU-WebXR dan rancangan lapisan abstraksi renderer (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan kematangan WebXRWebGLLayer yang stabil secara luas dibanding dukungan eksperimental WebGPU binding untuk XR; alasan Three.js dan Babylon.js menyediakan dual-backend otomatis; kriteria pemilihan backend pada perangkat produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dual-Backend Renderer adalah arsitektur aplikasi yang mampu mengeksekusi adegan sama melalui WebGPU bila didukung atau turun mulus ke WebGL 2.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan perangkat efektif = persentase perangkat WebGPU + persentase perangkat hanya-WebGL2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika 55% pengguna desktop mendukung WebGPU dan 98% mendukung WebGL 2.0, memilih hanya WebGPU membuang 43% audiens. Arsitektur dual-backend tetap melayani 98% audiens sambil memberikan performa WebGPU kepada 55% pengguna tersebut. Latihan: Jika dari 12.000 pengunjung terdapat 6.000 perangkat WebGPU+WebGL2 dan 5.400 perangkat hanya-WebGL2, berapa persen kehilangan audiens bila tidak menyediakan fallback WebGL2?</p>
<h4>Batas Cakupan</h4>
<p>Fitur eksperimental draf spesifikasi WebGPU-XR yang belum final tidak dijadikan syarat wajib produksi.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan Bab 11 (Three.js WebGPURenderer) dan Bab 12 (Babylon.js).</p>
<h4>Kesalahan umum</h4>
<p>Menulis aplikasi e-commerce WebXR murni WebGPU tanpa memelihara jalur fallback WebGL 2.0.</p>
</details>
</details>

<details open><summary><h2>Bab 9: Komputasi Paralel GPU dan Migrasi Pipeline WebGL ke WebGPU</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan compute shader untuk partikel, fisika ringan, serta peta migrasi pipeline.</p>
<details open><summary><h3>A. Arsitektur Compute Shader, Workgroup, dan Dispatch</h3></summary>
<p><em>Menjalankan perhitungan paralel masif di GPU tanpa melalui tahap rasterisasi segitiga.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dimensi workgroup dan jumlah dispatch optimal di WGSL (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Deklarasi @compute @workgroup_size(x, y, z); perbedaan invocation ID global dan lokal; pemanggilan pass.dispatchWorkgroups(gx, gy, gz); pemanfaatan shared workgroup memory untuk komunikasi antar-thread.</p>
<h4>Definisi &amp; notasi</h4>
<p>Workgroup adalah kelompok thread shader yang dieksekusi bersamaan dalam satu unit komputasi GPU dan dapat berbagi memori cepat lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah workgroup = ceil(N_elemen / ukuran_workgroup). Total thread berjalan = ceil(N_elemen / ukuran_workgroup) x ukuran_workgroup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk memperbarui posisi 50.000 partikel dengan ukuran workgroup 256, diperlukan ceil(50.000 / 256) = 196 workgroup. Total invocation = 196 x 256 = 50.176 thread, sehingga 176 thread terakhir wajib diberi penjaga batas (if id &ge; 50000u ( return; )). Latihan: Hitung jumlah workgroup dan sisa thread menganggur untuk 100.000 partikel dengan workgroup_size 128.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman CUDA atau OpenCL desktop.</p>
<h4>Keterkaitan</h4>
<p>Bermanfaat untuk visualisasi aliran udara atau partikel pada aplikasi industri Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung jumlah workgroup tanpa penjaga batas indeks sehingga memicu penulisan di luar batas buffer.</p>
</details>
<details open><summary><h3>B. Simulasi Partikel dan Pengurutan Spasial di GPU</h3></summary>
<p><em>Memindahkan beban simulasi ribuan objek ringan dari thread JavaScript ke GPU.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami pola ping-pong storage buffer untuk simulasi real-time di WebGPU (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan dua storage buffer (input dan output) bergantian tiap bingkai; penghindaran transfer bolak-balik CPU-GPU (readback stall); integrasi posisi dan kecepatan langsung dari GPU ke vertex buffer render.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ping-Pong Buffer adalah teknik memakai dua buffer memori bergantian agar GPU dapat membaca keadaan bingkai sebelumnya sambil menulis keadaan baru tanpa kondisi balapan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kebutuhan bandwidth memori per bingkai untuk partikel (posisi 16 B + kecepatan 16 B) = 2 x N_partikel x 32 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Simulasi 65.536 partikel menggunakan dua buffer posisi-kecepatan membutuhkan 2 x 65.536 x 32 = 4.194.304 byte (4,00 MiB). Pada 60 Hz, bandwidth internal GPU hanya 65.536 x 32 x 2 x 60 = 251,7 MB/detik, jauh di bawah kapasitas VRAM modern. Latihan: Hitung kebutuhan memori dua buffer (dalam MiB) untuk 131.072 partikel berukuran 32 byte per partikel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas solver fluida Navier-Stokes tiga dimensi penuh.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan manajemen VRAM pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil mapAsync() setiap bingkai untuk membaca kembali seluruh buffer partikel ke JavaScript sehingga merusak paralelisme.</p>
</details>
<details open><summary><h3>C. Frustum Culling dan Level-of-Detail Berbasis GPU</h3></summary>
<p><em>Menyaring ribuan objek adegan langsung di GPU agar draw call tetap hemat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme indirect drawing berbasis hasil compute shader (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Uji perpotongan bola pembatas (bounding sphere) terhadap 6 bidang frustum kamera di compute shader; penulisan jumlah instans terlihat via atomicAdd; penggunaan drawIndirect / drawIndexedIndirect.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indirect Draw adalah perintah gambar GPU yang parameter jumlah vertex atau instans-nya dibaca langsung dari buffer hasil proses GPU sebelumnya tanpa campur tangan CPU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji frustum untuk bola (c, r) terhadap bidang (n, d): objek terlihat bila (n dot c + d) &ge; -r untuk seluruh 6 bidang frustum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di dalam gudang digital dengan 5.000 kotak palet, hanya 620 kotak yang lolos uji 6 bidang frustum kamera. GPU indirect draw hanya mengirim 620 instans ke rasterizer, memangkas beban geometri sebesar 87,6%. Latihan: Jika adegan memiliki 3.200 objek dan 480 objek berada di dalam frustum, hitung persentase objek yang berhasil disaring keluar.</p>
<h4>Batas Cakupan</h4>
<p>Occlusion culling berbasis Hi-Z penuh diulas sebagai konsep lanjutan saja.</p>
<h4>Keterkaitan</h4>
<p>Sangat relevan untuk digital twin gudang atau pabrik di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frustum culling CPU satu per satu pada puluhan ribu objek dengan alokasi vektor sementara yang memicu garbage collection.</p>
</details>
<details open><summary><h3>D. Perbedaan Arsitektural dan Peta Migrasi WebGL ke WebGPU</h3></summary>
<p><em>Memetakan padanan konsep WebGL 2.0 ke WebGPU untuk merencanakan refaktor bertahap.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan objek, koordinat NDC, dan siklus state antara WebGL dan WebGPU (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perubahan rentang kedalaman NDC dari [-1, 1] pada WebGL menjadi [0, 1] pada WebGPU; perbedaan orientasi sumbu Y tekstur; penggantian state global dengan bind group &amp; pipeline; strategi porting shader GLSL ke WGSL.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rentang Z NDC (Normalized Device Coordinates) adalah interval nilai kedalaman pasca pembagian perspektif sebelum dipetakan ke depth buffer layar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi matriks proyeksi Z dari WebGL [-1, 1] ke WebGPU [0, 1]: z_webgpu = 0,5 x z_webgl + 0,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Titik tengah frustum yang bernilai z_webgl = 0,0 dalam ruang NDC WebGL harus bernilai z_webgpu = 0,5 di WebGPU; bidang dekat z_webgl = -1,0 menjadi 0,0. Latihan: Tentukan nilai z_webgpu untuk titik dengan z_webgl = -0,4 dan z_webgl = +0,6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konversi otomatis library C++ Emscripten.</p>
<h4>Keterkaitan</h4>
<p>Membantu pembaca saat memilih backend pada Bab 11 dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin matriks proyeksi WebGL langsung ke WebGPU sehingga geometri dekat terpotong di tengah ruang pandang.</p>
</details>
<details open><summary><h3>E. Pengujian Kinerja Komparatif WebGL 2.0 vs WebGPU di Peramban</h3></summary>
<p><em>Menentukan kapan migrasi ke WebGPU benar-benar memberi keuntungan terukur.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang benchmark objektif antara WebGL 2.0 dan WebGPU dengan metrik waktu CPU dan GPU (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengukuran waktu encoding CPU via performance.now(); pengukuran waktu GPU via timestamp-query (bila didukung); uji skenario draw-call heavy versus fill-rate heavy; dokumentasi hasil pada perangkat desktop dan seluler.</p>
<h4>Definisi &amp; notasi</h4>
<p>CPU-Bound terjadi ketika waktu penyiapan perintah JavaScript melampaui waktu kerja GPU, sedangkan GPU-Bound terjadi ketika rasterisasi atau shading menjadi leher botol utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Speedup relatif = waktu_bingkai_WebGL / waktu_bingkai_WebGPU.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada uji 2.500 draw call dinamis di laptop, WebGL mencatat 22,4 ms/bingkai (44,6 FPS) sedangkan WebGPU mencatat 8,0 ms/bingkai (125,0 FPS), sehingga speedup = 22,4 / 8,0 = 2,80x. Pada uji adegan 5 objek fill-rate berat, keduanya mencatat ~11,2 ms (speedup 1,00x). Latihan: Hitung nilai speedup jika waktu bingkai turun dari 19,5 ms di WebGL menjadi 7,5 ms di WebGPU.</p>
<h4>Batas Cakupan</h4>
<p>Angka benchmark bervariasi bergantung pada driver dan versi peramban.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan metodologi profil di Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Menarik kesimpulan umum tentang kecepatan WebGPU hanya dari satu adegan sederhana tanpa menguji beban draw-call dan beban piksel terpisah.</p>
</details>
</details>

<details open><summary><h2>Bab 10: Standar Aset glTF 2.0, Kompresi Draco, dan Tekstur KTX2</h2></summary>
<p><strong>Catatan:</strong> Membedah struktur berkas .glb, ekstensi material PBR, kompresi geometri, dan tekstur GPU.</p>
<details open><summary><h3>A. Anatomi Berkas glTF 2.0 dan Format Biner GLB</h3></summary>
<p><em>Memahami mengapa glTF 2.0 dijuluki JPEG dari dunia grafika 3D web.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membaca hierarki scene, node, mesh, accessor, bufferView, material, dan ekstensi KHR pada glTF 2.0 (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Struktur JSON + buffer eksternal (.gltf/.bin) versus kontainer tunggal biner (.glb); hierarki parent-child node dan transformasi matriks; penempatan data vertex/indeks melalui accessor dan bufferView; validasi dengan glTF Validator.</p>
<h4>Definisi &amp; notasi</h4>
<p>GLB adalah varian kontainer biner tunggal glTF 2.0 yang mengemas JSON metadata, geometri biner, dan tekstur tertanam dalam satu berkas agar hanya perlu satu permintaan HTTP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead header biner GLB = 12 byte header utama + 8 byte header chunk JSON + 8 byte header chunk BIN = 28 byte tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika berkas .gltf memiliki 1 JSON (40 KB), 1 .bin (1,2 MB), dan 4 PNG (masing-masing 300 KB), diperlukan 6 permintaan HTTP (latensi tinggi di jaringan seluler). Mengemasnya menjadi 1 file .glb memangkas koneksi menjadi 1 permintaan HTTP saja. Latihan: Jika latensi RTT tiap koneksi baru adalah 120 ms, berapa ms latensi sekuensial yang dihemat saat beralih dari 6 file terpisah ke 1 file .glb?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format film offline seperti Alembic atau USD penuh selain sebagai sumber ekspor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan baku utama pemuatan model pada Bab 11, 12, 13, dan 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim berkas .gltf dengan tekstur PNG terpisah yang memakai spasi atau huruf besar berbeda di server Linux sensitif huruf.</p>
</details>
<details open><summary><h3>B. Ekstensi Material KHR untuk Realisme E-Commerce 3D</h3></summary>
<p><em>Mewujudkan efek kaca, kain beludru, cat metalik berlapis, dan varian warna produk.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memanfaatkan ekstensi PBR resmi glTF 2.0 untuk aset produk berkualitas tinggi (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Ekstensi KHR_materials_clearcoat (cat mobil/furnitur pernis), KHR_materials_transmission (kaca dan cairan transparan), KHR_materials_sheen (kain/beludru), KHR_materials_variants (ganti warna tanpa muat ulang geometri), dan KHR_texture_transform.</p>
<h4>Definisi &amp; notasi</h4>
<p>KHR_materials_variants adalah ekstensi glTF 2.0 yang memungkinkan satu mesh tunggal menampung beberapa pemetaan material produk seperti varian kulit, kain, atau warna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan unduhan varian produk = (N_varian - 1) x ukuran_geometri_mesh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah sofa memiliki geometri 3,2 MB dan 4 pilihan warna kain yang masing-masing hanya berbeda tekstur 0,4 MB. Memakai 4 berkas terpisah memakan 4 x 3,6 = 14,4 MB. Memakai KHR_materials_variants hanya memakan 3,2 + 4(0,4) = 4,8 MB (hemat 66,7%). Latihan: Hitung persentase penghematan untuk produk meja 2,5 MB dengan 5 varian tekstur masing-masing 0,3 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ekstensi vendor tertutup yang tidak didukung lintas engine.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi langsung fitur konfigurator produk di Bab 17.A.</p>
<h4>Kesalahan umum</h4>
<p>Menyertakan terlalu banyak material transmission di adegan seluler karena membutuhkan pass render background tambahan yang mahal.</p>
</details>
<details open><summary><h3>C. Kompresi Geometri Draco dan Meshopt untuk Pengunduhan Cepat</h3></summary>
<p><em>Memangkas ukuran data posisi, normal, dan UV hingga 80–90% sebelum dikirim ke klien.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara KHR_draco_mesh_compression dan EXT_meshopt_compression berdasarkan rasio ukuran dan kecepatan decode (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kuantisasi atribut vertex dan prediksi konektivitas segitiga pada Draco; keunggulan kecepatan decoding WebAssembly pada Meshopt; konfigurasi worker decoder agar thread utama UI tidak membeku.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kompresi Geometri adalah pengkodean ulang koordinat dan indeks segitiga dengan kuantisasi presisi terkendali untuk memperkecil ukuran berkas transmisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kompresi = ukuran_awal / ukuran_terkompresi; penghematan = (1 - 1/rasio) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mesh patung 80.000 segitiga berukuran mentah 8,40 MB dikompresi dengan Draco (kuantisasi posisi 14-bit) menjadi 0,98 MB, rasio kompresi 8,57x (hemat 88,3%). Namun waktu decode CPU Draco 110 ms dibanding Meshopt 18 ms (ukuran 1,35 MB). Latihan: Hitung rasio kompresi dan persentase penghematan jika geometri 6,00 MB terkompresi menjadi 0,75 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kompresi animasi skeletal tingkat lanjut secara matematis.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan erat dengan optimasi CDN dan waktu muat di Bab 16.C dan Bab 20.A.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan decoder Draco di thread utama tanpa Web Worker sehingga animasi loading tersendat saat model sedang diurai.</p>
</details>
<details open><summary><h3>D. Tekstur Berbasis GPU: KTX2 dan Basis Universal (ETC1S vs UASTC)</h3></summary>
<p><em>Mencegah ledakan memori VRAM ketika tekstur PNG atau JPEG didekode di ponsel.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami alasan PNG tetap boros VRAM dan cara kerja transcoding KTX2/Basis Universal (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan ukuran berkas transmisi (JPEG/PNG) dengan ukuran VRAM GPU (RGBA8 tidak terkompresi); format supercompressed KTX2 dengan mode ETC1S (kecil untuk diffuse) dan UASTC (kualitas tinggi untuk normal map); dukungan mipmap tertanam.</p>
<h4>Definisi &amp; notasi</h4>
<p>KTX2 adalah format kontainer tekstur GPU yang mendukung kompresi blok (BC7, ASTC, ETC2) langsung di VRAM tanpa pernah didekode menjadi bitmap RGBA mentah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran VRAM RGBA8 (dengan mipmap) ≈ lebar x tinggi x 4 x 1,333 byte. Ukuran ETC1S/BC1 (0,5 byte/piksel) ≈ 1/8 dari RGBA8.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu tekstur albedo 2.048 x 2.048 piksel disimpan sebagai PNG 1,8 MB di disk, namun mengonsumsi 2.048 x 2.048 x 4 x 1,333 = 22,36 MB di VRAM ponsel. Dengan KTX2 ETC1S (4 bit/piksel), konsumsi VRAM turun drastis menjadi 2,80 MB (hemat 87,5%). Latihan: Hitung ukuran VRAM (dalam MB biner/desimal yang konsisten) untuk tekstur 1.024 x 1.024 RGBA8 tanpa mipmap dibanding format BC7/ASTC 1 byte/piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritme internal kompresi rate-distortion encoder Basis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik wajib manajemen memori GPU di Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengompresi normal map dengan mode ETC1S agresif sehingga permukaan terlihat kotak-kotak di bawah cahaya spekular.</p>
</details>
<details open><summary><h3>E. Otomasi Pipeline Validasi dan Optimasi Aset (glTF-Transform &amp; Validator)</h3></summary>
<p><em>Membangun alur CI/CD yang secara otomatis memeriksa dan mengoptimalkan aset 3D sebelum terbit.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang checklist anggaran aset otomatis berbasis glTF Validator dan glTF-Transform (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengecekan kesalahan struktur dengan Khronos glTF Validator; penyederhanaan node redundan (dedup, prune); pengecilan tekstur otomatis ke batas 1K/2K; penegakan anggaran segitiga dan ukuran berkas maksimum.</p>
<h4>Definisi &amp; notasi</h4>
<p>Asset Budget adalah batas atas kuantitatif segitiga, draw call, ukuran unduhan, dan konsumsi VRAM yang ditetapkan agar adegan tetap berjalan mulus pada perangkat target.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kepatuhan aset lulus hanya jika (N_segitiga &le; B_tri) AND (ukuran_glb &le; B_mb) AND (error_validator == 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Anggaran e-commerce ditetapkan maksimal 60.000 segitiga, ukuran total &le; 4,0 MB, dan tekstur &le; 2.048 px. Sebuah aset dari vendor berisi 145.000 segitiga dan 11,2 MB; pipeline glTF-Transform memangkasnya menjadi 48.000 segitiga (decimate) dan 2,8 MB (Draco+KTX2), sehingga lolos anggaran. Latihan: Tentukan apakah aset 55.000 segitiga, ukuran 4,3 MB, dan tekstur 2.048 px lulus anggaran tersebut dan berapa kelebihan ukurannya.</p>
<h4>Batas Cakupan</h4>
<p>Penggunaan plugin ekspor CAD berat ke glTF tidak diulas per vendor.</p>
<h4>Keterkaitan</h4>
<p>Menutup fondasi aset sebelum masuk ke Bab 11–14 tentang framework WebXR.</p>
<h4>Kesalahan umum</h4>
<p>Menerima aset 3D mentah dari desainer langsung ke repositori web produksi tanpa validasi ukuran VRAM dan jumlah material.</p>
</details>
</details>

<details open><summary><h2>Bab 11: Arsitektur Three.js untuk Aplikasi WebXR Interaktif</h2></summary>
<p><strong>Catatan:</strong> Menguraikan scene graph Three.js, WebXRManager, pemuatan glTF, pengendali, dan WebGPURenderer.</p>
<details open><summary><h3>A. Scene Graph, Renderer, dan Aktivasi WebXRManager di Three.js</h3></summary>
<p><em>Mengintegrasikan loop animasi Three.js dengan sesi WebXR secara mulus.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonfigurasi renderer.xr.enabled dan setAnimationLoop() di Three.js (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Hierarki Scene, Camera, Mesh, dan Group; pengaktifan renderer.xr.enabled = true; penggunaan renderer.setAnimationLoop(render) sebagai pengganti requestAnimationFrame manual; penggunaan VRButton dan ARButton bawaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>WebXRManager adalah modul internal Three.js yang secara otomatis menyinkronkan matriks kamera stereoskopis, viewport mata, dan XRFrame loop.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasi dunia setiap node dalam scene graph: M_dunia = M_induk x M_lokal. Kedalaman pohon hierarki memengaruhi biaya pembaruan matriks CPU.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Adegan robot memiliki 6 sendi berseri dengan tiap matriks 4x4 (16 float). Saat bahu berputar, pembaruan matriks menular ke 6 node turunan (6 x 64 perkalian float = 384 FLOP), sangat murah. Namun membiarkan 2.000 objek statis terus dihitung ulang dengan matrixAutoUpdate = true membuang 128.000 FLOP tiap bingkai. Latihan: Berapa persen penghematan pembaruan matriks jika dari 1.500 mesh, 1.200 mesh statis diatur matrixAutoUpdate = false?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas plugin React Three Fiber secara mendalam meski prinsip scene graph-nya serupa.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembandingan dengan Babylon.js (Bab 12) dan A-Frame (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Memanggil window.requestAnimationFrame bersama renderer.xr.enabled = true sehingga gambar tidak pernah tampil di layar headset.</p>
</details>
<details open><summary><h3>B. Pemuatan Aset GLTFLoader, DRACOLoader, dan KTX2Loader</h3></summary>
<p><em>Merangkai loader Three.js untuk mendekode geometri terkompresi dan tekstur GPU secara asinkron.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memasang rantai loader produksi yang tangguh dan bebas kebocoran memori (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi path decoder WebAssembly untuk DRACOLoader dan KTX2Loader.detectSupport(renderer); pemanfaatan LoadingManager untuk indikator progres; pelepasan decoder via dispose() sesudah model terpasang.</p>
<h4>Definisi &amp; notasi</h4>
<p>LoadingManager adalah utilitas Three.js yang melacak jumlah berkas selesai dan total untuk menggerakkan bilah progres pemuatan aset 3D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase progres unduh agregat = (sum(byte_diterima_i) / sum(byte_total_i)) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Adegan memuat 3 berkas: environment.hdr (1,2 MB), sofa.glb (2,4 MB), dan ktx2.wasm (0,4 MB). Saat environment dan setengah sofa selesai, byte diterima adalah 2,4 MB dari total 4,0 MB (60,0%). Latihan: Hitung persentase progres jika 4 berkas berukuran 1,0 MB, 3,0 MB, 0,5 MB, dan 0,5 MB telah terunduh 100%, 50%, 100%, dan 0%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi Webpack atau Vite secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan standar glTF 2.0 dan KTX2 dari Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil gltfLoader.load() tanpa menyetel path CDN lokal untuk WASM Draco sehingga aplikasi gagal memuat saat offline atau di balik firewall.</p>
</details>
<details open><summary><h3>C. Pengendali WebXR, XRControllerModelFactory, dan Raycasting Interaktif</h3></summary>
<p><em>Menampilkan model 3D pengendali asli perangkat dan menghubungkannya ke interaksi klik objek.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan pointer sinar Three.js ke Raycaster untuk memilih dan menyeret objek 3D (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Pengambilan renderer.xr.getController(i) dan getControllerGrip(i); pemuatan model pengendali via XRControllerModelFactory; pembaruan raycaster.setFromXRController(controller); pembatasan objek uji raycast memakai layer atau array terfilter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Raycaster adalah utilitas matematika yang menguji perpotongan garis lurus (sinar) terhadap kotak pembatas dan segitiga mesh dalam adegan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas raycast kasar ke N mesh dengan M segitiga rata-rata adalah O(N x M) tanpa struktur akselerasi BVH.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menguji raycast terhadap 50 mesh masing-masing 4.000 segitiga menghasilkan 200.000 uji segitiga per bingkai. Menambahkan uji kotak pembatas (AABB) atau BVH memangkasnya menjadi rata-rata 18 uji per bingkai (percepatan lebih dari 11.000x). Latihan: Jika ada 80 objek interaktif dengan 2.500 segitiga per objek, berapa total uji segitiga mentah tanpa bounding box?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fisika rigid body kompleks berbasis Rapier/Ammo.js.</p>
<h4>Keterkaitan</h4>
<p>Mengimplementasikan teori XRInputSource dari Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan raycast terhadap seluruh children dari scene termasuk mesh latar belakang berpoligon tinggi tiap bingkai.</p>
</details>
<details open><summary><h3>D. Pencahayaan, PMREMGenerator, dan Shadow Map Terkendali</h3></summary>
<p><em>Menciptakan kedalaman visual yang meyakinkan tanpa membebani GPU seluler WebXR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kombinasi cahaya, bayangan, dan IBL yang efisien di Three.js (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan PMREMGenerator.fromScene() atau RGBELoader untuk IBL; perbandingan DirectionalLight shadow map 1.024x1.024 vs 2.048x2.048; penggunaan baked shadow/ambient occlusion pada objek statis; penyetelan toneMappingExposure.</p>
<h4>Definisi &amp; notasi</h4>
<p>Shadow Map adalah tekstur kedalaman yang dirender dari sudut pandang lampu untuk menentukan apakah suatu permukaan berada di area terang atau bayangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Memori texture depth shadow map 32-bit = resolusi_x x resolusi_y x 4 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mengubah shadow map dari 2.048 x 2.048 (16 MiB, 4,19 juta texel) menjadi 1.024 x 1.024 (4 MiB, 1,05 juta texel) memangkas memori dan waktu render bayangan hingga 75,0%. Latihan: Hitung persentase penghematan texel saat menurunkan resolusi shadow map dari 1.024 x 1.024 ke 512 x 512.</p>
<h4>Batas Cakupan</h4>
<p>Teknik ray-traced shadows di browser berada di luar lingkup WebXR seluler.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep PBR dan tone mapping dari Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan bayangan real-time pada tiga DirectionalLight sekaligus di perangkat AR seluler.</p>
</details>
<details open><summary><h3>E. Transisi Menuju Three.js WebGPURenderer dan Node Materials (TSL)</h3></summary>
<p><em>Mempersiapkan adegan Three.js agar siap memanfaatkan WebGPU saat didukung peramban.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami konsep Three.js Shading Language (TSL) yang dapat dikompilasi ke GLSL maupun WGSL (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan WebGLRenderer tradisional dengan WebGPURenderer dual-backend; penulisan material prosedural dengan TSL alih-alih string GLSL mentah; fallback otomatis ke WebGL 2.0 pada peramban tanpa WebGPU.</p>
<h4>Definisi &amp; notasi</h4>
<p>TSL (Three.js Shading Language) adalah antarmuka shader berbasis node JavaScript yang menghasilkan kode WGSL atau GLSL secara otomatis sesuai backend aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemeliharaan basis kode tunggal TSL memangkas duplikasi shader dari 2 versi (GLSL + WGSL) menjadi 1 definisi logis (hemat 50% baris shader).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim yang memiliki 14 custom shader (masing-masing rata-rata 120 baris) harus memelihara 3.360 baris jika menulis GLSL dan WGSL terpisah. Memakai TSL memangkasnya kembali menjadi 1.680 baris (hemat 1.680 baris). Latihan: Berapa baris shader yang dihemat pada proyek dengan 20 custom shader rata-rata 90 baris per shader?</p>
<h4>Batas Cakupan</h4>
<p>Versi minor API WebGPURenderer terus berkembang pesat sehingga pembaca perlu memeriksa dokumentasi rilis aktif.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan langsung teori Bab 8 dan Bab 9 ke praktik library.</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan potongan string GLSL manual lewat onBeforeCompile pada adegan yang ditargetkan berjalan di backend WebGPU.</p>
</details>
</details>

<details open><summary><h2>Bab 12: Pengembangan Adegan WebXR Skala Besar dengan Babylon.js</h2></summary>
<p><strong>Catatan:</strong> Membahas WebXRDefaultExperience, teleportasi, Node Material Editor, dan inspektor performa.</p>
<details open><summary><h3>A. Inisialisasi WebXRDefaultExperience dan Manajemen Helper</h3></summary>
<p><em>Mempercepat pembuatan prototipe VR dan AR dengan modul WebXR terintegrasi Babylon.js.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonfigurasi createDefaultXRExperienceAsync beserta opsi floorMeshes dan mode AR/VR (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengaktifan cepat dengan satu panggilan scene.createDefaultXRExperienceAsync; perbedaan mode immersive-vr dan immersive-ar; pemanfaatan uiOptions untuk kustomisasi tombol; pemanggilan baseExperience.enterXRAsync().</p>
<h4>Definisi &amp; notasi</h4>
<p>WebXRDefaultExperience adalah kelas pembantu Babylon.js yang menyatukan manajemen sesi, kamera XR, pointer seleksi, teleportasi, dan fitur opsional dalam satu objek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu penyiapan boilerplate turun dari ~150 baris (API WebXR mentah) menjadi ~15 baris konfigurasi (pengurangan 90,0% kode inisialisasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Prototipe ruang rapat VR yang memakai WebXR mentah memerlukan 180 baris setup awal (3 hari kerja); menggunakan Babylon.js WebXRDefaultExperience hanya memerlukan 22 baris (hemat 87,8% baris kode). Latihan: Hitung persentase pengurangan baris kode jika inisialisasi turun dari 240 baris menjadi 30 baris.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ekspor Babylon Native ke aplikasi iOS/Android terkompilasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif komparatif utama bagi Three.js pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mendaftarkan mesh lantai ke parameter floorMeshes sehingga teleportasi tidak aktif di mana pun.</p>
</details>
<details open><summary><h3>B. Sistem Teleportasi, Snap-Turn, dan Pointer Selection di Babylon.js</h3></summary>
<p><em>Menyediakan navigasi nyaman bagi pengguna headset dalam ruangan digital luas.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyesuaikan parabolik raycast teleportasi, snap-turn sudut tetap, dan drag-and-drop 3D (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Aktivasi teleportationOptions dengan floorMeshes dan parabolicRayEnabled; pengaturan snap-turn 30 atau 45 derajat via movement feature; penggunaan WebXRFeatureName.POINTER_SELECTION; penanganan near interaction (sentuhan langsung).</p>
<h4>Definisi &amp; notasi</h4>
<p>Snap-Turn adalah mekanisme rotasi pandangan kamera secara diskret per sudut tetap untuk mengurangi sensasi pusing akibat aliran optik kontinu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah langkah snap-turn untuk berputar 180 derajat = 180 / sudut_snap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan sudut snap-turn 45 derajat, pengguna cukup menekan joystick 4 kali untuk berbalik 180 derajat. Jika memakai 30 derajat, diperlukan 6 kali tekan. Latihan: Berapa kali tekan joystick diperlukan untuk berputar penuh 360 derajat menggunakan snap-turn 45 derajat dan 30 derajat?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain audio spasial HRTF secara mendalam di luar posisi listener.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip offset ruang referensi Bab 3.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan rotasi joystick kontinu default tanpa memberi opsi snap-turn sehingga memicu ketidaknyamanan bagi pengguna baru.</p>
</details>
<details open><summary><h3>C. Pemanfaatan Fitur AR Babylon.js: Hit-Test, Plane Detection, dan Anchors</h3></summary>
<p><em>Menggunakan WebXRFeaturesManager untuk mengaktifkan modul AR secara deklaratif.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengaktifkan HIT_TEST, ANCHOR_SYSTEM, dan LIGHT_ESTIMATION melalui featuresManager (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Pendaftaran fitur via xr.baseExperience.featuresManager.enableFeature(); event onHitTestResultObservable; pembuatan anchor dari hasil hit-test; sinkronisasi pencahayaan DirectionalLight dengan estimasi cahaya nyata.</p>
<h4>Definisi &amp; notasi</h4>
<p>WebXRFeaturesManager adalah pengelola modular Babylon.js yang mengaktifkan, mengonfigurasi, dan memantau status modul WebXR opsional secara seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks keberhasilan aktivasi modul = jumlah_fitur_tersedia / jumlah_fitur_diminta x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika aplikasi meminta 4 fitur opsional (HIT_TEST, ANCHOR_SYSTEM, PLANE_DETECTION, LIGHT_ESTIMATION) dan sebuah ponsel kelas menengah mendukung 3 fitur, maka indeks ketersediaan adalah 75,0% dan aplikasi tetap berjalan tanpa error fatal. Latihan: Hitung indeks ketersediaan bila dari 5 fitur opsional, perangkat mendukung 4 fitur.</p>
<h4>Batas Cakupan</h4>
<p>Fitur mesh detection eksperimental di luar dukungan browser umum hanya diulas konseptual.</p>
<h4>Keterkaitan</h4>
<p>Menyelaraskan konsep modul AR Bab 5 dengan API Babylon.js.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap fitur opsional selalu mengembalikan instance aktif tanpa mengecek event onFeatureEnabled atau nilai null.</p>
</details>
<details open><summary><h3>D. Node Material Editor, PBRMaterial, dan Optimasi Adegan</h3></summary>
<p><em>Membangun material kompleks secara visual dan memangkas draw call dengan Freeze Material.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan freezeWorldMatrix(), freezeActiveMeshes(), dan mergeMeshes() pada adegan industri (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemakaian PBRMaterial untuk aset glTF; pembuatan shader visual dengan Node Material Editor (dukungan GLSL/WGSL); penguncian matriks objek statis; penggabungan mesh statis bermaterial sama dengan Mesh.MergeMeshes.</p>
<h4>Definisi &amp; notasi</h4>
<p>freezeActiveMeshes adalah optimasi Babylon.js yang membekukan daftar mesh aktif sehingga mesin tidak perlu mengulang uji frustum culling di setiap bingkai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan waktu CPU adegan = waktu_evaluasi_awal - waktu_evaluasi_beku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ruang pamer statis berisi 900 mesh, evaluasi seleksi mesh aktif memakan 3,8 ms CPU tiap bingkai. Sesudah menerapkan freezeWorldMatrix pada objek statis dan mergeMeshes menjadi 45 batch, waktu CPU turun ke 0,6 ms (hemat 84,2%). Latihan: Hitung persentase penghematan waktu CPU jika turun dari 5,0 ms menjadi 1,1 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi animasi tulang kompleks (bone baking).</p>
<h4>Keterkaitan</h4>
<p>Sangat bermanfaat untuk studi kasus pabrik/gudang di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil scene.freezeActiveMeshes() pada adegan yang objeknya sering muncul atau bergerak keluar frustum tanpa meng-unfreeze.</p>
</details>
<details open><summary><h3>E. Babylon Inspector dan Diagnostik Performa Real-Time</h3></summary>
<p><em>Memanfaatkan alat inspeksi bawaan untuk melacak leher botol draw call dan VRAM.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membaca metrik Active Meshes, Draw Calls, Total Vertices, dan GPU Frame Time di Babylon Inspector (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pemanggilan scene.debugLayer.show(); pembacaan tab Statistics untuk membedakan bottleneck CPU dan GPU; inspeksi hierarki tekstur dan ukuran memori; penghapusan inspector dari build produksi untuk memangkas ukuran bundel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Inspector Debug Layer adalah antarmuka diagnostik terintegrasi Babylon.js untuk memeriksa objek, material, shader, dan statistik rendering secara langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Proporsi ukuran bundel debug = ukuran_inspector / ukuran_total_app x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menyertakan modul Inspector pada build produksi menambah 1,4 MB JavaScript terkompresi di atas bundel aplikasi 2,1 MB (kenaikan ukuran bundel +66,7%). Oleh sebab itu Inspector wajib dimuat dinamis (lazy import) khusus mode pengembangan. Latihan: Hitung persentase penambahan ukuran jika inspector 1,2 MB ikut terbundel dalam aplikasi 3,0 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas profil Chrome DevTools secara rinci (dibahas di Bab 19).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi profil performa Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menghapus import statis @babylonjs/inspector sebelum menerbitkan aplikasi ke pengguna akhir.</p>
</details>
</details>

<details open><summary><h2>Bab 13: Kerangka Deklaratif A-Frame dan Arsitektur Entity-Component-System</h2></summary>
<p><strong>Catatan:</strong> Membedah pengembangan WebXR berbasis tag HTML deklaratif dan pola ECS di atas Three.js.</p>
<details open><summary><h3>A. Filosofi HTML Deklaratif dan Paradigma Entity-Component-System (ECS)</h3></summary>
<p><em>Mempercepat pembuatan adegan WebXR bagi pengembang web melalui markup HTML yang mudah dibaca.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami pembagian peran Entity (&lt;a-entity&gt;), Component (atribut), dan System (pengelola global) pada A-Frame (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Struktur dasar &lt;a-scene&gt;, &lt;a-box&gt;, &lt;a-gltf-model&gt;, dan &lt;a-camera&gt;; komposisi fitur berbasis komponen alih-alih pewarisan kelas; kesesuaian A-Frame untuk prototipe cepat, pameran edukasi, dan WebAR ringan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Entity-Component-System (ECS) adalah pola arsitektur yang memisahkan identitas objek (entity), data/perilaku (component), dan logika pemrosesan massal (system).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kombinasi perilaku unik dari K komponen biner independen = 2^K (lebih fleksibel dibanding hierarki kelas kaku).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan 5 komponen modular (grabbable, rotatable, highlight, audio, tooltip), pengembang dapat menyusun 2^5 = 32 kombinasi perilaku objek berbeda tanpa membuat 32 subclass. Latihan: Berapa banyak kombinasi perilaku unik yang dimungkinkan dari 6 komponen independen?</p>
<h4>Batas Cakupan</h4>
<p>Tidak ditujukan untuk engine game skala besar berfisika kustom berat.</p>
<h4>Keterkaitan</h4>
<p>Dibangun langsung di atas Three.js yang dibahas pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pewarisan objek kompleks alih-alih menyusun komponen kecil yang dapat dipakai ulang.</p>
</details>
<details open><summary><h3>B. Penulisan Custom Component: init, update, tick, dan remove</h3></summary>
<p><em>Memperluas kemampuan A-Frame dengan logika JavaScript terstruktur dan hemat memori.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendaftarkan komponen baru memakai AFRAME.registerComponent dan menghindari alokasi memori dalam tick() (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Definisi schema bertipe (string, number, vec3, selector); siklus hidup init(), update(), tick(time, timeDelta), pause(), dan remove(); penggunaan ulang objek THREE.Vector3 di dalam init() agar garbage collector tenang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lifecycle Hook tick() adalah fungsi komponen A-Frame yang dipanggil satu kali di setiap bingkai animasi dengan argumen waktu dan selisih waktu (timeDelta).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alokasi memori sementara dalam loop pada 90 FPS: sampah_per_detik = ukuran_objek_per_frame x 90.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika fungsi tick() membuat 10 objek THREE.Vector3 baru (masing-masing ~64 byte) per entitas untuk 100 entitas pada 90 Hz, tercipta 10 x 100 x 64 x 90 = 5.760.000 byte (5,49 MiB) sampah per detik yang memicu stutter GC. Latihan: Hitung sampah memori (MiB/detik) jika 50 entitas masing-masing mengalokasikan 8 objek 64-byte per bingkai pada 60 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur internal DOM mutation observer A-Frame.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan manajemen memori dan GC di Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil new THREE.Vector3() di dalam fungsi tick() berulang kali pada ratusan entitas aktif.</p>
</details>
<details open><summary><h3>C. Interaksi Kursor, Laser Controls, dan Manajemen Event DOM</h3></summary>
<p><em>Menghubungkan interaksi headset maupun mouse desktop menggunakan event standar HTML.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memadukan cursor, laser-controls, dan raycaster untuk objek interaktif di A-Frame (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan atribut raycaster='objects: .interaktif' agar tidak menguji semua mesh; konfigurasi laser-controls untuk Oculus Touch/Meta Quest; pendengaran event click, mouseenter, dan mouseleave.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selector Filter pada komponen raycaster A-Frame membatasi pengujian perpotongan sinar hanya pada elemen HTML yang cocok dengan selector CSS tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio pengurangan uji raycast = (N_total - N_interaktif) / N_total x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 250 entitas di ruang pamer virtual, hanya 18 entitas berupa tombol dan produk interaktif. Menambahkan filter objects: .clickable memangkas target uji sebesar (250 - 18) / 250 = 92,8%. Latihan: Hitung persentase pengurangan jika adegan memiliki 400 entitas dan 32 di antaranya berkelas .interaktif.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas integrasi physics engine pihak ketiga seperti cannon-es secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan model raycast Bab 4 ke sintaks deklaratif.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan filter selector pada raycaster sehingga seluruh dinding dan langit-langit ikut diuji setiap bingkai.</p>
</details>
<details open><summary><h3>D. Integrasi A-Frame untuk WebAR (WebXR Hit-Test &amp; Marker)</h3></summary>
<p><em>Menerbitkan pengalaman AR peramban ringan melalui markup HTML sederhana.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara mengaktifkan sesi immersive-ar serta ar-hit-test pada &lt;a-scene&gt; (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Atribut webxr='optionalFeatures: hit-test, dom-overlay; overlayElement: #ui'; penggunaan ar-hit-test untuk meletakkan produk; penyembunyian elemen VR-only lewat kelas hide-on-enter-ar; perbedaan AR marker pihak ketiga dengan WebXR native.</p>
<h4>Definisi &amp; notasi</h4>
<p>hide-on-enter-ar adalah mekanisme kondisional A-Frame yang menyembunyikan objek seperti skybox atau lantai simulasi saat pengguna berpindah ke mode AR transparan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pemuatan halaman AR = waktu_unduh_aframe + waktu_unduh_glb + waktu_init_scene.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika A-Frame (minified+gzip) berukuran 340 KB dan model .glb berukuran 1,80 MB, pada koneksi 4G rata-rata 10 Mbps (1,25 MB/detik), estimasi waktu unduh total adalah (0,34 + 1,80) / 1,25 = 1,71 detik. Latihan: Hitung waktu unduh total pada koneksi 8 Mbps (1,00 MB/detik) untuk A-Frame 340 KB dan model 2,46 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pustaka pelacakan wajah berbayar pihak ketiga.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5 (WebXR AR) dengan implementasi praktis Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyembunyikan elemen &lt;a-sky&gt; saat memasuki sesi AR sehingga latar kamera tertutup warna langit statis.</p>
</details>
<details open><summary><h3>E. Strategi Optimasi Bundel dan Performa A-Frame</h3></summary>
<p><em>Menjaga halaman A-Frame tetap ringan dan responsif pada perangkat ponsel kelas menengah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan asset management (&lt;a-assets&gt;), instancing, dan pemangkasan shadow di A-Frame (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Pemakaian &lt;a-assets&gt; untuk pra-muat dan caching tekstur/model; penghindaran terlalu banyak elemen DOM teks dinamis; penggunaan aframe-inspector untuk debugging cepat; kapan harus beralih dari A-Frame ke Three.js murni.</p>
<h4>Definisi &amp; notasi</h4>
<p>Asset Management System (&lt;a-assets&gt;) A-Frame memaksa browser menyelesaikan pengunduhan seluruh aset terdaftar sebelum merender adegan pertama agar tidak terjadi pop-in.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas waktu timeout pra-muat ideal: 3.000 ms hingga 8.000 ms untuk menghindari pengabaian pengunjung seluler.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menaikkan kualitas antarmuka dari 30 entitas teks HTML ke 1 tekstur sprite tunggal mengurangi draw call teks dari 30 menjadi 1 (hemat 96,7% draw call teks). Latihan: Hitung persentase penghematan draw call jika 45 label digabung ke dalam 3 tekstur atlas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas modifikasi inti build Rollup/Webpack A-Frame.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan pengambilan keputusan framework antara Bab 11, 12, 13, dan 14.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan ratusan entitas dekoratif dalam tag DOM tanpa penggabungan geometri sehingga overhead DOM membebani CPU.</p>
</details>
</details>

<details open><summary><h2>Bab 14: Komponen model-viewer dan Fallback Lintas Platform AR Quick Look serta Scene Viewer</h2></summary>
<p><strong>Catatan:</strong> Membahas solusi e-commerce 3D paling praktis dengan dukungan otomatis WebXR, Scene Viewer, dan Quick Look.</p>
<details open><summary><h3>A. Arsitektur Web Component &lt;model-viewer&gt; untuk E-Commerce 3D</h3></summary>
<p><em>Menampilkan produk 3D interaktif hanya dengan satu tag HTML standar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengintegrasikan elemen &lt;model-viewer&gt; lengkap dengan poster, shadow, dan kontrol kamera (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Atribut src (.glb), ios-src (.usdz), ar, ar-modes, camera-controls, auto-rotate, dan poster; isolasi Shadow DOM Web Component; kesesuaian tinggi untuk halaman produk toko daring (PDP).</p>
<h4>Definisi &amp; notasi</h4>
<p>&lt;model-viewer&gt; adalah Web Component sumber terbuka berbasis Three.js yang menyederhanakan tampilan model glTF 2.0 interaktif dan peluncuran AR lintas platform.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu tampil visual pertama (FCP) terbantu karena gambar poster 2D (~40 KB) tampil instan sementara model 3D (~2,5 MB) diunduh asinkron.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika poster WebP 45 KB dimuat dalam 90 ms sedangkan model GLB 2,7 MB butuh 2.160 ms, pengguna melihat produk 2.070 ms lebih cepat (95,8% pengurangan waktu tunggu persepsi visual). Latihan: Hitung waktu tunggu yang dipangkas jika poster dimuat 120 ms dan model 3D butuh 1.800 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak ditujukan untuk membangun adegan game VR multi-pengguna yang kompleks.</p>
<h4>Keterkaitan</h4>
<p>Menjadi implementasi utama e-commerce 3D di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengosongkan atribut poster sehingga pengguna melihat kotak putih kosong selama beberapa detik saat model sedang diunduh.</p>
</details>
<details open><summary><h3>B. Prioritas ar-modes: webxr, scene-viewer, dan quick-look</h3></summary>
<p><em>Mengatur urutan peluncuran AR agar pengguna Android dan iOS mendapat pengalaman terbaik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara kerja prioritas atribut ar-modes serta perbedaan kapabilitas ketiga mode (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Urutan baku ar-modes='webxr scene-viewer quick-look'; WebXR di dalam Chrome Android (mendukung UI HTML custom); Scene Viewer native Google; AR Quick Look Apple di Safari iOS via berkas USDZ.</p>
<h4>Definisi &amp; notasi</h4>
<p>ar-modes adalah daftar prioritas dipisah spasi pada &lt;model-viewer&gt; yang menentukan mesin AR pertama yang dicoba saat pengguna menekan tombol Lihat di Ruang Anda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat kegagalan peluncuran AR = jumlah_klik_gagal / total_klik_tombol_AR x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada 5.000 klik tombol AR (3.000 Android, 2.000 iOS), tanpa atribut ios-src atau pembuatan USDZ otomatis, 2.000 klik iOS gagal meluncurkan AR (tingkat kegagalan 40,0%). Dengan ar-modes lengkap dan USDZ otomatis, kegagalan turun ke &lt; 2%. Latihan: Hitung tingkat kegagalan bila dari 4.000 klik, 1.400 berasal dari perangkat tanpa dukungan AR sama sekali.</p>
<h4>Batas Cakupan</h4>
<p>Fitur interaktif lanjutan seperti JavaScript overlay tidak berjalan di dalam Quick Look/Scene Viewer.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip progressive enhancement dari Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur ar-modes='scene-viewer webxr' yang melempar pengguna Android keluar dari peramban sehingga UI keranjang belanja HTML hilang.</p>
</details>
<details open><summary><h3>C. Konversi dan Paritas Visual glTF ke USDZ untuk iOS</h3></summary>
<p><em>Menjaga kesamaan skala, warna, dan kekasaran produk antara Android dan iPhone.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami kendala konversi otomatis USDZ dan cara menjaga konsistensi fisik aset (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan dukungan ekstensi material antara glTF 2.0 dan USDZ (misalnya transmission vs transparansi dasar); skala metrik wajib 1 unit = 1 meter; penempatan titik pivot di bagian dasar produk (Y = 0).</p>
<h4>Definisi &amp; notasi</h4>
<p>USDZ adalah format arsip 3D tanpa kompresi berbasis Universal Scene Description yang digunakan AR Quick Look pada iOS dan visionOS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran berkas USDZ umumnya 2x hingga 5x lebih besar dari GLB terkompresi Draco/KTX2 karena tidak memakai kompresi Draco.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu model kursi GLB terkompresi berukuran 1,8 MB berubah menjadi 5,4 MB ketika diekspor ke USDZ (rasio pembengkakan 3,0x). Memangkas tekstur dari 2K ke 1K sebelum konversi USDZ menurunkannya kembali ke 2,2 MB. Latihan: Estimasi ukuran berkas USDZ jika model GLB 2,4 MB memiliki faktor pembengkakan 3,5x.</p>
<h4>Batas Cakupan</h4>
<p>Pembuatan USDZ khusus Apple Reality Composer tidak diulas mendalam.</p>
<h4>Keterkaitan</h4>
<p>Sangat relevan untuk konsistensi e-commerce 3D Bab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh titik pivot model di pusat geometris alih-alih di bawah kaki produk sehingga sofa tampak tenggelam separuh di lantai AR.</p>
</details>
<details open><summary><h3>D. Interaksi Hotspot, Varian Produk, dan Skrip Dinamis</h3></summary>
<p><em>Menambahkan titik informasi harga/dimensi dan tombol ganti warna langsung di atas produk 3D.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuat slot hotspot HTML dan mengubah variantName secara dinamis pada &lt;model-viewer&gt; (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Definisi elemen button dengan slot='hotspot-1' dan atribut data-position serta data-normal; sinkronisasi otomatis dengan KHR_materials_variants melalui properti modelViewer.variantName; event load dan ar-status.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hotspot adalah penanda HTML 2D yang posisinya diproyeksikan otomatis mengikuti koordinat 3D pada permukaan model saat pengguna memutar kamera.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji visibilitas hotspot berdasarkan normal permukaan n dan arah pandang v: tampil penuh bila dot(n, v) &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah mesin kopi memiliki 4 hotspot (tangki air, panel sentuh, nosel uap, baki tetes). Ketika sudut kamera memutar ke belakang, dot(n, v) untuk nosel menjadi negatif sehingga hotspot meredup agar tampilan tetap bersih. Latihan: Tentukan apakah hotspot terlihat jika normalnya n = (0, 0, 1) dan vektor arah ke kamera adalah v = (0, 0, -1).</p>
<h4>Batas Cakupan</h4>
<p>Hotspot HTML kustom tidak dirender ulang di dalam antarmuka native Quick Look.</p>
<h4>Keterkaitan</h4>
<p>Terhubung erat dengan ekstensi glTF varian material pada Bab 10.B.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan 15 hotspot sekaligus pada produk kecil sehingga seluruh model tertutup label teks di layar ponsel.</p>
</details>
<details open><summary><h3>E. Optimasi Pemuatan Bertahap dan Strategi Lazy Loading</h3></summary>
<p><em>Menjaga performa Core Web Vitals (LCP dan INP) halaman katalog dengan banyak produk 3D.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan loading='lazy', reveal='interaction', dan intersection observer pada &lt;model-viewer&gt; (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan atribut reveal='interaction' agar model 3D baru diunduh saat pengguna menggulir atau menyentuh poster; pembatasan jumlah konteks WebGL aktif secara bersamaan (maksimal 8–16 di peramban).</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas Konteks WebGL adalah jumlah maksimum objek &lt;canvas&gt; WebGL aktif yang diizinkan browser dalam satu tab sebelum konteks paling lama otomatis dihancurkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konsumsi VRAM halaman katalog = N_viewer_aktif x VRAM_rata_rata_per_produk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika halaman menampilkan 12 kartu produk yang masing-masing langsung membuka konteks WebGL (rata-rata 35 MB VRAM), total konsumsi mencapai 420 MB dan berisiko crash di ponsel 3 GB RAM. Mengaktifkan lazy loading dengan batas 2 konteks aktif menurunkannya menjadi 70 MB (hemat 83,3%). Latihan: Hitung konsumsi VRAM jika 10 kartu masing-masing 40 MB diturunkan menjadi maksimal 3 konteks aktif.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas server-side rendering (SSR) untuk konten WebGL.</p>
<h4>Keterkaitan</h4>
<p>Menjaga metrik kualitas halaman pada Bab 19.A.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh 20 tag &lt;model-viewer&gt; aktif sekaligus di halaman daftar produk tanpa lazy loading.</p>
</details>
</details>

<details open><summary><h2>Bab 15: Lapisan Komposisi WebXR, WebXR Layers, dan Optimasi Anggaran Bingkai</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan lapisan kompositor perangkat keras untuk teks tajam dan laju bingkai konsisten.</p>
<details open><summary><h3>A. Arsitektur WebXR Layers: ProjectionLayer, QuadLayer, dan CylinderLayer</h3></summary>
<p><em>Memisahkan tampilan antarmuka teks dari buffer 3D agar selalu tajam dan stabil.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami keunggulan compositing lapisan langsung dibanding menggambar UI ke dalam geometri adegan (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan XRProjectionLayer dengan XRQuadLayer (panel datar 2D), XRCylinderLayer (panel melengkung), dan XREquirectLayer (video 360); satu tahap sampling langsung oleh compositor sehingga teks lebih tajam; hemat daya GPU.</p>
<h4>Definisi &amp; notasi</h4>
<p>WebXR Layers adalah ekstensi yang memungkinkan aplikasi menyerahkan beberapa tekstur independen (misalnya UI, video, dan dunia 3D) agar digabung langsung oleh compositor perangkat keras.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan siklus tekstur: pada rendering biasa teks disampel 2x (ke framebuffer lalu ke lensa); dengan QuadLayer teks disampel 1x sehingga menghemat 50% degradasi ketajaman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Video 4K 360 derajat (3.840 x 1.920) yang digambar lewat mesh bola di Three.js harus melalui fragment shader penuh tiap bingkai (~6,5 ms GPU). Memakai XREquirectLayer menurunkannya menjadi ~1,8 ms GPU (hemat 72,3%). Latihan: Hitung persentase penghematan waktu GPU bila pemutaran video turun dari 7,0 ms menjadi 2,1 ms.</p>
<h4>Batas Cakupan</h4>
<p>Dukungan penuh WebXR Layers bervariasi antar perangkat dan memerlukan deteksi fitur.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan arsitektur compositor Bab 1.B ke optimasi nyata.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh panel teks instruksi kecil di atas texture framebuffer resolusi rendah sehingga tulisan buram di dalam headset.</p>
</details>
<details open><summary><h3>B. Dynamic Resolution Scaling (DRS) untuk Menjaga Frame Rate</h3></summary>
<p><em>Menyesuaikan skala resolusi rendering otomatis saat beban adegan melonjak.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang loop kontrol DRS berbasis waktu bingkai agar FPS tetap terkunci (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemantauan rata-rata bergerak (moving average) waktu bingkai GPU/CPU; penurunan bertahap framebufferScaleFactor saat waktu bingkai melewati 85% anggaran; kenaikan perlahan saat kondisi longgar (histeresis).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dynamic Resolution Scaling (DRS) adalah teknik penyesuaian skala resolusi framebuffer secara otomatis guna mempertahankan kestabilan laju bingkai di bawah anggaran waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembaruan skala: jika t_bingkai &gt; 0,90 x T_target maka s_baru = max(s_min, s - 0,05); jika t_bingkai &lt; 0,70 x T_target maka s_baru = min(1,0, s + 0,05).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada target 90 Hz (T_target = 11,11 ms), jika waktu bingkai melonjak ke 10,8 ms (&gt; 10,0 ms), DRS menurunkan s dari 1,00 menjadi 0,95. Beban piksel turun menjadi 0,95^2 = 90,25%, memangkas waktu shading dari 10,8 ms menjadi ~9,75 ms. Latihan: Jika waktu bingkai turun ke 7,2 ms pada target 90 Hz, berapa nilai skala baru bila sebelumnya s = 0,85?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas upscaling AI berbasis temporal (DLSS/FSR) yang tidak standar di peramban.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi parameter framebufferScaleFactor dari Bab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah resolusi framebuffer secara liar setiap bingkai tanpa histeresis sehingga gambar berkedip.</p>
</details>
<details open><summary><h3>C. Anggaran Bingkai (Frame Budget) pada 60 Hz, 72 Hz, 90 Hz, dan 120 Hz</h3></summary>
<p><em>Membagi jatah milidetik per bingkai secara disiplin antara JS, fisika, dan GPU.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun tabel alokasi waktu bingkai ketat sesuai laju segar perangkat target (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Perhitungan anggaran mutlak: 60 Hz (16,67 ms), 72 Hz (13,89 ms), 90 Hz (11,11 ms), 120 Hz (8,33 ms); cadangan margin keamanan 15–20% terhadap lonjakan garbage collection; prioritas penurunan beban bila melewati batas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Frame Budget adalah batas waktu maksimum yang tersedia untuk menyelesaikan seluruh pemrosesan logika CPU, pengiriman perintah, dan rendering GPU satu bingkai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T_anggaran (ms) = 1.000 / f_refresh (Hz). Margin aman 15% berarti target kerja efektif &le; 0,85 x T_anggaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk target 90 Hz, T_anggaran = 11,11 ms dan target efektif 85% adalah 9,44 ms. Alokasi sehat: logika JS &amp; raycast 2,0 ms, submit draw call 2,0 ms, GPU rendering 4,5 ms, cadangan 0,94 ms. Latihan: Hitung T_anggaran dan batas target efektif 85% untuk perangkat layar 120 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Faktor reprojection darurat sistem operasi tidak dihitung sebagai kapasitas kerja normal.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan pengukuran profil di Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Merancang adegan untuk 60 Hz di laptop lalu berharap berjalan mulus tanpa penyesuaian pada headset 90 Hz atau 120 Hz.</p>
</details>
<details open><summary><h3>D. Fixed Foveated Rendering (FFR) di Peramban Kompatibel</h3></summary>
<p><em>Memanfaatkan sifat penglihatan manusia yang tajam di tengah dan kabur di tepi layar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara kerja parameter fixedFoveation pada XRWebGLLayer/XRProjectionLayer (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengaturan level fixedFoveation dari 0,0 (nonaktif) hingga 1,0 (maksimum); pengurangan resolusi shading di sudut periferal lensa; uji kenyamanan agar teks di dekat tepi tetap terbaca.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fixed Foveated Rendering (FFR) adalah teknik penurunan laju shading piksel di bagian tepi layar tempat ketajaman penglihatan periferal mata manusia rendah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan fragment shader pada mode FFR sedang/tinggi berkisar antara 15% hingga 35% tergantung resolusi dan tingkat kompleksitas shader.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika tahap fragment shader memakan 8,0 ms pada adegan VR berat dengan FFR = 0,0, mengaktifkan FFR = 0,75 memangkasnya sekitar 25% menjadi 6,0 ms sehingga menyelamatkan target 90 Hz. Latihan: Hitung estimasi waktu fragment shader baru jika waktu awal 9,6 ms turun sebesar 30% setelah mengaktifkan FFR.</p>
<h4>Batas Cakupan</h4>
<p>Eye-tracked dynamic foveated rendering belum tersedia secara luas di WebXR publik.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan kenyamanan visual yang dibahas pada Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Memasang fixedFoveation = 1,0 pada aplikasi baca dokumen atau dashboard padat informasi di tepi bidang pandang.</p>
</details>
<details open><summary><h3>E. Sinkronisasi Audio Spasial dengan Frame Loop XR</h3></summary>
<p><em>Menempatkan sumber suara 3D sejajar dengan objek virtual menggunakan Web Audio API.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengikat posisi AudioListener ke XRViewerPose dengan PannerNode HRTF (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi PannerNode panningModel='HRTF'; pembaruan posisi dan vektor orientasi (forward/up) AudioListener dari pose kepala; penyesuaian jarak redaman (rolloffFactor); pembatasan jumlah sumber audio aktif.</p>
<h4>Definisi &amp; notasi</h4>
<p>HRTF (Head-Related Transfer Function) adalah model akustik yang mensimulasikan perbedaan waktu dan frekuensi suara yang diterima telinga kiri dan kanan untuk persepsi arah 3D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jarak redaman inverse distance: penguatan = d_ref / (d_ref + rolloff x (d - d_ref)) untuk d &ge; d_ref.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan d_ref = 1,0 m dan rolloff = 1,0, sumber suara alarm mesin di jarak 4,0 m memiliki penguatan 1,0 / (1,0 + 1,0 x 3,0) = 0,25 (-12,0 dB). Latihan: Hitung penguatan linier sumber suara pada jarak 5,0 m jika d_ref = 1,0 m dan rolloff = 1,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi ray-tracing akustik ruang gema kompleks.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi umpan balik multisensori pada Bab 4.E dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui AudioContext.resume() saat interaksi pengguna pertama sehingga suara tidak pernah keluar di peramban seluler.</p>
</details>
</details>

<details open><summary><h2>Bab 16: Manajemen Memori GPU, Instancing, dan Optimasi Aset Seluler</h2></summary>
<p><strong>Catatan:</strong> Membahas pencegahan kebocoran VRAM, pooling objek, tekstur atlas, dan strategi streaming LOD.</p>
<details open><summary><h3>A. Pencegahan Kebocoran Memori GPU dan Prosedur Dispose</h3></summary>
<p><em>Memastikan tekstur, buffer, dan shader benar-benar dilepas saat berpindah adegan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan pembersihan memori GPU deterministik agar tab ponsel tidak dihentikan OS (Matsuda &amp; Lea, 2013).</p>
<h4>Poin bahasan</h4>
<p>Mengapa garbage collector JavaScript tidak otomatis menghapus VRAM GPU; pemanggilan geometry.dispose(), material.dispose(), dan texture.dispose() pada Three.js atau scene.dispose() di Babylon.js; pemantauan renderer.info.memory.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kebocoran VRAM terjadi ketika referensi objek grafis dilepas dari adegan namun buffer dan tekstur fisiknya tetap tertahan di memori kartu grafis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertumbuhan VRAM setelah N pergantian adegan = N x delta_vram_bocor. Aplikasi sehat memiliki delta_vram_bocor = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika tiap pergantian produk di katalog meninggalkan 18 MB tekstur yang tidak di-dispose, sesudah 20 kali melihat produk VRAM membengkak sebesar 360 MB dan memicu tab reload di ponsel. Latihan: Jika satu model meninggalkan 24 MB VRAM per pergantian, berapa MB kebocoran setelah 15 kali pindah produk?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alokator memori native C++ tingkat driver.</p>
<h4>Keterkaitan</h4>
<p>Menjaga stabilitas jangka panjang di Bab 2.D dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memanggil scene.remove(mesh) tanpa memanggil dispose() pada geometri dan tekstur terkait.</p>
</details>
<details open><summary><h3>B. Texture Atlas dan Pengurangan Pergantian State Material</h3></summary>
<p><em>Menggabungkan banyak gambar kecil ke satu tekstur besar guna memangkas overhead GPU.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang tekstur atlas untuk tombol, label, dan komponen mesin berulang (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemetaan ulang koordinat UV untuk atlas 2D; margin padding antar-subgambar untuk mencegah texture bleeding saat mipmapping; penurunan drastis bind texture dan draw call.</p>
<h4>Definisi &amp; notasi</h4>
<p>Texture Atlas adalah satu berkas tekstur besar yang menampung banyak gambar kecil sehingga beberapa objek dapat digambar menggunakan satu ikatan material.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase penghematan ikatan tekstur = (N_awal - N_atlas) / N_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ruang pelatihan pabrik memakai 32 ikon stiker keselamatan terpisah (32 tekstur 256x256, 32 draw call). Menggabungkannya ke 1 atlas 2.048x1.024 memangkas ikatan tekstur dari 32 menjadi 1 (hemat 96,9%). Latihan: Hitung persentase penghematan jika 25 tekstur tombol digabung ke 1 tekstur atlas.</p>
<h4>Batas Cakupan</h4>
<p>Pengemasan atlas otomatis di build pipeline hanya disinggung secara konseptual.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi optimasi instancing pada Bab 6.D.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan sub-gambar di atlas tanpa jarak padding sehingga warna tetangga merembes saat dilihat dari jauh.</p>
</details>
<details open><summary><h3>C. Streaming Bertahap dan Level of Detail (LOD) Berbasis Jarak</h3></summary>
<p><em>Menampilkan model detail tinggi hanya saat pengguna mendekat ke objek.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan transisi LOD 0, LOD 1, dan LOD 2 untuk menekan beban segitiga adegan besar (Akenine-Möller et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan 3 tingkat geometri (LOD0 100%, LOD1 40%, LOD2 15%); ambang jarak pergantian dengan margin histeresis agar tidak berkedip; streaming asinkron model prioritas tinggi terlebih dahulu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Level of Detail (LOD) adalah teknik mengganti representasi geometri objek menjadi versi lebih sederhana seiring bertambahnya jarak objek dari kamera.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan segitiga rata-rata = (segitiga_tanpa_LOD - segitiga_dengan_LOD) / segitiga_tanpa_LOD x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah aula berisi 40 mesin (masing-masing 25.000 segitiga). Tanpa LOD, total beban 1.000.000 segitiga. Dengan LOD (4 mesin dekat LOD0=25.000, 12 sedang LOD1=10.000, 24 jauh LOD2=3.000), beban turun menjadi 100.000 + 120.000 + 72.000 = 292.000 segitiga (hemat 70,8%). Latihan: Hitung total segitiga dan penghematan jika 5 mesin LOD0 (20.000), 10 mesin LOD1 (8.000), dan 15 mesin LOD2 (2.500) menggantikan 30 mesin penuh (600.000 segitiga).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas virtualized geometry ala Nanite yang membutuhkan API desktop kelas atas.</p>
<h4>Keterkaitan</h4>
<p>Sangat penting bagi skenario digital twin gudang dan pabrik di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti tingkat LOD tepat di satu angka jarak tanpa histeresis sehingga model berkedip saat pengguna diam di batas jarak.</p>
</details>
<details open><summary><h3>D. Object Pooling dan Pengurangan Tekanan Garbage Collector</h3></summary>
<p><em>Menghindari lonjakan frame stutter dengan memakai ulang objek JavaScript yang sudah ada.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami pola pool untuk vektor sementara, partikel, dan indikator UI di WebXR (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Pra-alokasi array vektor/matriks dan proyektil sebelum loop XR dimulai; reset properti objek saat dikembalikan ke pool; identifikasi spike GC di Chrome DevTools Performance panel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Object Pooling adalah teknik manajemen memori yang menyimpan kumpulan objek siap pakai untuk digunakan ulang berulang kali alih-alih membuat dan menghancurkannya di setiap bingkai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu jeda GC rata-rata per menit sebanding dengan laju alokasi objek sementara di dalam loop requestAnimationFrame.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah game edukasi memunculkan 20 balon per detik dengan alokasi baru yang memicu GC major 18 ms setiap 4 detik (merusak laju 90 Hz). Dengan pool tetap 30 objek balon, alokasi loop menjadi 0 dan spike GC hilang total. Latihan: Jika 15 objek baru dialokasikan per detik masing-masing berukuran 20 KB, berapa MB objek sementara yang dipicu dalam 2 menit tanpa pooling?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas internal V8 generational garbage collector secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan stutter pada siklus tick A-Frame Bab 13.B.</p>
<h4>Kesalahan umum</h4>
<p>Tetap melakukan cloning objek geometri besar di dalam callback event pointermove.</p>
</details>
<details open><summary><h3>E. Anggaran Bandwidth Seluler dan Strategi Preloading Adaptif</h3></summary>
<p><em>Menyesuaikan kualitas aset dengan kecepatan jaringan pengguna memakai Network Information API.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih varian tekstur 1K atau 2K secara adaptif berdasarkan jenis koneksi (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pembacaan navigator.connection.effectiveType (4g, 3g, 2g) dan saveData; pemilihan model ringan pada koneksi lambat atau mode hemat data; penggunaan HTTP cache-control immutable dengan hash nama berkas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Preloading Adaptif adalah strategi memilih tingkat kualitas aset unduhan secara otomatis menurut perkiraan bandwidth dan preferensi hemat data pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu unduh teoritis (detik) = (ukuran_MB x 8) / kecepatan_Mbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Model 2K berukuran 6,0 MB butuh (6,0 x 8) / 4 = 12,0 detik di jaringan 3G 4 Mbps (terlalu lama bagi pengunjung toko daring). Menurunkan ke varian 1K 1,8 MB memangkas waktu unduh menjadi 3,6 detik (hemat 70,0%). Latihan: Hitung waktu unduh model 4,5 MB pada koneksi 6 Mbps dan pada koneksi 12 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Network Information API tidak tersedia penuh di seluruh browser sehingga perlu fallback default aman.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan strategi CDN dan caching pada Bab 20.A.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa pengunduhan aset tekstur 4K pada pengguna yang mengaktifkan mode hemat data seluler.</p>
</details>
</details>

<details open><summary><h2>Bab 17: Desain E-Commerce 3D: Varian Material, Kalibrasi Warna, dan Konversi</h2></summary>
<p><strong>Catatan:</strong> Menerapkan WebXR dan model-viewer secara nyata untuk meningkatkan pengalaman belanja daring.</p>
<details open><summary><h3>A. Arsitektur Konfigurator Produk 3D Multi-Varian</h3></summary>
<p><em>Memungkinkan pembeli mengganti warna, bahan, dan aksesori secara real-time tanpa memuat ulang halaman.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang sistem konfigurator modular berbasis glTF KHR_materials_variants dan swap node (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan mesh dasar statis dan sub-mesh aksesori opsional (kaki meja, pegangan); sinkronisasi status konfigurator ke URL query parameter agar mudah dibagikan; kalkulasi harga dinamis saat varian berubah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurator Produk 3D adalah aplikasi web interaktif yang menggabungkan pilihan atribut barang secara dinamis untuk menampilkan visualisasi dan harga waktu nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah total SKU visual = produk(pilihan_tiap_dimensi). Misal 4 warna x 3 bahan kaki x 2 ukuran = 24 SKU.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Toko furnitur menjual kursi dengan 5 warna kain, 3 jenis kayu, dan 2 tipe sandaran (30 SKU). Membuat foto studio untuk 30 SKU sangat mahal; satu aset glTF modular berukuran 3,4 MB sudah mencakup seluruh 30 kombinasi. Latihan: Hitung total SKU visual dari meja dengan 4 pilihan daun meja, 3 warna rangka, dan 4 ukuran panjang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi gateway pembayaran atau sistem inventaris ERP belakang layar.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan ekstensi varian Bab 10.B dan hotspot Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan 30 file GLB penuh yang terpisah untuk setiap kombinasi warna sehingga unduhan pengguna berulang.</p>
</details>
<details open><summary><h3>B. Kalibrasi Warna Merek dan Akurasi Dimensi Metrik</h3></summary>
<p><em>Memastikan produk di layar AR memiliki ukuran dan warna sedekat mungkin dengan barang fisik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami peran skala 1:1 meter, pencahayaan netral, dan Khronos PBR Neutral Tone Mapper (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengukuran batas kotak pembatas (bounding box) dengan penggaris virtual dalam satuan cm/inci; penggunaan Khronos PBR Neutral agar warna merah/biru merek tidak berubah kecokelatan; uji perbandingan foto fisik berdampingan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akurasi Dimensi Metrik adalah kesesuaian rasio ukuran objek virtual (1 unit = 1 meter) terhadap ukuran fisik barang asli dengan toleransi galat minimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat ukuran relatif = |ukuran_AR - ukuran_asli| / ukuran_asli x 100%. Target e-commerce furnitur adalah &le; 2,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sofa sepanjang 220 cm diukur di mode AR ponsel menunjukkan 216 cm. Galat ukuran relatif adalah |216 - 220| / 220 x 100% = 1,82%, masih memenuhi batas toleransi 2,0%. Latihan: Hitung galat ukuran relatif jika meja berdiameter asli 150 cm tampil sebesar 144 cm.</p>
<h4>Batas Cakupan</h4>
<p>Akurasi warna akhir tetap bergantung pada kalibrasi layar masing-masing pembeli.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan ruang warna linear dan tone mapper Bab 7.D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ACES Filmic default tanpa kompensasi saturasi sehingga warna produk tekstil tampak pudar dan memicu retur barang.</p>
</details>
<details open><summary><h3>C. Integrasi AR pada Halaman Produk (PDP) dan Alur Checkout</h3></summary>
<p><em>Menempatkan tombol 'Lihat di Ruang Anda' di lokasi ergonomis yang mudah ditemukan pembeli.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang alur pengguna mulus dari kartu produk 2D ke 3D, AR, lalu kembali ke keranjang belanja (W3C, 2025).</p>
<h4>Poin bahasan</h4>
<p>Posisi tombol AR di dekat galeri foto produk; kode QR dinamis di halaman desktop agar pembeli dapat membuka AR di ponsel tanpa mengetik ulang URL; mempertahankan konteks varian terpilih saat berpindah ke mode AR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Product Detail Page (PDP) adalah halaman utama satu barang di situs e-commerce yang memuat foto, spesifikasi, harga, pilihan varian, dan tombol pembelian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio keterlibatan AR = sesi_dengan_klik_AR / total_sesi_PDP x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 20.000 kunjungan PDP meja kerja, 3.600 pengguna menekan tombol Lihat di Ruang Anda (rasio keterlibatan AR 18,0%). Jika dari pengguna AR tersebut 180 orang membeli (konversi 5,0%) dibanding 2,5% non-AR, terjadi kenaikan konversi 2x lipat. Latihan: Hitung rasio keterlibatan AR bila 2.700 dari 15.000 pengunjung PDP membuka tampilan AR.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas taktik pemasaran digital berbayar di luar UX halaman produk.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan DOM Overlay Bab 5.D dan model-viewer Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan tombol AR tersembunyi di bawah deskripsi panjang sehingga hanya sedikit pengunjung menyadarinya.</p>
</details>
<details open><summary><h3>D. Pengukuran Dampak Bisnis: Konversi, Waktu Kunjung, dan Tingkat Retur</h3></summary>
<p><em>Mengukur keberhasilan investasi aset 3D menggunakan eksperimen A/B yang valid secara statistik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung perubahan tingkat konversi (CVR), nilai pesanan rata-rata, dan penghematan retur (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perancangan uji A/B (grup kontrol 2D vs grup perlakuan 3D/AR); pelacakan event ar_started, variant_changed, dan add_to_cart; perhitungan ROI produksi aset 3D terhadap penurunan biaya retur barang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat Konversi (CVR) adalah persentase sesi kunjungan yang berakhir dengan transaksi pembelian berhasil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peningkatan konversi relatif (lift) = (CVR_AR - CVR_kontrol) / CVR_kontrol x 100%. Penghematan retur = N_retur_turun x biaya_per_retur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Toko lampu mencatat biaya retur Rp250.000/unit. Sebelum AR, terdapat 40 retur/bulan (Rp10.000.000). Setelah AR memangkas retur 25% (turun 10 unit/bulan), penghematan mencapai Rp2.500.000/bulan atau Rp30.000.000/tahun. Latihan: Hitung penghematan tahunan jika biaya retur Rp300.000/unit dan AR menurunkan retur dari 50 unit/bulan menjadi 38 unit/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Dampak bisnis sangat bervariasi tergantung kategori produk dan kualitas aset 3D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar evaluasi nilai tambah proyek WebXR sebelum tahap peluncuran di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menilai keberhasilan 3D hanya dari jumlah tampilan unik tanpa membandingkan grup kontrol secara adil.</p>
</details>
<details open><summary><h3>E. Alur Kerja Produksi Aset Massal untuk Katalog Besar</h3></summary>
<p><em>Menyusun standar penamaan, kontrol kualitas, dan otomatisasi saat mengelola ratusan SKU 3D.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara mengorganisasi pipeline vendor, review 3D berbasis web, dan penerbitan terpusat (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Spesifikasi teknis singkat (brief) untuk artis 3D (orientasi +Y atas, depan +Z, skala meter, pivot dasar); verifikasi otomatis polygon/tekstur di portal review; versioning aset berbasis hash.</p>
<h4>Definisi &amp; notasi</h4>
<p>Standar Aset 3D adalah dokumen kontrak teknis yang menentukan batas geometri, resolusi tekstur, penamaan node, dan pencahayaan acuan bagi seluruh vendor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu rata-rata per SKU dengan template otomatisasi = waktu_model + waktu_QA_otomatis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah merek dengan 500 SKU produk memangkas biaya QA manual dari 45 menit/SKU menjadi 9 menit/SKU menggunakan skrip glTF Validator otomatis, menghemat 500 x 36 = 18.000 menit (300 jam kerja). Latihan: Berapa jam kerja yang dihemat pada katalog 400 SKU jika waktu QA turun dari 40 menit menjadi 10 menit per SKU?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proses pemindaian fotogrametri studio secara detail.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan kembali Bab 10.E tentang pipeline otomatisasi.</p>
<h4>Kesalahan umum</h4>
<p>Memesan ratusan model 3D ke beberapa vendor berbeda tanpa dokumen acuan skala dan arah hadap depan.</p>
</details>
</details>

<details open><summary><h2>Bab 18: Aplikasi WebXR untuk Pelatihan, Pemeliharaan, dan Inspeksi Industri</h2></summary>
<p><strong>Catatan:</strong> Membahas skenario industri nyata dengan 6 subbab mendalam mulai panduan langkah hingga kolaborasi jarak jauh.</p>
<details open><summary><h3>A. Arsitektur Panduan Kerja AR Langkah demi Langkah di Pabrik</h3></summary>
<p><em>Menampilkan instruksi perakitan dan perawatan tepat di atas komponen mesin fisik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang mesin status (state machine) instruksi kerja AR berbasis JSON yang mudah diperbarui teknisi (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan data prosedur (JSON berisi teks, model sorot, animasi panah) dari kode engine WebXR; navigasi suara atau tombol besar ramah sarung tangan; pencatatan waktu penyelesaian per langkah.</p>
<h4>Definisi &amp; notasi</h4>
<p>State Machine Instruksi Kerja adalah model alur logis yang mengelola transisi antar-langkah perakitan, validasi prasyarat keselamatan, dan pencatatan status penyelesaian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi waktu pelatihan = (waktu_manual_kertas - waktu_panduan_AR) / waktu_manual_kertas x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Teknisi baru merakit katup industri menggunakan buku manual dalam 42 menit. Dengan panduan langkah WebAR yang menyorot baut sesuai urutan, waktu turun menjadi 27 menit (hemat 15 menit atau 35,7%). Latihan: Hitung persentase penghematan waktu jika waktu perawatan turun dari 60 menit menjadi 39 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi perangkat keras kacamata industri proprietary bersertifikat ledakan (ATEX).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan WebXR Anchors (Bab 5.C) dan DOM Overlay (Bab 5.D).</p>
<h4>Kesalahan umum</h4>
<p>Menanam seluruh teks dan urutan perakitan secara keras (hardcoded) di dalam kode JavaScript.</p>
</details>
<details open><summary><h3>B. Digital Twin Ringan Berbasis Web untuk Pemantauan Mesin</h3></summary>
<p><em>Menghubungkan data sensor IoT real-time ke model 3D pabrik di dalam peramban.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan aliran telemetry MQTT/WebSocket ke perubahan warna, animasi, dan grafik status 3D (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Koneksi WebSocket untuk pembaruan suhu, tekanan, dan RPM secara real-time; pembatasan laju pembaruan UI (throttling) agar tidak mengganggu frame loop XR; penandaan peringatan visual berwarna kontras.</p>
<h4>Definisi &amp; notasi</h4>
<p>Digital Twin WebXR adalah representasi 3D interaktif dari aset atau fasilitas fisik yang menerima data kondisi operasional langsung untuk pemantauan dan diagnosis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total beban bandwidth telemetry (KB/s) = N_sensor x ukuran_pesan_byte x frekuensi_Hz / 1.024.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah lini produksi memantau 80 sensor (pesan JSON 128 byte) pada laju 2 Hz. Bandwidth total adalah 80 x 128 x 2 / 1.024 = 20,0 KB/detik. Menaikkan frekuensi ke 20 Hz tanpa kompresi melonjakkan beban menjadi 200,0 KB/detik. Latihan: Hitung bandwidth (KB/detik) untuk 120 sensor dengan pesan 64 byte pada frekuensi 5 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas infrastruktur broker cloud IoT atau keamanan SCADA tingkat pabrik.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan optimasi instancing Bab 6.D dan LOD Bab 16.C.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan parsing JSON besar dan memperbarui teks kanvas 2D pada setiap pesan sensor yang masuk tanpa throttling.</p>
</details>
<details open><summary><h3>C. Simulasi Keselamatan Kerja (K3) dan Pelatihan Prosedur Darurat</h3></summary>
<p><em>Memberikan latihan skenario berisiko tinggi seperti kebakaran listrik tanpa membahayakan pekerja.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami perancangan modul latihan VR web yang aman, dapat diulang, dan terukur (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Skenario berbahaya berbiaya rendah (prosedur lockout/tagout, penggunaan APAR); pencatatan metrik kepatuhan urutan dan waktu reaksi; pengulangan instan tanpa konsumsi bahan habis pakai fisik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Metrik Kepatuhan Prosedur adalah persentase langkah keselamatan wajib yang diselesaikan peserta dalam urutan benar tanpa pelanggaran kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor akhir peserta = 0,60 x skor_urutan_benar + 0,40 x skor_kecepatan_aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peserta pelatihan menyelesaikan 9 dari 10 langkah urutan benar (skor urutan 90) dan mencatat skor kecepatan aman 80. Skor akhir = 0,60(90) + 0,40(80) = 54 + 32 = 86. Latihan: Hitung skor akhir jika skor urutan adalah 95 dan skor kecepatan aman adalah 75.</p>
<h4>Batas Cakupan</h4>
<p>Aspek sertifikasi hukum keselamatan kerja resmi berada di luar cakupan teknis buku.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan teleportasi Bab 3.D dan interaksi tangan Bab 4.D.</p>
<h4>Kesalahan umum</h4>
<p>Merancang simulasi pelatihan yang terlalu lama (&gt; 20 menit per sesi) di dalam headset tanpa jeda istirahat.</p>
</details>
<details open><summary><h3>D. Inspeksi Spasial, Anotasi Kerusakan, dan Ekspor Laporan</h3></summary>
<p><em>Mencatat titik retak, korosi, atau kebocoran langsung pada koordinat 3D peralatan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuat sistem pin anotasi 3D dengan metadata foto, tanggal, dan koordinat lokal objek (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penyimpanan koordinat relatif terhadap bounding box objek agar tetap konsisten saat dibuka di desktop; penyertaan tingkat keparahan (rendah/sedang/kritis); ekspor daftar temuan ke JSON/PDF laporan inspeksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Anotasi Spasial adalah penanda digital yang diikat pada koordinat lokal permukaan model 3D guna menyimpan catatan inspeksi dan riwayat pemeliharaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pencarian temuan saat audit = jarak_indeks_manual vs kueri_3D_terfilter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada inspeksi turbin dengan 14 temuan (3 kritis, 6 sedang, 5 rendah), filter tampilan khusus 'kritis' menyembunyikan 11 pin lain sehingga memperjelas fokus rapat teknis sebesar 78,6%. Latihan: Hitung persentase pin yang disembunyikan jika dari 20 temuan terdapat 4 temuan kritis.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma visi komputer pendeteksi retak otomatis.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan sistem hotspot pada Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan koordinat anotasi dalam sistem koordinat dunia sesi AR sementara alih-alih relatif terhadap model induk.</p>
</details>
<details open><summary><h3>E. Kolaborasi Jarak Jauh Multi-Pengguna dengan WebRTC dan Sinkronisasi Pose</h3></summary>
<p><em>Menghubungkan ahli di kantor pusat dengan teknisi di lapangan di dalam ruang virtual bersama.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami arsitektur sinkronisasi transformasi avatar dan penunjuk 3D berlatensi rendah (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan WebRTC DataChannel (UDP-like tidak berurutan) untuk posisi kepala/tangan; interpolasi gerak linear dan spheris (lerp/slerp) untuk menutupi jitter jaringan; audio dua arah real-time.</p>
<h4>Definisi &amp; notasi</h4>
<p>DataChannel WebRTC adalah saluran komunikasi peer-to-peer berlatensi rendah yang memungkinkan pengiriman paket koordinat pose tanpa hambatan antrean TCP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandwidth posisi per pengguna = 20 Hz x (kepala 28 B + 2 tangan 56 B) = 1.680 byte/detik (~13,4 kbps). Untuk N pengguna saling terhubung secara mesh: total arus keluar ≈ (N - 1) x 13,4 kbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sesi kolaborasi 5 orang topologi mesh, tiap klien mengirim sekitar 4 x 13,4 = 53,6 kbps untuk data pose. Jika peserta naik menjadi 20 orang, perlu server SFU agar arus keluar klien tidak melonjak ke 254,6 kbps hanya untuk pose. Latihan: Hitung arus keluar pose per klien dalam sesi mesh 8 orang dengan laju kirim 13,4 kbps per rekan.</p>
<h4>Batas Cakupan</h4>
<p>Pengaturan server TURN/STUN produksi hanya diulas pada level arsitektur.</p>
<h4>Keterkaitan</h4>
<p>Memperluas kemampuan aplikasi industri lintas lokasi pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim data posisi kepala 90 kali per detik melalui koneksi WebSocket TCP yang rentan tersumbat head-of-line blocking.</p>
</details>
<details open><summary><h3>F. Offline-First WebXR Menggunakan Service Worker dan IndexedDB</h3></summary>
<p><em>Menjamin aplikasi inspeksi tetap beroperasi di ruang bawah tanah pabrik tanpa sinyal internet.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyimpan bundel aplikasi dan berkas .glb secara lokal memakai Cache API dan IndexedDB (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Registrasi Service Worker untuk caching shell HTML/JS/WASM; penyimpanan model GLB besar di IndexedDB beserta pelacakan versi; antrean sinkronisasi (background sync) laporan inspeksi saat jaringan pulih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Offline-First adalah pendekatan arsitektur web yang memprioritaskan penyimpanan dan eksekusi data di perangkat lokal sehingga aplikasi tetap berjalan penuh tanpa koneksi aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketersediaan operasional di area tanpa sinyal meningkat dari 0% menjadi 100% selama kuota penyimpanan perangkat mencukupi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Area pabrik memiliki 4 zona tanpa sinyal dari total 10 zona inspeksi. Tanpa dukungan offline, 40% alur kerja teknisi terputus. Dengan caching 3 model lokal total 14 MB di IndexedDB, cakupan operasional menjadi 100%. Latihan: Hitung berapa MB ruang penyimpanan lokal yang dibutuhkan jika teknisi menyimpan 6 model rata-rata 3,2 MB ditambah shell aplikasi 4,8 MB.</p>
<h4>Batas Cakupan</h4>
<p>Batas kuota penyimpanan per origin berbeda antara Safari iOS dan Chrome Android.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian aplikasi industri dengan kesiapan operasional nyata sebelum Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan HTTP cache biasa yang dapat terhapus otomatis ketika memori ponsel penuh.</p>
</details>
</details>

<details open><summary><h2>Bab 19: Pengujian, Profil Performa, Aksesibilitas, dan Privasi WebXR</h2></summary>
<p><strong>Catatan:</strong> Menjamin kualitas rilis melalui emulator, profiler GPU/CPU, standar aksesibilitas, dan kepatuhan privasi.</p>
<details open><summary><h3>A. Pengujian dengan WebXR API Emulator dan Perangkat Fisik</h3></summary>
<p><em>Mempercepat iterasi pengembangan di laptop sambil tetap memvalidasi perilaku nyata di headset.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami apa yang dapat diuji lewat emulator dan hal kritis yang wajib diuji di perangkat fisik (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan ekstensi Immersive Web Emulator di Chrome/Edge untuk mensimulasikan pose 6DoF dan pengendali; keterbatasan emulator pada latensi sensor, termal, dan fill-rate GPU seluler; matriks uji minimal (1 headset VR, 1 Android AR, 1 iOS Quick Look).</p>
<h4>Definisi &amp; notasi</h4>
<p>WebXR API Emulator adalah alat bantu pengujian peramban yang menyuntikkan objek navigator.xr tiruan agar pengembang dapat memeriksa interaksi spasial tanpa selalu memakai headset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio temuan bug perangkat nyata: pengalaman industri menunjukkan 35–50% masalah performa dan ergonomi hanya muncul pada uji perangkat fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 40 bug yang ditemukan sebelum peluncuran, 24 bug logika/UI tertangkap di emulator desktop (60,0%), sedangkan 16 bug termal, ukuran teks, dan lag shaders baru terlihat di perangkat fisik (40,0%). Latihan: Jika uji pra-rilis menemukan 50 bug dengan 32 tertangkap di emulator, berapa persen yang hanya tertangkap di perangkat fisik?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas farm perangkat cloud otomatis komersial.</p>
<h4>Keterkaitan</h4>
<p>Menjadi langkah QA wajib sebelum penerapan di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Meluncurkan aplikasi WebXR ke publik hanya berdasarkan hasil uji di emulator desktop ber-GPU tinggi.</p>
</details>
<details open><summary><h3>B. Profil Performa dengan Chrome DevTools, Spector.js, dan WebGL Insight</h3></summary>
<p><em>Mengidentifikasi leher botol CPU, GPU, maupun pemanggilan draw call berlebih secara presisi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangkap satu bingkai rendering untuk diaudit menggunakan Spector.js dan DevTools Performance (Matsuda &amp; Lea, 2013).</p>
<h4>Poin bahasan</h4>
<p>Rekaman profil Performance untuk melihat fungsi JavaScript panjang (&gt; 4 ms) dan GC pause; penangkapan perintah WebGL per bingkai memakai Spector.js; pemeriksaan jumlah draw call, shader switches, dan tekstur aktif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Spector.js adalah alat inspeksi open-source untuk merekam seluruh panggilan API WebGL dalam satu bingkai serta melihat isi framebuffer dan tekstur secara visual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beban biaya pergantian state (state churn) = jumlah_perubahan_shader + jumlah_perubahan_tekstur + jumlah_draw_call.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hasil tangkapan Spector.js menunjukkan 180 draw call, 42 pergantian shader, dan 95 pergantian tekstur per bingkai. Setelah penggabungan material dan instancing, angkanya turun ke 45 draw call (-75,0%), 8 pergantian shader (-81,0%), dan 15 pergantian tekstur (-84,2%). Latihan: Hitung persentase pengurangan draw call jika turun dari 220 menjadi 55 draw call.</p>
<h4>Batas Cakupan</h4>
<p>Profil perangkat iOS Safari memerlukan Web Inspector macOS.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan target frame budget dari Bab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengoptimalkan ukuran berkas unduhan ketika masalah sebenarnya adalah fragment shader mahal di setiap piksel.</p>
</details>
<details open><summary><h3>C. Aksesibilitas (a11y) pada Pengalaman WebXR</h3></summary>
<p><em>Memastikan antarmuka 3D dapat diakses oleh pengguna dengan keterbatasan gerak, penglihatan, atau pendengaran.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan teks alternatif, teks tertutup (caption), mode duduk, dan kontrol kontras tinggi (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Dukungan navigasi keyboard/mouse untuk mode inline; penyediaan takarir (subtitles) bagi narasi audio spasial; penyesuaian tinggi mata nyaman untuk pengguna kursi roda atau mode duduk; penghindaran kilatan cahaya cepat (&gt; 3 Hz).</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksesibilitas WebXR adalah prinsip perancangan pengalaman imersif agar tetap dapat digunakan secara setara oleh beragam kemampuan fisik dan sensorik pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi kedipan visual aman sesuai pedoman fotosensitif WCAG &le; 3 kilatan per detik (3 Hz).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mengganti lampu alarm berkedip 6 Hz di pabrik virtual menjadi denyut lembut 1,5 Hz menjaga pengalaman aman bagi pengguna sensitif fotosensitif sambil mempertahankan isyarat darurat. Latihan: Tentukan apakah kedipan peringatan berdurasi siklus 250 ms (4 Hz) aman atau melebihi batas WCAG 3 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar hukum aksesibilitas spesifik per negara secara legal formal.</p>
<h4>Keterkaitan</h4>
<p>Menyelaraskan UI DOM Overlay Bab 5.D dengan pedoman aksesibilitas web.</p>
<h4>Kesalahan umum</h4>
<p>Menyajikan informasi penting hanya melalui perbedaan warna merah-hijau tanpa pembeda bentuk atau label teks.</p>
</details>
<details open><summary><h3>D. Privasi Spasial, Fingerprinting, dan Kepatuhan Persetujuan Pengguna</h3></summary>
<p><em>Melindungi data sensitif lingkungan rumah atau pabrik pengguna yang diekspos oleh sensor XR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme mitigasi fingerprinting pada WebXR Device API dan tanggung jawab aplikasi (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pembatasan ketepatan data pose dan pembulatan dimensi ruangan oleh peramban; larangan mengunggah peta ruang/depth tanpa persetujuan eksplisit; prinsip minimisasi data; transparansi kebijakan privasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Spatial Fingerprinting adalah risiko identifikasi unik perangkat atau lingkungan fisik pengguna melalui kombinasi data sensor, resolusi, dan profil GPU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persetujuan eksplisit wajib diperoleh sebelum setiap transmisi data spasial keluar dari perangkat lokal (0 byte dikirim sebelum consent).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah aplikasi pratinjau furnitur memproses hit-test dan estimasi kedalaman sepenuhnya di memori lokal ponsel tanpa mengunggah satu pun peta titik ke server (0 KB data spasial terkirim). Latihan: Jika sebuah protokol analitik tanpa izin berencana mengirim 12 KB metadata geometri ruang per sesi pada 10.000 sesi, berapa MB data spasial yang harus dicegah agar tidak terkirim?</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan nasihat hukum regulasi GDPR atau UU PDP nasional.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat persyaratan keamanan konteks pada Bab 2.A.</p>
<h4>Kesalahan umum</h4>
<p>Merekam atau mengirimkan koordinat detail lantai ruangan pengguna ke server analitik pihak ketiga tanpa izin jelas.</p>
</details>
<details open><summary><h3>E. Daftar Periksa (Checklist) QA Sebelum Rilis Produksi</h3></summary>
<p><em>Menstandarkan pemeriksaan fungsional, performa, visual, dan lintas peramban sebelum rilis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan gerbang rilis yang mencegah regresi pengalaman WebXR di produksi (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Verifikasi HTTPS dan Permissions-Policy; uji 0 error glTF Validator; uji fallback iOS Quick Look dan desktop; verifikasi pembersihan memori saat ganti adegan 10 kali berturut-turut; pengecekan batas 90/72/60 FPS.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gerbang Rilis QA adalah himpunan kriteria lulus/gagal objektif yang harus terpenuhi seluruhnya sebelum aplikasi diizinkan diakses pengguna publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kesiapan rilis = jumlah_item_lulus / total_item_wajib x 100%; syarat rilis wajib 100% pada item kritis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 20 item QA wajib, 19 lulus dan 1 gagal (kebocoran 20 MB VRAM tiap pindah produk). Skor adalah 95,0%, namun rilis tetap ditahan hingga kebocoran VRAM diperbaiki menjadi 100%. Latihan: Hitung skor kesiapan rilis bila 22 dari 25 item wajib telah lulus.</p>
<h4>Batas Cakupan</h4>
<p>Daftar dapat diperluas sesuai kebutuhan keamanan perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan terakhir menuju penerapan produksi di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Melewati uji regresi WebGL context lost hanya karena aplikasi tampak berjalan baik saat uji pertama.</p>
</details>
</details>

<details open><summary><h2>Bab 20: Strategi Penerapan Produksi, CDN, dan Sintesis Referensi Primer WebXR</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan penerapan CDN global, pemantauan produksi, tren masa depan, dan bibliografi terverifikasi.</p>
<details open><summary><h3>A. Pengiriman Aset 3D Lewat CDN, Kompresi HTTP, dan Header CORS</h3></summary>
<p><em>Mempercepat waktu muat global berkas .glb, WASM, dan modul JavaScript.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonfigurasi header Cache-Control, Brotli/Gzip, MIME type, dan CORS dengan benar (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi MIME type model/gltf-binary untuk .glb dan model/vnd.usdz+zip untuk .usdz; header Access-Control-Allow-Origin agar tekstur lintas subdomain dapat dimuat ke WebGL; kompresi Brotli untuk JSON/WASM/JS; caching immutable 1 tahun dengan hash nama berkas.</p>
<h4>Definisi &amp; notasi</h4>
<p>CORS (Cross-Origin Resource Sharing) adalah mekanisme header HTTP yang mengizinkan tekstur atau berkas 3D dari domain CDN dimuat ke kanvas WebGL tanpa ditolak aturan tainted canvas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan transfer Brotli pada file WASM/JS biasanya 60–75% dibanding ukuran mentah tanpa kompresi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Decoder Draco WASM berukuran 720 KB mentah turun menjadi 216 KB dengan kompresi Brotli (hemat 70,0%). Untuk 100.000 kunjungan baru per bulan, penghematan bandwidth mencapai 50,4 GB. Latihan: Hitung penghematan bandwidth (GB) per 50.000 kunjungan jika berkas JS 500 KB turun 68% menggunakan Brotli.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas konfigurasi spesifik antar-penyedia layanan CDN berbayar.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi optimasi bandwidth adaptif pada Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyetel header CORS di bucket penyimpanan CDN sehingga WebGL menolak mengunggah tekstur model.</p>
</details>
<details open><summary><h3>B. Pemantauan Telemetri Lapangan (RUM) untuk Pengalaman WebXR</h3></summary>
<p><em>Mengukur kinerja nyata di perangkat pengguna akhir setelah aplikasi resmi diluncurkan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang pengumpulan metrik FPS persentil ke-50/95, waktu muat, dan rasio sukses sesi secara anonim (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>Pengumpulan Real User Monitoring (RUM) tanpa data pribadi; pelacakan waktu dari klik tombol ke frame pertama XR (time-to-first-frame); segmentasi error berdasarkan peramban dan model GPU umum.</p>
<h4>Definisi &amp; notasi</h4>
<p>Real User Monitoring (RUM) adalah pengumpulan metrik performa dan kestabilan secara agregat langsung dari sesi nyata pengunjung di berbagai kondisi jaringan dan perangkat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambang peringatan (alert) operasional: aktifkan investigasi bila rasio gagal sesi &gt; 2,0% atau FPS persentil ke-10 turun di bawah 45 FPS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Selama peluncuran, RUM mencatat 8.500 sesi XR dengan 120 sesi gagal (1,41%, aman) dan FPS median 71,2 Hz. Namun pada satu seri ponsel lawas, persentil ke-10 tercatat 32 FPS sehingga memicu aktivasi profil tekstur 512 px khusus perangkat tersebut. Latihan: Hitung rasio gagal sesi dari 12.000 sesi yang mencatat 312 kegagalan, lalu tentukan apakah memicu peringatan &gt; 2,0%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas platform observability berbayar secara spesifik.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan penanganan error di Bab 2.E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau metrik rata-rata (mean) FPS sehingga keluhan pengguna perangkat menengah pada persentil bawah tidak terdeteksi.</p>
</details>
<details open><summary><h3>C. Peta Pemilihan Stack Teknologi: model-viewer, A-Frame, Three.js, vs Babylon.js</h3></summary>
<p><em>Memilih kerangka WebXR paling tepat sesuai ukuran tim, target perangkat, dan kompleksitas proyek.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuat keputusan arsitektur berbasis data menggunakan kriteria ukuran bundel, kurva belajar, dan kelengkapan fitur (Lewy, 2020).</p>
<h4>Poin bahasan</h4>
<p>Gunakan model-viewer untuk PDP e-commerce 3D ringan; A-Frame untuk prototipe cepat atau pameran HTML sederhana; Three.js untuk kustomisasi visual tinggi dan ekosistem luas; Babylon.js untuk aplikasi industri/VR skala besar lengkap dengan tool terintegrasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keputusan Stack Teknologi adalah pemilihan pustaka inti berdasarkan kesesuaian kebutuhan produk, batas performa, serta keahlian tim pengembang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks kecocokan terbobot = sum(bobot_i x skor_i), dengan sum(bobot_i) = 1,0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk proyek e-commerce 3D (bobot: kecepatan muat 0,40; dukungan iOS AR 0,35; fleksibilitas shader 0,25), model-viewer mendapat skor 0,40(9) + 0,35(10) + 0,25(6) = 8,60, unggul atas engine penuh yang lebih berat. Latihan: Hitung indeks kecocokan untuk Babylon.js pada skenario industri (bobot: alat VR bawaan 0,45; optimasi besar 0,35; ukuran kecil 0,20) jika skornya 9, 9, dan 6.</p>
<h4>Batas Cakupan</h4>
<p>Preferensi tim dan integrasi kerangka front-end eksisting (React/Vue/Angular) turut memengaruhi pilihan akhir.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis keseluruhan Bab 11, Bab 12, Bab 13, dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memilih engine 3D penuh berbobot besar hanya untuk menampilkan satu produk berputar sederhana di halaman web.</p>
</details>
<details open><summary><h3>D. Arah Masa Depan WebXR: WebGPU-XR, Gaussian Splatting, dan Komputasi Spasial</h3></summary>
<p><em>Mengenali teknologi baru yang akan membentuk generasi berikutnya dari web imersif.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami posisi standar 3D Gaussian Splatting di glTF, WebGPU untuk XR, dan ekosistem headset baru (Khronos Group, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perkembangan ekstensi glTF Gaussian Splatting oleh Khronos untuk rekonstruksi fotorealistik real-time; integrasi penuh WebGPU compute dengan WebXR projection; penyatuan pengalaman web di perangkat XR generasi baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>3D Gaussian Splatting adalah teknik representasi adegan berbasis jutaan ellipsoid semi-transparan teroptimasi yang memungkinkan rendering rekonstruksi ruang nyata secara sangat cepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laju pertumbuhan kebutuhan VRAM adegan fotorealistik perlu selalu diimbangi kompresi splat dan pruning titik redundan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah adegan ruangan fotorealistik dengan 500.000 Gaussian splat (rata-rata ~56 byte terkompresi) memakan ~28 MB memori mentah, sehingga memerlukan pemangkasan ke 200.000 splat (11,2 MB, hemat 60,0%) agar nyaman di ponsel WebXR. Latihan: Hitung ukuran memori (MB desimal) untuk 400.000 splat dengan ukuran 56 byte per splat.</p>
<h4>Batas Cakupan</h4>
<p>Fitur draf yang belum stabil tidak disarankan menjadi ketergantungan tunggal proyek komersial.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian teknis Buku 35 dan menjembatani wawasan lintas domain ke Buku 36 dan Buku 37.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan teknologi eksperimental tahap awal tanpa jalur fallback stabil untuk layanan pelanggan utama.</p>
</details>
<details open><summary><h3>E. Daftar Pustaka dan Referensi Primer Terverifikasi Buku 35</h3></summary>
<p><em>Menghimpun seluruh rujukan resmi standar W3C, Khronos, dan buku teks fundamental yang digunakan sepanjang buku.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memiliki daftar rujukan utama ber-ISBN dan URL standar resmi yang dapat diverifikasi langsung (W3C, 2026).</p>
<h4>Poin bahasan</h4>
<p>1. W3C Immersive Web Working Group (2026), WebXR Device API, World Wide Web Consortium, https://www.w3.org/TR/webxr/ . 2. W3C Immersive Web Working Group (2025), WebXR Augmented Reality Module - Level 1, W3C, https://www.w3.org/TR/webxr-ar-module-1/ . 3. W3C GPU for the Web Working Group (2026), WebGPU, W3C, https://www.w3.org/TR/webgpu/ . 4. Khronos Group (2022), glTF 2.0 Specification (ISO/IEC 12113:2022), The Khronos Group, https://www.khronos.org/gltf/ . 5. Akenine-Möller, T., Haines, E., Hoffman, N., Pesce, A., Iwanicki, M., &amp; Hillaire, S. (2018), Real-Time Rendering (4th ed.), A K Peters/CRC Press, ISBN 978-1-1386-2700-0. 6. Matsuda, K., &amp; Lea, R. (2013), WebGL Programming Guide: Interactive 3D Graphics Programming with WebGL, Addison-Wesley Professional, ISBN 978-0-321-90292-4. 7. Lewy, B. (2020), Discover three.js, https://discoverthreejs.com/ . 8. Schmalstieg, D., &amp; Höllerer, T. (2016), Augmented Reality: Principles and Practice, Addison-Wesley, ISBN 978-0-321-88357-5.</p>
<h4>Definisi &amp; notasi</h4>
<p>Referensi Primer adalah spesifikasi resmi badan standar internasional, dokumentasi pengembang utama, dan buku teks akademik terverifikasi yang menjadi landasan fakta buku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio sumber primer terverifikasi = 8 / 8 = 100% dari total referensi yang dirujuk dalam buku ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada naskah ini terdapat 101 subbab yang secara konsisten mengutip 8 sumber primer terverifikasi tersebut. Rasio cakupan minimal 1 kutipan sumber per subbab adalah 101 / 101 = 100%. Latihan: Tentukan berapa tambahan referensi jurnal spesifik yang dibutuhkan jika editor meminta rasio 1 referensi per 10 subbab untuk 120 subbab.</p>
<h4>Batas Cakupan</h4>
<p>Dokumentasi API WebXR dan WebGPU terus diperbarui sehingga versi rilis terkini wajib dirujuk sebelum implementasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan verifikasi faktual untuk seluruh Bab 1 hingga Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip blog anonim tanpa mencantumkan tahun, penulis, atau spesifikasi resmi W3C/Khronos.</p>
</details>
</details>
