<h1>Penjadwalan Proyek: PERT dan CPM</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / Rumpun 08. Matematika Terapan / Cabang 04. Jaringan, Proyek, dan Pemrograman Dinamis / Blueprint Buku 25.md.</p>

<p><strong>Sumber Utama Terverifikasi:</strong> <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

<h2>Daftar Bab Buku 25</h2>
<ol>
  <li>Bab 1: Gagasan penjadwalan proyek</li>
  <li>Bab 2: Menyusun daftar kegiatan</li>
  <li>Bab 3: Menggambar jaringan kerja</li>
  <li>Bab 4: Waktu mulai dan selesai tercepat</li>
  <li>Bab 5: Waktu mulai dan selesai terlambat</li>
  <li>Bab 6: Kelonggaran kegiatan</li>
  <li>Bab 7: Jalur kritis</li>
  <li>Bab 8: Umur proyek</li>
  <li>Bab 9: Penaksiran tiga waktu PERT</li>
  <li>Bab 10: Peluang selesai tepat waktu</li>
  <li>Bab 11: Tabel kegiatan proyek</li>
  <li>Bab 12: Mempercepat proyek</li>
  <li>Bab 13: Kesalahan umum PERT CPM</li>
  <li>Bab 14: Latihan jalur kritis</li>
  <li>Bab 15: Latihan penaksiran waktu</li>
  <li>Bab 16: Soal cerita pembangunan gudang</li>
  <li>Bab 17: Menaksir percepatan proyek</li>
  <li>Bab 18: Kajian kasus renovasi sekolah</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan penjadwalan proyek</h2></summary>

