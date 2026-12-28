<h1>Assembly Line: Manusia dan Mesin dalam Satu Irama</h1>

<h2>Daftar Bab Buku 63</h2>

<p><strong>Batas Cakupan:</strong> Assembly line dan line balancing: elemen kerja dan waktu baku (rating serta allowance); diagram precedence dan aturan zoning; algoritma balancing (Largest Candidate Rule, Kilbridge-Wester, Ranked Positional Weight); jumlah stasiun kerja minimum, efisiensi lini, balance delay, dan smoothness index; penugasan operator, standard work, dan mixed-model line; starvation, blocking, Hukum Little, dan buffer; otomasi semi-otomatis; tata letak I/L/U; built-in quality; serta studi kasus pabrik otomotif. TIDAK membahas takt time sebagai konsep dasar tersendiri (milik Buku 05), tidak membahas desain detail workstation (milik Buku 06), tidak membahas sel manufaktur penuh (milik Buku 64), tidak membahas analisis ergonomi postur penuh (milik Buku 66-68 di rumpun K3), dan tidak membahas manual material handling penuh (milik Buku 67).</p>

<details>
<summary><h2>Bab 1: Fondasi Lini Perakitan (Assembly Line)</h2></summary>
<p><em>Catatan:</em> Memahami prinsip dasar aliran kerja terstruktur tempat manusia, alat, dan mesin bergerak dalam satu irama produksi.</p>
  <details>
  <summary><h3>A. Apa Itu Lini Perakitan Manual</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perakitan aliran kontinu dari perakitan di satu meja tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan keluaran dasar dan total beban kerja dari sebuah lini perakitan.</p>
  <h4>Poin bahasan</h4><p>Produk berpindah berurutan dari stasiun ke stasiun sehingga tiap operator mengerjakan sebagian kecil tugas yang terstandar.</p>
  <h4>Definisi &amp; notasi</h4><p>T_wc = total waktu kerja perakitan (menit/unit); Q = laju produksi (unit/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan waktu semua elemen kerja menjadi T_wc. (2) Bagi 60 menit dengan waktu siklus lini T_c untuk mendapat Q. (3) Bandingkan Q terhadap target harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini perakitan kipas angin memiliki total beban kerja T_wc = 12 menit/unit dan waktu siklus stasiun terlama T_c = 2,0 menit/unit sehingga menghasilkan Q = 60 / 2,0 = 30 unit/jam. Latihan: bila T_c turun menjadi 1,5 menit/unit, berapa output per shift 8 jam (480 menit)? (kunci: 320 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas takt time sebagai konsep dasar tersendiri (milik Buku 05).</p>
  <h4>Keterkaitan</h4><p>Landasan utama seluruh bab Buku 63. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Beban Kerja, Operator, dan Waktu Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jumlah operator dengan kecepatan keluarnya produk jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu siklus maksimum yang diperlukan untuk memenuhi target produksi shift.</p>
  <h4>Poin bahasan</h4><p>Semakin tinggi target produksi per jam, semakin pendek waktu siklus T_c yang diizinkan di setiap stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = T_tersedia / Target_output (menit/unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung waktu kerja efektif bersih per shift (kurangi istirahat). (2) Bagi dengan target jumlah unit per shift. (3) Gunakan T_c sebagai batas atas beban tiap stasiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Shift 8 jam dikurangi 30 menit istirahat menyisakan 450 menit efektif; untuk target 150 unit/shift maka T_c = 450 / 150 = 3,0 menit/unit. Latihan: bila target naik menjadi 225 unit/shift pada waktu efektif 450 menit, berapa T_c baru? (kunci: 2,0 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ergonomis detail workstation (milik Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menentukan irama kerja seluruh stasiun. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Batas Pacing: Unpaced vs Paced Line</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lini berjalan bebas dengan lini berkonveyor kecepatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak jeda antar-operator terhadap output riil lini.</p>
  <h4>Poin bahasan</h4><p>Paced line memaksa seluruh stasiun mengikuti kecepatan konveyor sehingga variasi waktu langsung tampak sebagai bottleneck.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan konveyor v = spasi_stasiun / T_c (m/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan jarak antar-stasiun (pitch/spasi). (2) Bagi dengan waktu siklus T_c. (3) Sisakan buffer kecil bila lini unpaced.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak antar-unit di konveyor 2,0 meter dan T_c = 0,5 menit/unit, kecepatan konveyor adalah v = 2,0 / 0,5 = 4,0 m/menit. Latihan: bila T_c dipercepat menjadi 0,4 menit/unit pada spasi 2,4 meter, hitung kecepatan konveyor (kunci: 6,0 m/menit).</p>
  <h4>Batas Cakupan</h4><p>Pengendalian motor PLC konveyor dibahas di bidang Kelistrikan/Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perencanaan waktu ke kecepatan gerak fisik. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Efek Pembelajaran dan Spesialisasi Operator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan membagi pekerjaan besar ke elemen kecil menaikkan kecepatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan output ketika waktu siklus tiap pengulangan menurun.</p>
  <h4>Poin bahasan</h4><p>Tugas berulang yang ringkas mempercepat kurva belajar operator dan menekan kesalahan pasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi belajar (%) = (T_awal - T_stabil) / T_awal x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam waktu rakit operator pada hari ke-1. (2) Rekam ulang setelah 100 siklus latihan. (3) Hitung persen penurunan waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator baru memasang rangkaian kabel dalam 90 detik pada unit pertama, lalu stabil di 54 detik pada unit ke-100 (turun 40%). Latihan: jika waktu awal 120 detik dan turun 35%, berapa waktu stabil per unit? (kunci: 78 detik).</p>
  <h4>Batas Cakupan</h4><p>Risiko kebosanan/cedera gerak berulang dirujuk ke rumpun K3 &amp; Ergonomi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan nilai tambah konsep lini perakitan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Assembly Line vs Sel Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecocokan lini lurus untuk volume tinggi terhadap sel U untuk variasi menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas volume dan variasi produk untuk memilih sistem aliran tepat.</p>
  <h4>Poin bahasan</h4><p>Lini perakitan unggul saat variasi model rendah dan volume tahunan tinggi; sel manufaktur unggul untuk multi-varian.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio variasi = jumlah varian aktif / jumlah operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung volume tahunan dan jumlah varian produk. (2) Jika volume tinggi dan urutan baku seragam, pilih Assembly Line. (3) Jika banyak varian, tinjau Buku 64 (Sel Manufaktur).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memproduksi 150.000 unit/tahun dengan 1 model utama (rasio variasi rendah) sehingga lini lurus 12 stasiun mencapai efisiensi 91%. Latihan: jika lini beroperasi 250 hari/tahun selama 2 shift untuk 150.000 unit, berapa target output per shift? (kunci: 300 unit/shift).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam sel manufaktur berada pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 63 langsung dengan Buku 64. Sumber: Groover (2022), Bab 15 &amp; 17.</p>
  </details>
  <details>
  <summary><h3>F. Peta Buku 63 terhadap Buku 05, 06, dan 64</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan buku agar pembaca tidak tumpang tindih materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan lini balancing terhadap takt time, layout stasiun, dan ergonomi.</p>
  <h4>Poin bahasan</h4><p>Buku 05 mengupas takt time; Buku 06 mengatur layout stasiun; Buku 63 fokus pada balancing; Buku 64 pada sel U.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan = (topik inti / total topik rangkaian) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Buku 05 untuk menghitung kebutuhan irama pelanggan. (2) Gunakan Buku 63 untuk membagi elemen ke stasiun. (3) Rujuk Buku 66-68 untuk analisis postur ergonomi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam proyek desain lini baru 20 tugas: 12 tugas adalah balancing dan precedence (60%, Buku 63), 4 tugas tata letak meja (20%, Buku 06), dan 4 tugas ergonomi (20%, K3). Latihan: bila 15 dari 25 aktivitas proyek berfokus pada balancing, berapa persen porsi Buku 63? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan manual material handling penuh (Buku 67).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka pembahasan elemen kerja di Bab 2. Sumber: Groover (2022), Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Elemen Kerja dan Pengukuran Waktu Baku</h2></summary>
<p><em>Catatan:</em> Memecah produk jadi ke dalam elemen kerja terkecil yang tidak dapat dibagi lagi serta menetapkan waktu baku.</p>
  <details>
  <summary><h3>A. Mendefinisikan Minimum Rational Work Element</h3></summary>
  <p><strong>Catatan:</strong> Memecah perakitan menjadi tugas atomik berdurasi detik agar mudah digeser antar-stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada satu elemen pun melebihi waktu siklus T_c.</p>
  <h4>Poin bahasan</h4><p>Jika satu elemen lebih lama dari T_c, lini mustahil memenuhi target tanpa membelah tugas atau memparalelkan stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat mutlak: max(T_ek) &lt;= T_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati urutan perakitan lengkap dengan stopwatch/video. (2) Pecah setiap gerakan bermakna (ambil, pasang, kencangkan). (3) Pastikan semua durasi berada di bawah T_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 elemen perakitan dengan total 180 detik, elemen terlama adalah 40 detik; maka batas bawah waktu siklus T_c = 40 detik (maks 90 unit/jam). Latihan: jika target lini menuntut T_c = 30 detik, elemen mana yang wajib dipecah jika durasinya 36 detik? (kunci: elemen 36 detik wajib dipecah atau diparalelkan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas studi waktu video rinci MTM-2 penuh.</p>
  <h4>Keterkaitan</h4><p>Input utama pembuatan precedence diagram Bab 3. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Waktu Normal dari Rating Faktor</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan waktu pengamatan mentah dengan kecepatan kerja operator (performance rating).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu normal yang adil bagi operator cepat maupun lambat.</p>
  <h4>Poin bahasan</h4><p>Rating 100% mewakili kecepatan standar normal; operator 110% bekerja 10% lebih cepat dari normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu Normal (WN) = Waktu_amatan x (Rating / 100).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil rata-rata dari minimal 5-10 pengamatan waktu. (2) Nilai faktor performa operator secara objektif. (3) Kalikan rata-rata dengan Rating/100.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen memasang baut tercatat rata-rata 18 detik oleh operator ber-rating 110%, sehingga WN = 18 x 1,10 = 19,8 detik. Latihan: bila waktu rata-rata 25 detik oleh operator lambat ber-rating 80%, hitung Waktu Normal (kunci: 20,0 detik).</p>
  <h4>Batas Cakupan</h4><p>Metode evaluasi rating subjektif dibahas dalam teknik tata cara kerja dasar.</p>
  <h4>Keterkaitan</h4><p>Menjamin angka T_ek tidak bias terhadap kecepatan satu orang. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Menambahkan Kelonggaran (Allowance) ke Waktu Baku</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu baku resmi dengan memasukkan kebutuhan pribadi, kelelahan, dan jeda tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan allowance tetap (pribadi/kelelahan) dari allowance variabel beban.</p>
  <h4>Poin bahasan</h4><p>Tidak ada manusia bekerja 100% tanpa minum, ke toilet, atau peregangan singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu Baku (WB) = WN x (1 + Allowance) atau WN / (1 - Allowance).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan persentase allowance standar pabrik (umumnya 10-15%). (2) Terapkan rumus WB = WN / (1 - Allowance). (3) Gunakan WB sebagai angka T_ek di tabel balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk WN = 20,0 detik dengan allowance 15% (0,15), WB = 20,0 / (1 - 0,15) = 23,53 detik. Latihan: hitung WB menggunakan rumus WN x (1 + 0,12) bila WN = 25 detik (kunci: 28,0 detik).</p>
  <h4>Batas Cakupan</h4><p>Analisis batas kelelahan fisik berat dirujuk ke rumpun K3 &amp; Ergonomi.</p>
  <h4>Keterkaitan</h4><p>Standar waktu input lini balancing yang realistis. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Total Work Content Time (T_wc)</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh waktu baku elemen untuk mengetahui kebutuhan total kerja per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan seluruh elemen perakitan dari awal hingga pengemasan.</p>
  <h4>Poin bahasan</h4><p>T_wc menjadi pembilang utama dalam rumus jumlah stasiun minimum dan efisiensi lini.</p>
  <h4>Definisi &amp; notasi</h4><p>T_wc = jumlah seluruh T_ek (untuk k = 1 hingga n_e).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun tabel seluruh elemen dari A sampai terakhir. (2) Pastikan tidak ada elemen inspeksi/handling kecil terlewat. (3) Jumlahkan seluruh kolom WB.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini dengan 8 elemen (0,5; 0,8; 0,4; 0,6; 0,9; 0,3; 0,7; 0,6 menit) memiliki T_wc = 4,8 menit/unit. Latihan: jika ditambah 1 elemen uji fungsi 0,7 menit, berapa T_wc baru? (kunci: 5,5 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan waktu transportasi forklift antar-gudang.</p>
  <h4>Keterkaitan</h4><p>Nilai inti untuk seluruh hitungan Bab 4 dan Bab 5. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Reposisi dan Waktu Transfer (T_r)</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan waktu perpindahan barang dari satu stasiun ke stasiun berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangkan waktu reposisi dari waktu siklus kotor untuk mendapat waktu kerja efektif T_s.</p>
  <h4>Poin bahasan</h4><p>Pada konveyor transfer, waktu gerak barang memotong jatah waktu kerja operator.</p>
  <h4>Definisi &amp; notasi</h4><p>T_s = T_c - T_r (waktu layanan tersedia per stasiun).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur waktu barang berpindah dan diposisikan di jig (T_r). (2) Kurangkan T_r dari T_c. (3) Gunakan T_s sebagai batas beban maksimum stasiun saat balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila T_c = 1,00 menit dan waktu reposisi T_r = 0,08 menit (4,8 detik), maka waktu kerja bersih T_s = 0,92 menit/stasiun (efisiensi reposisi 92%). Latihan: jika T_c = 1,50 menit dan T_r = 0,15 menit, hitung waktu efektif T_s (kunci: 1,35 menit).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi robot pemindah antar-stasiun berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Membuat balancing akurat di lantai produksi nyata. Sumber: Groover (2022), Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Precedence Diagram dan Aturan Ketergantungan</h2></summary>
<p><em>Catatan:</em> Memetakan urutan logis mana tugas yang harus selesai lebih dahulu sebelum tugas lain dimulai.</p>
  <details>
  <summary><h3>A. Membaca dan Menggambar Simpul serta Panah</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan hubungan pendahulu langsung (immediate predecessor) tanpa putaran balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram dari kiri ke kanan dengan kode huruf/angka dan durasi di tiap simpul.</p>
  <h4>Poin bahasan</h4><p>Anda tidak bisa mengencangkan mur sebelum baut dipasang; panah mengunci urutan fisik tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Node = elemen kerja + durasi; Panah = arah ketergantungan wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar semua elemen yang tidak punya pendahulu di kolom kiri. (2) Hubungkan elemen berikutnya dengan panah lurus ke kanan. (3) Pastikan tidak ada panah membentuk siklus (loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 9 elemen perakitan, 2 elemen tanpa pendahulu (A, B) ditaruh di kolom 1; 3 elemen bergantung pada A/B (C, D, E) di kolom 2; dan 4 elemen akhir (F-I) di kolom 3-4. Latihan: bila elemen E membutuhkan C dan D selesai, berapa jumlah panah masuk ke simpul E? (kunci: 2 panah).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari jaringan CPM proyek TA (Buku 28 RCM) yang hanya dikerjakan sekali.</p>
  <h4>Keterkaitan</h4><p>Peta wajib sebelum menjalankan algoritma balancing Bab 4. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Kesalahan Ketergantungan Palsu</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan aturan fisik wajib dari sekadar kebiasaan lama operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuka ruang optimasi balancing dengan menghapus panah yang sebenarnya tidak mutlak.</p>
  <h4>Poin bahasan</h4><p>Semakin sedikit panah palsu, semakin bebas elemen digeser sehingga efisiensi lini meningkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan kendala = (panah dihapus / total panah awal) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tanyakan pada tiap panah: apakah secara fisik mustahil dibalik urutannya? (2) Jika hanya kebiasaan, hapus panah tersebut. (3) Perbarui precedence diagram.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus 2 panah kebiasaan dari total 10 panah (turun 20%) memungkinkan elemen 0,3 menit digeser ke stasiun kosong sehingga menurunkan jumlah stasiun dari 5 menjadi 4 (-20% tenaga kerja). Latihan: jika 1 operator hemat Rp 5 jt/bulan, berapa penghematan tahunan dari 1 stasiun yang dipangkas? (kunci: Rp 60 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengorbankan keselamatan atau kualitas demi menghapus panah.</p>
  <h4>Keterkaitan</h4><p>Trik praktis meningkatkan efisiensi lini tanpa beli alat baru. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah Pengikut (Followers) Tiap Elemen</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi elemen jalur utama yang menghalangi banyak tugas lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peringkat elemen berdasarkan jumlah pengikut langsung maupun tidak langsung.</p>
  <h4>Poin bahasan</h4><p>Elemen dengan pengikut terbanyak harus diprioritaskan agar tidak menahan stasiun hilir.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot posisi (PW) = durasi elemen sendiri + jumlah durasi semua pengikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Telusuri seluruh jalur panah ke kanan dari suatu elemen. (2) Jumlahkan durasi elemen itu ditambah seluruh pengikutnya. (3) Urutkan dari PW terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen A (durasi 0,5 menit) diikuti oleh C (0,4), D (0,6), dan E (0,3) sehingga PW_A = 0,5 + 0,4 + 0,6 + 0,3 = 1,8 menit. Latihan: bila elemen B (0,7 menit) hanya diikuti E (0,3 menit), hitung PW_B (kunci: 1,0 menit).</p>
  <h4>Batas Cakupan</h4><p>Dipakai langsung dalam metode Ranked Positional Weight (Bab 4C).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data numerik untuk metode balancing. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Batasan Khusus (Zoning Constraints)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan aturan apakah dua elemen boleh atau dilarang berada di stasiun yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan tugas kotor/bersih, kiri/kanan kendaraan, atau peralatan mahal bersama.</p>
  <h4>Poin bahasan</h4><p>Walaupun waktu cukup, tugas pengecatan basah tidak boleh disatukan di stasiun pemasangan stiker kertas.</p>
  <h4>Definisi &amp; notasi</h4><p>Positive zoning (wajib bersama); Negative zoning (wajib terpisah).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai elemen yang memakai mesin mahal (usahakan gabung). (2) Tandai elemen yang saling bertolak belakang (pisah stasiun). (3) Verifikasi tetap mematuhi panah precedence.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua elemen pemasangan baut roda sisi kiri mobil (masing-masing 0,4 menit) diberi positive zoning agar memakai 1 impact wrench bersama di stasiun sama (total 0,8 menit, hemat 1 alat Rp 15 jt). Latihan: bila 4 baut di sisi kanan juga digabung, berapa total alat yang bisa dihemat dibanding 4 stasiun terpisah? (kunci: 3 alat).</p>
  <h4>Batas Cakupan</h4><p>Tata letak fisik ruang mesin dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjaga hasil balancing tetap praktis dijalankan di lantai pabrik. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Membagi Tugas Besar yang Menjadi Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Teknik memecah atau menggandakan stasiun ketika satu elemen mendekati T_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pemisahan elemen vs paralelisasi dua operator pada satu stasiun.</p>
  <h4>Poin bahasan</h4><p>Dua stasiun paralel dengan durasi 2 x T_c menghasilkan output efektif setara 1 stasiun berdurasi T_c.</p>
  <h4>Definisi &amp; notasi</h4><p>T_efektif_paralel = T_elemen / jumlah_stasiun_paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi elemen yang melebihi T_c. (2) Cek apakah bisa dibagi menjadi dua sub-elemen. (3) Jika tidak bisa dibagi, pasang 2 operator paralel bergantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen pengelasan 1,8 menit melebihi T_c = 1,0 menit; memasang 2 bilik las paralel menghasilkan waktu efektif rata-rata 1,8 / 2 = 0,9 menit/unit (lulus batas 1,0 menit). Latihan: jika waktu uji bocor 2,4 menit dan target T_c = 0,9 menit, berapa minimum bilik uji paralel dibutuhkan? (kunci: ceil(2,4 / 0,9) = 3 bilik).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan antrean stokastik dibahas di teori antrean lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan solusi pemecah hambatan utama. Sumber: Groover (2022), Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Metode Line Balancing</h2></summary>
<p><em>Catatan:</em> Menguasai tiga algoritma klasik pembagian elemen kerja ke stasiun secara adil dan efisien.</p>
  <details>
  <summary><h3>A. Largest Candidate Rule (LCR)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan elemen berdurasi terbesar yang layak ke dalam stasiun saat ini terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan pengelompokan stasiun secara cepat dan mudah dihitung tangan.</p>
  <h4>Poin bahasan</h4><p>LCR bekerja dari durasi terbesar ke terkecil sambil mematuhi aturan pendahulu dan sisa waktu T_c.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa waktu stasiun = T_c - jumlah T_ek di stasiun tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan semua elemen dari durasi terbesar ke terkecil. (2) Ambil elemen pertama yang pendahulunya selesai dan muat dalam sisa waktu. (3) Buka stasiun baru bila tidak ada lagi elemen yang muat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_c = 1,0 menit dan urutan elemen layak A(0,6), B(0,5), C(0,4), D(0,3): Stasiun 1 mengambil A(0,6) + C(0,4) = 1,0 (idle 0); Stasiun 2 mengambil B(0,5) + D(0,3) = 0,8 (idle 0,2). Latihan: bila total T_wc = 3,6 menit pada 4 stasiun (T_c = 1,0), hitung total waktu idle (kunci: 4,0 - 3,6 = 0,4 menit).</p>
  <h4>Batas Cakupan</h4><p>Tidak selalu menghasilkan solusi paling optimal secara global, tetapi sangat praktis.</p>
  <h4>Keterkaitan</h4><p>Metode wajib paling mudah dipelajari pertama kali. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Metode Kilbridge and Wester</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan elemen per kolom precedence diagram sebelum memasukkannya ke stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengutamakan elemen paling kiri (kolom awal) dengan durasi terbesar.</p>
  <h4>Poin bahasan</h4><p>Pendekatan kolom mempermudah pemindahan elemen secara visual pada diagram besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa kapasitas stasiun = T_c - beban akumulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat kolom I, II, III berdasarkan kedalaman precedence. (2) Hitung jumlah durasi tiap kolom. (3) Pilih elemen dari kolom terkiri yang muat dalam sisa T_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolom I berisi A(0,5) dan B(0,4) dengan total 0,9 menit; pada T_c = 1,0 menit keduanya masuk Stasiun 1 (idle 0,1 menit), menyisakan Kolom II untuk Stasiun 2. Latihan: jika Kolom I berjumlah 1,4 menit dan T_c = 1,0 menit, berapa persen waktu Kolom I yang meluap ke stasiun berikut? (kunci: 0,4 / 1,4 = 28,6%).</p>
  <h4>Batas Cakupan</h4><p>Biasanya dilakukan manual pada papan tulis atau spreadsheet.</p>
  <h4>Keterkaitan</h4><p>Alternatif visual terbaik dari LCR. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Ranked Positional Weight (RPW / Helgeson-Birnie)</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan elemen berdasarkan total bobot dirinya ditambah seluruh pengikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penumpukan elemen kritis di akhir lini.</p>
  <h4>Poin bahasan</h4><p>Elemen yang menahan banyak pengikut otomatis masuk stasiun awal meski durasinya kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>RPW_i = T_i + jumlah T_semua_pengikut.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung nilai RPW semua elemen dari precedence diagram. (2) Urutkan dari RPW terbesar ke terkecil. (3) Masukkan ke stasiun pertama yang muat dan memenuhi pendahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen A(0,2 menit) punya 4 pengikut berjumlah 1,5 menit (RPW = 1,7); elemen B(0,5 menit) tanpa pengikut (RPW = 0,5). RPW menempatkan A lebih dulu sehingga membuka jalan bagi 4 elemen lain. Latihan: bila C(0,4 menit) diikuti D(0,3) dan E(0,5), hitung RPW_C (kunci: 1,2 menit).</p>
  <h4>Batas Cakupan</h4><p>Software balancing modern memakai variasi optimasi serupa.</p>
  <h4>Keterkaitan</h4><p>Metode paling efektif di antara ketiga heuristik klasik. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan Hasil LCR, Kilbridge-Wester, dan RPW</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketiga metode pada satu kasus sama dan memilih yang menghasilkan stasiun paling sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keseimbangan beban antar-stasiun (balance delay terendah).</p>
  <h4>Poin bahasan</h4><p>Sering kali dua metode memberi jumlah stasiun sama tetapi variasi beban antar-operator berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan terbaik = jumlah stasiun minimum, lalu varians beban terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan minimal 2 metode heuristik pada kasus yang sama. (2) Bandingkan jumlah stasiun n dan efisiensi lini E_b. (3) Pilih susunan yang paling adil bagi operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus T_wc = 4,0 menit dan T_c = 1,0 menit, LCR menghasilkan 5 stasiun (efisiensi 80%), sedangkan RPW menghasilkan 4 stasiun (efisiensi 100%, hemat 1 operator). Latihan: hitung selisih efisiensi lini kedua metode tersebut (kunci: 20 poin persen).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi integer programming komputer.</p>
  <h4>Keterkaitan</h4><p>Membiasakan insinyur tidak puas pada satu percobaan pertama. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi Re-Balancing Saat Permintaan Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jumlah stasiun dan operator saat volume produksi naik atau turun musiman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat dua hingga tiga skenario balancing (rendah, normal, puncak).</p>
  <h4>Poin bahasan</h4><p>Lini fleksibel menyiapkan peta tugas untuk 4, 5, dan 6 operator agar bisa berpindah dalam hitungan jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_stasiun = n_puncak - n_rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung T_c untuk skenario permintaan rendah, normal, dan puncak. (2) Lakukan balancing untuk tiap skenario. (3) Latih operator lintas-stasiun (cross-training).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik dengan T_wc = 6,0 menit memakai 6 operator saat normal (T_c = 1,0 menit, 60 unit/jam) dan 4 operator saat sepi (T_c = 1,5 menit, 40 unit/jam) sambil menjaga efisiensi tetap &gt; 90%. Latihan: bila permintaan puncak menuntut 75 unit/jam (T_c = 0,8 menit), berapa minimum teoritis operator? (kunci: ceil(6,0 / 0,8) = 8 operator).</p>
  <h4>Batas Cakupan</h4><p>Strategi agregat kapasitas tahunan dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan kesiapan operasional dinamis. Sumber: Groover (2022), Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Menghitung Jumlah Stasiun, Efisiensi, dan Idle Time</h2></summary>
<p><em>Catatan:</em> Mengukur kualitas matematis hasil balancing menggunakan indikator baku teknik industri.</p>
  <details>
  <summary><h3>A. Jumlah Stasiun Kerja Teoritis Minimum (N_min)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah mutlak jumlah operator yang dibutuhkan secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membulatkan ke atas (ceiling) hasil bagi total waktu kerja terhadap waktu siklus.</p>
  <h4>Poin bahasan</h4><p>Anda tidak dapat menempatkan 0,4 orang operator sehingga nilai pecahan wajib dibulatkan ke atas.</p>
  <h4>Definisi &amp; notasi</h4><p>N_min = ceil(T_wc / T_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan seluruh waktu elemen T_wc. (2) Bagi dengan waktu siklus T_c. (3) Bulatkan selalu ke bilangan bulat lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_wc = 4,8 menit dan T_c = 1,0 menit, maka T_wc / T_c = 4,8 sehingga N_min = 5 stasiun. Latihan: bila T_wc = 7,2 menit dan T_c = 1,5 menit, hitung N_min (kunci: 7,2 / 1,5 = 4,8 -> 5 stasiun).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk operator cadangan (relief/floater operator).</p>
  <h4>Keterkaitan</h4><p>Tolok ukur pertama seberapa baik hasil balancing Anda. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Lini (Line Efficiency)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur persentase waktu produktif terpakai dibandingkan kapasitas total seluruh stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung E_b dari perbandingan T_wc terhadap (N_aktual x T_c_aktual).</p>
  <h4>Poin bahasan</h4><p>Efisiensi lini tinggi berarti sedikit waktu terbuang menunggu produk lewat.</p>
  <h4>Definisi &amp; notasi</h4><p>E_b = (T_wc / (N_aktual x T_c_aktual)) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan T_c_aktual (beban stasiun terlama, bukan sekadar T_c target). (2) Kalikan dengan jumlah stasiun aktual N. (3) Bagi T_wc dengan hasil kali tersebut lalu kali 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_wc = 4,8 menit, N = 5 stasiun, dan stasiun terlama = 1,0 menit, maka E_b = (4,8 / 5,0) x 100% = 96,0%. Latihan: jika N = 6 stasiun, T_c_aktual = 0,9 menit, dan T_wc = 4,8 menit, hitung E_b (kunci: 4,8 / 5,4 = 88,9%).</p>
  <h4>Batas Cakupan</h4><p>Target industri umumnya berada di kisaran 85-95%.</p>
  <h4>Keterkaitan</h4><p>KPI utama insinyur perakitan. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Balance Delay (Kerugian Keseimbangan)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur persentase waktu menganggur yang hilang akibat ketidakmerataan beban kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total waktu idle per unit dan persentase balance delay D.</p>
  <h4>Poin bahasan</h4><p>Balance delay adalah komplemen dari efisiensi lini (D = 100% - E_b).</p>
  <h4>Definisi &amp; notasi</h4><p>Idle_total = (N x T_c_aktual) - T_wc; D = 100% - E_b.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total kapasitas waktu N x T_c_aktual. (2) Kurangkan T_wc untuk mendapat Idle_total (menit/unit). (3) Bagi dengan kapasitas total lalu kali 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 5 stasiun, T_c_aktual = 1,0 menit, dan T_wc = 4,3 menit: Idle_total = 5,0 - 4,3 = 0,7 menit/unit dan Balance Delay D = 14,0%. Latihan: bila E_b = 92,5%, berapa nilai Balance Delay dan idle total pada kapasitas 4,0 menit? (kunci: D = 7,5%; idle = 0,30 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Idle akibat kekurangan pasokan material (starvation) dihitung terpisah.</p>
  <h4>Keterkaitan</h4><p>Mengkuantifikasi langsung nilai pemborosan akibat balancing buruk. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Smoothness Index (SI) untuk Keadilan Beban Kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengukur simpangan beban tiap stasiun terhadap stasiun terlama (bottleneck).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai SI; makin mendekati nol makin merata beban semua operator.</p>
  <h4>Poin bahasan</h4><p>Dua lini bisa sama-sama punya efisiensi 90%, tetapi satu lini membuat 1 operator kelelahan sementara yang lain santai.</p>
  <h4>Definisi &amp; notasi</h4><p>SI = akar(jumlah (T_st_max - T_st_i)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari beban stasiun maksimum T_st_max. (2) Kurangkan beban tiap stasiun lain dari T_st_max lalu kuadratkan. (3) Jumlahkan semua kuadrat lalu tarik akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini dengan beban stasiun [1,0; 0,9; 0,9; 0,8] memiliki selisih [0; 0,1; 0,1; 0,2], sehingga SI = akar(0 + 0,01 + 0,01 + 0,04) = 0,245 menit. Latihan: hitung SI bila beban stasiun adalah [1,0; 1,0; 0,7; 0,9] (kunci: akar(0,09 + 0,01) = 0,316 menit).</p>
  <h4>Batas Cakupan</h4><p>Digunakan untuk mencegah keluhan ketidakadilan di lantai produksi.</p>
  <h4>Keterkaitan</h4><p>Pelengkap mutlak metrik efisiensi lini. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitas Riil vs Bottleneck Shift</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak nyata bila 1 stasiun meleset 10% lebih lambat dari rencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kecepatan seluruh lini selalu ditentukan oleh stasiun paling lambat.</p>
  <h4>Poin bahasan</h4><p>Menambah kecepatan 4 stasiun lain tidak menaikkan output jika stasiun bottleneck tidak diperbaiki.</p>
  <h4>Definisi &amp; notasi</h4><p>Output_aktual = Waktu_efektif / T_st_bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari stasiun dengan beban aktual tertinggi (termasuk variasi). (2) Gunakan nilai itu sebagai T_c efektif. (3) Hitung ulang output per shift dan kehilangan produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rencana T_c = 1,0 menit (450 unit/shift) namun Stasiun 3 memakan 1,2 menit, output anjlok menjadi 450 / 1,2 = 375 unit/shift (hilang 75 unit = -16,7%). Latihan: bila waktu efektif 480 menit dan stasiun terlama 1,6 menit, berapa output maksimum shift tersebut? (kunci: 300 unit).</p>
  <h4>Batas Cakupan</h4><p>Teori hambatan (Theory of Constraints) penuh dibahas di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan hukum besi aliran lini. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Contoh Numerik: Lini Perakitan Otomotif</h2></summary>
<p><em>Catatan:</em> Menerapkan seluruh rumus Bab 1-5 pada satu kasus nyata perakitan sub-modul pintu dan dashboard.</p>
  <details>
  <summary><h3>A. Kasus Perakitan Modul Pintu Mobil (12 Elemen)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel elemen kerja, waktu baku, dan pendahulu dari perakitan pintu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung T_wc total dan N_min untuk target 40 unit/jam.</p>
  <h4>Poin bahasan</h4><p>Sub-modul otomotif terdiri dari pemasangan kabel, motor kaca, speaker, engsel, dan panel trim.</p>
  <h4>Definisi &amp; notasi</h4><p>Target Q = 40 unit/jam -> T_c = 60 / 40 = 1,50 menit/unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar ke-12 elemen kerja beserta durasi menit. (2) Jumlahkan T_wc = 6,60 menit. (3) Hitung N_min = ceil(6,60 / 1,50) = 5 stasiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_wc = 6,60 menit dan target T_c = 1,50 menit, batas efisiensi teoritis terbaik untuk 5 stasiun adalah 6,60 / (5 x 1,50) = 88,0%. Latihan: bila target dinaikkan menjadi 50 unit/jam (T_c = 1,20 menit), berapa N_min baru? (kunci: ceil(6,60 / 1,20) = 6 stasiun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perakitan bodi las otomatis (robotik).</p>
  <h4>Keterkaitan</h4><p>Studi kasus otomotif sesuai cakupan inti buku. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Balancing dengan Largest Candidate Rule</h3></summary>
  <p><strong>Catatan:</strong> Membagi ke-12 elemen modul pintu ke dalam 5 stasiun kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tiap stasiun tidak melebihi T_c = 1,50 menit dan mematuhi urutan.</p>
  <h4>Poin bahasan</h4><p>Penerapan langsung prosedur Bab 4A dengan perhitungan waktu sisa per langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban stasiun: S1=1,45; S2=1,40; S3=1,35; S4=1,25; S5=1,15 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan elemen terbesar layak hingga sisa &lt; elemen terkecil tersisa. (2) Ulangi hingga semua 12 elemen habis. (3) Cek jumlah beban seluruh stasiun = 6,60 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_c_aktual = 1,45 menit (stasiun S1), E_b = 6,60 / (5 x 1,45) = 91,0% dan Balance Delay = 9,0% (output aktual 60/1,45 = 41,4 unit/jam). Latihan: hitung total idle time per unit terhadap T_c_aktual 1,45 menit (kunci: 7,25 - 6,60 = 0,65 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Waktu perpindahan konveyor dianggap sudah masuk T_c.</p>
  <h4>Keterkaitan</h4><p>Contoh terhitung lengkap yang bisa langsung direplikasi pembaca. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Smoothness Index dan Beban Operator</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah selisih antara stasiun tersibuk dan paling santai masih wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggeser 1 elemen kecil dari S1 ke S5 untuk menurunkan Smoothness Index.</p>
  <h4>Poin bahasan</h4><p>Perbedaan S1 (1,45) vs S5 (1,15) sebesar 0,30 menit (20% lebih ringan) dapat memicu keluhan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>SI = akar(jumlah (1,45 - T_i)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung selisih tiap stasiun terhadap S1 (1,45). (2) Kuadratkan dan jumlahkan: 0 + 0,0025 + 0,01 + 0,04 + 0,09 = 0,1425. (3) Tarik akar -> SI = 0,377 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 elemen 0,15 menit digeser dari S1 ke S5 (beban menjadi 1,30; 1,40; 1,35; 1,25; 1,30), bottleneck baru turun ke 1,40 menit dan output naik ke 42,9 unit/jam (+3,6%). Latihan: hitung SI baru pada susunan tersebut (kunci: akar(0,01 + 0 + 0,0025 + 0,0225 + 0,01) = 0,212 menit, jauh lebih adil).</p>
  <h4>Batas Cakupan</h4><p>Aspek ergonomi postur tangan dirujuk ke rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Membuktikan nilai perbaikan iteratif pada balancing. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Menambahkan Stasiun Uji Akhir (EOL Testing)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan pemeriksaan fungsi elektrik kaca dan speaker di akhir lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh tambahan tugas uji 0,80 menit terhadap total stasiun.</p>
  <h4>Poin bahasan</h4><p>Inspeksi akhir memastikan cacat tidak lolos ke perakitan mobil utama.</p>
  <h4>Definisi &amp; notasi</h4><p>T_wc_baru = 6,60 + 0,80 = 7,40 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tambahkan elemen uji fungsi sebagai simpul terakhir diagram. (2) Cek apakah masih muat di Stasiun 5 atau butuh stasiun khusus ke-6. (3) Hitung ulang N_min dan E_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_wc = 7,40 menit dan T_c = 1,50 menit, N_min tetap ceil(4,93) = 5 stasiun, dan efisiensi teoritis melonjak menjadi 7,40 / 7,50 = 98,7%. Latihan: jika waktu uji ternyata 1,20 menit (T_wc = 7,80), berapa N_min baru? (kunci: ceil(7,80 / 1,50) = 6 stasiun).</p>
  <h4>Batas Cakupan</h4><p>Prosedur kelistrikan alat uji dibahas di bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan mutu langsung di dalam lini perakitan. Sumber: Groover (2022), Bab 20.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Biaya Tenaga Kerja Langsung per Unit</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan hasil balancing ke rupiah biaya produksi tiap unit modul pintu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya tenaga kerja sebelum dan sesudah optimasi balancing.</p>
  <h4>Poin bahasan</h4><p>Setiap peningkatan efisiensi lini langsung menurunkan biaya buruh per unit produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya_tenaga_per_unit = (N_operator x Upah_per_jam) / Output_per_jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalikan jumlah operator dengan upah per jam. (2) Bagi dengan output per jam lini. (3) Hitung selisih terhadap kondisi sebelum balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 5 operator @Rp 40.000/jam (Rp 200.000/jam) dan output 40 unit/jam, biaya buruh = Rp 5.000/unit. Jika sebelumnya 6 operator untuk 40 unit/jam (Rp 6.000/unit), penghematan = Rp 1.000/unit (Rp 100 jt untuk 100.000 unit/tahun). Latihan: berapa biaya buruh/unit bila 5 operator mencapai 42,9 unit/jam? (kunci: Rp 4.662/unit).</p>
  <h4>Batas Cakupan</h4><p>Biaya overhead pabrik tidak dimasukkan pada rumus tenaga langsung.</p>
  <h4>Keterkaitan</h4><p>Bukti finansial langsung proyek line balancing. Sumber: Groover (2022), Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penugasan Operator dan Kerja Standar</h2></summary>
<p><em>Catatan:</em> Mengatur manusia di dalam stasiun agar kualitas, kecepatan, dan keselamatan sejalan.</p>
  <details>
  <summary><h3>A. Lembar Kerja Standar (Standard Work Combination Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan waktu kerja manual, jalan kaki, dan waktu mesin dalam satu garis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari operator menganggur menunggu mesin kencang baut selesai.</p>
  <h4>Poin bahasan</h4><p>Kombinasi tepat memisahkan waktu kerja otomatis dari waktu kerja tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi operator = (T_manual + T_jalan) / T_c x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat durasi ambil, pasang, jalan, dan siklus mesin otomatis. (2) Gambarkan pada grafik batang horizontal dibanding garis T_c. (3) Geser elemen manual masuk ke sela waktu tunggu mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila T_manual = 0,70 menit, T_jalan = 0,10 menit, dan T_c = 1,00 menit, utilisasi operator = 80% dan sisa 0,20 menit dapat diisi inspeksi visual. Latihan: jika T_manual 1,2 menit dan T_jalan 0,15 menit pada T_c = 1,5 menit, berapa persen utilisasi operator? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lean Kaizen penuh (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Standar instruksi lantai produksi modern. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>B. Operator Pengganti (Relief / Floater Operator)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin lini tetap berjalan mulus saat ada operator izin singkat atau absen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah floater ideal berdasarkan rasio absensi dan ukuran lini.</p>
  <h4>Poin bahasan</h4><p>Tanpa floater, satu orang ke toilet selama 5 menit menghentikan seluruh 10 stasiun (hilang 50 menit kerja).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio floater tipikal: 1 floater untuk setiap 6-10 stasiun.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tingkat absensi rata-rata dan kebutuhan jeda darurat. (2) Tugaskan operator paling terampil (multi-skill) sebagai floater. (3) Latih floater menguasai 100% stasiun lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu floater di lini 10 stasiun (biaya Rp 40 rb/jam) mencegah kerugian stop lini akibat izin singkat 20 menit/shift (hemat 200 menit orang = Rp 133 rb/shift). Latihan: jika lini memiliki 24 stasiun dan rasio 1 floater per 8 stasiun, berapa floater yang dibutuhkan? (kunci: 3 floater).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penggajian/lembur HRD.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas irama harian. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Matriks Keterampilan (Skill Matrix) Lintas-Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Memetakan siapa saja operator yang mampu menggantikan stasiun lain saat darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase kerentanan lini dari posisi yang hanya dikuasai 1 orang.</p>
  <h4>Poin bahasan</h4><p>Stasiun yang hanya bisa dikerjakan 1 operator adalah risiko berhenti total saat orang tersebut sakit.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan cadangan = (stasiun ber-operator &gt;= 2 / total stasiun) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat tabel baris operator vs kolom stasiun dengan skor level 1-4. (2) Sorot kolom yang hanya punya 1 orang level 3-4. (3) Jadwalkan pelatihan silang mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 stasiun, 7 sudah memiliki minimal 2 operator mahir (70%) dan 3 stasiun masih bergantung pada 1 orang (30% risiko henti). Latihan: jika 2 stasiun kritis selesai dilatih silang bulan ini, berapa persen cakupan cadangan baru? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan kompetensi HR umum berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Alat manajemen visual supervisor lini. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>D. Catatan Ergonomi Sekilas pada Desain Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Memastikan jangkauan tangan, tinggi meja, dan beban angkat tidak membuat cepat lelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pemborosan waktu akibat gerakan membungkuk atau menjangkau terlalu jauh.</p>
  <h4>Poin bahasan</h4><p>Tata letak buruk memperpanjang waktu elemen 10-20% dan meningkatkan risiko cedera punggung.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas jangkauan nyaman horizontal: 350-450 mm dari tepi meja.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempatkan part paling sering dipakai di zona jangkauan primer. (2) Atur tinggi meja kerja sesuai tinggi siku operator. (3) Gunakan alat bantu balans untuk obeng berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan kotak baut dari jarak 700 mm ke 300 mm memangkas waktu ambil 0,8 detik per baut; untuk 10 baut/unit x 300 unit/shift hemat 2.400 detik (40 menit/shift). Latihan: bila perbaikan tinggi meja mengurangi waktu lelah 3 detik/unit untuk 400 unit/shift, berapa menit dihemat? (kunci: 20 menit).</p>
  <h4>Batas Cakupan</h4><p>Analisis ergonomi postur dan manual material handling penuh dibahas pada Buku 66-68 (K3 dan Ergonomi Industri).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 63 ke rumpun K3 dengan jelas. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Papan Andon dan Aturan Berhenti Lini (Jidoka)</h3></summary>
  <p><strong>Catatan:</strong> Memberi hak operator menarik tali pemberhenti saat menemukan cacat agar tidak menumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kecepatan respons team leader ketika alarm kuning/merah menyala.</p>
  <h4>Poin bahasan</h4><p>Membiarkan cacat mengalir ke stasiun berikut melipatgandakan biaya perbaikan ulang hingga 10x.</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR Andon = rata-rata waktu dari alarm nyala hingga masalah selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sediakan tombol/tali Andon di tiap stasiun. (2) Kuning = butuh bantuan tanpa stop; Merah = stop segera. (3) Catat penyebab utama di papan masalah untuk perbaikan permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Mendeteksi baut kurang torsi di Stasiun 3 (waktu koreksi 2 menit) mencegah pembongkaran ulang panel penuh di akhir lini (40 menit, hemat 95% waktu rework). Latihan: bila rata-rata ada 4 insiden kuning per shift dengan waktu respons 3 menit, berapa menit waktu dukungan team leader per shift? (kunci: 12 menit).</p>
  <h4>Batas Cakupan</h4><p>Integrasi lampu Andon ke PLC dibahas pada bidang Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan budaya mutu di sumber. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Mixed-Model Assembly Line (Multi-Varian)</h2></summary>
<p><em>Catatan:</em> Menjalankan dua atau lebih varian produk berbeda di satu lini tanpa berhenti lama untuk ganti model.</p>
  <details>
  <summary><h3>A. Mengapa Produksi Batch Besar Meningkatkan Stok</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan produksi bergantian model A-B-C setiap siklus vs batch mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan stok barang jadi ketika ukuran batch diperkecil.</p>
  <h4>Poin bahasan</h4><p>Mixed-model meratakan beban kerja komponen dan mendekatkan produksi ke pola pesanan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata stok siklus = Ukuran_batch / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan waktu ganti model (changeover) terhadap keuntungan stok rendah. (2) Susun urutan berulang seperti A-B-A-C. (3) Sediakan part semua varian di rak sisi lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas batch Model A dari 400 unit (stok siklus rata-rata 200 unit) menjadi 40 unit (stok 20 unit) mengurangi modal tertahan gudang sebesar 90%. Latihan: bila biaya modal 1 unit Rp 500 rb, berapa nilai modal kerja yang bebas dari pengurangan stok 180 unit? (kunci: Rp 90 jt).</p>
  <h4>Batas Cakupan</h4><p>Manajemen persediaan EOQ penuh dibahas pada Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Assembly Line tradisional ke lini fleksibel modern. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Rata-Rata Tertimbang Beban Kerja (Weighted T_wc)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan waktu elemen dari beberapa varian sesuai proporsi permintaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan waktu siklus rata-rata untuk melakukan balancing mixed-model.</p>
  <h4>Poin bahasan</h4><p>Model mewah dengan fitur tambahan biasanya butuh waktu rakit lebih lama dari model standar.</p>
  <h4>Definisi &amp; notasi</h4><p>T_wc_avg = jumlah (p_i x T_wc_i) dengan p_i adalah proporsi permintaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan porsi penjualan tiap model (mis. 60% Standar, 40% Premium). (2) Hitung T_wc masing-masing model. (3) Kalikan dan jumlahkan untuk mendapat beban rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Model Standar (60%, T_wc = 5,0 menit) dan Premium (40%, T_wc = 6,5 menit) menghasilkan T_wc_avg = 0,6(5,0) + 0,4(6,5) = 5,60 menit/unit. Latihan: hitung T_wc_avg bila porsi berubah menjadi 50% Standar dan 50% Premium (kunci: 5,75 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan MRP komponen pemasok (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Basis hitungan utama mixed-model line. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Urutan Produk (Sequencing) untuk Menghindari Penumpukan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah dua unit model berat masuk berurutan di satu stasiun bottleneck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pola selang-seling seperti P-S-S-P dibanding P-P-P-S-S-S.</p>
  <h4>Poin bahasan</h4><p>Jika 3 model Premium berurutan masuk stasiun, operator akan tertinggal jauh dari garis irama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola seimbang = rasio model dibagi rata dalam siklus pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari perbandingan bilangan bulat terkecil antar-varian (mis. 3:2 -> siklus 5 unit). (2) Susun agar model terberat tidak saling berdampingan. (3) Ulangi pola sepanjang shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rasio 2 Premium : 3 Standar, urutan S-P-S-P-S menjaga selisih beban sesaat selalu &lt;= 10% dari T_c dibanding urutan P-P-S-S-S yang memicu keterlambatan kumulatif. Latihan: berapa panjang siklus pengulangan terkecil untuk rasio 4 Model A : 6 Model B : 2 Model C? (kunci: 6 unit dengan rasio 2:3:1).</p>
  <h4>Batas Cakupan</h4><p>Algoritma heijunka matematis lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjaga irama lini tetap tenang meski banyak varian. Sumber: Groover (2022), Bab 17 &amp; 26.</p>
  </details>
  <details>
  <summary><h3>D. Kitting dan Line-Side Supermarket untuk Multi-Varian</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi salah pasang komponen antar-model dengan penyediaan kit per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan waktu jalan operator ketika part diantarkan water spider.</p>
  <h4>Poin bahasan</h4><p>Rak yang terlalu penuh 20 varian part memperlebar area jalan dan rawan salah ambil.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu jalan dihemat = delta_jarak / kecepatan_jalan (1,2 m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempatkan komponen bervolume besar di rak alir gravitasi depan operator. (2) Kirim komponen khusus varian dalam satu baki kit terlabel. (3) Gunakan sensor cahaya (pick-to-light) bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Baki kit memangkas kesalahan salah pasang varian dari 12 kasus/bulan menjadi 1 kasus/bulan (-91,7%) dan menghemat waktu jalan 6 detik/unit (30 menit/shift untuk 300 unit). Latihan: bila 1 kesalahan pasang rugi Rp 150 rb, berapa penghematan biaya mutu per bulan? (kunci: 11 x Rp 150 rb = Rp 1,65 jt/bulan).</p>
  <h4>Batas Cakupan</h4><p>Sistem transportasi otomatis AGV dibahas pada rumpun Penanganan Material.</p>
  <h4>Keterkaitan</h4><p>Integrasi logistik mikro di sisi lini perakitan. Sumber: Groover (2022), Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kinerja Mixed-Model Harian</h3></summary>
  <p><strong>Catatan:</strong> Memantau output aktual terhadap rencana campuran model (mix attainment).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persen pemenuhan urutan tanpa lonjakan lembur.</p>
  <h4>Poin bahasan</h4><p>Lini bisa mencetak 100% total unit tetapi gagal memenuhi varian yang diminta pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mix Attainment = (unit sesuai jadwal varian / total rencana) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat realisasi per model tiap 2 jam. (2) Tandai bila stok model prioritas menipis. (3) Hitung skor gabungan di akhir shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target shift adalah 100 Standar + 50 Premium dan aktualnya 100 Standar + 45 Premium, maka Mix Attainment = 145/150 = 96,7%. Latihan: bila target 120 A + 80 B dan aktual 110 A + 74 B, hitung persen pencapaian (kunci: 184/200 = 92%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>KPI pengendalian lini multi-varian. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Umpan Balik, Buffer, dan Masalah Aliran</h2></summary>
<p><em>Catatan:</em> Mengatasi gangguan acak, kerusakan alat kecil, dan variasi kecepatan manusia di dalam lini.</p>
  <details>
  <summary><h3>A. Efek Starvation dan Blocking di Lini</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana satu stasiun berhenti mengosongkan hilir (starvation) dan menyumbat hulu (blocking).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hilangnya output kumulatif akibat micro-stop berulang.</p>
  <h4>Poin bahasan</h4><p>Pada lini tanpa buffer, setiap berhenti 30 detik di 1 stasiun langsung memotong output seluruh pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Availability seri = A_1 x A_2 x ... x A_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung ketersediaan individu tiap stasiun. (2) Kalikan seluruh nilai availability jika lini tanpa buffer. (3) Temukan stasiun penyumbang downtime terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima stasiun seri yang masing-masing punya availability 98% hanya menghasilkan availability gabungan 0,98^5 = 90,4% (hampir 10% waktu hilang!). Latihan: hitung availability gabungan bila 4 stasiun masing-masing 95% tanpa buffer (kunci: 0,95^4 = 81,5%).</p>
  <h4>Batas Cakupan</h4><p>Teori reliabilitas sistem penuh dibahas pada rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis mengapa lini butuh buffer kecil. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Ukuran Buffer Antar-Stasiun (Decoupling)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan stok penyangga kecil di depan dan belakang stasiun yang sering terhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah unit buffer agar lini tetap berjalan selama gangguan singkat.</p>
  <h4>Poin bahasan</h4><p>Buffer terlalu besar menimbun WIP dan ruang lantai; buffer terlalu kecil tidak melindungi output.</p>
  <h4>Definisi &amp; notasi</h4><p>Buffer = ceil(waktu_gangguan_rata_rata / T_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi stasiun rawan micro-stop (mis. mesin kencang baut otomatis). (2) Catat durasi perbaikan rata-rata (mis. 4 menit). (3) Pasang buffer sebesar durasi dibagi T_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila T_c = 1,0 menit dan gangguan rata-rata Stasiun 3 adalah 4 menit, buffer 4 unit sebelum dan sesudah S3 menyerap gangguan tanpa menghentikan stasiun lain. Latihan: bila T_c = 0,8 menit dan gangguan rata-rata 3,2 menit, berapa unit buffer yang dibutuhkan? (kunci: 4 unit).</p>
  <h4>Batas Cakupan</h4><p>Pengendalian WIP selular dibahas pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Keseimbangan antara arus lancar dan efisiensi ruang. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Little pada Lini Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jumlah unit di dalam lini (WIP), laju produksi (TH), dan waktu tinggal (CT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu tempuh unit dari awal hingga ujung lini secara instan.</p>
  <h4>Poin bahasan</h4><p>Hukum Little berlaku pada semua sistem stabil tanpa kecuali.</p>
  <h4>Definisi &amp; notasi</h4><p>WIP = TH x CT (sehingga CT = WIP / TH).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah total unit yang berada di dalam lini termasuk buffer (WIP). (2) Ambil laju keluar TH (unit/menit atau unit/jam). (3) Bagi WIP dengan TH untuk mendapat Lead Time lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah lini memiliki 30 unit di dalam konveyor/buffer dan menghasilkan 60 unit/jam (1 unit/menit), maka rata-rata waktu tempuh 1 produk adalah CT = 30 / 1 = 30 menit. Latihan: bila buffer diperkecil sehingga WIP turun menjadi 18 unit pada TH sama (60 unit/jam), berapa menit waktu tempuh baru? (kunci: 18 menit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam antrean dan variabilitas ada di Factory Physics.</p>
  <h4>Keterkaitan</h4><p>Alat audit kecepatan aliran paling sederhana dan akurat. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur OEE Sederhana untuk Stasiun Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ketersediaan, kecepatan, dan mutu di stasiun semi-otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung OEE untuk menemukan kerugian terbesar di dalam lini.</p>
  <h4>Poin bahasan</h4><p>OEE membantu memisahkan apakah lini lambat karena rusak, berhenti kecil, atau cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>OEE = Availability x Performance x Quality.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung Availability (jalan / rencana). (2) Hitung Performance (output aktual / ideal). (3) Hitung Quality (lulus / total) lalu kalikan ketiganya.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun otomatis dengan A = 90%, P = 85%, dan Q = 98% menghasilkan OEE = 0,90 x 0,85 x 0,98 = 75,0%. Latihan: jika A ditingkatkan menjadi 95% sementara P dan Q tetap, berapa OEE baru? (kunci: 79,1%).</p>
  <h4>Batas Cakupan</h4><p>Penerapan TPM/OEE pabrik penuh berada pada rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Menjaga performa mesin terintegrasi dalam lini. Sumber: Groover (2022), Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Kaizen Siklus Pendek Menghilangkan Micro-Stop</h3></summary>
  <p><strong>Catatan:</strong> Menangani gangguan kecil 10-30 detik yang jarang tercatat tetapi memotong output harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung akumulasi jam hilang dari henti kecil yang sering diabaikan.</p>
  <h4>Poin bahasan</h4><p>Sebanyak 40 kali baut nyangkut masing-masing 15 detik memakan 10 menit penuh per shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu hilang = frekuensi x durasi_rata_rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat setiap henti &lt; 2 menit selama 1 shift menggunakan lembar lidi sederhana. (2) Urutkan penyebab Pareto teratas. (3) Perbaiki desain pengarah atau sensor penyebabnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghilangkan 30 micro-stop per shift (@20 detik) menghemat 10 menit/shift (setara +10 unit pada T_c = 1 menit, atau +2.500 unit/tahun). Latihan: bila 1 mesin terhenti 18 kali per shift @25 detik, berapa menit waktu hilang per shift? (kunci: 7,5 menit).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Penerapan peningkatan berkelanjutan harian. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transisi dari Lini Manual ke Semi-Otomatis</h2></summary>
<p><em>Catatan:</em> Menentukan kapan mesin otomatis kecil sepadan menggantikan tugas manual di stasiun.</p>
  <details>
  <summary><h3>A. Identifikasi Stasiun Kandidat Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Memilih tugas berulang sederhana, berbeban berat, atau rawan cacat manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring stasiun bottleneck sebagai prioritas otomasi pertama.</p>
  <h4>Poin bahasan</h4><p>Otomasi tugas non-bottleneck tidak menaikkan output lini secara keseluruhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kelayakan = (bottleneck? + risiko K3? + risiko mutu?).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan stasiun dari beban tertinggi dan tingkat reject tertinggi. (2) Evaluasi kemudahan umpan bagian (part feeding). (3) Jangan mengotomatisasi tugas perakitan kabel lentur yang sulit.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti obeng manual di stasiun bottleneck (1,45 menit) dengan unit autofeed screw driver (1,05 menit) memangkas waktu 27,6% dan mengangkat output seluruh lini secara instan. Latihan: bila output naik dari 41,4 menjadi 46,2 unit/jam, berapa persen kenaikan kapasitas lini? (kunci: +11,6%).</p>
  <h4>Batas Cakupan</h4><p>Pemrograman robot penuh dibahas pada rumpun Robotika.</p>
  <h4>Keterkaitan</h4><p>Menghindari otomasi mahal yang tidak menaikkan output. Sumber: Groover (2022), Bab 4 &amp; 18.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Payback Period Investasi Alat Bantu</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan finansial alat semi-otomatis seperti nutrunner atau press pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi biaya investasi dengan penghematan tahunan buruh dan pengurangan rework.</p>
  <h4>Poin bahasan</h4><p>Umumnya manajemen manufaktur mensyaratkan payback &lt;= 2 tahun untuk alat bantu stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>Payback (tahun) = Investasi / Penghematan_bersih_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan harga alat, instalasi, dan pelatihan. (2) Hitung penghematan tenaga kerja + pengurangan scrap per tahun. (3) Bagi untuk mendapat masa balik modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit press pneumatik senilai Rp 90 jt menghemat 0,5 beban operator (Rp 30 jt/th) dan memangkas cacat bengkok (Rp 30 jt/th) sehingga payback = 90 / 60 = 1,5 tahun (layak). Latihan: bila investasi Rp 120 jt dan hemat bersih Rp 50 jt/th, hitung payback dalam tahun (kunci: 2,4 tahun).</p>
  <h4>Batas Cakupan</h4><p>Analisis NPV/IRR finansial lengkap berada di Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Membantu insinyur meyakinkan manajemen pabrik. Sumber: Groover (2022), Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Keandalan Stasiun Otomatis dan Efek Downtime</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa stasiun otomatis tidak boleh sering macet agar tidak membunuh lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi lini otomatis ketika laju macet (jam rate) naik.</p>
  <h4>Poin bahasan</h4><p>Makin banyak stasiun otomatis dirangkai seri tanpa buffer, makin sering lini berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>D = F x T_d (downtime per unit dari frekuensi macet F dan durasi T_d).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Perkirakan frekuensi macet F per siklus (mis. 0,01). (2) Catat waktu perbaikan T_d (mis. 3 menit). (3) Tambahkan D ke T_c untuk mengetahui waktu siklus efektif sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun otomatis dengan T_c = 0,50 menit yang macet 1 kali tiap 100 unit (F = 0,01) dengan perbaikan 5 menit memiliki downtime 0,05 menit/unit sehingga T_c efektif = 0,55 menit (output turun 9,1%). Latihan: jika F = 0,02 dan T_d = 4 menit, berapa tambahan downtime per unit? (kunci: 0,08 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Model transfer line penuh dibahas pada Groover Bab 16.</p>
  <h4>Keterkaitan</h4><p>Peringatan realistis sebelum menambah mesin otomatis. Sumber: Groover (2022), Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Kolaborasi Manusia dan Cobot (Collaborative Robot)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali fungsi robot ringan tanpa pagar untuk membantu tugas berulang berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi tugas: cobot memegang beban/baut repetitif, manusia melakukan pemeriksaan fleksibel.</p>
  <h4>Poin bahasan</h4><p>Cobot sangat ideal saat ruang lantai terbatas dan variasi produk menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu siklus paralel = maks(T_manusia, T_cobot).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan elemen kencangkan/lem ke cobot. (2) Berikan elemen pasang konektor lentur ke manusia. (3) Pastikan kecepatan cobot mematuhi batas keselamatan kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tugas 1,6 menit dibagi menjadi cobot (0,8 menit) dan manusia (0,8 menit) berjalan paralel, waktu stasiun efektif turun 50% menjadi 0,8 menit/unit. Latihan: bila cobot selesai dalam 0,7 menit dan manusia 0,9 menit, mana penentu waktu siklus stasiun tersebut? (kunci: manusia, 0,9 menit).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi K3 kolaborasi ISO/TS 15066 dibahas di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Tren modern lini perakitan fleksibel. Sumber: Groover (2022), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan Pemeliharaan dan Suku Cadang Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap stasiun semi-otomatis memiliki cadangan sensor dan komponen aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari henti lini 1 hari hanya karena 1 sensor proximity rusak.</p>
  <h4>Poin bahasan</h4><p>Satu sensor Rp 200 rb yang habis stok dapat menghentikan lini beromzet Rp 50 jt/jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kesiapan stok = (SKU kritis tersedia / total SKU kritis) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar semua komponen cepat aus (sensor, seal, bit obeng). (2) Simpan stok minimum di kotak darurat dekat lini. (3) Lakukan cek mingguan bersama tim maintenance.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan 2 cadangan sensor fotoelektrik senilai Rp 600 rb menyelamatkan 4 jam henti lini (Rp 40 jt). Latihan: jika ada 20 SKU kritis stasiun dan 18 tersedia di rak darurat, berapa persen kesiapan suku cadang? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Sistem RCM penuh dibahas pada rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan kesiapan operasional. Sumber: Groover (2022), Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tata Letak Fisik dan Aliran Material Lini</h2></summary>
<p><em>Catatan:</em> Menyusun bentuk fisik I, L, atau U agar ruang efisien dan pergerakan material mulus.</p>
  <details>
  <summary><h3>A. Bentuk Lini: Lurus (I), L, dan U</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan komunikasi, ruang lantai, dan fleksibilitas jumlah operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bentuk U untuk memungkinkan 1 operator menjaga 2 sisi saat volume turun.</p>
  <h4>Poin bahasan</h4><p>Pada lini lurus, operator ujung awal dan akhir terpisah jauh; pada lini U mereka berdampingan sehingga komunikasi dan rotasi mudah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi lantai = luas_stasiun / total_luas_lini.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan garis lurus (I) untuk konveyor berat otomotif panjang. (2) Gunakan bentuk U untuk perakitan komponen ringan multi-operator. (3) Gunakan bentuk L bila ruang memanjang terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah lini lurus 12 m menjadi bentuk U (panjang 6 m x lebar 2,5 m) memangkas jarak jalan antar-operator ujung dari 12 m menjadi 2 m (-83,3%). Latihan: jika operator bolak-balik 20 kali per shift, berapa meter jarak jalan yang dihemat? (kunci: 20 x 10 = 200 meter/shift).</p>
  <h4>Batas Cakupan</h4><p>Perancangan layout pabrik makro dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Jembatan visual menuju Sel Manufaktur (Buku 64). Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Jalur Pasokan Material (Water Spider / Milk Run)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan zona kerja operator dari jalur troli pengisi ulang suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi putaran pengiriman komponen ke rak sisi lini.</p>
  <h4>Poin bahasan</h4><p>Operator tidak boleh meninggalkan lini hanya untuk mengambil kotak baut kosong di gudang.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval milk run = kapasitas_rak / laju_konsumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang rak alir gravitasi (flow rack) yang diisi dari belakang. (2) Tetapkan jadwal putaran troli tetap (mis. tiap 30 menit). (3) Gunakan kartu kanban 2-bin untuk sinyal isi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kotak berisi 60 baut dan lini mengonsumsi 2 baut/menit (1 unit/menit x 2 baut), satu kotak habis dalam 30 menit sehingga milk run dijadwalkan tiap 20-25 menit agar aman. Latihan: bila konsumsi 4 baut/menit dan 1 kotak isi 120 baut, berapa menit daya tahan 1 kotak? (kunci: 30 menit).</p>
  <h4>Batas Cakupan</h4><p>Optimasi rute gudang penuh dibahas pada Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menjaga irama perakitan bebas gangguan kehabisan part. Sumber: Groover (2022), Bab 10 &amp; 26.</p>
  </details>
  <details>
  <summary><h3>C. Lebar Lorong, Keselamatan, dan Jarak Aman</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan lebar jalur troli agar tidak bersinggungan dengan ruang gerak operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas area bersih untuk troli satu arah vs dua arah.</p>
  <h4>Poin bahasan</h4><p>Lorong terlalu sempit memicu kemacetan logistik dan risiko kecelakaan kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar lorong 1 arah = lebar_troli + 0,6 m; 2 arah = 2 x lebar_troli + 0,9 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur lebar troli material terbesar yang masuk area lini. (2) Tambahkan ruang aman 0,3 m tiap sisi. (3) Tandai batas garis kuning di lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Troli lebar 0,8 m untuk jalur 2 arah membutuhkan lebar lorong 2(0,8) + 0,9 = 2,5 meter. Latihan: berapa lebar minimum lorong 1 arah untuk troli selebar 0,9 m dengan margin total 0,6 m? (kunci: 1,5 meter).</p>
  <h4>Batas Cakupan</h4><p>Aturan ergonomi angkat manual merujuk ke Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menjaga keamanan operasional di sisi lini. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Penempatan Alat Bantu (Shadow Board &amp; 5S)</h3></summary>
  <p><strong>Catatan:</strong> Menghemat detik berharga pencarian alat lewat posisi gantung tetap yang diberi garis bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan jam per tahun dari penghapusan waktu cari kunci pas.</p>
  <h4>Poin bahasan</h4><p>Alat yang selalu dikembalikan ke posisi sama memangkas gerakan sia-sia (waste of motion).</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat waktu = waktu_cari_dihapus x jumlah_siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sisihkan alat yang tidak dipakai di stasiun. (2) Buat papan bayangan tepat dalam jangkauan tangan. (3) Lakukan audit 5S singkat 5 menit tiap akhir shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghilangkan 5 detik waktu cari alat per unit pada output 400 unit/shift menghemat 2.000 detik (33,3 menit/shift). Latihan: bila 1 tahun ada 250 hari kerja (1 shift), berapa jam kerja dihemat per tahun? (kunci: 138,9 jam/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kampanye 5S perusahaan secara umum.</p>
  <h4>Keterkaitan</h4><p>Menjaga kecepatan elemen kerja sesuai waktu baku. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Kepadatan Ruang (Space Utilization)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi pemakaian luas lantai pabrik oleh lini perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan luas sebelum dan sesudah penataan ulang bentuk lini.</p>
  <h4>Poin bahasan</h4><p>Luas lantai pabrik berbiaya sewa/depresiasi per meter persegi per bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Produktivitas ruang = Output_per_shift / Luas_lini (unit/m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur panjang x lebar area aktif lini (termasuk buffer dan lorong). (2) Bagi output harian dengan luas area. (3) Evaluasi peluang penghematan ruang lewat rak vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini awal 120 m^2 menghasilkan 300 unit/shift (2,5 unit/m^2); setelah dipadatkan menjadi 90 m^2 pada output sama, produktivitas ruang naik ke 3,33 unit/m^2 (+33,3%). Latihan: bila sewa lantai Rp 100 rb/m^2/bulan, berapa penghematan biaya ruang dari pemangkasan 30 m^2? (kunci: Rp 3 jt/bulan = Rp 36 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Kunci efisiensi biaya tetap fasilitas pabrik. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Kasus Multi-Variabel Line Balancing</h2></summary>
<p><em>Catatan:</em> Melatih perhitungan terintegrasi mulai dari waktu amatan hingga efisiensi lini dan biaya tenaga kerja.</p>
  <details>
  <summary><h3>A. Latihan 1: Dari Stopwatch ke Tabel Waktu Baku</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi data mentah stopwatch 5 siklus menjadi WB untuk dipakai balancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata, WN, dan WB lengkap.</p>
  <h4>Poin bahasan</h4><p>Melatih disiplin menyiapkan data sebelum memulai diagram precedence.</p>
  <h4>Definisi &amp; notasi</h4><p>WN = rata-rata x rating; WB = WN / (1 - allowance).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung rata-rata pengamatan. (2) Kalikan rating/100. (3) Bagi dengan (1 - allowance).</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu 5 pengamatan: 28, 30, 32, 29, 31 detik (rata-rata 30 detik), rating 105%, allowance 10%: WN = 31,5 detik; WB = 31,5 / 0,9 = 35,0 detik. Latihan: hitung WB jika rata-rata 40 detik, rating 95%, dan allowance 12% (rumus bagi 1-0,12) (kunci: 43,18 detik).</p>
  <h4>Batas Cakupan</h4><p>Data mentah hanya contoh latihan.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 2B-C. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Menentukan T_c dan N_min Dua Shift</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu siklus dan jumlah operator untuk skenario permintaan meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi kapasitas 1 shift vs 2 shift.</p>
  <h4>Poin bahasan</h4><p>Waktu efektif bersih selalu dikurangi waktu istirahat dan briefing.</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = T_efektif / Target; N_min = ceil(T_wc / T_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung T_efektif per hari. (2) Bagi dengan target harian untuk mendapat T_c. (3) Bagi T_wc dengan T_c dan bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Target 600 unit/hari pada 2 shift x 450 menit (900 menit): T_c = 900 / 600 = 1,50 menit/unit. Jika T_wc = 7,0 menit, N_min = ceil(7,0 / 1,5) = 5 operator/shift. Latihan: bila target naik menjadi 750 unit/hari pada 900 menit, berapa T_c dan N_min? (kunci: T_c = 1,20 menit; N_min = 6 operator/shift).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk biaya lembur tambahan.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 1B dan Bab 5A. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Balancing 6 Elemen dengan RPW</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan 6 elemen kerja berdasarkan bobot RPW dan memasukkannya ke stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung E_b, Balance Delay, dan Smoothness Index sekaligus.</p>
  <h4>Poin bahasan</h4><p>Latihan cepat satu halaman yang menyatukan seluruh rumus inti.</p>
  <h4>Definisi &amp; notasi</h4><p>E_b = T_wc / (N x T_c_aktual).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung RPW tiap elemen. (2) Alokasikan ke stasiun di bawah T_c = 1,0 menit. (3) Hitung E_b, D, dan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban akhir 3 stasiun [0,95; 0,90; 0,85] menghasilkan T_wc = 2,70 menit, T_c_aktual = 0,95 menit -> E_b = 2,70 / 2,85 = 94,7%, D = 5,3%, SI = akar(0 + 0,0025 + 0,01) = 0,112 menit. Latihan: berapa output/jam lini ini pada T_c_aktual = 0,95 menit? (kunci: 60 / 0,95 = 63,2 unit/jam).</p>
  <h4>Batas Cakupan</h4><p>Kasus disederhanakan 6 elemen.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 4C dan Bab 5B-D. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Efek Availability Seri dan Buffer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih output antara lini tanpa buffer vs ber-buffer pada 4 stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan nilai ekonomi menambah rak penyangga 5 unit.</p>
  <h4>Poin bahasan</h4><p>Stasiun seri rentan efek domino downtime.</p>
  <h4>Definisi &amp; notasi</h4><p>A_seri = A_1 x A_2 x A_3 x A_4.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalikan availability 4 stasiun. (2) Hitung kehilangan output per shift 480 menit. (3) Bandingkan dengan biaya stok WIP kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat stasiun ber-availability 96% menghasilkan A_seri = 0,96^4 = 84,9% (hilang 72 menit/shift); jika buffer menaikkan A efektif menjadi 94%, output pulih +44 menit/shift. Latihan: pada T_c = 1,0 menit, berapa tambahan unit per shift dari pemulihan 44 menit? (kunci: 44 unit/shift).</p>
  <h4>Batas Cakupan</h4><p>Simulasi kejadian diskrit lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 9A-B. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Evaluasi Biaya Lini Sebelum dan Sesudah Re-Balance</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan rupiah tahunan dari pemangkasan 1 stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan bisnis 1 paragraf untuk pimpinan pabrik.</p>
  <h4>Poin bahasan</h4><p>Tujuan akhir balancing bukan sekadar angka persen, melainkan efisiensi biaya nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat = (N_lama - N_baru) x Upah_bln x 12.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan N_lama dan N_baru. (2) Kalikan selisihnya dengan biaya total 1 operator per bulan. (3) Kalikan 12 untuk penghematan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas 1 stasiun (6 -> 5 operator) pada 2 shift (hemat 2 orang total) dengan biaya Rp 6 jt/orang/bulan menghasilkan penghematan Rp 144 jt/tahun. Latihan: jika investasi tata ulang meja lini Rp 36 jt, berapa bulan waktu balik modalnya? (kunci: 3 bulan).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok latihan multi-variabel.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 6E dan Bab 10B. Sumber: Groover (2022), Bab 3 &amp; 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Desain dan Eksekusi Lini</h2></summary>
<p><em>Catatan:</em> Mengenali 5 jebakan klasik yang membuat lini tampak indah di kertas tetapi macet di lantai pabrik.</p>
  <details>
  <summary><h3>A. Mengabaikan Variasi Waktu Manusia (Pakai Rata-Rata Saja)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi efek kelelahan, kebingungan part, dan perbedaan kecepatan antar-shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan buffer waktu 5-10% atau mengukur dari waktu baku realistis.</p>
  <h4>Poin bahasan</h4><p>Membebani semua stasiun tepat 100% dari T_c rata-rata membuat lini terus terlambat setiap ada jeda kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Target utilisasi sehat desain: 85-92% dari T_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jangan isi stasiun penuh 100% T_c saat balancing kertas. (2) Sisakan margin 8-10% untuk variasi alami. (3) Uji coba selama 1 shift penuh sebelum mengunci kecepatan konveyor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_c = 1,00 menit dan stasiun diisi 0,99 menit tanpa margin, setiap 20% siklus yang molor 5 detik langsung memicu bottleneck; menjaga beban maksimum di 0,92 menit membuat lini stabil. Latihan: pada T_c = 2,00 menit dengan target beban maks 90%, berapa batas waktu stasiun terlama? (kunci: 1,80 menit).</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik distribusi normal dibahas di buku SPC.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan antara simulasi Excel dan fakta pabrik. Sumber: Hopp &amp; Spearman (2008), Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Lupa Memasukkan Elemen Non-Rakit (Ambil, Letak, Cek)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan waktu gerak kecil, buang kemasan, dan inspeksi visual dihitung dalam T_wc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase beban tersembunyi akibat lupa mencatat elemen pendukung.</p>
  <h4>Poin bahasan</h4><p>Waktu aktual sering 15-20% lebih lama dari hitungan kertas hanya karena elemen ambil-letak terlewat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih tersembunyi = (T_aktual - T_kertas) / T_kertas x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam video siklus kerja lengkap dari menyentuh unit masuk hingga melepas unit keluar. (2) Catat semua waktu buka plastik dan buang sampah. (3) Masukkan ke tabel balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini 10 menit/unit di kertas ternyata memakan 11,5 menit/unit aktual (+15% beban tersembunyi akibat buka kotak baut dan tempel stiker). Latihan: bila target 1 shift 40 unit (T_c = 12 menit), berapa output maksimal bila beban aktual naik jadi 12,5 menit? (kunci: 480 / 12,5 = 38 unit).</p>
  <h4>Batas Cakupan</h4><p>Detail pengurangan pemborosan gerak dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Penting bagi akurasi awal proyek lini baru. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Tidak Menyelaraskan Kecepatan Stasiun Berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan WIP di tengah lini akibat 1 stasiun jauh lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keseragaman irama melalui batas kapasitas buffer atau aturan tarik (pull).</p>
  <h4>Poin bahasan</h4><p>Stasiun cepat yang terus bekerja hanya menumpuk barang setengah jadi di depan bottleneck.</p>
  <h4>Definisi &amp; notasi</h4><p>Stok menumpuk per jam = (Laju_cepat - Laju_lambat).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek laju aktual tiap stasiun. (2) Batasi jumlah unit maksimum di meja antar-stasiun (maks 2-3 unit). (3) Alihkan operator stasiun terlalu cepat untuk membantu bottleneck.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun 2 (50 unit/jam) yang mengalir ke Stasiun 3 (40 unit/jam) akan menumpuk 10 unit/jam (80 unit per shift!) jika tidak dibatasi. Latihan: bila batas buffer meja hanya 4 unit, setelah berapa menit Stasiun 2 akan penuh (blocked)? (kunci: 24 menit).</p>
  <h4>Batas Cakupan</h4><p>Sistem tarik Kanban penuh dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Mencegah tumpukan WIP berantakan di lantai. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah Desain Produk Tanpa Re-Balance</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan kebiasaan teknik desain menambah baut atau kabel tanpa menghitung ulang waktu lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan pengecekan dampak T_c dalam proses persetujuan ECN.</p>
  <h4>Poin bahasan</h4><p>Tambahan 2 baut (12 detik) pada stasiun bottleneck memperlambat seluruh lini pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak output (%) = (T_baru - T_lama) / T_lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Wajibkan tanda tangan insinyur industri pada setiap ECN yang menambah proses rakit. (2) Hitung ulang beban stasiun terkait. (3) Lakukan re-balancing jika melampaui T_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah 2 sekrup (+10 detik) pada stasiun bottleneck 60 detik menurunkan output dari 60 menjadi 51,4 unit/jam (-14,3% kapasitas pabrik!). Latihan: jika 1 unit bernilai margin Rp 20 rb, berapa kerugian kapasitas per shift (8 jam)? (kunci: ~69 unit x Rp 20 rb = Rp 1,38 jt/shift).</p>
  <h4>Batas Cakupan</h4><p>Alur administrasi ECN dibahas di Manajemen Operasi.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin komunikasi antara desain dan manufaktur. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Memaksa Satu Susunan Balancing untuk Semua Shift</h3></summary>
  <p><strong>Catatan:</strong> Mengakui bahwa variasi keterampilan atau jumlah orang antar-shift membutuhkan fleksibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan paket balancing cadangan saat absensi memaksa pengurangan 1 operator.</p>
  <h4>Poin bahasan</h4><p>Tanpa rencana cadangan, supervisor menghabiskan 30 menit awal shift kebingungan membagi tugas.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu hilang tanpa rencana = 30 menit x jumlah operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat peta tugas untuk N, N-1, dan N+1 operator. (2) Tempelkan peta tersebut di papan awal lini. (3) Latih team leader beralih skenario dalam &lt; 5 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Memiliki peta tugas cadangan N-1 memangkas waktu penataan pagi dari 25 menit menjadi 3 menit (hemat 22 menit x 6 orang = 132 menit orang per kejadian absen). Latihan: bila absensi terjadi 4 kali sebulan, berapa jam kerja dihemat per bulan? (kunci: 8,8 jam).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Kesiapan nyata di lantai produksi harian. Sumber: Groover (2022), Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengendalian Mutu di Dalam Lini</h2></summary>
<p><em>Catatan:</em> Memastikan cacat terdeteksi dan dicegah di stasiun tempat ia terjadi (built-in quality).</p>
  <details>
  <summary><h3>A. Poka-Yoke (Pencegahan Kesalahan Pasang)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pin pemandu, sensor warna, atau jig asimetris agar komponen tidak bisa terpasang terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan biaya mutu dari pencegahan kesalahan manusia.</p>
  <h4>Poin bahasan</h4><p>Inspeksi menemukan cacat; poka-yoke membuat cacat mustahil terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat cacat turun dari PPM tinggi menjadi mendekati 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Analisis cacat perakitan yang paling sering terjadi (Pareto). (2) Rancang jig asimetris sederhana atau sensor keberadaan part. (3) Uji coba selama 100 unit pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan pin asimetris Rp 500 rb menghilangkan salah pasang soket kabel (sebelumnya 8 kasus/bulan @Rp 100 rb rework = hemat Rp 800 rb/bulan, balik modal &lt; 3 minggu). Latihan: bila biaya poka-yoke Rp 2 jt dan menghemat Rp 500 rb/bulan, berapa bulan payback-nya? (kunci: 4 bulan).</p>
  <h4>Batas Cakupan</h4><p>Desain sensor elektronik dibahas di bidang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Prinsip inti perakitan modern bebas cacat. Sumber: Groover (2022), Bab 20 &amp; 26.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi Diri dan Inspeksi Berurutan (Successive Check)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa pekerjaan sendiri dan memvalidasi hasil stasiun sebelumnya secara singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas biaya inspeksi akhir sekaligus mempercepat umpan balik cacat.</p>
  <h4>Poin bahasan</h4><p>Makin cepat cacat tertangkap, makin murah biaya perbaikannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya koreksi naik ~10x setiap melewati 1 tahap utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan 1-2 titik cek visual kritis (maks 3 detik) di awal tugas stasiun berikutnya. (2) Beri sinyal Andon segera bila ditemukan cacat dari hulu. (3) Catat pada lembar periksa harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Menangkap 90% cacat di dalam lini (2 menit perbaikan) dibanding di tes akhir (20 menit bongkar) menghemat 18 menit/cacat; untuk 20 cacat/bulan hemat 6 jam kerja. Latihan: jika dari 30 temuan cacat, 27 tertangkap di dalam lini, berapa persen efektivitas built-in quality? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Pengambilan sampel statistik AQL dibahas pada rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Menjaga aliran mutu sejajar dengan aliran barang. Sumber: Groover (2022), Bab 20.</p>
  </details>
  <details>
  <summary><h3>C. Mengendalikan Torsi Pengencangan Baut Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan obeng torsi elektrik terkalibrasi atau sistem auto-counter agar tidak ada baut terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jumlah klik torsi cocok dengan jumlah baut per unit sebelum produk bergeser.</p>
  <h4>Poin bahasan</h4><p>Pada lini cepat, operator mudah lupa 1 baut saat terganggu atau kelelahan.</p>
  <h4>Definisi &amp; notasi</h4><p>First Pass Yield (FPY) = (unit lulus tanpa rework / total masuk) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan nutrunner dengan pencatat jumlah baut (OK count). (2) Blokir pelepasan konveyor jika hitungan baut belum penuh (interlock). (3) Verifikasi torsi secara acak tiap awal shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang interlock hitungan baut menaikkan FPY lini dari 94% menjadi 99,5% (+5,5 poin persen) pada 1.000 unit/minggu (menyelamatkan 55 unit dari rework). Latihan: jika biaya rework Rp 50 rb/unit, berapa penghematan per minggu? (kunci: Rp 2,75 jt/minggu).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan baut dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Standar keselamatan lini otomotif dan alat berat. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Rolled Throughput Yield (RTY) Lini</h3></summary>
  <p><strong>Catatan:</strong> Mengukur peluang satu unit melewati seluruh stasiun tanpa satu kali pun cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalikan persentase kelulusan tiap stasiun untuk mengungkap kerugian mutu tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Stasiun yang tampak cukup baik (98%) tetap menghasilkan banyak rework jika dirangkai 10 stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>RTY = Y_1 x Y_2 x ... x Y_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat yield (Y) masing-masing stasiun tanpa rework. (2) Kalikan seluruh nilai Y tersebut. (3) Fokuskan perbaikan pada stasiun ber-yield terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Enam stasiun masing-masing dengan yield 98% menghasilkan RTY = 0,98^6 = 88,6% (11,4% unit sebenarnya mengalami rework di tengah jalan!). Latihan: bila 5 stasiun punya yield 95%, hitung RTY gabungannya (kunci: 0,95^5 = 77,4%).</p>
  <h4>Batas Cakupan</h4><p>Konsep Six Sigma penuh berada pada rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Membuka kesadaran kerugian mutu tersembunyi. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Menganalisis Area Rework di Luar Lini</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perbaikan unit cacat agar tidak mengacaukan irama utama lini perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban tenaga tambahan yang tersembunyi di meja rework.</p>
  <h4>Poin bahasan</h4><p>Jangan menghentikan seluruh lini untuk memperbaiki 1 unit cacat; pindahkan ke stasiun samping (hospital bay).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya rework tersembunyi = jumlah_unit_rework x waktu_rework x tarif.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sediakan 1 area rework terlabel di samping ujung lini. (2) Catat jenis cacat setiap unit yang masuk agar akar masalah diperbaiki. (3) Uji penuh sebelum dikembalikan ke aliran normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini 500 unit/shift dengan 3% rework (15 unit @10 menit perbaikan), dibutuhkan 150 menit (2,5 jam) kerja teknisi rework ekstra setiap shift. Latihan: bila tingkat rework berhasil ditekan ke 1%, berapa menit waktu teknisi dihemat per shift? (kunci: 100 menit/shift).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjaga irama lini tetap murni dan stabil. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengantar Pengukuran Kinerja dan Audit Lini</h2></summary>
<p><em>Catatan:</em> Menyajikan 5 metrik utama yang dipakai manajer pabrik memantau kesehatan assembly line.</p>
  <details>
  <summary><h3>A. Line Efficiency dan Output Attainment</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan output nyata harian terhadap target jadwal dan batas teoritis balancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerugian akibat balancing dari kerugian akibat absensi/downtime.</p>
  <h4>Poin bahasan</h4><p>Dua angka ini harus selalu ditampilkan berdampingan pada papan harian.</p>
  <h4>Definisi &amp; notasi</h4><p>Attainment = (Output_aktual / Target_output) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam target dan output aktual tiap jam. (2) Bandingkan terhadap efisiensi balancing desain E_b. (3) Investigasi segera bila attainment &lt; 90%.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini dengan E_b desain 92% namun output aktual 360 unit dari target 400 unit (attainment 90%) menunjukkan ada kerugian operasional 40 unit (downtime/material). Latihan: bila target 450 unit/shift dan aktual 414 unit, hitung persen attainment (kunci: 92%).</p>
  <h4>Batas Cakupan</h4><p>Laporan keuangan pabrik penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Dashboard dasar harian supervisor lini. Sumber: Groover (2022), Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Labor Productivity (Unit per Man-Hour)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi tenaga kerja total (termasuk operator langsung dan floater).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan produktivitas antar-shift atau antar-pabrik secara adil.</p>
  <h4>Poin bahasan</h4><p>Metrik ini menangkap pengaruh efisiensi balancing, rework, dan absensi sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Produktivitas = Output_unit / (N_operator x Jam_kerja).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan total jam kerja seluruh operator di lini (termasuk floater). (2) Bagi total output baik (good units) dengan total jam kerja. (3) Pantau tren mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini dengan 8 operator x 8 jam (64 MH) menghasilkan 320 unit baik memberi produktivitas 320 / 64 = 5,0 unit/MH. Latihan: jika output naik menjadi 384 unit pada jam kerja yang sama, berapa persen kenaikan produktivitas? (kunci: +20%, menjadi 6,0 unit/MH).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk jam kerja staf kantor/manajemen.</p>
  <h4>Keterkaitan</h4><p>KPI favorit manajemen puncak manufaktur. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Waktu Tempuh (Lead Time) dan Total WIP Lini</h3></summary>
  <p><strong>Catatan:</strong> Memantau kebersihan aliran barang memakai Hukum Little dari ujung ke ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi penumpukan barang tersembunyi di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Penurunan WIP di dalam lini mempercepat tanggapan terhadap keluhan mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>CT = WIP / TH.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah unit fisik di seluruh lini setiap akhir hari. (2) Bagi dengan laju produksi harian. (3) Pastikan WIP tidak melampaui batas maksimum desain buffer.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target WIP lini adalah 15 unit (CT = 15 menit pada 1 unit/menit) namun hitungan fisik menunjukkan 45 unit, berarti waktu tempuh membengkak 3x lipat menjadi 45 menit. Latihan: jika TH = 30 unit/jam dan WIP = 20 unit, hitung CT dalam menit (kunci: 40 menit).</p>
  <h4>Batas Cakupan</h4><p>Analisis lead time gudang ke gudang dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Penghubung praktis antara balancing dan lean manufacturing. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Scrap Rate dan Biaya Mutu Harian</h3></summary>
  <p><strong>Catatan:</strong> Melacak nilai rupiah komponen rusak di dalam lini perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan perbaikan cepat ke jenis komponen paling boros.</p>
  <h4>Poin bahasan</h4><p>Scrap kecil berjumlah besar sering mengalahkan penghematan upah buruh.</p>
  <h4>Definisi &amp; notasi</h4><p>Scrap Rate (%) = (unit_scrap / total_diproses) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan komponen rusak di kotak merah terpisah. (2) Hitung nilai rupiah tiap akhir shift. (3) Tinjau tren mingguan bersama tim teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada produksi 2.000 unit/minggu dengan scrap 1,5% (30 unit @Rp 100 rb), kerugian mencapai Rp 3 jt/minggu (Rp 150 jt/tahun). Latihan: jika scrap turun ke 0,5%, berapa rupiah penghematan per tahun (50 minggu)? (kunci: Rp 100 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Audit biaya mutu (COQ) penuh berada di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Menjaga balancing tidak mengejar cepat dengan mengorbankan mutu. Sumber: Groover (2022), Bab 20.</p>
  </details>
  <details>
  <summary><h3>E. Audit Kepatuhan Standard Work Mingguan</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa operator benar-benar mengikuti urutan elemen hasil balancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pergeseran cara kerja liar yang diam-diam merusak keseimbangan lini.</p>
  <h4>Poin bahasan</h4><p>Seiring waktu, operator sering mengubah urutan kerja sendiri dan memicu ketimpangan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan (%) = (stasiun sesuai SOP / total stasiun diaudit) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati tiap stasiun selama 3 siklus berturut-turut. (2) Bandingkan urutan dan alat terhadap lembar standard work. (3) Beri bimbingan ulang langsung bila ada penyimpangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pada 10 stasiun menemukan 8 stasiun patuh (80%) dan 2 stasiun melewati titik cek visual; koreksi langsung mengembalikan stabilitas mutu shift. Latihan: bila 14 dari 16 stasiun lulus audit mingguan, berapa persen kepatuhan lini? (kunci: 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4><p>Kunci mempertahankan efisiensi lini jangka panjang. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Template Praktis Perancangan Assembly Line</h2></summary>
<p><em>Catatan:</em> Menyediakan lima lembar kerja siap pakai untuk insinyur industri di lantai pabrik.</p>
  <details>
  <summary><h3>A. Template 1: Tabel Elemen Kerja dan Waktu Baku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ID elemen, deskripsi, pendahulu, durasi amatan, rating, allowance, dan WB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadi satu sumber kebenaran waktu sebelum masuk software atau Excel balancing.</p>
  <h4>Poin bahasan</h4><p>Kolom lengkap menghilangkan pertanyaan ulang saat rapat desain lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan = (kolom terisi / kolom wajib) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar seluruh elemen kerja. (2) Masukkan pendahulu langsung. (3) Pastikan rumus WB terpasang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel untuk 15 elemen (7 kolom = 105 sel) rampung dalam 20 menit dan siap diuji dengan 3 metode heuristik. Latihan: bila 90 dari 105 sel terisi saat draf awal, berapa persen kelengkapan tabel? (kunci: 85,7%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan rekaman video studi waktu.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama setiap proyek balancing baru. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Lembar Alokasi Stasiun dan KPI Balancing</h3></summary>
  <p><strong>Catatan:</strong> Menyusun elemen terpilih per stasiun serta otomatis menghitung E_b, D, SI, dan Idle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan 2 skenario balancing berdampingan dalam satu halaman.</p>
  <h4>Poin bahasan</h4><p>Satu lembar visual memudahkan persetujuan manajer produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Total beban stasiun = jumlah WB elemen di dalamnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan elemen hasil LCR atau RPW ke tiap stasiun. (2) Cek tidak ada stasiun &gt; T_c. (3) Baca metrik E_b, D, dan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar ringkas 5 stasiun mengonfirmasi efisiensi 91,0% dan Balance Delay 9,0% hanya dalam 10 menit perhitungan. Latihan: jika T_c = 1,2 menit dan total beban 5 stasiun adalah 5,4 menit, hitung E_b (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Template berlaku untuk lini manual maupun semi-otomatis.</p>
  <h4>Keterkaitan</h4><p>Alat presentasi cepat usulan balancing. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Peta Skenario Operator (N-1, N, N+1)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan pembagian tugas cadangan saat volume berubah atau ada absensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan supervisor tidak panik mengatur ulang lini di pagi hari.</p>
  <h4>Poin bahasan</h4><p>Peta 1 halaman ditempel di papan visual awal lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Target peralihan skenario &lt;= 5 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat kolom skenario sepi (N-1), normal (N), dan sibuk (N+1). (2) Tuliskan elemen per operator tiap skenario. (3) Latih tim sekali tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik dengan 3 skenario operator (4, 5, 6 orang) mampu menyesuaikan output dari 32 hingga 48 unit/jam (+50% rentang fleksibilitas) tanpa lembur berlebih. Latihan: jika 4 orang menghasilkan 32 unit/jam, berapa rata-rata output per orang per jam? (kunci: 8 unit/jam).</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan tenaga kerja tahunan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan fleksibilitas lini di lapangan nyata. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Papan Pantau Output Per Jam (Hour-by-Hour)</h3></summary>
  <p><strong>Catatan:</strong> Melacak target vs aktual tiap jam beserta kolom catatan penyebab deviasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap ketertinggalan lebih awal sehingga bisa dikejar sebelum akhir shift.</p>
  <h4>Poin bahasan</h4><p>Menunggu laporan akhir hari membuat masalah kecil terlambat ditangani.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi = Aktual - Target (kumulatif tiap jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis target tiap jam di awal shift. (2) Operator/leader mengisi angka aktual tiap pergantian jam. (3) Bila minus, wajib tulis penyebab dan tindakan koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jam ke-3 terlihat minus 5 unit akibat habis baut; pengisian ulang segera membuat jam ke-4 sampai ke-8 menutup selisih sehingga target shift 320 unit tercapai 100%. Latihan: bila target per jam 40 unit dan jam ke-1 hingga ke-4 tercatat 38, 37, 41, 40 unit, berapa total deviasi kumulatif? (kunci: -4 unit).</p>
  <h4>Batas Cakupan</h4><p>Digitalisasi dashboard MES berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Alat kendali operasional sederhana paling ampuh. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>E. Template 5: Checklist Kesiapan Peluncuran Lini Baru</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa 10 poin sebelum lini hasil balancing resmi dijalankan produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencakup alat, ketersediaan part, SOP, skill operator, poka-yoke, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Peluncuran tergesa-gesa tanpa checklist memicu hari pertama penuh henti dan cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang go-live: skor minimal 9/10 (90%).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa ketersediaan jig/torsi di seluruh stasiun. (2) Verifikasi stok awal part cukup untuk 1 shift penuh. (3) Pastikan operator telah uji coba minimal 5 siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini baru yang meraih 10/10 (100%) mencapai 85% target output pada hari pertama; lini tanpa checklist biasanya hanya mencapai 45%. Latihan: jika baru 7 dari 10 item siap, berapa item lagi wajib diselesaikan sebelum go-live? (kunci: 3 item).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Penjamin keberhasilan implementasi desain lini. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Transformasi Lini Manufaktur</h2></summary>
<p><em>Catatan:</em> Melihat penerapan nyata perbaikan assembly line pada tiga skala pabrik berbeda.</p>
  <details>
  <summary><h3>A. Kasus 1: Lini Elektronik Konsumen (Volume Tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Memangkas waktu siklus perakitan adaptor dari 45 detik menjadi 30 detik (+50% kapasitas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pemecahan elemen, balancing ulang, dan alat bantu obeng elektrik.</p>
  <h4>Poin bahasan</h4><p>Kenaikan kapasitas dicapai tanpa membeli mesin baru jutaan dolar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan kapasitas (%) = (Q_baru - Q_lama) / Q_lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam ulang waktu aktual semua stasiun. (2) Pecah tugas bottleneck 45 detik ke dua stasiun. (3) Tambah alat autofeed screw pada elemen pasang tutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Output naik dari 80 unit/jam menjadi 120 unit/jam (+50%) pada jumlah operator tetap 6 orang, menurunkan biaya buruh per unit sebesar 33,3%. Latihan: bila margin per unit Rp 5.000, berapa tambahan margin per shift (8 jam)? (kunci: 320 unit x Rp 5.000 = Rp 1,6 jt/shift).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perakitan PCB SMT (bidang Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Contoh transformasi cepat ROI tinggi. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Lini Pompa Air (Menuju Multi-Varian)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah 2 lini terpisah model lama menjadi 1 lini mixed-model berbentuk U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghemat ruang lantai 35% dan memangkas stok WIP 50%.</p>
  <h4>Poin bahasan</h4><p>Dua lini terpisah sering membuat 1 lini sibuk lembur sementara lini sebelahnya menganggur.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi ruang baru = luas_baru / luas_lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gabungkan beban rata-rata tertimbang kedua model. (2) Tata ulang menjadi bentuk U. (3) Pasang rak kit kode warna untuk membedakan varian.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang lantai menyusut dari 180 m^2 menjadi 117 m^2 (-35%) dan utilisasi operator naik dari rata-rata 68% menjadi 89%. Latihan: bila WIP awal 100 unit dan turun 50% pada nilai Rp 400 rb/unit, berapa modal kerja yang bebas? (kunci: Rp 20 jt).</p>
  <h4>Batas Cakupan</h4><p>Detail transisi ke sel penuh dibahas pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Jembatan nyata ke materi Buku 64. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Lini Alat Rumah Tangga (Pengurangan Rework)</h3></summary>
  <p><strong>Catatan:</strong> Menekan tingkat rework dari 8% menjadi 1,2% melalui poka-yoke dan built-in quality.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pemulihan output tanpa menambah jam kerja.</p>
  <h4>Poin bahasan</h4><p>Peningkatan mutu secara otomatis menaikkan kapasitas efektif pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan unit baik = total_unit x (rework_lama - rework_baru).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan 3 penyebab rework teratas. (2) Pasang pin pemandu dan sensor hitungan baut. (3) Jalankan successive check di 2 titik kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5.000 unit/minggu, pengurangan rework dari 8% ke 1,2% (+6,8% FPY) menyelamatkan 340 unit/minggu dari perbaikan ulang. Latihan: bila tiap perbaikan ulang memakan 15 menit, berapa jam kerja dihemat per minggu? (kunci: 340 x 15 / 60 = 85 jam/minggu).</p>
  <h4>Batas Cakupan</h4><p>Audit ISO 9001 penuh dibahas di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Bukti sinergi mutu dan balancing. Sumber: Groover (2022), Bab 20.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Menstabilkan Pergantian Shift (Pagi ke Sore)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kehilangan 25 menit produksi setiap kali pergantian shift terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur serah terima visual 5 menit di papan Andon.</p>
  <h4>Poin bahasan</h4><p>Pergantian shift tanpa protokol jelas membuat shift baru selalu bingung mulai dari mana.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat = (jeda_lama - jeda_baru) x 2 shift.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Isi status terakhir di papan hour-by-hour 5 menit sebelum bel berakhir. (2) Pastikan unit di semua stasiun dalam keadaan siap jalan. (3) Lakukan briefing singkat 3 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas jeda start shift dari 25 menit menjadi 5 menit (hemat 20 menit/shift = 40 menit/hari) pada T_c = 1 menit menambah 40 unit/hari (+10.000 unit/tahun). Latihan: bila 1 unit bernilai Rp 15 rb margin, berapa tambahan laba kotor tahunan? (kunci: Rp 150 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen SDM pergantian shift HR.</p>
  <h4>Keterkaitan</h4><p>Perbaikan praktis biaya nol. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Evaluasi ROI Total Proyek Line Balancing</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh penghematan tenaga kerja, ruang, rework, dan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan penutupan proyek 1 halaman yang meyakinkan direksi.</p>
  <h4>Poin bahasan</h4><p>Kombinasi perbaikan kecil di 4 area menghasilkan penghematan tahunan signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>ROI = (Manfaat_tahunan - Biaya_proyek) / Biaya_proyek x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan manfaat tenaga, rework, dan ruang per tahun. (2) Kurangkan biaya alat bantu dan tata ulang. (3) Bagi dengan biaya proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya proyek Rp 100 jt menghasilkan manfaat tahunan Rp 320 jt (tenaga Rp 180 jt + rework Rp 90 jt + ruang Rp 50 jt) sehingga ROI = 220% dan payback 3,75 bulan. Latihan: hitung payback dalam bulan jika manfaat tahunan Rp 240 jt dan biaya proyek Rp 60 jt (kunci: 3,0 bulan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Bukti bisnis lengkap keberhasilan proyek lini perakitan. Sumber: Groover (2022), Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Jembatan ke Buku 64 (Sel Manufaktur)</h2></summary>
<p><em>Catatan:</em> Menyatukan konsep lini perakitan serta menyiapkan transisi ke tata letak selular fleksibel.</p>
  <details>
  <summary><h3>A. Lima Prinsip Utama Assembly Line yang Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum waktu baku akurat, precedence bersih, balancing adil, built-in quality, dan standard work.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit kematangan lini eksisting memakai 5 pilar tersebut.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antara kecepatan mesin dan kenyamanan manusia adalah kunci irama tahan lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kematangan = (jumlah pilar aktif / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan T_wc berbasis WB akurat. (2) Pastikan E_b &gt;= 85% dan SI rendah. (3) Jalankan audit standard work dan FPY rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini yang sudah punya waktu baku (1), balancing (1), dan layout U (1) namun belum punya built-in quality (0) dan standard work (0) berada di skor 60%; fokuskan perbaikan di 2 pilar terakhir. Latihan: bila 4 dari 5 pilar berjalan baik, berapa persen kematangan lini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lean perusahaan secara menyeluruh (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Rangkuman inti seluruh isi Buku 63. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Lini Lurus Harus Dipecah Menjadi Sel U</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda-tanda lini klasik mulai kaku saat varian produk melonjak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi rasio waktu ganti model terhadap waktu jalan.</p>
  <h4>Poin bahasan</h4><p>Ketika changeover memakan &gt; 20% waktu shift, lini tunggal kaku sebaiknya dipecah menjadi beberapa sel keluarga produk (part family).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio changeover = Waktu_ganti_model / Waktu_efektif_shift x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kelompokkan produk berdasarkan kemiripan proses (Group Technology). (2) Evaluasi frekuensi pergantian model per shift. (3) Rujuk Buku 64 untuk merancang sel U.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 shift 450 menit kehilangan 110 menit untuk ganti model (24,4% waktu efektif), memecah menjadi 2 sel fokus menurunkan waktu ganti ke 20 menit (4,4%). Latihan: berapa menit kapasitas produksi pulih per shift dari pemangkasan 90 menit changeover? (kunci: 90 menit/shift).</p>
  <h4>Batas Cakupan</h4><p>Langkah detail pembentukan part family dan sel U dibahas penuh pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Transisi logis ke Blueprint Buku 64. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan ke Buku 65 (Stok Pengaman dan EOQ)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara lini perakitan stabil memangkas kebutuhan safety stock gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan stok bahan baku saat konsumsi lini makin terprediksi.</p>
  <h4>Poin bahasan</h4><p>Variabilitas laju konsumsi yang rendah memungkinkan gudang menjaga stok lebih tipis tanpa risiko kehabisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat stok (%) = (stok_lama - stok_baru) / stok_lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jaga output lini stabil sesuai T_c. (2) Kirim jadwal konsumsi harian rata ke tim inventaris. (3) Hitung ulang ROP dan safety stock di Buku 65.</p>
  <h4>Contoh &amp; latihan</h4><p>Menstabilkan variasi output harian dari +/-25% menjadi +/-5% memungkinkan penurunan stok pengaman bahan baku sebesar 60% (dari 5 hari menjadi 2 hari konsumsi). Latihan: bila konsumsi harian bernilai Rp 100 jt, berapa modal kerja yang bebas dari pengurangan 3 hari stok? (kunci: Rp 300 jt).</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap EOQ dan service level berada di Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 63 ke seluruh cabang Sistem Produksi. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Akhir Terpadu Buku 63</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan menghitung T_c, N_min, E_b, Balance Delay, SI, dan biaya/unit dalam satu kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca benar-benar menguasai alat analisis utama sebelum beralih buku.</p>
  <h4>Poin bahasan</h4><p>Satu kasus 5 stasiun yang bisa diselesaikan dalam 10 menit tanpa software khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = 60/Q; N_min = ceil(T_wc/T_c); E_b = T_wc/(N x T_c_aktual).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Target 30 unit/jam -> T_c = 2,0 menit. (2) Diberikan T_wc = 7,2 menit -> N_min = 4 stasiun. (3) Susunan beban [1,9; 1,8; 1,8; 1,7] -> hitung E_b, D, SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_c_aktual = 1,9 menit: E_b = 7,2 / (4 x 1,9) = 94,7%, Balance Delay = 5,3%, SI = akar(0 + 0,01 + 0,01 + 0,04) = 0,245 menit, output aktual = 31,6 unit/jam. Latihan: bila upah 1 operator Rp 35 rb/jam, berapa biaya tenaga kerja langsung per unit pada output 31,6 unit/jam? (kunci: 140 rb / 31,6 = Rp 4.430/unit).</p>
  <h4>Batas Cakupan</h4><p>Soal lanjutan sel manufaktur dimulai di Buku 64.</p>
  <h4>Keterkaitan</h4><p>Validasi akhir kompetensi pembaca Buku 63. Sumber: Groover (2022), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Sebelum Buku 64</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 5 kompetensi inti assembly line sudah tuntas dikuasai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kesiapan pembaca dalam menghitung waktu baku, menggambar precedence, balancing LCR/RPW, mengukur E_b/SI, dan menghitung dampak biaya.</p>
  <h4>Poin bahasan</h4><p>Pembaca yang tuntas 5/5 siap langsung memasuki dunia Group Technology dan U-Cell di Buku 64.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan = (kompetensi terpenuhi / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji diri hitung WN dan WB dari data stopwatch. (2) Uji diri balancing 6 elemen memakai RPW. (3) Uji diri hitung E_b, Balance Delay, dan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang menguasai 5/5 (100%) siap langsung memasuki Buku 64; bila baru 3/5 (60%), ulangi Bab 2, Bab 4, dan Bab 5. Latihan: bila 4 dari 5 kompetensi sudah tuntas, berapa persen kesiapan saat ini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 63.</p>
  <h4>Keterkaitan</h4><p>Transisi resmi ke Blueprint Buku 64. Sumber: Groover (2022), Bab 15 &amp; 17.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Groover, M. P. (2022).</strong> <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th ed.). Hoboken, NJ: Pearson. ISBN <code>978-0-13-751857-9</code>. <a href="https://www.pearson.com/en-us/pearsonplus/p/9780137518579">https://www.pearson.com/en-us/pearsonplus/p/9780137518579</a></li>
  <li><strong>Hopp, W. J., &amp; Spearman, M. L. (2008).</strong> <em>Factory Physics</em> (3rd ed.). Long Grove, IL: Waveland Press. ISBN <code>978-1-57766-739-1</code>. <a href="https://globalacademicsupply.co.uk/book/9781577667391">https://globalacademicsupply.co.uk/book/9781577667391</a></li>
  <li><strong>Heizer, J., Render, B., &amp; Munson, C. (2020).</strong> <em>Operations Management: Sustainability and Supply Chain Management</em> (13th ed., Global Edition). Harlow: Pearson. ISBN <code>978-1-292-29503-9</code>. <a href="https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/decision-science/Heizer-Operations-management-sypply-chain-management-13e.html">https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/decision-science/Heizer-Operations-management-sypply-chain-management-13e.html</a></li>
</ol>