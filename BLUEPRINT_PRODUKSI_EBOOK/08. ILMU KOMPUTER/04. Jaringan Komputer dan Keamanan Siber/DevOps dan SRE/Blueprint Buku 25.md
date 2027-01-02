<h1>Blueprint Buku 25 — DevOps: CI/CD dengan Jenkins dan GitHub Actions</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> CI/CD (Jenkins, GitHub Actions, GitLab CI; pipeline: build, test, deploy; rollback); aplikasi (automation, continuous delivery). TIDAK membahas testing (dibahas di Buku 24-29, rumpun Pengujian Perangkat Lunak dan QA).</p>

<details open>
<summary><h2>Bab 1: Fondasi DevOps dan Metrik DORA</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini meletakkan landasan budaya, aliran kerja, dan pengukuran kinerja pengiriman perangkat lunak menggunakan kerangka DORA sebelum masuk ke perancangan pipeline teknis.</p>

<details open>
<summary><h3>A. Budaya DevOps dan Tiga Jalan (The Three Ways)</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menjelaskan prinsip aliran kerja, umpan balik cepat, dan pembelajaran berkelanjutan sebagai fondasi otomasi rilis modern.</p>
<h4>Poin bahasan</h4>
<p>Prinsip First Way (aliran kiri ke kanan), Second Way (umpan balik kanan ke kiri), dan Third Way (eksperimen dan pembelajaran berkesinambungan) dalam organisasi rekayasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lead time alur kerja adalah durasi total dari komitmen kode hingga layanan berjalan di produksi; efisiensi alur adalah rasio waktu kerja aktif terhadap total lead time.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi alur = (Waktu proses aktif / Lead time total) dikali 100 persen. Identifikasi antrean serah terima manual sebelum melakukan otomasi pipeline.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika waktu proses aktif suatu rilis 3,5 jam dan total lead time 28 jam karena menunggu persetujuan manual, efisiensi alur adalah (3,5 / 28) dikali 100 persen = 12,5 persen. Latihan: Hitung efisiensi alur jika waktu aktif 4,2 jam dan waktu tunggu tiket 20,8 jam.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip budaya dan alur DevOps; tidak membahas perancangan struktur organisasi perusahaan atau tata kelola SDM.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan pemilihan tahapan pipeline pada Bab 2 dan pengukuran metrik pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap DevOps hanya sebagai pembelian alat CI/CD tanpa memperbaiki antrean serah terima antar tim.</p>
</details>

<details open>
<summary><h3>B. Metrik Kinerja Pengiriman Perangkat Lunak (DORA)</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Menghitung dan menafsirkan empat metrik utama DORA untuk menilai kecepatan dan stabilitas pengiriman perangkat lunak.</p>
<h4>Poin bahasan</h4>
<p>Deployment frequency, lead time for changes, change failure rate, dan mean time to restore (MTTR) beserta kategori kinerja elite hingga low.</p>
<h4>Definisi &amp; notasi</h4>
<p>Change failure rate = (Jumlah rilis gagal di produksi / Total rilis ke produksi) dikali 100 persen. MTTR = Total waktu pemulihan insiden dibagi jumlah insiden.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung frekuensi rilis, durasi rata-rata perubahan menuju produksi, persentase rilis yang memicu perbaikan darurat, serta rata-rata waktu pemulihan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu kuartal terdapat 40 rilis produksi dan 3 di antaranya memicu rollback, maka change failure rate adalah (3 / 40) dikali 100 persen = 7,5 persen. Latihan: Jika dalam sebulan terjadi 2 insiden produksi dengan durasi pemulihan 18 menit dan 42 menit, hitung nilai MTTR rata-rata.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dan perhitungan empat metrik DORA; tidak membahas audit finansial atau KPI penjualan produk.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan otomatisasi pengumpulan metrik pipeline pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengoptimalkan frekuensi deployment semata dengan mengabaikan lonjakan change failure rate.</p>
</details>

<details open>
<summary><h3>C. Hubungan Stabilitas dan Kecepatan dalam Rilis</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Menganalisis bukti empiris bahwa otomasi rilis meningkatkan kecepatan sekaligus menurunkan risiko kegagalan produksi.</p>
<h4>Poin bahasan</h4>
<p>Ukuran batch kecil, pengurangan variabilitas lingkungan, dan korelasi positif antara deployment otomatis dan stabilitas layanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata risiko per perubahan menurun saat ukuran batch kode diperkecil; waktu ulasan dan isolasi akar masalah tumbuh proporsional terhadap jumlah perubahan per rilis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pecah perubahan fitur besar menjadi potongan kecil yang dapat diintegrasikan setiap hari untuk menekan waktu isolasi galat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim yang merilis 120 baris kode per commit rata-rata memerlukan 15 menit isolasi galat, sedangkan batch 1.200 baris memerlukan 150 menit; pemecahan menjadi 10 batch kecil menurunkan beban isolasi per rilis sebesar 90 persen. Latihan: Jika tim memangkas batch dari 800 baris menjadi 160 baris dan waktu isolasi sebanding lurus, hitung penghematan persentase per rilis.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip statistik ukuran batch dan stabilitas; tidak membahas teknik pengujian unit atau integrasi QA.</p>
<h4>Keterkaitan</h4>
<p>Melatarbelakangi strategi deployment bertahap seperti canary pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan banyak fitur besar dalam satu rilis bulanan dengan asumsi lebih aman dibanding rilis harian kecil.</p>
</details>

<details open>
<summary><h3>D. Peran Manajemen Konfigurasi dan Version Control</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menerapkan penyimpanan seluruh kode aplikasi, skrip build, dan konfigurasi pipeline di dalam sistem kontrol versi tunggal.</p>
<h4>Poin bahasan</h4>
<p>Konsep single source of truth, trunk-based development vs percabangan panjang, serta pelacakan jejak perubahan konfigurasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi yang dapat direproduksi adalah keadaan di mana artefak biner dan konfigurasi lingkungan diturunkan dari hash commit yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan skrip otomasi, variabel template, dan definisi pipeline berdampingan dengan kode aplikasi di repositori Git.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah proyek memiliki 4 layanan mikro dengan 12 berkas konfigurasi per layanan dan 3 berkas pipeline bersama, total berkas terkendali versi adalah (4 dikali 12) + 3 = 51 berkas. Latihan: Hitung jumlah berkas konfigurasi yang harus dipindai jika proyek berkembang menjadi 7 layanan dengan 9 berkas per layanan dan 4 berkas bersama.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan manajemen konfigurasi untuk kebutuhan CI/CD; tidak membahas tutorial dasar perintah Git bagi pemula.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk penulisan Jenkinsfile di Bab 6 dan workflow GitHub Actions di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan variabel lingkungan atau skrip deployment hanya di server lokal tanpa di-commit ke repositori.</p>
</details>

<details open>
<summary><h3>E. Pemetaan Value Stream Menuju Otomasi Pipeline</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menyusun peta aliran nilai dari commit hingga produksi guna menentukan prioritas tahap yang wajib diotomasi lebih dahulu.</p>
<h4>Poin bahasan</h4>
<p>Identifikasi langkah bernilai tambah, langkah menunggu (waste), perhitungan waktu siklus per tahap, dan prioritas hambatan terbesar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase waktu tunggu = (Total durasi antrean / Total waktu siklus) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat waktu proses aktif dan waktu antre di setiap tahap, lalu otomasi hambatan dengan porsi tunggu terbesar lebih dahulu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Alur rilis terdiri atas build 8 menit, tunggu tinjauan 180 menit, pengemasan 6 menit, tunggu server 90 menit, dan deploy 16 menit; total waktu siklus 300 menit dan waktu tunggu 270 menit (90 persen). Latihan: Jika waktu tunggu tinjauan dipangkas dari 180 menit menjadi 30 menit, hitung waktu siklus baru dan persentase penurunan total.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemetaan aliran rilis perangkat lunak; tidak membahas lean manufacturing pada pabrik fisik.</p>
<h4>Keterkaitan</h4>
<p>Dasar perancangan arsitektur tahapan pipeline di Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengotomasi tahap deploy yang hanya memakan 5 menit sementara membiarkan antrean persetujuan manual 3 jam tetap berjalan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 2: Konsep Inti Continuous Integration, Delivery, dan Deployment</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara CI, Continuous Delivery, dan Continuous Deployment serta anatomi deployment pipeline dari sisi rekayasa rilis.</p>

<details open>
<summary><h3>A. Continuous Integration (CI) dan Prinsip Umpan Balik Cepat</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Merancang mekanisme integrasi kode harian yang otomatis mengompilasi dan memverifikasi integritas build dalam waktu singkat.</p>
<h4>Poin bahasan</h4>
<p>Integrasi ke branch utama minimal harian, aturan tidak boleh membiarkan build rusak, serta batas durasi umpan balik awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas waktu CI sehat umumnya di bawah 10 menit agar pengembang segera memperbaiki galat sebelum berpindah tugas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beban runner harian = Jumlah pengembang dikali frekuensi commit harian dikali durasi rata-rata satu build.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tim dengan 8 pengembang rata-rata melakukan 3 commit per hari; jika setiap build memakan 6 menit tanpa paralelisme, total beban runner harian adalah 8 dikali 3 dikali 6 = 144 menit. Latihan: Hitung total menit runner jika tim bertambah menjadi 11 pengembang dengan 2 commit per hari dan durasi build 4,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip integrasi dan pengemasan otomatis; tidak membahas cara menulis kasus pengujian perangkat lunak (Buku 24-29).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar konfigurasi pemicu build pada Bab 7 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan integrasi hanya seminggu sekali sehingga konflik kode menumpuk dan sulit diselesaikan.</p>
</details>

<details open>
<summary><h3>B. Continuous Delivery versus Continuous Deployment</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Membedakan mekanisme rilis siap produksi dengan persetujuan manual dan rilis otomatis penuh langsung ke pengguna akhir.</p>
<h4>Poin bahasan</h4>
<p>Persamaan artefak teruji, peran gerbang persetujuan bisnis (approval gate), dan kriteria kesiapan organisasi untuk beralih ke Continuous Deployment.</p>
<h4>Definisi &amp; notasi</h4>
<p>Continuous Delivery berarti setiap commit yang lolos pipeline siap dirilis kapan saja; Continuous Deployment meniadakan intervensi manual menuju produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi dampak waktu tunggu persetujuan = Jumlah rilis bulanan dikali durasi rata-rata persetujuan manual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika organisasi menyisipkan persetujuan manual rata-rata 4,5 jam untuk 20 rilis per bulan, penundaan kumulatif adalah 20 dikali 4,5 = 90 jam per bulan. Latihan: Hitung jam yang dihemat dalam setahun bila 12 rilis per bulan beralih dari persetujuan 2,25 jam ke deployment otomatis penuh.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model pengiriman perangkat lunak; tidak membahas kebijakan manajemen produk atau perjanjian komersial pelanggan.</p>
<h4>Keterkaitan</h4>
<p>Diaplikasikan pada mekanisme persetujuan lingkungan di Bab 11 dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Continuous Delivery sama dengan Continuous Deployment padahal dampak risiko operasional dan persyaratannya berbeda.</p>
</details>

<details open>
<summary><h3>C. Anatomi Deployment Pipeline</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menyusun urutan tahap pipeline baku yang memisahkan verifikasi cepat, pengemasan artefak, staging, dan rilis produksi.</p>
<h4>Poin bahasan</h4>
<p>Tahap commit, tahap build dan pemaketan, tahap gerbang verifikasi otomatis, tahap staging, dan tahap deploy produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pipeline dinyatakan build-once-deploy-many apabila artefak biner yang sama persis dipromosikan antar lingkungan tanpa kompilasi ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hemat waktu build = (Jumlah lingkungan - 1) dikali durasi kompilasi satu kali per rilis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan build ulang di 3 lingkungan masing-masing 7 menit, total waktu build adalah 21 menit; dengan build-once-deploy-many, build hanya 7 menit sehingga menghemat 14 menit (66,7 persen). Latihan: Hitung waktu yang dihemat per rilis jika proyek memiliki 4 lingkungan dan waktu kompilasi 9,5 menit per lingkungan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur alur pipeline umum; tidak membahas implementasi skrip pengujian fungsional atau uji beban QA.</p>
<h4>Keterkaitan</h4>
<p>Diterjemahkan menjadi sintaks Jenkinsfile di Bab 6 dan alur GitHub Actions di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan kompilasi ulang kode sumber di server produksi sehingga artefak berbeda dari yang diverifikasi di staging.</p>
</details>

<details open>
<summary><h3>D. Prinsip Build Once, Deploy Many</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menjamin konsistensi biner dan kemudahan pelacakan melalui pemisahan tegas antara artefak aplikasi dan konfigurasi lingkungan.</p>
<h4>Poin bahasan</h4>
<p>Immutable artifact, injeksi variabel saat runtime, serta identifikasi artefak berbasis checksum SHA-256 atau digest kontainer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas artefak unik = repositori ditambah nama paket ditambah tag versi atau digest kriptografi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total transfer jaringan rilis = Jumlah klaster target dikali ukuran terkompresi artefak yang ditarik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi didistribusikan ke 5 klaster regional; jika ukuran image kontainer 180 MB dan diunduh tanpa cache dari registry, total transfer adalah 5 dikali 180 = 900 MB per rilis. Latihan: Jika kompresi lapisan memangkas ukuran unduhan menjadi 115 MB per klaster, hitung total penghematan transfer untuk 6 klaster.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada imutabilitas artefak rilis; tidak membahas desain arsitektur basis data.</p>
<h4>Keterkaitan</h4>
<p>Mendukung manajemen image kontainer di Bab 4 dan rollback berbasis digest di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyematkan alamat API staging atau produksi secara langsung ke dalam berkas biner saat tahap kompilasi.</p>
</details>

<details open>
<summary><h3>E. Manajemen Pemicu Pipeline dan Branch Strategy</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menentukan strategi pemicu otomatis pipeline berdasarkan peristiwa repositori agar sumber daya komputasi tetap efisien.</p>
<h4>Poin bahasan</h4>
<p>Pemicu push, pull request, tag rilis, cron terjadwal, serta filter jalur berkas (path filter) agar perubahan dokumentasi tidak memicu build penuh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio penghematan runner = (Build yang dilewati berkat filter jalur / Total peristiwa push) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan filter paths pada setiap workflow untuk mengecualikan direktori dokumentasi dan aset statis non-kode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 200 push bulanan, 45 push hanya mengubah berkas dokumentasi; dengan path filter, jumlah build turun menjadi 155 dan menghemat 22,5 persen eksekusi runner. Latihan: Jika 160 push terjadi dalam sebulan dan 28 hanya menyentuh folder dokumentasi, hitung persentase eksekusi yang berhasil dihemat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas aturan pemicu CI/CD tingkat repositori; tidak membahas manajemen tugas proyek atau papan kanban.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan secara praktis melalui webhook di Bab 7 dan pemicu workflow di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan seluruh tahap deployment berat setiap kali ada perubahan kecil pada berkas README.</p>
</details>

</details>

<details open>
<summary><h2>Bab 3: Otomasi Build, Manajemen Dependensi, dan Semantic Versioning</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme build yang deterministik, penguncian dependensi, serta penomoran versi semantik untuk menjaga keterulangan artefak.</p>

<details open>
<summary><h3>A. Build Deterministik dan Reproducible Builds</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Merancang proses kompilasi yang menghasilkan artefak identik secara bit-for-bit kapan pun dijalankan ulang dari commit yang sama.</p>
<h4>Poin bahasan</h4>
<p>Penyeragaman versi kompiler, penghapusan timestamp acak pada metadata biner, dan penggunaan berkas pengunci lingkungan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi determinisme dilakukan dengan membandingkan nilai hash SHA-256 antara dua hasil build terpisah dari commit yang identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat determinisme = (Jumlah pasangan build ber-hash identik / Total percobaan build ulang) dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim melakukan 15 uji build ulang; jika 12 menghasilkan hash identik dan 3 berbeda karena timestamp tertanam, tingkat determinisme awal adalah (12 / 15) dikali 100 persen = 80 persen. Latihan: Hitung berapa build identik yang dibutuhkan dari 25 percobaan agar tingkat determinisme mencapai minimal 92 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsistensi proses build untuk CI/CD; tidak membahas optimasi algoritma kompiler tingkat rendah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi manajemen paket pada subbab berikutnya dan strategi image kontainer Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rentang versi terbuka pada alat build sehingga hasil kompilasi berubah sendiri bulan berikutnya.</p>
</details>

