<h1>CAD 2D: Drafting Berbantuan Komputer</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Alur kerja drafting 2D berbantuan komputer (pola AutoCAD dan perangkat lunak CAD 2D sejenis): template dan kop gambar digital, manajemen layer dan properti objek, koordinat presisi dan konstrain 2D, blok dinamis dan atribut, arsiran dan anotasi, gaya dimensi dan skala anotatif, XREF perakitan 2D, layout/paper space dan viewport berskala, tabel gaya plot CTB/STB dan batch publish, format DWG dan DXF, serta otomasi pengantar (tool palette, macro, skrip .scr). TIDAK membahas pemodelan parametrik 3D (milik Buku 21), ekstraksi BOM dari model 3D (milik Buku 22), manajemen PDM/PLM (milik Buku 24), maupun pembuatan toolpath CAM/CNC.</p>

<details>
<summary><h2>Bab 1: Alur Kerja Drafting 2D Digital dari Template hingga Lembar Siap Plot</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alur drafting 2D dari pemilihan template dan pengaturan geometri hingga pemeriksaan serta penerbitan lembar PDF. Pembahasan dibatasi pada prinsip kerja, koordinat, layer, layout, dan plot, bukan pemodelan 3D atau perancangan rinci komponen.</p>

<details>
<summary><h3>A. Peralihan dari Drafting Manual ke CAD 2D</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan perubahan cara kerja saat gambar teknik dipindahkan dari media manual ke lingkungan CAD 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan sedikitnya tiga aspek kerja drafting manual dan CAD 2D serta memilih prosedur digital yang sesuai untuk menghasilkan geometri dan anotasi yang dapat disunting.</p>
<h4>Poin bahasan</h4><p>Ketergantungan drafting manual pada alat gambar dan penggambaran ulang; penyuntingan digital melalui objek, properti, dan perintah; konsistensi garis, huruf, dimensi, serta dokumentasi sebagai dasar keterbacaan gambar teknik.</p>
<h4>Definisi &amp; notasi</h4><p>CAD 2D adalah penyusunan geometri dan anotasi dua dimensi secara berbantuan komputer; objek adalah entitas gambar yang memiliki properti; satuan panjang model pada bab ini dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan satuan dan standar gambar; buat atau buka berkas DWG; gambar geometri dengan ukuran nyata; tambahkan garis, teks, dan dimensi; periksa keterbacaan serta kelengkapan sebelum menyiapkan layout. CAD membantu penyuntingan, tetapi tidak menggantikan verifikasi ukuran dan maksud teknis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: garis benda sepanjang 120 mm digambar sebagai geometri 120 unit pada berkas bersatuan mm, bukan diperkecil berdasarkan ukuran kertas. Latihan: buat profil pelat sederhana dengan garis dan lingkaran, lalu bandingkan kemudahan mengubah satu ukuran dengan sketsa manual.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemilihan material, analisis kekuatan, toleransi desain, atau instruksi manufaktur; materi tersebut menjadi bagian dari pembelajaran gambar teknik dan perancangan komponen.</p>
<h4>Keterkaitan</h4><p>Peralihan ke CAD menjadi prasyarat untuk mengatur standar berkas dan layer pada Subbab B serta membangun geometri pada sistem koordinat di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis adalah menyalin kebiasaan menggambar manual tanpa menetapkan satuan dan properti objek; cegah dengan memeriksa unit berkas serta standar garis sebelum mulai menggambar.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Menyiapkan Template, Layer, dan Standar Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengarahkan pembaca menyiapkan berkas dasar yang konsisten sebelum membuat isi gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat template CAD 2D yang memuat satuan, layer bernama konsisten, properti garis, dan pengaturan dasar yang siap digunakan ulang.</p>
<h4>Poin bahasan</h4><p>Fungsi template sebagai titik awal berkas; penamaan dan pengorganisasian layer menurut tujuan gambar; penerapan jenis garis, tebal garis, dan arsiran yang konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>Template adalah berkas dasar yang menyimpan pengaturan awal; layer adalah lapisan logis untuk mengelompokkan objek; linetype adalah pola garis; tebal garis dinyatakan dalam mm dan ukuran teks pada lembar mengikuti standar dokumentasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: buat berkas baru; tetapkan unit panjang mm; buat layer terpisah untuk garis benda, garis tersembunyi, sumbu, dimensi, teks, dan konstruksi; tetapkan warna, jenis, serta tebal garis; simpan sebagai template. Gunakan penamaan yang konsisten dan pastikan objek mengikuti properti layer bila sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat layer OBJEK dengan garis kontinu dan layer SUMBU dengan pola garis sumbu, lalu simpan pengaturan sebagai template. Latihan: susun enam layer untuk gambar poros sederhana, tetapkan properti tiap layer, dan uji dengan membuat satu objek pada masing-masing layer.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan satu skema nama layer universal untuk semua organisasi; konvensi proyek harus disepakati dan tidak menggantikan persyaratan standar atau kontrak kerja.</p>
<h4>Keterkaitan</h4><p>Template dan layer menjadi dasar untuk geometri terkoordinasi pada Subbab C serta pengaturan tampilan dan anotasi pada Subbab D dan E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis adalah menempatkan semua objek pada satu layer sehingga pengendalian tampilan dan plot sulit; cegah dengan mengelompokkan objek menurut fungsi sejak awal.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 13567-2 (2017)</p>
</details>

<details>
<summary><h3>C. Mengelola Koordinat WCS dan UCS</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas acuan koordinat untuk menempatkan dan menggambar objek secara terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat geometri 2D memakai koordinat absolut dan relatif serta menjelaskan perbedaan WCS dan UCS dalam satu berkas.</p>
<h4>Poin bahasan</h4><p>WCS sebagai sistem koordinat dunia tetap; UCS sebagai sistem koordinat pengguna yang dapat dipindah atau diputar; masukan koordinat Kartesius dan kutub untuk penggambaran 2D.</p>
<h4>Definisi &amp; notasi</h4><p>WCS adalah World Coordinate System dan UCS adalah User Coordinate System; titik dinyatakan sebagai P(x,y), dengan x dan y dalam mm; Δx dan Δy menyatakan perpindahan relatif, sedangkan r dan θ menyatakan jarak serta sudut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk koordinat relatif, P₂ = P₁ + (Δx, Δy); untuk koordinat kutub, Δx = r cos θ dan Δy = r sin θ. Prosedur: tetapkan UCS sesuai bidang kerja; aktifkan masukan koordinat; masukkan titik awal; tentukan titik berikutnya secara absolut atau relatif; kembalikan UCS ke WCS sebelum pemeriksaan bila diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari titik (10,20), masukan relatif @40,0 menghasilkan titik (50,20) mm. Latihan: gambar persegi panjang 60 mm × 30 mm menggunakan koordinat relatif, lalu periksa titik sudutnya dalam WCS.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada koordinat 2D; transformasi 3D, sistem koordinat geografis, dan pengaturan mesin CNC dibahas pada materi tersendiri.</p>
<h4>Keterkaitan</h4><p>Pemahaman koordinat mendukung penggambaran model berskala nyata pada Subbab D dan membantu memeriksa posisi objek sebelum penerbitan lembar pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis adalah mengira UCS yang diputar mengubah geometri model; cegah dengan memeriksa ikon UCS dan mengembalikan sistem ke WCS sebelum mengukur atau menyiapkan berkas.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Memisahkan Model Space dan Paper Space</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan model berskala nyata dengan layout lembar cetak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menempatkan geometri 1:1 di Model Space dan membuat viewport di Paper Space dengan skala yang benar pada lembar gambar.</p>
<h4>Poin bahasan</h4><p>Model Space untuk geometri objek pada ukuran nyata; Paper Space untuk komposisi lembar, bingkai, dan viewport; hubungan skala viewport dengan ukuran tampilan pada kertas.</p>
<h4>Definisi &amp; notasi</h4><p>Model Space adalah ruang kerja model dan Paper Space adalah ruang layout; skala 1:n berarti satu satuan pada kertas mewakili n satuan model; ukuran lembar dan tata letaknya mengikuti format gambar yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika n adalah penyebut skala, panjang pada kertas = panjang model ÷ n. Prosedur: gambar objek 1:1 di Model Space; buat layout; pilih ukuran dan orientasi lembar; buat viewport; tetapkan skala viewport, misalnya 1:2; kunci viewport agar skala tidak berubah saat mengatur tampilan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: panjang model 100 mm pada viewport 1:2 tampil sepanjang 50 mm di kertas. Latihan: buat layout A4 lanskap, tempatkan satu viewport skala 1:1 dan satu viewport skala 1:2, lalu bandingkan ukuran tampilannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan skala yang tepat untuk semua gambar; pemilihan skala harus mempertimbangkan keterbacaan, ukuran lembar, dan kebutuhan dokumentasi proyek.</p>
<h4>Keterkaitan</h4><p>Pengaturan layout memanfaatkan template pada Subbab B dan menjadi landasan untuk menambahkan anotasi serta referensi eksternal pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis adalah mengecilkan geometri model agar muat pada kertas; cegah dengan mempertahankan model 1:1 dan mengatur skala hanya melalui viewport.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>E. Menyusun Anotasi, XREF, dan Paket Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas anotasi dan referensi yang membantu gambar tetap terbaca serta dapat dipertukarkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menambahkan teks dan anotasi yang terbaca pada skala plot, mengelola referensi eksternal, serta menyiapkan berkas pendukung gambar.</p>
<h4>Poin bahasan</h4><p>Huruf teknik, dimensi, dan simbol sebagai informasi gambar; objek annotative untuk menjaga ukuran anotasi pada skala yang dipilih; XREF dan eTransmit untuk merujuk serta mengemas berkas pendukung.</p>
<h4>Definisi &amp; notasi</h4><p>Annotative object adalah objek anotasi yang mendukung skala tampilan; XREF adalah referensi eksternal ke berkas gambar lain; eTransmit adalah sarana pengemasan berkas dan dependensinya; tinggi huruf pada lembar dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk anotasi nonannotative pada model dengan skala 1:n, tinggi model = tinggi huruf yang dikehendaki pada kertas × n. Prosedur: tambahkan teks dan dimensi; pilih gaya serta ukuran huruf; tentukan skala anotasi atau gunakan objek annotative; lampirkan XREF dengan jalur yang sesuai; jalankan eTransmit dan periksa berkas hasil kemasan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tinggi huruf 2,5 mm pada lembar untuk viewport 1:2 memerlukan tinggi model 5 mm bila anotasi tidak annotative. Latihan: tambahkan teks dan dimensi pada dua viewport berskala berbeda, lalu uji kemasannya dengan satu XREF.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengendalian revisi lintas organisasi atau konfigurasi jaringan; pengelolaan dokumen tersebut mengikuti prosedur proyek dan kebijakan tempat kerja.</p>
<h4>Keterkaitan</h4><p>Anotasi disusun setelah geometri dan layout pada Subbab C dan D; pemeriksaan akhir tampilan serta paket berkas dilakukan bersama prosedur plot pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis adalah mengirim gambar dengan XREF yang jalurnya tidak tersedia di komputer penerima; cegah dengan mengemas dependensi melalui eTransmit dan menguji salinan paket.</p>
<p><strong>Sumber:</strong> ISO 3098-1 (2015); Autodesk (2024), AutoCAD User's Guide: Annotative Objects, XREF, and eTransmit</p>
</details>

<details>
<summary><h3>F. Memeriksa Plot Style dan Menerbitkan PDF</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan lembar, pemetaan tampilan garis, dan penerbitan PDF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghasilkan PDF dari layout dengan ukuran lembar, skala viewport, ketebalan garis, dan keterbacaan anotasi yang telah diperiksa.</p>
<h4>Poin bahasan</h4><p>Perbedaan plot style CTB dan STB sebagai metode pengendalian tampilan; pemeriksaan pratinjau, area cetak, skala, dan orientasi; verifikasi PDF serta paket akhir untuk dibagikan.</p>
<h4>Definisi &amp; notasi</h4><p>Plot adalah proses menerbitkan tampilan gambar ke media; CTB memetakan warna ke properti plot dan STB menggunakan gaya bernama; PDF adalah format keluaran dokumen; ketebalan garis dicatat dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: pilih layout dan perangkat PDF; tetapkan ukuran kertas, orientasi, area plot, dan skala layout 1:1; pilih CTB atau STB yang sesuai; aktifkan pemetaan tebal garis bila diperlukan; periksa pratinjau; terbitkan PDF; buka hasilnya untuk memeriksa batas lembar, garis, teks, dan skala. Hindari mengubah skala layout untuk mengoreksi skala viewport.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk layout A4 dengan bingkai pada Paper Space, plot area layout pada skala 1:1 ke PDF dan periksa apakah bingkai serta seluruh anotasi masuk ke halaman. Latihan: terbitkan PDF dari gambar latihan, lalu catat hasil pemeriksaan ukuran kertas, skala, keterbacaan, dan ketebalan garis.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencetakan fisik, kalibrasi printer, atau persetujuan rekayasa; PDF yang terbit tetap memerlukan pemeriksaan sesuai persyaratan proyek.</p>
<h4>Keterkaitan</h4><p>Plot PDF menutup alur yang dimulai dari template pada Subbab B, koordinat model pada Subbab C, layout pada Subbab D, serta anotasi dan referensi pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis adalah memilih CTB atau STB yang tidak sesuai dengan berkas sehingga ketebalan atau warna garis berubah; cegah dengan memeriksa konfigurasi plot style dan pratinjau sebelum menerbitkan PDF.</p>
<p><strong>Sumber:</strong> ISO 128-50 (2001); Autodesk (2024), AutoCAD User's Guide: Plot Styles (CTB/STB)</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Template Gambar (.DWT), Unit Gambar, dan Kop Digital Otomatis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyiapan template gambar metrik, batas ruang gambar, tata letak lembar, dan kop digital dengan data yang diperbarui melalui Field. Pembahasan dibatasi pada lingkungan CAD 2D dan tidak mencakup pemodelan 3D, perancangan komponen, atau konfigurasi plot tingkat lanjut.</p>

<details>
<summary><h3>A. Rancangan Template dan Standar Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan isi awal template .DWT agar gambar baru memakai pengaturan yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menyimpan satu template .DWT yang memuat unit, lapisan, jenis garis, dan pengaturan awal untuk gambar kerja 2D.</p>
<h4>Poin bahasan</h4><p>Pemilihan standar dan versi CAD; penamaan lapisan serta pemisahan fungsi objek; penyimpanan dan pengujian template pada gambar baru.</p>
<h4>Definisi &amp; notasi</h4><p>Template .DWT ialah berkas dasar yang menyimpan pengaturan gambar; layer mengelompokkan objek menurut fungsi, sedangkan nama lapisan dan organisasinya mengikuti kebutuhan dokumentasi. Koordinat model dinyatakan dalam mm setelah unit ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat gambar baru, tetapkan unit dan gaya visual, lalu buat lapisan seperti KONTUR, SUMBU, dan DIMENSI dengan warna serta jenis garis yang sesuai; simpan sebagai berkas .DWT. Buka template sebagai gambar baru dan periksa bahwa pengaturan serta lapisannya tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat lapisan KONTUR untuk garis tampak dan SUMBU untuk garis sumbu, lalu simpan sebagai Template_Metrik.dwt. Latihan: buat template dengan sedikitnya tiga lapisan bernama dan uji dengan membuat gambar baru darinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas struktur awal dan lapisan, bukan standar perusahaan lengkap, pustaka simbol, atau otomasi melalui skrip.</p>
<h4>Keterkaitan</h4><p>Template menjadi prasyarat untuk pengaturan unit dan batas pada subbab B serta tata letak dan kop pada subbab C sampai E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menyimpan gambar biasa dengan ekstensi .DWT tanpa menguji hasilnya; cegah dengan membuka template sebagai gambar baru dan memeriksa pengaturan penting.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) dan ISO 13567-2 (2017); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Unit Metrik, Koordinat, dan Batas Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur satuan milimeter dan wilayah koordinat kerja model agar ukuran geometri tidak keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengatur INSUNITS = 4, memverifikasi unit panjang, dan menetapkan batas kerja gambar dalam mm.</p>
<h4>Poin bahasan</h4><p>Makna unit gambar dan variabel INSUNITS; koordinat Kartesius 2D; penetapan serta pemeriksaan batas gambar.</p>
<h4>Definisi &amp; notasi</h4><p>INSUNITS adalah variabel sistem untuk unit penyisipan, dengan nilai 4 menunjukkan milimeter; UNITS mengatur format dan presisi tampilan unit. Titik ditulis (x, y) dalam mm, sedangkan batas dinyatakan sebagai sudut kiri bawah (xmin, ymin) dan kanan atas (xmax, ymax).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bidang persegi panjang, lebar = xmax − xmin dan tinggi = ymax − ymin. Jalankan UNITS dan pilih desimal serta milimeter; setel INSUNITS ke 4; jalankan LIMITS, masukkan sudut bawah dan atas, lalu gunakan ZOOM All untuk memeriksa wilayah kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk area 420 × 297 mm, masukkan batas (0,0) dan (420,297), lalu verifikasi INSUNITS bernilai 4. Latihan: buat batas 300 × 200 mm dan gambar persegi panjang tepat pada keempat batas tersebut.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas unit dan batas model, bukan konversi unit untuk seluruh proyek, toleransi manufaktur, atau skala pencetakan.</p>
<h4>Keterkaitan</h4><p>Pengaturan unit dan koordinat menjadi dasar penempatan lembar, geometri bingkai, dan pengukuran skala pada subbab C dan E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menganggap pengaturan INSUNITS otomatis mengubah ukuran geometri yang sudah ada; cegah dengan memeriksa dimensi objek dan mengonversi geometri secara terkendali bila diperlukan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>C. Lembar ISO 5457 dan Blok Judul ISO 7200</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun lembar gambar dan blok judul dengan mengacu pada standar ukuran lembar serta medan data dokumentasi teknis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat satu tata letak lembar ISO 5457 dengan bingkai dan blok judul yang memuat medan data pokok ISO 7200.</p>
<h4>Poin bahasan</h4><p>Pemilihan ukuran dan orientasi lembar; area gambar serta bingkai; identitas dan medan data pada blok judul.</p>
<h4>Definisi &amp; notasi</h4><p>Lembar gambar ialah area dokumentasi yang disiapkan untuk penyajian dan pencetakan; blok judul memuat data identifikasi, seperti judul, pembuat, tanggal, nomor dokumen, dan lembar. Ukuran lembar dan jarak bingkai dinyatakan dalam mm serta harus merujuk pada ketentuan standar yang dipakai.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan ukuran lembar dan orientasi sesuai ISO 5457 (1999), gambar bingkai pada ruang kertas atau tata letak yang ditetapkan, lalu susun medan blok judul berdasarkan ISO 7200 (2004). Gunakan garis dan arsiran secara konsisten, serta pastikan area gambar tidak tertutup blok judul.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: siapkan lembar A4 lanskap 297 × 210 mm dan blok judul berisi judul gambar, pembuat, tanggal, dan nomor dokumen; verifikasi ukuran sesuai standar yang dirujuk. Latihan: susun tata letak A3 dengan bingkai dan blok judul, lalu cetak uji ke PDF untuk memeriksa keterbacaan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan satu desain blok judul yang berlaku universal dan tidak membahas aturan administrasi dokumen organisasi tertentu.</p>
<h4>Keterkaitan</h4><p>Subbab B menyediakan unit mm; bingkai dan blok judul di sini menjadi tempat bagi Field otomatis yang dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menyalin ukuran bingkai tanpa memeriksa edisi standar dan ukuran lembar yang dipakai; cegah dengan mencatat acuan standar dan memvalidasi geometri pada ukuran lembar tujuan.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999) dan ISO 7200 (2004); ISO 128-20 (1996) dan ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>D. Field Dinamis untuk Tanggal dan Nama Berkas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan Field agar tanggal dan nama berkas pada kop diperbarui dari properti gambar, bukan diketik ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memasang Field tanggal dan nama berkas pada blok judul, memperbaruinya, dan memastikan hasilnya tampil benar.</p>
<h4>Poin bahasan</h4><p>Perbedaan teks tetap dan Field; pemilihan properti tanggal serta nama berkas; pembaruan Field dan pemeriksaan sebelum penerbitan.</p>
<h4>Definisi &amp; notasi</h4><p>Field adalah teks yang nilainya ditautkan ke properti objek atau gambar dan dapat diperbarui; variabel sistem FIELDEVAL mengatur kondisi evaluasi Field. Tanggal mengikuti format yang dipilih dan nama berkas harus merujuk pada berkas gambar yang aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih sel atau teks blok judul, jalankan FIELD, pilih kategori Date untuk tanggal atau System Variable/Document untuk nama berkas sesuai daftar Field yang tersedia, lalu atur format dan konfirmasi. Jalankan UPDATEFIELD atau gunakan REGEN, simpan gambar, tutup dan buka kembali untuk memeriksa nilai yang ditampilkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: masukkan Field tanggal pada format yyyy-MM-dd dan Field nama berkas pada baris identitas, lalu simpan sebagai Proyek_A.dwg dan periksa pembaruannya. Latihan: salin gambar menjadi Proyek_B.dwg, perbarui Field, dan pastikan nama berkas pada kop mengikuti berkas aktif.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas Field bawaan untuk data identifikasi, bukan pemrograman Field khusus, sistem pengelolaan dokumen, atau penguncian revisi.</p>
<h4>Keterkaitan</h4><p>Blok judul subbab C menyediakan lokasi Field; pemeriksaan dan penerbitan berkas berkaitan dengan prosedur eTransmit pada tahap distribusi.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: mengetik tanggal atau nama berkas sebagai teks biasa sehingga nilainya kedaluwarsa; cegah dengan memasukkan Field dan menjalankan pembaruan sebelum penerbitan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; ISO 3098-1 (2015) dan ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>E. Field Skala, Validasi, dan Penyimpanan Template</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan skala tampilan dengan informasi pada kop, kemudian memvalidasi dan menyimpan template siap pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menampilkan skala viewport sebagai Field, memeriksa konsistensinya, dan menyimpan template yang telah diuji.</p>
<h4>Poin bahasan</h4><p>Rasio skala antara ukuran pada kertas dan ukuran objek; Field skala viewport; validasi tampilan, plot, dan berkas template.</p>
<h4>Definisi &amp; notasi</h4><p>Skala 1:n berarti satu satuan pada kertas mewakili n satuan pada model; untuk model dalam mm, viewport 1:2 menampilkan panjang model 100 mm sebagai 50 mm di kertas. Field skala viewport membaca properti objek viewport dan berbeda dari teks skala yang diketik manual.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan n = ukuran model ÷ ukuran pada kertas. Pada tata letak, buat viewport, pilih skalanya melalui properti viewport, lalu jalankan FIELD dan tautkan Field ke properti skala viewport; perbarui Field, atur plot, dan periksa hasil melalui pratinjau sebelum menyimpan sebagai .DWT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: objek sepanjang 200 mm pada viewport 1:2 seharusnya tercetak sepanjang 100 mm; bandingkan ukuran tersebut pada pratinjau atau hasil PDF. Latihan: buat viewport 1:1 dan 1:2, pasang Field skala masing-masing, lalu simpan salinan uji dan verifikasi nilai serta keterbacaannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemilihan skala untuk seluruh jenis gambar, penyusunan standar plot perusahaan, konfigurasi CTB/STB secara mendalam, atau pengelolaan XREF.</p>
<h4>Keterkaitan</h4><p>Subbab ini melengkapi Field tanggal dan nama berkas pada subbab D; CTB/STB, XREF, dan eTransmit menjadi materi lanjutan untuk pengendalian tampilan serta distribusi gambar.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menulis skala sebagai teks tetap meskipun skala viewport berubah; cegah dengan menautkan Field ke properti viewport dan menguji hasil setelah perubahan skala.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Manajemen Layer, Penamaan Standar ISO 13567, dan Properti Objek</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengorganisasian layer, penamaan yang mengacu pada ISO 13567, serta pengaturan properti objek untuk gambar CAD 2D. Cakupannya meliputi pemisahan jenis informasi, tampilan garis, dan pemeriksaan konsistensi sebelum gambar diterbitkan; bukan pemodelan 3D atau penetapan standar proyek secara menyeluruh.</p>

