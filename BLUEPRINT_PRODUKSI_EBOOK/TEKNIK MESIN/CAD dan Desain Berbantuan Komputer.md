# CAD dan Desain Berbantuan Komputer

> Batas terhadap CAE, Perancangan Mesin, Pemesinan, dan Proses Manufaktur mengikuti [Standar Cakupan dan Anti-Duplikasi](STANDAR_CAKUPAN_DAN_ANTI_DUPLIKASI.md).

## Tujuan Katalog

Katalog ini memetakan 24 ebook tentang computer-aided design (CAD) dan desain berbantuan komputer dalam konteks Teknik Mesin. Cakupannya meliputi konsep dan alur kerja CAD, konstruksi geometri 2D/3D, pemodelan parametrik, perakitan, dokumentasi, komunikasi visual, rekonstruksi geometri, serta pengelolaan dan pertukaran data desain. Beberapa judul membahas penerapan CAD pada kelas komponen tertentu atau antarmuka CAD dengan sistem digital lain, tetapi tetap dari sudut pandang model, fitur, validasi geometri, dan dokumentasi desain.

Katalog ini bukan pengganti blueprint khusus CAE, Perancangan Mesin, Teknik Pemesinan, atau Proses Manufaktur. Analisis kekuatan, optimasi fisik, pemilihan proses produksi, parameter pemesinan, dan perhitungan desain mesin hanya boleh muncul sebagai konteks atau batas antarmuka, bukan sebagai fokus utama. Nama perangkat lunak dapat digunakan sebagai contoh jika diperlukan, tetapi struktur buku harus tetap dapat diterapkan lintas perangkat lunak.

### Kategori prioritas penerbitan

- **P1 — Fondasi:** keterampilan inti yang menjadi prasyarat atau kebutuhan umum bagi sebagian besar pembaca CAD mekanis.
- **P2 — Pengembangan profesional:** keterampilan lanjutan atau alur kerja yang sering dibutuhkan setelah pembaca menguasai pemodelan dasar.
- **P3 — Spesialisasi dan integrasi:** topik untuk konteks desain khusus, pengelolaan sistem, atau proyek terpadu yang lebih tepat diterbitkan setelah fondasi tersedia.

Tingkat keyakinan editorial menunjukkan keyakinan bahwa fokus dan batas buku dapat dibedakan berdasarkan rancangan katalog ini, bukan bukti bahwa judulnya unik di seluruh repositori atau telah divalidasi oleh panel ahli.

## Daftar Judul Ebook

<details>
<summary><strong>Buku 1: Dasar-Dasar CAD untuk Teknik Mesin</strong></summary>

- **Subjudul:** Konsep, antarmuka, sistem koordinat, dan alur kerja awal pemodelan mekanis.
- **Fokus dan batas cakupan:** Memperkenalkan tujuan CAD, dokumen desain, sistem koordinat, unit, pemilihan bidang kerja, navigasi tampilan, penyimpanan, dan alur kerja dasar. Tidak menjadi panduan mendalam untuk gambar teknik, fitur solid lanjutan, atau desain produk khusus.
- **Alasan kelayakan:** Menyediakan fondasi konseptual dan operasional bagi pembaca pemula sebelum memasuki keterampilan yang lebih spesifik.
- **Pembeda dari judul terdekat:** Berbeda dari Buku 02 yang mengajarkan aturan dan konstruksi gambar 2D serta Buku 03 yang berfokus pada konstruksi solid 3D.
- **Potensi tumpang tindih dan pencegahan:** Risiko mengulang tutorial awal di hampir semua buku. Batasi pengulangan pada pengingat singkat dan rujukan prasyarat; materi inti antarmuka dan orientasi hanya ditempatkan di sini.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Tinggi — kebutuhan pengantar dan batas terhadap keterampilan khusus dapat dirumuskan dengan jelas.

</details>

<details>
<summary><strong>Buku 2: Gambar Teknik 2D dengan CAD</strong></summary>

- **Subjudul:** Geometri dasar, proyeksi ortografis, potongan, dan pemberian ukuran untuk komponen mekanis.
- **Fokus dan batas cakupan:** Mengajarkan pembuatan geometri 2D, layer atau pengelompokan objek, proyeksi, garis tersembunyi, tampak potongan dasar, dimensi linear dan sudut, serta keterbacaan gambar. Tidak mendalami template dan anotasi kompleks, GD&T, atau paket dokumentasi produksi lengkap.
- **Alasan kelayakan:** Gambar 2D tetap menjadi media komunikasi teknis penting dan memerlukan latihan yang berbeda dari pemodelan 3D.
- **Pembeda dari judul terdekat:** Buku 08 membahas drafting lanjutan dan sistem anotasi; Buku 07 membahas paket gambar kerja sebagai keluaran dokumentasi dari model.
- **Potensi tumpang tindih dan pencegahan:** Risiko duplikasi dengan Buku 08 dan 07. Buku ini dibatasi pada dasar konstruksi dan pembacaan gambar, bukan standar template tingkat lanjut atau manajemen kelengkapan paket.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Tinggi — pemisahan dasar 2D, drafting lanjutan, dan dokumentasi keluaran cukup tegas.

</details>

<details>
<summary><strong>Buku 3: Pemodelan 3D Solid untuk Komponen Mekanis</strong></summary>

