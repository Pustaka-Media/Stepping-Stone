<h1>Tangga yang Hidup: Ladder Diagram dan Interlock Dasar</h1>

<h2>Identitas Buku 15</h2>
<ul>
  <li><strong>Bidang:</strong> 02. Teknik Mesin</li>
  <li><strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika</li>
  <li><strong>Rumpun:</strong> PLC, SCADA, dan Otomasi Pabrik</li>
  <li><strong>Struktur:</strong> 18 bab, 92 subbab</li>
  <li><strong>Pembaca sasaran:</strong> Mahasiswa teknik mesin/mekatronika, teknisi otomasi, dan insinyur pemeliharaan pemula.</li>
</ul>

<h2>Daftar Bab Buku 15</h2>
<p><strong>Batas Cakupan:</strong> Bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; instruksi bit (kontak NO/NC, koil standar/negasi, R_TRIG/F_TRIG); pengunci diri (seal-in), Set/Reset, blok bistable SR/RS, dan Master Control Relay (MCR); timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); interlock (saling kunci); rangkaian praktis (start/stop, motor maju/mundur, timer bintang–segitiga tingkat pengantar); konvensi penamaan tag dan pelacakan gangguan dasar. Perangkat keras CPU/I/O berada di Buku 14; perbandingan lima bahasa IEC 61131-3 di Buku 16; instruksi aritmatika dan gerak di Buku 17; organisasi POU detail di Buku 18; jaringan komunikasi di Buku 20; HMI/SCADA di Buku 21; keselamatan fungsional mesin dan E-Stop di Buku 22; serta commissioning formal di Buku 23.</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Ladder Diagram (LD) dan Rel Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan peta kedudukan bahasa Ladder Diagram (LD) sesuai IEC 61131-3:2013, anatomi rel daya kiri–kanan, aliran logika, dan arah evaluasi pemindaian.</p>

  <details>
  <summary><h3>A. Kedudukan LD dalam Otomasi Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan LD sebagai bahasa grafis utama untuk logika diskrit dan interlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan alasan industri memilih LD untuk rangkaian diskrit dan batasnya dibanding bahasa lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul LD dari diagram skematik relai elektromagnetik.</li>
    <li>Kelebihan keterbacaan visual bagi teknisi pemeliharaan di panel pabrik.</li>
    <li>Perbedaan peran LD sebagai kontrol diskrit terhadap pemrograman aritmatika.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LD Ladder Diagram (bahasa grafis berbasis rel dan rung); diskrit sinyal biner TRUE/FALSE (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Petakan seluruh input biner (tombol, sakelar batas) di sisi kiri rung.</li><li>Hubungkan kombinasi kondisi Boolean menuju koil keluaran di sisi kanan.</li><li>Pastikan semua pernyataan mengikuti standar IEC 61131-3:2013.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Panel pompa air sederhana dengan 3 input diskrit (Start, Stop, Level) dan 1 keluaran (Pompa) cukup disusun dalam 1 rung LD. <strong>Latihan:</strong> Identifikasi dua jenis proses di bengkel yang lebih mudah dilacak dengan LD daripada kode teks.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan lengkap lima bahasa IEC 61131-3 (LD, FBD, ST, SFC, IL) berada di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengetahuan perangkat keras PLC dari Buku 14 menuju sintaks LD.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memprogram perhitungan PID atau matriks besar sepenuhnya dengan LD sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Rel Daya Kiri, Rung, dan Rel Kanan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur visual tangga listrik virtual tempat instruksi logika diletakkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tata letak rel kiri, anak tangga (rung), dan rel kanan secara benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rel daya kiri sebagai sumber status logika TRUE kontinu.</li>
    <li>Rung (network) sebagai satu baris evaluasi ekspresi Boolean.</li>
    <li>Rel daya kanan sebagai titik terminasi jalur keluaran koil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Power rail rel daya virtual (kiri=TRUE, kanan=terminasi); rung baris logika bernomor urut (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai setiap jalur logika dari rel daya kiri.</li><li>Susun elemen input (kontak) dari kiri ke kanan sebelum koil output.</li><li>Akhiri setiap cabang dengan satu atau lebih elemen koil menuju rel kanan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada program 10 rung (Rung 0 hingga Rung 9), setiap rung dievaluasi independen mulai dari rel kiri berstatus TRUE (1). <strong>Latihan:</strong> Gambarkan urutan posisi rel kiri, dua kontak seri, dan satu koil keluaran dalam bentuk teks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tegangan listrik fisik 24 VDC di terminal panel dibahas pada instalasi Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka visual bagi instruksi bit di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aliran arus di LD adalah arus fisik bolak-balik nyata, bukan evaluasi nilai logika.</p>
  </details>
  <details>
  <summary><h3>C. Arah Evaluasi Pemindaian Rung (Kiri ke Kanan, Atas ke Bawah)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak urutan penulisan rung terhadap nilai variabel pada satu siklus pemindaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup menelusuri urutan evaluasi PLC saat dua rung membaca dan menulis tag yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pemindaian berurutan rung 0 hingga rung terakhir.</li>
    <li>Perbedaan pembacaan memori citra input terhadap bit internal terbaru.</li>
    <li>Konsep efek keterlambatan satu siklus (one-scan delay).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Scan order urutan evaluasi (atas→bawah, kiri→kanan); t_scan waktu satu siklus (ms) (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi kondisi logika pada Rung N dari kiri ke kanan dan perbarui koil output di tabel memori.</li><li>Lanjutkan ke Rung N+1 memakai nilai terbaru dari bit internal yang baru ditulis.</li><li>Hitung jeda waktu respons bila suatu kontak dibaca di atas koil penulisnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika t_scan = 5 ms dan Rung 2 membaca koil internal M1 yang baru dihidupkan di Rung 8, M1 baru terbaca TRUE pada siklus berikutnya (jeda +5 ms). <strong>Latihan:</strong> Hitung jeda respons tambahan dalam ms jika sinyal melompati 2 rung terbalik dengan t_scan = 8 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur perangkat keras siklus pemindaian CPU secara umum dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Kritis untuk memahami prioritas koil set/reset di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh rung dievaluasi serentak paralel seperti kawat tembaga relai fisik.</p>
  </details>
  <details>
  <summary><h3>D. Aliran Logika Satu Arah vs Arus Listrik Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku cabang jembatan (bridge) pada relai keras dari evaluasi LD perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonversi skema relai jembatan agar sah dijalankan di LD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran evaluasi LD hanya bergerak dari kiri menuju kanan.</li>
    <li>Larangan arus balik vertikal ke kiri pada mayoritas kompilator PLC.</li>
    <li>Teknik duplikasi kontak untuk menggantikan jalur jembatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Power flow aliran logika Boolean satu arah; sneak path jalur arus balik ilegal (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi setiap cabang vertikal yang berpotensi mengalir ke kiri.</li><li>Pecah jalur jembatan menjadi dua cabang paralel terpisah menuju rel kanan.</li><li>Verifikasi tabel kebenaran gabungan sebelum dan sesudah konversi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada 3 kontak seri-jembatan A, B, C, jalur balik melalui B dari bawah ke atas tidak sah di LD sehingga ditulis ulang sebagai (A AND C) OR (B AND D). <strong>Latihan:</strong> Tuliskan bentuk persamaan Boolean setara tanpa jalur balik untuk dua kontak start paralel dengan satu kontak stop seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram daya tiga fasa untuk kontaktor motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari galat logika saat migrasi skema panel lama di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah skema jembatan listrik tua ke LD dan mengira PLC mengevaluasinya dua arah.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Boolean sebagai Padanan Matematis LD</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gambar kontak seri/paralel terhadap operator AND, OR, dan NOT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan satu rung LD ke persamaan Boolean dan memverifikasi tabel kebenarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontak seri ekuivalen operator konjungsi AND (·).</li>
    <li>Kontak paralel ekuivalen operator disjungsi OR (+).</li>
    <li>Kontak normally closed (NC) ekuivalen negasi NOT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Boolean algebra; Q := ekspresi logika; tabel kebenaran 2ⁿ kombinasi untuk n input (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah tiap segmen seri menjadi operasi AND dan segmen paralel menjadi OR.</li><li>Tentukan jumlah baris tabel kebenaran: N = 2ⁿ.</li><li>Uji nilai Q untuk seluruh kombinasi biner 0/1 guna memastikan bebas kondisi tak terduga.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rung dengan (Start OR Seal) seri dengan NOT Stop memiliki 3 variabel input → 2³ = 8 baris tabel kebenaran. Untuk Start=1, Seal=0, Stop=0: Q = (1 OR 0) AND NOT 0 = 1. <strong>Latihan:</strong> Hitung jumlah baris tabel kebenaran untuk rung interlock 4 variabel input (Start, Stop, OL, Door).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyederhanaan peta Karnaugh ukuran besar di atas 5 variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar analitis bagi seluruh rangkaian praktis di Bab 9–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda kurung saat menerjemahkan cabang paralel yang diserikan dengan kontak stop.</p>
  </details>
  <details>
  <summary><h3>F. Membaca Status Rung pada Mode Monitoring Online</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca sorotan warna aktif (TRUE) ketika melakukan pelacakan gangguan di editor PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat melokalisasi kontak pemutus yang menahan sebuah koil keluaran tetap OFF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator visual garis hijau/aktif untuk kondisi logika bernilai 1.</li>
    <li>Perbedaan warna antara status kontak aktif vs status fisik terminal input.</li>
    <li>Urutan penelusuran dari koil mati mundur ke kiri menuju kontak pemutus pertama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Online monitoring pemantauan nilai bit waktu nyata; RLO Result of Logic Operation (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa warna status pada koil target (ON atau OFF).</li><li>Telusuri mundur dari kanan ke kiri mencari elemen pertama yang memutus jalur TRUE.</li><li>Verifikasi apakah bit tersebut berasal dari sensor lapangan, timer, atau interlock.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika 4 kontak seri (A, B, C, D) hanya menampilkan garis aktif sampai B dan putus di C, maka fokus pemeriksaan lapangan langsung diarahkan ke tag C (hemat 75% waktu pelacakan). <strong>Latihan:</strong> Tentukan langkah cek pertama bila tombol Stop NC fisik tertekan tetapi indikator koil di PLC tetap hijau.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur keselamatan lockout-tagout (LOTO) di lapangan berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bekal pengujian setiap latihan rung di bab-bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah logika program padahal jalur terputus akibat kabel sensor fisik kendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Instruksi Bit Dasar: Kontak NO, NC, dan Koil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas instruksi biner paling dasar pada Ladder Diagram: Normally Open (NO), Normally Closed (NC), koil keluaran, dan negasi keluaran.</p>

  <details>
  <summary><h3>A. Kontak Normally Open (NO) — Pemeriksaan Nilai 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku instruksi kontak terbuka (--| |--) terhadap nilai memori biner TRUE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi status alir kontak NO saat tag input bernilai 0 maupun 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi lolos kontak NO: aktif hanya bila bit memori = 1 (TRUE).</li>
    <li>Perbedaan antara perangkat tombol fisik NO dan instruksi LD NO.</li>
    <li>Pemetaan sinyal sensor PNP/NPN ke status bit tabel input.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NO Normally Open (--| |--); tabel kebenaran: bit=0 → FALSE, bit=1 → TRUE (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Baca nilai bit tag di memori input (0 atau 1).</li><li>Teruskan logika TRUE hanya apabila RLO masuk = 1 AND bit tag = 1.</li><li>Catat nama tag yang jelas sesuai konvensi Bab 13.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tombol Start fisik NO yang sedang ditekan mengirim 24 VDC ke terminal DI → bit memori = 1 → kontak LD NO menutup dan meneruskan status TRUE. <strong>Latihan:</strong> Tentukan status keluaran rung bila RLO masuk = 1 dan dua kontak NO seri bernilai A = 1, B = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengkabelan sink/source perangkat keras DI dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari kombinasi kontak pengunci pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tombol fisik NC dengan instruksi kontak LD NC secara otomatis.</p>
  </details>
  <details>
  <summary><h3>B. Kontak Normally Closed (NC) — Pemeriksaan Nilai 0</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan logika terbalik instruksi kontak tertutup (--|/|--) terhadap bit memori FALSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari logika ganda (double negation) saat membaca tombol Stop fisik NC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi lolos kontak NC: aktif hanya bila bit memori = 0 (FALSE).</li>
    <li>Aturan klasik Stop fail-safe: tombol Stop fisik NC dipasangkan dengan kontak LD NO.</li>
    <li>Penggunaan kontak LD NC untuk membalik status bit internal atau sensor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NC Normally Closed (--|/|--) = NOT(tag); fail-safe putus kabel langsung menghentikan mesin (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa jenis kontak fisik di lapangan (NO atau NC).</li><li>Untuk Stop fisik NC (normal=1, ditekan/putus=0), gunakan kontak LD NO agar mesin mati saat kabel putus.</li><li>Gunakan kontak LD NC bila ingin mendeteksi kondisi tidak aktif (bit=0).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika Stop fisik adalah NC (keadaan diam mengirim 1), maka memakai kontak LD NO memberi hasil RLO = 1 saat diam, dan 0 saat ditekan atau kabel putus. <strong>Latihan:</strong> Tentukan apa yang terjadi pada motor jika Stop fisik NC justru diprogram dengan kontak LD NC.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan rangkaian E-Stop keselamatan fungsional penuh merupakan ranah Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi interlock motor maju/mundur di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kontak LD NC untuk tombol Stop fisik NC sehingga tombol harus ditekan untuk menjalankan motor.</p>
  </details>
  <details>
  <summary><h3>C. Koil Keluaran Standar (--( )--)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penulisan nilai Boolean langsung (TRUE/FALSE) ke bit memori atau terminal DO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengerti sifat koil standar yang selalu menimpa nilai lama pada setiap siklus pemindaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan langsung Q := RLO pada akhir rung.</li>
    <li>Satu koil hanya boleh ditulis di satu lokasi (aturan single-coil).</li>
    <li>Dampak bahaya koil ganda (double coil syndrome) pada alamat sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Standard coil --( )--; single-coil rule (1 alamat output = 1 rung penulis) (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung seluruh kondisi pengaktifan untuk satu keluaran Q.</li><li>Gabungkan semua syarat tersebut sebagai cabang paralel di satu rung tunggal.</li><li>Tulis alamat koil Q tepat satu kali di seluruh program.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika Rung 1 menulis Q0 = 1 tetapi Rung 5 menulis Q0 = 0 pada siklus sama, hasil akhir yang dikirim ke terminal DO fisik adalah 0 (last-rung-wins). <strong>Latihan:</strong> Perbaiki dua rung yang sama-sama menulis koil Lampu_Hijau menjadi satu rung tunggal dengan cabang OR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koil retentif memori baterai cadangan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat membedakan koil standar dari Set/Reset di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis alamat output fisik yang sama pada tiga rung berbeda untuk alasan kemudahan baca.</p>
  </details>
  <details>
  <summary><h3>D. Koil Negasi (--(/)--)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penulisan nilai terbalik Q := NOT(RLO) serta kapan sebaiknya dihindari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan koil negasi secara aman dan mengonversinya menjadi kontak negasi bila diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku Q = 1 saat rung bernilai 0, dan Q = 0 saat rung bernilai 1.</li>
    <li>Risiko salah baca oleh teknisi shift malam karena warna indikator terbalik.</li>
    <li>Alternatif lebih jernih: memakai kontak NC di depan koil standar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negated coil --(/)--; Q := NOT(RLO) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan apakah fungsi lebih jelas memakai --(/)-- atau kontak NC + --( )--.</li><li>Uji kondisi saat PLC baru beralih ke mode RUN (RLO=0 langsung mengaktifkan Q=1).</li><li>Tambahkan komentar rung eksplisit bila tetap memakai koil negasi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Indikator Lampu_Standby dengan RLO = status motor (0=berhenti, 1=jalan) menghasilkan Lampu_Standby = 1 saat motor berhenti. <strong>Latihan:</strong> Ubah rung Lampu_Standby memakai kontak NC Motor_Jalan menuju koil standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Sebagian vendor PLC lama tidak mendukung simbol koil negasi secara native.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi instruksi bit di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koil negasi untuk mengendalikan motor berbahaya sehingga menyala otomatis saat logika mati.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Sisi Naik (R_TRIG) dan Sisi Turun (F_TRIG)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pulsa satu siklus pemindaian saat sinyal berubah dari 0 ke 1 atau 1 ke 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan deteksi transisi tepi untuk pemicu hitung atau toggle tanpa pengulangan ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>R_TRIG menghasilkan TRUE tepat selama 1 siklus t_scan saat transisi 0 → 1.</li>
    <li>F_TRIG menghasilkan TRUE tepat selama 1 siklus t_scan saat transisi 1 → 0.</li>
    <li>Kebutuhan instance data memori internal untuk menyimpan status siklus sebelumnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_TRIG rising edge (CLK, Q); F_TRIG falling edge (CLK, Q); durasi pulsa = 1 × t_scan (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan sinyal input mentah ke pin CLK blok R_TRIG/F_TRIG.</li><li>Pastikan blok memiliki nama instance unik (tidak dipakai ulang di dua tempat).</li><li>Gunakan keluaran Q untuk memicu aksi sekali jalan (mis. tambah counter).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sensor botol aktif 200 ms pada PLC ber-t_scan = 4 ms terbaca 50 siklus berturut-turut; R_TRIG memotongnya menjadi tepat 1 pulsa berdurasi 4 ms. <strong>Latihan:</strong> Berapa kali pulsa terjadi pada R_TRIG bila tombol ditekan terus selama 1 detik dengan t_scan = 10 ms?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penghitung kecepatan tinggi perangkat keras (HSC) untuk encoder.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dipakai pada input counter di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai instance R_TRIG yang sama pada dua rung berbeda sehingga riwayat statusnya saling menimpa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pengunci Diri (Seal-In) dan Rangkaian Start/Stop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi paling ikonik dalam Ladder Diagram: rangkaian start/stop tiga kawat dengan kontak pengunci diri (seal-in).</p>

  <details>
  <summary><h3>A. Prinsip Rangkaian Start/Stop Tiga Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara tombol sesaat (momentary) mengunci koil tetap hidup setelah jari dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit dan menguji persamaan Boolean rangkaian start/stop seal-in standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontak pengunci (seal-in) dipasang paralel dengan tombol Start.</li>
    <li>Syarat pemutus (Stop, Overload) dipasang seri untuk menghentikan penguncian.</li>
    <li>Respons saat tombol Start dilepas vs saat tombol Stop ditekan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seal-in latching circuit: Q := (Start OR Q) AND Stop_NC AND OL_NC (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang kontak NO Start paralel dengan kontak NO milik koil Q sendiri.</li><li>Serikan kondisi Stop (fail-safe) dan kontak trip Overload termal.</li><li>Uji keempat transisi keadaan: diam → start → lepas start → stop.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Urutan 4 siklus: (1) Start=1,Stop=1,Q=0 → Q=1; (2) Start=0,Stop=1,Q=1 → Q=1; (3) Start=0,Stop=0,Q=1 → Q=0; (4) Start=0,Stop=1,Q=0 → Q=0. <strong>Latihan:</strong> Tuliskan hasil evaluasi Q jika Start=1, Stop=0 (ditekan), OL=1, dan nilai sebelumnya Q=0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengkabelan kontaktor daya tiga fasa dijelaskan pada referensi listrik industri.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar rangkaian jog/inching (3D) dan start/stop multi-stasiun (3C).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tombol Start seri di luar cabang seal-in sehingga motor mati begitu tombol dilepas.</p>
  </details>
  <details>
  <summary><h3>B. Prioritas Berhenti (Stop-Dominant) vs Start-Dominant</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan letak kontak Stop di luar vs di dalam cabang paralel Start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memastikan rangkaian motor selalu memprioritaskan perintah berhenti ketika kedua tombol aktif bersamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stop di luar cabang paralel → Stop-Dominant (aman).</li>
    <li>Stop hanya di dalam cabang seal-in → Start-Dominant (berbahaya).</li>
    <li>Evaluasi kasus tombol Start macet mekanis (stuck button).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stop-dominant: Q := (Start OR Q) AND Stop; Start-dominant: Q := Start OR (Q AND Stop) (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusikan kondisi uji Start = 1 dan Stop = 0 (keduanya aktif ditekan).</li><li>Pada Stop-dominant: (1 OR Q) AND 0 = 0 (mesin berhenti).</li><li>Pada Start-dominant: 1 OR (Q AND 0) = 1 (mesin tetap jalan!).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika tombol Start macet di 1 dan operator menekan Stop (0), Stop-dominant mematikan motor (Q = 0), sedangkan Start-dominant gagal menghentikannya. <strong>Latihan:</strong> Buktikan dengan substitusi biner bahwa Q = (Start OR Q) AND Stop bernilai 0 saat Start=1, Stop=0, Q_lama=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keamanan mesin PL/SIL penuh dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan pemilihan blok RS dibanding SR di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan kontak Stop seri hanya di bawah tombol Start bukan pada jalur utama menuju koil.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Start/Stop Multi-Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rangkaian seal-in untuk dua atau lebih lokasi panel kontrol (lokal dan jarak jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup menggabungkan beberapa tombol Start dan Stop tanpa merusak prioritas berhenti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua tombol Start dihubungkan paralel (logika OR).</li>
    <li>Semua tombol Stop dihubungkan seri (logika AND).</li>
    <li>Evaluasi salah satu Stop ditekan memutus keseluruhan sistem.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-station: Q := (Start1 OR Start2 OR Q) AND Stop1 AND Stop2 (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tambahkan setiap tombol Start baru secara paralel terhadap Start1 dan Q.</li><li>Tambahkan setiap tombol Stop baru secara seri di jalur utama menuju koil.</li><li>Uji kondisi silang: Start1 ditekan sementara Stop2 ditekan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan 2 stasiun, syarat jalan mensyaratkan minimal 1 Start aktif dan seluruh 2 Stop tidak ditekan (1 × 1 = 1). <strong>Latihan:</strong> Tentukan hasil Q untuk Start1=0, Start2=1, Stop1=1, Stop2=0.</p>
  <h4>Batas Cakupan</h4>
  <p>Jaringan komunikasi HMI/SCADA jarak jauh dibahas pada Buku 20–21.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat interlock multi-motor di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dua tombol Stop secara paralel sehingga kedua tombol harus ditekan bersama untuk berhenti.</p>
  </details>
  <details>
  <summary><h3>D. Mode Jog / Inching Tanpa Mengunci</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan fungsi gerak sesaat (jog) untuk penyetelan posisi konveyor atau mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan jalur Jog agar tidak ikut mengunci kontak seal-in utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tombol Jog mengaktifkan koil hanya selama tombol ditekan.</li>
    <li>Pemisahan cabang menggunakan kontak NC Jog di jalur seal-in.</li>
    <li>Pencegahan risiko motor terus berlari saat tombol Jog dilepas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jog circuit: Q := (Start OR (Q AND NOT Jog) OR Jog) AND Stop (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang kontak NC dari tombol Jog seri di dalam jalur seal-in Q.</li><li>Tambahkan cabang paralel NO Jog menuju koil Q (masih di belakang Stop).</li><li>Uji pelepasan tombol Jog: koil harus langsung kembali ke 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat Jog=1, seal-in terputus (NOT Jog = 0), tetapi koil tetap ON lewat cabang Jog. Begitu Jog dilepas (0), hasil Q kembali menjadi 0. <strong>Latihan:</strong> Uji kasus bila operator menekan Start dan Jog bersamaan (Start=1, Jog=1, Stop=1) lalu melepas Jog.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol posisi presisi motor servo dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ragam tombol operator dasar di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tombol Jog langsung paralel dengan Start sehingga ikut mengaktifkan seal-in permanen.</p>
  </details>
  <details>
  <summary><h3>E. Indikator Status Jalan, Berhenti, dan Trip</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan bit keluaran motor ke lampu panel sebagai umpan balik visual operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprogram tiga lampu status yang saling lepas tanpa kondisi tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lampu hijau = Motor_Jalan (1).</li>
    <li>Lampu merah = NOT Motor_Jalan AND NOT Motor_Trip.</li>
    <li>Lampu kuning = Motor_Trip (overload aktif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status lamps: H_Run := Q; H_Stop := NOT Q AND NOT Trip; H_Trip := Trip (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buat tiga rung terpisah masing-masing untuk lampu hijau, merah, dan kuning.</li><li>Pastikan saat Trip = 1, hanya lampu kuning menyala.</li><li>Cek apakah ada dua lampu yang menyala bertentangan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kondisi (Q=0, Trip=1) menghasilkan H_Run=0, H_Stop=0, H_Trip=1 — tepat 1 lampu aktif untuk menghindari kebingungan operator. <strong>Latihan:</strong> Tentukan status ketiga lampu bila (Q=1, Trip=0) dan (Q=0, Trip=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik alarm HMI tingkat pabrik dibahas pada Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 3 menuju instruksi Set/Reset di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan lampu hijau dari kontak tombol Start, bukan dari umpan balik koil Q atau aux contact.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Instruksi Set/Reset, Bistable SR/RS, dan MCR</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyimpanan status dengan koil Set/Reset, perbedaan blok standar IEC SR vs RS, serta kendali zona Master Control Relay.</p>

  <details>
  <summary><h3>A. Koil Set (S) dan Reset (R) untuk Penguncian Memori</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme dua koil terpisah yang menyimpan nilai bit hingga perintah lawan tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengerti bahwa koil Set hanya menaikkan bit ke 1 dan Reset hanya menurunkannya ke 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Set (S) bekerja bila RLO = 1 (menulis 1); bila RLO = 0 status bit tetap.</li>
    <li>Reset (R) bekerja bila RLO = 1 (menulis 0); bila RLO = 0 status bit tetap.</li>
    <li>Perbedaan dengan koil standar yang selalu menimpa nilai tiap siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Set --(S)-- / Reset --(R)--; sifat retentive-in-scan antar-rung (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Letakkan kondisi pengaktif pada rung koil Set.</li><li>Letakkan kondisi pemutus pada rung koil Reset.</li><li>Bandingkan urutan rung: instruksi yang muncul lebih akhir menang jika keduanya aktif serentak.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika Rung 1 menulis Set(M1)=1 dan Rung 4 menulis Reset(M1)=1 pada siklus sama, nilai akhir M1 adalah 0 (last-rung-wins). <strong>Latihan:</strong> Tentukan nilai akhir M1 bila Rung 1 adalah Reset(M1)=1 dan Rung 4 adalah Set(M1)=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyimpanan non-volatil saat listrik padam bergantung deklarasi RETAIN tiap vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan blok standar SR dan RS pada 4B–4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat koil Set untuk suatu alarm tetapi lupa menulis kondisi Reset.</p>
  </details>
  <details>
  <summary><h3>B. Blok Bistable SR (Set-Dominant)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan blok fungsi memori IEC 61131-3 yang memprioritaskan Set saat S dan R sama-sama TRUE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan menguji persamaan keadaan blok SR pada seluruh 4 kombinasi masukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin masukan S1 (Set dominan) dan R (Reset).</li>
    <li>Persamaan keadaan: Q1 := S1 OR (NOT R AND Q1).</li>
    <li>Skenario khusus ketika aktivasi dianggap lebih prioritas dari reset.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SR flip-flop (IEC 61131-3): saat S1=1, R=1 → Q1=1 (Bolton (2015), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan syarat pengaktifan ke S1 dan syarat penghentian ke R.</li><li>Uji tabel kebenaran keempat kombinasi (0,0), (0,1), (1,0), (1,1).</li><li>Hindari SR untuk koil penggerak motor berbahaya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada S1=1 dan R=1, blok SR menghasilkan Q1 = 1 OR (0 AND Q_lama) = 1 (Set mendominasi). <strong>Latihan:</strong> Sebutkan satu aplikasi indikasi non-berbahaya di mana logika Set-dominant dapat diterima.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan sintaks ST/FBD penuh ada di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung bagi blok RS pada 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai blok SR untuk mengendalikan pompa atau konveyor yang wajib berhenti saat Stop ditekan.</p>
  </details>
  <details>
  <summary><h3>C. Blok Bistable RS (Reset-Dominant)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pilihan standar industri yang memprioritaskan Reset saat S dan R aktif bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan blok RS untuk kendali motor dan interlock aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin masukan S (Set) dan R1 (Reset dominan).</li>
    <li>Persamaan keadaan resmi: Q1 := NOT R1 AND (S OR Q1).</li>
    <li>Mengapa RS selalu lebih aman daripada SR untuk motor, pemanas, dan katup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RS flip-flop (IEC 61131-3): saat S=1, R1=1 → Q1=0 (IronPLC; IEC 61131-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan Start (seri syarat izin jalan) ke pin S.</li><li>Hubungkan Stop OR Fault ke pin R1.</li><li>Verifikasi bahwa saat S=1 dan R1=1, keluaran Q1 wajib bernilai 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk motor konveyor (S=1, R1=1), hasil evaluasi adalah Q1 = NOT 1 AND (1 OR Q_lama) = 0 (motor mati). <strong>Latihan:</strong> Tentukan keluaran Q1 blok RS bila S=0, R1=0, dan nilai sebelumnya Q1=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan relai keselamatan perangkat keras E-Stop (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Pilihan terbaik menggantikan seal-in panjang di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menukar nama pin S1/R (SR) dengan S/R1 (RS) saat memilih blok di editor PLC.</p>
  </details>
  <details>
  <summary><h3>D. Master Control Relay (MCR) dan Kendali Zona</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan instruksi pengaktifan/penonaktifan satu blok rung sekaligus dengan satu kontak induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan perilaku keluaran koil standar vs Set/Reset di dalam zona MCR yang mati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MCR membingkai area rung awal hingga rung akhir (MCR_On → MCR_Off).</li>
    <li>Saat kondisi MCR = 0, semua koil non-retentif di dalam zona dipaksa ke 0.</li>
    <li>Koil Set/Latch atau counter mempertahankan nilai terakhirnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MCR Master Control Relay (instruksi zona program perangkat lunak) (Bolton (2015), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tempatkan syarat induk di rung pembuka MCR.</li><li>Tutup zona dengan instruksi penutup MCR yang sepadan.</li><li>Audit seluruh koil di dalam zona: tandai mana yang tetap terkunci bila MCR mati.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dalam zona 8 rung MCR berisi 5 koil standar dan 3 koil Set, saat MCR = 0 kelima koil standar mati tetapi 3 koil Set tetap bernilai 1 jika sebelumnya aktif. <strong>Latihan:</strong> Jelaskan mengapa koil penggerak konveyor berbahaya tidak boleh hanya mengandalkan MCR perangkat lunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Relai kontaktor pemutus daya utama keselamatan fisik (Hardwired MCR) dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan mode Auto/Manual pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mematikan MCR otomatis mereset seluruh timer dan koil Set di dalam zona tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Seal-In vs RS vs Set/Reset Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan tiga cara mengunci status agar kode mudah dibaca oleh teknisi pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pola penguncian paling jernih sesuai kompleksitas rangkaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seal-in ideal untuk logika start/stop 1–2 baris sederhana.</li>
    <li>Blok RS unggul saat syarat Set/Reset banyak dalam satu jaringan.</li>
    <li>Set/Reset terpisah cocok untuk penanda langkah (state) berjauhan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbacaan dan pemeliharaan kode (maintainability) (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jumlah kondisi pengaktif dan pemutus (≥4 syarat lebih rapi memakai RS).</li><li>Pastikan semua pasangan Set dan Reset mudah ditemukan lewat cross-reference.</li><li>Dokumentasikan alasan pemilihan pada komentar rung.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rangkaian 1 Start + 1 Stop paling ringkas memakai seal-in; 4 izin jalan + 3 syarat trip lebih bersih memakai blok RS. <strong>Latihan:</strong> Tentukan metode paling rapi untuk menyimpan status 'Mesin_Siap' yang dihidupkan di Rung 2 dan dimatikan di Rung 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Mesin keadaan (state machine) besar lebih sesuai dibangun dengan SFC (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan memori bit menuju instruksi waktu di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur seal-in dan koil Set/Reset pada alamat bit yang sama sehingga sulit dilacak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Timer On-Delay (TON) dan Perhitungan Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah blok fungsi timer standar IEC 61131-3 TON: pin IN, PT, Q, ET, diagram pewaktuan, serta batas resolusi siklus pemindaian.</p>

  <details>
  <summary><h3>A. Struktur Pin dan Prinsip Kerja TON</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan antarmuka standar IEC blok On-Delay Timer (TON).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan empat pin TON (IN, PT, Q, ET) dan memprediksi transisi keluarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IN (BOOL) pemicu hitung; PT (TIME) waktu target (Preset Time).</li>
    <li>Q (BOOL) aktif setelah ET mencapai PT; ET (TIME) waktu berjalan.</li>
    <li>Saat IN kembali ke 0, ET seketika di-reset ke T#0s dan Q menjadi 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TON On-Delay Timer; tipe data TIME (mis. T#5s, T#250ms) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Atur nilai PT sesuai kebutuhan tunda (mis. T#4s).</li><li>Pertahankan IN = 1 hingga ET ≥ PT agar Q berubah menjadi 1.</li><li>Jika IN turun ke 0 sebelum PT tercapai, hitungan gugur dan mulai ulang dari 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> TON dengan PT = T#5s menerima IN = 1 pada t = 0 s: di t = 3 s ET = 3 s (Q=0); di t = 5 s ET = 5 s (Q=1); saat IN = 0 di t = 7 s, ET = 0 s (Q=0). <strong>Latihan:</strong> Tentukan nilai ET dan Q pada t = 2 s, 6 s, dan 8 s bila PT = T#6s dan IN aktif t = 1–9 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Timer retentif (RTO) bukan blok dasar IEC 61131-3 standar meski tersedia di beberapa vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada timer bintang-segitiga di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap TON tetap melanjutkan hitungan setelah sinyal IN hilang sesaat (flicker).</p>
  </details>
  <details>
  <summary><h3>B. Diagram Pewaktuan (Timing Diagram) TON</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca dan menggambar grafik IN, ET, dan Q terhadap sumbu waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengenali efek pulsa pendek (glitch) yang lebih singkat dari PT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal menunjukkan waktu (s atau ms).</li>
    <li>Kurva ET menanjak linear 1:1 saat IN = 1.</li>
    <li>Pulsa IN yang durasinya kurang dari PT tidak pernah menaikkan Q ke 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Timing diagram; filter debounce perangkat lunak (durasi pulsa ≥ PT) (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Plot perubahan IN dari 0 ke 1 dan 1 ke 0.</li><li>Gambar tanjakan ET hingga mentok di nilai PT.</li><li>Aktifkan garis Q hanya selama ET = PT dan IN masih bernilai 1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sensor bergetar memicu pulsa IN = 1 selama 80 ms. Dengan TON PT = T#200ms, karena 80 ms kurang dari 200 ms, keluaran Q tetap 0 (gangguan terfilter). <strong>Latihan:</strong> Berapa durasi minimum pulsa IN agar TON dengan PT = T#350ms dapat menghasilkan Q = 1?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup filter perangkat keras RC pada modul input digital.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar membandingkan TON terhadap TOF dan TP di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh waktu mulai Q tepat saat IN naik, bukan saat ET mencapai PT.</p>
  </details>
  <details>
  <summary><h3>C. Akurasi Waktu TON dan Pengaruh Siklus Scan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih kecil waktu nyata akibat waktu pemindaian CPU (jitter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung batas kesalahan maksimum waktu tunda berbasis t_scan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu nyata tunda minimum = PT; maksimum sekitar PT + t_scan.</li>
    <li>Toleransi tinggi membutuhkan PT jauh lebih besar daripada t_scan.</li>
    <li>Pertimbangkan tugas siklik interupsi bila presisi milidetik kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Scan jitter Δt_err ≤ t_scan (ms); t_aktual ∈ [PT, PT + t_scan] (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat nilai waktu siklus maksimum PLC (mis. t_scan = 12 ms).</li><li>Hitung galat relatif: %Err = (t_scan / PT) × 100%.</li><li>Pastikan PT minimal 10× lebih besar dari t_scan agar galat di bawah 10%.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk PT = 1.000 ms dan t_scan = 15 ms, galat maksimum akibat scan adalah 1,5%. Untuk PT = 50 ms, galat melonjak ke 30%. <strong>Latihan:</strong> Hitung persentase galat maksimum untuk timer PT = 250 ms pada PLC dengan t_scan = 10 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfigurasi hardware interrupt tugas cepat dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali konsep waktu respons dari Buku 14 dan Bab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel timer PT = 10 ms pada PLC ber-t_scan = 20 ms dan mengharapkan ketepatan akurat.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Pemancar Pulsa Berulang (Flasher / Blinker)</h3></summary>
  <p><strong>Catatan:</strong> Merakit dua blok TON saling mengunci untuk menghasilkan sinyal kedip lampu alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan durasi ON dan OFF secara terpisah dari dua nilai PT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TON_1 mengatur waktu OFF (T_off), TON_2 mengatur waktu ON (T_on).</li>
    <li>Periode gelombang T_total = T_off + T_on; frekuensi f = 1 / T_total.</li>
    <li>Kontak NC dari TON_2 mereset TON_1 secara otomatis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Astabil / blinker; duty cycle = T_on / (T_on + T_off) × 100% (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang Enable AND NOT TON_2.Q menuju IN pada TON_1 (PT = T_off).</li><li>Pasang TON_1.Q menuju IN pada TON_2 (PT = T_on).</li><li>Ambil keluaran lampu berkedip dari TON_1.Q.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan T_off = 0,6 s dan T_on = 0,4 s: T_total = 1,0 s, f = 1,0 Hz, dan duty cycle = (0,4 / 1,0) × 100% = 40%. <strong>Latihan:</strong> Hitung periode total, frekuensi (Hz), dan duty cycle bila T_off = 1,5 s dan T_on = 0,5 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Beberapa PLC memiliki bit clock bawaan; blok TON diajarkan agar portabel lintas vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan lampu peringatan kuning berkedip dari Bab 3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan kontak NOT TON_2.Q sehingga blinker hanya menyala sekali lalu diam.</p>
  </details>
  <details>
  <summary><h3>E. Tunda Peringatan Awal (Pre-Start Alarm) Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan TON untuk membunyikan sirene peringatan sebelum motor konveyor mulai berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan keluaran sirene lebih dulu selama PT detik sebelum motor aktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Start mengunci bit izin_start; sirene berbunyi selama izin_start AND NOT TON.Q.</li>
    <li>Motor aktif hanya setelah TON.Q berubah menjadi 1.</li>
    <li>Menekan Stop segera memutus sirene maupun motor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-start warning; urutan tunda sekuensial berbasis 1 timer TON (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kunci permintaan jalan ke bit Izin_Konveyor lewat seal-in/RS.</li><li>Jalankan TON (PT = T#5s) dari Izin_Konveyor.</li><li>Aktifkan sirene saat Izin_Konveyor AND NOT TON.Q; aktifkan motor saat TON.Q = 1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika PT = 5 s, antara t = 0–5 s hanya sirene yang berbunyi (motor=0); mulai t = 5 s sirene padam dan motor jalan (motor=1). <strong>Latihan:</strong> Ubah logika sirene bila dikehendaki sirene tetap berbunyi 2 detik pertama setelah motor jalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem peringatan evakuasi darurat terintegrasi berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke timer tunda mati (TOF) di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan motor bersamaan dengan sirene di rung yang sama tanpa jeda aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Timer Off-Delay (TOF) dan Timer Pulse (TP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi keluarga timer IEC 61131-3 dengan Off-Delay (TOF) dan Pulse (TP), beserta perbandingan perilakunya terhadap TON.</p>

  <details>
  <summary><h3>A. Struktur Pin dan Prinsip Kerja TOF</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan blok timer tunda mati yang menahan keluaran tetap ON selama PT setelah input turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak keluaran TOF pada saat IN naik, IN turun, serta saat IN kembali naik di tengah hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat IN = 1, Q langsung bernilai 1 dan ET = T#0s.</li>
    <li>Saat IN turun ke 0, ET menghitung naik menuju PT sambil menahan Q = 1.</li>
    <li>Begitu ET = PT, Q padam menjadi 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TOF Off-Delay Timer; IN, PT, Q, ET (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan TOF untuk kipas pendingin atau lampu tunda mati.</li><li>Amati bahwa pulsa IN = 1 di tengah hitungan langsung mereset ET kembali ke 0.</li><li>Periksa perilaku saat PLC pertama kali beralih ke RUN.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> TOF (PT = T#10s): IN=1 di t=0 → Q=1; IN turun 0 di t=4 s → ET naik; di t=9 s ET=5 s (Q=1); di t=14 s ET=10 s (Q=0). <strong>Latihan:</strong> Tentukan waktu padam Q jika PT = T#8s, IN=1 di t=0–3 s, mati di t=3–7 s, nyala ulang di t=7–9 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi hardware off-delay relay panel.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi klasik pendingin kompresor atau lampu tangga otomatis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira TOF mulai menghitung ET ketika IN naik ke 1 seperti TON.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Pin dan Prinsip Kerja Timer Pulse (TP)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembangkit pulsa tunggal berdurasi tepat PT tanpa terpengaruh panjang sinyal pemicu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pulsa tetap TP dari durasi keluaran TON dan TOF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat IN berubah 0 → 1, Q segera menyala 1 dan ET menghitung dari 0 ke PT.</li>
    <li>Durasi Q = 1 selalu tepat PT.</li>
    <li>Pemicu ulang IN di tengah pulsa diabaikan (non-retriggerable).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TP Timer Pulse; non-retriggerable fixed pulse width = PT (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan pemicu ke IN blok TP dengan PT = durasi pulsa diinginkan.</li><li>Pastikan pemicu berikutnya masuk setelah ET selesai dan IN turun ke 0.</li><li>Gunakan TP untuk solenoid ejektor atau dosis katup waktu tetap.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> TP (PT = T#2s) dipicu IN = 1 selama 0,3 s → Q menyala tepat 2,0 s. Bila IN aktif 5,0 s → Q tetap mati setelah 2,0 s. <strong>Latihan:</strong> Berapa lama katup solenoid terbuka dengan TP PT = T#1,5s bila sensor aktif selama 4,0 s?</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi aliran volume dosis presisi ber-flowmeter dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan ketiga blok waktu pada 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan TP memperpanjang waktu keluaran saat tombol pemicu terus ditekan.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Perilaku TON, TOF, dan TP</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan ketiga blok timer standar IEC pada satu pola pulsa masukan yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup memilih jenis timer yang tepat tanpa mencoba-coba acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TON menunda nyala (Q aktif setelah tunda PT).</li>
    <li>TOF menunda mati (Q aktif selama IN=1 ditambah tunda PT).</li>
    <li>TP mengunci lebar pulsa tepat PT sejak tepi naik IN.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan TON / TOF / TP pada 1 siklus pemicu (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat waktu awal dan akhir sinyal IN (mis. t = 2 s s.d. t = 5 s, durasi 3 s).</li><li>Hitung durasi Q = 1 untuk PT = 2 s pada tiap blok.</li><li>Verifikasi: TON = 1 s (t=4–5); TOF = 5 s (t=2–7); TP = 2 s (t=2–4).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk IN aktif t = 0–6 s dan PT = 2 s: TON aktif 4 s (t=2–6), TOF aktif 8 s (t=0–8), dan TP aktif 2 s (t=0–2). <strong>Latihan:</strong> Hitung waktu mulai, berhenti, dan durasi Q untuk TON, TOF, dan TP bila IN aktif t=1–4 s dan PT=5 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Timer khusus vendor seperti TONR/TMR disebut hanya sebagai pembanding di 6D.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat merangkai logika gabungan timer–counter di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menggunakan TON untuk menahan lampu tetap hidup setelah sakelar dimatikan.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Membuat Timer Retentif Memakai Logika Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menjumlahkan akumulasi waktu kerja saat IN sering berhenti dan hidup kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami konsep timer retentif untuk mencatat jam operasi mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TON standar kehilangan ET saat IN turun ke 0.</li>
    <li>Gunakan pulsa 1 detik (blinker Bab 5D) + counter CTU (Bab 7) untuk akumulasi retentif.</li>
    <li>Sediakan tombol Reset khusus untuk mengembalikan total jam ke nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Retentive timing via 1 s pulse + CTU (jam kerja = CV / 3.600) (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kirim pulsa 1 s AND Motor_Jalan ke input CU counter CTU.</li><li>Biarkan CV bertahan meski Motor_Jalan berubah menjadi 0.</li><li>Hubungkan tombol Reset_Jam ke pin R counter.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Motor jalan 20 menit (1.200 s) lalu 40 menit (2.400 s): total CV = 3.600 pulsa (tepat 1,0 jam operasi). <strong>Latihan:</strong> Hitung nilai CV counter jika motor beroperasi 2 jam 15 menit memakai pulsa 1 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan jam perawatan berbasis database SCADA dibahas di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan logis langsung menuju Bab 7 (Counter).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan TON tunggal untuk menghitung total jam kerja mesin yang sering hidup–mati.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Kipas Pendingin Pasca-Henti Mesin (TOF)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan TOF untuk menjaga kipas pendingin tetap berputar setelah pemanas dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memastikan kipas langsung menyala saat pemanas aktif dan baru padam PT detik sesudahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungkan bit Pemanas_Aktif ke pin IN blok TOF.</li>
    <li>Atur PT sesuai kebutuhan pendinginan (mis. T#30s).</li>
    <li>Tambahkan tombol override pembersihan darurat bila diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Post-cooling timer menggunakan TOF (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Setel Pemanas_Aktif sebagai masukan IN blok TOF.</li><li>Hubungkan TOF.Q langsung ke koil Kipas_Pendingin.</li><li>Pastikan start ulang sebelum 30 s menjaga kipas tetap berjalan tanpa jeda.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pemanas menyala 120 s lalu mati; dengan TOF PT = 30 s, kipas tetap berputar hingga t = 150 s. <strong>Latihan:</strong> Ubah skenario jika kipas juga diminta mulai berputar 5 detik lebih dulu sebelum pemanas menyala.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan laju perpindahan panas termal konveksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok Timer (Bab 5–6) menuju Counter (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan tombol Stop langsung ke kipas sehingga kipas ikut berhenti sebelum suhu turun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Counter IEC 61131-3: CTU, CTD, dan CTUD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghitung naik (CTU), penghitung turun (CTD), serta penghitung dua arah (CTUD) dengan pemicu sisi naik.</p>

  <details>
  <summary><h3>A. Counter Up (CTU) — Menghitung Maju ke Preset</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan antarmuka standar blok penghitung naik CTU (CU, R, PV, Q, CV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan nilai CV dan status Q pada setiap transisi CU dari 0 ke 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CU masukan pulsa naik (0 → 1 menaikkan CV +1); R mereset CV = 0.</li>
    <li>PV (Preset Value) target integer; CV (Current Value) nilai kini.</li>
    <li>Q bernilai TRUE selama CV ≥ PV.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTU Count Up; tipe data INT; kondisi aktif Q := (CV ≥ PV) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang sinyal sensor melewati R_TRIG ke CU.</li><li>Setel PV sesuai jumlah kemasan (mis. 12 botol/dus).</li><li>Hubungkan sinyal reset siklus selesai ke pin R.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan PV = 12, setelah 11 botol lewat CV = 11 (Q=0); pada botol ke-12 CV = 12 (Q=1, dus penuh). <strong>Latihan:</strong> Tentukan nilai CV dan Q jika ada 15 pulsa masuk ke CTU ber-PV = 12 tanpa reset R.</p>
  <h4>Batas Cakupan</h4>
  <p>Overflow INT (+32.767) dihindari memakai DINT untuk hitungan jutaan (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan timer pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan reset R sehingga dus berikutnya langsung bernilai Q = 1.</p>
  </details>
  <details>
  <summary><h3>B. Counter Down (CTD) — Menghitung Mundur ke Nol</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan blok CTD (CD, LD, PV, Q, CV) untuk pelacakan sisa stok atau hitungan mundur batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membedakan pin Load (LD) pada CTD dari pin Reset (R) pada CTU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>LD mengisi ulang CV := PV (bukan nol).</li>
    <li>CD menurunkan CV −1 pada setiap transisi 0 → 1.</li>
    <li>Q bernilai TRUE selama CV ≤ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTD Count Down; LD Load Preset; kondisi aktif Q := (CV ≤ 0) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Aktifkan LD sesaat di awal batch untuk memuat PV ke CV.</li><li>Kirim pulsa pengeluaran barang ke pin CD.</li><li>Gunakan Q = 1 sebagai penanda batch habis.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Batch awal PV = 50: setelah 35 item keluar, CV = 15 (Q=0); setelah 15 item lagi keluar, CV = 0 (Q=1). <strong>Latihan:</strong> Tentukan CV dan Q pada CTD (PV = 20) setelah LD ditekan lalu menerima 22 pulsa CD.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai negatif CV tetap sah hingga batas bawah tipe INT (−32.768).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi penghitung batch di 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memicu pin LD sebelum mulai menghitung sehingga CV sudah 0 sejak awal.</p>
  </details>
  <details>
  <summary><h3>C. Counter Up/Down (CTUD) untuk Melacak Stok Zona</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah objek aktif di dalam konveyor, gudang kecil, atau ruang parkir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau kapasitas penuh (QU) sekaligus kosong (QD) dari satu blok CTUD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin CU menaikkan CV +1; pin CD menurunkan CV −1.</li>
    <li>QU aktif bila CV ≥ PV; QD aktif bila CV ≤ 0.</li>
    <li>Pin R mengembalikan CV ke 0; pin LD memuat PV ke CV.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTUD Count Up/Down; QU := (CV ≥ PV); QD := (CV ≤ 0) (Bolton (2015), Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan sensor masuk zona ke CU dan sensor keluar zona ke CD.</li><li>Setel PV = kapasitas maksimum zona.</li><li>Pakai QU menutup gerbang masuk dan QD menandai zona kosong.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ruang parkir kapasitas PV = 10: 7 masuk (CV=7), 3 keluar (CV=4), 6 masuk lagi (CV=10, QU=1 → lampu PENUH menyala). <strong>Latihan:</strong> Hitung nilai CV, QU, dan QD jika PV = 5, 4 benda masuk, 2 keluar, lalu 3 masuk kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Dua kendaraan serentak melewati sensor memerlukan dua jalur atau buffer perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat pemantauan kapasitas sistem pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan satu sensor saja di pintu dua arah sehingga tidak membedakan masuk vs keluar.</p>
  </details>
  <details>
  <summary><h3>D. Batas Frekuensi Pulsa Counter Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara lebar pulsa sensor dan waktu siklus PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup menghitung apakah objek bergerak terlalu cepat bagi counter LD biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu pulsa harus bertahan ON ≥ t_scan dan OFF ≥ t_scan.</li>
    <li>Periode minimum pulsa T_min ≥ 2 × t_scan.</li>
    <li>Frekuensi maksimum teoritis f_maks ≈ 1 / (2 × t_scan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_maks = 1 / (2 · t_scan) (Hz); T_pulsa ≥ t_scan (ms) (Petruzella (2017), Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ukur t_scan maksimum PLC (mis. 10 ms = 0,01 s).</li><li>Hitung f_maks = 1 / (2 × 0,01) = 50 Hz.</li><li>Bila melampaui f_maks, alihkan ke modul High-Speed Counter (HSC).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Botol melaju 80 botol/detik (lebar pulsa 6 ms) pada PLC ber-t_scan = 10 ms: pulsa terlewat karena 6 ms kurang dari 10 ms. <strong>Latihan:</strong> Hitung frekuensi maksimum teoritis counter LD bila PLC mencatat t_scan = 4 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman modul HSC khusus berada pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas CPU (Buku 14) ke akurasi hitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan sensor fotolistrik rusak saat kehilangan hitungan akibat pulsa lebih cepat dari scan.</p>
  </details>
  <details>
  <summary><h3>E. Cascading Dua Counter untuk Hitungan Besar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran Q counter pertama ke CU counter kedua guna menghitung nilai besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas total gabungan dua counter berseri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas gabungan = PV₁ × PV₂.</li>
    <li>Saat CTU₁ mencapai PV₁, CTU₁.Q memicu CU CTU₂ sekaligus mereset CTU₁.</li>
    <li>Cocok untuk pengelompokan unit (botol → dus → palet).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cascaded counters: Total = (CV₂ × PV₁) + CV₁ (Bolton (2015), Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang CTU₁ dengan PV₁ = jumlah botol/dus (mis. 24).</li><li>Hubungkan CTU₁.Q ke R CTU₁ dan ke CU CTU₂ (PV₂ = 50 dus/palet).</li><li>Hitung total unit dari (CV₂ × PV₁) + CV₁.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> PV₁ = 24 dan PV₂ = 50 (1.200 botol/palet): saat CV₂ = 12 dan CV₁ = 7, total = (12 × 24) + 7 = 295 botol. <strong>Latihan:</strong> Hitung total item jika PV₁ = 12, CV₂ = 8, dan CV₁ = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Instruksi aritmatika 32-bit DINT dibahas penuh pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kombinasi timer dan counter di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereset CTU₁ saat memicu CTU₂ sehingga CTU₂ hanya bertambah sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kombinasi Timer dan Counter pada Rangkaian Otomatis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan blok timer (Bab 5–6) dan counter (Bab 7) untuk menyelesaikan logika pengemasan, deteksi macet, dan siklus bertahap.</p>

  <details>
  <summary><h3>A. Deteksi Kemacetan Konveyor (Jam Detection)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi botol berhenti di depan sensor terlalu lama menggunakan timer TON.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan benda lewat normal dari kemacetan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor tertutup sesaat (mis. 0,4 s) saat botol melaju normal.</li>
    <li>Macet terjadi bila sensor tertutup kontinu melampaui PT (mis. T#3s).</li>
    <li>Keluaran TON.Q mengunci alarm Macet lewat blok RS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jam timer: IN := Sensor_Botol; PT &gt; t_lewat_normal (Petruzella (2017), Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan Sensor_Botol ke IN blok TON (PT = T#3s).</li><li>Pasang TON.Q ke S blok RS alarm Macet; tombol Reset_Alarm ke R1.</li><li>Uji normal (0,4 s) vs macet (4,0 s).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Botol normal melewati sensor 0,5 s. Dengan PT = 3,0 s, margin aman sebesar 6× lipat mencegah alarm palsu. <strong>Latihan:</strong> Tentukan PT yang masuk akal bila botol terpanjang melewati sensor selama 1,2 s pada kecepatan paling lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencegahan mekanis penumpukan botol di rel panduan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari pemahaman durasi pulsa Bab 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel PT lebih pendek daripada waktu lewat botol lambat sehingga memicu alarm palsu.</p>
  </details>
  <details>
  <summary><h3>B. Pengemasan Botol Berbatas Waktu dan Jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan CTU (hitung 6 botol) dan TON (jeda penggeser dus 2 detik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menyusun penghentian sementara konveyor botol saat dus penuh diganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CTU menghitung 6 botol lalu memicu status Dus_Penuh.</li>
    <li>Dus_Penuh menjalankan konveyor penggeser dus selama PT = T#2s.</li>
    <li>Selesai 2 s, TON.Q mereset CTU untuk siklus berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batching logic: CTU (PV=6) → TON (PT=2s) → Reset CTU (Bolton (2015), Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan Sensor_Botol melewati R_TRIG menuju CU CTU (PV = 6).</li><li>Kunci CTU.Q ke Ganti_Dus untuk menghentikan pengisian dan menjalankan TON 2 s.</li><li>Gunakan TON.Q mereset CTU dan membuka kunci Ganti_Dus.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada 600 botol/jam, terbentuk 100 dus/jam; total waktu ganti dus adalah 100 × 2 s = 200 s (5,6% waktu siklus). <strong>Latihan:</strong> Hitung jumlah dus/jam dan total waktu ganti dus untuk 1.200 botol/jam (PV = 12, PT = 3 s).</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan pengemas multi-stasiun kompleks lebih ideal disusun dengan SFC (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sekaligus Bab 2E, Bab 5A, dan Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai reset langsung CTU.Q tanpa jeda sehingga konveyor dus tidak sempat berpindah.</p>
  </details>
  <details>
  <summary><h3>C. Pembatas Percobaan Gagal (Retry Counter) Start Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan 3 kali percobaan start otomatis dengan jeda 5 detik sebelum mengunci Lockout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan TON jeda ulang dan CTU batas percobaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiap kegagalan start memicu jeda pendinginan TON (PT = T#5s).</li>
    <li>Setelah 3 kali gagal (CTU.CV = 3), sistem mengunci alarm Fault permanen.</li>
    <li>Start berhasil langsung mereset counter percobaan ke nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Retry limit: PV = 3 percobaan; lockout hingga operator menekan Reset (Petruzella (2017), Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kirim sinyal Gagal_Start ke CU CTU (PV = 3) dan mulai jeda TON 5 s.</li><li>Izinkan percobaan ulang hanya bila TON.Q = 1 AND NOT CTU.Q.</li><li>Reset CTU saat Mesin_Berhasil_Jalan atau Reset manual ditekan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan jeda 5 s, 3 kegagalan beruntun menghabiskan 3 × 5 s = 15 s sebelum alarm Lockout menghentikan sistem. <strong>Latihan:</strong> Berapa total waktu sebelum lockout bila batas percobaan dinaikkan menjadi 4 kali dengan jeda 8 s?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaman pembakaran boiler penuh wajib mengikuti standar NFPA/IEC keselamatan (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan peralatan dari kerusakan berulang saat gagal start.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan percobaan ulang tanpa batas yang membakar motor starter.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Frekuensi Aliran Lambat (Watchdog Pulsa)</h3></summary>
  <p><strong>Catatan:</strong> Memantau apakah poros berputar minimal sekali dalam rentang waktu PT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat pengawas putaran (motion watchdog) berbasis sensor proximity.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor berputar normal memicu transisi 0→1 dan 1→0 setiap siklus.</li>
    <li>Dua timer TON (diam di 0 dan diam di 1) mendeteksi poros macet di mana pun.</li>
    <li>Bila salah satu timer mencapai PT, alarm Poros_Macet aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stall watchdog: TON_H (IN=Prox) dan TON_L (IN=NOT Prox) (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ukur periode putaran paling lambat (60 rpm = 1 s/putaran).</li><li>Atur PT kedua timer ke ~2–3× periode (T#2,5s).</li><li>Gabungkan (TON_H.Q OR TON_L.Q) untuk mengunci alarm macet.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika poros 60 rpm berhenti tepat di depan sensor (Prox=1 terus), TON_H mencapai 2,5 s dan mematikan motor. <strong>Latihan:</strong> Tentukan PT watchdog yang aman untuk poros putaran 30 rpm (1 putaran tiap 2 s).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran rpm presisi menggunakan instruksi frekuensi/HSC berada di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi konveyor dari selip sabuk atau patah kopling.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai satu timer pada Prox=0 sehingga gagal mendeteksi macet tepat di depan sensor.</p>
  </details>
  <details>
  <summary><h3>E. Uji Simulasi Urutan Timer–Counter Sebelum Unduh</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel skenario uji (test case) untuk memverifikasi rung di simulator PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis minimal 3 kasus uji: normal, batas pinggir, dan gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat kondisi awal input, stimulasi langkah, dan keluaran harapan.</li>
    <li>Bandingkan status bit simulasi terhadap kolom harapan.</li>
    <li>Hanya nyatakan lulus bila seluruh skenario lulus tanpa efek samping.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Test table (Skenario | Input | Harapan | Aktual | Status) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Siapkan baris uji Normal (siklus berjalan hingga selesai).</li><li>Siapkan baris uji Batas (sinyal berhenti tepat sebelum PT).</li><li>Siapkan baris uji Gangguan (Stop ditekan saat timer sedang aktif).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari 4 skenario uji (Normal, Reset tengah, Batas PT−1, Stop darurat), kelulusan 4/4 (100%) wajib tercapai sebelum uji lapangan. <strong>Latihan:</strong> Susun satu baris kasus uji gangguan untuk rangkaian pengemasan Bab 8B.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur formal commissioning pabrik lengkap dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri blok kombinasi menuju pola saling kunci di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengunduh program ke mesin produksi tanpa pengujian simulasi meja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interlock (Saling Kunci): Konsep dan Pola Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prinsip interlock (saling kunci) dalam mencegah dua aksi saling bertentangan atau kondisi operasi yang membahayakan peralatan.</p>

  <details>
  <summary><h3>A. Apa Itu Interlock dan Mengapa Diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan interlock (syarat izin logis) dari urutan waktu biasa dan E-Stop keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan dua contoh pasangan kondisi saling melarang di mesin industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interlock mengizinkan atau menghalangi suatu keluaran berdasarkan status proses lain.</li>
    <li>Contoh klasik: katup isi tidak boleh buka saat katup kuras terbuka.</li>
    <li>Membedakan interlock peralatan (perangkat lunak) dari keselamatan manusia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permissive (izin boleh jalan) vs Interlock (pemutus wajib berhenti) (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftarkan semua keadaan saling bertentangan pada sebuah mesin.</li><li>Terjemahkan tiap larangan menjadi kontak NC seri di rung lawan.</li><li>Verifikasi apakah perlu interlock keras (hardwired) tambahan di luar PLC.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem 2 aksi (A=Maju, B=Mundur) memiliki 4 kombinasi; interlock menghapus kombinasi terlarang (A=1, B=1) sehingga tinggal 3 kombinasi sah. <strong>Latihan:</strong> Sebutkan satu pasang aksi yang saling dilarang pada tangki pencampur berpengaduk.</p>
  <h4>Batas Cakupan</h4>
  <p>Persyaratan keselamatan fungsional manusia (PL/SIL) wajib lewat perangkat keras khusus (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi Bab 10 (Motor Maju/Mundur).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan interlock perangkat lunak PLC biasa dengan rangkaian keselamatan E-Stop.</p>
  </details>
  <details>
  <summary><h3>B. Interlock Saling Silang (Cross-Interlocking) Dua Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Memasang kontak NC koil A di rung B dan kontak NC koil B di rung A secara simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan secara Boolean bahwa kedua keluaran mustahil aktif serentak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rung A memuat seri NOT B; rung B memuat seri NOT A.</li>
    <li>Persamaan: A := SyaratA AND NOT B; B := SyaratB AND NOT A.</li>
    <li>Pengecekan race condition saat kedua tombol ditekan pada siklus sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-interlock; invariansi mutu: A AND B = 0 selalu (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang kontak NC B sebelum koil A, dan kontak NC A sebelum koil B.</li><li>Uji kedua tombol ditekan bersamaan pada siklus yang sama (t = 0).</li><li>Tambahkan kontak NC tombol lawan agar tidak bergantung semata urutan rung.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika SyaratA=1 dan SyaratB=1 serentak (A=0, B=0 awal), Rung A berjalan dulu → A=1; lalu Rung B melihat NOT A = 0 → B=0. <strong>Latihan:</strong> Apa yang terjadi jika kedua tombol Start_Maju dan Start_Mundur tidak di-interlock silang tombolnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis waktu tunda mekanis kontaktor ada di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada kendali motor maju/mundur di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasang kontak NC B di rung A tanpa memasang kebalikannya di rung B.</p>
  </details>
  <details>
  <summary><h3>C. Interlock Sekuensial (Cascade / Dependent Start)</h3></summary>
  <p><strong>Catatan:</strong> Mengharuskan konveyor hilir jalan lebih dulu sebelum konveyor hulu boleh menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit urutan start berantai A → B → C dan mati serentak bila hilir berhenti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konveyor B hanya boleh start jika A sudah berjalan (A = 1).</li>
    <li>Jika A berhenti atau trip, B otomatis ikut berhenti mencegah penumpukan.</li>
    <li>Tambahkan tunda waktu antar-motor untuk membatasi arus start puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permissive cascade: B := (StartB OR B) AND StopB AND A (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Masukkan kontak NO status jalan A sebagai syarat seri di rung B.</li><li>Ulangi pola sama untuk C terhadap status jalan B.</li><li>Uji skenario trip konveyor A: pastikan B dan C seketika mati.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tiga konveyor (A=hilir, B=tengah, C=hulu): saat A trip (0), kondisi B dan C menjadi 0 dalam satu siklus pemindaian. <strong>Latihan:</strong> Urutkan mana yang dinyalakan paling awal untuk mencegah tumpahan bijih: Crusher atau Konveyor Keluar?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kapasitas beban motor listrik ada di Buku 10/11.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju aplikasi industri di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil status izin dari tombol Start A alih-alih kontak umpan balik jalan aktual A.</p>
  </details>
  <details>
  <summary><h3>D. Interlock Pintu Pelindung dan Batas Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sakelar batas (limit switch) agar mesin berhenti di ujung langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan kontak batas gerak di jalur penggerak yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>LS_Kanan hanya memutus perintah Gerak_Kanan.</li>
    <li>Perintah Gerak_Kiri tetap diizinkan agar meja mesin dapat mundur keluar.</li>
    <li>Evaluasi apakah sakelar batas memakai kontak fisik fail-safe (NC).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>End-of-travel interlock; LS_Kanan dan LS_Kiri (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang kontak LS_Kanan (fail-safe) seri pada rung Gerak_Kanan saja.</li><li>Pasang kontak LS_Kiri seri pada rung Gerak_Kiri saja.</li><li>Uji gerak keluar dari ujung kanan: hanya tombol Kiri boleh aktif.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ketika meja menekan LS_Kanan (0), Gerak_Kanan menjadi 0 sedangkan Gerak_Kiri tetap dapat dihidupkan menjauh dari dinding. <strong>Latihan:</strong> Jelaskan akibatnya jika LS_Kanan dipasang seri di atas kedua arah Gerak_Kanan dan Gerak_Kiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pintu pengaman manusia kelas PL d/e wajib memakai relai pengaman khusus (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada mesin pres dan pintu otomatis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kabel atau tag LS_Kanan dengan LS_Kiri sehingga meja menabrak batas ujung.</p>
  </details>
  <details>
  <summary><h3>E. Interlock Level Tangki dan Proteksi Dry-Run Pompa</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pompa berjalan kering saat tangki kosong serta mencegah luber saat penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menggabungkan sakelar level rendah dan tinggi dengan pita histeresis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level Rendah (LS_Low) mematikan pompa mencegah dry-run.</li>
    <li>Level Tinggi (LS_High) menghentikan pengisian mencegah luber.</li>
    <li>Pita mati (deadband) mencegah pompa hidup-mati cepat (chattering).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hysteresis control: Pump := (LS_High OR Pump) AND LS_Low (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan LS_High dan LS_Low sesuai arah kerja pompa (isi atau kuras).</li><li>Berikan jarak fisik memadai di antara kedua pelampung.</li><li>Tambahkan timer TON kecil (1–2 s) untuk meredam riak permukaan air.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tangki 1.000 L dengan LS_Low = 200 L dan LS_High = 900 L menghasilkan volume kerja aktif sebesar 700 L per siklus pompa. <strong>Latihan:</strong> Hitung volume kerja efektif per siklus jika tangki 2.500 L memiliki LS_Low = 400 L dan LS_High = 2.100 L.</p>
  <h4>Batas Cakupan</h4>
  <p>Kendali level kontinu memakai sensor analog 4–20 mA berada di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pola dasar interlock menuju aplikasi motor maju/mundur di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai satu pelampung tanpa histeresis sehingga pompa cepat terbakar karena chattering.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rangkaian Motor Maju/Mundur dan Interlock Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini merakit sistem motor bolak-balik tiga fasa: interlock tombol, interlock kontaktor perangkat lunak, interlock mekanis/keras, dan jeda mati pembalikan.</p>

  <details>
  <summary><h3>A. Struktur Logika Motor Maju/Mundur (Forward/Reverse)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kebutuhan dua koil (FWD dan REV) yang mustahil aktif bersamaan demi mencegah hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan Boolean kedua arah termasuk syarat Stop dan Overload.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tombol Start_FWD mengunci koil K_FWD; Start_REV mengunci koil K_REV.</li>
    <li>Keduanya wajib memuat syarat Stop dan OL_NC secara seri.</li>
    <li>Bahaya hubung singkat antar-fasa bila dua kontaktor daya menutup serentak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FWD := (Start_FWD OR FWD) AND Stop AND OL AND NOT REV; REV simetris (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Rakit rung FWD lengkap dengan seal-in dan kontak NC dari K_REV.</li><li>Rakit rung REV simetris dengan seal-in dan kontak NC dari K_FWD.</li><li>Uji kedua tombol Stop dan OL memutus kedua arah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada simulasi motor normal, saat FWD=1, nilai NOT FWD = 0 sehingga menekan Start_REV tidak akan menghidupkan K_REV. <strong>Latihan:</strong> Tentukan nilai FWD dan REV bila FWD=1, OL=0 (trip), dan Start_REV=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram daya tiga fasa pembalik urutan L1–L2–L3 dibahas pada instalasi kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung cross-interlock dari Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan interlock perangkat lunak PLC tanpa menyertakan interlock kontaktor keras.</p>
  </details>
  <details>
  <summary><h3>B. Interlock Tombol (Pushbutton Interlocking)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kontak NC tombol lawan agar operator dapat berpindah arah langsung dengan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengerti perbedaan tombol saling silang dari interlock koil saja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai tombol ganda (1 NO + 1 NC) atau kontak NC input lawan di rung.</li>
    <li>Menekan Start_REV langsung memutus penguncian FWD.</li>
    <li>Mencegah kondisi balap ketika kedua tombol ditekan bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pushbutton interlock: FWD memuat NOT Start_REV; REV memuat NOT Start_FWD (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang kontak NC dari tag Start_REV seri pada rung FWD.</li><li>Pasang kontak NC dari tag Start_FWD seri pada rung REV.</li><li>Uji kasus penekanan kedua tombol serentak: kedua koil tetap 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ketika motor maju (FWD=1) dan operator menekan Start_REV (1), jalur FWD terputus (NOT 1 = 0) sekaligus mengizinkan peralihan ke REV setelah jeda aman. <strong>Latihan:</strong> Tentukan apa yang terjadi bila kedua tombol Start_FWD dan Start_REV ditekan bersamaan pada rancangan ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tombol fisik darurat Stop terpisah tetap wajib ada di panel.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi lapisan pengaman ganda bersama 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan operator langsung membalik putaran motor besar tanpa jeda berhenti.</p>
  </details>
  <details>
  <summary><h3>C. Jeda Waktu Mati (Dead-Time) Sebelum Pembalikan Arah</h3></summary>
  <p><strong>Catatan:</strong> Memberi waktu tunda menggunakan timer TOF/TON agar busur api kontaktor padam dan rotor berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung durasi dead-time minimum saat membalik arah putaran motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Timer jeda aktif ketika koil FWD maupun REV baru saja dimatikan.</li>
    <li>Perintah arah berlawanan tertahan sampai waktu inersia berhenti terlewati.</li>
    <li>Mencegah lonjakan arus pengereman berlebih (plugging current).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reversing dead-time: PT_jeda ≥ t_mati_kontaktor + t_henti_rotor (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ukur waktu pelepasan busur kontaktor (~30–50 ms) dan waktu berhenti rotor (mis. 3 s).</li><li>Pasang timer jeda (PT = T#4s) yang aktif setelah kedua koil 0.</li><li>Izinkan start arah baru hanya setelah timer jeda selesai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika rotor berhenti dalam 2,5 s dan kontaktor lepas dalam 0,05 s, maka dead-time aman minimum ≥ 2,55 s (praktis dipilih T#3s–T#4s). <strong>Latihan:</strong> Hitung dead-time aman minimum jika waktu deselerasi rotor adalah 5,2 s dengan margin keamanan +20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengereman dinamik menggunakan VFD/inverter berada di luar cakupan LD dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali timer tunda pada rangkaian aplikasi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jeda hanya 10 ms padahal kontaktor fisik memerlukan waktu lepas mekanis 40 ms.</p>
  </details>
  <details>
  <summary><h3>D. Interlock Perangkat Lunak vs Interlock Keras (Hardwired)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan keharusan dua lapis perlindungan pada beban daya berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kontak NC fisik kontaktor wajib dipasang seri di luar PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PLC rentan terhadap kondisi output lengket (welded relay DO) atau force-bit.</li>
    <li>Interlock mekanis fisik (tuas pengunci antar-kontaktor) mencegah dua kontaktor menutup bersama.</li>
    <li>Interlock elektrik keras memakai kontak bantu NC fisik pada koil A1–A2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Defense in depth: PLC interlock + hardwired NC auxiliary + mechanical latch (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang interlock logika di dalam LD (lapis 1).</li><li>Rangkai kontak bantu NC kontaktor FWD seri dengan koil REV fisik di panel (lapis 2).</li><li>Gunakan unit mechanical interlock fisik pada rel kontaktor (lapis 3).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika output DO PLC rusak menempel ON pada jalur FWD, kontak bantu NC fisik FWD di panel tetap memutus daya ke koil REV sehingga hubung singkat dicegah. <strong>Latihan:</strong> Sebutkan tiga lapis perlindungan pada rangkaian motor maju/mundur daya besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan kapasitas pemutus arus (kA) MCB/MCCB.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas terhadap keselamatan fungsional di Buku 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kabel interlock fisik di panel dengan alasan 'sudah ada di program PLC'.</p>
  </details>
  <details>
  <summary><h3>E. Umpan Balik Kontaktor (Aux Contact Feedback)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi ketidaksesuaian antara perintah output PLC dan status penutupan fisik kontaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat alarm gagal jalan (feedback fault) memakai timer TON.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika perintah DO = 1 tetapi feedback DI = 0 selama &gt; PT (mis. 500 ms), muncul alarm.</li>
    <li>Sama halnya bila DO = 0 tetapi feedback DI = 1 (indikasi kontaktor lengket/welded).</li>
    <li>Pengamanan ini mencegah PLC menganggap motor sudah berputar padahal kontaktor tidak menutup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Feedback discrepancy: Fault := TON(DO XOR DI_FB, PT=500ms) (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan kontak bantu NO kontaktor ke terminal DI PLC sebagai tag FB_FWD.</li><li>Evaluasi kondisi berbeda: (DO_FWD AND NOT FB_FWD) OR (NOT DO_FWD AND FB_FWD).</li><li>Kunci alarm Gagal_Kontaktor bila selisih bertahan lebih dari 500 ms.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan waktu tutup normal kontaktor 40 ms, menetapkan PT = 500 ms memberi margin lebih dari 12× lipat sebelum alarm discrepancy berbunyi. <strong>Latihan:</strong> Tentukan status alarm bila DO_FWD = 1, FB_FWD = 0, dan kondisi ini baru berlangsung selama 120 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnostik arus fasa memakai current transformer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju pengantar timer bintang-segitiga Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil status 'motor berjalan' langsung dari koil DO PLC tanpa umpan balik kontaktor fisik.</p>
  </details>
  <details>
  <summary><h3>F. Checklist Uji Meja Rangkaian Maju/Mundur</h3></summary>
  <p><strong>Catatan:</strong> Merangkum enam skenario wajib sebelum rangkaian maju/mundur dihubungkan ke motor nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup memverifikasi nol kemungkinan hubung singkat pada seluruh kombinasi tombol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji start normal maju, stop, lalu jeda dead-time sebelum mundur.</li>
    <li>Uji tekan kedua tombol serentak serta simulasi trip overload.</li>
    <li>Uji skenario feedback discrepancy (kontaktor macet).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist FAT 6 poin (lulus 6/6 wajib sebelum energi daya dihubungkan) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jalankan 6 uji: (1) FWD normal, (2) Stop, (3) Dead-time, (4) Dual-press, (5) OL trip, (6) FB fault.</li><li>Catat nilai bit aktual pada tiap langkah.</li><li>Tandai LULUS hanya jika seluruh 6 uji sesuai tabel kebenaran.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Skor pengujian 5/6 (mis. dual-press masih menyalakan FWD sebentar) berstatus GAGAL dan dilarang masuk tahap penyalaan motor. <strong>Latihan:</strong> Tambahkan satu skenario uji ke-7 khusus untuk kasus tombol Stop macet tertekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian komisioning lapangan lengkap dibahas pada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi transisi logis ke rangkaian motor bintang-segitiga di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghubungkan daya 380 V ke motor sebelum menguji logika dead-time dan dual-press.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Timer Bintang–Segitiga (Star–Delta) Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan urutan logis perpindahan start bintang (Y) ke jalan segitiga (Δ) memakai 3 koil kontaktor, 1 timer TON, dan interlock jeda transisi.</p>

  <details>
  <summary><h3>A. Tujuan Pengurangan Arus Start Bintang–Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa motor induksi besar dimulai dalam sambungan bintang sebelum pindah ke segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami rasio arus dan torsi awal antara sambungan Y dan Δ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan bintang menurunkan tegangan tiap belitan sebesar 1/√3 (≈57,7%).</li>
    <li>Arus start dan torsi awal turun menjadi tepat 1/3 (≈33,3%) dari start langsung (DOL).</li>
    <li>Motor pindah ke segitiga setelah kecepatan mendekati nominal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_start_Y = (1/3) · I_start_DOL; V_phase_Y = V_line / √3 (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bandingkan arus start langsung (DOL) motor (tipikal 6× I_nominal).</li><li>Hitung arus start bintang = (1/3) × I_DOL.</li><li>Tentukan kebutuhan jeda waktu akselerasi sebelum pindah ke Δ.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Motor berarus nominal 40 A memiliki arus start DOL ≈ 240 A (6×). Memakai start bintang menurunkannya menjadi 240 / 3 = 80 A (hanya 2× I_nominal). <strong>Latihan:</strong> Hitung perkiraan arus start bintang (A) untuk motor berarus nominal 60 A jika I_DOL = 6 × I_nominal.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan daya mekanis kurva beban-kecepatan dan VFD dibahas di luar lingkup LD pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar merancang logika tiga kontaktor pada subbab 11B–11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai start bintang–segitiga pada motor yang hanya dirancang untuk sambungan DOL tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Urutan Tiga Kontaktor: Utama (KM), Bintang (KS), Segitiga (KD)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pengaktifan bertahap kontaktor Utama, Bintang, dan Segitiga selama satu siklus start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan status ketiga koil pada fase Diam, Bintang, Transisi, dan Segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase Diam: KM=0, KS=0, KD=0.</li>
    <li>Fase Bintang (0 s.d. PT): KM=1, KS=1, KD=0.</li>
    <li>Fase Segitiga (setelah PT + jeda): KM=1, KS=0, KD=1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>3 kontaktor: KM (Main), KS (Star), KD (Delta); syarat mutlak KS AND KD = 0 (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kunci permintaan Start ke KM (Main) sekaligus memulai TON_Star (PT = T#6s–T#10s).</li><li>Aktifkan KS saat KM = 1 AND NOT TON_Star.Q AND NOT KD.</li><li>Aktifkan KD setelah jeda transisi selesai dan KS dipastikan 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan waktu bintang 8,0 s dan jeda mati 0,05 s: KM=1 sejak t=0; KS=1 selama t=0–8,0 s; transisi mati di t=8,00–8,05 s; KD=1 mulai t=8,05 s. <strong>Latihan:</strong> Tuliskan tabel status (KM, KS, KD) pada t = 3 s, t = 8,02 s, dan t = 10 s untuk skenario di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengkabelan fisik enam terminal kumparan U1–V1–W1–U2–V2–W2 dibahas di instalasi listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan interlock silang KS/KD dari Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan KS dan KD bersama sehingga langsung terjadi hubung singkat tiga fasa.</p>
  </details>
  <details>
  <summary><h3>C. Jeda Transisi Terbuka (Open-Transition Dead-Time)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran timer kedua kecil (50–100 ms) agar kontaktor bintang benar-benar terbuka sebelum segitiga menutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung mengapa jeda transisi harus lebih besar dari waktu lepas kontaktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah TON_Star selesai, KS dimatikan lebih dulu.</li>
    <li>Timer transisi TON_Trans (PT = T#50ms–T#100ms) memberi jeda aman.</li>
    <li>KD baru boleh diaktifkan setelah TON_Trans.Q = 1 AND NOT KS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Open-transition timer: PT_trans &gt; t_release_KS (ms) (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat waktu lepas mekanis kontaktor bintang (tipikal 20–40 ms).</li><li>Setel TON_Trans minimal 2× waktu lepas (mis. T#80ms–T#100ms).</li><li>Sertakan kontak NC fisik KS seri dengan koil KD di panel.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika waktu lepas mekanis kontaktor KS adalah 30 ms, menyetel TON_Trans = 100 ms memberi margin aman lebih dari 3× lipat. <strong>Latihan:</strong> Evaluasi risiko menyetel TON_Trans = 15 ms bila waktu lepas kontaktor KS adalah 35 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem transisi tertutup (closed-transition) dengan resistor khusus tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan dead-time motor maju/mundur pada Bab 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan KD di rung berikutnya tanpa menunggu jeda lepas kontak fisik KS.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Stop dan Overload Saat Berada di Fase Bintang</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tombol Stop atau trip Overload seketika memutus KM, KS, dan KD pada fase mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi bahwa timer TON_Star ikut ter-reset saat motor dimatikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stop atau OL memutus koil KM.</li>
    <li>Karena KS, KD, dan TON_Star semuanya di-AND-kan dengan KM, ketiganya langsung kembali ke 0.</li>
    <li>Saat Start ditekan ulang, siklus selalu dimulai dari fase Bintang lagi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Master enable KM: hilangnya KM mereset KS, KD, dan timer secara otomatis (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Letakkan syarat Stop dan OL pada jalur induk pengaktif KM.</li><li>Pasang kontak NO KM sebagai syarat seri di rung KS, KD, dan TON_Star.</li><li>Uji pemutusan pada t = 4 s (fase Bintang) dan t = 20 s (fase Segitiga).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika motor dihentikan pada t = 4 s (ET = 4 s), KM turun ke 0 → KS=0, KD=0, dan ET seketika kembali ke T#0s siap start ulang. <strong>Latihan:</strong> Tentukan akibatnya bila kontak KM tidak dipasang seri di depan TON_Star.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi relay beban lebih thermal di posisi line vs phase winding dibahas di kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan bintang-segitiga menuju migrasi skema relai Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan reset timer saat Stop sehingga start ulang langsung melompat ke sambungan Segitiga.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Waktu Akselerasi Bintang yang Wajar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas waktu bintang agar tidak terlalu singkat (lonjakan arus) maupun terlalu lama (panas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah nilai PT bintang sesuai beban inersia motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban ringan (pompa kecil/kipas rendah inersia): biasanya 4–7 s.</li>
    <li>Beban berat (kipas besar/kompresor): biasanya 8–15 s.</li>
    <li>Jika motor tidak mencapai kecepatan nominal setelah PT, periksa beban atau torsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rule of thumb PT_star: pindah ke Δ saat putaran ≈ 80–90% kecepatan sinkron (Petruzella (2017), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pantau arus fasa selama pengujian start awal.</li><li>Tunggu sampai arus bintang turun mendekati stabil sebelum berpindah ke Δ.</li><li>Sesuaikan PT dengan margin +1 s di atas waktu stabil tersebut.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kipas sentrifugal besar memerlukan 9 s untuk mencapai ~85% putaran penuh; PT_star disetel ke 10 s (bukan 3 s yang menimbulkan lonjakan arus besar saat pindah Δ). <strong>Latihan:</strong> Sebutkan gejala di tang amper (clamp meter) bila PT_star disetel terlalu singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kurva torsi-kecepatan motor induksi berada pada disiplin Kelistrikan (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke teknik migrasi skema relai di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel semua motor di pabrik ke satu angka PT seragam tanpa melihat beban inersia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Konversi Skema Relai Keras ke Ladder Diagram</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode sistematis menerjemahkan gambar diagram tangga relai lama di panel ke program PLC LD yang bersih dan fail-safe.</p>

  <details>
  <summary><h3>A. Memetakan Input/Output Fisik dari Skema Panel</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi seluruh sakelar, sensor, kontaktor, dan lampu sebelum menulis satu rung pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel pemetaan I/O (tag, tipe NO/NC fisik, alamat terminal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan komponen pemberi sinyal (DI) dari beban penggerak (DO).</li>
    <li>Catat apakah kontak fisik tombol berupa NO atau NC.</li>
    <li>Jangan mengonversi relai bantu internal lama menjadi I/O fisik (cukup bit memori M).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel I/O mapping (Tag | Deskripsi | Fisik NO/NC | Alamat) (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar semua tombol/sensor lapangan ke kolom DI.</li><li>Daftar semua koil kontaktor/lampu ke kolom DO.</li><li>Ganti seluruh relai bantu (CR1, CR2) dengan tag memori internal Boolean.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Panel lama berisi 2 tombol, 1 overload, 4 relai bantu CR, dan 2 lampu: hanya membutuhkan 3 DI dan 2 DO pada PLC (4 CR menjadi bit internal, hemat 4 titik DO). <strong>Latihan:</strong> Hitung jumlah DI dan DO minimum untuk panel dengan Start, Stop, LS1, 3 relai bantu, 1 kontaktor, dan 1 lampu.</p>
  <h4>Batas Cakupan</h4>
  <p>Penetapan ukuran modul cadangan I/O (spare 20%) dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat penamaan tag baku di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan relai bantu CR lama ke modul output PLC hanya karena mengikuti gambar lama.</p>
  </details>
  <details>
  <summary><h3>B. Menerjemahkan Logika Kontak Stop NC Fail-Safe</h3></summary>
  <p><strong>Catatan:</strong> Memastikan prinsip pemutusan kawat tetap berjalan aman setelah dikonversi ke perangkat lunak PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca tidak terjebak membalik simbol kontak NC skema keras secara harfiah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di skema keras, Stop fisik berupa NC agar saat kabel putus daya terputus.</li>
    <li>Di input PLC, saat diam sinyal Stop bernilai 1; saat ditekan/putus bernilai 0.</li>
    <li>Maka di program LD wajib memakai kontak NO (--| |--) agar tetap fail-safe.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas Stop: fisik NC + program LD NO = fail-safe (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tandai setiap perangkat stop/batas sebagai fail-safe NC fisik.</li><li>Verifikasi nilai bit di PLC: diam = 1, ditekan/putus = 0.</li><li>Gunakan kontak LD NO pada program dan uji simulasi kabel dicabut.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada uji cabut kabel terminal Stop fisik, sinyal DI turun dari 1 ke 0 → kontak LD NO terbuka → motor langsung berhenti (lulus uji fail-safe). <strong>Latihan:</strong> Tuliskan status motor jika kabel terminal Stop putus pada dua kasus: (a) LD NO, (b) LD NC.</p>
  <h4>Batas Cakupan</h4>
  <p>Perangkat keselamatan E-Stop Kategori 3/4 tetap wajib diputus keras di luar PLC (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang pengingat vital dari Bab 2B dalam konteks migrasi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin simbol NC dari gambar kertas lama langsung ke editor PLC.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah Mode Auto/Manual Memakai Selektor</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan jalur kendali otomatis (sensor/timer) dari kendali manual (tombol operator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah perintah Auto dan Manual saling bertabrakan pada satu keluaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selektor 2 posisi (Manual=0, Auto=1) memilih cabang aktif.</li>
    <li>Cabang Auto di-AND-kan dengan tag Mode_Auto; cabang Manual dengan NOT Mode_Auto.</li>
    <li>Keduanya bermuara ke satu koil tunggal (menghindari double coil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode selector: Q := ((Auto_Cmd AND Mode_Auto) OR (Man_Cmd AND NOT Mode_Auto)) AND Safety (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buat tag Mode_Auto dari sakelar selektor panel.</li><li>Gabungkan cabang Auto dan Manual secara paralel dalam satu rung tunggal.</li><li>Pastikan syarat Stop/OL berada di luar cabang keduanya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat Mode_Auto = 0 (Manual), meski sensor level memerintahkan Auto_Cmd = 1, cabang Auto bernilai 0 sehingga operator memegang kendali penuh. <strong>Latihan:</strong> Tambahkan posisi tengah 'OFF' (selektor 3 posisi: Man/Off/Auto) ke dalam persamaan Boolean di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan izin akses level operator HMI dibahas pada Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan struktur kode modular rapi pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dua rung terpisah untuk Auto dan Manual yang sama-sama menulis alamat koil pompa yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Transisi Awal Saat PLC Berpindah ke RUN (First Scan)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bit khusus siklus pertama untuk menginisialisasi status aman ketika PLC baru menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengerti pentingnya mereset bit alarm palsu atau urutan setengah jalan saat daya pulih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bit First_Scan bernilai 1 hanya pada siklus pemindaian pertama setelah RUN.</li>
    <li>Dipakai untuk memuat nilai awal counter CTD atau mereset status Auto sementara.</li>
    <li>Mencegah mesin tiba-tiba bergerak sendiri seketika listrik pabrik kembali menyala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>First scan bit (S:FS / FirstScan); inisialisasi aman saat startup (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan kontak First_Scan untuk mereset bit pengunci motor dan perintah Auto.</li><li>Muat nilai awal preset yang aman ke register/counter.</li><li>Uji simulasi pemadaman lalu penyalaan ulang PLC.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bila listrik padam saat motor berjalan di langkah 3, First_Scan mereset status ke Langkah 0 (Diam) sehingga mesin tidak langsung bergerak menimpa pekerja. <strong>Latihan:</strong> Sebutkan dua bit yang wajib di-reset pada siklus First_Scan saat mesin baru dihidupkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian memori retentif NVRAM tiap merek PLC berada di Buku 14/18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan konversi skema lama menuju standar penamaan tag di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bit motor tetap terkunci ON setelah listrik padam sehingga mesin start mendadak.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Akhir Tabel Kebenaran Hasil Konversi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan respons program LD baru terhadap respons panel relai lama baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menemukan ketidaksesuaian logika sebelum panel relai lama dibongkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat semua kondisi input dari skema lama (mis. 8 kombinasi untuk 3 input).</li>
    <li>Jalankan simulasi program LD pada seluruh kombinasi tersebut.</li>
    <li>Pastikan hasil keluaran cocok 100% (kecuali perbaikan bug fail-safe yang sengaja dilakukan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Equivalence check: skor kecocokan = (baris cocok / total baris) × 100% (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buat tabel kebenaran skema relai lama.</li><li>Isi kolom hasil simulasi LD baru di sebelahnya.</li><li>Selisih 1 baris pun wajib ditinjau ulang sebelum komisioning.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Skema konversi 3 input (8 kombinasi) yang cocok 7/8 baris (87,5%) masih menyimpan 1 cacat logika yang wajib diperbaiki sebelum terpasang. <strong>Latihan:</strong> Sebutkan satu situasi di mana keluaran LD baru memang sengaja berbeda dari relai lama demi keselamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Dokumen serah terima FAT/SAT formal diulas di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka bab tata kelola penamaan tag di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar panel lama sebelum kesetaraan logika program baru teruji tuntas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Konvensi Penamaan Tag dan Dokumentasi Ladder Diagram</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan standar penamaan tag yang konsisten, deskriptif, dan mudah dicari agar program LD dapat dirawat oleh tim lintas shift.</p>

  <details>
  <summary><h3>A. Mengapa Alamat Mentah (%I0.0 / %Q0.1) Sulit Dirawat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemrograman berbasis simbolik (tag) terhadap alamat memori absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami keuntungan mengganti alamat mentah dengan nama variabel deskriptif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama simbolik tetap sama walau kabel dipindah ke nomor terminal cadangan.</li>
    <li>Mengurangi salah baca saat pelacakan darurat dini hari.</li>
    <li>Kewajiban pemetaan simbolik pada IEC 61131-3 modern.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Symbolic tag vs direct address (%IX0.0, %QX0.1, %MX0.0) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Deklarasikan setiap I/O dalam tabel tag sebelum menyusun rung.</li><li>Hindari memakai alamat angka telanjang di dalam logika utama.</li><li>Catat perubahan alamat fisik cukup di satu tabel I/O.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tag PB_Start_Pmp01 jauh lebih cepat dipahami daripada %I0.3 saat teknisi melacak gangguan 200 rung dalam keadaan mesin berhenti. <strong>Latihan:</strong> Ubah alamat mentah berikut menjadi nama tag jelas: %I0.0 (sensor level penuh tangki 1) dan %Q0.2 (katup buang tangki 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan sintaks penamaan lintas-POU global vs lokal dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pola prefiks standar pada subbab 13B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ratusan rung hanya memakai M0, M1, Q0 tanpa nama atau deskripsi.</p>
  </details>
  <details>
  <summary><h3>B. Pola Prefiks Tag Berdasarkan Jenis Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan struktur penamaan seragam berbasis awalan perangkat dan nomor unit (mirip semangat ISA-5.1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup merancang skema prefiks konsisten untuk seluruh panel kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh prefiks umum: PB_ (pushbutton), LS_ (limit switch), SV_ (solenoid valve), MTR_ (motor), LT_ (lampu).</li>
    <li>Gabungkan dengan lokasi/area dan nomor aset (mis. M1_Pmp_Run).</li>
    <li>Gunakan pola huruf seragam (PascalCase atau snake_case) tanpa spasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola tag: [Tipe]_[Area/Mesin]_[Fungsi] (tanpa spasi/simbol khusus) (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan daftar prefiks singkat (maks 3–4 huruf) di lembar standar proyek.</li><li>Terapkan konsisten pada seluruh input, output, timer, dan counter.</li><li>Cegah duplikasi sinonim (mis. jangan campur Pump_ dan Pmp_).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tiga perangkat pada Pompa 01: PB_P01_Start (DI), MTR_P01_Cmd (DO), dan TON_P01_Delay (instance timer) — langsung terurut rapi secara abjad di editor. <strong>Latihan:</strong> Rancang tiga nama tag konsisten untuk tombol stop, sensor tekanan, dan katup udara pada Kompresor 02.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema P&amp;ID standar ISA-5.1 lengkap di luar lingkup pengantar LD.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pencarian referensi silang pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai tag dengan singkatan acak yang hanya dipahami pembuat program awal.</p>
  </details>
  <details>
  <summary><h3>C. Penamaan Bit Negatif dan Status Fail-Safe</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir nilai 0/1 dengan memberi nama sesuai kondisi saat bit bernilai TRUE (1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan penamaan 'TRUE means name is true'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk tombol Stop NC (diam=1, tekan=0), beri nama PB_Stop_OK atau PB_Stop_NotPressed.</li>
    <li>Untuk alarm Trip aktif=1, beri nama ALM_Overload_Trip.</li>
    <li>Meminimalkan kebutuhan logika terbalik yang membingungkan di dalam rung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi polaritas nama: nama tag menggambarkan arti saat bit = 1 (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kondisi fisik normal saat kabel utuh terhubung.</li><li>Jika nilai 1 berarti aman/normal, akhiri nama dengan _OK atau _Healthy.</li><li>Bila nilai 1 berarti gangguan, awali dengan ALM_ atau FLT_.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Membaca kontak NO dari tag PB_Stop_OK jauh lebih masuk akal secara bahasa ('lanjut jika Stop OK') dibanding membaca kontak NO dari tag PB_Stop. <strong>Latihan:</strong> Perbaiki nama tag 'Emergency_Stop' agar artinya tegas ketika bernilai 1 dalam sistem fail-safe.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi warna alarm standar HMI/SCADA dibahas pada Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali prinsip fail-safe Bab 2B dan Bab 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai tag 'Fault_Off' sehingga operator bingung apakah nilai 1 berarti rusak atau sehat.</p>
  </details>
  <details>
  <summary><h3>D. Komentar Rung dan Deskripsi Tujuan Logika</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan alasan mengapa sebuah rung ada, bukan sekadar mengulang bunyi simbol kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis komentar rung yang ringkas dan bernilai bagi pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komentar buruk: 'Jika A dan B maka C' (hanya mengulang gambar).</li>
    <li>Komentar baik: 'Izin start pompa pendingin jika level tangki aman dan katup hisap terbuka'.</li>
    <li>Sertakan nilai parameter penting seperti alasan pemilihan PT timer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rung comment: menjelaskan maksud proses &amp; batas parameter (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis 1 kalimat maksud fungsional di bagian atas tiap rung penting.</li><li>Tambahkan catatan alasan angka PT atau PV bila bukan bawaan (mis. jeda 4 s untuk inersia rotor).</li><li>Perbarui komentar setiap kali logika diubah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rung dengan komentar 'Dead-time 4 s agar rotor konveyor berhenti sebelum pembalikan arah' mencegah teknisi masa depan memangkas PT sembarangan ke 0,1 s. <strong>Latihan:</strong> Tulis ulang komentar buruk 'Start TON1 3 detik' menjadi komentar informatif untuk deteksi macet botol.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar dokumentasi perangkat lunak lengkap perusahaan berada pada Buku 18/23.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari disiplin audit kode di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan komentar usang yang bertentangan dengan isi rung setelah modifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Audit Konsistensi Tabel Tag Sebelum Rilis</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa tag yang tidak terpakai (unused tags) dan tag duplikat sebelum diserahkan ke operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membersihkan daftar variabel agar ramping dan bebas tag mati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan fitur Cross-Reference untuk menemukan tag tanpa penulis atau tanpa pembaca.</li>
    <li>Hapus tag percobaan lama (Temp_1, Test_Bit) dari program akhir.</li>
    <li>Cocokkan jumlah tag aktif dengan lembar skema kabel panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unused tag audit: rasio tag bersih = (tag terpakai / total tag) × 100% (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buka laporan Cross-Reference seluruh program.</li><li>Tandai tag yang hanya ditulis tanpa dibaca (mungkin lupa disambung) atau dibaca tanpa ditulis.</li><li>Arsipkan versi bersih program beserta tanggal revisi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari 80 tag deklarasi, ditemukan 6 tag uji coba tak terpakai → bersihkan hingga 74/74 (100%) terhubung jelas. <strong>Latihan:</strong> Apa risiko bila sebuah tag input kritis dibaca di 4 rung tetapi lupa dipetakan ke alamat terminal DI fisik?</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol versi Git/PLCOpen untuk proyek besar diulas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab dokumentasi menuju teknik debugging di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan puluhan bit uji coba 'Test123' yang membingungkan pemelihara berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pelacakan Gangguan (Debugging) Ladder Diagram</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik diagnostik praktis untuk menemukan kesalahan logika umum: double coil, flicker sinyal, pemakaian force yang aman, dan cross-reference.</p>

  <details>
  <summary><h3>A. Mendeteksi dan Menghapus Masalah Koil Ganda (Double Coil)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gejala klasik keluaran berkedip atau tidak mau hidup akibat ditulis di dua rung berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai Cross-Reference untuk memburu semua penulis ganda pada satu tag.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: Rung 2 terlihat hijau (ON), namun terminal fisik DO tetap mati.</li>
    <li>Penyebab: Rung 14 menulis FALSE ke alamat yang sama (last-rung-wins).</li>
    <li>Solusi: gabungkan semua syarat dalam satu rung dengan cabang paralel OR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Double coil syndrome: >1 instruksi koil standar pada tag sama (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Klik kanan tag bermasalah lalu buka daftar Cross-Reference (kolom Read vs Write).</li><li>Bila kolom Write mencatat ≥2 baris koil standar --( )--, gabungkan keduanya.</li><li>Uji ulang setelah kompilasi untuk memastikan tinggal tepat 1 penulis.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Output Lampu_Siap memiliki 2 Write (Rung 3=ON, Rung 11=OFF). Saat digabung menjadi 1 rung (Syarat3 OR Syarat11), konflik hilang total. <strong>Latihan:</strong> Tentukan gejala di lapangan jika Rung 2 mengaktifkan motor tetapi Rung 9 mematikannya setiap siklus pemindaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian pasangan Set dan Reset memang memiliki 2 penulis terencana (Bab 4A).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali aturan single-coil Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan lebih banyak rung lagi di bagian paling bawah untuk 'mengalahkan' rung atas.</p>
  </details>
  <details>
  <summary><h3>B. Melacak Konflik Interlock dan Loop Tak Terputus</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah isolasi ketika sebuah mesin terus tertahan di kondisi diam tanpa pesan alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup menelusuri rantai syarat izin jalan (permissive chain) secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat semua kontak seri di rung koil utama.</li>
    <li>Identifikasi bit pertama yang bernilai 0 lalu lompat ke rung penulisnya.</li>
    <li>Ulangi hingga menemukan akar penyebab (sensor fisik, timer, atau interlock silang).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Root-cause tracing: mundur dari keluaran ke input sumber pertama (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buka monitoring online pada rung koil yang gagal hidup.</li><li>Catat tag pertama di jalur kiri-ke-kanan yang memutus status TRUE.</li><li>Lompat ke penulis tag tersebut dan cek hingga bertemu terminal DI fisik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Koil Pompa menunggu Izin_Sistem → menunggu Katup_Terbuka → menunggu sensor DI_04; pelacakan 3 lompatan langsung menemukan sakelar katup kendor. <strong>Latihan:</strong> Susun urutan penelusuran bila konveyor B tidak mau jalan meski tombol Start_B ditekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelacakan gangguan jaringan Ethernet/Modbus dibahas pada Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan teknik monitoring dari Bab 1F.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuduh modul output PLC rusak sebelum memeriksa rantai permissive di perangkat lunak.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Memakai Force I/O Tanpa Prosedur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko fatal memaksa nilai bit input/output (forcing) pada mesin hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami kapan forcing boleh dipakai untuk uji singkat dan kewajiban mencabutnya kembali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Force menimpa pembacaan sensor atau keluaran fisik tanpa mempedulikan kabel nyata.</li>
    <li>Lupa melepas force (unforce) dapat mematikan proteksi interlock atau overload.</li>
    <li>Selalu catat daftar force aktif dan pasang indikator visual sebelum meninggalkan panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Force I/O override sementara untuk diagnostik; wajib 0 force aktif saat produksi (Petruzella (2017), Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan area mesin aman dan kosong sebelum mengaktifkan force.</li><li>Uji sesingkat mungkin hanya satu titik dalam satu waktu.</li><li>Verifikasi panel status 'No Forces Active' sebelum kembali ke mode produksi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Meninggalkan 1 bit Force ON pada kontak LS_Pintu membuat mesin tetap beroperasi saat pintu dibuka oleh operator. <strong>Latihan:</strong> Sebutkan dua aturan keselamatan wajib sebelum seorang teknisi diizinkan memakai fitur Force.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bypassing keselamatan fungsional resmi yang wajib izin khusus (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga budaya kerja aman di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan force perangkat lunak sebagai solusi permanen mengganti sensor rusak.</p>
  </details>
  <details>
  <summary><h3>D. Mendiagnosis Sinyal Input Bergetar (Contact Bounce)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kasus counter melompat lebih cepat atau koil berkedip akibat pantulan mekanis sakelar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan filter tunda TON singkat untuk meredam gangguan bounce.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sakelar mekanis dapat memantul 0–1 sebanyak 2–5 kali dalam 5–20 ms saat ditekan.</li>
    <li>Jika t_scan kecil (mis. 2 ms), PLC menangkap seluruh pantulan sebagai pulsa terpisah.</li>
    <li>Tambahkan TON debounce (PT = T#20ms–T#50ms) sebelum pemicu counter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Debounce software: PT_debounce &gt; t_bounce_maks (tipikal 20–50 ms) (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Amati lonjakan CV counter saat satu tombol/benda ditekan perlahan.</li><li>Sisipkan TON dengan PT = T#30ms antara DI mentah dan blok R_TRIG/CTU.</li><li>Uji ulang 10 kali penekanan untuk memastikan CV bertambah tepat +10.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tanpa debounce, 10 penekanan tombol mencatat CV = 14 (kelebihan +40%); setelah dipasang TON 30 ms, CV tepat = 10 (akurasi 100%). <strong>Latihan:</strong> Berapa PT debounce minimum yang aman bila waktu pantul sakelar terukur 18 ms?</p>
  <h4>Batas Cakupan</h4>
  <p>Filter debounce perangkat keras bawaan modul DI dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke Bab 5B dan Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jeda debounce terlalu besar (mis. 2 detik) sehingga menekan tombol terasa tidak responsif.</p>
  </details>
  <details>
  <summary><h3>E. Memakai Catatan Revisi dan Backup Sebelum Mengedit</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan penyimpanan cadangan program aktif sebelum melakukan modifikasi online.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan alur rollback cepat bila perubahan baru memicu galat tak terduga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu buat backup file bertanggal (mis. Konveyor_v1_2_20261223) sebelum edit.</li>
    <li>Tulis alasan perubahan dalam log revisi.</li>
    <li>Siapkan rencana kembali ke versi stabil dalam kurang dari 5 menit bila gagal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backup &amp; rollback disiplin modifikasi program (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Unggah (upload) program yang sedang berjalan di PLC dan simpan sebagai salinan aman.</li><li>Lakukan perubahan minimal di salinan baru lalu uji di simulator.</li><li>Unduh perubahan pada saat mesin berhenti aman dan verifikasi ulang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ketika revisi baru memicu timer meleset, keberadaan file backup memungkinkan pemulihan produksi hanya dalam 2 menit alih-alih 2 jam. <strong>Latihan:</strong> Tuliskan format penamaan file backup yang memuat nama mesin, nomor revisi, dan tanggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem manajemen versi Git/server pabrik terpusat dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab debugging menuju studi kasus terpadu Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menimpa file proyek utama tanpa menyalin versi stabil sebelumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 1: Kendali Dua Pompa Bergantian (Duty/Standby)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan seluruh instruksi Bab 1–13 untuk membangun sistem dua pompa yang beroperasi bergantian secara adil dan otomatis mengambil alih saat satu pompa trip.</p>

  <details>
  <summary><h3>A. Arsitektur I/O dan Syarat Operasi Duty/Standby</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan daftar input/output serta aturan pergantian dua pompa (P1 dan P2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan tujuan keadilan jam kerja dan pengambilalihan otomatis (failover).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: Start, Stop, Level_Demand, FB_P1, FB_P2, Trip_P1, Trip_P2.</li>
    <li>Output: Cmd_P1, Cmd_P2, ALM_Fail.</li>
    <li>Aturan: hanya 1 pompa aktif saat permintaan normal; pompa kedua menggantikan jika pompa aktif trip.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Duty (aktif utama) vs Standby (cadangan otomatis) (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Petakan seluruh 7 DI dan 3 DO ke tabel tag baku sesuai Bab 13B.</li><li>Buat bit penentu giliran Lead_Is_P1 (0 = P2 utama, 1 = P1 utama).</li><li>Pastikan kedua pompa tidak pernah jalan bersamaan pada mode tunggal.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bila kapasitas tiap pompa adalah 100 L/menit dan kebutuhan tangki 80 L/menit, satu pompa Duty sudah mencukupi sementara pompa kedua siap sebagai Standby. <strong>Latihan:</strong> Tentukan status pompa P1 dan P2 bila Lead_Is_P1 = 1, Level_Demand = 1, dan Trip_P1 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem pompa variabel berkecepatan VFD dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 3, Bab 9, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kedua pompa secara bersamaan terus-menerus sehingga keduanya aus pada waktu yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Logika Pengalihan Giliran (Toggle / Alternator)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bit giliran Lead_Is_P1 setiap kali permintaan pompa selesai turun (1 → 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai toggle berbasis F_TRIG agar beban kerja kedua pompa seimbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan F_TRIG pada sinyal Level_Demand (saat siklus selesai).</li>
    <li>Balik nilai Lead_Is_P1 (0→1 atau 1→0) tepat satu kali per siklus.</li>
    <li>Pastikan perubahan giliran hanya terjadi saat kedua pompa diam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alternator flip-flop: tiap tepi turun siklus → Lead := NOT Lead (Bolton (2015), Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan Level_Demand ke blok F_TRIG untuk menghasilkan pulsa Toggle_Pulse.</li><li>Gunakan RS/SR atau cabang XOR sederhana: Lead := (Toggle AND NOT Lead) OR (NOT Toggle AND Lead).</li><li>Cek bahwa 1 siklus selesai membalik giliran tepat 1 kali.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dalam 100 siklus pengisian tangki, P1 bekerja 50 siklus (50%) dan P2 bekerja 50 siklus (50%). <strong>Latihan:</strong> Evaluasi nilai baru Lead jika nilai lama Lead = 0 dan pulsa Toggle = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyeimbangan jam operasi berbasis angka runtime aktual dapat dikembangkan lewat counter (Bab 6D).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung F_TRIG dari Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memakai deteksi tepi (edge) sehingga bit Lead berkedip bolak-balik setiap siklus pemindaian.</p>
  </details>
  <details>
  <summary><h3>C. Logika Failover Otomatis Saat Pompa Duty Trip</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pompa Standby seketika apabila pompa Duty mengalami overload atau gagal umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ekspresi Boolean pemilihan P1 dan P2 dalam dua rung bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P1 jalan jika diminta sebagai Lead (dan sehat) OR diminta sebagai cadangan saat P2 trip.</li>
    <li>P2 simetris terhadap P1.</li>
    <li>Jika kedua pompa trip bersamaan, aktifkan ALM_Fail.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cmd_P1 := Demand AND NOT Trip_P1 AND (Lead_Is_P1 OR Trip_P2) (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis rung Cmd_P1 sesuai persamaan di atas.</li><li>Tulis rung Cmd_P2 simetris memakai NOT Lead_Is_P1 OR Trip_P1.</li><li>Tambahkan rung ALM_Fail := Trip_P1 AND Trip_P2.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat Demand=1, Lead_Is_P1=1, Trip_P1=1, Trip_P2=0 → Cmd_P1=0 dan Cmd_P2=1 (pompa P2 mengambil alih dalam 1 siklus scan). <strong>Latihan:</strong> Uji kasus Demand=1, Lead_Is_P1=0, Trip_P1=0, Trip_P2=1: tentukan nilai Cmd_P1, Cmd_P2, dan ALM_Fail.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlindungan water-hammer katup balik berada di luar cakupan LD pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan interlock dan redundansi sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memutus pompa yang trip tanpa memicu pengambilalihan oleh pompa cadangan.</p>
  </details>
  <details>
  <summary><h3>D. Jeda Transisi dan Peringatan Alarm Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan timer tunda singkat (1 s) saat failover untuk meredam hentakan tekanan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan TON tunda failover dengan alarm pemberitahuan operator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat Trip terjadi, tunggu PT = T#1s sebelum pompa Standby menyala.</li>
    <li>Alarm pemeliharaan berbunyi bila salah satu pompa trip (Trip_P1 OR Trip_P2).</li>
    <li>Alarm kritis aktif bila kedua pompa trip bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Failover delay TON (PT=1s); ALM_Warn := Trip1 OR Trip2 (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Masukkan syarat Trip lawan melewati TON 1 s sebelum membuka cabang cadangan.</li><li>Pisahkan lampu peringatan satu pompa rusak vs kedua pompa rusak.</li><li>Uji pemulihan saat pompa yang trip sudah di-reset manual.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan jeda 1 s, hentakan tekanan dan arus start transien dipisahkan rapi dari kejadian trip pompa pertama. <strong>Latihan:</strong> Sebutkan keuntungan memiliki dua tingkat alarm (Peringatan vs Kritis) di ruang kontrol.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi tren alarm ke SCADA berada di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keandalan sistem 2 pompa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan alarm begitu pompa cadangan menyala sehingga pompa yang rusak terlupakan.</p>
  </details>
  <details>
  <summary><h3>E. Uji Matriks 8 Skenario Duty/Standby</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi seluruh kombinasi Demand, Lead, Trip_P1, dan Trip_P2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memastikan tidak ada kondisi terlarang (P1=1 dan P2=1) di seluruh tabel uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji semua 8 kombinasi dari (Lead, Trip1, Trip2) saat Demand=1.</li>
    <li>Verifikasi jumlah pompa aktif selalu 1 (atau 0 bila keduanya trip).</li>
    <li>Catat hasil simulasi sebagai dokumentasi lulus uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks verifikasi: P1 AND P2 = 0 pada semua 8 kasus (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tabel 8 baris kombinasi (Lead, Trip1, Trip2).</li><li>Hitung keluaran Cmd_P1 dan Cmd_P2 tiap baris.</li><li>Pastikan rasio kegagalan interlock = 0/8.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada baris (Lead=1, Trip1=0, Trip2=0): P1=1, P2=0. Pada baris (Lead=1, Trip1=1, Trip2=1): P1=0, P2=0, ALM_Fail=1. <strong>Latihan:</strong> Lengkapi hasil Cmd_P1, Cmd_P2, dan ALM_Fail untuk baris (Lead=0, Trip1=0, Trip2=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur uji penerimaan pabrik formal (FAT) dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1 menuju Studi Kasus 2 (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji kondisi normal tanpa menyimulasikan kegagalan salah satu maupun kedua pompa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 2: Konveyor Sortir Tiga Tahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun sistem konveyor pemilah barang sederhana menggunakan urutan start kaskade, timer pembuangan, counter rekap, dan alarm macet.</p>

  <details>
  <summary><h3>A. Tata Letak dan Daftar Tag Konveyor Sortir</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan 2 konveyor (Utama &amp; Pengumpan), 1 sensor tinggi, 1 ejektor, dan 1 sensor hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan sinyal diskrit sistem sortir otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DI: Start, Stop, Sen_Tinggi, Sen_Lewat, FB_K1, FB_K2.</li>
    <li>DO: MTR_K1 (hilir), MTR_K2 (hulu), SOL_Ejektor, ALM_Macet.</li>
    <li>Target: memilah barang terlalu tinggi agar keluar jalur sebelum masuk pengemasan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sortir diskrit 2 konveyor + 1 ejektor pneumatik (Petruzella (2017), Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan tag input/output sesuai prefiks standar Bab 13B.</li><li>Tetapkan urutan start aman: MTR_K1 jalan lebih dulu baru MTR_K2.</li><li>Tetapkan urutan stop: MTR_K2 mati dulu (atau serentak saat Stop/Macet).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan kecepatan konveyor 0,5 m/s dan jarak sensor ke ejektor 1,0 m, waktu tunda dorong adalah t = 1,0 / 0,5 = 2,0 s. <strong>Latihan:</strong> Hitung waktu tunda ejektor jika kecepatan konveyor 0,8 m/s dan jarak sensor ke ejektor 1,2 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelacakan banyak barang sekaligus menggunakan bit shift register dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sekaligus Bab 5, Bab 7, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan konveyor pengumpan lebih dulu daripada konveyor utama.</p>
  </details>
  <details>
  <summary><h3>B. Urutan Start Kaskade dengan Jeda Arus 3 Detik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan barang dan lonjakan arus dengan menyalakan MTR_K2 setelah MTR_K1 stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca sanggup menggabungkan permissive cascade dan TON 3 detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Start menyalakan MTR_K1 dan memulai TON_K2 (PT = T#3s).</li>
    <li>MTR_K2 menyala bila FB_K1 = 1 AND TON_K2.Q = 1.</li>
    <li>Jika FB_K1 hilang (trip/macet), MTR_K2 seketika mati.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K2 := Start_Latch AND FB_K1 AND TON_K2.Q (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang syarat FB_K1 (umpan balik aktual, bukan koil DO) seri dengan TON_K2.</li><li>Uji pemutusan FB_K1 saat kedua konveyor berjalan.</li><li>Pastikan K2 mati tanpa menunggu timer apa pun.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan jeda 3 s, kedua motor masing-masing berarus start 30 A tidak bertumpuk (puncak tetap ~30 A alih-alih 60 A). <strong>Latihan:</strong> Tentukan status K2 bila TON_K2.Q = 1 tetapi umpan balik kontaktor FB_K1 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan daya start trafo pabrik di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kaskade Bab 9C dan feedback Bab 10E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil syarat izin K2 dari koil DO K1 sehingga K2 tetap jalan meski K1 trip.</p>
  </details>
  <details>
  <summary><h3>C. Pewaktuan Ejektor Barang Tinggi (TON + TP)</h3></summary>
  <p><strong>Catatan:</strong> Menunda dorongan sesuai jarak tempuh lalu mengaktifkan solenoid dengan lebar pulsa tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai TON (tunda jarak) diikuti TP (durasi dorong) secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TON_Delay (PT = 2,0 s) menunggu barang sampai di depan ejektor.</li>
    <li>TP_Push (PT = 0,6 s) mendorong barang keluar jalur secara konsisten.</li>
    <li>Pastikan jarak antar-barang cukup agar tidak menabrak saat ejektor bekerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ejektor 2 timer: Sen_Tinggi → TON_Delay (2,0 s) → TP_Push (0,6 s) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hubungkan Sen_Tinggi ke IN pada TON_Delay (PT = T#2s).</li><li>Sambungkan TON_Delay.Q ke IN pada TP_Push (PT = T#600ms).</li><li>Uji dengan kecepatan konveyor tetap 0,5 m/s.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Barang melintas di t=0 s → ejektor mulai mendorong pada t=2,0 s → solenoid tertarik kembali tepat pada t=2,6 s. <strong>Latihan:</strong> Tentukan kapan solenoid ejektor aktif dan kembali mati bila PT_delay = 1,5 s dan PT_push = 0,8 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila kecepatan konveyor berubah-ubah (VFD), wajib gunakan encoder + HSC (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan dua blok timer standar Bab 5–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai TON tanpa TP sehingga solenoid tetap menjulur atau tidak kembali bila sensor pendek.</p>
  </details>
  <details>
  <summary><h3>D. Penghitungan Barang Lolos dan Barang Ditolak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total produksi baik (CTU_OK) dan total ditolak (CTU_NG) untuk laporan shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio penolakan sederhana (%Reject) dari dua nilai counter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CTU_OK terpicu R_TRIG pada Sen_Lewat (ujung jalur).</li>
    <li>CTU_NG terpicu R_TRIG pada SOL_Ejektor.</li>
    <li>Kedua counter direset bersama di awal shift baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>%Reject = [CV_NG / (CV_OK + CV_NG)] × 100% (Petruzella (2017), Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasang R_TRIG di depan masing-masing CTU agar satu barang = satu hitungan.</li><li>Sediakan tombol Reset_Shift dengan kunci pengaman.</li><li>Rekap kedua nilai CV sebelum mereset.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Di akhir shift: CV_OK = 475 dan CV_NG = 25 → total = 500 barang; %Reject = (25 / 500) × 100% = 5,0%. <strong>Latihan:</strong> Hitung total barang dan %Reject jika CV_OK = 768 dan CV_NG = 32.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengiriman laporan produksi otomatis ke server MES/SCADA berada di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan CTU Bab 7A dan R_TRIG Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung total produksi tanpa memisahkan reset antar-shift.</p>
  </details>
  <details>
  <summary><h3>E. Alarm Macet Konveyor dan Penghentian Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jam timer (Bab 8A) pada sensor lewat untuk melindungi konveyor dari tumpukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutus pengumpan K2 lebih dulu dan membunyikan alarm saat macet terdeteksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TON_Jam aktif bila Sen_Lewat tertutup ≥ 4 s saat K1 berjalan.</li>
    <li>TON_Jam.Q mengunci RS alarm ALM_Macet.</li>
    <li>Saat ALM_Macet = 1, K2 dihentikan segera agar tumpukan tidak membesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jam interlock: K1_Run AND Sen_Lewat → TON (4 s) → ALM_Macet (Bolton (2015), Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan syarat seri K1_Run AND Sen_Lewat menuju IN pada TON_Jam.</li><li>Kunci keluaran ke ALM_Macet memakai blok RS (reset-dominant).</li><li>Pasang NOT ALM_Macet seri pada rung K2.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Karena motor K1 berjalan normal memindahkan barang dalam 0,8 s, PT = 4 s memberi margin 5× lipat sebelum alarm menghentikan pengumpan. <strong>Latihan:</strong> Sebutkan alasan teknis mengapa syarat K1_Run wajib di-AND-kan dengan Sen_Lewat pada TON_Jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaman tarikan tali darurat (pull-cord switch) sepanjang konveyor dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus sistem sortir menuju batas cakupan &amp; persiapan lanjut di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyertakan K1_Run pada jam timer sehingga alarm tetap bunyi saat konveyor memang sedang berhenti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas LD Dasar dan Praktik Terbaik Keterbacaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batasan bahasa Ladder Diagram sederhana ketika berhadapan dengan tugas kompleks, aritmatika, atau keselamatan fungsional.</p>

  <details>
  <summary><h3>A. Kapan Berpindah dari LD ke FBD, ST, atau SFC</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memilih bahasa lain sesuai kompleksitas tanpa memaksakan seluruh logika ke LD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengenali tanda bahwa suatu fungsi lebih cocok ditulis dengan ST, FBD, atau SFC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>LD unggul untuk interlock diskrit dan rangkaian start/stop.</li>
    <li>ST unggul untuk rumus matematika, perulangan (loop), dan string.</li>
    <li>SFC unggul untuk urutan produksi banyak tahap (batch/sekuen).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan bahasa tepat sasaran (Buku 16) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi apakah sebuah rung memuat lebih dari 6 cabang paralel rumit.</li><li>Bila berisi rumus aljabar atau array, pertimbangkan blok ST.</li><li>Bila berupa sekuen &gt;5 langkah kaku, pertimbangkan SFC.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengimplementasikan loop rata-rata 50 sampel analog membutuhkan 100+ rung bila dipaksa di LD dasar, namun cukup 4 baris kode di Structured Text (ST). <strong>Latihan:</strong> Pilih bahasa IEC 61131-3 paling cocok untuk: (a) motor maju/mundur, (b) rumus konversi suhu kuadratik, (c) siklus cuci 8 tahap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam kelima bahasa IEC 61131-3 berada penuh di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan Buku 15 terhadap Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan semua modul program ditulis dalam LD meski tidak terbaca lagi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Membutuhkan Instruksi Aritmatika dan Gerak</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan logika biner buku ini dari pengolahan nilai analog, perbandingan angka, dan kontrol gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi kebutuhan penskalaan sinyal atau kendali posisi sebagai materi Buku 17.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>LD dasar hanya memproses bit (0/1), waktu (TON/TOF/TP), dan hitungan sederhana (CTU/CTD/CTUD).</li>
    <li>Penskalaan sensor 4–20 mA, perbandingan (&gt;, &lt;, =), dan kontrol PID berada di Buku 17.</li>
    <li>Pemosisian servo/stepper dan pulsa PTO merupakan ranah kontrol gerak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tipe data: BOOL/TIME/INT dasar (Buku 15) vs REAL/PID/Motion (Buku 17) (Petruzella (2017), Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah sebuah kebutuhan cukup memakai kontak biner (mis. sakelar level).</li><li>Jika membutuhkan angka desimal suhu atau tekanan kontinu, tandai untuk Buku 17.</li><li>Gunakan arsitektur POU terpisah agar bagian diskrit tetap bersih.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menghitung suhu ruang dalam °C dari arus 4–20 mA (nilai 0–27.648) membutuhkan instruksi skala REAL di Buku 17, bukan kontak NO/NC. <strong>Latihan:</strong> Kelompokkan 4 tugas berikut ke Buku 15 atau Buku 17: (a) seal-in pompa, (b) PID suhu, (c) interlock pintu, (d) kontrol servo.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail seluruh instruksi aritmatika dan gerak dibahas lengkap di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga garis pemisah tegas dengan Buku 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengaproksimasi kontrol PID kontinu dengan puluhan timer bertingkat di LD.</p>
  </details>
  <details>
  <summary><h3>C. Batas LD terhadap Keselamatan Fungsional dan E-Stop</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa PLC standar dan program LD biasa tidak boleh menggantikan rangkaian keselamatan E-Stop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan pemisahan PLC standar dari Safety PLC / relai keselamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PLC standar tidak tersertifikasi SIL/PL untuk menghentikan bahaya cedera manusia.</li>
    <li>Tombol E-Stop wajib memutus daya utama aktuator lewat relai keselamatan keras.</li>
    <li>PLC standar hanya menerima kontak bantu umpan balik E-Stop untuk menampilkan status.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan tegas: Kontrol Proses (PLC standar) vs Keselamatan (Safety Relay/PL/SIL) (Bolton (2015), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan setiap tombol E-Stop memutus daya kontaktor lewat sirkuit keselamatan independen.</li><li>Salurkan satu kontak bantu E-Stop ke DI PLC sekadar untuk menghentikan logika dan memicu alarm.</li><li>Jangan pernah mengandalkan bit LD tunggal sebagai pengaman manusia.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat tombol E-Stop ditekan, kontaktor daya motor langsung lepas dalam 20 ms melalui relai keselamatan keras tanpa menunggu siklus scan CPU PLC standar. <strong>Latihan:</strong> Jelaskan mengapa kontak E-Stop tetap dihubungkan ke input PLC meskipun sudah memutus daya di panel keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar ISO 13849-1, IEC 62061, dan kategori berhenti 0/1/2 dibahas penuh di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas keselamatan terhadap Buku 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tombol E-Stop hanya ke terminal input PLC biasa lalu berharap program LD menghentikan bahaya.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Rung Bersih: Batas Kompleksitas Visual</h3></summary>
  <p><strong>Catatan:</strong> Menjaga setiap rung muat pada satu layar monitor tanpa harus menggulir horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memecah rung terlalu panjang menjadi dua tahap dengan bit perantara deskriptif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Idealnya ≤ 6 elemen seri dan ≤ 4 cabang paralel per rung.</li>
    <li>Gunakan koil perantara (mis. Izin_Jalan_OK) untuk menyederhanakan ekspresi panjang.</li>
    <li>Meningkatkan kemudahan pelacakan gangguan dan mengurangi salah baca.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modularitas visual: pecah ekspresi >6 syarat memakai bit intermediate (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi rung yang melebihi satu lebar layar monitor standar.</li><li>Kelompokkan syarat sejenis (mis. 4 syarat keamanan proses) ke satu bit Izin_Proses.</li><li>Gunakan kontak tunggal Izin_Proses pada rung kendali motor utama.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu rung raksasa dengan 11 kontak seri dipecah menjadi 2 rung rapi (Izin_Level = 4 kontak; Motor = Izin_Level + 4 kontak) sehingga langsung terbaca utuh tanpa scroll. <strong>Latihan:</strong> Pecah syarat jalan 8 kontak (Start, Stop, OL, Door, Pressure, Temp, Level, Auto) menjadi dua rung logis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengorganisasian penuh ke dalam Program Organization Units (POU) dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan mutu kode dari seluruh studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh logika satu mesin penuh dalam 2–3 rung raksasa yang sulit dilacak.</p>
  </details>
  <details>
  <summary><h3>E. Portabilitas Program LD Antar-Vendor PLC</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan elemen standar IEC yang mudah dipindah lintas merek dibanding fitur khusus vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih blok standar (TON, TOF, TP, CTU, SR, RS) untuk mengurangi ketergantungan vendor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok standar IEC (TON, CTU, RS, R_TRIG) berperilaku konsisten di CODESYS, Siemens, Beckhoff, dan lainnya.</li>
    <li>Hindari ketergantungan pada bit memori khusus pabrikan bila tidak perlu.</li>
    <li>Gunakan penamaan tag deskriptif dan hindari alamat absolut terikat perangkat keras.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Portabilitas IEC 61131-3; standard function blocks (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Utamakan blok standar IEC 61131-3 daripada instruksi warisan khusus vendor.</li><li>Pisahkan pemetaan alamat terminal I/O fisik dari blok logika utama.</li><li>Catat perbedaan kecil vendor (mis. tipe TIME atau urutan pin).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Proyek berbasis blok standar IEC (TON, CTU, RS) dapat dimigrasi ke vendor lain dengan penyesuaian hanya ~10% pemetaan I/O, dibanding >60% penulisan ulang bila penuh instruksi khusus. <strong>Latihan:</strong> Sebutkan tiga blok fungsi standar IEC yang paling aman dipakai lintas merek PLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Format ekspor/impor PLCopen XML lintas vendor dibahas pada Buku 16/18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan praktis menuju sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai instruksi rahasia khusus satu merek untuk tugas sederhana seperti kedip lampu 1 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir dan Estafet Seri Otomasi Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh penguasaan Ladder Diagram dan interlock dasar dalam satu checklist kesiapan sebelum melangkah ke Buku 16 dan seterusnya.</p>

  <details>
  <summary><h3>A. Peta Integrasi Instruksi LD Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kembali seluruh elemen yang dikuasai: bit, memori, timer, counter, dan interlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan tiap kebutuhan lapangan ke instruksi LD paling ringkas dan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal diskrit → NO/NC/R_TRIG/F_TRIG.</li>
    <li>Penguncian → seal-in Stop-dominant atau blok RS (Reset-dominant).</li>
    <li>Waktu/hitungan/keamanan → TON/TOF/TP, CTU/CTD/CTUD, cross-interlock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta ringkas instrumen Ladder Diagram IEC 61131-3 (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan jenis masalah kontrol (kombinasional, memori, pewaktuan, penghitungan, interlock).</li><li>Pilih pasangan instruksi standar IEC yang sesuai.</li><li>Terapkan konvensi penamaan tag dan komentar rung sejak baris pertama.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Seluruh proyek pemula (pompa, maju/mundur, bintang-segitiga, konveyor sortir) cukup dibangun dari 10 instruksi inti standar IEC. <strong>Latihan:</strong> Pasangkan empat kebutuhan berikut ke instruksi paling tepat: (a) tunda mati kipas, (b) hitung dus penuh, (c) deteksi tepi naik, (d) pengunci aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan rinci masing-masing instruksi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–16 secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal ratusan instruksi lanjutan sebelum menguasai 10 instruksi inti LD.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Audit Mutu Program LD Sebelum Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 8 butir audit akhir sebelum program dianggap siap produksi di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu proyek LD pemula bebas cacat kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek single-coil (nol double coil) dan prioritas berhenti (Stop/Reset-dominant).</li>
    <li>Cek interlock keras untuk motor berbahaya dan inisialisasi First_Scan.</li>
    <li>Cek kelengkapan tag bersih, komentar rung, force = 0, dan backup terbaru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist rilis LD 8 titik (wajib 8/8 lulus sebelum produksi) (Petruzella (2017), Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Verifikasi 8 titik melalui Cross-Reference, simulasi, dan inspeksi panel.</li><li>Tandai LULUS hanya jika seluruh 8 titik tanpa pengecualian terpenuhi.</li><li>Simpan hasil checklist bersama arsip versi program.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Program yang memenuhi 7/8 titik namun masih menyisakan 1 Force aktif pada input sensor tidak lulus rilis dan wajib diperbaiki sebelum serah terima. <strong>Latihan:</strong> Sebutkan tiga butir dari checklist 8 titik yang paling berpotensi menyebabkan bahaya bila diabaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur audit keselamatan formal ISO/IEC berada di Buku 22–23.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh disiplin Bab 12–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan program tanpa menghapus force uji dan tanpa menyalin arsip cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Menghubungkan Buku 15 ke Buku 16 (Lima Bahasa IEC 61131-3)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pengetahuan LD langsung mempermudah pembelajaran FBD, ST, SFC, dan IL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami posisi Buku 15 sebagai fondasi sebelum membandingkan lima bahasa di Buku 16.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Boolean LD (Bab 1E) diterjemahkan langsung ke ekspresi ST.</li>
    <li>Blok TON/CTU/RS pada LD identik antarmukanya dengan blok pada FBD.</li>
    <li>Alur bertahap studi kasus (Bab 16) merupakan jembatan alami menuju SFC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet seri: Buku 14 (Hardware) → 15 (LD) → 16 (5 Bahasa) → 17 (Aritmatika) → 22 (Safety) (IEC 61131-3 (2013)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ulang satu rung start/stop seal-in dari LD ke format 1 baris ST untuk melihat kesetaraannya.</li><li>Gunakan antarmuka pin TON/CTU yang sama saat berpindah ke FBD.</li><li>Lanjutkan perbandingan portabilitas di Buku 16.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rung seal-in Bab 3A dalam LD setara langsung dengan satu pernyataan ST: Q := (Start OR Q) AND Stop_NC AND OL_NC. <strong>Latihan:</strong> Tuliskan persamaan Boolean ST setara untuk blok RS reset-dominant dari Bab 4C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sintaks lengkap FBD/ST/SFC/IL merupakan cakupan Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan kesinambungan antarbuku tanpa pengulangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari lima bahasa secara terpisah seolah-olah masing-masing memiliki standar timer berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Proyek Mini Mandiri: Sistem Gerbang Parkir Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memberikan tugas penutup terintegrasi yang menggabungkan CTUD, TON, interlock, dan lampu status.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang spesifikasi I/O, tabel kebenaran, dan rung LD proyek mandiri lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: Sen_Masuk, Sen_Keluar, LS_Buka, LS_Tutup, Tombol_Reset, Stop.</li>
    <li>Output: MTR_Buka, MTR_Tutup, Lampu_Tersedia, Lampu_Penuh.</li>
    <li>Kapasitas parkir PV = 15 mobil; interlock melarang Buka dan Tutup bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek integrasi: CTUD (PV=15) + cross-interlock + TON tunda tutup (Bolton (2015), Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tabel tag I/O baku (6 DI, 4 DO).</li><li>Rakit CTUD untuk menghitung jumlah mobil dan mengaktifkan Lampu_Penuh saat CV ≥ 15.</li><li>Tambahkan cross-interlock serta batas LS_Buka/LS_Tutup pada motor palang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat 15 mobil telah masuk (CV = 15), gerbang tidak lagi membuka untuk mobil ke-16 hingga ada 1 mobil keluar (CV = 14). <strong>Latihan:</strong> Tambahkan satu fitur timer TON 3 detik untuk menutup palang otomatis setelah mobil melewati sensor masuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi pembaca kartu RFID atau kamera pelat nomor berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kematangan pembaca atas seluruh materi Bab 1–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai menggambar rung proyek sebelum mendaftar seluruh I/O dan kondisi interlock terlarang.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Disiplin Pengendali yang Andal</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 15 dengan menegaskan bahwa program LD terbaik adalah yang aman, sederhana, dan mudah dilacak oleh siapa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca siap mengaudit dan membangun logika diskrit industri dengan standar rekayasa yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Utamakan keselamatan fail-safe, prioritas berhenti, dan interlock berlapis.</li>
    <li>Jaga struktur kode ramping, terkomentar jelas, dan portabel mengikuti IEC 61131-3.</li>
    <li>Selalu pisahkan batas kontrol proses dari keselamatan fungsional manusia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip inti: aman (fail-safe) + jernih (readable) + teruji (verified) (Petruzella (2017), Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Terapkan prinsip 'keselamatan lebih dulu daripada kemudahan tulis'.</li><li>Uji semua kondisi batas di simulator sebelum menyalakan beban fisik.</li><li>Lanjutkan perjalanan seri ke Buku 16 (Lima Bahasa Satu Kontroler).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Program 25 rung yang rapi, terkomentar, dan lulus 8/8 checklist rilis jauh lebih bernilai daripada program 15 rung padat penuh trik tersembunyi. <strong>Latihan:</strong> Tuliskan satu prinsip terpenting dari Buku 15 yang akan langsung Anda terapkan pada rancangan panel berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 15 secara tuntas sesuai Batas Cakupan seri PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Estafet berakhir rapi menuju Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap program PLC selesai begitu lampu simulasi pertama kali menyala hijau.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (6th ed.). Newnes / Elsevier. ISBN 978-0-12-802929-9.</li>
  <li>IEC 61131-3 (2013). <em>Programmable controllers — Part 3: Programming languages</em> (Edition 3.0). International Electrotechnical Commission.</li>
  <li>IronPLC (IEC 61131-3 Standard Library Reference). <em>RS — Reset-dominant bistable function block</em>. <a href="https://www.ironplc.com/reference/standard-library/function-blocks/rs.html">IronPLC RS Reference</a>.</li>
  <li>Petruzella, F. D. (2017). <em>Programmable Logic Controllers</em> (5th ed.). McGraw-Hill Education. ISBN 978-0-07-337384-3.</li>
</ul>