<details>
<summary><h3>A. Fungsi Layer dan Pemisahan Informasi Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada pembagian informasi gambar ke layer agar objek mudah dikendalikan, diperiksa, dan dicetak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat struktur layer gambar 2D yang memisahkan geometri, dimensi, arsiran, dan sumbu serta menjelaskan fungsi tiap layer.</p>
<h4>Poin bahasan</h4><p>Layer sebagai wadah pengelompokan objek; pemisahan geometri, dimensi, arsiran, dan sumbu; status on/off, freeze/thaw, lock/unlock, dan plot.</p>
<h4>Definisi &amp; notasi</h4><p>Layer adalah kelompok objek dengan properti dan status visibilitas yang dapat dikendalikan bersama. Gunakan nama konseptual seperti G-MAIN, A-DIM, A-HATCH, dan G-CENTRE sebagai contoh proyek, bukan sebagai kode universal ISO; koordinat dan ukuran benda dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Di Layer Properties Manager, buat layer terpisah untuk garis benda, dimensi, arsiran, dan sumbu; tetapkan warna, jenis garis, ketebalan, serta status plot; pilih layer aktif sebelum menggambar. Gunakan perintah LAYER atau LA untuk mengelola layer, lalu periksa visibilitas dengan mematikan dan mengaktifkan tiap layer.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pelat 120 × 80 mm dengan lubang, letakkan kontur pada G-MAIN, ukuran pada A-DIM, arsiran pada A-HATCH, dan garis sumbu pada G-CENTRE. Latihan: buat keempat layer pada gambar latihan, tempatkan satu objek yang sesuai pada tiap layer, lalu uji fungsi on/off tanpa menghapus objek.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan fungsi dan pemisahan informasi, bukan aturan lengkap penamaan proyek, pengaturan lembar, atau pembuatan simbol teknik.</p>
<h4>Keterkaitan</h4><p>Pemisahan layer menjadi prasyarat bagi penamaan ISO 13567 pada Subbab B dan pengaturan properti objek pada Subbab C sampai E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaruh semua objek pada satu layer sehingga visibilitas dan pencetakan sulit dikendalikan; cegah dengan membuat layer sesuai fungsi sebelum menggambar.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Struktur Kode Layer Mengacu ISO 13567-1 dan ISO 13567-2</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara merancang nama layer yang konsisten dengan prinsip pengorganisasian ISO 13567 tanpa menganggap satu susunan kode berlaku untuk semua proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menguraikan komponen nama layer proyek dan menerapkan pola yang terdokumentasi pada sekurangnya empat layer gambar.</p>
<h4>Poin bahasan</h4><p>Penamaan dan pengorganisasian layer CAD; pengelompokan informasi melalui kode atau bidang nama; kebutuhan menetapkan konvensi dan pemetaan proyek.</p>
<h4>Definisi &amp; notasi</h4><p>ISO 13567-1 dan ISO 13567-2 memberikan kerangka untuk organisasi serta penamaan layer, tetapi susunan kode terapan bergantung pada ketentuan dan kebutuhan proyek. Dalam pola contoh, pisahkan bidang disiplin, fungsi, dan deskripsi dengan pemisah yang ditetapkan proyek; panjang bidang dan arti kode harus didokumentasikan, sedangkan ukuran gambar dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel kode proyek berisi bidang nama, arti kode, nilai yang diizinkan, dan aturan pemisah; tetapkan format sebelum membuat layer. Contoh pola proyek: [disiplin]-[fungsi]-[deskripsi], seperti M-GEOM-OUTLINE; validasi tiap nama terhadap tabel, lalu simpan tabel bersama berkas gambar agar pertukaran data tidak bergantung pada tebakan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan tabel proyek yang menetapkan M untuk mekanik, GEOM untuk geometri, dan OUTLINE untuk kontur, nama M-GEOM-OUTLINE dapat dibaca secara konsisten, tetapi bukan klaim kode baku universal ISO. Latihan: tulis tabel kode untuk kontur, dimensi, arsiran, dan sumbu, lalu beri nama layer dan periksa apakah setiap nama dapat diuraikan tanpa ambiguitas.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan satu kode wajib untuk semua organisasi dan tidak membahas struktur data industri selain yang relevan untuk nama layer CAD.</p>
<h4>Keterkaitan</h4><p>Subbab A menetapkan pemisahan fungsi yang kemudian diberi nama; aturan konsistensi nama membantu pertukaran dan pemeriksaan berkas pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut pola nama internal sebagai kode ISO yang universal; cegah dengan mencatat edisi standar, aturan proyek, dan arti tiap bidang dalam tabel yang menyertai gambar.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 13567-2 (2017)</p>
</details>

<details>
<summary><h3>C. ByLayer, ByBlock, dan Pengelolaan Properti Objek</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada pewarisan properti objek dari layer atau blok serta dampaknya terhadap konsistensi gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menetapkan properti objek ke ByLayer, membedakan perilakunya dari ByBlock, dan memeriksa hasilnya pada objek serta blok sederhana.</p>
<h4>Poin bahasan</h4><p>Properti objek dan prioritas tampilan; pewarisan warna, jenis garis, dan ketebalan; perbedaan konteks layer dengan konteks blok.</p>
<h4>Definisi &amp; notasi</h4><p>ByLayer membuat properti objek mengikuti pengaturan layer tempat objek berada, sedangkan ByBlock memungkinkan properti mengikuti konteks penyisipan blok untuk properti yang ditetapkan demikian. ACI adalah indeks warna AutoCAD; nilai properti dapat mencakup warna, linetype, dan lineweight, sementara geometri benda tetap diukur dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih objek, buka Properties, lalu setel Color, Linetype, dan Lineweight ke ByLayer; pastikan layer objek memiliki nilai yang dikehendaki. Untuk uji ByBlock, buat blok sederhana dengan objek yang propertinya ByBlock, sisipkan pada layer berbeda, lalu bandingkan tampilannya; hindari mengandalkan ByBlock sebagai pengganti standar layer.</p>
<h4>Contoh &amp; latihan</h4><p>Jika layer G-MAIN menggunakan ACI 7 dan lineweight 0,35 mm, objek ByLayer pada layer itu mengikuti nilai tersebut; objek dengan warna yang ditetapkan langsung dapat menyimpang. Latihan: ubah properti tiga objek menjadi ByLayer, ubah warna layer, lalu catat objek yang mengikuti perubahan dan objek yang tidak.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembuatan pustaka blok dinamis, pengelolaan warna tampilan layar secara rinci, atau konfigurasi penuh gaya plot CTB/STB.</p>
<h4>Keterkaitan</h4><p>Pengaturan ini menggunakan layer yang dibangun pada Subbab A dan B serta menjadi dasar penerapan warna dan ketebalan garis pada Subbab D dan E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memberi warna langsung pada banyak objek sehingga perubahan layer tidak berpengaruh; cegah dengan menetapkan ByLayer sebagai kebiasaan dan memeriksa pengecualian melalui Properties.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide - Plot Styles, CTB/STB, Annotative Objects, XREF, and eTransmit; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Warna ACI, Jenis Garis, dan Skala LTSCALE</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemilihan warna ACI dan pengaturan skala tampilan pola garis putus-putus agar terbaca pada gambar CAD 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mengatur warna dan jenis garis melalui layer, kemudian menyesuaikan LTSCALE berdasarkan pemeriksaan tampilan gambar.</p>
<h4>Poin bahasan</h4><p>Indeks warna ACI dan penggunaan warna pada layer; jenis garis kontinu, putus-putus, dan sumbu; pengaruh LTSCALE terhadap pola garis.</p>
<h4>Definisi &amp; notasi</h4><p>ACI adalah indeks warna bernomor yang digunakan AutoCAD; arti warna untuk pencetakan bergantung pada pengaturan plot proyek. LTSCALE adalah variabel sistem yang mengendalikan skala pola linetype gambar; nilainya tidak memiliki satuan, sedangkan panjang geometri tetap dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan warna dan linetype ByLayer, pilih jenis garis yang sesuai dari linetype yang telah dimuat, lalu atur LTSCALE dan regen gambar untuk memeriksa pola. Jika panjang pola dasar linetype ialah P dan faktor skala ialah LTSCALE, panjang tampilan pola mengikuti P × LTSCALE; sesuaikan juga faktor skala objek atau viewport bila digunakan, lalu verifikasi hasil cetak.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pola dasar 5 mm dan LTSCALE 2, pola tampil dengan skala panjang 10 mm sebelum pengaruh skala tampilan lain; garis sumbu karena itu dapat tampak terlalu renggang pada gambar kecil. Latihan: muat linetype CENTER, terapkan pada layer sumbu, bandingkan LTSCALE 0,5; 1; dan 2, lalu pilih hasil yang jelas pada pratinjau plot.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan pemetaan warna ACI ke warna cetak yang berlaku universal dan tidak membahas penyusunan file plot style secara lengkap.</p>
<h4>Keterkaitan</h4><p>Subbab C menjelaskan pewarisan properti, sedangkan Subbab E melengkapi pengaturan tampilan dengan konvensi ketebalan garis dan arsiran.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengubah LTSCALE tanpa memeriksa pratinjau atau skala viewport; cegah dengan mengevaluasi pola pada skala cetak yang dituju, bukan hanya pada layar model.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; ISO 128-20 (1996)</p>
</details>

<details>
<summary><h3>E. Ketebalan Garis, Arsiran, dan Konvensi ISO</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan pemisahan layer dengan penerapan hierarki garis dan arsiran yang mudah dibaca pada gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menetapkan ketebalan garis dan arsiran melalui layer serta memeriksa keterbacaan hasil sesuai konvensi gambar teknik.</p>
<h4>Poin bahasan</h4><p>Konvensi jenis garis dan tebal-tipis menurut ISO 128-20; penyajian arsiran menurut ISO 128-50; pengaturan lembar dan blok judul menurut ISO 5457 serta ISO 7200.</p>
<h4>Definisi &amp; notasi</h4><p>Lineweight adalah ketebalan garis yang ditetapkan dalam mm pada properti CAD; angka seperti 0,25 mm atau 0,35 mm merupakan contoh nilai kerja, bukan penetapan wajib untuk setiap gambar. Arsiran menandai area potongan, sedangkan garis sumbu dan garis benda memiliki fungsi penyajian berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan hierarki ketebalan pada tabel proyek, misalnya kontur utama 0,35 mm dan garis dimensi atau arsiran 0,18 mm; terapkan nilainya pada layer, aktifkan tampilan lineweight, lalu periksa plot. Atur jarak dan sudut arsiran agar pola terbaca serta tidak menutupi kontur; pastikan ukuran dan tata letak lembar serta bidang blok judul mengikuti kebutuhan dokumen.</p>
<h4>Contoh &amp; latihan</h4><p>Pada gambar pelat 120 × 80 mm, gunakan contoh 0,35 mm untuk kontur dan 0,18 mm untuk dimensi serta arsiran, kemudian tinjau hasil pada pratinjau plot. Latihan: buat tampak potongan sederhana, tetapkan layer arsiran dan kontur, lalu periksa apakah batas benda tetap jelas setelah dicetak pada lembar yang dipilih.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menggantikan pembacaan lengkap standar ISO untuk pemilihan kelas garis, dan tidak menguraikan seluruh format lembar, kolom identifikasi, atau aturan penulisan teknis.</p>
<h4>Keterkaitan</h4><p>Subbab D mengatur warna dan pola garis; hasilnya diterapkan bersama ketebalan di sini, sementara penataan teks dan informasi lembar terkait dengan Subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai ketebalan sama untuk semua layer sehingga kontur dan informasi pendukung sulit dibedakan; cegah dengan tabel lineweight proyek dan pemeriksaan pratinjau plot.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>F. Validasi Standar Layer dan Properti Garis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada validasi konsistensi standar layer, warna ACI, LTSCALE, dan ketebalan garis pada gambar CAD 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memeriksa kesesuaian nama dan fungsi layer, penerapan warna ACI, skala pola garis LTSCALE, serta ketebalan garis berdasarkan konvensi proyek dan rujukan ISO 13567-1 serta ISO 128-20.</p>
<h4>Poin bahasan</h4><p>Konsistensi nama dan fungsi layer terhadap tabel standar proyek; kesesuaian warna ACI dan properti ByLayer; keterbacaan pola garis pada pengaturan LTSCALE; serta hierarki ketebalan garis menurut konvensi proyek dengan acuan ISO 128-20 dan organisasi layer ISO 13567-1.</p>
<h4>Definisi &amp; notasi</h4><p>Validasi layer adalah pemeriksaan bahwa nama, fungsi, warna ACI, linetype, dan lineweight sesuai dengan tabel standar proyek. ACI merupakan indeks warna AutoCAD; LTSCALE mengendalikan skala pola linetype gambar. Ketebalan garis dinyatakan dalam mm, sedangkan kode dan susunan nama layer perlu mengikuti ketentuan proyek yang didokumentasikan selaras dengan kerangka ISO 13567-1.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap layer dengan tabel standar proyek dan tandai nama, fungsi, warna ACI, linetype, atau lineweight yang menyimpang. Pastikan properti objek menggunakan ByLayer bila ditetapkan oleh standar; tinjau pola garis pada skala gambar yang dituju dan sesuaikan LTSCALE bila perlu. Periksa tampilan lineweight serta hierarki ketebalan terhadap konvensi proyek dan prinsip penyajian garis ISO 128-20, kemudian catat hasil validasi dan koreksi yang dilakukan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tabel proyek menetapkan layer kontur menggunakan warna ACI tertentu, linetype Continuous, dan lineweight 0,35 mm, periksa bahwa nama layer serta objek pada layer itu mengikuti ketentuan tersebut; lakukan pemeriksaan serupa pada layer sumbu dengan linetype yang sesuai dan LTSCALE yang menghasilkan pola terbaca. Latihan: validasi layer kontur, dimensi, arsiran, dan sumbu terhadap tabel proyek, lalu catat setiap ketidaksesuaian warna, skala pola, atau ketebalan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini terbatas pada validasi standar layer dan properti garis. Pengaturan serta proses plotting CTB/STB dibahas pada Bab 13, sedangkan pengemasan berkas dan dependensi untuk penyerahan dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Validasi ini merangkum penerapan pemisahan layer, penamaan, pewarisan properti, warna ACI, LTSCALE, dan ketebalan garis pada Subbab A sampai E. Untuk proses plotting CTB/STB, rujuk Bab 13; untuk pengemasan berkas, rujuk Bab 17.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap nama layer, warna ACI, atau lineweight yang dipakai sebagai ketentuan universal tanpa memeriksa tabel proyek, atau menilai pola garis hanya dari tampilan layar; cegah dengan memvalidasi tiap properti terhadap standar proyek dan memeriksa pola pada skala yang dituju.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 128-20 (1996)</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Geometri Presisi: Koordinat Kartesius, Polar, Object Snap, dan Tracking</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan geometri 2D melalui koordinat, Object Snap, tracking, dan Ortho dalam alur kerja CAD. Pembahasan dibatasi pada masukan serta pemeriksaan posisi dan arah objek, bukan pemodelan 3D atau toleransi manufaktur.</p>

<details>
<summary><h3>A. Koordinat Absolut dan Relatif Kartesius</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memusatkan latihan pada penentuan titik dengan koordinat absolut dan relatif Kartesius.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menggambar segmen garis 2D dengan koordinat absolut dan relatif serta memeriksa posisi titik akhirnya.</p>
<h4>Poin bahasan</h4><p>Titik absolut terhadap UCS; perpindahan relatif @dx,dy; pengaruh satuan dan layer pada gambar kerja.</p>
<h4>Definisi &amp; notasi</h4><p>Koordinat absolut (x,y) menyatakan posisi terhadap titik asal UCS, sedangkan @dx,dy menyatakan perpindahan dari titik terakhir; x, y, dx, dan dy dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk titik awal A(x₁,y₁), titik akhir B(x₂,y₂) diperoleh dari B=(x₁+dx,y₁+dy). Jalankan LINE, masukkan titik awal absolut, masukkan @dx,dy untuk titik berikutnya, lalu tekan Enter untuk mengakhiri perintah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: mulai di (20,15), lalu masukkan @40,25; titik akhir ialah (60,40) mm. Latihan: gambar tiga segmen berurutan dengan perpindahan (30,0), (0,20), dan (-30,-20) mm, lalu periksa titik akhirnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas sistem koordinat 3D, UCS berputar, atau pengaturan struktur layer secara lengkap.</p>
<h4>Keterkaitan</h4><p>Materi ini menjadi prasyarat untuk koordinat polar pada Subbab B dan pemilihan titik presisi dengan Object Snap pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memasukkan dx,dy tanpa awalan @ sehingga nilainya dibaca sebagai koordinat absolut; pastikan format masukan sesuai jenis koordinat.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Koordinat Polar dan Sudut Arah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan masukan jarak dan sudut untuk membuat segmen dengan arah terkontrol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat segmen dengan format @r&lt;theta dan memverifikasi panjang serta arah hasilnya.</p>
<h4>Poin bahasan</h4><p>Jarak polar relatif; sudut terhadap sumbu X positif; hubungan koordinat polar dan Kartesius.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam @r&lt;theta, r adalah jarak dalam mm dan theta adalah sudut dalam derajat; arah positif sudut mengikuti aturan sistem koordinat CAD yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Komponen perpindahan ialah dx=r cos(theta) dan dy=r sin(theta). Jalankan LINE, tentukan titik awal, masukkan @r&lt;theta, lalu periksa panjang dan sudut melalui properti objek atau ukuran yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: @50&lt;30 menghasilkan dx sekitar 43,30 mm dan dy 25 mm. Latihan: dari titik (10,10), buat tiga segmen sepanjang 40 mm dengan sudut 0°, 45°, dan 90°, lalu catat koordinat ujungnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas transformasi koordinat, konversi sudut untuk pemrograman, atau konstruksi kurva polar.</p>
<h4>Keterkaitan</h4><p>Materi ini menggunakan konsep titik dan perpindahan pada Subbab A serta menjadi dasar penggunaan Polar Tracking pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah keliru membaca satuan sudut atau orientasi sudut; periksa pengaturan sudut gambar dan uji dengan arah 0° serta 90°.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>C. Object Snap untuk Titik Geometri Kunci</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemilihan titik geometris yang tepat menggunakan Endpoint, Center, Tangent, dan Perpendicular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mengaktifkan dan menggunakan empat mode Object Snap untuk menempatkan titik tanpa mengandalkan perkiraan visual.</p>
<h4>Poin bahasan</h4><p>Endpoint pada ujung objek; Center pada pusat lingkaran atau busur; Tangent dan Perpendicular untuk relasi geometri.</p>
<h4>Definisi &amp; notasi</h4><p>Object Snap atau OSNAP menangkap titik acuan pada objek; Endpoint, Center, Tangent, dan Perpendicular adalah mode tangkap, sedangkan satuan koordinat gambar pada latihan ini ialah mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan OSNAP melalui status bar atau pengaturan drafting, pilih mode yang dibutuhkan, jalankan perintah gambar, lalu dekati objek hingga penanda snap muncul dan klik. Untuk Tangent atau Perpendicular, arahkan kursor pada objek sasaran saat perintah meminta titik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gunakan LINE dari Endpoint sebuah garis ke Center sebuah lingkaran, lalu buat garis lain yang Tangent pada lingkaran. Latihan: gambar garis dari Endpoint ke Perpendicular pada garis lain dan pastikan penanda snap terlihat sebelum memilih titik.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan seluruh mode OSNAP, kendala geometri parametrik, atau analisis toleransi kontak.</p>
<h4>Keterkaitan</h4><p>Koordinat pada Subbab A dan B memberi kendali numerik, sedangkan OSNAP menyediakan acuan geometris yang melengkapi masukan tersebut.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memilih titik saat mode snap yang tepat tidak aktif; aktifkan hanya mode yang diperlukan dan pastikan simbol penanda sesuai sebelum klik.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) &amp; ISO 128-50 (2001); Autodesk (2024), AutoCAD User's Guide</p>
</details>

<details>
<summary><h3>D. Polar Tracking, OSNAP Tracking, dan Ortho</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan bantuan arah dan penjajaran untuk mempercepat konstruksi geometri yang tetap terkontrol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memilih mode tracking atau Ortho yang sesuai dan menggambar garis pada arah yang ditentukan.</p>
<h4>Poin bahasan</h4><p>Polar Tracking untuk arah sudut; OSNAP Tracking untuk penjajaran dari titik snap; Ortho untuk gerak horizontal atau vertikal.</p>
<h4>Definisi &amp; notasi</h4><p>Polar Tracking menuntun kursor pada sudut yang ditetapkan, OSNAP Tracking membangun jalur sementara dari titik tangkap, dan Ortho membatasi arah pada sumbu horizontal atau vertikal; jarak masukan dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Atur sudut Polar Tracking sesuai kebutuhan, aktifkan OSNAP Tracking dan mode snap acuannya, lalu arahkan kursor pada jalur bantu sebelum memasukkan jarak. Gunakan Ortho untuk segmen sumbu tegak lurus, dan nonaktifkan Ortho saat memerlukan arah bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari Endpoint, aktifkan Ortho dan masukkan panjang 60 mm untuk membuat garis horizontal; lalu gunakan Polar Tracking 45° untuk segmen sepanjang 30 mm. Latihan: buat bentuk bertingkat dengan dua penjajaran OSNAP Tracking dan satu segmen 45°.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembuatan makro, otomasi perintah, atau penyesuaian antarmuka secara mendalam.</p>
<h4>Keterkaitan</h4><p>Tracking bekerja bersama mode OSNAP pada Subbab C, sedangkan masukan jarak dan sudut mengikuti prinsip koordinat Subbab A dan B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap jalur tracking sebagai objek gambar; jalur tersebut hanya petunjuk sementara, sehingga pastikan titik akhir dikonfirmasi melalui perintah aktif.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>E. Alur Kerja Terpadu dan Pemeriksaan Geometri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan koordinat dan bantuan tangkap dalam satu alur kerja, lalu memeriksa keteraturan gambar 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menyelesaikan profil 2D sederhana dengan koordinat terukur, snap yang sesuai, dan pemeriksaan hasil sebelum gambar disimpan.</p>
<h4>Poin bahasan</h4><p>Urutan masukan geometri; pemeriksaan titik dan arah; konsistensi gambar terhadap konvensi dokumentasi teknik.</p>
<h4>Definisi &amp; notasi</h4><p>Profil 2D adalah rangkaian segmen pada bidang gambar; titik memakai koordinat (x,y), perpindahan relatif memakai @dx,dy, masukan polar memakai @r&lt;theta, dan panjang dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan satuan dan titik awal, gambar segmen dengan koordinat yang direncanakan, gunakan OSNAP pada titik hubungan, lalu manfaatkan tracking atau Ortho sesuai arah. Periksa titik akhir, panjang, dan sambungan objek sebelum menyimpan gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari (0,0), masukkan @80,0, @0,40, dan @-80,0, lalu tutup profil dengan OSNAP Endpoint ke titik awal. Latihan: buat profil bertingkat dengan sedikitnya enam segmen, termasuk satu perpindahan polar dan satu sambungan menggunakan OSNAP.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengajarkan pemilihan kertas, pengisian kolom blok judul, atau standardisasi huruf dan garis secara terperinci.</p>
<h4>Keterkaitan</h4><p>Alur ini menggabungkan Subbab A sampai D dan menjadi landasan untuk pembahasan tata letak, anotasi, serta penyajian gambar pada bab lain.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah membiarkan celah kecil antarruas akibat pemilihan titik perkiraan; gunakan OSNAP Endpoint dan periksa keterhubungan profil sebelum melanjutkan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Bethune &amp; Byrnes (2023)</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Perintah Gambar dan Modifikasi Inti untuk Komponen Mekanikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi geometri 2D dan modifikasi dasar untuk komponen mekanikal, termasuk pola lubang dan komponen simetris. Materi dibatasi pada pembuatan serta penyuntingan geometri; anotasi lengkap, toleransi gambar, dan keluaran produksi dibahas di bab lain.</p>