- **Subjudul:** Konstruksi geometri komponen melalui sketch, fitur solid, dan operasi bentuk.
- **Fokus dan batas cakupan:** Berfokus pada pembuatan sketch, ekstrusi, revolusi, lubang, fillet, chamfer, pola fitur, shell, dan operasi solid dasar untuk membangun geometri komponen. Pembahasan menjelaskan pemilihan fitur berdasarkan bentuk akhir, bukan strategi dependensi parametrik yang kompleks.
- **Alasan kelayakan:** Pemodelan solid adalah keterampilan inti CAD mekanis dan memerlukan latihan geometri yang sistematis.
- **Pembeda dari judul terdekat:** Buku 04 mendalami arsitektur fitur, relasi, dependensi, dan stabilitas model; buku ini mengajarkan bagaimana membangun bentuk solid yang benar.
- **Potensi tumpang tindih dan pencegahan:** Risiko pembahasan fitur dan sketch berulang dengan Buku 04. Di sini fitur dibahas sebagai alat konstruksi geometri; evaluasi struktur pohon fitur dan strategi perubahan dialihkan ke Buku 04.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Tinggi — perbedaan antara geometri hasil dan arsitektur parametrik dapat dijaga.

</details>

<details>
<summary><strong>Buku 4: Pemodelan CAD Parametrik dan Arsitektur Fitur</strong></summary>

- **Subjudul:** Dependensi, referensi, urutan fitur, dan strategi membangun model yang mudah diubah.
- **Fokus dan batas cakupan:** Membahas parameter dan ekspresi, referensi sketch, urutan fitur, dependensi, penamaan fitur, datum, stabilitas referensi, pola pemodelan top-down/bottom-up bila relevan, serta diagnosis model yang gagal saat diubah. Tidak berfokus pada pengelolaan konfigurasi produk atau katalog varian.
- **Alasan kelayakan:** Model yang dapat dipelihara membutuhkan strategi dan struktur, bukan hanya urutan perintah untuk menghasilkan bentuk.
- **Pembeda dari judul terdekat:** Buku 03 menitikberatkan konstruksi geometri solid; Buku 20 mengelola pilihan dan varian produk sebagai konfigurasi yang disengaja.
- **Potensi tumpang tindih dan pencegahan:** Risiko mengubah buku ini menjadi buku konfigurasi produk. Parameter dibahas sebagai mekanisme internal model; aturan penamaan varian, matriks opsi, dan validasi konfigurasi ditempatkan di Buku 20.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Tinggi — objek kajian arsitektur model berbeda dari pengelolaan varian produk.

</details>

<details>
<summary><strong>Buku 5: Perakitan 3D dan Kendala Komponen dalam CAD</strong></summary>

- **Subjudul:** Penempatan komponen, relasi perakitan, struktur subrakitan, dan pemeriksaan interferensi geometris.
- **Fokus dan batas cakupan:** Membahas struktur assembly, sistem koordinat komponen, mates/constraints, subrakitan, pola komponen, pemeriksaan interferensi dan celah geometris, serta pengelolaan referensi komponen dalam rakitan. Tidak mendalami animasi urutan gerak atau analisis dinamika.
- **Alasan kelayakan:** Perakitan adalah keterampilan tersendiri karena fokus berpindah dari satu bentuk komponen ke hubungan spasial antarkomponen.
- **Pembeda dari judul terdekat:** Buku 11 menjelaskan gerak dan animasi untuk komunikasi; Buku 16 membahas pustaka komponen standar dan penggunaan ulang desain modular.
- **Potensi tumpang tindih dan pencegahan:** Risiko mencampur perakitan statis, animasi, dan desain modular. Buku ini berfokus pada struktur rakitan dan hubungan geometris statis, dengan gerak dan tata kelola pustaka dialihkan.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Tinggi — objek dan hasil belajar assembly dapat dibedakan dengan jelas.

</details>

<details>
<summary><strong>Buku 6: Pemodelan Permukaan CAD untuk Geometri Kompleks</strong></summary>

- **Subjudul:** Kurva, patch permukaan, kontinuitas, dan pengendalian bentuk bebas.
- **Fokus dan batas cakupan:** Mengulas kurva dan permukaan, loft, sweep, boundary surfaces, kontinuitas geometris, penyambungan permukaan, trimming, serta transisi bentuk yang sulit dibangun hanya dengan fitur solid standar. Tidak menjadi buku desain produk polimer, cetakan, atau analisis kualitas permukaan manufaktur.
- **Alasan kelayakan:** Bentuk bebas dan geometri kompleks membutuhkan pendekatan permukaan yang berbeda dari konstruksi solid prismatik.
- **Pembeda dari judul terdekat:** Buku 03 berfokus pada solid; Buku 12 merekonstruksi bentuk dari data objek yang sudah ada, bukan menciptakan permukaan dari kebutuhan desain saja.
- **Potensi tumpang tindih dan pencegahan:** Risiko permukaan kompleks ikut dibahas sebagai bagian reverse engineering atau desain plastik. Buku ini membahas metode pembentukan dan pengendalian permukaan; konteks rekonstruksi masuk Buku 12 dan aturan desain komponen khusus masuk Buku 21.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — metode pemodelan permukaan memiliki identitas teknis yang jelas.

</details>

<details>
<summary><strong>Buku 7: Penyusunan Gambar Kerja dan Paket Dokumentasi dari Model CAD</strong></summary>