<details open>
<summary><h3>B. Manajemen Dependensi dan Lockfile</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengelola pustaka pihak ketiga secara aman melalui berkas lockfile dan repositori cermin (mirror) internal.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan berkas manifes dan lockfile, resolusi versi transitif, serta strategi cache dependensi agar tahap build cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu unduh = Durasi instalasi dingin dikurangi durasi instalasi dengan cache hangat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kunci cache harus memasukkan nilai hash dari berkas lockfile agar otomatis terbarui ketika dependensi berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Instalasi dependensi tanpa cache memakan 145 detik; dengan cache lockfile durasi turun menjadi 28 detik, menghemat 117 detik (80,7 persen) per job build. Latihan: Hitung total waktu yang dihemat dalam 60 job jika durasi turun dari 110 detik menjadi 22 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengelolaan dependensi di pipeline; tidak membahas lisensi hukum kode sumber terbuka secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemindaian keamanan dependensi (SCA) pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Tidak meng-commit berkas lockfile ke repositori sehingga instalasi di runner berbeda dengan mesin pengembang.</p>
</details>

<details open>
<summary><h3>C. Semantic Versioning (SemVer) untuk Artefak Rilis</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menerapkan aturan penomoran versi MAJOR.MINOR.PATCH guna mengomunikasikan kompatibilitas antar rilis secara jelas.</p>
<h4>Poin bahasan</h4>
<p>Aturan kenaikan angka MAJOR untuk perubahan breaking, MINOR untuk fitur kompatibel ke belakang, dan PATCH untuk perbaikan bug.</p>
<h4>Definisi &amp; notasi</h4>
<p>Format standar SemVer adalah X.Y.Z dengan X, Y, dan Z bilangan bulat non-negatif tanpa nol di depan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat MAJOR naik, atur ulang MINOR dan PATCH ke 0; saat MINOR naik, atur ulang PATCH ke 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan berversi 2.4.1 mengalami 3 rilis perbaikan bug dan 2 rilis fitur baru tanpa perubahan breaking; versi barunya menjadi 2.6.0. Latihan: Tentukan versi akhir layanan dari 1.8.3 setelah 1 perubahan breaking, 2 penambahan fitur kompatibel, dan 4 perbaikan bug.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konvensi penomoran artefak rilis; tidak membahas penjadwalan roadmap produk.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada otomasi pembuatan tag dan rilis di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan angka PATCH untuk perubahan API yang memutus kompatibilitas klien lama.</p>
</details>

<details open>
<summary><h3>D. Strategi Branching untuk Rilis Otomatis</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Memilih pola percabangan yang mendukung integrasi cepat seperti trunk-based development atau rilis berbasis tag.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan beban penggabungan cabang berumur panjang dibanding cabang fitur pendek (kurang dari 2 hari) serta peran feature toggle.</p>
<h4>Definisi &amp; notasi</h4>
<p>Risiko konflik penggabungan meningkat eksponensial seiring bertambahnya usia cabang paralel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total waktu gabung = Jumlah cabang dikali rata-rata waktu penyelesaian konflik per cabang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim memiliki 5 cabang fitur berumur rata-rata 1 hari dengan waktu gabung 10 menit per cabang (total 50 menit), dibandingkan 2 cabang berumur 14 hari dengan waktu gabung 140 menit per cabang (total 280 menit). Latihan: Hitung selisih waktu penggabungan bulanan antara 16 cabang pendek (8 menit) dan 4 cabang panjang (95 menit).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dampak strategi cabang terhadap pipeline CI/CD; tidak membahas pelatihan Git antarmuka GUI.</p>
<h4>Keterkaitan</h4>
<p>Menentukan desain kondisi pemicu pada Bab 6 dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan cabang integrasi berlapis yang menunda pendeteksian konflik hingga akhir sprint.</p>
</details>