<details>
<summary><h3>A. Konstruksi Garis dan Poligon</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memusatkan latihan pada garis dan poligon dengan koordinat terkontrol serta pengelolaan layer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membangun profil pelat sederhana dari koordinat dalam mm dan menempatkan geometri pada layer yang sesuai.</p>
<h4>Poin bahasan</h4><p>Garis dengan koordinat absolut dan relatif; poligon beraturan dengan jumlah sisi dan jari-jari tertentu; pemisahan geometri berdasarkan fungsi layer.</p>
<h4>Definisi &amp; notasi</h4><p>Garis adalah segmen lurus antara dua titik; poligon adalah bidang tertutup bersisi lurus. Gunakan x dan y untuk koordinat, n untuk jumlah sisi, R untuk jari-jari dalam mm, serta nama layer yang konsisten dengan tujuan gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk langkah relatif, titik berikutnya dihitung sebagai x₂ = x₁ + Δx dan y₂ = y₁ + Δy. Jalankan LINE, masukkan titik awal dan titik-titik berikutnya, lalu tutup profil; untuk poligon, jalankan POLYGON, masukkan n, pilih pusat, tentukan opsi Inscribed atau Circumscribed, lalu masukkan R.</p>
<h4>Contoh &amp; latihan</h4><p>Buat profil siku melalui (0,0), (60,0), (60,30), dan (0,30), lalu tutup garis; buat poligon enam sisi dengan R = 20 mm. Latihan: gambar pelat bertingkat sesuai koordinat yang ditentukan pengajar dan tempatkan profil pada layer geometri.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemodelan 3D, konstruksi permukaan bebas, atau dimensi dan toleransi manufaktur.</p>
<h4>Keterkaitan</h4><p>Koordinat dan layer menjadi prasyarat bagi konstruksi lingkaran, busur, serta penyuntingan profil pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Profil tidak tertutup karena titik akhir meleset dari titik awal; gunakan opsi penutupan yang tepat dan periksa sambungan dengan osnap Endpoint.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) dan ISO 13567-2 (2017); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Konstruksi Lingkaran dan Busur</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas konstruksi unsur melingkar sebagai dasar kontur dan fitur komponen mekanikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menggambar lingkaran dan busur dengan pusat, jari-jari, serta titik batas yang ditentukan dalam mm.</p>
<h4>Poin bahasan</h4><p>Lingkaran berdasarkan pusat dan radius; busur berdasarkan titik atau parameter; pemakaian osnap untuk menjaga hubungan geometri.</p>
<h4>Definisi &amp; notasi</h4><p>Lingkaran adalah kurva tertutup yang setiap titiknya berjarak r dari pusat; busur adalah bagian dari lingkaran. Gunakan C(x,y) untuk pusat, r untuk radius, d = 2r untuk diameter, dan θ untuk sudut busur.</p>
<h4>Rumus &amp; prosedur</h4><p>Persamaan lingkaran ialah (x − x₀)² + (y − y₀)² = r², dengan semua ukuran linear dalam mm. Jalankan CIRCLE, pilih pusat dan masukkan radius atau diameter; untuk busur, jalankan ARC dan tentukan pilihan titik awal, pusat, titik akhir, atau parameter lain sesuai opsi perintah.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar lingkaran berpusat di (40,25) dengan diameter 18 mm, lalu buat busur konsentris berjari-jari 30 mm yang membentang 90°. Latihan: konstruksi kontur setengah lingkaran dan garis singgungnya dengan osnap yang sesuai.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas konstruksi kurva kompleks, spline, atau analisis kekuatan komponen.</p>
<h4>Keterkaitan</h4><p>Lingkaran dan busur menjadi unsur dasar untuk fillet, pola lubang, dan kontur hasil trim pada subbab C sampai E.</p>
<h4>Kesalahan umum</h4><p>Busur dibuat dengan arah atau titik akhir yang keliru; periksa urutan pemilihan titik dan arah sudut sebelum menyelesaikan perintah.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) dan ISO 128-50 (2001); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>C. Fillet, Chamfer, dan Offset Berparameter</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pembentukan sudut dan kontur sejajar dengan nilai parameter yang dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menerapkan fillet, chamfer, dan offset pada profil 2D dengan nilai radius atau jarak yang ditentukan.</p>
<h4>Poin bahasan</h4><p>Fillet dengan radius tetap; chamfer dengan dua jarak atau jarak dan sudut; offset sejajar untuk kontur dan tebal nominal.</p>
<h4>Definisi &amp; notasi</h4><p>Fillet adalah lengkung penghubung dua unsur; chamfer adalah bidang serong pengganti sudut; offset membentuk salinan berjarak tetap. Gunakan R untuk radius fillet, d₁ dan d₂ untuk jarak chamfer, serta s untuk jarak offset, semuanya dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk chamfer siku dengan jarak sama, d₁ = d₂ = d; panjang sisi serong ialah d√2. Jalankan FILLET, tetapkan Radius, lalu pilih dua unsur; jalankan CHAMFER, tetapkan Distance atau Angle, lalu pilih unsur; jalankan OFFSET, masukkan s, pilih objek dan sisi tujuan.</p>
<h4>Contoh &amp; latihan</h4><p>Terapkan fillet R = 4 mm pada dua sisi siku, chamfer 3 mm pada kedua sisi sudut lain, dan offset kontur luar sebesar 2 mm. Latihan: modifikasi profil pelat latihan dengan parameter yang diberikan dan verifikasi jarak hasil offset.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan nilai radius atau chamfer berdasarkan standar desain produk, dan tidak membahas sambungan las maupun pemesinan.</p>
<h4>Keterkaitan</h4><p>Profil yang telah dibentuk dapat diteruskan ke operasi trim dan extend pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Offset ditempatkan pada sisi yang salah; tentukan sisi tujuan secara eksplisit dan ukur jarak hasilnya sebelum melanjutkan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>D. Trim dan Extend untuk Merapikan Profil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengarahkan penggunaan trim dan extend untuk menyelesaikan batas geometri tanpa mengubah ukuran rancangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memotong dan memperpanjang garis atau busur hingga batas yang ditentukan pada profil mekanikal.</p>
<h4>Poin bahasan</h4><p>Penentuan batas potong; pemilihan segmen yang dihapus atau diperpanjang; pemeriksaan pertemuan dan penutupan kontur.</p>
<h4>Definisi &amp; notasi</h4><p>TRIM menghapus bagian objek yang melewati batas potong; EXTEND memperpanjang objek sampai batas. Gunakan B untuk batas, P untuk titik perpotongan, dan L untuk panjang segmen dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Panjang segmen garis antara P₁(x₁,y₁) dan P₂(x₂,y₂) ialah L = √((x₂ − x₁)² + (y₂ − y₁)²). Jalankan TRIM, tentukan batas dan segmen yang dipotong; jalankan EXTEND, tentukan batas dan objek yang diperpanjang, lalu periksa hasil dengan zoom dan osnap Endpoint.</p>
<h4>Contoh &amp; latihan</h4><p>Garis dari (0,0) ke (50,0) yang dipotong pada batas vertikal x = 35 menghasilkan panjang sisa L = √((35 − 0)² + (0 − 0)²) = 35 mm. Perpanjang dua garis hingga bertemu batas lingkaran, lalu potong bagian yang berada di luar kontur; ukur sisa segmen untuk memastikan letak pertemuan. Latihan: rapikan profil pelat dengan tiga batas potong dan dua objek yang perlu diperpanjang.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penyuntingan topologi 3D, penggabungan solid, atau perbaikan otomatis gambar hasil impor.</p>
<h4>Keterkaitan</h4><p>Trim dan extend menyelesaikan geometri dasar sebelum pola lubang dan pencerminan pada subbab E dan F.</p>
<h4>Kesalahan umum</h4><p>Segmen yang salah terhapus karena batas belum dikenali dengan benar; pastikan objek pembatas dipilih dan gunakan pratinjau atau batalkan jika hasil tidak sesuai.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) dan ISO 128-50 (2001); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>E. Array Persegi dan Polar untuk Pola Lubang Baut</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penggandaan fitur secara teratur untuk pola lubang, dengan pusat dan jarak yang dapat ditentukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat pola lubang baut persegi dan polar dari satu fitur sumber serta memeriksa jumlah dan jaraknya.</p>
<h4>Poin bahasan</h4><p>Array persegi berdasarkan baris, kolom, dan jarak; array polar berdasarkan pusat, jumlah item, dan sudut; pemilihan geometri sumber yang tepat.</p>
<h4>Definisi &amp; notasi</h4><p>Array persegi menggandakan objek dalam arah baris dan kolom; array polar menggandakan objek mengitari pusat. Gunakan m dan n untuk jumlah kolom dan baris, pₓ dan pᵧ untuk jarak dalam mm, serta N dan θ untuk jumlah item dan sudut pola.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk array persegi, koordinat pusat fitur adalah xᵢ = x₀ + i pₓ dan yⱼ = y₀ + j pᵧ, dengan i = 0 sampai m − 1 dan j = 0 sampai n − 1. Untuk array polar, jalankan ARRAYPOLAR, pilih lingkaran sumber, tentukan pusat dan N, lalu tetapkan sudut pola; gunakan ARRAYRECT untuk jumlah baris, kolom, dan jaraknya.</p>
<h4>Contoh &amp; latihan</h4><p>Buat empat lubang pada susunan 2 × 2 dengan pₓ = pᵧ = 40 mm; buat pula enam lubang berjarak sama pada lingkaran baut berjari-jari 30 mm dengan sudut total 360°. Latihan: susun pola delapan lubang baut pada pelat, lalu verifikasi pusat dan jumlah lubang.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan ukuran baut, kelas ulir, jarak tepi minimum, atau kekuatan sambungan.</p>
<h4>Keterkaitan</h4><p>Pemahaman lingkaran dari subbab B menjadi prasyarat untuk menentukan pusat dan lingkaran baut pada array polar.</p>
<h4>Kesalahan umum</h4><p>Pusat array polar dipilih pada pusat lubang sumber, bukan pusat lingkaran baut; masukkan pusat pola yang benar dan periksa jarak antarpusat.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>F. Mirror untuk Komponen Simetris</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pencerminan geometri terhadap sumbu untuk menghasilkan komponen simetris secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mencerminkan setengah profil komponen terhadap sumbu simetri dan menghasilkan bentuk yang terhubung dengan benar.</p>
<h4>Poin bahasan</h4><p>Penentuan garis sumbu; pemilihan objek dan urutan titik cermin; pengaturan penghapusan atau pemertahanan objek sumber.</p>
<h4>Definisi &amp; notasi</h4><p>MIRROR menghasilkan salinan objek yang dicerminkan terhadap garis acuan. Gunakan S₁ dan S₂ untuk dua titik sumbu, serta x dan y untuk koordinat; seluruh koordinat dan jarak dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pencerminan terhadap sumbu vertikal x = a, titik (x,y) menjadi (2a − x, y); terhadap sumbu horizontal y = b, titik menjadi (x, 2b − y). Jalankan MIRROR, pilih objek, tentukan dua titik sumbu, lalu pilih Yes atau No untuk menghapus objek sumber.</p>
<h4>Contoh &amp; latihan</h4><p>Cerminkan titik (25,10) terhadap sumbu x = 40 mm; hasilnya (55,10). Latihan: gambar setengah profil braket, cerminkan terhadap garis tengah, pertahankan kedua sisi, lalu periksa apakah kontur bertemu pada sumbu.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas simetri pada model 3D, fitur parametrik, atau penentuan bidang belah komponen.</p>
<h4>Keterkaitan</h4><p>Profil dan fitur yang telah disiapkan pada subbab A sampai E menjadi masukan untuk pencerminan komponen simetris.</p>
<h4>Kesalahan umum</h4><p>Sumbu cermin dibuat sedikit miring sehingga kedua sisi tidak simetris; gunakan koordinat titik sumbu yang sama pada arah tegak lurus dan periksa hasil dengan ukuran terukur.</p>
<p><strong>Sumber:</strong> ISO 3098-1 (2015) dan ISO 10209 (2022); Autodesk (2024), AutoCAD User's Guide</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Konstrain Geometrik dan Konstrain Dimensi Parametrik 2D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan enam konstrain geometrik dan ekspresi dimensi parametrik untuk mengendalikan sketsa 2D. Pembahasan dibatasi pada penyusunan, pemeriksaan, dan perbaikan sketsa, bukan pemodelan 3D atau toleransi manufaktur.</p>

<details>
<summary><h3>A. Dasar Konstrain Geometrik dan Kondisi Sketsa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenalkan hubungan antara geometri, konstrain, dan tingkat kebebasan sketsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat sketsa dua garis dan satu lingkaran, lalu mengidentifikasi statusnya sebagai kurang, tepat, atau berlebih konstrain.</p>
<h4>Poin bahasan</h4><p>Elemen sketsa dan derajat kebebasan; konstrain sebagai hubungan geometrik atau nilai ukuran; status sketsa dan dampaknya pada perubahan bentuk</p>
<h4>Definisi &amp; notasi</h4><p>Konstrain geometrik mengatur hubungan antarentitas, sedangkan konstrain dimensi menetapkan nilai ukuran. Koordinat titik ditulis (x, y), panjang dinyatakan dalam mm, dan jumlah derajat kebebasan dinyatakan dengan n.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk garis dengan dua titik ujung bebas terdapat empat koordinat, yaitu (x₁, y₁) dan (x₂, y₂); setiap hubungan independen mengurangi derajat kebebasan. Buat geometri tanpa dimensi, terapkan konstrain yang diperlukan, lalu periksa indikator status sketsa pada perangkat lunak.</p>
<h4>Contoh &amp; latihan</h4><p>Garis dari (0, 0) ke (40, 0) memiliki panjang 40 mm, tetapi tanpa penguncian posisi masih dapat berpindah sebagai satu kesatuan. Latihan: gambar dua garis dan satu lingkaran, kemudian catat perubahan status setelah menambahkan satu konstrain.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas seluruh jenis konstrain yang tersedia pada setiap aplikasi CAD atau pemecah persamaan internalnya. Konvensi garis pada gambar teknik mengikuti ISO 128-20 (1996) dan ISO 128-50 (2001), bukan menjadi objek pengaturan bentuk sketsa di sini.</p>
<h4>Keterkaitan</h4><p>Konsep dasar ini menjadi prasyarat untuk memilih konstrain khusus pada subbab B dan menilai sketsa pada subbab E. Pengelompokan geometri pada lapisan CAD dapat mengikuti ISO 13567-1 (2017) dan ISO 13567-2 (2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis ialah menganggap sketsa yang tampak diam sudah sepenuhnya terkonstrain. Uji status dengan mencoba menggeser atau mengubah geometri, lalu tambahkan hubungan atau ukuran yang memang dibutuhkan.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Penerapan Coincident dan Concentric</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mempraktikkan penyatuan titik dan penyamaan pusat pada geometri sketsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menerapkan Coincident pada dua titik dan Concentric pada dua lingkaran, lalu memverifikasi hubungan yang terbentuk.</p>
<h4>Poin bahasan</h4><p>Coincident untuk menyatukan titik atau menempatkan titik pada entitas; Concentric untuk menyamakan pusat lingkaran atau busur; urutan pemilihan entitas dan pemeriksaan simbol konstrain</p>
<h4>Definisi &amp; notasi</h4><p>Coincident menyatakan dua posisi berimpit, sedangkan Concentric menyatakan pusat geometri sama. Pusat lingkaran ditulis C(x, y), radius r dalam mm, dan dua pusat konsentris memenuhi C₁ = C₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih perintah Coincident, tentukan dua titik atau titik dan entitas, lalu konfirmasi; untuk Concentric, pilih dua lingkaran atau busur dan konfirmasi. Secara numerik, Concentric mensyaratkan (x₁, y₁) = (x₂, y₂), tetapi tidak mensyaratkan r₁ = r₂.</p>
<h4>Contoh &amp; latihan</h4><p>Lingkaran berjari-jari 20 mm berpusat di (30, 30) dan lingkaran berjari-jari 10 mm berpusat di (30, 30) memenuhi Concentric. Latihan: buat dua lingkaran dengan pusat berbeda, terapkan Concentric, lalu ubah salah satu radius dan amati hasilnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas konstrain untuk busur, splina, atau geometri 3D secara terperinci. Penamaan objek dan kode pertukaran berkas DXF bukan metode penerapan konstrain parametrik.</p>
<h4>Keterkaitan</h4><p>Coincident dapat digunakan untuk menutup profil sebelum konstrain lain diterapkan; Concentric mendukung sketsa komponen bersumbu sama. Autodesk DXF Reference &amp; Group Codes Documentation (2024) dirujuk untuk konteks format pertukaran, bukan sebagai pengganti prosedur parametrik.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis ialah memilih tepi lingkaran saat bermaksud memilih pusatnya. Aktifkan penangkapan titik pusat atau pilih simbol pusat secara eksplisit sebelum menerapkan Concentric.</p>
<p><strong>Sumber:</strong> Autodesk, DXF Reference &amp; Group Codes Documentation (2024); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>C. Penerapan Tangent, Parallel, dan Perpendicular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur hubungan singgung, kesejajaran, dan ketegaklurusan pada elemen sketsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menerapkan Tangent, Parallel, dan Perpendicular pada pasangan geometri yang sesuai serta memeriksa hasilnya.</p>
<h4>Poin bahasan</h4><p>Tangent antara garis dan lingkaran atau busur; Parallel untuk dua garis dengan arah sejajar; Perpendicular untuk dua garis yang membentuk sudut siku-siku</p>
<h4>Definisi &amp; notasi</h4><p>Tangent menyatakan garis menyentuh lingkaran atau busur tanpa memotong pada titik singgung; Parallel menyatakan arah dua garis sama; Perpendicular menyatakan sudut 90°. Panjang dan jarak dicatat dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih perintah konstrain yang sesuai, pilih dua entitas, lalu konfirmasi dan periksa simbolnya. Untuk garis dengan vektor arah u dan v, Parallel memenuhi u × v = 0, sedangkan Perpendicular memenuhi u · v = 0; pada kondisi singgung garis terhadap lingkaran, jarak pusat ke garis sama dengan radius.</p>
<h4>Contoh &amp; latihan</h4><p>Garis horizontal y = 20 mm menyinggung lingkaran berpusat di (30, 30) dengan radius 10 mm karena jarak tegak lurusnya 10 mm. Latihan: gambar dua garis dan sebuah lingkaran, lalu terapkan Parallel, Perpendicular, dan Tangent pada pasangan yang sesuai.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas konstruksi geometri manual, analisis kekuatan, atau toleransi geometrik produk. Tata letak lembar dan kolom identitas gambar mengikuti ISO 5457 (1999) dan ISO 7200 (2004), di luar prosedur konstrain sketsa.</p>
<h4>Keterkaitan</h4><p>Ketiga hubungan ini dapat dipadukan dengan Coincident dan Concentric untuk membangun profil yang stabil. Pengaturan tampilan anotasi dan keluaran gambar dibahas dalam panduan AutoCAD, bukan ditentukan oleh hubungan geometrik sketsa.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis ialah menerapkan Perpendicular pada entitas yang tidak dimaksudkan membentuk sudut siku-siku sehingga sketsa berubah drastis. Periksa pasangan yang dipilih dan gunakan pratinjau atau undo bila hasilnya tidak sesuai.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); Autodesk, AutoCAD User's Guide (2024)</p>
</details>

<details>
<summary><h3>D. Konstrain Symmetric dan Dimensi Parametrik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan simetri dengan hubungan ukuran berbasis ekspresi parametrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat dua elemen simetris terhadap garis acuan dan menetapkan dimensi d₂ = 0,5 × d₁.</p>
<h4>Poin bahasan</h4><p>Symmetric terhadap garis sumbu; dimensi sebagai parameter bernama; ekspresi untuk mempertahankan rasio ukuran saat parameter induk berubah</p>
<h4>Definisi &amp; notasi</h4><p>Symmetric mensyaratkan dua elemen berada pada posisi cermin terhadap garis acuan. d₁ dan d₂ adalah parameter panjang dalam mm, dengan hubungan d₂ = 0,5 * d₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat garis sumbu, pilih dua entitas dan garis tersebut, lalu terapkan Symmetric. Tambahkan dimensi d₁ dan d₂, buka masukan ekspresi untuk d₂, masukkan 0,5 * d₁, lalu perbarui model dan periksa nilai hasilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika d₁ = 80 mm, maka d₂ = 0,5 × 80 = 40 mm; ketika d₁ diubah menjadi 100 mm, d₂ menjadi 50 mm. Latihan: buat profil dua sisi simetris, terapkan ekspresi tersebut, lalu ubah d₁ dan catat nilai d₂.</p>
<h4>Batas Cakupan</h4><p>Ekspresi dan pengelolaan nama parameter dapat berbeda antarperangkat lunak CAD. Bab ini tidak membahas tabel desain, rumus kompleks, pemrograman, atau toleransi ukuran untuk produksi.</p>
<h4>Keterkaitan</h4><p>Symmetric mengurangi kebutuhan memberi ukuran terpisah pada sisi yang berpasangan, sedangkan dimensi parametrik mengatur skala relatifnya. Istilah dan notasi dokumentasi teknis perlu digunakan secara konsisten sesuai ISO 10209 (2022) dan ISO 3098-1 (2015).</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis ialah memasukkan nilai tetap 40 mm, bukan ekspresi 0,5 * d₁, sehingga d₂ tidak berubah saat d₁ diperbarui. Pastikan nama parameter dan tanda desimal sesuai aturan masukan aplikasi.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); ISO 3098-1 (2015)</p>
</details>

<details>
<summary><h3>E. Diagnosis Sketsa Kurang atau Berlebih Konstrain</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan langkah pemeriksaan dan perbaikan sketsa berdasarkan status konstrain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mendiagnosis satu sketsa kurang atau berlebih konstrain dan melakukan perbaikan tanpa menghapus hubungan yang diperlukan.</p>
<h4>Poin bahasan</h4><p>Kurang konstrain ditandai kebebasan gerak yang belum ditentukan; berlebih konstrain terjadi saat hubungan atau ukuran saling bertentangan atau redundan; pemeriksaan dilakukan bertahap melalui status, simbol, dan uji perubahan parameter</p>
<h4>Definisi &amp; notasi</h4><p>Sketsa kurang konstrain masih memiliki derajat kebebasan, sedangkan sketsa berlebih konstrain memiliki relasi berulang atau tidak konsisten menurut pemecah CAD. Gunakan n untuk derajat kebebasan tersisa dan mm untuk ukuran linear.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa indikator status, pilih geometri yang masih bergerak, lalu tambahkan relasi atau ukuran yang diperlukan satu per satu. Jika terjadi konflik, telusuri konstrain terakhir dan dimensi terkait, hapus hanya relasi yang redundan atau salah, lalu hitung ulang; jangan mengunci semua geometri secara membabi buta.</p>
<h4>Contoh &amp; latihan</h4><p>Garis horizontal sepanjang 50 mm yang masih dapat berpindah memiliki posisi yang belum ditentukan; tambahkan Coincident pada titik awal terhadap origin untuk menetapkan posisinya. Latihan: buat sketsa dengan dua dimensi panjang yang bertentangan, amati pesan peringatan, lalu perbaiki dengan mempertahankan ukuran yang menjadi acuan.</p>
<h4>Batas Cakupan</h4><p>Diagnosis dibatasi pada sketsa 2D dan pesan status yang disediakan aplikasi. Pengaturan CTB/STB, objek anotatif, XREF, eTransmit, serta penyusunan berkas untuk plot atau distribusi ditangani sebagai proses dokumentasi terpisah.</p>
<h4>Keterkaitan</h4><p>Diagnosis menggunakan konsep dan prosedur subbab A sampai D sebelum gambar disiapkan untuk pertukaran atau penerbitan. Pengelolaan lapisan dapat dirujuk ke ISO 13567-1 (2017) dan ISO 13567-2 (2017), sedangkan panduan AutoCAD menjelaskan keluaran dan distribusi gambar.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis ialah menghapus banyak konstrain sekaligus saat muncul konflik, sehingga desain kehilangan maksud geometriknya. Hapus atau ubah satu relasi pada satu waktu, lalu periksa kembali status dan bentuk sketsa.</p>
<p><strong>Sumber:</strong> Autodesk, AutoCAD User's Guide (2024); Omura &amp; Benton (2019)</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Blok Standar, Atribut Data, dan Blok Dinamis Komponen Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan dan penggunaan blok 2D komponen mesin, mulai dari BLOCK dan WBLOCK hingga atribut, blok dinamis, dan ekstraksi data. Cakupan dibatasi pada penyusunan pustaka serta data gambar; pemodelan 3D, perhitungan kekuatan, dan pengelolaan basis data di luar CAD dibahas pada materi lain.</p>