- **Subjudul:** Tampilan gambar, daftar komponen, lembar, dan kelengkapan keluaran desain.
- **Fokus dan batas cakupan:** Mengubah model part dan assembly menjadi drawing sheet, memilih tampak, membuat detail dan potongan, menata lembar, menyiapkan bill of materials bila sesuai, mengelola nomor gambar, dan memeriksa kelengkapan paket dokumen. Tidak mengajarkan dasar gambar 2D dari awal atau mendalami aturan toleransi GD&T.
- **Alasan kelayakan:** Menghasilkan model digital tidak otomatis menghasilkan paket gambar yang dapat dipakai untuk komunikasi desain.
- **Pembeda dari judul terdekat:** Buku 02 mengajarkan dasar gambar 2D; Buku 08 mengembangkan teknik drafting dan anotasi; Buku 09 mendalami bahasa toleransi geometris.
- **Potensi tumpang tindih dan pencegahan:** Risiko menjadikan buku ini kumpulan semua topik gambar. Batasi pada pemilihan tampilan, tata letak, kelengkapan lembar, daftar komponen, penomoran, dan pemeriksaan paket; detail drafting lanjutan dan GD&T dirujuk.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Tinggi — fokusnya adalah produk dokumentasi dan kelengkapannya.

</details>

<details>
<summary><strong>Buku 8: Drafting CAD Tingkat Lanjut untuk Gambar Mekanis</strong></summary>

- **Subjudul:** Template, anotasi kompleks, standar lembar, referensi silang, dan konsistensi dokumentasi 2D.
- **Fokus dan batas cakupan:** Membahas template gambar, gaya dimensi, anotasi bertingkat, leader, detail callout, simbol teknis umum, layer dan standar penamaan, skala lembar, blok atau simbol berulang, serta konsistensi format antarlembar. Tidak mengulang latihan dasar geometri 2D atau mengambil alih materi GD&T.
- **Alasan kelayakan:** Dokumentasi teknis skala besar membutuhkan sistem drafting yang konsisten, bukan sekadar kemampuan menggambar bentuk.
- **Pembeda dari judul terdekat:** Buku 02 mengajarkan konstruksi gambar 2D dasar; Buku 07 berfokus pada kelengkapan paket gambar; Buku 09 mengajarkan makna dan penerapan GD&T.
- **Potensi tumpang tindih dan pencegahan:** Risiko anotasi dan standar masuk ke semua buku gambar. Buku ini berfokus pada sistem drafting, tata letak anotasi, template, dan konsistensi lembar; pemilihan paket dan toleransi tetap di buku masing-masing.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — fokus drafting tingkat lanjut dapat dibatasi tanpa mengulang fondasi.

</details>

<details>
<summary><strong>Buku 9: Toleransi Geometris dan GD&T pada Model dan Gambar CAD</strong></summary>

- **Subjudul:** Datum, kontrol bentuk dan posisi, kerangka kontrol fitur, dan komunikasi maksud desain.
- **Fokus dan batas cakupan:** Memperkenalkan konsep toleransi geometris, datum, feature control frame, simbol dan aturan GD&T yang relevan, serta cara menyajikannya pada gambar atau anotasi model. Pembahasan harus menyatakan standar yang dipakai pada setiap contoh dan memerlukan verifikasi ahli terhadap edisi standar. Tidak menggantikan inspeksi metrologi atau perencanaan proses manufaktur.
- **Alasan kelayakan:** GD&T mempunyai logika, notasi, dan konsekuensi interpretasi yang cukup khusus untuk membutuhkan pembahasan terarah.
- **Pembeda dari judul terdekat:** Buku 08 mengatur teknik drafting dan anotasi umum; buku ini mengajarkan isi teknis dan makna toleransi geometris.
- **Potensi tumpang tindih dan pencegahan:** Risiko mengulang anotasi umum atau masuk ke pengukuran. Batasi pada pemilihan, interpretasi, dan penyajian kontrol geometris; prosedur inspeksi dibahas hanya sebagai konteks pembacaan hasil.
- **Prioritas penerbitan:** P1 — Fondasi.
- **Tingkat keyakinan editorial:** Sedang — pemisahan cakupan jelas, tetapi contoh teknis harus divalidasi ahli dan disesuaikan dengan standar yang dinyatakan.

</details>

<details>
<summary><strong>Buku 10: Visualisasi dan Presentasi Desain Mekanis dengan CAD</strong></summary>

- **Subjudul:** Sudut pandang, material visual, pencahayaan, komposisi, dan komunikasi desain.
- **Fokus dan batas cakupan:** Membahas pemilihan sudut pandang, pengaturan tampilan, warna dan material visual, pencahayaan, komposisi, anotasi presentasi, tangkapan gambar, dan penyusunan visual untuk tinjauan desain. Tidak menjadikan animasi urutan gerak atau simulasi mekanisme sebagai fokus.
- **Alasan kelayakan:** Visual yang efektif membantu pemangku kepentingan memahami bentuk dan keputusan desain tanpa harus membuka model CAD interaktif.
- **Pembeda dari judul terdekat:** Buku 11 berfokus pada perubahan posisi dan gerak dari waktu ke waktu; buku ini berfokus pada representasi visual statis dan presentasi.
- **Potensi tumpang tindih dan pencegahan:** Risiko keduanya menjadi buku rendering. Batasi buku ini pada gambar statis, komposisi, dan narasi visual; urutan gerak, exploded view berurutan, dan animasi ditempatkan di Buku 11.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — hasil akhir dan tujuan komunikasi berbeda dari animasi.

</details>

<details>
<summary><strong>Buku 11: Animasi Perakitan dan Penjelasan Gerak Mekanisme dengan CAD</strong></summary>

