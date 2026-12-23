<h1>Blueprint Produksi Buku 20: Unreal Engine: Blueprint dan C++</h1>

<p><strong>Bidang:</strong> 08. Ilmu Komputer — 03. Grafika, Antarmuka, dan Multimedia — Pengembangan Game</p>
<p><strong>Nomor / Identitas Berkas:</strong> Buku 20 (Tab 08, Baris 81 / No. 74)</p>
<p><strong>Judul Kerja:</strong> Unreal Engine: Blueprint dan C++ — Panduan Praktis Arsitektur, Visual Scripting, Pemrograman Sistem, dan Optimasi Gim 3D</p>
<p><strong>Target Pembaca:</strong> Mahasiswa ilmu komputer, pemrogram gim pemula hingga menengah, perancang teknis (technical designer), dan pengembang independen yang membangun gim 3D menggunakan Unreal Engine 5 melalui integrasi Blueprint Visual Scripting dan C++.</p>
<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan kemampuan merancang, membangun, menguji, mengoptimalkan, dan memaketkan proyek gim 3D berbasis Unreal Engine 5 dengan pembagian arsitektur yang tepat antara logika cepat Blueprint dan sistem inti berkinerja tinggi C++.</p>
<p><strong>Batas Cakupan Buku:</strong> Buku ini berfokus pada alur kerja pengembangan gim 3D di Unreal Engine 5 (Gameplay Framework, Blueprint Visual Scripting, C++ UObject dan Actor, Enhanced Input, Nanite, Lumen, World Partition, MetaSounds, Control Rig, AI, multipemain dasar, dan pemaketan rilis). Buku ini tidak mengulas Unity/C# (Buku 19), perancangan aset 3D di perangkat lunak eksternal seperti Blender atau Maya, maupun produksi komersial penuh lintas studio pada tingkat penerbitan global (Buku 21–22).</p>
<p><strong>Catatan:</strong> Seluruh cetak biru ditulis dalam Bahasa Indonesia baku dengan mempertahankan istilah teknis resmi Unreal Engine 5. Setiap bab dan subbab dilengkapi batas cakupan eksplisit, rujukan sumber primer yang dapat ditelusuri, dan perhitungan teknis terverifikasi.</p>