<details>
<summary><h3>A. Membuat BLOCK untuk Komponen Mesin</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memfokuskan pembuatan blok internal yang konsisten, mudah ditempatkan, dan sesuai standar gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat satu definisi blok komponen dengan nama, titik sisip, dan objek sumber yang terverifikasi.</p>
<h4>Poin bahasan</h4><p>Pemilihan geometri serta titik dasar; penamaan dan pengelompokan layer; penyisipan, orientasi, dan skala blok.</p>
<h4>Definisi &amp; notasi</h4><p>BLOCK menyimpan kumpulan objek sebagai definisi yang dapat disisipkan berulang, sedangkan titik dasar adalah titik acuan penyisipan. Gunakan satuan mm, nama blok deskriptif seperti FLANGE_4LUBANG, dan layer sesuai fungsi garis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk skala seragam, panjang pada gambar sisipan = faktor skala × panjang definisi; untuk komponen 1:1, faktor skala = 1. Jalankan BLOCK, isi nama, pilih titik dasar, seleksi objek, tetapkan satuan mm bila tersedia, lalu konfirmasi dan uji dengan INSERT.</p>
<h4>Contoh &amp; latihan</h4><p>Blok pelat 80 × 50 mm dengan titik dasar di pusat lubang kiri bawah tetap berukuran 80 × 50 mm saat disisipkan pada skala 1. Buat blok dudukan dengan titik dasar yang sama pada pusat lubang, lalu sisipkan dua kali pada posisi berbeda.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas blok internal dan geometri 2D; penyimpanan sebagai berkas terpisah dibahas pada Subbab B, sedangkan perubahan bentuk parametrik dibahas pada Subbab D dan E.</p>
<h4>Keterkaitan</h4><p>Penataan layer dan konvensi garis mengikuti ISO 13567-1 (2017), ISO 13567-2 (2017), serta ISO 128-20 (1996). Pemahaman seleksi objek, koordinat, dan penyisipan menjadi prasyarat bagi Subbab B.</p>
<h4>Kesalahan umum</h4><p>Titik dasar yang keliru membuat komponen sulit disejajarkan; tentukan titik fungsional seperti pusat lubang atau muka acuan sebelum menjalankan BLOCK.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Menyimpan dan Menggunakan WBLOCK</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pembuatan berkas blok terpisah agar komponen dapat dipakai ulang dalam gambar lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menyimpan objek terpilih sebagai satu berkas DWG terpisah dan menyisipkannya kembali pada koordinat serta skala yang ditentukan.</p>
<h4>Poin bahasan</h4><p>Perbedaan definisi blok internal dan berkas blok; penentuan titik dasar dan objek sumber; pemeriksaan satuan dan referensi berkas.</p>
<h4>Definisi &amp; notasi</h4><p>WBLOCK menulis objek atau definisi blok ke berkas gambar terpisah; INSERT menempatkan berkas tersebut sebagai blok pada gambar aktif. Gunakan nama berkas yang menjelaskan komponen, satuan mm, serta koordinat sisip x, y, z dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Koordinat sisip hasil = koordinat titik dasar + vektor translasi; untuk penyisipan tanpa perubahan ukuran, skala x = skala y = 1. Jalankan WBLOCK, pilih sumber objek atau blok, tentukan titik dasar, nama dan lokasi DWG, lalu uji berkas dengan INSERT pada gambar baru.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kopling 60 mm disimpan sebagai KOPLING_60.dwg dengan titik dasar di pusat poros, kemudian disisipkan pada (120,80) mm dengan skala 1. Simpan satu komponen latihan sebagai DWG terpisah, lalu sisipkan di dua lokasi dan periksa orientasinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mencakup berkas blok DWG, bukan pengelolaan referensi eksternal proyek atau paket pengiriman lengkap; XREF dan eTransmit ditangani pada materi pengelolaan berkas.</p>
<h4>Keterkaitan</h4><p>Konvensi ukuran lembar dan tata letak gambar mengacu pada ISO 5457 (1999), sedangkan bidang data gambar pada ISO 7200 (2004). Subbab A menjadi prasyarat untuk menentukan geometri dan titik dasar objek yang diekspor.</p>
<h4>Kesalahan umum</h4><p>Perbedaan satuan antara berkas sumber dan gambar tujuan dapat mengubah ukuran sisipan; tetapkan mm secara konsisten dan periksa ukuran dengan DIM sebelum pemakaian.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); Autodesk (2024), AutoCAD User's Guide</p>
</details>

<details>
<summary><h3>C. Mendefinisikan Atribut untuk Balon dan Tanda Permukaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengarahkan penggunaan ATTDEF untuk menyimpan informasi komponen atau persyaratan permukaan sebagai data yang dapat diedit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat blok balon beratribut dengan tag, prompt, nilai awal, dan format teks yang dapat dibaca saat penyisipan.</p>
<h4>Poin bahasan</h4><p>Perancangan tag atribut; atribut konstan, terlihat, dan wajib diisi; keterbacaan teks serta penempatan pada simbol.</p>
<h4>Definisi &amp; notasi</h4><p>ATTDEF membuat definisi atribut, TAG adalah nama pengenal data tanpa spasi, PROMPT adalah pertanyaan saat penyisipan, dan VALUE adalah nilai yang diisikan. Contoh tag: NOMOR, JUMLAH, dan KASARAN; semua ukuran teks dan jarak dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tinggi teks pada skala 1:1, tetapkan h = tinggi cetak yang dikehendaki dalam mm; misalnya h = 2,5 mm. Jalankan ATTDEF, masukkan tag, prompt, nilai awal, mode visibilitas dan posisi, kemudian gabungkan definisi atribut dengan geometri memakai BLOCK; uji dengan INSERT dan edit melalui EATTEDIT.</p>
<h4>Contoh &amp; latihan</h4><p>Buat balon dengan TAG NOMOR dan prompt “Nomor komponen”, lalu masukkan nilai 12 untuk komponen pada rakitan. Buat blok tanda permukaan dengan TAG KASARAN dan nilai awal Ra 3,2, kemudian sisipkan dan ubah nilainya untuk komponen kedua.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas atribut teks pada blok 2D, bukan penetapan nilai kekasaran berdasarkan proses manufaktur atau toleransi geometrik.</p>
<h4>Keterkaitan</h4><p>Penulisan huruf teknis mengikuti ISO 3098-1 (2015), sedangkan istilah dokumentasi produk mengikuti ISO 10209 (2022). Blok dasar pada Subbab A menjadi prasyarat untuk mengemas geometri dan definisi atribut.</p>
<h4>Kesalahan umum</h4><p>Tag duplikat atau tidak konsisten menyulitkan pencarian data; gunakan tag unik yang stabil dan uji hasil penyisipan sebelum memperbanyak blok.</p>
<p><strong>Sumber:</strong> ISO 3098-1 (2015); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>D. Blok Dinamis dengan Parameter Stretch dan Flip</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas parameter dan aksi dasar untuk menyediakan variasi ukuran atau orientasi dalam satu definisi blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat blok dinamis yang mengubah panjang komponen dengan Stretch dan membalik orientasinya dengan Flip tanpa mengubah geometri dasar secara manual.</p>
<h4>Poin bahasan</h4><p>Parameter linear dan titik kendali; aksi Stretch beserta selection set; parameter Flip dan garis refleksi.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter menyatakan masukan perubahan blok, sedangkan aksi menentukan geometri yang dipengaruhi; Stretch menggeser atau meregangkan objek terpilih dan Flip mencerminkan objek terhadap garis acuan. Jarak, nilai parameter, dan ukuran geometri dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk panjang awal L₀ dan perubahan ΔL, panjang akhir L₁ = L₀ + ΔL. Jalankan BEDIT, tambahkan parameter Linear, kaitkan aksi Stretch dan selection frame pada ujung yang bergerak, tambahkan parameter Flip beserta garis refleksi, lalu uji beberapa nilai dan arah.</p>
<h4>Contoh &amp; latihan</h4><p>Braket dengan panjang awal 40 mm diberi ΔL = 20 mm sehingga panjang akhirnya 60 mm; aksi Flip membalik braket terhadap garis tengah. Buat blok pegangan memanjang yang dapat diubah dari 40 mm menjadi 70 mm dan diuji dalam kedua orientasi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pengubahan pada Stretch dan Flip; kendala parametrik kompleks, perhitungan desain komponen, dan pemodelan 3D tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Konvensi garis dan arsiran untuk tampilan komponen mengacu pada ISO 128-20 (1996) dan ISO 128-50 (2001). Blok geometri dari Subbab A serta pemahaman titik dasar pada Subbab B mendukung penyusunan parameter.</p>
<h4>Kesalahan umum</h4><p>Selection frame Stretch yang tidak mencakup titik ujung dapat menggeser seluruh komponen atau tidak mengubahnya; uji batas frame pada beberapa nilai sebelum menyimpan definisi.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>E. Blok Dinamis Baut Metrik dengan Lookup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memfokuskan pemilihan variasi baut metrik melalui Lookup yang menghubungkan nilai pilihan dengan properti blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat blok baut dengan tabel Lookup yang memilih ukuran nominal dan panjang dari daftar variasi yang ditetapkan.</p>
<h4>Poin bahasan</h4><p>Penentuan kolom input dan properti keluaran; penyusunan tabel variasi; pengujian pilihan dan pemeriksaan konsistensi bentuk.</p>
<h4>Definisi &amp; notasi</h4><p>Lookup mengaitkan pilihan input dengan satu baris nilai properti pada tabel blok dinamis; M10 menyatakan ukuran nominal ulir metrik 10 mm, bukan panjang baut. Gunakan diameter dan panjang dalam mm serta label pilihan yang tidak ambigu.</p>
<h4>Rumus &amp; prosedur</h4><p>Panjang badan pada representasi skematis dapat ditetapkan sebagai L, dengan nilai L yang dipilih dari baris tabel, bukan dihitung oleh Lookup. Jalankan BEDIT, tambahkan parameter dan aksi yang diperlukan, buat Lookup, masukkan kolom ukuran serta panjang yang disetujui, petakan properti keluaran, lalu uji setiap baris melalui grip Lookup.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel blok latihan dapat memuat M10 dengan L = 30 mm dan M10 dengan L = 50 mm; pemilihan baris mengubah panjang representasi menjadi nilai terkait. Buat tabel Lookup untuk dua ukuran dan dua panjang yang diberikan pengajar, lalu verifikasi setiap kombinasi dan nama pilihan.</p>
<h4>Batas Cakupan</h4><p>Tabel latihan hanya mengatur variasi representasi CAD dan tidak menetapkan dimensi produk atau kelas kekuatan baut; pemilihan ukuran produksi harus mengikuti standar komponen yang relevan.</p>
<h4>Keterkaitan</h4><p>Informasi teknis dan kode objek pada berkas CAD dapat diperiksa dengan dokumentasi DXF Autodesk (2024). Parameter dan aksi dasar pada Subbab D menjadi prasyarat untuk membuat Lookup yang dapat diuji.</p>
<h4>Kesalahan umum</h4><p>Nilai tabel yang salah dipetakan dapat menampilkan label ukuran yang tidak sesuai geometri; periksa hubungan setiap pilihan dengan nilai keluaran melalui pengujian seluruh baris.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Autodesk (2024), AutoCAD User's Guide</p>
</details>

<details>
<summary><h3>F. Ekstraksi dan Pemeriksaan Data dengan DATAEXTRACTION</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pengambilan data blok dan atribut untuk menghasilkan daftar komponen yang dapat diperiksa dan digunakan kembali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengekstrak nama blok, tag atribut, dan jumlah kemunculan ke tabel atau berkas keluaran, lalu memeriksa hasilnya terhadap gambar.</p>
<h4>Poin bahasan</h4><p>Pemilihan sumber gambar dan objek; pemilihan properti serta pengelompokan baris; keluaran tabel atau berkas eksternal dan validasi data.</p>
<h4>Definisi &amp; notasi</h4><p>DATAEXTRACTION adalah alur kerja untuk memilih sumber, objek, properti, pengelompokan, dan tujuan keluaran data. Jumlah komponen dinyatakan dalam buah; nama blok, TAG, dan nilai atribut harus konsisten agar dapat dikelompokkan dengan benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah per jenis = banyaknya sisipan blok yang dikelompokkan menurut nama blok atau atribut kunci; total buah = jumlah seluruh kelompok. Jalankan DATAEXTRACTION, buat atau pilih berkas ekstraksi, pilih sumber dan objek, tandai properti, atur pengelompokan serta jumlah, pilih tabel atau keluaran berkas, lalu bandingkan hasil dengan gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika gambar memuat 4 blok BAUT_M10_30 dan 2 blok BAUT_M10_50, hasil ekstraksi yang dikelompokkan menurut nama harus menunjukkan masing-masing 4 buah dan 2 buah. Ekstrak atribut NOMOR dan JUMLAH dari gambar latihan, lalu cocokkan nilai tabel dengan balon pada gambar.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas ekstraksi dari objek CAD, bukan sinkronisasi otomatis dengan sistem ERP atau pengendalian revisi lintas proyek.</p>
<h4>Keterkaitan</h4><p>Struktur data objek dapat ditelusuri melalui DXF Reference Autodesk (2024), sedangkan prosedur dan keluaran terkait mengikuti AutoCAD User's Guide (2024). Atribut pada Subbab C dan Lookup pada Subbab E membantu menyiapkan data yang konsisten.</p>
<h4>Kesalahan umum</h4><p>Blok dengan nama atau tag yang tidak seragam dapat terpecah menjadi kelompok berbeda; samakan penamaan dan periksa opsi pengelompokan sebelum menerima tabel akhir.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Autodesk (2024), AutoCAD User's Guide</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Arsiran (Hatch), Gradien, dan Pola Penampang Mekanikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan dan pengaturan hatch, gradien, serta pembentukan batas arsiran pada gambar mekanikal 2D. Penetapan material dan tampilan akhir harus mengikuti standar proyek dan skala cetak.</p>
  <details>
  <summary><h3>A. Konvensi Garis dan Pola Penampang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan penggunaan pola penampang yang jelas dan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pola arsiran penampang dan mencatat materialnya sesuai legenda gambar.</p>
  <h4>Poin bahasan</h4><p>Fungsi arsiran pada bidang terpotong; pola ANSI/ISO untuk besi, baja, aluminium, dan kuningan; konsistensi legenda dan standar proyek</p>
  <h4>Definisi &amp; notasi</h4><p>Hatch ialah pengisian bidang tertutup dengan pola; pola, sudut θ dalam derajat, dan jarak garis s dalam mm ditentukan menurut konvensi gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pola yang ditetapkan proyek, misalnya ANSI31 sebagai pola garis umum bila diizinkan; atur θ dan s, lalu beri identitas material pada legenda. Jangan menganggap satu pola otomatis mewakili material tertentu tanpa legenda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penampang baja memakai ANSI31 pada sudut 45° dengan jarak 3 mm sesuai legenda proyek; buat latihan tiga penampang untuk besi, aluminium, dan kuningan dengan pola yang ditentukan legenda.</p>
  <h4>Batas Cakupan</h4><p>Rincian sifat material dan simbol pengelasan diserahkan ke buku material dan dokumentasi proses manufaktur.</p>
  <h4>Keterkaitan</h4><p>Prasyaratnya ialah pengenalan jenis garis dan layer; hasilnya mendukung penyajian gambar pada lembar kerja.</p>
  <h4>Kesalahan umum</h4><p>Pola berbeda dipakai tanpa legenda; cegah dengan memakai daftar pola dan material yang disepakati proyek.</p>
  <p><strong>Sumber:</strong> ISO 128-50 (2001); James D. Bethune &amp; David Byrnes (2023)</p>
  </details>
  <details>
  <summary><h3>B. Skala, Sudut, dan Tampilan Hatch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengatur kerapatan serta orientasi hatch agar terbaca pada ukuran cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur skala dan sudut hatch serta memeriksa hasilnya pada skala cetak sasaran.</p>
  <h4>Poin bahasan</h4><p>Skala pola dan jarak garis; sudut arsiran relatif terhadap sumbu gambar; pemeriksaan tampilan model dan kertas termasuk penggunaan objek Annotative</p>
  <h4>Definisi &amp; notasi</h4><p>Skala hatch k ialah pengali tanpa satuan; θ ialah sudut dalam derajat; s ialah jarak antar-garis dalam mm pada koordinat gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak efektif s' = k × s. Jalankan HATCH, pilih pola, masukkan Scale dan Angle, pilih titik di dalam batas, lalu tinjau cetak; bila tersedia dan sesuai alur kerja, aktifkan Annotative serta tetapkan skala anotasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola berjarak 2 mm dengan k = 1,5 menghasilkan s' = 3 mm dan sudut 45°; latihan, cetak satu penampang pada skala 1:1 dan 1:2 lalu sesuaikan keterbacaannya.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan skala viewport dan konfigurasi plot secara rinci dibahas pada materi tata letak dan pencetakan.</p>
  <h4>Keterkaitan</h4><p>Gunakan konvensi pola pada Subbab A; hasil pengaturan bergantung pada skala lembar dan anotasi gambar.</p>
  <h4>Kesalahan umum</h4><p>Skala hatch diubah tanpa memeriksa cetak; cegah dengan pratinjau pada skala keluaran sebenarnya.</p>
  <p><strong>Sumber:</strong> ISO 128-20 (1996); Autodesk (2024), AutoCAD User's Guide</p>
  </details>
  <details>
  <summary><h3>C. Batas Tertutup dan Toleransi Celah HPGAPTOL</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas deteksi batas tertutup dan penanganan celah kecil saat membuat hatch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan penyebab kegagalan boundary dan menghasilkan hatch tanpa menutupi celah yang bermakna.</p>
  <h4>Poin bahasan</h4><p>Pemilihan titik dalam atau objek batas; pemeriksaan sambungan dan batas terbuka; fungsi serta risiko nilai HPGAPTOL</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary ialah kurva tertutup pembatas hatch; g ialah celah dalam mm; HPGAPTOL ialah toleransi celah gambar yang digunakan saat pencarian batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa celah g, lalu tetapkan HPGAPTOL sebesar nilai yang sesuai dengan satuan gambar dan celah yang memang boleh diabaikan. Jalankan HATCH, gunakan Pick Points atau Select Objects, tinjau batas, dan tutup geometri yang terbuka bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: celah terukur 0,05 mm pada gambar dalam mm dapat diuji dengan HPGAPTOL 0,06; latihan, buat batas dengan celah 0,10 mm, bandingkan hasil toleransi 0 dan 0,11, lalu pulihkan geometri yang perlu ditutup.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan topologi kompleks, pemodelan 3D, dan validasi geometri manufaktur dibahas pada materi CAD lanjutan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan pengaturan hatch pada Subbab B dan mengandalkan ketelitian geometri dasar 2D.</p>
  <h4>Kesalahan umum</h4><p>HPGAPTOL dibuat terlalu besar sehingga celah desain dianggap tertutup; cegah dengan memakai toleransi sekecil mungkin dan memeriksa batas hasil.</p>
  <p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; George Omura &amp; Brian C. Benton (2019)</p>
  </details>
  <details>
  <summary><h3>D. Gradien, Layer, dan Organisasi Objek</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengatur gradien untuk keperluan visual dan menempatkan objek arsiran dalam struktur gambar yang tertata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat gradien pada bidang tertutup dan mengelolanya pada layer yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Pemilihan satu atau dua warna gradien; batas penggunaan gradien pada gambar teknis; penamaan layer, warna, dan pemisahan objek</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien ialah transisi warna dalam bidang tertutup; layer ialah lapisan organisasi objek CAD, dengan nama dan atribut mengikuti konvensi proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan GRADIENT, pilih pola dan warna, tentukan titik atau objek batas, lalu atur orientasi dan tinjau hasil. Letakkan arsiran dan gradien pada layer terpisah sesuai aturan penamaan proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: isi bidang tertutup berukuran 40 × 25 mm dengan gradien dua warna pada layer HATCH; latihan, bandingkan cetakan gradien dengan hatch monokrom untuk komponen yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan warna ilustratif dan penyuntingan raster diserahkan ke perangkat lunak grafis, bukan standar penampang mekanikal.</p>
  <h4>Keterkaitan</h4><p>Geometri tertutup mengikuti Subbab C; struktur layer mendukung pengelolaan berkas dan plot.</p>
  <h4>Kesalahan umum</h4><p>Gradien dipakai sebagai pengganti simbol penampang standar; cegah dengan membatasi gradien untuk visualisasi dan mempertahankan pola teknis yang disyaratkan.</p>
  <p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 13567-2 (2017)</p>
  </details>
  <details>
  <summary><h3>E. Validasi Pola Arsiran dan Skala Anotatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemeriksaan pola arsiran, keterbacaan skala anotatif, batas tertutup, dan kesesuaian material dengan konvensi ISO 128-50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi pola hatch terhadap material dan legenda, memastikan skala anotatif terbaca, serta memeriksa batas tertutup tanpa mengabaikan celah yang bermakna.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian pola dengan material dan legenda menurut ISO 128-50; keterbacaan hatch pada skala anotasi yang digunakan; penutupan batas dan pemilihan nilai HPGAPTOL yang wajar</p>
  <h4>Definisi &amp; notasi</h4><p>Skala anotatif ialah skala tampilan yang ditetapkan agar objek anotatif terbaca pada skala gambar yang dituju; HPGAPTOL ialah toleransi celah yang digunakan saat pencarian batas hatch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pola dan identitas material mengikuti legenda serta konvensi ISO 128-50 yang berlaku pada proyek. Periksa hatch pada setiap skala anotasi yang digunakan, lalu pastikan jarak garis tetap terbaca dan tidak saling menutupi. Verifikasi bahwa batas tertutup; atur HPGAPTOL sekecil mungkin sesuai satuan gambar dan celah yang memang boleh diabaikan, kemudian periksa kembali hasil boundary.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa hatch penampang baja pada skala anotasi 1:1 dan 1:2, pastikan pola sesuai legenda dan tetap terbaca pada kedua skala; latihan, uji batas dengan celah kecil menggunakan HPGAPTOL konservatif, lalu koreksi geometri terbuka alih-alih menaikkan toleransi secara berlebihan.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan layout, viewport, gaya plot, ekspor PDF, dan penyiapan berkas keluaran dibahas pada Bab 13-14.</p>
  <h4>Keterkaitan</h4><p>Validasi ini menggabungkan konvensi pola pada Subbab A, pengaturan skala pada Subbab B, dan pemeriksaan batas pada Subbab C. Untuk proses plotting dan pemeriksaan keluaran, rujuk Bab 13-14.</p>
  <h4>Kesalahan umum</h4><p>Pola dianggap mewakili material tanpa merujuk legenda; skala anotasi tidak diperiksa pada semua skala yang digunakan; atau HPGAPTOL diperbesar hingga celah desain tertutup. Cegah dengan memeriksa legenda dan keterbacaan tiap skala serta memakai toleransi sekecil mungkin yang sesuai.</p>
  <p><strong>Sumber:</strong> ISO 128-50 (2001); Autodesk (2024), AutoCAD User's Guide</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Anotasi Teks, Gaya Teks, Leader, dan Toleransi Geometrik 2D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyiapan teks, leader, dan kotak kontrol fitur pada gambar CAD 2D. Pembahasan berfokus pada anotasi dan keterbacaan, bukan penetapan nilai toleransi desain.</p>

<details>
<summary><h3>A. Gaya Teks dan Tinggi Huruf Standar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan gaya teks dan tinggi huruf untuk anotasi gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat satu gaya teks CAD dengan tinggi cetak 2,5 mm, 3,5 mm, atau 5 mm dan menerapkannya konsisten.</p>
<h4>Poin bahasan</h4><p>Konvensi lettering teknis; tinggi huruf pada kertas; hubungan tinggi teks model dan skala gambar.</p>
<h4>Definisi &amp; notasi</h4><p>Text style adalah kumpulan parameter huruf; hₚ ialah tinggi cetak dalam mm, S ialah faktor skala, dan hₘ ialah tinggi teks model dalam mm. ISO 3098-1 menetapkan prinsip lettering teknis, sedangkan tinggi yang dipilih di sini ialah 2,5 mm, 3,5 mm, atau 5 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk teks nonannotative, gunakan hₘ = hₚ × S. Buka STYLE, buat nama gaya, pilih font, masukkan tinggi sesuai skala, lalu uji pada kertas dengan ukuran cetak yang dituju.</p>
<h4>Contoh &amp; latihan</h4><p>Pada skala 1:2, teks cetak 3,5 mm memerlukan hₘ = 3,5 × 2 = 7 mm. Latihan: buat gaya untuk tinggi cetak 2,5 mm pada skala 1:5.</p>
<h4>Batas Cakupan</h4><p>Pemilihan font dan tinggi dibahas untuk anotasi gambar; tata bahasa teknis dan penyusunan spesifikasi produk dibahas di bagian lain.</p>
<h4>Keterkaitan</h4><p>Gaya teks menjadi prasyarat untuk Multiline Text pada subbab B dan catatan leader pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Tinggi teks model disamakan dengan tinggi cetak tanpa memperhitungkan skala; hitung hₘ atau gunakan objek annotative yang dikonfigurasi benar.</p>
<p><strong>Sumber:</strong> ISO 3098-1 (2015); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>B. Multiline Text dan Catatan Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur pembuatan catatan multiline yang rapi dan mudah dibaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat catatan Multiline Text yang memiliki tinggi, lebar kolom, dan susunan baris sesuai format gambar.</p>
<h4>Poin bahasan</h4><p>Perintah MTEXT; tinggi dan lebar batas teks; penggunaan format paragraf dan simbol.</p>
<h4>Definisi &amp; notasi</h4><p>Multiline Text atau MTEXT ialah objek teks dalam satu wadah dengan beberapa baris. hₚ menyatakan tinggi cetak, S faktor skala, dan lebar wadah dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung hₘ = hₚ × S bila teks nonannotative. Jalankan MTEXT, tentukan sudut pertama dan sudut berlawanan wadah, masukkan teks, atur paragraf serta tinggi, lalu periksa hasil melalui pratinjau cetak.</p>
<h4>Contoh &amp; latihan</h4><p>Buat catatan tiga baris pada skala 1:1 dengan tinggi cetak 2,5 mm dan lebar wadah 45 mm. Latihan: susun catatan bahan dan proses untuk komponen latihan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas catatan umum; tabel komponen, blok atribut, dan penerjemahan teks berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Gunakan gaya teks dari subbab A dan tempatkan catatan agar tidak bertumpang tindih dengan geometri atau dimensi.</p>
<h4>Kesalahan umum</h4><p>Wadah terlalu sempit menyebabkan pembungkusan baris yang tidak terkendali; tetapkan lebar wadah dan periksa hasil cetak.</p>
<p><strong>Sumber:</strong> Bethune &amp; Byrnes (2023); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>C. Multileader untuk Balon dan Catatan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan Multileader untuk menghubungkan balon atau catatan dengan fitur pada gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat balon dan catatan berleader dengan arah, kepala panah, dan teks yang terbaca pada hasil cetak.</p>
<h4>Poin bahasan</h4><p>Gaya Multileader; titik panah dan garis leader; penempatan balon serta catatan.</p>
<h4>Definisi &amp; notasi</h4><p>Multileader ialah objek yang menggabungkan leader dan konten teks atau blok. Titik panah menunjukkan fitur, sedangkan ukuran kepala panah dan teks ditetapkan dalam mm pada skala cetak.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan MLEADERSTYLE, atur tipe konten, kepala panah, jarak, dan tinggi teks; jalankan MLEADER, pilih titik fitur, tentukan titik belok, lalu masukkan teks atau nomor balon.</p>
<h4>Contoh &amp; latihan</h4><p>Buat leader menuju lubang dan beri catatan “Ø10 TEMBUS” dengan tinggi cetak 3,5 mm. Latihan: beri nomor balon 1 sampai 4 pada empat komponen gambar rakitan.</p>
<h4>Batas Cakupan</h4><p>Penggunaan dibatasi pada balon dan catatan 2D; penomoran otomatis dari basis data dan anotasi 3D tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Gaya teks mengacu pada subbab A, sedangkan keterbacaan garis dan kepala panah mengikuti konvensi penyajian gambar.</p>
<h4>Kesalahan umum</h4><p>Leader menutupi garis benda atau dimensi; pilih titik belok dan posisi teks yang menghindari geometri penting.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) &amp; ISO 128-50 (2001); Autodesk (2024), AutoCAD User's Guide</p>
</details>