- **Subjudul:** Urutan eksplosi, lintasan gerak, keyframe, dan penyampaian mekanisme secara visual.
- **Fokus dan batas cakupan:** Membahas animasi exploded view, urutan pemasangan atau pembongkaran, lintasan komponen, keyframe, kamera, durasi, dan penyajian gerak yang berasal dari kendala assembly atau definisi gerak yang tersedia. Animasi diperlakukan sebagai media penjelasan; validasi dinamika, beban, dan kebenaran fisik gerak tidak menjadi fokus.
- **Alasan kelayakan:** Urutan gerak dan hubungan komponen memerlukan metode komunikasi yang berbeda dari gambar statis.
- **Pembeda dari judul terdekat:** Buku 05 membangun assembly dan kendala geometris; Buku 10 menyusun presentasi visual statis; buku ini menyajikan urutan dan gerak.
- **Potensi tumpang tindih dan pencegahan:** Risiko masuk ke simulasi kinematika atau CAE. Bahas definisi gerak hanya sejauh diperlukan untuk animasi penjelas dan nyatakan bahwa visualisasi tidak otomatis membuktikan validitas fisik.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Sedang — cakupan visual dapat dibatasi, tetapi fitur animasi dan gerak berbeda antarperangkat lunak.

</details>

<details>
<summary><strong>Buku 12: Reverse Engineering Geometri dengan CAD dari Data Pemindaian dan Pengukuran</strong></summary>

- **Subjudul:** Penyelarasan data, rekonstruksi bentuk, fitting permukaan, dan model CAD hasil rekayasa balik.
- **Fokus dan batas cakupan:** Membahas alur dari mesh, point cloud, atau data pengukuran yang tersedia menuju geometri referensi, kurva, permukaan, dan model CAD yang dapat diedit; termasuk penyelarasan, segmentasi, fitting, serta pencatatan asumsi rekonstruksi. Tidak mendalami prosedur inspeksi metrologi, pemindaian sebagai proses laboratorium, atau rekayasa ulang proses produksi.
- **Alasan kelayakan:** Membangun ulang model dari objek/data yang ada merupakan tugas berbeda dari mendesain geometri baru.
- **Pembeda dari judul terdekat:** Buku 06 mengembangkan bentuk permukaan untuk desain; Buku 12 memakai data eksternal sebagai dasar rekonstruksi.
- **Potensi tumpang tindih dan pencegahan:** Risiko bergeser ke alat ukur atau inspeksi. Pengambilan data hanya dijelaskan sebagai sumber input; fokus utama tetap transformasi data menjadi model CAD dan dokumentasi asumsi.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Sedang — identitas topik jelas, tetapi kedalaman perlu disesuaikan dengan akses pembaca terhadap data dan perangkat reverse engineering.

</details>

<details>
<summary><strong>Buku 13: Pemodelan Sheet Metal dengan CAD</strong></summary>

- **Subjudul:** Fitur lembaran, ketebalan, bend, relief, pola datar, dan dokumentasi model.
- **Fokus dan batas cakupan:** Berfokus pada fitur CAD untuk lembaran, flange, bend, hem, relief, aturan ketebalan, urutan fitur, flat pattern, serta pemeriksaan konsistensi model terlipat dan pola datar. Tidak mengajarkan parameter mesin tekuk, urutan produksi, atau perhitungan proses manufaktur sebagai pokok bahasan.
- **Alasan kelayakan:** Model sheet metal mempunyai representasi terlipat dan terbentang serta aturan fitur yang tidak sama dengan part solid umum.
- **Pembeda dari judul terdekat:** Buku 03 mengajarkan pemodelan solid umum; Buku 23 mempersiapkan geometri untuk CAM secara lebih umum, bukan merancang fitur lembaran.
- **Potensi tumpang tindih dan pencegahan:** Risiko berubah menjadi buku proses fabrikasi. Bahas aturan desain hanya sejauh diperlukan agar fitur, flat pattern, dan dokumentasi CAD konsisten; parameter produksi dibatasi sebagai konteks.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — fitur dan keluaran model lembaran memiliki identitas spesifik.

</details>

<details>
<summary><strong>Buku 14: Pemodelan CAD untuk Komponen Las dan Struktur Rangka</strong></summary>

- **Subjudul:** Geometri profil, sambungan, konfigurasi rangka, weldment, dan dokumentasi rakitan.
- **Fokus dan batas cakupan:** Membahas penggunaan profil, pemotongan dan pertemuan batang, sambungan geometris, weldment features, penataan rangka, representasi sambungan las pada model, dan gambar kerja rangka. Tidak menjadi panduan prosedur pengelasan, perhitungan kekuatan sambungan, atau analisis struktur.
- **Alasan kelayakan:** Rangka dan komponen las sering menggunakan pola geometri, profil, dan keluaran dokumentasi yang khas.
- **Pembeda dari judul terdekat:** Buku 15 membahas fixture dan jig sebagai perangkat bantu penempatan/penjepitan; buku ini berfokus pada model rangka dan komponen yang disambung.
- **Potensi tumpang tindih dan pencegahan:** Risiko bertumpang tindih dengan Perancangan Mesin dan Proses Manufaktur. Pertahankan fokus pada fitur CAD, pengelolaan profil, representasi sambungan, dan dokumentasi; kekuatan dan proses las dialihkan ke bidang terkait.
- **Prioritas penerbitan:** P3 — Spesialisasi dan integrasi.
- **Tingkat keyakinan editorial:** Sedang — fokus CAD dapat dipisahkan, tetapi perlu validasi ahli untuk memastikan cakupan tidak melebar ke analisis struktur atau proses las.

