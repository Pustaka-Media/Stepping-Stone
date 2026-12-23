<h1>Unity: C# dan Game Development</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Bidang:</strong> 08. Ilmu Komputer — Grafika, Antarmuka, dan Multimedia — Pengembangan Game</p>
<p><strong>Batas Cakupan:</strong> Pengembangan gim teknis dengan Unity (C#, arsitektur GameObject, Komponen, Prefab, siklus hidup MonoBehaviour, New Input System, simulasi fisika 3D/2D dan Raycast, Cinemachine, Animator State Machine dan Timeline, antarmuka uGUI dan TextMeshPro, Audio Mixer dan VFX partikel, AI NavMesh dan FSM, ScriptableObject dan penyimpanan JSON, debugging dan pengujian Unit Test, optimasi Profiler/Object Pooling/kompresi aset, pengantar AR Foundation dan XR Interaction Toolkit, studi kasus produksi studio indie Indonesia seperti Toge Productions, serta build dan penerbitan Android/iOS/PC). Buku ini tidak membahas teori game design seperti MDA, game loop, atau ekonomi faucet-sink (Buku 18), tidak membahas Unreal Engine, Blueprint, maupun C++ (Buku 20), tidak membahas sistem desain komponen antarmuka aplikasi umum (Buku 16), tidak membahas psikologi kognitif antarmuka produk (Buku 17), serta tidak membahas audit aksesibilitas web WCAG (Buku 14).</p>

<details>
<summary><h2>Bab 1: Ekosistem Unity, Arsitektur Mesin, dan Ruang Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan fondasi arsitektur Unity, instalasi versi LTS yang stabil, struktur direktori proyek, serta batas tanggung jawab teknis terhadap disiplin game design dan mesin lain.</p>
  <details>
  <summary><h3>A. Posisi Unity, Batas Cakupan, dan Alur Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ruang lingkup teknis pengembangan gim dengan Unity dan C# dibanding perancangan aturan atau mesin lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan implementasi pemrograman Unity terhadap desain mekanika dan arsitektur Unreal Engine sehingga fokus belajar terarah.</p>
  <h4>Poin bahasan</h4><p>Peran Unity sebagai mesin lintas platform (Android, iOS, PC, AR/VR); pembagian tanggung jawab antara kode C#, aset seni, dan konfigurasi editor; hubungan serah terima dengan dokumen desain gim; peta 18 bab buku.</p>
  <h4>Definisi &amp; notasi</h4><p>Game engine adalah kerangka kerja perangkat lunak yang menyatukan rendering, simulasi fisika, audio, animasi, dan manajemen memori dalam satu siklus eksekusi (Gregory, 2018; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur orientasi proyek: (1) pastikan spesifikasi desain inti dan metrik gerak telah disepakati sebelum membuka editor, (2) pilih target platform utama (mobile atau PC) serta pipeline render yang sesuai, (3) petakan kebutuhan paket tambahan seperti Input System atau TextMeshPro.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim 3 orang di studio indie Indonesia menerima dokumen desain gim aksi 2D dari Buku 18 dan menerjemahkannya ke Unity memakai bahasa C#, sementara proyek 3D berskala sinematik berat dengan Blueprint dan C++ berada di luar buku ini (Buku 20). Latihan: tuliskan 3 modul teknis utama yang perlu disiapkan dari satu dokumen desain sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori perancangan MDA, game loop, atau ekonomi faucet-sink (Buku 18) serta tidak membahas Unreal Engine, Blueprint, atau C++ (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang teknis langsung dari serah terima paket desain Buku 18 menuju penyiapan instalasi LTS di Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuat proyek Unity kosong dan menambah aset berat sebelum memahami platform target serta arsitektur skrip yang diperlukan.</p>
  </details>
  <details>
  <summary><h3>B. Unity Hub, Versi LTS, dan Modul Build Platform</h3></summary>
  <p><strong>Catatan:</strong> Memilih dan memasang rilis Unity yang stabil beserta perangkat lunak pendukung lintas platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Unity Hub, memasang versi Long-Term Support (LTS), serta menambahkan modul Android, iOS, atau PC sesuai kebutuhan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rilis LTS dibanding rilis Tech Stream eksperimental; instalasi modul Android SDK/NDK dan OpenJDK melalui Unity Hub; kebutuhan Xcode di macOS untuk iOS; manajemen ruang penyimpanan bagi cache proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Long-Term Support (LTS) adalah cabang rilis Unity yang menerima perbaikan bug dan stabilitas berkala tanpa perubahan API besar yang merusak proyek produksi (Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah instalasi bersih: (1) pasang Unity Hub resmi, (2) pilih versi LTS terbaru, (3) centang modul platform sasaran (Android Build Support beserta OpenJDK dan SDK/NDK Tools), (4) hubungkan editor kode seperti Visual Studio atau Rider untuk IntelliSense C#.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek gim Android yang ditargetkan rilis 6 bulan, memilih versi LTS mencegah perubahan perilaku fisika atau shader mendadak saat pembaruan kecil dipasang. Mengunduh modul Android di tengah proyek sering gagal bila versi SDK tidak serasi. Latihan: periksa daftar modul yang terpasang pada instalasi Unity Anda dan catat versi LTS yang aktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi lisensi perusahaan skala besar atau pemeliharaan server CI/CD Jenkins jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan lingkungan kerja stabil sebelum menyusun struktur folder proyek di Subbab 1.C dan paket ekspor di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rilis beta atau non-LTS untuk proyek produksi nyata sehingga rawan menghadapi bug mesin yang belum stabil.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Folder Proyek, Aset, dan Pengaturan Versi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kerapian berkas kode, tekstur, prefab, dan scene sejak hari pertama agar kolaborasi tim berjalan lancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hierarki folder standar Unity serta aturan pengabaian berkas (gitignore) untuk sistem kendali versi Git.</p>
  <h4>Poin bahasan</h4><p>Pemisahan folder Assets, Packages, dan ProjectSettings; alasan folder Library dan Temp wajib diabaikan pada Git; pengelompokan fitur vs jenis aset; penggunaan berkas meta untuk menjaga referensi UUID Unity.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas meta (berekstensi dot-meta) menyimpan pengenal unik (GUID) tiap aset yang dipakai scene dan prefab untuk merujuk objek secara stabil lintas perpindahan folder (Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengelolaan berkas: (1) pindahkan atau ganti nama aset hanya di dalam jendela Project Unity agar berkas meta ikut berpindah, (2) aktifkan mode Visible Meta Files dan Force Text Serialization, (3) abaikan folder Library, Temp, Obj, Build, dan Logs dalam repositori Git.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur folder rapi seperti Assets/_Project/Scripts, Assets/_Project/Prefabs, Assets/_Project/Scenes, dan Assets/_Project/Art memisahkan karya tim dari aset pihak ketiga. Menghapus berkas meta secara manual memutus tautan skrip dan tekstur pada puluhan prefab. Latihan: susun rancangan pohon folder 2 tingkat untuk proyek gim platformer 2D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perintah lanjutan rebase atau pemecahan konflik cabang Git berskala organisasi besar (dibahas di Rekayasa Perangkat Lunak).</p>
  <h4>Keterkaitan</h4><p>Melindungi keutuhan referensi Prefab dan Scene yang akan dipelajari mendalam di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan berkas gambar atau skrip melalui pengelola berkas sistem operasi tanpa menyertakan berkas meta pasangannya.</p>
  </details>
  <details>
  <summary><h3>D. Anatomi Editor Unity: Hierarchy, Scene, Inspector, Project</h3></summary>
  <p><strong>Catatan:</strong> Mengenal empat jendela kerja utama editor dan alur manipulasi objek visual secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan transformasi posisi, rotasi, dan skala di Scene view sambil memantau properti komponen pada Inspector.</p>
  <h4>Poin bahasan</h4><p>Fungsi Hierarchy sebagai pohon objek scene aktif; perbedaan jendela Scene (mode sunting) dan Game (pratinjau kamera); pemantauan Console untuk galat kompilasi; tombol Play Mode tint untuk mencegah perubahan tak sengaja.</p>
  <h4>Definisi &amp; notasi</h4><p>Scene view adalah ruang tiga atau dua dimensi interaktif tempat pengembang menyusun objek, sedangkan Inspector menampilkan seluruh komponen serta properti publik yang melekat pada objek terpilih (Hocking, 2022; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja aman: (1) aktifkan warna penanda khusus (Playmode Tint) agar langsung sadar saat gim sedang berjalan, (2) gunakan pintasan W/E/R untuk pindah, putar, dan ubah skala objek, (3) periksa Console sebelum menekan tombol Play setiap kali menyunting skrip.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pengembang menyesuaikan kecepatan lari pemain di Inspector ketika Play Mode masih aktif, nilai tersebut otomatis kembali ke angka semula begitu tombol Play dimatikan. Menggunakan Playmode Tint berwarna biru muda mencegah kehilangan penyesuaian tersebut. Latihan: susun 3 objek dasar di Hierarchy dan atur relasi induk-anak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan ekstensi jendela editor kustom berbasis UI Toolkit tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat visual untuk memahami siklus GameObject dan Component di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menata ulang posisi objek panjang lebar saat Play Mode masih menyala sehingga seluruh perubahan lenyap ketika simulasi dihentikan.</p>
  </details>
  <details>
  <summary><h3>E. Pipeline Render: Built-in, URP, dan HDRP</h3></summary>
  <p><strong>Catatan:</strong> Memilih sistem rendering Unity yang tepat berdasarkan kemampuan perangkat keras target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan kinerja dan fitur grafis Built-in, Universal Render Pipeline (URP), dan High Definition Render Pipeline (HDRP).</p>
  <h4>Poin bahasan</h4><p>Kelebihan efisiensi URP untuk Android, iOS, PC kelas menengah, dan AR/VR; peruntukan HDRP untuk PC/konsol spesifikasi tinggi; risiko mengganti pipeline di tengah proyek yang sudah penuh material khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Scriptable Render Pipeline (SRP) adalah arsitektur render Unity yang dapat dikonfigurasi; URP dirancang untuk skala kinerja luas, sedangkan HDRP berfokus pada fidelitas visual perangkat keras tinggi (Unity Technologies, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan pipeline: (1) tentukan perangkat target terlemah (misalnya ponsel Android RAM 4 GB), (2) pilih URP untuk fleksibilitas lintas platform dan akses Shader Graph, (3) kunci pilihan sebelum membuat material dan efek pencahayaan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim indie yang menargetkan ponsel Android dan PC sekaligus memilih URP 2D atau URP 3D agar satu proyek dapat berjalan lancar pada 60 FPS di ponsel kelas menengah. Menggunakan HDRP untuk Android justru tidak didukung dengan baik dan membebani GPU. Latihan: tentukan pilihan pipeline tepat beserta 2 alasannya untuk proyek gim seluler 3D ringan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan persamaan matematika BRDF, ray tracing, atau penulisan shader HLSL tingkat rendah (dibahas di kelompok Grafika Komputer).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengaturan pencahayaan dan pengoptimalan memori grafis pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih HDRP semata karena tampilan bawaan lebih mengilap padahal target utama rilis adalah perangkat seluler berspesifikasi terbatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dasar Bahasa C# untuk Pemrograman Gim</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sintaks dan pola pemrograman C# yang paling sering dipakai dalam skrip Unity, mulai dari tipe data, kendali alur, hingga prinsip pemrograman berorientasi objek yang bersih.</p>
  <details>
  <summary><h3>A. Tipe Data, Variabel, dan Value vs Reference Type</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana C# menyimpan data di memori agar terhindar dari bug salinan maupun beban sampah memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe nilai (int, float, bool, struct) dan tipe rujukan (class, string, array) secara tepat dalam skrip permainan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan perilaku penyalinan value type (Vector3, int, float) di stack dibanding reference type (GameObject, class) di heap; penggunaan akhiran f pada angka float; konsep nullable dan nilai default di Unity.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam C#, tipe nilai menyimpan data langsung di lokasi variabelnya, sedangkan tipe rujukan menyimpan alamat menuju objek yang dialokasikan di memori heap terkelola (Microsoft, 2024; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan bug: (1) selalu akhiri literal pecahan Unity dengan huruf f (misalnya 3.5f), (2) pahami bahwa memodifikasi salinan Vector3 tidak otomatis mengubah posisi Transform sampai dikembalikan ke transform.position, (3) hindari merangkai string baru berulang kali di dalam loop per bingkai.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan klasik pemula adalah mengubah posisi lokal lewat salinan struct seperti var pos = transform.position; pos.x += 1f; tanpa menulis ulang transform.position = pos;. Karena Vector3 adalah struct (value type), posisi asli objek tidak bergeser sama sekali. Latihan: perbaiki potongan logika perpindahan koordinat tersebut dan jelaskan penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen pointer tidak aman (unsafe C#), pemrograman konkurensi web, atau ASP.NET Core.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penulisan skrip komponen di Bab 4 dan optimasi alokasi Garbage Collector di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh variabel objek C# selalu bekerja dengan referensi sama sehingga bingung saat nilai struct tidak ikut berubah.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Kendali, Metode, dan Koleksi Data</h3></summary>
  <p><strong>Catatan:</strong> Mengatur alur logika permainan dengan percabangan bersih, perulangan, serta struktur koleksi yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih Array, List, Dictionary, atau Queue sesuai pola pencarian, penambahan, dan penghapusan data di dalam gim.</p>
  <h4>Poin bahasan</h4><p>Penggunaan if-else, switch expression, for, foreach, dan while; ekstraksi metode kecil bernilai balik jelas; perbandingan waktu akses Array berukuran tetap, List dinamis, dan Dictionary berbasis kunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Array menyimpan elemen berurutan berukuran tetap di memori, List mendukung penambahan dinamis, sedangkan Dictionary menyediakan pencarian pasangan kunci-nilai dalam waktu rata-rata O(1) (Microsoft, 2024; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan koleksi: (1) gunakan Array bila jumlah elemen pasti dan tidak berubah, (2) gunakan List untuk daftar musuh atau item aktif yang tumbuh-susut, (3) gunakan Dictionary bila perlu mencari data item berdasarkan kode ID unik tanpa memindai seluruh daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan 500 definisi item dalam Dictionary berdasarkan string ID memungkinkan pencarian instan saat pemain membuka tas, jauh lebih rapi dibanding perulangan for panjang tiap kali item dipilih. Latihan: pilih koleksi C# paling tepat untuk sistem antrean pesanan makanan, daftar musuh aktif, dan tabel warna raritas item.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan bukti kompleksitas algoritma asimtotik atau struktur data pohon biner lanjut (Bidang Ilmu Komputer cabang Algoritma).</p>
  <h4>Keterkaitan</h4><p>Menopang penyimpanan daftar objek pada Object Pooling Bab 14 dan sistem inventaris data Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai perulangan bersarang untuk mencari nama item di dalam List ratusan kali per detik alih-alih memanfaatkan Dictionary.</p>
  </details>
  <details>
  <summary><h3>C. Kelas, Enkapsulasi, dan Pewarisan (OOP)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kode gim yang terorganisasi rapi sehingga mudah dirawat, diperluas, dan diuji tanpa efek samping tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan enkapsulasi properti, pewarisan kelas terbatas, dan modifier akses (private, protected, public, SerializeField).</p>
  <h4>Poin bahasan</h4><p>Peran constructor dan properti get/set; mengapa di Unity disarankan memakai SerializeField private dibanding public field terbuka; pewarisan kelas dasar (misalnya Enemy ke FlyingEnemy); risiko hierarki pewarisan terlalu dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Enkapsulasi menyembunyikan rincian status internal kelas dan hanya membuka antarmuka terkendali untuk membaca atau mengubah nilai tersebut secara aman (Martin, 2008; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penulisan kelas aman: (1) jadikan seluruh variabel status bersifat private, (2) tambahkan atribut SerializeField hanya bila nilai awal perlu diatur desainer di Inspector, (3) buka akses baca lewat properti publik dan batasi perubahan lewat metode tervalidasi seperti TakeDamage.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis private int health dengan metode publik TakeDamage(int amount) memastikan nilai kesehatan tidak pernah jatuh di bawah nol atau diubah sembarangan oleh skrip UI. Bandingkan dengan public int health yang bisa ditimpa skrip mana pun tanpa memicu efek mati. Latihan: rancang kerangka enkapsulasi kelas CharacterHealth dengan batas maksimum dan minimum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur layanan mikro (microservices) atau pola pemetaan basis data ORM enterprise.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin penulisan kode bersih sebelum menyusun komponen MonoBehaviour di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan semua variabel bersifat public demi kemudahan akses antar-skrip hingga melacak bug perubahan nilai menjadi mustahil.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka (Interface) dan Komposisi Perilaku</h3></summary>
  <p><strong>Catatan:</strong> Membangun kontrak kemampuan fleksibel agar objek berbeda dapat berinteraksi tanpa saling bergantung erat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan C# interface (seperti IDamageable atau IInteractable) untuk menghubungkan beragam objek di dalam scene.</p>
  <h4>Poin bahasan</h4><p>Masalah ketergantungan kuat saat memakai pewarisan kaku; kelebihan interface untuk memberi sifat bersama pada objek tidak sekerabat (misalnya pemain, musuh, dan peti kayu sama-sama dapat dirusak); prinsip composition over inheritance.</p>
  <h4>Definisi &amp; notasi</h4><p>Interface adalah kontrak tipe yang hanya mendeklarasikan tanda tangan metode atau properti tanpa menyimpan implementasi data internal (Gamma et al., 1994; Microsoft, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan interface: (1) kenali perilaku yang dipakai bersama oleh berbagai jenis objek, (2) definisikan interface ramping dengan 1 sampai 2 metode inti, (3) panggil komponen lewat GetComponent dengan tipe interface sehingga peluru tidak perlu tahu jenis targetnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah peluru tidak perlu memeriksa apakah yang ditabrak adalah Monster, TongLedak, atau KotakKayu. Peluru cukup memanggil kontrak IDamageable.ApplyDamage(20). Jika objek memiliki kontrak tersebut, kerusakan langsung diterapkan secara seragam. Latihan: rancang interface IInteractable beserta 2 contoh objek dunia berbeda yang menerapkannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme reflection C# dinamis berat yang menurunkan performa perangkat seluler.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pola arsitektur decoupled pada Bab 12 dan sistem interaksi NPC di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membuat rantai pewarisan lima lapis seperti Entity ke MovableEntity ke LivingEntity ke ArmedEntity ke Goblin yang kaku dan sulit dipecah.</p>
  </details>
  <details>
  <summary><h3>E. Delegate, Event, dan Aksi C# untuk Komunikasi Bersih</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sistem logika permainan dengan antarmuka pengguna atau suara tanpa saling merujuk secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Action dan event C# agar skrip pengirim hanya menyiarkan perubahan status tanpa mengenal daftar pendengarnya.</p>
  <h4>Poin bahasan</h4><p>Pola Publisher-Subscriber (Observer) pada C#; perbedaan Action bawaan dan UnityEvent yang dapat dirangkai di Inspector; kewajiban melepas langganan event pada OnDisable atau OnDestroy untuk mencegah kebocoran memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Event C# memungkinkan suatu objek memberi tahu satu atau banyak objek lain ketika suatu peristiwa terjadi tanpa mengikat kode pengirim ke kelas penerima (Gamma et al., 1994; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggunaan aman: (1) deklarasikan event Action dengan nama waktu lampau seperti OnHealthChanged, (2) langganan (+=) di dalam OnEnable, (3) wajib lepas langganan (-=) di dalam OnDisable, (4) panggil event memakai operator null-conditional (Invoke).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain kehilangan HP, skrip PlayerHealth menyiarkan event OnHealthChanged(current, max). Bilah HP UI dan efek suara detak jantung masing-masing berlangganan event tersebut. Skrip pemain tetap bersih tanpa satu pun referensi ke objek Canvas UI. Latihan: tuliskan alur pasang dan lepas langganan event skor yang terhubung ke teks HUD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman reaktif Rx lengkap atau antrean pesan jaringan terdistribusi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan logika gameplay langsung ke pembaruan UI pada Bab 9 dan arsitektur modular Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa melepas langganan event saat scene berganti sehingga objek lama terus tertahan di memori dan memicu NullReferenceException.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur GameObject, Komponen, dan Prefab</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model inti Unity di mana seluruh isi dunia dibangun dari entitas kosong yang dirangkai komponen serta dicetak ulang memakai sistem Prefab modular.</p>
  <details>
  <summary><h3>A. Pola Entity-Component pada GameObject</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja Unity merangkai perilaku objek melalui penggabungan komponen independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang entitas permainan menggunakan pendekatan komposisi komponen kecil yang masing-masing memegang satu tanggung jawab.</p>
  <h4>Poin bahasan</h4><p>GameObject sebagai wadah kosong dengan satu komponen wajib Transform; penambahan komponen MeshRenderer, Collider, Rigidbody, AudioSource, dan skrip C# khusus; hierarki induk-anak untuk meneruskan transformasi ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>GameObject adalah unit dasar dalam scene Unity yang perilakunya seluruhnya ditentukan oleh daftar komponen yang melekat padanya (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemecahan komponen: pisahkan objek Pemain menjadi komponen kecil terfokus seperti PlayerInputReader, PlayerMotor, PlayerHealth, dan PlayerAnimator alih-alih satu berkas skrip raksasa 1.500 baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pintu otomatis cukup memadukan BoxCollider (trigger), Animator, AudioSource, dan satu skrip DoorController sepanjang 40 baris. Komponen AudioSource yang sama juga bisa dipakai ulang pada peti harta tanpa mengubah kodenya. Latihan: pecah objek Musuh Penjaga menjadi 4 komponen independen dengan fungsi masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur Data-Oriented DOTS/ECS Unity tingkat lanjut yang berada di luar alur kerja MonoBehaviour standar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip komposisi Bab 2.D langsung ke struktur scene Unity dan siklus hidup di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh logika input, fisika, HP, inventaris, suara, dan UI ke dalam satu berkas skrip PlayerManager tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Transform, Ruang Lokal versus Ruang Dunia</h3></summary>
  <p><strong>Catatan:</strong> Menguasai koordinat 3D dan 2D serta perbedaan gerakan terhadap poros dunia dibanding poros hadap karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola posisi, rotasi, dan skala lokal (localPosition) terhadap global (position) tanpa memicu kesalahan arah.</p>
  <h4>Poin bahasan</h4><p>Sistem koordinat tangan kiri di Unity (sumbu Y ke atas, Z ke depan); perbedaan vektor arah transform.forward lokal dengan Vector3.forward dunia; dampak skala tidak seragam pada objek induk terhadap kolisi anak.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat lokal menyatakan posisi dan orientasi relatif terhadap objek induk (parent), sedangkan koordinat dunia menyatakan posisi absolut terhadap titik asal scene (0, 0, 0) (Lengyel, 2011; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan bug: (1) gunakan transform.forward saat karakter harus melaju ke arah hadapnya sendiri, (2) biarkan skala objek induk fisika selalu (1, 1, 1) agar hitungan collider anak tidak terdistorsi, (3) letakkan titik poros (pivot) objek pintu di engsel bukan di tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah senjata dipasang sebagai anak dari tangan karakter pada localPosition (0.3, 0, 0.5), senjata otomatis mengikuti perpindahan dan putaran tangan karakter tanpa perlu menulis ulang koordinat dunia setiap bingkai. Latihan: jelaskan perbedaan hasil antara memanggil transform.Translate memakai Space.Self dan Space.World.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aljabar matriks proyeksi perspektif kamera atau perkalian kuaternion manual tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar ruang bagi pergerakan fisika Bab 5 dan animasi kinematik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengubah skala objek induk secara tidak seragam (misalnya 2, 1, 1) sehingga objek anak ikut penyok saat diputar.</p>
  </details>
  <details>
  <summary><h3>C. Prefab, Instance, dan Prefab Variants</h3></summary>
  <p><strong>Catatan:</strong> Membangun cetak biru objek yang dapat digunakan ulang di puluhan level dengan pembaruan terpusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat Prefab dasar, melakukan override properti lokal secara aman, serta memanfaatkan Prefab Variant untuk ragam musuh atau item.</p>
  <h4>Poin bahasan</h4><p>Konsep Prefab sebagai templat aset tersimpan di folder Project; perbedaan mengubah aset Prefab induk dibanding mengubah satu instance di scene; fungsi Nested Prefabs untuk menyusun komponen kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Prefab adalah aset templat yang menyimpan konfigurasi lengkap satu GameObject beserta seluruh komponen, nilai properti, dan objek anaknya agar dapat diinstansiasi berulang kali (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kerja Prefab rapi: (1) buat Prefab dasar misalnya EnemyBase yang memuat collider dan skrip gerak, (2) buat Prefab Variant bernama EnemyArcher yang menimpa warna material dan jarak serang, (3) perubahan pada kecepatan dasar di EnemyBase otomatis mengalir ke seluruh varian.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim 15 level berisi 120 lampu jalan, menjadikan lampu sebagai Prefab memungkinkan desainer mengganti intensitas cahaya atau radius bayangan sekali saja di aset Prefab untuk langsung memperbarui seluruh 120 lampu secara serentak. Latihan: rancang struktur 1 Prefab induk dan 2 Prefab Variant untuk rintangan lingkungan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Addressable Asset System untuk pengunduhan jarak jauh konten pascarilis (disinggung konseptual di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis penting bagi teknik Object Pooling Bab 14 dan pembuatan level modular.</p>
  <h4>Kesalahan umum</h4><p>Menyalin dan menempel (copy-paste) objek musuh secara manual di 10 scene berbeda sehingga satu perbaikan kecil menuntut penyuntingan 10 kali.</p>
  </details>
  <details>
  <summary><h3>D. Tag, Layer, dan Matriks Kolisi Fisika</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan objek untuk pencarian cepat serta menyaring interaksi tabrakan dan kamera secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Tag identitas dan Layer bitmask agar simulasi fisika tidak memeriksa tabrakan yang tidak relevan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Tag (identitas teks semantik tunggal) dan Layer (kelompok angka bitmask hingga 32 lapis); pengaturan Layer Collision Matrix pada Project Settings; manfaat culling mask kamera dan penyaringan Raycast.</p>
  <h4>Definisi &amp; notasi</h4><p>Layer adalah bitmask klasifikasi 32-bit yang mengatur interaksi fisika, pencahayaan, Raycast, dan visibilitas kamera di seluruh scene (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah efisiensi tabrakan: (1) buat layer khusus seperti Player, Enemy, PlayerProjectile, EnemyProjectile, dan Ground, (2) matikan centang tabrakan antar PlayerProjectile dengan Player dan sesama EnemyProjectile pada matriks fisika, (3) hindari pembandingan string Tag langsung bila dapat memakai CompareTag.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mematikan persilangan layer peluru pemain terhadap tubuh pemain di matriks kolisi, pemain tidak pernah menembak dirinya sendiri dan mesin fisika langsung menghemat ribuan pengecekan kontak per detik. Latihan: susun matriks kolisi 4×4 sederhana untuk Player, Enemy, Ground, dan Pickup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma broad-phase spatial hashing di dalam mesin fisika internal.</p>
  <h4>Keterkaitan</h4><p>Menopang akurasi Raycast dan deteksi tabrakan di Bab 6 serta optimasi beban CPU fisika di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh objek berada pada Layer Default sehingga peluru musuh saling bertabrakan di udara dan menghancurkan sesamanya.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Scene dan Transisi Multi-Scene</h3></summary>
  <p><strong>Catatan:</strong> Mengatur pemuatan, pergantian, dan pemisahan fungsi antar-scene seperti Menu Utama, Gameplay, dan HUD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan SceneManager untuk memuat scene secara sinkron atau asinkron (LoadSceneAsync) tanpa membuat layar membeku.</p>
  <h4>Poin bahasan</h4><p>Pendaftaran scene wajib pada Build Settings; perbedaan mode LoadSceneMode.Single dan Additive; kegunaan layar pemuatan (loading screen) dengan pelacakan progress Asinkron; kehati-hatian memakai DontDestroyOnLoad.</p>
  <h4>Definisi &amp; notasi</h4><p>Scene adalah berkas kontainer yang menyimpan hierarki GameObject, pencahayaan, dan lingkungan untuk satu bagian permainan seperti menu, level, atau antarmuka persisten (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi mulus: (1) daftarkan seluruh scene dengan indeks rapi pada Build Settings, (2) panggil SceneManager.LoadSceneAsync saat berpindah ke level besar sambil menampilkan indikator kemajuan, (3) hindari menyimpan referensi langsung antar-objek lintas scene.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim aksi dengan 10 level memisahkan scene UI persisten dan scene level menggunakan mode Additive sehingga musik latar dan status tombol jeda tetap berjalan mulus saat hanya konten level yang dibongkar dan diganti. Latihan: tulis alur 4 langkah transisi asinkron dari scene MainMenu ke Level01.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaliran dunia terbuka seamless (open-world chunk streaming) berskala ratusan kilometer persegi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengikat antara tata ruang level Bab 3 dan struktur menu antarmuka di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh objek menu, 10 level sekaligus, dan ruang kalah dalam satu scene tunggal sehingga waktu muat awal membengkak drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Siklus Hidup MonoBehaviour dan Waktu Bingkai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan urutan eksekusi metode bawaan Unity sejak objek lahir hingga dihancurkan, serta cara mengelola waktu bingkai (deltaTime) agar kecepatan gerak konsisten di semua perangkat.</p>
  <details>
  <summary><h3>A. Urutan Eksekusi: Awake, OnEnable, Start, OnDisable, OnDestroy</h3></summary>
  <p><strong>Catatan:</strong> Memahami momen tepat untuk menginisialisasi data internal, mendaftarkan event, dan mengambil referensi objek lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan inisialisasi diri di Awake, langganan event di OnEnable, serta interaksi antar-objek di Start secara tepat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Awake (dipanggil meski skrip dimatikan namun objek aktif) dengan Start (dipanggil sebelum bingkai Update pertama bila komponen aktif); pasangan simetris OnEnable/OnDisable; pembersihan memori di OnDestroy.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus hidup MonoBehaviour adalah urutan baku pemanggilan metode peristiwa oleh mesin Unity selama masa aktif suatu komponen skrip (Unity Technologies, 2024; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penempatan inisialisasi: (1) ambil referensi komponen lokal (GetComponent) di Awake, (2) pasang langganan event di OnEnable dan lepas di OnDisable, (3) baca status atau nilai yang disiapkan objek lain di Start agar bebas kondisi balapan urutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika PlayerHealth menyiapkan nilai HP maksimum di Awake dan UIHealthBar membaca HP awal pemain di Start, maka saat Start UI berjalan nilai HP dipastikan sudah terisi penuh. Membacanya di Awake rawan mengembalikan angka nol bila urutan eksekusi tertukar. Latihan: petakan di metode mana masing-masing tugas Cache Rigidbody, Daftar Event Skor, dan Lepas Event Skor harus diletakkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modifikasi tabel Script Execution Order kompleks kecuali sebagai jalan terakhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib agar seluruh kode fisika Bab 6 dan manajemen memori Bab 14 bebas galat urutan.</p>
  <h4>Kesalahan umum</h4><p>Mencari referensi objek lain menggunakan GameObject.Find di dalam Update setiap bingkai alih-alih menyimpannya sekali di Awake.</p>
  </details>
  <details>
  <summary><h3>B. Update, FixedUpdate, dan LateUpdate</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan logika masukan, simulasi fisika, dan pergerakan kamera ke dalam loop eksekusi masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan pembacaan input di Update, manipulasi Rigidbody di FixedUpdate, serta pengikutan kamera di LateUpdate.</p>
  <h4>Poin bahasan</h4><p>Mengapa laju bingkai Update berubah-ubah mengikuti kemampuan GPU; alasan FixedUpdate berjalan pada langkah waktu tetap (default 0,02 detik atau 50 Hz); mengapa LateUpdate mencegah kamera bergetar (jitter) saat mengikuti karakter.</p>
  <h4>Definisi &amp; notasi</h4><p>Update berjalan sekali per bingkai render, FixedUpdate berjalan pada interval waktu tetap untuk kestabilan fisika, dan LateUpdate berjalan tepat setelah seluruh Update selesai (Unity Technologies, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan tugas: (1) baca tombol instan seperti Lompat di Update lalu simpan dalam flag bool, (2) terapkan gaya atau kecepatan fisika di FixedUpdate berdasarkan flag tersebut, (3) perbarui posisi kamera mengikuti karakter di LateUpdate.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layar 120 FPS (dt = 8,33 ms), 60 FPS (dt = 16,67 ms), dan 30 FPS (dt = 33,33 ms), kecepatan Update berbeda jauh. Sementara bila satu bingkai tertahan 50 ms dengan langkah tetap 0,02 s, Unity mengeksekusi FixedUpdate sebanyak 2,5 akumulasi (2 langkah penuh lalu sisa 0,01 s dibawa ke bingkai berikut). Latihan: tentukan metode siklus hidup paling tepat untuk input tembak, dorongan gravitasi, dan kamera pengikut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur multi-threading job system atau penjadwalan render loop internal.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan pergerakan karakter di Bab 5 dan kestabilan simulasi fisika Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membaca Input.GetKeyDown di dalam FixedUpdate sehingga tekanan tombol cepat pemain sering terlewat di antara bingkai.</p>
  </details>
  <details>
  <summary><h3>C. Time.deltaTime, Time.fixedDeltaTime, dan Time.timeScale</h3></summary>
  <p><strong>Catatan:</strong> Membuat seluruh pergerakan objek berjalan dengan kecepatan fisik yang sama di perangkat lambat maupun cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalikan laju kecepatan per detik dengan Time.deltaTime serta mengimplementasikan fitur jeda (pause) dengan timeScale.</p>
  <h4>Poin bahasan</h4><p>Satuan kecepatan dalam meter per detik bukan per bingkai; perbedaan Time.deltaTime (dipengaruhi timeScale) dengan Time.unscaledDeltaTime (tetap berjalan saat jeda untuk animasi UI); mekanisme jeda penuh dan slow motion.</p>
  <h4>Definisi &amp; notasi</h4><p>Time.deltaTime adalah selang waktu dalam detik sejak bingkai sebelumnya selesai dirender; mengalikannya pada kecepatan mengonversi laju menjadi jarak per bingkai yang bebas laju bingkai (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian waktu: (1) kalikan pergerakan non-fisika dengan Time.deltaTime, (2) gunakan Time.timeScale = 0f saat membuka menu jeda, (3) gunakan Time.unscaledDeltaTime bagi transisi fade atau penghitung waktu menu jeda agar UI tidak ikut membeku.</p>
  <h4>Contoh &amp; latihan</h4><p>Karakter dengan kecepatan 5 m/detik yang digerakkan sebesar 5 * Time.deltaTime menempuh jarak tepat 5 meter dalam 1 detik baik pada ponsel 30 FPS (0,167 m/bingkai) maupun PC 120 FPS (0,042 m/bingkai). Latihan: hitung perpindahan per bingkai pada 60 FPS untuk peluru berkecepatan 12 m/detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi jam server multipemain waktu nyata lintas zona waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemisahan loop Bab 4.B dan digunakan langsung pada efek jeda benturan serta animasi UI di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis transform.position += Vector3.right * 0.1f tanpa deltaTime sehingga gim berjalan empat kali lebih cepat di monitor 120 Hz.</p>
  </details>
  <details>
  <summary><h3>D. Coroutine, WaitForSeconds, dan Pengelolaan Jeda Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan urutan aksi bertahap lintas beberapa bingkai tanpa membekukan jalannya gim utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis IEnumerator Coroutine untuk efek penundaan, jeda gelombang musuh, atau animasi berurutan serta menghentikannya dengan aman.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Coroutine yang bekerja di thread utama dibanding multi-threading asli; manfaat menyimpan referensi objek WaitForSeconds untuk menekan alokasi memori; penggunaan StopCoroutine dan pembatalan otomatis saat objek nonaktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Coroutine adalah metode C# bertipe balik IEnumerator yang dapat menunda eksekusi pada titik yield return dan melanjutkannya pada bingkai berikutnya sesuai kondisi tunggu (Unity Technologies, 2024; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan Coroutine aman: (1) simpan instance WaitForSeconds sebagai variabel anggota bila dipanggil berulang, (2) jalankan dengan StartCoroutine dan simpan referensinya bila perlu dibatalkan lebih awal, (3) panggil WaitForSecondsRealtime bila jeda harus tetap berjalan saat menu pause aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelombang musuh yang memunculkan 1 musuh tiap 1,5 detik selama 10 kali, Coroutine SpawnWave menjalankan yield return cachedWait di dalam perulangan for tanpa perlu merakit variabel timer rumit di Update. Latihan: rancang alur Coroutine untuk membuat karakter berkedip kebal selama 2 detik dengan interval 0,2 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pola async/await lanjutan untuk permintaan HTTP paralel skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyokong pengaturan efek game feel dan sekuens animasi ringan pada Bab 8 serta Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat new WaitForSeconds(1f) di dalam perulangan tak berujung hingga menimbulkan ratusan alokasi sampah memori setiap menit.</p>
  </details>
  <details>
  <summary><h3>E. Referensi Komponen, GetComponent, dan Caching</h3></summary>
  <p><strong>Catatan:</strong> Mengakses komponen sesama objek dengan cara cepat dan aman dari NullReferenceException.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan hasil GetComponent sekali di Awake serta memanfaatkan TryGetComponent saat memeriksa komponen opsional.</p>
  <h4>Poin bahasan</h4><p>Mengapa memanggil GetComponent atau Find berulang di Update memboroskan CPU; keunggulan TryGetComponent yang lebih bersih dan aman; penggunaan atribut RequireComponent untuk menjaga kelengkapan komponen di Inspector.</p>
  <h4>Definisi &amp; notasi</h4><p>Caching referensi adalah praktik menyimpan penunjuk komponen hasil pencarian sekali saat inisialisasi agar pembacaan pada bingkai berikutnya berlangsung instan (Dickinson, 2017; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keamanan akses: (1) tambahkan atribut RequireComponent untuk komponen wajib agar Unity otomatis memasangnya, (2) simpan hasilnya ke variabel private di Awake, (3) gunakan TryGetComponent saat menabrak objek asing yang belum tentu memiliki komponen sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skrip peluru yang menyentuh dinding atau musuh, pemanggilan other.TryGetComponent(out IDamageable target) langsung memeriksa keberadaan komponen sekaligus memasukkannya ke variabel target tanpa risiko NullReferenceException. Latihan: perbaiki potongan skrip yang memanggil GetComponent di dalam Update tiga kali per bingkai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme Dependency Injection kerangka eksternal seperti Zenject.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup disiplin dasar siklus hidup sebelum masuk ke pemrosesan input dan gerak Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai GameObject.Find atau GetComponent berulang kali di dalam Update pada puluhan objek musuh aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Input System, Pergerakan Karakter, dan Vektor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan matematika vektor dasar untuk mengubah masukan keyboard, gamepad, maupun sentuhan layar menjadi gerakan karakter yang presisi, halus, dan responsif.</p>
  <details>
  <summary><h3>A. Unity New Input System dan Pemetaan Aksi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan logika tombol fisik dari aksi permainan agar satu gim mudah berjalan di PC maupun ponsel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Input Action Asset untuk mengikat keyboard, gamepad, dan joystick sentuh virtual ke aksi yang sama.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Input System baru dibanding Input Manager lama; struktur Action Map, Action, dan Binding; pembacaan pola callback performed/canceled untuk aksi tombol dan Vector2 untuk arah gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Input Action Asset adalah konfigurasi pemetaan yang menerjemahkan masukan perangkat keras berbeda (seperti WASD, analog kiri, atau sentuh) menjadi peristiwa aksi semantik abstrak (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi: (1) pasang paket Input System melalui Package Manager, (2) buat Action Map Gameplay berisi aksi Move (Value Vector2) dan Jump (Button), (3) ikat WASD dan stik kiri ke aksi Move, (4) hubungkan skrip ke event aksi tanpa mengecek kode tombol keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tim ingin merilis gim PC ke Android, skrip pergerakan karakter tetap membaca nilai Vector2 dari aksi Move tanpa perlu menulis ulang satu pun baris kode gerak; cukup menambah binding kontroler sentuh pada Action Map. Latihan: rancang daftar 1 Action Map berisi 4 aksi dasar untuk gim aksi petualangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi driver perangkat keras khusus seperti setir balap force-feedback atau kontroler penerbangan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pemisahan input di Bab 4.B menuju normalisasi arah gerak pada Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis pengecekan keras Input.GetKey(KeyCode.W) di belasan skrip berbeda sehingga pemetaan ulang tombol atau dukungan gamepad menjadi sangat sulit.</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi Vektor dan Gerakan Diagonal Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bug klasik di mana karakter bergerak jauh lebih cepat ketika pemain menekan dua tombol arah bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan normalized dan ClampMagnitude agar kecepatan gerak selalu konsisten ke segala arah.</p>
  <h4>Poin bahasan</h4><p>Makna besaran vektor (magnitude) pada bidang 2D dan 3D; mengapa arah diagonal mentah (1, 1) bernilai lebih panjang dari 1; perbedaan normalized dengan ClampMagnitude untuk mendukung analog stik parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi vektor membagi setiap komponen vektor dengan panjangnya sehingga menghasilkan vektor satuan berpanjang tepat 1,0 sambil mempertahankan arah asli (Lengyel, 2011; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: panjang = akar(x kuadrat + y kuadrat); arah = (x/panjang, y/panjang). Pada Unity, gunakan Vector2.ClampMagnitude(input, 1f) agar dorongan penuh analog/keyboard bernilai tepat 1 tetapi dorongan setengah stik tetap halus bernilai 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan gerak 5,0 m/detik dan input diagonal mentah adalah (1, 1), panjangnya menjadi 1,4142 sehingga laju diagonal melonjak ke 7,07 m/detik (41% lebih cepat!). Setelah dinormalisasi menjadi (0,7071, 0,7071), kecepatan kembali tepat 5,0 m/detik. Latihan: hitung panjang dan kecepatan mentah bila input analog adalah (0,8, 0,6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan ruang vektor linear abstrak atau transformasi ortogonal n-dimensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar koordinat Bab 3.B dan dipakai langsung dalam pergerakan karakter Bab 5.C serta Fisika Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan nilai input (x, y) langsung dengan kecepatan tanpa normalisasi sehingga pemain memanfaatkan jalan miring untuk bergerak curang lebih cepat.</p>
  </details>
  <details>
  <summary><h3>C. Menggerakkan Karakter: Transform, CharacterController, Rigidbody</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode pergerakan yang paling cocok bagi genre permainan agar tidak bentrok dengan sistem tabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan Transform.Translate, CharacterController, dan Rigidbody untuk platformer, aksi 3D, dan kendaraan.</p>
  <h4>Poin bahasan</h4><p>Kelemahan Transform.Translate yang menembus dinding padat; keunggulan CharacterController untuk gerak tajam tak terpeleset di tangga dan lereng; kegunaan Rigidbody untuk objek yang terdorong gravitasi dan ledakan realistis.</p>
  <h4>Definisi &amp; notasi</h4><p>CharacterController adalah komponen kapsul khusus Unity untuk mengendalikan pergerakan karakter tanpa simulasi fisika penuh sehingga cocok untuk kendali presisi responsif (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) pakai Transform hanya untuk objek dekorasi atau gerak terprogram tanpa tabrakan, (2) pakai CharacterController untuk karakter FPS/TPS yang butuh respons tajam dan naik tangga mulus, (3) pakai Rigidbody untuk benda dinamis, bola, atau karakter fisika.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim petualangan orang ketiga memakai CharacterController agar karakter langsung berhenti tepat saat tombol dilepas dan tidak meluncur turun saat berdiri di lereng 20 derajat, sedangkan tong kayu dan batu jatuh memakai Rigidbody. Latihan: tentukan metode pergerakan terbaik bagi gim balap, gim platformer presisi, dan gim teka-teki mendorong kotak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan pergerakan kinematika terbalik (inverse kinematics) anggota tubuh pada lereng terjal.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu pendekatan teknis yang langsung diintegrasikan pada sistem fisika Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksa karakter yang memakai Rigidbody dinamis untuk bergerak dengan mengubah transform.position secara langsung sehingga tabrakan bergetar atau menembus tembok.</p>
  </details>
  <details>
  <summary><h3>D. Rotasi Halus dengan Quaternion dan Slerp</h3></summary>
  <p><strong>Catatan:</strong> Memutar karakter atau kamera menuju arah tujuan dengan lembut tanpa jebakan penguncian poros (gimbal lock).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Quaternion.LookRotation dan Quaternion.Slerp alih-alih menjumlahkan sudut Euler secara sembarangan.</p>
  <h4>Poin bahasan</h4><p>Mengapa Unity menyimpan rotasi secara internal sebagai Quaternion empat komponen; bahaya membaca ulang transform.eulerAngles dan memodifikasinya terus-menerus; perbandingan interpolasi sudut Slerp dan RotateTowards.</p>
  <h4>Definisi &amp; notasi</h4><p>Quaternion adalah representasi matematis rotasi ruang tiga dimensi yang bebas gimbal lock dan mendukung interpolasi halus antar-orientasi melalui Slerp (Lengyel, 2011; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memutar menghadap arah gerak: (1) periksa agar vektor arah tidak nol (sqrMagnitude &gt; 0.001f), (2) hitung rotasi target dengan Quaternion.LookRotation(arah), (3) perhalus rotasi saat ini menuju target menggunakan Quaternion.RotateTowards atau Slerp dengan deltaTime.</p>
  <h4>Contoh &amp; latihan</h4><p>Karakter yang tiba-tiba berbalik 180 derajat dalam 1 bingkai tampak kaku. Dengan Quaternion.RotateTowards(transform.rotation, targetRot, 540f * Time.deltaTime), karakter berputar balik mulus dalam tepat sepertiga detik. Latihan: tuliskan syarat pengaman agar LookRotation tidak memunculkan peringatan vektor nol saat karakter berhenti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian aljabar bilangan kompleks kuaternion Hamilton tingkat sarjana matematika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar vektor Bab 5.B dan digunakan pada rotasi kamera serta bidikan turret di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginterpolasi sudut transform.eulerAngles.y langsung dari 350 derajat ke 10 derajat sehingga karakter berputar jauh 340 derajat ke arah sebaliknya.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Sentuh, Virtual Joystick, dan Gestur Mobile</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan sistem masukan agar nyaman dimainkan dengan ibu jari di layar ponsel Android maupun iOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang zona sentuh aman, joystick mengambang, dan deteksi geser (swipe) yang bebas gangguan klik UI.</p>
  <h4>Poin bahasan</h4><p>Perbedaan interaksi mouse presisi di PC dengan sentuhan jari lebar di ponsel; penggunaan EventSystem.current.IsPointerOverGameObject untuk mencegah tembakan tak sengaja saat menekan tombol jeda; ukuran area sentuh nyaman di layar kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Input sentuh seluler memetakan koordinat layar ke aksi permainan dengan mempertimbangkan area oklusi jari, variasi rasio aspek, dan deteksi tumpang tindih elemen UI (Unity Technologies, 2024; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian mobile: (1) periksa apakah sentuhan sedang berada di atas tombol UI sebelum memicu aksi dunia, (2) sediakan deadzone kecil (sekitar 0,10) pada joystick virtual agar karakter tidak bergeser sendiri, (3) uji kenyamanan posisi jempol pada layar rasio memanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim aksi atas-bawah Android, sisi kiri layar menjadi area joystick mengambang (aktif di mana pun jempol kiri menyentuh), sedangkan sisi kanan memuat tombol serang dan menghindar berukuran cukup besar agar mudah ditekan tanpa menatap tombol. Latihan: rancang pemetaan 3 kontrol sentuh utama untuk gim platformer seluler.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ergonomi psikologi Fitts's Law secara teoritis mendalam (telah dibahas pada Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan antarmuka masukan mobile yang kemudian dipoles bersama Canvas Scaler pada Bab 9 dan build Android Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaruh tombol serang terlalu kecil di sudut tepi layar sehingga pemain gagal menekan atau memicu navigasi sistem ponsel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Simulasi Fisika 3D, 2D, dan Deteksi Tabrakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara kerja mesin fisika Unity, pengaturan gaya dan proyektil, perbedaan kontak padat dengan sensor trigger, serta penembakan sinar (Raycast).</p>
  <details>
  <summary><h3>A. Rigidbody, Gaya, Kecepatan, dan Mode Gaya</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana mesin fisika menghitung percepatan, gravitasi, gesekan, dan impuls pada benda padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ForceMode yang sesuai (Force, Impulse, VelocityChange, Acceleration) untuk lompatan, dorongan, dan ledakan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan massa dan drag (hambatan udara); penggunaan Use Gravity dan Constraints (membekukan rotasi sumbu agar karakter tak terguling); perbedaan AddForce berkelanjutan dibanding dorongan instan Impulse.</p>
  <h4>Definisi &amp; notasi</h4><p>Rigidbody adalah komponen yang menyerahkan pergerakan posisi dan rotasi suatu GameObject kepada solver fisika Unity (PhysX untuk 3D, Box2D untuk 2D) (Unity Technologies, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan ForceMode: (1) pakai Force untuk dorongan terus-menerus seperti mesin roket di FixedUpdate, (2) pakai Impulse untuk benturan instan atau lompatan yang dipengaruhi massa, (3) pakai VelocityChange untuk dorongan cepat tanpa memedulikan perbedaan massa benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah meriam menembakkan proyektil bermassa 1 kg dengan sudut 45 derajat dan kecepatan awal 15 m/detik di bawah gravitasi 9,81 m/detik kuadrat. Rumus jarak jangkauan mendatar menghasilkan 22,94 meter dengan waktu terbang total 2,16 detik. Latihan: hitung perbandingan tinggi lompatan jika nilai massa Rigidbody digandakan saat memakai Impulse versus VelocityChange.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan solver fisika benda tegar atau algoritma Gauss-Seidel internal.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pemisahan FixedUpdate di Bab 4.B dan menjadi basis pengujian tabrakan pada Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Memanggil AddForce bertipe Impulse di dalam Update setiap bingkai sehingga benda melesat keluar arena akibat penumpukan gaya ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Collider Padat versus Trigger dan Callback Peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Membedakan objek yang saling memantul secara fisik dari zona deteksi tak terlihat seperti area jebakan atau koin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan pasangan metode OnCollisionEnter/Exit dan OnTriggerEnter/Exit secara tepat.</p>
  <h4>Poin bahasan</h4><p>Pemilihan bentuk Collider primitif (Box, Sphere, Capsule) yang jauh lebih ringan dari MeshCollider; syarat wajib minimal satu objek memiliki Rigidbody agar kontak terdeteksi; perbedaan fungsi Is Trigger.</p>
  <h4>Definisi &amp; notasi</h4><p>Collision memicu respons fisik pantulan dan penghentian antar-benda padat, sedangkan Trigger hanya memancarkan peristiwa saat sebuah benda memasuki, berada di dalam, atau keluar dari volume sensor (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan bug deteksi: (1) pastikan minimal satu pihak kontak memiliki Rigidbody (non-sleeping), (2) gunakan bentuk primitif gabungan daripada MeshCollider bersegi banyak, (3) selalu saring objek kontak menggunakan Layer atau CompareTag di awal callback.</p>
  <h4>Contoh &amp; latihan</h4><p>Koin emas memakai SphereCollider dengan centang Is Trigger sehingga karakter dapat melewatinya tanpa tersandung, lalu OnTriggerEnter menambah skor dan menonaktifkan koin. Sebaliknya, tembok batu mematikan Is Trigger agar menghentikan tubuh karakter. Latihan: buat tabel syarat minimal terjadinya OnCollisionEnter dan OnTriggerEnter pada dua objek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghitungan jarak bertanda (signed distance field) untuk deteksi kolisi khusus.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pengelompokan Layer Collision Matrix Bab 3.D dan terhubung ke sistem audio dampak Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh dua Collider tanpa satu pun Rigidbody lalu heran mengapa metode OnTriggerEnter tidak pernah terpanggil sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Raycast, SphereCast, dan Deteksi Garis Pandang</h3></summary>
  <p><strong>Catatan:</strong> Menembakkan garis atau volume tak terlihat untuk mendeteksi permukaan tanah, bidikan instan, atau pandangan musuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Physics.Raycast dengan LayerMask dan jarak maksimum agar efisien serta tepat sasaran.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Raycast (garis tipis), SphereCast (bola sapuan tebal), dan OverlapSphere (deteksi area sekitar); pembacaan titik benturan (point), normal permukaan (normal), dan objek sasaran dari struktur RaycastHit.</p>
  <h4>Definisi &amp; notasi</h4><p>Raycast adalah kueri geometris satu garis lurus dari titik asal ke arah tertentu sejauh jarak maksimum yang mengembalikan informasi objek pertama yang disentuh (Unity Technologies, 2024; Lengyel, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kueri aman: (1) selalu batasi panjang jarak (maxDistance) agar sinar tidak menembus tak terhingga, (2) sertakan parameter LayerMask supaya kueri mengabaikan trigger atau dekorasi, (3) gunakan Debug.DrawRay di Editor untuk memverifikasi arah dan panjang sinar secara visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memeriksa apakah kaki karakter sedang berpijak di tanah (ground check), SphereCast pendek berjarak 0,25 meter ke bawah lebih andal daripada garis Raycast tunggal karena tetap mendeteksi tepian pijakan meskipun titik tengah kapsul berada di atas jurang. Latihan: jelaskan kapan OverlapSphere lebih tepat digunakan dibanding Raycast untuk serangan ledakan area.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penelusuran sinar pencahayaan global grafis (ray tracing rendering).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk sensor garis pandang AI musuh di Bab 11 dan deteksi tembakan senjata.</p>
  <h4>Kesalahan umum</h4><p>Menembakkan Raycast tanpa LayerMask di setiap bingkai hingga sinar selalu menembak collider tubuh penembak sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Fisika 2D (Box2D): Rigidbody2D dan Platformer</h3></summary>
  <p><strong>Catatan:</strong> Mengenali perbedaan nama komponen dan aturan fisika ketika membangun gim dua dimensi di Unity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Rigidbody2D, BoxCollider2D, PhysicsMaterial2D, dan CompositeCollider2D untuk menyusun peta ubin 2D yang mulus.</p>
  <h4>Poin bahasan</h4><p>Mengapa komponen 2D dan 3D sama sekali tidak saling berinteraksi; pemanfaatan CompositeCollider2D pada Tilemap agar kaki karakter tidak tersangkut di sambungan ubin; pengaturan friction nol pada dinding agar karakter tak menempel.</p>
  <h4>Definisi &amp; notasi</h4><p>Fisika 2D Unity digerakkan mesin Box2D terpisah yang hanya mengenali komponen berakhiran 2D dan bekerja di bidang XY (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menyusun lantai ubin bersih: (1) pasang TilemapCollider2D bersama CompositeCollider2D pada grid lantai, (2) atur Rigidbody2D lantai menjadi Static, (3) beri PhysicsMaterial2D berfriksi nol pada sisi vertikal karakter agar tak macet saat melompat menempel dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim platformer 2D, bila ratusan kotak ubin lantai memakai BoxCollider2D terpisah, karakter yang meluncur cepat kerap tersangkut pada garis batas antar-ubin. Menggabungkannya lewat CompositeCollider2D menyatukan seluruh tepi lantai menjadi satu bidang mulus. Latihan: sebutkan 3 perbedaan utama saat berpindah dari koding fisika 3D ke fisika 2D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan simulasi cairan partikel 2D atau kain elastis kompleks.</p>
  <h4>Keterkaitan</h4><p>Mendukung pembangunan proyek 2D platformer bersama kamera 2D di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur komponen BoxCollider (3D) dengan skrip OnTriggerEnter2D sehingga peristiwa tabrakan tidak pernah terpicu.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Tunneling dan Collision Detection Mode</h3></summary>
  <p><strong>Catatan:</strong> Mencegah objek bergerak sangat cepat menembus dinding tipis di antara dua langkah waktu fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Collision Detection Mode (Discrete, Continuous, Continuous Dynamic) dan batas ketebalan dinding.</p>
  <h4>Poin bahasan</h4><p>Mengapa mode Discrete gagal pada peluru cepat ketika jarak tempuh per FixedUpdate melebihi tebal dinding; perbandingan biaya CPU Continuous terhadap Discrete; alternatif menembakkan Raycast dari posisi lama ke posisi baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunneling adalah kegagalan simulasi di mana objek cepat berpindah dari satu sisi penghalang ke sisi lain di antara dua langkah waktu tanpa pernah terdeteksi tumpang tindih (Gregory, 2018; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) beri ketebalan minimal pada dinding lantai agar tidak setipis kertas, (2) ubah mode deteksi peluru cepat dari Discrete ke Continuous Dynamic, (3) untuk peluru super cepat (sniper), gunakan kueri Raycast antar-bingkai alih-alih Rigidbody fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluru berkecepatan 100 m/detik berpindah sejauh 2,0 meter setiap satu langkah FixedUpdate (0,02 detik). Apabila tebal dinding hanya 0,3 meter, peluru menembusnya dengan mudah pada mode Discrete. Mengubah ke Continuous atau Raycast langsung menutup celah tersebut. Latihan: hitung perpindahan per FixedUpdate untuk panah berkecepatan 35 m/detik dan bandingkan dengan ketebalan pagar 0,5 meter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan sub-step solver khusus untuk simulasi tali kendaraan ekstrem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi stabilitas simulasi fisika Bab 6 dan menjaga keamanan anggaran CPU di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode Continuous Speculative pada ratusan objek dekorasi diam sekaligus sehingga membuang daya komputasi tanpa manfaat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kamera, Cinemachine, dan Pengaturan Ruang Visual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan sudut pandang pemain, pemanfaatan paket Cinemachine untuk transisi mulus tanpa banyak kode manual, serta pengaturan ruang kamera 2D dan 3D.</p>
  <details>
  <summary><h3>A. Kamera Perspektif vs Ortografis dan Frustum</h3></summary>
  <p><strong>Catatan:</strong> Memilih proyeksi kamera yang sesuai dengan estetika gim 2D, isometrik, maupun 3D penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel Field of View (FOV), Orthographic Size, dan bidang potong (Near/Far Clip Planes) secara efisien.</p>
  <h4>Poin bahasan</h4><p>Ciri proyeksi perspektif (objek jauh mengecil) dibanding ortografis (ukuran konsisten tanpa distorsi sudut); pengaruh nilai FOV terhadap rasa kecepatan; penyetelan jarak Far Clip Plane untuk mencegah objek jauh membebani render.</p>
  <h4>Definisi &amp; notasi</h4><p>Camera frustum adalah ruang piramida terpancung (perspektif) atau balok (ortografis) yang menentukan volume dunia mana saja yang digambar oleh GPU pada bingkai aktif (Lengyel, 2011; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyetelan: (1) pilih Orthographic untuk gim 2D/isometrik murni dan atur Orthographic Size sesuai jumlah ubin vertikal yang ingin tampil, (2) pilih Perspective dengan FOV sekitar 55 sampai 70 derajat untuk aksi 3D, (3) jaga Near Clip Plane minimal 0,1 agar presisi kedalaman (Z-buffer) tidak rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Near Clip Plane disetel terlalu kecil misalnya 0,0001 dan Far Clip Plane 10.000, dua permukaan lantai yang berdekatan akan tampak berkedip saling menimpa (Z-fighting). Menyetel rentang wajar 0,1 sampai 500 langsung menghilangkan artefak tersebut. Latihan: tentukan mode proyeksi dan rentang Clip Plane bagi gim menara pertahanan isometrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan matriks proyeksi OpenGL atau konfigurasi lensa fisik sinematografi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keterbacaan visual dan penataan frustum culling pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai Near Clip Plane mendekati nol dan Far Clip Plane raksasa sehingga menimbulkan masalah Z-fighting di kejauhan.</p>
  </details>
  <details>
  <summary><h3>B. Dasar Cinemachine: Virtual Camera dan Transisi</h3></summary>
  <p><strong>Catatan:</strong> Mengganti skrip pengikut kamera manual yang rapuh dengan sistem kamera pintar bawaan Unity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang paket Cinemachine, mengonfigurasi Virtual Camera, serta mengatur peralihan mulus (Blend) lewat prioritas.</p>
  <h4>Poin bahasan</h4><p>Konsep Brain pada kamera utama dan kumpulan Virtual Camera sebagai pengarah bidikan; fungsi Follow dan Look At; perubahan prioritas untuk berpindah halus dari kamera jalanan ke kamera percakapan atau bos.</p>
  <h4>Definisi &amp; notasi</h4><p>Cinemachine adalah paket Unity yang memisahkan logika bidikan kamera ke dalam objek Virtual Camera yang dihitung otomatis dan dihaluskan oleh CinemachineBrain pada kamera utama (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemasangan cepat: (1) pasang Cinemachine dari Package Manager, (2) tambahkan Virtual Camera untuk posisi bermain utama (Priority 10), (3) tambahkan Virtual Camera kedua saat masuk ruang bos (Priority 20 saat aktif), (4) atur kurva Blend misalnya Ease In Out 1,2 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain mendekati gerbang benteng, skrip trigger hanya perlu menaikkan nilai prioritas kamera sudut lebar dari 5 menjadi 20. Cinemachine otomatis menggeser posisi dan rotasi kamera secara halus tanpa satu baris interpolasi manual pun. Latihan: rancang skenario transisi 2 Virtual Camera untuk momen membuka peti harta.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyuntingan potongan kamera film panjang di Timeline yang disinggung ringkas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan event trigger Bab 6.B dan menyokong kebutuhan efek getar layar di Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Membuat tiga komponen Camera aktif terpisah yang saling bertumpuk merender layar hingga menggandakan beban GPU.</p>
  </details>
  <details>
  <summary><h3>C. Damping, Dead Zone, dan Look-Ahead pada Kamera</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kenyamanan mata pemain dengan menghindari gerakan kamera patah-patah pada perpindahan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi zona diam (dead zone), redaman gerak (damping), serta pandangan ke depan (look-ahead) pada 2D/3D.</p>
  <h4>Poin bahasan</h4><p>Alasan kamera kaku yang mengunci karakter di titik tengah layar terasa melelahkan; pemanfaatan dead zone agar lompatan kecil tak mengguncang seluruh layar; efek look-ahead agar pemain melihat rintangan di arah lari lebih dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Damping menghaluskan kecepatan gerak kamera menuju target dengan jeda terkontrol, sedangkan look-ahead menggeser titik bidik sedikit ke depan sesuai vektor kecepatan karakter (Swink, 2009; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyetelan nyaman: (1) beri dead zone kecil di sekitar karakter pada gim platformer 2D, (2) aktifkan damping horizontal ringan (0,3 sampai 0,6) agar tetap responsif namun mulus, (3) batasi look-ahead agar posisi karakter tetap mudah terbaca di sisi layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim aksi lari cepat ke kanan, menaruh karakter di sepertiga kiri layar dan memberi look-ahead +2 meter ke depan memberi pemain tambahan waktu sekitar 0,3 detik untuk membaca duri atau lubang yang datang. Latihan: jelaskan pengaturan damping yang ideal untuk gim teka-teki lambat dibanding gim lari cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori optik lensa anamorfik atau psikologi kenyamanan VR mabuk gerak tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan prinsip game feel dan keterbacaan aksi dari Buku 18 langsung ke konfigurasi Unity.</p>
  <h4>Kesalahan umum</h4><p>Memasang nilai damping terlalu tinggi (misalnya 3,0) sehingga karakter sempat menghilang ke luar tepi layar saat berbalik arah cepat.</p>
  </details>
  <details>
  <summary><h3>D. Camera Shake dan Umpan Balik Benturan (Impulse)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan sensasi bobot pada ledakan, pendaratan berat, atau pukulan kritis tanpa merusak visibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai Cinemachine Impulse Source dan Listener untuk memicu guncangan kamera singkat yang terkendali.</p>
  <h4>Poin bahasan</h4><p>Mengapa guncangan kamera manual yang memodifikasi Transform kerap merusak posisi akhir kamera; keunggulan Impulse Source berbasis profil getaran; pembatasan intensitas getaran berdasarkan jarak ledakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cinemachine Impulse adalah mekanisme berbasis peristiwa yang menambahkan offset getaran sementara pada kamera tanpa mengganggu perhitungan posisi Follow utama (Unity Technologies, 2024; Swink, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan aman: (1) pasang Impulse Listener pada Virtual Camera aktif, (2) pasang Impulse Source pada Prefab ledakan atau pedang, (3) panggil GenerateImpulse saat benturan terjadi dengan durasi singkat (0,1 sampai 0,25 detik), (4) sediakan opsi pengaturan kekuatan getaran untuk kenyamanan pemain.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat bola meriam meledak 10 meter dari pemain, kekuatan getaran otomatis melemah dibanding ledakan tepat di sebelah kaki pemain berkat kurva peluruhan jarak pada Impulse Source. Latihan: tulis 2 parameter penting untuk membedakan getaran langkah kaki raksasa dan getaran pedang kritis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek pasca-proses distorsi lensa chromatic aberration berat pada shader.</p>
  <h4>Keterkaitan</h4><p>Mendukung kenyamanan aksesibilitas pemain dan keharmonisan umpan balik benturan dari Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan guncangan kamera kuat terus-menerus selama 2 detik sehingga pemain pusing dan kehilangan orientasi gerak.</p>
  </details>
  <details>
  <summary><h3>E. Pembatasan Kamera (Confiner) dan Split-Screen Lokal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kamera menampakkan area kosong di luar tepi peta serta menyiapkan dukungan dua pemain lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Cinemachine Confiner untuk mengunci ruang gerak kamera di dalam batas peta serta mengatur Viewport Rect untuk split-screen.</p>
  <h4>Poin bahasan</h4><p>Penggunaan poligon batas (PolygonCollider2D atau BoxCollider) pada Confiner; penanganan penghalangan kamera oleh tembok pada gim 3D (Cinemachine Collider); pembagian area render dua kamera berdampingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Camera Confiner membatasi area gerak kamera agar frustum pandang tetap berada di dalam batas geometri level sehingga latar kosong tidak terlihat (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penguncian tepi level: (1) gambar batas poligon tepat mengelilingi area bermain utama, (2) pasang ekstensi Confiner pada Virtual Camera, (3) pada mode 2 pemain lokal, atur Viewport Rect Kamera 1 ke x=0, w=0,5 dan Kamera 2 ke x=0,5, w=0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain berjalan ke sudut paling kiri peta platformer 2D, Confiner menahan tepi kiri layar tepat pada dinding gua sehingga bagian luar peta tidak pernah terekspos. Latihan: hitung nilai Viewport Rect (x, y, w, h) untuk pembagian layar atas-bawah pada gim balap dua pemain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi kamera multipemain daring lintas perangkat.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kontrol visual sebelum memasuki sistem animasi karakter di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kamera bebas melewati tepi peta hingga pemain melihat langit kosong di bawah pijakan level.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Animasi, Animator State Machine, dan Timeline</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menghidupkan karakter dan lingkungan memakai Animator Controller, transisi berbasis parameter, Blend Tree, serta sekuens Timeline sederhana.</p>
  <details>
  <summary><h3>A. Impor Klip Animasi, Loop Time, dan Avatar Rig</h3></summary>
  <p><strong>Catatan:</strong> Memastikan aset animasi 2D sprite maupun 3D humanoid masuk ke Unity dengan pengaturan tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur mode Loop Time, kecepatan putar, dan pemetaan Rig Humanoid untuk berbagi animasi antar-karakter 3D.</p>
  <h4>Poin bahasan</h4><p>Perbedaan animasi 2D berbasis Sprite Sheet dan animasi 3D berbasis tulang (skeletal); fungsi Root Motion dibanding pergerakan lewat skrip; manfaat Rig Humanoid untuk memakai ulang klip lari lintas model karakter berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Rig Humanoid memetakan struktur tulang karakter 3D ke kerangka standar Unity (Avatar) sehingga satu klip animasi dapat dipakai ulang oleh berbagai bentuk tubuh karakter (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur impor bersih: (1) centang Loop Time pada klip Idle, Walk, dan Run namun matikan pada Jump dan Death, (2) atur Animation Compression yang seimbang untuk ponsel, (3) matikan Apply Root Motion bila posisi karakter dikendalikan penuh oleh skrip fisika atau CharacterController.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio kecil membeli satu paket animasi humanoid berisi gerakan pedang, lalu menerapkannya ke 4 model prajurit berbeda tanpa harus menganimasikan ulang tiap model secara terpisah. Latihan: tentukan pengaturan Loop Time dan Root Motion untuk klip Mengayun Pedang dan Berjalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik rigging tulang atau pemodelan kurva bobot kulit di Blender atau Maya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahan klip yang dirangkai dalam Animator State Machine di Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan Root Motion bersamaan dengan pergerakan skrip posisi sehingga karakter meluncur dua kali lipat kecepatan aslinya.</p>
  </details>
  <details>
  <summary><h3>B. Animator Controller, State, Parameter, dan Transisi</h3></summary>
  <p><strong>Catatan:</strong> Membangun mesin status visual yang mengatur perpindahan mulus antara diam, berjalan, melompat, dan menyerang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan parameter Bool, Float, Int, dan Trigger serta mematikan Has Exit Time untuk respons tombol instan.</p>
  <h4>Poin bahasan</h4><p>Peran empat tipe parameter Animator; bahaya mengaktifkan Has Exit Time pada transisi lari atau lompat yang membuat input terasa lambat; penggunaan Transition Duration singkat untuk pencampuran pose mulus; caching ID parameter dengan StringToHash.</p>
  <h4>Definisi &amp; notasi</h4><p>Animator Controller adalah Finite State Machine (FSM) visual yang mengelola klip animasi aktif beserta syarat perpindahan (transition) di antara state tersebut (Unity Technologies, 2024; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi responsif: (1) gunakan Animator.StringToHash saat inisialisasi guna menghindari pencarian string berulang, (2) matikan Has Exit Time pada transisi yang dipicu input pemain, (3) jaga durasi transisi sekitar 0,1 sampai 0,2 detik agar perpindahan pose tidak patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain menekan tombol lompat di tengah animasi lari, bila Has Exit Time dibiarkan menyala, karakter menunggu siklus lari 0,6 detik selesai dulu baru melompat. Mematikan Has Exit Time langsung memicu lompatan pada bingkai yang sama. Latihan: susun diagram 4 state (Idle, Run, Jump, Fall) beserta parameter pemicunya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan graf prosedural Animation Rigging IK kompleks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode kendali Bab 5 dengan respons visual nyata dan dasar Animation Event di Subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan string nama parameter mentah di dalam Update tanpa StringToHash dan membiarkan Has Exit Time aktif pada respons lompat.</p>
  </details>
  <details>
  <summary><h3>C. Blend Tree 1D dan 2D untuk Gerak Halus</h3></summary>
  <p><strong>Catatan:</strong> Mencampurkan klip berdiri, berjalan pelan, dan berlari cepat secara mulus mengikuti kecepatan analog pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun Blend Tree 1D berbasis parameter Speed dan Blend Tree 2D Directional untuk gerak serong dan mundur.</p>
  <h4>Poin bahasan</h4><p>Masalah transisi kaku saat menumpuk terlalu banyak garis panah di antara Idle, Walk, dan Run; cara kerja interpolasi bobot otomatis pada Blend Tree berdasarkan nilai float kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Blend Tree adalah simpul khusus di Animator yang mencampurkan dua atau lebih klip animasi secara proporsional berdasarkan nilai satu atau dua parameter float (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan 1D: (1) buat simpul Blend Tree baru, (2) tautkan ke parameter Speed, (3) masukkan Idle pada ambang 0,0, Walk pada 0,5, dan Run pada 1,0, (4) kirim nilai kecepatan ternormalisasi dari skrip setiap bingkai.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain mendorong stik analog setengah kekuatan, nilai Speed berada di 0,5 sehingga animasi berjalan diputar penuh. Saat dorongan dinaikkan ke 0,75, Unity otomatis mencampurkan 50% pose jalan dan 50% pose lari tanpa garis transisi tambahan. Latihan: petakan titik koordinat (x, y) untuk Blend Tree 2D sederhana berisi 5 arah gerak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan shader deformasi vertex morph target manual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi state machine Bab 8.B dan menyelaraskan respons analog Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh arah gerak maju, mundur, serong kiri, dan serong kanan sebagai state terpisah dengan puluhan panah silang yang membingungkan.</p>
  </details>
  <details>
  <summary><h3>D. Animation Event dan Sinkronisasi Dampak Aksi</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan detik pasti keluarnya suara langkah kaki, kilatan senjata, atau aktivasi hitbox terhadap bingkai animasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan Animation Event pada bingkai benturan klip serangan agar efek dan deteksi pukulan terasa tepat sasaran.</p>
  <h4>Poin bahasan</h4><p>Risiko menghitung waktu dampak dengan timer manual terpisah yang meleset ketika kecepatan animasi diubah; cara memanggil metode publik skrip komponen dari jendela Animation; pencegahan event terpicu ganda di tengah transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Animation Event adalah penanda pada bingkai tertentu di dalam klip animasi yang secara otomatis memanggil metode publik pada GameObject pemutar Animator (Unity Technologies, 2024; Swink, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sinkronisasi: (1) buka klip serangan pada jendela Animation, (2) geser penanda waktu tepat ke bingkai saat ujung pedang berada di tengah ayunan, (3) tambahkan event memanggil EnableHitbox() dan event kedua DisableHitbox() saat ayunan selesai, (4) pasang pengaman jika animasi terpotong karena karakter terkena pukul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada serangan kapak berat, meletakkan Animation Event suara tebasan dan aktivasi hitbox di bingkai ke-18 (detik ke-0,60) memastikan musuh baru menerima kerusakan tepat saat bilah kapak menyentuh tubuhnya, bukan saat karakter baru mengangkat tangan. Latihan: tentukan 2 titik Animation Event untuk klip menembakkan busur panah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pemotongan animasi berbasis jaringan rollback.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan ketepatan fase anticipation dan action yang dirancang pada Buku 18 ke dalam implementasi Unity.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan hitbox sejak bingkai pertama animasi serangan sehingga musuh terkena pukulan sebelum ayunan pedang terlihat bergerak.</p>
  </details>
  <details>
  <summary><h3>E. Animator Layer, Avatar Mask, dan Timeline Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan animasi tubuh bagian atas (menembak) dari kaki (berlari) serta menyusun adegan sinematik singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Animator Layer dengan Avatar Mask serta mengatur urutan objek dan suara pada Unity Timeline.</p>
  <h4>Poin bahasan</h4><p>Penggunaan lapisan atas (UpperBody layer) agar karakter bisa berlari sambil mengisi ulang senjata; mode Override dibanding Additive; pengenalan Unity Timeline untuk sekuens pembuka singkat dan pembukaan gerbang bos.</p>
  <h4>Definisi &amp; notasi</h4><p>Avatar Mask membatasi sebuah lapisan Animator agar hanya memengaruhi kelompok tulang tertentu, sementara Timeline adalah alat pengurutan trek waktu untuk animasi, audio, dan kamera (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memisahkan gerak tubuh: (1) buat aset Avatar Mask dan centang hanya lengan serta torso, (2) tambahkan layer baru di Animator dengan bobot 1 dan pasang masker tersebut, (3) jalankan klip Reload di layer atas sementara kaki tetap berlari di Base Layer.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam adegan pembuka level 3 detik, Timeline menggerakkan Virtual Camera mendekati gerbang kuil, memutar bunyi gema pintu batu, dan menyalakan partikel debu secara tersinkronisasi tanpa satu baris Coroutine rumit. Latihan: susun daftar 3 trek yang dibutuhkan pada Timeline untuk adegan karakter membuka peti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas produksi animasi film penuh atau integrasi mocap studio profesional.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan animasi karakter sebelum melangkah ke antarmuka pemain di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membuat ratusan kombinasi klip ganda seperti lari sambil mengisi peluru alih-alih memanfaatkan satu Avatar Mask tubuh atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Antarmuka Pengguna (uGUI), TextMeshPro, dan Responsivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membangun HUD, menu, dan tata letak responsif di berbagai rasio layar ponsel maupun PC menggunakan Canvas uGUI dan TextMeshPro.</p>
  <details>
  <summary><h3>A. Canvas Render Mode dan Struktur Hierarki UI</h3></summary>
  <p><strong>Catatan:</strong> Memilih cara menggambar antarmuka di depan layar atau terpasang di dalam ruang dunia permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Screen Space Overlay, Screen Space Camera, dan World Space serta memisahkan Canvas statis dan dinamis.</p>
  <h4>Poin bahasan</h4><p>Kelebihan Screen Space Overlay yang paling ringan untuk HUD standar; kegunaan World Space untuk bilah darah melayang di atas kepala musuh; alasan memisahkan Canvas UI yang sering berubah (skor/timer) dari Canvas latar diam untuk mencegah rebuild mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Canvas adalah komponen akar uGUI tempat seluruh elemen antarmuka (teks, gambar, tombol) digabungkan menjadi satu batch mesh gambar untuk dikirim ke GPU (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata kelola Canvas: (1) gunakan Overlay untuk menu dan HUD utama, (2) pisahkan elemen yang berubah setiap detik (seperti penghitung mundur) ke Canvas anak terpisah, (3) matikan centang Raycast Target pada teks dan gambar dekoratif yang tidak bisa diklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat teks skor diperbarui 10 kali per detik dalam satu Canvas raksasa yang memuat 50 tombol dan latar menu, Unity terpaksa membangun ulang seluruh mesh Canvas tersebut. Memisahkan skor ke Canvas dinamis kecil memangkas beban CPU UI secara drastis. Latihan: kelompokkan 6 elemen HUD menjadi Canvas statis versus Canvas dinamis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerangka UI Toolkit berbasis USS/UXML untuk aplikasi desktop rumit.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan event C# Bab 2.E langsung ke komponen tampilan UI di layar.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan Raycast Target tetap menyala pada puluhan gambar dekorasi sehingga menghalangi klik tombol di bawahnya dan membebani kueri sentuh.</p>
  </details>
  <details>
  <summary><h3>B. RectTransform, Anchor, dan Pivot untuk Multi-Rasio</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tombol, bilah darah, dan menu tidak terpotong atau melayang ke tengah layar pada berbagai ukuran perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel titik jangkar (Anchor) di sudut atau tepi layar agar elemen UI selalu melekat pada posisi relatif yang tepat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Anchor (titik acuan terhadap induk) dengan Pivot (pusat rotasi dan perubahan ukuran elemen itu sendiri); preset sudut untuk HUD (kiri-atas, kanan-bawah) dibanding mode stretch untuk panel latar.</p>
  <h4>Definisi &amp; notasi</h4><p>RectTransform adalah komponen pengganti Transform khusus UI yang mengatur posisi, ukuran, jangkar relatif, serta poros elemen di dalam Canvas (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penjangkaran aman: (1) jangkarkan bilah HP ke sudut kiri-atas, tombol jeda ke kanan-atas, dan tombol serang ke kanan-bawah, (2) uji tampilan di jendela Game pada tiga rasio sekaligus yaitu 16:9, 20:9 (ponsel memanjang), dan 4:3 (tablet).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tombol jeda yang dijangkarkan di tengah layar namun digeser manual ke kanan akan terpotong keluar saat dijalankan di ponsel berlayar sempit atau terlalu jauh ke dalam pada tablet lebar. Menaruh Anchor di kanan-atas menjaga jarak tepi selalu tepat. Latihan: tentukan posisi Anchor dan Pivot ideal untuk bilah bos di bagian tengah atas layar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak responsif CSS Flexbox atau Grid halaman web (wilayah desain web).</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan erat dengan Canvas Scaler di Subbab 9.C untuk mendukung beragam resolusi Android dan iOS.</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh elemen HUD memakai Anchor bawaan tengah layar tanpa pernah menguji pada rasio aspek selain 16:9.</p>
  </details>
  <details>
  <summary><h3>C. Canvas Scaler dan Reference Resolution</h3></summary>
  <p><strong>Catatan:</strong> Menskalakan ukuran antarmuka secara proporsional dari layar HD kecil hingga layar QHD modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur mode Scale With Screen Size beserta bobot Match Width or Height secara terukur.</p>
  <h4>Poin bahasan</h4><p>Kelemahan mode Constant Pixel Size yang membuat tombol tampak sangat kecil di layar resolusi tinggi; penggunaan Reference Resolution standar (misalnya 1080×1920 untuk potret atau 1920×1080 untuk lanskap); perhitungan faktor skala geometris.</p>
  <h4>Definisi &amp; notasi</h4><p>Canvas Scaler adalah komponen pengendali skala global UI yang menyesuaikan dimensi piksel elemen terhadap resolusi layar perangkat nyata (Unity Technologies, 2024; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus faktor skala: skala lebar = lebar perangkat / lebar acuan; skala tinggi = tinggi perangkat / tinggi acuan. Pada Match 0,5 (seimbang), skala efektif dihitung sebagai rata-rata geometris akar(skala lebar × skala tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Canvas potret beresolusi acuan 1080×1920 yang berjalan di ponsel 1440×3200: skala lebar = 1440/1080 = 1,3333 dan skala tinggi = 3200/1920 = 1,6667. Dengan Match = 0,5, skala efektif menjadi akar(1,3333 × 1,6667) = 1,4907 sehingga teks dan tombol tetap proporsional di layar tajam. Latihan: hitung skala lebar, skala tinggi, dan skala Match 0,5 untuk layar 1080×2400 terhadap acuan 1080×1920.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kepadatan piksel CSS DPR atau perancangan komponen Figma di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Melindungi konsistensi tata letak antarmuka di seluruh target perangkat Android dan iOS Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Constant Pixel Size hingga tombol yang pas di editor PC berubah menjadi titik kecil tak terbaca di ponsel layar 2K.</p>
  </details>
  <details>
  <summary><h3>D. TextMeshPro dan Kualitas Teks Tajam</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan teks, skor, dan dialog yang tetap tajam pada segala ukuran zoom tanpa tepi kabur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi aset Font Asset TextMeshPro (SDF), outline kontras, serta penyesuaian ukuran otomatis (Auto Size) secara bijak.</p>
  <h4>Poin bahasan</h4><p>Mengapa TextMeshPro (Signed Distance Field) jauh mengungguli komponen Legacy Text bitmap; dukungan karakter aksen, ikon inline, dan rich text sederhana; pencegahan alokasi string berlebih saat menampilkan angka skor.</p>
  <h4>Definisi &amp; notasi</h4><p>TextMeshPro menggunakan teknologi Signed Distance Field (SDF) yang menyimpan informasi jarak tepi huruf sehingga teks tetap tajam saat diperbesar atau diberi efek garis luar (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggunaan efisien: (1) buat Font Asset khusus berisi rentang karakter yang dibutuhkan saja guna menghemat memori tekstur, (2) gunakan SetText untuk angka dinamis tanpa membentuk banyak string sampah, (3) batasi Auto Size hanya pada label tombol yang mungkin diterjemahkan ke bahasa panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbarui teks waktu tersisa memakai tmpText.SetText(template format angka satu desimal, timeLeft) menghindari penggabungan string berulang setiap bingkai dan menjaga tekstur huruf tetap tajam baik pada resolusi 720p maupun 1440p. Latihan: sebutkan 2 keuntungan teknis SDF dibanding tekstur bitmap biasa untuk judul gim.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan tipografi cetak editorial atau aksesibilitas pembaca layar HTML (Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menopang keterbacaan angka ekonomi, skor, dan tombol menu yang terhubung dengan optimasi GC Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat ratusan Font Asset raksasa untuk setiap variasi warna dan ukuran huruf padahal satu SDF Font Asset sudah mendukung berbagai skala.</p>
  </details>
  <details>
  <summary><h3>E. Scroll View, Layout Group, dan Pengaturan Navigasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar item inventaris atau pilihan level secara otomatis dan rapi tanpa menata satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Horizontal/Vertical/Grid Layout Group, Content Size Fitter, dan ScrollRect dengan navigasi gamepad yang benar.</p>
  <h4>Poin bahasan</h4><p>Kegunaan Layout Group untuk merapikan grid kartu atau toko item; beban rebuild berlebih bila Layout Group bertumpuk sangat dalam; pengaturan Explicit Navigation agar tombol menu dapat digeser dengan D-pad atau keyboard.</p>
  <h4>Definisi &amp; notasi</h4><p>Layout Group secara otomatis mengatur posisi dan ukuran elemen UI anak berdasarkan aturan baris, kolom, dan jarak tepi (padding/spacing) (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur daftar bersih: (1) pasangkan ScrollRect dengan Viewport dan Content, (2) letakkan VerticalLayoutGroup dan ContentSizeFitter hanya pada objek Content, (3) nonaktifkan Layout Group setelah daftar statis terbentuk jika berisi puluhan item besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada menu pemilihan 24 level, menaruh tombol di dalam GridLayoutGroup 4 kolom otomatis menyejajarkan seluruh tombol meski teks label berbeda panjang. Mematikan VerticalLayoutGroup di menu statis mencegah hitungan ulang tiap kali tombol berkedip. Latihan: susun hierarki GameObject minimal untuk satu daftar gulir berisi kartu inventaris.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas virtualisasi daftar ribuan baris untuk aplikasi sistem operasi bisnis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen uGUI sebelum mempraktikkan efek transisi UI dan umpan balik audio pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh Layout Group bersarang lima tingkat sekaligus dengan ContentSizeFitter di tiap lapisan sehingga antarmuka lambat dirender saat dibuka.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi Safe Area untuk Layar Berponi (Notch)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tombol dan angka status tertutup kamera depan, lekukan sudut layar, atau bilah gestur ponsel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca Screen.safeArea melalui skrip C# ringkas untuk membatasi panel HUD di dalam area aman layar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan dimensi Screen penuh dengan area aman (safe area) pada ponsel Android dan iOS modern; cara mengonversi koordinat piksel safeArea menjadi rentang anchorMin dan anchorMax ternormalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Safe Area adalah persegi panjang di dalam layar perangkat yang bebas dari potongan kamera (notch/punch-hole), sudut membulat, dan bilah navigasi sistem (Unity Technologies, 2024; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyesuaian otomatis: (1) baca Rect safeArea = Screen.safeArea, (2) bagi koordinat posisi dan sudut ujung dengan Screen.width dan Screen.height untuk memperoleh anchorMin dan anchorMax (0 sampai 1), (3) terapkan pada panel induk HUD sambil membiarkan latar warna tetap penuh layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tombol kembali diletakkan di sudut kiri-atas tanpa penyesuaian Safe Area, tombol tersebut tertutup lubang kamera depan pada ponsel berponi. Menempatkannya di dalam panel SafeArea otomatis menggesernya 24 sampai 48 piksel ke zona aman. Latihan: hitung nilai anchorMin.y apabila bagian bawah layar memiliki bilah gestur setinggi 90 piksel pada resolusi tinggi 2400 piksel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas panduan desain antarmuka asli iOS SwiftUI atau Android Jetpack Compose.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan antarmuka uGUI sebelum masuk ke sistem Audio dan VFX pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gambar latar belakang menu utama ke dalam panel Safe Area sehingga tampak garis hitam kosong di sisi poni layar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Audio, Audio Mixer, dan Efek Partikel (VFX)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pengelolaan musik latar, efek suara spasial, pengendalian volume lewat Audio Mixer, serta efek visual partikel ringan untuk memperkuat umpan balik aksi.</p>
  <details>
  <summary><h3>A. Impor Audio Clip: Decompress, Compressed, dan Streaming</h3></summary>
  <p><strong>Catatan:</strong> Mengatur format pemuatan audio yang tepat agar memori RAM tetap hemat di perangkat seluler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih Load Type (Decompress On Load, Compressed In Memory, Streaming) dan kompresi Vorbis atau ADPCM sesuai durasi klip.</p>
  <h4>Poin bahasan</h4><p>Perbedaan efek suara pendek yang sering diputar dibanding musik latar panjang 2 menit; perhitungan kebutuhan memori PCM mentah dibanding Vorbis terkompresi; pengaturan Force To Mono untuk audio spasial 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>AudioClip adalah aset suara Unity yang perilaku pemuatan dan dekompresinya ditentukan oleh pengaturan Load Type dan Compression Format (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan impor: (1) gunakan Decompress On Load + ADPCM untuk efek suara pendek (&lt; 2 detik) agar latensi instan, (2) gunakan Compressed In Memory + Vorbis untuk suara menengah (2 sampai 10 detik), (3) gunakan Streaming + Vorbis untuk musik latar panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lagu latar stereo 2 menit (120 detik) pada 44,1 kHz PCM 16-bit memakan memori sekitar 20,19 MB bila didekompresi penuh di RAM. Dengan format Vorbis 128 kbps berstatus Streaming, ukurannya turun menjadi sekitar 1,83 MB dan hampir tidak memenuhi RAM. Latihan: tentukan Load Type dan Compression Format bagi bunyi tembakan, dialog 8 detik, dan musik menu utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik komposisi musik atau pencampuran mastering eksternal di perangkat lunak DAW.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan aset suara hemat memori sebelum dirangkai pada Audio Mixer di Subbab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel seluruh berkas musik panjang menjadi Decompress On Load sehingga gim seluler langsung kehabisan RAM saat memuat menu.</p>
  </details>
  <details>
  <summary><h3>B. Audio Mixer, Grouping, dan Konversi Desibel Volume</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kontrol volume terpisah yang terasa alami bagi telinga manusia untuk Master, Musik, dan Efek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang grup Audio Mixer dan mengonversi nilai slider UI linear (0,0001 sampai 1) menjadi skala logaritmik desibel.</p>
  <h4>Poin bahasan</h4><p>Mengapa telinga manusia menangkap kekerasan suara secara logaritmik bukan linear; pengaturan Exposed Parameter di Audio Mixer; pemanfaatan Snapshot untuk meredam suara musik saat menu jeda terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Audio Mixer mengatur perutean, volume, dan efek pemrosesan beberapa jalur AudioSource secara berkelompok menggunakan satuan desibel (dB) (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus konversi slider UI ke desibel: dB = Mathf.Log10(nilaiSlider) dikali 20, dengan batas bawah slider 0,0001 (sekitar -80 dB alias senyap) agar tidak terjadi Log10(0) bernilai tak terhingga negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nilai slider 1,0, hasilnya adalah 0 dB (penuh). Pada nilai 0,5, hasilnya sekitar -6 dB. Pada nilai 0,1, hasilnya -20 dB. Konversi ini membuat pergeseran slider terasa mulus di seluruh rentang dibandingkan memotong garis lurus. Latihan: hitung nilai dB yang dikirim ke Audio Mixer ketika slider pemain berada di posisi 0,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan efek reverb konvolusi akustik ruangan kompleks.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan kontrol pengaturan aksesibilitas kenyamanan suara pada Bab 9 dan Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan slider pengaturan berjalan dari 0 hingga 1 langsung ke fungsi Log10 tanpa batas minimum sehingga muncul nilai NaN atau -Infinity.</p>
  </details>
  <details>
  <summary><h3>C. Audio Spasial 2D vs 3D dan Optimasi AudioSource</h3></summary>
  <p><strong>Catatan:</strong> Mengatur agar suara langkah kaki atau ledakan terdengar datang dari arah dan jarak aslinya di dunia permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel Spatial Blend, Min/Max Distance, dan Rolloff Curve pada AudioSource serta menghindari pemutaran suara berlebihan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suara 2D (non-posisional seperti klik UI dan musik) dengan suara 3D (menurun seiring jarak dari AudioListener); kegunaan PlayOneShot untuk efek tumpang tindih ringan; batas jumlah suara aktif simultan (Real/Virtual Voices).</p>
  <h4>Definisi &amp; notasi</h4><p>AudioSource memancarkan bunyi dari posisi GameObject sementara AudioListener pada kamera menangkap posisi dan arah dengar pemain (Unity Technologies, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata suara rapi: (1) pastikan hanya ada tepat satu AudioListener aktif per scene, (2) atur Spatial Blend = 0 untuk UI/musik dan 1 untuk objek dunia 3D, (3) batasi Max Distance agar bunyi di ujung peta tidak memboroskan kanal suara.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat 15 ledakan kecil terjadi serentak, membatasi jumlah pemutaran suara sejenis dan memberi variasi pitch acak antara 0,92 sampai 1,08 mencegah audio pecah (clipping) sekaligus membuat efek terdengar lebih alami. Latihan: tentukan pengaturan Spatial Blend dan Rolloff bagi bunyi api unggun serta bunyi tombol klik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi middleware audio eksternal berskala AAA seperti FMOD atau Wwise.</p>
  <h4>Keterkaitan</h4><p>Memperkuat umpan balik ruang dan keterbacaan aksi dari Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menaruh komponen AudioListener ganda pada dua kamera sehingga Unity terus mencetak peringatan dan suara 3D menjadi kacau.</p>
  </details>
  <details>
  <summary><h3>D. Particle System (Shuriken) untuk VFX Ringan</h3></summary>
  <p><strong>Catatan:</strong> Membangun efek percikan, debu langkah, asap, dan ledakan sederhana yang tajam namun tetap ramah performa mobile.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur Emission, Shape, Start Lifetime, Color over Lifetime, dan ukuran maksimum partikel agar bebas lonjakan GPU.</p>
  <h4>Poin bahasan</h4><p>Parameter inti Particle System; alasan membatasi Max Particles dan luas permukaan partikel transparan (overdraw); perbedaan pemanggilan Play/Stop dibanding menghancurkan dan melahirkan ulang GameObject partikel terus-menerus.</p>
  <h4>Definisi &amp; notasi</h4><p>Particle System Unity (Shuriken) menyimulasikan sekumpulan quad billboard ringan untuk menciptakan efek visual dinamis seperti api, asap, debu, dan kilatan sihir (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah optimasi efek: (1) batasi Max Particles secukupnya (misalnya 15 sampai 40 untuk percikan kecil), (2) gunakan satu material atlas transparan yang sama bila memungkinkan, (3) atur Stop Action ke Disable bila digabung dengan Object Pooling.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim aksi Android, mengganti partikel kabut raksasa yang menutupi 80% layar dengan 8 gumpalan kecil berdurasi 0,6 detik memangkas beban pixel overdraw GPU secara drastis sambil menjaga pandangan pemain tetap bersih. Latihan: susun daftar 4 modul utama Particle System untuk membuat efek debu pendaratan kaki karakter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan VFX berbasis GPU compute shader pada VFX Graph HDRP.</p>
  <h4>Keterkaitan</h4><p>Menyokong efek visual dampak pukulan yang dipicu Animation Event Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk puluhan partikel transparan berukuran besar tepat di depan kamera hingga GPU ponsel melambat akibat overdraw ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Hitstop, Flash Material, dan Koordinasi Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan suara, partikel, dan perubahan visual singkat dalam satu momen benturan yang memuaskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan efek kilat putih singkat (material flash) dan jeda waktu mikro tanpa mengacaukan simulasi fisika.</p>
  <h4>Poin bahasan</h4><p>Cara kerja efek flash memakai MaterialPropertyBlock agar tidak membuat salinan material baru di memori; pengaturan durasi hitstop singkat memakai WaitForSecondsRealtime; pemisahan pemanggilan suara, kamera, dan partikel lewat event.</p>
  <h4>Definisi &amp; notasi</h4><p>MaterialPropertyBlock memungkinkan pengubahan properti warna atau intensitas kilatan per objek tanpa memutus pembagian batching maupun menggandakan aset material di memori (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi dampak: (1) saat serangan mengenai sasaran, picu suara dampak dan partikel percikan, (2) ubah warna karakter menjadi putih selama 0,08 detik lewat MaterialPropertyBlock, (3) opsional turunkan timeScale ke 0,05 selama 0,04 detik waktu nyata hanya untuk pukulan kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah renderer.material.color secara langsung diam-diam menciptakan salinan material baru yang membocorkan memori saat puluhan musuh terkena pukulan. Memakai MaterialPropertyBlock menjaga jumlah material tetap satu sepanjang permainan. Latihan: susun urutan 4 reaksi umpan balik dalam 0,10 detik saat pedang pemain mengenai bos.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan grafik pasca-proses bloom atau tone mapping kompleks di URP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem Audio dan VFX Bab 10 dengan mekanika game feel pada Buku 18 dan optimasi memori Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi timeScale ke nol saat hitstop tanpa mengembalikan ke 1,0 ketika karakter kalah sehingga permainan membeku selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: AI Musuh Dasar, NavMesh, dan Mesin Status</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik praktis membuat karakter non-pemain (NPC) yang mampu bergerak menghindari rintangan dengan NavMesh dan beralih perilaku secara cerdas memakai Finite State Machine.</p>
  <details>
  <summary><h3>A. NavMesh Baking dan Komponen NavMeshAgent</h3></summary>
  <p><strong>Catatan:</strong> Membuat musuh dapat menemukan jalan memutar menghindari dinding dan meja secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanggang (bake) permukaan berjalan NavMesh serta mengonfigurasi kecepatan, radius, dan Stopping Distance pada NavMeshAgent.</p>
  <h4>Poin bahasan</h4><p>Peran komponen NavMeshSurface pada paket AI Navigation; pengaturan tinggi langkah (step height) dan kemiringan maksimum lereng; pencegahan musuh saling menumpuk dengan Avoidance Priority dan Stopping Distance.</p>
  <h4>Definisi &amp; notasi</h4><p>Navigation Mesh (NavMesh) adalah representasi poligon terhubung yang menandai area mana saja dalam level 3D yang sah untuk dilewati agen kecerdasan buatan (Gregory, 2018; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar: (1) tandai seluruh lantai dan rintangan statis level, (2) lakukan bake NavMesh dengan ukuran radius dan tinggi sesuai model musuh, (3) pasang NavMeshAgent pada Prefab musuh lalu perbarui SetDestination secukupnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Memanggil agent.SetDestination(player.position) setiap bingkai Update pada 30 musuh memaksa mesin menghitung ulang 30 jalur per detik berkali-kali. Memperbaruinya setiap 0,25 detik melalui timer atau Coroutine langsung menghemat beban CPU tanpa perubahan terlihat. Latihan: sebutkan 3 parameter NavMeshAgent yang perlu disesuaikan untuk musuh raksasa dibanding musuh kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan algoritma pencarian jalur A-star atau Dijkstra dari nol (dibahas di cabang Algoritma).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pergerakan taktis musuh yang berinteraksi dengan deteksi garis pandang Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan NavMeshAgent bersamaan dengan gaya dorong Rigidbody dinamis aktif tanpa menonaktifkan salah satunya sehingga agen bergetar atau terbang.</p>
  </details>
  <details>
  <summary><h3>B. Finite State Machine (FSM) dalam C#</h3></summary>
  <p><strong>Catatan:</strong> Mengatur perpindahan perilaku musuh seperti Patroli, Mengejar, Menyerang, dan Mundur secara terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pola state machine berbasis enum sederhana atau kelas antarmuka (IState) yang bebas percabangan if-else raksasa.</p>
  <h4>Poin bahasan</h4><p>Mengapa deretan puluhan bool seperti isChasing, isAttacking, dan isStunned mudah berbenturan; struktur metode Enter, Tick/Update, dan Exit pada setiap state; pemilihan FSM enum untuk musuh ringan dibanding FSM berbasis kelas untuk bos kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Finite State Machine (FSM) adalah pola pemrograman yang memastikan satu agen selalu berada di tepat satu status perilaku aktif pada satu waktu dengan syarat transisi yang tegas (Nystrom, 2014; Gamma et al., 1994).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur merancang FSM: (1) daftarkan semua status yang saling eksklusif, (2) tulis tabel syarat pindah antar-status, (3) tempatkan persiapan seperti menyalakan animasi di Enter, logika berjalan di Tick, dan pembersihan di Exit.</p>
  <h4>Contoh &amp; latihan</h4><p>Musuh penjaga mulai di status Patrol (berjalan di antara 3 titik). Saat jarak pemain di bawah 8 meter dan Raycast bersih, ia beralih ke Chase. Saat jarak di bawah 2 meter, ia masuk ke Attack lalu berhenti bergerak. Latihan: gambar tabel transisi 4 status untuk musuh pemanah jarak jauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur Behavior Tree visual kompleks atau sistem Goal-Oriented Action Planning (GOAP) skala AAA.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pola desain klasik Gamma et al. (1994) langsung untuk perilaku NPC Unity.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 12 kondisi bool dalam satu blok if-else panjang hingga musuh dapat menyerang sambil berlari dalam keadaan mati.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Pemain: Jarak, Sudut Pandang, dan Raycast</h3></summary>
  <p><strong>Catatan:</strong> Membuat kesadaran musuh terasa wajar dengan tidak mendeteksi pemain yang bersembunyi di balik tembok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pengecekan jarak kuadrat (sqrMagnitude), sudut kerucut pandang (Vector3.Dot), dan Raycast penghalang.</p>
  <h4>Poin bahasan</h4><p>Mengapa membandingkan sqrMagnitude lebih cepat dibanding jarak Vector3.Distance yang memakai akar kuadrat; fungsi dot product untuk memeriksa apakah pemain berada di depan mata musuh; penguncian garis pandang terhadap lapisan dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi Dot Product antara vektor hadap musuh dan vektor arah menuju pemain bernilai positif saat pemain berada di depan (sudut kurang dari 90 derajat) dan mendekati 1 saat tepat di garis tengah pandang (Lengyel, 2011; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengecekan hemat CPU (dari termurah ke termahal): (1) periksa jarak kuadrat &lt;= radius kuadrat, (2) periksa nilai Dot Product &gt;= cos(setengah sudut pandang), (3) baru tembakkan Physics.Raycast ke lapisan penghalang dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan radius deteksi 10 meter dan sudut pandang 90 derajat (setengah sudut 45 derajat, nilai cos = 0,707), sistem langsung mengabaikan pemain yang berada di belakang punggung musuh atau berjarak 15 meter tanpa pernah menjalankan Raycast. Latihan: hitung nilai ambang cosinus untuk sudut kerucut pandang 120 derajat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi pendengaran gema akustik 3D penuh di dalam ruangan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan kueri Raycast Bab 6.C ke dalam syarat transisi FSM Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Physics.Raycast ke arah pemain setiap bingkai meski musuh berada di ujung peta atau menghadap ke belakang.</p>
  </details>
  <details>
  <summary><h3>D. Patroli Waypoint dan Area Gerak Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menghidupkan dunia permainan dengan rute penjagaan berulang atau pergerakan acak alami dalam batas aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar titik jalur (waypoint) dengan indeks melingkar serta jeda mengamati di tiap sudut.</p>
  <h4>Poin bahasan</h4><p>Penggunaan array Transform waypoint dan operator modulo untuk kembali ke titik awal; pemanfaatan Gizmos di Editor agar rute patroli terlihat sebagai garis panduan; variasi jeda diam singkat agar gerakan tidak terasa mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Waypoint patrol adalah urutan titik koordinat terdefinisi di dalam scene yang dilalui agen secara siklis atau acak sebagai jalur navigasi dasar (Gregory, 2018; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi: (1) simpan urutan Transform waypoint pada objek terpisah di luar induk musuh agar tidak ikut bergerak, (2) saat agent.remainingDistance &lt;= 0,3 meter, tunggu 1,5 detik lalu geser indeks ke (i + 1) mod panjang array, (3) gambar garis penghubung di metode OnDrawGizmos.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika titik waypoint diletakkan sebagai anak di dalam GameObject musuh, titik tujuan akan ikut bergeser menjauh selamanya seiring langkah musuh. Menyimpannya dalam folder induk terpisah di Hierarchy menyelesaikan bug tersebut. Latihan: sebutkan cara mengubah rute melingkar (loop) menjadi bolak-balik (ping-pong) pada 4 titik waypoint.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penjadwalan rutinitas harian NPC kota terbuka berisi ratusan karakter.</p>
  <h4>Keterkaitan</h4><p>Melengkapi status Patrol pada FSM Bab 11.B dan pengaturan NavMesh Bab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan titik patroli tepat di dalam collider tembok sehingga agen terus berputar di tempat gagal mencapai titik tujuan.</p>
  </details>
  <details>
  <summary><h3>E. Pola Spawner Gelombang Musuh dan Batas Aktif</h3></summary>
  <p><strong>Catatan:</strong> Mengatur kemunculan musuh secara terstruktur tanpa membanjiri perangkat pemain dengan ratusan objek sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun skrip WaveSpawner berbasis Coroutine dan ScriptableObject untuk mengatur komposisi musuh tiap gelombang.</p>
  <h4>Poin bahasan</h4><p>Pemasangan titik spawn di luar pandangan kamera atau dengan efek portal persiapan; pembatasan jumlah musuh hidup maksimum serentak; penggabungan spawner dengan Object Pooling agar bebas jeda frame drop.</p>
  <h4>Definisi &amp; notasi</h4><p>Wave spawner adalah pengendali urutan waktu, jumlah, dan lokasi kemunculan musuh yang membaca parameter gelombang dari data terstruktur (Hocking, 2022; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) buat wadah data WaveData berisi tipe Prefab, jumlah musuh, dan jeda antar-muncul, (2) jalankan Coroutine yang memeriksa batas musuh hidup aktif sebelum memunculkan berikutnya, (3) picu event OnWaveCompleted saat seluruh musuh gelombang kalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelombang ke-3 yang berisi 25 musuh tetapi batas aktif perangkat adalah 8 musuh, spawner hanya mempertahankan maksimal 8 musuh hidup di arena; begitu 1 musuh tumbang, barulah musuh berikutnya muncul dari portal. Latihan: rancang struktur data sederhana untuk 3 gelombang musuh berbeda tingkat kesulitan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyeimbangan angka ekonomi atau kurva kesulitan gelombang (dibahas pada Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemisahan data konfigurasi menuju ScriptableObject di Bab 12 dan pooling Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memunculkan 50 Prefab musuh kompleks dalam satu bingkai tunggal sehingga layar ponsel membeku beberapa detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Arsitektur Data: ScriptableObject, Pola Desain, dan Save</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah teknik menyimpan data terpisah dari logika scene memakai ScriptableObject, pola desain perangkat lunak gim esensial, serta penyimpanan progres pemain yang aman.</p>
  <details>
  <summary><h3>A. ScriptableObject sebagai Wadah Data dan Konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan data statistik senjata, item, atau musuh agar mudah diubah desainer tanpa menyentuh kode maupun Prefab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat kelas turunan ScriptableObject dengan atribut CreateAssetMenu untuk menyimpan profil data bersama.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ScriptableObject (aset data ringan tanpa Transform di Project) dibanding MonoBehaviour (menempel pada objek scene); penghematan RAM karena 100 musuh berbagi satu aset data statistik yang sama; bahaya mengubah nilai runtime aset langsung di Editor.</p>
  <h4>Definisi &amp; notasi</h4><p>ScriptableObject adalah kelas data Unity yang dapat diserialisasi menjadi aset terpisah di disk dan dibagikan oleh banyak objek scene sekaligus tanpa menggandakan data di memori (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemakaian rapi: (1) turunkan kelas WeaponData dari ScriptableObject dan tambahkan atribut CreateAssetMenu, (2) simpan variabel bacaan seperti damage, fireRate, dan icon, (3) jaga agar status sementara seperti sisa peluru tetap disimpan di komponen MonoBehaviour runtime.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 50 prajurit tombak masing-masing menyimpan salinan ikon, deskripsi, dan 15 angka statistik dalam skripnya, perubahan harga memerlukan penyuntingan berulang. Merujuk satu aset EnemyStatsSO memungkinkan seluruh 50 prajurit otomatis membaca angka terbaru dengan memori jauh lebih hemat. Latihan: rancang 5 properti penting untuk aset ItemDataSO pada gim RPG.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi basis data relasional SQL server jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemisahan data dari logika yang selaras dengan prinsip kebersihan kode Bab 2 dan GDD lembar lajur Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data berubah-ubah seperti HP saat ini langsung di dalam ScriptableObject sehingga nilai terlanjur tersisa nol saat permainan diulang di Editor.</p>
  </details>
  <details>
  <summary><h3>B. Pola Desain Esensial: Observer, State, Command, dan Factory</h3></summary>
  <p><strong>Catatan:</strong> Mengenali empat pola arsitektur perangkat lunak yang paling terbukti menjaga proyek gim menengah tetap teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Observer untuk komunikasi lepas, Command untuk undo/aksi input, serta Factory untuk pembuatan objek terkendali.</p>
  <h4>Poin bahasan</h4><p>Ringkasan fungsi praktis empat pola dari Nystrom (2014) dan Gamma et al. (1994); kapan suatu pola justru berlebihan bagi gim kecil (over-engineering); contoh nyata tiap pola pada arsitektur skrip Unity.</p>
  <h4>Definisi &amp; notasi</h4><p>Design pattern adalah solusi arsitektural teruji untuk masalah rekayasa perangkat lunak berulang yang membantu mengurangi ketergantungan antar-kelas (Gamma et al., 1994; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan penerapan pragmatis: (1) gunakan Observer (C# event) untuk pembaruan HUD dan audio, (2) gunakan State untuk AI atau fase gim (Menu/Playing/Paused), (3) gunakan Command jika gim butuh fitur batalkan langkah (undo) atau rekaman ulang, (4) terapkan hanya pola yang menjawab masalah nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim teka-teki mendorong kotak, membungkus setiap geseran pemain menjadi objek MoveCommand yang menyimpan koordinat lama dan baru memungkinkan fitur tombol Batalkan (Undo) bekerja instan hanya dengan menumpuk perintah ke sebuah Stack. Latihan: pilih satu masalah nyata pada proyek Unity Anda dan cocokkan dengan pola yang paling sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pola arsitektur enterprise kompleks seperti CQRS atau Service Mesh.</p>
  <h4>Keterkaitan</h4><p>Memperluas penerapan antarmuka Bab 2.D, event Bab 2.E, dan FSM Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan seluruh 23 pola buku teks ke dalam gim kasual sederhana hingga jumlah berkas kode meledak tanpa manfaat fungsional.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Singleton Aman dan Alternatifnya</h3></summary>
  <p><strong>Catatan:</strong> Mengelola layanan tunggal seperti pengelola audio atau status gim tanpa menciptakan ketergantungan global yang rapuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis penjaga duplikasi Singleton dengan aman atau menggantinya memakai referensi ScriptableObject Channel.</p>
  <h4>Poin bahasan</h4><p>Mengapa Singleton mudah menjadi jebakan tersembunyi ketika scene dimuat ulang; perbedaan Instance statis sederhana dibanding DontDestroyOnLoad; risiko ketergantungan tersembunyi saat menulis pengujian unit otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola Singleton memastikan hanya ada tepat satu instance dari suatu kelas layanan dalam ruang lingkup aplikasi serta menyediakan titik akses global kepadanya (Gamma et al., 1994; Nystrom, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keamanan minimal: (1) pada Awake, periksa apakah Instance sudah terisi oleh objek lain; jika ya langsung panggil Destroy(gameObject) dan return, (2) batasi Singleton hanya untuk layanan infrastruktur sejati seperti AudioManager atau SceneLoader, (3) hindari mengikat logika musuh ke terlalu banyak Singleton.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah AudioManager bertanda DontDestroyOnLoad ada di MainMenu dan pemain kembali ke MainMenu dari Level01, tanpa penjaga duplikasi akan muncul dua AudioManager sekaligus dan suara musik bergema dobel. Penjaga Destroy langsung mencegah cacat itu. Latihan: sebutkan 1 kelebihan dan 1 kekurangan memakai Singleton dibanding Event Channel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerangka kerja Dependency Injection eksternal skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjaga keamanan siklus hidup transisi multi-scene Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan seluruh skrip utama (Player, Shop, Quest, Score, UI) sebagai Singleton global sehingga kode berubah menjadi jaring kusut sulit diuji.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Penyimpanan: PlayerPrefs versus Serialisasi JSON</h3></summary>
  <p><strong>Catatan:</strong> Memilih media penyimpanan yang tepat untuk preferensi volume suara dibanding data progres pemain yang rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan dan membaca struktur data SaveData memakai JsonUtility ke folder Application.persistentDataPath secara aman.</p>
  <h4>Poin bahasan</h4><p>Kelebihan PlayerPrefs untuk pengaturan ringan (volume, bahasa, opsi getar); kelemahan PlayerPrefs untuk data besar dan struktur bersarang; keamanan penggunaan Application.persistentDataPath di Android, iOS, dan PC.</p>
  <h4>Definisi &amp; notasi</h4><p>Application.persistentDataPath adalah direktori sistem operasi khusus per aplikasi yang diizinkan untuk operasi tulis-baca berkas permanen lintas pembaruan aplikasi (Unity Technologies, 2024; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur simpan JSON aman: (1) buat kelas SaveData beranotasi Serializable berisi field datar seperti skor, indeks level, dan daftar ID item, (2) tulis string JSON terlebih dahulu ke berkas sementara (dot-tmp) lalu ganti nama ke berkas utama (atomic swap) agar berkas tidak korup saat ponsel mati mendadak, (3) beri penanganan galat bila berkas belum ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain menamatkan level 3, data disimpan ke savegame.json berisi levelTerbuka = 4 dan koin = 1.250. Ketika gim dibuka ulang besok, jika berkas tersedia langsung dibaca memakai JsonUtility.FromJson; bila belum ada (pemain baru), buat objek default. Latihan: rancang struktur SaveData minimal untuk gim petualangan 2D dengan inventaris 10 slot.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi penyimpanan cloud lintas perangkat Google Play Games atau Steam Cloud API.</p>
  <h4>Keterkaitan</h4><p>Menopang kelangsungan meta-loop lintas sesi yang dirancang pada Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh data inventaris kompleks sebagai puluhan kunci string terpisah di dalam PlayerPrefs atau memakai BinaryFormatter yang tidak aman.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Versi Save dan Keamanan Dasar Data Lokal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah berkas simpanan lama merusak gim setelah pembaruan konten dirilis ke toko aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan penanda saveVersion pada struktur JSON dan jalur migrasi sederhana serta memahami batas keamanan data klien.</p>
  <h4>Poin bahasan</h4><p>Mengapa penambahan field baru pada pembaruan gim dapat memicu nilai nol atau null pada data pemain lama; prinsip bahwa berkas JSON lokal di perangkat pengguna selalu dapat disunting oleh pemain mahir; kapan validasi wajib pindah ke server.</p>
  <h4>Definisi &amp; notasi</h4><p>Migrasi versi berkas simpanan adalah prosedur penyesuaian otomatis struktur data lama ke skema terbaru menggunakan penanda nomor versi eksplisit (Martin, 2008; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keamanan pembaruan: (1) sertakan int saveVersion = 1 sejak rilis perdana, (2) saat memuat berkas dengan versi lebih rendah, isi nilai bawaan yang masuk akal untuk field baru, (3) untuk gim daring kompetitif, jangan pernah mempercayai nilai koin atau skor mentah dari berkas klien tanpa verifikasi server.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembaruan versi 1.2 yang menambah fitur bahasa dan skin baru, fungsi pemuatan memeriksa if (data.saveVersion &lt; 2) lalu mengisi pengaturan default bahasa Indonesia dan menaikkan saveVersion menjadi 2 tanpa menghapus progres level pemain. Latihan: jelaskan risiko menyimpan nilai mata uang premium hanya di file JSON lokal tanpa verifikasi server.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem enkripsi asimetris atau arsitektur anti-cheat tingkat kernel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketahanan data lokal Bab 12.D sebelum masuk ke pengujian otomatis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nama variabel lama di dalam kelas SaveData tanpa memberi nomor versi migrasi sehingga seluruh progres pemain lama hilang saat pembaruan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Debugging, Error Handling, dan Pengujian Kode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pengembang dengan keterampilan melacak bug secara sistematis memakai Unity Debugger, menulis pesan log terarah, serta memverifikasi logika inti lewat Unit Test.</p>
  <details>
  <summary><h3>A. Membaca Galat C# dan Exception Umum di Unity</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dan memperbaiki galat kompilasi maupun runtime yang paling sering menghentikan pengembangan pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis NullReferenceException, IndexOutOfRangeException, MissingReferenceException, dan kesalahan sintaks dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan compile-time error (gagal masuk Play Mode) dibanding runtime exception (muncul saat bermain); cara membaca stack trace dari baris atas ke bawah; arti warna pesan Console (putih, kuning peringatan, merah galat).</p>
  <h4>Definisi &amp; notasi</h4><p>Stack trace adalah jejak urutan pemanggilan metode tepat pada saat galat terjadi yang menunjuk langsung ke nama berkas skrip dan nomor baris pemicu (Microsoft, 2024; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosis cepat: (1) klik pesan galat merah di Console untuk menyorot lokasi baris sumber, (2) periksa objek mana yang bernilai null pada ekspresi bertitik (misalnya a.b.c), (3) selalu perbaiki galat paling pertama karena galat berikutnya kerap sekadar efek berantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesan NullReferenceException pada baris scoreText.text = score.ToString(); menunjukkan variabel scoreText belum diseret di Inspector atau objek teks sudah hancur. Memeriksa assignment Inspector atau menambah null check menyelesaikan akar masalah dalam 10 detik. Latihan: jelaskan perbedaan penyebab antara IndexOutOfRangeException dan MissingReferenceException.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis core dump biner tingkat sistem operasi Linux atau Windows.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan seluruh skrip siklus hidup Bab 4 dan akses komponen Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menutupi galat dengan blok try-catch kosong yang menelan kesalahan tanpa catatan sehingga bug berbahaya tersembunyi hingga rilis.</p>
  </details>
  <details>
  <summary><h3>B. Debug.Log Terarah, Assert, dan Gizmos Visual</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan penanda diagnostik yang rapi tanpa membanjiri jendela Console maupun mengganggu build rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Debug.Log dengan konteks objek, Debug.Assert untuk menguji asumsi, serta OnDrawGizmos untuk memantau jarak fisik.</p>
  <h4>Poin bahasan</h4><p>Mengapa mencetak Debug.Log di dalam Update ratusan kali merusak performa editor; penggunaan parameter context object agar klik log langsung menyorot GameObject terkait; pembungkusan log khusus editor memakai direktif kondisional.</p>
  <h4>Definisi &amp; notasi</h4><p>Debug.Assert adalah pemeriksaan diagnostik yang hanya mengeluarkan peringatan galat bila kondisi kebenaran wajib (invarian) dilanggar selama pengujian (Martin, 2008; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur debugging visual: (1) sisipkan parameter gameObject pada Debug.Log('HP habis', gameObject), (2) gunakan Debug.Assert(maxHp &gt; 0, 'maxHp harus positif'), (3) gambar radius serang dan jalur patroli dengan Gizmos.DrawWireSphere di OnDrawGizmosSelected.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menyelidiki mengapa musuh gagal memukul pemain, menggambar bola kawat merah sebesar radius serang di OnDrawGizmosSelected langsung memperlihatkan bahwa jarak serang lebih pendek dari stopping distance NavMeshAgent. Masalah terpecahkan secara visual dalam satu menit. Latihan: rancang 2 asumsi penting yang layak dijaga memakai Debug.Assert pada skrip inventaris.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemantauan log server jarak jauh ELK stack atau Sentry enterprise.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pengecekan jarak deteksi AI Bab 11.C dan Raycast Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan ratusan panggilan Debug.Log aktif pada build rilis Android sehingga menyebabkan alokasi string dan penurunan FPS.</p>
  </details>
  <details>
  <summary><h3>C. Breakpoint dan Debugger IDE Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan eksekusi gim tepat di baris bermasalah untuk memeriksa nilai seluruh variabel secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan Visual Studio atau JetBrains Rider ke Unity Editor memakai Breakpoint, Watch, Step Over, dan Step Into.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Debugger IDE dibanding menulis dan menghapus Debug.Log berulang kali; cara memasang conditional breakpoint (hanya berhenti ketika misalnya hp &lt;= 0); navigasi Call Stack saat memeriksa aliran peristiwa.</p>
  <h4>Definisi &amp; notasi</h4><p>Breakpoint adalah penanda interaktif yang membekukan sementara proses eksekusi program pada baris tertentu agar pengembang dapat memeriksa status memori dan alur logika (Microsoft, 2024; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja debugging: (1) pasang breakpoint pada baris kecurigaan, (2) tekan Attach to Unity di IDE lalu jalankan Play Mode, (3) saat berhenti, periksa nilai variabel di jendela Locals, (4) tekan Step Over (F10) untuk maju satu baris atau Step Into (F11) untuk masuk ke dalam metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melacak mengapa skor melompat dari 90 menjadi 150 hanya pada gelombang ke-4, pengembang memasang breakpoint berkondisi wave == 4 pada metode AddScore. Gim berjalan lancar selama gelombang 1 sampai 3 lalu otomatis berhenti tepat ketika bug terjadi di gelombang ke-4. Latihan: sebutkan perbedaan fungsi Step Over dan Step Into.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debugging jarak jauh biner IL2CPP native ARM menggunakan LLDB.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan perbaikan galat C# pada Subbab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan metode tebak-tebakan dan menambah puluhan Debug.Log tiap kali muncul bug perhitungan kompleks.</p>
  </details>
  <details>
  <summary><h3>D. Unity Test Framework: EditMode vs PlayMode Test</h3></summary>
  <p><strong>Catatan:</strong> Mengotomatiskan pemeriksaan aturan inti agar perbaikan baru tidak diam-diam merusak fitur lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis Unit Test EditMode untuk logika murni C# (seperti rumus HP/XP) dan PlayMode Test untuk simulasi scene.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecepatan eksekusi EditMode (tanpa menjalankan loop scene) dibanding PlayMode (menjalankan MonoBehaviour dan fisika lintas bingkai); pola penulisan Arrange-Act-Assert; pemisahan logika murni dari ketergantungan UnityEngine agar mudah diuji.</p>
  <h4>Definisi &amp; notasi</h4><p>Unit test otomatis adalah skrip kecil independen yang memverifikasi apakah suatu metode menghasilkan keluaran sesuai harapan pada berbagai kondisi masukan normal maupun tepi (Martin, 2008; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membuat pengujian dasar: (1) buka Window General Test Runner, (2) buat folder Tests dengan Assembly Definition terpisah, (3) tulis pengujian EditMode untuk metode hitung kerusakan dengan skenario normal, zirah penuh, dan kerusakan negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi murni CalculateDamage(25, 0.2f) diuji otomatis agar selalu mengembalikan 20, serta CalculateDamage(25, 1.5f) tidak pernah bernilai negatif. Setiap kali kode diubah, menjalankan seluruh tes memakan waktu kurang dari 1 detik di EditMode. Latihan: tulis 3 kasus uji (Arrange-Act-Assert) untuk fungsi penambah XP naik level.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian otomasi antarmuka grafis penuh atau farm perangkat cloud ratusan ponsel.</p>
  <h4>Keterkaitan</h4><p>Menguji ketepatan rumus gameplay yang diwariskan dari dokumen desain Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis seluruh logika perhitungan rumit menyatu erat dengan MonoBehaviour dan Collider hingga mustahil diuji tanpa membuka scene penuh.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Kasus Tepi dan Daftar Periksa QA Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi tindakan tak terduga pemain seperti menekan tombol ganda cepat atau memutus koneksi di tengah aksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist pengujian regresi sederhana sebelum setiap build uji coba dikirimkan ke tim atau penguji.</p>
  <h4>Poin bahasan</h4><p>Kasus tepi klasik pada gim yaitu menekan Pause saat kalah, menekan tombol Mulai dua kali cepat, inventaris penuh, layar diputar, atau aplikasi kembali dari latar belakang (OnApplicationPause); pencatatan langkah reproduksi bug yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian regresi adalah pemeriksaan ulang fitur utama setelah perubahan kode guna memastikan perbaikan baru tidak menimbulkan kerusakan di bagian lain (Thorn, 2018; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist regresi minimal sebelum build: (1) uji alur utuh dari Menu Utama ke Gameplay ke Menang/Kalah lalu Ulangi, (2) tekan tombol penting dua kali cepat, (3) minimalkan aplikasi di ponsel lalu buka kembali (cek audio dan pause), (4) uji resolusi layar sempit dan memanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu bug klasik gim Android adalah musik tetap berbunyi ketika pemain menekan tombol Home ponsel atau menerima telepon. Menangani OnApplicationPause dan memeriksa lewat checklist pra-rilis langsung mencegah keluhan tersebut. Latihan: tambahkan 2 kasus tepi khusus untuk fitur toko item di dalam gim.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi kepatuhan penuh toko konsol Sony, Nintendo, atau Microsoft.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kestabilan kode menuju optimasi performa di Bab 14 dan persiapan build Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji jalur sukses ideal (happy path) dari awal hingga akhir tanpa pernah mencoba aksi tak terduga pemain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Optimasi Performa, Memori, dan Object Pooling</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pengukuran dan pengoptimalan CPU, GPU, Garbage Collector, serta ukuran tekstur agar gim berjalan mulus pada 60 FPS terutama di perangkat seluler kelas menengah.</p>
  <details>
  <summary><h3>A. Unity Profiler: Mengidentifikasi Bottleneck CPU vs GPU</h3></summary>
  <p><strong>Catatan:</strong> Mengukur bagian mana yang benar-benar memperlambat permainan sebelum mengubah kode secara membabi buta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca jendela Profiler (CPU Usage, Rendering, Memory, Physics) dan membedakan hambatan terikat CPU dibanding GPU.</p>
  <h4>Poin bahasan</h4><p>Aturan emas ukur dahulu baru optimasi; memahami anggaran waktu bingkai (16,67 ms untuk 60 FPS, 33,33 ms untuk 30 FPS); perbedaan lonjakan tajam (spike akibat GC atau instansiasi) dibanding beban rata-rata tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Profiling adalah proses pengukuran waktu eksekusi CPU, alokasi memori, dan beban render GPU secara langsung untuk menemukan titik penghambat (bottleneck) nyata (Dickinson, 2017; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur profiling benar: (1) lakukan profiling pada build perangkat target nyata (Development Build + Autoconnect Profiler) bukan hanya di Editor, (2) catat apakah lonjakan berasal dari Scripts, Physics, Rendering, atau GC.Alloc, (3) fokus perbaiki 1 penyumbang waktu terbesar lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada target 60 FPS (anggaran 16,67 ms per bingkai), bila Profiler menunjukkan Scripts hanya memakai 3 ms namun Gfx.WaitForPresent memakan 14 ms, maka gim terikat GPU (misalnya resolusi bayangan atau overdraw terlalu tinggi), bukan lambat di kode C#. Latihan: tentukan kategori optimasi yang perlu diperiksa bila lonjakan GC.Alloc mencapai 2 MB per detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan alat profiler grafis tingkat perangkat keras seperti RenderDoc atau Snapdragon Profiler lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman berbasis bukti sebelum menerapkan teknik pooling Bab 14.B dan kompresi aset Bab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mengoptimalkan skrip matematika kecil yang hanya memakan 0,05 ms padahal penyebab lag sesungguhnya adalah tekstur tak terkompresi.</p>
  </details>
  <details>
  <summary><h3>B. Object Pooling dan Pengurangan Garbage Collector</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan patah-patah (stutter) akibat penciptaan dan penghancuran berulang peluru, partikel, atau musuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan UnityEngine.Pool.ObjectPool untuk mendaur ulang objek aktif dan menjaga GC.Alloc tetap mendekati nol di Update.</p>
  <h4>Poin bahasan</h4><p>Mengapa memanggil Instantiate dan Destroy puluhan kali per menit memicu Garbage Collector yang membekukan bingkai sementara; perbedaan ukuran pool awal dan kapasitas maksimum; penanda reset status wajib saat objek dikembalikan ke pool.</p>
  <h4>Definisi &amp; notasi</h4><p>Object Pooling adalah pola optimasi yang menyiapkan sekumpulan instance objek sejak awal dan mengaktif-nonaktifkannya ulang alih-alih mengalokasikan serta menghancurkan memori terus-menerus (Nystrom, 2014; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur daur ulang aman: (1) gunakan kelas bawaan ObjectPool di namespace UnityEngine.Pool, (2) saat objek diambil (OnGet), nyalakan GameObject dan reset kecepatan serta HP, (3) saat objek kembali (OnRelease), matikan GameObject dan hentikan partikel atau Coroutine.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim penembak meluncurkan 10 peluru per detik yang masing-masing hidup 3 detik. Rata-rata peluru aktif konstan adalah 30 buah. Tanpa pool, terjadi 600 kali Instantiate/Destroy per menit; jika 1 siklus alokasi menghasilkan 2 KB sampah memori, terkumpul 1.200 KB sampah per menit yang memicu stutter. Dengan pool berukuran 30 sampai 40, alokasi selama bertempur turun menjadi nol. Latihan: sebutkan 3 properti peluru yang wajib di-reset saat dikembalikan ke pool.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alokasi memori manual tidak terkelola dengan NativeArray atau Burst Compiler.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pola efisiensi memori di atas pemahaman tipe nilai/rujukan Bab 2.A dan Prefab Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengembalikan objek peluru ke pool tanpa mereset kecepatan Rigidbody sehingga saat ditembakkan ulang ia masih melesat ke arah lama.</p>
  </details>
  <details>
  <summary><h3>C. Kompresi Tekstur, Mipmaps, dan Sprite Atlas</h3></summary>
  <p><strong>Catatan:</strong> Memangkas konsumsi memori video (VRAM) dan panggilan gambar (Draw Call) agar gim ringan di ponsel RAM terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format kompresi tekstur perangkat (ASTC/ETC2), ukuran pangkat dua (POT), serta menggabungkan ikon ke Sprite Atlas.</p>
  <h4>Poin bahasan</h4><p>Mengapa tekstur mentah RGBA32 menghabiskan memori sangat besar; keunggulan format kompresi berbasis blok perangkat keras ASTC (Android/iOS modern) dan ETC2; fungsi Mipmaps untuk tekstur 3D (dan alasan mematikannya pada UI); penggabungan Draw Call lewat Sprite Atlas.</p>
  <h4>Definisi &amp; notasi</h4><p>Texture compression menyimpan data piksel dalam format terkompresi yang dapat didekode langsung oleh GPU sehingga menghemat VRAM dan bandwidth memori secara drastis (Dickinson, 2017; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan estimasi: tekstur 1024×1024 RGBA32 tanpa mipmap memakan 4,00 MB (sekitar 5,33 MB dengan mipmap). Setelah dikompresi dengan ASTC 6×6 (sekitar 3,56 bit per piksel), ukurannya menyusut drastis menjadi sekitar 0,45 MB (0,59 MB dengan mipmap) atau turun hampir 9 kali lipat!</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan 32 ikon inventaris 128×128 ke dalam satu Sprite Atlas menurunkan jumlah Draw Call antarmuka dari 32 menjadi cukup 1 batch gambar selama seluruh ikon memakai material standar sama. Latihan: hitung perkiraan memori mentah RGBA32 (tanpa mipmap) untuk satu tekstur latar 2048×2048.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kompresi tekstur virtual (virtual texturing) dunia terbuka ukuran terabita.</p>
  <h4>Keterkaitan</h4><p>Menjaga anggaran ukuran build Android dan iOS yang ditinjau penuh pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan foto latar ukuran 4096×4096 tanpa kompresi dan menyalakan Mipmaps pada seluruh ikon UI datar sehingga RAM cepat penuh.</p>
  </details>
  <details>
  <summary><h3>D. Draw Calls, Batching, dan Pencahayaan Baked</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi beban komunikasi antara CPU dan GPU saat menggambar ratusan objek lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaktifkan Static Batching/SRP Batcher dan memanggang pencahayaan (Baked Lightmap) untuk objek tidak bergerak.</p>
  <h4>Poin bahasan</h4><p>Arti Draw Call dan SetPass Call; syarat objek statis agar bisa digabungkan (material sama); perbedaan biaya lampu Realtime dengan lampu Baked untuk bayangan lingkungan; penggunaan Light Probes untuk menerangi karakter dinamis secara hemat.</p>
  <h4>Definisi &amp; notasi</h4><p>SRP Batcher adalah optimasi CPU pada URP yang mempercepat persiapan data shader dan menjaga status GPU agar banyak objek bermaterial berbeda tetap efisien digambar (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penghematan render: (1) tandai dinding, lantai, dan pohon diam sebagai Contribute GI / Static, (2) ubah lampu matahari tambahan atau lampu dinding menjadi Baked, (3) batasi jumlah lampu Realtime berbayangan di perangkat seluler cukup 1 Directional Light utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah desa berisi 40 obor dinding yang seluruhnya memakai lampu Realtime akan membuat GPU ponsel menghitung 40 lintasan cahaya terpisah per bingkai. Mengubahnya menjadi Baked Lightmap meringankan kerja GPU menjadi nyaris nol selama bermain. Latihan: jelaskan perbedaan kapan menggunakan Baked Lightmap versus Light Probe pada karakter pemain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan shader GPU compute atau teknik indirect instancing khusus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan render pipeline URP Bab 1.E dan target kenyamanan FPS perangkat menengah.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan bayangan Realtime pada puluhan lampu titik kecil di dalam level ponsel hingga FPS anjlok di bawah 20.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi Skrip, Fisika, dan Kualitas Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kestabilan frame rate melalui kebiasaan pengodean ringan dan penyetelan kualitas yang sesuai kelas perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari alokasi tersembunyi di loop aktif, menyetel kualitas grafis bertingkat, serta menyesuaikan langkah fisika bila perlu.</p>
  <h4>Poin bahasan</h4><p>Kebiasaan buruk seperti string concatenation, LINQ berat di Update, dan pencarian objek berulang; pengaturan Quality Levels (Rendah, Sedang, Tinggi) beserta bayangan dan anti-aliasing; pengaturan Application.targetFrameRate di ponsel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaturan Application.targetFrameRate = 60 mengunci laju bingkai seluler agar ponsel tidak memanaskan baterai berlebih atau merender melampaui kebutuhan layar (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan akhir: (1) periksa alokasi LINQ dan string pada skrip inti, (2) terapkan targetFrameRate = 60 untuk gim aksi atau 30 untuk gim teka-teki santai guna menghemat baterai, (3) siapkan minimal dua profil kualitas (Low/High) berdasarkan kapasitas perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus panggilan LINQ daftar musuh.Where().OrderBy().FirstOrDefault() dari Update dan menggantinya dengan perulangan for sederhana langsung menghilangkan lonjakan GC.Alloc ratusan byte di setiap bingkai. Latihan: susun daftar 3 perubahan kualitas yang tepat untuk membedakan profil grafis Rendah dan Tinggi pada ponsel Android.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi tingkat assembly SIMD atau pengkodean bahasa C++ plugin native.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan optimasi sebelum memasuki ekstensi AR/VR di Bab 15 dan studi kasus produksi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kualitas bayangan Ultra PC secara seragam ke semua perangkat Android tanpa opsi penyesuaian atau batas laju bingkai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengantar AR, VR, dan Platform Ekstensi Unity</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan dasar pemanfaatan Unity di luar layar datar tradisional, mencakup Augmented Reality seluler berbasis AR Foundation serta dasar kenyamanan Virtual Reality.</p>
  <details>
  <summary><h3>A. Arsitektur AR Foundation dan Deteksi Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu API Unity lintas platform untuk mengakses fitur ARCore (Android) dan ARKit (iOS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan komponen AR Session, XR Origin, AR Plane Manager, dan AR Raycast Manager untuk meletakkan objek virtual di meja nyata.</p>
  <h4>Poin bahasan</h4><p>Peran AR Foundation sebagai lapisan abstraksi di atas ARCore dan ARKit; cara kamera mengenali permukaan datar (plane detection); fungsi AR Anchor agar objek tetap menempel stabil saat ponsel digeser.</p>
  <h4>Definisi &amp; notasi</h4><p>AR Foundation adalah kerangka kerja Unity yang menyatukan antarmuka pelacakan posisi, deteksi bidang, dan estimasi cahaya untuk Android ARCore serta iOS ARKit dalam satu basis kode (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal aplikasi AR: (1) pasang paket AR Foundation beserta ARCore/ARKit XR Plugin, (2) tambahkan AR Session dan XR Origin ke scene, (3) aktifkan AR Plane Manager untuk memindai meja, (4) gunakan AR Raycast Manager untuk meletakkan Prefab produk di titik ketukan layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi katalog furnitur lokal memakai AR Foundation untuk mendeteksi lantai ruang tamu, lalu menempatkan model kursi 3D berskala 1:1 tepat di titik sentuh pengguna agar proporsi terhadap ruangan nyata terlihat akurat. Latihan: urutkan 4 komponen inti AR Foundation yang wajib hadir pada scene penempatan objek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemetaan ruang SLAM (Simultaneous Localization and Mapping) dari dasar matematika.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kueri Raycast konseptual Bab 6.C dan Prefab Bab 3.C ke dalam ruang nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencampur komponen Main Camera standar dengan AR Camera ganda di scene sehingga pelacakan posisi kamera tidak pernah bekerja.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan Objek AR, Skala Nyata, dan Pencahayaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan model 3D terlihat menyatu alami di dunia nyata dengan ukuran meter akurat dan arah cahaya serasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan skala 1 unit Unity = 1 meter dunia nyata, estimasi cahaya lingkungan, serta bayangan transparan (shadow catcher).</p>
  <h4>Poin bahasan</h4><p>Pentingnya konvensi skala metrik di AR agar kursi tidak tampil sebesar gedung; penggunaan bidang bayangan transparan untuk mengaitkan objek ke lantai nyata; manajemen izin akses kamera pada Android dan iOS.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi cahaya (light estimation) membaca tingkat terang kamera dunia nyata guna menyesuaikan intensitas lampu utama di scene AR sehingga benda virtual tidak terlihat terlalu menyala di ruangan redup (Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyatuan visual: (1) pastikan ukuran model 3D sesuai meter nyata (misalnya tinggi meja 0,75 unit), (2) aktifkan izin kamera pada Player Settings beserta deskripsi teks jelas untuk iOS, (3) tambahkan bidang bayangan lembut tepat di bawah alas objek.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model miniatur candi Nusantara dengan skala asli 10 meter yang lupa diperkecil ke 0,3 meter akan memenuhi seluruh ruangan saat diletakkan di atas meja. Verifikasi skala di Blender/Inspector selalu wajib sebelum build AR. Latihan: hitung skala ekspor Unity bila aset produk berdimensi 40 cm hendak tampil akurat di AR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelacakan wajah khusus atau pembuatan filter media sosial berlisensi pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip tata cahaya URP Bab 1.E dan pengelolaan izin platform pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menolak meminta alasan izin kamera yang informatif di pengaturan iOS sehingga aplikasi langsung ditolak pada peninjauan toko.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Dasar VR dan XR Interaction Toolkit</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip membangun ruang imersif Virtual Reality yang nyaman bagi pengguna headset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan XR Interaction Toolkit dasar untuk interaksi meraih objek (Grab) dan perpindahan teleportasi yang aman.</p>
  <h4>Poin bahasan</h4><p>Perbedaan layar datar dan tampilan stereoskopis ganda pada VR; cara kerja XR Origin, kontroler tangan, XR Grab Interactable, dan Teleportation Area; peran laju bingkai tinggi konstan (72 sampai 90 FPS) untuk mencegah mual.</p>
  <h4>Definisi &amp; notasi</h4><p>XR Interaction Toolkit adalah paket Unity berbasis komponen untuk menangani interaksi menunjuk, mengambil objek, tombol UI 3D, dan perpindahan tempat pada perangkat VR/AR (Unity Technologies, 2024; Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dasar VR nyaman: (1) sediakan mode perpindahan teleportasi sebagai standar bawaan dibanding jalan mulus agar mengurangi mabuk gerak, (2) gunakan Canvas mode World Space pada jarak pandang 1,5 sampai 2,5 meter, (3) jaga agar kamera tidak pernah diambil alih atau diguncang paksa oleh skrip.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam simulasi pelatihan keselamatan pabrik berbasis VR, pekerja dapat memungut helm dan alat pemadam memakai komponen XR Grab Interactable lalu berteleportasi di antara stasiun kerja dengan laju bingkai stabil 90 FPS. Latihan: sebutkan 2 pantangan desain kamera pada aplikasi VR demi mencegah mual pengguna.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi khusus toko Meta Horizon atau penulisan driver OpenXR native tingkat bawah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan Canvas World Space Bab 9.A dan optimasi laju bingkai ketat Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan guncangan kamera ledakan layar penuh seperti gim PC ke dalam headset VR sehingga langsung memicu pusing berat.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Input, UI, dan Kinerja pada XR</h3></summary>
  <p><strong>Catatan:</strong> Memetakan penyesuaian teknis utama saat memindahkan sebuah prototipe layar datar ke lingkungan AR/VR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit kompleksitas shader, jumlah poligon, dan keterbacaan antarmuka untuk pengalaman spasial tiga dimensi.</p>
  <h4>Poin bahasan</h4><p>Alasan biaya render VR hampir dua kali lipat karena menggambar dua mata secara bersamaan; larangan meletakkan HUD menempel rapat di lensa mata; penggantian klik mouse dengan sinar penunjuk kontroler (XR Ray Interactor).</p>
  <h4>Definisi &amp; notasi</h4><p>Single Pass Instanced Rendering adalah teknik optimasi VR di mana kedua tampilan mata dirender dalam satu kali lintasan GPU guna menekan beban CPU dan panggilan gambar (Unity Technologies, 2024; Dickinson, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist adaptasi ke XR: (1) aktifkan mode render Single Pass Instanced bila didukung pipeline, (2) pindahkan seluruh teks informasi penting ke panel World Space dengan ukuran huruf besar, (3) pangkas efek partikel layar penuh dan transparan berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Menu jeda 2D Overlay di layar PC tidak terlihat sama sekali di headset VR. Mengubahnya menjadi Canvas World Space selebar 1,2 meter yang muncul 2 meter di depan pandangan pengguna langsung mengembalikan keterbacaan sempurna. Latihan: bandingkan 3 perbedaan utama antarmuka antara gim Android layar sentuh dan aplikasi VR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa optik lensa pancake atau pelacakan mata biometrik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan aplikasi AR/VR yang tercantum dalam Batas Cakupan buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menjalankan aset lingkungan PC berat berjuta poligon di headset VR mandiri tanpa memangkas Draw Call terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Mini: AR Edukasi dan Prototipe Interaktif</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan konsep pemindaian bidang, interaksi sentuh, dan optimasi tekstur dalam satu proyek AR singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang arsitektur komponen minimal untuk aplikasi pengenalan artefak budaya atau anatomi berbasis AR seluler.</p>
  <h4>Poin bahasan</h4><p>Alur pengguna dari pemindaian lantai, ketuk letakkan objek, putar/skala cubit jari, hingga menampilkan panel info teks singkat; target ukuran aplikasi ringan agar mudah diunduh di sekolah atau museum.</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe vertikal ringkas (vertical slice) memvalidasi satu alur penuh fungsi AR dari membuka kamera hingga menampilkan informasi interaktif secara stabil sebelum memperbanyak aset (Fullerton, 2018; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) siapkan 1 model 3D rendah poligon terkompresi ASTC, (2) pasang indikator visual area lantai terdeteksi, (3) tampilkan panel deskripsi ringkas di sisi bawah layar saat objek diketuk, (4) uji pencahayaan di dalam ruangan kelas maupun di luar ruangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Museum daerah membuat aplikasi AR ringan dengan 5 model artefak bersejarah. Setiap model dibatasi di bawah 15.000 segitiga dan memakai tekstur 1024×1024 terkompresi agar berjalan mulus 60 FPS di ponsel pelajar kelas pemula. Latihan: rinci 4 langkah pengalaman pengguna saat pertama kali membuka aplikasi AR edukasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi pelacakan server CMS museum atau manajemen konten daring berkala.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan platform ekstensi sebelum memasuki arsitektur integrasi dan studi kasus Indonesia di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan model 3D pindaian mentah ratusan ribu poligon ke dalam aplikasi AR seluler sehingga aplikasi langsung tertutup akibat kehabisan RAM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Sistem dan Studi Kasus Studio Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkai seluruh keterampilan C#, Prefab, Fisika, Animasi, UI, Audio, dan Save ke dalam arsitektur proyek utuh serta mengulas pelajaran produksi nyata dari ekosistem indie Indonesia seperti Toge Productions.</p>
  <details>
  <summary><h3>A. Arsitektur Proyek Vertikal Slice Gim Aksi 2D</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur folder, Prefab, dan alur komunikasi event untuk satu level lengkap yang dapat dimainkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta ketergantungan skrip dari input pemain, simulasi gerak, deteksi musuh, HUD, hingga layar hasil akhir.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas antara folder Core (pengelola gim/scene/save), Gameplay (pemain/musuh/level), UI, dan Data (ScriptableObject); alur data satu arah lewat event agar komponen mudah diuji ulang secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Vertical slice adalah potongan kecil permainan berdurasi 3 sampai 5 menit yang sudah lengkap memiliki kendali, musuh, audio, UI, dan standar visual akhir sebagai pembuktian kelayakan produksi (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) kunci satu scene lengkap dengan 1 area awal, 2 jenis musuh, 1 titik checkpoint, dan 1 gerbang tamat, (2) hubungkan skor/HP ke HUD hanya melalui C# event, (3) pastikan tombol Ulangi mengembalikan seluruh status dan pool ke kondisi bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu vertical slice gim platformer 2D, komponen PlayerHealth tidak pernah memegang referensi ke GameOverPanel. Saat HP habis, event OnPlayerDied disiarkan lalu GameManager mengubah state ke GameOver dan UIPanel merespons menampilkan tombol ulangi. Latihan: gambar skema hubungan 5 komponen inti pada satu proyek vertical slice pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan dokumen perancangan teori game design yang sudah selesai di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi teknis dari Bab 2 hingga Bab 14 ke dalam satu cetak biru kerja nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan seluruh komponen secara silang langsung di Inspector hingga satu objek yang dihapus memicu galat berantai di seluruh scene.</p>
  </details>
  <details>
  <summary><h3>B. Pola Produksi Studio Indie Indonesia (Studi Kasus Toge Productions)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari disiplin lingkup realistis, prototipe cepat, dan fokus kualitas dari pengembang gim Indonesia kelas dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip pengembangan modular, lokalisasi multi-bahasa dini, dan rilis lintas platform ala studio indie sukses.</p>
  <h4>Poin bahasan</h4><p>Karakteristik kesuksesan gim indie Indonesia seperti Coffee Talk dan seri Infectonator dari Toge Productions (Tangerang): cakupan terfokus, kekuatan identitas visual serta cerita, penggunaan teknologi tepat guna termasuk Unity pada sejumlah proyek lintas platform, serta konsistensi pengujian komunitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Produksi lintas platform efektif bagi studio indie bertumpu pada pemisahan data konten dari kode inti, pemeliharaan lingkup yang disiplin, dan kesiapan arsitektur lokalisasi sejak praproduksi (Fullerton, 2018; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelajaran praktis yang dapat diterapkan: (1) bangun terlebih dahulu potongan prototipe inti yang kuat sebelum memperluas jumlah level, (2) simpan seluruh teks dialog dan antarmuka dalam tabel terpisah agar mudah diterjemahkan ke Bahasa Indonesia, Inggris, dan Jepang, (3) kelola versi aset memakai Git rapi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memisahkan seluruh teks percakapan ke berkas data eksternal sejak minggu pertama, tim kecil dapat menguji antarmuka memakai Bahasa Indonesia sambil bersiap menambah dukungan Bahasa Inggris dan aksara lain tanpa menyunting ulang satu pun kode logika permainan. Latihan: sebutkan 3 kebiasaan teknis yang paling membantu tim 3 orang menyelesaikan gim hingga rilis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas angka keuangan internal, nilai kontrak penerbitan, atau rahasia bisnis perusahaan pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konteks industri gim lokal dari Buku 18 ke dalam disiplin teknis Unity nyata.</p>
  <h4>Kesalahan umum</h4><p>Menulis keras (hardcode) ratusan kalimat dialog langsung di dalam skrip C# sehingga proses penerjemahan ke pasar global menjadi sangat mahal.</p>
  </details>
  <details>
  <summary><h3>C. Lokalisasi Teks dan Font Multi-Bahasa</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan gim Indonesia agar mudah menjangkau pemain global di Steam, Google Play, maupun App Store.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan paket Unity Localization atau tabel kunci-nilai terstruktur bersama TextMeshPro Fallback Font.</p>
  <h4>Poin bahasan</h4><p>Konsep kunci teks (String Key) pengganti kalimat keras di Inspector; masalah perubahan panjang kata antar-bahasa (misalnya teks Inggris vs Jerman atau Indonesia); dukungan karakter non-Latin memakai Fallback Font Asset.</p>
  <h4>Definisi &amp; notasi</h4><p>Lokalisasi (L10n) adalah proses memisahkan seluruh teks, gambar bertulisan, dan format angka dari logika kode agar permainan dapat diterjemahkan serta diadaptasi ke berbagai bahasa secara dinamis (Unity Technologies, 2024; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyiapan dini: (1) pasang paket Unity Localization dari Package Manager, (2) buat String Table untuk Bahasa Indonesia (id) dan Inggris (en), (3) hubungkan komponen teks UI ke LocalizeStringEvent menggunakan kunci seperti MENU_PLAY, (4) beri ruang tepi lebih lebar sekitar 30% pada tombol.</p>
  <h4>Contoh &amp; latihan</h4><p>Tombol bertuliskan Mainkan yang pas pada lebar 120 piksel bisa meluber keluar tepi saat diterjemahkan menjadi panjang di bahasa lain. Menguji lebar tombol dengan teks panjang dan memakai TextMeshPro Auto Size terbatas menjaga tata letak tetap rapi. Latihan: buat contoh 5 pasangan kunci-nilai String Table untuk menu utama gim.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penerjemahan sastra budaya profesional atau sulih suara studio multi-bahasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan TextMeshPro Bab 9.D dan pelajaran rilis global Subbab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kata-kata secara terpotong di kode C# seperti 'Kamu menang ' + n + ' koin' yang merusak tata bahasa saat diterjemahkan.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan Aset Pihak Ketiga dan Lisensi Paket</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keamanan hukum dan kerapian proyek saat memanfaatkan Asset Store atau paket sumber terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi paket eksternal di folder khusus serta memeriksa kompatibilitas versi Unity dan syarat lisensi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan lisensi MIT, CC0, CC-BY (wajib atribusi), dan lisensi komersial Unity Asset Store; bahaya langsung mengimpor paket besar ke proyek utama tanpa mengujinya di cabang terpisah; audit ketergantungan sebelum rilis.</p>
  <h4>Definisi &amp; notasi</h4><p>Package Manager (UPM) mengelola pustaka resmi Unity dan paket pihak ketiga secara terdeklarasi dalam berkas manifest tanpa mengotori folder Assets utama (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman memakai aset luar: (1) catat sumber, pembuat, dan jenis lisensi tiap aset luar dalam satu berkas kredit, (2) letakkan aset unduhan dalam folder terpisah misalnya Assets/ThirdParty, (3) hapus folder demo raksasa dari paket luar agar tidak memperbesar ukuran repositori.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menggunakan paket suara gratis berlisensi CC-BY, mencatat nama pencipta sejak hari pengunduhan memudahkan pengisian layar Kredit (Credits) di akhir pengembangan tanpa harus mencari ulang ratusan tautan lama. Latihan: susun templat tabel 4 kolom untuk mencatat asal dan lisensi aset eksternal proyek.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan nasihat hukum kekayaan intelektual komersial di luar praktik pengarsipan lisensi dasar.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian struktur folder proyek Bab 1.C dan ukuran repositori sebelum proses build Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengimpor 10 paket aset raksasa sekaligus ke folder root Assets hingga muncul konflik nama kelas dan ukuran proyek membengkak bergigabita.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Kolaborasi Git dan Git LFS untuk Tim</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kehilangan pekerjaan dan benturan berkas biner saat beberapa orang menyunting proyek Unity bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi SmartMerge Unity, Git LFS untuk gambar/audio besar, serta aturan pemisahan Prefab dan Scene.</p>
  <h4>Poin bahasan</h4><p>Alasan berkas scene dan prefab besar rawan konflik bila disunting dua orang bersamaan; fungsi Git LFS (Large File Storage) agar riwayat Git tidak lambat oleh berkas PNG, WAV, atau FBX; kebiasaan memecah level menjadi Prefab bagian terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Git LFS menggantikan penyimpanan berkas biner besar di repositori utama dengan penunjuk teks ringan sehingga operasi clone, pull, dan diff tetap cepat bagi seluruh anggota tim (Martin, 2008; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kolaborasi tim kecil: (1) aktifkan Git LFS untuk ekstensi gambar, audio, dan model 3D, (2) jangan menyunting scene yang sama secara bersamaan; komunikasi terlebih dahulu atau pecah area ke Nested Prefab/Additive Scene, (3) buat commit kecil dan deskriptif setiap satu fitur stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua anggota tim yang sama-sama memindahkan lampu di MainScene pada waktu bersamaan hampir pasti menghasilkan konflik penggabungan teks YAML ribuan baris. Memisahkan tata letak dapur ke Prefab tersendiri membuat keduanya dapat bekerja paralel dengan aman. Latihan: tuliskan 5 ekstensi berkas Unity yang wajib dimasukkan ke pelacakan Git LFS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi server GitLab internal atau aturan branching DevOps korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup praktik integrasi tim menuju tahap build dan penerbitan multiplatform di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melakukan commit pada folder Library atau berkas build APK ratusan megabita langsung ke repositori Git biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Build, Packaging, dan Penerbitan (Android, iOS, PC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu langkah akhir mengubah proyek Unity menjadi berkas siap jalan dan siap distribusi pada Android (APK/AAB), iOS (Xcode), serta PC (Windows/macOS/Linux).</p>
  <details>
  <summary><h3>A. Pengaturan Player Settings, Versi, dan Identitas Paket</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan identitas resmi aplikasi agar tidak ditolak oleh toko aplikasi maupun menimpa aplikasi lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi Company Name, Product Name, Package Name unik (reverse domain), Version, Bundle Version Code, dan ikon.</p>
  <h4>Poin bahasan</h4><p>Format baku Package Name (misalnya com.pustakamedia.gimku); perbedaan Version teks pengguna (1.0.0) dengan angka naik wajib (Bundle Version Code) di Android/iOS; penentuan ikon adaptif Android dan layar pembuka (splash screen).</p>
  <h4>Definisi &amp; notasi</h4><p>Package Name atau Bundle Identifier adalah pengenal unik global yang dipakai sistem operasi dan toko aplikasi untuk membedakan satu gim dari jutaan aplikasi lain (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist Player Settings: (1) ganti Package Name bawaan dari com.DefaultCompany sebelum build pertama, (2) naikkan Bundle Version Code setiap kali mengunggah pembaruan ke Google Play, (3) atur orientasi layar terkunci (Landscape atau Portrait) sesuai rancangan antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengunggah build pembaruan Android dengan Version 1.1 tetapi lupa menaikkan Bundle Version Code dari 1 menjadi 2 akan langsung ditolak oleh konsol Google Play. Memverifikasi pasangan angka itu menjadi kebiasaan wajib sebelum rilis. Latihan: rinci 4 isian identitas wajib Player Settings untuk proyek gim perdana Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendaftaran pajak pengembang, pembayaran biaya akun toko, atau pembuatan materi promosi pemasaran.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi identitas sebelum memilih backend skrip dan format paket pada Subbab 17.B dan 17.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan Package Name bawaan Unity atau kehilangan berkas kunci tanda tangan (Keystore) Android setelah rilis perdana.</p>
  </details>
  <details>
  <summary><h3>B. Build Android: IL2CPP, ARM64, APK versus AAB</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan paket Android modern yang memenuhi standar kecepatan eksekusi dan aturan Google Play Store.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Scripting Backend ke IL2CPP, arsitektur ARM64, penandatanganan Keystore, serta ekspor Android App Bundle (AAB).</p>
  <h4>Poin bahasan</h4><p>Perbedaan Mono (cepat untuk uji lokal) dengan IL2CPP (dikonversi ke C++ untuk performa lebih tinggi dan dukungan wajib 64-bit); fungsi APK (uji langsung di ponsel) dibanding AAB (format wajib Google Play); pentingnya pencadangan Keystore.</p>
  <h4>Definisi &amp; notasi</h4><p>Android App Bundle (AAB) adalah format penerbitan resmi Google Play yang memungkinkan toko mengirimkan hanya sumber daya dan kode native yang sesuai dengan spesifikasi perangkat pengunduh (Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur build rilis Android: (1) ubah Scripting Backend menjadi IL2CPP, (2) centang arsitektur ARM64 (dan ARMv7 bila diperlukan kompatibilitas lama), (3) pasang Keystore resmi dan simpan cadangan sandi di tempat aman terpisah, (4) centang Build App Bundle untuk unggahan toko.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji cepat di ponsel sendiri, pengembang memakai Mono + APK agar waktu kompilasi hanya 1 menit. Saat bersiap rilis publik, beralih ke IL2CPP + ARM64 + AAB memenuhi syarat keamanan dan memangkas ukuran unduhan pengguna akhir. Latihan: jelaskan perbedaan tujuan penggunaan APK dibanding AAB dalam siklus rilis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode Java/Kotlin plugin native Android Studio tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin optimasi ukuran aset Bab 14.C ke dalam paket pengiriman akhir.</p>
  <h4>Kesalahan umum</h4><p>Menghapus atau kehilangan berkas Keystore rilis sehingga pembaruan aplikasi selamanya tidak dapat diunggah menimpa versi sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Build iOS: Ekspor Xcode dan Penandatanganan</h3></summary>
  <p><strong>Catatan:</strong> Memahami alur khusus penerbitan gim Unity menuju perangkat iPhone dan iPad melalui lingkungan macOS dan Xcode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan pengaturan Player Settings iOS, deskripsi izin privasi, lalu melakukan build dan arsip melalui Xcode.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan komputer macOS dan Xcode untuk mengompilasi berkas akhir iOS; penyertaan teks alasan izin (misalnya Camera Usage Description untuk AR); pemahaman dasar Signing Certificate dan Provisioning Profile.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada target iOS, Unity tidak langsung menghasilkan berkas aplikasi akhir melainkan mengekspor proyek Xcode C++ (IL2CPP) yang selanjutnya dikompilasi dan ditandatangani oleh Apple Xcode (Unity Technologies, 2024; Hocking, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja iOS: (1) pilih platform iOS dan klik Switch Platform di Unity, (2) isi Minimum iOS Version dan seluruh deskripsi izin yang dipakai, (3) klik Build untuk menghasilkan folder proyek Xcode, (4) buka berkas xcworkspace di Xcode, atur Team Signing, lalu uji di iPhone nyata atau unggah ke TestFlight.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika aplikasi AR melupakan pengisian teks Camera Usage Description pada Player Settings iOS, aplikasi akan langsung crash saat pertama kali mencoba menyalakan kamera di iPhone. Mengisinya sejak awal mencegah kegagalan uji TestFlight. Latihan: urutkan 4 tahap perpindahan dari Unity Editor ke perangkat iPhone nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses banding kebijakan peninjauan App Store atau pengelolaan kampanye iklan Search Ads.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dukungan lintas platform Android/iOS pada Bab 17.B dan aplikasi AR Foundation Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proses ekspor iOS dapat menghasilkan file IPA akhir secara langsung di komputer Windows tanpa Xcode.</p>
  </details>
  <details>
  <summary><h3>D. Build PC (Windows/macOS/Linux) dan Resolusi Layar</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan berkas eksekusi desktop yang rapi beserta opsi resolusi, mode layar penuh, dan penanganan keluar aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Build Settings standalone desktop, Fullscreen Mode, serta menguji paket tanpa bergantung pada Editor.</p>
  <h4>Poin bahasan</h4><p>Pilihan mode layar Fullscreen Window (borderless) dibanding Exclusive Fullscreen; penyertaan tombol keluar (Application.Quit) pada menu utama PC; memastikan berkas pendukung folder _Data selalu ikut dibungkus bersama file exe.</p>
  <h4>Definisi &amp; notasi</h4><p>Standalone Build adalah paket aplikasi mandiri hasil kompilasi Unity yang dapat dijalankan langsung oleh pengguna akhir di sistem operasi desktop tanpa memerlukan instalasi Unity Editor (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji build PC: (1) atur Default Screen Mode ke Fullscreen Window agar Alt-Tab mulus, (2) sediakan menu opsi resolusi dan tombol Keluar yang memanggil Application.Quit(), (3) kompres seluruh folder hasil build menjadi arsip ZIP dan uji ekstrak di folder lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Windows, membagikan hanya file GimKu.exe tanpa menyertakan folder GimKu_Data dan UnityPlayer.dll akan langsung memunculkan galat tidak bisa berjalan. Membungkus seluruh keluaran build secara utuh menjamin aplikasi berjalan normal di komputer pemain. Latihan: sebutkan 2 opsi pengaturan tampilan yang penting ditambahkan khusus untuk versi PC dibanding versi seluler.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi penuh Steamworks SDK multiplayer lobby atau pencapaian cloud.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan penyesuaian Canvas Scaler Bab 9.C untuk beragam monitor PC.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyediakan tombol Keluar di menu utama PC sehingga pemain harus menekan Alt+F4 untuk menutup permainan.</p>
  </details>
  <details>
  <summary><h3>E. Audit Ukuran Build dan Pengelolaan Anggaran Aset</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa rincian ukuran akhir berkas instalasi agar cepat diunduh pemain di jaringan seluler terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca ringkasan Build Report pada Editor Log dan memangkas aset terbesar yang tidak memberi nilai visual sepadan.</p>
  <h4>Poin bahasan</h4><p>Cara menemukan rincian ukuran Tekstur, Audio, Mesh, dan Shader pada Editor Log setelah build; menetapkan batas ukuran ideal bagi gim kasual Android (misalnya di bawah 150 MB); pemanfaatan Stripping Level untuk mengecilkan biner kode.</p>
  <h4>Definisi &amp; notasi</h4><p>Build Report adalah catatan persentase ukuran setiap kategori aset dan pustaka kode yang masuk ke dalam paket aplikasi akhir hasil kompilasi Unity (Dickinson, 2017; Unity Technologies, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit anggaran: (1) buka Open Editor Log dari jendela Console segera setelah build selesai, (2) cari bagian Build Report dan urutkan aset terbesar, (3) turunkan resolusi atau ubah kompresi pada 5 aset penyumbang terbesar, (4) pantau sisa anggaran ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gim seluler menargetkan anggaran ukuran 150,0 MB. Hasil Build Report mencatat Tekstur 42,0 MB, Audio 28,0 MB, Mesh 18,0 MB, dan Kode/Mesin 35,0 MB sehingga total terpakai adalah 123,0 MB dengan sisa ruang aman 27,0 MB untuk pembaruan konten berikutnya. Latihan: bila muncul penambahan paket video pembuka 40 MB, keputusan apa yang sebaiknya diambil agar tetap ramah unduhan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengunduhan konten dinamis jarak jauh Addressables/CDN berskala gigabita.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik kompresi tekstur Bab 14.C dan audio Bab 10.A ke dalam kendali rilis nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan video MP4 tidak terkompresi berukuran 120 MB ke dalam folder StreamingAssets gim kasual seluler sehingga ukuran unduhan melambung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Proyek, Pembaruan, dan Jalur Lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum disiplin merawat proyek pascarilis, mengelola pembaruan Unity secara aman, membuat portofolio teknis yang meyakinkan, serta memetakan langkah belajar menuju mesin lain.</p>
  <details>
  <summary><h3>A. Pembaruan Patch, Changelog, dan Pemantauan Bug</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kualitas permainan setelah rilis melalui perbaikan kecil terukur tanpa merusak stabilitas pemain aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur rilis tambalan (patch), penomoran versi semantik (Semantic Versioning), serta catatan perubahan yang jelas.</p>
  <h4>Poin bahasan</h4><p>Arti format versi MAJOR.MINOR.PATCH (contoh 1.2.1); pengujian regresi wajib pada bug yang sudah diperbaiki; komunikasi transparan changelog kepada pemain; menjaga kompatibilitas berkas simpanan saat merilis patch.</p>
  <h4>Definisi &amp; notasi</h4><p>Semantic Versioning adalah konvensi penomoran tiga angka yang membedakan perubahan besar tidak kompatibel (MAJOR), penambahan fitur baru (MINOR), dan perbaikan bug kecil (PATCH) (Martin, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rilis patch aman: (1) perbaiki masalah pada branch stabil rilis, (2) jalankan checklist regresi Bab 13.E dan pastikan migrasi save Bab 12.E aman, (3) naikkan angka PATCH dan Bundle Version Code, (4) tulis catatan perubahan singkat mudah dipahami pemain.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah rilis 1.0.0, pemain melaporkan tombol jeda macet di layar tablet 4:3. Tim memperbaiki penjangkaran RectTransform, menguji ulang pada tablet dan ponsel, lalu merilis patch 1.0.1 dengan catatan perbaikan jelas tanpa mengubah aturan inti level. Latihan: tentukan kenaikan nomor versi tepat bagi perbaikan salah ketik teks, penambahan 5 level baru, dan perombakan format simpanan penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen dukungan pelanggan tiket korporat atau moderasi forum besar.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat disiplin versi save Bab 12.E dan identitas paket rilis Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan perbaikan bug darurat bersama perombakan besar sistem fisika dalam satu patch sehingga melahirkan lebih banyak masalah baru.</p>
  </details>
  <details>
  <summary><h3>B. Upgrade Versi Unity LTS dengan Aman</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan proyek saat suatu saat harus berpindah ke versi LTS Unity lebih baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan migrasi proyek pada salinan cabang Git terpisah disertai audit peringatan API usang (deprecated) dan build uji.</p>
  <h4>Poin bahasan</h4><p>Alasan tidak pernah menaikkan versi mesin di minggu terakhir menjelang rilis; risiko perubahan perilaku paket eksternal seperti Cinemachine atau Input System; pengecekan ulang pada perangkat target fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Migrasi versi mesin adalah pembaruan terencana menuju rilis Unity LTS lebih baru yang wajib dilakukan secara terisolasi pada cabang cadangan demi melindungi kestabilan kode utama (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur upgrade aman: (1) buat tag atau branch cadangan Git dari kondisi stabil saat ini, (2) buka proyek dengan versi LTS baru dan biarkan Unity memperbarui paket, (3) selesaikan seluruh galat kompilasi serta periksa peringatan usang, (4) uji build Android/PC secara menyeluruh sebelum menggabungkan ke cabang utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat toko aplikasi mewajibkan dukungan target API Android terbaru yang hanya tersedia pada LTS generasi berikutnya, tim menguji upgrade di branch terpisah selama 2 hari dan memverifikasi fisika serta UI tetap utuh sebelum memindahkannya ke produksi. Latihan: tuliskan 3 hal pertama yang wajib diperiksa segera setelah proyek selesai di-upgrade ke versi LTS baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan migrasi skrip shader kustom HLSL lintas generasi SRP.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pemilihan LTS awal dari Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka dan menimpa proyek produksi utama dengan versi Unity baru tanpa cadangan Git.</p>
  </details>
  <details>
  <summary><h3>C. Membangun Portofolio Teknis Unity yang Kuat</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan bukti nyata penguasaan C# dan arsitektur Unity bagi perekrut studio, klien, atau penerbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun repositori kode bersih, video rekaman gameplay 60 detik, dan catatan penjelasan tantangan teknis yang diselesaikan.</p>
  <h4>Poin bahasan</h4><p>Mengapa 2 proyek selesai dan rapi jauh lebih bernilai dibanding 10 prototipe setengah jadi; cara menyorot keputusan teknis seperti Object Pooling, ScriptableObject, atau Optimasi Draw Call dalam README proyek; penautan build WebGL atau Android siap coba.</p>
  <h4>Definisi &amp; notasi</h4><p>Portofolio teknis pengembangan gim memperlihatkan kemampuan menyelesaikan produk utuh, menulis kode terstruktur, dan memecahkan hambatan kinerja nyata dengan bukti dapat diverifikasi (Hocking, 2022; Ferrone, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur sajian portofolio: (1) video singkat 30 sampai 60 detik di awal halaman menampilkan gameplay terbaik, (2) ringkasan peran pribadi dan tantangan teknis utama yang berhasil diatasi, (3) tautan repositori kode bersih bebas aset bajakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih hanya menulis membuat gim tembak-menembak di Unity, cantumkan: mengimplementasikan Object Pooling untuk menjaga alokasi GC tetap nol pada 30 peluru aktif dan menurunkan ukuran tekstur dari 4 MB ke 0,45 MB dengan ASTC. Penjelasan terukur ini langsung menonjolkan kompetensi rekayasa. Latihan: tulis 3 poin pencapaian teknis terukur untuk proyek latihan utama Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi gaji kerja atau teknik wawancara HR non-teknis.</p>
  <h4>Keterkaitan</h4><p>Merangkum pencapaian konkret dari seluruh modul teknis Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengunggah repositori berisi kode berantakan tanpa README, tanpa berkas gitignore, dan penuh aset berlisensi tak jelas.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Topik Lanjutan dan Mesin Game Lain</h3></summary>
  <p><strong>Catatan:</strong> Memetakan peta perkembangan kompetensi jangka panjang setelah menguasai fondasi Unity dan C#.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arah spesialisasi lanjutan seperti Shader, Multiplayer, DOTS/ECS, atau mempelajari arsitektur Unreal Engine di Buku 20.</p>
  <h4>Poin bahasan</h4><p>Tiga jalur spesialisasi utama programmer gim (Gameplay/AI, Grafika/Technical Artist, serta Tools/Performance); keterpaduan konsep Unity MonoBehaviour dengan prinsip mesin gim lain (scene graph, loop tetap, transformasi, fisika); kapan waktu tepat mencoba Unreal Engine Blueprint dan C++.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti arsitektur mesin gim bersifat dapat dipindahkan antar-teknologi: GameObject dan Component di Unity memiliki padanan struktural berupa Actor dan Component di Unreal Engine maupun Node di Godot (Gregory, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menentukan spesialisasi: (1) selesaikan minimal satu gim kecil hingga tahap build dan uji main, (2) amati bagian mana yang paling Anda nikmati (logika karakter, efek shader, optimasi kinerja, atau sistem jaringan), (3) perdalam satu jalur sambil mempelajari pembanding mesin lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengembang yang sudah mahir memisahkan logika input, FixedUpdate, dan event C# di Unity akan beradaptasi jauh lebih cepat saat memasuki Buku 20 (Unreal Engine: Blueprint dan C++) karena memahami konsep dasar ruang lokal, kolisi, dan manajemen memori. Latihan: pilih 1 jalur spesialisasi lanjutan dan susun target belajar 8 pekan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks C++ maupun grafik Blueprint Unreal Engine (seluruhnya dibahas di Buku 20).</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan transisi bersih dari Buku 19 langsung menuju Buku 20 (Unreal Engine: Blueprint dan C++).</p>
  <h4>Kesalahan umum</h4><p>Berpindah-pindah mesin gim setiap dua minggu tanpa pernah menuntaskan satu pun proyek kecil dari awal hingga rilis.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Produksi Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen evaluasi akhir menyeluruh untuk memastikan sebuah proyek Unity layak disebut siap rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan arsitektur kode, UI multi-rasio, performa FPS, audio, save data, dan pengujian build fisik.</p>
  <h4>Poin bahasan</h4><p>Ringkasan 8 dimensi verifikasi akhir mulai dari versi LTS, repositori bersih, 0 galat merah Console, uji Safe Area multi-rasio, hasil Profiler di perangkat nyata, kompresi tekstur/audio, hingga cadangan Keystore dan catatan lisensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan produksi teknis (release readiness) adalah kondisi ketika seluruh syarat stabilitas kode, kinerja perangkat target, keamanan data simpanan, dan kelengkapan paket distribusi telah lulus verifikasi objektif (Unity Technologies, 2024; Thorn, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit akhir: periksa secara berurutan apakah (1) Console bebas error runtime, (2) seluruh event dan pool telah dibersihkan saat ganti scene, (3) HUD aman pada rasio 16:9, 20:9, dan 4:3 beserta notch, (4) build fisik sudah diuji tuntas dari instalasi awal hingga tamat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menekan tombol unggah final AAB ke konsol toko, tim meninjau 1 lembar periksa 8 poin: ditemukan 1 bug kecil berupa audio musik tidak berhenti saat aplikasi diminimalkan. Perbaikan langsung selesai dan build akhir lulus uji perangkat penuh. Latihan: gunakan checklist 8 dimensi ini untuk mengevaluasi proyek Unity terbaru Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi pemasaran pascarilis atau kampanye peluncuran komunitas.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 18 bab Buku 19 dan melengkapi rangkaian Pengembangan Game setelah Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Merilis paket build langsung ke publik tanpa pernah mengujinya pada perangkat fisik asli di luar Unity Editor.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Kunci</h2>
<ul>
  <li>Dickinson, C. (2017). Unity Game Optimization (Edisi ke-2). Packt Publishing.</li>
  <li>Ferrone, H. (2023). Learning C# by Developing Games with Unity (Edisi ke-7). Packt Publishing.</li>
  <li>Fullerton, T. (2018). Game Design Workshop: A Playcentric Approach to Creating Innovative Games (Edisi ke-4). CRC Press.</li>
  <li>Gamma, E., Helm, R., Johnson, R., dan Vlissides, J. (1994). Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley.</li>
  <li>Gregory, J. (2018). Game Engine Architecture (Edisi ke-3). CRC Press.</li>
  <li>Hocking, J. (2022). Unity in Action: Multiplatform Game Development in C# (Edisi ke-3). Manning Publications.</li>
  <li>Lengyel, E. (2011). Mathematics for 3D Game Programming and Computer Graphics (Edisi ke-3). Course Technology.</li>
  <li>Martin, R. C. (2008). Clean Code: A Handbook of Agile Software Craftsmanship. Prentice Hall.</li>
  <li>Microsoft. (2024). C# Language Reference &amp; .NET Documentation. Microsoft Learn.</li>
  <li>Nystrom, R. (2014). Game Programming Patterns. Genever Benning.</li>
  <li>Rogers, S. (2014). Level Up! The Guide to Great Video Game Design (Edisi ke-2). Wiley.</li>
  <li>Swink, S. (2009). Game Feel: A Game Designer's Guide to Virtual Sensation. Morgan Kaufmann.</li>
  <li>Thorn, A. (2018). Unity Certified Programmer: Exam Guide. Packt Publishing.</li>
  <li>Unity Technologies. (2024). Unity Manual &amp; Scripting API (LTS). Unity Documentation.</li>
</ul>