<details>
<summary><h3>D. Kotak Kontrol Fitur dengan Perintah TOLERANCE</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pembuatan kotak kontrol fitur GD&amp;T pada gambar 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyisipkan satu kotak kontrol fitur dengan simbol, nilai toleransi, dan referensi datum yang tersusun jelas.</p>
<h4>Poin bahasan</h4><p>Perintah TOLERANCE; kompartemen kotak kontrol fitur; penempatan dan keterkaitan dengan fitur.</p>
<h4>Definisi &amp; notasi</h4><p>Kotak kontrol fitur menyatakan karakteristik geometrik, nilai toleransi, dan datum acuan. Contoh notasi posisi ialah ⌖ | ⌀0,2 | A | B, dengan nilai toleransi dalam mm dan A serta B sebagai datum.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan TOLERANCE, pilih simbol karakteristik, masukkan nilai dan pengubah yang diperlukan, tambahkan datum secara berurutan, konfirmasi, lalu tempatkan kotak atau hubungkan ke leader.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pola lubang, buat kotak posisi ⌖ | ⌀0,2 | A | B sebagai anotasi contoh. Latihan: susun kotak kontrol fitur untuk permukaan datar dengan datum A.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas penyusunan simbol di CAD; penentuan toleransi fungsional dan interpretasi desain wajib mengikuti standar GD&amp;T serta persyaratan rekayasa yang berlaku.</p>
<h4>Keterkaitan</h4><p>Gunakan teks dan leader dari subbab A serta C; penempatan kotak perlu dikoordinasikan dengan dimensi dan datum pada gambar.</p>
<h4>Kesalahan umum</h4><p>Nilai atau datum dimasukkan tanpa dasar desain; verifikasi isi kotak terhadap spesifikasi dan tinjauan teknis sebelum penerbitan.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); Autodesk (2024), DXF Reference &amp; Group Codes Documentation</p>
</details>

<details>
<summary><h3>E. Konsistensi Anotasi dan Pemeriksaan Keluaran</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa konsistensi anotasi dan keterbacaannya pada lembar gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan lembar 2D dengan teks, leader, dan kotak kontrol fitur yang terbaca serta konsisten pada skala cetak.</p>
<h4>Poin bahasan</h4><p>Pemeriksaan tinggi cetak; penempatan dalam ruang lembar; pemeriksaan layer dan keluaran plot.</p>
<h4>Definisi &amp; notasi</h4><p>Layer mengelompokkan objek CAD, sedangkan skala plot mengatur hubungan ukuran model dengan kertas. Ukuran teks cetak dinyatakan dalam mm; penamaan layer mengikuti skema proyek yang terdokumentasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tinggi cetak, ejaan, leader, dan kotak kontrol; cocokkan batas serta tata letak dengan lembar; tinjau layer, gaya plot CTB/STB, lalu buat pratinjau dan keluaran PDF.</p>
<h4>Contoh &amp; latihan</h4><p>Pada lembar A4, periksa apakah teks 2,5 mm tetap terbaca dan tidak tertimpa garis saat dicetak. Latihan: lakukan pemeriksaan anotasi pada satu gambar dan catat tiga koreksi yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mencakup pemeriksaan anotasi pada lembar; konfigurasi detail XREF, eTransmit, dan manajemen dokumen proyek dibahas di materi lain.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan menggunakan hasil subbab A sampai D dan mengacu pada format lembar serta pengelompokan layer gambar.</p>
<h4>Kesalahan umum</h4><p>Objek anotasi berada pada layer atau gaya plot yang membuatnya hilang saat dicetak; lakukan pratinjau plot dan verifikasi pengaturan layer.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999) &amp; ISO 7200 (2004); ISO 13567-1 (2017) &amp; ISO 13567-2 (2017); Autodesk (2024), AutoCAD User's Guide</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Gaya Dimensi (Dimension Style) dan Skala Anotatif Otomatis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaturan gaya dimensi, jenis dimensi, dan skala anotatif pada gambar CAD 2D. Pembahasan berfokus pada konsistensi keterbacaan dan tampilan dimensi lintas viewport, bukan pada perancangan geometri benda.</p>

<details>
<summary><h3>A. Variabel DIMSTYLE dan Standar Tampilan Dimensi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan variabel utama untuk membangun gaya dimensi yang seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat satu gaya dimensi metrik dan memeriksa variabel utamanya melalui DIMSTYLE.</p>
<h4>Poin bahasan</h4><p>Peran DIMSTYLE sebagai kumpulan pengaturan dimensi; variabel ukuran panah, teks, dan garis; penggunaan gaya bernama agar tampilan konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>DIMSTYLE adalah gaya dimensi; DIMASZ mengatur ukuran panah, DIMTXT tinggi teks, DIMDEC jumlah angka desimal, dan DIMLFAC faktor skala nilai; satuan kerja contoh adalah mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan DIMSTYLE, pilih New, beri nama gaya, lalu atur Symbols and Arrows, Text, Fit, dan Primary Units; untuk gambar mm, tetapkan DIMLFAC = 1 dan sesuaikan DIMASZ serta DIMTXT dengan skala cetak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat gaya MM_25 dengan DIMASZ = 2,5 mm dan DIMTXT = 2,5 mm; latihan: buat gaya kedua untuk teks 3,5 mm dan bandingkan pratinjaunya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengelolaan seluruh standar gambar perusahaan atau penyusunan templat lengkap.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar bagi pengaturan garis dan teks pada subbab B serta jenis dimensi pada subbab C dan D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: mengubah variabel secara terpisah tanpa menyimpan gaya; cegah dengan mengubah dan menyimpan pengaturan melalui DIMSTYLE.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Panah, Garis Ekstensi, Teks, dan Presisi Desimal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur komponen visual dan format angka agar dimensi mudah dibaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengatur panah, garis ekstensi, tinggi teks, presisi, dan pemisah desimal pada gaya dimensi.</p>
<h4>Poin bahasan</h4><p>DIMASZ dan pilihan bentuk panah; DIMEXE serta DIMEXO untuk garis ekstensi; DIMTXT, DIMDEC, dan DIMDSEP untuk teks dan angka.</p>
<h4>Definisi &amp; notasi</h4><p>DIMEXE adalah panjang perpanjangan garis ekstensi melewati garis dimensi, DIMEXO adalah jarak awal garis ekstensi dari titik ukur, dan DIMDSEP menentukan pemisah desimal; nilai ukuran dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Di DIMSTYLE, atur Symbols and Arrows dan Text, lalu pada Primary Units tetapkan DIMDEC = 2 serta DIMDSEP sesuai format gambar; cek hasil pada dimensi uji dan samakan ukuran teks dengan kebutuhan lembar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: nilai 25,5 mm ditampilkan sebagai 25.50 dengan DIMDEC = 2 dan pemisah titik (.); latihan: tampilkan nilai yang sama dengan pemisah koma dan catat perbedaannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan toleransi geometrik atau aturan pemilihan ukuran huruf untuk semua jenis dokumen.</p>
<h4>Keterkaitan</h4><p>Pengaturan teks berkaitan dengan konvensi lettering, sedangkan ketebalan dan tampilan garis berkaitan dengan standar garis dan gaya plot.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: memakai pemisah desimal yang berbeda dalam satu berkas; cegah dengan menetapkan DIMDSEP pada gaya standar dan menguji hasil cetak.</p>
<p><strong>Sumber:</strong> ISO 3098-1 (2015); Autodesk (2024), DXF Reference &amp; Group Codes Documentation</p>
</details>

<details>
<summary><h3>C. Dimensi Linier dan Radial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemberian dimensi panjang, sudut, diameter, dan radius pada geometri 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih perintah dimensi linier atau radial yang sesuai dan memeriksa nilai hasilnya.</p>
<h4>Poin bahasan</h4><p>DIMLINEAR dan DIMALIGNED untuk ukuran lurus; DIMDIAMETER dan DIMRADIUS untuk fitur melingkar; penempatan teks dan garis agar tidak bertumpuk.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi linier menyatakan jarak, dimensi diameter memakai simbol Ø, dan dimensi radius memakai R; koordinat serta ukuran geometri contoh dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih DIMLINEAR untuk jarak horizontal atau vertikal, DIMALIGNED untuk jarak sejajar sisi miring, lalu tentukan titik ukur dan posisi garis; untuk lingkaran jalankan DIMDIAMETER atau DIMRADIUS dan pilih objek.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lingkaran berjari-jari 12 mm diberi DIMRADIUS sehingga terbaca R12; latihan: beri ukuran pada sisi horizontal 40 mm dan sisi miring 30 mm menggunakan perintah yang tepat.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas toleransi ukuran, dimensi koordinat, atau penentuan ukuran manufaktur.</p>
<h4>Keterkaitan</h4><p>Gunakan gaya pada subbab A dan B; penamaan lapisan dimensi mengikuti tata kelola layer gambar.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: memakai DIMLINEAR pada sisi miring sehingga nilai tidak sejajar sisi; cegah dengan memilih DIMALIGNED.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Dimensi Ordinat dan Baseline</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur ukuran dari datum bersama dan rangkaian dimensi dengan garis pangkal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat dimensi ordinat dan baseline dari datum yang ditetapkan pada gambar.</p>
<h4>Poin bahasan</h4><p>DIMORDINATE untuk koordinat terhadap titik asal; DIMBASELINE untuk ukuran berulang dari dimensi dasar; pemilihan datum dan pengaturan jarak antarbaris.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi ordinat menyatakan koordinat X atau Y dari datum, sedangkan baseline menyatakan beberapa jarak dari titik pangkal yang sama; koordinat dan jarak dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan UCS dan titik asal pada datum, jalankan DIMORDINATE, lalu pilih titik fitur dan arah X atau Y; untuk baseline buat dimensi dasar, jalankan DIMBASELINE, pilih titik berikutnya, dan atur jarak garis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari datum X0, fitur berada pada X20, X45, dan X70 mm; latihan: buat dimensi ordinat untuk tiga fitur dan dimensi baseline pada dua jarak yang sama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas analisis toleransi tumpuk atau pemilihan datum fungsional komponen.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah penguasaan gaya pada subbab A dan pemahaman datum; hasil dimensi mengikuti konvensi penyajian gambar teknik.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: membuat ordinat sebelum menetapkan titik asal yang benar; cegah dengan memeriksa UCS dan datum sebelum memberi dimensi.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>E. Skala Anotatif 1:1, 1:2, dan 1:5</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan objek anotatif agar ukuran teks dan simbol tetap terbaca pada beberapa skala viewport.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat dimensi anotatif dan menampilkan representasinya pada viewport berskala 1:1, 1:2, dan 1:5.</p>
<h4>Poin bahasan</h4><p>Properti Annotative pada gaya atau objek; penambahan skala anotasi; pemeriksaan tampilan pada viewport dengan skala berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Objek anotatif menyimpan representasi untuk skala anotasi tertentu; 1:1, 1:2, dan 1:5 adalah skala viewport, sedangkan ukuran geometri model tetap digambar dalam mm pada ukuran penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan Annotative pada gaya atau dimensi, tetapkan skala anotasi 1:1, lalu tambahkan 1:2 dan 1:5 melalui daftar skala objek; atur skala tiap viewport di layout, aktifkan skala yang sesuai, dan periksa keterbacaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: garis model 100 mm tetap 100 mm, sementara dimensi anotatif tampil pada viewport 1:1 dan 1:5; latihan: tambahkan viewport 1:2 dan verifikasi ukuran teks cetak tetap sesuai target.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas detail pengaturan printer atau penentuan skala gambar untuk seluruh jenis lembar.</p>
<h4>Keterkaitan</h4><p>Memakai gaya dari subbab A dan format dari subbab B; tata letak viewport berkaitan dengan ukuran dan susunan lembar gambar.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: mengubah skala geometri model untuk menyesuaikan viewport; cegah dengan mempertahankan geometri ukuran penuh dan mengatur skala viewport serta anotasi.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>F. Audit Konsistensi DIMSTYLE dan Keterbacaan Antar-Viewport</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada audit konsistensi DIMSTYLE, skala anotatif, dan keterbacaan dimensi di seluruh viewport.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengaudit keseragaman gaya dimensi dan memastikan semua dimensi anotatif tampil jelas pada viewport dengan skala berbeda.</p>
<h4>Poin bahasan</h4><p>Pemeriksaan DIMSTYLE yang digunakan; kesesuaian ukuran teks, panah, garis, dan presisi; kelengkapan skala anotasi; keterbacaan serta potensi tumpang tindih dimensi antar-viewport.</p>
<h4>Definisi &amp; notasi</h4><p>Audit DIMSTYLE adalah pemeriksaan kesesuaian pengaturan gaya dimensi terhadap standar gambar; skala anotatif menentukan representasi anotasi pada viewport berskala tertentu; keterbacaan dinilai dari kejelasan teks, simbol, dan garis dimensi pada tiap viewport.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa gaya yang diterapkan pada dimensi melalui DIMSTYLE dan pastikan variabel utama serta format angka konsisten; bandingkan tinggi teks, ukuran panah, dan jarak garis pada viewport 1:1, 1:2, dan 1:5; verifikasi skala anotasi yang tersedia pada setiap dimensi, lalu tandai teks yang bertumpuk, terpotong, atau sulit dibaca untuk diperbaiki.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: audit satu lembar dengan viewport 1:1, 1:2, dan 1:5, lalu catat perbedaan tampilan dimensi dan skala anotasi yang belum tersedia; latihan: periksa seluruh dimensi pada satu layout dan susun daftar koreksi DIMSTYLE atau skala anotatif.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengaturan plot atau pencetakan; proses tersebut dirujuk pada Bab 13-14.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan gaya dan jenis dimensi pada subbab A sampai E. Pemeriksaan plot dan keluaran gambar dibahas pada Bab 13-14.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menganggap satu skala anotasi cukup untuk semua viewport atau membiarkan dimensi bertumpuk; cegah dengan mengaudit skala yang tersedia dan memeriksa keterbacaan pada setiap viewport.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; ISO 5457 (1999)</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Referensi Eksternal (XREF) untuk Gambar Perakitan 2D Multi-Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemanfaatan XREF untuk menyusun gambar perakitan 2D dari berkas detail terpisah. Cakupan meliputi pilihan Attach dan Overlay, jalur relatif, XCLIP, serta pemutakhiran referensi.</p>

<details>
<summary><h3>A. Menentukan Struktur XREF: Attach dan Overlay</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu memilih jenis keterikatan referensi sesuai struktur gambar perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih Attach atau Overlay dan menyusun satu berkas perakitan tanpa penggandaan referensi yang tidak diperlukan.</p>
<h4>Poin bahasan</h4><p>Attach meneruskan XREF bertingkat; Overlay mencegah penerusan XREF bertingkat; penamaan lapisan dan berkas detail konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>XREF adalah referensi ke berkas gambar eksternal; Attach berarti terlampir, Overlay berarti tertindih sebagai referensi yang tidak diteruskan. Satuan gambar pada contoh adalah mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan XATTACH, pilih berkas detail, tetapkan titik sisip (0,0), skala 1, dan rotasi 0. Pilih Attach jika referensi bertingkat perlu diteruskan, atau Overlay jika berkas hanya perlu tampil pada gambar aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Lampirkan poros.dwg sebagai Attach dan rumah.dwg sebagai Overlay pada perakitan.dwg, masing-masing di (0,0), skala 1. Latihan: pilih tipe yang sesuai untuk gambar penutup yang tidak boleh meneruskan referensinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemodelan komponen atau pengelolaan berkas data selain referensi gambar.</p>
<h4>Keterkaitan</h4><p>Penamaan lapisan mengikuti prinsip ISO 13567-1 (2017) dan ISO 13567-2 (2017); pilihan ini menjadi prasyarat pengaturan jalur pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memilih Attach untuk setiap referensi dapat membuat berkas bertingkat muncul berulang; gunakan Overlay untuk referensi yang tidak perlu diteruskan.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) dan ISO 13567-2 (2017); Autodesk (2024), AutoCAD User's Guide: XREF</p>
</details>

<details>
<summary><h3>B. Mengelola Jalur Relatif dan Paket Berkas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada kestabilan tautan XREF saat folder proyek dipindahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menetapkan jalur relatif dan memeriksa bahwa seluruh referensi tetap ditemukan setelah proyek dipindahkan.</p>
<h4>Poin bahasan</h4><p>Perbedaan jalur penuh dan relatif; struktur folder bersama; pemeriksaan tautan dan pengemasan berkas.</p>
<h4>Definisi &amp; notasi</h4><p>Jalur relatif menyatakan lokasi XREF terhadap folder gambar induk; misalnya .\Detail\poros.dwg. Satuan geometri tetap mm dan tidak dipengaruhi oleh jalur berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan gambar induk di folder proyek, tempatkan detail pada subfolder, lalu buka palet XREF dan ubah jenis jalur menjadi Relative Path. Jalankan eTransmit untuk mengumpulkan gambar induk beserta referensinya, lalu uji paket dari folder salinan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk induk Proyek\Perakitan.dwg dan detail Proyek\Detail\poros.dwg, jalur relatifnya .\Detail\poros.dwg. Latihan: pindahkan folder Proyek ke lokasi lain dan pastikan poros tetap terlampir.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas sistem kontrol versi atau sinkronisasi penyimpanan awan.</p>
<h4>Keterkaitan</h4><p>Pengaturan ini menerapkan pengelolaan referensi Autodesk (2024) dan mendukung penyerahan gambar sesuai tata letak lembar ISO 5457 (1999).</p>
<h4>Kesalahan umum</h4><p>Memindahkan hanya gambar induk akan memutus jalur relatif; pindahkan seluruh struktur folder atau buat paket dengan eTransmit.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: XREF dan eTransmit; ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>C. Memotong Tampilan Referensi dengan XCLIP</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pembatasan area tampilan XREF tanpa mengubah berkas sumber.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menampilkan hanya area detail yang diperlukan dengan batas klip yang terukur.</p>
<h4>Poin bahasan</h4><p>Pemilihan XREF; batas persegi panjang atau poligonal; pengaktifan, pembalikan, dan penghapusan batas klip.</p>
<h4>Definisi &amp; notasi</h4><p>XCLIP membatasi tampilan referensi, bukan menghapus geometri sumber; koordinat titik batas dinyatakan sebagai (x,y) dalam mm. Garis dan arsiran mengikuti konvensi ISO 128-20 (1996) dan ISO 128-50 (2001).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih XREF, jalankan XCLIP, pilih New boundary, lalu tentukan batas Rectangle atau Polygon dengan titik koordinat. Gunakan opsi Invert untuk membalik area tampak, atau Delete untuk menghapus batas klip.</p>
<h4>Contoh &amp; latihan</h4><p>Pada referensi rumah.dwg, buat batas persegi dari (20,10) ke (120,80) mm agar area luar tidak tampak. Latihan: ganti batas menjadi poligonal yang mengikuti kontur dudukan.</p>
<h4>Batas Cakupan</h4><p>XCLIP hanya mengatur tampilan referensi, bukan memotong atau mengubah geometri pada berkas sumber.</p>
<h4>Keterkaitan</h4><p>Konvensi garis dan arsiran mengikuti ISO 128-20 (1996) serta ISO 128-50 (2001); hasil tampilan dapat ditata pada lembar menurut ISO 5457 (1999).</p>
<h4>Kesalahan umum</h4><p>Mengira XCLIP menghapus bagian sumber dapat menyebabkan detail hilang saat berkas dipakai ulang; periksa batas klip sebelum mengubah geometri sumber.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: XREF; ISO 128-20 (1996) dan ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>D. Memutakhirkan Perakitan Saat Detail Berubah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemuatan ulang XREF setelah berkas detail diperbarui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memuat ulang detail yang berubah dan memeriksa hasilnya pada gambar perakitan.</p>
<h4>Poin bahasan</h4><p>Status referensi; pemuatan ulang dan pemeriksaan geometri; penyimpanan serta pemeriksaan keluaran gambar.</p>
<h4>Definisi &amp; notasi</h4><p>Reload memuat versi terbaru berkas sumber ke gambar aktif; perubahan sumber tidak mengubah berkas induk sampai gambar induk disimpan. Ukuran dan koordinat contoh dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan perubahan pada berkas detail, buka gambar induk, pilih XREF pada palet, lalu jalankan Reload. Periksa posisi, skala, batas XCLIP, dan lapisan, kemudian simpan gambar induk.</p>
<h4>Contoh &amp; latihan</h4><p>Ubah panjang poros.dwg dari 100 mm menjadi 120 mm, lalu muat ulang pada perakitan.dwg dan pastikan ujung poros berpindah 20 mm. Latihan: ubah diameter detail dan catat pemeriksaan yang diperlukan sebelum mencetak.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penggabungan perubahan serentak atau pemulihan versi lama.</p>
<h4>Keterkaitan</h4><p>Pengelolaan lapisan merujuk ISO 13567-1 (2017) dan ISO 13567-2 (2017); pemeriksaan teks dan istilah gambar merujuk ISO 3098-1 (2015) dan ISO 10209 (2022).</p>
<h4>Kesalahan umum</h4><p>Mencetak tanpa memuat ulang dapat menghasilkan detail lama; periksa status XREF dan lakukan Reload sebelum menyimpan atau menerbitkan gambar.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: XREF; ISO 3098-1 (2015) dan ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>E. Memvalidasi dan Menyerahkan Gambar Perakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan konsistensi referensi dan kesiapan berkas untuk diserahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memvalidasi XREF, anotasi, dan lembar sebelum menyerahkan paket gambar perakitan.</p>
<h4>Poin bahasan</h4><p>Status jalur dan pemuatan; keterbacaan lapisan, teks, dan arsiran; pemeriksaan plot dan paket penyerahan.</p>
<h4>Definisi &amp; notasi</h4><p>CTB mengatur gaya plot berdasarkan warna, sedangkan STB menggunakan gaya bernama; anotasi adalah teks atau simbol penjelas. Ukuran lembar mengikuti ISO 5457 (1999), dan data kolom judul mengikuti ISO 7200 (2004).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa setiap XREF pada palet, muat ulang yang berubah, lalu jalankan pratinjau plot dengan CTB atau STB yang ditetapkan. Pastikan teks dan kolom judul terbaca, kemudian gunakan eTransmit untuk menyiapkan berkas penyerahan.</p>
<h4>Contoh &amp; latihan</h4><p>Pratinjau lembar A3 dengan skala 1:2 untuk detail sepanjang 120 mm, lalu periksa keterbacaan teks dan isi kolom judul. Latihan: buat daftar pemeriksaan akhir untuk satu gambar induk dan dua XREF.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan standar perusahaan untuk warna, toleransi, atau alur persetujuan dokumen.</p>
<h4>Keterkaitan</h4><p>Konvensi dokumentasi dan DXF dirujuk pada Autodesk (2024) serta ISO 10209 (2022); prinsip penyajian grafis diperdalam dalam Bethune &amp; Byrnes (2023) dan Omura &amp; Benton (2019).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan tampilan layar tanpa memeriksa pratinjau plot dapat membuat garis atau teks tidak terbaca; uji plot dan periksa paket eTransmit sebelum penyerahan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: Plot Styles, Annotative Objects, XREF, dan eTransmit; Bethune &amp; Byrnes (2023), Engineering Graphics with AutoCAD 2023</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Layout, Paper Space, dan Konfigurasi Viewport Berskala</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyiapan lembar, viewport, skala tampilan, dan pembekuan layer per viewport. Pengaturan detail plot, anotasi, referensi eksternal, dan penerbitan berkas dibahas di materi lain.</p>