</details>

<details>
<summary><strong>Buku 15: Desain CAD Fixture dan Jig untuk Penempatan dan Penjepitan</strong></summary>

- **Subjudul:** Pemodelan datum, elemen locating, clamp, komponen standar, dan dokumentasi perangkat bantu.
- **Fokus dan batas cakupan:** Membahas penerjemahan kebutuhan penempatan dan penjepitan menjadi model fixture/jig, penggunaan locator dan clamp, clearance, akses komponen, subrakitan, pemilihan komponen standar dari pustaka, dan penyusunan gambar kerja. Analisis gaya, desain proses produksi, dan optimasi operasi bukan fokus utama.
- **Alasan kelayakan:** Fixture dan jig menggabungkan part, komponen standar, akses, serta hubungan geometris dalam konfigurasi yang khas.
- **Pembeda dari judul terdekat:** Buku 16 membahas pustaka komponen dan perakitan modular lintas aplikasi; Buku 15 menerapkan pemodelan itu pada perangkat bantu tertentu.
- **Potensi tumpang tindih dan pencegahan:** Risiko menjadi buku perancangan manufaktur umum atau desain mesin. Batasi pada arsitektur model CAD, penempatan, clearance, pemilihan komponen, dan dokumentasi; perhitungan gaya dan rancangan proses dibatasi sebagai prasyarat atau rujukan.
- **Prioritas penerbitan:** P3 — Spesialisasi dan integrasi.
- **Tingkat keyakinan editorial:** Sedang — identitas penerapan jelas, tetapi perlu telaah ahli untuk menjaga batas dengan tooling dan perancangan mesin.

</details>

<details>
<summary><strong>Buku 16: Pustaka Komponen Standar dan Perakitan Modular dengan CAD</strong></summary>

- **Subjudul:** Penggunaan ulang model, struktur komponen, referensi pustaka, dan strategi perakitan yang dapat dipelihara.
- **Fokus dan batas cakupan:** Membahas pengelompokan pustaka, metadata komponen, model komponen standar, aturan penamaan, penggunaan ulang model, struktur modul, referensi komponen, dan praktik assembly modular. Tidak berfokus pada definisi varian produk, aturan konfigurasi, atau otomasi generasi semua opsi.
- **Alasan kelayakan:** Penggunaan ulang komponen mengurangi pemodelan berulang dan menjaga konsistensi desain antarproyek.
- **Pembeda dari judul terdekat:** Buku 20 mengatur varian dan konfigurasi produk; Buku 05 membahas teknik menyusun satu rakitan tanpa fokus tata kelola pustaka.
- **Potensi tumpang tindih dan pencegahan:** Risiko pustaka modular bercampur dengan konfigurasi varian. Buku ini mengelola komponen reusable dan struktur modul; aturan kombinasi opsi dan identitas varian menjadi cakupan Buku 20.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — pengelolaan komponen reusable dapat dipisahkan dari logika konfigurasi.

</details>

<details>
<summary><strong>Buku 17: Pengelolaan Revisi, Versi, dan Baseline Model CAD</strong></summary>

- **Subjudul:** Identifikasi revisi, perubahan desain, status persetujuan, dan keterlacakan berkas.
- **Fokus dan batas cakupan:** Membahas skema penamaan revisi, perbedaan versi kerja dan rilis, catatan perubahan, baseline model, status persetujuan, pengendalian referensi antarberkas, dan pemeriksaan dampak revisi terhadap gambar atau assembly. Tidak menjadi panduan umum pertukaran format atau manajemen proyek perusahaan.
- **Alasan kelayakan:** Model CAD yang benar secara geometri masih dapat menimbulkan kesalahan bila revisi dan status dokumennya tidak jelas.
- **Pembeda dari judul terdekat:** Buku 18 membahas kompatibilitas format dan pemindahan model antarperangkat lunak; buku ini menjaga identitas dan riwayat perubahan.
- **Potensi tumpang tindih dan pencegahan:** Risiko menggabungkan semua tata kelola digital. Batasi pada versi, revisi, baseline, dan jejak perubahan; konversi format dialihkan ke Buku 18 dan skrip otomatis ke Buku 19.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — objek pengelolaan versi berbeda dari transfer data dan otomatisasi.

</details>

<details>
<summary><strong>Buku 18: Pertukaran Format dan Interoperabilitas Model CAD</strong></summary>

- **Subjudul:** Format netral, konversi, validasi geometri, dan diagnosis kehilangan informasi.
- **Fokus dan batas cakupan:** Membahas alasan pemilihan format asli atau netral, proses ekspor-impor, kompatibilitas versi, transfer solid/surface, unit, orientasi, toleransi geometris konversi, serta pemeriksaan geometri dan atribut yang hilang. Tidak membahas pengelolaan revisi sebagai sistem utama atau persiapan lintasan pahat CAM.
- **Alasan kelayakan:** Model yang berpindah antarperangkat lunak dapat mengalami kehilangan fitur, referensi, atau ketepatan geometri sehingga memerlukan pemeriksaan tersendiri.
- **Pembeda dari judul terdekat:** Buku 17 mengelola status versi; Buku 23 menyiapkan model untuk kebutuhan downstream CAM setelah format dan geometri siap.
- **Potensi tumpang tindih dan pencegahan:** Risiko interoperabilitas menjadi istilah payung bagi seluruh alur digital. Fokuskan buku pada transfer dan validasi hasil pertukaran; jangan membahas toolpath atau otomatisasi sebagai materi utama.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Sedang — fokus stabil, tetapi contoh format dan batas transfer bergantung pada perangkat lunak dan versinya.