<details open>
<summary><h3>E. Penghasilan Metadata Build dan Changelog Otomatis</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mengotomasi pencatatan riwayat perubahan, hash commit, waktu kompilasi, dan identitas pelaku rilis pada setiap artefak.</p>
<h4>Poin bahasan</h4>
<p>Conventional commits, penyematan label metadata OCI pada artefak, dan penyusunan catatan rilis otomatis saat tag dibuat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio keterlacakan = (Artefak produksi yang memiliki commit SHA dan tag valid / Total artefak produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Wajibkan penyisipan commit SHA, tanggal build, dan tautan run pipeline pada setiap artefak biner maupun image.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 32 artefak yang berjalan di produksi, 30 memuat label commit SHA dan versi SemVer; keterlacakan saat ini adalah (30 / 32) dikali 100 persen = 93,75 persen. Latihan: Jika sebuah klaster menjalankan 40 artefak dan 36 memiliki metadata lengkap, hitung berapa artefak lagi yang perlu dilengkapi agar mencapai 100 persen.</p>
<h4>Batas Cakupan</h4>
<p>Membahas otomatisasi catatan rilis teknis; tidak membahas penulisan materi pemasaran produk.</p>
<h4>Keterkaitan</h4>
<p>Mendukung jejak audit kepatuhan pada Bab 17 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menghasilkan artefak produksi tanpa metadata versi sehingga tim operasi bingung melacak asal kode saat insiden.</p>
</details>

</details>

<details open>
<summary><h2>Bab 4: Pengemasan Artefak, Kontainerisasi, dan Registry</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengemasan hasil build menjadi image kontainer yang ramping, aman, serta tata kelola penyimpanannya di container registry.</p>

<details open>
<summary><h3>A. Multi-Stage Build untuk Image Kontainer Ramping</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Memisahkan tahap kompilasi dan tahap eksekusi di dalam berkas definisi kontainer agar ukuran image akhir minimal.</p>
<h4>Poin bahasan</h4>
<p>Lapisan builder versus lapisan runtime, pembuangan alat kompilasi, dan pengaruh ukuran image terhadap waktu deploy.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase penyusutan = ((Ukuran awal - Ukuran akhir) / Ukuran awal) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompilasi biner di tahap builder lalu salin hanya biner hasil akhir ke image dasar minimal seperti distroless atau alpine.</p>
<h4>Contoh &amp; latihan</h4>
<p>Image tunggal berukuran 840 MB dipangkas menggunakan multi-stage build menjadi 63 MB; penyusutannya adalah ((840 - 63) / 840) dikali 100 persen = 92,5 persen. Latihan: Hitung persentase penyusutan bila image turun dari 620 MB menjadi 93 MB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi image untuk pipeline CI/CD; tidak membahas orkestrasi jaringan kontainer secara menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan dalam langkah pengemasan Jenkins (Bab 6) dan GitHub Actions (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Menyertakan SDK penuh, kode sumber mentah, dan berkas cache di dalam image produksi.</p>
</details>

<details open>
<summary><h3>B. Optimasi Cache Lapisan Build Kontainer</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mengatur urutan instruksi pembangunan image agar lapisan yang jarang berubah dapat digunakan kembali oleh cache runner.</p>
<h4>Poin bahasan</h4>
<p>Prinsip mengurutkan instruksi dari yang paling stabil ke paling dinamis, pemisahan penyalinan manifes dependensi dan kode sumber.</p>
<h4>Definisi &amp; notasi</h4>
<p>Percepatan build = Waktu build tanpa cache dibagi waktu build dengan cache lapisan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Salin berkas manifes dan lockfile terlebih dahulu, jalankan instalasi dependensi, baru salin seluruh kode sumber aplikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Waktu pembangunan image turun dari 240 detik menjadi 40 detik berkat penataan urutan salin dependensi; percepatan yang dicapai adalah 240 / 40 = 6 kali lipat. Latihan: Jika waktu build awal 180 detik dan setelah optimasi cache menjadi 36 detik, hitung faktor percepatannya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tata letak lapisan untuk kecepatan CI; tidak membahas perbandingan kernel sistem operasi container host.</p>
<h4>Keterkaitan</h4>
<p>Mengoptimalkan runner cache pada Bab 10 dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin seluruh kode sumber sebelum perintah instalasi dependensi sehingga cache selalu gugur setiap commit.</p>
</details>

<details open>
<summary><h3>C. Konvensi Tagging dan Digest Kriptografi</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menetapkan aturan penamaan tag yang mencegah penimpaan tak sengaja serta memanfaatkan digest sebagai acuan deployment.</p>
<h4>Poin bahasan</h4>
<p>Bahaya tag mutable seperti latest, penggunaan tag kombinasi versi dan SHA pendek, serta imutabilitas digest SHA-256.</p>
<h4>Definisi &amp; notasi</h4>
<p>Referensi deployment teraman memakai pola nama-image diikuti tanda at dan string sha256 lengkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan tag berbasis versi dan SHA commit di registry, lalu resolve ke digest sebelum diterapkan ke lingkungan produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu rilis memicu pembaruan di 18 pod aplikasi dengan tag latest yang berbeda isi antar node, ambiguitas versi muncul; penggunaan digest unik menurunkan ambiguitas menjadi 0 persen. Latihan: Hitung jumlah kombinasi tag unik yang tersimpan jika 12 layanan masing-masing menyimpan 8 tag versi dan 4 tag commit selama sebulan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada integritas identitas artefak di registry; tidak membahas kriptografi teori bilangan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi mekanisme rollback akurat pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan tag latest untuk produksi sehingga proses rollback tidak dapat memastikan biner sebelumnya.</p>
</details>

<details open>
<summary><h3>D. Tata Kelola Container Registry dan Retensi</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Merancang kebijakan penyimpanan, replikasi geografis, dan pembersihan otomatis image lama guna menekan biaya storage.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan registry staging dan produksi, kebijakan kedaluwarsa (lifecycle policy), dan pembatasan kuota per proyek.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kebutuhan kapasitas = Jumlah rilis per hari dikali ukuran image unik rata-rata dikali lama retensi dalam hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan aturan penghapusan otomatis untuk tag sementara tanpa membuang tag yang sedang berjalan di produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Layanan menghasilkan 4 image unik per hari berukuran 120 MB dengan retensi 30 hari; total ruang penyimpanan bersih adalah 4 dikali 120 dikali 30 = 14.400 MB (14,4 GB). Latihan: Hitung kapasitas penyimpanan yang dibutuhkan untuk 6 image harian berukuran 95 MB dengan retensi 45 hari.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kapasitas dan kebijakan retensi artefak; tidak membahas konfigurasi penyedia cloud spesifik.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan manajemen keamanan akses registry pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan semua tag uji coba menumpuk selamanya tanpa kebijakan pembersihan otomatis.</p>
</details>

<details open>
<summary><h3>E. Penandatanganan Artefak dan Verifikasi Provenance</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Membubuhkan tanda tangan digital pada artefak hasil pipeline untuk memastikan hanya biner sah yang boleh berjalan di produksi.</p>
<h4>Poin bahasan</h4>
<p>Konsep provenance build, verifikasi integritas sebelum deploy, dan pencegahan injeksi image ilegal di jalur distribusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat cakupan tanda tangan = (Image produksi bertanda tangan valid / Total image produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Integrasikan langkah penandatanganan otomatis pasca-push ke registry dan aktifkan penolakan image tak bertanda tangan di klaster.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu klaster memuat 25 image aktif dan 22 di antaranya telah terverifikasi tanda tangan digitalnya; cakupan saat ini adalah (22 / 25) dikali 100 persen = 88 persen. Latihan: Jika ada 50 image aktif dan kebijakan menuntut minimal 96 persen terverifikasi, hitung jumlah minimal image yang harus ditandatangani.</p>
<h4>Batas Cakupan</h4>
<p>Membahas integritas rantai pasok artefak di pipeline; tidak membahas sistem PKI korporasi secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kontrol keamanan rantai pasok pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan klaster produksi menarik image dari registry publik tanpa pemeriksaan tanda tangan atau asal build.</p>
</details>

<details open>
<summary><h3>F. Pengemasan Artefak Non-Kontainer (JAR, Wheel, Tarball)</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengelola pengemasan aplikasi desktop, pustaka, dan layanan non-kontainer agar tetap konsisten dalam repositori artefak.</p>
<h4>Poin bahasan</h4>
<p>Format paket standar lintas ekosistem, penyertaan berkas checksum pendamping, dan pemisahan rilis snapshot dengan rilis final.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio ukuran kompresi = (Ukuran mentah - Ukuran arsip terkompresi) dibagi ukuran mentah dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hasilkan berkas checksum SHA-256 pendamping untuk setiap paket rilis sebelum diunggah ke repositori artefak internal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu berkas bundel biner dan aset statis berukuran 96 MB terkompresi menjadi 36 MB dalam format tarball; rasio kompresi adalah ((96 - 36) / 96) dikali 100 persen = 62,5 persen. Latihan: Hitung rasio kompresi untuk artefak pustaka yang turun dari 50 MB menjadi 19 MB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengemasan dan checksum untuk distribusi; tidak membahas rincian pembuatan installer GUI sistem operasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif kontainerisasi pada lingkungan Jenkins klasik di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengunggah biner hasil build manual dari laptop pengembang tanpa melalui runner CI resmi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 5: Arsitektur dan Instalasi Jenkins (Controller-Agent)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen arsitektur Jenkins modern, perencanaan kapasitas sumber daya, dan tata kelola plugin agar server stabil.</p>

<details open>
<summary><h3>A. Peran Controller dan Distributed Agent pada Jenkins</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Memisahkan peran penjadwalan tugas pada Jenkins controller dari eksekusi beban kerja build pada node agent.</p>
<h4>Poin bahasan</h4>
<p>Fungsi controller sebagai orkestrator UI dan konfigurasi, isolasi eksekusi di agent, serta pelabelan kemampuan node.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas paralel total adalah penjumlahan executor pada seluruh agent aktif tanpa membebani controller (jumlah executor controller = 0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur jumlah executor di controller menjadi nol dan distribusikan seluruh job ke agent berlabel sesuai kebutuhan runtime.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tersedia 4 agent masing-masing memiliki 3 executor, total job paralel maksimum adalah 4 dikali 3 = 12 job bersamaan. Latihan: Hitung jumlah agent minimum yang dibutuhkan untuk menangani 20 job paralel jika setiap agent dibatasi 4 executor.</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur controller-agent Jenkins; tidak membahas pengaturan firewall jaringan korporasi secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Dasar konfigurasi agent dinamis pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan build berat langsung di node controller sehingga antarmuka web membeku dan seluruh jadwal macet.</p>
</details>

<details open>
<summary><h3>B. Perencanaan Kapasitas CPU, RAM, dan Ruang Disk</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menghitung kebutuhan perangkat keras dasar untuk controller dan agent sesuai frekuensi build harian tim.</p>
<h4>Poin bahasan</h4>
<p>Alokasi heap JVM untuk controller, kebutuhan IOPS disk untuk ruang kerja (workspace), serta buffer ruang simpan artefak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kebutuhan RAM agent total = (Jumlah executor dikali RAM per job) ditambah overhead sistem operasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur konsumsi puncak per jenis job terlebih dahulu, lalu tambahkan cadangan 25 persen untuk lonjakan antrean rilis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah agent menjalankan 4 executor dengan konsumsi rata-rata 1,5 GB per job dan overhead OS 2 GB; total RAM minimal adalah (4 dikali 1,5) + 2 = 8 GB. Latihan: Hitung kebutuhan RAM agent untuk 6 executor dengan konsumsi 1,25 GB per job dan overhead OS 2,5 GB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada estimasi kapasitas build server; tidak membahas pengadaan perangkat keras server pusat data.</p>
<h4>Keterkaitan</h4>
<p>Menentukan strategi penskalaan otomatis dan pemeliharaan pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan disk kecil tanpa pembersihan workspace sehingga agent gagal build karena kehabisan ruang.</p>
</details>

<details open>
<summary><h3>C. Manajemen Plugin dan Pembaruan Keamanan Jenkins</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menekan risiko konflik versi dan celah keamanan melalui pemilihan plugin seminimal mungkin dan jadwal pembaruan rutin.</p>
<h4>Poin bahasan</h4>
<p>Daftar plugin inti, pemantauan kompatibilitas sebelum upgrade LTS, serta strategi uji coba pembaruan di server staging.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat pengurangan permukaan serangan = ((Plugin awal - Plugin akhir) / Plugin awal) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit daftar plugin setiap kuartal dan hapus plugin yang tidak lagi direferensikan oleh job aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim menurunkan jumlah plugin dari 120 menjadi 78 setelah menghapus plugin usang; pengurangan permukaan serangan adalah ((120 - 78) / 120) dikali 100 persen = 35 persen. Latihan: Jika server memiliki 90 plugin dan 18 tidak lagi terpakai, hitung persentase pengurangan setelah pembersihan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tata kelola plugin Jenkins; tidak membahas pemrograman ekstensi Java Jenkins.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan pencadangan dan pembaruan JCasC pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memasang puluhan plugin eksperimental langsung di produksi tanpa meninjau kompatibilitas versi LTS.</p>
</details>

<details open>
<summary><h3>D. Autentikasi, Otorisasi Berbasis Peran, dan Kredensial</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Mengamankan akses pengguna dan rahasia pipeline menggunakan kontrol akses berbasis peran (RBAC) dan penyimpanan kredensial terenkripsi.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan peran admin, pengembang, dan peninjau baca-saja; pengelolaan token API dan kunci SSH di credential store.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip hak istimewa minimal (least privilege): setiap job hanya diberi akses ke kredensial folder yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan kredensial berdasarkan folder proyek sehingga job dari satu tim tidak dapat membaca rahasia tim lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 45 akun pengguna Jenkins, 3 akun ditetapkan sebagai admin penuh, 30 sebagai pengembang, dan 12 sebagai peninjau baca-saja; rasio akun berhak admin adalah (3 / 45) dikali 100 persen = 6,67 persen. Latihan: Hitung persentase akun admin jika terdapat 2 admin di antara 40 total pengguna.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol akses internal Jenkins; tidak membahas konfigurasi server LDAP perusahaan secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi keamanan rahasia lintas platform pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan hak administrator penuh kepada seluruh anggota tim pengembang agar tidak repot mengatur peran.</p>
</details>

<details open>
<summary><h3>E. Strategi Direktori Home dan Pembersihan Workspace</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menjaga performa I/O disk Jenkins melalui pengaturan direktori kerja dan penjadwalan penghapusan berkas sementara otomatis.</p>
<h4>Poin bahasan</h4>
<p>Struktur direktori JENKINS_HOME, kebijakan discard old builds, serta pembersihan workspace pasca-eksekusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pertumbuhan disk harian = Rata-rata ukuran workspace dikali jumlah build harian tanpa pembersihan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang kebijakan pembuangan riwayat build lama dan hapus ruang kerja otomatis di blok cleanup setiap selesai job.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 25 build harian masing-masing menyisakan 400 MB berkas sementara, tanpa pembersihan disk akan terisi 10.000 MB (10 GB) per hari atau 300 GB dalam 30 hari. Latihan: Hitung penghematan disk bulanan jika kebijakan retensi memangkas sisa rata-rata per build menjadi 120 MB untuk 20 build harian.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kebersihan penyimpanan lokal Jenkins; tidak membahas teknologi penyimpanan blok SAN.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prosedur pemeliharaan rutin controller pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan ribuan riwayat artefak biner besar langsung di disk lokal controller alih-alih di registry eksternal.</p>
</details>

</details>

<details open>
<summary><h2>Bab 6: Jenkinsfile dan Declarative Pipeline</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penulisan pipeline sebagai kode di Jenkins menggunakan sintaks Declarative yang terstruktur, mudah diaudit, dan dapat digunakan ulang.</p>

<details open>
<summary><h3>A. Struktur Blok Declarative Pipeline (agent, stages, steps)</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menyusun kerangka berkas Jenkinsfile berbasis blok deklaratif untuk mendefinisikan urutan eksekusi build secara jelas.</p>
<h4>Poin bahasan</h4>
<p>Hirarki blok pipeline, pemilihan node melalui blok agent, definisi daftar stages, serta pemisahan perintah di dalam steps.</p>
<h4>Definisi &amp; notasi</h4>
<p>Declarative Pipeline memvalidasi struktur berkas lebih awal sebelum eksekusi dimulai, sehingga kesalahan sintaks tertangkap seketika.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total tindakan = (Jumlah stage dikali rata-rata step per stage) ditambah perintah blok post.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Jenkinsfile memiliki 5 stage dengan rata-rata 4 step per stage dan 2 perintah pasca-eksekusi; total tindakan terdefinisi adalah (5 dikali 4) + 2 = 22 langkah. Latihan: Hitung total langkah terdefinisi jika pipeline terdiri atas 6 stage dengan masing-masing 3 step dan 4 kondisi blok post.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur Declarative Pipeline; tidak membahas penulisan skrip Groovy berorientasi objek kompleks.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar penggunaan stage paralel dan shared library di subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menulis logika percabangan panjang di dalam satu blok shell tunggal tanpa memecahnya ke stage yang terukur.</p>
</details>

<details open>
<summary><h3>B. Blok post, Penanganan Kegagalan, dan Notifikasi Status</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Mengonfigurasi tindakan pasca-build seperti pembersihan berkas, pengumpulan log, dan pengiriman notifikasi berdasarkan status akhir.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan kondisi always, success, failure, unstable, dan cleanup untuk menjaga konsistensi umpan balik tim.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan evaluasi selalu mengeksekusi kondisi status spesifik sebelum menjalankan pembersihan akhir pada blok cleanup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase notifikasi darurat = (Jumlah build failure / Total eksekusi build) dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika dalam 50 eksekusi mingguan terdapat 42 sukses, 5 gagal, dan 3 tidak stabil, notifikasi darurat failure hanya terkirim pada 10 persen eksekusi sehingga mengurangi kelelahan peringatan. Latihan: Dari 80 eksekusi bulanan dengan 68 sukses dan 12 gagal, hitung persentase penghematan notifikasi bila peringatan hanya dikirim saat gagal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penanganan hasil eksekusi Jenkins; tidak membahas integrasi sistem tiket layanan pelanggan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi otomatisasi peringatan ChatOps pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengirimkan notifikasi email kepada seluruh tim setiap kali build sukses sehingga peringatan kegagalan penting tenggelam.</p>
</details>

<details open>
<summary><h3>C. Parameterisasi Build dan Variabel Lingkungan</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Membangun pipeline fleksibel yang menerima masukan saat eksekusi melalui parameter bertipe serta injeksi variabel lingkungan yang aman.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan parameter string, boolean, dan choice; perbedaan variabel lingkungan global dan lokal per stage.</p>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kredensial wajib diikat memakai pengikatan khusus agar nilainya otomatis disamarkan pada log konsol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan berkas definisi = ((Jumlah job awal - Jumlah pipeline berparameter) / Jumlah job awal) dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu pipeline berparameter tunggal menggantikan 6 job terpisah untuk 3 layanan dan 2 lingkungan; pengurangan beban pemeliharaan berkas definisi mencapai ((6 - 1) / 6) dikali 100 persen = 83,3 persen. Latihan: Hitung persentase pengurangan definisi job bila 12 job layanan yang identik disatukan menjadi 2 pipeline berparameter.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada parameter dan variabel runtime Jenkins; tidak membahas manajemen secret berbasis Vault (Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Memfasilitasi pemilihan target lingkungan saat deployment pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menanamkan kata sandi atau token produksi di dalam nilai default parameter string.</p>
</details>

<details open>
<summary><h3>D. Eksekusi Paralel dan Pengendalian Waktu Tunggu (Timeout)</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Mempercepat durasi total pipeline dengan menjalankan stage independen secara paralel dan memasang batas waktu eksekusi.</p>
<h4>Poin bahasan</h4>
<p>Aturan failFast pada blok paralel, pembatasan timeout untuk mencegah proses menggantung, dan estimasi jalur kritis (critical path).</p>
<h4>Definisi &amp; notasi</h4>
<p>Durasi blok paralel = Nilai maksimum dari durasi setiap cabang yang berjalan bersamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hemat waktu paralel = Jumlah seluruh durasi cabang dikurangi durasi cabang terlama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga stage independen masing-masing berdurasi 4 menit, 7 menit, dan 5 menit; jika dijalankan berurutan total 16 menit, sedangkan paralel memakan 7 menit (hemat 9 menit atau 56,25 persen). Latihan: Hitung penghematan waktu jika empat stage berdurasi 3, 5, 8, dan 6 menit dijalankan secara paralel dibanding berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas optimasi paralelisme stage Jenkins; tidak membahas pemrograman multithreading aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan strategi matriks eksekusi GitHub Actions pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan build tanpa timeout sehingga proses yang macet menghabiskan seluruh slot executor semalaman.</p>
</details>

<details open>
<summary><h3>E. Shared Libraries dan Standarisasi Pipeline Organisasi</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Memusatkan fungsi build dan pola rilis berulang ke dalam Jenkins Shared Library agar puluhan repositori mengikuti standar yang sama.</p>
<h4>Poin bahasan</h4>
<p>Struktur direktori vars dan resources, penandaan versi pustaka agar perubahan tidak merusak pipeline lama, serta pengujian perubahan pustaka.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio duplikasi berkurang dari N berkas Jenkinsfile penuh menjadi N pemanggilan ringkas ditambah 1 repositori pustaka pusat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total baris terpelihara = (N dikali baris pemanggil) ditambah baris pustaka pusat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim mengelola 20 layanan mikro; jika setiap Jenkinsfile awalnya 180 baris (total 3.600 baris) dan disederhanakan menjadi 25 baris dengan 1 pustaka pusat 220 baris, total baris terpelihara turun menjadi 720 baris (hemat 80 persen). Latihan: Hitung penghematan persentase baris kode pipeline untuk 15 layanan yang turun dari 150 baris menjadi 30 baris dengan pustaka pusat 300 baris.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada reusabilitas pipeline di Jenkins; tidak membahas pengembangan pustaka aplikasi bisnis.</p>
<h4>Keterkaitan</h4>
<p>Setara dengan konsep reusable workflows pada GitHub Actions (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Memaksa seluruh repositori mengacu pada cabang utama pustaka tanpa tag versi sehingga satu perubahan memecahkan puluhan build sekaligus.</p>
</details>

</details>

<details open>
<summary><h2>Bab 7: Agen Dinamis, Webhook, dan Multibranch Pipeline di Jenkins</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas integrasi repositori otomatis lewat webhook, penskalaan agen berbasis kontainer, dan pengelolaan multi-cabang secara otomatis.</p>

<details open>
<summary><h3>A. Integrasi Webhook Repositori dan Pemicu Otomatis</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Mengganti metode polling berkala yang boros sumber daya dengan pemicu webhook instan setiap terjadi push atau pull request.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan beban polling periodik vs webhook berbasis peristiwa, verifikasi tanda tangan payload webhook, dan pengamanan endpoint masuk.</p>
<h4>Definisi &amp; notasi</h4>
<p>Latensi pemicu rata-rata pada polling = Setengah dari interval jadwal polling; pada webhook mendekati nol detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Permintaan polling per jam = Jumlah repositori dikali (60 / interval menit).</p>
<h4>Contoh &amp; latihan</h4>
<p>Server yang mem-poll 30 repositori setiap 2 menit menghasilkan (30 dikali 30) = 900 permintaan HTTP kosong per jam; beralih ke webhook memangkas permintaan hingga hanya saat ada push (45 permintaan per jam, hemat 95 persen). Latihan: Hitung jumlah permintaan HTTP per jam pada sistem polling 40 repositori dengan interval 3 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konfigurasi pemicu Git ke Jenkins; tidak membahas arsitektur API gateway aplikasi publik.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan pemicu event bawaan pada GitHub Actions (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan endpoint webhook terbuka tanpa secret token sehingga pihak luar dapat memicu build palsu.</p>
</details>

<details open>
<summary><h3>B. Multibranch Pipeline dan Penemuan Cabang Otomatis</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Mengotomasi pembuatan dan penghapusan job Jenkins mengikuti siklus hidup cabang dan pull request di repositori.</p>
<h4>Poin bahasan</h4>
<p>Aturan pemindaian cabang, strategi penghapusan job cabang yang sudah digabung, serta isolasi antrean build per cabang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Beban aktif job = Jumlah cabang terbuka yang memuat berkas Jenkinsfile valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sisa job aktif = Jumlah cabang awal dikurangi cabang yang sudah digabung dan dibersihkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 18 cabang aktif, 5 cabang telah selesai digabung minggu lalu namun belum dibersihkan; penerapan kebijakan pembersihan memangkas jumlah job aktif menjadi 13 (pengurangan 27,8 persen). Latihan: Hitung jumlah job yang tersisa bila 24 cabang aktif dibersihkan 25 persen di antaranya setelah proses penggabungan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur multibranch Jenkins; tidak membahas manajemen review kode di antarmuka Git.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan bersama strategi trunk-based pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan riwayat build dari ratusan cabang fitur lama yang telah dihapus sehingga metadata controller membengkak.</p>
</details>

<details open>
<summary><h3>C. Agen Berbasis Kontainer (Docker dan Kubernetes Pod Agent)</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menjalankan setiap build di dalam kontainer sekali pakai (ephemeral) agar lingkungan selalu bersih dan bebas pencemaran antar job.</p>
<h4>Poin bahasan</h4>
<p>Konsep ephemeral agent, pemisahan container image per bahasa pemrograman, serta batas permintaan CPU dan memori.</p>
<h4>Definisi &amp; notasi</h4>
<p>Utilisasi agen statis = (Jam pemakaian build aktual / Total jam menyala agen) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti agen statis yang jarang dipakai menjadi agen kontainer ephemeral yang hanya hidup selama job berlangsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga server agen statis aktif 24 jam penuh (72 jam-server per hari) padahal rata-rata penggunaan build hanya 18 jam-server per hari; utilisasi agen statis hanya (18 / 72) dikali 100 persen = 25 persen. Latihan: Hitung utilisasi jika beban kerja meningkat menjadi 27 jam-server pada 4 agen statis yang menyala 24 jam penuh.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip agen sekali pakai di Jenkins; tidak membahas administrasi klaster Kubernetes secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mendukung efisiensi biaya runner yang juga dibahas pada self-hosted runner (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Berbagi satu direktori lokal host antar banyak agen kontainer yang menyebabkan konflik berkas build paralel.</p>
</details>

<details open>
<summary><h3>D. Manajemen Artefak dan Fingerprinting Antar Job</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menghubungkan hasil build dari satu job hulu (upstream) ke job hilir (downstream) dengan pelacakan identitas berkas yang akurat.</p>
<h4>Poin bahasan</h4>
<p>Pengarsipan artefak sementara, penyalinan lintas job, dan mekanisme hash fingerprinting untuk memastikan asal artefak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas arsip = Jumlah riwayat build yang disimpan dikali ukuran rata-rata artefak per build.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan batas retensi build yang mengarsipkan artefak dan gunakan fingerprint hash saat meneruskan berkas ke job hilir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu artefak berukuran 85 MB disimpan pada 100 riwayat build, total ruang adalah 8.500 MB (8,5 GB); membatasi retensi hanya pada 15 build terakhir memangkas ruang menjadi 1.275 MB (hemat 85 persen). Latihan: Hitung penghematan ruang bila retensi artefak 60 MB diturunkan dari 50 build menjadi 10 build terakhir.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keterlacakan artefak antar job Jenkins; tidak membahas sistem basis data inventaris aset perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pola deployment bertahap pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengarsipkan seluruh folder dependensi mentah sebagai artefak job sehingga jaringan internal cepat jenuh.</p>
</details>

<details open>
<summary><h3>E. Stabilitas Jaringan dan Penanganan Retry pada Agen</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menangani gangguan sementara pada komunikasi controller-agent dan pengunduhan paket eksternal secara terkendali.</p>
<h4>Poin bahasan</h4>
<p>Pola backoff eksponensial, batasan jumlah retry pada perintah jaringan, serta pemisahan galat sementara dan galat logika build.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu tunggu kumulatif pada retry = Jumlah seluruh jeda backoff sebelum menyatakan build gagal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan blok retry terbatas hanya pada langkah interaksi jaringan seperti pengunduhan dependensi atau push image.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan jadwal jeda retry 10 detik, 20 detik, dan 40 detik, total waktu tunggu ekstra maksimum adalah 70 detik sebelum job berhenti dengan status gagal. Latihan: Hitung total waktu tunggu ekstra jika jadwal retry menggunakan 15 detik, 30 detik, 60 detik, dan 120 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas keandalan koneksi pipeline; tidak membahas perancangan protokol jaringan TCP/IP.</p>
<h4>Keterkaitan</h4>
<p>Menurunkan tingkat kegagalan palsu (flaky build) yang diukur pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memasang percobaan ulang otomatis tanpa batas pada seluruh stage termasuk galat kompilasi permanen.</p>
</details>

</details>

<details open>
<summary><h2>Bab 8: Operasional, JCasC, dan Pemeliharaan Jenkins Skala Tim</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan pendekatan konfigurasi sebagai kode untuk Jenkins (JCasC), pencadangan, serta pemantauan kesehatan controller produksi.</p>

<details open>
<summary><h3>A. Jenkins Configuration as Code (JCasC)</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Mengelola seluruh pengaturan global, label agen, keamanan, dan kredensial Jenkins dalam berkas YAML terkendali versi.</p>
<h4>Poin bahasan</h4>
<p>Deklarasi konfigurasi terpusat, substitusi variabel rahasia saat startup, dan pemulihan instan saat server controller diganti.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu setup = ((Waktu manual - Waktu otomatis) / Waktu manual) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekspor konfigurasi awal, bersihkan rahasia ke variabel lingkungan, lalu simpan berkas YAML JCasC di repositori terproteksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembangunan ulang controller secara manual memakan 4,5 jam dokumentasi dan klik konfigurasi; dengan JCasC waktu setup ulang turun menjadi 18 menit (penghematan 93,3 persen). Latihan: Hitung persentase penghematan waktu bila setup manual 3 jam dipangkas menjadi 12 menit dengan JCasC.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada deklarasi konfigurasi Jenkins; tidak membahas otomatisasi provisi mesin virtual Terraform.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat prinsip single source of truth dari Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah konfigurasi langsung dari antarmuka web tanpa memperbarui berkas JCasC sehingga konfigurasi mengalami drift.</p>
</details>

<details open>
<summary><h3>B. Strategi Pencadangan dan Pemulihan Controller</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menyusun jadwal backup otomatis berkas konfigurasi dan metadata job beserta uji pemulihan berkala untuk menjamin target RTO.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan data konfigurasi inti dari cache ruang kerja sementara, aturan 3-2-1 untuk salinan cadangan, dan verifikasi integritas arsip.</p>
<h4>Definisi &amp; notasi</h4>
<p>Recovery Point Objective (RPO) ditentukan oleh interval maksimum antar pencadangan sukses.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total ruang backup kotor = Ukuran arsip dikali frekuensi harian dikali lama retensi dalam hari.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika backup konfigurasi berukuran 1,2 GB dijalankan setiap 6 jam dan disimpan 14 hari, jumlah salinan adalah 4 dikali 14 = 56 arsip dengan total ruang kotor 67,2 GB sebelum kompresi. Latihan: Hitung total ruang kotor untuk backup 0,8 GB setiap 12 jam dengan masa simpan 30 hari.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pencadangan Jenkins; tidak membahas prosedur pemulihan bencana seluruh pusat data.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan metrik RTO dan MTTR pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Tidak pernah menguji pemulihan arsip backup sampai saat controller produksi benar-benar mengalami kerusakan disk.</p>
</details>

<details open>
<summary><h3>C. Pemantauan Kesehatan JVM dan Antrean Executor</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Memantau indikator kinerja internal Jenkins seperti penggunaan heap memori, durasi garbage collection, dan panjang antrean job.</p>
<h4>Poin bahasan</h4>
<p>Ambang batas peringatan heap memori, korelasi panjang antrean dengan kekurangan agen, dan deteksi job yang melampaui waktu rata-rata.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio antrean tinggi terjadi ketika waktu tunggu rata-rata job di antrean melebihi 25 persen dari durasi eksekusinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio antrean = (Waktu tunggu rata-rata / Durasi eksekusi rata-rata) dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah job berdurasi 8 menit rata-rata menunggu 3,5 menit di antrean; rasio antreannya adalah (3,5 / 8) dikali 100 persen = 43,75 persen sehingga menandakan kebutuhan penambahan agen. Latihan: Hitung rasio antrean bila job berdurasi 12 menit menunggu 1,8 menit sebelum mendapat executor.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada observabilitas internal Jenkins; tidak membahas penyetelan aplikasi Java produksi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian dari arsitektur metrik pipeline pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menambah RAM tanpa batas pada controller tanpa memeriksa plugin bocor memori atau penjadwalan job menumpuk.</p>
</details>

<details open>
<summary><h3>D. Strategi Upgrade LTS dan Pencegahan Downtime</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Merencanakan siklus peningkatan versi Jenkins LTS secara aman dengan verifikasi kompatibilitas di klaster replika.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan rilis mingguan dan LTS, urutan pembaruan plugin sebelum inti controller, dan jendela pemeliharaan terukur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Margin aman = Jendela pemeliharaan dikurangi jumlah durasi pengurasan antrean, restart, dan verifikasi awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan mode quiet-down, tunggu job kritis selesai, ambil snapshot, lakukan upgrade, lalu jalankan smoke check.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika jendela pemeliharaan ditetapkan 45 menit, pengurasan antrean memakan 12 menit, restart dan migrasi 9 menit, serta verifikasi awal 6 menit, maka tersisa margin aman 18 menit. Latihan: Hitung sisa margin aman jika jendela pemeliharaan 60 menit dengan durasi tahap masing-masing 15, 11, dan 8 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prosedur peningkatan versi Jenkins; tidak membahas kebijakan manajemen perubahan ITIL organisasi.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola plugin dari Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan upgrade versi mayor langsung pada jam sibuk tanpa mengaktifkan mode quiet-down terlebih dahulu.</p>
</details>

<details open>
<summary><h3>E. Pemisahan Lingkungan Controller per Domain Bisnis</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Memutuskan kapan organisasi perlu memecah satu controller monolitik menjadi beberapa controller terisolasi sesuai domain tim.</p>
<h4>Poin bahasan</h4>
<p>Tanda-tanda controller jenuh, isolasi dampak gangguan (blast radius), dan penyeragaman konfigurasi lintas controller via JCasC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Blast radius = (Jumlah pengembang terdampak / Total pengembang organisasi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan controller menurut batas domain bisnis atau tingkat kekritisan kepatuhan keamanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Organisasi dengan 100 pengembang di 1 controller memiliki blast radius 100 persen; jika dipecah menjadi 4 controller masing-masing untuk 25 pengembang, blast radius per gangguan turun menjadi 25 persen. Latihan: Hitung blast radius persentase jika 120 pengembang dibagi rata ke dalam 5 controller terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur skala tim; tidak membahas biaya lisensi alat manajemen proyek.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan pertimbangan migrasi parsial ke GitHub Actions pada Bab 13 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyatukan seluruh repositori eksperimental dan rilis produksi kritis pada satu controller kecil tanpa isolasi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 9: Dasar GitHub Actions: Workflow, Event, Job, dan Step</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan platform CI/CD native GitHub melalui konsep YAML workflow, pemicu event, dependensi job, dan pengelolaan konteks.</p>

<details open>
<summary><h3>A. Anatomi Berkas Workflow YAML di .github/workflows</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menyusun struktur dasar berkas YAML GitHub Actions yang mencakup nama, pemicu, izin, dan daftar job beserta langkah-langkahnya.</p>
<h4>Poin bahasan</h4>
<p>Lokasi wajib direktori workflow, hierarki event ke job hingga step, serta perbedaan aksi bawaan marketplace dan perintah shell.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap job berjalan pada runner terisolasi baru kecuali terdapat pengaturan dependensi dan transfer artefak antar job.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total step dievaluasi = Penjumlahan seluruh step pada setiap job di dalam satu berkas workflow.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah workflow memuat 3 job berurutan dengan masing-masing 5, 4, dan 6 step; total langkah yang harus dievaluasi runner adalah 5 + 4 + 6 = 15 step. Latihan: Hitung total step dalam workflow yang memiliki 4 job berisi masing-masing 3, 7, 4, dan 5 step.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur berkas workflow GitHub Actions; tidak membahas fitur hosting kode atau wiki GitHub.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi fitur matriks, cache, dan runner khusus pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh berkas YAML di luar folder .github/workflows sehingga GitHub tidak pernah mendeteksi atau menjalankannya.</p>
</details>

<details open>
<summary><h3>B. Konfigurasi Event Triggers dan Filter Cabang/Path</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menentukan secara presisi peristiwa apa saja yang memulai eksekusi workflow guna menghemat kuota menit runner.</p>
<h4>Poin bahasan</h4>
<p>Event push, pull_request, workflow_dispatch, schedule cron, serta penggunaan filter branches dan paths.</p>
<h4>Definisi &amp; notasi</h4>
<p>Eksekusi terhemat = ((Total event masuk - Event lolos filter) / Total event masuk) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang filter branches dan paths pada repositori monorepo agar hanya layanan yang berubah yang dibangun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sebulan terjadi 250 push ke repositori monorepo; filter jalur untuk layanan pembayaran hanya cocok pada 40 push, sehingga memangkas eksekusi sebesar ((250 - 40) / 250) dikali 100 persen = 84 persen. Latihan: Hitung persentase penghematan bila dari 180 push pada monorepo hanya 45 yang menyentuh folder layanan autentikasi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemicu workflow GitHub Actions; tidak membahas otomasi manajemen isu komunitas.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prinsip efisiensi pemicu dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memasang filter cabang pada event push sehingga setiap commit di cabang eksperimen menguras menit CI.</p>
</details>

<details open>
<summary><h3>C. Dependensi Job, Kondisi Eksekusi, dan Output Antar Job</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Merangkai alur kerja multi-tahap dengan aturan ketergantungan job, percabangan bersyarat, dan penerusan nilai output.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan kunci needs untuk pengurutan, kondisi if untuk status sebelumnya, serta pengiriman nilai ringkas antar job.</p>
<h4>Definisi &amp; notasi</h4>
<p>Job tanpa kunci needs berjalan paralel secara default sesuai batas konkurensi paket akun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total waktu selesai = Nilai maksimum durasi job paralel ditambah durasi job hilir yang bergantung padanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga job berjalan paralel selama 3 menit masing-masing lalu disusul 1 job deploy selama 2 menit; total waktu selesai adalah 3 + 2 = 5 menit dibanding 11 menit jika sepenuhnya berurutan. Latihan: Hitung total waktu selesai untuk 4 job paralel berdurasi 4, 6, 5, dan 3 menit yang diikuti 1 job akhir berdurasi 2,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada orkestrasi job GitHub Actions; tidak membahas alur kerja Jenkins (Bab 6).</p>
<h4>Keterkaitan</h4>
<p>Mendukung desain workflow reusable dan environment protection pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap variabel lingkungan lokal yang dibuat di satu job otomatis tersedia pada job berikutnya.</p>
</details>

<details open>
<summary><h3>D. Manajemen Artefak Sementara dan Pertukaran Data</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mengunggah dan mengunduh hasil build antar job dalam satu eksekusi workflow dengan pengaturan masa simpan yang efisien.</p>
<h4>Poin bahasan</h4>
<p>Tindakan upload-artifact dan download-artifact, pembatasan ukuran arsip, dan pengaturan retention-days untuk menekan biaya penyimpanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konsumsi penyimpanan artefak = Jumlah run harian dikali ukuran artefak dikali lama retensi dalam hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan parameter retention-days serendah mungkin sesuai kebutuhan audit atau pengujian sementara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah workflow menghasilkan 25 MB artefak per run dengan 10 run harian dan retensi 14 hari; kapasitas terpakai mencapai 25 dikali 10 dikali 14 = 3.500 MB (3,5 GB). Latihan: Hitung penurunan penyimpanan jika retensi diturunkan dari 30 hari menjadi 7 hari untuk artefak 20 MB dengan 8 run harian.</p>
<h4>Batas Cakupan</h4>
<p>Membahas artefak sementara dalam eksekusi Actions; tidak membahas container registry jangka panjang (Bab 4).</p>
<h4>Keterkaitan</h4>
<p>Digunakan untuk memisahkan tahap build dan tahap deploy pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan retensi default 90 hari untuk artefak build sementara yang hanya dibutuhkan selama beberapa menit.</p>
</details>

<details open>
<summary><h3>E. Evaluasi Biaya Menit GitHub-Hosted Runner</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Memperkirakan konsumsi kuota menit runner berdasarkan pengali sistem operasi (Linux, Windows, macOS).</p>
<h4>Poin bahasan</h4>
<p>Perbandingan pengali biaya OS Linux (1x), Windows (2x), dan macOS (10x); strategi pemilihan OS paling ringan untuk tugas umum.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menit tertagih = Durasi eksekusi aktual (menit) dikali faktor pengali OS runner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih runner Linux sebagai default untuk seluruh tugas linting, build web, dan kontainerisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu job verifikasi berjalan 6 menit; pada Linux terhitung 6 menit tagihan, pada Windows 12 menit, dan pada macOS 60 menit. Menjalankan 100 job tersebut di Linux menghemat 5.400 menit tagihan dibanding macOS. Latihan: Hitung selisih menit tertagih untuk 40 job berdurasi 8 menit jika dijalankan di Linux dibanding Windows.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kalkulasi kuota menit runner GitHub; tidak membahas perbandingan harga layanan cloud non-GitHub.</p>
<h4>Keterkaitan</h4>
<p>Mendasari keputusan pemakaian self-hosted runner pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memilih runner macOS untuk menjalankan perintah linting atau kompilasi kontainer Linux yang sebenarnya jauh lebih murah.</p>
</details>

</details>

<details open>
<summary><h2>Bab 10: GitHub Actions Lanjutan: Matrix, Cache, Concurrency, dan Runner</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik optimasi performa dan keamanan eksekusi tingkat lanjut pada GitHub Actions untuk repositori berskala menengah hingga besar.</p>

<details open>
<summary><h3>A. Strategi Matrix Build Lintas Versi dan Sistem Operasi</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menjalankan kombinasi beberapa versi runtime dan platform secara paralel menggunakan satu definisi job ringkas.</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi array dimensi matriks, pengecualian kombinasi tidak relevan (exclude), penambahan kasus khusus (include), serta kontrol fail-fast.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total kombinasi matriks = Hasil kali ukuran setiap dimensi dikurangi jumlah pengecualian ditambah jumlah inklusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan matriks penuh pada branch utama dan subset kecil pada pull request cabang fitur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Matriks dengan 3 versi bahasa dan 2 sistem operasi menghasilkan 6 job; setelah mengecualikan 1 kombinasi tidak didukung, tersisa 5 job paralel. Latihan: Hitung total job matriks untuk 4 versi runtime dan 3 sistem operasi bila 2 kombinasi dikecualikan dan 1 kombinasi khusus ditambahkan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada orkestrasi build lintas platform; tidak membahas penulisan skrip pengujian kompatibilitas QA.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konsep paralelisme Jenkins pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan matriks besar pada setiap commit kecil cabang fitur sehingga kuota menit habis sebelum rilis.</p>
</details>

<details open>
<summary><h3>B. Pemanfaatan Cache Dependensi dan Kunci Hash</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Memangkas waktu instalasi paket dan lapisan build melalui strategi penguncian cache yang tepat menggunakan hash lockfile.</p>
<h4>Poin bahasan</h4>
<p>Pembentukan key cache deterministik, pemakaian restore-keys sebagai cadangan, serta batas kapasitas cache per repositori.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio cache hit = (Jumlah job yang menemukan cache tepat / Total job dijalankan) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan nama OS dan hash berkas lockfile ke dalam kunci cache agar selalu akurat dan tidak basi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 50 job mingguan, 41 berhasil memanfaatkan cache penuh dan menghemat rata-rata 90 detik per job; rasio hit adalah 82 persen dengan total penghematan 3.690 detik (61,5 menit). Latihan: Hitung menit yang dihemat dalam 80 job jika rasio cache hit 75 persen dan setiap hit menghemat 120 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas caching di GitHub Actions; tidak membahas arsitektur CDN atau caching HTTP aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan lockfile dari Bab 3 dan optimasi lapisan kontainer Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai kunci cache statis tanpa hash lockfile sehingga runner terus memakai paket usang setelah dependensi diperbarui.</p>
</details>

<details open>
<summary><h3>C. Kontrol Concurrency dan Pembatalan Run Usang</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mencegah pemborosan runner dan kondisi balapan (race condition) saat beberapa commit masuk berurutan ke cabang yang sama.</p>
<h4>Poin bahasan</h4>
<p>Konfigurasi group concurrency per cabang atau PR, aturan cancel-in-progress untuk CI, dan larangan membatalkan run deploy produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menit terhemat = Jumlah run usang yang dibatalkan dikali rata-rata sisa durasi run.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan cancel-in-progress pada workflow PR, tetapi matikan pada workflow rilis dan deploy produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu hari terjadi 12 pembatalan otomatis run PR usang yang rata-rata tersisa 4,5 menit; total penghematan harian adalah 12 dikali 4,5 = 54 menit. Latihan: Hitung penghematan bulanan (22 hari kerja) jika rata-rata 6 run usang per hari dibatalkan dengan sisa waktu 3,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol antrean workflow; tidak membahas penguncian transaksi basis data.</p>
<h4>Keterkaitan</h4>
<p>Wajib diterapkan hati-hati pada deployment produksi di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan cancel-in-progress pada workflow deploy produksi sehingga proses migrasi atau rilis terpotong di tengah jalan.</p>
</details>

<details open>
<summary><h3>D. Perancangan Self-Hosted Runner dan Isolasi Keamanan</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mempertimbangkan penggunaan runner milik sendiri untuk akses jaringan privat, perangkat keras khusus, atau efisiensi biaya volume tinggi.</p>
<h4>Poin bahasan</h4>
<p>Kelebihan dan risiko keamanan self-hosted runner, larangan pemakaian pada repositori publik terbuka, dan pola runner sekali pakai (ephemeral).</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik impas biaya terjadi ketika biaya bulanan server runner privat lebih rendah dari tagihan menit runner hosted.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu jalankan self-hosted runner dalam mode ephemeral dan isolasi jaringan yang ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika beban CI mencapai 18.000 menit Linux per bulan dengan biaya hosted sekitar Rp128 per menit (Rp2.304.000), sementara satu VM runner privat berkapasitas sama berbiaya Rp950.000 per bulan, penghematan kotornya Rp1.354.000 (58,8 persen). Latihan: Hitung selisih biaya jika beban kerja 10.000 menit dengan biaya hosted Rp120 per menit dibandingkan VM privat Rp1.050.000 per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kelayakan dan isolasi runner mandiri; tidak membahas instalasi perangkat keras rak server fisik.</p>
<h4>Keterkaitan</h4>
<p>Sebanding dengan arsitektur agen kontainer Jenkins pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan self-hosted runner persisten yang sama untuk banyak repositori publik tanpa isolasi container.</p>
</details>

<details open>
<summary><h3>E. Pembatasan Permissions GITHUB_TOKEN (Least Privilege)</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menurunkan risiko penyalahgunaan token bawaan workflow dengan menetapkan izin baca-saja sebagai bawaan dan membuka izin tulis secara eksplisit.</p>
<h4>Poin bahasan</h4>
<p>Pengaturan blok permissions tingkat workflow dan tingkat job, prinsip minimal privilege untuk penulisan konten, paket, dan status.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cakupan izin efektif = Irisan antara pengaturan kebijakan repositori dan blok permissions eksplisit di berkas YAML.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan hak berlebih = ((Total izin default - Izin eksplisit dibutuhkan) / Total izin default) dikali 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 14 cakupan izin token yang tersedia, sebuah job linting dan build hanya membutuhkan izin contents read (1 cakupan), sehingga mengurangi hak akses berlebihan sebesar ((14 - 1) / 14) dikali 100 persen = 92,9 persen. Latihan: Hitung persentase pengurangan cakupan izin jika job publikasi hanya memerlukan 2 cakupan dari 16 total izin yang tersedia.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pembatasan token workflow; tidak membahas tata kelola akun administrator organisasi.</p>
<h4>Keterkaitan</h4>
<p>Bagian integral dari hardening keamanan pipeline pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh workflow berjalan dengan hak baca-tulis penuh pada repositori secara default.</p>
</details>

<details open>
<summary><h3>F. SHA-Pinning untuk Aksi Pihak Ketiga</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mengunci referensi aksi pihak ketiga menggunakan hash commit SHA penuh 40 karakter untuk mencegah serangan rantai pasok berbasis pergeseran tag.</p>
<h4>Poin bahasan</h4>
<p>Bahaya tag mengambang seperti v3 atau main, verifikasi asal penerbit aksi, dan manajemen pembaruan versi SHA secara terjadwal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan pinning = (Jumlah aksi pihak ketiga yang dikunci SHA penuh / Total aksi pihak ketiga dalam workflow) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti seluruh tag versi pada referensi uses dengan SHA penuh dan catat label versi aslinya sebagai komentar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 10 langkah workflow memanggil aksi eksternal dan 8 di antaranya telah di-pin ke SHA penuh, kepatuhan pinning adalah 80 persen. Latihan: Berapa aksi tambahan yang harus di-pin jika repositori memiliki 15 pemanggilan aksi eksternal dan kebijakan keamanan mewajibkan 100 persen kepatuhan?</p>
<h4>Batas Cakupan</h4>
<p>Membahas imutabilitas referensi aksi GitHub; tidak membahas penulisan kode JavaScript atau Docker untuk aksi kustom.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan keamanan rantai pasok artefak pada Bab 4 dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil aksi pihak ketiga dari akun tidak dikenal memakai tag main yang isinya dapat diubah sewaktu-waktu tanpa pemberitahuan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 11: GitHub Actions: Reusable Workflows, OIDC, dan Rilis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu standarisasi pipeline lintas repositori di GitHub Actions melalui reusable workflows, autentikasi cloud tanpa kunci statis via OIDC, serta otomatisasi rilis.</p>

<details open>
<summary><h3>A. Reusable Workflows dan Composite Actions</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Memusatkan alur kerja standar organisasi agar perubahan kebijakan build cukup dilakukan di satu repositori pusat.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan reusable workflow (tingkat job) dan composite action (tingkat step), penerusan input dan secret secara eksplisit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio sentralisasi = (Jumlah repositori konsumen / Jumlah definisi workflow pusat).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan urutan langkah repetitif ke composite action dan seluruh alur rilis ke reusable workflow.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah organisasi mengelola 24 repositori layanan dengan satu reusable workflow rilis; perubahan langkah keamanan cukup diedit 1 kali alih-alih 24 kali, memangkas upaya pemeliharaan sebesar 95,8 persen. Latihan: Hitung persentase penghematan penyuntingan jika 16 repositori beralih ke 2 reusable workflow pusat.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada reusabilitas workflow di GitHub; tidak membahas publikasi aksi komersial di Marketplace.</p>
<h4>Keterkaitan</h4>
<p>Setara dengan Jenkins Shared Libraries pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin-tempel berkas YAML penuh ke puluhan repositori sehingga perbaikan kebijakan selalu tidak seragam.</p>
</details>

<details open>
<summary><h3>B. Autentikasi Cloud Tanpa Kunci Statis Menggunakan OIDC</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menghilangkan penyimpanan kredensial cloud jangka panjang dengan menukar token identitas OpenID Connect (OIDC) berumur pendek saat runtime.</p>
<h4>Poin bahasan</h4>
<p>Alur federasi identitas antara GitHub dan penyedia cloud, penulisan kondisi trust policy per repositori dan environment, serta rotasi otomatis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Masa berlaku token OIDC umumnya antara 15 hingga 60 menit dibandingkan kunci akses statis yang aktif berbulan-bulan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hapus secret kunci akses statis setelah peran federasi OIDC teruji pada lingkungan staging.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghapus 18 pasang kunci akses cloud statis dari 9 repositori menurunkan risiko kebocoran kredensial jangka panjang sebesar 100 persen untuk jalur deploy tersebut. Latihan: Jika 12 repositori masing-masing memiliki 3 kunci statis dan 9 repositori sudah bermigrasi ke OIDC, hitung persentase kunci yang telah dieliminasi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas federasi OIDC untuk deployment CI/CD; tidak membahas arsitektur SSO pengguna akhir perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Diperkuat oleh praktik manajemen rahasia pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengonfigurasi trust policy OIDC terlalu longgar sehingga seluruh repositori di organisasi dapat mengambil peran produksi.</p>
</details>

<details open>
<summary><h3>C. Environments dan Aturan Perlindungan Rilis</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Mengendalikan promosi artefak menuju staging dan produksi memakai required reviewers, wait timer, serta pembatasan cabang deployment.</p>
<h4>Poin bahasan</h4>
<p>Konsep GitHub Environment, pemisahan secret staging dan produksi, serta pencatatan riwayat persetujuan rilis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata waktu jeda rilis = Durasi tunggu timer ditambah rata-rata waktu tinjauan penyetuju.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aktifkan required reviewers khusus untuk environment produksi dan batasi hanya tag rilis atau branch utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan wait timer 10 menit dan rata-rata waktu respons penyetuju 25 menit, total jeda rilis produksi adalah 35 menit. Latihan: Hitung total waktu jeda untuk 6 rilis mendesak dalam sebulan bila wait timer 5 menit dan waktu respons rata-rata 15 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol persetujuan rilis di GitHub; tidak membahas proses manajemen perubahan korporat non-teknis.</p>
<h4>Keterkaitan</h4>
<p>Mendukung penerapan Continuous Delivery dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan secret produksi yang sama pada environment pengembangan tanpa pembatasan cabang.</p>
</details>

<details open>
<summary><h3>D. Otomasi Pembuatan Tag, Changelog, dan GitHub Releases</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menghasilkan rilis resmi yang lengkap beserta catatan perubahan terstruktur dan artefak biner secara otomatis saat tag SemVer didorong.</p>
<h4>Poin bahasan</h4>
<p>Sinkronisasi versi SemVer, lampiran artefak dan checksum SHA-256 ke halaman rilis, serta penandaan pre-release.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan penerbitan rilis otomatis = Waktu sejak tag didorong hingga artefak dan catatan rilis tersedia publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan workflow rilis khusus pada pola tag versi dan sisipkan tautan checksum verifikasi pada deskripsi rilis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penerbitan rilis manual memakan 22 menit (membuat tag, menyusun catatan, mengunggah biner), sedangkan otomasi selesai dalam 3,5 menit (hemat 18,5 menit atau 84,1 persen). Latihan: Hitung jam yang dihemat dalam setahun untuk 48 rilis jika durasi turun dari 25 menit menjadi 4 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas otomasi rilis di GitHub; tidak membahas strategi komunikasi pemasaran fitur baru.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan aturan penomoran versi SemVer dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menerbitkan rilis secara manual dari komputer lokal tanpa menyertakan checksum atau catatan commit terkait.</p>
</details>

<details open>
<summary><h3>E. Pengelolaan Dependensi Workflow dengan Dependabot</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menjaga seluruh referensi aksi GitHub dan dependensi proyek tetap mutakhir melalui pull request pembaruan otomatis terjadwal.</p>
<h4>Poin bahasan</h4>
<p>Penjadwalan mingguan pembaruan ekosistem, pengelompokan PR minor/patch, serta verifikasi otomatis lewat pipeline CI.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keterlambatan pembaruan = Selisih hari antara rilis versi aman dan penggabungan PR pembaruan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan pembaruan minor menjadi satu PR mingguan agar tim tidak kewalahan meninjau notifikasi terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengelompokan 14 pembaruan pustaka mingguan menjadi 2 PR terkelompok memangkas frekuensi tinjauan sebesar ((14 - 2) / 14) dikali 100 persen = 85,7 persen. Latihan: Hitung persentase pengurangan jumlah PR bila 20 pembaruan bulanan dikelompokkan menjadi 4 PR mingguan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas otomasi pembaruan dependensi workflow; tidak membahas audit keamanan kode aplikasi secara menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah pemeliharaan SHA-pinning pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan pembaruan otomatis sehingga aksi pihak ketiga tertinggal versi lama dengan kerentanan terbuka.</p>
</details>

</details>

<details open>
<summary><h2>Bab 12: Dasar GitLab CI/CD: Pipeline, Stages, Runners, dan Artifacts</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan gambaran praktis GitLab CI/CD sebagai alternatif platform terpadu dengan sintaks .gitlab-ci.yml, runner, cache, dan artifacts.</p>

<details open>
<summary><h3>A. Struktur Berkas .gitlab-ci.yml dan Stages</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Menyusun pipeline terintegrasi menggunakan satu berkas deklaratif .gitlab-ci.yml dengan pembagian stage berurutan yang jelas.</p>
<h4>Poin bahasan</h4>
<p>Urutan stages standar (build, test, deploy), definisi job, serta penggunaan keyword script dan before_script.</p>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh job di stage yang sama berjalan paralel secara bawaan sebelum melanjutkan ke stage berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total durasi pipeline bertahap = Penjumlahan durasi maksimum masing-masing stage berurutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pipeline terdiri atas stage build (3 menit), stage verifikasi paralel (4 dan 6 menit), dan stage deploy (2 menit); durasi totalnya 3 + 6 + 2 = 11 menit. Latihan: Hitung durasi total jika stage build 2,5 menit, verifikasi paralel 5 dan 3,5 menit, pengemasan 2 menit, dan deploy 1,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur dasar GitLab CI/CD; tidak membahas konfigurasi administrasi server GitLab Omnibus.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman komparatif Jenkins (Bab 6) dan GitHub Actions (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan seluruh perintah build, pemindaian, dan deploy di satu stage tunggal sehingga sulit diisolasi saat gagal.</p>
</details>

<details open>
<summary><h3>B. Arsitektur GitLab Runner dan Pilihan Executor</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Memilih jenis executor runner yang sesuai antara shell, Docker, dan Kubernetes sesuai kebutuhan isolasi serta skala proyek.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan shared runner dan specific runner, penggunaan tags untuk mengarahkan job ke runner tertentu, serta isolasi build Docker.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas paralel runner ditentukan oleh parameter concurrent pada konfigurasi runner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sesuaikan batas concurrent dengan jumlah inti CPU dan ketersediaan RAM agar node tidak mengalami throttling.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu VM runner memiliki 8 inti CPU dan tiap job kontainer membutuhkan 2 inti CPU, nilai concurrent aman adalah 8 / 2 = 4 job bersamaan. Latihan: Hitung nilai concurrent maksimum yang sehat untuk VM runner berkapasitas 12 GB RAM bila setiap job membutuhkan 1,5 GB dan OS membutuhkan 3 GB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemilihan executor GitLab Runner; tidak membahas manajemen klaster Kubernetes penuh.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan agen kontainer Jenkins (Bab 7) dan runner GitHub Actions (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Memilih executor shell di server bersama untuk proyek berbeda yang saling menimpa versi bahasa pemrograman.</p>
</details>

<details open>
<summary><h3>C. Penggunaan Cache dan Artifacts di GitLab CI</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Membedakan secara tepat pemakaian cache untuk mempercepat instalasi paket dan artifacts untuk meneruskan hasil build antar stage.</p>
<h4>Poin bahasan</h4>
<p>Aturan expire_in untuk membersihkan artefak lama, kebijakan pull-push pada cache, dan pembatasan ukuran transfer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cache bersifat best-effort untuk efisiensi waktu, sedangkan artifacts bersifat wajib untuk meneruskan keluaran antar job.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang expire_in 7 hari pada artifacts sementara dan gunakan kebijakan pull-only untuk job yang tidak mengubah dependensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 30 pipeline per hari dan ukuran artefak 40 MB, memangkas masa simpan dari 30 hari menjadi 5 hari menurunkan ruang penyimpanan dari 36 GB menjadi 6 GB (hemat 83,3 persen). Latihan: Hitung penghematan ruang penyimpanan bila artefak 25 MB pada 20 pipeline harian dikurangi masa simpannya dari 14 hari menjadi 3 hari.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi transfer antar job GitLab CI; tidak membahas manajemen backup objek penyimpanan jangka panjang.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan prinsip build-once-deploy-many pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan biner hasil kompilasi yang wajib diteruskan ke tahap deploy di dalam cache alih-alih artifacts.</p>
</details>

<details open>
<summary><h3>D. Pengaturan Rules, Only/Except, dan Eksekusi Bersyarat</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Mengendalikan kapan sebuah job berjalan berdasarkan cabang, tag, variabel, atau perubahan berkas memakai sintaks rules modern.</p>
<h4>Poin bahasan</h4>
<p>Evaluasi urutan aturan rules dari atas ke bawah, penggunaan changes untuk monorepo, serta pemicu manual dengan allow_failure.</p>
<h4>Definisi &amp; notasi</h4>
<p>Job hanya dijalankan jika minimal satu aturan rules mengevaluasi bernilai benar sesuai prioritas urutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti sintaks usang only/except menjadi blok rules yang lebih fleksibel dan mudah dibaca.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada monorepo berisi 5 layanan, aturan changes memangkas rata-rata job per commit dari 5 layanan menjadi 1,5 layanan sehingga menghemat 70 persen beban runner. Latihan: Hitung persentase penghematan jika 8 layanan dalam monorepo rata-rata hanya memicu 2 layanan per merge request.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kondisi eksekusi job di GitLab CI; tidak membahas tata letak cabang proyek.</p>
<h4>Keterkaitan</h4>
<p>Setara dengan filter paths dan kondisi if pada GitHub Actions (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan rules dan only/except dalam satu job yang sama sehingga memicu galat validasi sintaks.</p>
</details>

<details open>
<summary><h3>E. Pengelolaan Variabel CI/CD dan Perlindungan Secret</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Mengamankan kredensial rilis di GitLab memakai opsi Masked dan Protected variables yang hanya terbuka pada cabang terproteksi.</p>
<h4>Poin bahasan</h4>
<p>Hierarki variabel tingkat proyek, grup, dan instance; pembatasan akses secret pada merge request dari fork eksternal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Variabel berstatus Protected hanya dikirimkan ke pipeline yang berjalan pada cabang atau tag yang dilindungi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Wajib aktifkan opsi Masked dan Protected untuk seluruh token deploy produksi dan kunci API sensitif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah grup memiliki 12 proyek dengan 4 kredensial identik (48 variabel terduplikasi), pemindahan ke level grup memangkas jumlah variabel terpelihara menjadi 4 (hemat 91,7 persen). Latihan: Hitung pengurangan entri variabel jika 10 proyek yang masing-masing menyimpan 5 token bersama disatukan ke level grup.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengamanan variabel GitLab CI; tidak membahas sistem manajemen rahasia eksternal (Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola keamanan pipeline pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan token produksi tidak dilindungi sehingga dapat dicetak oleh job dari cabang eksperimen.</p>
</details>

</details>

<details open>
<summary><h2>Bab 13: GitLab CI/CD Lanjutan dan Perbandingan Platform CI/CD</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah fitur lanjutan GitLab CI serta menyusun kerangka evaluasi objektif untuk memilih antara Jenkins, GitHub Actions, dan GitLab CI.</p>

<details open>
<summary><h3>A. Directed Acyclic Graph (DAG) dengan Keyword needs</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Mempercepat eksekusi pipeline kompleks dengan memutus ketergantungan kaku antar stage memakai grafik DAG.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan keyword needs untuk memulai job hilir segera setelah dependensi spesifik selesai, tanpa menunggu seluruh stage sebelumnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Percepatan jalur kritis = Durasi model stage berurutan dikurangi durasi model DAG paralel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Petakan dependensi nyata tiap job lalu terapkan keyword needs agar job cepat tidak tertahan job lambat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Stage awal memiliki job A (2 menit) dan job B (8 menit); dengan DAG, job C (3 menit) yang hanya bergantung pada A langsung selesai di menit ke-5 alih-alih menunggu B hingga menit ke-11 (hemat 6 menit atau 54,5 persen). Latihan: Hitung waktu selesai job D (2 menit) yang hanya bergantung pada job X (3 menit) saat job paralel Y memakan 10 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimasi urutan eksekusi GitLab CI; tidak membahas teori graf matematika murni.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan kunci needs pada GitHub Actions (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Memasang DAG secara berlebihan tanpa memastikan ketersediaan artefak dari job prasyarat.</p>
</details>

<details open>
<summary><h3>B. Parent-Child Pipelines dan Template Include</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Menjaga berkas konfigurasi tetap modular dan cepat pada repositori besar melalui pemisahan pipeline induk-anak dan template include.</p>
<h4>Poin bahasan</h4>
<p>Pemanggilan berkas template lintas proyek dengan include, pemicu child pipeline dinamis per layanan monorepo.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio modularitas = Jumlah berkas template terpisah dibanding panjang satu berkas monolitik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan definisi umum ke repositori template dan picu child pipeline hanya untuk modul yang mengalami perubahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu berkas .gitlab-ci.yml monolitik 1.200 baris dipecah menjadi berkas induk 120 baris dan 6 template layanan rata-rata 150 baris; ukuran berkas induk menyusut 90 persen sehingga jauh lebih mudah ditinjau. Latihan: Hitung persentase penyusutan berkas induk bila berkas 900 baris diringkas menjadi 135 baris menggunakan include.</p>
<h4>Batas Cakupan</h4>
<p>Membahas modularitas konfigurasi GitLab CI; tidak membahas desain arsitektur monorepo kode sumber.</p>
<h4>Keterkaitan</h4>
<p>Sebanding dengan reusable workflows pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Meng-include template dari cabang eksternal tanpa mengunci versi ref tag sehingga rentan terhadap perubahan tak terduga.</p>
</details>

<details open>
<summary><h3>C. Environments dan Review Apps Otomatis di GitLab</h3></summary>
<p><em>Rujukan utama: (GitLab Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitLab Docs, 2026). Menyediakan pratinjau lingkungan sementara per merge request agar pemangku kepentingan dapat memverifikasi perubahan sebelum digabung.</p>
<h4>Poin bahasan</h4>
<p>Siklus hidup review app, aturan on_stop untuk mematikan lingkungan otomatis saat cabang ditutup, dan efisiensi biaya cloud.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan biaya = Jumlah jam lingkungan yang dimatikan otomatis dikali tarif infrastruktur per jam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu pasangkan environment dinamis dengan job pembersihan on_stop agar tidak meninggalkan server yatim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah review app berbiaya Rp4.500 per jam jika menyala terus selama sebulan (720 jam) memakan Rp3.240.000; dengan pembersihan otomatis sehingga hanya aktif 80 jam per bulan, biaya turun menjadi Rp360.000 (hemat 88,9 persen). Latihan: Hitung biaya bulanan review app bertarif Rp3.000 per jam bila aktif 65 jam dibanding menyala penuh 720 jam.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengelolaan lingkungan sementara GitLab; tidak membahas desain antarmuka review bisnis.</p>
<h4>Keterkaitan</h4>
<p>Mendukung praktik Continuous Delivery pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Membuat environment pratinjau untuk setiap merge request tanpa mengonfigurasi auto-stop sehingga tagihan cloud membengkak.</p>
</details>

<details open>
<summary><h3>D. Matriks Perbandingan: Jenkins, GitHub Actions, dan GitLab CI</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Membandingkan ketiga platform CI/CD secara terukur dari aspek hosting, pemeliharaan, ekosistem plugin, kurva belajar, dan biaya.</p>
<h4>Poin bahasan</h4>
<p>Skoring bobot kebutuhan organisasi: kontrol penuh on-premise (Jenkins), integrasi repositori native (GitHub Actions), platform terpadu tunggal (GitLab CI).</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor total berbobot = Penjumlahan hasil kali bobot kriteria dengan nilai evaluasi tiap platform.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan bobot prioritas tim sebelum memilih platform agar keputusan bebas dari sekadar tren populer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan bobot pemeliharaan rendah (0,4), keamanan on-prem (0,3), dan ekosistem (0,3): Jenkins meraih skor (2 dikali 0,4)+(5 dikali 0,3)+(5 dikali 0,3) = 3,8; GitHub Actions meraih (5 dikali 0,4)+(3 dikali 0,3)+(4 dikali 0,3) = 4,1. Latihan: Hitung skor total berbobot kedua platform jika bobot keamanan on-prem dinaikkan menjadi 0,6 dan pemeliharaan serta ekosistem masing-masing 0,2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada evaluasi objektif platform CI/CD; tidak membahas negosiasi kontrak vendor perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar studi kasus kombinasi hybrid pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memilih platform CI/CD hanya berdasarkan kebiasaan satu insinyur tanpa menghitung total biaya pemeliharaan jangka panjang.</p>
</details>

<details open>
<summary><h3>E. Strategi Migrasi Bertahap Antar Platform CI/CD</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Merancang rencana pemindahan pipeline dari sistem lama ke platform baru tanpa menghentikan jadwal rilis tim.</p>
<h4>Poin bahasan</h4>
<p>Pendekatan strangler fig, eksekusi paralel bayangan (shadow pipeline), serta kriteria pemutusan sistem lama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase cakupan migrasi = (Jumlah repositori aktif di platform baru / Total repositori organisasi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Migrasikan layanan berisiko rendah lebih dahulu, jalankan paralel selama dua siklus rilis, baru nonaktifkan pipeline lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 40 repositori organisasi, tim menargetkan migrasi 4 repositori per minggu; seluruh transisi rampung dalam 10 minggu dengan kecepatan stabil 10 persen per minggu. Latihan: Hitung waktu migrasi untuk 36 repositori jika kapasitas tim 3 repositori per minggu ditambah 2 minggu masa stabilisasi akhir.</p>
<h4>Batas Cakupan</h4>
<p>Membahas strategi transisi platform CI/CD; tidak membahas migrasi repositori kode antar penyedia Git secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada kasus enterprise di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan server Jenkins lama secara mendadak sebelum seluruh pipeline kritis terverifikasi stabil di platform baru.</p>
</details>

</details>

<details open>
<summary><h2>Bab 14: Keamanan Pipeline dan DevSecOps</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan kontrol keamanan langsung ke dalam alur CI/CD mencakup manajemen rahasia, pemindaian statis dan dependensi, serta keamanan rantai pasok.</p>

<details open>
<summary><h3>A. Manajemen Rahasia Terpusat (Secret Manager dan Vault)</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menghilangkan penyimpanan kata sandi dan kunci API dalam repositori kode melalui injeksi rahasia dinamis saat runtime.</p>
<h4>Poin bahasan</h4>
<p>Integrasi secret manager eksternal, masa berlaku kredensial dinamis, serta prosedur rotasi rahasia tanpa henti layanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu paparan kredensial = Selisih antara penerbitan rahasia dan pencabutan atau rotasi otomatisnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti berkas .env statis dengan pengambilan token dinamis berumur pendek saat tahap deploy dimulai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika organisasi memangkas siklus rotasi token akses dari 180 hari menjadi 15 hari, jendela risiko paparan rahasia menyusut sebesar ((180 - 15) / 180) dikali 100 persen = 91,7 persen. Latihan: Hitung persentase penyusutan jendela risiko bila siklus rotasi dipersingkat dari 90 hari menjadi 9 hari.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengamanan secret untuk kebutuhan CI/CD; tidak membahas desain kriptografi HSM perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi autentikasi OIDC pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan commit berkas kredensial ke repositori lalu hanya menghapusnya di commit berikutnya tanpa merotasi nilainya.</p>
</details>

<details open>
<summary><h3>B. Gerbang Pemindaian SAST dan Secret Scanning</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Mencegah kode rentan atau kebocoran kunci rahasia masuk ke cabang utama dengan memblokir penggabungan secara otomatis.</p>
<h4>Poin bahasan</h4>
<p>Pemindaian kode statis (SAST) pada pull request, deteksi pola token tersembunyi, dan kebijakan ambang keparahan (severity threshold).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio lolos gerbang = (PR bebas temuan kritis dan tinggi / Total PR dipindai) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konfigurasikan pipeline agar langsung gagal bila ditemukan secret bocor atau kerentanan berlevel kritis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 60 pull request bulanan, pemindaian otomatis menahan 6 PR dengan temuan kunci API atau celah kritis sebelum mencapai main, sehingga tingkat pencegahan kebocoran dini mencapai 10 persen dari total PR. Latihan: Jika 80 PR dipindai dan 72 lolos tanpa temuan kritis, hitung rasio lolos gerbangnya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas integrasi gerbang keamanan di CI/CD; tidak membahas pengujian penetrasi manual atau pengujian fungsional QA (Buku 24-29).</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian dari daftar periksa kepatuhan pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan pemindai keamanan hanya dalam mode peringatan tanpa memblokir merge saat ada kebocoran kredensial.</p>
</details>

<details open>
<summary><h3>C. Software Composition Analysis (SCA) dan Pemindaian Image</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengidentifikasi kerentanan CVE pada pustaka pihak ketiga dan lapisan image kontainer sebelum artefak dirilis ke produksi.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan pemindaian manifest lockfile vs image akhir, pengelolaan daftar pengecualian berbatas waktu, dan pembaruan base image rutin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mean time to remediate (MTTR) kerentanan = Rata-rata hari dari deteksi CVE hingga image perbaikan berjalan di produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jadwalkan pemindaian image harian di registry untuk menangkap CVE baru pada artefak yang sudah terpasang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembaruan base image memangkas jumlah kerentanan tingkat tinggi dari 18 menjadi 3 temuan; tingkat remediasi yang dicapai adalah ((18 - 3) / 18) dikali 100 persen = 83,3 persen. Latihan: Hitung persentase penurunan temuan CVE bila jumlah kerentanan sedang turun dari 40 menjadi 10.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada integrasi pemindaian dependensi dan image di pipeline; tidak membahas riset eksploitasi zero-day.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tata kelola container registry pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memindai image saat build pertama kali tanpa memindai ulang ketika basis data CVE diperbarui.</p>
</details>

<details open>
<summary><h3>D. Keamanan Rantai Pasok Perangkat Lunak dan SBOM</h3></summary>
<p><em>Rujukan utama: (GitHub Docs, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (GitHub Docs, 2026). Menghasilkan daftar bahan perangkat lunak (SBOM) pada setiap rilis untuk mempercepat pelacakan dampak saat insiden kerentanan global terjadi.</p>
<h4>Poin bahasan</h4>
<p>Format standar SBOM (SPDX dan CycloneDX), penyimpanan bersama artefak rilis, dan verifikasi integritas runner.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu identifikasi dampak turun drastis ketika seluruh layanan memiliki berkas SBOM terindeks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan langkah pembuatan SBOM otomatis setelah tahap build dan lampirkan sebagai metadata rilis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tanpa SBOM, audit 25 layanan mikro untuk mencari pustaka rentan memakan rata-rata 30 menit per layanan (12,5 jam); dengan SBOM terpusat, pencarian selesai dalam 5 menit (hemat 99,3 persen). Latihan: Hitung jam audit manual yang dihemat pada 40 layanan mikro bila pemeriksaan manual memakan 20 menit per layanan dibanding 4 menit lewat SBOM.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuatan dan pemanfaatan SBOM di pipeline; tidak membahas regulasi impor ekspor perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Mendukung penandatanganan artefak pada Bab 4 dan audit kepatuhan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memakai skrip unduhan langsung dari internet pada pipeline tanpa verifikasi checksum integritas.</p>
</details>

<details open>
<summary><h3>E. Segmentasi Jaringan dan Audit Akses Jalur Deployment</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Membatasi ruang gerak runner CI/CD agar hanya dapat mengakses lingkungan target dan layanan registry yang secara eksplisit diizinkan.</p>
<h4>Poin bahasan</h4>
<p>Isolasi subnet runner build dari database produksi, penggunaan bastion atau agent internal, serta pencatatan log akses tak terubah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase jalur terisolasi = (Jumlah runner yang tunduk pada aturan egress whitelist / Total runner aktif) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan kredensial dan jalur jaringan antara runner pembangun kode dan runner penyebaran produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 16 runner organisasi, 14 sudah dipasangi pembatasan akses jaringan keluar (egress); cakupan isolasi saat ini adalah (14 / 16) dikali 100 persen = 87,5 persen. Latihan: Hitung berapa runner tambahan yang harus diisolasi bila terdapat 20 runner dan target kebijakan minimal 95 persen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol akses jalur CI/CD; tidak membahas arsitektur firewall perimeter korporasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kontrol keamanan token pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan akses langsung dari runner build publik ke jaringan internal basis data produksi.</p>
</details>

</details>

<details open>
<summary><h2>Bab 15: Strategi Deployment Otomatis dan Manajemen Rilis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pola penyebaran perangkat lunak berisiko rendah ke produksi mulai dari rolling update hingga canary deployment dan migrasi basis data aman.</p>

<details open>
<summary><h3>A. Rolling Update dan Kontrol Kapasitas Maksimal</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Memperbarui instans aplikasi secara bergelombang untuk menjaga ketersediaan layanan tanpa memerlukan dua kali lipat infrastruktur.</p>
<h4>Poin bahasan</h4>
<p>Parameter maxUnavailable dan maxSurge, batas toleransi penurunan kapasitas sementara, serta verifikasi kesehatan tiap gelombang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Durasi rolling update = Jumlah gelombang pembaruan dikali waktu inisialisasi dan verifikasi per gelombang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur maxUnavailable maksimal 25 persen pada jam sibuk agar kapasitas layan tetap memadai selama rilis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Layanan memiliki 12 instans dengan maxSurge 3 dan maxUnavailable 0; pembaruan berlangsung dalam 4 gelombang. Jika tiap gelombang memakan 45 detik, total waktu rilis tanpa penurunan kapasitas adalah 180 detik (3 menit). Latihan: Hitung jumlah gelombang dan durasi rilis untuk 16 instans dengan kapasitas 4 instans per gelombang dan durasi 35 detik per gelombang.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanika deployment bergelombang; tidak membahas konfigurasi BGP jaringan eksternal.</p>
<h4>Keterkaitan</h4>
<p>Dasar sebelum beralih ke pemisahan lingkungan penuh di Blue-Green pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui seluruh instans sekaligus tanpa jeda sehingga layanan mengalami downtime penuh selama aplikasi restart.</p>
</details>

<details open>
<summary><h3>B. Blue-Green Deployment untuk Pergantian Instan</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengoperasikan dua lingkungan produksi identik (Blue dan Green) agar rilis dan pembatalan dapat dilakukan dalam hitungan detik melalui pengalihan trafik.</p>
<h4>Poin bahasan</h4>
<p>Tahap persiapan lingkungan idle, verifikasi awal pra-alihan trafik, peralihan load balancer, dan efisiensi biaya infrastruktur ganda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kebutuhan komputasi puncak selama rilis Blue-Green = 2 dikali kapasitas lingkungan produksi tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Blue-Green untuk layanan kritis yang membutuhkan rollback trafik seketika dan toleran terhadap biaya ganda sementara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kapasitas produksi memerlukan 6 server seharga Rp800.000 per bulan (Rp4.800.000), biaya tambahan untuk menjaga lingkungan Green sementara selama 10 persen waktu bulanan hanya sekitar Rp480.000. Latihan: Hitung biaya ekstra Blue-Green sementara selama 15 persen waktu bulanan untuk 8 server bertarif Rp750.000 per server per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola pengalihan lingkungan Blue-Green; tidak membahas pengadaan fisik pusat data.</p>
<h4>Keterkaitan</h4>
<p>Mendukung rollback instan pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kedua lingkungan Blue dan Green berjalan dengan skema basis data yang saling tidak kompatibel.</p>
</details>

<details open>
<summary><h3>C. Canary Deployment dan Pengalihan Trafik Bertahap</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Mengalirkan sebagian kecil trafik pengguna nyata ke versi baru terlebih dahulu untuk memvalidasi stabilitas sebelum peluncuran menyeluruh.</p>
<h4>Poin bahasan</h4>
<p>Tahapan kenaikan persentase trafik (misalnya 5 persen, 25 persen, 50 persen, 100 persen), indikator kesehatan otomatis (latensi dan error rate).</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase pengguna terdampak jika canary gagal = Porsi trafik tahap aktif dikali jumlah pengguna aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hentikan promosi dan kembalikan trafik ke versi stabil seketika apabila tingkat galat canary melampaui ambang batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20.000 permintaan per menit, canary tahap 1 hanya menerima 5 persen (1.000 permintaan). Jika versi baru memiliki galat, 95 persen trafik (19.000 permintaan) tetap aman di versi stabil. Latihan: Hitung jumlah permintaan yang aman dan terdampak pada tahap canary 10 persen dari total 35.000 permintaan per menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada strategi pengiriman bertahap; tidak membahas desain eksperimen A/B untuk fitur bisnis.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan observabilitas waktu nyata dari Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan trafik canary ke 100 persen secara otomatis tanpa menunggu periode pengamatan metrik yang memadai.</p>
</details>

<details open>
<summary><h3>D. Feature Flags untuk Memisahkan Deploy dan Rilis</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Memisahkan proses pengiriman kode ke produksi dari pengaktifan fitur kepada pengguna akhir melalui sakelar konfigurasi dinamis.</p>
<h4>Poin bahasan</h4>
<p>Jenis feature flag (release, ops, experiment), penghapusan flag usang (flag debt), serta mematikan fitur bermasalah tanpa redeploy.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu pemulihan dengan feature flag = Waktu propagasi konfigurasi ke instans aplikasi (umumnya hitungan detik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jadwalkan tugas pembersihan untuk setiap release flag maksimal dua sprint setelah fitur aktif 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menutup fitur bermasalah dengan rollback penuh memakan 9 menit, sedangkan mematikan feature flag hanya memakan 15 detik (hemat 97,2 persen waktu reaksi). Latihan: Hitung persentase penghematan waktu reaksi jika rollback manual 12 menit digantikan pemutusan feature flag selama 30 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengendalian rilis teknis memakai toggle; tidak membahas penentuan segmentasi pasar.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat praktik trunk-based development dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk ratusan feature flag lama di dalam kode tanpa jadwal pembersihan sehingga alur logika menjadi rapuh.</p>
</details>

<details open>
<summary><h3>E. Migrasi Basis Data Aman (Pola Expand and Contract)</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Menjalankan perubahan skema basis data di dalam pipeline CI/CD tanpa menyebabkan downtime atau kegagalan versi aplikasi lama saat rilis.</p>
<h4>Poin bahasan</h4>
<p>Tahap expand (tambah kolom baru kompatibel), migrasi data latar belakang, deploy kode baru, dan tahap contract (hapus kolom lama).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kompatibilitas maju dan mundur wajib dijaga agar rollback aplikasi tidak memutus akses ke basis data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan penghapusan kolom atau perubahan tipe destruktif ke rilis terpisah setelah tidak ada kode lama yang memakainya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengubah nama kolom secara langsung pada tabel berisi 5.000.000 baris dapat mengunci layanan beberapa menit; dengan pola expand-contract, waktu kunci penulisan pengguna ditekan mendekati 0 detik selama fase transisi. Latihan: Jika tabel berisi 2.000.000 baris disalin bertahap dalam batch 50.000 baris tiap 5 detik, hitung total waktu migrasi latar belakang.</p>
<h4>Batas Cakupan</h4>
<p>Membahas koordinasi perubahan skema dalam deployment pipeline; tidak membahas optimasi query SQL mendalam.</p>
<h4>Keterkaitan</h4>
<p>Wajib dipadukan dengan prosedur rollback aplikasi pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan perintah hapus kolom atau ubah nama kolom destruktif bersamaan dengan rilis awal kode aplikasi baru.</p>
</details>

</details>

<details open>
<summary><h2>Bab 16: Rollback, Pemulihan Insiden, dan Ketahanan Rilis</h2></summary>

<p><strong>Catatan:</strong> Bab ini merancang mekanisme pengembalian versi cepat, pemeriksaan kesehatan pasca-deploy, serta pembelajaran tanpa menyalahkan agar layanan tetap tangguh.</p>

<details open>
<summary><h3>A. Strategi Rollback Otomatis Berbasis Ambang Metrik</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengonfigurasi pipeline deployment agar secara otomatis kembali ke versi stabil terakhir saat metrik kesehatan melampaui batas toleransi.</p>
<h4>Poin bahasan</h4>
<p>Syarat pemicu rollback otomatis (error rate, latensi P95, gagal readiness), batas durasi pengamatan, dan notifikasi pasca-rollback.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu deteksi dan pemulihan (MTTD + MTTR) ditekan ketika keputusan rollback tidak menunggu rapat manual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan aturan jeda pengamatan minimal 5 menit pasca-deploy dengan batas gagal error rate 2 persen untuk memicu rollback.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika rollback manual membutuhkan 18 menit (deteksi 8 menit dan tindakan 10 menit), otomatisasi menurunkan durasi menjadi 3,5 menit (hemat 80,6 persen). Latihan: Hitung persentase penghematan MTTR jika pemulihan manual 24 menit dipangkas menjadi 6 menit dengan rollback otomatis.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada otomasi rollback di pipeline; tidak membahas prosedur tanggap darurat infrastruktur fisik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi Canary dan Blue-Green pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menunggu laporan keluhan pengguna di media sosial sebelum memutuskan untuk mengembalikan rilis yang gagal.</p>
</details>

<details open>
<summary><h3>B. Rollback Berbasis Digest Kontainer dan Helm Revision</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Memanfaatkan identitas digest kontainer yang tidak berubah dan riwayat revisi rilis untuk menjamin pengembalian versi secara presisi.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan rollback tag mutable vs digest SHA-256, pemakaian riwayat revisi paket, dan verifikasi keberadaan artefak lama di registry.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keberhasilan rollback = Kemampuan menarik kembali digest rilis N-1 tanpa melakukan kompilasi ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan kebijakan retensi registry selalu melindungi minimal 5 digest rilis produksi terakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster menyimpan 10 revisi terakhir dengan ukuran rata-rata 90 MB per digest unik; total ruang jaminan rollback hanya 900 MB. Latihan: Hitung ruang registry yang diperlukan untuk menyimpan minimal 8 revisi rollback bagi 5 layanan mikro dengan ukuran image rata-rata 110 MB.</p>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme rollback artefak di registry; tidak membahas instalasi klaster Kubernetes secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan aturan imutabilitas digest dari Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus image rilis produksi sebelumnya dari registry terlalu cepat sehingga proses rollback gagal menarik artefak.</p>
</details>

<details open>
<summary><h3>C. Smoke-Check Gate Pasca-Deployment</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menyisipkan pemeriksaan kewarasan cepat (smoke check) langsung setelah deployment untuk memastikan endpoint kritis merespons benar.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan pemeriksaan liveness/readiness dasar dan smoke check terarah, batas waktu eksekusi singkat (di bawah 60 detik).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio lolos smoke check = (Jumlah endpoint kritis merespons status sehat / Total endpoint diperiksa) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan smoke check otomatis pasca-deploy sebelum menandai rilis berhasil atau menggeser trafik penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pipeline memeriksa 10 endpoint inti dan 9 merespons normal sedangkan 1 mengembalikan galat peladen 500, rasio lolos adalah 90 persen sehingga rilis langsung ditahan dan dibatalkan. Latihan: Berapa endpoint minimal yang harus sehat dari 20 pemeriksaan jika kebijakan mewajibkan 100 persen kelolosan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada gerbang kesehatan operasional pasca-deploy; tidak membahas penyusunan skenario uji regresi QA (Buku 24-29).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan verifikasi Blue-Green pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menandai job deploy hijau hanya berdasarkan keberhasilan perintah unggah tanpa memeriksa apakah aplikasi benar-benar melayani permintaan.</p>
</details>

<details open>
<summary><h3>D. Post-Mortem Tanpa Menyalahkan (Blameless Post-Mortem)</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Mengubah setiap kegagalan rilis menjadi perbaikan permanen pada otomasi pipeline melalui analisis akar masalah yang objektif.</p>
<h4>Poin bahasan</h4>
<p>Struktur dokumen post-mortem, fokus pada perbaikan proses dan gerbang otomatis, serta pelacakan tindakan perbaikan hingga tuntas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio penyelesaian tindakan perbaikan = (Jumlah aksi korektif selesai tepat waktu / Total aksi dari post-mortem) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu tanyakan gerbang otomatis apa yang hilang sehingga galat lolos ke produksi, bukan siapa yang menekan tombol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu kuartal, 4 insiden rilis menghasilkan 12 tindakan perbaikan pipeline dan 10 selesai tepat waktu; rasio penyelesaian adalah (10 / 12) dikali 100 persen = 83,3 persen. Latihan: Hitung rasio penyelesaian jika 15 tindakan perbaikan ditargetkan dan 12 sudah terpasang di pipeline.</p>
<h4>Batas Cakupan</h4>
<p>Membahas budaya pembelajaran kegagalan rilis; tidak membahas evaluasi kinerja personal karyawan.</p>
<h4>Keterkaitan</h4>
<p>Menutup siklus Third Way dari Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Menyalahkan insinyur individu tanpa menambahkan validasi otomatis untuk mencegah kelas kesalahan yang sama berulang.</p>
</details>

<details open>
<summary><h3>E. Pengukuran dan Penurunan Target RTO dan MTTR</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Menetapkan sasaran waktu pemulihan layanan yang terukur serta memantau tren penurunan MTTR melalui latihan rollback terjadwal.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan RTO, RPO, dan MTTR; pelaksanaan game day atau simulasi rollback berkala pada lingkungan staging.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase pencapaian SLA pemulihan = (Jumlah insiden pulih di bawah target RTO / Total insiden) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji prosedur rollback setiap kuartal agar tim terbiasa memulihkan layanan dalam tekanan insiden nyata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Target RTO ditetapkan 15 menit; dari 5 insiden setahun, waktu pemulihan berturut-turut 9, 12, 18, 11, dan 10 menit sehingga 4 dari 5 (80 persen) memenuhi target dengan MTTR 12 menit. Latihan: Hitung MTTR dan persentase kepatuhan target RTO 20 menit untuk insiden berdurasi 14, 22, 16, dan 12 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada metrik pemulihan terkait rilis CI/CD; tidak membahas pemulihan bencana geografis penuh.</p>
<h4>Keterkaitan</h4>
<p>Dihubungkan dengan dasbor metrik DORA pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan target RTO agresif di atas kertas tanpa pernah mempraktikkan simulasi rollback di staging.</p>
</details>

</details>

<details open>
<summary><h2>Bab 17: Observabilitas Pipeline dan Metrik Pengiriman</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara mengumpulkan telemetri dari seluruh platform CI/CD, mengirim peringatan yang relevan, serta menjaga jejak audit kepatuhan.</p>

<details open>
<summary><h3>A. Otomasi Pengumpulan Metrik DORA dari Pipeline</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Mengintegrasikan peristiwa build, merge, deploy, dan insiden untuk menghitung keempat metrik DORA secara otomatis tanpa pencatatan manual.</p>
<h4>Poin bahasan</h4>
<p>Sumber data peristiwa (webhook Git, API CI/CD, sistem pemantau insiden), normalisasi timestamp, dan agregasi mingguan per tim.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lead time for changes = Selisih waktu antara commit masuk ke branch utama hingga artefak berjalan di produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kirim peristiwa terstruktur dari tahap deploy akhir ke basis data metrik guna menghitung tren kecepatan dan stabilitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam 4 minggu, sebuah tim mencatat 40 deployment (rata-rata 10 per minggu), 2 di antaranya gagal (change failure rate 5 persen), dengan rata-rata lead time 4,2 jam. Latihan: Hitung deployment frequency per minggu dan change failure rate bila terjadi 56 deployment dalam 8 minggu dengan 7 rilis memicu perbaikan darurat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengumpulan metrik rekayasa rilis; tidak membahas perancangan dasbor penjualan atau analitik pemasaran.</p>
<h4>Keterkaitan</h4>
<p>Mewujudkan teori DORA yang diperkenalkan pada Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai metrik DORA untuk membandingkan kinerja antar tim secara menghukum sehingga mendorong manipulasi angka.</p>
</details>

<details open>
<summary><h3>B. Deteksi Flaky Build dan Peringatan Kegagalan</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Mengukur tingkat kegagalan build yang tidak konsisten agar kepercayaan pengembang terhadap hasil pipeline tetap tinggi.</p>
<h4>Poin bahasan</h4>
<p>Identifikasi build gagal yang berhasil saat diulang tanpa perubahan kode, pemisahan penyebab jaringan vs ketidakstabilan skrip.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat flaky build = (Jumlah run yang gagal lalu sukses pada retry tanpa perubahan kode / Total run) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau daftar job dengan tingkat kegagalan acak tertinggi dan karantina atau perbaiki dalam sprint berjalan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 200 run mingguan, 14 run gagal pada percobaan pertama lalu hijau saat diulang tanpa perubahan kode; tingkat flaky build adalah (14 / 200) dikali 100 persen = 7 persen. Latihan: Hitung tingkat flaky build bila 9 dari 150 run berbalik status saat diulang tanpa modifikasi kode.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada stabilitas eksekusi pipeline CI/CD; tidak membahas perbaikan logika uji fungsional QA (Buku 24-29).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi retry terbatas pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Membiasakan tim menekan tombol retry setiap kali pipeline merah sehingga kepercayaan pada sinyal otomatis hilang.</p>
</details>

<details open>
<summary><h3>C. Integrasi ChatOps untuk Transparansi Status Rilis</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Mengirimkan ringkasan status build, tautan artefak, dan persetujuan deploy secara rapi langsung ke kanal komunikasi tim.</p>
<h4>Poin bahasan</h4>
<p>Format pesan ringkas (nama layanan, versi, commit, pelaku, status), pembatasan kebisingan kanal, dan tautan langsung ke log.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio sinyal terhadap kebisingan meningkat ketika pesan sukses rutin dipusatkan pada thread atau log terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arahkan peringatan gagal produksi ke kanal insiden berprioritas tinggi dan ringkasan rilis normal ke kanal informasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengirimkan pesan terpisah untuk setiap job dari 15 commit harian menghasilkan 60 notifikasi; merangkumnya menjadi 1 pesan induk per pipeline memangkas notifikasi menjadi 15 (hemat 75 persen). Latihan: Hitung persentase pengurangan pesan kanal bila 96 notifikasi job harian diringkas menjadi 24 pesan ringkas per run.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola notifikasi status CI/CD; tidak membahas tata kelola etika komunikasi internal perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konfigurasi blok post pada Jenkins (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan notifikasi penuh ke seluruh tim pada setiap kegagalan cabang pribadi pengembang.</p>
</details>

<details open>
<summary><h3>D. Pencatatan Audit Log yang Tidak Dapat Diubah</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Memastikan seluruh riwayat perubahan konfigurasi pipeline, persetujuan deploy, dan akses secret tersimpan aman untuk kebutuhan audit.</p>
<h4>Poin bahasan</h4>
<p>Atribut wajib log audit (siapa, apa, kapan, di mana, hash artefak), pengiriman ke penyimpanan terpusat baca-saja, dan kebijakan retensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Masa retensi audit ditentukan oleh ketentuan regulasi industri atau kebijakan kepatuhan internal organisasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kirim salinan log eksekusi pipeline ke sistem penyimpanan eksternal segera setelah job selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 80 eksekusi harian dan ukuran log rata-rata 0,5 MB per run, volume log per hari adalah 40 MB atau 14,6 GB per tahun sebelum kompresi. Latihan: Hitung kebutuhan penyimpanan log tahunan untuk 120 eksekusi harian dengan rata-rata log 0,75 MB per run.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada jejak audit operasional CI/CD; tidak membahas sertifikasi audit hukum formal.</p>
<h4>Keterkaitan</h4>
<p>Mendukung kepatuhan studi kasus enterprise pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan log audit hanya di disk lokal server CI yang mudah tertimpa saat kebijakan pembersihan dijalankan.</p>
</details>

<details open>
<summary><h3>E. Pengukuran SLA dan Ketersediaan Platform CI/CD</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Menentukan target ketersediaan server CI/CD agar hambatan platform tidak memblokir pengiriman fitur seluruh tim rekayasa.</p>
<h4>Poin bahasan</h4>
<p>Perhitungan persentase uptime bulanan, pencatatan menit downtime tak terencana, dan pelaporan performa runner.</p>
<h4>Definisi &amp; notasi</h4>
<p>Uptime persen = ((Total menit periode - Menit downtime) / Total menit periode) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur downtime yang menghentikan eksekusi build kritis serta tetapkan batas anggaran gangguan bulanan (error budget).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam bulan berdurasi 30 hari (43.200 menit), platform CI/CD mengalami gangguan 36 menit; uptime tercapai adalah ((43.200 - 36) / 43.200) dikali 100 persen = 99,92 persen. Latihan: Hitung persentase uptime bulanan (43.200 menit) jika total downtime tak terencana adalah 108 menit.</p>
<h4>Batas Cakupan</h4>
<p>Membahas reliabilitas layanan internal CI/CD; tidak membahas perjanjian tingkat layanan produk ke pelanggan akhir.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan tinjauan kapasitas pada Bab 5 dan Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan gangguan server CI berdurasi singkat yang berulang padahal memotong produktivitas puluhan pengembang sekaligus.</p>
</details>

</details>

<details open>
<summary><h2>Bab 18: Studi Kasus Implementasi CI/CD Enterprise Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep sebelumnya ke dalam arsitektur hibrida nyata untuk organisasi berskala besar dengan kebutuhan kepatuhan ketat di Indonesia.</p>

<details open>
<summary><h3>A. Arsitektur Hibrida: Jenkins On-Premise dan GitHub Actions</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Merancang pembagian beban kerja antara repositori modern di cloud dan layanan inti berregulasi tinggi yang tetap berjalan di jaringan lokal.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan repositori publik/digital ke GitHub Actions dan layanan inti privat ke Jenkins dengan standar artefak seragam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase beban terdistribusi = (Jumlah layanan pada masing-masing platform / Total layanan) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan satu format metadata rilis dan container registry yang dapat diakses aman oleh kedua platform CI/CD.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah institusi memiliki 40 layanan: 28 layanan aplikasi digital berjalan di GitHub Actions (70 persen) dan 12 layanan inti privat tetap di Jenkins on-premise (30 persen). Latihan: Jika 8 layanan inti tambahan dipindahkan ke GitHub Actions, hitung persentase baru layanan di masing-masing platform.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada integrasi arsitektur CI/CD hibrida; tidak membahas rancangan perangkat keras jaringan pusat data.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan materi Jenkins (Bab 5-8), GitHub Actions (Bab 9-11), dan matriks evaluasi (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan satu platform tunggal tanpa mempertimbangkan batas kepatuhan lokasi data atau latensi jaringan internal.</p>
</details>

<details open>
<summary><h3>B. Pipeline Multi-Service untuk Ekosistem Microservices</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Mengorkestrasi puluhan layanan mikro agar dapat dibangun, dipindai, dan dirilis secara independen tanpa saling mengunci jadwal.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan pipeline per layanan, versi kontrak API yang stabil, dan paralelisme runner saat rilis terkoordinasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu rilis paralel penuh = Durasi pipeline layanan paling lambat ditambah waktu verifikasi integrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hindari menggabungkan seluruh layanan mikro ke dalam satu pipeline raksasa yang memaksa rilis bersamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem memiliki 10 layanan mikro dengan rata-rata waktu rilis 6 menit; rilis berurutan memakan 60 menit, sedangkan rilis independen paralel rata-rata hanya 7,5 menit (hemat 87,5 persen). Latihan: Hitung penghematan waktu rilis bila 12 layanan berdurasi 5 menit dijalankan paralel maksimal 6 menit dibanding berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas alur CI/CD pada microservices; tidak membahas pemecahan domain bisnis aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan strategi monorepo filter pada Bab 9 dan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Membangun dependensi berantai kaku antar pipeline layanan sehingga perubahan kecil satu layanan memicu rilis seluruh ekosistem.</p>
</details>

<details open>
<summary><h3>C. Otomasi Kepatuhan, Pemisahan Tugas, dan Persetujuan Rilis</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menerjemahkan persyaratan audit perbankan atau enterprise ke dalam aturan teknis pipeline seperti pemisahan peran pembuat dan penyetuju rilis.</p>
<h4>Poin bahasan</h4>
<p>Prinsip four-eyes (pengembang tidak boleh menyetujui rilis produksinya sendiri), bukti hasil pemindaian otomatis, dan arsip log.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan pemisahan tugas = (Jumlah rilis produksi disetujui pihak independen / Total rilis produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kunci environment produksi dengan aturan required reviewers dari kelompok tim berbeda atau manajer rilis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 rilis produksi kuartalan, seluruhnya melewati tinjauan penyetuju independen dan menyimpan bukti SBOM otomatis sehingga kepatuhan mencapai 100 persen. Latihan: Hitung persentase kepatuhan bila dari 40 rilis produksi terdapat 2 rilis darurat yang lupa didokumentasikan persetujuannya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol kepatuhan otomatis dalam CI/CD; tidak membahas nasihat hukum atau interpretasi pasal regulasi.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan environment protection (Bab 11) dan audit log (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan tanda tangan formulir kertas di luar sistem alih-alih penguncian otomatis pada platform CI/CD.</p>
</details>

<details open>
<summary><h3>D. Analisis Biaya Total Kepemilikan (TCO) Pipeline Tahunan</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Menyusun perbandingan biaya infrastruktur, lisensi runner, serta jam pemeliharaan insinyur antara model dikelola sendiri dan cloud.</p>
<h4>Poin bahasan</h4>
<p>Komponen biaya langsung (komputasi, storage, lisensi) dan biaya tidak langsung (jam perawatan upgrade dan gangguan server).</p>
<h4>Definisi &amp; notasi</h4>
<p>TCO tahunan = Total biaya infrastruktur ditambah total biaya lisensi ditambah biaya jam rekayasa pemeliharaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi ulang TCO setiap tahun mengikuti pertumbuhan jumlah repositori dan frekuensi build tim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Platform self-hosted memerlukan server Rp18.000.000 per tahun dan 120 jam perawatan insinyur seharga Rp250.000 per jam (Rp30.000.000), total TCO Rp48.000.000. Platform cloud seharga Rp36.000.000 dengan 20 jam perawatan (Rp5.000.000) total Rp41.000.000 (hemat Rp7.000.000 atau 14,6 persen). Latihan: Hitung selisih TCO bila biaya server self-hosted Rp14.000.000 ditambah 100 jam perawatan (Rp200.000 per jam) dibanding cloud Rp32.000.000 ditambah 15 jam perawatan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kalkulasi biaya teknis CI/CD; tidak membahas akuntansi pajak korporasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi keputusan hosting pada Bab 10 dan Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Hanya membandingkan harga tagihan server bulanan tanpa menghitung waktu insinyur yang tersita untuk merawat Jenkins.</p>
</details>

<details open>
<summary><h3>E. Peta Jalan Adopsi CI/CD 90 Hari untuk Tim Pengembang</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menyusun tahapan implementasi bertahap dalam 90 hari agar organisasi dapat beralih dari rilis manual menuju Continuous Delivery stabil.</p>
<h4>Poin bahasan</h4>
<p>Fase 1 (Hari 1-30): CI dasar dan build deterministik. Fase 2 (Hari 31-60): kontainer, keamanan, dan staging otomatis. Fase 3 (Hari 61-90): deploy produksi bertahap, rollback, dan metrik DORA.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keberhasilan adopsi diukur dari penurunan lead time dan jumlah langkah rilis manual yang dihilangkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari satu proyek percontohan lalu perluas pola template ke seluruh tim setelah terukur stabil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim awalnya menjalankan 14 langkah rilis manual per deployment; pada Hari ke-30 turun menjadi 9 langkah, Hari ke-60 menjadi 4 langkah, dan Hari ke-90 menjadi 1 langkah persetujuan saja (pengurangan 92,9 persen). Latihan: Hitung persentase pengurangan langkah manual jika tim memangkas 18 langkah awal menjadi 3 langkah pada akhir kuartal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rencana adopsi teknis CI/CD; tidak membahas manajemen perubahan SDM menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh materi teknis dari Bab 1 hingga Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengotomasi seluruh layanan dan seluruh lingkungan sekaligus pada minggu pertama sehingga tim mengalami kelelahan.</p>
</details>

</details>

<details open>
<summary><h2>Bab 19: Checklist Final, Batas Cakupan, dan Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan daftar periksa kesiapan produksi pipeline, penegasan batas cakupan terhadap buku QA, serta daftar pustaka resmi yang dirujuk di sepanjang buku.</p>

<details open>
<summary><h3>A. Checklist Kesiapan Build, Artefak, dan Keamanan</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Memverifikasi seluruh standar teknis tahap integrasi dan keamanan sebelum pipeline dinyatakan siap dipakai di produksi.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan lockfile, build deterministik, multi-stage kontainer, digest kriptografi, SHA-pinning aksi, pemindaian SAST/SCA, serta SBOM.</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor kesiapan = (Jumlah butir checklist terpenuhi / Total butir wajib) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Wajib mencapai minimal 100 persen butir keamanan kritis sebelum pipeline diberi izin menyebar ke produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20 butir pemeriksaan kesiapan, tim telah menyelesaikan 18 butir (skor 90 persen); 2 butir tersisa seperti pengaktifan SHA-pinning wajib dituntaskan sebelum rilis. Latihan: Hitung skor kesiapan persentase apabila 22 dari 25 butir daftar periksa telah diverifikasi lulus.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada daftar periksa teknis CI/CD; tidak membahas audit proses pengujian fungsional QA.</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar teknis dari Bab 3, Bab 4, Bab 10, dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Meloloskan pipeline ke produksi meski masih ada secret statis tersimpan di repositori kode.</p>
</details>

<details open>
<summary><h3>B. Checklist Deployment, Rollback, dan Observabilitas</h3></summary>
<p><em>Rujukan utama: (Forsgren dkk., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Forsgren dkk., 2018). Memastikan setiap jalur pengiriman produksi memiliki strategi pengalihan aman, prosedur rollback teruji, dan telemetri metrik DORA.</p>
<h4>Poin bahasan</h4>
<p>Verifikasi smoke check, kesiapan digest rollback N-1, pembatasan concurrency produksi, notifikasi ChatOps, dan pencatatan audit log.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kesiapan pemulihan = (Jumlah layanan memiliki rollback teruji / Total layanan produksi) dikali 100 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan tinjauan kesiapan pemulihan setiap enam bulan atau setiap kali ada layanan kritis baru diluncurkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 15 layanan produksi, 14 sudah memiliki prosedur rollback otomatis yang diuji di staging; rasio kesiapan pemulihan adalah (14 / 15) dikali 100 persen = 93,3 persen. Latihan: Berapa layanan tambahan yang perlu diuji rollback jika terdapat 25 layanan produksi dan target minimal 96 persen?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kesiapan rilis dan pemulihan; tidak membahas pemantauan performa bisnis produk.</p>
<h4>Keterkaitan</h4>
<p>Merangkum standar operasional dari Bab 15, Bab 16, dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rilis otomatis ke produksi tanpa pernah menguji apakah mekanisme rollback benar-benar berfungsi.</p>
</details>

<details open>
<summary><h3>C. Panduan Eksekusi Mandiri dan Standar Penulisan Kode Pipeline</h3></summary>
<p><em>Rujukan utama: (Smart, 2011)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Smart, 2011). Menetapkan konvensi penamaan job, komentar dokumentasi singkat, dan pengujian perubahan pipeline di cabang terpisah sebelum digabung.</p>
<h4>Poin bahasan</h4>
<p>Standar penamaan stage dan job yang konsisten, validasi sintaks YAML/Jenkinsfile otomatis, dan tinjauan sejawat (peer review).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat keterbacaan berkas meningkat saat setiap berkas pipeline mengikuti urutan blok dan konvensi nama seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu validasi sintaks berkas konfigurasi pipeline menggunakan linter lokal atau CLI sebelum di-commit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tim menerapkan validasi sintaks otomatis dan berhasil menangkap 16 galat YAML lebih awal dari 20 perubahan pipeline bulan lalu, rasio pencegahan dini mencapai 80 persen. Latihan: Hitung persentase pencegahan dini bila 21 dari 25 galat sintaks berhasil tertangkap sebelum masuk repositori.</p>
<h4>Batas Cakupan</h4>
<p>Membahas higienitas penulisan berkas konfigurasi CI/CD; tidak membahas gaya penulisan kode aplikasi backend.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah perawatan lintas Jenkins (Bab 6), GitHub Actions (Bab 9), dan GitLab CI (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Melakukan perubahan berkas pipeline langsung di branch utama tanpa melewati tinjauan sejawat atau validasi sintaks.</p>
</details>

<details open>
<summary><h3>D. Penegasan Batas Cakupan terhadap Rumpun Pengujian (QA)</h3></summary>
<p><em>Rujukan utama: (Kim dkk., 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Kim dkk., 2016). Menegaskan pemisahan tegas antara buku ini dengan seri pengujian perangkat lunak agar fokus rekayasa pengiriman tetap tajam.</p>
<h4>Poin bahasan</h4>
<p>Daftar topik yang termasuk cakupan (CI/CD, Jenkins, GitHub Actions, GitLab CI, build, deploy, rollback, DevSecOps dasar) dan yang dikecualikan (metodologi testing QA).</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas cakupan buku ini berakhir pada pemanggilan skrip gerbang di pipeline; desain kasus uji fungsional, unit, dan beban berada di Buku 24-29 rumpun Pengujian Perangkat Lunak dan QA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arahkan pembaca ke seri pendamping saat membutuhkan rincian penulisan skrip pengujian otomatis QA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari total 19 bab dan 97 subbab di buku ini, seluruh 97 subbab (100 persen) berfokus pada otomasi integrasi, pengemasan, penyebaran, dan pemulihan tanpa menduplikasi teori pengujian QA. Latihan: Periksa rancangan proyek Anda dan hitung rasio langkah yang termasuk otomasi rilis dibandingkan penulisan skrip pengujian QA.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan batas cakupan resmi Blueprint Buku 25 sesuai katalog.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan posisi Buku 25 di cabang DevOps dan SRE dengan seri Buku 26 (Docker) dan Buku 27 (Kubernetes).</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan bab panjang tentang teknik pengujian black-box atau white-box QA ke dalam buku DevOps CI/CD.</p>
</details>

<details open>
<summary><h3>E. Daftar Pustaka Resmi dan Pemetaan Bab</h3></summary>
<p><em>Rujukan utama: (Humble & Farley, 2010)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Sumber rujukan: (Humble & Farley, 2010). Merangkum seluruh sumber primer terverifikasi yang menjadi rujukan utama pada 19 bab dan 97 subbab Blueprint Buku 25.</p>
<h4>Poin bahasan</h4>
<p>Daftar enam rujukan primer buku teks dan dokumentasi resmi beserta pemetaan kontribusinya ke tiap kelompok bab.</p>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh kutipan dalam teks menggunakan format nama penulis dan tahun terbit yang konsisten dengan daftar pustaka di bagian akhir dokumen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan daftar pustaka terverifikasi berikut sebagai acuan penyusunan naskah final tanpa menambah rujukan fiktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Buku ini terdiri atas tepat 19 bab dan 97 subbab yang didukung 6 rujukan primer resmi (rata-rata 5,11 subbab per bab). Latihan: Verifikasi kembali bahwa setiap rujukan yang dikutip pada bagian Tujuan di seluruh 97 subbab tercantum pada daftar pustaka akhir.</p>
<h4>Batas Cakupan</h4>
<p>Membahas indeks referensi resmi Blueprint Buku 25; tidak menambahkan referensi yang belum terverifikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup resmi dokumen Blueprint Buku 25 sebelum proses produksi naskah.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip artikel blog anonim atau buku teks fiktif tanpa nomor ISBN dan tahun terbit yang valid.</p>
</details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Forsgren, N., Humble, J., &amp; Kim, G. (2018). Accelerate: The Science of Lean Software and DevOps. IT Revolution Press. ISBN 978-1-942788-33-1.</li>
<li>GitHub Docs. (2026). GitHub Actions Documentation. https://docs.github.com/actions.</li>
<li>GitLab Docs. (2026). GitLab CI/CD Documentation. https://docs.gitlab.com/ci/examples/.</li>
<li>Humble, J., &amp; Farley, D. (2010). Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation. Addison-Wesley. ISBN 978-0-321-60191-9.</li>
<li>Kim, G., Humble, J., Debois, P., &amp; Willis, J. (2016). The DevOps Handbook. IT Revolution Press. ISBN 978-1-942788-00-3.</li>
<li>Smart, J. F. (2011). Jenkins: The Definitive Guide. O'Reilly Media. ISBN 978-1-4493-0535-2.</li>
</ul>