<details>
<summary><h3>A. Page Setup Manager dan Ukuran Kertas ISO</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyiapkan tata letak dan ukuran lembar untuk keluaran gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat Page Setup untuk satu lembar ISO dengan ukuran dan orientasi yang benar.</p>
<h4>Poin bahasan</h4><p>Ukuran A4 sampai A0; pemilihan pencetak dan area plot; orientasi, offset, dan skala plot.</p>
<h4>Definisi &amp; notasi</h4><p>Layout adalah ruang lembar; Paper Space adalah ruang untuk elemen lembar; W × H menyatakan lebar × tinggi kertas dalam mm. Ukuran ISO seri A: A4 210 × 297, A3 297 × 420, A2 420 × 594, A1 594 × 841, A0 841 × 1189 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buka tab Layout, jalankan PAGESETUP, pilih New atau Modify, lalu tetapkan pencetak, ukuran ISO, orientasi, area plot Layout, skala 1:1, dan gaya plot. Periksa pratinjau sebelum menyimpan pengaturan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat layout A3 lanskap dengan area plot Layout dan skala 1:1. Latihan: buat Page Setup A4 potret dan A0 lanskap, lalu catat ukuran yang tampil pada dialog.</p>
<h4>Batas Cakupan</h4><p>Pengaturan tabel pena CTB/STB dan optimasi keluaran PDF tidak dibahas mendalam di sini.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk membuat viewport pada subbab B dan C serta menata kepala gambar sesuai ISO 7200.</p>
<h4>Kesalahan umum</h4><p>Memilih ukuran kertas yang tidak sesuai orientasi membuat gambar terpotong; cocokkan ukuran dan orientasi melalui pratinjau.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); James D. Bethune &amp; David Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Viewport Persegi dan Penataan Paper Space</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pembuatan viewport persegi panjang dan penempatannya pada lembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat viewport persegi panjang dengan batas dan posisi yang sesuai pada Paper Space.</p>
<h4>Poin bahasan</h4><p>Perintah MVIEW; ukuran dan posisi viewport; pemisahan objek lembar dari objek model.</p>
<h4>Definisi &amp; notasi</h4><p>Viewport adalah jendela tampilan Model Space pada Layout; koordinat Paper Space dan ukuran lembar dinyatakan dalam mm. MVIEW membuat dan mengelola viewport.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih tab Layout, pastikan berada di Paper Space, jalankan MVIEW, tentukan dua sudut berlawanan untuk batas viewport, lalu posisikan pada area cetak. Gunakan grip untuk mengubah batas tanpa mengubah geometri model.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada A4 lanskap, buat viewport 180 × 120 mm di dalam margin. Latihan: buat dua viewport berukuran berbeda dan pastikan keduanya tidak menutupi kepala gambar.</p>
<h4>Batas Cakupan</h4><p>Viewport poligonal dan pengaturan skala dibahas pada subbab C dan D.</p>
<h4>Keterkaitan</h4><p>Memerlukan Page Setup dari subbab A; hasilnya menjadi dasar pengaturan tampilan pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menggambar batas viewport saat aktif di Model Space menghasilkan geometri model; periksa indikator Paper Space sebelum menjalankan MVIEW.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; George Omura &amp; Brian C. Benton (2019)</p>
</details>

<details>
<summary><h3>C. Viewport Poligonal dan Bentuk Tampilan Khusus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan viewport poligonal untuk membatasi tampilan pada bentuk selain persegi panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat viewport poligonal tertutup dan memeriksa bentuk batas tampilannya.</p>
<h4>Poin bahasan</h4><p>MVIEW dengan opsi Polygonal; penentuan titik batas; pembatasan tampilan tanpa memangkas geometri model.</p>
<h4>Definisi &amp; notasi</h4><p>Viewport poligonal adalah jendela Layout dengan batas berbentuk poligon; titik sudut ditentukan dalam koordinat Paper Space dan satuannya mm. VP adalah singkatan viewport.</p>
<h4>Rumus &amp; prosedur</h4><p>Di Layout, jalankan MVIEW, pilih opsi Polygonal, tentukan titik-titik sudut secara berurutan, lalu tutup batas dengan Enter. Pastikan poligon tidak memotong area informasi lembar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat viewport berbentuk trapesium dengan empat titik pada Layout A3. Latihan: buat viewport bersudut enam yang menampilkan satu bagian model tanpa mengubah geometri model.</p>
<h4>Batas Cakupan</h4><p>Pengolahan batas kompleks dan penyamaran objek di luar viewport tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menggunakan konsep Paper Space dari subbab B; pengaturan skala dan penguncian viewport mengikuti subbab D dan E.</p>
<h4>Kesalahan umum</h4><p>Titik batas yang tidak berurutan dapat menghasilkan poligon menyilang; tentukan titik mengelilingi bentuk secara berurutan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; ISO 128-20 (1996)</p>
</details>

<details>
<summary><h3>D. Perhitungan dan Penerapan Skala Viewport</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur faktor skala viewport agar ukuran pada lembar sesuai skala gambar yang ditetapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung dan menerapkan faktor skala viewport dalam satuan mm.</p>
<h4>Poin bahasan</h4><p>Hubungan skala gambar dan faktor XP; penggunaan ZOOM; pemeriksaan ukuran hasil pada Layout.</p>
<h4>Definisi &amp; notasi</h4><p>n adalah penyebut skala 1:n; XP adalah faktor relatif terhadap Paper Space. Untuk Model Space dalam mm dan Layout dalam mm, skala 1:n memakai faktor 1/n XP.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan faktor XP = 1/n. Aktifkan viewport dengan klik ganda di dalamnya, jalankan ZOOM, masukkan 1/nXP, lalu tekan Enter dan kembali ke Paper Space.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk skala 1:50, masukkan ZOOM 1/50XP. Latihan: hitung dan terapkan faktor XP untuk skala 1:20 dan 1:100, lalu periksa tampilannya pada lembar.</p>
<h4>Batas Cakupan</h4><p>Konversi skala untuk model yang satuannya bukan mm dan objek anotatif dibahas di materi lain.</p>
<h4>Keterkaitan</h4><p>Memerlukan viewport dari subbab B atau C; setelah skala ditetapkan, kunci viewport sesuai subbab E.</p>
<h4>Kesalahan umum</h4><p>Memasukkan 50XP untuk skala 1:50 memperbesar tampilan secara keliru; gunakan 1/50XP dan pastikan satuan model mm.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; James D. Bethune &amp; David Byrnes (2023)</p>
</details>

<details>
<summary><h3>E. Penguncian Skala dengan Display Locked</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mencegah perubahan skala viewport yang tidak disengaja setelah skala ditetapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengunci viewport dan memverifikasi status Display Locked.</p>
<h4>Poin bahasan</h4><p>Properti viewport Display Locked; penguncian lewat Properties; pemeriksaan skala setelah penguncian.</p>
<h4>Definisi &amp; notasi</h4><p>Display Locked adalah properti viewport dengan nilai Yes atau No; Yes mengunci tampilan terhadap perubahan zoom dan pan yang tidak disengaja. Skala tetap dinyatakan sebagai 1:n.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih bingkai viewport di Paper Space, buka Properties, tetapkan Display Locked ke Yes, lalu periksa nilai skala. Untuk mengubah tampilan, buka kunci sementara, atur ulang, dan kunci kembali.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: setelah menerapkan 1:50 pada subbab D, pilih viewport dan atur Display Locked ke Yes. Latihan: kunci dua viewport dengan skala berbeda dan verifikasi propertinya.</p>
<h4>Batas Cakupan</h4><p>Penguncian layer dan pengendalian hak akses berkas tidak termasuk cakupan subbab ini.</p>
<h4>Keterkaitan</h4><p>Dilakukan setelah penetapan skala pada subbab D; pengaturan visibilitas layer per viewport dibahas pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Viewport dibiarkan terbuka sehingga scroll mengubah skala; tetapkan Display Locked ke Yes setelah pengaturan tampilan selesai.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; George Omura &amp; Brian C. Benton (2019)</p>
</details>

<details>
<summary><h3>F. VP Freeze dan Visibilitas Layer per Viewport</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur layer yang terlihat atau dibekukan hanya pada viewport tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membekukan satu layer pada viewport terpilih tanpa mengubah tampilan viewport lain.</p>
<h4>Poin bahasan</h4><p>VP Freeze; pemilihan viewport aktif; penamaan dan konsistensi layer CAD.</p>
<h4>Definisi &amp; notasi</h4><p>VP Freeze adalah pembekuan layer pada viewport tertentu; layer adalah kategori objek CAD. VP Thaw membatalkan pembekuan pada viewport, sedangkan status layer tetap dapat berbeda antar-viewport.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan viewport yang dituju, buka Layer Properties Manager, lalu gunakan kolom VP Freeze untuk membekukan layer pada viewport tersebut. Periksa viewport lain untuk memastikan visibilitasnya tidak berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bekukan layer DIM pada satu viewport agar dimensi tidak tampil di sana, tetapi tetap terlihat di viewport lain. Latihan: atur VP Freeze untuk layer bantu pada satu viewport dan catat hasilnya di kedua viewport.</p>
<h4>Batas Cakupan</h4><p>Standar penamaan lengkap layer, struktur XREF, dan pertukaran berkas tidak diuraikan mendalam di sini.</p>
<h4>Keterkaitan</h4><p>Menggunakan viewport yang telah dibuat dan dikunci pada subbab B sampai E; penamaan layer mengikuti standar dokumentasi CAD.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Freeze global alih-alih VP Freeze menyembunyikan layer di semua viewport; pastikan kolom atau opsi yang dipakai khusus untuk viewport.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 13567-2 (2017)</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Tabel Gaya Plot (CTB vs STB) dan Konfigurasi Ketebalan Garis Cetak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan CTB atau STB, screening, konversi tabel gaya plot, dan pemetaan ketebalan garis. Pengaturan lembar, anotasi, serta manajemen berkas hanya disinggung sebagai konteks.</p>

<details>
<summary><h3>A. Model Gaya Plot CTB dan STB</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan cara kerja tabel gaya plot berbasis warna dan berbasis nama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memilih CTB atau STB dan mengidentifikasi model gaya plot pada gambar.</p>
<h4>Poin bahasan</h4><p>CTB mengaitkan gaya plot dengan 255 indeks warna ACI; STB mengaitkan gaya dengan nama gaya yang dapat ditetapkan ke objek atau lapisan; satu gambar menggunakan satu model gaya plot aktif.</p>
<h4>Definisi &amp; notasi</h4><p>CTB adalah color-dependent plot style table, berkas .ctb; STB adalah named plot style table, berkas .stb. PSTYLEMODE bernilai 1 untuk CTB dan 0 untuk STB.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa PSTYLEMODE pada baris perintah, lalu cocokkan hasilnya dengan berkas tabel yang tersedia. Untuk CTB, warna ACI menentukan gaya; untuk STB, tetapkan nama gaya melalui Properties atau pengaturan lapisan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika objek ACI 1 diplot dengan CTB, atur gaya untuk indeks warna 1; pada STB, tetapkan gaya bernama “GarisTebal”. Latihan: periksa model plot pada gambar latihan dan catat tabel yang dipakainya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembuatan semua warna ACI atau administrasi standar CAD organisasi.</p>
<h4>Keterkaitan</h4><p>Pemahaman ini menjadi prasyarat untuk screening, konversi tabel, dan pemetaan ketebalan pada subbab B sampai D.</p>
<h4>Kesalahan umum</h4><p>Mengirim gambar tanpa tabel plot yang sesuai dapat mengubah hasil cetak; sertakan tabel yang benar dan verifikasi jalur pencariannya.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: Plot Styles; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>B. Screening Halftone dan Parameter Gaya Plot</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan kendali intensitas cetak dan atribut gaya plot lain yang memengaruhi keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mengatur screening dan memeriksa efeknya pada pratinjau plot.</p>
<h4>Poin bahasan</h4><p>Screening mengendalikan intensitas halftone; nilai dinyatakan sebagai persentase 0 sampai 100; warna, jenis garis, dan ketebalan cetak perlu diuji bersama.</p>
<h4>Definisi &amp; notasi</h4><p>Screening adalah persentase intensitas tinta, dengan 100% sebagai intensitas penuh dan nilai lebih rendah sebagai hasil lebih pucat. Ketebalan garis cetak dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buka Plot Style Table Editor, pilih warna atau gaya bernama, atur Screening, simpan tabel, lalu jalankan Preview. Periksa keterbacaan garis dan teks pada ukuran lembar sebenarnya.</p>
<h4>Contoh &amp; latihan</h4><p>Atur screening garis bantu menjadi 50% dan garis objek utama menjadi 100%, lalu bandingkan pratinjau. Latihan: uji nilai 30%, 60%, dan 100% pada satu geometri.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kalibrasi perangkat cetak atau manajemen warna tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Screening melengkapi pemetaan ketebalan garis ISO pada subbab D dan pemeriksaan lembar gambar.</p>
<h4>Kesalahan umum</h4><p>Screening rendah pada garis tipis dapat membuatnya nyaris hilang; uji cetak atau pratinjau pada skala keluaran yang dituju.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: Plot Styles; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>C. Konversi CTB dan STB</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum konversi tabel dan model plot dengan perintah AutoCAD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menjalankan konversi dengan urutan yang benar dan memeriksa hasilnya.</p>
<h4>Poin bahasan</h4><p>CONVERTCTB mengubah tabel CTB menjadi tabel STB; CONVERTPSTYLES mengubah model gaya plot gambar; pencadangan dan pemeriksaan pemetaan diperlukan sebelum menyimpan hasil.</p>
<h4>Definisi &amp; notasi</h4><p>CONVERTCTB adalah perintah untuk mengonversi berkas tabel CTB menjadi STB; CONVERTPSTYLES mengonversi gambar antara model plot. Ekstensi tabel adalah .ctb dan .stb.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan salinan gambar, jalankan CONVERTCTB untuk memilih tabel CTB dan membuat STB, lalu gunakan CONVERTPSTYLES sesuai arah konversi yang diminta. Periksa PSTYLEMODE, gaya objek, dan Preview sebelum menyimpan berkas final.</p>
<h4>Contoh &amp; latihan</h4><p>Konversikan tabel “Mesin.ctb” menjadi “Mesin.stb”, lalu uji pada salinan gambar. Latihan: ubah gambar CTB ke STB dan catat perubahan gaya pada tiga objek.</p>
<h4>Batas Cakupan</h4><p>Konversi tidak menjamin seluruh tampilan identik, terutama jika pemetaan warna dan gaya tidak setara.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggunakan pemahaman model pada A serta parameter screening pada B.</p>
<h4>Kesalahan umum</h4><p>Menjalankan konversi pada berkas sumber tanpa salinan berisiko mengubah hasil kerja; buat cadangan dan validasi keluaran.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: Plot Styles; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Pemetaan Ketebalan Garis Menurut ISO 128-20</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan hierarki garis gambar teknik dengan ketebalan cetak dalam mm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menyusun pemetaan ketebalan garis yang konsisten untuk jenis garis utama dan tipis.</p>
<h4>Poin bahasan</h4><p>ISO 128-20 menetapkan konvensi dasar garis; seri ketebalan mencakup 0,13, 0,18, 0,25, 0,35, 0,5, 0,7, 1,0, 1,4, dan 2,0 mm; pemilihan pasangan tebal-tipis menjaga hierarki visual.</p>
<h4>Definisi &amp; notasi</h4><p>Ketebalan garis cetak adalah lebar garis pada hasil plot, dinyatakan dalam mm. Rasio umum garis tebal terhadap tipis adalah sekitar 2:1, dengan pemilihan nilai dari seri standar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan ketebalan tipis, lalu pilih ketebalan tebal berikutnya dengan rasio mendekati 2:1. Masukkan nilai pada properti Lineweight CTB/STB, atur LWDISPLAY untuk tampilan layar, lalu uji skala plot.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangkan garis tipis 0,25 mm dengan garis tebal 0,5 mm untuk kontur utama. Latihan: susun tiga pasangan dari seri ISO dan tetapkan penggunaannya pada objek gambar.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan ketebalan wajib untuk setiap disiplin atau kelas gambar; ikuti standar proyek bila tersedia.</p>
<h4>Keterkaitan</h4><p>Pemetaan ini menggunakan tabel CTB atau STB dari A dan pengaturan atribut pada B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan banyak ketebalan yang berdekatan mengaburkan hierarki; batasi pilihan pada seri terpilih dan uji hasil cetak.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>E. Validasi, Pertukaran, dan Paket Plot</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menutup proses dengan pemeriksaan keterbacaan dan kelengkapan berkas plot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memvalidasi keluaran plot dan menyiapkan paket berkas yang dapat diperiksa penerima.</p>
<h4>Poin bahasan</h4><p>Periksa skala, jenis garis, screening, dan ketebalan; pastikan tabel plot tersedia bersama XREF dan font yang diperlukan; gunakan lembar serta kolom judul yang konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>XREF adalah referensi eksternal; eTransmit mengumpulkan berkas terkait untuk distribusi. ISO 5457 mengatur ukuran dan tata letak lembar, sedangkan ISO 7200 membahas kolom data blok judul.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan Preview dan plot uji, periksa teks serta garis, lalu gunakan eTransmit untuk mengemas gambar, XREF, dan dependensi. Sertakan tabel CTB/STB yang digunakan dan catatan model PSTYLEMODE.</p>
<h4>Contoh &amp; latihan</h4><p>Paket gambar A3 dengan XREF dan “Mesin.ctb” melalui eTransmit, lalu buka paket pada folder uji dan periksa Preview. Latihan: buat daftar pemeriksaan lima item sebelum distribusi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penyusunan lengkap standar lapisan, format pertukaran, atau tata bahasa gambar teknik.</p>
<h4>Keterkaitan</h4><p>Validasi merangkum CTB/STB, screening, konversi, serta ketebalan dari subbab A sampai D.</p>
<h4>Kesalahan umum</h4><p>Mengirim DWG tanpa XREF atau tabel plot menyebabkan keluaran berbeda; verifikasi paket pada lokasi terpisah sebelum distribusi.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); Autodesk (2024), AutoCAD User's Guide: Plot Styles</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Pencetakan (Plotting), Batch Publish, dan Ekspor PDF Teknis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan area plot, pemeriksaan skala, mutu keluaran PDF, dan penerbitan paket multi-lembar. Pengaturan printer fisik dan pengelolaan revisi dokumen dibahas di materi lain.</p>

<details>
<summary><h3>A. Area Plot dan Penyiapan Layout</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan area gambar yang akan dicetak dan hubungannya dengan lembar kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memilih area plot dan menyiapkan Layout sesuai ukuran lembar serta bingkai gambar.</p>
<h4>Poin bahasan</h4><p>Plot area Layout, Window, dan Extents; ukuran serta orientasi lembar; kesesuaian bingkai, blok judul, dan tata letak.</p>
<h4>Definisi &amp; notasi</h4><p>Layout adalah ruang kertas; Window adalah batas area pilihan; Extents adalah keseluruhan objek gambar. Ukuran lembar dan koordinat dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih tab Layout, atur ukuran dan orientasi kertas, lalu buka PLOT; pilih area Layout, Window, atau Extents, atur pemusatan, kemudian gunakan Preview untuk memeriksa hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lembar A3 lanskap, pilih Layout dan pastikan bingkai berada di dalam area cetak; latihan: siapkan Layout A4 potret dan bandingkan hasilnya dengan Window.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan geometri komponen atau pemilihan perangkat cetak tertentu.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pengaturan lembar dan blok judul; hasilnya menjadi dasar verifikasi skala pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memilih Extents dapat menyertakan objek lepas dan mengecilkan gambar; hapus atau pindahkan objek di luar bingkai sebelum memplot.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Verifikasi Skala Cetak 1:1 ke PDF</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan ukuran geometri pada PDF sesuai ukuran nominal dalam model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menghasilkan PDF berskala 1:1 pada Layout dan menguji ukuran hasilnya.</p>
<h4>Poin bahasan</h4><p>Skala viewport dan skala plot; satuan model mm; pemeriksaan ukuran geometri pada PDF.</p>
<h4>Definisi &amp; notasi</h4><p>Skala 1:1 berarti 1 mm pada gambar sama dengan 1 mm pada keluaran; S adalah skala plot, Lm panjang model, dan Lp panjang cetak, semuanya dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Lp = S × Lm; atur Layout dengan plot scale 1:1, lalu ekspor PDF tanpa opsi Fit to paper. Ukur pada PDF dengan alat ukur yang dikalibrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Garis model 100 mm harus terukur 100 mm pada PDF berskala 1:1; latihan: ekspor garis 25 mm dan catat selisih ukurannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas konversi skala untuk gambar presentasi atau toleransi pengukuran produk.</p>
<h4>Keterkaitan</h4><p>Gunakan Layout yang disiapkan pada Subbab A; mutu garis dan gambar raster dibahas pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Opsi Fit to paper mengubah skala; nonaktifkan opsi tersebut dan verifikasi PDF sebelum rilis.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>C. Plot Style, Garis Vektor, dan Resolusi Raster</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas konsistensi tampilan garis serta ketajaman unsur vektor dan raster pada PDF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menerapkan plot style dan memilih keluaran yang mempertahankan keterbacaan gambar teknis.</p>
<h4>Poin bahasan</h4><p>Perbedaan CTB dan STB; ketebalan serta jenis garis; keluaran vektor dan resolusi unsur raster.</p>
<h4>Definisi &amp; notasi</h4><p>CTB memetakan warna ke properti plot, sedangkan STB menggunakan nama style; DPI menyatakan titik per inci untuk raster. Ketebalan garis dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih CTB atau STB yang sesuai, tetapkan warna dan lineweight, lalu ekspor PDF; pertahankan geometri sebagai vektor dan atur DPI raster sesuai kebutuhan keterbacaan.</p>
<h4>Contoh &amp; latihan</h4><p>Garis objek dapat diberi ketebalan 0,50 mm dan garis tersembunyi 0,25 mm; latihan: uji PDF pada pembesaran 400% dan periksa tepi gambar raster.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penyuntingan citra raster atau standar pengarsipan PDF jangka panjang.</p>
<h4>Keterkaitan</h4><p>Gunakan skala terverifikasi dari Subbab B; nama layer dan konvensi garis mengacu pada standar dokumentasi teknis.</p>
<h4>Kesalahan umum</h4><p>Plot style yang salah dapat membuat semua garis tampak sama tebal; periksa pemetaan style dan Preview sebelum ekspor.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) &amp; ISO 128-50 (2001); Autodesk (2024), AutoCAD User's Guide</p>
</details>

<details>
<summary><h3>D. Batch Publish dan Berkas DSD</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun beberapa gambar atau Layout menjadi satu paket penerbitan yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat berkas DSD dan menerbitkan beberapa lembar ke PDF secara berulang.</p>
<h4>Poin bahasan</h4><p>Pemilihan sheet; urutan dan tujuan keluaran; penyimpanan serta penggunaan berkas DSD.</p>
<h4>Definisi &amp; notasi</h4><p>Publish menerbitkan beberapa sheet sekaligus; DSD menyimpan daftar sheet dan pengaturan penerbitan. Nama berkas dan jalur keluaran harus konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan PUBLISH, tambahkan Layout yang diperlukan, atur urutan dan keluaran PDF, simpan daftar sebagai DSD, lalu Publish dan periksa berkas hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Susun tiga Layout menjadi PDF paket rilis bernama Rangkaian_A; latihan: simpan daftar tersebut sebagai DSD dan terbitkan ulang setelah memperbarui satu Layout.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas otomasi skrip penerbitan atau sistem manajemen dokumen perusahaan.</p>
<h4>Keterkaitan</h4><p>Setiap Layout harus siap menurut Subbab A hingga C; pemeriksaan paket hasil dilakukan pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Jalur berkas sumber yang berubah dapat menggagalkan penerbitan; verifikasi lokasi gambar, XREF, dan berkas pendukung sebelum Publish.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>E. Pratinjau Cetak dan Pemeriksaan Paket Rilis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan pemeriksaan akhir sebelum PDF dan berkas pendukung diserahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat memeriksa keterbacaan, kelengkapan, dan konsistensi skala seluruh lembar sebelum rilis.</p>
<h4>Poin bahasan</h4><p>Preview setiap sheet; pemeriksaan bingkai, teks, garis, dan skala; verifikasi referensi serta kelengkapan paket.</p>
<h4>Definisi &amp; notasi</h4><p>Preview adalah pratinjau hasil plot; XREF adalah referensi eksternal; eTransmit mengemas gambar beserta berkas terkait. Ukuran teks dan geometri diperiksa dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buka Preview tiap Layout, periksa potongan dan keterbacaan, ukur unsur uji pada PDF, lalu tinjau XREF dan gunakan eTransmit bila paket sumber diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Periksa PDF tiga lembar dan pastikan garis uji 100 mm tetap 100 mm; latihan: buat daftar pemeriksaan dan tandai satu potensi masalah pada tiap lembar.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas persetujuan desain, tanda tangan digital, atau prosedur kendali revisi.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan akhir menutup alur dari area plot hingga batch Publish; istilah dan penamaan dokumentasi mengikuti standar produk teknis.</p>
<h4>Kesalahan umum</h4><p>Hanya memeriksa satu sheet dapat melewatkan teks terpotong pada lembar lain; tinjau Preview seluruh sheet dan cocokkan jumlahnya dengan daftar DSD.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) &amp; ISO 13567-2 (2017); ISO 3098-1 (2015) &amp; ISO 10209 (2022); Autodesk (2024), DXF Reference &amp; Group Codes Documentation</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Format Berkas DWG, DXF, dan Pertukaran Data Lintas Perangkat Lunak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas struktur dan pertukaran berkas DWG serta DXF, termasuk persiapan gambar 2D untuk pemotongan laser. Pembahasan tidak mencakup pemrograman format berkas atau pengoperasian mesin potong.</p>