</details>

<details>
<summary><strong>Buku 19: Otomatisasi Tugas dan Pemodelan Berulang dalam CAD</strong></summary>

- **Subjudul:** Skrip, macro, aturan desain, pemrosesan batch, dan pengurangan pekerjaan manual.
- **Fokus dan batas cakupan:** Membahas identifikasi tugas berulang, macro atau API yang tersedia, otomasi parameter dan properti, penamaan keluaran, pemrosesan batch, validasi hasil, penanganan kesalahan, serta batas pemeliharaan skrip. Tidak menjadi buku konfigurasi produk atau manajemen revisi, walau dapat mengintegrasikan keduanya sebagai contoh.
- **Alasan kelayakan:** Otomasi memerlukan pemikiran algoritmik dan validasi yang berbeda dari pemodelan interaktif manual.
- **Pembeda dari judul terdekat:** Buku 20 mengelola opsi dan varian sebagai aturan produk; Buku 17 mengelola revisi; Buku 19 mengotomatisasi tindakan atau rangkaian kerja yang berulang.
- **Potensi tumpang tindih dan pencegahan:** Risiko menjadi buku scripting umum atau mengulang konfigurasi. Gunakan contoh yang secara nyata mengotomatisasi operasi CAD, dan nyatakan ketergantungan API atau bahasa skrip pada platform.
- **Prioritas penerbitan:** P3 — Spesialisasi dan integrasi.
- **Tingkat keyakinan editorial:** Sedang — identitas materi jelas, tetapi implementasi dan contoh perlu ditentukan setelah platform sasaran dipilih.

</details>

<details>
<summary><strong>Buku 20: Konfigurasi dan Pengelolaan Varian Produk Berbasis CAD</strong></summary>

- **Subjudul:** Parameter pilihan, aturan varian, tabel konfigurasi, dan validasi kombinasi desain.
- **Fokus dan batas cakupan:** Membahas representasi pilihan produk, konfigurasi, keluarga model, tabel desain atau mekanisme setara, aturan kompatibilitas antaropsi, pengelolaan identitas varian, serta validasi kombinasi. Tidak mengajarkan arsitektur fitur parametrik dasar atau membangun pustaka komponen standar dari awal.
- **Alasan kelayakan:** Keluarga produk memerlukan pengelolaan kombinasi dan identitas varian yang berbeda dari pemodelan satu model yang dapat diubah.
- **Pembeda dari judul terdekat:** Buku 04 berfokus pada dependensi dan stabilitas model; Buku 16 berfokus pada komponen standar dan penggunaan ulang modul.
- **Potensi tumpang tindih dan pencegahan:** Risiko varian disamakan dengan parameter dimensi atau modularitas. Fokuskan pada aturan kombinasi, definisi opsi, dan validitas setiap varian sebagai konfigurasi produk yang dapat ditelusuri.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — perbedaan antara struktur model, pustaka reusable, dan logika varian dapat dijelaskan secara operasional.

</details>

<details>
<summary><strong>Buku 21: Pemodelan CAD untuk Komponen Polimer dan Plastik</strong></summary>

- **Subjudul:** Geometri komponen, ketebalan dinding, draft, rib, boss, dan fitur yang mendukung desain plastik.
- **Fokus dan batas cakupan:** Membahas fitur dan pemeriksaan model yang lazim untuk komponen plastik, termasuk ketebalan dinding, draft angle, rib, boss, snap-fit sebagai geometri, parting direction sebagai pertimbangan model, dan dokumentasi fitur desain. Tidak mengajarkan formulasi polimer, parameter mesin injeksi, atau keseluruhan proses manufaktur plastik.
- **Alasan kelayakan:** Geometri komponen plastik mempunyai kendala desain yang perlu diterjemahkan langsung ke fitur dan pemeriksaan model CAD.
- **Pembeda dari judul terdekat:** Buku 22 membahas model komponen cetak dan cor dengan fokus pada parting, draft, dan geometri yang relevan bagi cetakan/cor; buku ini fokus pada desain komponen polimer itu sendiri.
- **Potensi tumpang tindih dan pencegahan:** Risiko duplikasi dengan proses manufaktur atau desain cetakan. Jaga fokus pada geometri produk dan fitur CAD; proses injeksi, pemilihan material, dan desain cetakan lengkap hanya disebut sebagai konteks atau batas.
- **Prioritas penerbitan:** P3 — Spesialisasi dan integrasi.
- **Tingkat keyakinan editorial:** Sedang — fokus dapat dibedakan, tetapi cakupan harus ditelaah ahli agar tidak bergeser ke rekayasa proses polimer.

</details>

<details>
<summary><strong>Buku 22: Pemodelan CAD untuk Komponen Cetak dan Cor</strong></summary>

