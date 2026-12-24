<h1>Blueprint Produksi Buku 22: Game AI: NPC, Pathfinding, dan Behavior Tree</h1>
<p><strong>Bidang:</strong> 08. Ilmu Komputer — 03. Grafika, Antarmuka, dan Multimedia — Pengembangan Game</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa ilmu komputer, programmer gameplay, dan desainer sistem game pemula hingga menengah yang ingin membangun kecerdasan buatan NPC yang responsif, adil, efisien, dan mudah diuji pada mesin game modern.</p>
<p><strong>Cakupan dan Batas Buku:</strong> Buku ini membahas fondasi Game AI real-time: matematika vektor dan steering behaviors, representasi graf dan NavMesh Recast/Detour, pencarian jalur (BFS, DFS, Dijkstra, A*, HPA*, JPS, Flow Field, Theta*), penghindaran tabrakan (RVO/ORCA, DetourCrowd), arsitektur keputusan (FSM, HFSM, Behavior Tree, StateTree, GOAP, Utility AI), persepsi dan memori NPC, taktik skuad dan EQS, adaptasi genre, optimasi LOD/time-slicing/pooling/paralelisme, serta pengujian dan etika desain. Buku ini tidak membahas pelatihan deep reinforcement learning, LLM dialog generatif bebas, fisika rigid-body dari nol, atau monetisasi toko aplikasi (dirujuk ke Buku 18 sampai 21).</p>
<p><strong>Jumlah Struktur:</strong> 19 bab dan 96 subbab (Bab 1: 6 subbab; Bab 2 sampai 19: masing-masing 5 subbab).</p>
<h2>Daftar Bab Buku 22</h2>
<ol>
<li>Bab 1: Fondasi Game AI dan Arsitektur Agen NPC (6 subbab)</li>
<li>Bab 2: Matematika Vektor dan Kinematika Pergerakan (5 subbab)</li>
<li>Bab 3: Steering Behaviors untuk Pergerakan Otonom (5 subbab)</li>
<li>Bab 4: Representasi Dunia dan Graf Navigasi (5 subbab)</li>
<li>Bab 5: Algoritma Pencarian Jalur Dasar (BFS, DFS, Dijkstra) (5 subbab)</li>
<li>Bab 6: Algoritma A* dan Heuristik Navigasi (5 subbab)</li>
<li>Bab 7: Optimasi Pathfinding Lanjut dan Jalur Halus (5 subbab)</li>
<li>Bab 8: Navigation Mesh (NavMesh) dengan Recast dan Detour (5 subbab)</li>
<li>Bab 9: Navigasi Kerumunan dan Penghindaran Tabrakan (5 subbab)</li>
<li>Bab 10: Finite State Machine (FSM) dan HFSM (5 subbab)</li>
<li>Bab 11: Behavior Tree: Arsitektur dan Semantik Node (5 subbab)</li>
<li>Bab 12: Pola Behavior Tree Lanjut dan Implementasi Engine (5 subbab)</li>
<li>Bab 13: Goal-Oriented Action Planning (GOAP) (5 subbab)</li>
<li>Bab 14: Utility AI dan Matematika Keputusan (5 subbab)</li>
<li>Bab 15: Sistem Persepsi, Sensor, dan Memori NPC (5 subbab)</li>
<li>Bab 16: AI Taktis, Posisi Tempur, dan Koordinasi Skuad (5 subbab)</li>
<li>Bab 17: AI untuk Beragam Genre Game (5 subbab)</li>
<li>Bab 18: Optimasi Kinerja, LOD AI, dan Skalabilitas (5 subbab)</li>
<li>Bab 19: Pengujian, Penyetelan Kesenangan, dan Etika AI (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Fondasi Game AI dan Arsitektur Agen NPC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan pijakan konseptual kecerdasan buatan khusus permainan digital, membedakannya dari riset pembelajaran mesin akademik, memetakan siklus persepsi-keputusan-aksi dalam anggaran waktu frame nyata, serta merinci batas cakupan keseluruhan buku ini terhadap buku tetangga.</p>
<details>
<summary><h3>A. Perbedaan Game AI dan AI Akademik</h3></summary>
<p><strong>Catatan:</strong> Menempatkan peran kecerdasan buatan dalam industri game sebagai pencipta pengalaman bermain yang meyakinkan, bukan pemecah optimasi murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan sasaran, batasan komputasi, dan tolok ukur keberhasilan antara Game AI dan AI akademik pada studi kasus desain musuh.</p>
<h4>Poin bahasan</h4><p>Ilusi kecerdasan (illusion of intelligence) dibandingkan akurasi optimal; keterbatasan waktu nyata (real-time budget) pada 60 fps; peran desainer game dalam membentuk keadilan dan keterbacaan perilaku NPC; taksonomi Millington (2019) yang membagi teknik menjadi movement, decision making, dan strategy.</p>
<h4>Definisi &amp; notasi</h4><p>Game AI adalah himpunan algoritma heuristik dan sistem aturan untuk mengendalikan karakter non-pemain (NPC) agar terasa responsif dan menghibur; AI akademik adalah disiplin optimasi atau inferensi statistik; frame budget adalah waktu maksimum per bingkai untuk seluruh subsistem (sekitar 16,67 ms pada 60 fps).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tujuan pengalaman pemain (menantang, adil, terbaca). 2. Tetapkan anggaran CPU khusus AI (umumnya 5% hingga 15% dari total waktu frame). 3. Pilih metode paling sederhana yang konsisten memberi respons dapat diprediksi (FSM, Behavior Tree, atau A*). 4. Verifikasi apakah perilaku NPC dapat diantisipasi pemain melalui isyarat visual atau audio (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Pada target 60 fps, total waktu satu frame adalah 1000 ms / 60 = 16,67 ms. Jika studio mengalokasikan 10% untuk AI, maka seluruh agen mendapat 1,67 ms per frame. Untuk 50 NPC aktif yang diperbarui setiap frame, rata-rata waktu maksimum per NPC adalah 1,67 ms / 50 = 0,0334 ms (33,4 mikrodetik). Latihan: hitung anggaran rata-rata per NPC pada target 30 fps (33,33 ms/frame) dengan alokasi AI 12% untuk 80 NPC aktif.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pelatihan jaringan saraf dalam (deep reinforcement learning) berskala kluster GPU, LLM generatif untuk dialog bebas, atau visi komputer dari piksel layar. Konsep arsitektur mesin game umum mengacu pada Buku 18 sampai 20.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi seluruh bab buku ini; prasyarat langsung untuk Bab 1.B (model agen) dan Bab 18 (optimasi kinerja dan LOD AI).</p>
<h4>Kesalahan umum</h4><p>Menganggap NPC terbaik adalah NPC yang selalu menang tanpa celah, padahal perilaku optimal sempurna sering terasa tidak adil dan membosankan bagi pemain.</p>
</details>
<details>
<summary><h3>B. Model Agen: Persepsi, Keputusan, dan Aksi</h3></summary>
<p><strong>Catatan:</strong> Menguraikan dekomposisi modular agen NPC menjadi tiga lapisan independen agar kode mudah diuji dan dirawat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang diagram alur data tiga tahap (sense-think-act) untuk satu tipe NPC penjaga beserta kontrak masukan dan keluarannya.</p>
<h4>Poin bahasan</h4><p>Siklus sense-think-act (persepsi, penalaran, eksekusi); pemisahan fakta dunia (world state) dari logika keputusan; antarmuka perintah gerak (steering/locomotion request); keuntungan arsitektur berlapis untuk pengujian unit tanpa menjalankan mesin grafis penuh.</p>
<h4>Definisi &amp; notasi</h4><p>Persepsi (Sense) adalah pengumpulan sinyal lingkungan terfilter; Keputusan (Think) adalah pemilihan tujuan atau tindakan berdasarkan memori dan aturan; Aksi (Act) adalah penerjemahan pilihan menjadi animasi, pergerakan fisik, atau perubahan status dunia.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan struktur data Blackboard atau persepsi untuk menyimpan status musuh terlihat, jarak, dan posisi terakhir. 2. Rancang modul Think yang hanya membaca data persepsi dan mengeluarkan enum perintah aksi (Patrol, Chase, Attack, TakeCover). 3. Teruskan perintah ke modul Act yang berinteraksi dengan komponen navigasi dan animator. 4. Jalankan uji unit dengan menyuntikkan snapshot persepsi buatan ke modul Think (Buckland, 2005; Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan satu NPC penjaga memiliki sensor penglihatan setiap 200 ms, keputusan setiap 100 ms, dan eksekusi gerak setiap 16,67 ms (60 Hz). Dalam 1 detik penuh, modul Sense berjalan 5 kali, modul Think berjalan 10 kali, dan modul Act berjalan 60 kali, sehingga total eksekusi per detik menjadi 75 pemanggilan alih-alih 180 jika ketiganya dipanggil setiap frame (penghematan 58,33%). Latihan: tentukan rasio pemanggilan dan persentase penghematan jika Sense berjalan 4 Hz, Think 12 Hz, dan Act 60 Hz.</p>
<h4>Batas Cakupan</h4><p>Tidak merinci rumus sudut pandang raycast (Bab 15) maupun detail implementasi state machine (Bab 10) dan Behavior Tree (Bab 11).</p>
<h4>Keterkaitan</h4><p>Memperluas konsep di Subbab 1.A; menjadi arsitektur referensi bagi Bab 3 (aksi gerak), Bab 10 sampai 14 (keputusan), dan Bab 15 (persepsi).</p>
<h4>Kesalahan umum</h4><p>Menempatkan panggilan raycast penglihatan dan pemindahan posisi fisik langsung di dalam kondisi transisi state, sehingga logika AI sulit diuji ulang dan rawan bocor biaya CPU.</p>
</details>
<details>
<summary><h3>C. Siklus Pembaruan Game Loop dan Anggaran Waktu</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan sinkronisasi tick AI dengan fixed timestep fisika serta variabel delta time pada frame rendering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu akumulasi tick tetap dan merancang penjadwalan AI yang deterministik lintas kecepatan frame.</p>
<h4>Poin bahasan</h4><p>Delta time (dt) variabel versus fixed timestep; accumulator pattern untuk pembaruan AI stabil; dampak frame spike terhadap stabilitas steering dan prediksi gerak; pengelompokan prioritas agen (staggered update) untuk menghindari lonjakan beban serentak.</p>
<h4>Definisi &amp; notasi</h4><p>Delta time (dt) adalah selisih waktu antar frame dalam detik; fixed timestep (dt_fix) adalah interval konstan pembaruan simulasi (misal 0,05 detik untuk tick AI 20 Hz); staggered update adalah pembagian jadwal agen ke beberapa keranjang frame.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Akumulasi waktu nyata dt ke variabel accumulator setiap frame. 2. Selama accumulator ≥ dt_fix, jalankan satu langkah simulasi AI dengan dt_fix dan kurangi accumulator sebesar dt_fix. 3. Terapkan batas langkah maksimum per frame untuk mencegah spiral kematian (spiral of death). 4. Sebar N agen ke dalam K slot frame menggunakan indeks (id_agen mod K) agar beban CPU merata (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah game memiliki 120 NPC yang masing-masing membutuhkan 0,04 ms untuk pembaruan AI. Jika semuanya diperbarui pada frame yang sama, terjadi lonjakan 4,80 ms. Dengan staggered update dibagi ke K = 6 slot frame (setiap NPC diperbarui 10 Hz pada target 60 fps), tiap frame hanya memproses 120 / 6 = 20 NPC dengan biaya 20 x 0,04 ms = 0,80 ms. Latihan: jika anggaran AI hanya 0,60 ms per frame untuk 150 NPC berbiaya 0,03 ms per agen, tentukan jumlah slot K minimum.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detail sinkronisasi jaringan server-klien atau rollback netcode multipemain.</p>
<h4>Keterkaitan</h4><p>Mendukung penerapan kinematika gerak pada Bab 2 dan penjadwalan time-slicing serta LOD pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menggunakan variabel dt langsung tanpa batas atas (clamping) saat game terjeda di debugger, sehingga agen melompat menembus dinding pada frame pertama setelah dilanjutkan.</p>
</details>
<details>
<summary><h3>D. Pemisahan Logika AI dari Animasi dan Fisika</h3></summary>
<p><strong>Catatan:</strong> Membahas batas tanggung jawab antara otak AI, sistem navigasi, motor karakter fisik, dan pengendali animasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan kontrak sinyal dua arah antara pengambil keputusan AI dan sistem locomotion berbasis animasi tanpa kopling ketat.</p>
<h4>Poin bahasan</h4><p>Arsitektur controller-pawn (seperti pada Unreal Engine) dan komponen terpisah (seperti pada Unity); root motion versus code-driven movement; event callback animasi (anim notify) untuk jendela serangan dan pemulihan; pencegahan kondisi desinkronisasi saat agen terkena stagger atau ragdoll.</p>
<h4>Definisi &amp; notasi</h4><p>Root motion adalah pergeseran posisi karakter yang bersumber dari kurva perpindahan klip animasi; anim notify adalah penanda waktu pada timeline animasi untuk memicu logika permainan seperti hitbox atau suara langkah; state interlock adalah penguncian perintah AI saat karakter berada dalam animasi tidak terinterupsi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Biarkan AI hanya menetapkan target posisi, vektor kecepatan yang diinginkan, atau niat serangan. 2. Teruskan niat tersebut ke motor gerak dan state machine animasi. 3. Tangani animasi serangan/terpental melalui event selesai (completion callback) untuk membuka kembali hak keputusan AI. 4. Sediakan mekanisme pembatalan aman (cancellation token) bila NPC mati di tengah eksekusi aksi (Rabin, 2020; Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Seorang prajurit NPC memiliki klip serangan berdurasi 1,2 detik: fase wind-up 0,4 detik, fase aktif hitbox 0,25 detik, dan fase recovery 0,55 detik. Jika modul AI hanya mengecek cooldown 1,0 detik tanpa state interlock, AI dapat memicu serangan kedua 0,2 detik sebelum recovery berakhir (saat 83,33% animasi berjalan), memutus pose karakter secara tidak wajar. Latihan: rancang tabel status interlock untuk aksi dash berdurasi 0,6 detik dengan jeda aktif 0,15 detik hingga 0,35 detik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rigging tulang 3D, blend space shader, atau teknik inverse kinematics tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Menjadi penghubung antara modul aksi pada Subbab 1.B dengan penerapan NavMesh di Bab 8 dan pengendalian serangan di Bab 17.B.</p>
<h4>Kesalahan umum</h4><p>Menghitung jarak serangan hanya berdasarkan durasi timer skrip sambil mengabaikan panjang aktual klip animasi, sehingga tebasan terlihat meleset atau mengenai pemain sebelum senjata diayunkan.</p>
</details>
<details>
<summary><h3>E. Pengalaman Pemain, Keterbacaan, dan Keadilan Persepsi</h3></summary>
<p><strong>Catatan:</strong> Menyajikan prinsip desain agar kecerdasan NPC mudah dipahami dan terasa seru dilawan oleh manusia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang tanda bahaya (telegraphing), jeda reaksi manusiawi, dan variasi perilaku untuk mencegah kesan NPC robotik atau curang.</p>
<h4>Poin bahasan</h4><p>Keterbacaan (readability) niat NPC melalui postur, efek suara, dan dialog singkat; waktu reaksi manusiawi versus respons instan 0 ms; penalti akurasi pada tembakan pertama untuk memberi kesempatan menghindar; komunikasi internal antar-NPC (bark) yang membuat pemain merasa AI benar-benar bekerja sama (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Telegraphing adalah isyarat visual atau audio sebelum aksi berbahaya dieksekusi; reaction delay adalah jeda buatan antara deteksi stimulus dan dimulainya aksi balasan; bark adalah frasa suara atau teks singkat yang mencerminkan perubahan state AI.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan jeda reaksi yang wajar (misal 250 ms hingga 500 ms setelah target terlihat). 2. Tambahkan animasi atau audio telegraph minimal 300 ms sebelum serangan berdampak besar. 3. Terapkan fungsi akurasi bertahap yang meningkat selama target diam di ruang terbuka. 4. Pasangkan bark singkat pada transisi kritis seperti masuk mode siaga, berpencar, atau kehilangan jejak (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam uji tembak FPS, jika NPC menembak instan dengan akurasi 90% saat pemain muncul di sudut lorong, peluang pemain bertahan setelah 2 tembakan hanya 0,1 x 0,1 = 1% (0,01). Dengan menerapkan penalti akurasi tembakan pertama sebesar 20% dan tembakan kedua 45%, peluang pemain selamat dari dua tembakan pertama naik menjadi 0,80 x 0,55 = 44% sehingga pemain punya ruang bereaksi berlindung. Latihan: hitung peluang bertahan tiga tembakan jika akurasi berurutan adalah 15%, 35%, dan 60%.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori psikologi kognitif klinis atau narasi percabangan dialog RPG secara mendalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi prinsip desain Bab 1.A dan diterapkan langsung pada AI bos (Bab 17.B) serta etika keadilan (Bab 19.D).</p>
<h4>Kesalahan umum</h4><p>Membuat NPC memiliki indra omni-prescience (tahu posisi pemain di balik dinding) tanpa memberi petunjuk visual, sehingga pemain merasa permainan berbuat curang.</p>
</details>
<details>
<summary><h3>F. Batas Cakupan dan Peta Jalan Buku</h3></summary>
<p><strong>Catatan:</strong> Menyajikan struktur belajar dari kinematika gerak hingga AI taktis serta pembedaan tegas dari materi buku tetangga di rumpun Pengembangan Game.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih urutan bab yang relevan sesuai peran (programmer gameplay, desainer sistem, atau technical artist) dan menghindari duplikasi materi.</p>
<h4>Poin bahasan</h4><p>Empat pilar buku: Pergerakan dan Steering (Bab 2–3), Pencarian Jalur dan NavMesh (Bab 4–9), Arsitektur Keputusan (Bab 10–14), serta Persepsi, Taktik, dan Produksi (Bab 15–19); pemisahan dari arsitektur engine umum (Buku 18), C# Unity (Buku 19), Blueprint/C++ Unreal (Buku 20), dan monetisasi (Buku 21).</p>
<h4>Definisi &amp; notasi</h4><p>Jalur navigasi (pathfinding) adalah penemuan lintasan global pada graf atau NavMesh; pengambilan keputusan (decision making) adalah pemilihan perilaku tingkat tinggi; AI taktis adalah penalaran spasial berkelompok di lingkungan tempur.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pemula disarankan mengikuti urutan linear Bab 1 sampai Bab 11 lalu Bab 15 dan 19. 2. Programmer navigasi dapat fokus pada Bab 4 sampai Bab 9 dan Bab 18. 3. Desainer AI tempur dapat memprioritaskan Bab 10 sampai Bab 17. 4. Rujuk dokumentasi Unity atau Unreal resmi saat menerjemahkan pseudocode ke API versi engine yang dipakai (Millington, 2019; Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Sebagai pemetaan proyek mini berdurasi 6 minggu untuk satu game stealth 3D: minggu 1 membangun Bab 2–3 (steering), minggu 2 membangun Bab 6 dan 8 (NavMesh), minggu 3 membangun Bab 10–11 (FSM dan Behavior Tree), minggu 4 membangun Bab 15 (sensor FOV), minggu 5 membangun Bab 16–17 (token skuad dan stealth), minggu 6 membangun Bab 18–19 (profiling dan playtest). Latihan: susun jadwal 4 minggu untuk prototipe RTS sederhana menggunakan daftar bab buku ini.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman shader grafis, fisika rigid-body dari nol, atau monetisasi toko aplikasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi indeks navigasi bagi Bab 2 hingga Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengimplementasikan GOAP atau Utility AI sebelum memiliki representasi navigasi dan lapisan aksi gerak yang stabil.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Matematika Vektor dan Kinematika Pergerakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi aljabar vektor dan kinematika dua serta tiga dimensi yang diperlukan untuk menggerakkan agen NPC secara halus, menghitung jarak, orientasi hadap, dan batas akselerasi sebelum memasuki perilaku steering.</p>
<details>
<summary><h3>A. Ruang Koordinat, Jarak, dan Normalisasi Vektor</h3></summary>
<p><strong>Catatan:</strong> Memastikan ketepatan operasi vektor posisi, arah, dan panjang untuk seluruh kalkulasi navigasi dan sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung vektor selisih, panjang Euclidean, jarak kuadrat untuk optimasi, dan vektor satuan arah gerak.</p>
<h4>Poin bahasan</h4><p>Konvensi sumbu kanan versus kiri pada mesin game; vektor perpindahan D = P_target - P_agen; optimasi perbandingan jarak kuadrat (squared distance) guna menghindari fungsi akar kuadrat sqrt; normalisasi vektor dan penanganan vektor nol (epsilon guard).</p>
<h4>Definisi &amp; notasi</h4><p>Vektor posisi P = (x, y, z); panjang (magnitudo) |v| = sqrt(x^2 + y^2 + z^2); jarak kuadrat d^2 = dx^2 + dy^2 + dz^2; vektor satuan v_hat = v / |v| untuk |v| lebih dari epsilon.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih posisi D = T - A. 2. Untuk sekadar membandingkan apakah target dalam radius R, bandingkan D_x^2 + D_y^2 ≤ R^2 tanpa akar kuadrat. 3. Jika butuh arah murni, hitung L = |D|. 4. Jika L lebih dari 0,0001, bagi setiap komponen D dengan L; jika tidak, kembalikan vektor nol (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Agen berada di A = (2, 4) dan target di T = (14, 9). Vektor selisih D = (12, 5). Jarak kuadrat adalah 12^2 + 5^2 = 144 + 25 = 169. Panjang sebenarnya adalah sqrt(169) = 13 unit. Vektor arah satuan D_hat = (12/13, 5/13) = (0,9231; 0,3846). Jika radius deteksi R = 15, cek 169 ≤ 225 bernilai benar tanpa memanggil sqrt. Latihan: hitung vektor satuan dan jarak kuadrat dari A = (-3, 7) ke T = (5, 1).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas transformasi matriks 4x4 proyeksi kamera atau kuaternion tingkat lanjut untuk skeletal animation.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung bagi Subbab 2.B (dot product) dan seluruh algoritma Steering pada Bab 3.</p>
<h4>Kesalahan umum</h4><p>Melakukan pembagian vektor dengan panjang 0 saat agen tepat berada di titik target, memicu nilai NaN yang merusak posisi seluruh subsistem AI.</p>
</details>
<details>
<summary><h3>B. Dot Product dan Cross Product untuk Orientasi</h3></summary>
<p><strong>Catatan:</strong> Menggunakan perkalian titik dan silang untuk menentukan apakah target berada di depan, belakang, kiri, atau kanan agen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung sudut relatif terhadap arah hadap NPC serta menentukan arah putar terpendek menuju target.</p>
<h4>Poin bahasan</h4><p>Dot product sebagai proyeksi dan kosinus sudut antara dua vektor satuan; uji kerucut pandang (FOV) berbasis ambang kosinus tanpa fungsi trigonometri acos; cross product 3D (dan determinan 2D) untuk menentukan sisi kiri atau kanan; efisiensi komputasi dibandingkan fungsi atan2.</p>
<h4>Definisi &amp; notasi</h4><p>Dot product u . v = |u||v| cos(theta) = u_x v_x + u_y v_y; cross product 2D (determinan) u x v = u_x v_y - u_y v_x.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Normalisasi vektor hadap agen F dan vektor arah ke target T_dir. 2. Hitung d = F . T_dir. 3. Bandingkan d ≥ cos(FOV / 2) untuk uji penglihatan cepat. 4. Hitung s = F_x T_dir_y - F_y T_dir_x; tanda positif atau negatif (sesuai konvensi tangan sumbu engine) menunjukkan apakah target berada di kiri atau kanan (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Agen memiliki arah hadap F = (1, 0) dan sudut pandang penuh FOV = 90 derajat (setengah sudut 45 derajat, sehingga cos(45) = 0,7071). Target berada pada arah T_dir = (0,8; 0,6). Nilai dot product adalah 1(0,8) + 0(0,6) = 0,80. Karena 0,80 ≥ 0,7071, target masuk dalam kerucut pandang. Nilai cross product 2D adalah 1(0,6) - 0(0,8) = 0,60 (positif, artinya di sisi berlawanan jarum jam pada sistem sumbu kanan). Latihan: uji apakah target di arah (0,5; -0,866) terlihat pada FOV 120 derajat.</p>
<h4>Batas Cakupan</h4><p>Pembahasan raycast oklusi dan sensor suara ditangani pada Bab 15.</p>
<h4>Keterkaitan</h4><p>Memakai vektor satuan dari Subbab 2.A; dipakai kembali untuk steering (Bab 3) dan sensor penglihatan (Bab 15.A).</p>
<h4>Kesalahan umum</h4><p>Membandingkan hasil dot product dengan sudut dalam derajat atau radian langsung alih-alih nilai kosinus setengah sudut FOV.</p>
</details>
<details>
<summary><h3>C. Kinematika Posisi, Kecepatan, dan Percepatan</h3></summary>
<p><strong>Catatan:</strong> Menerapkan integrasi Euler semi-implisit untuk memperbarui posisi agen dari gaya steering yang dihitung AI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis langkah pembaruan kinematika stabil dengan batas kecepatan maksimum dan akselerasi terukur.</p>
<h4>Poin bahasan</h4><p>Variabel status kinematik (posisi, kecepatan, orientasi, kecepatan sudut); integrasi Euler eksplisit versus semi-implisit (symplectic Euler); pemangkasan vektor (truncate/clamp) terhadap max_speed dan max_force; massa agen untuk membedakan inersia unit ringan dan berat.</p>
<h4>Definisi &amp; notasi</h4><p>a = F / m; v_baru = clamp(v_lama + a * dt, max_speed); p_baru = p_lama + v_baru * dt.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Akumulasi seluruh vektor gaya steering ke F. 2. Bagi F dengan massa m untuk memperoleh percepatan a (batasi dengan max_accel bila perlu). 3. Perbarui kecepatan v dengan a * dt, lalu potong panjang v agar tidak melebihi max_speed. 4. Perbarui posisi p menggunakan v_baru * dt (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tank NPC bermassa m = 4 kg (satuan simulasi) menerima gaya dorong F = (24, 0) N pada dt = 0,1 detik. Percepatan a = 24 / 4 = 6 m/s^2. Jika kecepatan awal v = (5, 0) m/s dan max_speed = 5,5 m/s, maka v sementara = (5 + 6*0,1; 0) = (5,6; 0), lalu dipangkas menjadi v_baru = (5,5; 0) m/s. Posisi awal (10, 0) bergeser menjadi (10 + 5,5*0,1; 0) = (10,55; 0). Latihan: hitung kecepatan dan posisi setelah dua langkah dt = 0,2 s jika massa m = 2 kg dan gaya (10, 0) N tanpa batas kecepatan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup integrasi Runge-Kutta orde 4 atau simulasi tabrakan benda kaku (rigid-body solver).</p>
<h4>Keterkaitan</h4><p>Menjadi mesin pembaruan posisi bagi semua perilaku steering pada Bab 3.</p>
<h4>Kesalahan umum</h4><p>Memakai v_lama untuk memperbarui posisi lalu baru memperbarui kecepatan, yang menghasilkan energi artifisial lebih besar pada simulasi gerak melingkar.</p>
</details>
<details>
<summary><h3>D. Rotasi dan Interpolasi Sudut</h3></summary>
<p><strong>Catatan:</strong> Mengendalikan perputaran tubuh agen agar halus dan tidak berputar melewati lintasan sudut terpanjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung selisih sudut terpendek pada rentang -pi hingga pi serta menerapkan interpolasi sudut linier dan terbatas kecepatan.</p>
<h4>Poin bahasan</h4><p>Masalah wrap-around antara 359 derajat dan 1 derajat; normalisasi selisih sudut ke rentang (-180, 180] derajat; penggunaan slerp atau rotasi dengan max_angular_speed; orientasi otomatis menghadap arah gerak versus target bidikan (strafing).</p>
<h4>Definisi &amp; notasi</h4><p>delta = wrap_pi(theta_target - theta_saat_ini); theta_baru = theta_saat_ini + clamp(delta, -w_max * dt, w_max * dt).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung sudut target theta_target dari vektor arah menggunakan atan2(y, x). 2. Kurangi sudut saat ini untuk mendapat delta mentah. 3. Bungkus delta ke rentang [-pi, pi] (atau [-180, 180] derajat). 4. Batasi besar perubahan per tick oleh kecepatan putar maksimum w_max * dt, lalu tambahkan ke orientasi agen (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Agen menghadap 350 derajat dan target berada di 15 derajat. Selisih mentah adalah 15 - 350 = -335 derajat. Setelah dinormalisasi ke (-180, 180], selisih terpendek menjadi +25 derajat (berputar searah rentang positif 25 derajat, bukan -335 derajat). Jika w_max = 120 derajat/detik dan dt = 0,1 detik, langkah putar maksimum adalah 12 derajat, sehingga orientasi baru = (350 + 12) mod 360 = 2 derajat. Latihan: tentukan sudut baru jika hadap 20 derajat, target 300 derajat, w_max = 90 derajat/detik, dan dt = 0,25 detik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pencegahan gimbal lock 3D dengan aljabar kuaternion penuh untuk pesawat ruang angkasa.</p>
<h4>Keterkaitan</h4><p>Melengkapi kinematika translasi Subbab 2.C dan dipakai saat membidik di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Melakukan interpolasi linear biasa pada derajat dari 350 ke 10 sehingga NPC berputar 340 derajat ke arah yang salah.</p>
</details>
<details>
<summary><h3>E. Batas Kecepatan, Perlambatan, dan Redaman</h3></summary>
<p><strong>Catatan:</strong> Mengendalikan fase berhenti agen agar tidak berosilasi bolak-balik di sekitar titik tujuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan radius perlambatan proporsional dan koefisien redaman (damping) pada gerak menuju titik henti.</p>
<h4>Poin bahasan</h4><p>Target radius (jarak berhenti) versus slow radius (jarak mulai mengerem); skala kecepatan linear berdasarkan jarak tersisa; gaya gesek atau redaman artifisial agar agen berhenti mulus saat tidak ada gaya steering aktif; parameter toleransi kedatangan (arrival epsilon).</p>
<h4>Definisi &amp; notasi</h4><p>v_ideal = max_speed * (d / R_slow) untuk R_stop kurang dari d kurang dari R_slow; v_ideal = 0 untuk d ≤ R_stop; redaman v_baru = v * (1 - c_damp * dt).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak d ke titik tujuan. 2. Jika d ≤ R_stop, tetapkan kecepatan yang diinginkan ke nol. 3. Jika d kurang dari R_slow, turunkan target kecepatan secara linear proporsional terhadap d / R_slow. 4. Hitung gaya steering sebagai (v_desired - v_current) / time_to_target (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Agen memiliki max_speed = 8 m/s, R_stop = 0,5 m, dan R_slow = 4,0 m. Saat berada di jarak d = 2,5 m dari tujuan, kecepatan idealnya adalah 8 * (2,5 / 4,0) = 5,0 m/s. Jika kecepatan saat ini masih 7,0 m/s dan time_to_target = 0,25 s, besar perlambatan yang diperlukan adalah (5,0 - 7,0) / 0,25 = -8,0 m/s^2. Latihan: hitung kecepatan ideal dan percepatan pengereman jika d = 1,2 m, max_speed = 10 m/s, R_slow = 5 m, kecepatan saat ini 4 m/s, dan time_to_target = 0,2 s.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas suspensi fisika kendaraan bermotor atau simulasi drift ban.</p>
<h4>Keterkaitan</h4><p>Menjadi transisi langsung ke implementasi perilaku Arrive pada Bab 3.A.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan R_stop sehingga agen terus bergerak maju-mundur melewati titik tujuan karena gaya koreksi terlalu besar dibanding jarak sisa.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Steering Behaviors untuk Pergerakan Otonom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan keluarga algoritma steering berbasis gaya (force-based) maupun context steering yang mengubah keputusan arah menjadi pergerakan alami, termasuk pengejaran dinamis, penghindaran rintangan lokal, serta koordinasi kawanan (flocking).</p>
<details>
<summary><h3>A. Seek, Flee, dan Arrive</h3></summary>
<p><strong>Catatan:</strong> Menguasai tiga perilaku steering dasar untuk mendekat, menjauh, dan berhenti akurat pada target statis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus vektor steering Seek, Flee, dan Arrive serta memilih parameter radius optimal.</p>
<h4>Poin bahasan</h4><p>Seek sebagai gaya dorong konstan menuju target; Flee sebagai kebalikan Seek yang diaktifkan hanya dalam panic distance; Arrive dengan profil perlambatan mulus; perbedaan kecepatan respons berdasarkan max_force.</p>
<h4>Definisi &amp; notasi</h4><p>F_seek = normalize(T - P) * max_speed - v; F_flee = normalize(P - T) * max_speed - v.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung vektor arah menuju atau menjauhi target. 2. Skala vektor ke max_speed (atau skala proporsional pada Arrive). 3. Kurangi kecepatan saat ini v untuk mendapatkan gaya koreksi steering. 4. Pangkas gaya agar tidak melebihi max_force dan teruskan ke integrator Bab 2.C (Buckland, 2005; Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Agen di P = (0, 0) berkecepatan v = (2, 0) m/s dengan max_speed = 6 m/s mengejar target di T = (0, 5). Vektor arah satuan adalah (0, 1), sehingga v_desired = (0, 6). Gaya steering Seek adalah (0, 6) - (2, 0) = (-2, 6). Besarnya adalah sqrt(4 + 36) = 6,32 N; jika max_force = 5 N, gaya dipangkas menjadi (-1,58; 4,74) N. Latihan: hitung gaya Flee yang dipangkas jika agen di (3, 4) lari dari target di (0, 0) dengan v = (0, 0), max_speed = 5 m/s, dan max_force = 4 N.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan lintasan memutari tembok panjang (diselesaikan oleh pathfinding Bab 5–8).</p>
<h4>Keterkaitan</h4><p>Dibangun di atas kinematika Bab 2 dan digunakan oleh pengikut jalur di Bab 7 serta DetourCrowd di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menyamakan gaya Flee tanpa batas jarak panic sehingga musuh terus berlari hingga ke ujung peta meskipun pemain sudah jauh tertinggal.</p>
</details>
<details>
<summary><h3>B. Pursue, Evade, dan Prediksi Intersepsi</h3></summary>
<p><strong>Catatan:</strong> Meningkatkan kecerdasan kejar-kejaran dengan memprediksi posisi masa depan target bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pandang ke depan (look-ahead time) dinamis untuk mencegat target dan menghindarinya secara realistis.</p>
<h4>Poin bahasan</h4><p>Masalah mengejar ekor (tail-chasing) pada Seek murni; perhitungan look_ahead berbasis jarak dibagi jumlah kecepatan; batas maksimum look_ahead untuk menghindari prediksi berlebihan saat target berbelok tajam; penerapan simetris pada Evade.</p>
<h4>Definisi &amp; notasi</h4><p>t_look = min(t_max, |T - P| / (max_speed + |v_T|)); P_pred = T + v_T * t_look.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak d antara pengejar dan target. 2. Tentukan waktu prediksi t_look = d / (v_max_agen + |v_target|), dibatasi t_max (misal 1,5 s). 3. Proyeksikan posisi target P_pred = T + v_target * t_look. 4. Jalankan perilaku Seek ke P_pred (untuk Pursue) atau Flee dari P_pred (untuk Evade) (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Pengejar di (0, 0) dengan max_speed = 8 m/s membidik target di (20, 0) yang berlari ke atas dengan v_target = (0, 4) m/s. Jarak d = 20 m. Nilai t_look = 20 / (8 + 4) = 1,67 detik. Jika t_max = 1,5 detik, kita batasi t_look = 1,5 s sehingga P_pred = (20, 0) + (0, 4)*1,5 = (20, 6). Pengejar mengarah diagonal ke (20, 6) alih-alih mengejar (20, 0). Latihan: hitung P_pred tanpa pembatasan t_max jika d = 15 m, max_speed = 6 m/s, dan target bergerak (0, 9) m/s dari (15, 0).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas balistik proyektil dengan gravitasi atau hambatan udara.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab 3.A; berguna untuk AI pengejar kendaraan dan intersepsi olahraga di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai t_look konstan besar sehingga saat target berada sangat dekat, titik prediksi justru terlempar jauh ke belakang bahu target.</p>
</details>
<details>
<summary><h3>C. Wander dan Obstacle Avoidance dengan Whiskers</h3></summary>
<p><strong>Catatan:</strong> Menambahkan gerak jelajah organik sekaligus mekanisme penghindaran tembok lokal menggunakan berkas sinar deteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun perilaku Wander berbasis lingkaran imajiner serta raycast multi-whisker untuk berbelok sebelum menabrak rintangan.</p>
<h4>Poin bahasan</h4><p>Lingkaran Wander di depan agen dengan perpindahan jitter acak agar arah tidak bergetar kasar; susunan 3 whisker (tengah panjang, kiri/kanan lebih pendek bersudut 30–45 derajat); gaya tolak normal permukaan (surface normal avoidance); pencegahan gerak macet di sudut cekung.</p>
<h4>Definisi &amp; notasi</h4><p>T_wander = P + F_hat * d_circle + (cos(alpha), sin(alpha)) * r_circle; F_avoid = N_hit * k_avoid * (1 - d_hit / L_whisker).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proyeksikan lingkaran radius r_circle pada jarak d_circle di depan agen, lalu geser sudut alpha secara acak kecil tiap frame untuk Wander. 2. Tembakkan 3 sinar deteksi dari posisi agen ke arah depan dan serong kiri/kanan. 3. Jika sinar mengenai penghalang pada jarak d_hit, terapkan gaya dorong sepanjang normal permukaan proporsional terhadap kedekatan tabrakan. 4. Beri prioritas tinggi pada gaya penghindaran agar agen tidak menembus tembok (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah whisker depan memiliki panjang L = 5 m dan mendeteksi dinding tepat di jarak d_hit = 1,5 m dengan normal permukaan N = (-1, 0) serta konstanta gaya k_avoid = 20 N. Rasio kedekatan adalah 1 - (1,5 / 5) = 0,70. Gaya tolak yang dihasilkan adalah (-1, 0) * 20 * 0,70 = (-14, 0) N. Latihan: hitung gaya tolak jika dinding berada pada jarak 3,5 m dengan L = 6 m dan k_avoid = 18 N.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penghindaran tabrakan multi-agen berbasis ruang kecepatan RVO/ORCA (dibahas di Bab 9.B).</p>
<h4>Keterkaitan</h4><p>Dipakai sebagai lapisan pertahanan akhir bagi pergerakan NPC lokal pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menghasilkan vektor acak baru penuh untuk Wander setiap frame tanpa lingkaran proyeksi, menyebabkan agen hanya bergetar di tempat.</p>
</details>
<details>
<summary><h3>D. Flocking Reynolds: Separation, Alignment, dan Cohesion</h3></summary>
<p><strong>Catatan:</strong> Mensimulasikan pergerakan kawanan burung, ikan, atau pasukan dengan tiga aturan lokal sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan ketiga aturan Craig Reynolds beserta pembobotan relatif dan radius tetangga masing-masing.</p>
<h4>Poin bahasan</h4><p>Tiga aturan dasar: Separation (menjauh dari tetangga terlalu dekat), Alignment (menyamakan arah kecepatan rata-rata), Cohesion (bergerak menuju pusat massa tetangga); penggunaan spatial hash grid agar kompleksitas pencarian tetangga tidak O(N^2).</p>
<h4>Definisi &amp; notasi</h4><p>F_sep = sum((P - P_i) / |P - P_i|^2); F_ali = avg(v_i) - v; F_coh = avg(P_i) - P.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan seluruh tetangga dalam radius persepsi R_neighbor menggunakan spatial grid. 2. Hitung vektor Separation yang berbanding terbalik dengan jarak ke tetangga dalam radius R_sep. 3. Hitung rata-rata kecepatan tetangga untuk Alignment dan pusat massa untuk Cohesion. 4. Gabungkan dengan bobot khusus (umumnya bobot Separation paling tinggi) lalu pangkas terhadap max_force (Millington, 2019; Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah agen di P = (5, 5) memiliki dua tetangga: N1 di (3, 5) dengan v1 = (0, 4) dan N2 di (5, 9) dengan v2 = (2, 4). Pusat massa tetangga adalah ((3+5)/2, (5+9)/2) = (4, 7), sehingga arah Cohesion adalah (4, 7) - (5, 5) = (-1, 2). Rata-rata kecepatan tetangga adalah (1, 4). Jika agen bergerak dengan v = (1, 2), maka gaya Alignment adalah (1, 4) - (1, 2) = (0, 2). Latihan: hitung vektor Cohesion dan Alignment untuk tiga tetangga di (0,0), (6,0), (3,6) dari agen di (3,1).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas animasi skeletal massal pada GPU atau simulasi fluida fisika.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar gerak formasi dan kerumunan pada Bab 9.C.</p>
<h4>Kesalahan umum</h4><p>Memakai bobot Cohesion lebih besar daripada Separation sehingga seluruh anggota kawanan menumpuk menjadi satu titik geometris.</p>
</details>
<details>
<summary><h3>E. Penggabungan Gaya dan Context Steering</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pendekatan penjumlahan gaya klasik dengan peta arah minat-bahaya (Context Steering) yang lebih stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan prioritized blending serta menyusun interest map dan danger map untuk memilih arah gerak bebas getaran.</p>
<h4>Poin bahasan</h4><p>Kelemahan weighted sum ketika dua gaya berlawanan saling meniadakan; prioritized dithering / truncated running sum; arsitektur Context Steering (Fray dalam Rabin, 2020) menggunakan slot arah melingkar (misal 8 atau 16 slot); masking slot bahaya sebelum memilih arah puncak.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap slot arah i dalam 0..S-1: score[i] = interest[i] * (1 - danger[i]) atau nol jika danger[i] lebih dari threshold.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun array S arah satuan merata pada lingkaran 360 derajat (misal S = 8). 2. Isi interest[i] dengan dot product arah slot terhadap target. 3. Isi danger[i] dari kedekatan rintangan atau agen lain pada slot tersebut. 4. Kurangi atau buang slot yang bahayanya tinggi, pilih slot dengan skor tertinggi, lalu lakukan interpolasi halus antar-slot tetangga (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah Context Map 8 slot memiliki slot Timur (interest 0,95; danger 0,85), Timur Laut (interest 0,75; danger 0,10), dan Tenggara (interest 0,75; danger 0,40). Dengan rumus penalti linear interest * (1 - danger): skor Timur = 0,95 * 0,15 = 0,1425; Timur Laut = 0,75 * 0,90 = 0,6750; Tenggara = 0,75 * 0,60 = 0,4500. Agen memilih belok mulus ke Timur Laut tanpa tersangkut di depan rintangan Timur. Latihan: hitung skor ketiga slot jika bahaya Timur turun menjadi 0,20.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup optimasi pemetaan arah 3D penuh pada ruang bebas tanpa gravitasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dan menyempurnakan pilihan gerak lokal sebelum beralih ke navigasi global pada Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan penjumlahan gaya linear sederhana pada koridor sempit sehingga gaya dinding kiri dan kanan memicu osilasi zigzag terus-menerus.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Representasi Dunia dan Graf Navigasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerjemahkan geometri level permainan menjadi struktur data graf matematika agar algoritma pencarian jalur dapat menemukan lintasan lintas rintangan secara akurat dan hemat memori.</p>
<details>
<summary><h3>A. Grid Berbobot versus Waypoint Graph</h3></summary>
<p><strong>Catatan:</strong> Membandingkan struktur grid seragam berbasis petak dengan graf simpul manual (waypoint) dari sisi ketelitian dan biaya pemeliharaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih representasi graf paling tepat berdasarkan genre game, ukuran peta, dan dinamika lingkungan.</p>
<h4>Poin bahasan</h4><p>Grid 4-arah (von Neumann) dan 8-arah (Moore); keuntungan grid pada game strategi (RTS/taktikal) dan peta prosedural; waypoint graph untuk level koridor atau balap; masalah jalur kaku dan penyimpangan dinding pada waypoint yang jarang.</p>
<h4>Definisi &amp; notasi</h4><p>Graf G = (V, E, w) dengan himpunan simpul V, sisi E, dan fungsi bobot biaya w(u, v) lebih dari 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah peta berbentuk petak diskrit atau ruang 3D bebas. 2. Gunakan grid jika konstruksi peta sering berubah saat runtime dan ukuran agen seragam. 3. Gunakan waypoint hanya untuk ruang kecil yang terstruktur atau rute kendaraan berjalur tetap. 4. Catat kebutuhan memori |V| dan rata-rata derajat sisi deg(v) sebelum membangun graf (Millington, 2019; Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Peta persegi berukuran 100 x 100 petak memiliki 10.000 simpul. Pada konektivitas 4-arah (tanpa tepi), rata-rata derajat mendekati 4 sehingga terdapat sekitar 19.800 sisi tak berarah. Pada konektivitas 8-arah, jumlah sisi naik hampir dua kali lipat menjadi sekitar 39.402 sisi, meningkatkan konsumsi memori dan waktu pencarian jalur. Latihan: hitung total simpul dan perkiraan batas atas sisi tak berarah untuk grid 60 x 40 dengan konektivitas 4-arah.</p>
<h4>Batas Cakupan</h4><p>Belum membahas generasi otomatis NavMesh poligonal (dibahas mendalam di Bab 8).</p>
<h4>Keterkaitan</h4><p>Membuka blok pencarian jalur (Bab 4 sampai Bab 9) dan menjadi prasyarat bagi algoritma graf pada Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menempatkan waypoint tepat menempel pada sudut dinding sehingga agen ber-radius besar selalu tersangkut saat mencoba memotong tikungan.</p>
</details>
<details>
<summary><h3>B. Struktur Adjacency List dan Memori Graf</h3></summary>
<p><strong>Catatan:</strong> Memilih representasi memori graf yang ringkas dan ramah cache untuk memenuhi anggaran memori konsol dan mobile.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan penggunaan memori antara adjacency matrix dan adjacency list pada graf permainan yang jarang (sparse).</p>
<h4>Poin bahasan</h4><p>Adjacency matrix O(|V|^2) versus adjacency list O(|V| + |E|); array terkompresi Compressed Sparse Row (CSR) untuk cache locality; penyimpan indeks integer 16-bit atau 32-bit; biaya iterasi tetangga pada graf sparse.</p>
<h4>Definisi &amp; notasi</h4><p>Memori matrix = |V|^2 * sizeof(entry); memori list = |V| * sizeof(ptr) + 2|E| * sizeof(edge_record) untuk graf tak berarah.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio kepadatan graf rho = 2|E| / (|V| * (|V| - 1)). 2. Jika rho kurang dari 0,1 (umum pada hampir semua peta game), hindari adjacency matrix. 3. Simpan daftar tetangga secara kontigu dalam satu array datar (flat CSR) untuk meminimalkan cache miss CPU. 4. Sediakan peta bit (bitmask) terpisah untuk status petak dapat dilalui (walkable) (Buckland, 2005; Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk peta 10.000 simpul dengan 39.000 sisi tak berarah, adjacency matrix bertipe float 4 byte membutuhkan 10.000^2 * 4 byte = 400 MB RAM. Dengan adjacency list (4 byte offset + 8 byte per rekaman sisi berarah), memori hanya 10.000 * 4 + 78.000 * 8 = 664.000 byte (sekitar 648 KB), lebih hemat lebih dari 600 kali lipat. Latihan: hitung kebutuhan memori kedua struktur untuk 2.500 simpul dengan 9.500 sisi tak berarah.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas basis data graf terdistribusi atau indeks spasial geospasial.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar struktur data efisien bagi implementasi Dijkstra (Bab 5.C) dan A* (Bab 6.D).</p>
<h4>Kesalahan umum</h4><p>Menggunakan objek kelas berpointer dinamis terpisah untuk setiap simpul pada peta besar sehingga garbage collector memicu jeda frame.</p>
</details>
<details>
<summary><h3>C. Kuantisasi Koordinat Dunia ke Simpul</h3></summary>
<p><strong>Catatan:</strong> Mengonversi posisi floating-point kontinu agen di dunia game menjadi indeks simpul graf dan sebaliknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis fungsi world-to-node dan node-to-world yang tahan terhadap koordinat negatif dan posisi di luar batas peta.</p>
<h4>Poin bahasan</h4><p>Offset titik asal peta (origin offset); ukuran sel (cell size) dan konversi indeks floor versus round; pengembalian simpul valid terdekat (nearest walkable node) saat agen berada sedikit di dalam dinding; pemetaan titik tengah sel saat kembali ke ruang dunia.</p>
<h4>Definisi &amp; notasi</h4><p>gx = floor((x - origin_x) / cell_size); gy = floor((y - origin_y) / cell_size); indeks = gy * width + gx.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kurangi posisi dunia dengan titik asal peta origin. 2. Bagi hasil dengan cell_size lalu terapkan fungsi floor (bukan truncation int biasa agar koordinat negatif tidak bergeser). 3. Clamp indeks ke rentang [0, width-1] dan [0, height-1]. 4. Jika sel hasil tidak dapat dilalui, jalankan pencarian melingkar kecil (BFS lokal) untuk menemukan sel terdekat yang valid (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah grid memiliki origin (-20, -10), cell_size = 2,5 m, dan ukuran 40 x 40 sel. Posisi dunia agen (-13,0; -3,2) diubah menjadi gx = floor((-13,0 - (-20)) / 2,5) = floor(2,8) = 2; gy = floor((-3,2 - (-10)) / 2,5) = floor(2,72) = 2. Indeks datar 1D adalah 2 * 40 + 2 = 82. Titik tengah sel dalam koordinat dunia adalah (-20 + 2,5*2,5; -10 + 2,5*2,5) = (-13,75; -3,75). Latihan: konversi posisi (4,2; 7,8) pada grid yang sama ke indeks 1D.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup proyeksi titik ke poligon segitiga 3D (ditangani Query Detour pada Bab 8.D).</p>
<h4>Keterkaitan</h4><p>Digunakan setiap kali agen meminta rute dari posisi saat ini menuju target pada Bab 5 sampai 7.</p>
<h4>Kesalahan umum</h4><p>Memakai casting int() di C/C++ atau C# pada koordinat negatif, sehingga nilai -0,2 dan +0,2 sama-sama terpetakan ke sel 0.</p>
</details>
<details>
<summary><h3>D. Biaya Medan dan Rintangan Dinamis</h3></summary>
<p><strong>Catatan:</strong> Memodelkan variasi kualitas permukaan jalan seperti lumpur, jalan raya, air dangkal, dan zona bahaya ke dalam bobot graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun lapisan bobot biaya komposit dan memperbarui blokir dinamis seperti pintu terkunci atau kendaraan terparkir.</p>
<h4>Poin bahasan</h4><p>Multiplier biaya berdasarkan tipe medan (terrain cost); lapisan penalti sementara dari pengaruh ancaman (threat map) tanpa menghancurkan graf dasar; pembaruan parsial sel yang terdampak pintu/jembatan buka-tutup; jaminan bobot biaya selalu ≥ biaya minimum agar heuristik A* tetap valid.</p>
<h4>Definisi &amp; notasi</h4><p>w_total(u, v) = jarak(u, v) * max(1, m_medan(v)) + p_ancaman(v).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan skala dasar w = 1,0 untuk permukaan normal (jalan aspal atau lantai keras). 2. Berikan faktor lebih tinggi untuk medan berat (rumput 1,5, lumpur 3,0, air dangkal 4,0). 3. Pisahkan status rintangan dinamis (pintu/reruntuhan) pada array flag agar mudah dibuka kembali. 4. Pastikan biaya setiap sisi tidak lebih rendah daripada estimasi heuristik A* (Millington, 2019; Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Agen menempuh dua pilihan rute dari titik A ke B: rute lurus melewati 4 sel lumpur (jarak 1 m/sel, faktor biaya 3,0) dan rute memutar melewati 8 sel jalan normal (faktor biaya 1,0). Total biaya rute lumpur adalah 4 x 1 x 3,0 = 12,0, sedangkan rute memutar hanya 8 x 1 x 1,0 = 8,0. Algoritma jalur terpendek akan memilih rute jalan normal meskipun jarak fisiknya dua kali lipat lebih panjang. Latihan: hitung ambang faktor biaya lumpur maksimum agar rute lurus 4 sel tetap lebih murah dibanding memutar 10 sel normal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan ancaman skuad dinamis secara mendalam (dibahas di Bab 16.A).</p>
<h4>Keterkaitan</h4><p>Menyiapkan bobot sisi yang dihitung oleh Dijkstra (Bab 5.C) dan A* (Bab 6.A).</p>
<h4>Kesalahan umum</h4><p>Memberikan biaya 0,5 pada jalan raya sementara heuristik A* memakai jarak Euclidean 1,0 per unit, yang merusak sifat admisibilitas dan memicu rute suboptimal.</p>
</details>
<details>
<summary><h3>E. Perbandingan Grid, Waypoint, dan NavMesh</h3></summary>
<p><strong>Catatan:</strong> Menyintesis kelebihan dan kekurangan ketiga representasi navigasi utama untuk keputusan arsitektur proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun matriks keputusan pemilihan representasi navigasi berdasarkan tipe level, jumlah ukuran agen berbeda, dan biaya CPU/memori.</p>
<h4>Poin bahasan</h4><p>Kelebihan dan kelemahan grid (presisi seragam tetapi memori boros pada peta luas 3D), waypoint (ringan tetapi rawan error penempatan manual), dan NavMesh (adaptif ruang 3D bebas tetapi kompleks saat bake ulang dinamis); penggunaan navigasi hibrida untuk dunia terbuka besar.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tunggal; evaluasi memakai kriteria multi-atribut: memori, kecepatan query, fleksibilitas ketinggian 3D, dukungan ragam radius agen, dan kemudahan modifikasi dinamis.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan profil agen game berdasarkan radius dan kemampuan gerak (berjalan, memanjat, berenang). 2. Bandingkan luas permukaan peta terhadap anggaran memori perangkat target. 3. Pilih NavMesh sebagai standar game aksi/FPS 3D modern, grid untuk RTS/taktikal petak, dan hibrida jika menggabungkan zona makro dan mikro. 4. Dokumentasikan keputusan pada lembar desain teknis (Rabin, 2020; Recast Navigation, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Pada proyek RPG dunia terbuka 4 km x 4 km, grid bersel 0,5 m memerlukan 8.000 x 8.000 = 64.000.000 sel (64 MB hanya untuk flag 1 byte per sel sebelum data sisi). Sebaliknya, Tiled NavMesh berbasis poligon Recast hanya menyimpan permukaan lantai aktual dalam ratusan ribu poligon yang bisa di-stream per ubin 128 m x 128 m. Latihan: pilih representasi terbaik untuk game tower defense 2D 30x20 dan game stealth bertingkat 3D.</p>
<h4>Batas Cakupan</h4><p>Detail teknis pembangkitan poligon voxel Recast dipelajari khusus pada Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi panduan konteks sebelum mempelajari pencarian jalur graf pada Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memaksakan grid seragam untuk gedung bertingkat tiga lantai di ruang 3D, sehingga agen tidak bisa membedakan lantai atas dan bawah pada koordinat (x, z) yang sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Algoritma Pencarian Jalur Dasar (BFS, DFS, Dijkstra)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fondasi algoritma penelusuran graf sebelum heuristik diperkenalkan, mencakup jaminan optimalitas, penggunaan memori antrean/tumpukan, rekonstruksi rute, dan batas performa waktu nyata.</p>
<details>
<summary><h3>A. Breadth-First Search (BFS) pada Graf Tak Berbobot</h3></summary>
<p><strong>Catatan:</strong> Menggunakan penelusuran lapis demi lapis untuk mencari lintasan dengan jumlah langkah paling sedikit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak eksekusi BFS memakai antrean FIFO dan membuktikan mengapa BFS optimal pada graf berbobot seragam.</p>
<h4>Poin bahasan</h4><p>Prinsip FIFO (First-In, First-Out); penandaan simpul visited saat dimasukkan ke antrean (bukan saat dikeluarkan) untuk mencegah duplikasi; rekonstruksi jalur dari peta parent; penggunaan BFS untuk flood-fill area terjangkau dan distance map RTS sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu O(|V| + |E|); kompleksitas ruang O(|V|).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan simpul awal ke antrean FIFO dan tandai sebagai visited. 2. Selama antrean tidak kosong, keluarkan simpul u. 3. Jika u adalah tujuan, hentikan dan telusuri parent pointer. 4. Untuk setiap tetangga v yang belum visited, tandai visited, catat parent[v] = u, lalu masukkan v ke antrean (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf tak berarah sederhana A-B, A-C, B-D, C-E, D-F, E-F, BFS dari A ke F menelusuri lapisan 0: A; lapisan 1: B, C; lapisan 2: D, E; lapisan 3: F. Jalur optimal pertama yang ditemukan adalah A → B → D → F (3 langkah) dengan mengunjungi tepat 6 simpul. Latihan: telusuri urutan antrean jika simpul tujuan diganti menjadi E dengan urutan tetangga alfabetis.</p>
<h4>Batas Cakupan</h4><p>Tidak cocok untuk graf dengan biaya medan bervariasi (gunakan Dijkstra pada Subbab 5.C).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemahaman penelusuran graf bagi Dijkstra (Subbab 5.C) dan Flow Field (Bab 7.D).</p>
<h4>Kesalahan umum</h4><p>Menandai visited baru setelah simpul di-pop dari antrean, menyebabkan simpul yang sama masuk berkali-kali dan membengkakkan memori secara eksponensial pada grid.</p>
</details>
<details>
<summary><h3>B. Depth-First Search (DFS) dan Jebakan Siklus</h3></summary>
<p><strong>Catatan:</strong> Memahami perilaku penelusuran mendalam menggunakan tumpukan LIFO serta alasan DFS tidak cocok untuk rute terpendek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi risiko jalur memutar panjang dan overflow tumpukan rekursi pada DFS di peta permainan.</p>
<h4>Poin bahasan</h4><p>Prinsip LIFO (Last-In, First-Out); versi rekursif versus iteratif berbasis stack eksplisit; deteksi siklus dengan status unvisited/visiting/visited; kegunaan praktis DFS pada generasi labirin prosedural dan pengecekan keterhubungan graf.</p>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu O(|V| + |E|); kompleksitas ruang O(|V|) dalam kasus terburuk.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan simpul awal ke stack. 2. Keluarkan simpul u; jika belum dikunjungi, tandai visited. 3. Jika u sama dengan tujuan, berhenti. 4. Dorong seluruh tetangga v yang belum dikunjungi ke stack beserta parent[v] = u (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Pada grid 4x4 tanpa rintangan dari pojok (0,0) ke (1,0), DFS yang selalu memprioritaskan arah atas/kanan dapat berjalan memutari hampir seluruh 16 sel sebelum akhirnya mencapai (1,0), menghasilkan jalur panjang 15 langkah padahal jarak terpendeknya hanya 1 langkah. Latihan: gambar pohon penelusuran DFS untuk graf 5 simpul dengan satu siklus tertutup dan jelaskan cara menghindari loop tak berhingga.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian Iterative Deepening DFS untuk pohon keputusan permainan papan (catur/Go).</p>
<h4>Keterkaitan</h4><p>Berperan sebagai pembanding terhadap sifat optimal BFS (Subbab 5.A) dan Dijkstra (Subbab 5.C).</p>
<h4>Kesalahan umum</h4><p>Memakai DFS rekursif pada peta 200x200 (40.000 sel) sehingga memicu stack overflow pada runtime bahasa seperti C# atau C++.</p>
</details>
<details>
<summary><h3>C. Algoritma Dijkstra dan Antrean Prioritas</h3></summary>
<p><strong>Catatan:</strong> Menemukan jalur dengan biaya kumulatif minimum pada graf berbobot non-negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan langkah relaksasi sisi Dijkstra memakai min-priority queue dan menghasilkan tabel jarak akhir.</p>
<h4>Poin bahasan</h4><p>Perbedaan kunci dengan BFS (memilih simpul berbiaya g(n) terkecil alih-alih urutan masuk); proses edge relaxation; kebutuhan seluruh bobot w(u, v) ≥ 0; penggunaan Dijkstra multi-sumber untuk menghitung jarak terpendek dari banyak target sekaligus.</p>
<h4>Definisi &amp; notasi</h4><p>Jika g(u) + w(u, v) kurang dari g(v), perbarui g(v) = g(u) + w(u, v) dan parent[v] = u. Kompleksitas dengan binary heap: O((|V| + |E|) log |V|).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi g(start) = 0 dan simpul lain = tak hingga. 2. Masukkan (0, start) ke min-heap. 3. Keluarkan simpul u berbiaya terkecil; jika u sudah finalized (atau biaya pop lebih dari g(u)), lewati. 4. Jika u adalah tujuan, berhenti. 5. Untuk setiap tetangga v, lakukan relaksasi sisi dan dorong ke heap bila biaya membaik (Millington, 2019; Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan graf berarah: A→B (2), A→C (5), B→C (1), B→D (6), C→D (2). Dari A: pop A (0) → g(B)=2, g(C)=5; pop B (2) → g(C) diperbaiki menjadi 2+1=3, g(D)=2+6=8; pop C (3) → g(D) diperbaiki menjadi 3+2=5; pop D (5). Jalur optimal adalah A → B → C → D dengan total biaya 5. Latihan: jalankan relaksasi manual jika bobot B→C diubah menjadi 4.</p>
<h4>Batas Cakupan</h4><p>Tidak mendukung bobot negatif (tidak relevan bagi navigasi fisik standar); tidak memakai estimasi arah tujuan.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi matematis langsung bagi algoritma A* pada Bab 6 (saat h(n) = 0, A* tepat identik dengan Dijkstra).</p>
<h4>Kesalahan umum</h4><p>Berhenti begitu simpul tujuan pertama kali ditemukan sebagai tetangga (saat relaksasi) alih-alih saat tujuan dikeluarkan dari min-heap, menghasilkan jalur suboptimal.</p>
</details>
<details>
<summary><h3>D. Rekonstruksi Jalur melalui Parent Pointer</h3></summary>
<p><strong>Catatan:</strong> Menelusuri kembali simpul terbaik dari tujuan ke titik awal dan mengonversinya menjadi daftar waypoint terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis fungsi rekonstruksi jalur yang aman terhadap kasus tujuan tak terjangkau dan melakukan pembalikan urutan efisien.</p>
<h4>Poin bahasan</h4><p>Array parent/cameFrom berukuran |V|; deteksi kegagalan saat goal tidak memiliki parent; pembalikan urutan (reverse) dari goal-to-start menjadi start-to-goal; penyederhanaan simpul kolinear awal sebelum diberikan ke agen gerak.</p>
<h4>Definisi &amp; notasi</h4><p>path = []; cur = goal; selama cur != none: tambah cur ke path, cur = parent[cur]; balikkan path.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan pencarian berhenti karena cur == goal (bukan karena antrean habis). 2. Mulai dari node goal, ikuti pointer parent hingga mencapai node start. 3. Tambahkan pengecekan jumlah iterasi maksimum |V| sebagai pengaman siklus korup. 4. Balikkan daftar agar berurutan dari start ke goal (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Dari hasil Dijkstra Subbab 5.C tercatat parent[D] = C, parent[C] = B, parent[B] = A, dan parent[A] = none. Penelusuran mundur menghasilkan daftar [D, C, B, A] (4 simpul). Setelah dibalikkan, jalur siap pakai menjadi [A, B, C, D]. Latihan: tulis langkah verifikasi jika agen meminta jalur ke simpul pulau Z yang terisolasi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penghalusan kurva Bezier atau Catmull-Rom untuk gerakan kamera.</p>
<h4>Keterkaitan</h4><p>Dipakai bersama pada BFS (5.A), Dijkstra (5.C), dan A* (Bab 6).</p>
<h4>Kesalahan umum</h4><p>Lupa menghapus array parent/visited di antara dua pemanggilan pencarian jalur sehingga penelusuran mundur membentuk siklus tak berujung.</p>
</details>
<details>
<summary><h3>E. Analisis Kompleksitas Waktu dan Ruang</h3></summary>
<p><strong>Catatan:</strong> Mengukur pertumbuhan biaya komputasi pencarian jalur dasar ketika ukuran peta diperluas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan jumlah ekspansi simpul maksimum dan memilih algoritma pencarian sesuai skala peta.</p>
<h4>Poin bahasan</h4><p>Perbandingan notasi Big-O antara BFS, DFS, dan Dijkstra; penyebaran area melingkar penuh Dijkstra di peta terbuka (pemborosan ekspansi ke arah berlawanan); estimasi jumlah operasi heap untuk penentuan anggaran frame.</p>
<h4>Definisi &amp; notasi</h4><p>Ekspansi rata-rata Dijkstra pada lingkaran radius R grid sel satuan kira-kira pi * R^2 simpul.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur jumlah simpul rata-rata |V_exp| yang dikeluarkan dari open set pada peta prototipe. 2. Bandingkan waktu rata-rata per pencarian terhadap anggaran 1 frame (misal 1 ms). 3. Identifikasi apakah pencarian meluas ke arah tak relevan dari target. 4. Gunakan hasil sebagai dasar peralihan ke A* pada Bab 6 (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Jika start dan goal berjarak R = 40 sel pada grid terbuka tanpa rintangan, Dijkstra meluas radial hampir merata sehingga memeriksa sekitar pi * 40^2 = 5.027 sel sebelum menyentuh goal. Dengan waktu 1,5 mikrodetik per sel, satu query saja memakan 7,54 ms (melampaui 45% anggaran total frame 60 fps). Latihan: hitung perkiraan sel yang diperiksa Dijkstra dan waktu eksekusi jika jarak R naik menjadi 60 sel.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuktian batas bawah teoretis teori graf atau algoritma Bellman-Ford.</p>
<h4>Keterkaitan</h4><p>Memotivasi secara kuantitatif peralihan menuju pencarian heuristik A* pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Melakukan uji performa hanya pada peta demo 10x10 lalu terkejut saat frame rate jatuh drastis di level produksi 200x200.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Algoritma A* dan Heuristik Navigasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas algoritma pencarian jalur standar industri game (A*) yang diperkenalkan Hart, Nilsson, dan Raphael (1968), termasuk pemilihan heuristik, jaminan optimalitas, struktur heap efisien, dan teknik percepatan real-time.</p>
<details>
<summary><h3>A. Fungsi Evaluasi f(n) = g(n) + h(n)</h3></summary>
<p><strong>Catatan:</strong> Memahami penggabungan biaya riil yang telah ditempuh dengan estimasi biaya menuju tujuan untuk mengarahkan pencarian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung skor f, g, dan h tiap kandidat simpul serta menelusuri perbedaannya dengan Dijkstra dan Greedy Best-First Search.</p>
<h4>Poin bahasan</h4><p>Makna g(n) (biaya dari start ke n), h(n) (heuristik dari n ke goal), dan f(n) (estimasi total jalur melalui n); kasus khusus h(n)=0 (Dijkstra) dan g(n)=0 (Greedy Best-First); pemangkasan area ekspansi ke arah tujuan (Hart, Nilsson, dan Raphael, 1968).</p>
<h4>Definisi &amp; notasi</h4><p>f(n) = g(n) + h(n), dengan g(start) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi g(start) = 0, h(start) = heuristik(start, goal), f(start) = h(start). 2. Ambil simpul n dengan nilai f(n) terkecil dari Open Set. 3. Jika n == goal, rekonstruksi jalur. 4. Untuk tiap tetangga m, hitung tentative_g = g(n) + w(n, m); jika lebih baik dari g(m) sebelumnya, perbarui parent[m], g(m), dan f(m) = tentative_g + h(m) (Hart dkk., 1968; Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Agen di (0,0) menuju (4,0) dengan biaya langkah 1. Misalkan simpul kandidat B = (1,0) sudah ditempuh dengan g=1 dan sisa h=3 sehingga f(B)=4. Kandidat C = (0,1) memiliki g=1 dan sisa h=5 (Manhattan) sehingga f(C)=6. Open Set memprioritaskan B (f=4) lebih dulu daripada C (f=6), memangkas perluasan ke arah tidak relevan. Latihan: hitung f(n) bagi tiga simpul (2,1), (1,2), dan (2,0) menuju goal (5,2) jika nilai g berturut-turut 3, 3, dan 2 dengan heuristik Manhattan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian pencarian dua arah (bidirectional A*) untuk graf raksasa non-spasial.</p>
<h4>Keterkaitan</h4><p>Merupakan kelanjutan langsung dari Dijkstra (Bab 5.C) dan menjadi mesin inti untuk optimasi Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Greedy Best-First (hanya h(n)) pada peta berbentuk huruf U, menyebabkan jalur panjang memutar tidak optimal.</p>
</details>
<details>
<summary><h3>B. Heuristik Manhattan, Euclidean, dan Octile</h3></summary>
<p><strong>Catatan:</strong> Memilih fungsi estimasi jarak yang akurat sesuai topologi perpindahan agen pada graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan dan membandingkan nilai ketiga heuristik standar pada pergerakan 4-arah, 8-arah, dan ruang bebas.</p>
<h4>Poin bahasan</h4><p>Manhattan distance (L1) untuk grid 4-arah; Octile/Diagonal distance untuk grid 8-arah (diagonal sqrt(2) atau integer 14 vs 10); Euclidean distance (L2) untuk NavMesh atau waypoint; biaya komputasi perbandingan jarak.</p>
<h4>Definisi &amp; notasi</h4><p>h_manhattan = D * (|dx| + |dy|); h_octile = D * (dx + dy) + (D_diag - 2*D) * min(dx, dy); h_euclid = D * sqrt(dx^2 + dy^2).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi arah perpindahan legal agen (4-arah, 8-arah, atau bebas). 2. Cocokkan heuristik agar tidak pernah melebihi biaya jalur aktual terkecil. 3. Pada grid 8-arah berbiaya integer (10 lurus, 14 diagonal), pakai Octile integer guna menghindari floating-point. 4. Pada NavMesh 3D, pakai Euclidean distance (Millington, 2019; Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk selisih posisi dx = 4 dan dy = 3 dengan biaya langkah lurus D = 1 dan diagonal D_diag = 1,4142: h_manhattan = 4 + 3 = 7,0; h_octile = 7 + (1,4142 - 2)*3 = 7 - 1,7574 = 5,2426; h_euclid = sqrt(16 + 9) = 5,0. Perhatikan pada grid 8-arah, Manhattan (7,0) melebih-lebihkan biaya sebenarnya (5,2426) sehingga melanggar admisibilitas! Latihan: hitung ketiganya untuk dx = 6 dan dy = 2 dengan D = 10 dan D_diag = 14.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas heuristik differential atau database pola (pattern database) teka-teki.</p>
<h4>Keterkaitan</h4><p>Memakai fungsi jarak Subbab 2.A dan menentukan kualitas performa A* di Subbab 6.C.</p>
<h4>Kesalahan umum</h4><p>Memakai Manhattan distance pada grid 8-arah sehingga rute melengkung tidak optimal di ruang diagonal.</p>
</details>
<details>
<summary><h3>C. Admisibilitas, Konsistensi, dan Optimalitas</h3></summary>
<p><strong>Catatan:</strong> Menjamin secara matematis bahwa jalur temuan A* benar-benar memiliki biaya terkecil tanpa membuka ulang simpul tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu heuristik bersifat admisibel dan konsisten (monoton) menggunakan pertidaksamaan segitiga.</p>
<h4>Poin bahasan</h4><p>Definisi heuristik admisibel (h(n) ≤ h*(n)); definisi konsistensi/monotonisitas (h(u) ≤ w(u,v) + h(v)); konsekuensi konsistensi bahwa setiap simpul yang keluar dari Open Set telah memiliki biaya g optimal sehingga Closed Set tidak perlu dibuka ulang (Hart dkk., 1968).</p>
<h4>Definisi &amp; notasi</h4><p>Admisibel: 0 ≤ h(n) ≤ h*(n). Konsisten: h(u) ≤ w(u, v) + h(v) untuk setiap sisi (u, v).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi biaya sisi minimum w_min di seluruh graf. 2. Pastikan pengali skala D pada heuristik memenuhi D ≤ w_min. 3. Uji kondisi konsistensi pada sisi terpendek atau berkostum portal/teleporter. 4. Jika peta memiliki portal instan, atur h(n) = 0 atau min jarak lewat portal agar optimalitas tetap terjaga (Hart dkk., 1968).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah game memiliki petak jalan normal (biaya 1,0) dan sebuah terowongan teleporter instan dari u = (2,2) ke v = (20,2) berbiaya w(u,v) = 2,0. Dengan goal di (20,2), heuristik Euclidean memberi h(u) = 18,0 dan h(v) = 0. Karena 18,0 ≤ 2,0 + 0 bernilai salah, heuristik tidak konsisten (dan tidak admisibel) sehingga A* dapat melewatkan rute teleporter tercepat. Latihan: tentukan batas maksimum pengali D untuk heuristik Euclidean jika biaya jalan tol tercepat adalah 0,8 per unit.</p>
<h4>Batas Cakupan</h4><p>Tidak memuat pembuktian formal lengkap dengan induksi matematika seperti pada jurnal teori.</p>
<h4>Keterkaitan</h4><p>Melindungi Subbab 6.A–B dari jebakan biaya medan pada Bab 4.D.</p>
<h4>Kesalahan umum</h4><p>Menambahkan pengali penalti bahaya ke h(n) tanpa menjaga sifat admisibel lalu tetap mengasumsikan simpul tertutup tidak boleh dievaluasi ulang.</p>
</details>
<details>
<summary><h3>D. Struktur Data Open Set dan Closed Set</h3></summary>
<p><strong>Catatan:</strong> Membangun implementasi A* berkecepatan tinggi dengan meminimalkan alokasi heap dan waktu pencarian keanggotaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang binary min-heap dengan operasi decrease-key atau lazy duplication serta array status Closed berbasis stempel pencarian (search ID).</p>
<h4>Poin bahasan</h4><p>Penggunaan binary min-heap O(log N) dibanding linear scan list O(N); penghindaran reset array penuh dengan teknik generation/timestamp counter; penggunaan flat array indeks simpul untuk Open/Closed lookup O(1); batas ukuran maksimum ekspansi.</p>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas heap insert/pop O(log |V|); lookup status array O(1); reset status O(1) menggunakan search_id += 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan array NodeRecord berukuran |V| di awal (pre-allocated). 2. Tambahkan field integer closed_id dan open_id; naikkan search_id di awal tiap query alih-alih memset seluruh array. 3. Implementasikan binary min-heap sederhana untuk Open Set. 4. Jika terjadi duplikasi simpul akibat peningkatan nilai g, tandai entri lama sebagai usang dan abaikan saat di-pop (Rabin, 2020; Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Pada grid 200 x 200 (40.000 simpul), pemindaian linear Open Set berukuran rata-rata 500 simpul memakan 500 perbandingan per pop. Dengan binary min-heap, jumlah perbandingan turun menjadi sekitar log2(500) = 9 perbandingan (lebih dari 55 kali lebih cepat). Ditambah teknik search_id, waktu pembersihan array 40.000 sel (160 KB) turun dari puluhan mikrodetik menjadi 1 operasi increment integer. Latihan: hitung perbandingan rata-rata linear scan vs heap untuk Open Set berisi 1.024 simpul.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Fibonacci heap atau pairing heap karena overhead konstanta memakan keuntungan pada graf game.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi kode yang akan dioptimasi lebih lanjut pada Bab 18.C (object pooling).</p>
<h4>Kesalahan umum</h4><p>Memakai HashSet&lt;Vector2&gt; atau Dictionary alokasi baru di setiap pemanggilan A*, yang memicu garbage collection berkala.</p>
</details>
<details>
<summary><h3>E. Tie-Breaking dan Weighted A* untuk Real-Time</h3></summary>
<p><strong>Catatan:</strong> Mengurangi jumlah ekspansi simpul yang bernilai f kembar dan mempercepat pencarian saat waktu frame sangat ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan tie-breaking cross-product dan trade-off sub-optimalitas pada Weighted A*.</p>
<h4>Poin bahasan</h4><p>Masalah ratusan simpul dengan skor f sama pada grid terbuka; teknik tie-breaking h kecil (kalikan h dengan 1 + epsilon seperti 1,001); cross-product nudge untuk jalur lurus visual; Weighted A* (f = g + W * h dengan W lebih dari 1) dan batas sub-optimalitas maksimum sebesar W kali biaya optimal.</p>
<h4>Definisi &amp; notasi</h4><p>f_w(n) = g(n) + W * h(n), dijamin biaya hasil ≤ W * C* untuk heuristik admisibel.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk A* optimal tetap lurus, tambahkan tie-breaker ringan h_tb = h * (1 + 0,001). 2. Jika waktu pencarian tetap melebihi anggaran, terapkan Weighted A* dengan W antara 1,2 hingga 2,0. 3. Pastikan pemain tidak mudah menyadari penyimpangan kecil pada rute. 4. Catat rasio waktu terhadap panjang jalur saat profiling (Millington, 2019; Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Di ruang kosong 20 x 20 dari (0,0) ke (20,20), ratusan simpul memiliki nilai f sama persis (40). Menambahkan tie-breaker (1 + 0,001) pada h mengutamakan simpul yang lebih dekat ke goal sehingga jumlah ekspansi dapat turun drastis dari ~400 menjadi ~41 simpul. Dengan Weighted A* (W = 1,5), biaya rute dijamin tidak pernah lebih buruk dari 1,5 kali jalur optimal. Latihan: jika biaya optimal C* = 24, hitung batas atas biaya Weighted A* pada W = 1,25 dan W = 1,8.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Anytime Repairing A* (ARA*) untuk penjadwalan interaktif multi-detik.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar ke optimasi struktural pada Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan bobot W sangat tinggi (misal W = 10) di labirin rapat sehingga agen memilih rute panjang yang tampak tidak masuk akal di layar.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Optimasi Pathfinding Lanjut dan Jalur Halus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik peningkatan kualitas visual rute serta percepatan pencarian jalur pada peta berskala masif dan pasukan ratusan unit, merujuk pada kumpulan praktik produksi Game AI Pro (Rabin, 2020).</p>
<details>
<summary><h3>A. Path Smoothing: String Pulling dan Line-of-Sight</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan pola patah-patah tangga (stair-stepping) khas grid agar pergerakan NPC terlihat alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan pemangkasan waypoint berbasis uji garis pandang (raycast/Bresenham) dan mengidentifikasi batas aman terhadap radius agen.</p>
<h4>Poin bahasan</h4><p>Masalah jalur zigzag grid; algoritma simple greedy smoothing (periksa keterlihatan simpul saat ini ke simpul terjauh yang tidak terhalang); uji koridor tebal (swept circle/capsule) agar agen tidak menyerempet sudut tembok; perbedaannya dari funnel algorithm pada NavMesh.</p>
<h4>Definisi &amp; notasi</h4><p>Jalur terhalus P_smooth adalah sub-barisan terkecil dari waypoint P sehingga segmen antar-titik bebas oklusi untuk radius r_agen.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dari indeks i = 0 (titik awal) dan j = akhir jalur. 2. Uji apakah garis tebal selebar 2*r_agen dari P[i] ke P[j] bebas rintangan. 3. Jika bebas, hapus seluruh titik di antara i dan j, majukan i = j, lalu ulangi hingga mencapai tujuan. 4. Jika terhalang, kurangi j satu langkah dan uji kembali (Millington, 2019; Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Rute grid awal berisi 12 waypoint membentuk tangga dari (0,0) hingga (6,5) melewati satu tembok di (3,2). Uji line-of-sight dari (0,0) ke (6,5) terhalang, namun ke (2,3) dan (6,5) bebas. Setelah smoothing, jumlah waypoint turun dari 12 menjadi hanya 3 titik (0,0) → (2,3) → (6,5), memangkas panjang rute dari 11 m (tangga) menjadi sqrt(4+9) + sqrt(16+4) = 3,61 + 4,47 = 8,08 m (penghematan 26,5%). Latihan: hitung penghematan panjang jalur jika rute tangga 6 m diganti satu segmen diagonal lurus.</p>
<h4>Batas Cakupan</h4><p>Funnel algorithm spesifik poligon NavMesh diuraikan singkat pada Bab 8.D.</p>
<h4>Keterkaitan</h4><p>Melengkapi output jalur Bab 6 dan meningkatkan kualitas visual pengikut jalur pada Bab 9.</p>
<h4>Kesalahan umum</h4><p>Melakukan raycast garis tipis tanpa memperhitungkan radius tubuh NPC sehingga agen tersangkut bahunya di sudut pilar.</p>
</details>
<details>
<summary><h3>B. Hierarchical Pathfinding (HPA*) untuk Peta Besar</h3></summary>
<p><strong>Catatan:</strong> Memecah peta raksasa menjadi kluster abstrak agar pencarian jalur lintas kilometer selesai dalam waktu sub-milidetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang struktur dua level (kluster dan portal) serta menghitung jarak abstrak sebelum melakukan detail pencarian lokal.</p>
<h4>Poin bahasan</h4><p>Pembagian grid menjadi kluster berukuran K x K (misal 16x16); identifikasi simpul portal di perbatasan antar-kluster; pembangunan graf abstrak berbobot jarak lokal dalam kluster; eksekusi pencarian dua tahap (level abstrak dulu, lalu detail lokal seiring pergerakan agen).</p>
<h4>Definisi &amp; notasi</h4><p>Pada grid N x N dibagi kluster K x K, jumlah kluster C = (N/K)^2; ukuran graf abstrak jauh lebih kecil dari N^2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi peta menjadi blok kluster seragam. 2. Deteksi segmen terbuka antar-kluster dan tempatkan simpul portal di titik tengahnya. 3. Hitung biaya jalur lokal antar-portal dalam satu kluster menggunakan A* lokal. 4. Saat ada query jauh, cari urutan portal di graf abstrak lalu jalankan A* lokal hanya untuk kluster pertama yang akan dimasuki (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah peta 512 x 512 memiliki 262.144 sel. Jika dibagi menjadi kluster 16 x 16, terbentuk 32 x 32 = 1.024 kluster. Dengan rata-rata 4 portal per kluster, graf abstrak hanya berisi ~4.096 simpul (lebih kecil 64 kali lipat daripada peta penuh). Latihan: tentukan jumlah kluster dan perkiraan simpul abstrak untuk peta 1.024 x 1.024 dengan kluster 32 x 32 dan rata-rata 3 portal per kluster.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup manajemen streaming disk ubin NavMesh (dibahas di Bab 8.C).</p>
<h4>Keterkaitan</h4><p>Memperluas A* (Bab 6) dan menjadi strategi skala besar untuk game strategi/MMO.</p>
<h4>Kesalahan umum</h4><p>Memaksa pembangunan ulang seluruh jalur detail lokal untuk 20 kluster sekaligus pada saat permintaan pertama, menghilangkan keuntungan performa HPA*.</p>
</details>
<details>
<summary><h3>C. Jump Point Search (JPS) pada Grid Seragam</h3></summary>
<p><strong>Catatan:</strong> Memangkas simpul simetris secara ekstrem pada grid berbiaya seragam tanpa kehilangan optimalitas jalur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami aturan pruning JPS, mendeteksi forced neighbor, dan mengetahui batasan saat JPS tidak boleh digunakan.</p>
<h4>Poin bahasan</h4><p>Masalah simetri jalur pada ruang kosong grid; aturan pemangkasan arah kardinal dan diagonal; definisi forced neighbor di sekitar sudut rintangan; syarat wajib grid statis berbiaya seragam (JPS+ untuk prekomputasi lompatan menurut Rabin dan Silva dalam Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>JPS menjamin optimalitas setara A* pada grid biaya seragam karena hanya memasukkan titik belok esensial (jump points) ke Open Set.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh sel dapat dilalui memiliki biaya seragam (tanpa lumpur atau perbedaan tarif). 2. Saat memperluas simpul n pada arah gerak d, terus melompat lurus tanpa memasukkan sel perantara ke Open Set. 3. Berhenti melompat hanya jika menemui goal, batas rintangan, atau forced neighbor. 4. Masukkan titik lompat tersebut ke Open Set seperti A* biasa (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Pada ruang terbuka 50 x 50 tanpa penghalang, A* konvensional dapat mengekspansi ratusan sel perantara karena banyak jalur sama panjang. Dengan JPS, pencarian melompat langsung melintasi baris/kolom sampai berbatasan dengan garis tujuan atau sudut halangan, sering memangkas operasi Open Set lebih dari 10 kali lipat. Latihan: gambar grid 5x5 dengan satu dinding di (2,2) dan tandai sel mana yang menjadi forced neighbor ketika bergerak lurus ke kanan dari (1,1).</p>
<h4>Batas Cakupan</h4><p>JPS standar tidak optimal untuk peta berbobot medan bervariasi (lumpur/jalan raya).</p>
<h4>Keterkaitan</h4><p>Menjadi alternatif akselerasi spesifik grid dibanding HPA* (Subbab 7.B).</p>
<h4>Kesalahan umum</h4><p>Menerapkan JPS pada grid RPG yang memiliki bobot air dan lumpur sehingga rute agen memotong rawa mahal secara keliru.</p>
</details>
<details>
<summary><h3>D. Flow Field untuk Pergerakan Pasukan Massal</h3></summary>
<p><strong>Catatan:</strong> Menggerakkan ratusan hingga ribuan unit menuju satu tujuan bersama dengan hanya satu kali perhitungan peta vektor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun tiga lapisan Flow Field (Cost Field, Integration Field, dan Vector Field) untuk game strategi real-time.</p>
<h4>Poin bahasan</h4><p>Keunggulan kompleksitas independen dari jumlah unit O(Peta) dibanding O(JumlahUnit * A*); Cost Field (rintangan &amp; medan); Integration Field (Dijkstra terbalik dari target); Vector Field (gradien arah ke tetangga bernilai integrasi terkecil) (Emerson dalam Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Integration(u) = min_v (Integration(v) + Cost(u, v)) dihitung mundur dari goal (Integration = 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun Cost Field ukuran peta dari data rintangan (255 untuk tembok, 1 untuk lantai). 2. Jalankan BFS/Dijkstra mundur dari sel tujuan untuk mengisi Integration Field. 3. Untuk setiap sel, arahkan vektor gerak menunjuk ke sel tetangga dengan nilai Integration paling kecil. 4. Semua unit cukup membaca vektor sel tempatnya berada dalam waktu O(1) per frame (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Pada game RTS dengan 250 prajurit yang menyerbu satu markas musuh di grid 80 x 80 (6.400 sel), A* individual harus menjalankan 250 query (berpotensi ratusan milidetik). Sebaliknya, satu Flow Field hanya menghitung 6.400 sel sekali saja untuk seluruh pasukan, lalu 250 prajurit membaca vektor gerak secara instan dalam 250 lookup array O(1). Latihan: isi nilai Integration Field 3x3 sederhana dengan goal di tengah dan dua dinding di sudut atas.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penghindaran tabrakan antar-unit rapat (dipadukan dengan RVO/separation di Bab 9).</p>
<h4>Keterkaitan</h4><p>Berkolaborasi dengan Flocking (Bab 3.D) dan dipakai pada AI RTS (Bab 17.C).</p>
<h4>Kesalahan umum</h4><p>Membuat Flow Field baru untuk setiap unit tunggal yang menuju target berbeda, sehingga biayanya justru lebih besar daripada A* biasa.</p>
</details>
<details>
<summary><h3>E. Theta* untuk Jalur Any-Angle</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan lintasan berorientasi sudut bebas langsung saat pencarian graf berlangsung tanpa bergantung pada pascaproses smoothing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan modifikasi pembaruan parent pada Theta* dan menimbang biaya raycast ekstra saat ekspansi simpul.</p>
<h4>Poin bahasan</h4><p>Keterbatasan A* yang membatasi arah ke kelipatan 45 derajat; pemeriksaan line-of-sight antara parent(s) dan tetangga s' selama relaksasi; jalur lebih pendek mendekati Euclidean sejati (Nash dan Koenig dalam Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Jika LineOfSight(parent[s], s') benar, uji g(parent[s]) + dist(parent[s], s') kurang dari g(s') untuk mengaitkan s' langsung ke parent[s].</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan kerangka loop A* seperti biasa. 2. Saat memperbarui tetangga s' dari simpul s, uji apakah terdapat garis pandang langsung dari parent[s] ke s'. 3. Jika terlihat, lewati s dan hubungkan s' langsung ke parent[s] menggunakan jarak Euclidean. 4. Jika terhalang, gunakan pembaruan A* standar melalui s (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam persegi 10 x 10 tanpa penghalang dari (0,0) ke (10,3), A* 8-arah menghasilkan lintasan 3 diagonal + 7 lurus = 3*1,4142 + 7 = 11,24 m. Theta* langsung menghubungkan (0,0) ke (10,3) dengan panjang sqrt(100 + 9) = 10,44 m (7,1% lebih pendek dan lebih lurus secara visual). Latihan: bandingkan panjang rute A* 8-arah dan Theta* dari (0,0) ke (8,4).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Lazy Theta* yang menunda uji garis pandang hingga simpul di-pop.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 sebagai alternatif langsung terhadap pasangan A* + smoothing (Subbab 7.A).</p>
<h4>Kesalahan umum</h4><p>Menjalankan uji line-of-sight mahal pada graf berdensitas tinggi dengan ratusan ribu simpul tanpa batas anggaran waktu.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Navigation Mesh (NavMesh) dengan Recast dan Detour</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar de facto navigasi ruang 3D modern yang menopang Unity, Unreal Engine, dan Godot, dari tahap pemrosesan voxel Recast hingga pencarian lintasan dinamis Detour.</p>
<details>
<summary><h3>A. Pipeline Voxelisasi Recast hingga Triangulasi Poligon</h3></summary>
<p><strong>Catatan:</strong> Memahami bagaimana geometri 3D kompleks berubah menjadi poligon datar konveks yang dapat dilalui agen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan enam tahap pembuatan NavMesh Recast dan mengidentifikasi akibat dari parameter ukuran voxel yang keliru.</p>
<h4>Poin bahasan</h4><p>Rasterisasi segitiga level ke heightfield voxel; pemfilteran area walkable berdasarkan kemiringan dan clearance langit-langit; pembangunan compact heightfield dan distance field; pembagian wilayah watershed dan triangulasi poligon konveks (Recast Navigation, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Akurasi horizontal ditentukan oleh cell_size (cs); akurasi vertikal oleh cell_height (ch). Rasio umum ch = cs / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Voxelisasi mesh statis level dengan resolusi cs dan ch. 2. Saring permukaan yang terlalu curam atau berada di bawah atap rendah. 3. Erosi tepi sejauh agent_radius agar pusat agen tidak menabrak tembok. 4. Ekstrak kontur dan triangulasi menjadi poligon konveks terhubung (Recast Navigation, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Jika seorang programmer memilih cs = 0,10 m (terlalu halus) untuk lapangan 200 m x 200 m, jumlah kolom voxel menjadi 2.000 x 2.000 = 4.000.000 kolom (16 kali lebih banyak memori dan waktu bake dibanding cs = 0,40 m yang hanya menghasilkan 500 x 500 = 250.000 kolom). Nilai cs praktis untuk karakter manusia ber-radius 0,5 m berada di kisaran 0,15 m hingga 0,30 m. Latihan: hitung perbandingan jumlah kolom voxel saat cs dinaikkan dari 0,2 m ke 0,5 m pada peta 100 m x 100 m.</p>
<h4>Batas Cakupan</h4><p>Tidak membedah implementasi kode C++ internal Recast baris demi baris.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemahaman navigasi 3D sebelum membahas parameter agen pada Subbab 8.B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai cs terlalu besar (misal 1,0 m) sehingga lorong pintu selebar 0,9 m tertutup rapat dan dianggap dinding solid.</p>
</details>
<details>
<summary><h3>B. Parameter Agen: Radius, Tinggi, Kemiringan, dan Step Height</h3></summary>
<p><strong>Catatan:</strong> Menyetel profil dimensi fisik NPC agar NavMesh mencerminkan ruang gerak yang valid tanpa celah palsu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran erosi minimum dan kebutuhan multi-NavMesh untuk tipe karakter berukuran jauh berbeda.</p>
<h4>Poin bahasan</h4><p>Agent Radius (setengah lebar tubuh), Agent Height (tinggi langit-langit minimum), Max Slope (sudut tangga/tanjakan maksimum), Step Height (tinggi anak tangga tertinggi yang bisa dinaiki tanpa melompat); pembuatan beberapa layer NavMesh untuk manusia vs kendaraan/bos raksasa (Unity Technologies, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Lebar lorong bersih minimum = 2 * agent_radius + 2 * cs (batas erosi voxel).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur bounding capsule tiap arketipe NPC di proyek. 2. Kelompokkan NPC ke profil navigasi yang sama jika selisih radiusnya kecil (misal ≤ 20%). 3. Tetapkan max_slope sesuai tanjakan tertinggi level (umumnya 35 hingga 45 derajat) dan step_height sesuai ukuran anak tangga. 4. Bake ulang NavMesh setiap kali ukuran pintu atau tangga utama berubah (Unity Technologies, 2026; Recast Navigation, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk NPC ber-radius 0,6 m dengan ukuran voxel cs = 0,2 m, erosi tepi Recast membutuhkan paling sedikit 2 * 0,6 + 2 * 0,2 = 1,6 m agar celah pintu dapat terbentuk sebagai poligon navigasi. Pintu selebar 1,4 m akan terputus secara otomatis sehingga NPC raksasa mencari jalur memutar. Latihan: hitung lebar lorong minimum untuk bos ber-radius 1,25 m pada cs = 0,25 m.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas animasi memanjat dinding atau parkour non-NavMesh.</p>
<h4>Keterkaitan</h4><p>Menerjemahkan dimensi voxel Subbab 8.A menjadi aturan praktis level design dan terhubung ke Bab 9.</p>
<h4>Kesalahan umum</h4><p>Memakai satu profil NavMesh manusia untuk raksasa ber-radius 2 m sehingga tubuh raksasa menembus tiang dan tersangkut di lorong sempit.</p>
</details>
<details>
<summary><h3>C. Tiled NavMesh dan Streaming Dunia Terbuka</h3></summary>
<p><strong>Catatan:</strong> Membagi dunia luas menjadi ubin-ubin independen agar pembaruan lokal dan pemuatan memori berjalan bertahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang ukuran ubin (tile size) dan strategi DetourTileCache untuk lingkungan berdurasi sesi panjang.</p>
<h4>Poin bahasan</h4><p>Single solo mesh versus tiled navmesh; pemuatan dan pelepasan ubin di sekitar kamera pemain (streaming); pembaruan ulang (rebake) lokal hanya pada ubin yang mengalami perubahan konstruksi; overhead perbatasan ubin (off-tile links) (Recast Navigation, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Total ubin aktif = (2 * R_stream / tile_world_size + 1)^2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ukuran ubin (umumnya 32x32 hingga 128x128 voxel, sekitar 10–30 m). 2. Muat ubin NavMesh hanya di sekitar radius pemain aktif R_stream. 3. Saat ledakan atau jembatan muncul, tandai hanya ubin terdampak sebagai dirty untuk dibangun ulang di thread latar. 4. Pastikan setiap ubin memiliki border margin agar koneksi antar-ubin tetap menyambung mulus (Recast Navigation, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Pada dunia terbuka berukuran 2 km x 2 km dengan ukuran ubin 50 m x 50 m, terdapat 40 x 40 = 1.600 ubin. Jika radius muat aktif di sekitar pemain adalah R_stream = 150 m (3 ubin ke tiap arah), jumlah ubin aktif di RAM sekaligus hanya (2*3 + 1)^2 = 49 ubin (3,06% dari total dunia). Latihan: hitung jumlah ubin aktif jika ukuran ubin diperkecil menjadi 25 m dengan radius R_stream tetap 100 m.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup manajemen asset bundle atau kompresi streaming file biner disk.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan konsep kluster HPA* (Bab 7.B) dan mendukung optimasi memori Bab 18.</p>
<h4>Kesalahan umum</h4><p>Membuat ukuran ubin terlalu kecil (misal 2 m) sehingga sebagian besar data habis oleh metadata koneksi batas antar-ubin.</p>
</details>
<details>
<summary><h3>D. Query Detour, Funnel Algorithm, dan Off-Mesh Links</h3></summary>
<p><strong>Catatan:</strong> Menjalankan pencarian jalur runtime di atas poligon NavMesh lalu menarik lintasan terpendek yang melintasi portal poligon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi findNearestPoly, findPath, findStraightPath (funnel), serta penggunaan Off-Mesh Link untuk lompatan dan tangga.</p>
<h4>Poin bahasan</h4><p>Query proyeksi posisi 3D ke poligon terdekat (SamplePosition di Unity); A* tingkat koridor poligon (Detour); funnel algorithm (string pulling) untuk mendapatkan jalur lurus di dalam koridor poligon; Off-Mesh Link / NavMeshLink untuk transisi diskrit seperti melompat celah, naik tangga, atau menggunakan zipline (Unity Technologies, 2026; Recast Navigation, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Langkah query runtime: Start/Goal → Koridor Poligon (P_0..P_k) → Funnel Straight Path → Titik Waypoint.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proyeksi titik start dan goal ke permukaan NavMesh terdekat menggunakan ekstensi kotak pencarian yang wajar. 2. Jalankan A* di atas graf dual poligon untuk membentuk koridor. 3. Terapkan funnel algorithm untuk memangkas jalur di dalam koridor menjadi segmen garis lurus terpendek. 4. Sediakan handler animasi khusus saat agen melewati segmen bertipe Off-Mesh Link (Recast Navigation, 2026; Unity Technologies, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam sebuah koridor NavMesh terdiri dari 6 poligon segitiga/segiempat yang berbelok 90 derajat, pencarian dual graf menghasilkan 6 simpul poligon. Funnel algorithm kemudian menyaring 5 garis portal bersama dan mereduksinya menjadi hanya 3 titik akhir (Start → Titik sudut dalam → Goal). Latihan: sebutkan dua kasus desain level 3D di mana Off-Mesh Link wajib digunakan dibanding poligon standar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detail aljabar pembentangan sisi kiri-kanan portal secara penuh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan struktur poligon Subbab 8.A ke pergerakan agen lokal pada Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menempatkan titik tujuan jauh di atas tanah melayang melebihi search extents SamplePosition, menyebabkan fungsi gagal menemukan poligon dan NPC diam mematung.</p>
</details>
<details>
<summary><h3>E. Pembaruan Dinamis dan NavMeshObstacle</h3></summary>
<p><strong>Catatan:</strong> Menangani pintu buka-tutup, kotak yang jatuh, dan dinding runtuh tanpa membekukan permainan akibat bake ulang penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kapan harus menggunakan local obstacle avoidance dibanding NavMesh carving pada Unity/Unreal.</p>
<h4>Poin bahasan</h4><p>Mode avoidance (hanya menghindari lokal tanpa memotong poligon) versus carving (memotong lubang nyata pada poligon NavMesh); biaya CPU carving saat benda terus bergerak; aturan threshold perpindahan dan stationary timer sebelum carve diaktifkan; area cost modifier untuk zona berbahaya sementara (Unity Technologies, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Aturan praktis: objek diam atau berpindah jarang → carve; objek terus bergerak (kendaraan/NPC lain) → avoidance.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang komponen obstacle dengan mode carve aktif hanya pada pintu, barikade, atau peti yang berhenti. 2. Tetapkan move_threshold (misal 0,2 m) dan time_to_stationary (misal 0,5 s) agar benda yang masih bergoyang tidak memicu carving berulang. 3. Untuk objek bergerak cepat seperti mobil, biarkan NavMesh utuh dan gunakan penghindaran lokal (Bab 9). 4. Uji bahwa rute agen otomatis berputar ke koridor alternatif setelah pintu terkunci (Unity Technologies, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Jika 30 kotak fisika berguling selama 2 detik dengan carving menyala setiap frame tanpa time_to_stationary, mesin memicu 30 x 120 = 3.600 operasi pemotongan poligon. Dengan memasang time_to_stationary = 0,5 detik dan hanya memotong setelah kotak diam, jumlah carving turun menjadi paling banyak 30 operasi (pengurangan 99,17%). Latihan: tentukan mode NavMeshObstacle yang tepat untuk (a) gerbang kastil, (b) patroli robot beroda, (c) reruntuhan jembatan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup deformasi terrain voxel saat runtime penuh.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar langsung ke penghindaran tabrakan kerumunan Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan fitur Carving pada karakter pemain yang berlari terus-menerus sehingga NavMesh di sekitar pemain direkonstruksi 60 kali per detik.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Navigasi Kerumunan dan Penghindaran Tabrakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengelola pergerakan puluhan hingga ratusan agen yang saling berbagi ruang NavMesh tanpa saling tumpang tindih, macet di pintu sempit, atau bergetar saat berpapasan.</p>
<details>
<summary><h3>A. Local Avoidance versus Global Pathfinding</h3></summary>
<p><strong>Catatan:</strong> Memisahkan tugas perencanaan rute jarak jauh dari reaksi penghindaran benturan jarak dekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendiagnosis apakah kegagalan gerak agen bersumber dari cacat global pathfinding atau kelemahan local avoidance.</p>
<h4>Poin bahasan</h4><p>Perbedaan horizon waktu (detik hingga menit untuk global vs sub-detik untuk local); alur kerja Preferred Velocity dari path follower ke solver penghindaran tabrakan; keterbatasan avoidance lokal yang tidak mampu menavigasi rintangan cekung berbentuk huruf U (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Global solver menghasilkan v_pref; local solver mengubah v_pref menjadi v_safe yang bebas tabrakan untuk jendela waktu tau.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Biarkan NavMesh/A* menghitung arah umum dan waypoint berikutnya. 2. Ubah arah tersebut menjadi v_pref berdasarkan max_speed. 3. Umpankan v_pref beserta daftar tetangga radius R_avoid ke local avoidance solver. 4. Jalankan hasilnya pada integrator kinematika Bab 2.C (Rabin, 2020; Recast Navigation, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Agen A ingin bergerak ke kanan dengan v_pref = (4, 0) m/s sementara Agen B berada 3 m di depan bergerak ke kiri (-4, 0) m/s. Global pathfinder tidak melihat agen bergerak sehingga tetap mengembalikan jalur lurus. Local avoidance mendeteksi potensi tabrakan dalam 3 / (4+4) = 0,375 detik dan menggeser arah kedua agen sedikit serong agar berpapasan mulus. Latihan: sebutkan dua gejala bug yang menunjukkan local avoidance terlalu kuat terhadap arah global.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fisika tumbukan impuls keras antar kendaraan cepat.</p>
<h4>Keterkaitan</h4><p>Menyatukan hasil global Bab 8 dengan algoritma khusus RVO/ORCA di Subbab 9.B.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan local avoidance untuk menemukan jalan keluar dari ruangan bersekat alih-alih memperbarui NavMesh atau pathfinding.</p>
</details>
<details>
<summary><h3>B. Velocity Obstacles, RVO, dan ORCA</h3></summary>
<p><strong>Catatan:</strong> Mengenal algoritma penghindaran tabrakan timbal-balik standar industri untuk menghindari gerakan tarian osilasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan Velocity Obstacle (VO) dengan Reciprocal Velocity Obstacle (RVO/ORCA) serta menafsirkan jendela prediksi waktu tau.</p>
<h4>Poin bahasan</h4><p>Konsep ruang kecepatan terlarang (Velocity Obstacle cone); penyebab osilasi ketika dua agen bereaksi penuh secara sepihak; pembagian tanggung jawab 50%-50% pada RVO; formulasi batasan setengah bidang linier (half-plane constraints) dalam ORCA (Sunshine-Hill dalam Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Pada ORCA, tiap agen mengambil minimal 50% (u/2) dari koreksi kecepatan minimum u untuk keluar dari tabrakan dalam horizon tau.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan posisi, kecepatan, dan radius tetangga terdekat dalam radius persepsi. 2. Hitung vektor koreksi kecepatan u minimum untuk menghindari benturan dalam waktu tau (misal 2 detik). 3. Bentuk garis batas setengah bidang ORCA dengan pergeseran v_A + 0,5 * u. 4. Cari kecepatan baru v_safe terdekat dengan v_pref yang memenuhi semua setengah bidang tetangga (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Dua agen masing-masing ber-radius 0,5 m berhadapan di jarak 4 m. Bila kedua agen memilih kecepatan baru dengan koreksi 100% tanpa pembagian tanggung jawab, keduanya bergeser lalu kembali ke tengah setiap tick (osilasi). Dengan ORCA (pembagian 50%), bila vektor penghindaran minimum yang dibutuhkan adalah u = (0, 2) m/s, Agen A mengambil + (0, 1) m/s dan Agen B mengambil - (0, 1) m/s sehingga keduanya langsung berpapasan bersih. Latihan: hitung besar kecepatan relatif dan waktu tabrakan jika dua agen ber-radius 0,4 m terpisah 6 m saling mendekat dengan kelajuan 1,5 m/s masing-masing.</p>
<h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian geometri pemrograman linier 2D ORCA secara formal.</p>
<h4>Keterkaitan</h4><p>Menjadi mekanisme inti di balik sistem kerumunan DetourCrowd pada Subbab 9.C.</p>
<h4>Kesalahan umum</h4><p>Menyetel nilai tau terlalu kecil (misal 0,1 s) sehingga agen baru berbelok di milidetik terakhir dan selalu terlihat menyerempet tubuh temannya.</p>
</details>
<details>
<summary><h3>C. DetourCrowd dan Formasi Kelompok</h3></summary>
<p><strong>Catatan:</strong> Mengelola pergerakan pasukan terkoordinasi agar tetap teratur saat berbaris maupun melewati tikungan sempit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan posisi slot relatif (formation offsets) dengan pemimpin virtual dan konfigurasi parameter prioritas DetourCrowd.</p>
<h4>Poin bahasan</h4><p>Fitur bawaan DetourCrowd (spatial grid, velocity sampling, corridor management); formasi garis, baji (wedge), dan kotak menggunakan slot offset relatif terhadap anchor pemimpin; penanganan kecepatan adaptif agar anggota di belakang tidak tertinggal (Bjore dalam Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>P_slot_i = P_leader + R(theta_leader) * offset_i.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu titik jangkar pemimpin (leader atau virtual anchor) yang mengikuti jalur NavMesh. 2. Putar vektor offset tiap anggota berdasarkan arah hadap anchor. 3. Perbarui tujuan Arrive tiap anggota ke P_slot_i masing-masing dengan kecepatan adaptif (lebih cepat sedikit bila tertinggal). 4. Biarkan DetourCrowd menjaga agar anggota tidak saling bertubrukan saat koridor menyempit (Recast Navigation, 2026; Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah regu 4 prajurit memakai formasi kotak dengan offset lokal: (-1, 1), (1, 1), (-1, -1), (1, -1) meter. Saat anchor berada di (10, 20) menghadap sumbu +X (rotasi 0 derajat), slot anggota depan kanan adalah (11, 21). Jika anchor berbelok 90 derajat ke +Y, offset (1, 1) diputar menjadi (-1, 1) → posisi dunia (9, 21). Latihan: tentukan posisi keempat slot jika anchor di (0, 0) menghadap sudut 180 derajat.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kontrol manuver armada kapal perang besar dengan radius belok panjang.</p>
<h4>Keterkaitan</h4><p>Menggabungkan steering (Bab 3.D), NavMesh (Bab 8), dan ORCA (Subbab 9.B).</p>
<h4>Kesalahan umum</h4><p>Membuat seluruh anggota skuad meminta jalur menuju titik yang sama persis dengan pemimpin sehingga semua prajurit bertumpuk di tujuan akhir.</p>
</details>
<details>
<summary><h3>D. Resolusi Deadlock dan Antrean di Pintu Sempit</h3></summary>
<p><strong>Catatan:</strong> Mencegah agen saling mengunci ketika dua kelompok berlawanan arah memasuki lorong sempit secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang mekanisme prioritas lewat (right-of-way), antrean berurut, dan timeout pemulihan macet (unstuck recovery).</p>
<h4>Poin bahasan</h4><p>Penyebab deadlock simetris di pintu selebar 1 agen; sistem prioritas berdasarkan bobot/ID/jarak sisa; mekanisme sidestep atau mundur sementara bagi agen berprioritas rendah; deteksi stuck berbasis perpindahan kumulatif minimum dalam jendela waktu tertentu (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi stuck terdeteksi bila |P(t) - P(t - W)| kurang dari eps_stuck sementara agen berada dalam status bergerak aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan nilai prioritas avoidance (misal pemain dan bos tertinggi, prajurit biasa lebih rendah). 2. Jika dua agen berhadapan dan salah satu berprioritas lebih rendah, arahkan agen tersebut mundur atau minggir ke sisi kanan lorong. 3. Pantau kecepatan gerak riil setiap 1 detik; bila agen tidak maju lebih dari eps_stuck selama 3 detik, picu replanning ulang atau dorongan resolusi aman. 4. Pada area antrean, gunakan slot titik tunggu berderet.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah koridor sempit selebar 1,2 m dilalui NPC ber-radius 0,5 m yang ingin bergerak 3 m/s. Deteksi macet memakai jendela W = 2,0 detik dan ambang jarak eps_stuck = 0,4 m. Jika NPC hanya bergeser 0,15 m akibat dorong-dorongan di pintu, sistem mengidentifikasi deadlock (0,15 kurang dari 0,4) dan menaikkan bobot mengalah pada agen ber-ID lebih besar selama 1,5 detik. Latihan: rancang kriteria timeout stuck yang aman bagi agen yang sedang mengantre di belakang teman.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas simulasi lalu lintas jalan raya lengkap dengan lampu merah multi-jalur.</p>
<h4>Keterkaitan</h4><p>Melengkapi stabilitas DetourCrowd (Subbab 9.C) untuk level koridor padat.</p>
<h4>Kesalahan umum</h4><p>Memakai timeout stuck yang langsung memindahkan (teleport) NPC tepat di depan mata kamera pemain, merusak imersi visual.</p>
</details>
<details>
<summary><h3>E. Pengujian Beban Ratusan Agen secara Real-Time</h3></summary>
<p><strong>Catatan:</strong> Merancang skenario benchmark terukur untuk memverifikasi kinerja navigasi kerumunan sebelum rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun protokol stress test dengan metrik waktu CPU per agen, jumlah tabrakan residual, dan persentase sampai tujuan.</p>
<h4>Poin bahasan</h4><p>Skenario uji klasik (lingkaran silang antipodal, dua lorong berlawanan, dan konvergensi ke satu titik); pemantauan waktu frame p95/p99 (bukan hanya rata-rata); trade-off jumlah tetangga maksimum (maxNeighbors) terhadap kehalusan gerakan (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Throughput agen = Jumlah Agen Aktif / Waktu Update Crowd (ms).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun adegan uji otomatis tanpa grafis berat (atau profil CPU terisolasi). 2. Uji 50, 100, 200, dan 400 agen pada skenario lingkaran silang. 3. Catat waktu rata-rata, persentil p99, dan jumlah penetrasi tubuh antar-agen. 4. Pangkas nilai maxNeighbors (misal dari 16 menjadi 6–8) jika waktu p99 melebihi anggaran (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji 200 agen di skenario lingkaran silang, menetapkan maxNeighbors = 16 menghabiskan 3,2 ms per frame. Saat diturunkan ke maxNeighbors = 6, waktu CPU turun menjadi 1,35 ms (penghematan 57,8%) dengan kenaikan kejadian saling sentuh hanya kurang dari 2%. Latihan: hitung penghematan persentase jika penurunan radius tetangga memangkas waktu update crowd 150 agen dari 2,4 ms menjadi 1,1 ms.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup profiling GPU rendering kerumunan instanced mesh.</p>
<h4>Keterkaitan</h4><p>Menutup blok Navigasi (Bab 4–9) dan menjadi jembatan menuju arsitektur optimasi di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menguji kinerja hanya dengan 10 agen pada mesin pengembang berkecepatan tinggi sehingga game tersendat parah saat pertempuran 150 NPC di perangkat konsumen.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Finite State Machine (FSM) dan HFSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai blok Pengambilan Keputusan (Bab 10–14) dengan mempelajari teknik paling klasik, ringan, dan mudah dipahami dalam sejarah Game AI, yakni State Machine hingga bentuk hierarkisnya (HFSM).</p>
<details>
<summary><h3>A. Komponen State, Transisi, dan Guard Condition</h3></summary>
<p><strong>Catatan:</strong> Memetakan perilaku karakter diskrit menjadi simpul keadaan dan panah perpindahan bersyarat yang tidak ambigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun diagram transisi state lengkap beserta tabel guard condition untuk NPC penjaga patroli.</p>
<h4>Poin bahasan</h4><p>Definisi State (mode perilaku tunggal pada satu waktu), Transition (perpindahan antar-state), Event/Trigger (pemicu eksternal), dan Guard Condition (syarat boolean); kelengkapan dan determinisme agar tidak ada kondisi tumpang tindih dua transisi aktif serentak (Buckland, 2005; Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>FSM didefinisikan sebagai tupel (S, s_0, Sigma, delta) dengan state S, state awal s_0, input/kondisi Sigma, dan fungsi transisi delta.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh mode perilaku eksklusif NPC (Idle, Patrol, Alert, Chase, Attack, Dead). 2. Gambar panah transisi hanya untuk perpindahan yang sah secara desain. 3. Tuliskan guard condition eksplisit lengkap dengan prioritas jika lebih dari satu syarat bernilai benar. 4. Verifikasi bahwa tidak ada deadlock state (state tak dapat ditinggalkan selain Dead) (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Seorang penjaga memiliki 4 state: Patrol, Investigate, Chase, dan Attack. Transisi Patrol → Investigate aktif jika terdengar suara; Patrol → Chase jika pemain terlihat dalam 15 m; Chase → Attack jika jarak ≤ 2,5 m. Jika dalam satu tick terdengar suara sekaligus pemain terlihat, prioritas Chase mengalahkan Investigate. Latihan: tambahkan state Flee ketika HP kurang dari 20% beserta seluruh transisi keluarnya jika pemain menjauh lebih dari 25 m.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas state machine parser teks atau protokol jaringan.</p>
<h4>Keterkaitan</h4><p>Memperkenalkan pengambilan keputusan di lapisan Think pada model Bab 1.B.</p>
<h4>Kesalahan umum</h4><p>Membuat state baru dengan kondisi transisi yang saling bertabrakan setiap frame (misal Chase saat ≤ 10 m dan Patrol saat ≥ 10 m).</p>
</details>
<details>
<summary><h3>B. Siklus Hidup OnEnter, OnUpdate, dan OnExit</h3></summary>
<p><strong>Catatan:</strong> Memastikan setiap perubahan state menginisialisasi dan membersihkan sumber daya karakter secara rapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis antarmuka state berbasis tiga metode siklus hidup dan mencegah kebocoran status seperti suara berulang atau target usang.</p>
<h4>Poin bahasan</h4><p>OnEnter untuk persiapan sekali jalan (putar animasi, set kecepatan, reset timer); OnUpdate untuk logika berulang dan evaluasi transisi; OnExit untuk pembersihan (hentikan suara sirene, lepaskan token serangan); urutan eksekusi ketat saat berpindah state (Buckland, 2005).</p>
<h4>Definisi &amp; notasi</h4><p>Saat berpindah dari S_lama ke S_baru: S_lama.OnExit() → current = S_baru → S_baru.OnEnter().</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat interface/kelas dasar IState dengan metode OnEnter(agent), OnUpdate(agent, dt), dan OnExit(agent). 2. Simpan referensi currentState di dalam StateMachine. 3. Pada metode ChangeState(newState), selalu panggil OnExit milik state lama sebelum menetapkan dan memanggil OnEnter milik state baru. 4. Abaikan permintaan ChangeState ke state yang sama kecuali fitur re-enter memang disengaja (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Ketika NPC berpindah dari state Chase ke Attack: OnExit di Chase mematikan efek suara langkah berlari dan membebaskan jalur NavMesh; kemudian OnEnter di Attack mengatur kecepatan menjadi 0 dan memicu animasi ayun pedang. Jika tidak ada OnExit, suara berlari terus terdengar saat NPC diam mengayun senjata. Latihan: tulis isi OnEnter, OnUpdate, dan OnExit untuk state Reload.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas coroutines bahasa spesifik atau async/await.</p>
<h4>Keterkaitan</h4><p>Melengkapi struktur Subbab 10.A dan menyederhanakan integrasi animasi Subbab 1.D.</p>
<h4>Kesalahan umum</h4><p>Memanggil evaluasi transisi dan langsung menghapus state sebelum OnExit selesai sehingga referensi data internal bernilai null.</p>
</details>
<details>
<summary><h3>C. Pola State-Driven Agent (Buckland, 2005)</h3></summary>
<p><strong>Catatan:</strong> Mengimplementasikan objek state terpisah (pola State Design Pattern) dibanding blok switch-case raksasa yang sulit dirawat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merefaktor skrip FSM switch-case menjadi kelas-kelas state terenkapsulasi yang mudah diperluas.</p>
<h4>Poin bahasan</h4><p>Perbandingan switch-case (cepat untuk 3–4 state tetapi sulit dibaca di atas 10 state) dengan pola objek State; penyimpanan data lokal per state versus data bersama pada agen; konsep Global State untuk reaksi darurat seperti menerima damage atau mati tanpa mengulang transisi di tiap state.</p>
<h4>Definisi &amp; notasi</h4><p>Prioritas evaluasi tiap tick: GlobalState.OnUpdate() → CurrentState.OnUpdate().</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pindahkan setiap cabang case ke satu kelas state independen. 2. Gunakan singleton statis untuk state tanpa variabel internal (stateless) atau instansiasi per agen jika memiliki timer/memori lokal. 3. Tambahkan GlobalState opsional untuk mengecek kematian atau efek stun global. 4. Sediakan antarmuka pesan (event/telegram) ringan untuk komunikasi antar-agen (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Pada NPC dengan 12 state, menambahkan aturan 'jika terkena granat stun maka masuk Stunned' memerlukan 12 cabang if baru tanpa GlobalState (total 12 titik rawan lupa). Dengan GlobalState, aturan tersebut cukup ditulis 1 kali pada satu tempat (pengurangan duplikasi kode 91,67%). Latihan: tentukan tiga kondisi darurat yang sebaiknya ditempatkan di GlobalState pada game aksi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup reflection otomatis atau skrip visual berbasis node nodegraph.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pola Subbab 10.B dan menjadi pembanding terhadap Behavior Tree pada Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menaruh variabel timer lokal di dalam objek state bertipe singleton yang dipakai bersama oleh 20 NPC sehingga semua NPC berbagi hitungan mundur yang sama.</p>
</details>
<details>
<summary><h3>D. Hierarchical FSM (HFSM) dan Ledakan Transisi</h3></summary>
<p><strong>Catatan:</strong> Mengatasi masalah kombinasi state dan duplikasi panah transisi melalui pengelompokan super-state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang struktur dua level HFSM untuk memisahkan perilaku tempur dari perilaku non-tempur.</p>
<h4>Poin bahasan</h4><p>Masalah ledakan transisi O(N^2) pada FSM datar; pengelompokan sub-state ke dalam super-state (misal Combat yang membungkus Chase, Strafe, Attack, Reload); transisi tingkat tinggi (misal HP rendah → Flee) cukup dibuat satu panah keluar dari super-state Combat (Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah panah keluar darurat dari K sub-state turun dari K menjadi 1 melalui super-state.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan state yang berbagi aturan transisi luar yang sama ke dalam satu super-state. 2. Berikan setiap super-state sebuah FSM internal beserta default initial sub-state. 3. Evaluasi transisi dari level terluar (super-state) ke terdalam (sub-state) agar kondisi penting langsung mengambil alih. 4. Jalankan OnExit rekursif dari dalam ke luar saat meninggalkan super-state (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah NPC memiliki 5 sub-state dalam mode Combat (Chase, Aim, Shoot, Cover, Reload) dan 3 mode luar (Idle, Flee, Dead). Tanpa HFSM, diperlukan 5 x 3 = 15 panah transisi keluar dari tiap state tempur. Dengan super-state Combat, cukup 1 x 3 = 3 panah keluar (pengurangan 80% jumlah transisi). Latihan: hitung penghematan panah jika ada 6 sub-state Exploration dan 2 kondisi darurat global.</p>
<h4>Batas Cakupan</h4><p>Pembahasan StateTree modern Unreal Engine ditempatkan khusus pada Bab 12.C.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju struktur pohon Behavior Tree (Bab 11) dan StateTree (Bab 12.C).</p>
<h4>Kesalahan umum</h4><p>Membuat kedalaman HFSM lebih dari 4 tingkat sehingga alur eksekusi dan debugging jauh lebih rumit daripada memakai Behavior Tree.</p>
</details>
<details>
<summary><h3>E. Integrasi Event dan Pencegahan Oscillation</h3></summary>
<p><strong>Catatan:</strong> Menjaga kestabilan keputusan NPC di batas ambang sensor agar tidak berkedip bolak-balik antar dua state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan hysteresis band serta minimum dwell time untuk menghilangkan osilasi state.</p>
<h4>Poin bahasan</h4><p>Penyebab osilasi ketika jarak pemain berfluktuasi di sekitar batas transisi tunggal (misal 10,0 m); penerapan hysteresis (masuk Chase di ≤ 9 m, keluar ke Patrol di ≥ 12 m); minimum dwell time (durasi wajib bertahan di suatu state sebelum boleh pindah kecuali kondisi kritis); penanganan event diskrit (pintu terbuka, suara ledakan).</p>
<h4>Definisi &amp; notasi</h4><p>Hysteresis delta_h = R_keluar - R_masuk lebih dari 0; syarat keluar state: t_di_state ≥ t_min_dwell.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jangan pernah memakai angka ambang sama persis untuk transisi masuk dan keluar antar dua state berpasangan. 2. Tetapkan margin hysteresis minimal 15% hingga 30% dari radius pemicu. 3. Pasang minimum dwell time (misal 0,5 s hingga 1,5 s) pada state tak kritis agar animasi tidak terpotong kasar. 4. Log seluruh perpindahan state yang terjadi lebih dari 3 kali per detik sebagai indikator bug osilasi (Millington, 2019; Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Seorang penjaga memiliki ambang tunggal Chase di jarak 10,0 m. Saat pemain berjalan mundur-maju antara 9,9 m dan 10,1 m setiap 0,2 detik, penjaga berpindah Chase ↔ Patrol 5 kali per detik. Dengan menerapkan hysteresis masuk 9,0 m dan keluar 12,0 m (margin 3,0 m = 33,3%), fluktuasi kecil di sekitar 10 m tidak lagi memicu pergantian state. Latihan: rancang nilai hysteresis dan dwell time untuk transisi Idle ↔ Combat berbasis nilai kesehatan pemain.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan sinyal filter Kalman untuk data sensor fisik.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum memasuki arsitektur Behavior Tree pada Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menerapkan minimum dwell time pada state Patrol sehingga NPC tetap berjalan santai meski sudah ditembak pemain dari jarak dekat.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Behavior Tree: Arsitektur dan Semantik Node</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan arsitektur pohon perilaku (Behavior Tree) sebagai pengganti modular bagi FSM besar, mencakup kontrak status tiga nilai, node komposit, dekorator, daun aksi, dan memori bersama Blackboard.</p>
<details>
<summary><h3>A. Root, Tick, dan Status (Success, Failure, Running)</h3></summary>
<p><strong>Catatan:</strong> Memahami model eksekusi traversal pohon dari simpul akar setiap siklus pembaruan AI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak propagasi status tiga nilai dari node daun ke akar pada sebuah pohon perilaku sederhana.</p>
<h4>Poin bahasan</h4><p>Konsep tick traversal yang dapat terjadi 10–30 Hz; makna tiga nilai balik standar (Success, Failure, Running); alasan status Running memungkinkan aksi lintas frame seperti berjalan menuju pintu tanpa memblokir game loop (Millington, 2019; Epic Games, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Hasil evaluasi node: enum Status dalam (Success, Failure, Running).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai pemanggilan Tick() dari node Root menuju anak aktif. 2. Setiap node mengembalikan Success bila tugas tuntas, Failure bila gagal atau syarat tidak terpenuhi, dan Running bila masih berlangsung lintas tick. 3. Propagasikan status tersebut kembali ke node induk untuk menentukan cabang berikutnya. 4. Hindari pemblokiran loop while di dalam node aksi (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah NPC menjalankan tugas MoveToCover yang membutuhkan 2,5 detik pada frekuensi tick Behavior Tree 10 Hz (setiap 100 ms). Pada tick ke-1 sampai ke-24, node daun MoveToCover mengembalikan Running sehingga pohon tahu agen sedang sibuk. Pada tick ke-25 (detik 2,5), jarak ke titik lindung tercapai dan node mengembalikan Success. Latihan: berapa kali tick mengembalikan Running untuk aksi reload berdurasi 1,8 detik jika pohon di-tick pada 5 Hz?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian event-driven khusus Unreal Engine (diuraikan di Bab 12.B).</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh node pada Subbab 11.B sampai 11.E dan pola lanjut di Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memanggil fungsi tidur (sleep) atau perulangan panjang di dalam tick node sehingga seluruh frame permainan membeku hingga aksi selesai.</p>
</details>
<details>
<summary><h3>B. Composite Nodes: Sequence, Selector, dan Parallel</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan beberapa sub-perilaku menjadi urutan logika berjenjang, pilihan alternatif, maupun eksekusi simultan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang alur prioritas menggunakan Sequence (AND), Selector (OR), dan Parallel beserta aturan penghentiannya.</p>
<h4>Poin bahasan</h4><p>Sequence (berjalan kiri ke kanan, berhenti segera pada Failure pertama); Selector/Fallback (berjalan kiri ke kanan, berhenti segera pada Success pertama); Parallel (menjalankan beberapa cabang bersamaan dengan kebijakan RequireOne atau RequireAll); perbedaan varian Memory versus Reactive (Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Sequence = logika AND berurutan; Selector = logika OR berurutan dengan prioritas menurun dari kiri ke kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan Selector pada cabang atas untuk memilih prioritas utama (misal Bertahan Hidup → Tempur → Patroli). 2. Gunakan Sequence di bawahnya untuk langkah wajib berurutan (misal Cari Musuh → Bidik → Tembak). 3. Gunakan Parallel hanya untuk aksi simultan yang benar-benar independen (misal Berlari sambil Memutar Kepala). 4. Pastikan urutan cabang Selector menempatkan kondisi paling mendesak di sisi paling kiri (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Pada sebuah Selector dengan 3 anak berstatus berurutan: Anak-1 (Flee) mengembalikan Failure, Anak-2 (Attack) mengembalikan Success, Anak-3 (Patrol) tidak pernah dievaluasi. Node Selector langsung mengembalikan Success. Sebaliknya, pada Sequence berisi [HasAmmo: Success, AimAtTarget: Running, Fire: belum jalan], Sequence langsung mengembalikan Running dan mengingat posisi di Anak-2. Latihan: tentukan hasil akhir sebuah Parallel (kebijakan RequireAll) dengan dua anak berstatus Success dan Running.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas RandomSelector berbobot peluang yang dibahas sebagai ekstensi sederhana.</p>
<h4>Keterkaitan</h4><p>Memakai status tiga nilai dari Subbab 11.A dan dilengkapi dekorator pada Subbab 11.C.</p>
<h4>Kesalahan umum</h4><p>Menempatkan cabang Patroli yang selalu mengembalikan Success di sebelah kiri cabang Serang pada Selector sehingga NPC tidak pernah menyerang.</p>
</details>
<details>
<summary><h3>C. Decorator Nodes: Inverter, Cooldown, dan Conditional</h3></summary>
<p><strong>Catatan:</strong> Membungkus satu node anak untuk memodifikasi hasil balik, membatasi frekuensi, atau mengunci akses bersyarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan dekorator standar guna menjaga pohon tetap ringkas tanpa menduplikasi node kondisi.</p>
<h4>Poin bahasan</h4><p>Inverter (membalik Success dan Failure, membiarkan Running); Succeeder/Failer; Repeater dan Retry; Cooldown (menolak eksekusi sebelum jeda minimum berlalu); Conditional Guard untuk menghindari duplikasi node Sequence pengecekan (Millington, 2019; Epic Games, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Inverter(Success) = Failure; Inverter(Failure) = Success; Inverter(Running) = Running.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tambahkan Cooldown di atas aksi mahal atau kuat (misal melempar granat setiap 12 detik). 2. Bungkus pengecekan kondisi negatif (seperti TidakAdaPeluru) menggunakan Inverter di atas HasAmmo. 3. Pastikan dekorator hanya membungkus tepat satu node anak. 4. Pada engine modern seperti Unreal, gunakan Observer Aborts di dekorator bila kondisi harus memutus aksi yang sedang berjalan (Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah NPC boss memiliki jurus hentakan tanah dengan dekorator Cooldown 8,0 detik. Pada detik ke-0,0 jurus dieksekusi dan mengembalikan Success. Ketika cabang yang sama diuji lagi pada detik ke-3,5 dan ke-7,9, Cooldown mengembalikan Failure sehingga pohon beralih ke serangan biasa. Pada detik ke-8,1, Cooldown mengizinkan jurus aktif kembali. Latihan: tentukan nilai akhir Inverter(Sequence(Success, Failure)).</p>
<h4>Batas Cakupan</h4><p>Detail mekanisme abort observer spesifik Unreal dibahas di Bab 12.B.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan node komposit Subbab 11.B dan berinteraksi dengan data Blackboard Subbab 11.E.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Inverter pada hasil Running sehingga aksi yang sedang berjalan malah diubah statusnya secara keliru.</p>
</details>
<details>
<summary><h3>D. Leaf Action dan Condition Nodes</h3></summary>
<p><strong>Catatan:</strong> Merancang node daun yang fokus pada satu tugas atomik serta memisahkan pengecekan fakta dari efek samping.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memecah perilaku kompleks menjadi node daun berpotensi pakai ulang (reusable) dengan kontrak input-output jelas.</p>
<h4>Poin bahasan</h4><p>Condition node (fungsi murni tanpa efek samping, hanya mengembalikan Success/Failure); Action node (mengubah status karakter, mengirim perintah navigasi, atau memutar animasi); prinsip single responsibility agar node seperti MoveTo dan PlayAnimation bisa dipakai banyak arketipe musuh.</p>
<h4>Definisi &amp; notasi</h4><p>Condition: Read(Blackboard) → (Success, Failure); Action: Mutate(Agent/World) → (Success, Failure, Running).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hindari membuat satu Action node raksasa seperti DoFullCombat(). 2. Pecah menjadi aksi kecil: FindCover, MoveToPosition, FaceTarget, dan FireBurst. 3. Pastikan Condition node tidak mengubah variabel dunia atau memicu animasi. 4. Tambahkan penanganan error aman di Action node (misal target mati saat bergerak → kembalikan Failure) (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah studio membuat 4 musuh (Prajurit, Sniper, Medic, Heavy) dari 12 aksi atomik yang dapat dipakai ulang, total node yang perlu dikoding hanya 12 kelas alih-alih 4 x 6 = 24 kelas perilaku spesifik (hemat 50% biaya pemeliharaan dan pengujian). Latihan: pecah perilaku 'melempar granat ke arah pemain jika bersembunyi' menjadi 2 Condition node dan 2 Action node.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detail binding API spesifik C# Unity atau C++ Unreal Engine.</p>
<h4>Keterkaitan</h4><p>Menjadi blok bangunan yang dikomposisikan oleh Bab 11.B dan membaca kunci dari Blackboard Bab 11.E.</p>
<h4>Kesalahan umum</h4><p>Menyisipkan logika pengurangan amunisi atau pemutaran suara di dalam Condition node sehingga evaluasi cabang gagal meninggalkan efek samping tidak diinginkan.</p>
</details>
<details>
<summary><h3>E. Blackboard sebagai Memori Bersama</h3></summary>
<p><strong>Catatan:</strong> Menyediakan papan data terpusat per agen atau per skuad agar node-node dalam pohon dapat bertukar informasi tanpa kopling langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang skema kunci Blackboard yang bertipe kuat (typed keys) dan mencegah polusi nama kunci.</p>
<h4>Poin bahasan</h4><p>Pola Blackboard (key-value store terstruktur); pemisahan Instance Blackboard (per NPC) dari Shared/Squad Blackboard (untuk koordinasi); tipe data umum (Object/Actor, Vector3, Float, Bool, Enum); keuntungan decoupling dibanding referensi antar-node langsung (Epic Games, 2026; Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap entri Blackboard dipetakan sebagai (key_id, value, timestamp_updated).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan kunci bertipe kuat menggunakan enum atau konstanta ID integer (hindari string mentah yang rawan salah ketik di hot loop). 2. Kelompokkan kunci menjadi Persepsi (TargetActor, LastKnownPos), Status (HealthRatio, HasAmmo), dan Taktis (AssignedCover). 3. Catat siapa penulis tunggal (single writer) untuk tiap kunci agar tidak terjadi tabrakan nilai. 4. Bersihkan referensi actor mati secara otomatis (Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Jika satu NPC mengakses 6 kunci Blackboard per tick pada 20 Hz, lookup menggunakan hash string melakukan 6 x 20 = 120 kali hashing per detik per agen (12.000 kali/detik untuk 100 agen). Dengan mengonversi nama kunci menjadi indeks integer sekali saat inisialisasi, biaya lookup berubah menjadi akses array O(1) tanpa alokasi memori. Latihan: susun tabel 6 kunci Blackboard beserta tipe data dan penulisnya untuk NPC penjaga.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas replikasi Blackboard antar-klien melalui jaringan multipemain.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan menjadi prasyarat sistem observasi perubahan kunci pada Bab 12.B.</p>
<h4>Kesalahan umum</h4><p>Membiarkan 5 node berbeda menulis nilai ke kunci TargetPosition secara bergantian tanpa kontrak pemilik data sehingga NPC kebingungan berpindah arah.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Pola Behavior Tree Lanjut dan Implementasi Engine</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat penerapan Behavior Tree pada tingkat produksi profesional menggunakan fitur reaktif, interupsi dinamis, hibrida StateTree di Unreal Engine 5, serta alat debugging visual.</p>
<details>
<summary><h3>A. Reactive Selector dan Prioritas Interupsi</h3></summary>
<p><strong>Catatan:</strong> Memungkinkan pohon perilaku segera meninggalkan tugas berprioritas rendah begitu ancaman baru muncul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Memory Selector dan Reactive Selector serta mencegah pemborosan reset aksi yang masih valid.</p>
<h4>Poin bahasan</h4><p>Kelemahan Memory Selector saat musuh muncul di tengah tugas patroli panjang; mekanisme re-evaluasi anak berprioritas tinggi tiap tick pada Reactive Selector; penanganan pembersihan (OnAbort) pada cabang yang terputus di tengah status Running.</p>
<h4>Definisi &amp; notasi</h4><p>Saat anak i mengembalikan Success/Running pada Reactive Selector dan anak j kurang dari i tiba-tiba aktif, anak i wajib menerima sinyal Abort().</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan Reactive Selector hanya pada titik percabangan prioritas utama. 2. Pastikan seluruh Action node mengimplementasikan callback OnAbort() untuk melepas target gerak atau suara yang sedang aktif. 3. Gunakan Memory Sequence untuk urutan langkah yang tidak boleh diulang dari awal jika sudah separuh selesai. 4. Uji skenario interupsi saat karakter sedang di tengah animasi (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Pada tugas patroli 10 detik, jika penjaga sedang berjalan ke titik B (detik ke-4) dan tiba-tiba mendengar ledakan di sebelah kiri, Memory Selector harus menunggu hingga detik ke-10 selesai sebelum mengevaluasi cabang ledakan. Reactive Selector memeriksa cabang Investigasi setiap tick (misal tiap 0,1 s) sehingga menghentikan patroli dalam ≤ 100 ms. Latihan: jelaskan risiko jika node anak Sequence di bawah Reactive Selector memicu biaya komputasi berat tiap tick.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembatalan tugas lintas thread CPU.</p>
<h4>Keterkaitan</h4><p>Memperluas Selector dasar (Bab 11.B) menuju sistem event-driven Unreal pada Subbab 12.B.</p>
<h4>Kesalahan umum</h4><p>Lupa memanggil pembersihan navigasi di OnAbort() sehingga NPC meninggalkan status animasi menembak meski sudah beralih kabur.</p>
</details>
<details>
<summary><h3>B. Dynamic Abort dan Flow Control di Unreal Engine</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan model event-driven Behavior Tree Unreal Engine yang hanya mengevaluasi cabang saat kunci Blackboard berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih mode Observer Aborts (None, Self, Lower Priority, Both) yang tepat pada dekorator Unreal Engine.</p>
<h4>Poin bahasan</h4><p>Perbedaan Behavior Tree Unreal Engine (event-driven, tidak me-tick dari root tiap frame) dibanding implementasi klasik; peran Observer Aborts pada dekorator Blackboard; peran node Services yang berjalan periodik terpisah dari leaf action (Epic Games, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Mode abort: Self (hentikan cabang ini saat kondisi gagal), Lower Priority (hentikan saudara kanan saat kondisi ini berubah benar), Both (gabungan keduanya).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang node Service pada cabang komposit untuk memperbarui jarak atau pengecekan sensor setiap interval tertentu (misal 0,25 s). 2. Pasang dekorator Blackboard di cabang Tempur dengan Observer Aborts = Lower Priority (atau Both). 3. Saat kunci TargetActor terisi, dekorator langsung memutus cabang Patroli tanpa perlu polling terus-menerus dari root. 4. Verifikasi alur abort menggunakan editor visual saat runtime (Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 40 NPC berjalan di Unreal Engine, memindahkan polling deteksi musuh ke Service tiap 0,5 detik mengurangi evaluasi pohon penuh dibanding tick klasik 20 Hz dari 800 evaluasi/detik menjadi sekitar 80 pembaruan data/detik ditambah eksekusi cabang hanya saat terjadi perubahan kondisi (hemat lebih dari 85% beban traversal). Latihan: tentukan mode Observer Aborts terbaik untuk dekorator 'HP lebih dari 30%' yang membungkus cabang Menyerang di kiri cabang Kabur.</p>
<h4>Batas Cakupan</h4><p>Tidak mengajarkan tata letak visual Blueprint atau kode C++ lengkap (lihat Buku 20).</p>
<h4>Keterkaitan</h4><p>Menerjemahkan teori Subbab 11.E dan 12.A ke dokumentasi resmi Unreal Engine.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Observer Aborts = Both pada kunci jarak float yang berubah setiap milimeter sehingga cabang aktif terus-menerus terpotong dan diulang.</p>
</details>
<details>
<summary><h3>C. StateTree sebagai Hibrida FSM dan Behavior Tree</h3></summary>
<p><strong>Catatan:</strong> Mengenal arsitektur StateTree modern Unreal Engine 5 yang menggabungkan kejelasan transisi state dengan kekuatan selector hierarkis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan kapan lebih menguntungkan memakai StateTree dibanding Behavior Tree tradisional pada proyek baru.</p>
<h4>Poin bahasan</h4><p>Struktur StateTree (State, Tasks, Transitions, Evaluators, dan Conditions); penggabungan Selector bergaya Behavior Tree dengan transisi eksplisit FSM; kinerja memori lebih ringan dan dukungan data-binding kuat pada Unreal Engine 5 serta ekosistem Mass Entity (Epic Games, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Pilihan arsitektur berdasarkan kebutuhan: transisi eksplisit + performa tinggi → StateTree; pohon keputusan modular besar + tim terbiasa BT → Behavior Tree.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan Evaluator global di root StateTree untuk menyegarkan fakta penting sekali per tick. 2. Kelompokkan perilaku ke dalam hierarki state seperti HFSM namun gunakan pemilihan anak berbasis selector kondisi. 3. Definisikan transisi eksplisit saat kondisi berubah atau tugas selesai (On State Completed/Failed). 4. Manfaatkan StateTree Debugger untuk memeriksa alasan tiap perpindahan state (Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sistem AI warga kota membutuhkan 300 NPC dengan 4 status sederhana (Berjalan, Duduk, Bicara, Menghindar). Dalam StateTree dengan dukungan data ringan per instance dan tanpa overhead dekorator event berat untuk setiap agen, pemetaan state dan transisi eksplisit menjadi lebih ringkas serta terpantau langsung di Debugger bawaan UE5. Latihan: petakan struktur NPC Penjaga dari Bab 10.A ke dalam hierarki StateTree dua level.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detail API MassEntity C++ skala puluhan ribu entitas.</p>
<h4>Keterkaitan</h4><p>Menyintesis pengetahuan HFSM (Bab 10.D) dan Behavior Tree (Bab 11–12.B).</p>
<h4>Kesalahan umum</h4><p>Memigrasikan Behavior Tree produksi yang sudah stabil secara paksa ke StateTree tanpa analisis biaya ulang dan kebutuhan performa nyata.</p>
</details>
<details>
<summary><h3>D. Subtree Modular dan Data-Driven Assets</h3></summary>
<p><strong>Catatan:</strong> Memecah pohon perilaku raksasa menjadi sub-pohon pakai ulang agar desainer dapat merakit arketipe musuh baru tanpa menyentuh kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang pustaka subtree standar (Run Behavior / Subtree) dengan parameter konfigurasi berbasis aset data.</p>
<h4>Poin bahasan</h4><p>Masalah pohon monolitik dengan ratusan node yang sulit dibaca; pemisahan subtree spesifik (Investigasi, Mencari Cover, Menembak, Mengobati); injeksi parameter (jarak serang, waktu tunggu, animasi) dari Data Asset atau JSON agar satu pohon dapat melahirkan banyak varian musuh.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio pakai ulang subtree = (Total penggunaan subtree di semua arketipe) / (Jumlah subtree unik).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi blok perilaku yang muncul di lebih dari dua tipe NPC. 2. Ekstrak blok tersebut menjadi aset subtree mandiri dengan kontrak kunci Blackboard yang terdokumentasi jelas. 3. Pindahkan angka magis (damage, cooldown, radius) ke struktur konfigurasi Data Asset eksternal. 4. Sediakan preset arketipe (Sniper, Assault, Medic) yang merujuk subtree sama dengan parameter berbeda (Rabin, 2020; Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah game memiliki 6 tipe musuh yang seluruhnya memakai 3 subtree bersama (NavigasiCover, InvestigasiSuara, ReaksiStun). Tanpa modularitas, perbaikan bug di alur InvestigasiSuara harus disunting di 6 pohon terpisah. Dengan subtree modular, perbaikan cukup dilakukan 1 kali dan langsung berlaku pada keenam musuh (menghemat 83,3% waktu sunting berulang). Latihan: rancang kontrak 3 kunci input dan 1 kunci output untuk subtree 'Mencari dan Memasuki Cover'.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sistem asset versioning Git LFS untuk berkas biner engine.</p>
<h4>Keterkaitan</h4><p>Menurunkan praktik rekayasa modular dari Bab 11.D ke tingkat manajemen proyek.</p>
<h4>Kesalahan umum</h4><p>Membuat ketergantungan nama kunci hardcoded berbeda antara pohon induk dan subtree sehingga subtree selalu gagal membaca target.</p>
</details>
<details>
<summary><h3>E. Debugging Visual Behavior Tree saat Runtime</h3></summary>
<p><strong>Catatan:</strong> Menemukan penyebab perilaku NPC aneh secara cepat dengan menyorot cabang aktif dan riwayat evaluasi node di layar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca log transisi node aktif dan merekonstruksi alasan kegagalan cabang menggunakan alat debug visual.</p>
<h4>Poin bahasan</h4><p>Indikator warna status node (hijau Success, merah Failure, kuning Running, abu-abu tidak dievaluasi); ring buffer riwayat N keputusan terakhir; overlay teks di atas kepala NPC menampilkan nama daun aktif dan nilai kunci Blackboard penting; replay deterministik saat QA menemukan bug langka (Epic Games, 2026; Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Buffer riwayat per agen menyimpan tupel (timestamp, node_id, status_lama, status_baru, alasan_abort).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Aktifkan overlay 3D di atas NPC terpilih yang menampilkan state aktif dan target sekarang. 2. Simpan riwayat 50 transisi terakhir per NPC dalam circular buffer ringan saat build debug. 3. Saat NPC bertindak aneh, hentikan simulasi dan periksa node terakhir yang mengembalikan Failure tak terduga. 4. Bandingkan nilai Blackboard saat kegagalan dengan syarat dekorator terkait (Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Circular buffer berkapasitas 50 entri berukuran 16 byte per entri hanya menghabiskan 800 byte per NPC. Untuk 100 NPC aktif dalam build pengujian, total memori telemetri debug hanya 80 KB (sangat kecil dibanding ribuan KB tekstur). Latihan: tulis format satu baris log paling informatif untuk mendiagnosis mengapa cabang 'LemparGranat' tidak pernah dijalankan.</p>
<h4>Batas Cakupan</h4><p>Alat profiler CPU dan logging telemetri tingkat produksi diperluas pada Bab 18.E dan Bab 19.B.</p>
<h4>Keterkaitan</h4><p>Menutup blok Behavior Tree (Bab 11–12) sebelum masuk ke perencanaan aksi GOAP pada Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mencetak log teks ke konsol setiap frame dari seluruh 100 NPC sehingga kecepatan game jatuh dan pesan error penting tenggelam dalam ribuan baris spam.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Goal-Oriented Action Planning (GOAP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari paradigma perencanaan aksi otomatis yang dipopulerkan oleh Jeff Orkin (2006) melalui F.E.A.R., di mana agen merangkai sendiri urutan tindakan untuk mencapai sasaran berdasarkan kondisi dunia saat ini.</p>
<details>
<summary><h3>A. Paradigma Perencanaan STRIPS dan F.E.A.R.</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa perencanaan dinamis menyelesaikan ledakan kompleksitas kombinasi perilaku pada AI tempur taktis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fundamental antara penentuan alur eksplisit (FSM/BT) dan pencarian urutan aksi (GOAP).</p>
<h4>Poin bahasan</h4><p>Model STRIPS (Stanford Research Institute Problem Solver); motivasi F.E.A.R. menggunakan perencanaan agar prajurit bereaksi kreatif saat pintu terhalang atau amunisi habis; pemisahan definisi aksi independen dari urutan eksekusi; pengurangan kopling antar-perilaku (Orkin, 2006).</p>
<h4>Definisi &amp; notasi</h4><p>GOAP merumuskan masalah: diberikan state awal S_0, target Goal G, dan himpunan aksi A, cari urutan aksi [a_1..a_k] berbiaya total minimum sehingga S_0 --a_1..a_k-→ memenuhi G.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan daftar kecil sasaran (Goal) berprioritas seperti KillEnemy, StayAlive, dan Patrol. 2. Definisikan kumpulan aksi atomik beserta prasyarat dan efeknya tanpa menulis panah transisi antar-aksi. 3. Saat kondisi dunia berubah, panggil planner untuk menyusun rencana terbaik secara otomatis. 4. Verifikasi apakah muncul perilaku emergent saat satu aksi gagal dieksekusi (Orkin, 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Pada F.E.A.R., seorang prajurit dengan goal KillEnemy dapat otomatis menyusun rencana [MoveToWeapon → PickUpWeapon → AimAtTarget → Fire]. Jika pemain menendang jatuh pintu yang menghalangi jalur, agen tidak memerlukan transisi khusus baru; ia cukup merencanakan ulang [JumpThroughWindow → AimAtTarget → Fire] berdasarkan fakta dunia baru. Latihan: sebutkan dua keuntungan dan satu kelemahan utama GOAP dibanding Behavior Tree.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma perencanaan HTN (Hierarchical Task Network) secara mendalam.</p>
<h4>Keterkaitan</h4><p>Memberikan alternatif tingkat lanjut terhadap FSM (Bab 10) dan Behavior Tree (Bab 11–12).</p>
<h4>Kesalahan umum</h4><p>Memakai GOAP untuk seluruh NPC warga kota sederhana yang hanya memiliki dua rutinitas tetap sehingga biaya komputasi dan pemeliharaan membengkak tanpa manfaat.</p>
</details>
<details>
<summary><h3>B. World State, Preconditions, dan Effects</h3></summary>
<p><strong>Catatan:</strong> Merepresentasikan fakta lingkungan dalam struktur bitmask atau array boolean ringkas yang cepat disalin saat perencanaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendesain tabel fakta dunia, prasyarat, efek, dan biaya aksi untuk skenario prajurit tempur.</p>
<h4>Poin bahasan</h4><p>World State sebagai array bit/boolean (misal HasWeapon, WeaponLoaded, InCover, TargetVisible, TargetDead); Preconditions (syarat sebelum aksi valid); Effects (perubahan state setelah aksi berhasil); Cost (angka positif penentu preferensi rencana) (Orkin, 2006).</p>
<h4>Definisi &amp; notasi</h4><p>Aksi a dapat dipilih pada state S jika Pre(a) cocok dengan S; menghasilkan state baru S' = Apply(S, Eff(a)) dengan biaya cost(a) lebih dari 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Batasi jumlah variabel World State agar ringkas (umumnya 12–32 fakta boolean/integer kecil per domain). 2. Rancang setiap aksi dengan daftar Preconditions minimum dan Effects yang jelas. 3. Berikan biaya lebih murah pada tindakan yang lebih disukai secara desain (misal Menembak dari Cover biaya 2, Menembak Terbuka biaya 6). 4. Pastikan tidak ada efek samping tersembunyi yang memicu rencana palsu (Orkin, 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan aksi Reload memiliki Preconditions: (HasWeapon: true, WeaponLoaded: false) dan Effects: (WeaponLoaded: true) dengan Cost: 2. Aksi Shoot memiliki Preconditions: (HasWeapon: true, WeaponLoaded: true, TargetInSight: true) dan Effects: (TargetDead: true) dengan Cost: 4. Jika World State awal adalah (HasWeapon: true, WeaponLoaded: false, TargetInSight: true), rencana yang terbentuk adalah Reload → Shoot dengan total biaya 2 + 4 = 6. Latihan: tambahkan aksi PickUpAmmo berbiaya 3 beserta prasyarat HasAmmoInInventory: false.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas representasi dunia logika predikat orde pertama penuh.</p>
<h4>Keterkaitan</h4><p>Menyiapkan data input yang akan dicari oleh algoritma Regressive A* pada Subbab 13.C.</p>
<h4>Kesalahan umum</h4><p>Membuat variabel World State terlalu halus (seperti jarak floating point presisi tinggi) sehingga ruang pencarian menjadi tak berhingga dan planner hang.</p>
</details>
<details>
<summary><h3>C. Formulasi Rencana dengan Regressive A*</h3></summary>
<p><strong>Catatan:</strong> Menggunakan kembali algoritma pencarian A* untuk menjelajahi ruang aksi dari tujuan mundur menuju kondisi dunia saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak satu iterasi pencarian mundur (backward chaining) pada ruang aksi GOAP dan menghitung nilai g serta h.</p>
<h4>Poin bahasan</h4><p>Keunggulan regressive search (mulai dari Goal mundur ke kondisi saat ini) dibanding forward search karena hanya aksi yang relevan dengan efek tujuan yang dievaluasi; heuristik h(state) sebagai jumlah variabel kondisi yang belum cocok dengan kondisi nyata agen; penggunaan A* Bab 6 pada graf aksi (Orkin, 2006).</p>
<h4>Definisi &amp; notasi</h4><p>f(node) = g(node) + h(node), dengan h(node) = jumlah simbol fakta tujuan yang belum terpenuhi oleh World State saat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan goal state awal ke Open Set A* sebagai simpul akar pencarian mundur. 2. Pada tiap iterasi, keluarkan simpul state kebutuhan dengan biaya f terkecil. 3. Jika seluruh syarat pada simpul kebutuhan sudah terpenuhi oleh World State aktual, rekonstruksi urutan aksi maju. 4. Jika belum, cari semua aksi yang efeknya memenuhi minimal satu syarat belum terpenuhi, terapkan prasyaratnya sebagai syarat baru, dan dorong ke Open Set (Orkin, 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Goal membutuhkan (TargetDead: true) sementara kondisi saat ini (HasWeapon: false, WeaponLoaded: false, TargetDead: false). Langkah mundur 1: hanya Shoot yang memberi efek TargetDead: true (biaya 4) dan menambahkan syarat (HasWeapon: true, WeaponLoaded: true); h = 2 syarat belum cocok, f = 4 + 2 = 6. Langkah mundur 2: Reload memenuhi WeaponLoaded (biaya 2 → g = 6, syarat tersisa HasWeapon: true, h = 1, f = 7). Langkah mundur 3: FindWeapon memenuhi HasWeapon (biaya 3 → g = 9, h = 0). Urutan eksekusi maju menjadi [FindWeapon, Reload, Shoot] berbiaya 9. Latihan: hitung total biaya jika FindWeapon memiliki biaya alternatif PickUpDroppedGun seharga 1.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas varian Forward Planning Fast-Forward atau heuristic relaxations akademik penuh.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung mekanisme A* dari Bab 6 ke dalam domain abstrak perencanaan aksi.</p>
<h4>Kesalahan umum</h4><p>Memakai fungsi biaya aksi bernilai 0 atau negatif sehingga A* terjebak dalam siklus aksi berulang tanpa akhir.</p>
</details>
<details>
<summary><h3>D. Integrasi FSM Minimal: Goto, Animate, dan UseSmartObject</h3></summary>
<p><strong>Catatan:</strong> Menjaga lapisan eksekusi tetap sangat sederhana seperti arsitektur tiga state F.E.A.R. agar perencanaan terpisah bersih dari animasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan aksi hasil rencana GOAP ke dalam tiga state eksekusi minimal tanpa menambah state baru untuk tiap perilaku.</p>
<h4>Poin bahasan</h4><p>Arsitektur Three States (Goto, Animate, UseSmartObject) karya Jeff Orkin (2006); cara aksi GOAP seperti TakeCover atau KickDoor hanya mengisi parameter state Goto atau UseSmartObject; kemudahan penambahan aksi baru tanpa menyunting FSM dasar.</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan aksi: Navigate/Approach → FSM.Goto(pos); Shoot/Reload → FSM.Animate(clip); InteractProp → FSM.UseSmartObject(obj).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun FSM eksekutor minimal berisi tiga state: Goto, Animate, dan UseSmartObject. 2. Saat planner memilih aksi terdepan rencana, panggil ActivateAction() yang menyetel salah satu dari tiga state beserta parameternya. 3. Pantau penyelesaian tiap frame melalui IsActionComplete(). 4. Jika berhasil, majukan indeks ke aksi berikutnya; jika gagal, picu replanning (Orkin, 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah game memiliki 18 aksi taktis berbeda (melompati pagar, menyalakan alarm, menembak, melempar granat, memanjat tangga, mengambil obat). Alih-alih menulis 18 state FSM dengan puluhan panah transisi, seluruh 18 aksi dieksekusi melalui hanya 3 state fisik: Goto (8 aksi), Animate (6 aksi), dan UseSmartObject (4 aksi). Latihan: tentukan state eksekutor minimal yang tepat untuk (a) membuka brankas, (b) berteriak meminta bantuan, (c) berlari ke sisi kiri pemain.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuatan sistem Smart Object editor di Unreal Engine.</p>
<h4>Keterkaitan</h4><p>Menghubungkan perencanaan GOAP (Subbab 13.C) dengan pola FSM (Bab 10) dan pemisahan animasi (Bab 1.D).</p>
<h4>Kesalahan umum</h4><p>Menyisipkan logika pengambilan keputusan kembali ke dalam state Animate sehingga batas tanggung jawab antara planner dan eksekutor menjadi kabur.</p>
</details>
<details>
<summary><h3>E. Replanning Dinamis dan Pengelolaan Biaya Komputasi</h3></summary>
<p><strong>Catatan:</strong> Memastikan agen segera membuang rencana usang ketika lingkungan berubah drastis tanpa membanjiri CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menetapkan pemicu replanning berbasis perubahan fakta kunci dan batas maksimum ekspansi simpul.</p>
<h4>Poin bahasan</h4><p>Pemicu replanning (aksi gagal, goal berubah prioritas, fakta kunci persepsi berubah seperti musuh baru terlihat); throttling replanning cooldown (misal maksimal 2 kali per detik per NPC); batas max_iterations pada A* planner; rencana fallback aman bila perencanaan gagal (Orkin, 2006).</p>
<h4>Definisi &amp; notasi</h4><p>Syarat replanning: (ActionFailed || GoalChanged || KeyFactChanged) &amp;&amp; (t_since_last_plan ≥ t_cooldown).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan validasi prasyarat prosedural (procedural precondition check) sebelum menjalankan aksi berikutnya. 2. Batalkan rencana saat ini bila terjadi perubahan situasi kritis atau kegagalan fisik (seperti jalur terblokir). 3. Berikan cooldown replanning dan batasi kedalaman maksimum pencarian (misal ≤ 6 aksi). 4. Sediakan aksi fallback (Idle/Cover/Wait) jika planner mencapai batas iterasi tanpa solusi (Orkin, 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Jika 25 NPC serentak mengalami kegagalan rencana akibat satu ledakan, memanggil replanner serentak sebesar 0,4 ms/agen akan memicu lonjakan 10,0 ms (60% waktu frame 60 fps!). Dengan menerapkan antrean replanning (maksimal 3 agen per frame) dan jeda acak 0,05–0,20 detik, puncak beban turun menjadi 3 x 0,4 = 1,2 ms per frame (pengurangan lonjakan sebesar 88%). Latihan: tentukan rencana fallback aman bila agen gagal menemukan jalur ke senjata maupun ke tempat berlindung.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan perencanaan paralel multi-threaded terdistribusi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar ke pendekatan berbasis skor kontinu Utility AI pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menjalankan ulang algoritma GOAP setiap frame meskipun rencana saat ini masih berjalan normal dan tidak ada perubahan fakta dunia.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Utility AI dan Matematika Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendekatan berbasis skor kontinu (Utility Theory) yang dipopulerkan Dave Mark (2009), memungkinkan NPC menimbang beberapa kebutuhan sekaligus secara proporsional dan organik dibanding logika biner benar-salah.</p>
<details>
<summary><h3>A. Fungsi Skor dan Kurva Respons</h3></summary>
<p><strong>Catatan:</strong> Memetakan variabel mentah dunia permainan menjadi nilai kepuasan ternormalisasi menggunakan kurva matematis terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih dan menghitung nilai kurva Linear, Kuadratik/Eksponensial, dan Sigmoid untuk kebutuhan desain NPC.</p>
<h4>Poin bahasan</h4><p>Keunggulan skor kontinu 0,0 hingga 1,0 dibanding if-else kaku; kurva Linear (proporsional tetap), Eksponensial/Polinomial (reaksi lambat di awal lalu tajam mendekati darurat), Sigmoid/Logistic (transisi mulus di sekitar titik ambang tengah) (Mark, 2009).</p>
<h4>Definisi &amp; notasi</h4><p>Linear: y = clamp(x, 0, 1); Kuadratik/Pangkat: y = x^k; Sigmoid: y = 1 / (1 + e^(-k*(x - c))).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kurva perubahan urgensi secara desain (linier untuk amunisi, eksponensial untuk kesehatan kritis, sigmoid untuk jarak tembak ideal). 2. Bentuk parameter kemiringan k dan titik tengah c. 3. Pastikan seluruh nilai keluaran berada tepat dalam rentang [0, 1]. 4. Visualisasikan kurva dalam alat editor agar desainer dapat menyetel tanpa menyentuh rumus (Mark, 2009).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah fungsi kebutuhan makan (Hunger) dari x = 0 (kenyang) ke x = 1 (sangat lapar) menggunakan kurva kuadratik y = x^2. Pada x = 0,2, skor hanya 0,04 (tidak mendesak). Pada x = 0,5, skor 0,25. Saat x = 0,9, skor melonjak ke 0,81 (sangat mendesak). Bandingkan dengan kurva linear yang memberi 0,50 di titik tengah. Latihan: hitung skor y pada x = 0,2, 0,5, dan 0,8 untuk kurva kubik y = x^3.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori permainan ekonomi makro atau fungsi utilitas von Neumann-Morgenstern formal.</p>
<h4>Keterkaitan</h4><p>Membuka pendekatan keputusan kontinu setelah model diskrit Bab 10–13.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kurva respons menghasilkan nilai negatif atau lebih besar dari 1,0 sehingga mengacaukan proses perkalian agregasi skor.</p>
</details>
<details>
<summary><h3>B. Consideration dan Normalisasi Input</h3></summary>
<p><strong>Catatan:</strong> Mengubah besaran fisik dunia yang beragam satuannya (HP, meter, jumlah peluru, detik) ke skala seragam [0, 1].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis fungsi normalisasi linear dengan penjepitan batas (clamping) untuk beragam consideration input.</p>
<h4>Poin bahasan</h4><p>Definisi Consideration (satu faktor penilaian seperti jarak, kesehatan, atau ancaman); normalisasi min-max ke rentang [0, 1]; inversi nilai (1 - x) untuk faktor yang makin kecil makin penting seperti HP rendah atau jarak dekat (Mark, 2009).</p>
<h4>Definisi &amp; notasi</h4><p>x_norm = clamp((val - min_val) / (max_val - min_val), 0, 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan nilai minimum dan maksimum bermakna secara gameplay (bukan angka tak hingga). 2. Hitung rasio linear (val - min) / (max - min) dan jepit ke [0, 1]. 3. Bila nilai rendah berarti urgensi tinggi (misal kesehatan), lakukan pembalikan 1 - x_norm sebelum masuk ke kurva respons. 4. Beri penjagaan pembagian nol bila max_val == min_val (Mark, 2009).</p>
<h4>Contoh &amp; latihan</h4><p>Seorang NPC menormalkan jarak ke musuh dengan min_val = 2 m dan max_val = 20 m. Jika musuh berada di jarak 11 m, nilai x_norm = (11 - 2) / (20 - 2) = 9 / 18 = 0,50. Jika yang dinilai adalah kedekatan (makin dekat makin tinggi skor), nilai dibalik menjadi 1 - 0,50 = 0,50. Pada jarak 29 m, hasil di-clamp menjadi 1,00 (kedekatan = 0,00). Latihan: hitung normalisasi terbalik untuk HP 35 dengan rentang 0 sampai 100.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup normalisasi statistik z-score berbasis populasi data.</p>
<h4>Keterkaitan</h4><p>Menjadi tahap input sebelum masuk ke kurva Subbab 14.A dan agregasi Subbab 14.C.</p>
<h4>Kesalahan umum</h4><p>Memakai jarak mentah dalam meter (misal 50) langsung sebagai skor sementara variabel HP berada di 0–1 sehingga jarak selalu mendominasi seluruh keputusan.</p>
</details>
<details>
<summary><h3>C. Agregasi Skor dan Faktor Kompensasi (Mark, 2009)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan banyak consideration menjadi satu skor aksi akhir tanpa mengorbankan pertimbangan kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung perkalian terkompensasi (Compensation Factor) guna mencegah penurunan skor tak wajar saat banyak faktor digabung.</p>
<h4>Poin bahasan</h4><p>Kelemahan penjumlahan rata-rata (satu syarat nol mutlak seperti tidak punya peluru tetap menghasilkan skor lumayan); kelemahan perkalian murni (empat skor 0,8 menjadi 0,8^4 = 0,41); Compensation Factor Dave Mark untuk menormalkan kembali hasil perkalian N consideration (Mark, 2009; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>prod = produk(s_1..s_N); mod = 1 - (1 / N); makeUp = (1 - prod) * mod; final = prod + (makeUp * prod).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalikan seluruh skor consideration s_1 sampai s_N sehingga satu nilai 0 otomatis membatalkan aksi (veto alami). 2. Jika terdapat N ≥ 2 consideration, hitung mod = 1 - 1/N. 3. Terapkan makeUp = (1 - prod) * mod lalu final = prod + (makeUp * prod). 4. Bandingkan skor final seluruh kandidat aksi dan pilih nilai tertinggi (Mark, 2009).</p>
<h4>Contoh &amp; latihan</h4><p>Suatu aksi memiliki N = 4 consideration yang masing-masing bernilai 0,80. Perkalian murni menghasilkan prod = 0,80^4 = 0,4096 (terasa terlalu rendah). Dengan faktor kompensasi: mod = 1 - 1/4 = 0,75; makeUp = (1 - 0,4096) * 0,75 = 0,4428; skor final = 0,4096 + (0,4428 * 0,4096) = 0,5910. Sementara jika salah satu faktor bernilai 0 (misal peluru habis), prod = 0 sehingga skor final tetap tepat 0! Latihan: hitung skor final terkompensasi untuk N = 3 consideration masing-masing bernilai 0,70.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas logika fuzzy Mamdani berbasis aturan linguistik.</p>
<h4>Keterkaitan</h4><p>Memakai output ternormalisasi Subbab 14.A–B untuk menentukan pilihan aksi Subbab 14.D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan penjumlahan berbobot untuk aksi 'Tembak' sehingga saat amunisi bernilai 0 namun jarak ideal bernilai 1,0, NPC tetap memilih aksi menembak kosong.</p>
</details>
<details>
<summary><h3>D. Pemetaan Aksi, Bobot, dan Hysteresis (Inertia)</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan skor utilitas menjadi aksi nyata sekaligus mencegah pergantian keputusan akibat selisih skor amat tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan bonus inersia (momentum) dan seleksi berbasis probabilitas (weighted random top-N) untuk variasi manusiawi.</p>
<h4>Poin bahasan</h4><p>Masalah chatter ketika dua aksi berselisih tipis (0,61 vs 0,62); pemberian bonus inersia (misal +0,10 atau pengali 1,15) pada aksi yang sedang berjalan; metode memilih tertinggi murni vs pemilihan acak berbobot di antara 2–3 skor teratas agar NPC tidak robotik (Mark, 2009).</p>
<h4>Definisi &amp; notasi</h4><p>Skor efektif aksi saat ini: S_eff = S_raw * (1 + bonus_inertia).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung skor final seluruh aksi yang relevan. 2. Terapkan pengali bobot prioritas tipe aksi (bila ada) dan bonus inersia pada aksi yang sedang aktif. 3. Untuk bot kompetitif, pilih skor maksimum; untuk NPC kasual, lakukan weighted random pada dua atau tiga kandidat tertinggi yang melampaui ambang batas. 4. Catat alasan pemilihan skor di overlay debug (Mark, 2009).</p>
<h4>Contoh &amp; latihan</h4><p>Aksi Patroli sedang aktif dengan skor 0,58 dan bonus inersia 15% sehingga skor efektifnya menjadi 0,58 * 1,15 = 0,667. Tiba-tiba aksi Investigasi mendapat skor 0,62. Karena 0,62 kurang dari 0,667, NPC tidak langsung berpindah secara gugup. Namun begitu bukti makin kuat dan skor Investigasi naik ke 0,71, NPC segera berpindah mantap. Latihan: hitung ambang skor baru yang harus dilampaui aksi Heal agar dapat menginterupsi aksi Cover yang berskor 0,64 dengan bonus inersia 20%.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembelajaran penguatan (reinforcement learning) untuk mengoptimalkan bobot otomatis.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan mekanisme anti-osilasi hysteresis pada Bab 10.E.</p>
<h4>Kesalahan umum</h4><p>Memilih aksi secara acak dari seluruh kandidat termasuk aksi berskor 0,05 sehingga NPC kadang melakukan hal konyol tanpa alasan.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Pembobotan Skor NPC Tempur</h3></summary>
<p><strong>Catatan:</strong> Menyusun arsitektur lengkap hibrida Utility AI untuk memilih sasaran taktis bersama Behavior Tree untuk eksekusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang matriks keputusan utilitas untuk memilih di antara empat aksi tempur (Tembak, Berlindung, Reload, Lempar Granat).</p>
<h4>Poin bahasan</h4><p>Integrasi Utility AI (memilih *apa* yang dilakukan) dan Behavior Tree atau FSM (menjalankan *bagaimana* melakukannya), seperti pola Dragon Age Inquisition (Hanlon dan Watts dalam Rabin, 2020); evaluasi skor multi-aksi pada satu skenario pertempuran konkret.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; menggunakan normalisasi (14.B), kurva respons (14.A), dan kompensasi (14.C) secara terpadu.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan daftar aksi kandidat dan consideration masing-masing. 2. Hitung nilai normalisasi berdasarkan snapshot pertempuran saat ini. 3. Hitung skor terkompensasi dan bandingkan seluruh kandidat. 4. Serahkan aksi pemenang ke subtree Behavior Tree yang sesuai untuk dijalankan (Rabin, 2020; Mark, 2009).</p>
<h4>Contoh &amp; latihan</h4><p>Kondisi NPC: HP 30% (urgensi lindung tinggi), amunisi tersisa 25%, musuh berjarak 12 m dalam area terbuka. Estimasi skor terkompensasi: Tembak = 0,42; Berlindung = 0,79; Reload = 0,55; Lempar Granat = 0,48. Utility AI memilih Berlindung (0,79). Setelah berada di balik dinding, urgensi lindung turun drastis dan Reload naik menjadi 0,88 sehingga NPC mengisi ulang peluru secara alami. Latihan: prediksi urutan pemenang aksi jika NPC tidak punya granat dan amunisi 0% pada kondisi HP 90%.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sistem dialog Utility AI untuk Sims atau RPG naratif kompleks.</p>
<h4>Keterkaitan</h4><p>Menutup blok Arsitektur Keputusan (Bab 10–14) sebelum memasuki Persepsi NPC pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan seluruh logika animasi dan navigasi langsung ke dalam objek consideration sehingga perhitungan skor lambat dan tidak murni.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Sistem Persepsi, Sensor, dan Memori NPC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun lapisan indra (Sense) dari arsitektur agen Bab 1.B agar NPC bereaksi terhadap lingkungan secara adil, meyakinkan, dan hemat biaya raycast.</p>
<details>
<summary><h3>A. Penglihatan: FOV, Jarak, dan Raycast Oklusi</h3></summary>
<p><strong>Catatan:</strong> Menyaring target visual dengan urutan uji termurah ke termahal agar raycast fisika hanya dijalankan saat perlu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun pipeline pengecekan penglihatan tiga tahap (jarak kuadrat, sudut dot product, lalu raycast oklusi).</p>
<h4>Poin bahasan</h4><p>Tiga filter bertingkat: (1) uji jarak kuadrat (radius penglihatan), (2) uji kerucut pandang dot product (Bab 2.B), (3) uji garis pandang raycast ke beberapa titik tubuh (kepala, dada, kaki) untuk mencegah oklusi palsu dari pagar rendah; pembedaan penglihatan sentral dan periferal (Millington, 2019; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi terlihat = (d^2 ≤ R_vis^2) AND (F . D_hat ≥ cos(FOV/2)) AND (!RaycastBlocked(Eye, TargetPoint)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji jarak kuadrat terlebih dahulu; langsung batalkan jika target terlalu jauh. 2. Uji dot product arah kepala NPC terhadap target dibandingkan cos(FOV/2). 3. Hanya jika dua uji murah itu lolos, lakukan raycast fisika dari posisi mata NPC ke titik target. 4. Gunakan layer mask agar daun atau kaca bening tidak memblokir pandangan (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam satu adegan berisi 30 NPC dan 1 pemain, misalkan 22 NPC berada di luar radius jarak dan 5 NPC menghadap ke arah berlawanan. Dengan filter bertingkat, raycast fisika hanya dijalankan untuk 30 - 22 - 5 = 3 NPC (pengurangan beban raycast sebesar 90%). Latihan: susun ulang urutan pengecekan dan jelaskan mengapa raycast tidak boleh dijalankan di langkah pertama.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas deteksi cahaya/bayangan dinamis berbasis render target GPU untuk game stealth berat.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung rumus vektor Bab 2.A–B ke dalam subsistem persepsi.</p>
<h4>Kesalahan umum</h4><p>Melakukan raycast dari pusat kaki NPC (y = 0) sehingga karung pasir setinggi lutut selalu menyembunyikan seluruh tubuh pemain.</p>
</details>
<details>
<summary><h3>B. Pendengaran dan Propagasi Radius Suara</h3></summary>
<p><strong>Catatan:</strong> Mengubah aksi pemain seperti langkah kaki, tembakan, dan pecahan kaca menjadi stimulus audio bagi AI tanpa simulasi akustik fisik mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang sistem event suara berbasis radius dan pelemahan redaman dinding.</p>
<h4>Poin bahasan</h4><p>Event-driven audio stimulus (posisi, radius dengar, intensitas, kategori suara); penyaringan agen dalam radius dengar memakai spatial hash atau daftar pendengar; redaman sederhana melewati pintu tertutup atau dinding; penggabungan stimulus suara ke investigasi (Millington, 2019; Buckland, 2005).</p>
<h4>Definisi &amp; notasi</h4><p>Intensitas diterima I_eff = I_sumber * max(0, 1 - d / R_suara) * k_oklusi_dinding.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Saat pemain menghasilkan suara (misal berlari R = 12 m, menembak R = 45 m), pancarkan struct NoiseEvent ke manajer stimulus. 2. Cari NPC yang berada dalam jarak R dari sumber suara. 3. Terapkan penalti atenuasi (misal 0,4x jika ada dinding padat di antara sumber dan NPC). 4. Kirim event ke agen bila I_eff melebihi ambang pendengaran agen tersebut (Buckland, 2005).</p>
<h4>Contoh &amp; latihan</h4><p>Suara tembakan memiliki I_sumber = 1,0 dan radius R = 40 m. Seorang penjaga berada 20 m di balik tembok beton yang memberi faktor redaman k_oklusi = 0,5. Intensitas diterima adalah 1,0 * (1 - 20/40) * 0,5 = 0,25. Jika ambang dengar penjaga adalah 0,20, penjaga tetap mendengar samar dan berpindah ke mode curiga. Latihan: hitung I_eff bila jarak penjaga 30 m di ruang terbuka (k_oklusi = 1,0).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan DSP audio atau sintesis suara 3D (topik di rumpun Pengolahan Audio).</p>
<h4>Keterkaitan</h4><p>Melengkapi indra visual Subbab 15.A dan memberi input bagi kesadaran bertahap Subbab 15.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan raycast suara penuh di seluruh ruang labirin setiap frame untuk mendengarkan keheningan, padahal event hanya perlu dipancarkan saat suara tercipta.</p>
</details>
<details>
<summary><h3>C. Awareness Meter dan Status Kewaspadaan</h3></summary>
<p><strong>Catatan:</strong> Membangun deteksi bertahap dari tidak sadar hingga waspada penuh agar pemain stealth merasa memiliki kesempatan bereaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan pengisian meter kesadaran yang bergantung pada jarak serta kecepatan peluruhan saat target bersembunyi.</p>
<h4>Poin bahasan</h4><p>Tiga hingga empat tingkat kesadaran (Unaware, Suspicious, Alerted/Investigating, Combat); laju pengisian meter yang lebih cepat pada jarak dekat atau pencahayaan terang; peluruhan (decay) gradual ketika garis pandang terputus; umpan balik UI indikator deteksi (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>dA/dt = rate_fill(d) saat terlihat; dA/dt = -rate_decay saat tidak terlihat; dijepit pada [0, 1].</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang status (misal 0,0–0,3 Unaware, 0,3–0,7 Suspicious, 0,7–1,0 Alert, 1,0 Combat). 2. Skala laju isi berdasarkan jarak (jarak dekat mengisi lebih cepat daripada tepi FOV). 3. Saat target menghilang, tahan sejenak (grace time) lalu turunkan nilai A perlahan. 4. Sinkronkan ikon tanya (?) dan seru (!) di atas kepala NPC dengan nilai A (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Penjaga berada 10 m dari pemain dengan laju pengisian 0,40/detik (terlihat di jarak menengah). Dibutuhkan waktu 1,0 / 0,40 = 2,5 detik untuk beralih dari 0 ke status Combat penuh. Jika pemain sempat bersembunyi pada detik ke-1,5 (A = 0,60) dan laju peluruhan adalah 0,15/detik, nilai A akan kembali ke 0 dalam 0,60 / 0,15 = 4,0 detik. Latihan: hitung total waktu hingga deteksi penuh jika jarak 4 m meningkatkan laju isi menjadi 1,25/detik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas animasi UI shader meter melingkar.</p>
<h4>Keterkaitan</h4><p>Mengolah output indra Bab 15.A–B untuk menentukan perubahan status keputusan di Bab 10–14 dan stealth Bab 17.A.</p>
<h4>Kesalahan umum</h4><p>Membuat NPC langsung masuk ke status Combat seketika saat satu piksel kaki pemain terlihat 1 frame di tepi FOV.</p>
</details>
<details>
<summary><h3>D. Memori Kerja: Last Known Position dan Decay</h3></summary>
<p><strong>Catatan:</strong> Memungkinkan NPC mengingat posisi terakhir target yang menghilang di balik tembok sehingga dapat melakukan investigasi masuk akal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang struktur memori stimulus berjangka waktu beserta mekanisme peluruhan kepercayaan posisi.</p>
<h4>Poin bahasan</h4><p>Last Known Position (LKP) dan estimasi arah lari terakhir; waktu kedaluwarsa (memory TTL) setelah beberapa detik tanpa kontak baru; keyakinan (confidence) menurun seiring waktu; pencegahan memori telepati antar-musuh tanpa mekanisme laporan (radio/teriakan) (Orkin, 2006; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Confidence(t) = exp(-lambda * (t - t_last_seen)) atau penurunan linear max(0, 1 - dt_sejak / TTL).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan record persepsi tiap target: target_id, LKP, last_velocity, timestamp, dan confidence = 1,0. 2. Selama target terlihat, perbarui record setiap kali sensor aktif. 3. Saat target hilang, biarkan modul investigasi berjalan ke LKP (ditambah sedikit prediksi arah lari). 4. Hapus record dari memori kerja setelah t - timestamp lebih dari TTL (misal 15 detik) (Orkin, 2006).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah memori musuh memiliki TTL = 12 detik dengan penurunan kepercayaan linear. Jika target terakhir terlihat 4,5 detik lalu, confidence saat ini adalah 1 - (4,5 / 12) = 0,625 (62,5%). Jika tidak ada petunjuk suara baru, pada detik ke-12,0 confidence mencapai 0 dan penjaga kembali berpatroli normal. Latihan: hitung sisa waktu hingga kedaluwarsa jika pada detik ke-7,2 terdengar suara baru di jarak dekat yang menyetel ulang TTL ke 12 detik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas memori episodik jangka panjang RPG yang bertahan antar-bab cerita.</p>
<h4>Keterkaitan</h4><p>Menjadi penghubung antara sensor Bab 15.A–B dan perencanaan aksi investigasi Bab 13 dan 17.A.</p>
<h4>Kesalahan umum</h4><p>Mengizinkan NPC mengejar posisi real-time pemain terus-menerus selama 10 detik meskipun pemain sudah bersembunyi jauh di balik tiga dinding.</p>
</details>
<details>
<summary><h3>E. Sensor Terjadwal dan Throttling Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Menekan biaya raycast penglihatan dan pencarian stimulus pada adegan dengan banyak NPC aktif sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan pembagian jadwal pemindaian sensor berdasarkan jarak dari kamera pemain.</p>
<h4>Poin bahasan</h4><p>Frekuensi dinamis berbasis jarak (NPC dekat di-scan 10 Hz, NPC jauh 2 Hz, di belakang layar 0,5 Hz); pembagian antrean per-frame agar tidak semua NPC melakukan raycast bersamaan; cache hasil line-of-sight singkat (Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Total raycast per detik = jumlah_NPC_grup * frekuensi_grup.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan NPC ke dalam tiga zona jarak terhadap kamera/pemain. 2. Berikan interval pemindaian berbeda pada tiap zona (dekat 0,1 s, sedang 0,25 s, jauh 0,5 s). 3. Beri offset waktu awal acak (jitter) saat spawn agar beban tidak menumpuk pada satu frame yang sama. 4. Paksa pemindaian segera hanya bila terjadi event darurat seperti terkena tembakan (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah peta memiliki 60 NPC: 10 dekat (10 Hz), 20 sedang (4 Hz), dan 30 jauh (2 Hz). Total raycast per detik adalah (10*10) + (20*4) + (30*2) = 100 + 80 + 60 = 240 raycast/detik (rata-rata hanya 4 raycast per frame pada 60 fps), dibanding 3.600 raycast/detik bila semua di-scan setiap frame (penghematan 93,33%). Latihan: hitung penghematan jika 15 NPC dekat 8 Hz, 25 sedang 3 Hz, dan 40 jauh 1 Hz dibanding 60 Hz penuh.</p>
<h4>Batas Cakupan</h4><p>Pola optimasi skala luas AI LOD dibahas menyeluruh di Bab 18.A.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi input data bagi AI Taktis pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menetapkan frekuensi scan 2 Hz bahkan saat pemain sedang beradu tembak jarak 3 meter dengan NPC sehingga reaksi terasa sangat lamban.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: AI Taktis, Posisi Tempur, dan Koordinasi Skuad</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kecerdasan spasial dan kerja sama tim agar kelompok musuh tidak sekadar berlari lurus ke arah pemain satu per satu, melainkan mengepung, menekan, dan berbagi informasi secara terkoordinasi.</p>
<details>
<summary><h3>A. Influence Maps dan Grid Ancaman Spasial</h3></summary>
<p><strong>Catatan:</strong> Mengubah posisi teman, musuh, dan bahaya ledakan menjadi peta skalar 2D agar AI dapat membaca kendali wilayah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun pengaruh radial dengan peluruhan jarak dan menggabungkan lapisan kekuatan teman versus ancaman musuh.</p>
<h4>Poin bahasan</h4><p>Konsep Influence Map (grid bernilai positif untuk sekutu dan negatif untuk musuh); fungsi peluruhan linear atau kuadratik terhadap jarak; kombinasi lapisan (Threat Map, Vulnerability Map, Tension Map) untuk memilih rute aman atau lokasi serangan terbaik (Millington, 2019; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>I(p) = sum_i (S_i / (1 + d(p, p_i) / R_falloff)), atau peluruhan linear S_i * max(0, 1 - d / R).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun grid resolusi rendah (misal sel 2 m x 2 m untuk area tempur 60 m x 60 m). 2. Perbarui pengaruh hanya tiap 0,25–0,5 detik atau saat unit bergerak cukup jauh. 3. Kurangi nilai pengaruh sekutu dengan pengaruh musuh untuk mendapat peta kendali bersih (net control). 4. Arahkan unit pendukung ke sel bernilai positif tinggi atau penyerang sayap ke celah bernilai rendah (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Dua ancaman musuh berada di sel grid yang mempengaruhi titik kandidat P: Musuh-1 berkekuatan 10 pada jarak 2 m dan Musuh-2 berkekuatan 8 pada jarak 6 m dengan radius jatuh R = 10 m (linear). Pengaruh di P = 10 * (1 - 2/10) + 8 * (1 - 6/10) = 8,0 + 3,2 = 11,2. Bandingkan dengan titik Q berjarak 9 m dari keduanya: pengaruh di Q = 10*0,1 + 8*0,1 = 1,8 (jauh lebih aman). Latihan: hitung pengaruh bersih di titik P bila ada satu sekutu berkekuatan -6 pada jarak 4 m (tanda negatif mengurangi ancaman).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pembelajaran peta pengaruh dengan CNN.</p>
<h4>Keterkaitan</h4><p>Berperan sebagai masukan biaya tambahan pada pencarian rute Bab 4.D dan keputusan taktis Subbab 16.B.</p>
<h4>Kesalahan umum</h4><p>Membuat grid influence map terlalu rapat (misal sel 0,1 m) dan memperbaruinya setiap frame sehingga memakan sebagian besar waktu CPU.</p>
</details>
<details>
<summary><h3>B. Evaluasi Titik Berlindung (Cover Point Selection)</h3></summary>
<p><strong>Catatan:</strong> Memilih lokasi berlindung yang benar-benar menahan garis tembak musuh dan memiliki jarak tempuh masuk akal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung skor titik cover dari faktor oklusi arah musuh, jarak tempuh, dan keterisian oleh teman.</p>
<h4>Poin bahasan</h4><p>Pembuatan titik cover manual atau otomatis di tepi dinding/kotak; uji dot product antara normal dinding lindung dan arah ke ancaman; penalti jarak dari NPC dan jarak minimum dari pemain (jangan berlindung tepat di belakang musuh); reservasi slot agar dua NPC tidak berebut satu peti (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Skor(c) = w_occ * oklusi(c) + w_dist * (1 - norm_dist(NPC, c)) - w_flank * risiko_samping(c).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan kandidat titik cover dalam radius 20 m dari NPC yang belum direservasi rekan. 2. Buang titik yang garis normal perlindungannya tidak menghadap ke arah ancaman (terbuka dari samping). 3. Beri skor berdasarkan jarak lari dan kualitas perlindungan. 4. Kunci (reserve) titik pemenang pada manajer taktis hingga NPC meninggalkannya (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan dua titik cover bebas: Cover A (jarak 6 m, sudut normal tepat menghadap musuh → oklusi 1,0, risiko samping 0,1) dan Cover B (jarak 2 m, posisi miring → oklusi 0,6, risiko samping 0,5). Dengan bobot w_occ = 0,5, w_dist = 0,3 (max 20 m), w_flank = 0,4: Skor A = 0,5(1,0) + 0,3(0,7) - 0,4(0,1) = 0,67; Skor B = 0,5(0,6) + 0,3(0,9) - 0,4(0,5) = 0,37. NPC memilih berlari sedikit lebih jauh ke Cover A yang jauh lebih aman. Latihan: hitung skor jika Cover B mendapat risiko samping 0,0.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas animasi menyender atau intip dari balik tembok.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan Influence Map (Subbab 16.A) dan terhubung ke koordinasi skuad Subbab 16.C.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan mekanisme reservasi sehingga seluruh 4 prajurit berlari berebut berdiri di balik satu tong kecil yang sama.</p>
</details>
<details>
<summary><h3>C. Koordinasi Skuad dan Sistem Token Serangan</h3></summary>
<p><strong>Catatan:</strong> Mencegah seluruh musuh menyerang atau menembak secara serentak yang terasa tidak adil pada game aksi jarak dekat maupun tembak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan sistem attack token (slot izin serang) lengkap dengan cooldown pengembalian token.</p>
<h4>Poin bahasan</h4><p>Pola Combat Director / Squad Coordinator dengan jumlah token terbatas (misal maksimal 2 musuh menyerang pemain bersamaan dari 8 musuh aktif); musuh tanpa token melakukan manuver mengitari (circling/strafe) atau ancaman palsu; pengembalian token otomatis bila pemegang mati atau terkena stun (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah penyerang aktif ≤ N_tokens; token dilepas saat aksi selesai, batal, atau melampaui lease timeout.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat manajer skuad yang menyimpan penghitung token maksimum (misal 2 untuk pertarungan pedang). 2. Sebelum menjalankan serangan, NPC meminta token dari koordinator; jika tersedia, kunci token untuk agen tersebut. 3. Agen tanpa token beralih ke posisi tunggu aktif (mengitari di jarak aman sambil bersorak). 4. Kembalikan token pada OnExit/OnAbort atau bila durasi sewa (lease) habis agar tidak bocor permanen (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah arena memiliki 7 musuh jarak dekat dengan N_tokens = 2. Maksimal hanya 2 musuh yang boleh melancarkan tebasan secara bersamaan, sedangkan 5 musuh sisanya mengitari pemain pada radius 4–6 m untuk menjaga ketegangan tanpa membunuh pemain instan dalam 1 detik tanpa celah tangkis. Latihan: jelaskan mekanisme pemulihan bila satu pemegang token terjatuh ke jurang dan hancur tanpa memanggil fungsi OnExit.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sistem penjadwalan kesulitan adaptif global (seperti AI Director Left 4 Dead).</p>
<h4>Keterkaitan</h4><p>Mendukung prinsip keadilan desain Subbab 1.E dan digunakan luas di game aksi (Bab 17.B).</p>
<h4>Kesalahan umum</h4><p>Tidak menambahkan batas waktu sewa (lease timeout) pada token sehingga satu bug animasi menyebabkan seluruh skuad diam selamanya karena token terkunci.</p>
</details>
<details>
<summary><h3>D. Peran Taktis: Flanker, Suppressor, dan Support</h3></summary>
<p><strong>Catatan:</strong> Membentuk dinamika pertarungan kaya dengan membagi tanggung jawab spesialisasi antar-anggota kelompok NPC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang penugasan peran dinamis dan rotasi peran otomatis saat anggota kunci gugur.</p>
<h4>Poin bahasan</h4><p>Arketipe peran tempur: Suppressor (menembak posisi LKP pemain agar tetap menunduk), Flanker (bergerak memutar di luar kerucut pandang pemain lewat jalur berbiaya ancaman rendah), Support/Medic (menjaga jarak belakang dan melempar buff/penyembuh); promosi peran otomatis saat pemimpin tumbang (Orkin, 2006; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Skor kecocokan peran ditentukan dari jarak, tipe senjata, HP tersisa, dan posisi sudut relatif terhadap target.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kebutuhan komposisi skuad berdasarkan jumlah anggota hidup (misal 1 Suppressor + 2 Flanker). 2. Beri bobot tambahan pada jalur memutar bagi unit Flanker melalui Influence Map. 3. Sinkronkan status saling berkomunikasi dengan bark ('Aku memutar ke kiri!'). 4. Jalankan penugasan ulang peran saat satu anggota mati (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah regu 4 orang kehilangan Suppressor tunggalnya, manajer skuad mengevaluasi 3 anggota tersisa berdasarkan jarak ke pemain dan ketersediaan amunisi. Prajurit dengan amunisi tertinggi (80%) dan jarak paling aman (18 m) otomatis dipromosikan menjadi Suppressor baru agar tekanan tempur tidak mendadak runtuh. Latihan: tentukan metrik kecocokan untuk memilih siapa yang paling tepat menjadi Flanker saat pemain bersembunyi di ujung koridor.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komando taktis pemain terhadap regu NPC sekutu.</p>
<h4>Keterkaitan</h4><p>Memakai data Influence Map (Subbab 16.A) dan sistem Token (Subbab 16.C).</p>
<h4>Kesalahan umum</h4><p>Menugaskan unit bersenjata jarak jauh lambat (Sniper) menjadi Flanker jarak dekat karena tidak mempertimbangkan tipe senjata.</p>
</details>
<details>
<summary><h3>E. Query Spasial Dinamis (Pola EQS Unreal Engine)</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan dan menyaring puluhan kandidat posisi spasial secara terpadu saat runtime tanpa penempatan node manual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang alur kerja Generator → Filter Tests → Score Tests → Pick Best untuk menemukan posisi taktis optimal.</p>
<h4>Poin bahasan</h4><p>Arsitektur Environment Query System (EQS): pembangkitan titik grid/lingkaran/donut di sekitar aktor; tes penyaringan (line-of-sight, jarak min/maks, berada di NavMesh); tes pembobotan skor (kecuraman, jarak dari bahaya, sudut pandang); eksekusi terbagi lintas frame (time-sliced) agar hemat CPU (Epic Games, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Alur EQS: Generate(Kandidat) → Filter(Syarat Boolean) → Score(Bobot Linear/Inverse) → Select(Max atau Random Top 5%).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih pola generator hemat (misal donut radius 6–14 m dengan 24 titik alih-alih grid 200 titik). 2. Jalankan tes murah (jarak dan NavMesh) lebih dulu untuk memangkas kandidat sebelum tes raycast mahal. 3. Berikan bobot ternormalisasi pada tes skor tersisa dan pilih kandidat pemenang. 4. Jalankan query secara asinkron atau terjadwal agar tidak membebani frame tunggal (Epic Games, 2026).</p>
<h4>Contoh &amp; latihan</h4><p>Generator lingkaran menghasilkan 32 titik di sekeliling pemain. Tes filter-1 (apakah di atas NavMesh) membuang 10 titik (tersisa 22). Tes filter-2 (jarak lebih dari 5 m) membuang 6 titik (tersisa 16). Tes filter-3 mahal (raycast line-of-sight) hanya dijalankan pada 16 titik, memangkas biaya fisika sebesar 50% dibanding menjalankan raycast pada seluruh 32 titik awal. Latihan: rancang urutan generator dan 3 tes (2 filter, 1 skor) untuk mencari titik pendaratan aman setelah NPC melompat mundur.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas UI visual editor EQS Unreal Engine secara langkah demi langkah.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dan menyatukan NavMesh (Bab 8) serta evaluasi skor Utility (Bab 14).</p>
<h4>Kesalahan umum</h4><p>Menjalankan EQS dengan 150 titik kandidat tiap 0,1 detik untuk 20 NPC sekaligus tanpa membatasi anggaran query per frame.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: AI untuk Beragam Genre Game</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara mengadaptasi seluruh bangunan teknik dari Bab 2 hingga Bab 16 ke dalam lima kebutuhan arketipe genre permainan yang sangat berbeda karakteristiknya.</p>
<details>
<summary><h3>A. AI Stealth dan Investigasi Jejak Pemain</h3></summary>
<p><strong>Catatan:</strong> Merancang ketegangan kucing-kucingan yang adil melalui perilaku curiga bertahap, patroli pencarian area, dan komunikasi terisolasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkai siklus Patrol → Suspicious → Search LKP → Return to Patrol lengkap dengan pola pencarian area sekitar.</p>
<h4>Poin bahasan</h4><p>Pembagian perhatian visual-audio (Bab 15); penyebaran radius pencarian dari LKP; penandaan perubahan lingkungan (pintu terbuka aneh, teman tak sadarkan diri); mekanisme reset kewaspadaan bertahap tanpa membuat penjaga langsung melupakan mayat di lantai (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Radius pencarian meluas bertahap: R_search(t) = min(R_max, R_awal + v_cari * t).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang rute patroli dengan titik jeda (look-around) natural. 2. Saat Awareness mencapai Suspicious, hadapkan kepala atau kirim agen mengecek lokasi stimulus. 3. Jika target tidak ditemukan di LKP, jalankan pencarian 3–4 titik acak terdekat selama 10–15 detik. 4. Turunkan status perlahan ke siaga rendah jika situasi tetap tenang (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam skenario stealth, penjaga melihat pemain menghilang di pintu belakang pada LKP (10, 4). Penjaga membangkitkan 4 titik investigasi di radius 6 m dari (10, 4), memeriksa masing-masing 2,5 detik (total 10 detik investigasi aktif) sambil menyalakan bark curiga. Jika tidak ada jejak baru setelah 10 detik, ia beralih kembali ke patroli namun laju deteksi berikutnya dipercepat 25%. Latihan: tentukan tiga pemicu lingkungan non-pemain yang sebaiknya memicu status investigasi penjaga.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain arsitektur level bayangan dan pencahayaan stealth.</p>
<h4>Keterkaitan</h4><p>Menggabungkan persepsi bertahap Bab 15.C–D dan Behavior Tree Bab 11–12.</p>
<h4>Kesalahan umum</h4><p>Mengembalikan penjaga ke status 'biasa saja' 2 detik setelah pemain masuk lemari di depan mata penjaga tanpa reaksi memeriksa.</p>
</details>
<details>
<summary><h3>B. AI Pertarungan Bos Berfase dan Telegraphing</h3></summary>
<p><strong>Catatan:</strong> Membangun pertarungan puncak yang dramatis, terbaca, dan memiliki eskalasi mekanik jelas di setiap ambang kesehatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang struktur bos tiga fase berbasis HFSM/Behavior Tree dengan jendela serangan dan fase hukuman (punish window).</p>
<h4>Poin bahasan</h4><p>Transisi fase berbasis ambang HP (misal 100–66%, 66–33%, 33–0%); kombinasi serangan jarak dekat dan area berdasarkan jarak pemain; jendela telegraphing wajib sebelum serangan mematikan dan fase pemulihan (recovery/punish window) agar pemain dapat membalas; pencegahan loop satu jurus berulang (cooldown dan history penalty) (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Peluang pemilihan jurus dikurangi bila baru saja dipakai (history weight decay) agar variasi serangan terasa hidup.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan perilaku bos ke dalam fase yang dipicu oleh penurunan HP atau event arena. 2. Pastikan setiap serangan besar memiliki durasi telegraphing jelas (minimal 0,5 s) dan jeda pemulihan terbuka (minimal 1,0 s). 3. Batasi pengulangan serangan yang sama berturut-turut dengan aturan no-repeat atau bobot menurun. 4. Uji bahwa semua jurus dapat dihindari secara konsisten oleh pemain manusia (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Bos naga memiliki 3 jurus jarak jauh pada Fase 2: Semburan Api (cooldown 10 s), Hantaman Ekor (cooldown 6 s), dan Terjang Udara (cooldown 14 s). Bila jurus Semburan Api memiliki wind-up 0,9 s, durasi aktif 1,2 s, dan jeda recovery 1,5 s, maka total siklus 3,6 s memberi 41,7% waktu (1,5 / 3,6) sebagai jendela bagi pemain untuk menyerang balik. Latihan: rancang ambang HP, 2 serangan baru, dan telegraphing untuk transisi bos menuju Fase 3.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas animasi cutscene transisi fase atau tata musik dinamis.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip keterbacaan Bab 1.E dan kendali fase HFSM Bab 10.D.</p>
<h4>Kesalahan umum</h4><p>Membuat bos memilih serangan berdasarkan RNG murni tanpa cooldown sehingga dapat mengeluarkan jurus tak terhindar lima kali berturut-turut.</p>
</details>
<details>
<summary><h3>C. AI Strategi (RTS) dan Manajemen Ekonomi serta Unit</h3></summary>
<p><strong>Catatan:</strong> Memisahkan penalaran strategis makro (bangunan, sumber daya, teknologi) dari taktik mikro pergerakan pasukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun arsitektur dua lapis AI RTS (Economic/Commander AI di atas dan Tactical Squad AI di bawah).</p>
<h4>Poin bahasan</h4><p>Pembagian tugas: Economy Manager (panen sumber daya, bangun markas, latih pekerja), Tech Manager (antrean riset), dan Military Commander (waktu serang, komposisi pasukan, target serangan); penggunaan Influence Map untuk memilih lokasi ekspansi aman dan Flow Field untuk memindahkan pasukan besar (Millington, 2019; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Alokasi anggaran pendapatan: Ekonomi + Pertahanan + Militer + Teknologi = 100% pemasukan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun antrean pembangunan (build order) berbasis tujuan atau Utility AI. 2. Evaluasi kekuatan lawan secara adil (atau dari hasil pengintaian/scouting) sebelum melancarkan serangan. 3. Gunakan Influence Map untuk menentukan posisi markas utama lawan paling rentan dan Flow Field untuk pergerakan pasukan. 4. Sesuaikan efisiensi pengumpulan sumber daya berdasarkan tingkat kesulitan AI (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Pada tingkat kesulitan Normal, AI RTS mengalokasikan 40% pendapatan ke unit militer, 30% ekonomi/pekerja, 20% teknologi, dan 10% pertahanan. Jika total pemasukan 1.200 emas/menit, maka militer mendapat 480 emas/menit dan ekonomi 360 emas/menit. Jika scout AI mendeteksi lawan mulai menyerang dini, bobot pertahanan sementara naik menjadi 35% (420 emas/menit) sementara teknologi turun ke 5%. Latihan: hitung alokasi jika pendapatan 900 emas/menit dan kondisi ekonomi tertinggal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Monte Carlo Tree Search atau pembelajaran mendalam untuk RTS kompetitif profesional.</p>
<h4>Keterkaitan</h4><p>Memadukan Flow Field (Bab 7.D), Influence Map (Bab 16.A), dan Utility AI (Bab 14).</p>
<h4>Kesalahan umum</h4><p>Membuat AI RTS melanggar kabut perang (fog of war) dengan selalu mengetahui posisi tepat semua unit tersembunyi pemain, sehingga terasa curang.</p>
</details>
<details>
<summary><h3>D. AI Companion/Ally dan Kepatuhan Kontekstual</h3></summary>
<p><strong>Catatan:</strong> Merancang karakter rekan yang membantu, tidak mengganggu pandangan atau jalur pintu pemain, serta tidak mencuri momen kemenangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan ruang gerak pengikut (follow tether), penghindaran garis tembak pemain, dan bantuan kontekstual seperti Ellie di The Last of Us.</p>
<h4>Poin bahasan</h4><p>Pola buddy AI (Dyckhoff dalam Rabin, 2020): menjaga jarak ideal agar tidak menghalangi kamera/peluru; penyesuaian otomatis kecepatan jalan (rubber-banding ringan bila terlalu jauh); tidak memicu kegagalan stealth pemain saat sedang bersembunyi di dekat musuh; aksi bantuan tepat guna (melempar amunisi, menandai musuh).</p>
<h4>Definisi &amp; notasi</h4><p>Jarak ideal companion terhadap pemain: R_follow_min ≤ d ≤ R_follow_max; pindah ke belakang jika menghalangi kerucut bidikan pemain.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan titik follow offset di belakang-samping pemain (bukan tepat di belakang pintu). 2. Jika berada dalam kerucut tembak pemain, segera geser samping (sidestep). 3. Pastikan companion tidak bisa terbunuh konyol oleh AI musuh atau merusak status stealth pemain secara tidak adil. 4. Sediakan jeda bantuan (seperti melempar medkit saat HP pemain kurang dari 35%) (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Ketika pemain berjalan menyusuri lorong dengan companion berjarak ideal 2,5 m hingga 5,0 m, jika companion tertinggal 12 m akibat terhambat sudut meja, kecepatan gerak companion dinaikkan bertahap +30% selama berada di luar pandangan kamera agar dapat menyusul mulus tanpa terlihat teleportasi. Latihan: rancang tiga aturan prioritas agar companion tidak pernah memblokir pemain di ambang pintu.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas dialog percakapan adaptif berbasis NLP.</p>
<h4>Keterkaitan</h4><p>Menerapkan NavMesh (Bab 8) dan prinsip keadilan pengalaman Bab 1.E.</p>
<h4>Kesalahan umum</h4><p>Membiarkan AI companion mengalahkan semua musuh dengan akurasi sempurna sebelum pemain sempat menikmati pertempuran.</p>
</details>
<details>
<summary><h3>E. AI Dunia Terbuka dan Rutinitas Harian NPC</h3></summary>
<p><strong>Catatan:</strong> Menghidupkan kota atau desa luas dengan jadwal harian realistis (bangun, bekerja, makan, tidur) yang murah secara komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang sistem jadwal berbasis waktu dunia (schedule table) dan simulasi abstrak di luar jangkauan kamera pemain.</p>
<h4>Poin bahasan</h4><p>Sistem Smart Object dan titik aktivitas harian; jadwal berbasis jam virtual (06:00 bangun, 08:00 kerja, 12:00 kedai, 18:00 pulang, 22:00 tidur); perbedaan simulasi fisik penuh (dalam radius kamera) vs simulasi statistik/virtual (hanya memindahkan koordinat jadwal di latar belakang) (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Mode simulasi: Active (0–60 m, BT + NavMesh penuh); Abstract (≥ 60 m, evaluasi jadwal langsung).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan daftar slot waktu harian beserta jenis Smart Object tujuan (Kasur, Meja Tempa, Bangku Kedai). 2. Untuk NPC di luar radius aktif pemain, lewati pathfinding dan langsung posisikan secara matematis di lokasi jadwal sesuai jam dunia. 3. Saat pemain mendekat, aktifkan kembali mesh, animasi, dan Behavior Tree di lokasi tersebut. 4. Tambahkan variasi waktu kecil acak (+/- 15 menit) agar seluruh desa tidak keluar rumah bersamaan (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kota menampung 300 penduduk virtual. Pada satu waktu, hanya sekitar 25 penduduk berada dalam radius 60 m di sekitar kamera pemain dan disimulasikan penuh dengan AI/NavMesh; sisanya 275 penduduk (91,67%) cukup diperbarui menggunakan simulasi jadwal abstrak ringan setiap beberapa detik. Latihan: susun jadwal 5 entri jam harian untuk satu pandai besi beserta perilaku fallback bila hari hujan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas simulasi ekonomi perdagangan makro antar-kota.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dan menjadi jembatan langsung ke optimasi AI LOD pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menjalankan pathfinding NavMesh penuh untuk seluruh 300 penduduk desa sepanjang hari meski pemain sedang bertempur jauh di luar kota.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Optimasi Kinerja, LOD AI, dan Skalabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan seluruh kecerdasan yang telah dirancang tetap berjalan mulus dalam anggaran frame ketat pada perangkat konsumen, mulai dari komputer hingga ponsel kelas menengah.</p>
<details>
<summary><h3>A. AI Level of Detail (LOD) Berbasis Jarak dan Visibilitas</h3></summary>
<p><strong>Catatan:</strong> Menurunkan ketelitian penalaran dan frekuensi pembaruan NPC secara bertahap seiring bertambahnya jarak atau ketertutupan kamera.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun skema 3–4 tingkat LOD AI lengkap dengan tabel penghematan CPU terukur.</p>
<h4>Poin bahasan</h4><p>Analogi LOD grafis diterapkan pada AI; LOD 0 (penuh, di dekat pemain &amp; terlihat), LOD 1 (frekuensi dikurangi setengah, animasi/avoidance sederhana), LOD 2 (keputusan jarang, pergerakan waypoint abstrak), LOD 3 (nonaktif/tidur di luar jangkauan); histeresis jarak perpindahan LOD (Millington, 2019; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Total CPU = sum(N_tier_k * cost_tier_k * freq_tier_k).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak kuadrat tiap NPC ke kamera/pemain dan cek frustum visibilitas. 2. Tetapkan 3 atau 4 tingkat LOD beserta batas jarak dengan margin histeresis. 3. Pastikan penurunan ke LOD lebih rendah tidak mematahkan state tempur kritis (NPC yang sedang ditembak tetap berada di LOD 0). 4. Uji beban CPU keseluruhan di skenario terpadat (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Ada 100 NPC aktif dengan biaya AI penuh 0,05 ms pada 20 Hz (= 100 ms/detik = 1,67 ms/frame pada 60 fps). Jika dibagi menjadi 20 LOD 0 (20 Hz, 0,05 ms), 30 LOD 1 (10 Hz, 0,03 ms), dan 50 LOD 2 (2 Hz, 0,01 ms), total biaya per detik menjadi (20*0,05*20) + (30*0,03*10) + (50*0,01*2) = 20 + 9 + 1 = 30 ms/detik (0,50 ms/frame), penghematan 70,0%. Latihan: hitung total ms/frame jika distribusi berubah menjadi 10 LOD 0, 40 LOD 1, dan 50 LOD 2.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas LOD rendering geometri mesh atau tekstur.</p>
<h4>Keterkaitan</h4><p>Memperluas penjadwalan sensor Subbab 15.E dan simulasi kota Subbab 17.E.</p>
<h4>Kesalahan umum</h4><p>Menurunkan NPC penembak jitu yang berada 90 m jauhnya ke LOD tidur sehingga ia berhenti menembak padahal pemain sedang membidiknya lewat teropong.</p>
</details>
<details>
<summary><h3>B. Time-Slicing dan Antrean Permintaan Pathfinding</h3></summary>
<p><strong>Catatan:</strong> Mencegah lonjakan lag akibat puluhan permintaan pencarian jalur tiba pada frame yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang penjadwal berbasis anggaran iterasi simpul (node budget) dan antrean prioritas permintaan.</p>
<h4>Poin bahasan</h4><p>Pencarian jalur kooperatif lintas frame (interruptible A*); pemrosesan antrean FIFO atau prioritas (pemain/musuh dekat didahulukan); pembatasan maksimum iterasi ekspansi simpul per frame (misal 250 node/frame); penyimpanan status Open/Closed sementara untuk dilanjutkan frame berikutnya (Millington, 2019; Unity Technologies, 2026).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah frame tunggu kira-kira = total_node_path / node_budget_per_frame.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ganti panggilan pathfinding sinkron langsung dengan sistem RequestPath(start, goal, callback) yang masuk ke antrean. 2. Berikan batas iterasi node maksimum per frame (di Unity tersedia properti NavMesh.pathfindingIterationsPerFrame). 3. Beri prioritas lebih tinggi untuk musuh di layar utama dibanding NPC di belakang kamera. 4. Jalankan agen mengikuti arah kasar sementara atau animasi bersiap selama menunggu jalur siap (Unity Technologies, 2026; Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan 10 NPC meminta jalur serentak yang masing-masing membutuhkan 400 ekspansi simpul (total 4.000 simpul). Tanpa time-slicing, frame saat itu memproses 4.000 simpul (lonjakan ~6 ms). Dengan node budget 800 simpul per frame, beban terbagi rata menjadi 5 frame (masing-masing ~1,2 ms) tanpa frame drop terlihat oleh pemain. Latihan: hitung jumlah frame yang dibutuhkan untuk 6 permintaan jalur berukuran rata-rata 350 simpul dengan anggaran 500 simpul/frame.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas asinkron multi-thread OS penuh (diuraikan di Subbab 18.D).</p>
<h4>Keterkaitan</h4><p>Mengendalikan langsung performa implementasi A* Bab 6 dan query Detour Bab 8.D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan antrean pathfinding tanpa batas waktu atau pembatalan permintaan usang sehingga saat NPC mati, jalurnya tetap dihitung hingga selesai.</p>
</details>
<details>
<summary><h3>C. Alokasi Memori dan Object Pooling Data Pencarian</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan jeda garbage collection (GC spikes) pada C# atau fragmentasi heap C++ selama permainan berjalan lama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang arena allocator atau object pool untuk simpul A*, daftar jalur, dan event stimulus.</p>
<h4>Poin bahasan</h4><p>Bahaya alokasi List/Dictionary/Node baru di dalam hot loop AI; pra-alokasi array tetap (pre-allocated pool) berukuran maksimum sekali saat loading level; pemakaian ulang objek event/request; pengukuran zero-allocation per frame pada profiler (Buckland, 2005; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Target alokasi heap GC di dalam loop pembaruan AI per frame = 0 byte.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi semua konstruksi new di dalam fungsi Update, Think, dan FindPath. 2. Pindahkan buffer NodeRecord, array Open Set, dan daftar waypoint hasil ke struktur pool tetap yang direset memakai panjang=0 atau search_id. 3. Daur ulang objek NoiseEvent setelah didistribusikan. 4. Verifikasi alokasi 0 byte per frame menggunakan profiler memori mesin game.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah game mobile yang mengalokasikan 2 KB buffer per pemanggilan pathfinding pada 15 query/detik menciptakan sampah 30 KB/detik (1,8 MB/menit) yang rutin memicu jeda garbage collection 8–15 ms. Dengan satu pool reusable berukuran tetap 64 KB yang dipinjam dan dikembalikan setiap query, total alokasi saat gameplay turun menjadi 0 byte/menit. Latihan: sebutkan tiga struktur data pada buku ini yang paling wajib di-pool pada game berskala besar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyetelan internal generasi garbage collector .NET/IL2CPP.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan efisiensi Open/Closed array pada Bab 6.D.</p>
<h4>Kesalahan umum</h4><p>Mengembalikan referensi langsung ke array buffer internal pool ke agen tanpa menyalin, sehingga query agen kedua menimpa jalur milik agen pertama.</p>
</details>
<details>
<summary><h3>D. Pemrosesan Paralel, Job System, dan Cache Locality</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan arsitektur prosesor multi-core dan susunan data ramah cache (Data-Oriented Design) untuk ratusan NPC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pola Array of Structures (AoS) dan Structure of Arrays (SoA) serta memetakan tugas AI yang aman diparalelkan.</p>
<h4>Poin bahasan</h4><p>Data-Oriented Design untuk menghindari cache miss CPU; AoS (objek NPC tebal tersebar di RAM) vs SoA (array posisi terpisah, kecepatan terpisah, HP terpisah); pekerjaan AI aman paralel (batch steering, batch avoidance, batch raycast, batch pathfinding) vs sinkronisasi ke game thread (Unity Jobs/Burst atau Unreal Mass/TaskGraph) (Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Rasio efisiensi cache meningkat saat data hot-loop disusun kontigu dalam cache line 64 byte.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan data yang sering dibaca tiap frame (posisi, kecepatan, radius) dari data jarang (nama NPC, suara dialog). 2. Kelompokkan operasi independen seperti perhitungan steering dan ORCA ke dalam parallel job. 3. Hindari race condition dengan menulis output ke buffer ganda (double buffer) lalu terapkan hasilnya pada thread utama. 4. Ukur penghematan waktu frame pada profiler multi-core (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah struktur NPC penuh berukuran 256 byte membuat satu cache line CPU (64 byte) hanya memuat 1/4 bagian data satu NPC. Dengan memisahkan array posisi Vector3 (12 byte) dalam format SoA, satu cache line 64 byte dapat memuat lebih dari 5 posisi NPC sekaligus, mengurangi cache miss secara drastis saat menghitung jarak tetangga. Latihan: tentukan dua komponen AI yang aman berjalan paralel penuh dan satu yang wajib berjalan di main thread (atau butuh lock).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman shader komputasi GPU (Compute Shader) untuk AI.</p>
<h4>Keterkaitan</h4><p>Melengkapi optimasi kerumunan Bab 9.E dan menjadi solusi skala tertinggi di atas time-slicing Subbab 18.B.</p>
<h4>Kesalahan umum</h4><p>Memanggil fungsi mesin grafis tidak thread-safe (seperti Instantiate atau mengubah Transform Unity langsung) dari dalam worker thread.</p>
</details>
<details>
<summary><h3>E. Profiling CPU dan Penetapan Anggaran Frame</h3></summary>
<p><strong>Catatan:</strong> Mengukur secara ilmiah di mana waktu CPU benar-benar habis sebelum melakukan optimasi agar usaha tim tepat sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca call tree profiler, memisahkan spike sesaat dari biaya rata-rata, serta menjaga anggaran waktu AI.</p>
<h4>Poin bahasan</h4><p>Prinsip 'ukur dulu, optimasi kemudian'; instrumen penanda waktu (profiler markers/scopes) pada subsistem Sense, Think, Pathfind, dan Crowd; perhatian terhadap persentil p95/p99 dibanding sekadar nilai rata-rata; penyusunan regresi performa otomatis di build harian.</p>
<h4>Definisi &amp; notasi</h4><p>Headroom AI = Anggaran AI (ms) - Waktu p95 AI Aktual (ms).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang marker profiling eksplisit di sekeliling loop Sense, Think, Pathfind, dan Avoidance. 2. Rekam sesi bermain terpadat di perangkat target terendah (bukan PC pengembang tercepat). 3. Urutkan fungsi berdasarkan waktu inklusif dan persentil p99. 4. Fokuskan optimasi hanya pada 2–3 penyumbang waktu terbesar hingga headroom kembali positif (Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Hasil profiler pada target 60 fps (anggaran AI 2,0 ms) menunjukkan: rata-rata AI 1,35 ms (terlihat aman), namun p99 mencapai 4,10 ms akibat lonjakan Pathfinding 2,90 ms saat gelombang musuh muncul. Dengan berfokus memasang time-slicing pada Pathfinding (Subbab 18.B), p99 turun menjadi 1,75 ms sehingga headroom p99 menjadi +0,25 ms. Latihan: dari data [Sense: 0,15 ms, Think: 0,20 ms, Avoidance: 1,40 ms, Pathfind: 0,30 ms], tentukan subsistem pertama yang wajib dioptimasi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup profiling shader GPU atau latensi jaringan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 18 dan membuktikan keberhasilan optimasi dari seluruh buku.</p>
<h4>Kesalahan umum</h4><p>Menghabiskan waktu seminggu mengoptimasi fungsi mikro Behavior Tree (0,04 ms) sambil mengabaikan bug raycast sensor yang menghabiskan 3,2 ms.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Pengujian, Penyetelan Kesenangan, dan Etika AI</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum jaminan mutu rekayasa dan desain permainan: dari determinisme pengujian unit, alat telemetri visual, penyeimbangan kesulitan, hingga pencegahan perilaku curang dan pertimbangan aksesibilitas.</p>
<details>
<summary><h3>A. Unit Test dan Determinisme Simulasi AI</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keandalan fungsi pathfinding, skor utilitas, dan transisi FSM secara otomatis tanpa membuka layar grafis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis kasus uji unit dan mengendalikan seed acak (PRNG) agar bug AI dapat direproduksi persis.</p>
<h4>Poin bahasan</h4><p>Injeksi seed deterministik (seeded PRNG) untuk Behavior Tree acak dan Wander; pengujian unit pada A* (jalur tak terjangkau, rintangan penuh, bobot medan), normalisasi Utility AI (batas 0–1, tanpa NaN), dan transisi FSM; headless soak test berjam-jam dengan kecepatan waktu dipercepat (Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi determinisme: input awal + seed PRNG sama → urutan aksi dan status akhir identik di setiap eksekusi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan algoritma inti (A*, FSM, Utility scoring) dari dependensi engine grafis (Subbab 1.B). 2. Ganti pemanggilan fungsi acak global dengan objek PRNG ber-seed khusus agen. 3. Tulis unit test untuk kasus batas (edge cases: start == goal, pulau terisolasi, HP = 0, pembagian nol). 4. Jalankan tes otomatis setiap kali kode AI diperbarui (CI pipeline).</p>
<h4>Contoh &amp; latihan</h4><p>Seorang pengembang membuat 5 kasus uji wajib untuk A* pada grid 5x5: (1) start == goal mengembalikan jalur 1 titik, (2) jalur tertutup dinding penuh mengembalikan gagal aman tanpa hang, (3) jalur melewati lumpur mahal memilih jalan memutar murah, (4) semua bobot sama mengembalikan jarak terpendek, dan (5) koordinat di luar batas peta terjepit aman. Latihan: sebutkan 3 kasus batas (edge cases) wajib untuk unit test modul Utility AI.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengujian integrasi otomatisasi penuh UI game atau QA cloud farm.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan arsitektur modular yang diletakkan sejak Bab 1.B.</p>
<h4>Kesalahan umum</h4><p>Menguji AI hanya lewat bermain manual sesekali sehingga bug regresi muncul kembali di build rilis setelah perubahan kecil pada NavMesh.</p>
</details>
<details>
<summary><h3>B. Visual Debugging, Gizmos, dan Logging Telemetri</h3></summary>
<p><strong>Catatan:</strong> Membuka isi pikiran NPC secara langsung di ruang 3D agar tim desain dan QA dapat menemukan akar masalah lebih cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang daftar gizmo esensial untuk navigasi, sensor, dan AI taktis beserta telemetri sesi playtest.</p>
<h4>Poin bahasan</h4><p>Gizmos 3D dalam layar: garis jalur aktif + titik waypoint, kerucut FOV berwarna sesuai status kewaspadaan (hijau/kuning/merah), garis raycast oklusi, lingkaran radius serangan, label teks state/HP di atas kepala; pencatatan telemetri heatmap kematian pemain dan lokasi NPC stuck (Rabin, 2020; Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Toggle layer debug independen (Nav, Sensor, Decision, Tactical) agar layar tidak penuh garis tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun satu manajer visual debug dengan flag boolean per subsistem (hanya aktif di build dev/editor). 2. Gambar kerucut penglihatan dan garis jalur saat satu NPC diklik (selected inspection). 3. Rekam koordinat ketika NPC masuk kondisi stuck recovery ke file CSV sederhana untuk dianalisis bersama desainer level. 4. Pastikan seluruh kode gizmo dikompilasi keluar pada build rilis akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 20 sesi playtest sepanjang 30 menit, telemetri mencatat 14 kejadian NPC stuck di koordinat sekitar (42, 0, -18). Analisis visual menunjukkan celah antara dua pilar hanya selebar 1,1 m sementara agent_radius 0,5 m dan NavMesh cs 0,2 m (membutuhkan 1,4 m bersih). Masalah langsung diperbaiki oleh desainer level dalam 5 menit. Latihan: pilih 4 indikator gizmo terpenting yang wajib aktif saat menguji NPC stealth.</p>
<h4>Batas Cakupan</h4><p>Melengkapi alat debug spesifik Behavior Tree (Bab 12.E).</p>
<h4>Keterkaitan</h4><p>Menjadi penghubung kolaborasi teknis antara programmer AI dan desainer level.</p>
<h4>Kesalahan umum</h4><p>Membiarkan penggambaran garis gizmo dan logging file aktif pada build rilis pemain sehingga performa turun dan log disk membengkak.</p>
</details>
<details>
<summary><h3>C. Playtesting dan Keseimbangan Kesulitan</h3></summary>
<p><strong>Catatan:</strong> Menyetel parameter kecepatan reaksi, akurasi, dan agresi NPC berdasarkan data pemain nyata, bukan intuisi programmer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan teknik rubber-banding halus dan penyesuaian multi-parameter untuk menjaga tantangan tetap adil.</p>
<h4>Poin bahasan</h4><p>Bias programmer yang terlalu hafal pola AI sendiri; pemisahan tingkat kesulitan berdasarkan kecerdasan/reaksi dibanding sekadar melipatgandakan HP musuh (bullet sponge); rubber-banding halus pada game balap/aksi agar ketegangan terjaga tanpa terasa direkayasa kasar (Rabin, 2020; Millington, 2019).</p>
<h4>Definisi &amp; notasi</h4><p>Keseimbangan multi-sumbu kesulitan: Waktu Reaksi, Akurasi Awal, Jumlah Token Serangan, dan Agresi Taktis.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan minimal tiga preset tingkat kesulitan melalui Data Asset (Santai, Normal, Veteran). 2. Alih-alih hanya menambah HP musuh 3x lipat, ubah N_tokens (misal dari 1 menjadi 3), reaction_delay (dari 0,5 s ke 0,2 s), dan kecepatan pengisian kesadaran. 3. Amati tingkat keberhasilan dan ekspresi pemain saat playtest tanpa memberi petunjuk. 4. Iterasi angka parameter hingga tingkat tantangan sesuai target genre (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Dua skenario kesulitan untuk game aksi: Mode Normal (reaction_delay 450 ms, token serang 2, akurasi awal 25%, HP 100); Mode Veteran (reaction_delay 200 ms, token serang 3, akurasi awal 50%, HP 115). Pendekatan ini menuntut pemain lebih lincah berlindung tanpa membuat musuh terasa kebal peluru. Latihan: rancang parameter Mode Santai (Cerita) dari basis Normal tersebut agar ramah pemain pemula.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma Dynamic Difficulty Adjustment berbasis machine learning kompleks.</p>
<h4>Keterkaitan</h4><p>Menyetel parameter yang dibangun di Bab 1.E, Bab 15.C, dan Bab 16.C.</p>
<h4>Kesalahan umum</h4><p>Menaikkan kesulitan hanya dengan memberi musuh HP sangat tebal sehingga pertempuran terasa membosankan dan melelahkan.</p>
</details>
<details>
<summary><h3>D. Menghindari AI Curang dan Persepsi Keadilan</h3></summary>
<p><strong>Catatan:</strong> Menjaga kepercayaan pemain bahwa NPC bermain berdasarkan aturan dunia dan keterbatasan indra yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit mekanisme AI untuk menghapus keunggulan tak terlihat dan menggantinya dengan isyarat jujur.</p>
<h4>Poin bahasan</h4><p>Bahaya pengetahuan curang (tahu posisi pemain di balik tembok, sumber daya tak terbatas, tembakan tanpa animasi persiapan); pembedaan bantuan desain adil (rubber-banding wajar yang diizinkan pemain) dibanding kecurangan yang merusak kepercayaan; transparansi lewat telegraphing dan bark (Millington, 2019; Rabin, 2020).</p>
<h4>Definisi &amp; notasi</h4><p>Audit keadilan: setiap keputusan agresif NPC harus memiliki rantai sebab-akibat yang dapat diamati pemain (stimulus → reaksi → aksi).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tinjau setiap akses AI ke objek pemain; pastikan semua informasi datang dari lapisan Persepsi (Bab 15), bukan referensi langsung Player.Position. 2. Uji apakah NPC mematuhi aturan amunisi, stamina, dan cooldown yang setara atau terkomunikasikan. 3. Tambahkan penjelasan visual/audio ketika musuh menemukan pemain (bark 'Di belakang peti itu!'). 4. Tanyakan pada playtester apakah kematian mereka terasa karena kesalahan sendiri atau ulah AI curang (Rabin, 2020).</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji buta 10 pemain, ketika NPC tiba-tiba menembak pemain di semak tanpa suara peringatan, 8 dari 10 pemain (80%) menganggap game berbuat curang. Setelah ditambahkan jeda reaksi 0,4 detik dan teriakan peringatan sebelum tembakan pertama, keluhan kecurangan turun menjadi 1 dari 10 pemain (10%). Latihan: identifikasi satu bentuk kecurangan AI yang umum terjadi di game balap dan satu di game FPS beserta alternatif jujurnya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas anti-cheat untuk pemain manusia dalam game multipemain daring.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan filosofi pengalaman pemain dari Bab 1.E.</p>
<h4>Kesalahan umum</h4><p>Memakai pintasan membaca variabel posisi pemain langsung di modul tempur saat kehilangan kontak, lalu membiarkan pemain melihat musuh membidik menembus tembok padat.</p>
</details>
<details>
<summary><h3>E. Etika Desain dan Aksesibilitas Lawan Komputer</h3></summary>
<p><strong>Catatan:</strong> Memastikan rancangan AI mempertimbangkan ragam kemampuan pemain, keselamatan konten, serta transparansi teknis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa aksesibilitas AI dan prinsip etika desain untuk perilaku karakter digital.</p>
<h4>Poin bahasan</h4><p>Opsi penyesuaian kecepatan reaksi AI, waktu telegraphing diperpanjang, dan mode bantuan bagi pemain dengan hambatan motorik atau sensorik; menghindari pola manipulatif yang membuat pemain frustrasi demi mendorong pembelian item berbayar; keterbukaan bila game menggunakan agen otomatis pada mode multipemain (pengganti bot); penutup dan langkah lanjut proyek portofolio.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada rumus kuantitatif; evaluasi memakai daftar periksa etika dan aksesibilitas desain.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sediakan slider waktu reaksi dan tingkat agresi musuh independen di menu Aksesibilitas (terpisah dari preset kesulitan umum). 2. Pastikan isyarat telegraphing tidak hanya mengandalkan warna merah (tambahkan bentuk ikon atau audio agar ramah buta warna). 3. Hindari menyamarkan bot sebagai pemain manusia di mode kompetitif tanpa keterangan jelas. 4. Rangkum pembelajaran buku ini ke dalam satu proyek mini portofolio utuh (Rabin, 2020; Millington, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah game aksi menambahkan opsi Aksesibilitas 'Waktu Peringatan Serangan' dengan pilihan 1,0x (standar), 1,5x, dan 2,0x. Pada serangan ber-telegraph 0,5 detik, pilihan 1,5x memperpanjang jendela reaksi menjadi 0,75 detik dan 2,0x menjadi 1,0 detik tanpa mengubah kecerdasan navigasi atau kecerdasan taktis musuh. Latihan: rancang daftar periksa 4 butir audit aksesibilitas dan etika AI untuk proyek game indie pertama Anda.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup regulasi hukum perlindungan data pribadi (GDPR/UU PDP) atau kebijakan toko aplikasi (lihat Buku 21).</p>
<h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Blueprint Buku 22 dengan tanggung jawab desain yang utuh.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan label bot AI di mode kompetitif daring atau merancang AI yang sengaja dibuat tidak adil untuk memicu pembelian item pemulihan.</p>
</details>
</details>
<h2>Daftar Pustaka dan Sumber Kunci</h2>
<ol>
<li>Buckland, M. (2005). Programming Game AI by Example. Wordware / Jones &amp; Bartlett Learning. ISBN 978-1-55622-078-4. https://books.google.com/books/about/Programming_Game_AI_by_Example.html?id=gDLpyWtFacYC</li>
<li>Epic Games. (2026). Behavior Trees in Unreal Engine &amp; State Tree in Unreal Engine. Official Documentation. https://dev.epicgames.com/documentation/unreal-engine/behavior-trees-in-unreal-engine dan https://dev.epicgames.com/documentation/unreal-engine/state-tree-in-unreal-engine</li>
<li>Hart, P. E., Nilsson, N. J., &amp; Raphael, B. (1968). A Formal Basis for the Heuristic Determination of Minimum Cost Paths. IEEE Transactions on Systems Science and Cybernetics. https://www.cs.auckland.ac.nz/courses/compsci709s2c/resources/Mike.d/astarNilsson.pdf</li>
<li>Mark, D. (2009). Behavioral Mathematics for Game AI. Course Technology / Cengage Learning. ISBN 978-1-58450-684-3. https://openlibrary.org/books/OL25155853M/Behavioral_mathematics_for_game_AI</li>
<li>Millington, I. (2019). AI for Games, Third Edition. CRC Press. ISBN 978-1-138-48397-2. https://www.routledge.com/AI-for-Games-Third-Edition/Millington/p/book/9780367670566</li>
<li>Orkin, J. (2006). Three States and a Plan: The A.I. of F.E.A.R. Game Developers Conference (GDC) 2006. https://www.gamedevs.org/uploads/three-states-plan-ai-of-fear.pdf</li>
<li>Rabin, S. (Ed.). (2020). Game AI Pro 360: Guide to Movement and Pathfinding (ISBN 978-0-367-15111-9) &amp; Guide to Character Behavior (ISBN 978-0-367-15114-0). CRC Press. https://www.routledge.com/Game-AI-Pro-360-Guide-to-Movement-and-Pathfinding/Rabin/p/book/9780367151119</li>
<li>Recast Navigation &amp; Unity Technologies. (2026). Recast &amp; Detour Navigation-Mesh Toolset (https://recastnav.com/) dan UnityEngine.AI.NavMesh Script Reference (https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/ai/navmesh).</li>
</ol>