<details>
<summary><h3>A. Karakteristik DWG dan DXF</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan fungsi dan struktur umum DWG dengan DXF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta didik mampu memilih DWG atau DXF sesuai kebutuhan penyuntingan dan pertukaran gambar 2D.</p>
<h4>Poin bahasan</h4><p>DWG sebagai format kerja CAD; DXF sebagai format pertukaran; DXF ASCII dan Binary serta keterbacaan datanya.</p>
<h4>Definisi &amp; notasi</h4><p>DWG adalah format gambar CAD; DXF adalah Drawing Exchange Format. ASCII menyimpan teks yang dapat dibaca, sedangkan Binary DXF menyimpan data dalam bentuk biner; satuan geometri gambar dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pertukaran, simpan salinan melalui Save As, pilih DXF, tentukan versi tujuan, lalu buka kembali berkas untuk pemeriksaan. Pertahankan DWG sebagai berkas kerja jika penyuntingan lanjutan diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar pelat 120 × 80 mm disimpan sebagai DWG dan diekspor ke DXF ASCII. Latihan: ekspor gambar yang sama sebagai Binary DXF dan catat perbedaan keterbacaan serta ukuran berkas.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas karakteristik penggunaan, bukan spesifikasi internal lengkap DWG atau algoritme pengodean biner.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami kode DXF pada Subbab B dan pemeriksaan pertukaran pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua perangkat lunak membaca setiap versi DXF dengan cara identik; cegah dengan menguji berkas pada perangkat lunak penerima.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>B. Struktur DXF dan Group Codes</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenalkan susunan pasangan kode-nilai DXF dan kode grup yang umum pada gambar 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta didik mampu mengidentifikasi kode grup untuk jenis objek, koordinat, layer, dan warna pada cuplikan DXF.</p>
<h4>Poin bahasan</h4><p>Kode 0-9 umumnya menyatakan penanda atau nilai teks; kode 10-39 memuat koordinat; kode 40-59 memuat nilai numerik riil; kode 62 menyatakan warna; kode 8 menyatakan layer.</p>
<h4>Definisi &amp; notasi</h4><p>Group Code adalah penanda jenis data yang diikuti nilainya. Contoh: 8 = nama layer, 10 = koordinat X, 20 = koordinat Y, 62 = indeks warna; koordinat gambar menggunakan mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca DXF berurutan: temukan kode 0 untuk awal entitas, kenali nama entitas, lalu cocokkan kode berikut dengan nilainya. Untuk LINE, periksa titik awal 10/20 dan titik akhir 11/21.</p>
<h4>Contoh &amp; latihan</h4><p>LINE dari (0, 0) ke (100, 50) pada layer POTONG memuat kode 8 bernilai POTONG serta koordinat awal dan akhir. Latihan: identifikasi layer dan koordinat pada cuplikan DXF sederhana.</p>
<h4>Batas Cakupan</h4><p>Rentang kode dijelaskan sebagai pengenalan, bukan daftar lengkap; arti kode tertentu bergantung pada jenis entitas dan konteks DXF.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perbandingan format pada Subbab A dan mendukung pemeriksaan berkas untuk proses pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua kode dalam satu rentang selalu berarti tipe data yang sama; cegah dengan merujuk dokumentasi kode dan konteks entitas.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>C. Kompatibilitas Versi dan Pertukaran Data</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemilihan versi DXF dan pemeriksaan elemen gambar saat berpindah perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta didik mampu mengekspor DXF ke versi yang sesuai dan memverifikasi geometri, layer, serta anotasinya.</p>
<h4>Poin bahasan</h4><p>Versi berkas dan dukungan aplikasi penerima; dampak ekspor terhadap objek atau fitur; pemeriksaan XREF, skala, teks, dan tata letak.</p>
<h4>Definisi &amp; notasi</h4><p>Kompatibilitas adalah kemampuan aplikasi membaca dan mempertahankan data yang diperlukan. XREF adalah referensi gambar eksternal; CTB/STB mengatur pemetaan gaya plot; satuan geometri diperiksa dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfirmasi versi yang didukung penerima; simpan salinan DXF dalam versi tersebut; pastikan XREF tersedia atau terikat sesuai kebutuhan; buka hasil ekspor dan bandingkan geometri, layer, teks, serta plot.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar 100 × 60 mm diekspor ke versi DXF yang diminta bengkel, lalu ukuran diperiksa kembali setelah dibuka. Latihan: uji satu gambar pada dua versi DXF dan catat perubahan yang tampak.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menjamin kesetaraan seluruh fitur khusus aplikasi dan tidak membahas pengaturan jaringan atau pengelolaan lisensi.</p>
<h4>Keterkaitan</h4><p>Menggunakan pemahaman format pada Subbab A dan kode pada Subbab B; terkait pengaturan lembar dan anotasi dalam bab dokumentasi gambar.</p>
<h4>Kesalahan umum</h4><p>Mengirim DXF tanpa membuka ulang hasil ekspor; cegah dengan pemeriksaan geometri dan plot sebelum penyerahan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Standar Layer, Garis, dan Informasi Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menata layer dan tampilan gambar agar pertukaran data lebih konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta didik mampu menyusun layer bernama jelas dan memeriksa garis serta informasi lembar sebelum pertukaran berkas.</p>
<h4>Poin bahasan</h4><p>Penamaan dan organisasi layer; konvensi garis dan arsiran; ukuran lembar, blok judul, serta keterbacaan tulisan.</p>
<h4>Definisi &amp; notasi</h4><p>Layer mengelompokkan objek CAD; nama layer menyatakan fungsi sesuai aturan proyek. Garis dan arsiran mengikuti konvensi gambar teknik; dimensi geometri dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan nama layer berdasarkan fungsi; tempatkan objek pada layer yang sesuai; atur jenis dan ketebalan garis; lengkapi blok judul, ukuran lembar, dan tulisan; ekspor lalu periksa hasil plot.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar 100 × 60 mm memakai layer KONTUR dan DIMENSI, lalu ditata pada lembar A4. Latihan: rapikan nama layer dan periksa kontras garis pada hasil plot.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip dokumentasi 2D, bukan penetapan standar internal perusahaan atau pemodelan tiga dimensi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan gambar sebelum ekspor pada Subbab C dan pemrosesan DXF untuk laser pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu layer untuk seluruh objek sehingga garis sulit dikendalikan; cegah dengan pemisahan layer berdasarkan fungsi.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 128-20 (1996)</p>
</details>

<details>
<summary><h3>E. Pembersihan dan Validasi Berkas CAD</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan PURGE, AUDIT, dan OVERKILL untuk mengurangi data tidak perlu serta memeriksa gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta didik mampu membersihkan salinan gambar dan memeriksa kesalahan sebelum menyimpan atau mengekspor.</p>
<h4>Poin bahasan</h4><p>PURGE untuk definisi tak terpakai; AUDIT untuk pemeriksaan dan perbaikan struktur gambar; OVERKILL untuk geometri berulang atau bertumpuk.</p>
<h4>Definisi &amp; notasi</h4><p>PURGE, AUDIT, dan OVERKILL adalah perintah pembersihan atau validasi pada AutoCAD. Objek duplikat dapat mengganggu pengukuran dan pemotongan; ukuran gambar dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan salinan kerja; jalankan AUDIT dan jawab perbaikan bila diminta; jalankan PURGE untuk item tak terpakai; gunakan OVERKILL pada geometri terpilih; periksa hasil dan simpan salinan bersih.</p>
<h4>Contoh &amp; latihan</h4><p>Dua garis kontur sepanjang 100 mm yang bertumpuk dibersihkan dengan OVERKILL setelah salinan dibuat. Latihan: jalankan AUDIT dan PURGE pada gambar latihan, lalu catat hasil pemeriksaan.</p>
<h4>Batas Cakupan</h4><p>Pembersihan tidak menggantikan pemeriksaan desain dan tidak menjamin semua masalah geometri dapat diperbaiki otomatis.</p>
<h4>Keterkaitan</h4><p>Mendukung validasi berkas pada Subbab C dan persiapan geometri untuk Subbab F.</p>
<h4>Kesalahan umum</h4><p>Menjalankan OVERKILL tanpa meninjau objek yang terpilih; cegah dengan membuat salinan dan memeriksa geometri setelah perintah.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>F. DXF untuk Pemotongan Laser 2D</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyiapkan kontur 2D dalam DXF untuk diteruskan ke perangkat lunak pemotongan laser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta didik mampu menyiapkan dan memeriksa DXF kontur 2D sebelum diserahkan kepada operator mesin.</p>
<h4>Poin bahasan</h4><p>Kontur tertutup dan skala 1:1; pemisahan layer berdasarkan fungsi; penghapusan duplikasi serta verifikasi satuan dan versi DXF.</p>
<h4>Definisi &amp; notasi</h4><p>Kontur tertutup adalah rangkaian segmen yang kembali ke titik awal tanpa celah; layer POTONG dan UKIR dapat membedakan fungsi sesuai kesepakatan penerima. Dimensi benda kerja dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar kontur pada skala 1:1; tetapkan satuan mm; pisahkan layer sesuai instruksi penerima; periksa celah dan duplikasi; ekspor ke versi DXF yang diminta; buka ulang dan ukur kontur.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat 120 × 80 mm dengan lubang berdiameter 10 mm diekspor ke layer POTONG dan diperiksa kembali ukurannya. Latihan: siapkan DXF pelat berlubang dan buat daftar pemeriksaan sebelum penyerahan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan daya, kecepatan, fokus, kompensasi kerf, atau prosedur keselamatan mesin; hal tersebut mengikuti petunjuk mesin dan materi manufaktur terkait.</p>
<h4>Keterkaitan</h4><p>Menerapkan standar layer pada Subbab D serta pembersihan dan validasi pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengirim kontur terbuka atau geometri ganda yang menyebabkan lintasan bermasalah; cegah dengan pemeriksaan sambungan dan OVERKILL pada salinan.</p>
<p><strong>Sumber:</strong> ISO 13567-2 (2017); Omura &amp; Benton (2019)</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Otomasi Tingkat Pengantar: Tool Palette, Action Macro, dan Script (.SCR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas otomasi dasar untuk menggunakan kembali simbol dan menjalankan urutan perintah drafting 2D. Materi berhenti pada Action Recorder dan skrip .scr sederhana, bukan pemrograman AutoLISP.</p>

<details>
<summary><h3>A. Menyiapkan Tool Palette untuk Simbol Las</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada penyimpanan dan penggunaan kembali simbol las sebagai alat gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat satu entri Tool Palette dari simbol las dan menempatkannya pada gambar dengan skala yang ditetapkan.</p>
<h4>Poin bahasan</h4><p>Menyiapkan simbol sebagai block; membuat entri Tool Palette; mengatur titik sisip, skala, rotasi, dan layer.</p>
<h4>Definisi &amp; notasi</h4><p>Tool Palette adalah panel alat yang menyimpan perintah atau block; block adalah kumpulan objek CAD; titik sisip dinyatakan dalam mm, sedangkan skala dan rotasi masing-masing tanpa satuan dan dalam derajat.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat simbol dengan geometri dan garis sesuai ISO 128-20 (1996) serta ISO 128-50 (2001); jadikan block dengan BLOCK, tentukan titik sisip, lalu seret block ke Tool Palette melalui DesignCenter; uji penempatan pada layer yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: block simbol las berukuran 12 mm disisipkan pada skala 1 dan rotasi 0°. Latihan: buat satu entri simbol las dan tempatkan dua kali pada gambar uji.</p>
<h4>Batas Cakupan</h4><p>Materi tidak membahas perancangan lengkap simbol pengelasan atau pembuatan pustaka block perusahaan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah penguasaan block dan layer; hasilnya dapat dipakai dalam latihan drafting komponen pada bab sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Simbol masuk ke layer yang salah; tetapkan layer aktif atau properti layer entri alat, lalu periksa hasil sisipan.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) dan ISO 128-50 (2001); Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>B. Tool Palette untuk Pengikat dan Pengelolaan Layer</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan konsistensi penyisipan simbol pengikat dan penamaan layer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuat entri palette untuk block pengikat dan menempatkannya pada layer yang sesuai standar proyek.</p>
<h4>Poin bahasan</h4><p>Menyiapkan block baut atau mur; mengatur properti entri palette; menerapkan nama dan fungsi layer secara konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>Pengikat mencakup representasi 2D baut, mur, atau sekrup; layer mengelompokkan objek CAD; nama layer mengikuti konvensi proyek, dengan ukuran geometri dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat block pengikat, lalu simpan ke Tool Palette; tetapkan layer seperti FASTENER sesuai skema proyek; sisipkan block dan verifikasi warna, tipe garis, serta skala.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: block kepala baut berdiameter 10 mm disimpan sebagai alat dan disisipkan pada koordinat 40,25 mm. Latihan: buat entri block mur dan uji pada tiga lokasi.</p>
<h4>Batas Cakupan</h4><p>Penamaan FASTENER hanya contoh proyek, bukan nama layer wajib; perancangan sambungan dan pemilihan ukuran pengikat dibahas pada materi teknik mesin terkait.</p>
<h4>Keterkaitan</h4><p>Subbab ini meneruskan penggunaan block pada Subbab A dan mendukung pengelolaan layer menurut dokumentasi proyek.</p>
<h4>Kesalahan umum</h4><p>Block memakai layer 0 tanpa kontrol properti; tetapkan layer sisipan yang jelas dan periksa perilaku warna serta tipe garis.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) dan ISO 13567-2 (2017); Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>C. Merekam Urutan Berulang dengan Action Recorder</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas perekaman tindakan berulang yang dapat dijalankan kembali pada gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat merekam, menyimpan, dan menguji satu makro tindakan sederhana untuk tugas drafting berulang.</p>
<h4>Poin bahasan</h4><p>Memulai dan menghentikan perekaman; menyimpan makro; menguji hasil serta mengenali langkah yang memerlukan masukan pengguna.</p>
<h4>Definisi &amp; notasi</h4><p>Action Recorder merekam sebagian tindakan dan perintah AutoCAD; makro adalah urutan tindakan yang dapat diputar ulang; koordinat dan ukuran gambar dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan Action Recorder, mulai perekaman, jalankan perintah yang dibutuhkan, lalu hentikan dan simpan makro; putar ulang pada salinan gambar dan periksa hasilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rekam pembuatan lingkaran berjari-jari 5 mm pada titik yang diminta, lalu gambar garis bantu. Latihan: rekam urutan pembuatan dua garis dan uji ulang.</p>
<h4>Batas Cakupan</h4><p>Makro perekaman bukan pengganti algoritme parametrik; penanganan kondisi kompleks dan pemrograman AutoLISP lanjutan berada di luar bab ini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggunakan penguasaan perintah dasar dan menjadi pengantar sebelum otomasi berbasis skrip pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Makro bergantung pada pilihan atau dialog yang tidak konsisten; gunakan urutan sederhana dan uji pada salinan gambar sebelum pemakaian rutin.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Menulis dan Menjalankan Skrip .SCR Sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada skrip teks untuk menjalankan urutan perintah tanpa logika pemrograman kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menulis dan menjalankan satu berkas .scr yang membuat geometri 2D sederhana dengan hasil terukur.</p>
<h4>Poin bahasan</h4><p>Urutan perintah dan masukan; baris kosong sebagai masukan Enter; penyimpanan teks biasa dengan ekstensi .scr.</p>
<h4>Definisi &amp; notasi</h4><p>Skrip .scr adalah berkas teks berisi masukan perintah berurutan; koordinat X,Y dan ukuran geometri dinyatakan dalam mm pada gambar bersatuan mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis baris: _LINE, 0,0, 40,0, 40,20, lalu Enter untuk mengakhiri perintah; simpan sebagai latihan.scr dalam teks biasa; jalankan SCRIPT dan pilih berkas tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh menghasilkan garis berbentuk L dengan panjang ruas 40 mm dan 20 mm. Latihan: ubah koordinat agar menghasilkan bentuk L berukuran 30 mm kali 15 mm.</p>
<h4>Batas Cakupan</h4><p>Skrip ini hanya menjalankan urutan tetap; variabel, percabangan, perulangan, dan otomasi berbasis API tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini mengembangkan pengulangan perintah dari Subbab C dan menghasilkan geometri yang dapat diperiksa menurut konvensi gambar teknik.</p>
<h4>Kesalahan umum</h4><p>Baris masukan tidak sesuai urutan prompt sehingga perintah gagal; uji skrip pada gambar kosong dan cocokkan setiap baris dengan prompt perintah.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>E. Validasi Hasil Otomasi dan Batas Menuju AutoLISP</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berfokus pada validasi eksekusi skrip .scr, Tool Palette, dan Action Macro agar bebas galat perintah serta sesuai alur kerja yang direncanakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menguji skrip, entri Tool Palette, dan Action Macro pada salinan gambar, mengenali galat eksekusi, serta memastikan hasil mengikuti urutan kerja yang diharapkan.</p>
<h4>Poin bahasan</h4><p>Memeriksa urutan perintah dan respons terhadap prompt; menguji sisipan dari Tool Palette; memutar ulang Action Macro; membandingkan hasil dengan keluaran yang diharapkan.</p>
<h4>Definisi &amp; notasi</h4><p>Validasi otomasi ialah pemeriksaan bahwa setiap langkah berjalan tanpa galat perintah dan menghasilkan keluaran sesuai alur kerja; berkas uji dan geometri contoh menggunakan satuan mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan salinan gambar atau gambar uji; jalankan skrip .scr dan cocokkan setiap masukan dengan prompt yang tampil; uji entri Tool Palette untuk titik sisip, skala, rotasi, dan layer; putar ulang Action Macro dan periksa urutan tindakan serta hasil geometri. Jika terjadi galat, hentikan proses, koreksi langkah yang tidak sesuai, lalu ulangi pengujian dari awal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jalankan skrip yang membuat persegi 20 mm, sisipkan simbol dari Tool Palette, lalu putar ulang Action Macro; pastikan semua perintah selesai dan hasil berada pada lokasi serta layer yang diharapkan. Latihan: catat tiga pemeriksaan untuk masing-masing jenis otomasi dan uji pada gambar latihan.</p>
<h4>Batas Cakupan</h4><p>Validasi di sini terbatas pada eksekusi otomasi pengantar, bukan pemeriksaan atau pengemasan proyek multi-berkas; pengemasan proyek dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Subbab ini menutup alur dari Tool Palette, Action Recorder, hingga skrip .scr dengan menekankan pengujian sebelum penggunaan rutin; pengemasan proyek dan berkas terkait dirujuk ke Bab 17.</p>
<h4>Kesalahan umum</h4><p>Otomasi dianggap berhasil hanya karena proses berjalan sampai selesai; periksa pula respons terhadap prompt, urutan langkah, geometri hasil, lokasi sisipan, skala, rotasi, dan layer.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Standar Penamaan Berkas, Audit Kualitas DWG, dan Pengendalian Revisi CAD 2D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penamaan, pemeriksaan, pengemasan, dan perbandingan revisi berkas DWG untuk pertukaran yang terkendali. Pengelolaan siklus hidup data, alur persetujuan, dan basis data terpusat dibahas pada Buku 24.</p>

<details>
<summary><h3>A. Konvensi Penamaan Berkas dan Identitas Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan pola nama berkas yang konsisten dan mudah ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menyusun nama DWG yang memuat identitas proyek, komponen, jenis gambar, dan revisi sesuai aturan tim.</p>
<h4>Poin bahasan</h4><p>Urutan kode berkas dan pemisah yang disepakati; konsistensi nama berkas dengan kolom judul gambar; hubungan identitas berkas dengan struktur layer yang terdokumentasi.</p>
<h4>Definisi &amp; notasi</h4><p>DWG adalah format berkas gambar AutoCAD; pola contoh: PROYEK-KOMPONEN-JENIS-REV, dengan REV sebagai kode revisi. Satuan geometri gambar dinyatakan dalam mm, bukan bagian dari nama berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kode proyek, komponen, jenis gambar, lalu revisi; gunakan huruf kapital dan tanda hubung sesuai standar tim; cocokkan nama dengan kolom judul; simpan sebagai DWG, lalu periksa nama dan lokasi berkas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: P24-POMPA-02D-R03.dwg menandai gambar 2D pompa revisi 03. Latihan: buat nama berkas untuk gambar rumah bantalan pada revisi 01 mengikuti pola yang sama.</p>
<h4>Batas Cakupan</h4><p>Aturan ini mengatur berkas gambar, bukan penomoran bagian, persetujuan desain, atau manajemen konfigurasi produk.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat pengemasan pada subbab C dan pencatatan hasil audit pada subbab D; pengorganisasian layer terkait dengan standar penamaan layer CAD.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: nama berkas dan revisi pada kolom judul tidak cocok; cegah dengan pemeriksaan silang sebelum penerbitan.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Struktur DWG dan Kriteria Audit Kualitas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan teknis dan keterbacaan gambar sebelum berkas dibagikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menjalankan pemeriksaan DWG dan mencatat temuan yang menghambat pembukaan, penyuntingan, atau pencetakan.</p>
<h4>Poin bahasan</h4><p>Layer, jenis garis, arsiran, dan teks; skala, satuan, batas lembar, serta kolom judul; objek dan data gambar yang dapat diperiksa melalui struktur DXF.</p>
<h4>Definisi &amp; notasi</h4><p>DXF adalah format pertukaran data gambar; kode grup mengidentifikasi jenis dan nilai data objek. Variabel sistem LUNITS mengatur format satuan linier, sedangkan geometri kerja dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan AUDIT dan perbaiki kesalahan yang dilaporkan; periksa layer dan properti objek; validasi ukuran lembar serta teks; uji plot; simpan hasil pemeriksaan dan catat temuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gambar berukuran 250 mm pada model harus tercetak 25 mm jika skala plot 1:10. Latihan: audit satu DWG, lalu catat tiga temuan dan tindakan perbaikannya.</p>
<h4>Batas Cakupan</h4><p>Audit ini tidak menggantikan pemeriksaan fungsi komponen, analisis toleransi, atau verifikasi desain manufaktur.</p>
<h4>Keterkaitan</h4><p>Gunakan aturan layer pada subbab A; keseragaman garis, arsiran, huruf, dan lembar menjadi dasar pemeriksaan visual.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menganggap tampilan model yang rapi menjamin hasil cetak benar; cegah dengan uji plot pada konfigurasi lembar yang dituju.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; ISO 128-20 (1996)</p>
</details>