- **Subjudul:** Parting direction, draft, allowance geometris, dan model komponen untuk kebutuhan cetak atau pengecoran.
- **Fokus dan batas cakupan:** Membahas pemodelan geometri komponen yang mempertimbangkan arah pelepasan, draft, garis pemisah, allowance yang relevan pada model, inti-rongga secara konseptual, serta pemeriksaan bentuk untuk konteks cetak/cor. Tidak menjadi panduan proses pengecoran, desain cetakan lengkap, atau perhitungan termal dan aliran.
- **Alasan kelayakan:** Komponen untuk cetak atau cor mempunyai pertimbangan geometri dan pelepasan yang berbeda dari part mekanis umum.
- **Pembeda dari judul terdekat:** Buku 21 berfokus pada geometri komponen plastik; buku ini berfokus pada fitur dan pertimbangan geometri untuk komponen yang dicetak atau dicor dalam berbagai konteks.
- **Potensi tumpang tindih dan pencegahan:** Risiko cakupan terlalu luas karena cetak dan cor mencakup proses berbeda. Batasi pada pertimbangan model CAD lintas proses dan tandai kebutuhan spesifikasi per proses; proses produksi rinci dialihkan ke Proses Manufaktur.
- **Prioritas penerbitan:** P3 — Spesialisasi dan integrasi.
- **Tingkat keyakinan editorial:** Sedang — topik layak, tetapi perlu validasi ahli untuk menetapkan batas proses cetak/cor yang paling koheren.

</details>

<details>
<summary><strong>Buku 23: Persiapan Geometri CAD untuk Integrasi dengan CAM</strong></summary>

- **Subjudul:** Penyederhanaan model, pemilihan geometri referensi, orientasi benda kerja, dan pemeriksaan kesiapan transfer.
- **Fokus dan batas cakupan:** Membahas persiapan model CAD sebelum digunakan pada alur CAM: pemilihan konfigurasi model yang benar, pengelolaan fitur yang tidak diperlukan, penanganan geometri rusak, orientasi dan referensi, pemisahan geometri desain dan geometri proses, serta pemeriksaan transfer. Tidak mengajarkan strategi toolpath, parameter pemotongan, post-processing, atau operasi mesin.
- **Alasan kelayakan:** Model desain tidak selalu siap langsung digunakan sebagai input CAM; persiapan dan validasi geometri menjadi tahap antarmuka yang khas.
- **Pembeda dari judul terdekat:** Buku 18 berfokus pada pertukaran format dan kompatibilitas antarperangkat lunak; buku ini berfokus pada kesiapan model untuk tujuan downstream CAM.
- **Potensi tumpang tindih dan pencegahan:** Risiko mengambil alih buku CAM atau interoperabilitas. Batasi pembahasan pada kondisi geometri dan transfer; toolpath dan strategi pemesinan harus tetap berada di materi CAM/Teknik Pemesinan.
- **Prioritas penerbitan:** P3 — Spesialisasi dan integrasi.
- **Tingkat keyakinan editorial:** Sedang — batas antarmuka dapat dipertahankan, tetapi istilah “siap CAM” perlu definisi yang disesuaikan dengan alur kerja yang dipilih.

</details>

<details>
<summary><strong>Buku 24: Proyek Terpadu CAD untuk Teknik Mesin: dari Kebutuhan ke Paket Desain</strong></summary>

- **Subjudul:** Studi kasus bertahap yang menggabungkan part, assembly, drawing, revisi, dan presentasi.
- **Fokus dan batas cakupan:** Menggunakan beberapa proyek terarah untuk menerapkan keterampilan CAD yang sudah dipelajari: menerjemahkan kebutuhan, memilih struktur model, membangun komponen, menyusun assembly, menghasilkan drawing, mengelola revisi, dan menyajikan hasil. Setiap proyek harus mempunyai keluaran dan kriteria evaluasi. Tidak mengulang teori pengantar secara panjang atau menggantikan buku khusus tiap teknik.
- **Alasan kelayakan:** Pembaca membutuhkan latihan integratif untuk menghubungkan keterampilan terpisah menjadi alur kerja yang menghasilkan paket desain yang dapat ditinjau.
- **Pembeda dari judul terdekat:** Buku 01 memperkenalkan konsep dan operasi awal; Buku 24 menilai penerapan terpadu melalui studi kasus dan artefak hasil.
- **Potensi tumpang tindih dan pencegahan:** Risiko menjadi ringkasan ulang 23 buku lain. Setiap proyek harus berfokus pada keputusan desain, integrasi beberapa teknik, masalah yang perlu diselesaikan, dan rubrik hasil, dengan teori dasar dirujuk secara singkat.
- **Prioritas penerbitan:** P2 — Pengembangan profesional.
- **Tingkat keyakinan editorial:** Tinggi — fungsi pembelajaran berbasis proyek jelas jika studi kasus dan keluaran dinilai secara konkret.

## Ringkasan Portofolio

1. **Fondasi dan konstruksi model:** Buku 01–04 mencakup orientasi CAD, gambar 2D, solid 3D, dan arsitektur parametrik.
2. **Assembly dan dokumentasi desain:** Buku 05, 07–09, dan 16 mencakup perakitan, keluaran gambar, drafting lanjutan, GD&T, serta penggunaan ulang komponen.
3. **Geometri lanjutan dan komunikasi visual:** Buku 06, 10–12 mencakup pemodelan permukaan, presentasi visual, animasi penjelas, dan reverse engineering.
4. **Pemodelan untuk kelas komponen khusus:** Buku 13–15 dan 21–22 mencakup sheet metal, rangka las, fixture/jig, komponen plastik, serta komponen cetak/cor.
5. **Tata kelola data dan alur digital:** Buku 17–20 dan 23 mencakup revisi, interoperabilitas, otomasi, varian produk, dan persiapan geometri untuk CAM.
6. **Integrasi keterampilan:** Buku 24 menggunakan proyek terpadu untuk menerapkan beberapa keterampilan tanpa menggantikan pembahasan khusus.

## Matriks Pemeriksaan Tumpang Tindih

