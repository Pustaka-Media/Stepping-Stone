<h1>Blueprint Buku 26 — Docker: Container dan Image</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Docker (image, container, Dockerfile, registry: Docker Hub, ECR; compose; networking, volume); aplikasi (konsistensi environment, microservices); aplikasi di industri Indonesia. TIDAK membahas Kubernetes (dibahas di Buku 27).</p>

<details open>
<summary><h2>Bab 1: Fondasi Kontainerisasi dan Ekosistem Docker</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menjelaskan perbedaan fundamental antara kontainer dan mesin virtual, standar industri OCI, serta instalasi dan arsitektur Docker modern.</p>

<details open>
<summary><h3>A. Perbandingan Kontainer versus Mesin Virtual (VM)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Membandingkan efisiensi sumber daya, waktu boot, dan isolasi proses antara kontainer berbasis kernel bersama dan VM berbasis hypervisor.</p>
<h4>Poin bahasan</h4>
<p>Lapisan hypervisor vs container runtime, overhead sistem operasi tamu, serta densitas beban kerja per server fisik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Densitas server = Jumlah instans aplikasi aktif yang muat dalam batas RAM dan CPU satu host tanpa swap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hemat RAM per node = Jumlah instans dikali selisih konsumsi OS tamu VM dibanding overhead kontainer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu VM membutuhkan sekitar 1.024 MB RAM untuk OS tamu, sedangkan satu kontainer hanya memakai sekitar 30 MB overhead; untuk 20 layanan pada satu host, kontainer menghemat 20 dikali (1.024 - 30) = 19.880 MB (19,4 GB) RAM. Latihan: Hitung penghematan RAM untuk 15 layanan bila VM membutuhkan 1.536 MB OS tamu dan kontainer 40 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep perbandingan kontainer dan VM; tidak membahas konfigurasi klaster Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Melatarbelakangi arsitektur Docker Engine pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kontainer sebagai VM mini yang harus dijalankan dengan init system penuh dan akses SSH di dalamnya.</p>
</details>

<details open>
<summary><h3>B. Standar Terbuka OCI (Open Container Initiative)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menjelaskan peran spesifikasi image dan runtime OCI agar kontainer tetap portabel lintas mesin dan penyedia cloud.</p>
<h4>Poin bahasan</h4>
<p>Image spec, runtime spec (runc), serta pemisahan alat pembangun image dari mesin eksekusi kontainer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Portabilitas image berarti bundel lapisan sistem berkas dan metadata yang sama dapat dijalankan oleh runtime patuh OCI mana pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio portabilitas = (Jumlah lingkungan target yang mampu menjalankan image tanpa modifikasi / Total target) dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah image patuh OCI berhasil dijalankan identik di laptop pengembang, server staging lokal, dan 2 layanan cloud publik; portabilitas mencapai (4 / 4) dikali 100 persen = 100 persen. Latihan: Hitung rasio portabilitas jika 3 dari 5 lingkungan target berjalan mulus sedangkan 2 memerlukan build ulang karena perbedaan arsitektur CPU.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standar portabilitas OCI; tidak membahas prosedur sertifikasi resmi organisasi CNCF.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola image multi-arsitektur pada Bab 4 dan Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengaitkan aplikasi pada ekstensi sistem operasi host tertentu sehingga gagal dijalankan di lingkungan cloud lain.</p>
</details>

<details open>
<summary><h3>C. Arsitektur Docker Engine: CLI, Daemon, containerd, runc</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memetakan aliran perintah mulai dari Docker CLI hingga pembuatan proses kontainer terisolasi oleh runtime runc dan shim.</p>
<h4>Poin bahasan</h4>
<p>Peran dockerd, containerd, containerd-shim, dan runc serta manfaat pemisahan daemon dari proses kontainer yang berjalan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Shim adalah proses ringan yang tetap menjaga aliran stdin/stdout kontainer hidup meski daemon Docker sedang di-restart.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Telusuri urutan pemanggilan: CLI ke daemon via soket API, lalu containerd, shim, dan runc untuk menyiapkan namespace Linux.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu host menjalankan 40 kontainer aktif dan masing-masing shim memakai sekitar 8 MB memori, total memori shim hanya 40 dikali 8 = 320 MB dibanding manfaat stabilitas zero-downtime saat daemon diperbarui. Latihan: Hitung total memori overhead shim untuk 75 kontainer bila tiap shim memakai 7,5 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur internal Docker Engine; tidak membahas pemrograman kernel Linux tingkat rendah.</p>
<h4>Keterkaitan</h4>
<p>Dasar pengelolaan daemon dan keamanan soket pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membuka port TCP daemon Docker tanpa enkripsi TLS ke jaringan umum sehingga host mudah diambil alih.</p>
</details>

<details open>
<summary><h3>D. Teknologi Kernel Linux: Namespaces dan Control Groups</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menguraikan mekanisme isolasi ruang nama dan pembatasan sumber daya CPU serta memori yang memungkinkan kontainer hidup berdampingan aman.</p>
<h4>Poin bahasan</h4>
<p>Namespace PID, NET, MNT, UTS, IPC, USER serta fungsi cgroups v2 dalam mencegah satu kontainer menghabiskan seluruh sumber daya host.</p>
<h4>Definisi &amp; notasi</h4>
<p>Namespaces mengisolasi apa yang dapat dilihat proses; cgroups membatasi seberapa banyak sumber daya yang boleh dipakai proses.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total alokasi limit memori = Penjumlahan batas memori seluruh kontainer kritis pada satu node host.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server memiliki 32 GB RAM (4 GB dicadangkan OS); jika setiap kontainer dibatasi 1,75 GB RAM, jumlah kontainer aman maksimum tanpa oversubscription adalah (32 - 4) / 1,75 = 16 kontainer. Latihan: Hitung batas kontainer maksimum untuk server 64 GB RAM (8 GB untuk OS) dengan limit 2 GB per kontainer.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip kerja namespaces dan cgroups bagi Docker; tidak membahas kompilasi modul kernel Linux.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan dalam pembatasan resource Docker Compose pada Bab 9 dan hardening keamanan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kontainer produksi tanpa batas cgroups sehingga satu kebocoran memori menjatuhkan seluruh kontainer di host yang sama.</p>
</details>

<details open>
<summary><h3>E. Instalasi, Lingkungan Kerja, dan Perintah Dasar CLI</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menyiapkan lingkungan Docker pada Linux atau Desktop serta menguasai verifikasi status mesin dan manajemen objek dasar.</p>
<h4>Poin bahasan</h4>
<p>Verifikasi versi klien/server, konfigurasi grup pengguna non-root yang hati-hati, serta pemahaman konteks Docker.</p>
<h4>Definisi &amp; notasi</h4>
<p>Docker Context memungkinkan satu CLI lokal mengarahkan perintah ke daemon lokal maupun server jarak jauh secara aman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa koneksi daemon, ruang disk aktif, dan daftar kontainer serta image terpasang sebelum memulai pembangunan aplikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah mesin pengembangan menyimpan 12 image tidak terpakai berukuran rata-rata 450 MB; pembersihan mengembalikan 12 dikali 450 = 5.400 MB (5,4 GB) ruang disk. Latihan: Hitung ruang disk yang bebas jika 18 image lama berukuran rata-rata 320 MB dibersihkan dari mesin lokal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kesiapan lingkungan kerja Docker dasar; tidak membahas orkestrasi Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pijakan praktik Dockerfile di Bab 4 dan Compose di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan perintah docker system prune secara gegabah di server produksi tanpa memeriksa volume dan kontainer yang sedang berhenti.</p>
</details>

</details>

<details open>
<summary><h2>Bab 2: Docker Image: Lapisan, UnionFS, dan Manajemen Identitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas struktur internal image kontainer berbasis lapisan read-only, deduplikasi penyimpanan, serta konvensi penamaan dan digest.</p>

<details open>
<summary><h3>A. Struktur Lapisan Read-Only dan Copy-on-Write (OverlayFS)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memahami bagaimana image disusun dari tumpukan lapisan tak berubah dan bagaimana kontainer menambahkan satu lapisan tipis yang dapat ditulis.</p>
<h4>Poin bahasan</h4>
<p>Fungsi OverlayFS (lowerdir, upperdir, merged), deduplikasi lapisan antar image sejenis, dan dampak performa penulisan pada lapisan writable.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran disk nyata = Jumlah ukuran lapisan unik yang belum dimiliki image lain pada host yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hemat penyimpanan = (Total ukuran nominal image - Total ukuran lapisan unik tersimpan) dibagi ukuran nominal dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lima layanan mikro masing-masing tampak berukuran 200 MB tetapi berbagi base image 140 MB yang sama; ruang disk nyata hanya 140 + (5 dikali 60) = 440 MB dibanding 1.000 MB (hemat 56 persen). Latihan: Hitung ruang disk nyata untuk 6 layanan berukuran nominal 180 MB yang berbagi base image 120 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas anatomi lapisan image Docker; tidak membahas administrasi sistem berkas ZFS secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar optimasi urutan instruksi Dockerfile pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis data log atau basis data berukuran gigabyte langsung ke lapisan writable kontainer alih-alih menggunakan volume.</p>
</details>

<details open>
<summary><h3>B. Konvensi Penamaan Image, Repositori, dan Tag</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menerapkan struktur nama image resmi yang konsisten meliputi alamat registry, namespace, nama repositori, dan tag versi.</p>
<h4>Poin bahasan</h4>
<p>Format penuh registry/namespace/repo:tag, risiko penggunaan tag latest yang dapat bergeser, dan penerapan tag versi serta SHA commit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tag bersifat penunjuk mutable, sedangkan digest SHA-256 adalah sidik jari konten yang permanen dan unik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Standarkan setiap rilis produksi dengan tag versi semantik dan catat digest SHA-256 pendampingnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah tim menerbitkan 3 rilis per minggu selama 52 minggu, terdapat 156 tag versi unik yang mudah ditelusuri dibanding 1 tag latest yang tertimpa 156 kali. Latihan: Hitung jumlah tag unik yang tercipta selama 6 bulan (26 minggu) jika 4 layanan mikro masing-masing merilis 2 kali per minggu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tata nama image Docker; tidak membahas konvensi penamaan paket NPM atau PyPI.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola registry Docker Hub dan ECR pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menyebarkan aplikasi produksi memakai tag latest sehingga versi antar node dapat berbeda setelah jadwal pull ulang.</p>
</details>

<details open>
<summary><h3>C. Penarikan Image Berbasis Digest Kriptografi</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menjamin keutuhan dan keseragaman biner saat menarik image dari registry menggunakan hash SHA-256 penuh.</p>
<h4>Poin bahasan</h4>
<p>Sintaks penarikan berbasis digest, pencocokan checksum otomatis oleh Docker Engine, serta pencegahan serangan penggantian tag.</p>
<h4>Definisi &amp; notasi</h4>
<p>Integritas image terjamin 100 persen apabila digest lokal cocok bit-for-bit dengan digest rilis resmi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan referensi digest pada manifes deployment produksi setelah tahap verifikasi di staging selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 24 layanan yang berjalan di produksi, 21 sudah mengunci referensi digest penuh; rasio imutabilitas adalah (21 / 24) dikali 100 persen = 87,5 persen. Latihan: Hitung berapa layanan tambahan yang harus dikunci digest-nya agar 32 layanan mencapai kepatuhan minimal 93,75 persen.</p>
<h4>Batas Cakupan</h4>
<p>Membahas verifikasi digest saat pull image; tidak membahas algoritma fungsi hash SHA secara matematis.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan penandatanganan artefak dan Docker Scout pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perubahan digest dari base image resmi sehingga pembaruan diam-diam merusak kompatibilitas produksi.</p>
</details>

<details open>
<summary><h3>D. Image Multi-Arsitektur (Manifest List amd64 dan arm64)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menyediakan satu nama image tunggal yang secara otomatis menyajikan biner yang cocok bagi server x86_64 maupun prosesor ARM.</p>
<h4>Poin bahasan</h4>
<p>Peran manifest list OCI, perbedaan arsitektur linux/amd64 dan linux/arm64, serta penghematan biaya cloud pada instans ARM.</p>
<h4>Definisi &amp; notasi</h4>
<p>Satu manifest list memetakan beberapa digest image spesifik arsitektur di balik satu tag logis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih biaya komputasi saat memigrasikan beban kerja kontainer ke instans ARM yang kompatibel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beralih ke node ARM memangkas biaya komputasi bulanan dari Rp12.000.000 menjadi Rp9.360.000 (penghematan Rp2.640.000 atau 22 persen) tanpa mengubah nama tag image di pipeline. Latihan: Hitung penghematan tahunan jika biaya 10 server Rp1.500.000 per bulan turun 18 persen berkat image multi-arsitektur.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep manifest list multi-arsitektur; tidak membahas arsitektur set instruksi mikroprosesor.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan menggunakan Buildx pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Membangun image di laptop Apple Silicon arm64 lalu mendorongnya langsung ke server produksi linux/amd64 sehingga gagal dijalankan.</p>
</details>