<h2>Daftar Bab Buku 20</h2>
<ol>
<li>Bab 1: Bab 1: Arsitektur Unreal Engine 5 dan Lingkungan Editor (6 subbab)</li>
<li>Bab 2: Bab 2: Blueprint Visual Scripting: Variabel, Fungsi, dan Macro (5 subbab)</li>
<li>Bab 3: Bab 3: C++ untuk Unreal Engine: Makro Refleksi dan Memori (5 subbab)</li>
<li>Bab 4: Bab 4: Sinergi Blueprint dan C++ dalam Alur Produksi (5 subbab)</li>
<li>Bab 5: Bab 5: Gameplay Framework: GameMode, Pawn, Character, dan Controller (5 subbab)</li>
<li>Bab 6: Bab 6: Enhanced Input System: Action, Context, Modifier, dan Trigger (5 subbab)</li>
<li>Bab 7: Bab 7: Desain Level, World Partition, dan Aliran Spasial (5 subbab)</li>
<li>Bab 8: Bab 8: Nanite, Geometri Virtualisasi, dan Optimalisasi Aset 3D (5 subbab)</li>
<li>Bab 9: Bab 9: Pencahayaan Dinamis, Lumen, dan Virtual Shadow Maps (5 subbab)</li>
<li>Bab 10: Bab 10: Material Editor, PBR, dan Shader Berbasis Node (5 subbab)</li>
<li>Bab 11: Bab 11: Animasi Karakter: Persona, Animation Blueprint, dan Control Rig (5 subbab)</li>
<li>Bab 12: Bab 12: Fisika Chaos, Kolisi, Raycast/Line Trace, dan Destruksi (5 subbab)</li>
<li>Bab 13: Bab 13: Sistem AI: NavMesh, Behavior Tree, Blackboard, dan EQS (5 subbab)</li>
<li>Bab 14: Bab 14: Audio MetaSounds dan Efek Visual Niagara (5 subbab)</li>
<li>Bab 15: Bab 15: Antarmuka UMG, Common UI, dan Visualisasi Arsitektur (5 subbab)</li>
<li>Bab 16: Bab 16: Replikasi Jaringan Dasar dan Multiplayer Client-Server (5 subbab)</li>
<li>Bab 17: Bab 17: Profiling Unreal Insights, Debugging, dan Optimasi Kinerja (5 subbab)</li>
<li>Bab 18: Bab 18: Cooking, Packaging, dan Penerbitan PC serta Konsol (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Bab 1: Arsitektur Unreal Engine 5 dan Lingkungan Editor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan fondasi arsitektur Unreal Engine 5, konvensi satuan sentimeter, struktur proyek, serta alur kerja ruang kerja Editor bagi pengembang gim dan visualisasi arsitektur.</p>
  <details>
  <summary><h3>A. Ekosistem Unreal Engine 5 dan Perbandingan Peran</h3></summary>
  <p><strong>Catatan:</strong> Memahami posisi Unreal Engine 5 dalam industri gim AAA, indie modern, dan visualisasi arsitektur tanpa mengulang materi mesin lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapabilitas inti Unreal Engine 5 (Nanite, Lumen, World Partition, MetaSounds, Chaos) serta menentukan kecocokan proyek.</p>
  <h4>Poin bahasan</h4><p>Sejarah singkat transisi UE4 ke UE5; peran ganda Blueprint Visual Scripting dan C++; kasus penggunaan utama pada gim PC/konsol kelas tinggi dan visualisasi arsitektur real-time.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Engine 5 (UE5) adalah mesin gim real-time buatan Epic Games yang dibangun di atas arsitektur objek C++ dengan dukungan skrip visual Blueprint dan pipa render mutakhir seperti Nanite serta Lumen (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi pemilihan mesin: (1) periksa target platform utama (PC DirectX 12, konsol generasi baru, atau visualisasi arsitektur), (2) nilai kebutuhan fidelitas pencahayaan dinamis tanpa baking, (3) petakan komposisi tim antara programmer C++ dan desainer Blueprint.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah studio visualisasi arsitektur membutuhkan penjelajahan gedung tiga lantai dengan perubahan sudut matahari real-time tanpa proses lightmap baking berjam-jam. Pemilihan UE5 dengan Lumen langsung memenuhi kebutuhan tersebut dibanding alur raster tradisional. Latihan: daftarkan 3 kriteria proyek yang paling diuntungkan oleh arsitektur UE5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan Unity atau skrip C# (dibahas penuh pada Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual seluruh 18 bab Buku 20 setelah pengantar transisi mesin dari Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Memaksa proyek seluler 2D ringan memakai fitur Lumen dan Nanite desktop sehingga ukuran paket membengkak dan kinerja turun drastis.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Skala Sentimeter dan Sistem Koordinat Tangan Kiri</h3></summary>
  <p><strong>Catatan:</strong> Menguasai aturan ruang tiga dimensi Unreal Engine agar aset 3D dari Blender atau Maya selalu tepat proporsi dan arah hadapnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi ukuran metrik ke Unreal Unit (UU), memahami sumbu Z-up tangan kiri, serta mencegah kesalahan skala impor FBX.</p>
  <h4>Poin bahasan</h4><p>Konvensi 1 Unreal Unit sama dengan 1 sentimeter; arah sumbu X ke depan, Y ke kanan, dan Z ke atas (berbeda dari mesin Y-up); dampaknya terhadap dimensi pintu, tangga, dan kapsul karakter.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem koordinat Unreal Engine menggunakan kaidah tangan kiri (left-handed) dengan sumbu Z menghadap ke atas dan skala standar 1 Unreal Unit (UU) setara 1 sentimeter (Epic Games, 2024; Lengyel, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konversi aset: kalikan ukuran meter dengan 100 untuk memperoleh nilai UU. Contoh patokan arsitektur standar: tinggi pintu minimal 200 UU (2,0 m), tinggi plafon hunian 280 sampai 320 UU, dan setengah tinggi kapsul karakter baku 88 UU (tinggi total 176 cm).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila model dinding dari aplikasi 3D berukuran 3 meter diimpor dengan skala keliru sehingga terbaca 3 UU, tinggi dinding hanya 3 sentimeter dan menghilang di bawah lantai. Menyetel unit sentimeter sejak ekspor FBX mencegah galat tersebut. Latihan: hitung nilai UU untuk ruangan seluas 4,5 m x 6 m dengan tinggi langit-langit 3,2 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aljabar matriks transformasi umum di luar kebutuhan koordinat ruang UE5.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan wajib saat merancang level Bab 7, kolisi Bab 12, dan visualisasi arsitektur Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengimpor aset dari perangkat lunak Y-up tanpa mengatur orientasi sumbu sehingga seluruh bangunan berdiri miring 90 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Proyek (.uproject), Folder Content, dan Penamaan Aset</h3></summary>
  <p><strong>Catatan:</strong> Menata berkas proyek UE5 agar aman untuk kolaborasi tim dan bebas tautan aset rusak (broken redirector).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali isi folder Config, Content, Source, dan Saved serta menerapkan konvensi awalan nama aset resmi.</p>
  <h4>Poin bahasan</h4><p>Fungsi berkas .uproject sebagai penanda proyek; perbedaan proyek Blueprint-only dengan proyek C++ yang memiliki folder Source; praktik konvensi prefiks seperti BP_, SM_, T_, M_, MI_, dan WBP_.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur proyek Unreal Engine memisahkan konfigurasi mesin (Config), aset biner uasset (Content), kode sumber C++ (Source), serta berkas sementara yang aman dibuang saat pencadangan (Saved, Intermediate, DerivedDataCache) (Epic Games, 2024; Martin, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penataan rapi: (1) gunakan prefiks standar Epic Games pada setiap aset baru, (2) simpan berkas proyek di bawah jalur direktori pendek agar bebas batas panjang path Windows, (3) selalu jalankan Fix Up Redirectors setelah memindahkan folder di Content Browser.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam tim beranggotakan 4 orang, menamai dua aset berbeda sama-sama sebagai Door sangat membingungkan. Memakai penamaan SM_WoodDoor (Static Mesh), BP_WoodDoor (Blueprint Actor), dan M_WoodDoor (Material) langsung memperjelas fungsi tiap aset di Content Browser. Latihan: tulis konvensi nama prefiks untuk 5 jenis aset berbeda dalam satu level rumah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi server kontrol versi Perforce korporat skala ratusan gigabita.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan lingkungan rapi sebelum masuk ke Blueprint Bab 2 dan C++ Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan berkas uasset langsung lewat File Explorer sistem operasi alih-alih Content Browser sehingga ratusan referensi aset putus.</p>
  </details>
  <details>
  <summary><h3>D. Navigasi Viewport, Outliner, Details, dan Mode Kerja Editor</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pengoperasian harian di Unreal Editor melalui pintasan navigasi kamera, tata letak panel, dan mode editor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai kontrol kamera terbang Viewport, penyusunan Outliner berfolder, serta penyesuaian properti di panel Details.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mode Select, Landscape, Foliage, Modeling Tools, dan Fracture; penggunaan pintasan Q/W/E/R untuk manipulasi objek serta tombol End untuk menempelkan objek tepat ke permukaan lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Editor memusatkan perancangan ruang melalui empat panel inti yaitu Viewport (tampilan 3D interaktif), Outliner (daftar Actor di level), Details (properti komponen), dan Content Drawer (manajer aset proyek) (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja penempatan cepat: (1) tahan klik kanan plus W/A/S/D untuk terbang di Viewport, (2) tekan F untuk memfokuskan kamera ke objek terpilih, (3) tekan tombol End agar objek turun menempel presisi di permukaan lantai di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menata 30 kursi di ruang konferensi visualisasi arsitektur, menempatkannya agak melayang lalu menekan tombol End memastikan seluruh kaki kursi menyentuh lantai tanpa celah bayangan palsu. Latihan: susun daftar 4 pintasan Editor yang paling menghemat waktu saat menyusun ruangan 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian kode sumber antarmuka Slate Editor kustom.</p>
  <h4>Keterkaitan</h4><p>Menunjang seluruh aktivitas perancangan level di Bab 7 dan pencahayaan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengedit ratusan Actor tanpa mengelompokkannya ke folder Outliner sehingga pelacakan properti lampu atau kolisi menjadi lambat.</p>
  </details>
  <details>
  <summary><h3>E. Actor, Component, dan Model Komposisi di Unreal Engine</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana setiap objek di dalam dunia permainan dirangkai dari wadah Actor beserta komponen fungsionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan SceneComponent (memiliki Transform 3D) dari ActorComponent (logika murni) saat merakit objek interaktif.</p>
  <h4>Poin bahasan</h4><p>Hierarki akar DefaultSceneRoot; fungsi komponen umum seperti StaticMeshComponent, SkeletalMeshComponent, BoxComponent, SpringArmComponent, dan CameraComponent; perbedaan objek statis dengan objek yang digerakkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Di Unreal Engine, Actor adalah objek dasar yang dapat ditempatkan di dalam Level, sementara Component adalah potongan fungsi modular yang dipasang pada Actor untuk menyediakan tampilan, fisika, audio, atau logika (Gregory, 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan Actor pintu otomatis: (1) jadikan kusen pintu sebagai SceneComponent akar tetap, (2) pasang StaticMesh daun pintu sebagai anak yang berputar pada engsel lokal, (3) tambahkan BoxComponent sebagai zona pemicu buka-tutup saat karakter mendekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan titik pivot daun pintu di tengah papan akan membuat pintu berputar seperti baling-baling. Menggeser mesh daun pintu relatif terhadap SceneComponent engsel memastikan animasi buka-tutup berjalan realistis. Latihan: sebutkan 3 komponen wajib untuk sebuah Actor senter yang dapat dinyalakan karakter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur Entity Component System (ECS) murni pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar arsitektur baik di Blueprint Bab 2 maupun C++ Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk logika visual, suara, dan data langsung di satu Level Blueprint tunggal hingga mustahil dipakai ulang di level lain.</p>
  </details>
  <details>
  <summary><h3>F. Target Render Pipeline, DirectX 12, dan Persyaratan Perangkat Keras</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konfigurasi grafis proyek cocok dengan kemampuan kartu grafis pengembang dan target pengguna akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih RHI (DirectX 12, Vulkan, Metal), menyetel Scalability Groups, serta mengenali syarat teknis fitur Nanite dan Lumen.</p>
  <h4>Poin bahasan</h4><p>Alasan Nanite membutuhkan DirectX 12 di Windows (DirectX 11 tidak lagi mendukung Nanite di UE5); peran Temporal Super Resolution (TSR) untuk meningkatkan ketajaman gambar pada target 60 FPS; pengertian anggaran waktu bingkai.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Engine 5 mengandalkan antarmuka grafis modern seperti DirectX 12 pada Windows dan Vulkan pada Linux untuk menjalankan geometri virtualisasi Nanite serta pencahayaan dinamis Lumen (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Acuan anggaran waktu bingkai: pada target 30 FPS tersedia 33,33 ms per bingkai; pada target 60 FPS tersedia 16,67 ms; pada target 120 FPS tersedia 8,33 ms. Selalu uji pengaturan Scalability (Low, Medium, High, Epic) agar proyek tetap berjalan lancar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengembang di laptop dengan GPU kelas menengah dapat menurunkan View Distance dan Global Illumination ke profil High memakai TSR 67% guna menjaga kelancaran 60 FPS di Editor tanpa menghapus kualitas aset sumber. Latihan: catat perbedaan waktu anggaran per bingkai antara target 60 FPS dan 30 FPS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman shader HLSL tingkat rendah atau API Vulkan langsung.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pengaturan awal proyek menuju Bab 8 (Nanite), Bab 9 (Lumen), dan Bab 17 (Profiling).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan Hardware Ray Tracing penuh pada proyek demo yang ditargetkan untuk PC kantor tanpa GPU RTX.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Bab 2: Blueprint Visual Scripting: Variabel, Fungsi, dan Macro</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tata cara pemrograman visual Blueprint di UE5 secara terstruktur agar graf tetap rapi, mudah dirawat, dan bebas kusut kabel logika.</p>
  <details>
  <summary><h3>A. Event Graph, Construction Script, dan Execution Pin</h3></summary>
  <p><strong>Catatan:</strong> Memahami alur eksekusi putih dari peristiwa runtime dibanding persiapan otomatis saat objek disusun di Editor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Node murni (hijau/tanpa pin eksekusi) dari Node tidak murni serta memanfaatkan Event BeginPlay dan Tick secara hemat.</p>
  <h4>Poin bahasan</h4><p>Cara kerja Construction Script saat Actor digeser di Viewport; perbedaan aliran data (kabel berwarna) dengan aliran eksekusi (kabel putih); alasan membatasi logika berat di dalam Event Tick.</p>
  <h4>Definisi &amp; notasi</h4><p>Blueprint Visual Scripting adalah bahasa pemrograman berbasis simpul grafis di UE5 yang dikompilasi menjadi bytecode untuk dieksekusi di atas sistem refleksi UObject (Romero dan Sewell, 2022; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemakaian dasar: (1) taruh penyesuaian tampilan otomatis seperti panjang pagar atau warna lampu di Construction Script, (2) taruh inisialisasi awal di BeginPlay, (3) gunakan Timer atau Event daripada menjalankan pengecekan berat setiap bingkai di Event Tick.</p>
  <h4>Contoh &amp; latihan</h4><p>Actor tangga prosedural memakai Construction Script untuk menggandakan anak tangga otomatis setiap kali desainer mengubah angka variabel JumlahAnakTangga di panel Details tanpa perlu menekan Play. Latihan: jelaskan kapan logika lebih tepat ditempatkan di Construction Script dibanding Event BeginPlay.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan node K2Node kustom berbasis C++ Editor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan struktur dasar Actor Bab 1.E ke dalam perilaku interaktif pertama.</p>
  <h4>Kesalahan umum</h4><p>Memasang fungsi Find All Actors Of Class di dalam Event Tick sehingga FPS langsung anjlok akibat pencarian objek setiap bingkai.</p>
  </details>
  <details>
  <summary><h3>B. Tipe Variabel, Kontainer Array, Set, dan Map</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan data permainan secara akurat menggunakan struktur data bawaan Blueprint dan pengaturan visibilitas Editor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Boolean, Integer, Float (Double), Vector, Rotator, Transform, Array, Set, dan Map beserta penanda Instance Editable.</p>
  <h4>Poin bahasan</h4><p>Perubahan tipe float Blueprint menjadi presisi ganda di UE5 (Large World Coordinates); perbedaan Array (berurut boleh ganda), Set (unik tanpa urutan), dan Map (pasangan kunci-nilai); fungsi Expose on Spawn.</p>
  <h4>Definisi &amp; notasi</h4><p>Di Unreal Engine 5, variabel Float pada Blueprint mendukung presisi ganda (double) secara internal guna mendukung skala dunia luas, sedangkan kontainer Map memetakan kunci unik ke nilai tertentu untuk pencarian cepat (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengelolaan data rapi: (1) kelompokkan variabel memakai Category di panel Details, (2) aktifkan Instance Editable hanya bagi parameter yang perlu diubah desainer per objek di level, (3) gunakan Map untuk lookup tabel item atau biaya sumber daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem inventaris sederhana, memakai Map bertipe Name ke Integer memungkinkan penambahan jumlah ramuan melalui satu pencarian kunci instan dibanding memindai seluruh isi Array. Latihan: tentukan tipe kontainer paling cocok untuk daftar titik patroli berurut, koleksi lencana unik, dan kamus harga barang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur data lanjutan berbasis pointer C++ mentah (dibahas di Bab 3).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi fungsi Blueprint Subbab 2.C dan manajemen data Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan puluhan variabel internal bertanda Instance Editable hingga desainer kesulitan menemukan pengaturan penting di panel Details.</p>
  </details>
  <details>
  <summary><h3>C. Function, Macro, Collapsed Graph, dan Library</h3></summary>
  <p><strong>Catatan:</strong> Memecah graf Event raksasa menjadi blok logika kecil yang dapat digunakan ulang di seluruh proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih secara tepat kapan memakai Function (memiliki nilai balik lokal), Macro (mendukung node tunda/multi-pin), atau Function Library.</p>
  <h4>Poin bahasan</h4><p>Perbedaan utama: Function tidak bisa memakai node laten seperti Delay tetapi dapat dipanggil dari Blueprint lain; Macro dapat memakai Delay dan memiliki beberapa jalur keluaran eksekusi; kegunaan Blueprint Function Library statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Modularitas Blueprint diwujudkan dengan mengenkapsulasi langkah logika berulang ke dalam Function, Macro Library, atau Function Library agar graf utama tetap terbaca ringkas (Romero dan Sewell, 2022; Martin, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: (1) gunakan Pure Function untuk rumus hitung pendek tanpa efek samping, (2) gunakan Function biasa untuk aksi status dengan variabel lokal, (3) gunakan Macro hanya jika butuh banyak jalur keluaran eksekusi atau node Delay di dalam Actor yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumus perhitungan kerusakan yang mengurangi perisai lalu memotong HP dikemas menjadi Function HitungKerusakanMasuk berstatus rapi. Baik musuh maupun jebakan lantai cukup memanggil fungsi yang sama tanpa menyalin kabel logika. Latihan: sebutkan 1 keunggulan utama Function dibanding Macro dalam keterbacaan proyek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi bytecode virtual machine Blueprint tingkat internal mesin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip kode bersih Martin (2008) ke dalam graf visual Blueprint.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan node Delay di dalam perulangan ForEachLoop standar sehingga seluruh iterasi langsung tereksekusi bersamaan tanpa jeda.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Antar-Blueprint: Casting, Interface, dan Event Dispatcher</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan dua Actor berbeda secara bersih tanpa menimbulkan ketergantungan memori berat di seluruh proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Hard Reference Cast dengan Blueprint Interface serta pola publikasi-langganan Event Dispatcher.</p>
  <h4>Poin bahasan</h4><p>Risiko tersembunyi Cast To Blueprint berat yang memaksa mesin memuat seluruh aset turunan ke RAM (hard reference); keunggulan Blueprint Interface untuk interaksi seragam (misalnya tombol, pintu, peti); kegunaan Event Dispatcher untuk HUD.</p>
  <h4>Definisi &amp; notasi</h4><p>Blueprint Interface mendefinisikan kontrak fungsi tanpa ketergantungan kelas konkret, sedangkan Event Dispatcher menerapkan pola Observer sehingga pengirim sinyal tidak perlu mengetahui objek pendengar (Gamma et al., 1994; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas komunikasi: (1) gunakan Direct Reference hanya bila kedua objek sudah pasti hidup bersama di scene, (2) gunakan Blueprint Interface untuk aksi interaksi pemain (BPI_Interactable), (3) gunakan Event Dispatcher untuk memperbarui widget HUD saat skor atau HP berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Karakter pemain yang berinteraksi dengan 20 jenis benda berbeda tidak memakai 20 simpul Cast To berantai. Cukup memanggil satu pesan antarmuka Interact dari BPI_Interactable sehingga pintu, tuas, dan NPC merespons sesuai logikanya masing-masing. Latihan: tentukan mekanisme komunikasi terbaik untuk memperbarui bilah nyawa UI saat pemain terkena racun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanggilan RPC jaringan lintas server-klien (dibahas penuh di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menerapkan pola desain Observer Gamma et al. (1994) serta Nystrom (2014) di UE5.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan Cast To BP_Boss langsung di dalam Actor koin kecil hingga seluruh aset tekstur bos ikut termuat ke RAM saat level menu dibuka.</p>
  </details>
  <details>
  <summary><h3>E. Alur Debugging Blueprint dan Pencegahan Referensi Null</h3></summary>
  <p><strong>Catatan:</strong> Melacak masalah logika visual secara cepat menggunakan Watch Value, Breakpoint, dan simpul Validated Get.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tombol Pause, Step, Blueprint Debugger, serta penjaga IsValid untuk mencegah peringatan Accessed None.</p>
  <h4>Poin bahasan</h4><p>Cara kerja simpul Print String sementara yang wajib dibersihkan; keunggulan pemasangan Breakpoint (F9) dan Watch Value di graf; cara membaca galat merah Accessed None trying to read property di Message Log.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan IsValid memastikan sebuah referensi objek UObject tidak bernilai null atau sedang dalam proses penghancuran sebelum metode atau propertinya diakses (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur debugging rapi: (1) periksa pesan galat paling atas di Message Log setelah keluar dari Play Mode, (2) klik tautan simpul bermasalah untuk langsung melompat ke graf terkait, (3) pasang Breakpoint F9 lalu periksa nilai kabel dengan Watch Value saat permainan berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesan Accessed None saat pemain menembak kotak yang sudah hancur dapat langsung dicegah dengan mengklik kanan simpul variabel target lalu memilih Convert to Validated Get agar eksekusi otomatis melewati jalur kosong. Latihan: jelaskan keunggulan Breakpoint dibanding menaruh puluhan simpul Print String.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat profiling GPU atau memori frame-by-frame (dibahas pada Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin kualitas sebelum masuk ke pemrograman C++ UE5 pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan peringatan kuning Accessed None menumpuk ratusan kali di Message Log karena dianggap tidak menghentikan Play Mode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bab 3: C++ untuk Unreal Engine: Makro Refleksi dan Memori</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dasar C++ modern yang disesuaikan dengan sistem refleksi, makro, manajemen memori otomatis (Garbage Collection), serta kontainer khas Unreal Engine 5.</p>
  <details>
  <summary><h3>A. Hierarki Kelas UObject, AActor, APawn, dan UActorComponent</h3></summary>
  <p><strong>Catatan:</strong> Memahami konvensi awalan tipe C++ Unreal agar dapat membaca dokumentasi API resmi tanpa kebingungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali arti prefiks U, A, F, E, I, dan T serta peran berkas header (.h) dibanding berkas implementasi (.cpp).</p>
  <h4>Poin bahasan</h4><p>Konvensi wajib Unreal Header Tool (UHT): U untuk turunan UObject, A untuk Actor, F untuk struct ringan, E untuk enum, I untuk interface, dan T untuk template; struktur dasar pasangan file .h dan .cpp beserta include .generated.h.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Header Tool (UHT) memindai berkas header C++ untuk menghasilkan kode refleksi yang menjembatani kelas C++ dengan editor, serialisasi aset, dan Blueprint (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist membuat kelas C++ baru: (1) gunakan wizard New C++ Class dari Unreal Editor agar berkas .generated.h dan makro ekspor modul otomatis tepat, (2) pastikan #include NamaKelas.generated.h selalu menjadi baris include terakhir di berkas header, (3) susun deklarasi di .h dan logika di .cpp.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kelas AMovingPlatform yang mewarisi AActor, konstruktor menyiapkan komponen StaticMeshComponent dengan CreateDefaultSubobject, sedangkan logika gerak ditempatkan di file MovingPlatform.cpp agar waktu kompilasi tetap cepat. Latihan: cocokkan prefiks U, A, F, dan E masing-masing untuk contoh struktur data di proyek gim.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks C++ standar dari nol mutlak seperti perulangan for atau pointer dasar (lihat Stroustrup, 2022).</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep Actor dan Component Bab 1.E ke lapisan kode C++ native.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan baris #include tambahan di bawah file .generated.h sehingga proses kompilasi UHT langsung gagal.</p>
  </details>
  <details>
  <summary><h3>B. Makro Refleksi: UCLASS, UPROPERTY, UFUNCTION, dan USTRUCT</h3></summary>
  <p><strong>Catatan:</strong> Mengekspos variabel, fungsi, dan struktur C++ agar terbaca aman oleh Editor, Blueprint, dan Garbage Collector.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi penanda seperti EditAnywhere, BlueprintReadWrite, VisibleAnywhere, dan BlueprintCallable secara presisi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan EditAnywhere (bisa diubah di Editor) dengan VisibleAnywhere (umumnya untuk pointer komponen agar alamatnya tidak tertimpa); perbedaan BlueprintCallable (punya pin eksekusi) dengan BlueprintPure (tanpa pin eksekusi).</p>
  <h4>Definisi &amp; notasi</h4><p>Makro UPROPERTY dan UFUNCTION mendaftarkan anggota kelas C++ ke sistem refleksi Unreal Engine sehingga dapat diedit di panel Details, dipanggil dari Blueprint, serta dilacak oleh Garbage Collector (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekspos aman: (1) tandai pointer komponen dengan VisibleAnywhere dan BlueprintReadOnly, (2) tandai parameter desain angka dengan EditDefaultsOnly atau EditAnywhere dalam Category rapi, (3) pakai meta AllowPrivateAccess bila variabel berada di blok private.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Movement) di atas variabel float KecepatanGerak = 600.0f langsung menampilkan kotak angka tersebut di Details panel Blueprint turunan dengan kategori Movement yang teratur. Latihan: tentukan pasangan penanda UPROPERTY yang paling tepat untuk sebuah pointer UStaticMeshComponent.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan kustomisasi Slate DetailCustomization di Editor.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak agar sinergi C++ dan Blueprint di Bab 4 bekerja mulus.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan pointer UObject mentah tanpa makro UPROPERTY sehingga objek dapat dihapus sepihak oleh Garbage Collector saat masih dipakai.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Memori: Garbage Collection dan Smart Pointer</h3></summary>
  <p><strong>Catatan:</strong> Menjaga aplikasi tetap bebas kebocoran memori dan crash pointer menggantung (dangling pointer) selama sesi bermain panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan objek terkelola UObject (TObjectPtr dan TWeakObjectPtr) dari struct C++ biasa (TSharedPtr dan TUniquePtr).</p>
  <h4>Poin bahasan</h4><p>Kelebihan TObjectPtr di UE5 dibanding raw pointer di dalam UPROPERTY; kegunaan TWeakObjectPtr untuk menyimpan rujukan sementara tanpa menahan objek tetap hidup di RAM; kapan memakai smart pointer non-UObject.</p>
  <h4>Definisi &amp; notasi</h4><p>Garbage Collector (GC) Unreal Engine secara berkala melacak seluruh referensi UObject yang diberi tanda UPROPERTY dan membebaskan objek yang sudah tidak terjangkau guna mencegah kebocoran memori (Gregory, 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keamanan memori UE5: (1) selalu gunakan TObjectPtr untuk field anggota UPROPERTY pada kelas UObject/AActor, (2) gunakan TWeakObjectPtr untuk cache target musuh yang bisa hancur sewaktu-waktu, (3) selalu periksa IsValid(Ptr) sebelum memanggil metode pada objek target.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat musuh sedang mengejar sebuah kotak kayu yang kemudian meledak, menyimpan kotak tersebut di TWeakObjectPtr memungkinkan skrip mendeteksi target tidak lagi valid secara aman tanpa menahan sisa memori kotak tersebut. Latihan: jelaskan perbedaan kapan memakai TObjectPtr dibanding TWeakObjectPtr.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengalokasi memori arena kustom tingkat mesin inti.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin keamanan memori C++ modern Stroustrup (2022) di dalam ekosistem UE5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi standar C++ delete secara manual pada objek AActor alih-alih memanggil metode Destroy().</p>
  </details>
  <details>
  <summary><h3>D. Kontainer UE5: TArray, TSet, TMap, FString, FName, dan FText</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe data teks dan koleksi resmi Unreal Engine yang cepat serta ramah alokasi memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi FName (ID ringan), FString (manipulasi teks), dan FText (lokalisasi UI) beserta operasi TArray dan TMap.</p>
  <h4>Poin bahasan</h4><p>Mengapa UE5 menyediakan pustaka kontainer sendiri di atas STL; keunggulan kecepatan perbandingan FName; kewajiban memakai FText untuk seluruh tulisan antarmuka yang akan diterjemahkan ke berbagai bahasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ekosistem UE5, FName adalah pengenal berbasis tabel hash cepat tidak peka huruf besar-kecil, FString adalah string dinamis untuk pemrosesan logika, dan FText dirancang khusus untuk tampilan antarmuka yang mendukung lokalisasi (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan cepat: (1) gunakan FName untuk nama soket tulang karakter atau kunci tabel, (2) gunakan FString untuk log diagnostik dan penyusunan jalur berkas, (3) gunakan FText untuk judul tombol, dialog, dan pesan HUD.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika menampilkan nama misi pada layar pemain, mendeklarasikan variabel sebagai FText memungkinkan sistem Localization Dashboard UE5 langsung menggantinya dari Bahasa Indonesia ke Bahasa Inggris tanpa menyentuh ulang kode C++. Latihan: cocokkan FName, FString, dan FText ke 3 skenario nyata dalam satu gim aksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan tabel lokalisasi lintas puluhan bahasa secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pengelolaan data teks yang langsung dipakai pada widget UMG di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai FString untuk ratusan ribu kunci perbandingan per detik atau menulis teks UI langsung di dalam FString tanpa FText.</p>
  </details>
  <details>
  <summary><h3>E. Build Tool, Live Coding, dan Kompilasi Visual Studio atau Rider</h3></summary>
  <p><strong>Catatan:</strong> Menjaga alur kompilasi kode C++ tetap cepat dan memahami batas aman penggunaan Live Coding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Visual Studio atau JetBrains Rider dengan UE5 serta mengenali kapan wajib melakukan Full Rebuild setelah mengubah header.</p>
  <h4>Poin bahasan</h4><p>Peran Unreal Build Tool (UBT) dan file Build.cs untuk menambah modul seperti EnhancedInput atau AIModule; fungsi Live Coding (Ctrl+Alt+F11) untuk perubahan isi fungsi .cpp; batas Live Coding saat mengubah struktur UPROPERTY di file .h.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Build Tool (UBT) membaca berkas NamaProyek.Build.cs untuk menautkan ketergantungan modul mesin saat mengompilasi kode sumber C++ menjadi pustaka dinamis game (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja kompilasi aman: (1) gunakan Live Coding hanya untuk perbaikan isi logika di dalam berkas .cpp, (2) bila menambah variabel UPROPERTY atau mengubah konstruktor di file .h, tutup Editor lalu kompilasi penuh dari IDE, (3) pastikan nama modul baru sudah terdaftar di PublicDependencyModuleNames.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah modul EnhancedInput ke daftar PublicDependencyModuleNames pada berkas Build.cs lalu melakukan Regenerate Project Files langsung menghilangkan galat tautan saat menulis input karakter di C++. Latihan: jelaskan perbedaan kapan aman memakai Live Coding dibanding menutup Editor untuk compile penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan plugin mesin lintas platform atau distribusi biner C++ pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi C++ UE5 sebelum menggabungkannya dengan Blueprint pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Terus menekan Live Coding setelah mengubah tata letak struct atau konstruktor di header hingga aset Blueprint menjadi korup sementara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bab 4: Sinergi Blueprint dan C++ dalam Alur Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan arsitektur hibrida yang menjadi kekuatan utama UE5: menempatkan fondasi sistem dan kinerja di C++ serta iterasi visual dan konten cepat di Blueprint.</p>
  <details>
  <summary><h3>A. Matriks Keputusan: Kapan Menulis C++ vs Blueprint</h3></summary>
  <p><strong>Catatan:</strong> Membantu tim mengambil keputusan teknis rasional tanpa terjebak fanatisme murni Blueprint atau murni C++.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan jenis fitur seperti perulangan berat, subsistem data, dan jaringan ke C++ sementara tata letak dan efek ke Blueprint.</p>
  <h4>Poin bahasan</h4><p>Kelebihan C++ (eksekusi lebih cepat, ramah git diff, kontrol memori, akses API mesin penuh); kelebihan Blueprint (iterasi visual cepat, ramah desainer/seniman, pengikatan aset mesh dan audio mudah); contoh arsitektur hibrida studio AAA.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola produksi standar industri di UE5 memadukan kelas induk C++ (menyimpan kontrak API, kalkulasi berat, dan replikasi) dengan kelas turunan Blueprint (mengisi aset mesh, partikel, audio, dan variasi parameter desainer) (Li, 2023; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemisahan tugas: (1) tulis logika matematika berat, AI inti, dan manajemen jaringan di C++, (2) ekspos titik ekstensi event dan parameter konfigurasi lewat makro refleksi, (3) biarkan desainer membuat variasi musuh atau pintu sebagai Blueprint anak tanpa menyentuh IDE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem senjata, C++ menangani raycast balistik, jeda tembak, dan sinkronisasi server, sementara BP_Rifle dan BP_Shotgun cukup mewarisi kelas dasar tersebut untuk memasang model 3D, bunyi letusan, serta partikel percikan yang berbeda. Latihan: klasifikasikan 4 fitur gim ke kolom C++, Blueprint, atau Hibrida beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proyek tanpa tim multidisiplin yang hanya dikerjakan secara statis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan Blueprint Bab 2 dan C++ Bab 3 menjadi pola kerja produksi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan ratusan aset mesh menggunakan ConstructorHelpers hard-coded path string di C++ yang langsung putus saat desainer merapikan folder.</p>
  </details>
  <details>
  <summary><h3>B. BlueprintImplementableEvent dan BlueprintNativeEvent</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kendali kreatif kepada desainer Blueprint untuk bereaksi terhadap kejadian penting yang dipicu dari C++.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeklarasikan event kustom di header C++ dan mengimplementasikannya baik opsional di C++ maupun ditimpa di Blueprint.</p>
  <h4>Poin bahasan</h4><p>Perbedaan BlueprintImplementableEvent (badan fungsi hanya ada di Blueprint) dibanding BlueprintNativeEvent (memiliki implementasi bawaan _Implementation di C++ yang bisa ditimpa atau diperluas lewat panggilan Parent di Blueprint).</p>
  <h4>Definisi &amp; notasi</h4><p>BlueprintNativeEvent memungkinkan kelas C++ menyediakan perilaku standar yang aman sekaligus memberi ruang bagi Blueprint turunan untuk menimpa atau menambah efek audio-visual khusus (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah implementasi bersih: (1) tulis deklarasi UFUNCTION(BlueprintNativeEvent) pada berkas header, (2) sediakan definisi NamaFungsi_Implementation di berkas .cpp, (3) panggil NamaFungsi() dari C++ saat kejadian berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sebuah peti harta dibuka, fungsi C++ memastikan inventaris bertambah tepat satu kali lalu memicu OnChestOpened agar Blueprint anak bebas menyalakan animasi tutup peti, bunyi sorak, dan partikel kilau emas. Latihan: jelaskan kapan memilih BlueprintNativeEvent dibanding BlueprintImplementableEvent.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan makro delegasi dinamis multi-parameter yang kompleks.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemisahan data dan efek visual pada arsitektur aktor Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan akhiran _Implementation di berkas .cpp saat mendeklarasikan BlueprintNativeEvent sehingga muncul galat linker.</p>
  </details>
  <details>
  <summary><h3>C. Data Asset, Data Table, dan Konfigurasi Berbasis Data</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan ratusan angka statistik item, musuh, atau spesifikasi furnitur dari kode sumber maupun Blueprint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang UDataAsset dan FTableRowBase (Data Table) agar desainer dapat memperbarui data dari berkas CSV atau JSON.</p>
  <h4>Poin bahasan</h4><p>Kelebihan UPrimaryDataAsset untuk pengelolaan aset asinkron dan metadata item; fungsi Data Table berbasis struct FTableRowBase untuk mengimpor lembar data keseimbangan numerik langsung ke Unreal Engine.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Asset dan Data Table memungkinkan perancangan gim berbasis data (data-driven design) sehingga perubahan statistik ratusan item tidak memerlukan kompilasi ulang kode C++ maupun penyuntingan Blueprint satu per satu (Gregory, 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kerja data-driven: (1) buat struct FWeaponStats yang mewarisi FTableRowBase di C++ atau Blueprint, (2) susun data keseimbangan di lembar kerja lalu ekspor sebagai CSV, (3) impor ke Content Browser menjadi aset Data Table dan baca memakai nama baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katalog visualisasi arsitektur menyimpan 80 varian material lantai lengkap dengan nama, kode harga, dan referensi tekstur dalam satu Data Asset. Tim pemasaran cukup menambah baris baru tanpa pernah menyunting graf antarmuka. Latihan: rancang 5 kolom struct FTableRowBase untuk data musuh gim aksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem basis data server daring eksternal seperti PostgreSQL.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan numerik gim yang dirancang terpisah pada Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan ratusan nilai statistik item secara keras ke dalam percabangan switch-case di dalam skrip C++.</p>
  </details>
  <details>
  <summary><h3>D. Delegate, Multicast Delegate, dan Dynamic Delegate</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan subsistem C++ dengan berbagai objek pendengar di Blueprint maupun widget UI secara longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeklarasikan DECLARE_DYNAMIC_MULTICAST_DELEGATE agar Blueprint dapat berlangganan event C++ secara langsung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Single Delegate (1 pendengar) dibanding Multicast (banyak pendengar); alasan UMG dan Blueprint membutuhkan penanda DYNAMIC serta UPROPERTY(BlueprintAssignable); pentingnya melepas langganan (Remove) saat objek hancur.</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic Multicast Delegate adalah mekanisme sinyal terkelola refleksi UE5 yang memungkinkan kelas C++ menyiarkan perubahan status ke banyak pendengar Blueprint maupun C++ sekaligus (Epic Games, 2024; Gamma et al., 1994).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemakaian aman: (1) deklarasikan tipe delegate dengan parameter jelas (misalnya HPBaru dan HPMax), (2) pasang UPROPERTY(BlueprintAssignable) pada kelas C++, (3) panggil Broadcast() saat nilai berubah, (4) ikat widget HUD memakai node Bind Event.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika karakter menerima kerusakan di C++, delegate OnHealthChanged menyiarkan persentase nyawa terbaru. Bilah nyawa UMG, efek layar merah, dan musik tegang merespons otomatis tanpa saling mengenal. Latihan: sebutkan perbedaan antara DECLARE_MULTICAST_DELEGATE dan DECLARE_DYNAMIC_MULTICAST_DELEGATE.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman event asynchronous lintas thread worker CPU.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pola Observer Blueprint Event Dispatcher pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi Broadcast setiap bingkai padahal nilai skor atau nyawa tidak mengalami perubahan sama sekali.</p>
  </details>
  <details>
  <summary><h3>E. Gameplay Tags dan Subsystems sebagai Pengganti Singleton</h3></summary>
  <p><strong>Catatan:</strong> Mengganti perbandingan string rawan salah ketik dengan tag hierarkis serta mengelola layanan global secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan FGameplayTag untuk klasifikasi status dan memanfaatkan UGameInstanceSubsystem atau UWorldSubsystem.</p>
  <h4>Poin bahasan</h4><p>Mengapa tag hierarkis seperti Status.Debuff.Burn lebih aman dan terorganisir dibanding string bebas; keunggulan Subsystem bawaan UE5 yang otomatis tercipta dan dihancurkan mengikuti siklus hidup GameInstance atau World.</p>
  <h4>Definisi &amp; notasi</h4><p>Subsystem di UE5 adalah layanan tunggal terkelola otomatis yang melekat pada siklus hidup GameInstance, World, atau LocalPlayer sehingga menggantikan kebutuhan pola Singleton manual yang rawan bocor (Epic Games, 2024; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah adopsi rapi: (1) aktifkan kategori Gameplay Tags pada Project Settings, (2) daftarkan hierarki tag untuk kemampuan atau status objek, (3) letakkan pengelola audio, penyimpanan, atau papan skor pada turunan UGameInstanceSubsystem.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim RPG, memeriksa apakah karakter kebal terhadap seluruh kelompok serangan api cukup dilakukan dengan satu pencocokan induk Status.Element.Fire tanpa menulis daftar string panjang yang rentan salah ketik. Latihan: pilih jenis Subsystem tepat untuk menyimpan progres pengaturan pemain lintas pergantian level.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem lengkap Gameplay Ability System (GAS) untuk gim MOBA berskala masif.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pola arsitektur perangkat lunak bersih sebelum memasuki Gameplay Framework Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data sementara level lama di dalam objek global statis C++ hingga merusak level berikutnya saat dimuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Bab 5: Gameplay Framework: GameMode, Pawn, Character, dan Controller</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kerangka kerja inti permainan milik Unreal Engine yang memisahkan aturan pertandingan, otak pengendali, tubuh karakter, serta status pemain.</p>
  <details>
  <summary><h3>A. GameMode, GameState, dan Siklus Aturan Pertandingan</h3></summary>
  <p><strong>Catatan:</strong> Mengatur di mana aturan menang-kalah, titik muncul pemain, dan data papan skor pertandingan harus disimpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran GameModeBase (hanya ada di server) dengan GameStateBase (direplikasi ke seluruh pemain).</p>
  <h4>Poin bahasan</h4><p>Daftar kelas default pada GameMode (Default Pawn, Player Controller, HUD, Player State); alasan GameMode tidak pernah ada di klien multiplayer; isi data tepat untuk GameState seperti timer sisa pertandingan dan jumlah musuh tersisa.</p>
  <h4>Definisi &amp; notasi</h4><p>GameMode mendefinisikan aturan dasar sebuah level termasuk kelas karakter awal dan kondisi kemenangan, sementara GameState menyimpan status global pertandingan yang dibagikan kepada seluruh klien (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi: (1) buat turunan BP_MyGameMode untuk tiap tipe permainan, (2) tentukan Default Pawn Class dan Player Controller Class di Details, (3) override GameMode per level lewat tab World Settings bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim balapan, aturan jumlah putaran dan lokasi spawn mobil diatur di GameMode. Sementara sisa waktu balap dan urutan posisi pembalap disimpan di GameState agar semua layar pemain membaca data seragam. Latihan: jelaskan mengapa klien multiplayer tidak boleh mencoba memanggil Get Game Mode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan arsitektur matchmaking server cloud eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung seluruh alur permainan dan persiapan jaringan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh variabel skor pemain dan kondisi layar UI langsung di dalam GameMode sehingga hancur saat dimainkan secara daring.</p>
  </details>
  <details>
  <summary><h3>B. Pawn versus Character dan Komponen CharacterMovement</h3></summary>
  <p><strong>Catatan:</strong> Memilih kelas dasar tepat untuk kendaraan/drone dibanding karakter manusia yang berjalan, melompat, dan memanjat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan CapsuleComponent dan UCharacterMovementComponent bawaan pada kelas ACharacter.</p>
  <h4>Poin bahasan</h4><p>Kapan memakai Pawn polos (pesawat, bola, kamera arsitektur) dibanding Character (sudah membawa kapsul kolisi, SkeletalMesh, dan komponen pergerakan manusia canggih dengan prediksi jaringan bawaan).</p>
  <h4>Definisi &amp; notasi</h4><p>ACharacter adalah subkelas khusus dari APawn yang dilengkapi komponen kapsul kolisi, SkeletalMeshComponent, serta CharacterMovementComponent untuk pergerakan bipedal lengkap dengan lompat, jongkok, dan replikasi multiplayer (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan gerakan karakter: (1) atur MaxWalkSpeed (misalnya 600 cm/s) dan JumpZVelocity di CharacterMovementComponent, (2) aktifkan Orient Rotation to Movement untuk gaya kamera orang ketiga, (3) sesuaikan ukuran Capsule Half Height mengikuti model karakter.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam visualisasi arsitektur interaktif, penjelajah berjalan memakai turunan Character sederhana dengan tinggi mata 165 cm, tetapi mode kamera bebas menggunakan Pawn terbang ringan agar dapat menembus dinding dengan mudah. Latihan: sebutkan 3 fitur bawaan CharacterMovementComponent yang tidak dimiliki Pawn polos.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika kendaraan roda Chaos Vehicles secara khusus.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan Enhanced Input Bab 6 dan Animation Blueprint Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai kelas Character lengkap dengan gravitasi dan jaringan untuk sekadar objek kotak dekoratif atau peluru.</p>
  </details>
  <details>
  <summary><h3>C. PlayerController, AIController, dan Proses Possess</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pikiran yang mengambil keputusan dari tubuh fisik yang menerima input di dalam dunia gim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan perpindahan kendali pemain dari karakter ke kendaraan melalui mekanisme Possess dan UnPossess.</p>
  <h4>Poin bahasan</h4><p>Peran PlayerController sebagai perantara permanen antara manusia (input/HUD/mouse) dan Pawn sementara; perbedaan PlayerController dengan AIController pada NPC; kegunaan siklus hidup OnPossess.</p>
  <h4>Definisi &amp; notasi</h4><p>Controller adalah Actor non-fisik yang mengendalikan (possess) sebuah Pawn atau Character; satu PlayerController mewakili satu pemain manusia sementara AIController mewakili agen kecerdasan buatan (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tukar kendaraan mulus: (1) simpan referensi karakter asal, (2) panggil PlayerController-&gt;Possess(TargetKendaraan), (3) perbarui konteks Enhanced Input ke kendali mengemudi, (4) saat turun, kembalikan Possess ke karakter.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain menaiki perahu, karakter tidak dihancurkan melainkan disembunyikan dan didudukkan sementara PlayerController langsung mengendalikan Pawn perahu. Input WASD seketika berubah menjadi kemudi air. Latihan: jelaskan mengapa variabel UI skor lebih aman dipantau dari PlayerController/PlayerState dibanding Pawn yang sering mati dan respawn.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perilaku pohon keputusan AI (dibahas penuh di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemisahan input Bab 6 dan perilaku NPC AI Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghapus Pawn karakter beserta seluruh data skor pemain ketika karakter mati lalu bingung karena skor kembali menjadi nol.</p>
  </details>
  <details>
  <summary><h3>D. PlayerState, GameInstance, dan Penyimpanan Lintas Level</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan data seperti pengaturan volume, skor tim, dan progres kampanye saat berpindah peta (map).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan siklus hidup GameInstance (sepanjang aplikasi berjalan), PlayerState (satu level/pertandingan), dan USaveGame.</p>
  <h4>Poin bahasan</h4><p>Apa saja yang otomatis terhapus saat memanggil OpenLevel; cara menyimpan statistik pemain per sesi pertandingan di PlayerState; pemanfaatan kelas USaveGame dan UGameplayStatics::SaveGameToSlot untuk penyimpanan permanen ke disk.</p>
  <h4>Definisi &amp; notasi</h4><p>UGameInstance adalah objek tunggal yang bertahan sejak aplikasi diluncurkan hingga ditutup melintasi seluruh transisi level, sedangkan USaveGame memformat data permanen yang diserialisasi ke berkas .sav lokal (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan penyimpanan progres aman: (1) buat kelas turunan USaveGame berisi variabel slot seperti LevelTerbuka dan PengaturanSuara, (2) buat instance baru lewat CreateSaveGameObject, (3) isi data terbaru lalu panggil SaveGameToSlot ke nama slot tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain menamatkan Babak 1 lalu memanggil OpenLevel menuju Babak 2, seluruh Actor di Babak 1 hancur. Namun preferensi bahasa dan koin sementara yang disimpan di GameInstance tetap utuh tanpa harus dimuat ulang dari disk. Latihan: petakan 4 jenis data (HP saat ini, skor membunuh di match, volume master, checkpoint terakhir) ke wadah yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas enkripsi penyimpanan cloud atau sinkronisasi antar-platform.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketahanan arsitektur sebelum masuk ke mekanika kontrol Enhanced Input Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan progres kampanye permanen hanya di GameInstance tanpa pernah menulisnya ke USaveGame sehingga seluruh progres hilang saat gim ditutup.</p>
  </details>
  <details>
  <summary><h3>E. SpringArm, Kamera Orang Pertama vs Ketiga, dan Collision Probe</h3></summary>
  <p><strong>Catatan:</strong> Merancang kamera yang responsif, nyaman dilihat, dan tidak menembus dinding ruangan sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi USpringArmComponent dengan Camera Lag, Socket Offset, dan Do Collision Test untuk kontrol sudut pandang.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kamera First Person (menempel di mata/kepala karakter) dibanding Third Person (digantung pada SpringArm); fungsi TargetArmLength dan ProbeSize agar kamera otomatis memendek saat punggung karakter menyentuh tembok.</p>
  <h4>Definisi &amp; notasi</h4><p>SpringArmComponent menjaga jarak ideal kamera dari karakter sekaligus melakukan pengecekan kolisi otomatis (collision probe) agar pandangan pemain tidak pernah terhalang dinding level (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan kamera orang ketiga: (1) pasang SpringArmComponent di kapsul karakter dengan TargetArmLength 350 UU, (2) aktifkan Use Pawn Control Rotation agar mouse memutar sudut pandang, (3) aktifkan Camera Lag secukupnya untuk kelembutan gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Di lorong kastil selebar 180 UU, SpringArm dengan Do Collision Test aktif otomatis menarik kamera mendekat ke bahu karakter sehingga kamera tidak pernah menembus keluar dinding menampakkan ruang kosong hitam. Latihan: sebutkan 2 parameter SpringArm yang membedakan kamera bahu (over-the-shoulder) dari kamera tengah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan lensa sinematik Sequencer atau Depth of Field film.</p>
  <h4>Keterkaitan</h4><p>Mendukung kenyamanan sudut pandang pada gim aksi maupun walkthrough arsitektur Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mematikan Do Collision Test pada SpringArm di ruangan tertutup sehingga pemain melihat bagian belakang tembok kosong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Bab 6: Enhanced Input System: Action, Context, Modifier, dan Trigger</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem masukan resmi UE5 (Enhanced Input) yang menggantikan sistem lama UE4 untuk menangani aksi kompleks, tombol ganda, dan pemetaan ulang kontrol.</p>
  <details>
  <summary><h3>A. Arsitektur Enhanced Input: Empat Pilar Utama</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemisahan bersih antara maksud tindakan pemain dan tombol fisik keyboard atau gamepad.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi Input Action, Input Mapping Context, Input Modifier, dan Input Trigger dalam satu alur data.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Enhanced Input dibanding sistem Action/Axis legacy UE4; dukungan bawaan untuk penggantian tombol saat runtime; empat tipe nilai Input Action yaitu Digital (bool), Axis1D (float), Axis2D (FVector2D), dan Axis3D (FVector).</p>
  <h4>Definisi &amp; notasi</h4><p>Enhanced Input System UE5 memproses masukan pemain melalui empat konsep inti yaitu Input Actions, Input Mapping Contexts, Input Modifiers, dan Input Triggers yang dapat ditambah atau dihapus saat runtime (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur persiapan: (1) buat aset Input Action IA_Move bertipe Axis2D dan IA_Jump bertipe Digital (bool), (2) buat aset Input Mapping Context IMC_Default, (3) daftarkan IMC_Default ke EnhancedInputLocalPlayerSubsystem di BeginPlay PlayerController.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tombol loncat, IA_Jump hanya menggambarkan niat melompat. IMC_Default dapat memetakan tombol Space pada keyboard sekaligus tombol bawah pada gamepad ke IA_Jump yang sama tanpa menulis logika ganda. Latihan: tentukan tipe nilai Input Action tepat untuk aksi menembak, menggerakkan kamera, dan menggeser throttle gas mobil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas plugin driver perangkat keras kemudi atau stik penerbangan khusus.</p>
  <h4>Keterkaitan</h4><p>Menggantikan input lama UE4 dan terhubung langsung ke PlayerController Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mendaftarkan Input Mapping Context ke EnhancedInputLocalPlayerSubsystem sehingga seluruh tombol tidak merespons di Play Mode.</p>
  </details>
  <details>
  <summary><h3>B. Input Modifier: Swizzle, Negate, Dead Zone, dan Normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah nilai mentah tombol keyboard dan stik analog agar seragam sebelum dibaca logika pergerakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan modifier Swizzle Input Axis Values, Negate, dan Dead Zone untuk membentuk vektor 2D mulus.</p>
  <h4>Poin bahasan</h4><p>Alasan tombol W/S memerlukan Swizzle agar bergeser dari sumbu X menjadi sumbu Y pada Axis2D; penggunaan Negate untuk arah kiri (A) dan mundur (S); pengaturan Dead Zone agar stik analog usang tidak bergerak sendiri (stick drift).</p>
  <h4>Definisi &amp; notasi</h4><p>Input Modifier memanipulasi nilai mentah yang dibaca dari perangkat input sebelum dikirim ke Trigger maupun kode permainan, sehingga empat tombol 1D dapat digabung menjadi satu vektor 2D (Epic Games, 2024; Lengyel, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan normalisasi arah diagonal: saat W dan D ditekan bersamaan, vektor mentah (1, 1) memiliki magnitudo 1,4142. Jika langsung dikalikan kecepatan 600 cm/s, karakter berlari melenceng pada 848,53 cm/s. Setelah dinormalisasi menjadi (0,7071, 0,7071), setiap komponen bernilai 424,26 cm/s sehingga laju tetap akurat 600 cm/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang modifier Swizzle Input Axis Values pada tombol W dan pasangan Swizzle plus Negate pada tombol S mengubah pasangan tombol 1D menjadi gerak maju-mundur presisi di sumbu Y. Latihan: hitung panjang vektor hasil normalisasi bila pemain menekan tombol A dan S bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva akselerasi aim-assist konsol tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menerapkan matematika normalisasi vektor Lengyel (2011) secara langsung dalam pemetaan kontrol UE5.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan modifier Negate sebelum Swizzle pada urutan yang keliru atau lupa menormalisasi gerak diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Input Trigger: Pressed, Hold, Tap, dan Chorded Action</h3></summary>
  <p><strong>Catatan:</strong> Membedakan respon klik cepat, menahan tombol untuk mengisi daya serangan, serta kombinasi tombol pintas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi tiga kategori trigger yaitu Explicit, Implicit, dan Blocker beserta status eksekusi None, Ongoing, dan Triggered.</p>
  <h4>Poin bahasan</h4><p>Perbedaan perilaku Trigger default (terus terpanggil tiap bingkai selama tombol ditekan); kegunaan Hold Trigger (misalnya menahan tombol E 1,2 detik untuk membuka brankas); pemakaian Chorded Action (Shift + Klik untuk serangan khusus).</p>
  <h4>Definisi &amp; notasi</h4><p>Input Trigger menentukan syarat waktu atau kombinasi apakah suatu Input Action berubah status menjadi None, Ongoing, atau Triggered melalui aturan Explicit, Implicit, dan Blocker (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan konfigurasi interaksi tahan: (1) tambahkan trigger Hold pada tombol E di dalam IMC, (2) atur Hold Time Threshold ke 1,2 detik, (3) hubungkan pin Ongoing untuk mengisi bilah progres UI dan pin Triggered untuk mengeksekusi aksi buka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tombol interaksi serbaguna, mengetuk E memicu pengambilan item cepat (Tap Trigger), sedangkan menahan E selama 1 detik memicu penghancuran item (Hold Trigger) tanpa membingungkan pemain dengan terlalu banyak tombol. Latihan: sebutkan perbedaan aturan Explicit dan Blocker pada Input Trigger.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan makro otomatis pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rasa responsif kontrol permainan yang dirujuk dari buku desain Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengikat suara tembakan tunggal ke pin Triggered tanpa memasang Pressed Trigger sehingga tembakan berbunyi berulang tiap bingkai.</p>
  </details>
  <details>
  <summary><h3>D. Pergantian Mapping Context Dinamis dan Prioritas</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan fungsi tombol secara mulus saat pemain beralih dari berjalan ke mengemudi, berenang, atau membuka menu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambah dan menghapus Input Mapping Context memakai nilai prioritas agar tombol yang tumpang tindih tidak bentrok.</p>
  <h4>Poin bahasan</h4><p>Contoh penggunaan tombol Ctrl untuk merunduk saat berjalan tetapi menyelam saat berenang; pengaturan Priority numerik lebih tinggi untuk konteks menu jeda agar menekan Esc atau klik tidak ikut menembakkan senjata di belakang layar.</p>
  <h4>Definisi &amp; notasi</h4><p>EnhancedInputLocalPlayerSubsystem mendukung penumpukan beberapa Input Mapping Context sekaligus berdasarkan nilai prioritas integer, sehingga konteks teratas dapat mengambil alih pemetaan tombol secara sementara (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi mode aman: (1) jaga IMC_OnFoot pada prioritas 0, (2) saat pemain membuka menu inventaris, tambahkan IMC_Menu pada prioritas 10 yang memblokir input aksi gerak, (3) hapus IMC_Menu begitu layar inventaris ditutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pengalaman visualisasi arsitektur, pengguna menekan tombol M untuk berpindah antara IMC_Walkthrough (berjalan) dan IMC_Orbit (memutar kamera dari luar gedung) tanpa perlu membangun dua scene terpisah. Latihan: tentukan nilai prioritas bagi IMC_Gameplay, IMC_Vehicle, dan IMC_PauseMenu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi UI pengaturan tombol lengkap (dibahas pada Subbab 6.E dan Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem input Bab 6 dengan mekanisme Possess kendaraan Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus konteks mode kendaraan saat pemain keluar sehingga tombol maju tetap mengendalikan perahu kosong di belakang.</p>
  </details>
  <details>
  <summary><h3>E. Binding di C++ dan Persiapan Player Mappable Key</h3></summary>
  <p><strong>Catatan:</strong> Mengikat Input Action secara langsung di C++ dengan kinerja tinggi sekaligus membuka dukungan kustomisasi tombol pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan CastChecked ke UEnhancedInputComponent pada metode SetupPlayerInputComponent beserta metadata pemetaan ulang.</p>
  <h4>Poin bahasan</h4><p>Cara kerja metode BindAction dengan ETriggerEvent::Triggered dan ETriggerEvent::Completed; perbedaan metode pengikatan C++ dibanding Blueprint; metadata User Settings untuk layar Keybinding di menu opsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada C++, komponen UEnhancedInputComponent mengikat aset UInputAction ke fungsi anggota kelas karakter melalui panggilan BindAction dengan memilih jenis ETriggerEvent secara eksplisit (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengikatan C++: (1) sertakan modul EnhancedInput di berkas Build.cs, (2) ekspos properti UInputAction dan UInputMappingContext memakai UPROPERTY, (3) dalam SetupPlayerInputComponent ikat IA_Move ke fungsi Move(const FInputActionValue&amp; Value).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tombol aksi gerak dipanggil di C++, nilai FVector2D diambil lewat Value.Get&lt;FVector2D&gt;(), lalu diteruskan ke AddMovementInput mengikuti arah kamera pemain. Latihan: tuliskan 3 argumen utama yang dibutuhkan saat memanggil fungsi BindAction.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpanan tata letak kontrol ke layanan cloud lintas perangkat.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan sistem kendali sebelum memasuki konstruksi ruang level di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi BindAxis legacy UE4 pada proyek UE5 yang sudah beralih penuh ke Enhanced Input.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bab 7: Desain Level, World Partition, dan Aliran Spasial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik merancang peta kecil maupun dunia terbuka skala luas menggunakan World Partition, Data Layers, serta prinsip blockout ruang yang terukur.</p>
  <details>
  <summary><h3>A. Blockout (Greyboxing), Modeling Tools, dan Proporsi</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi tata letak, jarak tempuh, dan keterbacaan jalur sebelum menghabiskan waktu membuat model 3D rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Modeling Mode bawaan UE5 untuk merakit koridor, tangga, dan ruang pertempuran berskala sentimeter akurat.</p>
  <h4>Poin bahasan</h4><p>Mengapa tahapan blockout memakai kubus sederhana jauh lebih murah untuk dirombak dibanding aset akhir; pemakaian Modeling Mode UE5 (Cube Grid, Boolean, UV) sebagai pengganti BSP brush lama; uji jalan cepat bersama kapsul karakter.</p>
  <h4>Definisi &amp; notasi</h4><p>Blockout atau greyboxing adalah tahap perancangan geometri dasar level memakai bentuk primitif berdimensi asli guna memverifikasi alur permainan, skala, dan garis pandang sebelum produksi seni akhir (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur blockout rapi: (1) pasang karakter acuan standar setinggi 176 cm di pintu masuk, (2) bentuk ruangan memakai Cube Grid dengan kelipatan grid 50 atau 100 UU, (3) jalankan Play In Editor berulang kali untuk memastikan tidak ada sudut macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain museum virtual, uji jalan greybox langsung memperlihatkan bahwa lorong selebar 160 UU terasa terlalu sempit ketika dua pengunjung virtual berpapasan. Pelebaran ke 300 UU selesai dalam 2 menit sebelum satu pun tekstur marmer dipasang. Latihan: tentukan lebar koridor dan tinggi pintu nyaman untuk karakter 176 cm dalam satuan UU.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan karakter organik atau sculpting detail tinggi di ZBrush.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prinsip skala sentimeter Bab 1.B ke dalam bentuk level nyata.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan puluhan aset detail tinggi sebelum tata letak dan tempo pergerakan diuji terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Landscape System, Heightmap, dan Foliage Tool</h3></summary>
  <p><strong>Catatan:</strong> Membentuk bentang alam bukit, lembah, serta ribuan pepohonan dan rumput secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur resolusi Landscape, mencampur lapisan material tanah (Layer Blend), dan menanam pohon memakai Foliage Instancing.</p>
  <h4>Poin bahasan</h4><p>Mengapa pohon dalam Foliage Tool jauh lebih hemat dibanding menyeret ratusan Static Mesh satu per satu (memakai Hierarchical Instanced Static Mesh); parameter Cull Distance dan skala acak alami; penggunaan Landscape Spline untuk jalan setapak.</p>
  <h4>Definisi &amp; notasi</h4><p>Landscape dan Foliage Tool UE5 mengelola medan terrain berbasis heightmap serta pengelompokan instansi vegetasi secara otomatis agar ribuan objek alam tetap efisien saat dirender (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penataan alam optimal: (1) buat ukuran Landscape sesuai kebutuhan peta agar tidak membuang memori, (2) atur rotasi Z acak 0 sampai 360 derajat dan skala 0,85 sampai 1,15 di Foliage Tool, (3) tetapkan End Cull Distance bagi rumput kecil agar tidak digambar dari jarak kilometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bukit berisi 5.000 rumpun rumput kecil yang diberi End Cull Distance 4.000 UU (40 meter) tetap terlihat rimbun di dekat kaki pemain sambil menghemat ribuan beban gambar jauh di cakrawala. Latihan: sebutkan 2 alasan mengapa Foliage Instancing lebih efisien dibanding menaruh pohon manual satu-satu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan medan prosedural penuh berbasis perangkat lunak eksternal World Machine.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ruang luar yang selanjutnya dapat dikelola oleh World Partition di Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rumput kecil tergambar tanpa jarak pemangkasan (cull distance) hingga ke ujung horizon.</p>
  </details>
  <details>
  <summary><h3>C. World Partition: Grid Streaming dan Perhitungan Sel</h3></summary>
  <p><strong>Catatan:</strong> Mengelola peta dunia terbuka luas tanpa harus memecah level menjadi puluhan berkas sub-level manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Grid Cell Size, Loading Range, serta memahami tiga status sel yaitu Unloaded, Loaded, dan Activated.</p>
  <h4>Poin bahasan</h4><p>Cara kerja World Partition membagi peta menjadi kisi otomatis dan hanya memuat bagian di sekitar pemain; arti status Unloaded (tidak di RAM), Loaded (di RAM tapi tidak aktif/terlihat), dan Activated (aktif berinteraksi dan berfisika).</p>
  <h4>Definisi &amp; notasi</h4><p>World Partition adalah sistem manajemen dunia terbuka UE5 yang otomatis membagi level ke dalam kisi streaming berdasarkan jarak sumber pemuatan (streaming source) sehingga memori tetap terkendali (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh perhitungan kisi: peta seluas 2.048 m × 2.048 m dengan ukuran sel (Cell Size) 128 m terbagi menjadi 16 × 16 = 256 sel. Dengan Loading Range 256 m, area lingkaran sekitar pemain mencakup kurang lebih pi × (256/128) kuadrat ≈ 12,57 sel aktif (hingga sekitar 16 sel pada kisi kotak pembatas).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk level arena kecil berdiameter 100 meter, mematikan World Partition justru menghindari overhead pemeriksaan sel streaming yang tidak dibutuhkan sesuai catatan dokumentasi resmi Epic Games. Latihan: hitung total jumlah sel kisi pada peta 1.024 m × 1.024 m bila Cell Size diatur ke 128 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan plugin hash grid streaming kustom.</p>
  <h4>Keterkaitan</h4><p>Mendukung penciptaan dunia luas yang membutuhkan Nanite Bab 8 dan Lumen Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan World Partition pada ruangan visualisasi arsitektur kecil tunggal sehingga alur kerja tim justru melambat tanpa manfaat.</p>
  </details>
  <details>
  <summary><h3>D. One File Per Actor (OFPA) dan Kolaborasi Tim Level</h3></summary>
  <p><strong>Catatan:</strong> Memungkinkan banyak desainer dan seniman pencahayaan menyunting wilayah berbeda di peta yang sama tanpa konflik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja penyimpanan satu berkas per objek dan penguncian aman di repositori tim.</p>
  <h4>Poin bahasan</h4><p>Mengapa berkas .umap tunggal besar pada UE4 kerap membuat anggota tim saling menunggu; cara OFPA menyimpan tiap Actor ke berkas kecil terpisah di folder __ExternalActors__; kehati-hatian saat menyunting Actor yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>One File Per Actor (OFPA) menyimpan data setiap Actor di dalam level World Partition sebagai berkas eksternal terpisah agar beberapa anggota tim dapat bekerja simultan dalam satu peta (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kolaborasi aman: (1) bagi tanggung jawab zona wilayah atau gunakan folder Outliner terpisah per orang, (2) hindari memindahkan properti atau lampu milik rekan tanpa koordinasi, (3) selalu jalankan Map Check dan periksa error World Partition sebelum menyimpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam proyek kota besar, desainer misi menempatkan Actor penanda misi di distrik timur sementara seniman lingkungan merapikan lampu jalan di distrik barat pada hari yang sama tanpa menimpa perubahan satu sama lain. Latihan: sebutkan 1 keuntungan utama dan 1 hal yang tetap harus dikoordinasikan tim saat memakai OFPA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi cabang Unreal Game Sync (UGS) korporat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik kerapian proyek dari Subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menyalin-tempel folder Content/Maps tanpa menyertakan folder __ExternalActors__ sehingga isi level hilang saat dibuka di komputer lain.</p>
  </details>
  <details>
  <summary><h3>E. Data Layers dan HLOD untuk Variasi Dunia dan Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan varian waktu (siang/malam) atau fase cerita di lokasi yang sama serta menjaga tampilan cakrawala tetap ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan objek ke Data Layers (Runtime vs Editor) dan mengatur Hierarchical Level of Detail (HLOD) pada World Partition.</p>
  <h4>Poin bahasan</h4><p>Kegunaan Data Layers untuk menampilkan versi festival kota, gedung rusak setelah ledakan, atau skenario renovasi bangunan tanpa menggandakan seluruh peta; fungsi HLOD menggabungkan banyak gedung jauh menjadi satu mesh hemat gambar.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Layers mengatur visibilitas dan status pemuatan sekumpulan Actor sebagai lapisan tematik di ruang yang sama, sementara HLOD menyederhanakan dan menggabungkan geometri sel jauh menjadi proxy ringan (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemakaian: (1) buat Data Layer seperti DL_NightLights dan DL_InteriorOptionA, (2) tugaskan lampu dan furnitur terkait ke lapisan tersebut, (3) aktifkan atau nonaktifkan lapisan lewat Blueprint atau Sequencer, (4) bangun HLOD melalui menu Build.</p>
  <h4>Contoh &amp; latihan</h4><p>Presentasi arsitektur kompleks perumahan memakai satu peta utama dengan dua Data Layer: opsi tata ruang klasik dan opsi modern. Klien cukup menekan satu tombol untuk membandingkan kedua desain secara instan. Latihan: bedakan fungsi Data Layers dibanding sub-level tradisional UE4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kompresi tekstur virtual dunia terbuka tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup manajemen ruang sebelum mendalami geometri Nanite pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membangun ulang HLOD setelah menghapus gedung besar sehingga bayangan gedung lama masih melayang tampak dari kejauhan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Bab 8: Nanite, Geometri Virtualisasi, dan Optimalisasi Aset 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah cara kerja teknologi geometri mikropoligon virtualisasi Nanite di UE5, batasan teknisnya, serta panduan menyiapkan aset 3D yang tajam namun tetap hemat disk dan GPU.</p>
  <details>
  <summary><h3>A. Konsep Virtualized Micropolygon Geometry (Nanite)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana Nanite memungkinkan impor jutaan poligon tanpa harus membuat rantai LOD manual yang melelahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep klaster segitiga, streaming sesuai ukuran piksel layar, serta syarat DirectX 12/Vulkan pada Nanite.</p>
  <h4>Poin bahasan</h4><p>Perbedaan alur rasterisasi tradisional (menarik seluruh mesh dan mengandalkan LOD manual) dibanding Nanite (memecah mesh menjadi klaster dan hanya memproses detail setara ukuran piksel yang terlihat); penghematan besar Draw Call.</p>
  <h4>Definisi &amp; notasi</h4><p>Nanite adalah sistem geometri mikropoligon tervirtualisasi di UE5 yang secara cerdas mengalirkan dan merender hanya detail segitiga yang benar-benar dapat ditangkap mata pada resolusi layar (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fakta dokumentasi resmi UE5: pada demo teknis Lumen in the Land of Nanite, kompresi Nanite lossy terkendali memungkinkan bagian dada patung kehilangan 88% segitiganya tanpa perbedaan visual yang terlihat jelas, dengan efisiensi ruang disk sekitar 20% lebih kecil pada kualitas setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pindaian fotogrametri patung batu 2 juta poligon, mengaktifkan Nanite membuat aset tampil tajam dari jarak dekat sekaligus otomatis disederhanakan ketika berada jauh di latar belakang tanpa penurunan kualitas lompatan LOD (popping). Latihan: sebutkan 2 manfaat utama Nanite bagi seniman lingkungan 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma cluster culling GPU tingkat kode sumber mesin.</p>
  <h4>Keterkaitan</h4><p>Menyokong kebutuhan geometri tinggi pada dunia terbuka Bab 7 dan pencahayaan Lumen Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira Nanite berarti semua mesh boleh dibuat seberat mungkin tanpa memedulikan batas ukuran berkas disk instalasi.</p>
  </details>
  <details>
  <summary><h3>B. Mengaktifkan Nanite dan Memilih Jenis Aset yang Cocok</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui secara tepat aset mana yang diuntungkan oleh Nanite dan aset mana yang harus tetap memakai jalur non-Nanite.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pengaturan Enable Nanite Support pada Static Mesh serta memahami pembatasan fitur material transparan.</p>
  <h4>Poin bahasan</h4><p>Kecocokan utama Nanite untuk benda padat tidak tembus pandang (batu, tembok, gedung, furnitur); keterbatasan awal terhadap material transparan penuh (Translucent), deformasi kompleks, atau kain tipis yang membutuhkan penanganan khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Nanite bekerja paling optimal pada Static Mesh padat (opaque) berjumlah poligon tinggi dan menggunakan mode tampilan Material Complexity untuk memeriksa efisiensi klaster material per ubin 8×8 piksel (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) centang Enable Nanite Support pada aset bangunan dan batuan saat impor atau di Static Mesh Editor, (2) jalankan Tools lalu Nanite Tools untuk mengaudit kesalahan material tidak kompatibel, (3) biarkan kaca jendela dan air memakai Static Mesh non-Nanite.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gedung kantor modern, seluruh kolom beton dan kusen aluminium diaktifkan Nanite, sedangkan lembaran kaca fasad transparan tetap dirender sebagai non-Nanite agar pembiasan cahaya dan transparansi tetap sempurna. Latihan: klasifikasikan 4 aset (patung batu, kaca jendela, air kolam, tiang jembatan) ke jalur Nanite atau non-Nanite.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitur eksperimental Nanite tessellation tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan penyusunan material PBR di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan Nanite pada kaca jendela transparan hingga kaca hilang atau dirender padat tidak tembus pandang.</p>
  </details>
  <details>
  <summary><h3>C. Nanite Auditing Tool dan Mode Visualisasi Diagnostik</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lebih awal masalah kompatibilitas material maupun pembengkakan instruksi shader pada aset Nanite.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca mode tampilan Nanite Overview, Triangles, Clusters, dan Overdraw di Viewport.</p>
  <h4>Poin bahasan</h4><p>Dua kategori audit di Nanite Tools yaitu Errors (fitur tidak didukung seperti material tak kompatibel) dan Optimize (kandidat mesh non-Nanite yang layak diaktifkan); arti peta warna Shader Complexity dari hijau aman ke merah mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Nanite Auditing Tool memeriksa seluruh Static Mesh di dalam proyek guna mengidentifikasi kesalahan kompatibilitas material serta peluang pengaktifan Nanite tambahan sebelum rilis (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit berkala: (1) buka Tools lalu Nanite Tools dan periksa tab Errors terlebih dahulu, (2) ganti mode Viewport ke Lit -&gt; Optimization Viewmodes -&gt; Shader Complexity, (3) periksa area berwarna merah atau putih untuk disederhanakan materialnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tampilan Nanite Material Complexity memperlihatkan ubin 8×8 piksel yang dipenuhi terlalu banyak material unik di satu permukaan tembok. Menggabungkannya ke satu atlas trim sheet langsung meringankan lintasan render GPU. Latihan: sebutkan arti tampilan hijau dibanding merah pekat pada mode Shader Complexity.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan alat debugger GPU eksternal seperti NVIDIA Nsight.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian rutin kontrol kualitas sebelum proses Profiling Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan puluhan slot material terpisah pada satu aset Nanite kecil sehingga efisiensi per ubin 8×8 turun drastis.</p>
  </details>
  <details>
  <summary><h3>D. Kompresi Tekstur, Mipmaps, dan Perhitungan Memori VRAM</h3></summary>
  <p><strong>Catatan:</strong> Menjaga penggunaan memori kartu grafis tetap aman meski memakai ribuan tekstur beresolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format kompresi BC1/DXT1, BC3/DXT5, BC7, serta menghitung estimasi ukuran VRAM tekstur 2048×2048.</p>
  <h4>Poin bahasan</h4><p>Perbedaan BC1/DXT1 (4 bit per piksel tanpa alpha untuk albedo padat), BC7 (8 bit per piksel berkualitas tinggi), dan BC5 (untuk Normal Map); pentingnya ukuran pangkat dua (power of two) agar mipmap streaming bekerja normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompresi tekstur berbasis blok GPU menyimpan piksel dalam format padat yang dapat dibaca langsung oleh kartu grafis tanpa dekompresi ke RGBA mentah di VRAM (Akenine-Möller et al., 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan pasti tekstur 2048×2048: tanpa kompresi RGBA8 (32 bpp) memakan 16,00 MiB (21,33 MiB dengan rantai mipmap). Dengan BC1/DXT1 (4 bpp), turun drastis menjadi 2,00 MiB (2,67 MiB dengan mipmap). Dengan BC7 (8 bpp), menjadi 4,00 MiB (5,33 MiB dengan mipmap).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tekstur bata yang tidak membutuhkan transparansi disimpan sebagai BC1 alih-alih RGBA8 menghemat sekitar 87,5% ruang VRAM. Memastikan seluruh tekstur berdimensi pangkat dua (1024, 2048) menjaga sistem Texture Streaming tetap akurat. Latihan: hitung penghematan MiB bila 10 tekstur 2K padat beralih dari RGBA8 ke BC1 tanpa mipmap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik virtual texturing streaming tingkat terabita.</p>
  <h4>Keterkaitan</h4><p>Berperan langsung menjaga anggaran memori PC/konsol Bab 17 dan ukuran build Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengimpor foto dinding beresolusi ganjil seperti 2000×1333 piksel sehingga Texture Streaming dan Mipmaps otomatis dinonaktifkan mesin.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Impor FBX, USD, dan Aset Fab</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan model 3D, tekstur, dan hierarki objek dari Blender, Revit, atau marketplace resmi Fab dengan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur opsi impor Combine Meshes, Generate Lightmap UVs (bila perlu), serta pemanfaatan Universal Scene Description (USD) untuk arsitektur.</p>
  <h4>Poin bahasan</h4><p>Kelebihan mengimpor format FBX/glTF untuk aset satuan dibanding USD/Datasmith untuk gedung arsitektur utuh; pembersihan penamaan otomatis saat mengimpor paket besar dari Fab agar isi folder proyek tidak berantakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Datasmith dan USD (Universal Scene Description) memudahkan pertukaran data adegan arsitektur dan CAD kompleks ke dalam UE5 dengan tetap menjaga hierarki, kamera, serta koordinat material (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist impor aset: (1) pastikan skala ekspor sentimeter sudah benar di Blender/CAD, (2) impor selalu ke folder penampungan terpisah terlebih dahulu, (3) nonaktifkan pembangkitan Lightmap UV jika proyek sudah penuh memakai Lumen dan Nanite.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam proyek visualisasi interior, mengimpor file ruang tamu melalui Datasmith menjaga ratusan kursi, lampu gantung, dan dinding tetap terpisah sebagai Actor individual yang langsung siap berinteraksi dengan Lumen. Latihan: sebutkan perbedaan skenario pemakaian format FBX dibanding Datasmith/USD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan konversi file CAD berlisensi tertutup milik vendor industri otomotif tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan aset visualisasi arsitektur menuju pengaturan cahaya Lumen pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh tombol Combine Meshes saat mengimpor satu gedung penuh termasuk seluruh furniturnya hingga Lumen Surface Cache gagal bekerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Bab 9: Pencahayaan Dinamis, Lumen, dan Virtual Shadow Maps</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan revolusi pencahayaan dinamis real-time di UE5 melalui Lumen Global Illumination, Reflections, Virtual Shadow Maps, serta disiplin optimasi pencahayaan.</p>
  <details>
  <summary><h3>A. Arsitektur Lumen: Global Illumination dan Reflections</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pantulan cahaya tidak langsung (bounce light) berubah otomatis tanpa proses baking lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur Software Ray Tracing (Mesh Distance Fields) dari Hardware Ray Tracing serta fungsi Surface Cache.</p>
  <h4>Poin bahasan</h4><p>Konsep GI dinamis yang bereaksi saat matahari bergerak atau pintu terbuka; peran Surface Cache untuk menghitung warna permukaan; perbedaan Software Ray Tracing (lebih luas dukungan GPU) dibanding Hardware Ray Tracing (pantulan cermin lebih tajam).</p>
  <h4>Definisi &amp; notasi</h4><p>Lumen adalah sistem iluminasi global dan refleksi dinamis penuh di UE5 yang memungkinkan perubahan sudut cahaya maupun geometri langsung terlihat seketika tanpa Lightmap UV maupun lightmap baking (Wright dan Narkowicz, 2022; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip penting menurut Wright dan Narkowicz (2022): jangan pernah mengimpor seluruh ruangan lengkap dengan furnitur sebagai satu mesh raksasa karena akan membuat Surface Cache Lumen gagal (tampil merah muda pada tampilan diagnostik) dan merusak pantulan cahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat matahari di dalam simulasi arsitektur digeser dari pukul 08.00 ke 17.00, pantulan cahaya hangat dari lantai kayu langsung membasuh langit-langit putih secara alami dalam waktu nyata. Latihan: jelaskan perbedaan kapan menggunakan Software Ray Tracing dibanding Hardware Ray Tracing pada Lumen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma path tracing offline untuk produksi film panjang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aset ruangan modular bersih dari Bab 8.E untuk hasil Lumen terbaik.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan seluruh tembok, atap, lantai, dan meja menjadi satu Static Mesh tunggal hingga memunculkan area merah muda di Lumen Surface Cache.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Lampu Utama dan Pengaturan Directional Light</h3></summary>
  <p><strong>Catatan:</strong> Menyusun hirarki cahaya realistis di dalam scene luar maupun interior memakai lampu fisik berunit tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Directional Light, Sky Atmosphere, Sky Light, Point Light, Spot Light, dan Rect Light.</p>
  <h4>Poin bahasan</h4><p>Peran komponen Atmosphere Sun Light untuk menciptakan langit fisik berubah sesuai sudut matahari; fungsi Real Time Capture pada Sky Light; kegunaan Rect Light untuk meniru jendela atau panel neon lembut.</p>
  <h4>Definisi &amp; notasi</h4><p>UE5 memodelkan sumber cahaya menggunakan sifat fisik seperti Directional Light untuk sinar matahari sejajar, Sky Atmosphere untuk hamburan atmosfer langit, serta Rect Light untuk sumber cahaya area realistis (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resep pencahayaan luar ruangan cepat: (1) pastikan Directional Light memiliki opsi Atmosphere Sun Light aktif, (2) tambahkan Sky Atmosphere dan Volumetric Cloud, (3) pasang Sky Light dengan Real Time Capture aktif agar cahaya langit mengisi bayangan secara alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Menekan kombinasi Ctrl+L sambil menggerakkan mouse di Viewport memungkinkan desainer langsung memutar sudut matahari untuk menguji bayangan siang terik dibanding senja keemasan secara interaktif. Latihan: tentukan jenis lampu paling realistis untuk lampu meja belajar, lampu senter, dan lampu neon panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman profil cahaya IES pabrik lampu secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi kualitas visual baik bagi gim AAA maupun presentasi arsitektur Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menaruh puluhan Point Light berbayangan tumpang tindih terlalu rapat di satu ruangan kecil hingga kinerja GPU merosot tajam.</p>
  </details>
  <details>
  <summary><h3>C. Virtual Shadow Maps (VSM) dan Kualitas Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan bayangan tajam konsisten di dekat maupun jauh tanpa artefak kotak-kotak (pixelation).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur kerja Virtual Shadow Maps, pengaturan Radius sumber cahaya untuk penumbra lembut, serta biaya caching.</p>
  <h4>Poin bahasan</h4><p>Mengapa VSM menggantikan Cascaded Shadow Maps tradisional saat dipadukan dengan Nanite; konsep halaman bayangan virtual resolusi tinggi yang di-cache agar objek diam tidak dihitung ulang setiap bingkai; biaya objek bergoyang seperti pohon tertiup angin.</p>
  <h4>Definisi &amp; notasi</h4><p>Virtual Shadow Maps (VSM) adalah teknik pemetaan bayangan beresolusi sangat tinggi di UE5 yang membagi ruang bayangan menjadi halaman virtual dan menyimpannya dalam cache untuk menyeimbangkan ketajaman serta performa (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan menjaga performa VSM: (1) aktifkan Virtual Shadow Maps bersamaan dengan Nanite, (2) batasi jumlah objek beranimasi terus-menerus atau World Position Offset yang tidak perlu membatalkan cache bayangan tiap bingkai, (3) atur Attenuation Radius lampu secukupnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lampu sorot panggung berjarak jangkau 10 meter yang Attenuation Radius-nya dibiarkan 100 meter akan terus menggambar halaman bayangan pada ruangan-ruangan di luar panggung. Memangkas radius ke jarak nyata langsung memulihkan kecepatan GPU. Latihan: sebutkan 1 penyebab utama cache halaman VSM menjadi mahal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan ray-traced shadow khusus produksi film offline.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan performa geometri Nanite Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua objek kecil di kejauhan memakai efek animasi goyang vertex terus-menerus sehingga cache VSM terus terhapus tiap bingkai.</p>
  </details>
  <details>
  <summary><h3>D. Post Process Volume, Exposure, dan Temporal Super Resolution</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol keseimbangan terang-gelap kamera otomatis, kontras warna, serta ketajaman gambar tanpa mengorbankan FPS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Post Process Volume berstatus Unbound untuk mengunci Auto Exposure, Color Grading, dan TSR.</p>
  <h4>Poin bahasan</h4><p>Alasan mata kamera tampak terlalu silau saat keluar dari terowongan gelap (Auto Exposure adaptasi); cara mengunci rentang EV Min/Max; peran Temporal Super Resolution (TSR) dalam merender internal lebih rendah demi 60 FPS stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Post Process Volume mengendalikan parameter pasca-proses kamera seperti Exposure, Bloom, Color Grading, serta kualitas Final Gather Lumen pada area tertutup atau seluruh level (Unbound) (Epic Games, 2024; Wright dan Narkowicz, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kalibrasi awal: (1) letakkan Post Process Volume dan centang Infinite Extent (Unbound), (2) atur Metering Mode ke Auto Exposure Basic atau Manual dengan rentang EV terkendali, (3) manfaatkan TSR pada layar 4K dengan Screen Percentage 67% untuk keseimbangan tajam dan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam demo ruangan apartemen, mengunci batas kecerahan minimum dan maksimum di Post Process Volume mencegah sudut gelap dinding tiba-tiba berubah menjadi putih silau ketika pengguna menengok dari jendela ke lantai. Latihan: jelaskan manfaat mengaktifkan Infinite Extent (Unbound) pada Post Process Volume utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan lut warna sinema profesional di DaVinci Resolve.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kualitas visual stabil sebelum merancang Material PBR Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nilai Bloom dan Screen Percentage secara ekstrem di atas 100% pada monitor 4K tanpa memeriksa dampaknya pada GPU.</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting Lumen dan Perbandingan dengan Baked Lightmap</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi bintik cahaya (noise), kebocoran sinar matahari, serta memilih kapan pencahayaan statis lama masih relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai mode tampilan Lumen Overview, Surface Cache, dan Reflections untuk mendiagnosis masalah kualitas cahaya.</p>
  <h4>Poin bahasan</h4><p>Penyebab kebocoran cahaya (dinding terlalu tipis di bawah 10 sampai 20 cm); mengapa pencahayaan statis baked tetap menjadi pilihan lebih cepat untuk perangkat keras lama atau gim seluler dan VR mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode visualisasi Lumen seperti Lumen Scene dan Surface Cache memungkinkan pengembang memeriksa secara langsung bagaimana sistem memandang warna permukaan, pantulan, dan cakupan jarak cahaya (Wright dan Narkowicz, 2022; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist perbaikan visual: (1) pastikan ketebalan dinding interior minimal 15 sampai 20 UU agar cahaya luar tidak bocor, (2) periksa Lumen Overview apabila muncul noda gelap atau bintik merah muda, (3) tingkatkan Final Gather Quality hanya bila target FPS masih punya ruang sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dinding beton tipis berukuran 2 cm, sinar matahari sore menembus celah tipis ke dalam kamar tidur. Mempertebal mesh dinding menjadi 20 cm langsung menghentikan kebocoran cahaya Lumen tanpa perlu trik penghalang tambahan. Latihan: sebutkan 2 tanda peringatan yang dapat diperiksa melalui tampilan Lumen Surface Cache.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan Path Tracer penuh untuk rendering gambar statis arsitektur akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama teknis grafis sebelum memasuki Material Editor PBR di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai material bertekstur sangat terang (Emissive ekstrem) sebagai lampu ruangan utama hingga menimbulkan bintik cahaya (fireflies) parah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Bab 10: Material Editor, PBR, dan Shader Berbasis Node</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah penyusunan material berbasis fisika (PBR) menggunakan graf node Material Editor, pengoptimalan Master Material dan Material Instance, serta parameter dinamis runtime.</p>
  <details>
  <summary><h3>A. Prinsip Physically Based Rendering (PBR) di UE5</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan permukaan batu, kayu, kaca, dan logam yang tetap terlihat wajar di bawah kondisi pencahayaan apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pin Base Color, Metallic, Specular, Roughness, dan Normal Map dengan nilai rentang fisika yang benar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan benda logam (Metallic = 1) dan non-logam dielektrik (Metallic = 0); arti Roughness 0 (licin cermin) dibanding 1 (kasar kapur); alasan Base Color tidak boleh memakai hitam murni (0,0,0) atau putih murni (1,1,1).</p>
  <h4>Definisi &amp; notasi</h4><p>Physically Based Rendering (PBR) memodelkan interaksi cahaya dan permukaan berdasarkan hukum konservasi energi dengan memisahkan sifat warna dasar (Base Color), kelogaman (Metallic), kekasaran (Roughness), serta detail mikro (Normal) (Akenine-Möller et al., 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan nilai PBR aman: (1) jaga nilai Base Color non-logam tetap di rentang realistis (kira-kira 0,04 sampai 0,85), (2) gunakan nilai biner tegas 0 atau 1 untuk Metallic kecuali pada area berkarat, (3) pastikan Normal Map selalu memakai pengaturan kompresi Normalmap.</p>
  <h4>Contoh &amp; latihan</h4><p>Ubin marmer di lobi gedung menggunakan Base Color abu terang, Metallic 0, dan peta Roughness bervariasi antara 0,15 sampai 0,35 agar pantulan lampu langit-langit terlihat halus alami tanpa tampak seperti plastik murahan. Latihan: tentukan nilai kira-kira Metallic dan Roughness untuk cat tembok, emas murni, dan permukaan aspal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan model BRDF analitis kustom memakai kode HLSL mentah.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan sistem pencahayaan dinamis Lumen pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyetel warna dinding putih ke nilai (1,0; 1,0; 1,0) murni hingga memantulkan cahaya berlebihan dan merusak keseimbangan kontras ruangan.</p>
  </details>
  <details>
  <summary><h3>B. Master Material dan Material Instance (MI)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kompilasi shader berulang kali saat desainer hanya ingin mengganti warna cat atau ukuran ubin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun satu Master Material berparameter lalu membuat puluhan Material Instance ringan yang langsung diperbarui instan.</p>
  <h4>Poin bahasan</h4><p>Mengapa mengubah satu node di Master Material memicu kompilasi ulang ratusan shader; kecepatan perubahan warna, skala UV, dan tekstur di Material Instance tanpa kompilasi; pemanfaatan Static Switch Parameter dengan hemat.</p>
  <h4>Definisi &amp; notasi</h4><p>Material Instance adalah turunan ringan dari sebuah Master Material yang hanya mengubah nilai parameter ekspos (Scalar, Vector, Texture) tanpa harus mengompilasi ulang graf shader utuh (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alur produksi rapi: (1) bangun satu M_MasterProp dengan parameter BaseColorTint, RoughnessMultiplier, dan UVTiling, (2) klik kanan lalu pilih Create Material Instance untuk setiap variasi aset, (3) kelompokkan parameter ke dalam Group bernama jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melengkapi 40 variasi kursi kain dalam visualisasi apartemen, seniman hanya perlu satu M_MasterFabric dan 40 MI ringan. Mengubah nada merah kursi langsung terlihat dalam hitungan milidetik di Viewport. Latihan: sebutkan 4 parameter utama yang layak diekspos di dalam sebuah Master Material arsitektur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengeditan kode graf Substrate eksperimental skala besar.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi aset grafis Nanite Bab 8 dan kerapian folder Content Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menduplikasi ratusan salinan Master Material terpisah alih-alih membuat Material Instance sehingga waktu kompilasi shader proyek membengkak.</p>
  </details>
  <details>
  <summary><h3>C. Pengolahan Tekstur UV, Channel Packing (ORM), dan Material Function</h3></summary>
  <p><strong>Catatan:</strong> Menghemat ruang memori dan jumlah pembacaan tekstur (texture sampler) dalam satu material kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan peta Occlusion, Roughness, dan Metallic ke saluran RGB satu berkas gambar (ORM) serta merangkum node berulang.</p>
  <h4>Poin bahasan</h4><p>Alasan menggabungkan tiga tekstur grayscale ke dalam kanal Merah (Ambient Occlusion), Hijau (Roughness), dan Biru (Metallic) menghemat 2 slot sampler GPU; syarat mematikan sRGB pada tekstur data non-warna; kegunaan Material Function.</p>
  <h4>Definisi &amp; notasi</h4><p>Channel packing menyimpan beberapa peta skalar abu-abu di dalam kanal R, G, dan B satu tekstur tunggal guna mengurangi penggunaan memori VRAM dan jumlah operasi sampling pada shader (Akenine-Möller et al., 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penyusunan ORM: (1) satukan AO ke kanal R, Roughness ke G, dan Metallic ke B di perangkat lunak tekstur, (2) di UE5 matikan centang sRGB pada tekstur ORM agar data tetap linear, (3) sambungkan masing-masing kanal warna ke pin material terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu tekstur ORM ukuran 2K berformat BC1 memakan 2,00 MiB, jauh lebih hemat dibanding tiga tekstur grayscale terpisah yang memakan 6,00 MiB sekaligus mengurangi operasi baca GPU menjadi sepertiganya. Latihan: jelaskan mengapa sRGB wajib dimatikan pada tekstur ORM dan Normal Map.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan tekstur prosedural eksternal di Substance Designer.</p>
  <h4>Keterkaitan</h4><p>Memperkuat perhitungan penghematan VRAM tekstur dari Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan centang sRGB aktif pada tekstur ORM sehingga kekasaran Roughness tampil terlalu mengilap atau keliru secara fisika.</p>
  </details>
  <details>
  <summary><h3>D. Dynamic Material Instance (MID) via Blueprint dan C++</h3></summary>
  <p><strong>Catatan:</strong> Mengubah warna pelindung karakter, tingkat kehausan, atau nyala lampu layar secara langsung saat permainan berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat MaterialInstanceDynamic di BeginPlay lalu memperbarui nilai Scalar atau Vector parameter lewat kode saat runtime.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Material Instance konstan (aset Editor) dibanding Dynamic Material Instance (salinan memori sementara saat bermain); mengapa tidak boleh membuat MID berulang kali di dalam Event Tick.</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic Material Instance (MID) adalah varian material runtime yang memungkinkan nilai parameter skalar, vektor warna, atau tekstur diubah secara dinamis oleh Blueprint atau C++ selama permainan berjalan (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman runtime: (1) panggil Create Dynamic Material Instance satu kali saja pada BeginPlay dan simpan referensinya dalam variabel, (2) saat karakter terkena serangan atau tombol ditekan, panggil Set Scalar Parameter Value atau Set Vector Parameter Value.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tombol panel kontrol pabrik, parameter GlowIntensity dinaikkan dari 0 menjadi 8 saat mesin aktif dan kembali ke 0 saat mati lewat satu MID yang sudah disiapkan sejak awal level. Latihan: sebutkan alasan mengapa Create Dynamic Material Instance dilarang dipanggil setiap bingkai di Tick.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik shader post-process layar penuh berantai.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem visual material dengan interaksi Blueprint Bab 2 dan C++ Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter langsung pada aset dasar tanpa membuat MID sehingga memicu galat atau tidak berefek di build rilis.</p>
  </details>
  <details>
  <summary><h3>E. Blend Modes, Transparansi, Decal, dan Shader Complexity</h3></summary>
  <p><strong>Catatan:</strong> Memilih mode pencampuran paling ringan untuk kaca, dedaunan berlubang, dan noda dinding tanpa membebani GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Opaque, Masked (berlubang tajam untuk daun/pagar kawat), dan Translucent (kaca/asap) serta penggunaan Deferred Decal.</p>
  <h4>Poin bahasan</h4><p>Biaya tinggi overdraw pada mode Translucent karena urutan pengurutan kedalaman; keunggulan mode Masked yang tetap cepat dan ramah Nanite; pemanfaatan Deferred Decal untuk menempelkan poster, retakan, atau marka jalan tanpa mengubah mesh lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Blend Mode pada Material UE5 menentukan bagaimana piksel objek dicampurkan ke buffer layar akhir, di mana Opaque dan Masked jauh lebih ringan untuk GPU dibanding Translucent berlapis-lapis (Akenine-Möller et al., 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: (1) gunakan Opaque untuk semua benda padat, (2) gunakan Masked untuk daun, rumput, dan kawat berlubang, (3) gunakan Translucent hanya untuk kaca, air, atau efek kabut tipis dengan luas layar terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang retakan dinding dan logo parkir di lantai memakai Deferred Decal memungkinkan satu material aspal polos dipakai ulang di seluruh halaman gedung tanpa membuat tekstur raksasa unik per ubin. Latihan: jelaskan risiko menumpuk 10 lapis kaca Translucent saling tumpang tindih tepat di depan kamera.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pembiasan air laut FFT kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik mode tampilan Shader Complexity dari Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan daun pohon rimbun memakai mode Translucent alih-alih Masked sehingga bayangan tidak tajam dan performa GPU jatuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bab 11: Animasi Karakter: Persona, Animation Blueprint, dan Control Rig</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem animasi UE5 mulai dari inspeksi kerangka tulang di Persona, penyusunan Animation Blueprint dan Blend Space, animasi prosedural Control Rig, hingga retargeting.</p>
  <details>
  <summary><h3>A. Ekosistem Persona, Skeletal Mesh, dan Skeleton Asset</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kerangka tulang (Skeleton), kulit jaring (Skeletal Mesh), dan klip animasi saling terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan aset kerangka karakter, Socket pada tulang tangan atau punggung, serta memeriksa batas bobot skinning di editor Persona.</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara Skeletal Mesh (bentuk 3D), Skeleton (hierarki tulang bersama), Physics Asset (kapsul ragdoll), dan Animation Sequence; manfaat memasang Socket untuk menempelkan senjata, topi, atau senter.</p>
  <h4>Definisi &amp; notasi</h4><p>Editor Persona di Unreal Engine 5 menyatukan pengelolaan aset kerangka tulang (Skeleton), jaring kulit (Skeletal Mesh), klip animasi, serta fisika ragdoll untuk menghidupkan karakter dan makhluk (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menempelkan senjata presisi: (1) buka aset Skeleton di editor Persona, (2) klik kanan tulang hand_r lalu pilih Add Socket bernama WeaponSocket, (3) sesuaikan posisi dan rotasi memakai Preview Asset, (4) tempelkan Actor senjata lewat AttachActorToComponent.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memanfaatkan satu Skeleton bersama, sepuluh model karakter manusia dengan baju berbeda dapat langsung memakai paket ratusan animasi jalan, lari, dan jongkok yang sama tanpa perlu dianimasikan ulang satu per satu. Latihan: sebutkan fungsi utama masing-masing dari 3 aset (Skeleton, Skeletal Mesh, Physics Asset).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses rigging atau weight painting manual di dalam Maya atau Blender.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tubuh animasi yang dikendalikan oleh Character Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan senjata langsung ke tengah tulang tangan tanpa membuat Socket sehingga sudut pegang pedang melenceng saat beranimasi.</p>
  </details>
  <details>
  <summary><h3>B. Animation Blueprint (AnimBP) dan State Machine</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data kecepatan, arah gerak, dan status lompat karakter dari kode menjadi transisi animasi mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun Event Graph pembaca data dan AnimGraph berisi State Machine (Idle, Walk/Run, Jump, Fall, Land).</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara pembacaan variabel (Thread Safe Update Animation) dan peracikan pose akhir (AnimGraph); pengaturan syarat aturan transisi (Transition Rule) serta durasi pencampuran (Blend Duration); pemanfaatan Cached Pose.</p>
  <h4>Definisi &amp; notasi</h4><p>Animation Blueprint (AnimBP) adalah graf khusus yang menghitung pose tulang karakter setiap bingkai berdasarkan variabel status gameplay dari Pawn pemiliknya menggunakan State Machine dan blend node (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan AnimBP bersih: (1) ambil kecepatan horizontal dan status jatuh di Event Blueprint Update Animation, (2) bangun State Machine locomotion dengan transisi jelas seperti Speed &gt; 10 untuk masuk ke gerak, (3) hubungkan ke node Output Pose.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam karakter petualang, perpindahan dari status Fall ke Land dipicu begitu IsFalling berubah false dengan durasi blend 0,15 detik sehingga lutut karakter tampak meredam tumbukan mendarat dengan alami. Latihan: gambar tabel syarat transisi 4 status utama locomotion (Idle, Run, JumpStart, Fall).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi Motion Matching penuh untuk proyek AAA ratusan ribu frame.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan pergerakan CharacterMovementComponent Bab 5.B ke tampilan animasi hidup.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kueri Cast To berat atau raycast fisik langsung di dalam aturan transisi State Machine setiap bingkai.</p>
  </details>
  <details>
  <summary><h3>C. Blend Space 1D/2D dan Animation Montage</h3></summary>
  <p><strong>Catatan:</strong> Memadukan jalan, lari, dan geser samping secara kontinu serta menyelipkan aksi satu kali seperti menebas atau melempar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat Blend Space 2D (Kecepatan dan Arah) serta memutar Animation Montage lewat Slot DefaultSlot dan AnimNotify.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Blend Space dibanding menaruh puluhan state jalan/lari terpisah; fungsi Animation Montage untuk melapisi serangan tangan di atas animasi kaki berjalan (Layered Blend Per Bone); peran AnimNotify memicu bunyi langkah kaki.</p>
  <h4>Definisi &amp; notasi</h4><p>Blend Space memadukan beberapa klip animasi secara halus berdasarkan satu atau dua parameter kontinu, sementara Animation Montage memungkinkan pemutaran aksi terputus-putus dan pemicuan AnimNotify secara dinamis dari Blueprint atau C++ (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aksi serangan sambil berlari: (1) buat Montage dari klip ayunan pedang, (2) tempatkan node Slot pada jalur tubuh bagian atas di AnimGraph menggunakan Layered Blend Per Bone dari tulang spine_01, (3) pasang AnimNotify tepat pada frame pedang menyentuh sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memisahkan tubuh bagian atas dan bawah memakai Layered Blend Per Bone, karakter dapat tetap berlari menghindari serangan sambil meminum ramuan pemulih dengan tangan kanan tanpa menghentikan gerak kaki. Latihan: tentukan perbedaan skenario kapan memakai Blend Space dibanding Animation Montage.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kurva transisi sinematik kompleks di Sequencer.</p>
  <h4>Keterkaitan</h4><p>Menyediakan titik pemicu suara langkah kaki menuju sistem MetaSounds Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memutar seluruh animasi serangan tanpa slot lapisan sehingga kaki karakter meluncur kaku di lantai saat menyerang sambil berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Control Rig dan Inverse Kinematics (IK) Kaki</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan posisi telapak kaki karakter agar menempel presisi di permukaan tangga atau lereng berbatu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Control Rig bawaan UE5 untuk membuat solver IK kaki dua tulang (Two-Bone IK) dan koreksi tinggi panggul.</p>
  <h4>Poin bahasan</h4><p>Mengapa animasi jalan standar terlihat melayang di anak tangga miring; cara kerja Control Rig langsung di dalam Unreal Editor tanpa bolak-balik ke perangkat lunak DCC eksternal; penggunaan Line Trace pendek dari kedua telapak kaki.</p>
  <h4>Definisi &amp; notasi</h4><p>Control Rig adalah sistem rigging dan animasi prosedural berbasis node di dalam UE5 yang memungkinkan penyesuaian posisi tulang secara real-time maupun pembuatan animasi langsung di konteks level (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dasar IK kaki: (1) buat aset Control Rig untuk karakter, (2) lakukan raycast ke bawah dari posisi kaki kiri dan kanan untuk mencari selisih tinggi tanah, (3) geser panggul sedikit ke bawah mengikuti kaki terendah lalu tekuk lutut memakai solver IK.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika karakter berhenti di lereng bukit 20 derajat, kaki bagian atas menekuk pas pada tanah tinggi sementara kaki bagian bawah tetap lurus menumpu permukaan rendah tanpa tampak melayang di udara. Latihan: jelaskan peran penyesuaian tinggi tulang panggul (pelvis offset) dalam sistem IK kaki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem deformasi otot pembelajaran mesin (ML Deformer).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pembacaan permukaan fisika Bab 12 ke dalam animasi akurat.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan IK kaki pada karakter tanpa batas pergeseran maksimum sehingga kaki tertarik panjang tak wajar di tepi tebing.</p>
  </details>
  <details>
  <summary><h3>E. IK Retargeter dan Pemanfaatan Ulang Animasi Antar-Karakter</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan paket animasi dari karakter mannequin baku ke karakter buatan sendiri yang memiliki proporsi tubuh berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan IK Rig berantai tulang (spine, arm, leg) lalu mengekspor klip hasil pemetaan melalui IK Retargeter.</p>
  <h4>Poin bahasan</h4><p>Alasan retargeting lama kerap mematahkan siku atau bahu pada karakter bertinggi badan berbeda; peran rantai tulang (Retarget Chains) dan penyamaan pose awal (A-Pose vs T-Pose) pada sistem IK Retargeter UE5.</p>
  <h4>Definisi &amp; notasi</h4><p>IK Retargeter di UE5 memetakan gerakan antar dua kerangka tulang berproporsi berbeda melalui rantai tulang yang telah didefinisikan pada aset IK Rig (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja retargeting rapi: (1) buat IK Rig untuk karakter sumber dan karakter target lalu definisikan rantai tulang utama, (2) selaraskan pose awal kedua karakter di IK Retargeter (misalnya sama-sama A-Pose), (3) periksa gerakan bahu dan kaki lalu ekspor klip yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim indie membeli satu paket gerak pedang untuk Mannequin UE5 setinggi 180 cm, lalu memetakannya ke karakter prajurit kerdil setinggi 130 cm dengan IK Retargeter sambil menjaga posisi kedua tangan tetap tepat memegang gagang pedang. Latihan: sebutkan 2 penyebab umum lengan tertekuk aneh saat proses retargeting.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penangkap gerak wajah Live Link MetaHuman secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan karakter hidup sebelum masuk ke simulasi fisika Chaos pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan retargeting tanpa menyamakan orientasi pose awal (satu T-Pose dan satu A-Pose) sehingga bahu karakter selalu terangkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bab 12: Fisika Chaos, Kolisi, Raycast/Line Trace, dan Destruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem fisika bawaan UE5 (Chaos), pengaturan profil kolisi agar akurat dan ringan, kueri Line Trace untuk deteksi interaksi, serta dasar destruksi terstruktur.</p>
  <details>
  <summary><h3>A. Arsitektur Fisika Chaos dan Collision Primitives</h3></summary>
  <p><strong>Catatan:</strong> Mengatur bentuk benturan tak terlihat yang cepat dihitung tanpa memakai seluruh jutaan poligon aset visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan Simple Collision (Box, Sphere, Capsule, Convex Hull) dan memahami perbedaannya dari Complex Collision.</p>
  <h4>Poin bahasan</h4><p>Alasan memakai poligon mesh penuh untuk benda bergerak sangat berat di CPU; perbedaan simulasi fisik dinamis (Simulate Physics) dari objek statis; pengaruh nilai Mass (kg), Linear Damping, dan Angular Damping terhadap rasa berat benda.</p>
  <h4>Definisi &amp; notasi</h4><p>Chaos adalah mesin fisika dan destruksi bawaan Unreal Engine 5 yang menggantikan PhysX untuk menangani simulasi benda kaku, kain, kendaraan, serta pecahan material secara real-time (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kolisi hemat CPU: (1) gunakan kombinasi Box/Sphere/Capsule sederhana pada benda bergerak dan karakter, (2) hindari Use Complex Collision as Simple pada objek yang menyalakan Simulate Physics, (3) aktifkan tampilan Collision di Viewport (Alt+C) saat menguji lorong sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kursi makan artistik dengan 25.000 poligon cukup dibungkus 2 kotak Simple Collision sederhana untuk dudukan dan sandaran. Fisika benturan terasa realistis sementara CPU tetap ringan. Latihan: tentukan jenis primitif kolisi paling tepat untuk tong kayu, bola bowling, dan dinding datar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan solver fisika benda kaku dari rumus matematika dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan level Bab 7 dan batasan karakter Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan ribuan aset dekoratif kecil menyalakan Simulate Physics sekaligus saat awal level sehingga framerate anjlok.</p>
  </details>
  <details>
  <summary><h3>B. Collision Channels, Object Types, dan Collision Presets</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan dengan tepat objek mana yang saling menabrak, saling menembus, atau hanya memicu deteksi overlap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat Object Channel kustom di Project Settings dan membedakan respon Ignore, Overlap, serta Block.</p>
  <h4>Poin bahasan</h4><p>Fungsi tiga jenis respon kolisi: Ignore (diabaikan penuh), Overlap (menembus sambil memicu event), dan Block (menahan gerak fisik); cara kerja saluran standar seperti Visibility, Camera, Pawn, dan PhysicsBody.</p>
  <h4>Definisi &amp; notasi</h4><p>Collision Matrix UE5 mengevaluasi pasangan saluran dua objek menggunakan aturan respon terendah di antara keduanya (Ignore mengalahkan Overlap, Overlap mengalahkan Block) (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membuat saluran peluru rapi: (1) tambahkan Object Channel bernama Projectile di Project Settings, (2) atur agar Projectile mem-Block dinding dan musuh tetapi meng-Ignore pemain sendiri atau zona pemicu suara, (3) simpan menjadi Preset bernama sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tombol interaksi kaca jendela tipis, menyetel respon saluran Camera menjadi Ignore mencegah kamera orang ketiga SpringArm memantul maju-mundur secara mengganggu setiap kali karakter berjalan di dekat kaca. Latihan: jelaskan hasil pertemuan jika Objek A berstatus Block ke B sementara Objek B berstatus Overlap ke A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika gelombang cairan penuh skala besar.</p>
  <h4>Keterkaitan</h4><p>Mencegah gangguan kamera SpringArm Bab 5.E dan kesalahan overlap pemicu pintu.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Event Tick untuk mengecek jarak benturan manual alih-alih memanfaatkan respon Overlap atau Hit Event.</p>
  </details>
  <details>
  <summary><h3>C. Line Trace, Sphere Trace, dan Deteksi Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Menembakkan garis atau bentuk sapuan tak terlihat untuk memeriksa target serangan, garis pandang, dan objek yang dilihat pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan LineTraceByChannel, LineTraceSingleByChannel (C++), serta SphereTrace untuk toleransi sasaran lebih ramah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Trace tunggal (berhenti di benturan pertama) dibanding Multi Trace (menembus beberapa benda); manfaat Ignore Self dan daftar Actors to Ignore; perbedaan memakai saluran Visibility dibanding saluran kustom Interactable.</p>
  <h4>Definisi &amp; notasi</h4><p>Trace atau Raycast adalah kueri spasial searah yang mengembalikan data FHitResult berisi posisi benturan, vektor normal permukaan, nama tulang yang terkena, serta referensi Actor target (Epic Games, 2024; Lengyel, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur deteksi interaksi pemain: (1) mulai titik trace dari lokasi kamera pemain, (2) hitung titik akhir sebesar LokasiKamera + (ArahDepan × 300 UU), (3) panggil LineTraceByChannel dengan opsi Draw Debug Type aktif sementara saat menguji.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memeriksa apakah karakter dapat mengambil botol di atas meja, memakai SphereTrace berjari-jari 12 UU terasa jauh lebih mudah dibidik pemain dengan kontroler gamepad dibanding garis tipis LineTrace 0 piksel. Latihan: sebutkan 3 informasi penting yang tersimpan di dalam struktur FHitResult.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi balistik penurunan gravitasi proyektil kompleks.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali oleh AI deteksi musuh Bab 13 dan IK kaki Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan opsi Draw Debug Type ke For Duration pada versi rilis sehingga layar penuh garis merah tiap kali pemain membidik.</p>
  </details>
  <details>
  <summary><h3>D. Physics Material, Ragdoll, dan Kendala (Physics Constraint)</h3></summary>
  <p><strong>Catatan:</strong> Memberi sifat fisik khas pada es yang licin, karet yang memantul, serta pintu berayun atau jasad karakter realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur nilai Friction dan Restitution pada Physics Material serta memasang PhysicsConstraintComponent untuk engsel.</p>
  <h4>Poin bahasan</h4><p>Pengaruh nilai gesekan (Friction) dan pantulan (Restitution); pengaktifan Simulate Physics pada Skeletal Mesh memakai Physics Asset untuk efek ragdoll; fungsi batas sudut (Swing/Twist Limit) pada Physics Constraint.</p>
  <h4>Definisi &amp; notasi</h4><p>Physics Material mendefinisikan karakteristik permukaan fisik seperti koefisien gesekan dan elastisitas pantulan yang dibaca oleh solver Chaos saat dua benda bersentuhan (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membuat efek papan jungkat-jungkit atau rantai: (1) letakkan PhysicsConstraintComponent di titik tumpu, (2) hubungkan Component Name 1 dan Component Name 2 ke dua mesh, (3) kunci pergerakan linear dan atur batas sudut putar maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Di halaman salju, menempelkan PM_Ice ber-Friction 0,05 membuat kotak yang didorong meluncur panjang. Sebaliknya, PM_Rubber ber-Restitution 0,85 membuat bola memantul tinggi di dinding. Latihan: sebutkan 2 parameter Physics Material yang membedakan permukaan lantai es dan lantai karpet.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi kain pakaian tingkat lanjut (Chaos Cloth).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rasa gerak fisik benda yang dirakit di Bab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan ragdoll penuh tanpa mematikan kapsul kolisi utama Character sehingga karakter terpental melayang tak terkendali.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Chaos Destruction dan Geometry Collection</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan tembok retak, tiang hancur, atau kaca pecah yang bereaksi terhadap benturan secara terukur dan aman bagi GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah Static Mesh menjadi Geometry Collection memakai Fracture Mode lalu membatasi masa hidup serpihan kecil.</p>
  <h4>Poin bahasan</h4><p>Langkah pemecahan Voronoi dasar di Fracture Mode; pengaturan Damage Threshold agar dinding tidak hancur hanya karena disentuh ringan; pemanfaatan Field System untuk memicu ledakan area; pembersihan pecahan (sleep/cull).</p>
  <h4>Definisi &amp; notasi</h4><p>Chaos Destruction menggunakan aset Geometry Collection untuk memecah geometri statis menjadi kepingan bersarang yang hancur secara fisik saat menerima gaya melebihi ambang kerusakan (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur destruksi ramah performa: (1) masuk Fracture Mode dan buat pecahan Voronoi secukupnya (20 sampai 50 keping, bukan ribuan), (2) aktifkan Anchor Field di alas tembok agar bagian bawah tetap berdiri, (3) atur waktu hidup serpihan kecil agar menghilang perlahan setelah 5 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan tembok bata yang ditembak meriam, hanya area berdiameter 2 meter di dekat tumbukan yang runtuh menjadi 30 keping batu besar sementara bingkai pintu beton di sekitarnya tetap kokoh. Latihan: sebutkan 2 langkah pengaman performa saat memakai Chaos Destruction di level aksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi kehancuran gedung pencakar langit untuk film efek visual.</p>
  <h4>Keterkaitan</h4><p>Menutup ranah simulasi fisik sebelum memasuki kecerdasan buatan musuh pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memecah satu tiang menjadi 2.000 keping kecil tanpa batas penghapusan sehingga ratusan serpihan menumpuk di lantai dan membekukan CPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bab 13: Sistem AI: NavMesh, Behavior Tree, Blackboard, dan EQS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik membangun kecerdasan buatan NPC yang mampu mencari rute, mengingat status di Blackboard, mengambil keputusan memakai Behavior Tree, serta mengevaluasi posisi taktis lewat EQS.</p>
  <details>
  <summary><h3>A. NavMeshBoundsVolume dan Navigasi Agen</h3></summary>
  <p><strong>Catatan:</strong> Memungkinkan NPC berjalan menghindari rintangan secara otomatis di seluruh area yang ditentukan perancang level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan NavMeshBoundsVolume, memeriksa lapisan hijau melalui tombol P, serta memakai fungsi MoveToLocation.</p>
  <h4>Poin bahasan</h4><p>Peran NavMeshBoundsVolume dalam membatasi area komputasi navigasi; penggunaan NavModifierVolume untuk menandai area mahal atau terlarang (seperti genangan api); perbedaan AI static bake dengan Runtime Generation Dynamic untuk pintu buka-tutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Navigation Mesh (NavMesh) di UE5 membentuk jaring poligon area dapat dilewati yang dihitung dalam batas NavMeshBoundsVolume dan dipakai AIController untuk pencarian jalur otomatis (Gregory, 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan cepat: (1) seret NavMeshBoundsVolume hingga membungkus seluruh lantai arena bermain, (2) tekan tombol P di Viewport untuk memastikan area lantai menyala hijau merata, (3) pasang AIController pada Character musuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruangan yang memiliki jembatan angkat dinamis, mengubah mode Runtime Generation menjadi Dynamic Modifiers Only memungkinkan AI segera menghitung ulang jalur memutar begitu jembatan terangkat. Latihan: jelaskan kegunaan NavModifierVolume bertipe Null pada area jebakan api.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan algoritma pencarian jalur graf murni (A-star/Dijkstra).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi gerak bagi Behavior Tree Subbab 13.B dan karakter AI Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menekan tombol P untuk memeriksa celah sempit sehingga musuh diam terpaku gagal melewati ambang pintu terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Blackboard dan Behavior Tree: Struktur Pengambilan Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Merancang otak perilaku musuh yang bersih, hierarkis, dan mudah dibaca visual tanpa tumpukan kondisi kusut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat aset Blackboard sebagai memori AI lalu merangkai simpul Selector, Sequence, Decorator, dan Task di Behavior Tree.</p>
  <h4>Poin bahasan</h4><p>Perbedaan akar Selector (berjalan dari kiri ke kanan sampai ada satu cabang berhasil/OR) dibanding Sequence (wajib berhasil berurutan/AND); peran Decorator sebagai gerbang syarat (misalnya IsTargetSet) dengan fitur Observer Aborts.</p>
  <h4>Definisi &amp; notasi</h4><p>Behavior Tree adalah arsitektur pengambilan keputusan AI berbasis pohon hierarkis yang membaca dan menulis data sementara melalui aset Blackboard untuk mengarahkan tugas karakter NPC (Gregory, 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja Behavior Tree klasik: (1) simpan kunci TargetActor dan PatrolLocation di Blackboard, (2) bangun akar Selector berisi dua cabang utama: cabang Sequence Tempur (prioritas kiri, dengan Decorator TargetActor Is Set) dan cabang Sequence Patroli (cadangan kanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menyetel Observer Aborts pada Decorator tempur ke Lower Priority, musuh yang sedang berjalan santai di cabang Patroli akan seketika membatalkan patrolinya begitu pemain terlihat dan masuk ke cabang Tempur. Latihan: jelaskan perbedaan logika antara node Selector dan Sequence.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem StateTree lanjutan atau GOAP kustom.</p>
  <h4>Keterkaitan</h4><p>Memperluas arsitektur AIController Bab 5.C ke pola standar industri AAA.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan cabang Patroli di sebelah kiri cabang Tempur pada node Selector sehingga musuh tidak pernah beralih mengejar pemain.</p>
  </details>
  <details>
  <summary><h3>C. Membuat Custom Task (BTTask) dan Service (BTService)</h3></summary>
  <p><strong>Catatan:</strong> Menulis perintah aksi khusus dan pembaruan jarak periodik agar perilaku NPC terasa dinamis dan hemat CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat BTTask untuk memilih titik patroli atau menyerang, serta BTService yang berjalan tiap interval detik tertentu.</p>
  <h4>Poin bahasan</h4><p>Mengapa kode serangan atau pencarian titik acak wajib diakhiri dengan memanggil Finish Execute (dengan status Success atau Fail); keuntungan menempatkan pengecekan jarak berat di BTService (tiap 0,25 sampai 0,5 detik) bukan setiap bingkai.</p>
  <h4>Definisi &amp; notasi</h4><p>BTService adalah node lampiran pada Behavior Tree yang mengeksekusi logika pembaruan data Blackboard secara berkala, sedangkan BTTask menjalankan aksi atomik nyata hingga memanggil Finish Execute (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menulis Task aman: (1) buat turunan BTTask_BlueprintBase atau C++ UBTTaskNode, (2) jalankan logika misalnya mencari titik acak di NavMesh radius 600 UU, (3) simpan ke Blackboard Key, (4) akhiri selalu dengan memanggil Finish Execute (Success = true).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah BTService bernama CheckPlayerDistance diperbarui setiap 0,3 detik untuk mengecek apakah jarak pemain kurang dari 400 UU. Selama jauh, musuh mengejar; begitu masuk jarak serang, kunci Boolean diperbarui dan tugas ayunan pedang langsung dijalankan. Latihan: jelaskan dampak jika sebuah BTTask lupa memanggil Finish Execute.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan agen Reinforcement Learning eksternal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi node logika bawaan Behavior Tree pada Subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan BTService setiap 0,0 detik (setiap bingkai) pada 40 musuh sekaligus hingga membebani CPU tanpa perubahan perilaku nyata.</p>
  </details>
  <details>
  <summary><h3>D. AI Perception: Penglihatan, Pendengaran, dan Stimulus</h3></summary>
  <p><strong>Catatan:</strong> Membuat musuh mengenali pemain secara realistis melalui kerucut pandang mata dan suara langkah atau ledakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan UAIPerceptionComponent pada AIController dengan konfigurasi Sight dan Hearing serta menghormati dinding penghalang.</p>
  <h4>Poin bahasan</h4><p>Parameter Sight Radius, Lose Sight Radius, dan Peripheral Vision Angle (setengah sudut pandang); cara memicu suara melalui node Report Noise Event pada tembakan atau langkah kaki berlari; penyimpanan stimulus terakhir yang dilihat.</p>
  <h4>Definisi &amp; notasi</h4><p>AI Perception System di UE5 menyediakan layanan indra bawaan bagi AIController untuk mendeteksi rangsangan penglihatan (Sight), pendengaran (Hearing), dan kerusakan (Damage) secara otomatis terkelola (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konfigurasi mata dan telinga: (1) pasang AIPerceptionComponent pada BP_EnemyAIController, (2) tambahkan indra Sight (jarak 1.500 UU, sudut 65 derajat) dan Hearing (jarak 1.200 UU), (3) tangkap event OnTargetPerceptionUpdated untuk mengisi atau mengosongkan kunci TargetActor di Blackboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain menembak di belakang tembok pada jarak 8 meter, musuh tidak melihat pemain namun mendengar Report Noise Event sehingga langsung berjalan menyelidiki posisi sumber suara terakhir tanpa bersikap curang. Latihan: sebutkan perbedaan antara Sight Radius dan Lose Sight Radius.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi akustik pantulan suara gema ruangan real-time.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem deteksi dengan pengambilan keputusan Blackboard Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan Sight Radius sama persis dengan Lose Sight Radius sehingga AI terus berkedip masuk-keluar status mengejar di batas garis jarak.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Environment Query System (EQS)</h3></summary>
  <p><strong>Catatan:</strong> Membantu NPC secara cerdas mencari titik berlindung terbaik di balik tembok atau posisi tembak yang aman dari jangkauan pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun aset EQS Query berisi Generator (lingkaran titik), Filter (jarak/garis pandang), dan Scoring.</p>
  <h4>Poin bahasan</h4><p>Cara kerja EQS menguji puluhan titik kandidat di sekitar arena lalu memberi skor 0 sampai 1 untuk memilih titik terbaik; kegunaan umum bagi AI penembak berlindung (cover system) atau menghindari ledakan granat.</p>
  <h4>Definisi &amp; notasi</h4><p>Environment Query System (EQS) mengevaluasi sejumlah lokasi kandidat di dalam dunia permainan menggunakan serangkaian pengujian spasial dan bobot penilaian guna menentukan posisi paling taktis bagi agen AI (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja query berlindung sederhana: (1) gunakan Generator Points: Grid di sekitar musuh radius 800 UU, (2) tambahkan Test Visibility (terhadap posisi pemain) untuk memfilter hanya titik yang tertutup dinding, (3) beri skor jarak terdekat ke musuh agar ia segera berlari ke sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila dua musuh berjarak berbeda melempar perintah mencari titik sembunyi, EQS mencegah keduanya memilih lokasi di belakang batu yang berjauhan dengan mengutamakan batu terdekat yang benar-benar memutus garis pandang pemain. Latihan: sebutkan 3 komponen penyusun utama sebuah kueri EQS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penjadwalan ratusan kerumunan AI (Mass Entity) skala kota terbuka.</p>
  <h4>Keterkaitan</h4><p>Menutup ranah AI taktis sebelum masuk ke sistem Audio MetaSounds dan VFX Niagara di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kueri EQS berjuta titik tiap bingkai untuk puluhan agen sekaligus tanpa batasan interval waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Bab 14: Audio MetaSounds dan Efek Visual Niagara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pembuatan audio prosedural modern memakai MetaSounds, optimasi Sound Cue dan Attenuation, serta perancangan efek partikel generasi baru Niagara di UE5.</p>
  <details>
  <summary><h3>A. Arsitektur MetaSounds dan Sintesis Audio Prosedural</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan suara senjata, mesin kendaraan, dan ambience dinamis yang tidak terdengar monoton berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun graf node MetaSound Source lengkap dengan parameter masukan dari Blueprint serta kontrol pemutaran acak.</p>
  <h4>Poin bahasan</h4><p>Keunggulan MetaSounds dibanding Sound Cue lama (kendali penuh tingkat sampel DSP dan parameter dinamis); konsep Input Parameter (seperti RPM mesin atau kecepatan angin), Wave Player, Filter, dan Output Mono/Stereo.</p>
  <h4>Definisi &amp; notasi</h4><p>MetaSounds adalah sistem perancangan sumber audio prosedural berkinerja tinggi di UE5 yang memungkinkan pembangunan graf pemrosesan sinyal digital (DSP) dinamis penuh setara Material Editor untuk visual (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membuat efek tembakan variatif: (1) buat aset MetaSound Source baru, (2) masukkan 4 variasi gelombang letusan ke array acak, (3) tambahkan modulasi Pitch Shift acak antara -1,5 sampai +1,5 semitone, (4) sambungkan ke pin Out Left/Right.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menyimpan 20 rekaman suara mesin mobil terpisah, satu MetaSound Source membaca parameter kecepatan kendaraan dari C++ secara real-time untuk mengubah nada dan distorsi suara mesin secara halus. Latihan: sebutkan 2 keunggulan utama MetaSounds dibanding memutar file WAV statis berulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis suara orkestra penuh atau penguasaan perangkat lunak DAW eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemicu suara dengan AnimNotify Bab 11.C dan interaksi gameplay.</p>
  <h4>Kesalahan umum</h4><p>Mengatur perulangan suara tanpa batasan jumlah kanal aktif (Concurrency) sehingga puluhan letusan serentak membuat audio pecah (clipping).</p>
  </details>
  <details>
  <summary><h3>B. Sound Attenuation, Spatialization, dan Concurrency</h3></summary>
  <p><strong>Catatan:</strong> Mengatur bagaimana suara memudar seiring jarak, terdengar dari arah kiri/kanan, serta tidak membanjiri RAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi aset Sound Attenuation (Inner Radius, Falloff Distance) dan Sound Concurrency serta memahami ukuran PCM vs terkompresi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suara non-spasial 2D (UI/musik) dan 3D (langkah kaki, air terjun); perhitungan memori audio PCM mentah dibanding format terkompresi Vorbis/Bink Audio; pembatasan jumlah suara sejenis yang aktif bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sound Attenuation mengatur penurunan volume dan posisi spasial sumber suara berdasarkan jarak dari pendengar, sementara Sound Concurrency membatasi jumlah pemutaran suara serentak untuk menjaga performa dan kejernihan campuran audio (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan ukuran audio stereo 1 menit (60 detik) pada 48 kHz 16-bit PCM: 48.000 × 2 kanal × 2 byte × 60 = 11.520.000 byte (10,99 MiB). Bila dikompresi dengan Vorbis 160 kbps, ukurannya menyusut menjadi 1.200.000 byte (1,14 MiB) atau hemat hampir 90%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada air terjun besar di tengah hutan, Inner Radius 400 UU menjaga suara tetap penuh di dekat tebing lalu memudar halus memakai kurva logaritmik hingga senyap di jarak Falloff 3.000 UU. Latihan: tentukan pengaturan Sound Concurrency ideal untuk efek langkah kaki ketika 20 NPC berjalan bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi middleware suara eksternal pihak ketiga seperti Wwise atau FMOD.</p>
  <h4>Keterkaitan</h4><p>Menjaga anggaran RAM dan ukuran distribusi PC/konsol Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua efek suara pendek maupun musik latar panjang tanpa kompresi streaming hingga memakan ratusan MiB memori.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Niagara: System, Emitter, dan Module</h3></summary>
  <p><strong>Catatan:</strong> Membangun efek percikan api, asap, debu langkah, dan kilatan energi yang lentur serta terakselerasi GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun Niagara System dari satu atau lebih Emitter menggunakan modul Spawn, Initialize, Update, dan Render.</p>
  <h4>Poin bahasan</h4><p>Perbedaan peran Niagara System (aset yang ditempatkan di level) dibanding Emitter (cetak biru satu lapis partikel); empat fase eksekusi utama yaitu System/Emitter Spawn, Particle Spawn, Particle Update, dan Renderer (Sprite, Ribbon, Mesh).</p>
  <h4>Definisi &amp; notasi</h4><p>Niagara adalah sistem efek visual (VFX) generasi terbaru UE5 berbasis graf modular terprogram yang menggantikan Cascade dan mendukung simulasi CPU maupun GPU compute shader secara langsung (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pembuatan efek percikan las sederhana: (1) buat Niagara System baru dari template Fountain, (2) ubah Spawn Rate menjadi Spawn Burst 25 partikel, (3) aktifkan gravitasi dan tumbukan sederhana, (4) pakai Sprite Renderer dengan warna memudar oranye ke transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu ledakan besar biasanya dirangkai di satu Niagara System berisi 3 Emitter berbeda: kilatan cahaya inti (durasi 0,15 detik), percikan api cepat (durasi 0,8 detik), dan gumpalan asap lambat (durasi 2,5 detik). Latihan: urutkan 4 tahap dasar siklus hidup partikel dalam satu Niagara Emitter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode HLSL kustom lanjutan di dalam Niagara Scratch Pad.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan umpan balik visual benturan yang dideteksi fisika Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk ribuan partikel asap transparan besar menutupi layar penuh sehingga kartu grafis tersedak oleh pixel overdraw.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi User Parameter Niagara dengan Blueprint dan C++</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan ukuran, warna, atau intensitas api secara langsung mengikuti kondisi fisika dan permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekspos User Parameter di Niagara System lalu memperbaruinya dari Blueprint/C++ melalui NiagaraComponent.</p>
  <h4>Poin bahasan</h4><p>Manfaat tidak membuat 10 aset Niagara berbeda hanya untuk mengganti warna laser; nama variabel wajib diawali User.; pemanggilan SetVariableLinearColor atau SetVariableFloat pada NiagaraComponent.</p>
  <h4>Definisi &amp; notasi</h4><p>User Parameter Niagara bertindak sebagai antarmuka dinamis yang memungkinkan Blueprint atau C++ mengendalikan properti simulasi partikel secara real-time tanpa menggandakan aset VFX (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah integrasi: (1) buat variabel User.FlameColor dan User.Intensity di panel Parameters Niagara, (2) hubungkan variabel tersebut ke modul Color dan Spawn Rate Emitter, (3) ubah nilainya dari Blueprint lewat fungsi Set Niagara Variable.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah obor sihir menggunakan satu aset NS_MagicTorch. Saat pemain menukar elemen dari api ke es, Blueprint cukup mengubah nilai User.FlameColor dari oranye ke biru muda dalam satu baris panggilan. Latihan: sebutkan 3 parameter VFX yang sangat berguna diekspos melalui User Parameter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi data fluid 3D masif Niagara Fluids.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pola desain dinamis serupa Dynamic Material Instance Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nama User Parameter di editor Niagara tanpa memperbarui nama string di skrip C++ sehingga efek berhenti bereaksi.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Niagara, MetaSounds, dan Optimasi VFX</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan efek suara dan visual dalam satu momen ledakan dengan tetap menjaga batas keamanan kinerja GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaktifkan Scalability Effect Type pada Niagara, mengatur Fixed Bounds pada GPU Emitter, dan menyelaraskan waktu pemicu suara.</p>
  <h4>Poin bahasan</h4><p>Mengapa GPU Emitter wajib menggunakan Fixed Bounds agar tidak menghilang tiba-tiba saat kamera menoleh (frustum culling); pentingnya Niagara Effect Type untuk membatasi jarak tampil dan jumlah maksimum partikel serentak.</p>
  <h4>Definisi &amp; notasi</h4><p>Niagara Effect Type mengatur aturan skalabilitas dan batas jumlah instance VFX aktif secara global sehingga adegan pertempuran ramai tidak melampaui anggaran performa frame GPU (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist VFX siap produksi: (1) pasang Fixed Bounds pada seluruh GPU Emitter, (2) pilih Effect Type yang sesuai (misalnya jarak tampil maksimum 4.000 UU untuk percikan kecil), (3) picu Niagara dan MetaSound secara serentak lewat satu fungsi dampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika 30 ledakan kecil terjadi di ujung peta yang jauh dari kamera, Niagara Effect Type otomatis memangkas laju partikel jauh dan menjaga laju bingkai tetap stabil pada 60 FPS. Latihan: jelaskan mengapa GPU Emitter wajib memiliki Fixed Bounds yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengemasan efek sinematik offline di Sequencer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar presentasi visual-audio lengkap sebelum masuk ke UMG dan Visualisasi Arsitektur Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai simulasi GPU untuk partikel kecil yang membutuhkan pembacaan balik posisi tabrakan ke skrip gameplay CPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bab 15: Antarmuka UMG, Common UI, dan Visualisasi Arsitektur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan antarmuka pengguna dengan Unreal Motion Graphics (UMG), dukungan multi-input Common UI, serta penerapan khusus untuk aplikasi visualisasi arsitektur interaktif.</p>
  <details>
  <summary><h3>A. Widget Blueprint, Canvas Panel, dan Anchor Responsif</h3></summary>
  <p><strong>Catatan:</strong> Membangun HUD dan menu utama yang tetap proporsional rapi di monitor laptop 16:9, layar ultrawide 21:9, maupun layar TV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Canvas Panel, Horizontal/Vertical Box, Size Box, dan penjangkaran (Anchors) secara terstruktur.</p>
  <h4>Poin bahasan</h4><p>Mengapa menaruh seluruh tombol secara bebas memakai Canvas Panel bersarang berat untuk digambar ulang; keunggulan Vertical/Horizontal Box dan Overlay; cara kerja titik Anchor sudut dan tengah layar.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Motion Graphics (UMG) adalah kerangka antarmuka pengguna berbasis Widget Blueprint di UE5 yang mendukung tata letak responsif, animasi UI, serta pengikatan data ke Blueprint dan C++ (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tata letak bersih: (1) gunakan satu Canvas Panel akar atau Overlay utama saja, (2) pasang Anchor di pojok kiri atas untuk bilah nyawa dan pojok kanan atas untuk peta mini, (3) bungkus kelompok tombol menu memakai Vertical Box agar jarak seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tampilan diuji dari resolusi 1920×1080 ke layar ultrawide 3440×1440, bilah nyawa yang dijangkarkan ke sudut kiri atas tetap rapi menempel 40 piksel dari tepi tanpa melayang ke tengah layar. Latihan: tentukan Anchor dan panel wadah tepat untuk membuat barisan 5 tombol menu jeda di tengah layar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem desain komponen produk web umum (dibahas pada Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data Event Dispatcher Bab 4.D ke tampilan visual pemain.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan puluhan kotak tombol secara manual dengan koordinat piksel tetap di resolusi 1080p sehingga terpotong pada monitor 720p.</p>
  </details>
  <details>
  <summary><h3>B. Event-Driven UI vs Property Binding dan Optimasi UMG</h3></summary>
  <p><strong>Catatan:</strong> Menjaga antarmuka tetap ringan tanpa menghitung ulang teks dan persentase darah setiap bingkai tanpa henti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti fungsi Property Binding otomatis yang terus berjalan di Tick dengan pembaruan berbasis event (Delegate/Dispatcher).</p>
  <h4>Poin bahasan</h4><p>Mengapa fitur Create Binding bawaan UMG kerap memboroskan waktu CPU karena terpanggil 60 kali per detik meski nilai tidak berubah; penggunaan widget Invalidation Box dan Retainer Box untuk elemen HUD statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola UI berbasis peristiwa (event-driven UI) hanya memperbarui tampilan teks atau bilah progres saat data sumber benar-benar memancarkan sinyal perubahan, sehingga menghemat overhead CPU antarmuka (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur migrasi ke event-driven: (1) hapus fungsi Binding otomatis dari properti TextBlock skor, (2) pada Event Construct widget, lakukan Bind Event ke OnScoreChanged milik PlayerState, (3) perbarui teks hanya ketika event itu terpanggil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada menu jeda dengan 30 label angka statistik, mengganti Property Binding otomatis menjadi pembaruan satu kali saat menu dibuka langsung memangkas pemrosesan UI dari puluhan panggilan per bingkai menjadi tepat satu kali. Latihan: jelaskan keunggulan Invalidation Box untuk bagian HUD yang jarang berubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit aksesibilitas web WCAG (dibahas pada Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menerapkan pola Observer Bab 4.D secara nyata di lapisan antarmuka UMG.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan perintah Cast To dan manipulasi string panjang di dalam fungsi Binding UMG yang dijalankan setiap bingkai.</p>
  </details>
  <details>
  <summary><h3>C. Common UI untuk Navigasi Gamepad, Mouse, dan Konsol</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan antarmuka tunggal yang terasa alami baik dikendalikan memakai mouse PC maupun tombol D-Pad kontroler konsol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Common Activatable Widget, lapisan tumpukan UI (Widget Stack), serta ikon tombol otomatis sesuai perangkat input.</p>
  <h4>Poin bahasan</h4><p>Tantangan umum saat fokus tombol gamepad hilang setelah pengguna mengklik area kosong; peran CommonUI Plugin dalam mengelola lapisan Modal/Menu/HUD dan pergantian ikon tombol (Enter vs tombol A Xbox vs tombol Cross PlayStation).</p>
  <h4>Definisi &amp; notasi</h4><p>Common UI adalah plugin resmi UE5 yang menangani pengelolaan fokus input lintas platform, tumpukan layar antarmuka, dan adaptasi ikon kontroler secara otomatis bagi gim PC maupun konsol (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah arsitektur menu rapi: (1) bangun setiap halaman menu sebagai turunan Common Activatable Widget, (2) tumpuk layar menggunakan Common Activatable Widget Stack sehingga tombol Kembali/B otomatis menutup layar paling atas, (3) tentukan widget fokus awal lewat Get Desired Focus Target.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain konsol membuka menu Inventaris lalu menekan tombol Kembali pada gamepad, Widget Stack otomatis menutup menu dan mengembalikan kontrol kamera tanpa meninggalkan kursor mouse tersangkut di layar. Latihan: sebutkan 2 masalah klasik navigasi gamepad yang diselesaikan oleh Common UI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi panduan merek tombol resmi Sony/Nintendo.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kebutuhan antarmuka build PC dan konsol pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menangani tumpukan 5 lapisan menu popup memakai puluhan variabel bool IsMenuOpen yang saling bertentangan.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus: Configurator Visualisasi Arsitektur (ArchViz)</h3></summary>
  <p><strong>Catatan:</strong> Merancang aplikasi penjelajahan bangunan interaktif yang memungkinkan klien mengganti material lantai dan waktu matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan Data Asset material, Data Layers tata ruang, widget UMG minimalis, dan slider sudut matahari Lumen.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kebutuhan klien arsitektur (keakuratan warna material, kesederhanaan navigasi kamera, kualitas pencahayaan alami) dibanding pemain gim aksi; alur kerja ekspor aplikasi EXE siap kirim tanpa perlu instalasi Editor.</p>
  <h4>Definisi &amp; notasi</h4><p>Visualisasi arsitektur real-time (ArchViz) di UE5 memanfaatkan fidelitas Lumen dan Nanite serta antarmuka UMG terhubung Data Asset untuk mempresentasikan pilihan desain bangunan secara interaktif (Epic Games, 2024; Wright dan Narkowicz, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan configurator sederhana: (1) buat daftar varian lantai/dinding pada Data Asset, (2) siapkan tombol ikon di tepi bawah UMG untuk memanggil Set Material pada aktor ruangan, (3) tambahkan slider waktu 06.00 sampai 18.00 yang memutar rotasi Directional Light.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat presentasi kepada calon pembeli rumah, arsitek cukup menggeser satu slider untuk menunjukkan cahaya pagi masuk ke ruang makan sekaligus membandingkan opsi lantai kayu gelap dibanding marmer krem secara instan. Latihan: rancang 4 fitur interaksi UMG yang paling bernilai dalam sebuah tur virtual apartemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi perhitungan rencana anggaran biaya konstruksi teknik sipil.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Lumen Bab 9, Material Instance Bab 10.B, dan Data Layers Bab 7.E ke satu aplikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan puluhan tombol teknis kompleks di layar presentasi arsitektur yang justru membingungkan klien non-teknis.</p>
  </details>
  <details>
  <summary><h3>E. Widget 3D (World Space) dan Animasi Transisi UI</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan label nama ruangan, petunjuk interaksi, atau panel kontrol mesin langsung di dalam ruang 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Widget Component pada mode World atau Screen beserta animasi UMG (Fade/Slide) sederhana.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mode Screen (selalu menghadap kamera, tajam, tidak tertutup tembok) dengan mode World (berada fisik di ruang 3D seperti layar monitor di meja); penggunaan animasi Widget Timeline pendek 0,2 sampai 0,3 detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Widget Component membungkus Widget Blueprint UMG sebagai komponen Actor 3D sehingga antarmuka dapat ditampilkan pada layar komputer virtual, papan petunjuk, atau penanda mengambang di atas objek interaktif (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penempatan aman: (1) atur Draw Size sesuai rasio desain widget, (2) untuk label petunjuk pintu interaktif, matikan widget ketika jarak pemain lebih dari 500 UU guna menghemat biaya render, (3) pakai animasi transisi lembut berdurasi 0,25 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Di atas pintu ruang rapat pada model gedung virtual, sebuah Widget Component menampilkan teks ruangan yang berubah menjadi hijau saat kosong dan merah saat dipakai tanpa memerlukan pengeditan tekstur berulang. Latihan: bedakan skenario pemakaian Widget Component mode Screen dibanding mode World.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan UI berbasis headset VR stereoskopis khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan antarmuka sebelum memasuki replikasi jaringan multiplayer Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang 100 Widget Component berresolusi tinggi selalu aktif di seluruh kota hingga menguras waktu gambar GPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Bab 16: Replikasi Jaringan Dasar dan Multiplayer Client-Server</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan arsitektur multiplayer berbasis otoritas server (server-authoritative) di UE5, replikasi properti, RPC, serta perhitungan anggaran lebar pita jaringan.</p>
  <details>
  <summary><h3>A. Arsitektur Client-Server dan Otoritas Server</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan utama bahwa server selalu menjadi sumber kebenaran tunggal untuk mencegah kecurangan dan desinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Dedicated Server, Listen Server, serta peran pemeriksaan HasAuthority() sebelum mengubah data penting.</p>
  <h4>Poin bahasan</h4><p>Mengapa klien hanya mengirim niat aksi dan menampilkan prediksi visual sementara server memvalidasi hasil akhir (kerusakan, skor, item); cara menguji 2 sampai 3 pemain lokal sekaligus di dalam Play In Editor (Net Mode).</p>
  <h4>Definisi &amp; notasi</h4><p>Model jaringan UE5 bersifat server-authoritative di mana server mengelola simulasi utama, memvalidasi perubahan status penting, dan menyebarkan (replicate) hasilnya ke seluruh klien terhubung (Gregory, 2018; Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keamanan dasar: (1) selalu jalankan logika pengurangan nyawa, pemberian koin, dan pemunculan barang di server (cek HasAuthority), (2) gunakan opsi Play As Listen Server atau Play As Client dengan Number of Players = 2 saat menguji di Editor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah klien mencoba mengklaim telah mengenai musuh tanpa validasi jarak dan arah di server, server berwenang menolak kerusakan tersebut sehingga menjaga keadilan pertandingan bagi semua pemain. Latihan: jelaskan perbedaan antara Listen Server dan Dedicated Server untuk gim kooperasi 4 pemain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas infrastruktur orkestrasi server cloud global atau anti-cheat tingkat kernel.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali pemisahan GameMode (server-only) dan GameState Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung dan mengesahkan perubahan skor atau koin langsung di perangkat klien tanpa verifikasi otoritas server.</p>
  </details>
  <details>
  <summary><h3>B. Replikasi Aktor dan Properti (UPROPERTY Replicated &amp; RepNotify)</h3></summary>
  <p><strong>Catatan:</strong> Menyinkronkan posisi objek, status pintu terbuka, dan bilah nyawa dari server menuju seluruh layar pemain secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaktifkan bReplicates, menandai properti dengan Replicated atau ReplicatedUsing (RepNotify), dan mendaftarkannya di GetLifetimeReplicatedProps.</p>
  <h4>Poin bahasan</h4><p>Alasan nilai yang berubah di server tidak otomatis tampak di klien kecuali didaftarkan eksplisit; keunggulan RepNotify (OnRep_Fungsi) agar klien langsung memutar suara atau animasi tepat saat nilai terbaru tiba dari jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Properti replikasi di UE5 didaftarkan dalam metode GetLifetimeReplicatedProps memakai makro DOREPLIFETIME sehingga perubahan nilai di server dikirimkan secara otomatis ke klien yang relevan (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah replikasi satu status pintu: (1) aktifkan bReplicates = true pada konstruktor Actor pintu, (2) tandai variabel bool bIsOpen dengan UPROPERTY(ReplicatedUsing = OnRep_IsOpen), (3) tulis fungsi OnRep_IsOpen untuk memutar animasi pintu di klien.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika seorang pemain menekan sakelar di server dan bIsOpen berubah menjadi true, seluruh klien lain otomatis menerima nilai terbaru lalu menjalankan OnRep_IsOpen secara bersamaan untuk membuka pintu di layar masing-masing. Latihan: sebutkan 3 langkah wajib agar variabel C++ ikut tereplikasi dari server ke klien.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem kompresi bit-stream kustom Replication Graph tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembaruan status ke tampilan HUD UMG Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyalakan bReplicates pada kelas Actor induk sehingga seluruh fungsi RepNotify di dalamnya tidak pernah berjalan di klien.</p>
  </details>
  <details>
  <summary><h3>C. Remote Procedure Calls (RPC): Server, Client, dan Multicast</h3></summary>
  <p><strong>Catatan:</strong> Mengirim perintah tindakan sesaat antar komputer seperti menembakkan senjata atau memicu ledakan di semua layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan UFUNCTION(Server), UFUNCTION(Client), dan UFUNCTION(NetMulticast) beserta penanda Reliable dan Unreliable.</p>
  <h4>Poin bahasan</h4><p>Syarat kepemilikan (Ownership) agar Server RPC berhasil terpanggil dari klien; kapan wajib memakai Reliable (aksi penting jarang seperti membeli item atau akhir ronde) dibanding Unreliable (efek visual kosmetik atau pembaruan posisi frequent).</p>
  <h4>Definisi &amp; notasi</h4><p>Remote Procedure Call (RPC) di UE5 adalah panggilan fungsi jaringan yang dieksekusi di mesin berbeda dari pemanggilnya melalui tiga arah utama: Server, Client pemilik, dan NetMulticast ke semua klien relevan (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: (1) gunakan Server Reliable untuk meminta server melakukan aksi penting (misalnya buka peti), (2) gunakan Client Reliable untuk mengirim umpan balik pribadi (misalnya pesan inventaris penuh), (3) gunakan NetMulticast Unreliable untuk memicu percikan kosmetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencegah penyalahgunaan jaringan, membanjiri panggilan Server Reliable di dalam Event Tick dapat memutus koneksi klien karena antrean penuh. Letakkan selalu efek kosmetik berulang di Unreliable atau RepNotify. Latihan: tentukan jenis RPC (Server/Client/Multicast dan Reliable/Unreliable) untuk permintaan menukar senjata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi NAT punch-through atau sesi lobi Steamworks SDK.</p>
  <h4>Keterkaitan</h4><p>Menjaga sinkronisasi audio MetaSounds dan Niagara Bab 14 pada sesi daring.</p>
  <h4>Kesalahan umum</h4><p>Memanggil NetMulticast langsung dari komputer klien biasa alih-alih meminta Server terlebih dahulu sehingga pemain lain tidak pernah melihat aksinya.</p>
  </details>
  <details>
  <summary><h3>D. Relevansi Jaringan, Net Update Frequency, dan Anggaran Bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Mencegah server kelebihan beban dengan membatasi seberapa sering objek disinkronkan dan siapa yang berhak menerimanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel NetCullDistanceSquared, NetUpdateFrequency, serta menghitung estimasi kebutuhan bandwidth per klien.</p>
  <h4>Poin bahasan</h4><p>Konsep Net Relevancy (pemain di ujung kota tidak perlu menerima pembaruan peti kecil di dalam ruangan lain); pengurangan frekuensi pembaruan untuk objek lambat dibanding karakter utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Relevansi jaringan dan NetUpdateFrequency menentukan kapan serta seberapa sering server mengirimkan paket pembaruan status sebuah Actor ke klien guna menjaga konsumsi lebar pita tetap terkendali (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh perhitungan anggaran: 20 Actor tereplikasi dengan muatan rata-rata 64 byte per pembaruan pada frekuensi 30 Hz menghasilkan 20 × 64 × 30 = 38.400 byte/detik (37,50 KiB/detik atau 307,2 kbps) per klien.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan NetUpdateFrequency kipas angin hiasan dari 100 Hz bawaan menjadi 5 Hz langsung memangkas lalu lintas paket jaringan hingga 95% tanpa mengurangi kenyamanan visual sama sekali. Latihan: hitung bandwidth dalam byte/detik dan kbps bila 10 Actor mengirim 48 byte pada 20 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi server khusus ratusan pemain battle royale (Replication Graph/Iris).</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin efisiensi sistem sebelum proses Profiling Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ratusan item kecil tetap tereplikasi ke semua klien di seluruh peta pada frekuensi maksimum 100 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Debugging Multiplayer dan Antisipasi Latensi (Ping)</h3></summary>
  <p><strong>Catatan:</strong> Menguji perilaku gim dalam kondisi koneksi lambat dunia nyata bukan hanya jaringan lokal komputer berlatensi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Network Emulation di Editor untuk menyimulasikan lag 100 ms dan kehilangan paket (packet loss) ringan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan uji coba di localhost (ping 0 ms) dengan koneksi internet rumah nyata (ping 50 sampai 150 ms); gejala rubber-banding dan kegunaan prediksi bawaan CharacterMovementComponent.</p>
  <h4>Definisi &amp; notasi</h4><p>Network Emulation pada Play In Editor UE5 menyimulasikan keterlambatan pengiriman paket (latency) dan kehilangan paket guna mengungkap bug sinkronisasi sejak tahap pengembangan lokal (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji jaringan aman: (1) aktifkan Network Emulation dengan profil Average (lag ~75 ms dan packet loss 1–2%), (2) uji aksi cepat seperti melompat, menembak, dan mengambil item oleh klien non-host, (3) pastikan tidak ada objek tertinggal atau ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Bug di mana dua pemain saling menekan tombol ambil pada koin yang sama dan keduanya mendapatkan uang hanya terlihat saat diuji memakai Network Emulation 80 ms. Menambahkan kunci otoritas server langsung menyelesaikan masalah ganda tersebut. Latihan: sebutkan 2 bug jaringan yang jarang tampak pada pengujian ping 0 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik lag compensation rewind hitbox tingkat lanjut untuk gim shooter kompetitif.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan jaringan sebelum masuk ke profiling kinerja menyeluruh Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji permainan dalam mode Standalone tunggal lalu baru menemukan error replikasi sesaat sebelum peluncuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Bab 17: Profiling Unreal Insights, Debugging, dan Optimasi Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pengembang dengan instrumen pengukuran resmi UE5 (Stat Commands, Unreal Insights, GPU Visualizer) untuk menemukan dan menuntaskan titik lambat secara berbasis bukti.</p>
  <details>
  <summary><h3>A. Stat Commands Cepat: Unit, FPS, Memory, dan RHI</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis secara instan apakah proyek sedang terikat oleh logika CPU (Game Thread), GPU, atau pengiriman render (Draw Thread).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca perintah konsol stat unit, stat fps, stat gpu, dan stat memory di dalam build Development.</p>
  <h4>Poin bahasan</h4><p>Empat angka penting pada stat unit: Frame (total waktu bingkai), Game (CPU logika/skrip/fisika), Draw (CPU persiapan perintah render), dan GPU (waktu kartu grafis menggambar piksel); cara mengenali pihak mana yang paling lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Perintah stat unit di konsol Unreal Engine memisahkan waktu per bingkai menjadi Game Thread, Draw Thread, dan GPU sehingga pengembang dapat mengidentifikasi hambatan utama secara langsung (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan diagnosis cepat terhadap anggaran 60 FPS (16,67 ms): bila Frame 25 ms, Game 6 ms, Draw 7 ms, dan GPU 24 ms, maka bottleneck jelas berada di kartu grafis (misalnya Lumen/bayangan/overdraw), bukan di skrip C++ maupun Blueprint.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah level hutan tampak patah-patah di 32 FPS (31,25 ms). Pemeriksaan stat unit menunjukkan Game Thread hanya 5 ms sementara GPU memakan 30 ms. Fokus optimasi segera diarahkan pada Foliage culling dan resolusi bayangan, bukan menghapus skrip AI. Latihan: tentukan thread bottleneck jika Game = 22 ms, Draw = 8 ms, dan GPU = 11 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat profiling GPU perangkat keras milik produsen kartu grafis pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menggunakan acuan anggaran waktu bingkai dari Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengukur kecepatan permainan akhir memakai angka FPS di jendela Editor sambil membiarkan Outliner dan Blueprint terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Unreal Insights: Melacak Timeline CPU dan Lonjakan Frame</h3></summary>
  <p><strong>Catatan:</strong> Melihat secara tajam fungsi C++, Blueprint, atau fisika mana yang menyebabkan patah-patah sesaat (hitch/spike).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam jejak trace menggunakan Unreal Insights pada build mandiri lalu memeriksa Timing Insights dan Memory Insights.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Unreal Insights dibanding stat command sederhana (merekam riwayat ratusan bingkai per mikrodetik lintas thread CPU); cara membaca grafik batang merah lonjakan bingkai dan menemukan panggilan fungsi terlama.</p>
  <h4>Definisi &amp; notasi</h4><p>Unreal Insights adalah sistem telemetri dan profiling resmi UE5 yang merekam aktivitas thread CPU, alokasi memori, serta waktu pemuatan aset dengan overhead sangat rendah untuk analisis performa mendalam (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis hitch: (1) jalankan build Development dengan argumen pelacakan -trace=cpu,frame,mem, (2) buka rekaman .utrace di aplikasi Unreal Insights, (3) klik lonjakan bingkai tertinggi di garis waktu lalu perbesar blok fungsi terbesar pada Game Thread.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain memasuki gerbang kota, terjadi jeda beku 180 ms. Rekaman Unreal Insights langsung menunjuk satu aktor dekoratif yang memuat sinkron tekstur 4K secara tiba-tiba di BeginPlay. Mengubahnya ke pemuatan asinkron langsung melenyapkan hitch. Latihan: urutkan 3 langkah dasar mengambil jejak trace di Unreal Insights.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan makro TRACE_CPUPROFILER_EVENT_SCOPE kustom tingkat mesin inti.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengukuran cepat stat unit Subbab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Menebak-nebak penyebab lag dan mengoptimalkan fungsi kecil yang hanya memakan 0,1 ms padahal hambatan asli memakan 14 ms.</p>
  </details>
  <details>
  <summary><h3>C. GPU Visualizer dan Audit Bottleneck Pencahayaan</h3></summary>
  <p><strong>Catatan:</strong> Membedah rincian biaya setiap lintasan gambar (BasePass, Lumen, Virtual Shadow Maps, PostProcess) dalam milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuka jendela GPU Visualizer (Ctrl+Shift+,) dan membaca pohon biaya render dari terbesar hingga terkecil.</p>
  <h4>Poin bahasan</h4><p>Arti masing-masing lintasan utama: BasePass (geometri dan material), ShadowDepths/VSM (bayangan), LumenSceneLighting, dan Translucency; cara menentukan prioritas optimasi visual tanpa merusak estetika utama.</p>
  <h4>Definisi &amp; notasi</h4><p>GPU Visualizer di UE5 merinci waktu eksekusi setiap lintasan rendering (render pass) pada satu bingkai tunggal sehingga seniman teknis dapat menekan biaya pencahayaan dan shader secara tepat sasaran (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) tekan Ctrl+Shift+, saat berada di sudut pandang paling berat di level, (2) urutkan lintasan terbesar, (3) jika Translucency atau PostProcess besar pangkas partikel/overdraw; jika VSM besar periksa jarak lampu dan objek bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sudut ruang konferensi, GPU Visualizer memperlihatkan lintasan Lights dan VSM memakan 11 ms dari total 19 ms karena dua lampu Rect Light berbayangan sangat besar saling menumpuk. Mematikan bayangan salah satu lampu dekoratif langsung menurunkan total waktu bingkai ke 13 ms (aman 60 FPS). Latihan: sebutkan 3 lintasan GPU yang paling sering menjadi penyumbang biaya terbesar di UE5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debugging buffer piksel shader mendalam di RenderDoc.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan optimasi Lumen Bab 9 dan efek partikel Niagara Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan resolusi seluruh tekstur karakter utama padahal biaya terbesar sebenarnya berasal dari overdraw kaca dan bayangan lampu.</p>
  </details>
  <details>
  <summary><h3>D. Reference Viewer, Size Map, dan Manajemen Memori Aset</h3></summary>
  <p><strong>Catatan:</strong> Menemukan dan memutus rantai referensi keras tersembunyi yang membengkakkan RAM dan waktu buka level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca Reference Viewer dan Size Map untuk melacak aset besar yang ikut termuat tidak sengaja bersama Blueprint ringan.</p>
  <h4>Poin bahasan</h4><p>Cara kerja Reference Viewer memetakan panah masuk dan keluar antar aset; cara Size Map menampilkan ukuran memori total beserta turunannya dalam bentuk kotak proporsional; strategi pemutusan menggunakan Soft Object Reference.</p>
  <h4>Definisi &amp; notasi</h4><p>Reference Viewer dan Size Map di UE5 memvisualisasikan ketergantungan antar-aset beserta jejak ukuran memori gabungannya guna mencegah pemuatan aset berlebih (hard reference bloat) (Epic Games, 2024; Romero dan Sewell, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit memori: (1) klik kanan Blueprint karakter utama di Content Browser lalu pilih Size Map, (2) cari kotak terbesar yang tidak relevan (misalnya senjata bos akhir), (3) ganti referensi kelas keras menjadi Soft Class Reference lalu muat secara asinkron saat dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Melalui Size Map, tim menemukan bahwa menu utama berukuran 1,2 GiB hanya karena tombol Mulai memegang referensi keras ke BP_Player yang menarik seluruh 30 tekstur senjata. Memindahkannya ke Soft Reference memangkas ukuran muat menu utama ke 120 MiB. Latihan: jelaskan perbedaan antara Hard Reference dan Soft Reference dalam pemuatan aset.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen memori manual tingkat alokator OS.</p>
  <h4>Keterkaitan</h4><p>Memperkuat praktik komunikasi Interface Bab 2.D agar bebas ketergantungan keras.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan puluhan variabel aset referensi keras di GameInstance sehingga seluruh isi gim dimuat ke RAM sejak detik pertama.</p>
  </details>
  <details>
  <summary><h3>E. C++ Debugging, Call Stack, dan Log Kategoris</h3></summary>
  <p><strong>Catatan:</strong> Menangkap bug crash native C++ secara cepat menggunakan simbol debug, Breakpoint IDE, dan kategori UE_LOG teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan kategori log kustom (DECLARE_LOG_CATEGORY_EXTERN), memeriksa Call Stack saat crash, dan menulis tes fungsional dasar.</p>
  <h4>Poin bahasan</h4><p>Cara membaca laporan Crash Reporter UE5; perbedaan tingkat log (Display, Warning, Error, Fatal); manfaat makro ensure() untuk memberi peringatan tanpa menghentikan permainan saat pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem logging UE_LOG dan makro ensure() memungkinkan pencatatan diagnostik terkategori yang mudah difilter di Output Log serta dikompilasi keluar secara bersih pada build Shipping (Epic Games, 2024; Li, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah debugging aman: (1) buat kategori log tersendiri misalnya LogMyGame agar tidak tenggelam di ribuan log mesin, (2) gunakan ensure(IsValid(Target)) untuk menangkap kondisi tak wajar, (3) selalu simpan berkas simbol debug (.pdb) dari setiap build rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika seorang penguji melaporkan crash pada misi ke-3, membaca berkas log dengan kategori LogMyGame dan mencocokkan berkas .pdb langsung menunjukkan nomor baris pointer kosong di fungsi SerangMusuh. Latihan: jelaskan perbedaan fungsi assert check() dibanding ensure() saat pengujian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengumpulan telemetri crash server daring eksternal (Sentry/Backtrace).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kestabilan akhir kode sebelum tahap Cooking dan Packaging Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai makro check() pada kondisi data opsional hingga aplikasi langsung crash di komputer penguji alih-alih memberi peringatan aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Bab 18: Cooking, Packaging, dan Penerbitan PC serta Konsol</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu tahap akhir mengubah proyek Unreal Engine 5 menjadi paket rilis siap distribusi pada PC dan konsol melalui proses Build, Cook, Stage, dan Pak.</p>
  <details>
  <summary><h3>A. Pipa Build Unreal: Compile, Cook, Stage, Pak, dan Archive</h3></summary>
  <p><strong>Catatan:</strong> Memahami apa yang sebenarnya dikerjakan Unreal Automation Tool (UAT) saat mengemas proyek menjadi berkas siap main.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi build Development (untuk QA dan profiling) dibanding Shipping (tanpa console cheat dan optimal penuh).</p>
  <h4>Poin bahasan</h4><p>Arti tahap Cooking (mengubah aset Editor menjadi format optimal khusus platform target), Staging (menyusun struktur folder akhir), dan Pak/IoStore (membungkus ratusan ribu file menjadi arsip cepat muat); alasan build Shipping wajib diuji ulang penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur pengemasan UE5 dijalankan oleh Unreal Automation Tool (UAT) melalui perintah BuildCookRun yang mencakup kompilasi kode, proses cooking aset per platform, staging, dan pembungkusan arsip distribusi (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baris perintah standar UAT: jalankan Engine/Build/BatchFiles/RunUAT.bat (Windows) atau RunUAT.sh (macOS/Linux) dengan argumen BuildCookRun beserta lokasi berkas .uproject dan parameter -clientconfig=Development atau Shipping.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proses uji coba akhir, tim selalu memaketkan build Development terlebih dahulu agar penguji masih bisa menjalankan stat unit bila menemukan penurunan FPS, lalu mengemas build Shipping bebas perintah konsol untuk publik. Latihan: urutkan 4 tahap utama pipa pengemasan Unreal Engine dari kode hingga arsip akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan server CI/CD Jenkins atau GitHub Actions korporat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh hasil optimasi Bab 17 ke dalam paket produksi nyata.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim build Shipping kepada pemain tanpa pernah mengujinya sendiri di luar Unreal Editor.</p>
  </details>
  <details>
  <summary><h3>B. Pengaturan Packaging, Daftar Peta, dan Prasyarat PC</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ukuran paket membengkak karena peta uji coba yang tidak terpakai ikut terbawa ke dalam rilis akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan List of maps to include in a packaged build, Default Game Map, ikon aplikasi, dan opsi prasyarat runtime Windows.</p>
  <h4>Poin bahasan</h4><p>Pentingnya mencentang daftar peta resmi di Project Settings agar peta pengujian sementara tidak ikut di-cook; fungsi Include Prerequisites (DirectX/Visual C++ Redistributable) untuk komputer pemain baru; pengaturan resolusi jendela dan layar penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaturan Packaging UE5 menentukan peta mana saja yang disiapkan dalam arsip akhir, format bundel IoStore/Pak, serta kelengkapan berkas prasyarat sistem operasi agar aplikasi dapat langsung berjalan di perangkat pengguna akhir (Epic Games, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist Packaging PC: (1) isi daftar peta resmi pada List of maps to include, (2) centang Create compressed cooked packages untuk menekan ukuran unduhan, (3) pastikan pilihan Use Pak File dan IoStore aktif, (4) sertakan paket prasyarat runtime.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah proyek pengujian menyimpan 12 peta eksperimen pencahayaan. Memasukkan hanya 4 peta resmi ke dalam daftar Cooking langsung memangkas waktu pemrosesan build dan mengurangi ukuran paket akhir hingga beberapa gigabita. Latihan: sebutkan 3 hal penting di Project Settings Packaging yang wajib diperiksa sebelum rilis PC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan tanda tangan sertifikat EV Windows Code Signing.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan tombol Keluar dan navigasi menu PC dari Bab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan daftar peta kosong sehingga mesin men-cook seluruh peta eksperimen lama dan aset sampah ke dalam build rilis.</p>
  </details>
  <details>
  <summary><h3>C. Gambaran Target Konsol dan Shader Pipeline Cache (PSO)</h3></summary>
  <p><strong>Catatan:</strong> Memahami tantangan khusus distribusi ke konsol generasi baru serta cara menghilangkan patah-patah kompilasi shader pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali alur lisensi SDK konsol resmi serta pentingnya pengumpulan Pipeline State Object (PSO) Caching.</p>
  <h4>Poin bahasan</h4><p>Alasan pengembangan PlayStation, Xbox, dan Nintendo Switch memerlukan pendaftaran pengembang resmi serta perangkat devkit terotorisasi; penyebab lag patah sesaat (shader compilation stutter) saat efek baru pertama kali muncul di PC DirectX 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Pipeline State Object (PSO) Caching merekam kombinasi keadaan shader sebelumnya sehingga aplikasi dapat melakukan prakompilasi di layar pemuatan awal alih-alih menimbulkan jeda saat permainan berlangsung (Epic Games, 2024; Akenine-Möller et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip mitigasi stutter di PC: (1) aktifkan opsi PSO precaching bawaan UE5 di Project Settings Rendering, (2) jalankan uji jalan penuh melewati seluruh efek partikel utama pada build uji coba, (3) pastikan layar pembuka memberi waktu persiapan singkat bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim aksi PC berteknologi DirectX 12, menyalakan PSO precaching menghilangkan lonjakan patah-patah 100 ms yang biasanya terjadi saat ledakan sihir pertama kali muncul di layar pemain baru. Latihan: jelaskan mengapa shader compilation stutter lebih terasa di PC dibanding di konsol seragam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membocorkan spesifikasi teknis rahasia (NDA) milik vendor konsol tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kendala pengalaman pengguna pertama yang sering terlewat pada pengujian Editor.</p>
  <h4>Kesalahan umum</h4><p>Mengira paket biner PC yang berjalan mulus di komputer pengembang otomatis memiliki performa seragam di semua variasi kartu grafis pengguna.</p>
  </details>
  <details>
  <summary><h3>D. Audit Ukuran Paket dan Pengelolaan Anggaran Distribusi</h3></summary>
  <p><strong>Catatan:</strong> Memantau komposisi ukuran berkas .pak/.utoc agar produk tetap ramping dan cepat diunduh pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan mengaudit porsi ukuran Tekstur, Mesh Nanite, Audio, serta Shader/Biner pada laporan cook.</p>
  <h4>Poin bahasan</h4><p>Cara membaca Cook Log dan daftar berkas terbesar hasil staging; menetapkan batas anggaran ukuran realistis bagi proyek indie PC atau presentasi ArchViz; menghapus aset demo atau tekstur 8K berlebihan yang tidak pernah terlihat dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit anggaran paket membandingkan ukuran aktual setiap kategori konten hasil proses Cook terhadap batas target distribusi guna menemukan aset pemboros ruang disk (Epic Games, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh anggaran proyek PC terpadu berbatas 12,0 GB: Tekstur terpakai 5,2 GB, Mesh/Nanite 3,1 GB, Audio MetaSounds 1,4 GB, dan Shader/Biner 1,3 GB sehingga total terpakai adalah 11,0 GB dengan sisa ruang cadangan 1,0 GB untuk pembaruan konten berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan Cook Log menemukan satu folder demo marketplace berisi 3 video intro 4K tidak terkompresi sebesar 2,4 GB yang tidak pernah diputar di permainan. Menghapus folder tersebut langsung mengamankan ruang cadangan proyek. Latihan: susun tabel rencana batas anggaran ukuran untuk aplikasi visualisasi arsitektur target 4 GB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengunduhan konten dinamis CDN bertingkat skala puluhan gigabita.</p>
  <h4>Keterkaitan</h4><p>Menyatukan efisiensi tekstur BC1/BC7 Bab 8.D dan audio Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan aset tekstur 8K penuh untuk cangkir kecil di sudut ruangan hingga membengkakkan ukuran instalasi aplikasi klien.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Produksi Akhir dan Peta Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen evaluasi akhir sebelum menyerahkan paket aplikasi kepada klien arsitektur, penerbit, atau toko digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi 8 dimensi mutu akhir mulai dari 0 galat fatal, target FPS stabil, kelengkapan UI multi-rasio, hingga paket Shipping bersih.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa rilis akhir (Map Check bersih, Size Map terkendali, PSO precaching aktif, Audio Concurrency aman, uji build Shipping di komputer bersih, cadangan simbol debug, catatan lisensi Fab/aset); jembatan menuju buku grafik/AI/jaringan lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan produksi akhir (shipping readiness) adalah status terverifikasi ketika seluruh aspek stabilitas kode, kinerja perangkat target, keamanan jaringan, dan integritas paket build telah melewati pengujian objektif di luar lingkungan Editor (Epic Games, 2024; Martin, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan akhir: (1) jalankan Map Check pada seluruh peta rilis, (2) uji instalasi dan jalankan paket Shipping pada komputer bersih yang tidak memiliki Unreal Editor, (3) verifikasi resolusi 1080p dan ultrawide beserta navigasi tombol Keluar, (4) arsipkan berkas simbol debug beserta catatan versi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menyerahkan aplikasi tur virtual apartemen kepada pengembang properti, tim meninjau 8 butir daftar periksa dan menemukan satu pintu kaca masih bisa ditembus kamera di sudut balkon. Perbaikan langsung selesai dan build akhir lulus uji tuntas. Latihan: gunakan checklist 8 dimensi ini untuk mengevaluasi satu proyek UE5 Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi pemasaran, trailer promosi, atau pengelolaan komunitas pascarilis.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 20 dan melengkapi perbandingan lintas mesin setelah Buku 19 (Unity).</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan folder proyek tanpa menyimpan cadangan versi kode sumber dan simbol debug (.pdb) tepat saat rilis perdana.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Kunci</h2>
<ul>
<li>Akenine-Möller, T., Haines, E., Hoffman, N., Pesce, A., Iwanicki, M., dan Hillaire, S. (2018). Real-Time Rendering (Edisi ke-4). CRC Press.</li>
<li>Epic Games. (2024). Unreal Engine 5 Documentation: Enhanced Input, Nanite, World Partition, MetaSounds, dan Build Operations. https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine ; https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine ; https://dev.epicgames.com/documentation/unreal-engine/metasounds-in-unreal-engine ; https://dev.epicgames.com/documentation/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine</li>
<li>Gamma, E., Helm, R., Johnson, R., dan Vlissides, J. (1994). Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley.</li>
<li>Gregory, J. (2018). Game Engine Architecture (Edisi ke-3). CRC Press.</li>
<li>Lengyel, E. (2011). Mathematics for 3D Game Programming and Computer Graphics (Edisi ke-3). Course Technology.</li>
<li>Li, Z. G. (2023). Unreal Engine 5 Game Development with C++ Scripting. Packt Publishing.</li>
<li>Martin, R. C. (2008). Clean Code: A Handbook of Agile Software Craftsmanship. Prentice Hall.</li>
<li>Nystrom, R. (2014). Game Programming Patterns. Genever Benning.</li>
<li>Romero, M., dan Sewell, B. (2022). Blueprints Visual Scripting for Unreal Engine 5 (Edisi ke-3). Packt Publishing.</li>
<li>Stroustrup, B. (2022). A Tour of C++ (Edisi ke-3). Addison-Wesley.</li>
<li>Wright, D., dan Narkowicz, K. (2022). Unreal Engine 5 Goes All-In on Dynamic Global Illumination with Lumen. Epic Games Tech Blog. https://www.unrealengine.com/tech-blog/unreal-engine-5-goes-all-in-on-dynamic-global-illumination-with-lumen</li>
</ul>