| Pasangan/kelompok | Risiko yang diperiksa | Keputusan revisi dan batas cakupan final |
|---|---|---|
| 02 dan 08 | Dasar gambar 2D dapat berulang dengan drafting lanjutan. | Buku 02 dibatasi pada konstruksi gambar, proyeksi, dan dimensi dasar; Buku 08 pada template, anotasi kompleks, standar lembar, dan konsistensi dokumentasi. |
| 04 dan 20 | Parameter model dapat disamakan dengan varian produk. | Buku 04 membahas dependensi dan arsitektur fitur internal; Buku 20 membahas opsi, aturan kombinasi, identitas, dan validasi varian. |
| 05, 06, dan 12 | Assembly, surface modeling, dan reverse engineering dapat tercampur. | Buku 05 mengatur relasi komponen dalam rakitan; Buku 06 membentuk permukaan kompleks; Buku 12 merekonstruksi geometri dari mesh, point cloud, atau pengukuran yang sudah tersedia. |
| 07, 08, dan 09 | Paket gambar, anotasi lanjutan, dan toleransi geometris dapat saling mengambil alih. | Buku 07 mengatur keluaran dan kelengkapan paket; Buku 08 mengatur sistem drafting dan anotasi umum; Buku 09 khusus pada konsep dan penyajian GD&T. |
| 10 dan 11 | Visualisasi dapat berubah menjadi buku rendering yang sama dengan animasi. | Buku 10 berfokus pada visual statis dan presentasi; Buku 11 pada urutan, exploded view, dan penjelasan gerak. Animasi tidak dianggap bukti simulasi fisik. |
| 13, 14, 15, 21, dan 22 | Judul spesialis dapat berubah menjadi panduan proses manufaktur atau perancangan mesin umum. | Masing-masing dibatasi pada fitur, geometri, aturan desain yang memengaruhi model, serta dokumentasi CAD. Prosedur produksi dan perhitungan rekayasa bukan fokus. |
| 16 dan 20 | Pustaka komponen modular dapat bertumpang tindih dengan konfigurasi varian. | Buku 16 mengelola komponen standar, penggunaan ulang, dan struktur modul; Buku 20 mengelola opsi dan kombinasi varian produk. |
| 17, 18, 19, dan 23 | Revisi, pertukaran format, otomasi, dan CAD-CAM dapat digabung sebagai alur digital umum. | Buku 17 menangani identitas versi dan jejak perubahan; Buku 18 menangani transfer format dan pemeriksaan kehilangan informasi; Buku 19 mengotomatisasi tugas; Buku 23 menyiapkan geometri untuk CAM tanpa mengajarkan toolpath. |
| 01 dan 24 | Buku proyek dapat mengulang pengantar CAD. | Buku 01 mengajarkan konsep dan keterampilan awal; Buku 24 berisi proyek, keputusan integratif, artefak, dan rubrik penilaian. |
| 03 dan 04 | Fitur solid dan pemodelan parametrik dapat menjadi satu pembahasan berulang. | Buku 03 berfokus pada konstruksi bentuk solid; Buku 04 pada struktur fitur, referensi, dependensi, dan stabilitas saat model diubah. |

</details>

## Risiko dan Catatan Editorial

1. **Bukti lintas repositori terbatas.** File target sebelumnya hanya berisi judul dan catatan tahap katalog. File Teknik Mesin yang diperiksa—CAE dan Simulasi Rekayasa, Perancangan Mesin, Teknik Pemesinan, Proses Manufaktur, Mekanika Teknik, Kinematika Mesin, Teknik Instrumentasi dan Pengukuran, serta Teknik Robotika—juga berupa kerangka tanpa daftar judul individual. Pencarian kode GitHub untuk istilah terkait tidak mengembalikan hasil yang dapat diperiksa. Karena itu, katalog ini tidak mengklaim bahwa 24 judul unik terhadap seluruh repositori; pemeriksaan harus diulang ketika katalog cabang lain mulai diisi atau saat pencarian lintas file tersedia.
2. **Ketergantungan perangkat lunak.** Nama fitur, istilah mates/constraints, sheet metal, surface tools, konfigurasi, API, dan format pertukaran berbeda antarplatform dan versi. Blueprint buku harus menyatakan perangkat lunak/versi contoh dan memisahkan konsep lintas platform dari langkah khusus aplikasi.
3. **Validasi ahli dibutuhkan.** Buku 09 perlu ditinjau ahli GD&T dan standar yang dinyatakan. Buku 14–15 perlu ditinjau agar tidak melebar ke perhitungan struktur, proses las, atau desain proses manufaktur. Buku 21–22 memerlukan tinjauan ahli untuk batas desain komponen plastik dan geometri komponen cetak/cor. Buku 23 perlu mendefinisikan kriteria kesiapan geometri CAM sesuai alur yang dituju.
4. **Standar dan lisensi.** Contoh standar gambar dan GD&T harus menyebut standar serta edisi yang digunakan dan diperiksa terhadap sumber resmi. Pustaka komponen, model contoh, dan tangkapan layar perangkat lunak harus memperhatikan lisensi dan hak penggunaan.
5. **Tidak ada validasi pasar dalam tahap ini.** Prioritas P1–P3 merupakan urutan editorial berdasarkan prasyarat dan cakupan, bukan klaim permintaan pasar atau proyeksi penjualan.
6. **Tahap dokumen.** File ini adalah katalog judul dan batas editorial, bukan blueprint lengkap per buku. Bab, subbab, Brief, dan referensi teknis disusun pada tahap berikutnya setelah katalog disetujui.