<p><strong>Catatan:</strong> Peran metode jalur kritis (CPM) dan evaluasi probabilistik (PERT) dalam manajemen proyek modern. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pengertian proyek dan keterbatasan sumber daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali aktivitas unik berbatas awal-akhir yang saling bergantung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian proyek dan keterbatasan sumber daya: Proyek: mulai t=0 hingga selesai T.</li>
    <li>Mengenali aktivitas unik berbatas awal-akhir yang saling bergantung.</li>
    <li>Contoh acuan: Pembangunan gudang terdiri dari 10 kegiatan berurutan mulai desain hingga serah terima.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyek: mulai t=0 hingga selesai T (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kegiatan proyek dari operasi harian yang berulang.</p>
  <ul>
    <li>Gunakan relasi Proyek: mulai t=0 hingga selesai T sesuai konteks pengertian proyek dan keterbatasan sumber daya.</li>
    <li>Jalankan langkah hitung: Pisahkan kegiatan proyek dari operasi harian yang berulang.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pembangunan gudang terdiri dari 10 kegiatan berurutan mulai desain hingga serah terima.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembangunan gudang terdiri dari 10 kegiatan berurutan mulai desain hingga serah terima.</p>
  <ul>
    <li>Sebutkan tiga karakteristik utama suatu proyek.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1A mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1A berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan CPM deterministik dan PERT probabilistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode sesuai tingkat kepastian durasi masing-masing kegiatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan CPM deterministik dan PERT probabilistik: CPM: 1 waktu pasti; PERT: 3 taksiran (a, m, b).</li>
    <li>Memilih metode sesuai tingkat kepastian durasi masing-masing kegiatan.</li>
    <li>Contoh acuan: Renovasi rutin memakai CPM, sedangkan pengembangan produk baru cocok memakai PERT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPM: 1 waktu pasti; PERT: 3 taksiran (a, m, b) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan CPM untuk proyek berulang dan PERT untuk riset/inovasi baru.</p>
  <ul>
    <li>Gunakan relasi CPM: 1 waktu pasti; PERT: 3 taksiran (a, m, b) sesuai konteks perbedaan cpm deterministik dan pert probabilistik.</li>
    <li>Jalankan langkah hitung: Gunakan CPM untuk proyek berulang dan PERT untuk riset/inovasi baru.</li>
    <li>Uji silang hasil numerik terhadap contoh: Renovasi rutin memakai CPM, sedangkan pengembangan produk baru cocok memakai PERT.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Renovasi rutin memakai CPM, sedangkan pengembangan produk baru cocok memakai PERT.</p>
  <ul>
    <li>Kapan keduanya digabungkan dalam satu proyek besar?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1B terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1B menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan pendahulu (precedence)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kegiatan mana yang wajib selesai sebelum kegiatan lain dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan pendahulu (precedence): A mendahului B (A → B).</li>
    <li>Mengidentifikasi kegiatan mana yang wajib selesai sebelum kegiatan lain dimulai.</li>
    <li>Contoh acuan: Pengecoran fondasi wajib selesai sebelum pemasangan rangka dinding dimulai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A mendahului B (A → B) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada ketergantungan melingkar (siklus).</p>
  <ul>
    <li>Gunakan relasi A mendahului B (A → B) sesuai konteks ketergantungan pendahulu (precedence).</li>
    <li>Jalankan langkah hitung: Pastikan tidak ada ketergantungan melingkar (siklus).</li>
    <li>Uji silang hasil numerik terhadap contoh: Pengecoran fondasi wajib selesai sebelum pemasangan rangka dinding dimulai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengecoran fondasi wajib selesai sebelum pemasangan rangka dinding dimulai.</p>
  <ul>
    <li>Berikan contoh dua kegiatan yang boleh berjalan paralel.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1C tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1C dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>D. Peran bagan Gantt dibanding jaringan kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan jaringan panah dalam menampilkan hubungan sebab-akibat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bagan Gantt dibanding jaringan kerja: Gantt: batang waktu; Jaringan: relasi dependensi.</li>
    <li>Menjelaskan keunggulan jaringan panah dalam menampilkan hubungan sebab-akibat.</li>
    <li>Contoh acuan: Bagan Gantt mudah dibaca mandor, sedangkan jaringan kerja memudahkan perhitungan slack.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gantt: batang waktu; Jaringan: relasi dependensi (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan jaringan untuk menghitung jalur kritis lalu Gantt untuk presentasi.</p>
  <ul>
    <li>Gunakan relasi Gantt: batang waktu; Jaringan: relasi dependensi sesuai konteks peran bagan gantt dibanding jaringan kerja.</li>
    <li>Jalankan langkah hitung: Gunakan jaringan untuk menghitung jalur kritis lalu Gantt untuk presentasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Bagan Gantt mudah dibaca mandor, sedangkan jaringan kerja memudahkan perhitungan slack.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bagan Gantt mudah dibaca mandor, sedangkan jaringan kerja memudahkan perhitungan slack.</p>
  <ul>
    <li>Mengapa perubahan satu tugas sulit dilacak hanya dari bagan Gantt polos?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1D dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1D memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>E. Peta langkah penjadwalan proyek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum urutan dari daftar tugas, forward/backward pass, jalur kritis, hingga crashing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta langkah penjadwalan proyek: Daftar → Graf → ES/EF/LS/LF → Jalur Kritis.</li>
    <li>Merangkum urutan dari daftar tugas, forward/backward pass, jalur kritis, hingga crashing.</li>
    <li>Contoh acuan: Lanjut ke penyusunan daftar kegiatan pada Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar → Graf → ES/EF/LS/LF → Jalur Kritis (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan alur lima tahap di setiap proyek baru.</p>
  <ul>
    <li>Gunakan relasi Daftar → Graf → ES/EF/LS/LF → Jalur Kritis sesuai konteks peta langkah penjadwalan proyek.</li>
    <li>Jalankan langkah hitung: Gunakan alur lima tahap di setiap proyek baru.</li>
    <li>Uji silang hasil numerik terhadap contoh: Lanjut ke penyusunan daftar kegiatan pada Bab 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjut ke penyusunan daftar kegiatan pada Bab 2.</p>
  <ul>
    <li>Lanjut ke daftar kegiatan pada Bab 2.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1E mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1E berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Menyusun daftar kegiatan</h2></summary>

<p><strong>Catatan:</strong> Memecah proyek menjadi Work Breakdown Structure (WBS), menetapkan kode, pendahulu langsung, dan durasi. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Struktur pemecahan pekerjaan (WBS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah proyek besar menjadi paket tugas kecil yang mudah diukur dan dipimpin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur pemecahan pekerjaan (WBS): Proyek → Fase → Kegiatan A..Z.</li>
    <li>Memecah proyek besar menjadi paket tugas kecil yang mudah diukur dan dipimpin.</li>
    <li>Contoh acuan: Proyek gudang dipecah menjadi 4 fase: izin, struktur, utilitas, dan penyelesaian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyek → Fase → Kegiatan A..Z (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan pemecahan pada tingkat yang memiliki penanggung jawab jelas.</p>
  <ul>
    <li>Gunakan relasi Proyek → Fase → Kegiatan A..Z sesuai konteks struktur pemecahan pekerjaan (wbs).</li>
    <li>Jalankan langkah hitung: Hentikan pemecahan pada tingkat yang memiliki penanggung jawab jelas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek gudang dipecah menjadi 4 fase: izin, struktur, utilitas, dan penyelesaian.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek gudang dipecah menjadi 4 fase: izin, struktur, utilitas, dan penyelesaian.</p>
  <ul>
    <li>Tentukan 3 kegiatan utama dalam fase struktur.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2A terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2A menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan pendahulu langsung (immediate predecessor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat hanya prasyarat terdekat, bukan semua leluhur tak langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan pendahulu langsung (immediate predecessor): A→B dan B→C cukup ditulis C: pred B.</li>
    <li>Mencatat hanya prasyarat terdekat, bukan semua leluhur tak langsung.</li>
    <li>Contoh acuan: Jika fondasi mendahului dinding dan dinding mendahului atap, atap cukup menulis 'pred: dinding'.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A→B dan B→C cukup ditulis C: pred B (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkas panah redundan agar diagram tetap bersih.</p>
  <ul>
    <li>Gunakan relasi A→B dan B→C cukup ditulis C: pred B sesuai konteks menetapkan pendahulu langsung (immediate predecessor).</li>
    <li>Jalankan langkah hitung: Pangkas panah redundan agar diagram tetap bersih.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika fondasi mendahului dinding dan dinding mendahului atap, atap cukup menulis 'pred: dinding'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fondasi mendahului dinding dan dinding mendahului atap, atap cukup menulis 'pred: dinding'.</p>
  <ul>
    <li>Mengapa menulis 'pred: fondasi, dinding' membuat gambar terlalu ramai?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2B tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2B dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>C. Menetapkan durasi kerja realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan satuan waktu konsisten (hari kerja atau minggu) untuk seluruh tugas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan durasi kerja realistis: d_i &gt; 0 dalam satu satuan sama.</li>
    <li>Menentukan satuan waktu konsisten (hari kerja atau minggu) untuk seluruh tugas.</li>
    <li>Contoh acuan: Jangan mencampur satu kegiatan dalam minggu (2 minggu) dan lainnya dalam hari (10 hari).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d_i di atas  0 dalam satu satuan sama (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan hari libur kerja hanya bila menggunakan jadwal kalender.</p>
  <ul>
    <li>Gunakan relasi d_i &gt; 0 dalam satu satuan sama sesuai konteks menetapkan durasi kerja realistis.</li>
    <li>Jalankan langkah hitung: Sertakan hari libur kerja hanya bila menggunakan jadwal kalender.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jangan mencampur satu kegiatan dalam minggu (2 minggu) dan lainnya dalam hari (10 hari).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jangan mencampur satu kegiatan dalam minggu (2 minggu) dan lainnya dalam hari (10 hari).</p>
  <ul>
    <li>Konversikan seluruh daftar kegiatan ke satuan hari kerja.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2C dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2C memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>D. Menangani tonggak capaian (milestone)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kegiatan berdurasi nol untuk menandai persetujuan penting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangani tonggak capaian (milestone): Milestone: d = 0.</li>
    <li>Menggunakan kegiatan berdurasi nol untuk menandai persetujuan penting.</li>
    <li>Contoh acuan: Persetujuan desain oleh klien berdurasi 0 hari sebagai gerbang sebelum beli bahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Milestone: d = 0 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang milestone pada titik izin resmi atau pembayaran termin.</p>
  <ul>
    <li>Gunakan relasi Milestone: d = 0 sesuai konteks menangani tonggak capaian (milestone).</li>
    <li>Jalankan langkah hitung: Pasang milestone pada titik izin resmi atau pembayaran termin.</li>
    <li>Uji silang hasil numerik terhadap contoh: Persetujuan desain oleh klien berdurasi 0 hari sebagai gerbang sebelum beli bahan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Persetujuan desain oleh klien berdurasi 0 hari sebagai gerbang sebelum beli bahan.</p>
  <ul>
    <li>Berikan dua contoh milestone dalam proyek perangkat lunak.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2D mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2D berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>E. Validasi tabel kegiatan sebelum menggambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap pendahulu benar-benar terdaftar di kolom kode kegiatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi tabel kegiatan sebelum menggambar: Cek tidak ada referensi hilang atau siklus.</li>
    <li>Memastikan setiap pendahulu benar-benar terdaftar di kolom kode kegiatan.</li>
    <li>Contoh acuan: Tabel bersih 7 kegiatan siap diubah menjadi diagram kerja di Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tidak ada referensi hilang atau siklus (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 2 sebelum menggambar jaringan AON/AOA di Bab 3.</p>
  <ul>
    <li>Gunakan relasi Cek tidak ada referensi hilang atau siklus sesuai konteks validasi tabel kegiatan sebelum menggambar.</li>
    <li>Jalankan langkah hitung: Tutup Bab 2 sebelum menggambar jaringan AON/AOA di Bab 3.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tabel bersih 7 kegiatan siap diubah menjadi diagram kerja di Bab 3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel bersih 7 kegiatan siap diubah menjadi diagram kerja di Bab 3.</p>
  <ul>
    <li>Lanjut ke menggambar jaringan kerja di Bab 3.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2E terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2E menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Menggambar jaringan kerja</h2></summary>

<p><strong>Catatan:</strong> Perbandingan notasi Activity-on-Node (AON) dan Activity-on-Arrow (AOA) beserta tata letak kiri ke kanan. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Diagram Activity-on-Node (AON)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan setiap kegiatan di dalam kotak simpul dan hubungan di panah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram Activity-on-Node (AON): Kotak = kegiatan; Panah = dependensi.</li>
    <li>Menempatkan setiap kegiatan di dalam kotak simpul dan hubungan di panah.</li>
    <li>Contoh acuan: Kotak A berisi kode, durasi, ES, EF, LS, LF, dan slack sekaligus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kotak = kegiatan; Panah = dependensi (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan AON sebagai standar utama karena tidak memerlukan dummy activity.</p>
  <ul>
    <li>Gunakan relasi Kotak = kegiatan; Panah = dependensi sesuai konteks diagram activity-on-node (aon).</li>
    <li>Jalankan langkah hitung: Gunakan AON sebagai standar utama karena tidak memerlukan dummy activity.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kotak A berisi kode, durasi, ES, EF, LS, LF, dan slack sekaligus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kotak A berisi kode, durasi, ES, EF, LS, LF, dan slack sekaligus.</p>
  <ul>
    <li>Mengapa perangkat lunak proyek modern hampir semuanya memakai AON?</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3A tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3A dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>B. Diagram Activity-on-Arrow (AOA) &amp; dummy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali notasi klasik di mana panah mewakili tugas dan simpul adalah kejadian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram Activity-on-Arrow (AOA) &amp; dummy: Dummy: panah putus-putus berdurasi 0.</li>
    <li>Mengenali notasi klasik di mana panah mewakili tugas dan simpul adalah kejadian.</li>
    <li>Contoh acuan: Pada AOA, aktivitas paralel A dan B menuju C memerlukan dummy untuk keunikan identitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dummy: panah putus-putus berdurasi 0 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dummy hanya bila dua kegiatan berbagi kejadian awal dan akhir sama.</p>
  <ul>
    <li>Gunakan relasi Dummy: panah putus-putus berdurasi 0 sesuai konteks diagram activity-on-arrow (aoa) &amp; dummy.</li>
    <li>Jalankan langkah hitung: Gunakan dummy hanya bila dua kegiatan berbagi kejadian awal dan akhir sama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada AOA, aktivitas paralel A dan B menuju C memerlukan dummy untuk keunikan identitas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada AOA, aktivitas paralel A dan B menuju C memerlukan dummy untuk keunikan identitas.</p>
  <ul>
    <li>Kapan diagram AOA wajib memakai aktivitas dummy?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3B dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3B memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>C. Menambah simpul Mulai dan Selesai tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh jaringan dimulai dari satu titik Start dan berakhir di satu Finish.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah simpul Mulai dan Selesai tunggal: Start (d=0) → tugas awal; tugas akhir → Finish (d=0).</li>
    <li>Memastikan seluruh jaringan dimulai dari satu titik Start dan berakhir di satu Finish.</li>
    <li>Contoh acuan: Dua tugas awal A dan B sama-sama dihubungkan keluar dari kotak Start.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Start (d=0) → tugas awal; tugas akhir → Finish (d=0) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari cabang menggantung tanpa sambungan ke simpul Finish.</p>
  <ul>
    <li>Gunakan relasi Start (d=0) → tugas awal; tugas akhir → Finish (d=0) sesuai konteks menambah simpul mulai dan selesai tunggal.</li>
    <li>Jalankan langkah hitung: Hindari cabang menggantung tanpa sambungan ke simpul Finish.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua tugas awal A dan B sama-sama dihubungkan keluar dari kotak Start.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua tugas awal A dan B sama-sama dihubungkan keluar dari kotak Start.</p>
  <ul>
    <li>Cek gambar Anda tidak memiliki simpul tanpa panah masuk kecuali Start.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3C mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3C berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>D. Aturan tata letak asiklik kiri ke kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar aliran waktu dari kiri ke kanan agar bebas dari garis bersilang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan tata letak asiklik kiri ke kanan: Semua panah mengarah maju.</li>
    <li>Menggambar aliran waktu dari kiri ke kanan agar bebas dari garis bersilang.</li>
    <li>Contoh acuan: Menempatkan Start di kiri dan Finish di kanan mempercepat perhitungan forward pass.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua panah mengarah maju (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan topologis agar proyek mudah dibaca sekilas.</p>
  <ul>
    <li>Gunakan relasi Semua panah mengarah maju sesuai konteks aturan tata letak asiklik kiri ke kanan.</li>
    <li>Jalankan langkah hitung: Gunakan urutan topologis agar proyek mudah dibaca sekilas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menempatkan Start di kiri dan Finish di kanan mempercepat perhitungan forward pass.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempatkan Start di kiri dan Finish di kanan mempercepat perhitungan forward pass.</p>
  <ul>
    <li>Susun ulang dua kotak yang menyebabkan panah melangkah mundur.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3D terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3D menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan akhir topologi graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan graf bersifat Directed Acyclic Graph (DAG) sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan akhir topologi graf: Syarat mutlak PERT/CPM: bebas siklus.</li>
    <li>Memastikan graf bersifat Directed Acyclic Graph (DAG) sempurna.</li>
    <li>Contoh acuan: Jaringan tanpa siklus menjamin seluruh nilai ES/EF dapat dihitung satu kali lewat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak PERT/CPM: bebas siklus (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke hitungan maju (forward pass) di Bab 4.</p>
  <ul>
    <li>Gunakan relasi Syarat mutlak PERT/CPM: bebas siklus sesuai konteks pemeriksaan akhir topologi graf.</li>
    <li>Jalankan langkah hitung: Lanjut ke hitungan maju (forward pass) di Bab 4.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jaringan tanpa siklus menjamin seluruh nilai ES/EF dapat dihitung satu kali lewat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan tanpa siklus menjamin seluruh nilai ES/EF dapat dihitung satu kali lewat.</p>
  <ul>
    <li>Lanjut ke waktu mulai dan selesai tercepat di Bab 4.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3E tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3E dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Waktu mulai dan selesai tercepat</h2></summary>

<p><strong>Catatan:</strong> Menjalankan perhitungan maju (forward pass) untuk memperoleh ES, EF, dan durasi total proyek T. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pengertian Earliest Start (ES) dan Finish (EF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan waktu paling awal suatu kegiatan bisa dimulai dan selesai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian Earliest Start (ES) dan Finish (EF): EF_i = ES_i + d_i.</li>
    <li>Menetapkan waktu paling awal suatu kegiatan bisa dimulai dan selesai.</li>
    <li>Contoh acuan: Kegiatan A (d=4 hari) yang mulai di t=0 selesai paling cepat pada EF = 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EF_i = ES_i + d_i (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari simpul Start dengan ES = 0.</p>
  <ul>
    <li>Gunakan relasi EF_i = ES_i + d_i sesuai konteks pengertian earliest start (es) dan finish (ef).</li>
    <li>Jalankan langkah hitung: Mulai dari simpul Start dengan ES = 0.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kegiatan A (d=4 hari) yang mulai di t=0 selesai paling cepat pada EF = 4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kegiatan A (d=4 hari) yang mulai di t=0 selesai paling cepat pada EF = 4.</p>
  <ul>
    <li>Mengapa aturan konvensi ES mulai dari 0 lebih praktis dari 1?</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4A dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4A memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>B. Aturan nilai maksimum pada titik temu (merge)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil nilai EF terbesar dari seluruh pendahulu langsung sebagai ES.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan nilai maksimum pada titik temu (merge): ES_j = max_{i ∈ pred(j)} EF_i.</li>
    <li>Mengambil nilai EF terbesar dari seluruh pendahulu langsung sebagai ES.</li>
    <li>Contoh acuan: Jika A selesai hari ke-4 dan B selesai hari ke-7, maka C baru boleh mulai pada hari ke-7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ES_j = max_{i ∈ pred(j)} EF_i (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kegiatan tidak boleh dimulai sebelum semua prasyaratnya rampung.</p>
  <ul>
    <li>Gunakan relasi ES_j = max_{i ∈ pred(j)} EF_i sesuai konteks aturan nilai maksimum pada titik temu (merge).</li>
    <li>Jalankan langkah hitung: Kegiatan tidak boleh dimulai sebelum semua prasyaratnya rampung.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika A selesai hari ke-4 dan B selesai hari ke-7, maka C baru boleh mulai pada hari ke-7.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A selesai hari ke-4 dan B selesai hari ke-7, maka C baru boleh mulai pada hari ke-7.</p>
  <ul>
    <li>Hitung ES_C jika A selesai hari ke-9 dan B tetap hari ke-7.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4B mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4B berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>C. Menelusuri forward pass proyek 6 kegiatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi ES dan EF berurutan dari Start hingga Finish.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menelusuri forward pass proyek 6 kegiatan: Isi simpul hanya bila semua pred sudah selesai.</li>
    <li>Mengisi ES dan EF berurutan dari Start hingga Finish.</li>
    <li>Contoh acuan: Proyek A(4), B(6), C(pred A, 5), D(pred B, 3) memberi selesai proyek pada max(9, 9) = 9 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isi simpul hanya bila semua pred sudah selesai (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat nilai EF tertinggi pada simpul Finish sebagai umur proyek T.</p>
  <ul>
    <li>Gunakan relasi Isi simpul hanya bila semua pred sudah selesai sesuai konteks menelusuri forward pass proyek 6 kegiatan.</li>
    <li>Jalankan langkah hitung: Catat nilai EF tertinggi pada simpul Finish sebagai umur proyek T.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek A(4), B(6), C(pred A, 5), D(pred B, 3) memberi selesai proyek pada max(9, 9) = 9 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek A(4), B(6), C(pred A, 5), D(pred B, 3) memberi selesai proyek pada max(9, 9) = 9 hari.</p>
  <ul>
    <li>Tambahkan kegiatan E(pred C,D, 2) dan perbarui T.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4C terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4C menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan total durasi proyek T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil EF terbesar di simpul penutup Finish.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan total durasi proyek T: T_proyek = EF(Finish).</li>
    <li>Mengambil EF terbesar di simpul penutup Finish.</li>
    <li>Contoh acuan: Durasi total proyek 14 hari berarti proyek tidak bisa tuntas sebelum hari ke-14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_proyek = EF(Finish) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan angka T sebagai titik tolak perhitungan mundur (backward pass).</p>
  <ul>
    <li>Gunakan relasi T_proyek = EF(Finish) sesuai konteks menentukan total durasi proyek t.</li>
    <li>Jalankan langkah hitung: Gunakan angka T sebagai titik tolak perhitungan mundur (backward pass).</li>
    <li>Uji silang hasil numerik terhadap contoh: Durasi total proyek 14 hari berarti proyek tidak bisa tuntas sebelum hari ke-14.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Durasi total proyek 14 hari berarti proyek tidak bisa tuntas sebelum hari ke-14.</p>
  <ul>
    <li>Apa pengaruh penambahan tugas paralel berdurasi pendek terhadap T?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4D tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4D dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>E. Validasi cepat forward pass</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap panah (i,j) memenuhi EF_i ≤ ES_j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi cepat forward pass: Tidak ada tugas dimulai sebelum prasyarat tuntas.</li>
    <li>Memastikan setiap panah (i,j) memenuhi EF_i ≤ ES_j.</li>
    <li>Contoh acuan: Pemeriksaan lima detik ini menangkap kesalahan memilih min alih-alih max.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada tugas dimulai sebelum prasyarat tuntas (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke perhitungan mundur di Bab 5.</p>
  <ul>
    <li>Gunakan relasi Tidak ada tugas dimulai sebelum prasyarat tuntas sesuai konteks validasi cepat forward pass.</li>
    <li>Jalankan langkah hitung: Lanjut ke perhitungan mundur di Bab 5.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pemeriksaan lima detik ini menangkap kesalahan memilih min alih-alih max.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan lima detik ini menangkap kesalahan memilih min alih-alih max.</p>
  <ul>
    <li>Lanjut ke waktu mulai dan selesai terlambat di Bab 5.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4E dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4E memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Waktu mulai dan selesai terlambat</h2></summary>

<p><strong>Catatan:</strong> Menjalankan perhitungan mundur (backward pass) untuk memperoleh LF dan LS tanpa menunda selesai proyek. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pengertian Latest Finish (LF) dan Start (LS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas waktu paling lambat kegiatan boleh selesai dan dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian Latest Finish (LF) dan Start (LS): LS_i = LF_i - d_i.</li>
    <li>Menghitung batas waktu paling lambat kegiatan boleh selesai dan dimulai.</li>
    <li>Contoh acuan: Jika T = 14 dan tugas F berdurasi 3, maka LS_F = 14 - 3 = 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LS_i = LF_i - d_i (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Awali dari simpul Finish dengan menetapkan LF = T_proyek.</p>
  <ul>
    <li>Gunakan relasi LS_i = LF_i - d_i sesuai konteks pengertian latest finish (lf) dan start (ls).</li>
    <li>Jalankan langkah hitung: Awali dari simpul Finish dengan menetapkan LF = T_proyek.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika T = 14 dan tugas F berdurasi 3, maka LS_F = 14 - 3 = 11.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika T = 14 dan tugas F berdurasi 3, maka LS_F = 14 - 3 = 11.</p>
  <ul>
    <li>Mengapa menunda F melewati hari ke-11 langsung menunda selesai proyek?</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5A mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5A berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>B. Aturan nilai minimum pada percabangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil nilai LS terkecil dari semua kegiatan penerus langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan nilai minimum pada percabangan: LF_i = min_{j ∈ succ(i)} LS_j.</li>
    <li>Mengambil nilai LS terkecil dari semua kegiatan penerus langsung.</li>
    <li>Contoh acuan: Jika C mulai paling lambat hari ke-8 dan D hari ke-6, maka B wajib selesai paling lambat hari ke-6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LF_i = min_{j ∈ succ(i)} LS_j (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kegiatan sebelum penerus paling ketat harus mulai.</p>
  <ul>
    <li>Gunakan relasi LF_i = min_{j ∈ succ(i)} LS_j sesuai konteks aturan nilai minimum pada percabangan.</li>
    <li>Jalankan langkah hitung: Selesaikan kegiatan sebelum penerus paling ketat harus mulai.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika C mulai paling lambat hari ke-8 dan D hari ke-6, maka B wajib selesai paling lambat hari ke-6.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika C mulai paling lambat hari ke-8 dan D hari ke-6, maka B wajib selesai paling lambat hari ke-6.</p>
  <ul>
    <li>Hitung LF_B jika D bergeser ke LS = 5.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5B terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5B menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>C. Menelusuri backward pass proyek 6 kegiatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi LF dan LS mundur dari Finish kembali menuju Start.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menelusuri backward pass proyek 6 kegiatan: Isi simpul hanya bila semua penerus sudah selesai.</li>
    <li>Mengisi LF dan LS mundur dari Finish kembali menuju Start.</li>
    <li>Contoh acuan: Mendapat LS(Start) = 0 adalah bukti kuat bahwa forward dan backward pass konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isi simpul hanya bila semua penerus sudah selesai (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan simpul Start kembali berakhir di LS = 0.</p>
  <ul>
    <li>Gunakan relasi Isi simpul hanya bila semua penerus sudah selesai sesuai konteks menelusuri backward pass proyek 6 kegiatan.</li>
    <li>Jalankan langkah hitung: Pastikan simpul Start kembali berakhir di LS = 0.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mendapat LS(Start) = 0 adalah bukti kuat bahwa forward dan backward pass konsisten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mendapat LS(Start) = 0 adalah bukti kuat bahwa forward dan backward pass konsisten.</p>
  <ul>
    <li>Lakukan koreksi segera bila LS(Start) bernilai negatif atau positif.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5C tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5C dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>D. Menghadapi batas tenggat lebih ketat dari T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami munculnya LS negatif ketika tenggat kontrak D_kontrak &lt; T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghadapi batas tenggat lebih ketat dari T: Jika LF(Finish) = D_kontrak &lt; T ⇒ LS &lt; 0.</li>
    <li>Memahami munculnya LS negatif ketika tenggat kontrak D_kontrak &lt; T.</li>
    <li>Contoh acuan: Jika proyek 14 hari diminta tuntas 12 hari, slack jalur kritis menjadi -2 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika LF(Finish) = D_kontrak di bawah  T ⇒ LS di bawah  0 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda minus menunjukkan jumlah hari proyek harus dipercepat.</p>
  <ul>
    <li>Gunakan relasi Jika LF(Finish) = D_kontrak &lt; T ⇒ LS &lt; 0 sesuai konteks menghadapi batas tenggat lebih ketat dari t.</li>
    <li>Jalankan langkah hitung: Tanda minus menunjukkan jumlah hari proyek harus dipercepat.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika proyek 14 hari diminta tuntas 12 hari, slack jalur kritis menjadi -2 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika proyek 14 hari diminta tuntas 12 hari, slack jalur kritis menjadi -2 hari.</p>
  <ul>
    <li>Strategi apa yang dipakai untuk menghapus slack negatif?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5D dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5D memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>E. Validasi cepat backward pass</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap panah (i,j) memenuhi LF_i ≤ LS_j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi cepat backward pass: Pastikan LS_i ≤ LF_i di setiap kotak.</li>
    <li>Memastikan setiap panah (i,j) memenuhi LF_i ≤ LS_j.</li>
    <li>Contoh acuan: Pemeriksaan ganda mencegah kekeliruan memilih max saat melangkah mundur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan LS_i ≤ LF_i di setiap kotak (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke perhitungan kelonggaran (slack) di Bab 6.</p>
  <ul>
    <li>Gunakan relasi Pastikan LS_i ≤ LF_i di setiap kotak sesuai konteks validasi cepat backward pass.</li>
    <li>Jalankan langkah hitung: Lanjut ke perhitungan kelonggaran (slack) di Bab 6.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pemeriksaan ganda mencegah kekeliruan memilih max saat melangkah mundur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan ganda mencegah kekeliruan memilih max saat melangkah mundur.</p>
  <ul>
    <li>Lanjut ke kelonggaran kegiatan di Bab 6.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5E mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5E berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kelonggaran kegiatan</h2></summary>

<p><strong>Catatan:</strong> Menghitung total float (slack) dan free float untuk fleksibilitas penjadwalan sumber daya. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Rumus total slack (total float)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur ruang tunda maksimum kegiatan tanpa menggeser tanggal selesai proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus total slack (total float): TF = LS - ES = LF - EF.</li>
    <li>Mengukur ruang tunda maksimum kegiatan tanpa menggeser tanggal selesai proyek.</li>
    <li>Contoh acuan: Tugas ber-ES=2, LS=5 memiliki total slack TF = 3 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TF = LS - ES = LF - EF (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua rumus selalu menghasilkan angka identik.</p>
  <ul>
    <li>Gunakan relasi TF = LS - ES = LF - EF sesuai konteks rumus total slack (total float).</li>
    <li>Jalankan langkah hitung: Periksa kedua rumus selalu menghasilkan angka identik.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tugas ber-ES=2, LS=5 memiliki total slack TF = 3 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tugas ber-ES=2, LS=5 memiliki total slack TF = 3 hari.</p>
  <ul>
    <li>Apakah tugas ber-TF=0 selalu berada di jalur kritis?</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6A terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6A menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>B. Rumus free slack (free float)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur ruang tunda kegiatan tanpa menunda ES kegiatan penerusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus free slack (free float): FF_i = min_{j ∈ succ(i)} ES_j - EF_i.</li>
    <li>Mengukur ruang tunda kegiatan tanpa menunda ES kegiatan penerusnya.</li>
    <li>Contoh acuan: Jika tugas B selesai EF=4 dan penerus C mulai ES=6, maka FF_B = 2 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FF_i = min_{j ∈ succ(i)} ES_j - EF_i (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai FF selalu lebih kecil atau sama dengan TF.</p>
  <ul>
    <li>Gunakan relasi FF_i = min_{j ∈ succ(i)} ES_j - EF_i sesuai konteks rumus free slack (free float).</li>
    <li>Jalankan langkah hitung: Nilai FF selalu lebih kecil atau sama dengan TF.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika tugas B selesai EF=4 dan penerus C mulai ES=6, maka FF_B = 2 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tugas B selesai EF=4 dan penerus C mulai ES=6, maka FF_B = 2 hari.</p>
  <ul>
    <li>Bedakan FF dan TF saat menggeser jadwal tukang bangunan.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6B tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6B dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>C. Efek berantai penggunaan total slack</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dua tugas berurutan saling berbagi total slack yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek berantai penggunaan total slack: Menunda tugas pertama memakan slack penerusnya.</li>
    <li>Menunjukkan dua tugas berurutan saling berbagi total slack yang sama.</li>
    <li>Contoh acuan: Jika A dan B sama-sama punya TF=3 lalu A ditunda 2 hari, sisa TF B tinggal 1 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menunda tugas pertama memakan slack penerusnya (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan free slack bila ingin menunda tanpa mengganggu tugas sebelah.</p>
  <ul>
    <li>Gunakan relasi Menunda tugas pertama memakan slack penerusnya sesuai konteks efek berantai penggunaan total slack.</li>
    <li>Jalankan langkah hitung: Gunakan free slack bila ingin menunda tanpa mengganggu tugas sebelah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika A dan B sama-sama punya TF=3 lalu A ditunda 2 hari, sisa TF B tinggal 1 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A dan B sama-sama punya TF=3 lalu A ditunda 2 hari, sisa TF B tinggal 1 hari.</p>
  <ul>
    <li>Mengapa penting mencatat sisa slack tiap minggu?</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6C dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6C memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>D. Memanfaatkan slack untuk perataan tenaga kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser kegiatan non-kritis agar beban pekerja harian lebih merata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanfaatkan slack untuk perataan tenaga kerja: Resource leveling memakai TF tanpa mengubah T.</li>
    <li>Menggeser kegiatan non-kritis agar beban pekerja harian lebih merata.</li>
    <li>Contoh acuan: Meratakan 2 tugas non-kritis memangkas puncak kebutuhan pekerja dari 10 menjadi 6 orang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resource leveling memakai TF tanpa mengubah T (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan menggeser tugas ber-FF besar terlebih dahulu.</p>
  <ul>
    <li>Gunakan relasi Resource leveling memakai TF tanpa mengubah T sesuai konteks memanfaatkan slack untuk perataan tenaga kerja.</li>
    <li>Jalankan langkah hitung: Prioritaskan menggeser tugas ber-FF besar terlebih dahulu.</li>
    <li>Uji silang hasil numerik terhadap contoh: Meratakan 2 tugas non-kritis memangkas puncak kebutuhan pekerja dari 10 menjadi 6 orang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Meratakan 2 tugas non-kritis memangkas puncak kebutuhan pekerja dari 10 menjadi 6 orang.</p>
  <ul>
    <li>Bagaimana menjaga agar tugas tidak berubah menjadi jalur kritis baru?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6D mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6D berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan tanda slack</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan slack positif (aman), nol (kritis), dan negatif (terlambat).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan tanda slack: TF &gt; 0 fleksibel; TF = 0 kritis; TF &lt; 0 terlambat.</li>
    <li>Menafsirkan slack positif (aman), nol (kritis), dan negatif (terlambat).</li>
    <li>Contoh acuan: Daftar tugas ber-slack nol langsung membentuk jalur kritis Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TF di atas  0 fleksibel; TF = 0 kritis; TF di bawah  0 terlambat (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke identifikasi jalur kritis di Bab 7.</p>
  <ul>
    <li>Gunakan relasi TF &gt; 0 fleksibel; TF = 0 kritis; TF &lt; 0 terlambat sesuai konteks ringkasan tanda slack.</li>
    <li>Jalankan langkah hitung: Lanjut ke identifikasi jalur kritis di Bab 7.</li>
    <li>Uji silang hasil numerik terhadap contoh: Daftar tugas ber-slack nol langsung membentuk jalur kritis Bab 7.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar tugas ber-slack nol langsung membentuk jalur kritis Bab 7.</p>
  <ul>
    <li>Lanjut ke jalur kritis di Bab 7.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6E terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6E menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Jalur kritis</h2></summary>

<p><strong>Catatan:</strong> Mengidentifikasi critical path sebagai rantai tugas terpanjang tanpa ruang tunda yang menentukan umur proyek. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Definisi jalur kritis (critical path)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan seluruh rangkaian kegiatan ber-slack nol dari Start ke Finish.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jalur kritis (critical path): Semua simpul TF = 0 terhubung Start→Finish.</li>
    <li>Mengumpulkan seluruh rangkaian kegiatan ber-slack nol dari Start ke Finish.</li>
    <li>Contoh acuan: Pada proyek 14 hari, rantai A(4)→C(6)→F(4) berjumlah tepat 14 hari dan seluruhnya ber-TF=0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua simpul TF = 0 terhubung Start→Finish (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan durasi seluruh tugas di jalur kritis dan cocokkan dengan T.</p>
  <ul>
    <li>Gunakan relasi Semua simpul TF = 0 terhubung Start→Finish sesuai konteks definisi jalur kritis (critical path).</li>
    <li>Jalankan langkah hitung: Jumlahkan durasi seluruh tugas di jalur kritis dan cocokkan dengan T.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada proyek 14 hari, rantai A(4)→C(6)→F(4) berjumlah tepat 14 hari dan seluruhnya ber-TF=0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada proyek 14 hari, rantai A(4)→C(6)→F(4) berjumlah tepat 14 hari dan seluruhnya ber-TF=0.</p>
  <ul>
    <li>Buktikan jalur lain pasti berjumlah &lt; 14 hari.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7A tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7A dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>B. Jalur kritis ganda (multiple critical paths)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari sebuah proyek dapat memiliki dua rantai paralel sama panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur kritis ganda (multiple critical paths): Dua atau lebih rantai mencapai max T.</li>
    <li>Menyadari sebuah proyek dapat memiliki dua rantai paralel sama panjang.</li>
    <li>Contoh acuan: Proyek dengan dua jalur paralel sama-sama 14 hari memiliki risiko keterlambatan lebih tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua atau lebih rantai mencapai max T (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Awasi seluruh jalur kritis secara serentak karena penundaan di salah satunya menggeser proyek.</p>
  <ul>
    <li>Gunakan relasi Dua atau lebih rantai mencapai max T sesuai konteks jalur kritis ganda (multiple critical paths).</li>
    <li>Jalankan langkah hitung: Awasi seluruh jalur kritis secara serentak karena penundaan di salah satunya menggeser proyek.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek dengan dua jalur paralel sama-sama 14 hari memiliki risiko keterlambatan lebih tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek dengan dua jalur paralel sama-sama 14 hari memiliki risiko keterlambatan lebih tinggi.</p>
  <ul>
    <li>Apa akibatnya bila manajer hanya mempercepat salah satu jalur kritis?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7B dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7B memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali jalur hampir kritis (near-critical)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menandai jalur non-kritis ber-slack tipis (1–2 hari) yang rawan menjadi kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali jalur hampir kritis (near-critical): Near-critical: 0 &lt; TF ≤ 2 hari.</li>
    <li>Menandai jalur non-kritis ber-slack tipis (1–2 hari) yang rawan menjadi kritis.</li>
    <li>Contoh acuan: Jalur 13 hari (TF=1) langsung mengambil alih posisi kritis jika terlambat 2 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Near-critical: 0 di bawah  TF ≤ 2 hari (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau ketat tugas hampir kritis agar tidak menyalip jalur utama.</p>
  <ul>
    <li>Gunakan relasi Near-critical: 0 &lt; TF ≤ 2 hari sesuai konteks mengenali jalur hampir kritis (near-critical).</li>
    <li>Jalankan langkah hitung: Pantau ketat tugas hampir kritis agar tidak menyalip jalur utama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalur 13 hari (TF=1) langsung mengambil alih posisi kritis jika terlambat 2 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur 13 hari (TF=1) langsung mengambil alih posisi kritis jika terlambat 2 hari.</p>
  <ul>
    <li>Urutkan prioritas pantauan manajer proyek.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7C mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7C berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan jalur kritis saat proyek berjalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbarui nilai ES/LS berdasarkan progres aktual tiap pekan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan jalur kritis saat proyek berjalan: Hitung ulang slack dengan sisa durasi aktual.</li>
    <li>Memperbarui nilai ES/LS berdasarkan progres aktual tiap pekan.</li>
    <li>Contoh acuan: Keterlambatan 3 hari di tugas non-kritis ber-TF=2 menggeser jalur kritis proyek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung ulang slack dengan sisa durasi aktual (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tangani keterlambatan lebih awal sebelum menumpuk di akhir proyek.</p>
  <ul>
    <li>Gunakan relasi Hitung ulang slack dengan sisa durasi aktual sesuai konteks perubahan jalur kritis saat proyek berjalan.</li>
    <li>Jalankan langkah hitung: Tangani keterlambatan lebih awal sebelum menumpuk di akhir proyek.</li>
    <li>Uji silang hasil numerik terhadap contoh: Keterlambatan 3 hari di tugas non-kritis ber-TF=2 menggeser jalur kritis proyek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Keterlambatan 3 hari di tugas non-kritis ber-TF=2 menggeser jalur kritis proyek.</p>
  <ul>
    <li>Mengapa jalur kritis bersifat dinamis sepanjang masa proyek?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7D terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7D menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>E. Prioritas manajemen di jalur kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memfokuskan pengawasan harian dan cadangan biaya pada aktivitas ber-TF=0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas manajemen di jalur kritis: Fokus: pengawasan ketat + sumber daya cadangan.</li>
    <li>Memfokuskan pengawasan harian dan cadangan biaya pada aktivitas ber-TF=0.</li>
    <li>Contoh acuan: Mempercepat tugas non-kritis sama sekali tidak mempercepat tanggal selesai proyek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus: pengawasan ketat + sumber daya cadangan (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke analisis umur proyek di Bab 8.</p>
  <ul>
    <li>Gunakan relasi Fokus: pengawasan ketat + sumber daya cadangan sesuai konteks prioritas manajemen di jalur kritis.</li>
    <li>Jalankan langkah hitung: Lanjut ke analisis umur proyek di Bab 8.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mempercepat tugas non-kritis sama sekali tidak mempercepat tanggal selesai proyek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mempercepat tugas non-kritis sama sekali tidak mempercepat tanggal selesai proyek.</p>
  <ul>
    <li>Lanjut ke umur proyek di Bab 8.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7E tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7E dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Umur proyek</h2></summary>

<p><strong>Catatan:</strong> Penafsiran durasi total proyek T, hubungan dengan tanggal kalender, dan pengaruh perubahan durasi. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Umur proyek sebagai panjang jalur terpanjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sebab T ditentukan oleh rantai maksimum, bukan jumlah seluruh tugas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Umur proyek sebagai panjang jalur terpanjang: T = max_{jalur P} Σ d_i.</li>
    <li>Menjelaskan sebab T ditentukan oleh rantai maksimum, bukan jumlah seluruh tugas.</li>
    <li>Contoh acuan: Proyek 5 tugas berjumlah kerja 25 hari dapat selesai dalam 14 hari berkat pengerjaan paralel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T = max_{jalur P} Σ d_i (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan kegiatan paralel dikerjakan bersamaan sehingga menghemat waktu total.</p>
  <ul>
    <li>Gunakan relasi T = max_{jalur P} Σ d_i sesuai konteks umur proyek sebagai panjang jalur terpanjang.</li>
    <li>Jalankan langkah hitung: Tunjukkan kegiatan paralel dikerjakan bersamaan sehingga menghemat waktu total.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek 5 tugas berjumlah kerja 25 hari dapat selesai dalam 14 hari berkat pengerjaan paralel.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek 5 tugas berjumlah kerja 25 hari dapat selesai dalam 14 hari berkat pengerjaan paralel.</p>
  <ul>
    <li>Hitung efisiensi paralelisme (25 - 14) / 25 = 44%.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8A dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8A memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>B. Konversi hari kerja ke tanggal kalender</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tanggal serah terima dengan melewati akhir pekan dan hari libur resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi hari kerja ke tanggal kalender: Tambahkan hari libur ke durasi kerja.</li>
    <li>Menghitung tanggal serah terima dengan melewati akhir pekan dan hari libur resmi.</li>
    <li>Contoh acuan: Proyek 15 hari kerja yang mulai Senin selesai dalam tepat 3 minggu kalender (21 hari).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambahkan hari libur ke durasi kerja (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan tegas 'hari kerja' dan 'hari kalender' di kontrak.</p>
  <ul>
    <li>Gunakan relasi Tambahkan hari libur ke durasi kerja sesuai konteks konversi hari kerja ke tanggal kalender.</li>
    <li>Jalankan langkah hitung: Bedakan tegas 'hari kerja' dan 'hari kalender' di kontrak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek 15 hari kerja yang mulai Senin selesai dalam tepat 3 minggu kalender (21 hari).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek 15 hari kerja yang mulai Senin selesai dalam tepat 3 minggu kalender (21 hari).</p>
  <ul>
    <li>Sesuaikan tanggal selesai bila terdapat 2 hari libur nasional.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8B mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8B berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>C. Dampak memperpanjang satu tugas kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan penundaan k hari di tugas kritis menggeser T sebesar k hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak memperpanjang satu tugas kritis: ΔT = +k (pada tugas kritis tunggal).</li>
    <li>Menunjukkan penundaan k hari di tugas kritis menggeser T sebesar k hari.</li>
    <li>Contoh acuan: Menunda tugas C (+2 hari) langsung menggeser umur proyek dari 14 menjadi 16 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔT = +k (pada tugas kritis tunggal) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah ada tugas paralel lain yang membatasi efek.</p>
  <ul>
    <li>Gunakan relasi ΔT = +k (pada tugas kritis tunggal) sesuai konteks dampak memperpanjang satu tugas kritis.</li>
    <li>Jalankan langkah hitung: Cek apakah ada tugas paralel lain yang membatasi efek.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menunda tugas C (+2 hari) langsung menggeser umur proyek dari 14 menjadi 16 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menunda tugas C (+2 hari) langsung menggeser umur proyek dari 14 menjadi 16 hari.</p>
  <ul>
    <li>Apakah hal sama terjadi bila tugas non-kritis ber-TF=3 mundur 2 hari?</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8C terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8C menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>D. Menambahkan cadangan waktu (project buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyisipkan waktu pengaman di akhir proyek tanpa menyembunyikannya di tiap tugas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan cadangan waktu (project buffer): T_komitmen = T_kritis + Buffer.</li>
    <li>Menyisipkan waktu pengaman di akhir proyek tanpa menyembunyikannya di tiap tugas.</li>
    <li>Contoh acuan: Pada T=14 hari, buffer 2 hari menetapkan tanggal komitmen di hari ke-16.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_komitmen = T_kritis + Buffer (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buffer 10%–15% untuk menjaga janji ke klien.</p>
  <ul>
    <li>Gunakan relasi T_komitmen = T_kritis + Buffer sesuai konteks menambahkan cadangan waktu (project buffer).</li>
    <li>Jalankan langkah hitung: Gunakan buffer 10%–15% untuk menjaga janji ke klien.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada T=14 hari, buffer 2 hari menetapkan tanggal komitmen di hari ke-16.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T=14 hari, buffer 2 hari menetapkan tanggal komitmen di hari ke-16.</p>
  <ul>
    <li>Lanjut ke penaksiran tiga waktu PERT di Bab 9.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8D tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8D dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>E. Transisi menuju ketidakpastian PERT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari durasi aktual di lapangan bersifat acak, bukan angka tunggal kaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi menuju ketidakpastian PERT: CPM (d pasti) → PERT (a, m, b).</li>
    <li>Menyadari durasi aktual di lapangan bersifat acak, bukan angka tunggal kaku.</li>
    <li>Contoh acuan: Banyak proyek gagal tepat waktu karena memakai angka tunggal terlalu optimis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPM (d pasti) → PERT (a, m, b) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 8 sebelum memodelkan tiga taksiran waktu Bab 9.</p>
  <ul>
    <li>Gunakan relasi CPM (d pasti) → PERT (a, m, b) sesuai konteks transisi menuju ketidakpastian pert.</li>
    <li>Jalankan langkah hitung: Tutup Bab 8 sebelum memodelkan tiga taksiran waktu Bab 9.</li>
    <li>Uji silang hasil numerik terhadap contoh: Banyak proyek gagal tepat waktu karena memakai angka tunggal terlalu optimis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Banyak proyek gagal tepat waktu karena memakai angka tunggal terlalu optimis.</p>
  <ul>
    <li>Lanjut ke penaksiran tiga waktu PERT di Bab 9.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8E dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8E memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Penaksiran tiga waktu PERT</h2></summary>

<p><strong>Catatan:</strong> Menghitung rata-rata t_e, simpangan baku σ, dan varians σ² dari taksiran optimis (a), paling mungkin (m), dan pesimis (b). Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pengertian taksiran a, m, dan b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan tiga perkiraan waktu berdasarkan distribusi Beta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian taksiran a, m, dan b: a ≤ m ≤ b (optimis, modus, pesimis).</li>
    <li>Mengumpulkan tiga perkiraan waktu berdasarkan distribusi Beta.</li>
    <li>Contoh acuan: Pengecatan gedung: optimis a=4 hari, paling mungkin m=6 hari, pesimis b=14 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a ≤ m ≤ b (optimis, modus, pesimis) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ajak pelaksana teknis memberi ketiga angka secara jujur.</p>
  <ul>
    <li>Gunakan relasi a ≤ m ≤ b (optimis, modus, pesimis) sesuai konteks pengertian taksiran a, m, dan b.</li>
    <li>Jalankan langkah hitung: Ajak pelaksana teknis memberi ketiga angka secara jujur.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pengecatan gedung: optimis a=4 hari, paling mungkin m=6 hari, pesimis b=14 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengecatan gedung: optimis a=4 hari, paling mungkin m=6 hari, pesimis b=14 hari.</p>
  <ul>
    <li>Mengapa b - m biasanya lebih lebar daripada m - a (miring kanan)?</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9A mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9A berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>B. Rumus waktu harapan t_e (expected time)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membobot modus m empat kali lebih besar dari ujung optimis dan pesimis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus waktu harapan t_e (expected time): t_e = (a + 4m + b) / 6.</li>
    <li>Membobot modus m empat kali lebih besar dari ujung optimis dan pesimis.</li>
    <li>Contoh acuan: Untuk a=4, m=6, b=14: t_e = (4 + 24 + 14)/6 = 7,0 hari (lebih panjang dari modus 6!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_e = (a + 4m + b) / 6 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil t_e selalu berada di antara a dan b.</p>
  <ul>
    <li>Gunakan relasi t_e = (a + 4m + b) / 6 sesuai konteks rumus waktu harapan t_e (expected time).</li>
    <li>Jalankan langkah hitung: Periksa hasil t_e selalu berada di antara a dan b.</li>
    <li>Uji silang hasil numerik terhadap contoh: Untuk a=4, m=6, b=14: t_e = (4 + 24 + 14)/6 = 7,0 hari (lebih panjang dari modus 6!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a=4, m=6, b=14: t_e = (4 + 24 + 14)/6 = 7,0 hari (lebih panjang dari modus 6!).</p>
  <ul>
    <li>Hitung t_e bila taksiran simetris a=4, m=6, b=8.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9B terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9B menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>C. Rumus varians dan simpangan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur ketidakpastian durasi menggunakan seperenam rentang (b - a).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus varians dan simpangan baku: σ = (b - a) / 6 ; σ² = [(b - a)/6]^2.</li>
    <li>Mengukur ketidakpastian durasi menggunakan seperenam rentang (b - a).</li>
    <li>Contoh acuan: Pada a=4, b=14: σ = 10/6 = 1,67 hari dan varians σ² = 2,78.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ = (b - a) / 6 ; σ² = [(b - a)/6]^2 (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan varians σ² (bukan σ) saat menjumlahkan sepanjang jalur kritis.</p>
  <ul>
    <li>Gunakan relasi σ = (b - a) / 6 ; σ² = [(b - a)/6]^2 sesuai konteks rumus varians dan simpangan baku.</li>
    <li>Jalankan langkah hitung: Gunakan varians σ² (bukan σ) saat menjumlahkan sepanjang jalur kritis.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada a=4, b=14: σ = 10/6 = 1,67 hari dan varians σ² = 2,78.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a=4, b=14: σ = 10/6 = 1,67 hari dan varians σ² = 2,78.</p>
  <ul>
    <li>Bandingkan risiko tugas (4,6,14) vs tugas (5,7,9) yang sama-sama t_e=7.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9C tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9C dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>D. Menjumlahkan varians jalur kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total varians proyek Σσ² dari seluruh tugas pada jalur kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan varians jalur kritis: Var(T) = Σ_{i ∈ CP} σ_i² ; SD(T) = √Var(T).</li>
    <li>Menghitung total varians proyek Σσ² dari seluruh tugas pada jalur kritis.</li>
    <li>Contoh acuan: Tiga tugas kritis dengan varians (2,78 + 1,00 + 0,22) memberi Var(T)=4,00 dan SD(T)=2,00 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(T) = Σ_{i ∈ CP} σ_i² ; SD(T) = √Var(T) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan durasi antarkegiatan saling independen.</p>
  <ul>
    <li>Gunakan relasi Var(T) = Σ_{i ∈ CP} σ_i² ; SD(T) = √Var(T) sesuai konteks menjumlahkan varians jalur kritis.</li>
    <li>Jalankan langkah hitung: Asumsikan durasi antarkegiatan saling independen.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tiga tugas kritis dengan varians (2,78 + 1,00 + 0,22) memberi Var(T)=4,00 dan SD(T)=2,00 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga tugas kritis dengan varians (2,78 + 1,00 + 0,22) memberi Var(T)=4,00 dan SD(T)=2,00 hari.</p>
  <ul>
    <li>Mengapa simpangan baku tidak boleh dijumlahkan secara langsung?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9D dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9D memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun tabel lengkap PERT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kolom a, m, b, t_e, σ², dan status kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel lengkap PERT: Gunakan t_e untuk menjalankan forward/backward pass.</li>
    <li>Menggabungkan kolom a, m, b, t_e, σ², dan status kritis.</li>
    <li>Contoh acuan: Tabel PERT siap diteruskan ke perhitungan skor-z di Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan t_e untuk menjalankan forward/backward pass (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke perhitungan peluang selesai tepat waktu di Bab 10.</p>
  <ul>
    <li>Gunakan relasi Gunakan t_e untuk menjalankan forward/backward pass sesuai konteks menyusun tabel lengkap pert.</li>
    <li>Jalankan langkah hitung: Lanjut ke perhitungan peluang selesai tepat waktu di Bab 10.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tabel PERT siap diteruskan ke perhitungan skor-z di Bab 10.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel PERT siap diteruskan ke perhitungan skor-z di Bab 10.</p>
  <ul>
    <li>Lanjut ke peluang selesai tepat waktu di Bab 10.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9E mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9E berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Peluang selesai tepat waktu</h2></summary>

<p><strong>Catatan:</strong> Mengaplikasikan Teorema Limit Pusat dan distribusi normal untuk menaksir peluang proyek tuntas sebelum tenggat D. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Skor-z terhadap target tenggat D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menstandarkan selisih tenggat D terhadap rata-rata umur proyek T_e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor-z terhadap target tenggat D: z = (D - T_e) / SD(T).</li>
    <li>Menstandarkan selisih tenggat D terhadap rata-rata umur proyek T_e.</li>
    <li>Contoh acuan: Untuk T_e=20, SD=2,0, tenggat D=23 memberi z = (23-20)/2 = +1,50.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (D - T_e) / SD(T) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan SD(T) diambil dari akar jumlah varians jalur kritis.</p>
  <ul>
    <li>Gunakan relasi z = (D - T_e) / SD(T) sesuai konteks skor-z terhadap target tenggat d.</li>
    <li>Jalankan langkah hitung: Pastikan SD(T) diambil dari akar jumlah varians jalur kritis.</li>
    <li>Uji silang hasil numerik terhadap contoh: Untuk T_e=20, SD=2,0, tenggat D=23 memberi z = (23-20)/2 = +1,50.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T_e=20, SD=2,0, tenggat D=23 memberi z = (23-20)/2 = +1,50.</p>
  <ul>
    <li>Hitung skor-z bila tenggat diperketat menjadi D = 18 hari.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10A terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10A menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>B. Membaca peluang dari tabel normal baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi skor-z menjadi persentase peluang proyek selesai tepat waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca peluang dari tabel normal baku: P(T ≤ D) = Φ(z).</li>
    <li>Mengonversi skor-z menjadi persentase peluang proyek selesai tepat waktu.</li>
    <li>Contoh acuan: Skor z = +1,50 menghasilkan peluang tepat waktu Φ(1,50) ≈ 93,32%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(T ≤ D) = Φ(z) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat bahwa tepat di T_e (z=0), peluang selesai hanya tepat 50%.</p>
  <ul>
    <li>Gunakan relasi P(T ≤ D) = Φ(z) sesuai konteks membaca peluang dari tabel normal baku.</li>
    <li>Jalankan langkah hitung: Ingat bahwa tepat di T_e (z=0), peluang selesai hanya tepat 50%.</li>
    <li>Uji silang hasil numerik terhadap contoh: Skor z = +1,50 menghasilkan peluang tepat waktu Φ(1,50) ≈ 93,32%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Skor z = +1,50 menghasilkan peluang tepat waktu Φ(1,50) ≈ 93,32%.</p>
  <ul>
    <li>Berapa peluang proyek selesai pada tenggat 18 hari (z = -1,00)?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10B tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10B dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan tanggal janji untuk keyakinan 95%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik rumus guna mencari tenggat D pada tingkat keyakinan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan tanggal janji untuk keyakinan 95%: D = T_e + z_{CL} · SD(T).</li>
    <li>Membalik rumus guna mencari tenggat D pada tingkat keyakinan tinggi.</li>
    <li>Contoh acuan: Dengan T_e=20 dan SD=2,0, keyakinan 95% menuntut D = 20 + 1,645×2 = 23,29 (24 hari).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D = T_e + z_{CL} · SD(T) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan z = 1,28 (90%), z = 1,645 (95%), atau z = 2,33 (99%).</p>
  <ul>
    <li>Gunakan relasi D = T_e + z_{CL} · SD(T) sesuai konteks menentukan tanggal janji untuk keyakinan 95%.</li>
    <li>Jalankan langkah hitung: Gunakan z = 1,28 (90%), z = 1,645 (95%), atau z = 2,33 (99%).</li>
    <li>Uji silang hasil numerik terhadap contoh: Dengan T_e=20 dan SD=2,0, keyakinan 95% menuntut D = 20 + 1,645×2 = 23,29 (24 hari).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan T_e=20 dan SD=2,0, keyakinan 95% menuntut D = 20 + 1,645×2 = 23,29 (24 hari).</p>
  <ul>
    <li>Hitung tanggal janji untuk keyakinan 90%.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10C dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10C memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>D. Waspada bias jalur paralel (merge event bias)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari peluang proyek riil sedikit lebih kecil bila banyak jalur hampir kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waspada bias jalur paralel (merge event bias): Dua jalur paralel 90% ⇒ peluang bersama 81%.</li>
    <li>Menyadari peluang proyek riil sedikit lebih kecil bila banyak jalur hampir kritis.</li>
    <li>Contoh acuan: Proyek ber-jalur kembar menuntut cadangan waktu ekstra dibanding jalur tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua jalur paralel 90% ⇒ peluang bersama 81% (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji juga jalur terpanjang kedua yang punya varians besar.</p>
  <ul>
    <li>Gunakan relasi Dua jalur paralel 90% ⇒ peluang bersama 81% sesuai konteks waspada bias jalur paralel (merge event bias).</li>
    <li>Jalankan langkah hitung: Uji juga jalur terpanjang kedua yang punya varians besar.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek ber-jalur kembar menuntut cadangan waktu ekstra dibanding jalur tunggal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek ber-jalur kembar menuntut cadangan waktu ekstra dibanding jalur tunggal.</p>
  <ul>
    <li>Mengapa PERT polos cenderung agak optimis?</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10D mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10D berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan manajemen risiko jadwal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum angka peluang ke dalam komunikasi jelas untuk pemangku kepentingan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan manajemen risiko jadwal: Sajikan tanggal 50%, 85%, dan 95%.</li>
    <li>Merangkum angka peluang ke dalam komunikasi jelas untuk pemangku kepentingan.</li>
    <li>Contoh acuan: Menyampaikan rentang peluang menghindari janji tenggat terlalu kaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sajikan tanggal 50%, 85%, dan 95% (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke penyusunan tabel kegiatan proyek di Bab 11.</p>
  <ul>
    <li>Gunakan relasi Sajikan tanggal 50%, 85%, dan 95% sesuai konteks ringkasan manajemen risiko jadwal.</li>
    <li>Jalankan langkah hitung: Lanjut ke penyusunan tabel kegiatan proyek di Bab 11.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menyampaikan rentang peluang menghindari janji tenggat terlalu kaku.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyampaikan rentang peluang menghindari janji tenggat terlalu kaku.</p>
  <ul>
    <li>Lanjut ke tabel kegiatan proyek di Bab 11.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10E terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10E menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel kegiatan proyek</h2></summary>

<p><strong>Catatan:</strong> Format baku tabel audit CPM/PERT untuk mencatat seluruh parameter kegiatan dalam satu halaman. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Kolom wajib tabel CPM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun Kode, Prasyarat, Durasi, ES, EF, LS, LF, TF, dan Status Kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib tabel CPM: TF = LS - ES ; Kritis jika TF = 0.</li>
    <li>Menyusun Kode, Prasyarat, Durasi, ES, EF, LS, LF, TF, dan Status Kritis.</li>
    <li>Contoh acuan: Tabel 6 baris rapi langsung menonjolkan 3 kegiatan ber-status Ya pada kolom Kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TF = LS - ES ; Kritis jika TF = 0 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan baris sesuai urutan topologis kiri ke kanan.</p>
  <ul>
    <li>Gunakan relasi TF = LS - ES ; Kritis jika TF = 0 sesuai konteks kolom wajib tabel cpm.</li>
    <li>Jalankan langkah hitung: Urutkan baris sesuai urutan topologis kiri ke kanan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tabel 6 baris rapi langsung menonjolkan 3 kegiatan ber-status Ya pada kolom Kritis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel 6 baris rapi langsung menonjolkan 3 kegiatan ber-status Ya pada kolom Kritis.</p>
  <ul>
    <li>Tambahkan kolom FF (free float) untuk tim pelaksana.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11A tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11A dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>B. Menambahkan kolom biaya percepatan (crash)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan kolom Waktu Normal, Waktu Crash, Biaya Normal, Biaya Crash, dan Slope.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan kolom biaya percepatan (crash): Slope = (C_crash - C_normal) / (T_normal - T_crash).</li>
    <li>Menyiapkan kolom Waktu Normal, Waktu Crash, Biaya Normal, Biaya Crash, dan Slope.</li>
    <li>Contoh acuan: Kegiatan A (Rp10 jt→16 jt, 6→4 hari) memiliki slope biaya Rp3 juta/hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slope = (C_crash - C_normal) / (T_normal - T_crash) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk optimasi crashing Bab 12.</p>
  <ul>
    <li>Gunakan relasi Slope = (C_crash - C_normal) / (T_normal - T_crash) sesuai konteks menambahkan kolom biaya percepatan (crash).</li>
    <li>Jalankan langkah hitung: Gunakan tabel ini untuk optimasi crashing Bab 12.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kegiatan A (Rp10 jt→16 jt, 6→4 hari) memiliki slope biaya Rp3 juta/hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kegiatan A (Rp10 jt→16 jt, 6→4 hari) memiliki slope biaya Rp3 juta/hari.</p>
  <ul>
    <li>Hitung slope untuk kegiatan B (Rp5 jt→8 jt, 5→2 hari).</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11B dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11B memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>C. Pelacakan progres mingguan (actual vs plan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kolom % selesai dan estimasi tanggal akhir terbaru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelacakan progres mingguan (actual vs plan): Bandingkan tanggal rencana vs prediksi.</li>
    <li>Menambahkan kolom % selesai dan estimasi tanggal akhir terbaru.</li>
    <li>Contoh acuan: Tugas kritis C baru 40% di pertengahan waktu menandakan risiko keterlambatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan tanggal rencana vs prediksi (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui hanya kegiatan yang sedang berjalan atau tertunda.</p>
  <ul>
    <li>Gunakan relasi Bandingkan tanggal rencana vs prediksi sesuai konteks pelacakan progres mingguan (actual vs plan).</li>
    <li>Jalankan langkah hitung: Perbarui hanya kegiatan yang sedang berjalan atau tertunda.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tugas kritis C baru 40% di pertengahan waktu menandakan risiko keterlambatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tugas kritis C baru 40% di pertengahan waktu menandakan risiko keterlambatan.</p>
  <ul>
    <li>Tentukan tindakan koreksi cepat bila TF tinggal 0.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11C mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11C berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>D. Validasi silang tabel dan diagram</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan semua panah, prasyarat, dan durasi cocok seratus persen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi silang tabel dan diagram: Cek EF-ES = d dan LF-LS = d di tiap baris.</li>
    <li>Memastikan semua panah, prasyarat, dan durasi cocok seratus persen.</li>
    <li>Contoh acuan: Uji silang mencegah salah salin angka antar lembar kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek EF-ES = d dan LF-LS = d di tiap baris (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jumlah durasi baris kritis sama dengan T proyek.</p>
  <ul>
    <li>Gunakan relasi Cek EF-ES = d dan LF-LS = d di tiap baris sesuai konteks validasi silang tabel dan diagram.</li>
    <li>Jalankan langkah hitung: Periksa jumlah durasi baris kritis sama dengan T proyek.</li>
    <li>Uji silang hasil numerik terhadap contoh: Uji silang mencegah salah salin angka antar lembar kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji silang mencegah salah salin angka antar lembar kerja.</p>
  <ul>
    <li>Lanjut ke strategi mempercepat proyek di Bab 12.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11D terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11D menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>E. Standar dokumentasi laporan proyek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan tabel ringkas satu halaman disertai diagram jalur kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar dokumentasi laporan proyek: Tabel + Diagram + Tanggal 95%.</li>
    <li>Menyajikan tabel ringkas satu halaman disertai diagram jalur kritis.</li>
    <li>Contoh acuan: Lanjut ke teknik crashing di Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel + Diagram + Tanggal 95% (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Memudahkan pimpinan menyetujui jadwal maupun dana tambahan.</p>
  <ul>
    <li>Gunakan relasi Tabel + Diagram + Tanggal 95% sesuai konteks standar dokumentasi laporan proyek.</li>
    <li>Jalankan langkah hitung: Memudahkan pimpinan menyetujui jadwal maupun dana tambahan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Lanjut ke teknik crashing di Bab 12.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjut ke teknik crashing di Bab 12.</p>
  <ul>
    <li>Lanjut ke mempercepat proyek di Bab 12.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11E tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11E dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Mempercepat proyek</h2></summary>

<p><strong>Catatan:</strong> Metode crashing (time-cost trade-off) untuk memangkas durasi proyek dengan biaya tambahan paling rendah. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pengertian crashing dan batas waktu crash</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambah lembur atau tenaga kerja guna memangkas durasi kegiatan kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian crashing dan batas waktu crash: Batas maksimum potong = T_normal - T_crash.</li>
    <li>Menambah lembur atau tenaga kerja guna memangkas durasi kegiatan kritis.</li>
    <li>Contoh acuan: Tugas B dapat dipangkas dari 6 menjadi 4 hari (maksimal potong 2 hari).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas maksimum potong = T_normal - T_crash (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya kegiatan di jalur kritis yang boleh di-crash.</p>
  <ul>
    <li>Gunakan relasi Batas maksimum potong = T_normal - T_crash sesuai konteks pengertian crashing dan batas waktu crash.</li>
    <li>Jalankan langkah hitung: Hanya kegiatan di jalur kritis yang boleh di-crash.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tugas B dapat dipangkas dari 6 menjadi 4 hari (maksimal potong 2 hari).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tugas B dapat dipangkas dari 6 menjadi 4 hari (maksimal potong 2 hari).</p>
  <ul>
    <li>Mengapa memangkas tugas non-kritis hanya membuang uang?</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12A dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12A memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung crash cost per hari (slope)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kegiatan kritis termurah untuk dipercepat terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung crash cost per hari (slope): Slope = ΔBiaya / ΔWaktu.</li>
    <li>Menentukan kegiatan kritis termurah untuk dipercepat terlebih dahulu.</li>
    <li>Contoh acuan: A (Rp3 jt/hari) lebih murah di-crash daripada D (Rp5 jt/hari) sehingga A dipilih dulu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slope = ΔBiaya / ΔWaktu (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh kegiatan kritis dari slope termurah ke termahal.</p>
  <ul>
    <li>Gunakan relasi Slope = ΔBiaya / ΔWaktu sesuai konteks menghitung crash cost per hari (slope).</li>
    <li>Jalankan langkah hitung: Urutkan seluruh kegiatan kritis dari slope termurah ke termahal.</li>
    <li>Uji silang hasil numerik terhadap contoh: A (Rp3 jt/hari) lebih murah di-crash daripada D (Rp5 jt/hari) sehingga A dipilih dulu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>A (Rp3 jt/hari) lebih murah di-crash daripada D (Rp5 jt/hari) sehingga A dipilih dulu.</p>
  <ul>
    <li>Apakah slope selalu konstan atau makin mahal di hari terakhir?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12B mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12B berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>C. Langkah crashing satu hari demi satu hari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memangkas 1 hari di jalur kritis lalu mengecek apakah muncul jalur kritis baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah crashing satu hari demi satu hari: Cek ulang seluruh jalur setiap pengurangan 1 hari.</li>
    <li>Memangkas 1 hari di jalur kritis lalu mengecek apakah muncul jalur kritis baru.</li>
    <li>Contoh acuan: Memangkas 2 hari pada jalur kritis A→C menjadikan jalur paralel B→D ikut kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek ulang seluruh jalur setiap pengurangan 1 hari (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ada 2 jalur kritis paralel, wajib pangkas keduanya sekaligus!</p>
  <ul>
    <li>Gunakan relasi Cek ulang seluruh jalur setiap pengurangan 1 hari sesuai konteks langkah crashing satu hari demi satu hari.</li>
    <li>Jalankan langkah hitung: Jika ada 2 jalur kritis paralel, wajib pangkas keduanya sekaligus!</li>
    <li>Uji silang hasil numerik terhadap contoh: Memangkas 2 hari pada jalur kritis A→C menjadikan jalur paralel B→D ikut kritis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas 2 hari pada jalur kritis A→C menjadikan jalur paralel B→D ikut kritis.</p>
  <ul>
    <li>Hitung biaya tambahan hari ke-3 saat kedua jalur wajib di-crash serentak.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12C terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12C menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>D. Menemukan titik biaya total minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan biaya langsung (direct) dan biaya tidak langsung (overhead/denda).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan titik biaya total minimum: Total Biaya = Langsung + Tak Langsung.</li>
    <li>Menjumlahkan biaya langsung (direct) dan biaya tidak langsung (overhead/denda).</li>
    <li>Contoh acuan: Jika overhead Rp4 jt/hari, crashing A (Rp3 jt/hari) menguntungkan tetapi D (Rp5 jt/hari) merugikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total Biaya = Langsung + Tak Langsung (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan crashing tepat saat slope termurah melebihi biaya overhead harian.</p>
  <ul>
    <li>Gunakan relasi Total Biaya = Langsung + Tak Langsung sesuai konteks menemukan titik biaya total minimum.</li>
    <li>Jalankan langkah hitung: Hentikan crashing tepat saat slope termurah melebihi biaya overhead harian.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika overhead Rp4 jt/hari, crashing A (Rp3 jt/hari) menguntungkan tetapi D (Rp5 jt/hari) merugikan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika overhead Rp4 jt/hari, crashing A (Rp3 jt/hari) menguntungkan tetapi D (Rp5 jt/hari) merugikan.</p>
  <ul>
    <li>Hitung penghematan bersih 2 hari crashing pada kasus tersebut.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12D tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12D dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>E. Fast-tracking sebagai alternatif non-biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan dua tugas berurutan secara tumpang tindih sebagian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fast-tracking sebagai alternatif non-biaya: Fast-tracking menaikkan risiko pengerjaan ulang.</li>
    <li>Menjalankan dua tugas berurutan secara tumpang tindih sebagian.</li>
    <li>Contoh acuan: Memulai instalasi listrik di lantai 1 saat lantai 2 masih dicor adalah contoh fast-tracking.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fast-tracking menaikkan risiko pengerjaan ulang (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan risiko revisi fast-tracking terhadap biaya pasti crashing.</p>
  <ul>
    <li>Gunakan relasi Fast-tracking menaikkan risiko pengerjaan ulang sesuai konteks fast-tracking sebagai alternatif non-biaya.</li>
    <li>Jalankan langkah hitung: Bandingkan risiko revisi fast-tracking terhadap biaya pasti crashing.</li>
    <li>Uji silang hasil numerik terhadap contoh: Memulai instalasi listrik di lantai 1 saat lantai 2 masih dicor adalah contoh fast-tracking.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memulai instalasi listrik di lantai 1 saat lantai 2 masih dicor adalah contoh fast-tracking.</p>
  <ul>
    <li>Lanjut ke kesalahan umum PERT/CPM di Bab 13.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12E dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12E memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum PERT CPM</h2></summary>

<p><strong>Catatan:</strong> Enam kekeliruan teknis paling sering muncul pada perhitungan pass, slack, jalur kritis, PERT, dan crashing. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Memakai min saat forward pass atau max saat backward pass</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi terbaliknya aturan pada titik temu dan percabangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai min saat forward pass atau max saat backward pass: Forward: max ; Backward: min.</li>
    <li>Mengoreksi terbaliknya aturan pada titik temu dan percabangan.</li>
    <li>Contoh acuan: Salah mengambil min saat forward membuat tugas dimulai sebelum prasyarat terlama selesai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Forward: max ; Backward: min (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kondisi EF_i ≤ ES_j di setiap panah.</p>
  <ul>
    <li>Gunakan relasi Forward: max ; Backward: min sesuai konteks memakai min saat forward pass atau max saat backward pass.</li>
    <li>Jalankan langkah hitung: Periksa kondisi EF_i ≤ ES_j di setiap panah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Salah mengambil min saat forward membuat tugas dimulai sebelum prasyarat terlama selesai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah mengambil min saat forward membuat tugas dimulai sebelum prasyarat terlama selesai.</p>
  <ul>
    <li>Buat cara mengingat sederhana: maju=max, mundur=min.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13A mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13A berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>B. Menjumlahkan simpangan baku alih-alih varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari overestimasi ketidakpastian akibat melupakan kuadrat varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan simpangan baku alih-alih varians: Benar: √(Σ σ_i²) ; Salah: Σ σ_i.</li>
    <li>Menghindari overestimasi ketidakpastian akibat melupakan kuadrat varians.</li>
    <li>Contoh acuan: Dua tugas SD=3 memberi SD gabungan √18 = 4,24 (bukan 6,00).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Benar: √(Σ σ_i²) ; Salah: Σ σ_i (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kuadratkan σ menjadi σ² sebelum menjumlahkan.</p>
  <ul>
    <li>Gunakan relasi Benar: √(Σ σ_i²) ; Salah: Σ σ_i sesuai konteks menjumlahkan simpangan baku alih-alih varians.</li>
    <li>Jalankan langkah hitung: Selalu kuadratkan σ menjadi σ² sebelum menjumlahkan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua tugas SD=3 memberi SD gabungan √18 = 4,24 (bukan 6,00).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua tugas SD=3 memberi SD gabungan √18 = 4,24 (bukan 6,00).</p>
  <ul>
    <li>Berapa besar galat bila salah menjumlahkan langsung?</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13B terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13B menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>C. Melakukan crashing pada tugas non-kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pemborosan biaya lembur yang tidak memajukan tanggal selesai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melakukan crashing pada tugas non-kritis: Cek TF = 0 sebelum menyetujui biaya crash.</li>
    <li>Mencegah pemborosan biaya lembur yang tidak memajukan tanggal selesai.</li>
    <li>Contoh acuan: Mempercepat tugas ber-TF=4 sama sekali tidak mengurangi umur proyek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek TF = 0 sebelum menyetujui biaya crash (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan slope terendah hanya dari himpunan kritis.</p>
  <ul>
    <li>Gunakan relasi Cek TF = 0 sebelum menyetujui biaya crash sesuai konteks melakukan crashing pada tugas non-kritis.</li>
    <li>Jalankan langkah hitung: Prioritaskan slope terendah hanya dari himpunan kritis.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mempercepat tugas ber-TF=4 sama sekali tidak mengurangi umur proyek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mempercepat tugas ber-TF=4 sama sekali tidak mengurangi umur proyek.</p>
  <ul>
    <li>Tunjukkan bagaimana mengaudit usulan lembur tim.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13C tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13C dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>D. Lupa memperbarui jalur kritis kedua saat crashing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kenaikan biaya ganda yang tidak terduga saat jalur paralel menyusul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa memperbarui jalur kritis kedua saat crashing: Pantau semua jalur mendekati T setelah tiap potong.</li>
    <li>Menghindari kenaikan biaya ganda yang tidak terduga saat jalur paralel menyusul.</li>
    <li>Contoh acuan: Berhenti memeriksa jalur paralel membuat proyek tetap telat meski uang sudah keluar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantau semua jalur mendekati T setelah tiap potong (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkas bersama kedua jalur saat keduanya sudah kritis.</p>
  <ul>
    <li>Gunakan relasi Pantau semua jalur mendekati T setelah tiap potong sesuai konteks lupa memperbarui jalur kritis kedua saat crashing.</li>
    <li>Jalankan langkah hitung: Pangkas bersama kedua jalur saat keduanya sudah kritis.</li>
    <li>Uji silang hasil numerik terhadap contoh: Berhenti memeriksa jalur paralel membuat proyek tetap telat meski uang sudah keluar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Berhenti memeriksa jalur paralel membuat proyek tetap telat meski uang sudah keluar.</p>
  <ul>
    <li>Hitung contoh dua jalur kritis paralel di Bab 12C.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13D dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13D memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>E. Mengira proyek pasti selesai tepat di T_e (100%)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan fakta bahwa di titik rata-rata PERT peluang selesai hanya 50%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengira proyek pasti selesai tepat di T_e (100%): P(T ≤ T_e) = 0,50 (bukan 1,00).</li>
    <li>Meluruskan fakta bahwa di titik rata-rata PERT peluang selesai hanya 50%.</li>
    <li>Contoh acuan: Menjanjikan tepat di T_e memberi risiko keterlambatan 50-50.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(T ≤ T_e) = 0,50 (bukan 1,00) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan buffer keyakinan 90%–95% saat menandatangani kontrak.</p>
  <ul>
    <li>Gunakan relasi P(T ≤ T_e) = 0,50 (bukan 1,00) sesuai konteks mengira proyek pasti selesai tepat di t_e (100%).</li>
    <li>Jalankan langkah hitung: Sertakan buffer keyakinan 90%–95% saat menandatangani kontrak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menjanjikan tepat di T_e memberi risiko keterlambatan 50-50.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjanjikan tepat di T_e memberi risiko keterlambatan 50-50.</p>
  <ul>
    <li>Hitung tambahan hari untuk beralih dari 50% ke 90%.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13E mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13E berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>F. Mencampur hari kerja dan hari kalender</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari selisih minggu akibat mengabaikan akhir pekan dan libur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencampur hari kerja dan hari kalender: Seragamkan seluruh satuan waktu di tabel.</li>
    <li>Menghindari selisih minggu akibat mengabaikan akhir pekan dan libur.</li>
    <li>Contoh acuan: Menyebut 20 hari kerja sama dengan 20 hari kalender membuat jadwal meleset 1 minggu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seragamkan seluruh satuan waktu di tabel (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi eksplisit ke tanggal kalender di akhir analisis.</p>
  <ul>
    <li>Gunakan relasi Seragamkan seluruh satuan waktu di tabel sesuai konteks mencampur hari kerja dan hari kalender.</li>
    <li>Jalankan langkah hitung: Konversi eksplisit ke tanggal kalender di akhir analisis.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menyebut 20 hari kerja sama dengan 20 hari kalender membuat jadwal meleset 1 minggu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyebut 20 hari kerja sama dengan 20 hari kalender membuat jadwal meleset 1 minggu.</p>
  <ul>
    <li>Lanjut ke latihan jalur kritis di Bab 14.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13F terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13F menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan jalur kritis</h2></summary>

<p><strong>Catatan:</strong> Penyelesaian lengkap proyek 6 kegiatan: ES, EF, LS, LF, slack, dan identifikasi jalur kritis. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Forward pass proyek 6 kegiatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>A(4), B(6), C(pred A, 5), D(pred B, 3), E(pred C, 2), F(pred D,E, 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Forward pass proyek 6 kegiatan: ES mulai dari 0; merge ambil max.</li>
    <li>A(4), B(6), C(pred A, 5), D(pred B, 3), E(pred C, 2), F(pred D,E, 4).</li>
    <li>Contoh acuan: Hasil: A[0,4], B[0,6], C[4,9], D[6,9], E[9,11], F[11,15] → T = 15 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ES mulai dari 0; merge ambil max (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ES dan EF berurutan dari A hingga F.</p>
  <ul>
    <li>Gunakan relasi ES mulai dari 0; merge ambil max sesuai konteks forward pass proyek 6 kegiatan.</li>
    <li>Jalankan langkah hitung: Hitung ES dan EF berurutan dari A hingga F.</li>
    <li>Uji silang hasil numerik terhadap contoh: Hasil: A[0,4], B[0,6], C[4,9], D[6,9], E[9,11], F[11,15] → T = 15 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: A[0,4], B[0,6], C[4,9], D[6,9], E[9,11], F[11,15] → T = 15 hari.</p>
  <ul>
    <li>Cek EF mana yang menentukan ES_F.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14A tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14A dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>B. Backward pass proyek 6 kegiatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mulai dari LF_F = 15 mundur sampai A dan B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Backward pass proyek 6 kegiatan: LS = LF - d ; branch ambil min.</li>
    <li>Mulai dari LF_F = 15 mundur sampai A dan B.</li>
    <li>Contoh acuan: Hasil: F[11,15], E[9,11], D[8,11], C[4,9], B[2,8], A[0,4].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LS = LF - d ; branch ambil min (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi seluruh angka LF dan LS.</p>
  <ul>
    <li>Gunakan relasi LS = LF - d ; branch ambil min sesuai konteks backward pass proyek 6 kegiatan.</li>
    <li>Jalankan langkah hitung: Lengkapi seluruh angka LF dan LS.</li>
    <li>Uji silang hasil numerik terhadap contoh: Hasil: F[11,15], E[9,11], D[8,11], C[4,9], B[2,8], A[0,4].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: F[11,15], E[9,11], D[8,11], C[4,9], B[2,8], A[0,4].</p>
  <ul>
    <li>Pastikan LS_A = 0 sebagai bukti konsistensi.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14B dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14B memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung slack dan menentukan jalur kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cari TF = LS - ES untuk seluruh 6 tugas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung slack dan menentukan jalur kritis: TF=0 ⇒ Jalur Kritis.</li>
    <li>Cari TF = LS - ES untuk seluruh 6 tugas.</li>
    <li>Contoh acuan: Jalur kritis adalah A→C→E→F (4+5+2+4 = 15 hari). B dan D memiliki TF = 2 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TF=0 ⇒ Jalur Kritis (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai semua simpul kritis dari awal ke akhir.</p>
  <ul>
    <li>Gunakan relasi TF=0 ⇒ Jalur Kritis sesuai konteks menghitung slack dan menentukan jalur kritis.</li>
    <li>Jalankan langkah hitung: Rangkai semua simpul kritis dari awal ke akhir.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalur kritis adalah A→C→E→F (4+5+2+4 = 15 hari). B dan D memiliki TF = 2 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur kritis adalah A→C→E→F (4+5+2+4 = 15 hari). B dan D memiliki TF = 2 hari.</p>
  <ul>
    <li>Tandai jalur B→D sebagai jalur hampir kritis.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14C mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14C berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>D. Menguji dampak keterlambatan tugas D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Apa terjadi jika D mundur 1 hari vs 4 hari?</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji dampak keterlambatan tugas D: Bandingkan keterlambatan terhadap TF_D = 2.</li>
    <li>Apa terjadi jika D mundur 1 hari vs 4 hari?</li>
    <li>Contoh acuan: Mundur 1 hari tidak mengubah T=15; mundur 4 hari mendorong T menjadi 17 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan keterlambatan terhadap TF_D = 2 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mundur ≤ 2 hari aman; &gt; 2 hari menggeser T.</p>
  <ul>
    <li>Gunakan relasi Bandingkan keterlambatan terhadap TF_D = 2 sesuai konteks menguji dampak keterlambatan tugas d.</li>
    <li>Jalankan langkah hitung: Mundur ≤ 2 hari aman; &gt; 2 hari menggeser T.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mundur 1 hari tidak mengubah T=15; mundur 4 hari mendorong T menjadi 17 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mundur 1 hari tidak mengubah T=15; mundur 4 hari mendorong T menjadi 17 hari.</p>
  <ul>
    <li>Jalur mana yang menjadi kritis baru saat D mundur 4 hari?</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14D terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14D menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 14</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan semua identitas EF-ES=d dan TF_CP=0 terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 14: Jumlah durasi CP = T = 15.</li>
    <li>Memastikan semua identitas EF-ES=d dan TF_CP=0 terpenuhi.</li>
    <li>Contoh acuan: Seluruh 6 tugas Bab 14 terverifikasi tanpa selisih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah durasi CP = T = 15 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 14 sebelum latihan PERT di Bab 15.</p>
  <ul>
    <li>Gunakan relasi Jumlah durasi CP = T = 15 sesuai konteks audit kunci bab 14.</li>
    <li>Jalankan langkah hitung: Tutup Bab 14 sebelum latihan PERT di Bab 15.</li>
    <li>Uji silang hasil numerik terhadap contoh: Seluruh 6 tugas Bab 14 terverifikasi tanpa selisih.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 6 tugas Bab 14 terverifikasi tanpa selisih.</p>
  <ul>
    <li>Lanjut ke latihan penaksiran waktu PERT di Bab 15.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14E tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14E dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan penaksiran waktu</h2></summary>

<p><strong>Catatan:</strong> Latihan t_e, varians, skor-z, dan peluang selesai pada proyek tiga tugas kritis. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Latihan t_e dan σ² tugas pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung untuk a=4, m=6, b=14 hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan t_e dan σ² tugas pertama: t_e=(4+24+14)/6 ; σ²=(10/6)^2.</li>
    <li>Hitung untuk a=4, m=6, b=14 hari.</li>
    <li>Contoh acuan: Hasil: t_e = 7,0 hari dan σ² = 2,78.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_e=(4+24+14)/6 ; σ²=(10/6)^2 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bulatkan varians ke dua desimal untuk penjumlahan.</p>
  <ul>
    <li>Gunakan relasi t_e=(4+24+14)/6 ; σ²=(10/6)^2 sesuai konteks latihan t_e dan σ² tugas pertama.</li>
    <li>Jalankan langkah hitung: Bulatkan varians ke dua desimal untuk penjumlahan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Hasil: t_e = 7,0 hari dan σ² = 2,78.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: t_e = 7,0 hari dan σ² = 2,78.</p>
  <ul>
    <li>Ulangi untuk a=2, m=5, b=8.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15A dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15A memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>B. Menggabungkan varians 3 tugas kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Varians: 2,78, 1,00, dan 0,22 dengan t_e: 7, 8, 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan varians 3 tugas kritis: T_e = 20 ; Var = 4,00 ; SD = 2,00.</li>
    <li>Varians: 2,78, 1,00, dan 0,22 dengan t_e: 7, 8, 5.</li>
    <li>Contoh acuan: Rata-rata proyek 20 hari dengan SD tepat 2,00 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_e = 20 ; Var = 4,00 ; SD = 2,00 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik akar kuadrat dari jumlah varians.</p>
  <ul>
    <li>Gunakan relasi T_e = 20 ; Var = 4,00 ; SD = 2,00 sesuai konteks menggabungkan varians 3 tugas kritis.</li>
    <li>Jalankan langkah hitung: Tarik akar kuadrat dari jumlah varians.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rata-rata proyek 20 hari dengan SD tepat 2,00 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata proyek 20 hari dengan SD tepat 2,00 hari.</p>
  <ul>
    <li>Mengapa angka SD ini mudah dipakai untuk menghitung skor-z?</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15B mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15B berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>C. Latihan peluang tuntas di hari ke-23</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung z = (23 - 20) / 2,00 lalu baca tabel normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan peluang tuntas di hari ke-23: z = +1,50 ⇒ Φ(1,50) ≈ 93,32%.</li>
    <li>Hitung z = (23 - 20) / 2,00 lalu baca tabel normal.</li>
    <li>Contoh acuan: Peluang selesai dalam 23 hari mencapai 93,32%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = +1,50 ⇒ Φ(1,50) ≈ 93,32% (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan terhadap tenggat 20 hari (50%).</p>
  <ul>
    <li>Gunakan relasi z = +1,50 ⇒ Φ(1,50) ≈ 93,32% sesuai konteks latihan peluang tuntas di hari ke-23.</li>
    <li>Jalankan langkah hitung: Bandingkan terhadap tenggat 20 hari (50%).</li>
    <li>Uji silang hasil numerik terhadap contoh: Peluang selesai dalam 23 hari mencapai 93,32%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang selesai dalam 23 hari mencapai 93,32%.</p>
  <ul>
    <li>Hitung peluang selesai dalam 24 hari (z=+2,00).</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15C terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15C menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan mencari tenggat keyakinan 95%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cari D untuk P(T ≤ D) = 0,95.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan mencari tenggat keyakinan 95%: D = 20 + 1,645 × 2,00.</li>
    <li>Cari D untuk P(T ≤ D) = 0,95.</li>
    <li>Contoh acuan: Tenggat aman 95% adalah 23,29 → tetapkan 24 hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D = 20 + 1,645 × 2,00 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bulatkan ke atas menjadi hari kerja utuh.</p>
  <ul>
    <li>Gunakan relasi D = 20 + 1,645 × 2,00 sesuai konteks latihan mencari tenggat keyakinan 95%.</li>
    <li>Jalankan langkah hitung: Bulatkan ke atas menjadi hari kerja utuh.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tenggat aman 95% adalah 23,29 → tetapkan 24 hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tenggat aman 95% adalah 23,29 → tetapkan 24 hari.</p>
  <ul>
    <li>Tentukan tenggat bila standar dinaikkan ke 99% (z=2,33).</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15D tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15D dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 15</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan semua peluang berada di [0, 1] dan D_95 &gt; T_e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 15: Semua hasil konsisten secara statistik.</li>
    <li>Memastikan semua peluang berada di [0, 1] dan D_95 &gt; T_e.</li>
    <li>Contoh acuan: Keempat latihan Bab 15 terverifikasi penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua hasil konsisten secara statistik (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 15 sebelum soal cerita gudang di Bab 16.</p>
  <ul>
    <li>Gunakan relasi Semua hasil konsisten secara statistik sesuai konteks audit kunci bab 15.</li>
    <li>Jalankan langkah hitung: Tutup Bab 15 sebelum soal cerita gudang di Bab 16.</li>
    <li>Uji silang hasil numerik terhadap contoh: Keempat latihan Bab 15 terverifikasi penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Keempat latihan Bab 15 terverifikasi penuh.</p>
  <ul>
    <li>Lanjut ke soal cerita pembangunan gudang di Bab 16.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15E dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15E memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita pembangunan gudang</h2></summary>

<p><strong>Catatan:</strong> Penerapan lengkap CPM dan crashing pada proyek konstruksi gudang sederhana. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Daftar tahapan pembangunan gudang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Izin, fondasi, rangka baja, atap, lantai, dan kelistrikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar tahapan pembangunan gudang: Urutkan dependensi fisik lapangan.</li>
    <li>Izin, fondasi, rangka baja, atap, lantai, dan kelistrikan.</li>
    <li>Contoh acuan: Pekerjaan struktur mendominasi jalur kritis dari awal hingga atap tertutup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutkan dependensi fisik lapangan (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai pekerjaan paralel seperti lantai dan kelistrikan.</p>
  <ul>
    <li>Gunakan relasi Urutkan dependensi fisik lapangan sesuai konteks daftar tahapan pembangunan gudang.</li>
    <li>Jalankan langkah hitung: Tandai pekerjaan paralel seperti lantai dan kelistrikan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pekerjaan struktur mendominasi jalur kritis dari awal hingga atap tertutup.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pekerjaan struktur mendominasi jalur kritis dari awal hingga atap tertutup.</p>
  <ul>
    <li>Identifikasi dua pekerjaan yang aman berjalan paralel.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16A mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16A berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan jadwal dasar dan tanggal buka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan CPM untuk mendapatkan umur proyek normal 20 minggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan jadwal dasar dan tanggal buka: T_normal = 20 minggu.</li>
    <li>Menjalankan CPM untuk mendapatkan umur proyek normal 20 minggu.</li>
    <li>Contoh acuan: Tanpa percepatan, gudang siap digunakan mulai minggu ke-21.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_normal = 20 minggu (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan ke jadwal minggu kalender dengan buffer 2 minggu.</p>
  <ul>
    <li>Gunakan relasi T_normal = 20 minggu sesuai konteks menetapkan jadwal dasar dan tanggal buka.</li>
    <li>Jalankan langkah hitung: Konversikan ke jadwal minggu kalender dengan buffer 2 minggu.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tanpa percepatan, gudang siap digunakan mulai minggu ke-21.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa percepatan, gudang siap digunakan mulai minggu ke-21.</p>
  <ul>
    <li>Apa dampak denda keterlambatan Rp10 jt/minggu bila mundur ke minggu 23?</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16B terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16B menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>C. Memilih paket percepatan (crashing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memangkas 2 minggu pada rangka baja (slope Rp6 jt/mgg) dibanding overhead Rp10 jt/mgg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih paket percepatan (crashing): Bandingkan slope terhadap denda/overhead.</li>
    <li>Memangkas 2 minggu pada rangka baja (slope Rp6 jt/mgg) dibanding overhead Rp10 jt/mgg.</li>
    <li>Contoh acuan: Memangkas 2 minggu menghemat biaya bersih 2 × (10 - 6) = Rp8 juta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan slope terhadap denda/overhead (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berhenti sebelum memicu jalur kritis kedua.</p>
  <ul>
    <li>Gunakan relasi Bandingkan slope terhadap denda/overhead sesuai konteks memilih paket percepatan (crashing).</li>
    <li>Jalankan langkah hitung: Berhenti sebelum memicu jalur kritis kedua.</li>
    <li>Uji silang hasil numerik terhadap contoh: Memangkas 2 minggu menghemat biaya bersih 2 × (10 - 6) = Rp8 juta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas 2 minggu menghemat biaya bersih 2 × (10 - 6) = Rp8 juta.</p>
  <ul>
    <li>Cek apakah ada jalur paralel yang ikut menjadi kritis.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16C tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16C dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>D. Menyiapkan rencana cadangan hujan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan tugas luar ruangan pada musim kering serta buffer PERT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyiapkan rencana cadangan hujan: Uji peluang dengan varians cuaca.</li>
    <li>Menempatkan tugas luar ruangan pada musim kering serta buffer PERT.</li>
    <li>Contoh acuan: Pengaturan jadwal sebelum musim hujan menurunkan risiko varians secara drastis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji peluang dengan varians cuaca (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan terpal pelindung agar pengecoran tidak mundur.</p>
  <ul>
    <li>Gunakan relasi Uji peluang dengan varians cuaca sesuai konteks menyiapkan rencana cadangan hujan.</li>
    <li>Jalankan langkah hitung: Siapkan terpal pelindung agar pengecoran tidak mundur.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pengaturan jadwal sebelum musim hujan menurunkan risiko varians secara drastis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengaturan jadwal sebelum musim hujan menurunkan risiko varians secara drastis.</p>
  <ul>
    <li>Lanjut ke teknik menaksir percepatan proyek di Bab 17.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16D dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16D memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa serah terima gudang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum audit jadwal, biaya crash, dan pemeriksaan mutu akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa serah terima gudang: Jadwal · Biaya · Kualitas · Keselamatan.</li>
    <li>Merangkum audit jadwal, biaya crash, dan pemeriksaan mutu akhir.</li>
    <li>Contoh acuan: Lanjut ke menaksir percepatan proyek di Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal · Biaya · Kualitas · Keselamatan (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan semua milestone disetujui bersama kontraktor.</p>
  <ul>
    <li>Gunakan relasi Jadwal · Biaya · Kualitas · Keselamatan sesuai konteks daftar periksa serah terima gudang.</li>
    <li>Jalankan langkah hitung: Pastikan semua milestone disetujui bersama kontraktor.</li>
    <li>Uji silang hasil numerik terhadap contoh: Lanjut ke menaksir percepatan proyek di Bab 17.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjut ke menaksir percepatan proyek di Bab 17.</p>
  <ul>
    <li>Lanjut ke Bab 17.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16E mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16E berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir percepatan proyek</h2></summary>

<p><strong>Catatan:</strong> Aturan praktis memperkirakan kelayakan crashing, batas maksimum potong, dan risiko jalur paralel. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Aturan saringan slope vs overhead</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Langsung setujui crashing hanya bila biaya/hari di bawah overhead/hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan saringan slope vs overhead: Setujui jika slope &lt; overhead/denda.</li>
    <li>Langsung setujui crashing hanya bila biaya/hari di bawah overhead/hari.</li>
    <li>Contoh acuan: Slope Rp3 jt terhadap denda Rp5 jt jelas menguntungkan Rp2 jt/hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setujui jika slope di bawah  overhead/denda (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak lembur mahal pada hari tanpa tekanan denda.</p>
  <ul>
    <li>Gunakan relasi Setujui jika slope &lt; overhead/denda sesuai konteks aturan saringan slope vs overhead.</li>
    <li>Jalankan langkah hitung: Tolak lembur mahal pada hari tanpa tekanan denda.</li>
    <li>Uji silang hasil numerik terhadap contoh: Slope Rp3 jt terhadap denda Rp5 jt jelas menguntungkan Rp2 jt/hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Slope Rp3 jt terhadap denda Rp5 jt jelas menguntungkan Rp2 jt/hari.</p>
  <ul>
    <li>Uji titik impas saat slope tepat sama dengan denda.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17A terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17A menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir batas aman pemangkasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Waspadai aturan praktis bahwa memangkas di atas 25% durasi menaikkan risiko cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir batas aman pemangkasan: Pemangkasan ideal ≤ 20%–25%.</li>
    <li>Waspadai aturan praktis bahwa memangkas di atas 25% durasi menaikkan risiko cacat.</li>
    <li>Contoh acuan: Memangkas pengecoran beton terlalu cepat justru membahayakan kekuatan struktur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemangkasan ideal ≤ 20%–25% (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertimbangkan kelelahan tenaga kerja dan waktu tunggu kering bahan.</p>
  <ul>
    <li>Gunakan relasi Pemangkasan ideal ≤ 20%–25% sesuai konteks menaksir batas aman pemangkasan.</li>
    <li>Jalankan langkah hitung: Pertimbangkan kelelahan tenaga kerja dan waktu tunggu kering bahan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Memangkas pengecoran beton terlalu cepat justru membahayakan kekuatan struktur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas pengecoran beton terlalu cepat justru membahayakan kekuatan struktur.</p>
  <ul>
    <li>Sebutkan alternatif fast-tracking untuk kasus ini.</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17B tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17B dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali lonjakan biaya di jalur kembar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Saat dua jalur sama-sama kritis, biaya crashing menjadi jumlah slope keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali lonjakan biaya di jalur kembar: Slope_eff = Slope_1 + Slope_2.</li>
    <li>Saat dua jalur sama-sama kritis, biaya crashing menjadi jumlah slope keduanya.</li>
    <li>Contoh acuan: Dua jalur masing-masing Rp3 jt menghasilkan beban Rp6 jt/hari (di atas overhead Rp5 jt).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slope_eff = Slope_1 + Slope_2 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang kelayakan terhadap overhead sesudah jalur kembar muncul.</p>
  <ul>
    <li>Gunakan relasi Slope_eff = Slope_1 + Slope_2 sesuai konteks mengenali lonjakan biaya di jalur kembar.</li>
    <li>Jalankan langkah hitung: Hitung ulang kelayakan terhadap overhead sesudah jalur kembar muncul.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua jalur masing-masing Rp3 jt menghasilkan beban Rp6 jt/hari (di atas overhead Rp5 jt).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua jalur masing-masing Rp3 jt menghasilkan beban Rp6 jt/hari (di atas overhead Rp5 jt).</p>
  <ul>
    <li>Berhenti crashing tepat sebelum biaya gabungan melampaui manfaat.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17C dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17C memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir pengurangan varians lewat lembur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari penambahan pekerja kadang menurunkan risiko pesimis b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir pengurangan varians lewat lembur: Pantau rasio biaya tambahan terhadap kepastian jadwal.</li>
    <li>Menyadari penambahan pekerja kadang menurunkan risiko pesimis b.</li>
    <li>Contoh acuan: Menurunkan nilai b pada tugas berisiko menaikkan peluang tepat waktu secara berarti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantau rasio biaya tambahan terhadap kepastian jadwal (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan tugas ber-varians besar di jalur kritis.</p>
  <ul>
    <li>Gunakan relasi Pantau rasio biaya tambahan terhadap kepastian jadwal sesuai konteks menaksir pengurangan varians lewat lembur.</li>
    <li>Jalankan langkah hitung: Prioritaskan tugas ber-varians besar di jalur kritis.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menurunkan nilai b pada tugas berisiko menaikkan peluang tepat waktu secara berarti.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan nilai b pada tugas berisiko menaikkan peluang tepat waktu secara berarti.</p>
  <ul>
    <li>Lanjut ke kajian kasus renovasi sekolah di Bab 18.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17D mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17D berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan disiplin percepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat gerbang: kritis, slope &lt; overhead, mutu terjaga, dan pantau jalur paralel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan disiplin percepatan: 4 gerbang keputusan crashing.</li>
    <li>Merangkum empat gerbang: kritis, slope &lt; overhead, mutu terjaga, dan pantau jalur paralel.</li>
    <li>Contoh acuan: Keempat aturan mencegah pembengkakan biaya proyek tanpa hasil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>4 gerbang keputusan crashing (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 17 sebelum kajian kasus terpadu Bab 18.</p>
  <ul>
    <li>Gunakan relasi 4 gerbang keputusan crashing sesuai konteks ringkasan disiplin percepatan.</li>
    <li>Jalankan langkah hitung: Tutup Bab 17 sebelum kajian kasus terpadu Bab 18.</li>
    <li>Uji silang hasil numerik terhadap contoh: Keempat aturan mencegah pembengkakan biaya proyek tanpa hasil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Keempat aturan mencegah pembengkakan biaya proyek tanpa hasil.</p>
  <ul>
    <li>Lanjut ke kajian kasus renovasi sekolah di Bab 18.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17E terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17E menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus renovasi sekolah</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memadukan CPM, PERT, perataan pekerja, dan crashing untuk merampungkan renovasi tepat sebelum tahun ajaran baru. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi jadwal libur sekolah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Batas tenggat mutlak 30 hari kalender (sekitar 25 hari kerja) sebelum masuk kelas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi jadwal libur sekolah: Target D = 25 hari kerja.</li>
    <li>Batas tenggat mutlak 30 hari kalender (sekitar 25 hari kerja) sebelum masuk kelas.</li>
    <li>Contoh acuan: Kegiatan non-kritis seperti perbaikan pagar diberi fleksibilitas slack.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target D = 25 hari kerja (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar kegiatan mulai bongkar, atap, plafon, cat, hingga pembersihan.</p>
  <ul>
    <li>Gunakan relasi Target D = 25 hari kerja sesuai konteks spesifikasi jadwal libur sekolah.</li>
    <li>Jalankan langkah hitung: Susun daftar kegiatan mulai bongkar, atap, plafon, cat, hingga pembersihan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kegiatan non-kritis seperti perbaikan pagar diberi fleksibilitas slack.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kegiatan non-kritis seperti perbaikan pagar diberi fleksibilitas slack.</p>
  <ul>
    <li>Verifikasi tidak ada tugas melebihi tanggal masuk kelas.</li>
    <li>Periksa apakah kelonggaran (total float) tugas non-kritis berubah ketika durasi pendahulu bertambah 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18A tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18A dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

  <details>
  <summary><h3>B. Analisis jalur kritis dan varians PERT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan proyek normal T_e = 26 hari dengan SD = 2,0 hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis jalur kritis dan varians PERT: z = (25 - 26) / 2 = -0,50.</li>
    <li>Menemukan proyek normal T_e = 26 hari dengan SD = 2,0 hari.</li>
    <li>Contoh acuan: Tanpa intervensi, peluang renovasi tuntas di hari ke-25 hanya ≈ 30,85% (terlalu berisiko!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (25 - 26) / 2 = -0,50 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peluang selesai tepat waktu tanpa percepatan.</p>
  <ul>
    <li>Gunakan relasi z = (25 - 26) / 2 = -0,50 sesuai konteks analisis jalur kritis dan varians pert.</li>
    <li>Jalankan langkah hitung: Hitung peluang selesai tepat waktu tanpa percepatan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tanpa intervensi, peluang renovasi tuntas di hari ke-25 hanya ≈ 30,85% (terlalu berisiko!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa intervensi, peluang renovasi tuntas di hari ke-25 hanya ≈ 30,85% (terlalu berisiko!).</p>
  <ul>
    <li>Berapa hari perlu dipotong agar peluang mencapai minimal 84% (z=+1)?</li>
    <li>Hitung dampak penambahan satu pekerja pada durasi kegiatan kritis serta perubahan jadwal akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18B dikhususkan bagi proyek asiklik dengan hubungan finish-to-start baku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18B memperkuat transisi dari teori CPM deterministik menuju estimasi probabilistik PERT.</p>

  </details>

  <details>
  <summary><h3>C. Usulan crashing 3 hari termurah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memangkas T_e dari 26 menjadi 23 hari pada dua kegiatan kritis termurah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Usulan crashing 3 hari termurah: z_baru = (25 - 23) / 2 = +1,00.</li>
    <li>Memangkas T_e dari 26 menjadi 23 hari pada dua kegiatan kritis termurah.</li>
    <li>Contoh acuan: Dengan T_e=23 hari, peluang selesai tepat waktu melonjak dari 30,85% menjadi 84,13%!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z_baru = (25 - 23) / 2 = +1,00 (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kembali peluang tepat waktu sesudah pemangkasan 3 hari.</p>
  <ul>
    <li>Gunakan relasi z_baru = (25 - 23) / 2 = +1,00 sesuai konteks usulan crashing 3 hari termurah.</li>
    <li>Jalankan langkah hitung: Uji kembali peluang tepat waktu sesudah pemangkasan 3 hari.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dengan T_e=23 hari, peluang selesai tepat waktu melonjak dari 30,85% menjadi 84,13%!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan T_e=23 hari, peluang selesai tepat waktu melonjak dari 30,85% menjadi 84,13%!</p>
  <ul>
    <li>Pastikan tidak ada jalur hampir kritis lain yang menjadi penghalang.</li>
    <li>Catat apakah jalur paralel kedua berubah menjadi kritis saat tugas terpanjang dipangkas 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18C mempertahankan fokus pada penjadwalan proyek (CPM/PERT) dan ketergantungan antarkegiatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18C berperan menyiapkan parameter jadwal bagi tahap analisis jalur kritis dan pengendalian proyek.</p>

  </details>

  <details>
  <summary><h3>D. Perataan tenaga kerja dan pemantauan mingguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser perbaikan pagar ke pekan kedua memakai total slack.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perataan tenaga kerja dan pemantauan mingguan: Resource leveling tanpa menggeser T_e.</li>
    <li>Menggeser perbaikan pagar ke pekan kedua memakai total slack.</li>
    <li>Contoh acuan: Perataan menjaga jumlah tukang stabil sehingga koordinasi lapangan lebih aman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resource leveling tanpa menggeser T_e (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan rapat tinjauan tiap Senin pagi selama 4 minggu renovasi.</p>
  <ul>
    <li>Gunakan relasi Resource leveling tanpa menggeser T_e sesuai konteks perataan tenaga kerja dan pemantauan mingguan.</li>
    <li>Jalankan langkah hitung: Lakukan rapat tinjauan tiap Senin pagi selama 4 minggu renovasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Perataan menjaga jumlah tukang stabil sehingga koordinasi lapangan lebih aman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Perataan menjaga jumlah tukang stabil sehingga koordinasi lapangan lebih aman.</p>
  <ul>
    <li>Susun kriteria peringatan dini bila satu tugas kritis telat 1 hari.</li>
    <li>Bandingkan biaya tambahan lembur terhadap penghematan overhead harian apabila kegiatan dipercepat 1 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18D terbatas pada analisis waktu, float, jalur kritis, dan trade-off biaya percepatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18D menyambungkan struktur kegiatan dengan evaluasi ketepatan waktu dan alokasi sumber daya.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi akhir dan penutup Buku 25</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesis hasil CPM, PERT, dan crashing ke rekomendasi siap tanda tangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi akhir dan penutup Buku 25: Rekomendasi: Setujui crashing 3 hari + tinjauan mingguan.</li>
    <li>Menyintesis hasil CPM, PERT, dan crashing ke rekomendasi siap tanda tangan.</li>
    <li>Contoh acuan: Kombinasi jadwal terukur dan cadangan keyakinan 84% mengamankan hari pertama sekolah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi: Setujui crashing 3 hari + tinjauan mingguan (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup seluruh rangkaian Buku 25 (PERT dan CPM).</p>
  <ul>
    <li>Gunakan relasi Rekomendasi: Setujui crashing 3 hari + tinjauan mingguan sesuai konteks rekomendasi akhir dan penutup buku 25.</li>
    <li>Jalankan langkah hitung: Tutup seluruh rangkaian Buku 25 (PERT dan CPM).</li>
    <li>Uji silang hasil numerik terhadap contoh: Kombinasi jadwal terukur dan cadangan keyakinan 84% mengamankan hari pertama sekolah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi jadwal terukur dan cadangan keyakinan 84% mengamankan hari pertama sekolah.</p>
  <ul>
    <li>Tutup Buku 25 dan bersiap beralih ke Buku 26.</li>
    <li>Evaluasi ulang tanggal selesai proyek apabila satu kegiatan kritis tertunda 2 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18E tidak mencakup penjadwalan multi-proyek lintas divisi maupun simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18E dipakai langsung saat menyusun tabel audit kegiatan maupun skenario percepatan proyek.</p>

  </details>

</details>
