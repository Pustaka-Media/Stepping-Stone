<h1>Blueprint Buku 27 — Kubernetes: Pod, Service, dan Deployment</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Kubernetes (pod, service, deployment, ingress, ConfigMap, Secret; scaling; Helm; monitoring); aplikasi (orkestrasi container, microservices); aplikasi di industri. TIDAK membahas Docker dasar (dibahas di Buku 26).</p>

<details open>
<summary><h2>Bab 1: Fondasi dan Arsitektur Klaster Kubernetes</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menguraikan alasan orkestrasi kontainer dibutuhkan, pemisahan control plane dan worker node, serta model objek deklaratif Kubernetes.</p>

<details open>
<summary><h3>A. Mengapa Orkestrasi Kontainer? Transisi dari Host Tunggal</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menjelaskan nilai imutabilitas, pemulihan mandiri, dan penjadwalan otomatis Kubernetes dibandingkan pengelolaan kontainer pada satu host.</p>
<h4>Poin bahasan</h4>
<p>Keterbatasan Docker satu host saat node mati, peran orkestrator dalam penempatan beban kerja, dan manfaat pemisahan tim aplikasi dari infrastruktur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Self-healing adalah kemampuan klaster menjaga jumlah replika tetap sama dengan kondisi yang diinginkan meski node mengalami gangguan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Toleransi node mati = Jumlah kapasitas replika sisa dibanding beban puncak minimum layanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster dengan 4 worker node menjalankan 12 replika API merata (3 per node); jika 1 node mati, 3 replika segera dijadwalkan ulang ke 3 node sisa sehingga kapasitas kembali 100 persen tanpa intervensi manual. Latihan: Hitung jumlah replika rata-rata per node sisa bila 20 replika pada 5 node kehilangan 1 node.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada nilai tambah Kubernetes; tidak membahas Docker dasar atau penulisan Dockerfile (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Melatarbelakangi arsitektur control plane pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Kubernetes untuk satu situs statis kecil sehingga biaya dan kompleksitas operasional jauh melebihi manfaatnya.</p>
</details>

<details open>
<summary><h3>B. Arsitektur Control Plane: API Server, etcd, Scheduler, Controller</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Memetakan tanggung jawab setiap komponen pengendali utama klaster serta alur komunikasi terpusat melalui kube-apiserver.</p>
<h4>Poin bahasan</h4>
<p>Peran kube-apiserver sebagai gerbang tunggal, etcd sebagai penyimpanan state berbasis Raft, kube-scheduler sebagai penempat Pod, dan controller manager.</p>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh komponen control plane maupun node hanya berkomunikasi dengan state klaster melalui API Server.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuorum etcd memerlukan minimal (N / 2) + 1 node sehat dengan N berjumlah ganjil (3 atau 5).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada klaster produksi dengan 3 node control plane, etcd tetap konsisten meski 1 node terputus. Pada 5 node, klaster menoleransi kehilangan 2 node bersamaan. Latihan: Hitung jumlah maksimum node etcd yang boleh gagal tanpa kehilangan kuorum pada klaster 7 node.</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur logis control plane; tidak membahas kompilasi kode sumber Kubernetes.</p>
<h4>Keterkaitan</h4>
<p>Dasar pengelolaan HA dan pencadangan etcd pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan konfigurasi langsung pada node worker alih-alih lewat API Server yang tercatat di etcd.</p>
</details>

<details open>
<summary><h3>C. Arsitektur Worker Node: kubelet, kube-proxy, Container Runtime</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Memahami tugas agen di tiap node pekerja untuk menjalankan kontainer, memantau kesehatan Pod, dan meneruskan trafik layanan.</p>
<h4>Poin bahasan</h4>
<p>Fungsi kubelet mendaftarkan node dan menjaga Pod, peran kube-proxy mengatur aturan jaringan Service, serta runtime patuh CRI (containerd).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas allocatable node = Kapasitas total node dikurangi cadangan CPU/RAM untuk OS dan kubelet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perhitungkan ruang cadangan OS saat merencanakan jumlah Pod maksimum pada setiap worker node.</p>
<h4>Contoh &amp; latihan</h4>
<p>Worker node memiliki 16 GB RAM total dengan cadangan OS dan daemon sistem 2 GB; kapasitas allocatable adalah 14 GB sehingga dapat menampung 7 Pod berukuran 2 GB masing-masing. Latihan: Hitung jumlah Pod berukuran 1,5 GB yang muat pada node 32 GB bila cadangan sistem 3,5 GB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada komponen worker node; tidak membahas instalasi driver hardware server fisik.</p>
<h4>Keterkaitan</h4>
<p>Menopang penjadwalan Pod dan request/limit pada Bab 2 dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan 100 persen RAM fisik node untuk beban kerja Pod hingga kubelet mati akibat tekanan memori.</p>
</details>

<details open>
<summary><h3>D. Model Deklaratif dan Loop Rekonsiliasi (Reconciliation Loop)</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menerapkan pola pengelolaan sistem di mana pengguna menyatakan kondisi akhir (desired state) lalu controller menyamakan kondisi aktual secara terus-menerus.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan perintah imperatif vs manifes deklaratif YAML, siklus observe-diff-act, dan ketahanan terhadap gangguan sementara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selisih state (drift) = Kondisi yang diinginkan (spec) dikurangi kondisi aktual klaster (status).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan seluruh manifes deklaratif di repositori Git agar setiap perubahan terlacak dan mudah dikembalikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika spec Deployment meminta 6 replika tetapi status aktual turun menjadi 4 akibat 2 Pod crash, controller mendeteksi selisih 2 dan segera membuat 2 Pod pengganti. Latihan: Berapa Pod baru atau dihapus yang akan direkonsiliasi jika spec berubah dari 8 menjadi 5 lalu 2 Pod mendadak gagal?</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip rekonsiliasi Kubernetes; tidak membahas alat GitOps pihak ketiga secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada ReplicaSet dan Deployment di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan perubahan darurat langsung secara imperatif di klaster tanpa menyinkronkan berkas manifes Git.</p>
</details>

<details open>
<summary><h3>E. Pengelolaan Konteks, Namespaces, dan Perintah kubectl Dasar</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Mengorganisasi objek klaster menggunakan namespace terpisah serta berpindah aman antar klaster pengembangan dan produksi.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan kubeconfig, konteks klaster, pemisahan namespace dev/staging/prod, dan pencegahan salah target perintah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Objek terikat namespace (Pod, Service, Deployment) terisolasi secara logis dari namespace lain; objek klaster (Node, Namespace) bersifat global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biasakan memeriksa konteks aktif dan selalu cantumkan flag namespace secara eksplisit pada perintah modifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster tunggal dibagi menjadi 4 namespace tim dengan masing-masing 15 Pod; total 60 Pod terisolasi namanya sehingga dua tim dapat sama-sama memiliki layanan bernama web-api tanpa bentrok. Latihan: Hitung total objek layanan yang dapat memiliki nama seragam pada 6 namespace terpisah dengan 12 layanan per namespace.</p>
<h4>Batas Cakupan</h4>
<p>Membahas organisasi namespace dan kubectl dasar; tidak membahas pembuatan klaster cloud spesifik.</p>
<h4>Keterkaitan</h4>
<p>Mendasari RBAC dan ResourceQuota per namespace pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan seluruh aplikasi produksi dan eksperimen di dalam namespace default tanpa batas pemisahan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 2: Pod: Unit Eksekusi Terkecil dan Siklus Hidupnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur Pod sebagai pembungkus kontainer bersama jaringan/volume, pola multi-kontainer, serta probe kesehatan.</p>

<details open>
<summary><h3>A. Anatomi Pod dan Pembagian Namespace Bersama</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memahami mengapa Kubernetes menjadwalkan Pod alih-alih kontainer tunggal serta bagaimana beberapa kontainer di satu Pod berbagi IP dan volume.</p>
<h4>Poin bahasan</h4>
<p>Berbagi alamat IP localhost antar kontainer dalam satu Pod, volume ephemeral bersama, dan struktur apiVersion/kind/metadata/spec.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap Pod mendapatkan satu alamat IP unik di jaringan klaster selama masa hidupnya (bersifat sementara).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Letakkan hanya kontainer yang wajib hidup, mati, dan diskalakan bersama ke dalam satu Pod.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu Pod memiliki 1 kontainer utama (256 MB RAM) dan 1 sidecar log (64 MB RAM); total permintaan memori Pod adalah 320 MB. Untuk 10 replika, total RAM terpakai adalah 3,2 GB. Latihan: Hitung total kebutuhan RAM untuk 8 replika Pod yang memuat kontainer utama 512 MB dan sidecar 128 MB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada anatomi objek Pod; tidak membahas manajemen image Docker (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk Deployment pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan basis data dan server web ke dalam satu Pod sehingga keduanya tidak bisa diskalakan terpisah.</p>
</details>

<details open>
<summary><h3>B. Siklus Hidup Pod dan Fase Status</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menafsirkan fase hidup Pod (Pending, Running, Succeeded, Failed, Unknown) serta alasan jeda seperti CrashLoopBackOff atau ImagePullBackOff.</p>
<h4>Poin bahasan</h4>
<p>Transisi fase mulai dari penjadwalan hingga terminasi, perbedaan status phase Pod dan status container ready.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pod dapat berstatus Running meski aplikasi di dalamnya belum siap menerima trafik hingga seluruh readiness probe lulus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bagian Events pada deskripsi Pod ketika fase tertahan pada Pending atau ImagePullBackOff.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 Pod yang mengalami gangguan mingguan, 10 tertahan di Pending (kurang CPU/RAM node), 9 di CrashLoopBackOff, dan 6 di ImagePullBackOff; porsi kekurangan kapasitas node mencapai 40 persen. Latihan: Hitung persentase tiap masalah jika dari 40 gangguan terdapat 18 CrashLoopBackOff, 12 Pending, dan 10 ImagePullBackOff.</p>
<h4>Batas Cakupan</h4>
<p>Membahas fase hidup Pod Kubernetes; tidak membahas debugging kode internal aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Mendukung panduan troubleshooting pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengira status Running berarti seluruh permintaan pengguna otomatis sudah dapat dilayani tanpa memeriksa kolom Ready.</p>
</details>

<details open>
<summary><h3>C. Pola Multi-Kontainer: Sidecar, Init Container, dan Ambassador</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memanfaatkan pola kolaborasi kontainer untuk tugas persiapan startup, pengumpulan log, dan enkripsi trafik tanpa mengubah kode inti.</p>
<h4>Poin bahasan</h4>
<p>Init container berjalan berurutan hingga selesai sebelum kontainer utama mulai; sidecar berjalan sejajar sepanjang hidup Pod.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu startup Pod = Jumlah durasi seluruh init container berurutan ditambah durasi mulai kontainer utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan init container untuk menunggu kesiapan dependensi eksternal atau mengambil konfigurasi awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pod memiliki 2 init container (8 detik dan 12 detik) serta 1 kontainer utama (6 detik); total waktu inisialisasi hingga utama berjalan adalah 26 detik. Latihan: Hitung total waktu startup Pod jika terdapat 3 init container berdurasi 5, 7, dan 9 detik serta kontainer utama 10 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola desain multi-kontainer Pod; tidak membahas service mesh penuh secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Mendukung injeksi konfigurasi dan sertifikat pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan tugas sekali jalan yang seharusnya init container ke dalam kontainer utama sehingga menghambat penskalaan.</p>
</details>

<details open>
<summary><h3>D. Health Probes: Liveness, Readiness, dan Startup Probe</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Merancang pemeriksaan kesehatan berlapis agar klaster dapat memisahkan Pod yang sedang booting, macet total, atau sementara sibuk.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan tindakan saat gagal: liveness me-restart kontainer, readiness mencabut Pod dari endpoint Service, startup menunda kedua probe lain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas waktu toleransi gagal = initialDelaySeconds ditambah (periodSeconds dikali failureThreshold).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan startup probe untuk aplikasi yang lambat booting agar tidak berulang kali terbunuh liveness probe.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aplikasi butuh 40 detik booting; dengan startup probe periodSeconds 5 dan failureThreshold 12, batas aman booting adalah 60 detik (margin 20 detik). Latihan: Hitung batas waktu aman booting bila startup probe memakai periodSeconds 10 dan failureThreshold 9.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konfigurasi probe Kubernetes; tidak membahas healthcheck Docker Compose (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Mencegah downtime trafik saat Deployment rolling update di Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa koneksi database eksternal di dalam liveness probe sehingga gangguan database sesaat memicu badai restart semua Pod API.</p>
</details>

<details open>
<summary><h3>E. Penghentian Rapi (SIGTERM, preStop Hook, Grace Period)</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menghilangkan error koneksi putus (502/504) saat Pod diganti atau diskalakan turun dengan menyelaraskan preStop hook dan pencabutan endpoint.</p>
<h4>Poin bahasan</h4>
<p>Alur paralel penghapusan Pod: kube-proxy mencabut IP sambil kubelet mengirim SIGTERM; peran terminationGracePeriodSeconds (bawaan 30 detik).</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas total penghentian = Durasi preStop hook ditambah waktu selesai permintaan aktif tidak boleh melampaui terminationGracePeriodSeconds.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan jeda singkat pada preStop hook agar pembaruan aturan trafik proxy selesai sebelum aplikasi berhenti mendengar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan preStop sleep 5 detik dan waktu kuras transaksi maksimum 18 detik, total kebutuhan waktu berhenti rapi adalah 23 detik sehingga pengaturan grace period 30 detik menyisakan margin 7 detik. Latihan: Tentukan margin aman jika grace period 45 detik, preStop 8 detik, dan waktu selesai transaksi 27 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada terminasi Pod Kubernetes; tidak membahas Graceful Shutdown Docker dasar (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Krusial untuk zero-downtime deployment pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel terminationGracePeriodSeconds menjadi 1 detik untuk mempercepat deploy hingga memotong transaksi pengguna.</p>
</details>

</details>

<details open>
<summary><h2>Bab 3: Labels, Annotations, Selectors, dan Organisasi Objek</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sistem metadata Kubernetes untuk mengelompokkan, memilih target layanan, dan menyimpan informasi operasional yang mudah diaudit.</p>

<details open>
<summary><h3>A. Konsep Labels dan Label Selectors</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyusun pasangan kunci-nilai terstruktur untuk mengidentifikasi versi, lingkungan, dan peran layanan agar objek saling terhubung dinamis.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan selector equality-based dan set-based, konvensi penamaan label standar, serta ikatan erat antara Service dan Pod.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selector beroperasi dengan logika AND antar syarat sehingga seluruh pasangan label wajib cocok agar Pod terpilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan label konsisten seperti app, tier, env, dan version pada seluruh template Pod.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 24 Pod di klaster, 16 berlabel app=payment dan 10 di antaranya juga berlabel env=prod; selector gabungan app=payment dan env=prod memilih tepat 10 Pod (41,7 persen). Latihan: Hitung jumlah Pod yang terpilih bila dari 30 Pod terdapat 18 berlabel tier=backend dan 12 di antaranya berlabel version=v2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme selector label Kubernetes; tidak membahas skema tagging cloud provider.</p>
<h4>Keterkaitan</h4>
<p>Menjadi perekat utama antara Service (Bab 4) dan Deployment (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Mengubah label selector pada Deployment yang sudah berjalan tanpa menyesuaikan template Pod.</p>
</details>

<details open>
<summary><h3>B. Penggunaan Annotations untuk Metadata Non-Identifikasi</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyimpan data tambahan yang tidak dipakai untuk pemilihan objek seperti catatan rilis, tautan repositori, atau konfigurasi agen otomatis.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan fungsi labels (untuk seleksi) vs annotations (untuk metadata deskriptif berukuran lebih besar), serta contoh pemakaian Ingress.</p>
<h4>Definisi &amp; notasi</h4>
<p>Annotations tidak diindeks untuk pencocokan selector sehingga cocok menyimpan informasi tekstual maupun JSON ringkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sematkan informasi pemilik layanan, hash commit Git, dan alamat pemantauan pada annotations Deployment.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menambahkan 4 annotations standar pada 15 layanan mikro melengkapi keterlacakan insiden sebesar 100 persen tanpa memperberat indeks label API Server. Latihan: Jika 22 dari 25 Deployment sudah memuat annotation pemilik layanan, hitung persentase kelengkapan metadata saat ini.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penggunaan annotations Kubernetes; tidak membahas penyusunan dokumentasi wikis.</p>
<h4>Keterkaitan</h4>
<p>Mendukung integrasi Ingress Controller (Bab 7) dan observabilitas (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan data rahasia sensitif di dalam annotations objek yang mudah terbaca lewat kubectl get.</p>
</details>

<details open>
<summary><h3>C. Resource Selectors pada Operasi Pemantauan dan Diagnostik</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Mempercepat pengambilan log, inspeksi status, dan penapisan insiden di klaster besar menggunakan kueri selector terarah.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan flag selector untuk melihat hanya Pod terdampak, penggabungan filter field-selector, dan efisiensi kueri API.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan beban baca = ((Total objek namespace - Objek cocok selector) / Total objek namespace) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tapis selalu keluaran daftar Pod memakai label layanan saat menangani gangguan pada namespace padat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di sebuah namespace berisi 120 Pod, menyaring dengan label app=checkout hanya menampilkan 8 Pod relevan sehingga memangkas kebisingan visual sebesar 93,3 persen. Latihan: Hitung persentase pengurangan kebisingan jika filter layanan menyisakan 15 Pod dari total 150 Pod di namespace.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi diagnostik CLI; tidak membahas alat penelusuran log eksternal.</p>
<h4>Keterkaitan</h4>
<p>Mempercepat pemecahan masalah produksi pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil seluruh log namespace sekaligus saat terjadi lonjakan trafik sehingga membebani API Server.</p>
</details>

<details open>
<summary><h3>D. Label Penempatan Node (nodeSelector dan nodeAffinity)</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengarahkan Pod ke kelompok node tertentu berdasarkan spesifikasi perangkat keras seperti SSD, GPU, atau zona ketersediaan.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan nodeSelector sederhana, requiredDuringScheduling, dan preferredDuringScheduling pada node affinity.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan required memblokir penjadwalan bila tidak ada node cocok; aturan preferred tetap menjadwalkan ke node lain bila penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Berikan label zona dan kelas perangkat keras pada worker node sebelum memasang aturan penempatan Pod.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster memiliki 12 node: 3 node berlabel gpu=true dan 9 node umum. Menempatkan 6 Pod pelatihan pada node GPU menghasilkan kepadatan tepat 2 Pod per node GPU. Latihan: Hitung kepadatan Pod per node jika 15 Pod berbasis memori tinggi ditempatkan pada 5 node berlabel mem=high.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penempatan berbasis label node; tidak membahas konfigurasi taint/toleration secara penuh (Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi optimasi penjadwalan klaster pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memasang nodeSelector ketat dengan salah ketik nilai label sehingga seluruh Pod tertahan selamanya di fase Pending.</p>
</details>

<details open>
<summary><h3>E. Pengendalian Akses dan Konvensi Penamaan Lintas Tim</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menjaga ketertiban klaster bersama dengan menetapkan standar penamaan DNS-friendly dan pemisahan label wajib antar tim.</p>
<h4>Poin bahasan</h4>
<p>Aturan penamaan RFC 1123 (huruf kecil, angka, tanda hubung, panjang maksimal), dan penggunaan label rekomendasi standar Kubernetes.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap objek bernilai jaringan wajib mematuhi pola huruf kecil tanpa spasi atau garis bawah agar resolusi DNS valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validasi standar label dan penamaan otomatis di dalam pipeline CI sebelum manifes diterapkan ke klaster.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 28 dari 30 manifes layanan mematuhi standar penamaan dan label wajib, tingkat kepatuhan tata kelola klaster mencapai 93,3 persen. Latihan: Hitung berapa manifes tambahan yang perlu diperbaiki jika 40 layanan ditargetkan mencapai 100 persen kepatuhan dari kondisi awal 85 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standar penamaan dan label Kubernetes; tidak membahas kebijakan tata nama repositori Git.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan checklist kesiapan klaster pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memakai huruf kapital atau spasi pada nama objek sehingga gagal saat diterapkan ke API Server.</p>
</details>

</details>

<details open>
<summary><h2>Bab 4: Service dan Service Discovery Internal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan cara menyediakan titik akses jaringan stabil bagi Pod yang bersifat sementara menggunakan abstraksi Service dan CoreDNS.</p>

<details open>
<summary><h3>A. Peran Service sebagai Alamat IP Virtual Stabil</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyediakan satu alamat IP tetap (ClusterIP) yang membagi trafik secara merata ke seluruh Pod sehat meski IP Pod terus berubah.</p>
<h4>Poin bahasan</h4>
<p>Mekanisme EndpointSlice dinamis, peran label selector Service, dan fungsi kube-proxy mendistribusikan beban trafik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Service tidak pernah menerima trafik langsung; trafik dialihkan secara transparan ke daftar Endpoint Pod berstatus Ready.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan nilai port dan targetPort sesuai antara definisi Service dan port yang didengarkan aplikasi di dalam Pod.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu Service mendistribusikan 6.000 permintaan per menit secara merata ke 4 Pod sehat (1.500 req/menit per Pod). Jika 1 Pod gagal readiness, trafik otomatis terbagi ke 3 Pod sisa (2.000 req/menit per Pod). Latihan: Hitung beban per Pod sebelum dan sesudah 1 Pod gagal dari total 5 Pod melayani 12.000 req/menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme Service internal; tidak membahas konfigurasi jaringan host Docker (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Mendasari perutean eksternal Ingress pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengarahkan targetPort ke port yang salah sehingga Service tampak aktif tetapi setiap permintaan ditolak.</p>
</details>

<details open>
<summary><h3>B. Tipe Service: ClusterIP, NodePort, dan LoadBalancer</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memilih tipe Service yang sesuai kebutuhan eksposur antara komunikasi internal klaster, akses port node terbatas, dan penyeimbang beban cloud.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik ClusterIP (default internal), NodePort (rentang 30000-32767), dan LoadBalancer (IP publik terkelola cloud).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap Service LoadBalancer umumnya membungkus NodePort dan ClusterIP di bawahnya sekaligus menambah biaya infrastruktur cloud.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan ClusterIP untuk mayoritas layanan internal dan ekspos trafik HTTP eksternal terpusat melalui Ingress.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menjalankan 10 layanan mikro masing-masing memakai LoadBalancer terpisah berbiaya Rp300.000 per bulan memakan Rp3.000.000; menyatukannya ke 1 Ingress LoadBalancer menghemat Rp2.700.000 per bulan (90 persen). Latihan: Hitung penghematan bulanan bila 8 LoadBalancer bertarif Rp250.000 diganti 1 titik masuk terpusat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tipe eksposur Service Kubernetes; tidak membahas perbandingan harga antar vendor cloud.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Service dengan Ingress pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Membuat Service LoadBalancer publik untuk basis data internal sehingga terbuka langsung ke internet.</p>
</details>

<details open>
<summary><h3>C. CoreDNS dan Format FQDN Antar Namespace</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memanfaatkan resolusi nama domain internal klaster agar layanan saling terhubung rapi baik dalam satu namespace maupun lintas namespace.</p>
<h4>Poin bahasan</h4>
<p>Format pendek nama-layanan (namespace sama) dan format penuh nama-layanan.nama-namespace.svc.cluster.local.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penulisan nama domain penuh (FQDN) wajib dipakai saat satu Pod memanggil Service yang berada di namespace berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan nama DNS Service dalam konfigurasi aplikasi dan hindari penyematan alamat IP ClusterIP statis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 18 koneksi antar layanan, 12 berada di namespace sama dan 6 lintas namespace; keenam koneksi lintas namespace wajib memakai format FQDN penuh (33,3 persen dari total koneksi). Latihan: Hitung persentase koneksi yang memerlukan FQDN penuh bila 10 dari 25 panggilan antar layanan melintasi batas namespace.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada resolusi DNS Kubernetes; tidak membahas administrasi server DNS publik BIND.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat pemisahan namespace dari Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memanggil nama pendek Service dari namespace lain sehingga aplikasi melaporkan galat DNS tidak ditemukan.</p>
</details>

<details open>
<summary><h3>D. Headless Service untuk Aplikasi Stateful</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Menghilangkan IP virtual tunggal agar klien memperoleh daftar alamat IP langsung tiap Pod bagi kebutuhan replikasi basis data.</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi clusterIP None, resolusi DNS langsung mengembalikan record A seluruh Pod, serta sinergi dengan StatefulSet.</p>
<h4>Definisi &amp; notasi</h4>
<p>Headless Service memungkinkan setiap node basis data menemukan rekan replikanya melalui nama Pod yang stabil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasangkan Headless Service pada StatefulSet ketika aplikasi membutuhkan komunikasi langsung antar peer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu StatefulSet berisi 3 Pod database pada Headless Service menghasilkan 3 record DNS stabil individual untuk peran primer dan replika. Latihan: Hitung jumlah record DNS spesifik Pod yang terbentuk jika 2 klaster database masing-masing memiliki 5 replika StatefulSet.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep Headless Service; tidak membahas replikasi log internal PostgreSQL atau MySQL.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk pemahaman StatefulSet pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Service ClusterIP standar untuk klaster basis data yang sebenarnya butuh menghubungi node primer spesifik.</p>
</details>

<details open>
<summary><h3>E. Manajemen EndpointSlice dan Skalabilitas Jaringan</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memahami bagaimana EndpointSlice memecah daftar ratusan IP Pod menjadi potongan kecil untuk mempercepat pembaruan jaringan klaster.</p>
<h4>Poin bahasan</h4>
<p>Alasan penggantian Endpoints tunggal ke EndpointSlice, batas default 100 endpoint per slice, dan penurunan beban API Server.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah EndpointSlice = Pembulatan ke atas dari (Total Pod Ready / 100).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau objek EndpointSlice saat melakukan pemecahan masalah mengapa sebuah Service tidak mengarahkan trafik ke Pod baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan berskala besar memiliki 340 Pod aktif; menggunakan EndpointSlice, daftar alamat dipecah menjadi 4 objek slice kecil dibanding 1 objek raksasa yang membebani pembaruan seluruh node. Latihan: Hitung jumlah objek EndpointSlice yang terbentuk untuk layanan dengan 520 Pod aktif dengan batas 100 per slice.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi internal Service Kubernetes; tidak membahas penyetelan eBPF/Cilium tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi pemecahan masalah Service pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa hanya daftar Pod tanpa memverifikasi apakah EndpointSlice benar-benar memuat alamat IP Pod yang sehat.</p>
</details>

</details>

<details open>
<summary><h2>Bab 5: ReplicaSet dan Deployment: Orkestrasi Stateless</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengendali beban kerja stateless utama di Kubernetes yaitu ReplicaSet untuk menjaga jumlah Pod dan Deployment untuk mengelola riwayat pembaruan.</p>

<details open>
<summary><h3>A. Peran ReplicaSet dan Hubungannya dengan Deployment</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memahami bagaimana Deployment mengelola pembuatan dan transisi versi ReplicaSet secara otomatis tanpa pengguna perlu membuat ReplicaSet manual.</p>
<h4>Poin bahasan</h4>
<p>Hierarki Deployment -> ReplicaSet -> Pod, fungsi template Pod, dan perlindungan agar tidak ada Pod yatim.</p>
<h4>Definisi &amp; notasi</h4>
<p>Satu Deployment menjaga tepat 1 ReplicaSet aktif saat stabil, dan menampung 2 ReplicaSet sementara saat proses pembaruan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu kelola beban kerja stateless melalui objek Deployment, bukan membuat Pod atau ReplicaSet berdiri sendiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah Deployment melakukan 5 kali pembaruan dengan batas revisionHistoryLimit 3, klaster hanya menyimpan 1 ReplicaSet aktif ditambah 3 ReplicaSet cadangan lama (total 4 objek) untuk hemat metadata. Latihan: Hitung total objek ReplicaSet tersimpan jika revisionHistoryLimit diatur 5 pada Deployment yang telah diperbarui 12 kali.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada hubungan Deployment dan ReplicaSet; tidak membahas DaemonSet atau Job (Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk strategi rolling update pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Membuat ReplicaSet secara manual sehingga kehilangan fitur riwayat revisi dan rollback otomatis Deployment.</p>
</details>

<details open>
<summary><h3>B. Anatomi Manifes Deployment Lengkap</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menyusun berkas YAML Deployment siap produksi yang memuat selector, replicas, strategy, template Pod, probes, dan resource limits.</p>
<h4>Poin bahasan</h4>
<p>Kesesuaian wajib antara matchLabels dan template labels, pengaturan image spesifik, serta batas riwayat revisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Validasi skema memastikan seluruh blok wajib terisi benar sebelum manifes dikirim ke API Server.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan validasi sintaks dan dry-run sisi server pada setiap perubahan berkas Deployment di pipeline CI.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu template Deployment standar memiliki 6 kelompok konfigurasi utama (metadata, replicas, selector, strategy, container spec, probes/resources). Dari 12 layanan produksi, seluruhnya lulus pemeriksaan kelengkapan blok (100 persen). Latihan: Hitung persentase kelengkapan jika 14 dari 20 layanan sudah memiliki probes sekaligus batas resources lengkap.</p>
<h4>Batas Cakupan</h4>
<p>Membahas anatomi YAML Deployment; tidak membahas templating Helm (Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan konsep Pod (Bab 2) dan Label (Bab 3).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pengaturan probes dan limits pada Deployment sehingga rilis mudah memicu gangguan saat trafik naik.</p>
</details>

<details open>
<summary><h3>C. Penskalaan Manual dan Evaluasi Kapasitas Replika</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menentukan jumlah replika awal yang sehat berdasarkan estimasi beban trafik dan toleransi kegagalan satu node.</p>
<h4>Poin bahasan</h4>
<p>Perintah skala replika, minimal 2 replika untuk ketersediaan tinggi, dan perhitungan kapasitas cadangan (N+1).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah replika minimum = Pembulatan ke atas (Total beban puncak / Kapasitas aman per Pod) ditambah 1 replika cadangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangan pernah menjalankan layanan produksi kritis hanya dengan 1 replika tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Layanan API menerima puncak 1.800 req/detik dan 1 Pod mampu melayani 400 req/detik secara nyaman; kebutuhan minimum adalah 5 Pod ditambah 1 cadangan = 6 replika. Latihan: Hitung jumlah replika minimum (dengan 1 cadangan) untuk trafik puncak 2.500 req/detik bila tiap Pod melayani 600 req/detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perencanaan jumlah replika manual; tidak membahas autoscaling otomatis HPA (Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Mendasari konfigurasi batas minimum HPA pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan hanya 1 replika layanan pembayaran di produksi sehingga setiap restart memutus transaksi pengguna.</p>
</details>

<details open>
<summary><h3>D. Manajemen Riwayat Revisi dan Pembatasan History</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menjaga kebersihan objek di etcd dengan membatasi jumlah ReplicaSet lama yang dipertahankan untuk keperluan rollback cepat.</p>
<h4>Poin bahasan</h4>
<p>Fungsi revisionHistoryLimit (default 10), pelacakan alasan perubahan lewat anotasi, dan peninjauan daftar revisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Semakin banyak Deployment dengan history terlalu besar, semakin tinggi konsumsi memori penyimpanan etcd.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan revisionHistoryLimit antara 3 hingga 5 revisi untuk layanan aktif yang memiliki riwayat artefak lengkap di registry.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika klaster memiliki 40 Deployment dan menurunkan revisionHistoryLimit dari 10 menjadi 4, jumlah maksimum ReplicaSet tidak aktif turun dari 400 menjadi 160 objek (hemat 60 persen objek metadata). Latihan: Hitung pengurangan jumlah objek ReplicaSet lama untuk 60 Deployment bila batas diturunkan dari 10 menjadi 3.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kebersihan revisi Deployment; tidak membahas kebijakan retensi container registry (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Mendukung rollback cepat pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel revisionHistoryLimit ke nol sehingga kehilangan kemampuan rollback satu perintah saat rilis gagal.</p>
</details>

<details open>
<summary><h3>E. Pengendalian Kecepatan Rilis dengan minReadySeconds dan progressDeadlineSeconds</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Memberi jeda pengamatan singkat sebelum Pod baru dianggap siap stabil dan menetapkan batas waktu kegagalan rollout.</p>
<h4>Poin bahasan</h4>
<p>Fungsi minReadySeconds (menahan Pod baru agar tidak langsung crash setelah Ready) dan progressDeadlineSeconds (default 600 detik).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rollout dinyatakan gagal macet apabila tidak ada kemajuan pembuatan Pod baru selama durasi progressDeadlineSeconds.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang minReadySeconds sekitar 10 hingga 30 detik pada layanan kritis agar kegagalan inisialisasi cepat tertahan sebelum seluruh replika terganti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 6 replika dan minReadySeconds 15 detik, apabila rilis berjalan satu per satu, dibutuhkan minimal 90 detik pengamatan stabilitas penuh sebelum pembaruan tuntas. Latihan: Hitung waktu pengamatan total jika 8 replika diperbarui dengan minReadySeconds 20 detik dalam 4 gelombang (2 replika per gelombang).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada parameter kehandalan rollout Deployment; tidak membahas strategi Canary eksternal.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi parameter maxSurge dan maxUnavailable pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan minReadySeconds bernilai 0 sehingga aplikasi yang crash 5 detik setelah start sempat menggantikan seluruh Pod sehat.</p>
</details>

</details>

<details open>
<summary><h2>Bab 6: Strategi Update, Rollout, dan Rollback Deployment</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik pembaruan aplikasi tanpa downtime di Kubernetes melalui strategi RollingUpdate, pengawasan status rollout, dan rollback instan.</p>

<details open>
<summary><h3>A. Strategi RollingUpdate vs Recreate</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memilih pola pembaruan yang tepat antara penggantian bertahap tanpa downtime dan penghentian penuh sebelum versi baru naik.</p>
<h4>Poin bahasan</h4>
<p>Parameter maxSurge dan maxUnavailable pada RollingUpdate, serta kondisi khusus penggunaan Recreate (misalnya kunci volume eksklusif).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas minimum tersedia selama RollingUpdate = Jumlah replika awal dikurangi nilai maxUnavailable.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan RollingUpdate dengan maxUnavailable 0 pada layanan kritis berkapasitas padat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Deployment dengan 10 replika memakai maxSurge 2 dan maxUnavailable 1; saat update jumlah Pod berfluktuasi antara 9 (90 persen kapasitas) hingga 12 Pod (120 persen). Latihan: Hitung rentang jumlah Pod minimum dan maksimum untuk 8 replika dengan maxSurge 25 persen dan maxUnavailable 25 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada strategi Deployment bawaan Kubernetes; tidak membahas Canary/Blue-Green CI/CD umum (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan probes kesiapan dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan strategi Recreate untuk aplikasi web produksi hingga menyebabkan downtime setiap rilis.</p>
</details>

<details open>
<summary><h3>B. Pemantauan Status Rollout Secara Real-Time</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Mengamati progres pergantian Pod lama ke baru dan memastikan seluruh replika baru lulus readiness probe sebelum rilis ditutup.</p>
<h4>Poin bahasan</h4>
<p>Pembacaan status rollout, pendeteksian macet akibat kekurangan sumber daya atau gagal pull image, serta integrasi CI/CD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rollout dinyatakan tuntas apabila updatedReplicas, readyReplicas, dan availableReplicas seluruhnya sama dengan spec.replicas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan perintah pantau rollout dengan batas timeout di dalam pipeline penyebaran otomatis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Deployment 6 replika sedang diperbarui; pada menit ke-1 tercatat 3 Pod baru Ready dan 3 Pod lama masih aktif (50 persen transisi). Jika 1 Pod baru memakan 20 detik, sisa waktu estimasi adalah 60 detik. Latihan: Hitung persentase transisi bila 6 dari 8 replika sudah berganti ke versi baru dan berstatus Ready.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemantauan status Deployment; tidak membahas metrik observabilitas Prometheus (Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Menjadi gerbang verifikasi rilis otomatis pada Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Meninggalkan pipeline deploy dalam status hijau sebelum seluruh replika baru benar-benar lulus status Available.</p>
</details>

<details open>
<summary><h3>C. Jeda (Pause), Lanjut (Resume), dan Rollback Cepat</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Mengendalikan pembaruan bertahap secara manual bila diperlukan serta mengembalikan Deployment ke revisi stabil sebelumnya dalam hitungan detik.</p>
<h4>Poin bahasan</h4>
<p>Fitur pause/resume untuk uji coba ringan di tengah rollout, serta perintah rollout undo ke revisi sebelumnya atau nomor revisi spesifik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rollback Deployment cukup mengarahkan spec aktif kembali ke template ReplicaSet revisi N-1 yang masih tersimpan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rollout undo untuk memulihkan gangguan aplikasi segera sambil menyelidiki akar masalah di luar jalur kritis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rollback Deployment 8 replika selesai dalam 40 detik karena image versi N-1 masih berada di cache lokal node, menghemat 88,9 persen waktu dibanding build ulang darurat 6 menit. Latihan: Hitung persentase waktu yang dihemat jika rollback cepat 30 detik menggantikan pemulihan manual 5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur undo bawaan Deployment; tidak membahas rollback skema basis data.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan batas revisionHistoryLimit dari Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan rollback ulang ke revisi yang sudah terhapus akibat batas history terlalu kecil.</p>
</details>

<details open>
<summary><h3>D. Pola Canary Sederhana Memakai Multiple Deployment</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengalirkan sebagian kecil trafik ke versi baru menggunakan dua Deployment yang berbagi satu Service selector yang sama.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan rasio replika stabil dan canary untuk menentukan porsi trafik kasar, serta batas presisi metode berbasis replika.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase trafik canary = (Jumlah Pod canary / (Pod stabil + Pod canary)) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pendekatan replika sederhana hanya bila tidak tersedia Ingress weighted routing atau service mesh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Service menunjuk ke 9 Pod versi stabil dan 1 Pod versi canary sehingga versi baru menerima tepat (1 / 10) dikali 100 persen = 10 persen trafik pengguna. Latihan: Tentukan jumlah Pod canary yang diperlukan bersama 15 Pod stabil agar porsi trafik canary mendekati 20 persen.</p>
<h4>Batas Cakupan</h4>
<p>Membahas canary berbasis rasio Pod Kubernetes; tidak membahas sistem eksperimen A/B tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Diperluas dengan pengalihan trafik halus lewat Ingress pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pemantauan log galat Pod canary sebelum menaikkan jumlah replika ke 100 persen.</p>
</details>

<details open>
<summary><h3>E. Pengujian Perubahan Manifes dengan Dry-Run dan Diff</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memeriksa tepat baris mana yang akan berubah di klaster sebelum menerapkan pembaruan manifes YAML ke produksi.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan client dry-run dan server dry-run, pembacaan keluaran diff terhadap objek aktif, dan pencegahan penghapusan tak sengaja.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat kesalahan rilis konfigurasi turun drastis saat setiap perubahan melewati tahap diff terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan perbandingan diff otomatis pada setiap pull request manifes Kubernetes sebelum digabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 perubahan manifes mingguan, server dry-run dan diff berhasil menangkap 4 kesalahan sintaks atau nilai resource berlebih (tingkat pencegahan dini 16 persen) sebelum menyentuh produksi. Latihan: Hitung persentase pencegahan dini bila 6 dari 30 perubahan manifes tertahan pada tahap validasi dry-run.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada validasi pra-penerapan manifes Kubernetes; tidak membahas alat CI/CD umum.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pipeline GitOps dan Helm diff pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menerapkan berkas YAML baru ke klaster produksi tanpa mengecek perbedaan terhadap konfigurasi yang sedang berjalan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 7: Ingress, Gateway API, dan Routing Trafik Eksternal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan cara mengelola akses HTTP/HTTPS masuk ke klaster melalui satu titik masuk terpusat, terminasi TLS, serta pengalihan trafik berbasis host dan jalur.</p>

<details open>
<summary><h3>A. Arsitektur Ingress Resource dan Ingress Controller</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memahami pemisahan antara aturan perutean deklaratif (objek Ingress) dan komponen pelaksana proxy nyata (Ingress Controller).</p>
<h4>Poin bahasan</h4>
<p>Fungsi Ingress Controller sebagai reverse proxy dinamis, penggunaan ingressClassName, dan dukungan multi-domain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Objek Ingress tidak memiliki efek apa pun apabila tidak ada Ingress Controller aktif yang memantaunya di dalam klaster.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan ingressClassName secara eksplisit pada setiap Ingress terutama di klaster yang menjalankan lebih dari satu controller.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu Ingress Controller menangani 14 layanan berbeda di balik 1 alamat IP publik; jika tiap layanan memakai LoadBalancer terpisah (Rp300.000/bulan), penghematan mencapai (14 - 1) dikali Rp300.000 = Rp3.900.000 per bulan. Latihan: Hitung penghematan bulanan bila 12 layanan berbagi 1 Ingress Controller dibanding LoadBalancer terpisah bertarif Rp275.000.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur Ingress Kubernetes; tidak membahas reverse proxy Docker tunggal (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan eksposur eksternal berbagai Service ClusterIP dari Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan manifes Ingress tanpa memasang Ingress Controller terlebih dahulu lalu bingung mengapa tidak ada IP eksternal muncul.</p>
</details>

<details open>
<summary><h3>B. Routing Berbasis Host (Virtual Host) dan Jalur (Path)</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Mengatur lalu lintas beberapa subdomain dan prefiks URL ke Service internal yang berbeda melalui aturan Ingress terstruktur.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan tipe path Prefix dan Exact, urutan pencocokan jalur terpanjang, serta pengaturan rewrite target.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan Exact hanya cocok jika URL identik persis; Prefix mencocokkan seluruh turunan di bawah segmen jalur tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan aturan per domain dan uji perilaku pencocokan path agar trafik tidak jatuh ke backend default.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah domain membagi 40 persen trafik ke jalur /api, 35 persen ke /app, dan 25 persen ke /assets. Dari 10.000 permintaan per menit, backend API melayani 4.000 req/menit. Latihan: Hitung distribusi permintaan per menit untuk 20.000 req/menit bila porsi /api 50 persen, /web 30 persen, dan /static 20 persen.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perutean HTTP Ingress; tidak membahas konfigurasi DNS publik eksternal.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada studi kasus multi-layanan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tipe Prefix pada jalur akar secara ceroboh sehingga menimpa rute spesifik layanan lain.</p>
</details>

<details open>
<summary><h3>C. Terminasi TLS/SSL dan Manajemen Sertifikat Otomatis</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengenkripsi trafik pengguna akhir di pintu masuk klaster dengan menyimpan sertifikat TLS di Kubernetes Secret dan memperbaruinya otomatis.</p>
<h4>Poin bahasan</h4>
<p>Struktur Secret bertipe kubernetes.io/tls, alur pembaruan otomatis seperti cert-manager, dan pengalihan paksa HTTP ke HTTPS.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sisa masa berlaku sertifikat wajib dipantau agar pembaruan otomatis terjadi minimal 30 hari sebelum tanggal kedaluwarsa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Otomatiskan penerbitan dan perpanjangan sertifikat TLS guna menghilangkan insiden situs mati akibat sertifikat kedaluwarsa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika organisasi mengelola 15 domain dengan sertifikat 90 hari, pembaruan manual memakan sekitar 20 menit per domain per kuartal (5 jam). Otomasi memangkasnya menjadi 0 jam rutin (hemat 100 persen). Latihan: Hitung jam kerja tahunan yang dihemat bila 20 domain tidak lagi diperbarui manual 4 kali setahun (15 menit per pembaruan).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada terminasi TLS di Ingress Kubernetes; tidak membahas protokol kriptografi TLS secara matematis.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Kubernetes Secret dari Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengunggah sertifikat TLS secara manual tanpa pengingat masa berlaku hingga menyebabkan gangguan HTTPS menyeluruh.</p>
</details>

<details open>
<summary><h3>D. Pengaturan Rate Limiting, Timeout, dan Ukuran Payload</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Melindungi layanan backend dari lonjakan trafik berbahaya dan permintaan raksasa melalui konfigurasi batas pada Ingress Controller.</p>
<h4>Poin bahasan</h4>
<p>Batas laju permintaan per IP, waktu tunggu respons backend (proxy read timeout), dan batas ukuran unggahan body.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total permintaan maksimum yang diizinkan = Ambang batas per detik dikali jumlah koneksi klien sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sesuaikan ukuran body maksimum khusus pada Ingress layanan unggahan berkas, bukan memperbesar batas global klaster.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika rate limit ditetapkan 100 req/menit per IP, satu klien yang mencoba mengirim 500 req/menit akan diblokir sebanyak 400 permintaan (80 persen) dengan kode 429 sehingga backend tetap aman. Latihan: Hitung persentase permintaan yang ditahan bila klien mengirim 800 req/menit pada batas 120 req/menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kebijakan perlindungan tepi Ingress; tidak membahas layanan WAF korporasi terdedikasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi keamanan klaster pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Meningkatkan batas body dan timeout secara global di seluruh domain sehingga rentan terhadap serangan kehabisan sumber daya.</p>
</details>

<details open>
<summary><h3>E. Pengenalan Gateway API sebagai Evolusi Ingress</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Memahami arah standar modern Kubernetes Gateway API yang memisahkan peran administrator infrastruktur dan pengembang aplikasi.</p>
<h4>Poin bahasan</h4>
<p>Objek GatewayClass, Gateway, dan HTTPRoute; dukungan weighted traffic splitting native untuk canary tanpa anotasi khusus vendor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan peran memungkinkan tim platform mengelola port/TLS di Gateway sementara tim aplikasi hanya mengubah HTTPRoute.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertimbangkan adopsi Gateway API untuk klaster baru yang membutuhkan perutean lanjutan portabel antar vendor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan pembagian bobot HTTPRoute sebesar 90 persen stabil dan 10 persen versi baru pada trafik 8.000 req/menit, versi baru menerima tepat 800 req/menit secara presisi tanpa menambah banyak Pod canary. Latihan: Hitung alokasi trafik pada 15.000 req/menit jika bobot HTTPRoute diatur 85 persen stabil, 10 persen canary, dan 5 persen shadow/eksperimen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep dasar Gateway API; tidak membahas instalasi spesifik Envoy atau Istio secara menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi evolusi langsung dari pola Canary Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan puluhan anotasi proprietary Ingress Controller yang menyulitkan migrasi klaster di masa mendatang.</p>
</details>

</details>

<details open>
<summary><h2>Bab 8: ConfigMap dan Secret: Manajemen Konfigurasi dan Rahasia</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pemisahan konfigurasi aplikasi dan data rahasia dari image kontainer memakai ConfigMap serta Secret dengan perlindungan yang sesuai.</p>

<details open>
<summary><h3>A. Pembuatan dan Konsumsi ConfigMap (ENV vs Volume)</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyuntikkan parameter non-sensitif ke dalam Pod baik sebagai variabel lingkungan maupun berkas konfigurasi yang di-mount.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan pembaruan otomatis: ConfigMap sebagai volume ter-mount terbarui otomatis di dalam Pod, sedangkan variabel ENV memerlukan restart Pod.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan konfigurasi menjaga satu image aplikasi yang sama dapat berjalan lintas lingkungan pengembangan dan produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan ConfigMap bertipe volume untuk berkas konfigurasi kompleks seperti nginx.conf atau properti JSON.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu aplikasi memiliki 12 parameter non-sensitif yang disimpan di ConfigMap terpisah per lingkungan; memindahkan 3 parameter umum ke ConfigMap bersama memangkas duplikasi menjadi 9 parameter spesifik per lingkungan (hemat 25 persen). Latihan: Hitung pengurangan entri konfigurasi bila 16 parameter pada 3 lingkungan dipusatkan 8 parameter umumnya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengelolaan ConfigMap Kubernetes; tidak membahas sistem manajemen konfigurasi non-klaster.</p>
<h4>Keterkaitan</h4>
<p>Mendukung prinsip build-once-deploy-many pada Buku 25 dan 26.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan perubahan ConfigMap lalu mengira aplikasi yang membacanya sebagai ENV langsung terbarui tanpa rollout restart.</p>
</details>

<details open>
<summary><h3>B. Anatomi Secret, Encoding Base64, dan Tipe Bawaan</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memahami bahwa Secret Kubernetes memakai encoding Base64 (bukan enkripsi kuat) serta mengenal tipe Opaque, TLS, dan imagePullSecrets.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan encoding dan enkripsi, risiko meng-commit Secret YAML mentah ke Git, dan akses baca Secret melalui API Server.</p>
<h4>Definisi &amp; notasi</h4>
<p>Siapa pun yang memiliki izin baca Secret di namespace dapat mengembalikan isi Base64 ke teks asli dalam hitungan milidetik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangan pernah menyimpan Secret Kubernetes berformat Base64 mentah di dalam repositori kode sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit pada 18 repositori menemukan 3 berkas Secret mentah ikut ter-commit; pemindahan ke manajemen secret eksternal menurunkan paparan kredensial menjadi 0 berkas (pengurangan 100 persen). Latihan: Hitung persentase repositori bersih bila 22 dari 25 repositori sudah bebas dari berkas Secret mentah.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sifat dasar Secret Kubernetes; tidak membahas enkripsi asimetris secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk enkripsi at-rest dan RBAC Secret pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Secret Kubernetes aman disimpan di repositori Git publik hanya karena nilainya berbentuk string Base64.</p>
</details>

<details open>
<summary><h3>C. Penggunaan imagePullSecrets untuk Registry Privat</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Mengizinkan worker node menarik image aplikasi dari registry privat (seperti ECR atau Docker Hub privat) menggunakan kredensial terkelola.</p>
<h4>Poin bahasan</h4>
<p>Pembuatan Secret tipe dockerconfigjson, penyematan pada Pod atau ServiceAccount default namespace, dan pencegahan galat ImagePullBackOff.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menempelkan imagePullSecrets di ServiceAccount menghemat pengulangan penulisan di setiap manifes Deployment.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Utamakan federasi IAM node bila berjalan di cloud agar tidak perlu mengelola kata sandi registry statis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di sebuah namespace berisi 14 Deployment, pemindahan imagePullSecrets ke 1 ServiceAccount bersama mengurangi pengulangan konfigurasi sebesar ((14 - 1) / 14) dikali 100 persen = 92,9 persen. Latihan: Hitung persentase pengurangan pengulangan jika 20 Deployment memakai 1 ServiceAccount terkonfigurasi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada autentikasi tarik image di Kubernetes; tidak membahas manajemen repositori Docker Hub/ECR (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Menghindari galat ImagePullBackOff pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan token registry yang sudah kedaluwarsa di imagePullSecrets sehingga seluruh autoscaling Pod baru gagal tarik image.</p>
</details>

<details open>
<summary><h3>D. Enkripsi Secret at-Rest di etcd dan Akses Eksternal</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Meningkatkan perlindungan data rahasia yang tersimpan di basis data etcd melalui enkripsi KMS atau sinkronisasi dari External Secret Manager.</p>
<h4>Poin bahasan</h4>
<p>Aktivasi EncryptionConfiguration pada API Server, rotasi kunci enkripsi, serta konsep integrasi Vault/AWS Secrets Manager.</p>
<h4>Definisi &amp; notasi</h4>
<p>Enkripsi at-rest melindungi salinan cadangan etcd sehingga isi Secret tidak dapat dibaca meski berkas backup bocor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasikan enkripsi etcd dengan pembatasan ketat RBAC agar hanya ServiceAccount terkait yang boleh membaca Secret.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 4 klaster organisasi, 3 sudah mengaktifkan enkripsi KMS untuk etcd sehingga cakupan perlindungan mencapai 75 persen. Latihan: Jika terdapat 8 klaster dan 6 telah terenkripsi at-rest, berapa klaster tersisa untuk mencapai 100 persen?</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip pengamanan Secret di etcd; tidak membahas konfigurasi vendor KMS tertentu secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Diperkuat oleh RBAC Kubernetes pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Secret di produksi tanpa enkripsi etcd dan memberikan izin baca Secret ke seluruh akun pengguna.</p>
</details>

<details open>
<summary><h3>E. Pengaturan Reload Aplikasi Saat Konfigurasi Berubah</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Memastikan perubahan ConfigMap atau Secret memicu pembaruan terkendali pada Pod yang bergantung padanya tanpa ketidaksesuaian antar replika.</p>
<h4>Poin bahasan</h4>
<p>Pola immutable ConfigMap/Secret dengan sufiks hash, anotasi hash di template Pod untuk memicu RollingUpdate otomatis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mengubah hash konfigurasi pada template Pod otomatis memaksa Deployment mengganti Pod secara bertahap tanpa downtime.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pola penamaan ConfigMap immutable berversi agar mudah dikembalikan saat melakukan rollback Deployment.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah Deployment 6 replika memerlukan pergantian konfigurasi, penggunaan anotasi hash otomatis memperbarui seluruh 6 Pod bertahap dalam 90 detik tanpa kesalahan manusia lupa restart. Latihan: Hitung waktu pergantian bila 10 replika diperbarui 2 per gelombang dengan durasi 25 detik per gelombang.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola reload konfigurasi di Kubernetes; tidak membahas hot-reload kode aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan mekanisme RollingUpdate Deployment dari Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah ConfigMap bersama lalu hanya me-restart sebagian Pod sehingga aplikasi berjalan dengan konfigurasi campur aduk.</p>
</details>

</details>

<details open>
<summary><h2>Bab 9: Penyimpanan Persisten: PV, PVC, dan StorageClass</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas penyediaan ruang penyimpanan tahan lama di Kubernetes yang terpisah dari masa hidup Pod untuk kebutuhan aplikasi stateful dan berbagi berkas.</p>

<details open>
<summary><h3>A. Perbedaan Ephemeral Volume, PersistentVolume, dan PVC</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memahami pemisahan peran antara penyedia kapasitas disk (PV) dan permintaan penyimpanan oleh pengembang aplikasi (PVC).</p>
<h4>Poin bahasan</h4>
<p>Karakteristik emptyDir (hilang saat Pod mati), PV (sumber daya klaster), dan PVC (klaim terikat namespace yang di-mount Pod).</p>
<h4>Definisi &amp; notasi</h4>
<p>Data pada PVC tetap selamat meski Pod dihapus, dipindahkan ke node lain, atau Deployment di-restart.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan PVC untuk seluruh data yang wajib bertahan melampaui siklus hidup satu Pod.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu namespace menjalankan 3 layanan stateful dengan klaim PVC 20 GB, 50 GB, dan 30 GB; total kapasitas penyimpanan terkelola adalah 100 GB. Latihan: Hitung total kapasitas PVC bila 4 layanan masing-masing meminta 25 GB, 40 GB, 15 GB, dan 60 GB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model penyimpanan persisten Kubernetes; tidak membahas named volume Docker lokal (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk penggunaan StatefulSet pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan data produksi basis data di dalam volume emptyDir yang otomatis lenyap saat Pod dijadwalkan ulang.</p>
</details>

<details open>
<summary><h3>B. Provisioning Dinamis Menggunakan StorageClass</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengotomasi pembuatan volume penyimpanan saat PVC baru diajukan tanpa menunggu administrator membuat PV secara manual.</p>
<h4>Poin bahasan</h4>
<p>Konsep StorageClass default, pemilihan kelas performa (SSD gp3 vs HDD), dan volumeBindingMode WaitForFirstConsumer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mode WaitForFirstConsumer menunda pembuatan disk hingga Pod penempatannya jelas agar zona ketersediaan disk cocok dengan zona node.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan WaitForFirstConsumer pada StorageClass multi-zona untuk mencegah kegagalan pemasangan disk lintas zona.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembuatan PV manual memakan rata-rata 35 menit per permintaan tiket; provisioning dinamis menyelesaikannya dalam 12 detik (hemat 99,4 persen waktu tunggu). Latihan: Hitung jam kerja administrator yang dihemat untuk 30 permintaan volume bulanan bila waktu turun dari 30 menit menjadi 1 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep provisioning dinamis CSI; tidak membahas instalasi perangkat keras SAN.</p>
<h4>Keterkaitan</h4>
<p>Menghindari kesalahan zona saat penjadwalan Pod pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Membuat disk di zona A sementara Pod hanya tersedia di zona B sehingga Pod gagal mulai selamanya.</p>
</details>

<details open>
<summary><h3>C. Access Modes: ReadWriteOnce, ReadOnlyMany, ReadWriteMany</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memilih mode akses volume yang cocok antara penggunaan eksklusif satu node, baca bersama banyak node, atau baca-tulis serentak.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan RWO (standar block storage), ROX (aset statis), dan RWX (penyimpanan jaringan file seperti NFS/EFS).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua Pod di node berbeda tidak dapat memasang satu volume RWO secara bersamaan tanpa memicu galat Multi-Attach.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan RWX hanya bila banyak replika di node berbeda benar-benar wajib menulis ke berkas bersama yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Deployment memiliki 4 replika di 4 node berbeda dan mencoba memasang 1 volume RWO, 3 Pod (75 persen) akan tertahan gagal mount akibat konflik akses. Latihan: Hitung jumlah Pod yang gagal mount jika 6 replika tersebar di 6 node berbeda berebut satu volume RWO tunggal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mode akses PVC Kubernetes; tidak membahas protokol server NFS secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menentukan desain aplikasi stateless vs stateful di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan jumlah replika Deployment menjadi 3 sambil tetap memakai volume RWO tanpa beralih ke StatefulSet atau RWX.</p>
</details>

<details open>
<summary><h3>D. Kebijakan Reclaim Policy (Retain vs Delete)</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Melindungi data produksi kritis dari penghapusan tidak sengaja saat objek PVC dihapus dengan menetapkan kebijakan Retain.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan dampak Delete (disk cloud ikut terhapus permanen) dan Retain (data tetap aman untuk pemulihan manual).</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase volume terlindungi = (Jumlah volume produksi berstatus Retain / Total volume produksi kritis) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Wajibkan kebijakan Retain pada StorageClass yang digunakan oleh basis data produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 12 volume basis data produksi, 10 telah memakai kebijakan Retain dan 2 masih Delete; tingkat perlindungan data kritis saat ini adalah (10 / 12) dikali 100 persen = 83,3 persen. Latihan: Berapa volume lagi yang harus diubah jika target kebijakan menuntut 100 persen dari 15 volume produksi?</p>
<h4>Batas Cakupan</h4>
<p>Membahas retensi volume saat penghapusan PVC; tidak membahas backup snapshot terjadwal (subbab E).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi checklist ketahanan data Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kebijakan Delete aktif pada database produksi sehingga satu perintah salah hapus melenyapkan seluruh data.</p>
</details>

<details open>
<summary><h3>E. Volume Snapshot dan Strategi Backup Data</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Menjadwalkan pengambilan snapshot volume secara berkala untuk mempercepat pemulihan saat terjadi kerusakan data logis.</p>
<h4>Poin bahasan</h4>
<p>Konsep VolumeSnapshot, perhitungan kebutuhan ruang cadangan delta, dan uji pemulihan snapshot ke PVC baru secara berkala.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target RPO menentukan seberapa rapat interval snapshot otomatis harus dijalankan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan uji pemulihan snapshot minimal satu kali per kuartal guna memastikan cadangan benar-benar sehat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Volume database 80 GB mengambil snapshot harian dengan perubahan rata-rata 10 persen (8 GB per hari) selama 14 hari; total kapasitas kotor adalah 80 + (13 dikali 8) = 184 GB. Latihan: Hitung total kapasitas kotor untuk volume 100 GB selama 10 hari dengan perubahan delta 12 GB per hari setelah hari pertama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada snapshot level volume Kubernetes; tidak membahas prosedur dump SQL spesifik engine database.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan pemulihan bencana klaster pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan replikasi volume real-time saja tanpa snapshot historis sehingga penghapusan tabel tidak sengaja ikut tereplikasi.</p>
</details>

<details open>
<summary><h3>F. Perluasan Kapasitas Volume (Volume Expansion) Tanpa Downtime</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menambah ukuran penyimpanan PVC yang mulai penuh secara aman melalui fitur allowVolumeExpansion pada StorageClass.</p>
<h4>Poin bahasan</h4>
<p>Syarat dukungan CSI driver, perubahan angka storage request pada PVC, dan verifikasi ukuran baru di dalam sistem berkas Pod.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambang batas peringatan disk biasanya dipasang pada 80 persen pemakaian agar perluasan dilakukan jauh sebelum penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ingat bahwa PVC hanya dapat diperbesar ukurannya, tidak dapat diperkecil secara langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Volume berukuran 50 GB sudah terpakai 42 GB (84 persen); memperluasnya menjadi 80 GB menurunkan utilisasi menjadi (42 / 80) dikali 100 persen = 52,5 persen. Latihan: Hitung utilisasi baru apabila volume 100 GB yang terpakai 85 GB diperluas menjadi 150 GB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas ekspansi kapasitas PVC; tidak membahas migrasi penyedia cloud storage.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pemeliharaan kapasitas klaster pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menunggu kapasitas volume mencapai 100 persen penuh baru mengajukan perluasan sehingga basis data sudah berhenti menerima transaksi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 10: Workload Khusus: StatefulSet, DaemonSet, Job, dan CronJob</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi orkestrasi dengan pengendali khusus untuk aplikasi stateful beridentitas stabil, agen per node, serta tugas batch terjadwal.</p>

<details open>
<summary><h3>A. StatefulSet untuk Aplikasi Berbasis State</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menjalankan basis data atau broker pesan yang memerlukan nama jaringan stabil, urutan mulai teratur, dan volume penyimpanan terpisah per Pod.</p>
<h4>Poin bahasan</h4>
<p>Penamaan Pod berurutan (-0, -1, -2), integrasi volumeClaimTemplates unik tiap replika, dan pasangan Headless Service.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menghapus StatefulSet tidak otomatis menghapus PVC yang dibuatnya demi menjaga keselamatan data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan StatefulSet hanya bila aplikasi benar-benar membutuhkan identitas stabil atau penyimpanan eksklusif per replika.</p>
<h4>Contoh &amp; latihan</h4>
<p>StatefulSet dengan 3 replika dan klaim 30 GB per Pod menciptakan tepat 3 PVC terpisah dengan total ruang penyimpanan 90 GB. Latihan: Hitung total kapasitas PVC bila sebuah StatefulSet 5 replika masing-masing mengalokasikan 40 GB penyimpanan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada objek StatefulSet; tidak membahas administrasi internal PostgreSQL atau Kafka.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan Headless Service (Bab 4) dan StorageClass (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Deployment biasa dengan 1 PVC bersama untuk menjalankan klaster basis data multi-replika.</p>
</details>

<details open>
<summary><h3>B. DaemonSet untuk Agen Per Node</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memastikan tepat satu salinan Pod utilitas (seperti pengumpul log, agen metrik, atau plugin jaringan) berjalan di setiap worker node.</p>
<h4>Poin bahasan</h4>
<p>Penambahan otomatis saat node baru bergabung ke klaster, toleration untuk node control plane bila perlu, dan strategi rolling update.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total Pod DaemonSet aktif selalu sama dengan jumlah node yang memenuhi selector dan toleration.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan batas sumber daya ringan pada DaemonSet agar tidak memotong banyak kapasitas aplikasi utama di tiap node.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster memiliki 12 worker node; satu DaemonSet pemantau log menggunakan 128 MB RAM per node sehingga total beban RAM klaster adalah 12 dikali 128 = 1.536 MB (1,5 GB). Latihan: Hitung total overhead RAM jika klaster tumbuh menjadi 20 node dengan 2 DaemonSet masing-masing memakai 150 MB dan 90 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas objek DaemonSet; tidak membahas penulisan skrip pengumpul metrik.</p>
<h4>Keterkaitan</h4>
<p>Mendukung arsitektur monitoring pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan agen pengumpul log Node memakai Deployment biasa sehingga sebagian node tidak terpantau.</p>
</details>

<details open>
<summary><h3>C. Job untuk Pemrosesan Batch Sekali Jalan</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menjalankan tugas komputasi berbatas waktu (seperti migrasi data atau pembuatan laporan) hingga tuntas dengan jaminan pengulangan saat gagal.</p>
<h4>Poin bahasan</h4>
<p>Parameter completions, parallelism, backoffLimit, dan activeDeadlineSeconds untuk mencegah tugas macet tak berujung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah gelombang eksekusi = Pembulatan ke atas dari (completions / parallelism).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur ttlSecondsAfterFinished agar Pod Job yang sudah selesai otomatis dibersihkan dan tidak memenuhi daftar API.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Job harus memproses 20 tugas (completions 20) dengan parallelism 4; seluruh beban tuntas dalam 5 gelombang. Jika tiap tugas memakan 2 menit, waktu selesai ideal adalah 10 menit dibanding 40 menit berurutan. Latihan: Hitung jumlah gelombang dan durasi ideal bila 30 tugas dijalankan paralel 5 dengan durasi 1,5 menit per tugas.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada objek Job Kubernetes; tidak membahas sistem antrean pesan terdistribusi eksternal.</p>
<h4>Keterkaitan</h4>
<p>Dasar penjadwalan otomatis CronJob pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan skrip migrasi basis data menggunakan Deployment sehingga skrip terus diulang tanpa henti setelah selesai.</p>
</details>

<details open>
<summary><h3>D. CronJob untuk Tugas Terjadwal Otomatis</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menjadwalkan eksekusi Job secara berkala memakai format ekspresi cron standar untuk backup harian, pembersihan, atau sinkronisasi.</p>
<h4>Poin bahasan</h4>
<p>Format ekspresi cron 5 kolom, aturan concurrencyPolicy (Allow, Forbid, Replace), serta batas history sukses/gagal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan concurrencyPolicy Forbid bila eksekusi tugas baru tidak boleh tumpang tindih dengan tugas sebelumnya yang belum selesai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan zona waktu yang jelas dan pantau successfulJobsHistoryLimit agar riwayat tidak menumpuk.</p>
<h4>Contoh &amp; latihan</h4>
<p>CronJob backup berjalan setiap jam (24 kali per hari); jika history dibatasi 3 sukses dan 3 gagal, hanya 6 objek Job riwayat terakhir yang disimpan dibanding 720 objek per bulan tanpa batas (hemat 99,2 persen). Latihan: Hitung persentase penghematan objek metadata jika 1 CronJob harian selama 60 hari dibatasi hanya menyimpan 4 riwayat terakhir.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konfigurasi CronJob Kubernetes; tidak membahas scheduler OS Linux lokal.</p>
<h4>Keterkaitan</h4>
<p>Sering dipakai untuk tugas backup rutin yang melengkapi Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan concurrencyPolicy Allow pada skrip laporan berat sehingga antrean Pod menumpuk saat proses lambat.</p>
</details>

<details open>
<summary><h3>E. Pemilihan Tipe Workload yang Tepat</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Menyusun panduan keputusan cepat bagi tim rekayasa untuk memilih antara Deployment, StatefulSet, DaemonSet, Job, dan CronJob.</p>
<h4>Poin bahasan</h4>
<p>Pohon keputusan berdasarkan karakteristik: stateless vs stateful, per node vs per klaster, berjalan terus vs berhenti setelah selesai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Memilih tipe pengendali yang tepat memangkas kode bantu workaround dan menjaga stabilitas pemulihan mandiri klaster.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinjau ulang kebutuhan persistensi dan jadwal tugas sebelum menulis manifes beban kerja baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu sistem aplikasi lengkap berisi 10 komponen: 5 API stateless (Deployment), 2 basis data (StatefulSet), 1 agen log (DaemonSet), 1 migrasi (Job), dan 1 backup (CronJob). Latihan: Kelompokkan 8 layanan baru berikut (3 web, 1 cache persisten, 1 agen keamanan node, 2 batch terjadwal, 1 impor awal) ke masing-masing tipe workload.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan pengendali Kubernetes; tidak membahas pengembangan aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Merangkum keseluruhan objek beban kerja dari Bab 5 dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan seluruh komponen aplikasi termasuk basis data dan tugas backup menggunakan objek Deployment.</p>
</details>

</details>

<details open>
<summary><h2>Bab 11: Keamanan Klaster: RBAC, ServiceAccount, dan NetworkPolicy</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pertahanan berlapis di dalam klaster Kubernetes meliputi kontrol akses berbasis peran, kebijakan jaringan antar Pod, serta standar keamanan Pod.</p>

<details open>
<summary><h3>A. ServiceAccount, Role, ClusterRole, dan Bindings</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menerapkan prinsip hak istimewa minimal bagi pengguna manusia maupun aplikasi agar setiap aktor hanya dapat mengakses sumber daya yang diperlukan.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan Role (tingkat namespace) vs ClusterRole (tingkat klaster), RoleBinding, serta penonaktifan automountServiceAccountToken bila tidak perlu.</p>
<h4>Definisi &amp; notasi</h4>
<p>RBAC Kubernetes bersifat additive (hanya mengizinkan, tanpa aturan deny eksplisit) sehingga seluruh izin tidak tertulis otomatis ditolak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Berikan Role spesifik per namespace alih-alih membagikan ClusterRole cluster-admin ke seluruh pengembang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 30 pengguna klaster, 2 akun ditetapkan sebagai cluster-admin, 20 mendapat Role edit per namespace, dan 8 mendapat Role view baca-saja; rasio hak admin penuh hanya (2 / 30) dikali 100 persen = 6,67 persen. Latihan: Hitung persentase akun admin bila terdapat 3 cluster-admin di antara 45 total pengguna klaster.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada RBAC internal Kubernetes; tidak membahas manajemen SSO eksternal perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat pengamanan Secret dari Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan izin cluster-admin ke ServiceAccount aplikasi web hanya untuk melewati galat 403 Forbidden.</p>
</details>

<details open>
<summary><h3>B. NetworkPolicy untuk Isolasi Trafik Antar Pod</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Menutup akses jaringan datar (flat network) bawaan Kubernetes sehingga hanya pasangan layanan yang sah yang dapat saling menghubungi.</p>
<h4>Poin bahasan</h4>
<p>Kebijakan default-deny ingress/egress per namespace, aturan whitelist berbasis podSelector dan namespaceSelector, dan syarat dukungan CNI.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa NetworkPolicy, seluruh Pod di semua namespace secara default dapat saling menghubungi tanpa hambatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan aturan default-deny lebih dahulu di namespace produksi lalu buka akses hanya antar pasangan layanan yang tercatat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Namespace berisi 10 layanan memiliki 90 kemungkinan jalur komunikasi searah; dengan NetworkPolicy, hanya 14 jalur sah yang dibuka sehingga 76 jalur tak perlu (84,4 persen) berhasil ditutup. Latihan: Hitung persentase jalur yang ditutup jika dari 6 layanan (30 jalur searah) hanya 9 jalur yang diizinkan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas objek NetworkPolicy standar; tidak membahas firewall WAF atau eBPF tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi segmentasi jaringan dari Bab 4 dan Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan NetworkPolicy di klaster yang memakai plugin CNI sederhana yang tidak menegakkan aturan kebijakan jaringan.</p>
</details>

<details open>
<summary><h3>C. Pod Security Standards (Privileged, Baseline, Restricted)</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menegakkan standar keamanan runtime pada level namespace untuk memblokir Pod berbahaya seperti privileged atau hostNetwork.</p>
<h4>Poin bahasan</h4>
<p>Tiga profil resmi (Privileged, Baseline, Restricted) dan tiga mode penegakan (enforce, audit, warn).</p>
<h4>Definisi &amp; notasi</h4>
<p>Profil Restricted mewajibkan runAsNonRoot, pembuangan semua capabilities, serta seccompProfile RuntimeDefault.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan mode warn dan audit lebih dahulu pada namespace lama sebelum memindahkan ke mode enforce.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster memiliki 16 namespace: 12 telah menegakkan profil Restricted (75 persen) dan 4 masih berada di mode warn saat masa transisi perbaikan manifes. Latihan: Hitung berapa namespace lagi yang harus naik ke enforce agar 20 namespace mencapai target minimal 90 persen Restricted.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Pod Security Admission bawaan; tidak membahas kebijakan eksternal OPA Gatekeeper secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan hardening kontainer pada Buku 26.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengaktifkan mode enforce Restricted di namespace produksi lama tanpa menguji kompatibilitas aplikasi.</p>
</details>

<details open>
<summary><h3>D. ResourceQuota dan LimitRange per Namespace</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Mencegah satu tim atau namespace menghabiskan seluruh CPU, RAM, atau jumlah Pod pada klaster bersama.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan ResourceQuota (pagar total seluruh namespace) dan LimitRange (batas default minimum/maksimum per Pod atau kontainer).</p>
<h4>Definisi &amp; notasi</h4>
<p>Apabila ResourceQuota aktif pada sebuah namespace, setiap Pod baru wajib menyertakan nilai requests dan limits.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasangkan LimitRange berisi nilai default agar pengembang tidak tertahan saat lupa mengisi batas resource.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster memiliki kapasitas 64 inti CPU; membagi ResourceQuota 12 inti per tim untuk 4 tim (total 48 inti) menyisakan cadangan klaster 16 inti (25 persen) untuk komponen sistem dan lonjakan. Latihan: Hitung cadangan RAM klaster 128 GB apabila 5 namespace masing-masing diberi kuota 20 GB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tata kelola kuota sumber daya klaster; tidak membahas pemantauan biaya cloud eksternal.</p>
<h4>Keterkaitan</h4>
<p>Mendukung penskalaan stabil pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan kuota terlalu ketat tanpa cadangan surge sehingga RollingUpdate Deployment gagal membuat Pod pengganti.</p>
</details>

<details open>
<summary><h3>E. Audit Logging dan Pengamanan Akses API Server</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mencatat setiap permintaan perubahan atau pembacaan objek sensitif ke kube-apiserver guna mendukung pelacakan forensik insiden.</p>
<h4>Poin bahasan</h4>
<p>Tingkat pencatatan audit (None, Metadata, Request, RequestResponse), penyaringan agar Secret tidak tercetak mentah, dan penyimpanan log luar klaster.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan level Metadata untuk pembacaan Secret agar jejak akses tercatat tanpa membocorkan nilai kredensial ke berkas log.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kirimkan audit log API Server ke sistem penyimpanan terpusat baca-saja dengan masa retensi sesuai kebijakan kepatuhan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika klaster menghasilkan 2.400 peristiwa audit per menit dengan rata-rata ukuran 1,2 KB, volume log harian mencapai sekitar 4,15 GB sebelum kompresi. Latihan: Hitung perkiraan volume log harian untuk 1.500 peristiwa per menit dengan rata-rata ukuran 1 KB per peristiwa.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keamanan API Server Kubernetes; tidak membahas sertifikasi hukum audit eksternal.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan checklist keamanan Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan level RequestResponse pada seluruh trafik API termasuk Secret sehingga kredensial bocor di berkas log.</p>
</details>

</details>

<details open>
<summary><h2>Bab 12: Resource Management, Penjadwalan, dan Autoscaling</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas penyetelan request dan limit, mekanisme penjadwalan lanjutan (taints/tolerations), serta autoscaling otomatis Pod (HPA) dan Node.</p>

<details open>
<summary><h3>A. Resource Requests, Limits, dan Kelas QoS</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memahami pengaruh requests (untuk penjadwalan) dan limits (untuk pembatasan runtime) terhadap kelas kualitas layanan (QoS) Pod.</p>
<h4>Poin bahasan</h4>
<p>Tiga kelas QoS: Guaranteed (request = limit), Burstable (request < limit), dan BestEffort (tanpa keduanya).</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat node kehabisan memori, kubelet akan mengusir Pod kelas BestEffort paling pertama lalu Burstable, dan melindungi Guaranteed.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan requests sesuai rata-rata pemakaian nyata dan limits yang wajar pada setiap kontainer produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 Deployment produksi, 15 berkelas Guaranteed, 8 Burstable, dan 2 BestEffort; proporsi layanan paling terlindungi adalah (15 / 25) dikali 100 persen = 60 persen. Latihan: Hitung persentase tiap kelas jika dari 40 Deployment terdapat 24 Guaranteed, 12 Burstable, dan 4 BestEffort.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada manajemen request/limit Kubernetes; tidak membahas batas cgroups Docker langsung (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Mendasari keakuratan kalkulasi HPA pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan layanan kritis tanpa requests sehingga masuk kelas BestEffort dan menjadi korban pertama saat node penuh.</p>
</details>

<details open>
<summary><h3>B. Taints, Tolerations, dan Pod Anti-Affinity</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengatur penempatan Pod khusus di node terdedikasi serta menyebar replika layanan kritis agar tidak menumpuk di satu node fisik.</p>
<h4>Poin bahasan</h4>
<p>Efek taint (NoSchedule, PreferNoSchedule, NoExecute), penggunaan toleration, dan aturan podAntiAffinity berbasis hostname/zona.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ketersediaan tinggi meningkat ketika replika satu layanan tersebar di beberapa zona ketersediaan yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang podAntiAffinity bertipe preferred atau required pada layanan kritis minimal 3 replika agar tidak mati bersamaan saat 1 node gangguan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster memiliki 3 zona ketersediaan; dengan anti-affinity, 6 replika API ditempatkan tepat 2 Pod per zona. Bila 1 zona padam, 4 Pod (66,7 persen) tetap melayani trafik. Latihan: Hitung persentase kapasitas tersisa jika 9 replika tersebar rata di 3 zona lalu 1 zona mengalami gangguan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penempatan lanjutan Kubernetes; tidak membahas topologi rak perangkat keras pusat data.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi nodeSelector pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai taint tanpa toleration yang tepat sehingga node mahal GPU dibiarkan kosong tanpa beban kerja.</p>
</details>

<details open>
<summary><h3>C. Horizontal Pod Autoscaler (HPA)</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menambah atau mengurangi jumlah replika Deployment secara otomatis mengikuti utilisasi CPU, memori, atau metrik kustom.</p>
<h4>Poin bahasan</h4>
<p>Parameter minReplicas, maxReplicas, targetAverageUtilization, dan periode stabilisasi scale-down untuk mencegah osilasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rumus dasar replika HPA = Pembulatan ke atas dari (Replika saat ini dikali (Utilisasi saat ini / Utilisasi target)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan setiap Pod memiliki nilai resource request valid agar persentase utilisasi dapat dihitung akurat oleh metrics-server.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat 4 replika berjalan dengan utilisasi CPU 84 persen sementara target 60 persen, HPA menghitung 4 dikali (84 / 60) = 5,6 sehingga menaikkan jumlah replika menjadi 6 Pod. Latihan: Hitung jumlah replika target HPA jika 5 replika berjalan pada utilisasi 90 persen dengan target 50 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penskalaan horizontal Pod; tidak membahas konfigurasi autoscaler VM cloud di luar klaster.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan observabilitas metrik pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memasang maxReplicas terlalu rendah untuk lonjakan trafik puncak atau tanpa memantau kapasitas node pendukung.</p>
</details>

<details open>
<summary><h3>D. Cluster Autoscaler dan Pengukuran Utilisasi Node</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Menyelaraskan jumlah worker node secara otomatis ketika HPA memicu Pod Pending akibat kapasitas klaster tidak mencukupi.</p>
<h4>Poin bahasan</h4>
<p>Alur scale-up saat ada Pod Pending, alur scale-down saat utilisasi node rendah, dan peran PodDisruptionBudget saat pengurasan node.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan biaya node = Jumlah jam node idle yang berhasil dimatikan di luar jam sibuk dikali tarif per jam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selaraskan batas maxNodes dengan kuota cloud dan anggaran bulanan organisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di luar jam sibuk (12 jam sehari), Cluster Autoscaler menurunkan klaster dari 10 node menjadi 4 node (hemat 6 node). Pada tarif Rp4.000 per jam per node, penghematan harian adalah 6 dikali 12 dikali Rp4.000 = Rp288.000 (Rp8.640.000 per bulan). Latihan: Hitung penghematan bulanan (30 hari) jika 5 node bertarif Rp5.000 per jam dapat dimatikan selama 10 jam setiap malam.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep penskalaan node Kubernetes; tidak membahas perbandingan spesifik Karpenter vs CA secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi HPA pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan scale-down node agresif tanpa PodDisruptionBudget sehingga layanan berstatus tunggal ikut terputus berulang kali.</p>
</details>

<details open>
<summary><h3>E. PodDisruptionBudget (PDB) untuk Gangguan Terencana</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menjamin jumlah minimum Pod tetap sehat saat dilakukan pengurasan node untuk pemeliharaan atau pembaruan versi klaster.</p>
<h4>Poin bahasan</h4>
<p>Parameter minAvailable dan maxUnavailable, perbedaan gangguan sukarela (drain) vs tidak sukarela (node mati mendadak).</p>
<h4>Definisi &amp; notasi</h4>
<p>PDB hanya melindungi selama operasi pemeliharaan terencana seperti upgrade node atau pembersihan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan PDB minimal minAvailable 1 (atau maxUnavailable 25 persen) pada setiap layanan produksi multi-replika.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan memiliki 8 replika dengan PDB maxUnavailable 25 persen; saat proses upgrade node, minimal 6 Pod (75 persen) wajib selalu tetap berstatus Ready. Latihan: Hitung batas minimum Pod Ready yang dilindungi PDB untuk 12 replika dengan minAvailable 75 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perlindungan gangguan terencana Kubernetes; tidak membahas cadangan bencana pusat data.</p>
<h4>Keterkaitan</h4>
<p>Krusial bagi prosedur upgrade klaster pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memasang PDB minAvailable sama persis dengan jumlah replika total sehingga proses pemeliharaan node macet selamanya.</p>
</details>

</details>

<details open>
<summary><h2>Bab 13: Helm: Manajer Paket dan Templating Kubernetes</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pengemasan puluhan manifes Kubernetes ke dalam satu unit Helm Chart berversi yang mudah dikonfigurasi lintas lingkungan dan di-rollback.</p>

<details open>
<summary><h3>A. Anatomi Helm Chart, Repository, dan Release</h3></summary>
<p><em>Rujukan utama: (Helm Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Helm Docs, 2026). Memahami tiga konsep inti Helm agar penyebaran aplikasi multi-komponen dapat diinstal, ditingkatkan, dan dikembalikan sebagai satu kesatuan.</p>
<h4>Poin bahasan</h4>
<p>Struktur direktori Chart.yaml, values.yaml, folder templates/, penyimpanan riwayat rilis sebagai Secret di klaster, dan Artifact Hub.</p>
<h4>Definisi &amp; notasi</h4>
<p>Satu Chart dapat dipasang berulang kali di klaster yang sama sebagai beberapa Release terpisah dengan nama dan nilai berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan chart kustom internal di registry OCI bersama image aplikasi agar tata kelola aksesnya terpusat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu Helm chart aplikasi membungkus 7 manifes (Deployment, Service, Ingress, HPA, ConfigMap, PDB, ServiceAccount) sehingga cukup 1 perintah rilis menggantikan 7 perintah terpisah (penyederhanaan 85,7 persen). Latihan: Hitung jumlah perintah yang disederhanakan jika 1 chart mengelola 10 layanan masing-masing terdiri atas 6 manifes.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur Helm; tidak membahas pengemasan Docker image (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh objek dari Bab 4 hingga Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengedit objek hasil instalasi Helm langsung melalui kubectl sehingga status klaster menyimpang dari values.yaml.</p>
</details>

<details open>
<summary><h3>B. Templating YAML dan Pengelolaan values.yaml</h3></summary>
<p><em>Rujukan utama: (Helm Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Helm Docs, 2026). Menggunakan variabel dan fungsi template Helm untuk menyesuaikan jumlah replika, tag image, dan domain antar lingkungan tanpa duplikasi berkas.</p>
<h4>Poin bahasan</h4>
<p>Pemakaian berkas values-dev.yaml, values-staging.yaml, dan values-prod.yaml; helpers template (_helpers.tpl) untuk label konsisten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan prioritas nilai Helm: flag baris perintah mengalahkan berkas values kustom, yang mengalahkan values.yaml bawaan chart.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan perintah helm template untuk memeriksa hasil YAML mentah sebelum mengirimkannya ke klaster.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menggunakan 1 chart bersama untuk 3 lingkungan (dev, staging, prod) memangkas 3 set manifes duplikat (total 420 baris) menjadi 1 chart 160 baris dan 3 berkas values rata-rata 30 baris (total 250 baris, hemat 40,5 persen). Latihan: Hitung persentase penghematan baris jika 1 chart 180 baris ditambah 4 berkas values 25 baris menggantikan 4 salinan manifes 180 baris.</p>
<h4>Batas Cakupan</h4>
<p>Membahas templating dasar Helm; tidak membahas pemrograman bahasa Go secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Mendukung strategi lingkungan Buku 25.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan nilai default berbahaya seperti kata sandi kosong atau tag latest di dalam values.yaml produksi.</p>
</details>

<details open>
<summary><h3>C. Instalasi, Upgrade Atomic, dan Rollback Helm Release</h3></summary>
<p><em>Rujukan utama: (Helm Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Helm Docs, 2026). Menjalankan pembaruan rilis secara aman dengan fitur rollback otomatis jika instalasi atau upgrade gagal melewati pemeriksaan kesiapan.</p>
<h4>Poin bahasan</h4>
<p>Opsi upgrade --install, flag --atomic dan --wait dengan timeout, serta pembacaan helm history dan pelaksanaan helm rollback.</p>
<h4>Definisi &amp; notasi</h4>
<p>Flag --atomic otomatis membatalkan upgrade dan mengembalikan release ke revisi sehat terakhir bila batas waktu habis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan opsi --atomic dan --wait pada seluruh langkah penyebaran Helm produksi di pipeline CI/CD.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah release mengalami gangguan konfigurasi pada revisi 7; dengan helm rollback ke revisi 6, layanan kembali sehat dalam 35 detik dibandingkan perbaikan manual 14 menit (hemat 95,8 persen waktu pemulihan). Latihan: Hitung persentase penghematan waktu jika rollback Helm 45 detik menggantikan pemulihan manual 9 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada siklus rilis Helm; tidak membahas GitOps controller seperti Argo CD secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi rollback Deployment pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan helm upgrade tanpa flag --wait sehingga pipeline menganggap rilis berhasil meski Pod gagal mulai.</p>
</details>

<details open>
<summary><h3>D. Chart Hooks dan Helm Linting</h3></summary>
<p><em>Rujukan utama: (Helm Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Helm Docs, 2026). Menjalankan langkah persiapan seperti migrasi skema sebelum rilis utama menggunakan hooks serta memvalidasi chart lewat linter.</p>
<h4>Poin bahasan</h4>
<p>Jenis hook (pre-install, pre-upgrade, post-upgrade), kebijakan penghapusan hook otomatis, dan penggunaan helm lint.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio lolos lint = (Jumlah chart tanpa galat skema / Total chart diperiksa) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu jalankan helm lint dan helm template di pipeline CI sebelum chart dipublikasikan ke registry.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 18 chart internal tim, 16 lulus pemeriksaan helm lint tanpa peringatan dan 2 memerlukan perbaikan skema values; kepatuhan saat ini adalah 88,9 persen. Latihan: Hitung persentase kepatuhan apabila 23 dari 25 chart lulus seluruh validasi lint.</p>
<h4>Batas Cakupan</h4>
<p>Membahas validasi dan hook Helm; tidak membahas penulisan skrip migrasi basis data SQL.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian dari daftar periksa kualitas pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan hook Job lama tertinggal di namespace tanpa hook-delete-policy sehingga pembaruan berikutnya gagal karena bentrok nama.</p>
</details>

<details open>
<summary><h3>E. Manajemen Dependensi Subchart dan Kustomize sebagai Alternatif</h3></summary>
<p><em>Rujukan utama: (Helm Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Helm Docs, 2026). Mengelola komponen pendukung sebagai subchart terversi serta membandingkan kapan memakai Helm vs Kustomize.</p>
<h4>Poin bahasan</h4>
<p>Deklarasi dependencies di Chart.yaml, berkas pengunci Chart.lock, dan perbandingan overlay Kustomize tanpa templating.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kustomize cocok untuk patch ringan manifes murni; Helm unggul untuk paket terdistribusi, riwayat rilis, dan logika konfigurasi kompleks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kunci selalu versi subchart menggunakan Chart.lock yang di-commit ke repositori kode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan mengunci 5 subchart melalui Chart.lock, seluruh 10 anggota tim membangun hasil render YAML yang 100 persen identik di semua mesin lokal maupun runner CI. Latihan: Jika 20 layanan internal memakai Helm untuk 12 layanan kompleks dan Kustomize untuk 8 layanan sederhana, hitung persentase pembagian masing-masing alat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengelolaan dependensi Helm dan perbandingan Kustomize; tidak membahas pengembangan operator Kubernetes.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola multi-lingkungan pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rentang versi subchart terbuka tanpa berkas Chart.lock sehingga upgrade tiba-tiba mematahkan instalasi produksi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 14: Monitoring, Logging, dan Observabilitas Klaster</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pengumpulan metrik kinerja, log terpusat, peringatan operasional (alerting), serta perancangan dasbor kesehatan klaster Kubernetes.</p>

<details open>
<summary><h3>A. Tiga Pilar Observabilitas: Metrics, Logs, dan Traces</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menyatukan telemetri numerik (metrik), jejak peristiwa tekstual (log), dan alur permintaan lintas layanan (trace) untuk mempercepat isolasi insiden.</p>
<h4>Poin bahasan</h4>
<p>Peran masing-masing pilar, korelasi trace ID antar layanan mikro, dan pemilihan retensi penyimpanan yang seimbang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu deteksi (MTTD) turun tajam ketika tim dapat berpindah dari peringatan metrik langsung menuju log layanan terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan seluruh layanan menulis log terstruktur JSON ke stdout agar mudah dikorelasikan dengan trace ID.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memiliki korelasi metrik-log-trace memangkas rata-rata waktu pencarian akar masalah dari 42 menit menjadi 9 menit (hemat 78,6 persen). Latihan: Hitung persentase penghematan waktu investigasi jika rata-rata 35 menit turun menjadi 7 menit setelah korelasi telemetri aktif.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip observabilitas di Kubernetes; tidak membahas konfigurasi internal agen APM komersial.</p>
<h4>Keterkaitan</h4>
<p>Dasar untuk subbab Prometheus, logging, dan alerting berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengumpulkan log teks bebas tanpa metrik sehingga tim tidak tahu apakah layanan lambat sebelum pengguna mengeluh.</p>
</details>

<details open>
<summary><h3>B. Pemantauan Metrik Klaster (Prometheus dan Metrics Server)</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memantau kesehatan node, pemakaian CPU/RAM Pod, laju permintaan HTTP, dan status replika secara berkala.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan metrics-server (khusus HPA/top) vs Prometheus (historis dan alerting), pengumpulan via kube-state-metrics.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio pemakaian memori klaster = (Total memori terpakai seluruh Pod / Total allocatable RAM klaster) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau indikator saturasi node dan jumlah Pod yang mengalami restart berulang setiap jam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster memiliki 128 GB allocatable RAM dengan pemakaian aktif 96 GB; utilisasi saat ini adalah (96 / 128) dikali 100 persen = 75 persen, masih menyisakan buffer aman 32 GB. Latihan: Hitung utilisasi persen dan sisa buffer pada klaster 256 GB allocatable RAM yang saat ini memakai 198,4 GB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemantauan metrik Kubernetes; tidak membahas administrasi basis data time-series eksternal.</p>
<h4>Keterkaitan</h4>
<p>Mendukung perhitungan penskalaan HPA pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengandalkan metrics-server untuk pemantauan jangka panjang padahal alat tersebut tidak menyimpan riwayat data.</p>
</details>

<details open>
<summary><h3>C. Arsitektur Logging Terpusat Berbasis DaemonSet</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengumpulkan keluaran stdout/stderr seluruh Pod dari setiap node ke penyimpanan log terpusat agar log tetap aman meski Pod sudah dihapus.</p>
<h4>Poin bahasan</h4>
<p>Alur pengumpulan log oleh agen DaemonSet di tiap node, pengayaan metadata (namespace, nama Pod, label), dan kebijakan retensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Estimasi kapasitas log bulanan = Jumlah node dikali rata-rata MB log harian per node dikali 30 hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saring log debug tidak penting di produksi guna menekan biaya penyimpanan dan transfer jaringan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster 10 node menghasilkan rata-rata 800 MB log terkompresi per node per hari (8 GB per hari); untuk retensi 30 hari dibutuhkan ruang sekitar 240 GB. Latihan: Hitung kebutuhan ruang penyimpanan log 14 hari untuk 16 node yang masing-masing menghasilkan 600 MB log harian.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola logging klaster Kubernetes; tidak membahas instalasi penuh Elasticsearch atau Loki.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan objek DaemonSet dari Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Membaca log langsung dari Pod lokal satu per satu saat insiden besar padahal Pod yang crash sudah terhapus.</p>
</details>

<details open>
<summary><h3>D. Perancangan Alerting Berbasis SLO dan Pencegahan Kelelahan Peringatan</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menetapkan aturan peringatan yang benar-benar memerlukan tindakan manusia berdasarkan gejala layanan pengguna, bukan sekadar fluktuasi CPU singkat.</p>
<h4>Poin bahasan</h4>
<p>Peringatan berbasis gejala (error rate, latensi P99, Pod tidak siap) vs penyebab, pengelompokan alert, dan ambang durasi evaluasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio peringatan dapat ditindaklanjuti = (Alert yang memicu perbaikan nyata / Total alert terkirim) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hapus atau turunkan prioritas peringatan yang tidak pernah menghasilkan tindakan nyata selama sebulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah menata ulang ambang alert berbasis SLO, jumlah panggilan darurat bulanan turun dari 45 menjadi 9 sementara deteksi gangguan nyata tetap 100 persen (penurunan kebisingan 80 persen). Latihan: Hitung persentase pengurangan alert bila 60 peringatan mingguan disaring menjadi 15 peringatan bermakna.</p>
<h4>Batas Cakupan</h4>
<p>Membahas strategi peringatan operasional Kubernetes; tidak membahas struktur jadwal piket SDM.</p>
<h4>Keterkaitan</h4>
<p>Mendukung target keandalan pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memasang peringatan kritis setiap kali CPU satu Pod menyentuh 80 persen selama 1 menit hingga memicu alert fatigue.</p>
</details>

<details open>
<summary><h3>E. Perencanaan Kapasitas dan Dasbor Kesehatan Klaster</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyusun ringkasan visual tingkat klaster dan namespace untuk memantau tren pertumbuhan beban serta menghindari kehabisan kuota.</p>
<h4>Poin bahasan</h4>
<p>Indikator wajib dasbor: status Node Ready, jumlah Pod Pending, rasio request terhadap kapasitas node, dan laju error Ingress.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio overcommit CPU = Total limits CPU Pod dibagi total inti allocatable klaster.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinjau dasbor kapasitas setiap bulan guna memprediksi kebutuhan penambahan worker node sebelum musim ramai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster dengan 40 inti allocatable melayani Pod dengan total requests 28 inti (70 persen terpesan) dan total limits 64 inti (rasio overcommit 1,6x). Latihan: Hitung persentase kapasitas terpesan dan rasio overcommit untuk klaster 60 inti dengan total requests 45 inti dan limits 90 inti.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada metrik kapasitas dasar dasbor; tidak membahas desain antarmuka grafis frontend.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi checklist operasional Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Hanya melihat grafik pemakaian CPU nyata tanpa memeriksa total requests yang bisa memblokir penjadwalan Pod baru.</p>
</details>

</details>

<details open>
<summary><h2>Bab 15: Kubernetes dalam Pipeline CI/CD dan GitOps</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan alur pengiriman dari Buku 25 dan Docker dari Buku 26 menuju penyebaran deklaratif otomatis dan GitOps di Kubernetes.</p>

<details open>
<summary><h3>A. Perbandingan Push-Based CI/CD vs Pull-Based GitOps</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Memahami perbedaan antara pipeline eksternal yang mendorong manifes ke klaster dan agen internal yang menarik perubahan dari repositori Git.</p>
<h4>Poin bahasan</h4>
<p>Risiko keamanan menyimpan kredensial admin klaster di runner eksternal vs isolasi pull-based GitOps yang terus mendeteksi drift.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada model GitOps, repositori Git menjadi satu-satunya sumber kebenaran kondisi klaster produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertimbangkan model pull-based GitOps saat mengelola banyak klaster atau membutuhkan kepatuhan audit ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan model push tradisional, 12 repositori aplikasi perlu menyimpan kredensial klaster; beralih ke 1 agen GitOps internal memangkas penyimpanan kredensial eksternal sebesar ((12 - 0) / 12) dikali 100 persen = 100 persen. Latihan: Hitung pengurangan jumlah kunci kredensial eksternal jika 8 klaster masing-masing diakses 3 runner push lalu dipindah ke agen GitOps lokal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan pola pengiriman ke Kubernetes; tidak membahas konfigurasi Jenkins/Actions (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Buku 25 langsung menuju manajemen klaster produksi.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan izin cluster-admin permanen ke seluruh runner CI eksternal untuk menyebarkan aplikasi.</p>
</details>

<details open>
<summary><h3>B. Promosi Manifes Antar Lingkungan (Dev, Staging, Prod)</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengelola perubahan versi image pada manifes atau berkas values lintas lingkungan melalui pull request yang dapat diaudit.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan repositori kode aplikasi dan repositori konfigurasi klaster, serta promosi digest SHA-256 yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jejak audit lengkap tercatat otomatis oleh riwayat commit Git setiap kali digest berubah dari staging ke produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Promosikan tag dan digest yang sudah terverifikasi di staging tanpa mengubah parameter kode sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rilis berpindah dari dev ke staging dalam 3 menit dan menuju produksi melalui PR persetujuan dalam 12 menit (total lead time promosi 15 menit). Latihan: Hitung total waktu promosi untuk 6 rilis mingguan bila waktu tinjauan PR dipangkas dari 25 menit menjadi 10 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas alur promosi konfigurasi Kubernetes; tidak membahas strategi percabangan Git dasar.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan imutabilitas digest dari Buku 26.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah tag image di produksi secara manual memakai perintah kubectl set image tanpa memperbarui repositori konfigurasi.</p>
</details>

<details open>
<summary><h3>C. Strategi Canary dan Blue-Green Otomatis di Klaster</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengotomatiskan pergeseran trafik bertahap dan verifikasi metrik error rate sebelum mempromosikan rilis penuh ke seluruh pengguna.</p>
<h4>Poin bahasan</h4>
<p>Sinergi metrik Prometheus dengan pengalihan trafik Ingress atau Gateway API, serta jeda otomatis saat galat melonjak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambang batal otomatis ditetapkan misalnya apabila laju error HTTP 5xx melampaui 1 persen selama periode pengamatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rollout progresif khusus bagi layanan berdampak finansial atau bertrafik sangat tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 50.000 permintaan per menit, tahap awal mengalirkan 5 persen (2.500 req/menit) lalu 25 persen (12.500 req/menit) dan 100 persen setelah 10 menit stabil. Latihan: Hitung jumlah permintaan yang diterima versi stabil dan versi baru pada tahap canary 15 persen dari total 40.000 req/menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola deployment progresif klaster; tidak membahas instalasi operator Flagger/Argo Rollouts secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Canary sederhana (Bab 6) dan Gateway API (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Menggeser trafik langsung dari 0 persen ke 100 persen tanpa fase pemantauan metrik kesehatan.</p>
</details>

<details open>
<summary><h3>D. Manajemen Drift Konfigurasi dan Sinkronisasi Mandiri</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Mendeteksi dan mengembalikan secara otomatis setiap perubahan manual tak sah yang dilakukan langsung di klaster produksi.</p>
<h4>Poin bahasan</h4>
<p>Deteksi status OutOfSync vs Synced, kebijakan auto-prune yang hati-hati, serta peringatan bila terjadi perubahan darurat manual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase kepatuhan sinkronisasi = (Jumlah aplikasi berstatus Synced / Total aplikasi terkelola) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat dan tindak lanjuti setiap kasus drift sebagai sinyal perlunya perbaikan alur otomatis, bukan dibiarkan permanen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster menjalankan 28 aplikasi terkelola GitOps; 27 berstatus Synced dan 1 OutOfSync akibat penyesuaian replika manual saat insiden, sehingga tingkat kesesuaian adalah 96,4 persen. Latihan: Hitung persentase sinkronisasi apabila 36 dari 40 aplikasi terkelola sepenuhnya sesuai dengan repositori Git.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemeliharaan keselarasan GitOps; tidak membahas prosedur tanggap insiden eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menutup loop rekonsiliasi deklaratif dari Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan sinkronisasi otomatis selamanya setelah satu kali penyesuaian manual sehingga repositori Git kehilangan akurasi.</p>
</details>

<details open>
<summary><h3>E. Pengujian Manifes dan Kebijakan Otomatis Pra-Deploy</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memverifikasi sintaks, keamanan Pod, dan kesesuaian versi API Kubernetes secara otomatis sebelum manifes masuk ke cabang utama.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan API usang (deprecated API), validasi batas resource wajib, dan simulasi server dry-run.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase pencegahan galat = (Manifes bermasalah tertangkap di CI / Total perubahan manifes) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Blokir penggabungan pull request jika terdapat manifes produksi tanpa resource requests atau probes.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kuartal terakhir, validasi otomatis di CI menangkap 18 pelanggaran kebijakan dari 90 PR manifes (20 persen) sebelum mencapai klaster produksi. Latihan: Hitung persentase pelanggaran yang berhasil ditahan dini jika 14 dari 70 PR manifes gagal validasi kebijakan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemeriksaan otomatis manifes Kubernetes; tidak membahas pengujian fungsional aplikasi QA.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kontrol Helm lint dari Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan perubahan YAML Kubernetes tanpa validasi skema sehingga gagal baru terdeteksi saat upgrade klaster berlangsung.</p>
</details>

</details>

<details open>
<summary><h2>Bab 16: Perancangan Aplikasi Cloud-Native dan Ketahanan Layanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pola desain aplikasi agar berjalan tangguh di klaster terdistribusi seperti layanan stateless, eksternalisasi state, serta pola toleransi gangguan.</p>

<details open>
<summary><h3>A. Prinsip Twelve-Factor dan Layanan Stateless di Klaster</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menjaga Pod mudah diganti dan diskalakan kapan saja dengan memindahkan seluruh sesi pengguna dan berkas unggahan ke layanan eksternal.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan state ke Redis/database/object storage, keabadian konfigurasi di lingkungan, dan kompatibilitas restart cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu pemulihan Pod stateless mendekati waktu startup kontainer tanpa perlu menyalin data antar node.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan tidak ada sesi lokal atau berkas transaksi penting yang hanya tersimpan di disk sementara Pod.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu layanan stateless dengan 8 replika dapat mengganti 100 persen Pod-nya dalam 90 detik tanpa kehilangan satu pun sesi login pengguna. Latihan: Hitung jumlah maksimum Pod yang kehilangan data sesi saat restart apabila 2 dari 10 layanan masih menyimpan sesi di memori lokal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip kesiapan cloud-native Kubernetes; tidak membahas pengembangan framework web tertentu.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi transisi Docker ke Kubernetes dari Buku 26.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan sesi pengguna pada berkas lokal kontainer lalu mengandalkan sticky session rapuh.</p>
</details>

<details open>
<summary><h3>B. Konfigurasi Retry, Timeout, dan Circuit Breaker Dasar</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Mencegah kegagalan berantai antar layanan mikro ketika satu dependensi mengalami perlambatan atau gangguan sementara.</p>
<h4>Poin bahasan</h4>
<p>Batas waktu panggilan HTTP internal, retry terbatas dengan backoff, dan pemutusan sirkuit sementara saat error tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Timeout berantai harus selalu semakin pendek di lapisan hilir dibanding lapisan hulu agar tidak menumpuk koneksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangan pernah melakukan retry tanpa batas pada operasi penulisan transaksi non-idempoten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika gateway memiliki timeout 5 detik dan memanggil 2 layanan berurutan, batas timeout aman per layanan adalah maksimal 2 detik (menyisakan 1 detik margin). Latihan: Tentukan batas timeout per panggilan jika gateway berbatas 8 detik memanggil 3 layanan berurutan dengan margin 0,5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip ketahanan komunikasi antar Pod; tidak membahas kode library resilience spesifik bahasa.</p>
<h4>Keterkaitan</h4>
<p>Menurunkan dampak gangguan sementara pada arsitektur microservices Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur timeout klien hingga 60 detik sehingga satu dependensi lambat menghabiskan seluruh pool koneksi API.</p>
</details>

<details open>
<summary><h3>C. Penggunaan Topology Spread Constraints Lintas Zona</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menjamin pemerataan sebaran replika di beberapa zona ketersediaan cloud agar gangguan satu pusat data tidak melumpuhkan layanan.</p>
<h4>Poin bahasan</h4>
<p>Parameter maxSkew, topologyKey zona/node, dan perbedaan perilaku DoNotSchedule vs ScheduleAnyway.</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai maxSkew = 1 memastikan selisih jumlah Pod antar zona tidak pernah lebih dari satu Pod.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasikan topologySpreadConstraints dengan PDB untuk mencapai ketersediaan tinggi di produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster memiliki 3 zona dengan 9 replika dan maxSkew 1; distribusi paling merata adalah 3, 3, dan 3 Pod. Bila 1 zona padam, tersisa 6 Pod aktif (66,7 persen kapasitas). Latihan: Tentukan sebaran merata untuk 10 replika di 3 zona dengan maxSkew 1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemerataan penempatan Pod lintas zona; tidak membahas jaringan inter-region WAN.</p>
<h4>Keterkaitan</h4>
<p>Memperluas anti-affinity dari Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh replika layanan utama menumpuk pada satu zona ketersediaan yang sama.</p>
</details>

<details open>
<summary><h3>D. Pengelolaan Graceful Drain dan Pembaruan Worker Node</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memelihara atau memperbarui sistem operasi worker node secara aman dengan memindahkan beban kerja ke node lain sebelum dimatikan.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan perintah cordon (cegah Pod baru masuk) dan drain (usir Pod lama dengan mematuhi PDB).</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu drain node bergantung pada durasi graceful shutdown terlama dan kecepatan kesiapan Pod pengganti di node lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan kapasitas klaster cadangan mencukupi sebelum menguras node agar Pod tidak terjebak di fase Pending.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 10 node mengalami upgrade bergilir dan tiap node membutuhkan waktu drain 4 menit, total durasi pemeliharaan klaster penuh adalah 40 menit tanpa downtime layanan. Latihan: Hitung total waktu pemeliharaan bergilir untuk 14 node dengan durasi cordon, drain, dan verifikasi 3,5 menit per node.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemeliharaan node Kubernetes; tidak membahas manajemen OS Linux tingkat kernel.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan PodDisruptionBudget dari Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan VM worker node langsung dari konsol cloud tanpa proses cordon dan drain terlebih dahulu.</p>
</details>

<details open>
<summary><h3>E. Pengendalian Efisiensi Biaya Cloud pada Beban Kerja Klaster</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menekan pemborosan sumber daya dengan menyesuaikan ukuran request terhadap pemakaian aktual (right-sizing) dan memakai node ekonomis.</p>
<h4>Poin bahasan</h4>
<p>Identifikasi Pod over-provisioned, perbandingan pemakaian rata-rata vs request, dan jadwal pematian klaster non-produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemborosan alokasi = ((Total requests - Total pemakaian puncak wajar) / Total requests) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinjau laporan pemakaian aktual tiap kuartal dan pangkas request berlebih secara bertahap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster meminta 80 GB RAM untuk 20 layanan padahal pemakaian puncak nyata hanya 36 GB (pemborosan 55 persen). Menyesuaikan request memangkas kebutuhan node sebesar Rp6.000.000 per bulan. Latihan: Hitung persentase pemborosan jika total requests CPU 50 inti namun pemakaian puncak nyata hanya 22 inti.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi biaya kapasitas Kubernetes; tidak membahas akuntansi pajak cloud.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Cluster Autoscaler dari Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin nilai requests dan limits besar secara seragam ke semua layanan tanpa melihat profil beban nyata.</p>
</details>

<details open>
<summary><h3>F. Pengujian Ketahanan Dasar (Simulasi Pod dan Node Failure)</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Memverifikasi secara berkala bahwa klaster benar-benar mampu memulihkan layanan otomatis saat satu Pod atau node dihentikan paksa.</p>
<h4>Poin bahasan</h4>
<p>Langkah simulasi terkendali di staging, pengukuran waktu pemulihan (MTTR), dan pembaruan dokumentasi operasional.</p>
<h4>Definisi &amp; notasi</h4>
<p>MTTR klaster = Selisih waktu sejak gangguan simulasi dimulai hingga seluruh layanan kembali sehat dan siap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jadwalkan simulasi gangguan ringan secara berkala guna memvalidasi pengaturan probes, PDB, dan alert.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam simulasi penghentian 1 node, 4 Pod berpindah dan kembali melayani trafik dalam 55 detik tanpa melampaui target RTO 3 menit (margin aman 125 detik). Latihan: Hitung margin aman terhadap target RTO 120 detik jika pemulihan simulasi memakan waktu 78 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas latihan pemulihan klaster dasar; tidak membahas chaos engineering korporat berskala penuh.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan observability (Bab 14) dengan kesiapan produksi (Bab 19).</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan konfigurasi HA bekerja sempurna di atas kertas tanpa pernah diuji pada lingkungan staging.</p>
</details>

</details>

<details open>
<summary><h2>Bab 17: Pemecahan Masalah (Troubleshooting) Kubernetes</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan metode diagnostik sistematis untuk mengatasi masalah paling umum di klaster mulai dari Pending, CrashLoopBackOff, hingga kegagalan jaringan.</p>

<details open>
<summary><h3>A. Diagnosis Pod Pending dan Kekurangan Kapasitas Node</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Menemukan penyebab Pod tidak kunjung dijadwalkan dengan membaca pesan scheduler pada bagian Events objek Pod.</p>
<h4>Poin bahasan</h4>
<p>Penyebab umum: Insufficient cpu/memory, ketidakcocokan nodeSelector/affinity, taint tanpa toleration, atau PVC belum terikat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pesan Events menunjukkan tepat alasan teknis mengapa kube-scheduler menolak seluruh node kandidat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa alokasi kapasitas allocatable node terlebih dahulu sebelum memaksa menaikkan jumlah node.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 15 insiden Pod Pending, 9 (60 persen) disebabkan permintaan CPU melampaui sisa node, 4 (26,7 persen) akibat taint tidak cocok, dan 2 (13,3 persen) karena PVC zona berbeda. Latihan: Hitung persentase tiap penyebab bila dari 20 Pod Pending terdapat 11 kurang memori, 5 PVC tertahan, dan 4 label selector keliru.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnostik Pod Pending; tidak membahas penjadwalan custom scheduler.</p>
<h4>Keterkaitan</h4>
<p>Merujuk pada alokasi request/limit (Bab 12) dan PVC (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Hanya melihat status Pending tanpa memeriksa keluaran Events sehingga akar masalah tidak pernah terbaca.</p>
</details>

<details open>
<summary><h3>B. Analisis CrashLoopBackOff dan ImagePullBackOff</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Membedakan penyebab kegagalan kontainer berulang kali keluar dengan kegagalan penarikan image dari registry privat.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan log kontainer sebelumnya (previous), verifikasi kode keluar (137/1), serta audit nama tag image dan imagePullSecrets.</p>
<h4>Definisi &amp; notasi</h4>
<p>CrashLoopBackOff menunjukkan kontainer berhasil diunduh dan dijalankan tetapi terus keluar gagal; ImagePullBackOff gagal di tahap unduhan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Baca log instans sebelumnya saat Pod berada dalam status jeda backoff.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 18 kasus kegagalan startup, 10 akibat galat konfigurasi ENV kosong (CrashLoopBackOff) dan 8 akibat token registry kedaluwarsa (ImagePullBackOff). Latihan: Hitung persentase masing-masing kategori jika dari 25 kasus terdapat 15 CrashLoopBackOff dan 10 ImagePullBackOff.</p>
<h4>Batas Cakupan</h4>
<p>Membahas alur pemecahan masalah startup Pod; tidak membahas perbaikan bug internal kode sumber aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan materi Secret (Bab 8) dan exit code (Buku 26).</p>
<h4>Kesalahan umum</h4>
<p>Menghapus Pod berulang kali saat CrashLoopBackOff dengan harapan masalah hilang sendiri tanpa mengecek log sebelumnya.</p>
</details>

<details open>
<summary><h3>C. Diagnostik Service, EndpointSlice, dan Konektivitas DNS</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Melacak kegagalan koneksi antar layanan secara terurut dari nama DNS, kecocokan selector Service, daftar EndpointSlice, hingga NetworkPolicy.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan kecocokan label Pod dan selector Service, validasi port/targetPort, serta pengujian resolusi CoreDNS dari Pod bantu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika EndpointSlice kosong padahal Pod berjalan, masalahnya hampir selalu terletak pada ketidaksesuaian label selector atau readiness probe gagal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan pemeriksaan berurutan mulai dari DNS ke Service lalu ke EndpointSlice sebelum mencurigai jaringan fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada audit 20 tiket gagal koneksi Service, 12 kasus (60 persen) disebabkan label selector tidak cocok dan 8 kasus (40 persen) akibat targetPort keliru. Latihan: Hitung persentase tiap penyebab bila dari 30 tiket terdapat 18 kasus salah NetworkPolicy dan 12 kasus salah selector.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnostik jaringan internal Kubernetes; tidak membahas troubleshooting firewall jaringan fisik.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan pengetahuan Service (Bab 4) dan NetworkPolicy (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Langsung mematikan NetworkPolicy di seluruh klaster saat terjadi kegagalan koneksi tanpa memeriksa kecocokan label dan port.</p>
</details>

<details open>
<summary><h3>D. Penanganan Gangguan Ingress, TLS, dan Galat 502/504</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memisahkan penyebab galat Bad Gateway (502), Gateway Timeout (504), atau peringatan sertifikat tidak sah pada lapisan Ingress.</p>
<h4>Poin bahasan</h4>
<p>Arti 502 (backend menolak/mati), 504 (backend terlalu lambat melewati proxy timeout), serta pemeriksaan Secret TLS kedaluwarsa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mayoritas galat 502 saat rilis baru dipicu ketidakcocokan terminasi Pod (grace period) atau readiness probe terlalu cepat hijau.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa log Ingress Controller berdampingan dengan log Pod backend pada rentang waktu yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Ingress mencatat 40 galat 502 dari 20.000 permintaan saat rilis berlangsung, tingkat kegagalan adalah 0,2 persen; menambahkan jeda preStop hook memangkasnya menjadi 0 persen. Latihan: Hitung persentase tingkat galat apabila tercatat 75 galat 504 dari 25.000 permintaan masuk.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemecahan masalah lapisan Ingress; tidak membahas diagnostik DNS publik ISP.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan Ingress (Bab 7) dengan graceful shutdown (Bab 2).</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan timeout Ingress ke angka ratusan detik untuk menutupi kueri basis data backend yang sangat lambat.</p>
</details>

<details open>
<summary><h3>E. Checklist Diagnostik Cepat Saat Insiden Produksi</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyusun urutan pemeriksaan baku 5 menit pertama saat terjadi gangguan klaster agar tim operasi bertindak tenang dan terstruktur.</p>
<h4>Poin bahasan</h4>
<p>Langkah 1: cek status Node. Langkah 2: cek Pod abnormal. Langkah 3: cek Events dan perubahan rilis terakhir. Langkah 4: cek metrik saturasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Memastikan apakah insiden bertepatan dengan rilis baru mempercepat keputusan rollback dalam hitungan menit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dokumentasikan hasil pemeriksaan awal pada kanal insiden agar tidak ada dua insinyur yang mengulang perintah sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengikuti checklist 4 langkah memangkas waktu triase awal insiden dari rata-rata 16 menit menjadi 4 menit (hemat 75 persen). Latihan: Hitung persentase penghematan waktu triase bila rata-rata 20 menit turun menjadi 5 menit berkat panduan diagnostik baku.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada urutan triase operasional Kubernetes; tidak membahas manajemen komunikasi krisis publik.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh keahlian pemecahan masalah Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan perubahan acak pada banyak objek klaster secara bersamaan sebelum akar masalah berhasil diisolasi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 18: Studi Kasus Orkestrasi Kubernetes di Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep ke dalam kasus nyata skala industri termasuk ketersediaan tinggi control plane, upgrade klaster, dan arsitektur multi-layanan.</p>

<details open>
<summary><h3>A. Arsitektur Microservices E-Commerce Multi-Zona</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Merancang topologi klaster Kubernetes lintas tiga zona ketersediaan untuk menjamin kontinuitas layanan transaksi saat puncak promo.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan node pool umum dan database, HPA untuk layanan API checkout, Ingress TLS terpusat, serta PDB dan anti-affinity.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target ketersediaan bulanan 99,95 persen hanya mengizinkan downtime maksimum sekitar 21,6 menit dalam 30 hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan pemisahan namespace dan kuota antar tim layanan katalog, keranjang, dan pembayaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat trafik promo naik 4 kali lipat (dari 2.000 ke 8.000 req/detik), HPA menaikkan replika checkout dari 6 menjadi 24 Pod secara otomatis dan menjaga latensi P95 tetap di bawah 180 ms. Latihan: Hitung batas downtime maksimum per bulan (30 hari = 43.200 menit) untuk target ketersediaan 99,9 persen dan 99,99 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rancangan klaster aplikasi e-commerce; tidak membahas pengembangan fitur aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan materi Bab 7, Bab 11, Bab 12, dan Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh seluruh beban kerja katalog berat dan layanan pembayaran kritis di satu node pool tanpa isolasi kuota.</p>
</details>

<details open>
<summary><h3>B. Tata Kelola Multi-Tenant dan Isolasi Tim Enterprise</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Mengoperasikan satu klaster bersama bagi banyak tim pengembangan secara aman dengan RBAC, ResourceQuota, dan NetworkPolicy ketat.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan hak akses namespace per tim, pembatasan pemakaian CPU/RAM agar tidak saling mengganggu, serta pelabelan pemilik biaya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kepatuhan isolasi = (Jumlah namespace tim dengan RBAC, Quota, dan NetworkPolicy aktif / Total namespace tim) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Otomatiskan pembuatan namespace baru melalui template GitOps agar seluruh pagar keamanan langsung terpasang sejak hari pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster enterprise melayani 12 tim produk; seluruh 12 namespace dilengkapi RBAC terbatas, ResourceQuota, dan default-deny NetworkPolicy (kepatuhan isolasi 100 persen). Latihan: Hitung persentase kepatuhan bila 14 dari 16 namespace tim sudah memiliki lengkap ketiga kontrol isolasi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tata kelola klaster multi-tim; tidak membahas pengadaan fisik server enterprise.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan kontrol keamanan Bab 11 secara menyeluruh.</p>
<h4>Kesalahan umum</h4>
<p>Membagi satu klaster bersama tanpa ResourceQuota sehingga satu skrip eksperimen menghabiskan RAM seluruh tim lain.</p>
</details>

<details open>
<summary><h3>C. Strategi Upgrade Versi Minor Kubernetes Tanpa Downtime</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Merencanakan siklus peningkatan versi klaster rutin (mengikuti kebijakan dukungan N-2) melalui uji staging, backup etcd, dan drain node bergilir.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan API usang sebelum upgrade, pencadangan snapshot etcd, pembaruan control plane terlebih dahulu, lalu pembaruan worker node pool.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keterlambatan versi di luar jendela dukungan resmi meningkatkan risiko celah keamanan tanpa perbaikan patch.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu uji upgrade pada klaster replika staging sebelum menyentuh klaster produksi utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim meng-upgrade klaster 8 worker node; backup etcd memakan 3 menit, pembaruan control plane 15 menit, dan drain/replace bergilir 8 node memakan 32 menit (total 50 menit tanpa downtime aplikasi). Latihan: Hitung total waktu operasional upgrade untuk 12 worker node jika backup 4 menit, control plane 16 menit, dan 3,5 menit per worker node.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prosedur peningkatan versi Kubernetes; tidak membahas migrasi penyedia cloud.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan PDB (Bab 12) dan drain aman (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Melewati dua versi minor sekaligus dalam satu kali upgrade langsung di produksi tanpa backup etcd.</p>
</details>

<details open>
<summary><h3>D. Pencadangan etcd dan Pemulihan Bencana Klaster</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyusun prosedur cadangan metadata klaster etcd terjadwal serta simulasi pemulihan dari nol untuk menjamin ketahanan terhadap kegagalan total.</p>
<h4>Poin bahasan</h4>
<p>Jadwal snapshot etcd terenkripsi ke penyimpanan luar klaster, verifikasi integritas arsip, dan dokumentasi runbook pemulihan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Recovery Point Objective (RPO) metadata klaster ditentukan oleh interval maksimum antar snapshot etcd yang berhasil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji pemulihan snapshot etcd pada klaster laboratorium minimal satu kali setiap semester.</p>
<h4>Contoh &amp; latihan</h4>
<p>Snapshot etcd berukuran 450 MB diambil setiap 4 jam (6 kali sehari) selama 7 hari menghasilkan 42 berkas dengan total ruang kotor 18,9 GB sebelum kompresi. Latihan: Hitung total ruang kotor untuk snapshot etcd 600 MB setiap 6 jam selama 14 hari.</p>
<h4>Batas Cakupan</h4>
<p>Membahas backup state kontrol klaster; tidak membahas replikasi data aplikasi PVC (Bab 9).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi ketahanan data Bab 9 dan Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan berkas backup etcd di dalam disk node control plane yang sama tanpa salinan di lokasi terpisah.</p>
</details>

<details open>
<summary><h3>E. Perbandingan Managed Kubernetes (EKS/GKE/AKS) vs Self-Managed</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Mengevaluasi pilihan antara layanan klaster terkelola cloud atau instalasi mandiri berdasarkan kapasitas tim dan kepatuhan lokasi data.</p>
<h4>Poin bahasan</h4>
<p>Pembagian tanggung jawab control plane/etcd pada layanan managed dibanding biaya jam rekayasa perawatan pada klaster mandiri.</p>
<h4>Definisi &amp; notasi</h4>
<p>TCO tahunan = Biaya sewa control plane/worker ditambah biaya jam rekayasa pemeliharaan dan upgrade.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih layanan terkelola bila tidak ada kewajiban regulasi ketat yang mengharuskan control plane fisik lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Biaya control plane terkelola sekitar Rp18.000.000 per tahun dengan 40 jam perawatan (Rp10.000.000), total Rp28.000.000. Klaster mandiri butuh 3 VM control plane Rp21.600.000 ditambah 180 jam perawatan (Rp45.000.000), total Rp66.600.000 (layanan terkelola hemat 58 persen). Latihan: Hitung selisih TCO bila layanan terkelola berbiaya Rp15.000.000 ditambah 30 jam (Rp250.000/jam) dibanding mandiri Rp18.000.000 ditambah 120 jam (Rp250.000/jam).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada evaluasi teknis dan TCO operasional klaster; tidak membahas negosiasi kontrak vendor cloud.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan pertimbangan operasional dari Bab 1 hingga Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memilih membangun klaster mandiri hanya untuk menghemat biaya sewa control plane tanpa menghitung beban jam perawatan etcd.</p>
</details>

</details>

<details open>
<summary><h2>Bab 19: Checklist Final, Batas Cakupan, dan Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan daftar periksa kesiapan produksi klaster dan aplikasi Kubernetes, penegasan batas cakupan terhadap Buku 26 (Docker), serta daftar pustaka resmi.</p>

<details open>
<summary><h3>A. Checklist Kesiapan Workload, Probes, dan Resource</h3></summary>
<p><em>Rujukan utama: (Kubernetes Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kubernetes Docs, 2026). Memverifikasi bahwa setiap Deployment dan StatefulSet produksi memiliki spesifikasi lengkap agar tahan terhadap pembaruan dan lonjakan trafik.</p>
<h4>Poin bahasan</h4>
<p>Minimal 2 replika, liveness/readiness/startup probe, requests dan limits valid, graceful shutdown preStop, PDB, dan anti-affinity.</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor kesiapan workload = (Jumlah butir wajib terpenuhi / Total butir wajib) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Integrasikan pemeriksaan butir ini secara otomatis di pipeline sebelum manifes diizinkan masuk ke produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20 butir kesiapan workload, layanan pembayaran memenuhi 19 butir (95 persen) dan hanya perlu menambahkan PDB sebelum rilis besar. Latihan: Hitung skor kesiapan persentase apabila 18 dari 24 butir daftar periksa workload telah terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standar workload Kubernetes; tidak membahas isi Dockerfile atau BuildKit (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar Bab 2, Bab 5, Bab 6, Bab 10, dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Meloloskan Deployment kritis ke produksi dengan 1 replika tunggal tanpa probes atau batas memori.</p>
</details>

<details open>
<summary><h3>B. Checklist Keamanan, Jaringan, Helm, dan Observabilitas</h3></summary>
<p><em>Rujukan utama: (Lukša & Conner, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Lukša & Conner, 2026). Memastikan kontrol RBAC, NetworkPolicy, enkripsi Secret, manajemen rilis Helm, dan pemantauan berbasis SLO telah aktif sebelum operasi penuh.</p>
<h4>Poin bahasan</h4>
<p>Least-privilege RBAC, default-deny NetworkPolicy, Pod Security Restricted, TLS otomatis Ingress, Helm atomic, Prometheus, dan log terpusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kesiapan platform = (Jumlah kontrol keamanan dan observabilitas aktif / Total kontrol standar) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan tinjauan ulang checklist ini setiap kali menambah namespace produksi baru atau setelah upgrade versi minor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 16 kontrol keamanan dan observabilitas, 15 telah terpasang penuh di produksi sehingga kesiapan platform mencapai (15 / 16) dikali 100 persen = 93,75 persen. Latihan: Berapa kontrol tambahan yang harus diselesaikan agar 20 kontrol standar mencapai 100 persen kepatuhan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keamanan dan observabilitas Kubernetes; tidak membahas kontrol keamanan Docker daemon host (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar Bab 7, Bab 8, Bab 11, Bab 13, dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menunda pemasangan RBAC dan NetworkPolicy hingga setelah terjadi insiden kebocoran akses di klaster.</p>
</details>

<details open>
<summary><h3>C. Peta Jalan Adopsi Kubernetes Bertahap bagi Tim</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Menyusun urutan pembelajaran dan migrasi layanan agar tim dapat mengadopsi Kubernetes secara terukur tanpa mengganggu jadwal bisnis.</p>
<h4>Poin bahasan</h4>
<p>Tahap 1: layanan stateless non-kritis. Tahap 2: Helm, observabilitas, dan keamanan namespace. Tahap 3: GitOps, autoscaling, dan layanan kritis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keberhasilan adopsi ditandai penurunan waktu deploy dan stabilitas SLA layanan tanpa peningkatan beban lembur tim.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari satu aplikasi percontohan sederhana untuk mematangkan pola template sebelum memigrasikan sistem inti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam rencana 12 minggu, tim memigrasikan 2 layanan tahap awal pada bulan pertama, 4 layanan pada bulan kedua, dan 6 layanan kritis pada bulan ketiga (total 12 layanan). Latihan: Hitung rata-rata kecepatan migrasi per minggu jika 18 layanan selesai dipindahkan dalam 9 minggu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada urutan adopsi teknis klaster; tidak membahas restrukturisasi organisasi SDM.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi peta jalan CI/CD pada Buku 25 dan Docker pada Buku 26.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan seluruh layanan inti termasuk basis data utama pada minggu pertama saat tim masih mempelajari konsep Pod.</p>
</details>

<details open>
<summary><h3>D. Penegasan Batas Cakupan terhadap Buku 26 (Docker)</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menegaskan pemisahan lingkup antara orkestrasi Kubernetes (Buku 27) dengan dasar kontainerisasi Docker (Buku 26).</p>
<h4>Poin bahasan</h4>
<p>Daftar topik resmi dalam cakupan (Pod, Service, Deployment, Ingress, ConfigMap, Secret, PVC, StatefulSet, RBAC, HPA, Helm, monitoring) dan yang dikecualikan (Docker dasar).</p>
<h4>Definisi &amp; notasi</h4>
<p>Konsep fundamental Docker Engine, Dockerfile, BuildKit, Docker Compose, dan hardening host dibahas secara tuntas pada Buku 26.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arahkan pembaca ke Buku 26 bila masih memerlukan penguatan pembuatan image kontainer sebelum masuk ke orkestrasi klaster.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari total 19 bab dan 97 subbab di buku ini, seluruh 97 subbab (100 persen) berfokus pada orkestrasi dan operasional Kubernetes tanpa mengulang teori dasar Dockerfile Buku 26. Latihan: Kelompokkan 10 kebutuhan proyek Anda untuk menentukan mana yang diselesaikan di Buku 26 (Docker) dan mana di Buku 27 (Kubernetes).</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan batas cakupan resmi Blueprint Buku 27 sesuai katalog.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian trilogi DevOps dan SRE: Buku 25 (CI/CD), Buku 26 (Docker), dan Buku 27 (Kubernetes).</p>
<h4>Kesalahan umum</h4>
<p>Mengulang bab panjang tentang instalasi Docker Desktop dan sintaks dasar COPY/RUN di dalam buku Kubernetes.</p>
</details>

<details open>
<summary><h3>E. Daftar Pustaka Resmi dan Pemetaan Rujukan</h3></summary>
<p><em>Rujukan utama: (Burns dkk., 2022)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Burns dkk., 2022). Merangkum seluruh buku teks dan dokumentasi resmi terverifikasi yang menjadi rujukan pada 19 bab dan 97 subbab Blueprint Buku 27.</p>
<h4>Poin bahasan</h4>
<p>Daftar enam rujukan primer resmi beserta ISBN dan URL terverifikasi yang dirujuk secara konsisten di seluruh buku.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap sitasi pada blok Tujuan menggunakan format penulis-tahun yang cocok tepat dengan daftar pustaka akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan daftar pustaka terverifikasi berikut sebagai acuan penulisan naskah final tanpa menambah rujukan fiktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Blueprint Buku 27 memuat tepat 19 bab dan 97 subbab yang didukung 6 rujukan primer resmi (rata-rata 5,11 subbab per bab). Latihan: Pastikan seluruh sitasi pada 97 subbab tercantum dengan akurat di daftar pustaka bagian akhir dokumen.</p>
<h4>Batas Cakupan</h4>
<p>Membahas indeks referensi resmi Blueprint Buku 27; tidak menambahkan referensi yang belum terverifikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup resmi dokumen Blueprint Buku 27 sebelum tahap produksi naskah.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan tautan situs pribadi tak terverifikasi atau nomor ISBN buku fiktif pada daftar pustaka.</p>
</details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Burns, B., Beda, J., Hightower, K., &amp; Evenson, L. (2022). Kubernetes: Up and Running (3rd ed.). O'Reilly Media. ISBN 978-1-0981-1020-8.</li>
<li>Helm Docs. (2026). Helm Documentation. https://helm.sh/docs/.</li>
<li>Humble, J., &amp; Farley, D. (2010). Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation. Addison-Wesley. ISBN 978-0-321-60191-9.</li>
<li>Kim, G., Humble, J., Debois, P., &amp; Willis, J. (2016). The DevOps Handbook. IT Revolution Press. ISBN 978-1-942788-00-3.</li>
<li>Kubernetes Docs. (2026). Kubernetes Documentation. https://kubernetes.io/docs/concepts/overview/.</li>
<li>Lukša, M., &amp; Conner, K. (2026). Kubernetes in Action (2nd ed.). Manning Publications. ISBN 978-1-6172-9761-8.</li>
</ul>