<details open>
<summary><h3>E. Inspeksi, Pembersihan, dan Estimasi Ukuran Image</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menganalisis ukuran setiap lapisan image dan mengidentifikasi berkas besar tak terpakai guna memangkas waktu tarik image.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan riwayat lapisan (history), deteksi image yatim (dangling), serta hubungan ukuran image terhadap waktu startup autoscaling.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu unduh image = Ukuran terkompresi (MB) dibagi kecepatan transfer jaringan efektif (MB/detik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pangkas berkas sementara dan cache paket pada perintah yang sama saat memasangnya agar tidak tertinggal di lapisan lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kecepatan jaringan 50 MB/detik, image berukuran 750 MB membutuhkan 15 detik untuk diunduh, sedangkan image ramping 100 MB hanya butuh 2 detik (hemat 13 detik per node baru). Latihan: Hitung waktu unduh untuk image 480 MB dan 80 MB pada tautan jaringan 40 MB/detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas inspeksi dan optimasi ukuran image; tidak membahas kapasitas jaringan fisik WAN.</p>
<h4>Keterkaitan</h4>
<p>Dasar teknik pemangkasan multi-stage build pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus berkas installer di instruksi RUN terpisah di bawahnya sehingga lapisan awal tetap membebani ukuran akhir image.</p>
</details>

</details>

<details open>
<summary><h2>Bab 3: Siklus Hidup dan Pengelolaan Kontainer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas operasi harian kontainer mulai dari pembuatan, pemetaan proses PID 1, penanganan sinyal berhenti yang rapi, hingga pemeriksaan kesehatan.</p>

<details open>
<summary><h3>A. Anatomi Proses Utama (PID 1) dan Mode Eksekusi</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memahami hubungan langsung antara masa hidup kontainer dan proses utama PID 1 beserta mode foreground dan detached.</p>
<h4>Poin bahasan</h4>
<p>Mode interaktif vs detached, alasan kontainer langsung berhenti saat PID 1 selesai, dan dampak pemilihan bentuk exec vs shell.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontainer hanya tetap berstatus running selama proses PID 1 di dalam namespace-nya masih aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan format exec array pada ENTRYPOINT atau CMD agar proses aplikasi menerima sinyal sistem langsung sebagai PID 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 30 skrip startup layanan, 6 masih memakai bentuk shell sehingga gagal meneruskan sinyal penghentian; tingkat kepatuhan exec form adalah (24 / 30) dikali 100 persen = 80 persen. Latihan: Hitung persentase kepatuhan bila 42 dari 48 kontainer sudah memakai exec form.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perilaku proses PID 1 di Docker; tidak membahas pemrograman daemon POSIX secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Mendasari penulisan sinyal shutdown rapi pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan aplikasi di latar belakang memakai ampersand di dalam Dockerfile sehingga kontainer langsung keluar dengan kode 0.</p>
</details>

<details open>
<summary><h3>B. Penghentian Rapi (Graceful Shutdown) dan Kode Keluar</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Mengonfigurasi durasi toleransi sinyal SIGTERM sebelum SIGKILL agar permintaan aktif pengguna selesai tanpa pemutusan paksa.</p>
<h4>Poin bahasan</h4>
<p>Alur sinyal SIGTERM ke SIGKILL, parameter jeda stop timeout (bawaan 10 detik), dan arti kode keluar 0, 137, dan 143.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kode keluar 137 menandakan proses dihentikan paksa oleh SIGKILL (akibat batas timeout habis atau OOMKilled).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sesuaikan batas waktu stop timeout sedikit di atas durasi maksimum penyelesaian transaksi aktif aplikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu API memproses transaksi maksimum 18 detik; jika stop timeout dibiarkan default 10 detik, transaksi berjalan akan terpotong. Menaikkan timeout menjadi 25 detik memberi margin aman 7 detik. Latihan: Tentukan margin aman jika timeout diatur 40 detik dan transaksi terlama memakan 28 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme sinyal berhenti kontainer; tidak membahas transaksi terdistribusi antar layanan mikro.</p>
<h4>Keterkaitan</h4>
<p>Penting untuk pola pembaruan zero-downtime pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kode keluar 137 yang sebenarnya menandakan kontainer berulang kali dimatikan paksa karena kehabisan memori.</p>
</details>

<details open>
<summary><h3>C. Kebijakan Restart Otomatis dan Pemulihan Mandiri</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memilih kebijakan restart yang sesuai antara no, on-failure, always, dan unless-stopped untuk menjaga ketersediaan layanan tunggal.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan perilaku tiap kebijakan saat host reboot, batasan percobaan ulang pada on-failure, dan risiko crash loop.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jeda backoff eksponensial mencegah kontainer yang rusak membebani CPU host secara terus-menerus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan unless-stopped untuk layanan persisten dan on-failure dengan batas percobaan untuk tugas sekali jalan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tugas batch memiliki kebijakan on-failure dengan maksimal 5 percobaan ulang; jika rata-rata gagal setelah 12 detik ditambah total jeda 15 detik, waktu maksimum sebelum berhenti permanen sekitar 75 detik. Latihan: Hitung total waktu eksekusi gagal maksimum untuk 4 percobaan berdurasi 10 detik per jalan dengan jeda tetap 8 detik antar percobaan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kebijakan restart satu host Docker; tidak membahas self-healing lintas node Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Diaplikasikan pada berkas Compose di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memasang kebijakan restart always pada kontainer tugas batch yang memang seharusnya berhenti setelah selesai.</p>
</details>

<details open>
<summary><h3>D. Healthcheck Kontainer untuk Kesiapan Layanan</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menambahkan pemeriksaan kesehatan berkala di dalam kontainer agar Docker dapat membedakan proses aktif dari aplikasi yang macet.</p>
<h4>Poin bahasan</h4>
<p>Parameter interval, timeout, start-period, dan retries serta status starting, healthy, dan unhealthy.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu maksimum deteksi tidak sehat = start-period ditambah (interval dikali retries).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan perintah healthcheck ringan dan memeriksa endpoint lokal tanpa membebani basis data eksternal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan start-period 20 detik, interval 10 detik, dan retries 3 kali, kontainer baru ditandai unhealthy paling lambat pada detik ke-50 setelah gagal beruntun. Latihan: Hitung waktu maksimum deteksi unhealthy jika start-period 15 detik, interval 12 detik, dan retries 4 kali.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi healthcheck Docker; tidak membahas liveness/readiness probe Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Digunakan oleh Compose depends_on kondisi healthy pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa kesehatan aplikasi hanya dengan mengecek apakah proses aktif tanpa memverifikasi respons endpoint HTTP.</p>
</details>

<details open>
<summary><h3>E. Inspeksi Log, Diagnostik, dan Batas Rotasi Log</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Mengelola keluaran stdout dan stderr kontainer dengan batas ukuran rotasi berkas agar log tidak memenuhi ruang disk server.</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi log driver json-file dengan max-size dan max-file, prinsip logging terstruktur ke stdout, dan perintah diagnostik exec.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas maksimum log per kontainer = max-size dikali max-file.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu aktifkan rotasi log secara global di daemon agar kontainer cerewet tidak menghabiskan ruang penyimpanan host.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan max-size 20 MB dan max-file 5, setiap kontainer maksimal memakai 100 MB log; untuk 18 kontainer pada satu server, batas total log aman adalah 1,8 GB. Latihan: Hitung batas total ruang log untuk 24 kontainer bila max-size diatur 25 MB dan max-file 4.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada manajemen log lokal Docker; tidak membahas platform agregasi log terpusat skala besar.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian dari checklist operasional produksi pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kontainer berjalan tanpa batas rotasi log hingga disk host penuh 100 persen dan menghentikan seluruh layanan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 4: Dockerfile: Sintaks, Optimasi Lapisan, dan Best Practices</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penulisan Dockerfile yang bersih, cepat dibangun, ramping, dan mematuhi prinsip keamanan dasar.</p>

<details open>
<summary><h3>A. Instruksi Inti Dockerfile (FROM, COPY, RUN, ENV, CMD)</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menggunakan setiap instruksi Dockerfile sesuai peruntukannya dengan memisahkan variabel waktu build dan runtime.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan ARG dan ENV, COPY dibanding ADD, serta interaksi antara ENTRYPOINT dan CMD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Instruksi ARG hanya berlaku saat pembangunan image, sedangkan ENV tetap tertanam saat kontainer dijalankan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Utamakan instruksi COPY dibandingkan ADD kecuali benar-benar membutuhkan ekstraksi arsip lokal otomatis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu Dockerfile berisi 3 ARG waktu build (tidak ikut ke runtime) dan 5 ENV konfigurasi; jika seorang pengembang keliru mengubah ARG token menjadi ENV, 1 rahasia sensitif akan bocor ke seluruh kontainer. Latihan: Identifikasi dari 8 parameter mana yang seharusnya ARG dan hitung persentase parameter yang aman disimpan hanya saat build.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada semantik instruksi Dockerfile; tidak membahas penulisan skrip CI/CD (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk multi-stage build pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan instruksi ENV untuk menyimpan kunci API pribadi sehingga nilainya terbaca lewat docker inspect.</p>
</details>

<details open>
<summary><h3>B. Multi-Stage Build untuk Produksi Ramping</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memangkas ukuran image produksi dan menghapus alat kompilasi berbahaya dengan menyusun tahap builder terpisah dari tahap runtime.</p>
<h4>Poin bahasan</h4>
<p>Penamaan tahap builder dengan AS, penyalinan artefak biner terpilih, dan pemilihan base image minimal seperti alpine atau distroless.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase pengurangan ukuran = ((Ukuran single-stage - Ukuran multi-stage) / Ukuran single-stage) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Letakkan semua kompilasi dan instalasi dependensi pembangunan di tahap awal lalu buang di tahap akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Image layanan web turun dari 920 MB menjadi 46 MB setelah beralih ke multi-stage build; pengurangannya adalah ((920 - 46) / 920) dikali 100 persen = 95 persen. Latihan: Hitung persentase pengurangan bila image turun dari 760 MB menjadi 114 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola multi-stage Dockerfile; tidak membahas penulisan ulang kode aplikasi agar hemat memori.</p>
<h4>Keterkaitan</h4>
<p>Mendukung efisiensi penyimpanan registry pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin seluruh direktori proyek ke image akhir termasuk folder node_modules devDependencies dan berkas test.</p>
</details>

<details open>
<summary><h3>C. Optimasi Build Cache dan Urutan Instruksi</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengatur urutan instruksi agar perubahan kode sumber harian tidak memicu pengulangan instalasi dependensi yang lambat.</p>
<h4>Poin bahasan</h4>
<p>Aturan invalidasi cache berantai dari baris yang berubah ke bawah, pemisahan penyalinan manifes paket dan kode aplikasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu build hangat = Waktu pemrosesan hanya untuk lapisan yang berubah setelah lapisan cache valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tempatkan instruksi yang jarang berubah di bagian atas dan penyalinan kode sumber yang sering berubah di bagian bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengubah urutan salin dependensi menurunkan durasi build ulang dari 195 detik menjadi 15 detik, memberikan percepatan 13 kali lipat. Latihan: Jika waktu build awal 160 detik turun menjadi 20 detik setelah penataan cache, hitung faktor percepatan dan penghematan menit untuk 30 build harian.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi cache Dockerfile; tidak membahas caching layer pada CI/CD GitHub Actions (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Diperluas dengan cache mount BuildKit pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh COPY titik titik di baris awal Dockerfile sehingga setiap edit satu baris kode membatalkan cache instalasi paket.</p>
</details>

<details open>
<summary><h3>D. Peran Berkas .dockerignore dan Ukuran Build Context</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Mempercepat pengiriman konteks build ke daemon dan mencegah kebocoran berkas sensitif dengan mengecualikan direktori tak perlu.</p>
<h4>Poin bahasan</h4>
<p>Pola pengecualian folder .git, berkas .env, dokumen besar, dan artefak lokal melalui berkas .dockerignore.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan konteks = ((Ukuran konteks awal - Ukuran konteks terfilter) / Ukuran konteks awal) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat berkas .dockerignore sejajar dengan Dockerfile sebelum menjalankan perintah build pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengecualikan folder .git dan dependensi lokal memangkas ukuran build context dari 420 MB menjadi 18 MB (pengurangan 95,7 persen). Latihan: Hitung persentase pengurangan build context jika ukuran turun dari 350 MB menjadi 21 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyaringan konteks build Docker; tidak membahas aturan .gitignore pada sistem kontrol versi.</p>
<h4>Keterkaitan</h4>
<p>Mencegah kebocoran kredensial lokal yang dibahas di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan berkas .env lokal ke .dockerignore sehingga kredensial pribadi ikut tersalin ke image publik.</p>
</details>

<details open>
<summary><h3>E. Pengguna Non-Root dan Prinsip Keamanan Dasar</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menurunkan risiko eskalasi hak akses di host dengan memastikan proses di dalam kontainer berjalan sebagai pengguna non-root.</p>
<h4>Poin bahasan</h4>
<p>Pembuatan grup dan user khusus, kepemilikan direktori kerja, serta larangan menjalankan layanan web sebagai UID 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontainer patuh keamanan apabila proses utamanya berjalan pada UID lebih besar dari nol tanpa hak sudo.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan instruksi USER non-root setelah seluruh instalasi sistem selesai dan sebelum ENTRYPOINT.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 22 image produksi, 19 sudah dikonfigurasi berjalan sebagai pengguna non-root; tingkat kepatuhan adalah (19 / 22) dikali 100 persen = 86,4 persen. Latihan: Hitung jumlah image tambahan yang harus diperbaiki bila terdapat 30 image dan standar keamanan mewajibkan minimal 90 persen non-root.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada instruksi pengguna non-root di Dockerfile; tidak membahas kebijakan MAC SELinux/AppArmor penuh (Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Bagian dari kontrol hardening keamanan pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan semua aplikasi berjalan sebagai root bawaan image sehingga kerentanan aplikasi berpotensi menguasai kontainer.</p>
</details>

<details open>
<summary><h3>F. Penggunaan Base Image Resmi dan Versi Terkunci</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Memilih base image terverifikasi dari penerbit resmi dengan versi spesifik untuk menghindari perubahan tak terduga dan celah keamanan.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan image resmi, image terverifikasi, dan image komunitas tak dikenal; penguncian versi minor serta pembaruan berkala.</p>
<h4>Definisi &amp; notasi</h4>
<p>Stabilitas build meningkat seiring ketatnya penguncian versi base image pada Dockerfile.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hindari tag mengambang seperti latest pada instruksi FROM dan cantumkan versi spesifik ditambah varian ramping.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengganti base image penuh 340 MB dengan varian slim resmi 110 MB menghemat 230 MB per layanan; untuk 8 layanan mikro, penghematan ruang registry awal mencapai 1,84 GB. Latihan: Hitung penghematan ruang untuk 12 layanan jika base image turun dari 290 MB menjadi 95 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas seleksi base image di Dockerfile; tidak membahas pembuatan base image dari nol memakai scratch.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi pemindaian Docker Scout pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan base image dari akun pribadi tak dikenal tanpa memeriksa riwayat pembaruan dan kerentanan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 5: BuildKit, Buildx, dan Build Multi-Arsitektur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas mesin build generasi modern Docker yaitu BuildKit dan Buildx untuk mempercepat pembangunan paralel, cache jarak jauh, dan penanganan rahasia saat build.</p>

<details open>
<summary><h3>A. Keunggulan BuildKit dibanding Builder Klasik</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memanfaatkan eksekusi tahap paralel, pelewatan tahap tak terpakai, dan pengelolaan memori yang lebih efisien di BuildKit.</p>
<h4>Poin bahasan</h4>
<p>Grafik dependensi paralel BuildKit, pemangkasan lapisan build otomatis, serta output progres terstruktur.</p>
<h4>Definisi &amp; notasi</h4>
<p>BuildKit mengeksekusi tahap independen secara bersamaan sehingga total waktu mendekati jalur kritis terlama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hemat waktu BuildKit = Jumlah seluruh durasi tahap paralel dikurangi durasi tahap paling lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tahap unduh frontend (35 detik) dan kompilasi backend (65 detik) berjalan paralel di BuildKit, durasi selesai adalah 65 detik dibanding 100 detik di builder klasik (hemat 35 persen). Latihan: Hitung penghematan persentase jika tiga tahap paralel berdurasi 20, 50, dan 30 detik dieksekusi BuildKit dibanding berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada performa BuildKit untuk Docker; tidak membahas sistem kompilasi Bazel.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik optimasi cache pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan fitur BuildKit secara manual sehingga kehilangan proteksi cache mount dan build secrets.</p>
</details>

<details open>
<summary><h3>B. Buildx Drivers dan Builder Multi-Node</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Mengonfigurasi driver docker-container untuk membuka fitur ekspor cache eksternal dan pembangunan lintas arsitektur.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan driver docker default dan docker-container, pengelolaan instance builder, serta pembagian beban antar node build.</p>
<h4>Definisi &amp; notasi</h4>
<p>Driver docker-container diperlukan untuk mengaktifkan dukungan multi-platform dan ekspor cache registry.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat instance builder khusus saat tim membutuhkan publikasi image linux/amd64 sekaligus linux/arm64.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 2 node builder (1 amd64 native dan 1 arm64 native), build masing-masing selesai dalam 45 detik dibandingkan emulasi QEMU yang memakan 240 detik (percepatan 5,3 kali). Latihan: Hitung faktor percepatan bila build native memakan 38 detik dibanding emulasi 190 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konfigurasi Buildx untuk Docker; tidak membahas manajemen klaster orkestrasi.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada build multi-arsitektur Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan emulasi software QEMU untuk kompilasi produksi berat yang memakan waktu berlipat ganda.</p>
</details>

<details open>
<summary><h3>C. Penggunaan Build Cache Mounts</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menjaga direktori cache manajer paket tetap persisten lintas eksekusi build tanpa membengkakkan ukuran lapisan image akhir.</p>
<h4>Poin bahasan</h4>
<p>Manfaat direktori mount sementara saat kompilasi, pemisahan isi cache dari hasil image, dan penurunan waktu instalasi ulang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Overhead ukuran image dari cache mount adalah 0 byte karena direktori hanya terpasang sementara saat instruksi RUN berjalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang cache mount pada folder unduhan paket seperti cache pip, npm, atau go mod selama tahap build.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghindari penyimpanan cache paket 310 MB di lapisan sementara sekaligus memangkas waktu unduh ulang dari 95 detik menjadi 14 detik (hemat 85,3 persen). Latihan: Hitung waktu dihemat untuk 40 build harian bila cache mount memangkas instalasi dari 80 detik menjadi 12 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur cache mount BuildKit; tidak membahas Docker volume runtime (Bab 11).</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan kecepatan pipeline kontainer yang dibahas pada Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap isi direktori cache mount akan otomatis terbawa ke dalam image runtime produksi.</p>
</details>

<details open>
<summary><h3>D. Penanganan Rahasia Build (Build Secrets dan SSH)</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menyediakan token akses repositori privat secara aman saat tahap kompilasi tanpa meninggalkan jejak rahasia di lapisan image.</p>
<h4>Poin bahasan</h4>
<p>Mount secret sementara berbasis berkas, penerusan kunci SSH agen, dan verifikasi bahwa lapisan image bersih dari kredensial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rahasia yang dipasang melalui build secret mount langsung hilang setelah instruksi RUN selesai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti penggunaan ARG untuk token privat menjadi mount secret sementara yang tidak tercatat pada riwayat lapisan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghilangkan 4 ARG kredensial privat dari Dockerfile mengurangi risiko kebocoran rahasia di history image menjadi 0 temuan. Latihan: Jika audit keamanan menemukan 12 Dockerfile masih memakai ARG untuk token registry dan 9 sudah bermigrasi ke build secret, hitung persentase penyelesaiannya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas secret waktu build BuildKit; tidak membahas Vault atau manajemen secret runtime klaster.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan praktik hardening keamanan pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin kunci SSH pribadi ke dalam image lalu menghapusnya di baris RUN berikutnya (kunci tetap ada di lapisan sebelumnya).</p>
</details>

<details open>
<summary><h3>E. Build Checks dan Linting Otomatis Dockerfile</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menjalankan pemeriksaan aturan praktik terbaik otomatis terhadap Dockerfile sebelum image dibangun dan didorong ke registry.</p>
<h4>Poin bahasan</h4>
<p>Deteksi pola keliru (misalnya versi tidak terkunci, variabel sensitif di ENV, penggunaan instruksi usang), dan integrasi ke alur kerja harian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kepatuhan Dockerfile = (Jumlah Dockerfile lolos tanpa peringatan / Total Dockerfile diperiksa) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan pemeriksaan build checks secara rutin untuk menangkap kesalahan penulisan sebelum build penuh dimulai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 Dockerfile dalam monorepo, 22 lulus pemeriksaan otomatis tanpa peringatan dan 3 perlu perbaikan casing atau penguncian versi; rasio kepatuhan awal adalah 88 persen. Latihan: Hitung persentase kepatuhan jika 27 dari 30 berkas Dockerfile berhasil lulus seluruh aturan build checks.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada validasi statis Dockerfile; tidak membahas pemindaian CVE biner (Bab 7).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi daftar periksa kesiapan produksi pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan peringatan lint Dockerfile berulang kali hingga celah konfigurasi menyebar ke seluruh layanan tim.</p>
</details>

</details>

<details open>
<summary><h2>Bab 6: Registry Image: Docker Hub, Amazon ECR, dan Private Registry</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara menyimpan, mendistribusikan, dan mengelola siklus hidup image kontainer pada registry publik maupun privat.</p>

<details open>
<summary><h3>A. Docker Hub: Repositori Publik, Privat, dan Rate Limit</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengelola publikasi image pada Docker Hub sambil merencanakan pencegahan batas unduhan (pull rate limit) bagi klaster produksi.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan akun anonim, terautentikasi, dan berbayar; pemakaian mirror/proxy cache lokal untuk menekan kuota unduhan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah pull efektif = Total node baru yang menarik image dikurangi jumlah yang dilayani dari cache lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konfigurasikan autentikasi pull dan registry mirror internal agar deployment tidak gagal karena rate limit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu tim menjalankan 80 deployment harian pada 3 node; tanpa cache terjadi 240 pull per hari. Dengan cache lokal bersarang 85 persen hit, pull keluar turun menjadi 36 per hari. Latihan: Hitung sisa pull keluar per hari untuk 150 deployment pada 2 node jika rasio cache hit adalah 80 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengelolaan Docker Hub; tidak membahas negosiasi paket langganan korporasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tata kelola tag dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menarik base image dari Docker Hub secara anonim di klaster bersama hingga seluruh deployment tertahan batas kuota.</p>
</details>

<details open>
<summary><h3>B. Amazon ECR: Autentikasi IAM, Replikasi, dan Lifecycle</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengintegrasikan penyimpanan image privat pada Amazon ECR menggunakan peran IAM berumur pendek serta kebijakan retensi otomatis.</p>
<h4>Poin bahasan</h4>
<p>Autentikasi token sementara (berlaku 12 jam), enkripsi repositori, replikasi lintas wilayah, dan aturan lifecycle policy.</p>
<h4>Definisi &amp; notasi</h4>
<p>Biaya simpan ECR bulanan = Ukuran penyimpanan image unik (GB) dikali tarif per GB per bulan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang lifecycle policy untuk menghapus image tanpa tag setelah 7 hari dan hanya menahan 20 tag rilis terakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Repositori ECR menampung 120 GB image lama; lifecycle policy memangkasnya menjadi 24 GB (penghematan 80 persen ruang penyimpanan). Jika tarif sekitar Rp1.600 per GB per bulan, penghematan bulanan adalah Rp153.600 per repositori. Latihan: Hitung penghematan bulanan untuk 10 repositori yang masing-masing menyusut dari 80 GB menjadi 20 GB pada tarif Rp1.600 per GB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengelolaan image di Amazon ECR; tidak membahas perancangan jaringan VPC AWS menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan autentikasi OIDC pada pipeline CI/CD (Buku 25).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan token login ECR ke variabel statis padahal masa berlakunya habis setiap 12 jam.</p>
</details>

<details open>
<summary><h3>C. Pengoperasian Self-Hosted Private Registry</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menjalankan registry privat di jaringan internal untuk organisasi yang memiliki pembatasan lokasi data atau bandwidth lokal tinggi.</p>
<h4>Poin bahasan</h4>
<p>Komponen penyimpanan objek belakang (S3/lokal), pengamanan TLS wajib, autentikasi dasar/token, dan garbage collection lapisan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi bandwidth lokal = Rasio transfer image yang tetap berada di jaringan LAN dibanding trafik internet publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jadwalkan garbage collection berkala untuk membersihkan lapisan yatim yang tidak lagi dirujuk oleh manifes aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah pusat data lokal mengunduh 500 MB image baru sekali lalu menyebarkannya ke 40 server lokal; trafik internet yang dihemat mencapai 39 dikali 500 MB = 19,5 GB per rilis. Latihan: Hitung trafik internet yang dihemat bila 1 image berukuran 350 MB didistribusikan ke 25 server lokal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasional registry privat dasar; tidak membahas instalasi Harbor HA skala besar.</p>
<h4>Keterkaitan</h4>
<p>Relevan untuk studi kasus enterprise lokal pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan registry privat lewat HTTP polos tanpa sertifikat TLS yang aman.</p>
</details>

<details open>
<summary><h3>D. Replikasi Lintas Wilayah dan Strategi Pull Cepat</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memangkas latensi distribusi image pada sistem multi-region dengan menempatkan replika registry terdekat dari server produksi.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan unduhan lintas benua vs unduhan regional, konsistensi digest saat replikasi, dan penanganan failover registry.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan latensi = Waktu unduh dari registry pusat dikurangi waktu unduh dari replika regional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan replikasi otomatis untuk tag produksi segera setelah image lulus pemindaian keamanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menarik image 600 MB dari region jauh memakan 42 detik, sedangkan dari replika lokal hanya 6 detik (hemat 36 detik atau 85,7 persen per startup instans). Latihan: Hitung penghematan waktu untuk lonjakan autoscaling 10 instans jika waktu unduh turun dari 35 detik menjadi 7 detik per instans.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada topologi replikasi registry; tidak membahas arsitektur CDN konten pengguna akhir.</p>
<h4>Keterkaitan</h4>
<p>Mendukung keandalan deployment cepat pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh image produksi hanya di satu wilayah cloud tanpa cadangan replika saat wilayah tersebut gangguan.</p>
</details>

<details open>
<summary><h3>E. Pengendalian Akses Berbasis Peran (RBAC) di Registry</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Memisahkan hak push (hanya pipeline CI resmi) dan hak pull (server produksi serta pengembang) guna mencegah penyisipan image ilegal.</p>
<h4>Poin bahasan</h4>
<p>Prinsip hak istimewa minimal pada registry, pemisahan repositori staging dan produksi, dan pencatatan audit push/pull.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cakupan akun terkendali = (Jumlah akun layanan berhak push yang dibatasi khusus CI / Total akun berhak push) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cabut hak push langsung dari akun laptop pengembang untuk seluruh repositori produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Organisasi menonaktifkan hak push produksi dari 18 akun pengembang dan hanya menyisakan 2 akun layanan CI; pengurangan risiko penyebaran manual mencapai ((20 - 2) / 20) dikali 100 persen = 90 persen. Latihan: Hitung persentase pengurangan akses push langsung jika 14 dari 16 akun pengembang dicabut haknya pada repositori produksi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas izin akses repositori image; tidak membahas manajemen identitas IAM perusahaan secara umum.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kontrol rantai pasok keamanan pada Bab 7 dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan satu kata sandi registry admin bersama untuk seluruh pengembang dan server produksi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 7: Pemindaian Keamanan Image, Docker Scout, dan Signing</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas inspeksi kerentanan CVE pada image, penyusunan SBOM, serta penandatanganan digital untuk menjaga keaslian image kontainer.</p>

<details open>
<summary><h3>A. Pemindaian Kerentanan (CVE) dengan Docker Scout</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Mengidentifikasi pustaka rentan di setiap lapisan image dan memprioritaskan perbaikan berdasarkan tingkat keparahan CVE.</p>
<h4>Poin bahasan</h4>
<p>Klasifikasi keparahan (Critical, High, Medium, Low), perbedaan celah dengan perbaikan tersedia (fixable) dan belum tersedia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio perbaikan tersedia = (Jumlah CVE yang sudah memiliki patch resmi / Total CVE terdeteksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fokuskan remediasi pertama pada celah Critical dan High yang sudah memiliki versi paket perbaikan resmi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pemindaian menemukan 20 CVE pada image lama: 4 Critical (semuanya punya patch), 6 High (4 punya patch), dan 10 Medium; rasio patch tersedia untuk Critical+High adalah (8 / 10) dikali 100 persen = 80 persen. Latihan: Hitung rasio perbaikan tersedia bila terdapat 25 CVE High+Critical dan 21 di antaranya sudah memiliki versi patch.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemindaian kerentanan image Docker; tidak membahas pengujian penetrasi aplikasi web.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian dari gerbang keamanan pipeline pada Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Mencari jumlah nol CVE total secara membuta sehingga rilis kritis tertunda karena temuan Low tanpa patch.</p>
</details>

<details open>
<summary><h3>B. Software Bill of Materials (SBOM) pada Image Kontainer</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menghasilkan inventaris lengkap seluruh paket sistem operasi dan pustaka aplikasi yang tertanam di dalam image rilis.</p>
<h4>Poin bahasan</h4>
<p>Format standar SPDX dan CycloneDX, pembuatan SBOM saat build, serta pemanfaatan SBOM saat audit insiden kerentanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kelengkapan SBOM = (Jumlah image produksi yang memiliki berkas SBOM tersimpan / Total image produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lampirkan artefak SBOM berdampingan dengan setiap digest image yang dikirim ke registry produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 35 image aktif produksi, 28 telah memiliki berkas SBOM terindeks; kelengkapan inventaris saat ini adalah (28 / 35) dikali 100 persen = 80 persen. Latihan: Berapa image tambahan yang perlu dibuatkan SBOM agar mencapai target 100 persen untuk 40 image produksi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada SBOM artefak Docker; tidak membahas lisensi hukum seluruh komponen sumber terbuka.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan manajemen kepatuhan enterprise pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pembuatan SBOM sehingga saat CVE besar diumumkan tim terpaksa memeriksa ulang puluhan container secara manual.</p>
</details>

<details open>
<summary><h3>C. Penandatanganan dan Verifikasi Image (Content Trust)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memastikan hanya image bertanda tangan resmi dari proses build tepercaya yang dapat dijalankan di server produksi.</p>
<h4>Poin bahasan</h4>
<p>Prinsip tanda tangan kriptografi asimetris, penyimpanan kunci penanda tangan secara aman, dan verifikasi otomatis sebelum pull.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat verifikasi rilis = (Jumlah deployment memakai image terverifikasi tanda tangan / Total deployment) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan kebijakan penolakan image tak bertanda tangan pada seluruh klaster produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah penegakan tanda tangan digital pada 10 layanan pembayaran, seluruh 50 deployment kuartalan terverifikasi 100 persen berasal dari pipeline resmi tanpa injeksi lokal. Latihan: Hitung persentase kepatuhan bila 38 dari 40 deployment produksi telah terverifikasi tanda tangan resminya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penandatanganan integritas image Docker; tidak membahas teori matematika RSA atau ECDSA.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tata kelola akses registry pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan kunci privat penanda tangan image di dalam repositori kode yang dapat dibaca banyak orang.</p>
</details>

<details open>
<summary><h3>D. Pemilihan Base Image Minimal: Alpine, Slim, dan Distroless</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menekan jumlah paket tak terpakai dan menghilangkan shell interaktif dari produksi guna memperkecil permukaan serangan.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan ukuran, jumlah paket terpasang, kemudahan debugging, dan profil keamanan antara debian, slim, alpine, dan distroless.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan permukaan serangan = ((Jumlah paket awal - Jumlah paket minimal) / Jumlah paket awal) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan base image distroless atau slim untuk layanan produksi yang tidak membutuhkan shell.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beralih dari image Debian penuh (142 paket, 14 CVE) ke distroless (18 paket, 1 CVE) menurunkan jumlah paket sebesar 87,3 persen dan temuan CVE sebesar 92,9 persen. Latihan: Hitung persentase penurunan jumlah paket jika image beralih dari 120 paket menjadi 24 paket.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan varian base image; tidak membahas kompilasi sistem operasi Linux mandiri.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan multi-stage build pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Memasang utilitas curl, vim, dan kompiler pada image produksi hanya untuk mempermudah debugging manual.</p>
</details>

<details open>
<summary><h3>E. Jadwal Pemindaian Ulang dan Pengelolaan Pengecualian CVE</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menetapkan alur pemantauan berkelanjutan terhadap image yang sudah berjalan di produksi saat basis data kerentanan diperbarui.</p>
<h4>Poin bahasan</h4>
<p>Pemindaian terjadwal harian, masa berlaku pengecualian risiko (risk acceptance), dan pemicu pembangunan ulang otomatis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas waktu remediasi SLA disesuaikan tingkat keparahan: misalnya 48 jam untuk Critical dan 14 hari untuk High.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Wajibkan tanggal kedaluwarsa pada setiap pengecualian CVE agar selalu ditinjau ulang secara berkala.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim mengelola 12 pengecualian CVE; 9 sudah kedaluwarsa lebih dari 30 hari dan berhasil ditutup setelah rebuild base image, menyisakan 3 pengecualian aktif (penurunan 75 persen). Latihan: Hitung persentase pengecualian yang telah ditutup jika 16 dari 20 pengecualian aktif selesai ditambal bulan ini.</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasional pemindaian berulang Docker; tidak membahas kebijakan tata kelola risiko finansial perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan checklist audit akhir pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan pengecualian permanen tanpa batas waktu untuk temuan kerentanan tingkat tinggi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 8: Docker Compose: Orkestrasi Aplikasi Multi-Kontainer</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pendefinisian, peluncuran, dan pengelolaan beberapa layanan yang saling terhubung pada satu host menggunakan Docker Compose.</p>

<details open>
<summary><h3>A. Struktur Berkas compose.yaml (services, networks, volumes)</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mendeklarasikan seluruh komponen aplikasi seperti web, API, basis data, dan cache dalam satu berkas YAML terstruktur.</p>
<h4>Poin bahasan</h4>
<p>Bagian utama services, networks, volumes, serta penggunaan spesifikasi Compose modern tanpa ketergantungan atribut version usang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Satu berkas compose.yaml mendefinisikan tumpukan aplikasi yang dapat direproduksi dengan satu perintah tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan berkas compose.yaml di direktori akar repositori agar pengembang baru dapat menjalankan aplikasi dalam hitungan menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tumpukan memiliki 4 layanan (proxy, API, worker, database) dengan 2 volume persisten dan 2 jaringan terisolasi; total objek deklaratif yang terkelola dalam 1 berkas adalah 8 objek. Latihan: Hitung total objek deklaratif untuk tumpukan dengan 6 layanan, 3 volume, dan 2 jaringan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur berkas Compose lokal; tidak membahas manifest Deployment Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Mempermudah konsistensi lingkungan pengembang lokal pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan seluruh perintah docker run panjang pada dokumen teks terpisah yang mudah kedaluwarsa.</p>
</details>

<details open>
<summary><h3>B. Urutan Startup Layanan dengan depends_on dan Healthcheck</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mencegah kegagalan awal layanan aplikasi akibat basis data belum siap menerima koneksi menggunakan syarat kondisi sehat.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan depends_on dasar (hanya urutan start) vs condition service_healthy yang menunggu hasil healthcheck.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu startup tumpukan = Durasi kesiapan layanan prasyarat ditambah durasi inisialisasi layanan yang bergantung padanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasangkan healthcheck ringan pada basis data dan broker pesan agar layanan API hanya menyala saat siap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika database membutuhkan 12 detik hingga healthy dan API butuh 4 detik, startup terkoordinasi selesai bersih dalam 16 detik tanpa kegagalan ulang 3 kali yang biasanya memakan 30 detik. Latihan: Hitung waktu startup bersih jika cache butuh 5 detik, database 14 detik (paralel), dan API 6 detik setelah keduanya siap.</p>
<h4>Batas Cakupan</h4>
<p>Membahas urutan mulai layanan Compose; tidak membahas pola circuit breaker di kode aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan healthcheck kontainer dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira depends_on tanpa kondisi otomatis menunggu hingga database selesai inisialisasi tabel internalnya.</p>
</details>

<details open>
<summary><h3>C. Pengelolaan Variabel Lingkungan dan Berkas .env</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Memisahkan parameter konfigurasi dinamis dari definisi struktural compose.yaml agar satu berkas dapat dipakai lintas lingkungan.</p>
<h4>Poin bahasan</h4>
<p>Substitusi variabel otomatis dari berkas .env, penyediaan berkas .env.example tanpa rahasia, dan prioritas variabel shell.</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai variabel yang diekspor langsung di shell sistem mengalahkan nilai default pada berkas .env.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu commit .env.example berisi daftar nama variabel tanpa isi rahasia dan kecualikan .env asli di .gitignore.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 1 template compose.yaml dan 3 berkas lingkungan terpisah (dev, staging, prod), jumlah berkas orkestrasi turun dari 3 salinan penuh menjadi 1 berkas induk (hemat 66,7 persen duplikasi). Latihan: Hitung penghematan jumlah berkas konfigurasi bila 4 lingkungan memakai 1 berkas Compose dasar dan berkas variabel terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada variabel lingkungan Compose; tidak membahas Vault atau AWS Secrets Manager.</p>
<h4>Keterkaitan</h4>
<p>Menjaga keamanan kredensial yang diperdalam pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan commit berkas .env berisi kata sandi basis data produksi ke repositori Git.</p>
</details>

<details open>
<summary><h3>D. Manajemen Siklus Hidup dan Pengamatan Log Multi-Layanan</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menjalankan, memantau, menskalakan instans layanan tertentu, dan menghentikan seluruh tumpukan Compose secara terkendali.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan stop dan down, bahaya flag penghapus volume pada down, serta pemantauan log gabungan dengan filter nama layanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perintah down tanpa opsi hapus volume selalu mempertahankan data persisten di dalam named volume.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau log layanan secara terarah menggunakan nama service untuk mempercepat pelacakan akar masalah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu tumpukan terdiri dari 5 layanan dengan rata-rata 400 baris log per menit, memfilter 1 layanan bermasalah menurunkan beban baca menjadi 20 persen (400 dari 2.000 baris per menit). Latihan: Hitung persentase pengurangan volume log yang dibaca saat memfilter 2 layanan dari total 8 layanan identik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasional Compose CLI; tidak membahas pemantauan terdistribusi Prometheus/Grafana.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan dasar Compose lanjutan pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan docker compose down beserta opsi penghapus volume pada server staging yang menyimpan data uji penting.</p>
</details>

<details open>
<summary><h3>E. Pengembangan Lokal Cepat dengan Bind Mount dan Watch</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mempercepat siklus edit-uji pengembang dengan menyinkronkan perubahan kode langsung ke dalam kontainer tanpa build ulang image.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan bind mount tradisional dan fitur Compose Watch (sync dan rebuild), serta pengecualian folder dependensi lokal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hemat waktu siklus = Durasi rebuild image penuh dikurangi durasi sinkronisasi langsung kode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan aksi sync untuk kode sumber dan aksi rebuild hanya saat berkas manifes dependensi berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang pengembang melakukan 30 kali perubahan kode harian; rebuild penuh 40 detik per edit memakan 20 menit per hari, sedangkan sync langsung 2 detik hanya 1 menit (hemat 19 menit atau 95 persen). Latihan: Hitung menit yang dihemat per hari untuk 25 kali edit kode jika rebuild 30 detik diganti sync 3 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada produktivitas lokal Compose; tidak membahas praktik hot-reload framework bahasa tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan alur lokal dengan konsistensi lingkungan pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Memasang bind mount langsung ke direktori produksi sehingga integritas image yang sudah diverifikasi rusak.</p>
</details>

</details>

<details open>
<summary><h2>Bab 9: Docker Compose Lanjutan: Profiles, Overrides, dan Resource Limits</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik Compose tingkat lanjut untuk memisahkan profil pengembangan dan produksi serta menjaga stabilitas sumber daya host.</p>

<details open>
<summary><h3>A. Penggunaan Profiles untuk Layanan Opsional</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengelompokkan alat bantu seperti admin UI basis data atau generator data agar tidak ikut menyala di lingkungan minimal.</p>
<h4>Poin bahasan</h4>
<p>Penetapan atribut profiles pada layanan opsional, pengaktifan profil tertentu saat dibutuhkan, dan pengurangan beban RAM lokal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hemat memori = Jumlah RAM seluruh layanan opsional yang tidak diaktifkan oleh profil default.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Berikan label profil debug atau tools pada layanan non-inti agar tidak menyala secara bawaan di produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tumpukan memiliki 4 layanan inti (1,6 GB RAM) dan 2 alat bantu admin (0,9 GB RAM); mengaktifkan profil inti saja memangkas konsumsi RAM dari 2,5 GB menjadi 1,6 GB (hemat 36 persen). Latihan: Hitung persentase penghematan RAM bila 3 alat bantu berkapasitas total 1,2 GB dipisahkan ke profil terpisah dari 4 layanan inti total 2,8 GB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur profiles Compose; tidak membahas fitur namespace Kubernetes.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi struktur Compose dari Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan seluruh alat bantu debugging berat di server staging kecil sehingga kehabisan memori.</p>
</details>

<details open>
<summary><h3>B. Pola Override Berkas Compose untuk Dev dan Staging</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menyusun satu berkas dasar compose.yaml bersama berkas override spesifik lingkungan guna menghindari salin-tempel definisi.</p>
<h4>Poin bahasan</h4>
<p>Penggabungan otomatis berkas override, perbedaan aturan dev (port terbuka, mount kode) vs prod (tanpa mount kode, batas resource).</p>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi akhir = Penggabungan bertingkat berkas dasar dan berkas override sesuai urutan parameter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jaga agar berkas dasar memuat properti netral lintas lingkungan dan pindahkan perbedaan ke berkas override.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 1 berkas dasar 120 baris dan 2 override masing-masing 25 baris, total berkas terpelihara adalah 170 baris dibanding 3 berkas duplikat 130 baris (390 baris, hemat 56,4 persen). Latihan: Hitung persentase penghematan baris konfigurasi jika 1 berkas dasar 100 baris ditambah 3 override masing-masing 20 baris menggantikan 3 berkas penuh 120 baris.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola penggabungan berkas Compose; tidak membahas alat templating Helm (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Mendukung konsistensi promosi lingkungan pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur konfigurasi debugging lokal dan produksi dalam satu berkas tanpa pemisahan override.</p>
</details>

<details open>
<summary><h3>C. Pembatasan Resource CPU dan Memori di Compose</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Melindungi host dari satu layanan yang mengalami kebocoran memori atau lonjakan CPU melalui konfigurasi batas eksplisit.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan reservations (jaminan minimum) dan limits (batas keras maksimum) pada CPU dan memori layanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas aman host = Total kapasitas RAM dikurangi cadangan OS harus lebih besar atau sama dengan total limits seluruh layanan kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan batas memori dan CPU pada setiap layanan Compose berdasarkan hasil pengukuran beban wajar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Host memiliki 16 GB RAM (2 GB untuk OS, tersisa 14 GB). Jika 4 layanan masing-masing diberi limit 3 GB (total 12 GB), tersisa buffer aman 2 GB untuk lonjakan sementara. Latihan: Hitung sisa buffer RAM pada host 32 GB (4 GB OS) jika 5 layanan diberi limit 4,5 GB per layanan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas sumber daya Compose satu host; tidak membahas autoscaling klaster HPA Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan mekanisme kernel cgroups yang dibahas pada Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Tidak menetapkan batas memori sehingga satu kontainer mengalami leak dan memicu OOM killer mematikan basis data.</p>
</details>

<details open>
<summary><h3>D. Pengelolaan Secrets Berbasis Berkas di Compose</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menyuntikkan kata sandi dan kunci privat sebagai berkas sementara baca-saja di dalam /run/secrets alih-alih variabel lingkungan.</p>
<h4>Poin bahasan</h4>
<p>Definisi blok secrets tingkat atas, pemasangan ke layanan terpilih, dan alasan berkas secret lebih aman daripada ENV.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kredensial berbasis berkas tidak tampil pada keluaran inspect variabel lingkungan maupun log crash aplikasi standar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan berkas sumber secret pada host memiliki izin baca ketat dan tidak ikut masuk ke repositori Git.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memindahkan 6 kata sandi layanan dari ENV ke /run/secrets mengurangi jumlah kredensial yang terekspos di metadata environment menjadi 0 (penurunan 100 persen). Latihan: Jika 15 rahasia masih disimpan sebagai ENV dan 12 sudah dipindah ke Compose secrets, hitung persentase penyelesaian migrasinya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme Compose secrets lokal; tidak membahas Kubernetes Secrets terenkripsi KMS.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi keamanan kontainer pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan berkas secret sensitif langsung di dalam folder kode yang terbuka untuk seluruh pengguna host.</p>
</details>

<details open>
<summary><h3>E. Penggunaan Compose Extensions (Anchors) untuk Anti-Duplikasi</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menghindari pengulangan blok konfigurasi yang sama seperti aturan rotasi log dan kebijakan restart di banyak layanan.</p>
<h4>Poin bahasan</h4>
<p>Sintaks blok ekstensi berawalan x-, penggabungan properti bersama, dan dampak positif terhadap keterbacaan berkas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio penyusutan baris = ((Baris sebelum ekstensi - Baris sesudah ekstensi) / Baris sebelum ekstensi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pusatkan konfigurasi log driver dan environment umum ke satu blok ekstensi agar mudah diperbarui serentak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada berkas Compose dengan 8 layanan mikro, masing-masing mengulang 10 baris konfigurasi logging (80 baris). Memakai ekstensi bersama meringkasnya menjadi 1 blok 10 baris ditambah 8 baris rujukan (total 18 baris, hemat 77,5 persen). Latihan: Hitung persentase penghematan baris jika 10 layanan mengulang 12 baris konfigurasi yang diringkas menjadi 1 blok 12 baris dan 10 baris rujukan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas keringkasan YAML Compose; tidak membahas penulisan skrip Python pembuat YAML.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah audit kepatuhan konfigurasi pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah kebijakan rotasi log hanya pada satu layanan lalu lupa memperbarui tujuh layanan lainnya.</p>
</details>

</details>

<details open>
<summary><h2>Bab 10: Docker Networking: Bridge, Host, None, dan Service Discovery</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas arsitektur jaringan internal kontainer, resolusi DNS bawaan, isolasi subnet, dan pemetaan port yang aman.</p>

<details open>
<summary><h3>A. Mode Jaringan Dasar: Bridge, Host, dan None</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memilih pengemudi jaringan kontainer yang tepat sesuai tingkat isolasi, kebutuhan port, dan kinerja yang ditargetkan.</p>
<h4>Poin bahasan</h4>
<p>Cara kerja default bridge vs user-defined bridge, risiko isolasi rendah pada mode host, serta fungsi mode none untuk tugas offline.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mode host menghapus isolasi namespace jaringan sehingga port kontainer langsung terbuka pada antarmuka host.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan user-defined bridge sebagai default untuk seluruh komunikasi antar layanan pada satu host.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu tumpukan 6 layanan, hanya 1 reverse proxy yang perlu mempublikasikan port ke host (16,7 persen), sementara 5 layanan internal lainnya cukup berkomunikasi lewat bridge privat. Latihan: Hitung persentase layanan terisolasi privat jika 2 dari 10 layanan saja yang membuka port ke luar.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mode jaringan dasar satu host; tidak membahas konfigurasi jaringan overlay multi-host (Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Mendasari komunikasi aman di Docker Compose pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan mode network host untuk seluruh layanan hanya demi menghindari pengaturan pemetaan port.</p>
</details>

<details open>
<summary><h3>B. User-Defined Bridge dan DNS Service Discovery Bawaan</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memanfaatkan server DNS internal Docker (127.0.0.11) agar kontainer saling menemukan memakai nama layanan, bukan alamat IP.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan bridge default (tanpa DNS otomatis) dan user-defined bridge (DNS otomatis), serta resolusi alias jaringan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontainer dapat mengakses layanan rekan dengan format nama-layanan:port-internal tanpa memedulikan perubahan IP saat restart.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu definisikan jaringan khusus per aplikasi dan rujuk sesama layanan memakai nama logis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika alamat IP internal 4 layanan berubah setiap kali dibuat ulang, skrip berbasis IP statis memiliki risiko gagal 100 persen saat restart; penggunaan DNS internal menurunkan risiko ketergantungan IP menjadi 0 persen. Latihan: Hitung jumlah pasangan koneksi internal antar 5 layanan mikro yang saling terhubung penuh memakai DNS internal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas DNS internal Docker tunggal; tidak membahas CoreDNS Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Diterapkan dalam segmentasi jaringan backend dan frontend di subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan alamat IP 172.17.0.x yang keras (hardcoded) di dalam berkas konfigurasi aplikasi.</p>
</details>

<details open>
<summary><h3>C. Port Mapping Aman dan Pembatasan Antarmuka Host</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Membuka akses eksternal ke kontainer secara terkendali serta mencegah paparan port basis data langsung ke internet publik.</p>
<h4>Poin bahasan</h4>
<p>Format pemetaan ip-host:port-host:port-kontainer, pengikatan ke loopback 127.0.0.1 untuk akses lokal saja, dan bahaya binding 0.0.0.0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Binding ke 0.0.0.0 membuka port ke seluruh antarmuka jaringan termasuk internet publik jika firewall host tidak memblokir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batasi port layanan basis data dan cache hanya ke jaringan internal Docker atau ikat ke 127.0.0.1 saat debugging.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 8 port layanan yang sebelumnya terikat ke 0.0.0.0, tim membatasi 6 port internal ke jaringan privat sehingga permukaan paparan publik turun sebesar ((8 - 2) / 8) dikali 100 persen = 75 persen. Latihan: Hitung persentase pengurangan paparan port jika 12 port terbuka diringkas menjadi hanya 2 port HTTP/HTTPS melalui reverse proxy.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada eksposur port Docker; tidak membahas administrasi firewall perimeter jaringan korporasi.</p>
<h4>Keterkaitan</h4>
<p>Mendukung hardening keamanan Docker pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mempublikasikan port 5432 PostgreSQL atau 6379 Redis ke 0.0.0.0 pada server cloud publik.</p>
</details>

<details open>
<summary><h3>D. Segmentasi Jaringan Frontend dan Backend</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Memisahkan jaringan eksternal tempat reverse proxy berada dari jaringan internal tempat basis data berjalan untuk mencegah akses langsung.</p>
<h4>Poin bahasan</h4>
<p>Pola dua jaringan (public dan internal), penempatan API sebagai jembatan penghubung, serta atribut internal untuk memutus akses internet keluar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontainer pada jaringan berstatus internal tidak dapat menghubungi alamat IP publik di luar host.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tempatkan database dan cache hanya pada jaringan internal yang tidak dapat dijangkau langsung oleh reverse proxy publik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan pemisahan jaringan 2 lapis, apabila reverse proxy mengalami celah keamanan, penyerang tetap tidak memiliki jalur jaringan langsung ke 3 kontainer basis data internal (100 persen isolasi langsung). Latihan: Gambarkan jumlah tautan terisolasi jika 1 proxy terhubung ke jaringan luar, 2 API terhubung ke kedua jaringan, dan 4 database hanya di jaringan dalam.</p>
<h4>Batas Cakupan</h4>
<p>Membahas segmentasi logis jaringan Docker; tidak membahas desain VLAN perangkat keras switch.</p>
<h4>Keterkaitan</h4>
<p>Diperkuat oleh praktik keamanan host pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan seluruh layanan aplikasi, proxy, dan basis data ke dalam satu jaringan bridge tunggal.</p>
</details>

<details open>
<summary><h3>E. Perhitungan Subnet CIDR dan Pencegahan Konflik IP</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengatur rentang subnet IP khusus agar jaringan bridge Docker tidak bertabrakan dengan jaringan kantor atau VPN korporasi.</p>
<h4>Poin bahasan</h4>
<p>Notasi CIDR dasar (/24, /28), jumlah host IP tersedia, dan konfigurasi default-address-pools pada daemon Docker.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah IP total pada subnet /n = 2 pangkat (32 - n); jumlah IP usable kontainer adalah total dikurangi alamat jaringan dan gateway.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan rentang default-address-pools khusus yang berada di luar rentang subnet VPN perusahaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah subnet /24 menyediakan 256 alamat IP total (sekitar 253 usable untuk kontainer), sedangkan /26 menyediakan 64 alamat total (sekitar 61 usable). Menggunakan /26 memungkinkan 4 kali lebih banyak jaringan terpisah dalam blok yang sama. Latihan: Hitung jumlah alamat IP total dan kira-kira usable pada subnet jaringan Docker /25 dan /27.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada alokasi alamat IP untuk bridge Docker; tidak membahas routing dinamis OSPF atau BGP.</p>
<h4>Keterkaitan</h4>
<p>Relevan bagi lingkungan jaringan enterprise pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan Docker memilih subnet otomatis 172.18.0.0/16 hingga memutus akses SSH karyawan yang terhubung lewat VPN kantor.</p>
</details>

</details>

<details open>
<summary><h2>Bab 11: Penyimpanan Persisten: Volumes, Bind Mounts, dan tmpfs</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas strategi penyimpanan data agar informasi penting tetap utuh meski kontainer dihapus atau diperbarui.</p>

<details open>
<summary><h3>A. Perbandingan Named Volumes, Bind Mounts, dan tmpfs</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Memilih mekanisme penyimpanan data yang sesuai antara volume terkelola Docker, pemetaan direktori host, dan penyimpanan RAM sementara.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik ketahanan data, performa I/O, kemudahan backup, serta isolasi keamanan ketiga tipe mount.</p>
<h4>Definisi &amp; notasi</h4>
<p>Named volume dikelola langsung oleh Docker; bind mount bergantung pada jalur host; tmpfs hanya tersimpan di memori RAM.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan named volume untuk basis data produksi, bind mount untuk pengembangan lokal, dan tmpfs untuk data sementara sensitif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menulis data cache sementara 200 MB ke tmpfs RAM menghilangkan 100 persen operasi penulisan disk fisik selama kontainer aktif, sekaligus menghapus data otomatis saat kontainer berhenti. Latihan: Jika satu host menjalankan 6 kontainer masing-masing dengan tmpfs 150 MB, hitung total RAM maksimum yang dialokasikan khusus tmpfs.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tipe penyimpanan Docker lokal; tidak membahas PersistentVolume Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Mendasari strategi pencadangan volume pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan data produksi PostgreSQL atau MySQL di dalam lapisan writable kontainer tanpa volume terpisah.</p>
</details>

<details open>
<summary><h3>B. Manajemen Siklus Hidup dan Kapasitas Named Volumes</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Mengelola pembuatan, pemeriksaan, pembersihan volume yatim, dan estimasi pertumbuhan ruang penyimpanan host.</p>
<h4>Poin bahasan</h4>
<p>Lokasi penyimpanan volume di host Linux, inspeksi ukuran volume, dan bahaya perintah pembersihan massal tanpa seleksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total kebutuhan disk volume = Penjumlahan ukuran data aktif ditambah cadangan pertumbuhan dan indeks basis data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu sediakan margin ruang disk minimal 30 persen di atas total estimasi data produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu tumpukan memiliki volume database 12 GB, volume unggahan berkas 28 GB, dan volume cache persisten 4 GB; total data 44 GB sehingga ruang disk aman dengan margin 30 persen adalah 44 dikali 1,3 = 57,2 GB. Latihan: Hitung kebutuhan ruang disk dengan margin 25 persen untuk 3 volume masing-masing 15 GB, 35 GB, dan 10 GB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perencanaan kapasitas volume lokal; tidak membahas replikasi penyimpanan cloud EBS/EFS.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tata kelola disk host pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mencadangkan volume yang tidak terpasang saat menjalankan pembersihan disk otomatis.</p>
</details>

<details open>
<summary><h3>C. Strategi Pencadangan dan Pemulihan Volume Persisten</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menerapkan prosedur backup yang konsisten menggunakan kontainer bantu sementara tanpa mengganggu struktur sistem berkas host.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan backup mentah saat aplikasi aktif vs backup logis (dump database), kompresi arsip, dan uji pemulihan berkala.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target RPO menentukan frekuensi pencadangan volume wajib dijalankan setiap hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kontainer sementara dengan volume read-only untuk mengarsipkan isi named volume ke penyimpanan objek luar host.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika volume unggahan berukuran 18 GB terkompresi menjadi 10,8 GB (rasio 60 persen) dan dicadangkan harian selama 14 hari, total kapasitas arsip eksternal adalah 14 dikali 10,8 = 151,2 GB. Latihan: Hitung kapasitas arsip eksternal selama 30 hari jika volume 25 GB terkompresi menjadi 45 persen dari ukuran aslinya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada backup volume Docker; tidak membahas pemulihan bencana geografis penuh.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan operasional industri lokal pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin berkas data biner basis data secara langsung saat proses transaksi berat masih menulis tanpa dump konsisten.</p>
</details>

<details open>
<summary><h3>D. Izin Kepemilikan UID/GID pada Bind Mount</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menghindari galat permission denied saat kontainer pengguna non-root menulis ke direktori yang di-mount dari sistem host.</p>
<h4>Poin bahasan</h4>
<p>Penyesuaian UID dan GID antara proses kontainer dan folder host, risiko memakai chmod 777, serta pola inisialisasi izin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Proses di dalam kontainer hanya dapat menulis ke bind mount apabila UID/GID proses cocok dengan izin berkas di kernel host.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Samakan UID pengguna non-root di Dockerfile dengan pemilik direktori data di server host.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aplikasi di dalam kontainer berjalan sebagai UID 1001 dan folder host dimiliki UID 1000 tanpa izin grup bersama, tingkat kegagalan tulis menjadi 100 persen. Menyelaraskan kedua UID ke 1001 menuntaskan masalah tanpa melonggarkan izin ke publik. Latihan: Dari 12 direktori mount produksi, 9 sudah selaras UID/GID dan 3 belum; hitung persentase keselarasan izin saat ini.</p>
<h4>Batas Cakupan</h4>
<p>Membahas izin berkas pada Docker volume/bind mount; tidak membahas ACL POSIX tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi instruksi USER non-root pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mengatasi galat permission denied dengan menjalankan chmod 777 pada seluruh direktori data produksi.</p>
</details>

<details open>
<summary><h3>E. Mode Read-Only Mount dan Root Filesystem Terkunci</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Memperkecil risiko manipulasi berkas oleh penyerang dengan memasang volume konfigurasi dan sistem berkas akar dalam mode baca-saja.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan flag read-only pada bind mount konfigurasi, kombinasi read-only rootfs dengan tmpfs untuk direktori sementara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cakupan imutabilitas = (Jumlah kontainer produksi berjalan dengan rootfs read-only / Total kontainer produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang seluruh berkas konfigurasi sertifikat TLS dan aset statis dalam mode read-only.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20 layanan web stateless, 17 sudah berhasil berjalan dengan rootfs read-only dan tmpfs kecil; cakupan perlindungan mencapai (17 / 20) dikali 100 persen = 85 persen. Latihan: Hitung persentase cakupan bila 18 dari 24 layanan produksi telah dikunci dengan mode baca-saja.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penguncian tulis kontainer; tidak membahas sistem operasi immutable seperti Bottlerocket.</p>
<h4>Keterkaitan</h4>
<p>Bagian dari prinsip hardening keamanan pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kontainer web memiliki hak tulis penuh pada folder kode sumber aplikasinya saat berjalan di produksi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 12: Docker Overlay Networking dan Pengenalan Swarm Mode</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan cara kerja jaringan lintas host (overlay) dan orkestrasi ringan bawaan Docker Swarm sebagai pembanding sebelum Kubernetes di Buku 27.</p>

<details open>
<summary><h3>A. Teori Jaringan Overlay Multi-Host dan VXLAN</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memahami bagaimana paket data antar kontainer di server fisik berbeda dienkapsulasi menggunakan terowongan VXLAN.</p>
<h4>Poin bahasan</h4>
<p>Enkapsulasi frame L2 di atas paket UDP L3, peran port 4789/UDP, dan overhead ukuran MTU akibat header tambahan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Overhead header VXLAN = 50 byte per paket jaringan sehingga ukuran MTU dalam overlay disesuaikan lebih rendah (misalnya 1.450 byte).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan firewall antar node mengizinkan trafik port kontrol dan trafik UDP VXLAN terenkripsi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika payload jaringan standar 1.500 byte dikurangi overhead VXLAN 50 byte, ukuran payload efektif tanpa fragmentasi adalah 1.450 byte (efisiensi 96,7 persen). Latihan: Hitung efisiensi payload apabila jaringan fisik memakai jumbo frame MTU 9.000 byte dengan overhead enkapsulasi 50 byte.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme jaringan overlay Docker; tidak membahas protokol routing overlay BGP/Geneve Kubernetes.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi jaringan satu host pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membuka port UDP 4789 antar host sehingga kontainer tampak aktif tetapi tidak bisa saling terhubung lintas server.</p>
</details>

<details open>
<summary><h3>B. Konsep Klaster Docker Swarm (Manager dan Worker)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Mengenali pembagian peran node manager (konsensus Raft dan penjadwalan) dan worker (eksekusi tugas kontainer) pada Docker Swarm.</p>
<h4>Poin bahasan</h4>
<p>Aturan jumlah ganjil node manager untuk kuorum Raft, toleransi kegagalan node, dan pemisahan beban produksi dari node manager.</p>
<h4>Definisi &amp; notasi</h4>
<p>Toleransi kegagalan manager Raft = (N - 1) / 2 dengan N jumlah node manager ganjil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan 3 atau 5 node manager agar klaster tetap mencapai kuorum saat satu atau dua manager mengalami gangguan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster dengan 3 node manager menoleransi hilangnya 1 node manager tanpa kehilangan kuorum, sedangkan 5 node manager menoleransi hilangnya 2 node manager. Latihan: Tentukan jumlah minimum node manager yang dibutuhkan apabila kebijakan ketersediaan menuntut toleransi kegagalan 3 manager sekaligus.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengenalan Docker Swarm bawaan; tidak membahas orkestrasi penuh Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan konsep menuju Buku 27 (Kubernetes).</p>
<h4>Kesalahan umum</h4>
<p>Memasang 2 node manager dengan asumsi lebih tahan banting dibanding 1, padahal kegagalan 1 node langsung memutus kuorum.</p>
</details>

<details open>
<summary><h3>C. Layanan Swarm: Replicated vs Global dan Rolling Update</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Membedakan mode penyebaran layanan berbasis jumlah replika tetap dengan mode satu kontainer di setiap node klaster.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan mode replicated untuk API, mode global untuk agen pemantau, serta pengaturan update parallelism dan delay.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total waktu pembaruan Swarm = (Jumlah replika / parallelism) dikali jeda update delay.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur rollback otomatis pada layanan Swarm bila tugas baru gagal melewati healthcheck selama masa pemantauan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan memiliki 12 replika dengan update parallelism 3 dan delay 20 detik per gelombang; pembaruan tuntas dalam 4 gelombang dengan total jeda 60 detik (gelombang pertama tanpa tunggu awal). Latihan: Hitung jumlah gelombang dan total waktu jeda untuk 20 replika dengan parallelism 4 dan delay 15 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas layanan Swarm dasar; tidak membahas Deployment dan DaemonSet Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan pola rolling update yang dibahas pada Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur parallelism sama dengan seluruh jumlah replika sehingga semua instans mati bersamaan saat pembaruan.</p>
</details>

<details open>
<summary><h3>D. Enkripsi Trafik Overlay dan Rotasi Sertifikat Klaster</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Melindungi data antar kontainer lintas host dengan mengaktifkan enkripsi IPsec pada jaringan overlay serta menjaga rotasi sertifikat mTLS.</p>
<h4>Poin bahasan</h4>
<p>Opsi encrypted pada jaringan overlay, dampak ringan enkripsi CPU terhadap throughput, dan keamanan komunikasi Raft.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio jaringan terenkripsi = (Jumlah jaringan overlay beropsi encrypted / Total jaringan overlay produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan enkripsi IPsec pada jaringan overlay yang membawa data transaksi atau kredensial internal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 5 jaringan overlay produksi, 4 sudah mengaktifkan enkripsi IPsec sehingga cakupan perlindungan mencapai 80 persen. Latihan: Jika enkripsi IPsec menurunkan throughput puncak sebesar 8 persen dari 1.000 MB/detik, hitung throughput efektif yang tersisa.</p>
<h4>Batas Cakupan</h4>
<p>Membahas enkripsi jaringan overlay Docker; tidak membahas instalasi PKI eksternal.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola keamanan jaringan pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengirimkan lalu lintas basis data lintas pusat data pada jaringan overlay tanpa enkripsi IPsec.</p>
</details>

<details open>
<summary><h3>E. Perbandingan Kapan Cukup Compose, Swarm, atau Kubernetes</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menyusun kriteria objektif bagi tim teknis untuk memutuskan apakah beban kerja cukup dijalankan di Docker Compose, Swarm, atau perlu pindah ke Kubernetes.</p>
<h4>Poin bahasan</h4>
<p>Parameter kompleksitas: jumlah host, jumlah layanan mikro, kebutuhan autoscaling dinamis, dan kapasitas tim operasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip arsitektur proporsional: pilih orkestrator paling sederhana yang masih memenuhi target ketersediaan dan skala tim.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Compose untuk satu host/tim kecil, Swarm untuk klaster sederhana, dan Kubernetes (Buku 27) untuk skala besar multi-tim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim beranggotakan 3 insinyur yang mengelola 5 layanan pada 1 server dengan trafik stabil lebih efisien memakai Docker Compose (beban operasional sekitar 4 jam per bulan) dibanding mengelola klaster penuh (sekitar 40 jam per bulan, selisih 90 persen). Latihan: Hitung selisih jam operasional tahunan bila pendekatan sederhana memakan 6 jam per bulan dibanding klaster besar 32 jam per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kriteria pemilihan orkestrator; tidak membahas tutorial Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Buku 26 secara rapi dengan transisi ke Buku 27.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengadopsi orkestrator kompleks untuk dua kontainer sederhana sehingga waktu tim habis merawat infrastruktur.</p>
</details>

</details>

<details open>
<summary><h2>Bab 13: Optimasi Performa, Ukuran Image, dan Runtime Tuning</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teknik peningkatan kecepatan startup kontainer, efisiensi konsumsi memori, serta pemantauan performa dasar pada host Docker.</p>

<details open>
<summary><h3>A. Pengukuran Waktu Startup dan Cold Start Kontainer</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memecah waktu mulai kontainer menjadi tahap tarik image, alokasi filesystem, dan inisialisasi aplikasi untuk memotong latensi autoscaling.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan cold start (image belum ada di node) dan warm start (image sudah di cache lokal), serta peran ukuran image ramping.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total cold start = Waktu tarik image ditambah waktu ekstraksi lapisan ditambah waktu siap aplikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur setiap komponen startup agar upaya optimasi fokus pada tahap yang paling lambat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi memiliki waktu tarik 14 detik, ekstraksi 6 detik, dan startup aplikasi 3 detik (total 23 detik). Memangkas ukuran image hingga waktu tarik turun menjadi 3 detik dan ekstraksi 1,5 detik menurunkan total cold start menjadi 7,5 detik (hemat 67,4 persen). Latihan: Hitung persentase penghematan cold start bila waktu tarik turun dari 18 detik ke 4 detik, ekstraksi 7 detik ke 2 detik, dan startup aplikasi tetap 5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada performa startup kontainer Docker; tidak membahas optimasi waktu boot VM cloud.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan hasil optimasi multi-stage build pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menyalahkan kode aplikasi lambat saat sebenarnya 80 persen waktu autoscaling habis untuk menarik image berukuran 2 GB.</p>
</details>

<details open>
<summary><h3>B. Penyetelan Batas CPU (Shares, Quotas, dan CPUs)</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengatur alokasi daya komputasi secara adil agar satu layanan yang mengalami lonjakan trafik tidak melumpuhkan layanan lain di host yang sama.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan parameter cpus (batas keras inti) dan cpu-shares (bobot relatif saat rebutan), serta deteksi CPU throttling.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas aman inti = Penjumlahan alokasi cpus layanan kritis tidak boleh melebihi jumlah inti fisik host.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau persentase throttling dan naikkan batas cpus hanya pada layanan yang konsisten mendekati ambang batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Host 8 inti CPU menjalankan 4 kontainer berbatas 1,5 inti (total 6 inti); tersisa 2 inti (25 persen) sebagai ruang napas sistem operasi dan lonjakan singkat. Latihan: Hitung sisa ruang inti pada server 16 inti bila 5 kontainer diberi batas masing-masing 2,4 inti.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengaturan batas CPU Docker; tidak membahas penjadwalan thread kernel Linux.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pengaturan batas Compose pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan alokasi CPU terlalu kecil sehingga aplikasi mengalami throttling parah meski rata-rata CPU host tampak rendah.</p>
</details>

<details open>
<summary><h3>C. Pengelolaan Memori, OOM Killer, dan Swap</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Memahami perilaku kernel saat kontainer melampaui batas RAM sehingga risiko penghentian paksa (OOMKilled) dapat dicegah.</p>
<h4>Poin bahasan</h4>
<p>Peran memori lunak (reservation) dan batas keras (limit), pengaturan konsumsi heap runtime (misalnya JVM/Node), serta dampak swap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas heap aplikasi yang aman umumnya ditetapkan antara 70 hingga 75 persen dari batas memori kontainer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sisakan ruang 25 hingga 30 persen di dalam kontainer untuk overhead sistem runtime, thread stack, dan buffer jaringan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kontainer berbatas RAM 2.048 MB, batas heap aplikasi yang aman adalah 75 persen yaitu 1.536 MB, menyisakan 512 MB untuk overhead runtime. Latihan: Hitung batas heap aman (70 persen) dan sisa overhead untuk kontainer dengan batas RAM 4.096 MB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada stabilitas memori kontainer Docker; tidak membahas garbage collector bahasa pemrograman secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan penyebab kode keluar 137 dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur batas heap aplikasi sama persis 100 persen dengan batas memori kontainer sehingga langsung mati OOMKilled saat trafik naik.</p>
</details>

<details open>
<summary><h3>D. Pemantauan Metrik Kontainer Dasar (docker stats dan cAdvisor)</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Mengumpulkan statistik penggunaan CPU, RAM, I/O disk, dan jaringan tiap kontainer secara berkala untuk perencanaan kapasitas.</p>
<h4>Poin bahasan</h4>
<p>Pembacaan keluaran docker stats, pengenalan pengumpul metrik ringan seperti cAdvisor, dan identifikasi tren kebocoran memori.</p>
<h4>Definisi &amp; notasi</h4>
<p>Utilisasi memori persen = (Memori terpakai saat ini / Batas memori kontainer) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai kontainer yang utilisasi memorinya terus meningkat lurus tanpa kembali turun sebagai kandidat kebocoran memori.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kontainer berbatas 1.024 MB meningkat dari 320 MB menjadi 512 MB lalu 768 MB dalam 12 jam (kenaikan rata-rata sekitar 37,3 MB per jam); bila berlanjut, kontainer akan OOMKilled dalam kurang dari 7 jam. Latihan: Hitung sisa waktu hingga OOMKilled bagi kontainer berbatas 2.048 MB yang kini memakai 1.448 MB dengan laju kebocoran 50 MB per jam.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemantauan metrik dasar kontainer; tidak membahas konfigurasi dasbor Grafana tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan checklist kesiapan produksi pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa pemakaian CPU dan mengabaikan tren kenaikan memori hingga kontainer mati berulang kali pada malam hari.</p>
</details>

<details open>
<summary><h3>E. Manajemen Ruang Disk Build Cache dan Pembersihan Aman</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Merancang jadwal pemeliharaan ruang disk mesin host agar sisa lapisan build dan kontainer berhenti tidak memenuhi partisi sistem.</p>
<h4>Poin bahasan</h4>
<p>Inspeksi pemakaian disk per kategori (images, containers, volumes, build cache), pembersihan terarah berbasis usia (filter until).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengembalian ruang = Ruang disk sebelum pembersihan dikurangi ruang disk sesudah pembersihan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jadwalkan pembersihan otomatis hanya pada build cache dan image tanpa tag yang berumur lebih dari 14 hari.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mesin CI memiliki 48 GB build cache lama dan 12 GB image dangling; pembersihan dengan filter usia membebaskan 45 GB dari total 60 GB (pemulihan 75 persen kapasitas terpakai). Latihan: Hitung ruang disk yang dipulihkan apabila 70 persen dari 80 GB build cache lama berhasil dibersihkan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kebersihan disk daemon Docker; tidak membahas sistem berkas terdistribusi.</p>
<h4>Keterkaitan</h4>
<p>Mencegah kegagalan build pada runner CI/CD yang dibahas di Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan partisi disk akar Docker penuh sehingga layanan kontainer lain gagal menulis log dan berhenti.</p>
</details>

</details>

<details open>
<summary><h2>Bab 14: Keamanan Docker: Hardening Kontainer dan Daemon</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pertahanan berlapis pada Docker mulai dari pemangkasan Linux capabilities, profil seccomp, keamanan soket daemon, hingga rootless mode.</p>

<details open>
<summary><h3>A. Pemangkasan Linux Capabilities (cap_drop ALL)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Mengurangi hak istimewa kernel bawaan kontainer dengan membuang seluruh kapabilitas lalu menambahkan kembali hanya yang benar-benar dibutuhkan.</p>
<h4>Poin bahasan</h4>
<p>Prinsip hak istimewa minimal tingkat kernel, bahaya kapabilitas seperti NET_ADMIN atau SYS_ADMIN, dan larangan flag privileged.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan kapabilitas = ((Jumlah kapabilitas default - Jumlah kapabilitas diizinkan) / Jumlah kapabilitas default) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan konfigurasi pembuangan semua kapabilitas lalu uji aplikasi untuk menambahkan kembali hanya satu atau dua izin spesifik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Docker secara default mengaktifkan sekitar 14 kapabilitas; memangkas semuanya dan hanya menyisakan 1 kapabilitas mengikat port memangkas hak istimewa kernel sebesar ((14 - 1) / 14) dikali 100 persen = 92,9 persen. Latihan: Hitung persentase pengurangan kapabilitas bila dari 14 izin default hanya 2 kapabilitas yang dikembalikan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol kapabilitas Linux di Docker; tidak membahas pemrograman modul keamanan kernel.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perlindungan pengguna non-root dari Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kontainer produksi dengan flag privileged hanya untuk mempermudah akses perangkat atau jaringan.</p>
</details>

<details open>
<summary><h3>B. Profil Seccomp dan Mandatory Access Control (AppArmor/SELinux)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Membatasi jenis panggilan sistem (syscall) yang boleh dieksekusi kontainer untuk mencegah eksploitasi kernel Linux.</p>
<h4>Poin bahasan</h4>
<p>Profil seccomp default Docker yang memblokir puluhan syscall berbahaya, konsep profil kustom, serta peran AppArmor/SELinux.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase syscall terblokir dari profil default melindungi host dari mayoritas teknik pelarian kontainer (container escape).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertahankan profil seccomp default aktif dan hindari menonaktifkannya dengan opsi unconfined di lingkungan produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika dari 330 panggilan sistem Linux suatu profil khusus hanya mengizinkan 85 syscall yang dibutuhkan aplikasi, maka 245 syscall (74,2 persen) berhasil ditutup. Latihan: Hitung persentase syscall yang diblokir apabila profil khusus membatasi aplikasi menjadi hanya 60 syscall dari 300 total syscall.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep seccomp dan MAC bagi Docker; tidak membahas penulisan kebijakan SELinux lengkap dari nol.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat pertahanan berlapis pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memasang opsi seccomp unconfined pada deployment produksi hanya untuk melewati galat izin sementara.</p>
</details>

<details open>
<summary><h3>C. Pengamanan Docker Socket dan Bahaya Pemasangan di Kontainer</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Melindungi berkas /var/run/docker.sock agar tidak disalahgunakan karena akses penuh ke soket sama dengan hak root di mesin host.</p>
<h4>Poin bahasan</h4>
<p>Risiko mengekspos docker.sock ke kontainer aplikasi, penggunaan mode read-only pun belum memadai, serta alternatif socket proxy.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akses tulis ke soket Docker memberikan kendali penuh atas seluruh kontainer dan sistem berkas mesin host.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangan pernah memasang docker.sock ke dalam kontainer aplikasi web publik; gunakan socket proxy terbatas bila pemantauan perlu membaca metadata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit keamanan pada 15 kontainer menemukan 3 kontainer memasang docker.sock langsung; memindahkan ketiganya ke socket proxy baca-saja menurunkan paparan akses root penuh menjadi 0 kontainer (pengurangan 100 persen). Latihan: Hitung persentase kepatuhan keamanan bila 18 dari 20 kontainer tidak lagi memiliki akses langsung ke docker.sock.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keamanan akses API soket Docker; tidak membahas arsitektur firewall jaringan eksternal.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan keamanan agen CI/CD Jenkins di Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Memasang /var/run/docker.sock ke dalam kontainer dashboard atau reverse proxy dengan asumsi aman karena berjalan di jaringan internal.</p>
</details>

<details open>
<summary><h3>D. Docker Rootless Mode untuk Isolasi Tambahan</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menjalankan daemon Docker maupun seluruh kontainer di bawah akun pengguna biasa tanpa hak administrator guna membatasi dampak pembobolan.</p>
<h4>Poin bahasan</h4>
<p>Cara kerja pemetaan user namespace, batasan port di bawah 1024 pada mode rootless, dan pertimbangan performa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika penyerang berhasil keluar dari kontainer pada mode rootless, hak aksesnya di mesin host tetap terbatas sebagai pengguna non-root.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi rootless mode untuk host pengembangan bersama dan beban kerja yang membutuhkan isolasi ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada host pengujian bersama dengan 12 kontainer aktif, peralihan ke rootless mode menghilangkan 100 persen ketergantungan daemon pada UID 0. Latihan: Jika suatu organisasi memiliki 25 server runner dan 15 sudah memakai rootless mode, hitung persentase server yang telah dimigrasikan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas adopsi Docker Rootless Mode; tidak membahas teknologi virtualisasi mikro VM seperti Firecracker.</p>
<h4>Keterkaitan</h4>
<p>Menjadi opsi lanjutan keamanan pada studi kasus Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menolak menggunakan mode rootless hanya karena kebiasaan tanpa menguji kompatibilitas beban kerja aplikasi.</p>
</details>

<details open>
<summary><h3>E. Pengendalian Eskalasi Hak (no-new-privileges)</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mencegah proses anak di dalam kontainer memperoleh hak lebih tinggi melalui biner setuid atau setgid menggunakan opsi keamanan no-new-privileges.</p>
<h4>Poin bahasan</h4>
<p>Cara kerja bit setuid pada Linux, pengaktifan flag no-new-privileges di Compose dan CLI, serta dampaknya yang sangat rendah terhadap performa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan hardening flag = (Jumlah kontainer memakai no-new-privileges / Total kontainer aktif) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan opsi no-new-privileges secara baku dalam blok ekstensi keamanan Compose untuk seluruh layanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menambahkan flag ini pada 16 layanan produksi hanya memerlukan 16 baris konfigurasi (sekitar 5 menit kerja) namun menutup jalur eskalasi setuid pada seluruh 16 layanan (100 persen cakupan). Latihan: Hitung persentase cakupan jika 21 dari 25 layanan telah mengaktifkan opsi no-new-privileges.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada flag no-new-privileges di Docker; tidak membahas audit biner sistem operasi lengkap.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi checklist hardening Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengguna non-root sudah cukup aman meski masih terdapat biner setuid di dalam image.</p>
</details>

</details>

<details open>
<summary><h2>Bab 15: Konsistensi Lingkungan dari Lokal hingga Microservices</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan Docker untuk menghilangkan masalah berjalan di laptop saya serta mengelola tumpukan microservices yang terhubung rapi.</p>

<details open>
<summary><h3>A. Menghilangkan Masalah Works on My Machine</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menyatukan versi runtime, pustaka sistem, dan alat bantu pengembangan di dalam kontainer agar perilaku aplikasi identik dari laptop hingga produksi.</p>
<h4>Poin bahasan</h4>
<p>Dev-prod parity menurut metodologi Twelve-Factor, penyeragaman lingkungan antar sistem operasi pengembang, dan onboarding cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu onboarding pengembang = Durasi sejak klon repositori hingga seluruh layanan aplikasi berjalan sehat di mesin lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sediakan satu perintah Compose standar untuk menyalakan lingkungan pengembangan lengkap beserta data contoh awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setup lingkungan lokal manual memakan rata-rata 6 jam bagi pengembang baru; dengan Compose siap pakai waktu turun menjadi 20 menit (hemat 94,4 persen). Latihan: Hitung jam tim yang dihemat saat merekrut 8 pengembang baru jika waktu onboarding turun dari 5 jam menjadi 30 menit per orang.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada paritas lingkungan memakai Docker; tidak membahas manajemen paket IDE editor.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan prinsip build-once-deploy-many pada Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan versi runtime berbeda di laptop lokal dan Dockerfile produksi sehingga bug hanya muncul setelah rilis.</p>
</details>

<details open>
<summary><h3>B. Containerisasi Aplikasi Berbasis Microservices</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Membungkus setiap layanan mikro ke dalam image independen yang memiliki ukuran ramping, batas jelas, dan siklus rilis mandiri.</p>
<h4>Poin bahasan</h4>
<p>Satu layanan per kontainer (single concern), isolasi dependensi antar bahasa pemrograman, dan komunikasi via kontrak API.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kemandirian rilis tercapai apabila satu layanan mikro dapat dibangun ulang dan diperbarui tanpa menyentuh image layanan lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan proses web, worker antrean, dan penjadwal ke dalam kontainer terpisah agar penskalaan lebih presisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah platform memiliki 6 layanan mikro terpisah; saat layanan notifikasi mengalami lonjakan beban, hanya kontainer notifikasi yang ditambah dari 2 ke 6 instans tanpa menggandakan 5 layanan lain sehingga menghemat 55,6 persen total kapasitas komputasi dibanding skala monolit (16 instans vs 36 instans). Latihan: Hitung persentase penghematan sumber daya bila dari 8 layanan identik hanya 1 layanan yang diskalakan 4 kali lipat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengemasan microservices dengan Docker; tidak membahas teori Domain-Driven Design.</p>
<h4>Keterkaitan</h4>
<p>Dasar sebelum mendistribusikan layanan ke Kubernetes pada Buku 27.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk web server, worker, dan server database ke dalam satu kontainer raksasa memakai manajer proses.</p>
</details>

<details open>
<summary><h3>C. Penggunaan Reverse Proxy dan TLS Termination Lokal/Produksi</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menempatkan reverse proxy terkontainerisasi di depan beberapa layanan mikro untuk mengatur routing berbasis jalur/domain dan enkripsi HTTPS.</p>
<h4>Poin bahasan</h4>
<p>Peran proxy seperti Nginx atau Traefik, pemisahan port eksternal (80/443) dari port internal layanan, serta manajemen header proxy.</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik masuk tunggal mempermudah pencatatan trafik dan pembatasan laju permintaan secara terpusat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konfigurasikan reverse proxy sebagai satu-satunya kontainer yang mempublikasikan port ke jaringan luar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 9 layanan API internal, 0 layanan perlu memiliki sertifikat TLS sendiri karena terminasi HTTPS terpusat di 1 reverse proxy; upaya pembaruan sertifikat berkurang sebesar ((9 - 1) / 9) dikali 100 persen = 88,9 persen. Latihan: Hitung persentase pengurangan beban pemeliharaan sertifikat bila 12 layanan dirutekan lewat 1 reverse proxy terpusat.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola reverse proxy berbasis Docker; tidak membahas Ingress Controller Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi segmentasi jaringan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Membuka sembilan port acak berbeda di server produksi untuk masing-masing layanan mikro tanpa proxy tunggal.</p>
</details>

<details open>
<summary><h3>D. Pengelolaan Konfigurasi Lintas Lingkungan (Dev, Staging, Prod)</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menjamin image yang sama persis berjalan di seluruh lingkungan hanya dengan mengganti variabel konfigurasi eksternal dan secret.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan konfigurasi sensitif dan non-sensitif, validasi variabel wajib saat startup (fail fast), dan pelacakan perubahan konfigurasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aplikasi wajib menolak mulai jika terdapat variabel lingkungan kritis yang kosong atau tidak valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji digest image yang persis sama di lingkungan staging sebelum mempromosikannya ke produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu image aplikasi berlabel versi 1.4.2 dipromosikan melewati 3 lingkungan (dev, staging, prod) dengan hanya mengubah 6 parameter konfigurasi eksternal tanpa pernah dikompilasi ulang. Latihan: Hitung total kombinasi variabel yang perlu divalidasi jika 5 layanan masing-masing memiliki 7 parameter pada 3 lingkungan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyuntikan konfigurasi eksternal Docker; tidak membahas ConfigMap Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola artefak Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Membangun ulang image Docker terpisah untuk staging dan produksi hanya karena perbedaan alamat API.</p>
</details>

<details open>
<summary><h3>E. Penggunaan Dev Containers untuk Standardisasi Tim</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menyimpan konfigurasi lingkungan pengembangan lengkap beserta ekstensi editor dalam repositori sehingga seluruh tim memiliki alat kerja seragam.</p>
<h4>Poin bahasan</h4>
<p>Konsep berkas definisi dev container, keseragaman versi linter/formatter, dan pengurangan konflik perbedaan sistem operasi laptop.</p>
<h4>Definisi &amp; notasi</h4>
<p>Variabilitas alat pengembang turun mendekati nol saat seluruh anggota bekerja di dalam image dev container yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan konfigurasi dev container untuk proyek baru agar kontributor dapat langsung produktif tanpa instalasi manual panjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim berisi 10 pengembang dengan kombinasi sistem operasi berbeda berhasil memangkas tiket kendala lingkungan lokal dari 8 tiket per bulan menjadi 1 tiket per bulan (penurunan 87,5 persen). Latihan: Hitung persentase penurunan tiket kendala lingkungan bila turun dari 16 tiket menjadi 2 tiket per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada manfaat standardisasi dev container Docker; tidak membahas perbandingan fitur editor kode.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konsistensi alur kerja lokal di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan setiap pengembang memasang versi kompiler dan linter yang berbeda secara global di laptop masing-masing.</p>
</details>

</details>

<details open>
<summary><h2>Bab 16: Integrasi Docker dalam Pipeline CI/CD</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani praktik Docker dengan otomatisasi build, pemindaian, dan pengiriman artefak ke registry sebagaimana diperdalam di Buku 25.</p>

<details open>
<summary><h3>A. Otomatisasi Build dan Push Image di Pipeline CI</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menjalankan pembangunan image deterministik secara otomatis dari commit repositori lalu mendorongnya ke registry dengan tag yang konsisten.</p>
<h4>Poin bahasan</h4>
<p>Integrasi build Docker pada runner CI, login registry sementara, dan pencegahan push dari cabang fitur tak terverifikasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio rilis otomatis = (Jumlah image produksi dibangun oleh runner CI / Total image produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Larang keras pengunggahan image produksi langsung dari mesin lokal pengembang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 100 persen dari 45 image produksi bulanan dibangun otomatis lewat pipeline CI dengan rata-rata waktu 4 menit, waktu manual yang dihemat dibanding proses lokal 12 menit per rilis adalah 45 dikali 8 = 360 menit (6 jam). Latihan: Hitung jam yang dihemat dalam sebulan untuk 60 rilis jika waktu build manual 10 menit digantikan otomatis 3,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keterkaitan Docker dengan build CI; tidak membahas rincian sintaks Jenkins/GitHub Actions (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan alur kerja Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Membangun image di laptop pengembang dengan konfigurasi lokal tak tercatat lalu mendorongnya ke registry produksi.</p>
</details>

<details open>
<summary><h3>B. Pemanfaatan Remote Build Cache pada Runner Ephemeral</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mempertahankan kecepatan pembangunan image meski runner CI selalu dimulai dari mesin kosong dengan menyimpan lapisan cache di registry.</p>
<h4>Poin bahasan</h4>
<p>Ekspor dan impor cache lapisan lewat registry, perbedaan mode cache min dan max, serta penghematan durasi build CI.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu cache CI = Durasi build dingin dikurangi durasi build dengan remote cache hangat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan cache lapisan menggunakan tag terpisah dari tag image rilis agar tidak mencemari daftar versi produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada runner ephemeral, build dingin memakan 210 detik; dengan remote cache mode max, durasi turun menjadi 35 detik (hemat 175 detik atau 83,3 persen per job). Latihan: Hitung total menit CI yang dihemat dalam 50 job jika durasi build turun dari 180 detik menjadi 40 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas cache registry untuk BuildKit di CI; tidak membahas tata kelola runner (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Memperluas konsep BuildKit Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memakai remote cache pada runner sementara sehingga setiap commit mengunduh ulang seluruh paket dasar.</p>
</details>

<details open>
<summary><h3>C. Pemindaian dan Gerbang Kualitas Image Sebelum Push</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menjalankan pemeriksaan Dockerfile, kerentanan CVE, dan ukuran image sebelum artefak diizinkan masuk ke repositori produksi.</p>
<h4>Poin bahasan</h4>
<p>Ambang batas gagal (fail gate) untuk temuan Critical, pembatasan ukuran maksimum image, dan verifikasi pengguna non-root otomatis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio lolos gerbang = (Image memenuhi seluruh ambang kualitas / Total image diperiksa) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hentikan pipeline sebelum tahap promosi produksi apabila image melampaui batas ukuran atau memiliki CVE kritis ber-patch.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 30 kandidat rilis bulanan, gerbang otomatis menahan 3 image karena melebihi batas ukuran 250 MB atau memiliki CVE kritis (tingkat pencegahan dini 10 persen). Latihan: Hitung rasio lolos gerbang jika 44 dari 50 kandidat image lolos seluruh pemeriksaan kualitas.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada verifikasi kualitas image Docker; tidak membahas pengujian fungsional QA.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Docker Scout dari Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan pemindaian image sekadar laporan informasi tanpa menghentikan rilis bermasalah.</p>
</details>

<details open>
<summary><h3>D. Pengujian Kontainer Sementara Menggunakan Docker Compose di CI</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menyalakan tumpukan layanan lengkap beserta database tiruan secara sementara di runner CI untuk memastikan integrasi antarkontainer berjalan lancar.</p>
<h4>Poin bahasan</h4>
<p>Pemakaian proyek Compose unik per job untuk menghindari benturan port, pengumpulan log bila gagal, dan pembersihan otomatis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keterisolasian job paralel terjaga saat setiap eksekusi menggunakan nama proyek dan jaringan Compose berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu bersihkan kontainer dan volume sementara di tahap akhir pipeline baik saat berhasil maupun gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu job CI menyalakan 3 kontainer terisolasi selama 2,5 menit lalu membersihkannya; menjalankan 4 job paralel di satu host runner aman tanpa konflik port 5432 atau 6379. Latihan: Hitung total waktu eksekusi bila 6 layanan Compose uji dijalankan paralel berpasangan dalam 3 kelompok masing-masing berdurasi 3 menit dibanding berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas orkestrasi kontainer sementara di CI; tidak membahas desain kasus uji QA.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan Docker Compose dari Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai port host tetap pada runner bersama sehingga job paralel saling gagal karena port sudah digunakan.</p>
</details>

<details open>
<summary><h3>E. Promosi Image Antar Lingkungan Tanpa Rebuild</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Memindahkan digest image yang persis sama dari registry staging menuju produksi untuk menjamin paritas biner penuh.</p>
<h4>Poin bahasan</h4>
<p>Pola tag promosi atau salin digest langsung antar repositori registry, catatan audit promosi, dan verifikasi tanda tangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas biner identik dijamin jika nilai hash SHA-256 staging sama persis dengan produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan langkah re-tag atau promosi digest di pipeline tanpa memicu kompilasi ulang kode sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim mempromosikan 18 rilis per bulan tanpa rebuild ulang; dengan rata-rata waktu build 5 menit, penghematan bulanan adalah 90 menit sekaligus menghilangkan risiko perbedaan dependensi antar lingkungan. Latihan: Hitung menit yang dihemat per kuartal untuk 24 rilis bulanan dengan waktu kompilasi 6,5 menit per rilis.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip promosi digest image; tidak membahas mekanisme persetujuan rilis GitHub (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep digest Bab 2 dan Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan docker build terpisah di server staging dan server produksi.</p>
</details>

<details open>
<summary><h3>F. Otomasi Penandatanganan SBOM dan Digest Saat Rilis</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Menghasilkan artefak SBOM dan membubuhkan tanda tangan digital secara otomatis pada akhir tahap rilis image di pipeline.</p>
<h4>Poin bahasan</h4>
<p>Penyimpanan attestasi bersama manifest image, pelacakan asal build, dan kesiapan verifikasi sebelum deployment.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan attestasi = (Image rilis dengan SBOM dan tanda tangan lengkap / Total image rilis) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jadikan tahap pembuatan SBOM dan tanda tangan sebagai syarat wajib sebelum image ditandai siap produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 rilis terakhir, 25 di antaranya memuat manifest digest, SBOM CycloneDX, dan tanda tangan valid (kepatuhan attestasi 100 persen). Latihan: Jika 28 dari 32 rilis memiliki attestasi lengkap, hitung berapa rilis yang masih kurang dan persentase kepatuhan saat ini.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada integrasi attestasi Docker di pipeline; tidak membahas pengelolaan sertifikat CA perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan kontrol keamanan rantai pasok Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Membuat SBOM secara manual sekali setahun sehingga datanya selalu tertinggal dari image yang aktif di produksi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 17: Pemecahan Masalah (Troubleshooting) Kontainer Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan panduan diagnostik cepat untuk mengatasi masalah build, jaringan, penyimpanan, dan performa yang paling sering ditemui di produksi.</p>

<details open>
<summary><h3>A. Diagnosis Kontainer Langsung Berhenti (Exit 0, 1, 137)</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menentukan akar penyebab kontainer keluar mendadak berdasarkan kode keluar proses dan pembacaan log terakhir.</p>
<h4>Poin bahasan</h4>
<p>Interpretasi kode keluar 0 (selesai normal/proses latar belakang), 1 (galat aplikasi), 125/126/127 (galat perintah), dan 137 (SIGKILL/OOM).</p>
<h4>Definisi &amp; notasi</h4>
<p>Status OOMKilled bernilai benar pada inspect mengonfirmasi bahwa kernel mematikan kontainer akibat kehabisan RAM.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa status exit code, flag OOMKilled, dan 50 baris log terakhir sebelum menaikkan alokasi sumber daya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20 insiden kontainer berhenti bulan lalu, 11 disebabkan kode 137 (OOMKilled), 6 disebabkan kode 1 (konfigurasi hilang), dan 3 kode 0 (salah CMD); porsi masalah memori mencapai 55 persen. Latihan: Hitung persentase tiap penyebab bila dari 25 insiden terdapat 10 kode 137, 10 kode 1, dan 5 kode 127.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnostik status keluar Docker; tidak membahas debugging kode bahasa pemrograman tertentu.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan materi kode keluar Bab 3 dan memori Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan ulang kontainer terus-menerus tanpa memeriksa apakah exit code 137 dipicu kebocoran memori.</p>
</details>

<details open>
<summary><h3>B. Analisis Kegagalan Koneksi dan Resolusi DNS Jaringan</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Melacak mengapa dua kontainer tidak dapat saling berkomunikasi dengan memeriksa keanggotaan jaringan, DNS internal, dan port listener.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan galat connection refused (proses tidak mendengar di 0.0.0.0) dan timeout (jaringan terisolasi/firewall).</p>
<h4>Definisi &amp; notasi</h4>
<p>Aplikasi di dalam kontainer wajib mendengarkan pada antarmuka 0.0.0.0 agar dapat dijangkau lewat jaringan bridge Docker.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi kedua kontainer tergabung di user-defined bridge yang sama dan layanan target benar-benar aktif mendengarkan port.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 16 tiket kendala jaringan kontainer, 10 (62,5 persen) disebabkan aplikasi hanya mengikat ke 127.0.0.1 di dalam kontainer dan 6 (37,5 persen) akibat salah nama jaringan Compose. Latihan: Hitung persentase bila dari 24 kendala jaringan terdapat 15 kasus binding loopback lokal dan 9 kasus perbedaan subnet.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemecahan masalah konektivitas Docker; tidak membahas diagnostik routing BGP jaringan luas.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan pengetahuan bridge dan DNS Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghubungi 127.0.0.1 dari satu kontainer untuk mengakses layanan yang berjalan di kontainer berbeda.</p>
</details>

<details open>
<summary><h3>C. Mengatasi Build Lambat dan Pembengkakan Ukuran Image</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Mengidentifikasi baris Dockerfile yang menyebabkan cache terus batal atau menyisakan berkas raksasa pada lapisan akhir.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan riwayat lapisan, pendeteksian perubahan konteks build yang tidak perlu, dan pemisahan dependensi produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio efisiensi lapisan = Ukuran image akhir dibagi jumlah ukuran dependensi produksi nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan ukuran lapisan dari terbesar ke terkecil guna menentukan prioritas pemangkasan paling berdampak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu lapisan instalasi apt meninggalkan cache 280 MB dan satu salinan berkas aset mentah menambah 320 MB; menghapus keduanya memangkas image dari 850 MB menjadi 250 MB (hemat 70,6 persen). Latihan: Hitung persentase penghematan jika dua lapisan tak perlu berukuran 190 MB dan 140 MB dihapus dari image 660 MB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada audit performa dan ukuran Dockerfile; tidak membahas optimasi algoritma aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Merujuk pada praktik multi-stage build Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menambah ukuran disk runner CI terus-menerus tanpa memperbaiki Dockerfile yang membuang-buang cache.</p>
</details>

<details open>
<summary><h3>D. Penanganan Konflik Volume, Izin Berkas, dan Disk Penuh</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menyelesaikan galat no space left on device dan permission denied secara sistematis tanpa merusak data persisten produksi.</p>
<h4>Poin bahasan</h4>
<p>Pengecekan pemakaian ruang disk vs inode habis, perbaikan kepemilikan UID/GID terarah, serta pembersihan cache aman.</p>
<h4>Definisi &amp; notasi</h4>
<p>Disk dapat gagal menulis bukan hanya saat kapasitas byte penuh, tetapi juga ketika jumlah inode mencapai 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa ruang disk sekaligus jumlah inode sebelum menjalankan pembersihan terarah pada berkas log atau cache build lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah host berkapasitas 100 GB masih memiliki sisa 35 GB ruang kosong namun mengalami galat tulis karena jutaan berkas cache kecil menghabiskan 100 persen dari 6.500.000 inode. Latihan: Hitung persentase pemakaian inode jika 5.850.000 inode telah terpakai dari batas total 6.500.000 inode.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemulihan masalah penyimpanan lokal Docker; tidak membahas pemulihan perangkat keras RAID.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi volume dan izin Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus folder data internal /var/lib/docker secara manual tanpa menghentikan layanan atau membuat cadangan.</p>
</details>

<details open>
<summary><h3>E. Penggunaan Kontainer Ephemeral untuk Debugging Aman</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memeriksa kontainer produksi minimal (seperti distroless) yang tidak memiliki shell menggunakan kontainer diagnostik sementara.</p>
<h4>Poin bahasan</h4>
<p>Pola berbagi namespace jaringan atau proses untuk inspeksi sesaat tanpa mengubah image produksi yang ramping.</p>
<h4>Definisi &amp; notasi</h4>
<p>Image produksi tetap bebas alat debugging berbahaya namun tim operasi tetap dapat memeriksa konektivitas saat insiden.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matikan dan hapus kontainer bantu diagnostik segera setelah pengumpulan data insiden selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan kontainer diagnostik sementara, waktu investigasi jaringan di layanan distroless terpangkas dari 25 menit (rebuild image dengan curl) menjadi 2 menit (hemat 92 persen). Latihan: Hitung persentase penghematan waktu investigasi jika waktu rebuild darurat 20 menit digantikan lampiran kontainer debug selama 2,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas teknik inspeksi runtime aman; tidak membahas ephemeral container khusus Kubernetes API (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemilihan base image distroless pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Memasang kembali paket curl, ping, dan netcat secara permanen ke dalam seluruh image produksi demi kemudahan debugging.</p>
</details>

</details>

<details open>
<summary><h2>Bab 18: Studi Kasus Docker di Industri Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan penerapan nyata containerisasi Docker pada sektor e-commerce, perbankan, dan teknologi finansial di Indonesia dengan pertimbangan lokal.</p>

<details open>
<summary><h3>A. Containerisasi Platform E-Commerce Skala Trafik Musiman</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Merancang image ramping dan strategi registry regional untuk mendukung peluncuran cepat saat lonjakan kampanye belanja besar di Indonesia.</p>
<h4>Poin bahasan</h4>
<p>Pengurangan cold start untuk autoscaling, penggunaan image multi-arsitektur hemat biaya, serta pemisahan layanan transaksi dan katalog.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target startup node baru saat kampanye puncak harus berada di bawah 15 detik sejak pemicu autoscaling aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pre-pull image kritis ke node cadangan dan gunakan replika registry di wilayah Jakarta atau Singapura terdekat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat trafik melonjak 5 kali lipat, penurunan waktu tarik image dari 22 detik menjadi 4 detik pada 30 node baru memangkas total keterlambatan kapasitas dari 660 detik menjadi 120 detik (hemat 81,8 persen). Latihan: Hitung total waktu keterlambatan yang dihemat pada peluncuran 25 node baru bila waktu tarik turun dari 16 detik menjadi 3 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi Docker menghadapi lonjakan trafik e-commerce; tidak membahas orkestrasi penuh Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan teknik image ramping Bab 4 dan replika registry Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menunda optimasi ukuran image hingga menjelang hari puncak promo sehingga node baru gagal melayani lonjakan permintaan.</p>
</details>

<details open>
<summary><h3>B. Penerapan Docker di Lingkungan Perbankan dan Regulasi Lokal</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Memenuhi kebutuhan keamanan ketat, isolasi jaringan privat, dan pencatatan SBOM pada institusi keuangan berregulasi di Indonesia.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan private registry on-premise, larangan tarik langsung dari internet publik, penandatanganan image, dan mode non-root wajib.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan kontrol rilis = (Jumlah image memenuhi standar non-root, SBOM, dan registry privat / Total image) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan pemindaian CVE dan verifikasi tanda tangan di zona isolasi sebelum image boleh masuk ke jaringan inti perbankan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 32 layanan perbankan internal, 32 telah berjalan di registry privat dengan pengguna non-root dan SBOM lengkap (kepatuhan 100 persen), memangkas temuan audit tahunan dari 14 menjadi 0 temuan. Latihan: Hitung persentase penurunan temuan audit jika organisasi berhasil memangkas 18 temuan terkait kontainer menjadi 3 temuan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kontrol teknis keamanan Docker untuk kepatuhan industri; tidak memberikan nasihat hukum atau tafsir regulasi OJK/BI.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan kontrol Bab 6, Bab 7, dan Bab 14 secara terpadu.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan build di server inti perbankan dengan menarik base image publik langsung tanpa verifikasi dan cermin internal.</p>
</details>

<details open>
<summary><h3>C. Migrasi Aplikasi Monolit Legacy ke Kontainer Bertahap</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menyusun langkah realistis membungkus aplikasi monolit lama ke dalam kontainer tanpa harus menulis ulang seluruh kode sumber sekaligus.</p>
<h4>Poin bahasan</h4>
<p>Fase pengemasan awal (lift-and-shift), eksternalisasi konfigurasi dan log ke stdout, serta pemisahan bertahap komponen worker.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase layanan termigrasi = (Jumlah komponen berjalan di kontainer / Total komponen aplikasi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari komponen tanpa state seperti portal web dan layanan API sebelum memindahkan layanan pemroses berkas lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim memigrasikan 1 monolit menjadi 1 kontainer inti dan 3 layanan satelit dalam 8 minggu; waktu deploy turun dari 90 menit manual menjadi 8 menit otomatis (hemat 91,1 persen). Latihan: Hitung persentase penghematan waktu deploy bila proses lama 120 menit berhasil ditekan menjadi 15 menit setelah kontainerisasi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas strategi migrasi ke Docker; tidak membahas perombakan total arsitektur kode bisnis.</p>
<h4>Keterkaitan</h4>
<p>Mempersiapkan fondasi menuju microservices pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memecah monolit menjadi 20 microservices sekaligus pada fase pertama hingga proyek terhenti di tengah jalan.</p>
</details>

<details open>
<summary><h3>D. Analisis Penghematan Biaya Infrastruktur Lokal dan Cloud</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Menghitung manfaat finansial konsolidasi beban kerja VM menjadi kontainer Docker padat pada penyedia cloud maupun pusat data lokal.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan jumlah VM dibutuhkan, efisiensi penggunaan RAM/CPU rata-rata, dan biaya penyimpanan registry bulanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan tahunan = (Biaya infrastruktur pra-Docker - Biaya infrastruktur pasca-Docker) dikali 12 bulan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perhitungkan pula biaya pemeliharaan registry dan pelatihan tim saat menghitung proyeksi ROI tahun pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konsolidasi 18 VM kecil (total Rp27.000.000 per bulan) menjadi 5 VM padat menjalankan kontainer Docker (total Rp11.500.000 per bulan) menghemat Rp15.500.000 per bulan atau Rp186.000.000 per tahun (57,4 persen). Latihan: Hitung penghematan tahunan jika 12 VM bertarif Rp1.800.000 per bulan dikonsolidasikan menjadi 4 host bertarif Rp2.400.000 per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kalkulasi efisiensi infrastruktur kontainer; tidak membahas akuntansi perpajakan perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan perbandingan VM vs kontainer dari Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung penghematan hanya dari harga sewa VM tanpa memasukkan biaya ruang disk registry dan transfer jaringan.</p>
</details>

<details open>
<summary><h3>E. Pengembangan Kapabilitas Tim DevOps untuk Industri Nasional</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Merancang pola berbagi pengetahuan internal agar pengembang dan tim operasi memiliki standar penulisan serta pengamanan Docker yang seragam.</p>
<h4>Poin bahasan</h4>
<p>Penyusunan panduan internal (golden Dockerfile), sesi tinjauan sejawat, dan otomatisasi pemeriksaan standar di pipeline.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat adopsi standar = (Jumlah repositori memakai golden template / Total repositori aktif) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sediakan template Dockerfile teruji untuk tiap bahasa pemrograman utama perusahaan agar tim baru tidak memulai dari nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan golden Dockerfile untuk 3 bahasa utama, 24 dari 30 repositori tim langsung lulus audit keamanan pada percobaan pertama (adopsi 80 persen) dan waktu review turun dari 45 menit menjadi 12 menit. Latihan: Hitung persentase penghematan waktu review jika 20 tinjauan bulanan turun dari 40 menit menjadi 10 menit per repositori.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standardisasi praktik Docker di tim teknik; tidak membahas kurikulum pendidikan formal.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penghubung ke daftar periksa final pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan setiap pengembang menulis pola Dockerfile sendiri-sendiri tanpa standar keamanan bersama.</p>
</details>

</details>

<details open>
<summary><h2>Bab 19: Checklist Final, Batas Cakupan, dan Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memuat daftar periksa kesiapan produksi image dan host Docker, penegasan batas cakupan terhadap Buku 27 (Kubernetes), serta daftar pustaka resmi.</p>

<details open>
<summary><h3>A. Checklist Kesiapan Dockerfile, Image, dan Build</h3></summary>
<p><em>Rujukan utama: (Docker Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Docker Docs, 2026). Memverifikasi seluruh standar penulisan Dockerfile dan kualitas image sebelum digunakan di lingkungan staging maupun produksi.</p>
<h4>Poin bahasan</h4>
<p>Multi-stage build, base image resmi terkunci, berkas .dockerignore, pengguna non-root, exec form, label metadata, dan pemeriksaan build checks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor kesiapan image = (Jumlah butir checklist lulus / Total butir wajib) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan setiap image produksi baru melewati seluruh daftar periksa kritis tanpa pengecualian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 16 butir pemeriksaan Dockerfile, sebuah layanan memenuhi 15 butir (93,75 persen) dan hanya perlu menambahkan berkas .dockerignore sebelum promosi. Latihan: Hitung skor kesiapan persentase apabila 19 dari 20 butir daftar periksa image telah terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standar image Docker; tidak membahas manifest Pod atau Service Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar Bab 2, Bab 4, Bab 5, dan Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan verifikasi pengguna non-root dan berkas .dockerignore karena terburu-buru merilis fitur.</p>
</details>

<details open>
<summary><h3>B. Checklist Runtime, Jaringan, Volume, dan Keamanan Host</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Memastikan setiap kontainer yang beroperasi pada host produksi memiliki batas sumber daya, rotasi log, isolasi jaringan, dan cadangan volume.</p>
<h4>Poin bahasan</h4>
<p>Batas RAM/CPU, rotasi log json-file, healthcheck aktif, port tertutup untuk DB, volume ter-backup, cap_drop ALL, dan no-new-privileges.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kesiapan operasional = (Jumlah kontainer produksi lolos audit runtime / Total kontainer aktif) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan audit runtime host setiap kuartal untuk memastikan tidak ada penyimpangan konfigurasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20 kontainer produksi aktif, 18 sudah memasang rotasi log, batas memori, dan pemangkasan kapabilitas (kesiapan 90 persen). Latihan: Berapa kontainer lagi yang perlu dilengkapi jika kebijakan menuntut 100 persen kepatuhan untuk 28 kontainer aktif?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kesiapan operasional Docker satu host; tidak membahas keamanan klaster Kubernetes (Buku 27).</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar Bab 3, Bab 9, Bab 10, Bab 11, dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kontainer produksi tanpa rotasi log dan tanpa batas memori di server bersama.</p>
</details>

<details open>
<summary><h3>C. Panduan Transisi dari Docker menuju Orkestrasi Kubernetes</h3></summary>
<p><em>Rujukan utama: (Mouat, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Mouat, 2016). Menyiapkan tim dan arsitektur aplikasi kontainer agar mulus ketika skala organisasi menuntut perpindahan ke Kubernetes di Buku 27.</p>
<h4>Poin bahasan</h4>
<p>Checklist kesiapan migrasi: aplikasi stateless, konfigurasi eksternal, log ke stdout, graceful shutdown SIGTERM, dan image multi-arsitektur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase kesiapan migrasi = (Jumlah layanan memenuhi syarat cloud-native / Total layanan) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan aplikasi sudah mematuhi praktik penghentian rapi dan logging terstruktur sebelum dipindahkan ke klaster orkestrasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 14 layanan mikro, 12 sudah stateless dan mengirim log ke stdout sehingga kesiapan migrasi ke Kubernetes mencapai (12 / 14) dikali 100 persen = 85,7 persen. Latihan: Hitung persentase kesiapan migrasi jika 15 dari 18 layanan sudah memenuhi seluruh prasyarat kontainer modern.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prasyarat Docker sebelum masuk ke Kubernetes; tidak membahas tutorial objek Kubernetes.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Buku 26 langsung menuju Buku 27 (Kubernetes).</p>
<h4>Kesalahan umum</h4>
<p>Memigrasikan aplikasi yang masih menyimpan data lokal di kontainer langsung ke Kubernetes tanpa merancang penyimpanan persisten.</p>
</details>

<details open>
<summary><h3>D. Penegasan Batas Cakupan terhadap Buku 27 (Kubernetes)</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menegaskan pemisahan lingkup antara seri Docker ini dengan seri orkestrasi Kubernetes agar tidak terjadi tumpang tindih bahasan.</p>
<h4>Poin bahasan</h4>
<p>Daftar topik resmi dalam cakupan (Docker Engine, image, kontainer, Dockerfile, BuildKit, Hub/ECR, Compose, networking, volume, hardening) dan yang dikecualikan (Kubernetes).</p>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh pembahasan orkestrasi skala besar seperti Pod, Service, Deployment, Ingress, ConfigMap, Secret, HPA, dan Helm berada khusus pada Buku 27.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arahkan pembaca ke Buku 27 setelah memahami fondasi image, kontainer, dan Compose pada Buku 26.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari total 19 bab dan 97 subbab di buku ini, seluruh 97 subbab (100 persen) berfokus pada ekosistem Docker tanpa menyalin bab orkestrasi Kubernetes. Latihan: Kelompokkan daftar topik infrastruktur Anda untuk menentukan bagian mana yang masuk cakupan Buku 26 dan mana yang berlanjut ke Buku 27.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan batas cakupan resmi Blueprint Buku 26 sesuai katalog.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian pasangan Buku 25 (CI/CD), Buku 26 (Docker), dan Buku 27 (Kubernetes).</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan pembahasan panjang tentang manifes Pod YAML atau chart Helm ke dalam buku dasar Docker.</p>
</details>

<details open>
<summary><h3>E. Daftar Pustaka Resmi dan Pemetaan Rujukan</h3></summary>
<p><em>Rujukan utama: (Poulton, 2025)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Poulton, 2025). Merangkum seluruh buku teks dan dokumentasi resmi terverifikasi yang menjadi landasan pada 19 bab dan 97 subbab Blueprint Buku 26.</p>
<h4>Poin bahasan</h4>
<p>Daftar lima rujukan primer beserta ISBN dan URL resmi yang digunakan konsisten pada setiap subbab.</p>
<h4>Definisi &amp; notasi</h4>
<p>Format sitasi dalam teks memakai nama belakang penulis dan tahun terbit yang cocok 1-ke-1 dengan daftar pustaka akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan daftar pustaka terverifikasi berikut sebagai acuan penyusunan naskah buku tanpa menambah sumber fiktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Blueprint Buku 26 memuat tepat 19 bab dan 97 subbab yang didukung 5 rujukan primer resmi (rata-rata 5,11 subbab per bab). Latihan: Verifikasi bahwa setiap sumber yang tertulis di blok Tujuan seluruh 97 subbab muncul secara akurat pada bagian Daftar Pustaka.</p>
<h4>Batas Cakupan</h4>
<p>Membahas indeks referensi resmi Blueprint Buku 26; tidak menambahkan referensi yang belum diverifikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup resmi dokumen Blueprint Buku 26 sebelum masuk ke tahap produksi.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan tautan artikel acak atau nomor ISBN fiktif pada daftar pustaka buku teknis.</p>
</details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Docker Docs. (2026). Docker Reference Documentation. https://docs.docker.com/reference/.</li>
<li>Humble, J., &amp; Farley, D. (2010). Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation. Addison-Wesley. ISBN 978-0-321-60191-9.</li>
<li>Kim, G., Humble, J., Debois, P., &amp; Willis, J. (2016). The DevOps Handbook. IT Revolution Press. ISBN 978-1-942788-00-3.</li>
<li>Mouat, A. (2016). Using Docker: Developing and Deploying Software with Containers. O'Reilly Media. ISBN 978-1-4919-1576-9.</li>
<li>Poulton, N. (2025). Docker Deep Dive (5th ed.). Packt Publishing. ISBN 978-1-80602-403-2.</li>
</ul>