<details>
<summary><h3>C. Pengemasan DWG dengan eTransmit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pengumpulan berkas pendukung agar gambar dapat dibuka dan dicetak pada komputer penerima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membuat paket pengiriman yang mencakup DWG dan dependensi yang diperlukan serta memeriksa kelengkapannya.</p>
<h4>Poin bahasan</h4><p>Pengumpulan XREF dan gambar terkait; penyertaan CTB atau STB dan font yang dibutuhkan; pemeriksaan jalur, isi paket, dan hasil buka pada lokasi uji.</p>
<h4>Definisi &amp; notasi</h4><p>XREF adalah referensi eksternal; CTB memetakan warna ke gaya plot, sedangkan STB menggunakan gaya plot bernama. Font adalah berkas pendukung teks, dan ukuran gambar dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan DWG; jalankan ETRANSMIT; pilih konfigurasi paket dan dependensi; sertakan gaya plot serta font yang diizinkan; buat arsip; ekstrak ke folder uji, buka gambar, periksa XREF, lalu uji plot.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: paket berisi rakitan.dwg, rangka.dwg, proyek.ctb, dan font yang dipakai. Latihan: kemas sebuah DWG dengan satu XREF, lalu verifikasi bahwa referensinya terbaca setelah ekstraksi.</p>
<h4>Batas Cakupan</h4><p>Pengemasan tidak menjamin lisensi redistribusi font atau mengendalikan versi resmi; pastikan hak penggunaan dan status penerbitan sebelum berbagi.</p>
<h4>Keterkaitan</h4><p>Gunakan nama berkas dari subbab A dan hasil audit subbab B; konfigurasi plot dan referensi eksternal mengikuti pengaturan AutoCAD.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: mengirim DWG tanpa CTB atau XREF; cegah dengan membuat paket eTransmit dan mengujinya setelah diekstrak.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>D. Perbandingan Visual dan Pengendalian Revisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan DWG Compare untuk menemukan perbedaan visual antara dua versi gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membandingkan dua DWG, mengidentifikasi perubahan yang relevan, dan mencatat hasilnya tanpa mengubah berkas sumber.</p>
<h4>Poin bahasan</h4><p>Pemilihan berkas dasar dan berkas pembanding; pembacaan penanda objek yang ditambah, diubah, atau dihapus; pencatatan hasil dan pembaruan identitas revisi.</p>
<h4>Definisi &amp; notasi</h4><p>DWG Compare adalah alat perbandingan visual antargambar; berkas dasar adalah versi acuan, sedangkan berkas pembanding adalah versi yang diperiksa. Geometri tetap menggunakan satuan gambar, umumnya mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buka berkas dasar; jalankan DWGCOMPARE; pilih berkas pembanding; tinjau penanda perubahan dan navigasikan objek; verifikasi tiap perubahan terhadap maksud desain; catat temuan dan simpan revisi sebagai berkas baru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: hasil perbandingan menunjukkan lubang bergeser 5 mm dari pusat; tandai sebagai perubahan yang perlu diverifikasi. Latihan: bandingkan dua DWG dan buat daftar objek yang ditambah, diubah, serta dihapus.</p>
<h4>Batas Cakupan</h4><p>Perbandingan visual bukan persetujuan perubahan dan tidak membuktikan kelayakan teknis; alur persetujuan formal berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Nama revisi mengikuti subbab A, sedangkan berkas untuk peninjauan dapat dikemas melalui subbab C; prinsip keterbacaan garis dan teks mendukung pemeriksaan.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menerima semua penanda sebagai perubahan desain; cegah dengan memeriksa konteks objek dan mencatat keputusan peninjau.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>E. Batas Pengendalian Berkas dan Transisi ke PDM/PLM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan batas kerja berbasis berkas dan tanda kapan pengendalian terpusat mulai diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membedakan pengendalian DWG manual dari fungsi PDM/PLM dan mengenali kebutuhan eskalasi proses.</p>
<h4>Poin bahasan</h4><p>Kendali nama, folder, dan paket sebagai praktik tingkat berkas; risiko salinan ganda, konflik, dan ketidakjelasan status; fungsi pengelolaan versi, akses, serta hubungan data pada PDM/PLM.</p>
<h4>Definisi &amp; notasi</h4><p>PDM mengelola data dan dokumen produk, sedangkan PLM mengelola informasi produk sepanjang siklus hidupnya. DWG tetap merupakan berkas gambar 2D dengan geometri dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat pemilik, status, revisi, dan lokasi berkas; tetapkan satu salinan acuan; hentikan penyuntingan paralel tanpa koordinasi; jika pelacakan versi, hak akses, atau keterkaitan banyak berkas melampaui kendali manual, ajukan transisi ke proses PDM/PLM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tiga tim menyunting salinan DWG berbeda dan tidak dapat menetapkan revisi resmi; tandai kebutuhan alur terpusat. Latihan: petakan tiga risiko pengendalian berkas pada proyek kelas dan usulkan pemicu eskalasinya.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak mengajarkan konfigurasi atau administrasi PDM/PLM; materi tersebut diserahkan kepada Buku 24.</p>
<h4>Keterkaitan</h4><p>Merangkum penamaan subbab A, audit subbab B, pengemasan subbab C, dan perbandingan revisi subbab D sebagai praktik sebelum pengelolaan terpusat.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menganggap penambahan kode revisi pada nama berkas setara dengan kontrol versi terpusat; cegah dengan mengenali batas pelacakan manual dan merujuk kebutuhan PDM/PLM.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); ISO 3098-1 (2015)</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Drafting 2D Gambar Detail dan Perakitan Katup Pengatur</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan gambar detail dan perakitan 2D katup pengatur dari penyiapan berkas hingga lembar siap cetak. Pembahasan mencakup dokumentasi CAD, bukan perhitungan desain katup atau pembuatan model 3D.</p>

<details>
<summary><h3>A. Menyiapkan Template Metrik dan Standar Gambar</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menyiapkan berkas kerja metrik yang konsisten untuk seluruh gambar kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan template DWG dengan satuan milimeter, batas lembar A3, bidang etiket, dan pengaturan dasar yang terverifikasi.</p>
<h4>Poin bahasan</h4><p>Penetapan unit dan presisi; format lembar dan bidang etiket; penyimpanan templat untuk gambar detail serta perakitan.</p>
<h4>Definisi &amp; notasi</h4><p>DWG ialah berkas gambar kerja; U ialah satuan gambar, ditetapkan 1 unit = 1 mm; A3 berukuran 420 × 297 mm dalam orientasi lanskap.</p>
<h4>Rumus &amp; prosedur</h4><p>Atur UNITS ke Decimal dan millimeter; buat batas lembar 420 × 297 mm dan bidang etiket sesuai tata letak; isi bidang identitas, nomor gambar, skala, dan tanggal; simpan sebagai DWT. Gunakan geometri model ukuran penuh dan tetapkan skala cetak pada tahap layout.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat template A3 lanskap, atur presisi panjang 0,0 mm, lalu simpan sebagai KATUP_A3_METRIK.dwt. Latihan: buat salinan template dan periksa dimensi batas serta keterbacaan bidang etiket.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan lingkungan gambar; pengisian data produksi lengkap dan pengendalian revisi dibahas dalam dokumentasi teknis yang lebih luas.</p>
<h4>Keterkaitan</h4><p>Template menjadi prasyarat subbab B sampai F, terutama untuk konsistensi ukuran, etiket, dan keluaran lembar.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menggambar model langsung pada ukuran setengah; cegah dengan mempertahankan ukuran penuh di model dan mengatur skala di layout.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Menata Layer ISO 13567 dan Konvensi Garis</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah memberi nama, fungsi, dan tampilan layer yang konsisten untuk gambar katup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun layer terpisah untuk kontur, sumbu, garis tersembunyi, arsiran, dimensi, dan anotasi, lalu menerapkannya pada geometri.</p>
<h4>Poin bahasan</h4><p>Struktur nama layer; pemilihan jenis garis dan ketebalan; konvensi garis serta arsiran pada tampilan potongan.</p>
<h4>Definisi &amp; notasi</h4><p>Layer ialah kelompok objek dengan properti tampilan bersama; contoh nama lokal: KONTUR, SUMBU, TERSEMBUNYI, ARSIR, DIMENSI, dan TEKS; panjang serta jarak dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan nama dan fungsi layer mengikuti skema organisasi proyek yang merujuk ISO 13567; atur warna, jenis garis, dan ketebalan; gambar setiap objek pada layer yang sesuai. Gunakan garis kontinu untuk kontur tampak, garis sumbu untuk sumbu, dan arsiran potongan yang seragam serta tidak menutupi kontur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat layer KONTUR berjenis garis kontinu dan SUMBU berjenis garis sumbu, lalu gambar badan selebar 80 mm dengan sumbu di tengah. Latihan: tambah layer arsiran dan garis tersembunyi, kemudian periksa keterbacaan saat dicetak.</p>
<h4>Batas Cakupan</h4><p>Nama contoh disesuaikan dengan konvensi proyek; subbab ini tidak menetapkan skema perusahaan atau membahas manajemen data produk.</p>
<h4>Keterkaitan</h4><p>Layer menjadi dasar gambar penampang pada subbab C dan pemetaan warna ke CTB pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memberi warna dan jenis garis langsung pada objek; gunakan properti ByLayer agar perubahan standar dapat diterapkan konsisten.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) dan ISO 13567-2 (2017); ISO 128-20 (1996) dan ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>C. Menggambar Penampang Badan Katup dan Poros</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah membentuk tampilan detail 2D badan katup dan poros dengan garis serta arsiran yang terbaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan gambar detail badan katup berpenampang dan poros dengan kontur, sumbu, ukuran utama, serta arsiran yang benar.</p>
<h4>Poin bahasan</h4><p>Penggambaran profil dengan koordinat; pemotongan dan penyatuan geometri; pemilihan garis potong, arsiran, serta notasi ukuran.</p>
<h4>Definisi &amp; notasi</h4><p>B ialah lebar badan, H tinggi badan, D diameter poros, dan L panjang poros, semuanya dalam mm; garis potong menunjukkan bidang irisan, sedangkan arsiran menandai material yang terpotong.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar badan pada ukuran penuh menggunakan LINE atau PLINE; bentuk lubang dan rongga dengan OFFSET serta TRIM; gambar poros memakai garis sumbu dan profil simetris; buat penampang dengan HATCH pada area tertutup. Tambahkan ukuran dan keterangan sesuai konvensi garis, huruf, dan kosakata dokumentasi teknis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gambar badan B = 80 mm dan H = 60 mm dengan poros D = 16 mm serta L = 100 mm; arsiri badan yang terpotong tanpa mengarsiri rongga. Latihan: buat tampilan depan dan samping dengan sumbu serta ukuran utama.</p>
<h4>Batas Cakupan</h4><p>Dimensi contoh hanya untuk latihan drafting; penentuan toleransi, material, kekuatan, dan kelayakan desain katup berada di luar subbab ini.</p>
<h4>Keterkaitan</h4><p>Geometri detail ini dipakai sebagai sumber komponen pada gambar perakitan subbab E dan dicetak melalui layout subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengarsir rongga atau membuat batas arsiran terbuka; tutup profil, periksa batas, lalu jalankan HATCH pada area material saja.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) dan ISO 128-50 (2001); ISO 3098-1 (2015) dan ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>D. Membuat Blok Atribut dan Balon Komponen</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah membuat balon komponen yang dapat diisi atribut dan ditautkan ke daftar komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat blok balon beratribut nomor komponen dan kuantitas, lalu menempatkannya tanpa menutupi geometri penting.</p>
<h4>Poin bahasan</h4><p>Definisi atribut; pembuatan dan penyisipan blok; konsistensi teks, nomor, serta kuantitas komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Blok ialah kumpulan objek yang digunakan ulang; atribut menyimpan nilai teks; TAG ialah nama atribut, misalnya NOMOR dan JUMLAH; tinggi teks dan jarak diukur dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar lingkaran balon dan teks contoh; jalankan ATTDEF untuk membuat TAG NOMOR dan JUMLAH; gunakan BLOCK untuk menggabungkan objek; sisipkan dengan INSERT, isi atribut, lalu tarik garis penunjuk ke komponen. Periksa teks dengan gaya huruf teknis yang seragam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buat balon 8 mm berisi NOMOR 03 dan JUMLAH 1, lalu arahkan garis penunjuk ke poros. Latihan: sisipkan balon untuk tiga komponen dan cocokkan nomor dengan daftar komponen sederhana.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas atribut pada blok gambar; pembuatan daftar komponen otomatis dan pengelolaan basis data produk tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Balon dipakai pada gambar perakitan subbab E dan harus tetap terbaca pada skala cetak subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai teks biasa alih-alih atribut sehingga nomor sulit diperbarui; gunakan TAG konsisten dan uji nilai saat blok disisipkan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>E. Merakit Gambar 2D dengan XREF</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menggabungkan gambar detail menjadi perakitan 2D melalui referensi eksternal yang terkelola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan berkas perakitan yang merujuk gambar badan dan poros sebagai XREF, lengkap dengan balon serta anotasi utama.</p>
<h4>Poin bahasan</h4><p>Pembuatan berkas induk perakitan; penyisipan dan pengaturan XREF; pemeriksaan jalur referensi dan kelengkapan berkas.</p>
<h4>Definisi &amp; notasi</h4><p>XREF ialah referensi eksternal ke berkas gambar lain; titik sisip P = (x, y) dinyatakan dalam mm; gunakan skala referensi 1 dan rotasi 0° bila berkas sumber memakai satuan serta orientasi yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat berkas induk; gunakan XREF atau ATTACH untuk memasang gambar detail pada P = (0, 0), skala 1, dan rotasi 0°; susun komponen sesuai posisi rakitan; tambahkan garis penunjuk, balon, dan anotasi. Simpan berkas terkait dalam struktur folder yang stabil, lalu uji eTransmit untuk menghimpun dependensi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pasang BADAN.dwg dan POROS.dwg sebagai XREF pada titik asal, lalu tempatkan poros koaksial dengan sumbu badan. Latihan: pindahkan salinan folder proyek dan periksa apakah semua referensi tetap ditemukan.</p>
<h4>Batas Cakupan</h4><p>Pengaturan ini tidak memeriksa interferensi 3D, kelonggaran rakitan, atau gerak mekanisme katup.</p>
<h4>Keterkaitan</h4><p>Perakitan memakai detail dan blok atribut dari subbab C serta D, lalu menjadi isi utama viewport pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai jalur referensi yang hanya berlaku pada komputer pembuat; gunakan struktur folder proyek dan validasi paket eTransmit sebelum diserahkan.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; Bethune &amp; Byrnes (2023)</p>
</details>

<details>
<summary><h3>F. Menyiapkan Layout A3 Skala 1:2 dan CTB</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah menyiapkan lembar perakitan A3 yang konsisten, terbaca, dan siap dicetak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan layout A3 dengan viewport skala 1:2, etiket terisi, CTB diterapkan, dan pratinjau cetak yang telah diperiksa.</p>
<h4>Poin bahasan</h4><p>Pengaturan kertas dan viewport; pemetaan warna ke ketebalan garis melalui CTB; pemeriksaan anotasi dan pratinjau cetak.</p>
<h4>Definisi &amp; notasi</h4><p>Layout ialah ruang lembar cetak; viewport menampilkan model; skala 1:2 berarti 1 mm pada kertas mewakili 2 mm pada model; CTB memetakan warna objek ke properti cetak.</p>
<h4>Rumus &amp; prosedur</h4><p>Atur Page Setup ke A3, orientasi lanskap, dan printer atau PDF; buat viewport, aktifkan, lalu tetapkan skala 1:2 dan kunci viewport. Pilih berkas CTB yang disepakati, periksa pemetaan warna serta ketebalan garis, isi etiket, kemudian gunakan PLOT dan tinjau Preview sebelum keluaran akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: detail sepanjang 100 mm tampil sepanjang 50 mm pada kertas dengan skala 1:2; cetak ke PDF A3 menggunakan CTB proyek. Latihan: periksa garis kontur, sumbu, arsiran, dimensi, balon, dan keterbacaan etiket pada pratinjau.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur keluaran lembar; standar penerbitan dokumen, tanda tangan, dan persetujuan desain berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Layout menyatukan template subbab A, layer dan geometri subbab B serta C, balon subbab D, dan XREF subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengubah ukuran viewport setelah skala ditetapkan; kunci viewport dan periksa skala serta CTB melalui pratinjau cetak.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide; ISO 5457 (1999) dan ISO 7200 (2004)</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Studi Penutup: Paket Rilis Digital 2D dan Ekspor DXF Manufaktur Pelat Penyangga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyiapan gambar pelat penyangga menjadi DXF untuk pemotongan laser 2D serta PDF dan paket berkas digital. Pembahasan terbatas pada pemeriksaan berkas dan serah terima, bukan perancangan produk atau pengaturan mesin potong.</p>

<details>
<summary><h3>A. Menetapkan Standar Gambar dan Kesiapan Rilis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan acuan gambar dan struktur berkas sebelum pembersihan serta ekspor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan gambar pelat penyangga dengan lembar, identitas, satuan, dan susunan layer yang konsisten sebelum dirilis.</p>
<h4>Poin bahasan</h4><p>Ukuran dan tata letak lembar; nama serta fungsi layer; informasi blok judul dan keterbacaan gambar.</p>
<h4>Definisi &amp; notasi</h4><p>Layer adalah kelompok objek dengan properti bersama; satuan model adalah mm; blok judul memuat identitas gambar, revisi, skala, dan satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa satuan melalui UNITS, lalu cocokkan layer dengan konvensi proyek; periksa ukuran lembar dan blok judul; pastikan geometri model digambar pada skala 1:1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tetapkan lembar A3, satuan mm, dan layer CUT, DIM, serta TEXT; latihan: periksa satu gambar dan catat satu kekurangan pada setiap kategori.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan dimensi desain pelat atau toleransi produk; keduanya harus berasal dari gambar kerja yang disetujui.</p>
<h4>Keterkaitan</h4><p>Standar ini menjadi prasyarat pembersihan pada B dan pemilihan objek ekspor pada C.</p>
<h4>Kesalahan umum</h4><p>Objek gambar berada pada layer yang tidak sesuai; cegah dengan mencocokkan fungsi objek terhadap daftar layer proyek sebelum rilis.</p>
<p><strong>Sumber:</strong> ISO 13567-1 (2017) dan ISO 13567-2 (2017); ISO 5457 (1999) dan ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Membersihkan Berkas dengan PURGE dan OVERKILL</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merapikan basis data gambar tanpa mengubah geometri desain yang telah disetujui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan salinan kerja yang bebas definisi tak terpakai dan duplikasi geometri yang tidak disengaja.</p>
<h4>Poin bahasan</h4><p>Definisi tak terpakai; objek duplikat atau bertumpuk; pemeriksaan perubahan sebelum dan sesudah pembersihan.</p>
<h4>Definisi &amp; notasi</h4><p>PURGE menghapus definisi tak terpakai; OVERKILL mencari objek geometri yang berlebih; N adalah jumlah objek, sedangkan d adalah jarak dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan salinan rilis; jalankan AUDIT dan periksa hasilnya; jalankan PURGE untuk item tak terpakai; jalankan OVERKILL pada geometri terpilih dengan toleransi d = 0 mm, lalu tinjau objek yang dihapus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari 120 entitas, OVERKILL menghapus 2 duplikasi, sehingga tersisa 118 entitas; latihan: bersihkan salinan gambar dan bandingkan bentuk serta jumlah objek sebelum dan sesudah.</p>
<h4>Batas Cakupan</h4><p>Pembersihan tidak mengesahkan ukuran atau toleransi dan tidak boleh menghapus kontur yang memang berimpit menurut desain.</p>
<h4>Keterkaitan</h4><p>Gunakan standar layer pada A; hasil pembersihan menjadi masukan pemeriksaan kontur pada C.</p>
<h4>Kesalahan umum</h4><p>Menjalankan OVERKILL dengan toleransi besar dapat menggabungkan geometri yang seharusnya terpisah; gunakan 0 mm atau toleransi yang disetujui dan periksa hasilnya.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>C. Memeriksa Kontur dan Mengekspor DXF untuk Laser</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyiapkan geometri 2D yang dapat diperiksa penerima sebelum digunakan pada alur pemotongan laser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan DXF yang memuat kontur pelat dan lubang sesuai gambar kerja serta dapat dibuka dan diperiksa ulang.</p>
<h4>Poin bahasan</h4><p>Kontur tertutup dan lubang; skala 1:1 serta satuan mm; versi DXF dan pemeriksaan berkas hasil ekspor.</p>
<h4>Definisi &amp; notasi</h4><p>Kontur adalah rangkaian geometri pembatas; D adalah diameter dalam mm; DXF adalah format pertukaran data gambar CAD.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kontur dan lingkaran, termasuk sambungan ujung dengan jarak d = 0 mm; sisihkan dimensi dan teks dari geometri potong; gunakan SAVEAS atau ekspor DXF, pilih versi yang disepakati, lalu buka ulang berkas untuk pemeriksaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pelat 120 mm × 80 mm dengan empat lubang D = 10 mm diekspor pada skala 1:1; latihan: ekspor DXF dan pastikan ukuran keseluruhan serta jumlah lubang tetap sama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan kerf, kompensasi alat, urutan potong, atau parameter mesin; penerima manufaktur menetapkannya sesuai proses dan spesifikasi.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil pembersihan dari B; berkas DXF yang diperiksa menjadi salah satu keluaran pada daftar serah terima F.</p>
<h4>Kesalahan umum</h4><p>Kontur terbuka atau objek anotasi ikut diekspor sebagai geometri potong; cegah dengan pemeriksaan penutupan kontur dan pemilihan layer ekspor.</p>
<p><strong>Sumber:</strong> Autodesk (2024), DXF Reference &amp; Group Codes Documentation; ISO 128-20 (1996) dan ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>D. Mengemas Referensi dan Dependensi dengan eTransmit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengemas gambar beserta dependensi yang diperlukan agar dapat dibuka pada komputer penerima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan paket rilis yang menyertakan berkas utama dan referensi eksternal yang dibutuhkan.</p>
<h4>Poin bahasan</h4><p>Referensi XREF dan berkas tertaut; opsi penyertaan font atau berkas pendukung yang diizinkan; pengujian paket hasil kemas.</p>
<h4>Definisi &amp; notasi</h4><p>XREF adalah referensi eksternal; eTransmit mengumpulkan berkas terkait; P adalah daftar dependensi yang tercantum dalam paket.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan gambar utama; jalankan ETRANSMIT; tinjau daftar dependensi P dan opsi paket; hasilkan ZIP atau folder sesuai kesepakatan; ekstrak ke lokasi uji dan buka gambar utama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: paket berisi DWG utama, dua XREF, dan satu PDF rujukan; latihan: buat paket uji, ekstrak, lalu pastikan semua referensi tampil tanpa jalur putus.</p>
<h4>Batas Cakupan</h4><p>Paket tidak menjamin lisensi atau hak distribusi font dan berkas pihak lain; pastikan izin penggunaan sebelum menyertakannya.</p>
<h4>Keterkaitan</h4><p>Paketkan berkas yang telah dibersihkan pada B dan koordinasikan isi paket dengan keluaran PDF pada E.</p>
<h4>Kesalahan umum</h4><p>Hanya DWG utama yang dikirim sehingga XREF hilang; cegah dengan memeriksa daftar dependensi dan menguji hasil ekstraksi.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: XREF dan eTransmit; Omura &amp; Benton (2019)</p>
</details>

<details>
<summary><h3>E. Menerbitkan PDF Seluruh Lembar secara Batch</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghasilkan satu set PDF untuk seluruh lembar dengan pengaturan cetak yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan PDF seluruh lembar yang terbaca, berurutan, dan sesuai ukuran kertas serta skala yang ditetapkan.</p>
<h4>Poin bahasan</h4><p>Daftar lembar dalam PUBLISH; konfigurasi halaman dan plot style; pemeriksaan urutan, ukuran, serta keterbacaan PDF.</p>
<h4>Definisi &amp; notasi</h4><p>PUBLISH menerbitkan beberapa lembar secara batch; CTB memetakan warna ke properti plot, sedangkan STB menggunakan gaya bernama; s adalah skala cetak.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa page setup setiap lembar; pilih printer PDF dan CTB atau STB yang disepakati; jalankan PUBLISH untuk semua lembar; tinjau berkas PDF dan pastikan s sesuai kebutuhan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tiga lembar A3 diterbitkan menjadi satu PDF dengan skala 1:1 pada lembar detail; latihan: terbitkan seluruh layout dan periksa dimensi serta ketebalan garis pada PDF.</p>
<h4>Batas Cakupan</h4><p>PDF berfungsi sebagai dokumen visual dan tidak menggantikan DXF sebagai geometri pertukaran; pengaturan printer fisik berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Gunakan lembar dan blok judul dari A; serahkan PDF bersama paket berkas pada D dan daftar periksa F.</p>
<h4>Kesalahan umum</h4><p>Skala atau plot style berbeda antarlayout; cegah dengan menerapkan page setup yang disetujui dan memeriksa setiap lembar hasil terbit.</p>
<p><strong>Sumber:</strong> Autodesk (2024), AutoCAD User's Guide: Plot Styles; ISO 5457 (1999) dan ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>F. Daftar Periksa dan Serah Terima Digital</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan teknis dan administrasi sebelum paket diserahkan kepada penerima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan daftar periksa bertanda status yang memastikan isi rilis lengkap, dapat dibuka, dan mudah dikenali.</p>
<h4>Poin bahasan</h4><p>Kelengkapan DXF, PDF, dan paket dependensi; nama berkas, revisi, serta satuan; verifikasi pembukaan dan konfirmasi penerimaan.</p>
<h4>Definisi &amp; notasi</h4><p>Rilis adalah kumpulan keluaran yang disetujui; R adalah kode revisi; status periksa ditandai lulus atau perlu perbaikan; dimensi linear dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat daftar: DXF terbuka dan berskala benar; PDF memuat semua lembar; dependensi tersedia; nama dan revisi konsisten; tandai status, catat pemeriksa dan tanggal, lalu kirim paket melalui kanal yang disepakati.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rilis R02 memuat pelat_R02.dxf, pelat_R02.pdf, dan paket referensi; latihan: isi daftar periksa untuk satu paket uji dan tandai setiap item yang gagal.</p>
<h4>Batas Cakupan</h4><p>Daftar periksa tidak menggantikan persetujuan desain, inspeksi produk, atau validasi proses pemotongan oleh pihak manufaktur.</p>
<h4>Keterkaitan</h4><p>Verifikasi keluaran B, C, D, dan E; gunakan konvensi penamaan gambar serta istilah dokumentasi yang disepakati tim.</p>
<h4>Kesalahan umum</h4><p>PDF dan DXF memiliki kode revisi berbeda; cegah dengan membandingkan nama berkas dan blok judul sebelum pengiriman.</p>
<p><strong>Sumber:</strong> ISO 3098-1 (2015) dan ISO 10209 (2022); Bethune &amp; Byrnes (2023)</p>
</details>
</details>
