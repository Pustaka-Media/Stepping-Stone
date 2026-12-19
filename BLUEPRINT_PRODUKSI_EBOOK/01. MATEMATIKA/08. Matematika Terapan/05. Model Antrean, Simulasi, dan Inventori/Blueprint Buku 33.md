<h1>Simulasi Peristiwa Diskret</h1>

<h2>Daftar Bab Buku 33</h2>
<p><strong>Batas Cakupan:</strong> gagasan simulasi peristiwa diskret (DES) dengan mekanisme next-event time advance, peubah keadaan dan atribut entitas, Future Event List (FEL) dan aturan seri waktu, eksekusi satu langkah simulasi, statistik time-persistent dan tally, simulasi antrean satu dan dua pelayan, pemanasan awal (warm-up) untuk kondisi tunak, jumlah replikasi dan selang kepercayaan, tabel jejak kejadian, verifikasi dan validasi (V&amp;V), taksiran pembanding Kingman, serta kajian kasus simulasi bongkar muat pelabuhan. Antrean analitik terbatas dibahas di Buku 32 dan Monte Carlo/pembangkitan acak di Buku 34.</p>
<ol>
<li>Bab 1: Gagasan simulasi peristiwa diskret</li>
<li>Bab 2: Komponen model simulasi</li>
<li>Bab 3: Variabel dan atribut</li>
<li>Bab 4: Menjadwalkan kejadian</li>
<li>Bab 5: Menjalankan satu langkah simulasi</li>
<li>Bab 6: Mencatat keluaran simulasi</li>
<li>Bab 7: Simulasi antrean satu pelayan</li>
<li>Bab 8: Simulasi antrean dua pelayan</li>
<li>Bab 9: Pemanasan awal simulasi</li>
<li>Bab 10: Jumlah ulangan dan ketelitian</li>
<li>Bab 11: Tabel jejak kejadian</li>
<li>Bab 12: Memeriksa kesahihan simulasi</li>
<li>Bab 13: Kesalahan umum simulasi diskret</li>
<li>Bab 14: Latihan satu pelayan</li>
<li>Bab 15: Latihan dua pelayan</li>
<li>Bab 16: Soal cerita simulasi loket</li>
<li>Bab 17: Menaksir hasil simulasi</li>
<li>Bab 18: Kajian kasus simulasi bongkar muat pelabuhan</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan simulasi peristiwa diskret</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan simulasi peristiwa diskret (Discrete-Event Simulation / DES) sebagai metode memodelkan sistem yang keadaannya hanya berubah pada titik waktu peristiwa tertentu (seperti kedatangan atau selesai layanan).</p>
<details>
<summary><h3>A. Keadaan berubah pada waktu tertentu</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa jam simulasi melompat langsung antar-kejadian (next-event time advance) alih-alih maju per detik kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan next-event time advance dari fixed-increment time advance.</p>
<h4>Poin bahasan</h4><p>Jam simulasi t, titik kejadian t_1 &lt; t_2 &lt; ..., fungsi tangga (step function) peubah keadaan.</p>
<h4>Definisi &amp; notasi</h4><p>Antara dua kejadian berurutan, seluruh peubah keadaan sistem (jumlah pelanggan, status pelayan) bernilai konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi jenis kejadian yang mengubah keadaan; (2) urutkan berdasarkan waktu; (3) lompatkan jam langsung ke kejadian terdekat.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pelanggan datang pada t = 0 dan selesai dilayani pada t = 8 menit tanpa ada kejadian di antara 0 dan 8, DES langsung melompat dari t = 0 ke t = 8 (hemat 7 menit kosong!). Latihan: Sebutkan 2 kejadian utama yang mengubah keadaan pada sistem loket bank. Kunci: Kedatangan nasabah (arrival) dan selesainya layanan nasabah (departure).</p>
<h4>Batas Cakupan</h4><p>Fokus pada simulasi peristiwa diskret (DES), bukan simulasi kontinu berbasis persamaan diferensial.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh nyata antrean di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memajukan jam simulasi per 1 detik untuk sistem yang kejadiannya berjarak beberapa menit.</p>
</details>
<details>
<summary><h3>B. Contoh antrean</h3></summary>
<p><strong>Catatan:</strong> Menelusuri satu skenario antrean 3 pelanggan secara manual untuk melihat loncatan jam simulasi dan perubahan panjang antrean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan urutan kedatangan, mulai layanan, dan keberangkatan untuk 3 pelanggan.</p>
<h4>Poin bahasan</h4><p>Waktu antar-kedatangan (IAT), waktu layanan (ST), waktu tunggu (WQ).</p>
<h4>Definisi &amp; notasi</h4><p>Waktu mulai layanan pelanggan i: Start_i = max(Arrival_i, Departure_{i-1}) pada 1 pelayan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Start_i, Departure_i = Start_i + ST_i, dan WQ_i = Start_i - Arrival_i.</p>
<h4>Contoh &amp; latihan</h4><p>3 pelanggan: P1 (datang 0, ST 5) -&gt; mulai 0, selesai 5, tunggu 0. P2 (datang 2, ST 4) -&gt; mulai 5, selesai 9, tunggu 3. P3 (datang 10, ST 3) -&gt; mulai 10, selesai 13, tunggu 0. Latihan: Berapa rata-rata waktu tunggu ketiga pelanggan tersebut? Kunci: (0 + 3 + 0) / 3 = 1 menit.</p>
<h4>Batas Cakupan</h4><p>Simulasi antrean manual 1 pelayan FIFO.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menghitung Start_3 = 9 (mengira pelanggan 3 sudah menunggu saat pelayan selesai di t = 9).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi aturan kausalitas waktu: Arrival_i &lt;= Start_i &lt;= Departure_i dan WQ_i &gt;= 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan urutan kejadian apabila muncul waktu tunggu negatif.</p>
<h4>Poin bahasan</h4><p>Invarian waktu: Start_i &gt;= Arrival_i; Departure_i &gt; Start_i.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak mungkin seorang pelanggan mulai dilayani sebelum ia tiba di sistem.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa setiap baris: apakah Departure_i - Start_i = ST_i dan Start_i &gt;= Arrival_i?</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab B: P1 (0 &lt;= 0 &lt; 5), P2 (2 &lt;= 5 &lt; 9), P3 (10 &lt;= 10 &lt; 13) seluruhnya sah! Latihan: Bila seorang analis mendapat WQ_3 = -1 menit, kesalahan apa yang terjadi? Kunci: Ia memakai Departure_{i-1} (9) tanpa fungsi max terhadap Arrival_3 (10).</p>
<h4>Batas Cakupan</h4><p>Audit kausalitas kronologis.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan keunggulan DES di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan uji WQ_i &gt;= 0 setelah menyusun tabel simulasi.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kapan DES lebih unggul dibanding rumus analitik antrean (Buku 32).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga kondisi yang menuntut DES: distribusi non-eksponensial, jadwal bergantung waktu, dan aturan prioritas kompleks.</p>
<h4>Poin bahasan</h4><p>Analitik (cepat, eksak namun asumsi ketat) vs DES (fleksibel namun perlu banyak ulangan).</p>
<h4>Definisi &amp; notasi</h4><p>DES tidak menuntut asumsi distribusi eksponensial maupun steady-state instan.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan sifat masalah terhadap asumsi M/M/c/K sebelum memilih alat.</p>
<h4>Contoh &amp; latihan</h4><p>Rumah sakit dengan jadwal kedatangan berfluktuasi tiap jam, istirahat dokter bergilir, dan prioritas darurat tak dapat diselesaikan dengan M/M/c/K sederhana, sehingga DES menjadi alat utama. Latihan: Bila sistem persis M/M/1/4 tunak, mana yang lebih efisien dipakai? Kunci: Rumus analitik Buku 32 (eksak dan instan).</p>
<h4>Batas Cakupan</h4><p>Panduan pemilihan metode pemodelan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menjalankan jam simulasi di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memakai simulasi untuk masalah sederhana yang sudah punya rumus tertutup eksak.</p>
</details>
<details>
<summary><h3>E. Latihan menjalankan jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Melatih pelompatan jam t mengikuti daftar kejadian terurut (FEL).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi 4 kejadian berurutan dan mencatat nilai t serta jumlah pelanggan n.</p>
<h4>Poin bahasan</h4><p>Future Event List (FEL): pasangan (jenis kejadian, waktu).</p>
<h4>Definisi &amp; notasi</h4><p>Selalu pilih kejadian dengan waktu paling kecil di FEL lalu hapus dari daftar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pop kejadian terkecil, perbarui t, ubah keadaan n, dan jadwalkan kejadian turunan bila ada.</p>
<h4>Contoh &amp; latihan</h4><p>Awal t = 0, n = 0, FEL = [(A, 2)]. Pop (A, 2): t=2, n=1, jadwalkan (A, 6) dan (D, 5). FEL = [(D, 5), (A, 6)]. Pop (D, 5): t=5, n=0, FEL = [(A, 6)]. Latihan: Apa waktu kejadian selanjutnya yang di-pop? Kunci: (A, 6), mengubah t = 6 dan n = 1.</p>
<h4>Batas Cakupan</h4><p>Mekanisme inti mesin simulasi diskret.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memproses kejadian sesuai urutan penambahan ke FEL, bukan berdasarkan waktu terkecil.</p>
</details>
<details>
<summary><h3>F. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada kejadian yatim (seperti menjadwalkan Departure saat tidak ada pelanggan sedang dilayani).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjaga konsistensi antara status pelayan dan isi FEL.</p>
<h4>Poin bahasan</h4><p>Jumlah Departure aktif di FEL &lt;= jumlah pelayan c.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 1 pelayan (c = 1), setiap saat maksimal hanya ada tepat 1 kejadian Departure di dalam FEL.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa FEL di setiap langkah: jika pelayan sibuk wajib ada 1 (D); jika kosong wajib 0 (D).</p>
<h4>Contoh &amp; latihan</h4><p>Saat t = 5 di Subbab E, n turun ke 0 (pelayan kosong), sehingga tidak boleh ada kejadian (D) di FEL. Latihan: Jika ada 2 kejadian (D) sekaligus pada sistem 1 pelayan, kesalahan apa yang terjadi? Kunci: Kedatangan baru ikut menjadwalkan (D) meski pelayan sedang sibuk melayani orang lain.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju komponen formal model simulasi di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju komponen model simulasi Bab 2. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menjadwalkan kejadian selesai layanan untuk pelanggan yang masih duduk mengantre.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Komponen model simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 2 menguraikan tiga blok bangunan utama simulasi peristiwa diskret: peubah keadaan sistem, daftar kejadian masa depan (FEL), dan jam simulasi.</p>
<details>
<summary><h3>A. Keadaan sistem</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan sekumpulan peubah minimal yang cukup menggambarkan kondisi sistem pada waktu t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih peubah keadaan (N(t), Q(t), B(t)) untuk model loket layanan.</p>
<h4>Poin bahasan</h4><p>B(t) in {0, 1} (status pelayan), Q(t) (panjang antrean), N(t) = B(t) + Q(t).</p>
<h4>Definisi &amp; notasi</h4><p>Pada 1 pelayan: B(t) = min(N(t), 1) dan Q(t) = max(N(t) - 1, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai ketiga peubah tersebut pada tiap loncatan waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Saat ada 3 nasabah di loket bank 1 teller: B(t) = 1 (sibuk), Q(t) = 2 (menunggu), N(t) = 3 (total). Saat kosong: B(t) = 0, Q(t) = 0, N(t) = 0. Latihan: Pada sistem 2 pelayan dengan N(t) = 1, berapa B(t) dan Q(t)? Kunci: B(t) = 1 (1 sibuk, 1 nganggur) dan Q(t) = 0.</p>
<h4>Batas Cakupan</h4><p>Minimalitas peubah keadaan sistem.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju daftar kejadian FEL di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyimpan Q(t) dan B(t) terpisah namun lupa memperbarui salah satunya saat kejadian terjadi.</p>
</details>
<details>
<summary><h3>B. Daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memahami struktur data priority queue pada FEL yang selalu diurutkan menurut stempel waktu menaik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menambahkan kejadian baru ke posisi urutan yang tepat pada FEL.</p>
<h4>Poin bahasan</h4><p>FEL = [(E_1, t_1), (E_2, t_2), ...] dengan t_1 &lt;= t_2 &lt;= ...</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kali kejadian baru dibuat, ia disisipkan pada indeks sedemikian rupa sehingga FEL tetap terurut.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu kejadian baru terhadap waktu tiap elemen di FEL.</p>
<h4>Contoh &amp; latihan</h4><p>Bila FEL = [(D, 7), (A, 9)] dan muncul kedatangan baru di t = 6? Tidak mungkin jika jam sudah &gt; 6; bila muncul (D, 8) pada sistem 2 pelayan, sisipkan di antara (D, 7) dan (A, 9) =&gt; [(D, 7), (D, 8), (A, 9)]. Latihan: Kejadian mana yang diproses pertama saat terjadi seri waktu (tie) antara (D, 5) dan (A, 5)? Kunci: Umumnya (D, 5) diproses dulu (membebaskan pelayan/ruang) agar konsisten.</p>
<h4>Batas Cakupan</h4><p>Aturan prioritas dan penanganan tie-breaking.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju jam simulasi di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Membiarkan FEL tidak terurut sehingga waktu mundur ke belakang.</p>
</details>
<details>
<summary><h3>C. Jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Memahami peran jam simulasi t sebagai penunjuk waktu logis (bukan waktu dinding CPU) dan kriteria berhenti T_end.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan stopping rule berbasis waktu (t &gt;= T_end) dari berbasis jumlah pelanggan (N_selesai &gt;= M).</p>
<h4>Poin bahasan</h4><p>Clock t, waktu berhenti T_end, event 'End Simulation'.</p>
<h4>Definisi &amp; notasi</h4><p>Waktu simulasi 8 jam kerja (480 menit) biasanya selesai dihitung komputer dalam beberapa milidetik.</p>
<h4>Rumus &amp; prosedur</h4><p>Jadwalkan kejadian (END, T_end) sejak awal di t = 0 agar penutupan statistik area di bawah kurva selalu rapi.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah klinik buka pukul 08.00-16.00 (480 menit). Menempatkan (END, 480) di FEL memastikan luas area integral Q(t) dihitung tepat sampai t = 480, bukan berhenti gantung di kejadian terakhir t = 472. Latihan: Mengapa integral Q(t) harus ditutup sampai t = 480? Kunci: Agar pembagi rata-rata waktu antrean tepat 480 menit.</p>
<h4>Batas Cakupan</h4><p>Integritas penghitungan statistik berbasis waktu.</p>
<h4>Keterkaitan</h4><p>Menuju contoh kasus lengkap di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghentikan jam tepat di kejadian terakhir sehingga sisa interval kosong hingga T_end terabaikan.</p>
</details>
<details>
<summary><h3>D. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan peubah keadaan, FEL, dan jam pada satu simulasi mini 0 s.d. 10 menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak seluruh kolom (t, Event, N, Q, B, FEL) tanpa galat.</p>
<h4>Poin bahasan</h4><p>T = 10 menit; IAT = [2, 3, 4]; ST = [4, 2, 3].</p>
<h4>Definisi &amp; notasi</h4><p>Jadwalkan kedatangan pertama di t = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan setiap baris sampai (END, 10) tercapai.</p>
<h4>Contoh &amp; latihan</h4><p>t=0: N=0,Q=0,B=0, FEL=[(A,2),(END,10)]. t=2(A): N=1,Q=0,B=1, FEL=[(A,5),(D,6),(END,10)]. t=5(A): N=2,Q=1,B=1, FEL=[(D,6),(A,9),(END,10)]. t=6(D): N=1,Q=0,B=1, FEL=[(D,8),(A,9),(END,10)]. t=8(D): N=0,Q=0,B=0, FEL=[(A,9),(END,10)]. t=9(A): N=1,Q=0,B=1, FEL=[(END,10),(D,12)]. t=10(END): selesai! Latihan: Berapa nilai rata-rata Q(t) dari t=0 sampai 10? Kunci: Q=1 hanya selama t=5..6 (1 menit), jadi 1/10 = 0,10 pelanggan.</p>
<h4>Batas Cakupan</h4><p>Jejak simulasi lengkap berdimensi kecil.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa memperbarui luas area Q x (t_baru - t_lama) sebelum mengganti nilai Q.</p>
</details>
<details>
<summary><h3>E. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa setiap kejadian yang tersisa di FEL saat (END, 10) memang memiliki stempel waktu &gt; 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kejadian yang terlewat atau terlambat diproses.</p>
<h4>Poin bahasan</h4><p>Audit FEL akhir: semua t_event &gt;= T_end.</p>
<h4>Definisi &amp; notasi</h4><p>Pada contoh Subbab D, satu-satunya kejadian tersisa adalah (D, 12) dengan 12 &gt; 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek seluruh sisa elemen FEL tepat setelah stopping rule terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Bila saat t = 10 masih ada (D, 8) tertinggal di FEL, itu bukti mutlak urutan pengurutan FEL rusak! Latihan: Apakah wajar ada kejadian (D, 12) tersisa di FEL pada t = 10? Kunci: Wajar; pelanggan ke-3 memang sedang dilayani saat jam buka berakhir di menit ke-10.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju variabel dan atribut di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju variabel dan atribut Bab 3. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghapus kejadian (D, 12) sebelum mengonfirmasi bahwa t_selesai &gt; T_end.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Variabel dan atribut</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membedakan peubah keadaan global milik sistem dari atribut spesifik milik tiap entitas pelanggan yang mengalir di dalam sistem.</p>
<details>
<summary><h3>A. Peubah keadaan</h3></summary>
<p><strong>Catatan:</strong> Mengenali peubah global yang hanya ada satu buah untuk seluruh sistem: N(t), Q(t), B(t), serta akumulator statistik (Area_Q, Area_B).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan peubah keadaan (dinamis) dari parameter input konstan (lambda, mu, c).</p>
<h4>Poin bahasan</h4><p>Peubah keadaan global vs akumulator statistik vs parameter konstan.</p>
<h4>Definisi &amp; notasi</h4><p>Area_Q += Q_lama x (t_baru - t_lama) harus dieksekusi SEBELUM nilai Q diperbarui.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan semua variabel ke tiga daftar: Input, Keadaan, dan Statistik.</p>
<h4>Contoh &amp; latihan</h4><p>Input: c = 1, T_end = 480. Keadaan: Q(t), B(t). Statistik: Total_WQ, Jumlah_Selesai, Area_Q. Latihan: Mengapa Area_Q harus ditambahkan memakai Q_lama sebelum Q berubah? Kunci: Karena sepanjang interval [t_lama, t_baru) panjang antrean yang berlaku adalah Q_lama.</p>
<h4>Batas Cakupan</h4><p>Disiplin pembaruan peubah keadaan dan statistik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju atribut entitas pelanggan di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memakai Q_baru saat menghitung Area_Q += Q x Delta t.</p>
</details>
<details>
<summary><h3>B. Atribut pelanggan</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan atribut yang menempel pada masing-masing entitas pelanggan: ID, waktu_datang (t_arr), durasi_layanan (ST), dan kelas_prioritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tinggal di sistem (W_i = t_depart - t_arr) dengan menyimpan atribut t_arr.</p>
<h4>Poin bahasan</h4><p>Struktur entitas: (ID, t_arr, ST, priority).</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa menyimpan atribut t_arr pada tiap entitas saat tiba, mustahil menghitung waktu tunggu aktualnya saat berangkat!</p>
<h4>Rumus &amp; prosedur</h4><p>Catat atribut saat kejadian Arrival dan ambil kembali saat Start/Departure.</p>
<h4>Contoh &amp; latihan</h4><p>Pelanggan P2 tiba di t = 5, sehingga entitas (P2, t_arr=5, ST=2, prioritas=biasa) masuk ke antrean. Saat keluar di t = 8, sistem membaca t_arr = 5 =&gt; total waktu sistem W_2 = 8 - 5 = 3 menit (tunggu WQ_2 = 3 - 2 = 1 menit). Latihan: Sebutkan 1 atribut penting pada simulasi triase IGD. Kunci: Tingkat kegawatan / prioritas pasien.</p>
<h4>Batas Cakupan</h4><p>Desain struktur data entitas DES.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pelacakan atribut di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyimpan hanya jumlah angka Q tanpa menyimpan daftar atribut t_arr pelanggan yang mengantre.</p>
</details>
<details>
<summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Melacak antrean FIFO berisi 3 pelanggan sekaligus lengkap dengan atribut t_arr dan perhitungan WQ individual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbarui isi daftar antrean (enqueue di belakang, dequeue dari depan).</p>
<h4>Poin bahasan</h4><p>Queue = [(ID, t_arr), ...].</p>
<h4>Definisi &amp; notasi</h4><p>Pada FIFO, entitas paling depan (indeks 0) selalu keluar lebih dulu saat pelayan bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat isi list Queue di setiap langkah Arrival dan Departure.</p>
<h4>Contoh &amp; latihan</h4><p>t=1(A1): mulai dilayani (t_selesai=7). t=2(A2): Q=[(P2, 2)]. t=4(A3): Q=[(P2, 2), (P3, 4)]. t=7(D1): dequeue P2 (t_arr=2 =&gt; WQ_2 = 7 - 2 = 5 menit!), mulai layani P2 (ST=3 -&gt; selesai 10). Q=[(P3, 4)]. Latihan: Bila P3 mulai dilayani di t = 10, berapa WQ_3? Kunci: 10 - 4 = 6 menit.</p>
<h4>Batas Cakupan</h4><p>Pelacakan konkret struktur FIFO.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan konsistensi atribut di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengeluarkan entitas terakhir (LIFO) saat sistem seharusnya FIFO.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hubungan konservasi jumlah: Total_Datang = Total_Selesai + N(T_end).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada entitas pelanggan yang 'menghilang' di dalam logika antrean.</p>
<h4>Poin bahasan</h4><p>Konservasi entitas: Datang = Selesai + Di Dalam Sistem.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan ini mutlak berlaku pada sistem tanpa penolakan (bila ada penolakan: Datang = Selesai + Ditolak + N(T_end)).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah entitas pada tiap pos di akhir simulasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab C di t = 7: Total_Datang = 3, Total_Selesai = 1 (P1), sedang dilayani = 1 (P2), antre = 1 (P3). Cek: 3 = 1 + (1 + 1) (sah!). Latihan: Jika ada 50 datang, 45 selesai, dan 2 di dalam sistem, berapa yang ditolak? Kunci: 50 - 45 - 2 = 3 pelanggan.</p>
<h4>Batas Cakupan</h4><p>Audit konservasi entitas simulasi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan struktur kamus data di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan entitas yang masih berada di sistem saat jam berakhir.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun kamus variabel ringkas (nama, tipe, satuan, fungsi) sebelum mulai memprogram atau membuat spreadsheet DES.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan dokumentasi model yang rapi dan mudah di-debug.</p>
<h4>Poin bahasan</h4><p>Kamus data: Peubah | Tipe | Satuan | Peran.</p>
<h4>Definisi &amp; notasi</h4><p>Kamus data mencegah kesalahan pencampuran satuan detik dan menit antar modul simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis semua peubah dalam satu tabel 4 kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: t (real, menit, jam simulasi); Q (integer, orang, panjang antrean); Area_Q (real, orang-menit, integral Q(t)). Latihan: Apa satuan untuk rata-rata panjang antrean L_q = Area_Q / T_end? Kunci: (orang-menit) / menit = orang.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju penjadwalan kejadian di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju menjadwalkan kejadian Bab 4. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan jam pada IAT dan menit pada ST tanpa konversi.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Menjadwalkan kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membahas bagaimana setiap kejadian Arrival menjadwalkan kedatangan berikutnya (self-scheduling) dan bagaimana kejadian Departure dijadwalkan saat layanan dimulai.</p>
<details>
<summary><h3>A. Waktu kejadian berikut</h3></summary>
<p><strong>Catatan:</strong> Memahami rumus penjadwalan t_next = t_sekarang + selang_waktu (IAT untuk Arrival, ST untuk Departure).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjadwalkan kejadian masa depan tepat saat kondisi pemicunya terpenuhi.</p>
<h4>Poin bahasan</h4><p>Arrival -&gt; jadwalkan Arrival berikutnya (t + IAT). Start Service -&gt; jadwalkan Departure (t + ST).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kali pelayan mulai melayani 1 entitas, ia tepat menjadwalkan 1 Departure untuk entitas tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis aturan pemicu (trigger) untuk kedua jenis kejadian dalam diagram alur singkat.</p>
<h4>Contoh &amp; latihan</h4><p>Di t = 4 terjadi Arrival P2. (1) Segera jadwalkan Arrival P3 = 4 + IAT_3 (misal 4 + 3 = 7). (2) Jika pelayan kosong, mulai layani P2 dan jadwalkan Departure P2 = 4 + ST_2 (misal 4 + 5 = 9); jika sibuk, masukkan P2 ke antrean. Latihan: Saat P1 selesai di t = 9 dan antrean tidak kosong, kejadian apa yang dijadwalkan? Kunci: Departure untuk pelanggan terdepan di antrean (9 + ST_nya).</p>
<h4>Batas Cakupan</h4><p>Logika inti penjadwalan mandiri DES.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju contoh penjadwalan berantai di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menjadwalkan Arrival berikutnya hanya ketika antrean kosong (sehingga arus kedatangan berhenti!).</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 4 langkah penjadwalan berantai menggunakan deret IAT = [3, 4, 2] dan ST = [5, 3, 4].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa jam kedatangan tepat sama dengan jumlah kumulatif IAT.</p>
<h4>Poin bahasan</h4><p>Arrival_k = Arrival_{k-1} + IAT_k.</p>
<h4>Definisi &amp; notasi</h4><p>Pada deret IAT = [3, 4, 2], kedatangan terjadi di t = 3, 7, dan 9.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai waktu jadwal pada setiap baris kejadian.</p>
<h4>Contoh &amp; latihan</h4><p>t=0: jadwalkan A1 di 3. t=3 (A1): jadwalkan A2 di 3+4=7, pelayan kosong =&gt; jadwalkan D1 di 3+5=8. t=7 (A2): jadwalkan A3 di 7+2=9, pelayan sibuk =&gt; P2 antre. t=8 (D1): layani P2 =&gt; jadwalkan D2 di 8+3=11. Latihan: Kapan P3 mulai dilayani? Kunci: Pada t = 11 (setelah D2 selesai), dan dijadwalkan D3 di 11+4=15.</p>
<h4>Batas Cakupan</h4><p>Penelusuran rantai penjadwalan kejadian.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan ST ke waktu kedatangan P2 (7 + 3 = 10) alih-alih waktu mulai layanan (8 + 3 = 11).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi bahwa tidak pernah ada dua kejadian Arrival aktif bersamaan untuk satu aliran kedatangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi struktur minimal FEL pada sistem 1 aliran 1 pelayan.</p>
<h4>Poin bahasan</h4><p>Invarian FEL: tepat 1 Arrival; 0 atau 1 Departure.</p>
<h4>Definisi &amp; notasi</h4><p>Bila ada 2 Arrival untuk satu pintu masuk, laju kedatangan mendadak menjadi dua kali lipat!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya label (A) dan (D) di FEL di setiap baris.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab B di t = 7: FEL berisi [(D1, 8), (A3, 9)] =&gt; tepat 1 (A) dan 1 (D). Sah! Latihan: Jika tiba-tiba di FEL ada 2 label (A) untuk loket yang sama, bug kode apa yang mungkin terjadi? Kunci: Blok kode 'schedule next Arrival' terpanggil dua kali (misal juga saat Departure).</p>
<h4>Batas Cakupan</h4><p>Invarian penjamin ketepatan logika FEL.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan modularitas kejadian di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa menempatkan batas T_end sehingga simulasi berjalan tanpa henti.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan keuntungan pendekatan berbasis kejadian (event-driven): mudah diperluas ke banyak pelayan atau banyak jenis pelanggan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menambah jenis kejadian baru (misal 'mesin rusak' atau 'mulai istirahat').</p>
<h4>Poin bahasan</h4><p>Ekstensibilitas model event-driven.</p>
<h4>Definisi &amp; notasi</h4><p>Menambah kejadian baru cukup menambahkan 1 blok logika tanpa mengubah mesin utama jam simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebutkan 1 contoh kejadian tambahan pada bengkel atau klinik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada klinik, cukup tambahkan kejadian (BREAK, 240) untuk istirahat makan siang dokter dan (RESUME, 300) untuk mulai kembali; mesin FEL tetap sama persis! Latihan: Jenis kejadian apa yang perlu ditambahkan untuk model reneging (Bab 8 Buku 32)? Kunci: Kejadian (RENEGE, t_arr + kesabaran) untuk tiap pelanggan yang masuk antrean.</p>
<h4>Batas Cakupan</h4><p>Kekuatan desain modular DES.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menjalankan jam simulasi di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyusun simulasi hanya untuk satu jenis skenario statis tanpa memisahkan blok event.</p>
</details>
<details>
<summary><h3>E. Latihan menjalankan jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Melatih pelompatan jam pada kasus seri waktu (Arrival dan Departure jatuh di t = 6 tepat).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan tie-breaking rule konsisten: proses Departure dulu baru Arrival.</p>
<h4>Poin bahasan</h4><p>Tie-breaking: D sebelum A pada t yang sama.</p>
<h4>Definisi &amp; notasi</h4><p>Memproses D dulu mencegah pelanggan yang tiba tepat saat pelayan bebas dihitung salah sebagai antre atau ditolak.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila FEL = [(A, 6), (D, 6)], eksekusi (D, 6) terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 6 dengan N = 1 (K = 1): memproses (D, 6) menurunkan N ke 0 sehingga (A, 6) yang langsung diproses sesudahnya berhasil masuk! Jika dibalik (A dulu), pelanggan akan keliru ditolak. Latihan: Apakah aturan D-sebelum-A penting pada model kapasitas terbatas K? Kunci: Sangat penting agar slot kosong tepat pada waktunya.</p>
<h4>Batas Cakupan</h4><p>Penanganan edge case seri waktu.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membiarkan urutan acak ketika dua kejadian jatuh tepat di menit yang sama.</p>
</details>
<details>
<summary><h3>F. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas saat layanan habis tepat pada jam tutup T_end.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani penutupan loket (tidak terima pelanggan baru, namun selesaikan yang sudah di dalam).</p>
<h4>Poin bahasan</h4><p>Stop arrival pada T_end vs hard stop seluruh sistem pada T_end.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kebijakan 'serve existing', kejadian (END) hanya menghapus/menghentikan (A) baru dan membiarkan (D) berjalan sampai N = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan sejak awal kebijakan penutupan mana yang mencerminkan kenyataan.</p>
<h4>Contoh &amp; latihan</h4><p>Di bank, pintu tutup pukul 15.00 (berhenti terima Arrival baru), tetapi teller tetap melayani nasabah di dalam sampai habis (N = 0 pukul 15.20). Latihan: Kapan kebijakan hard stop dipakai? Kunci: Pada sistem otomatis/buffer atau simulasi steady-state kontinu.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju eksekusi satu langkah simulasi di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju menjalankan satu langkah simulasi Bab 5. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyamaratakan waktu selesai pelanggan terakhir tepat di T_end tanpa menjelaskan kebijakannya.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Menjalankan satu langkah simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 5 merinci siklus eksekusi tepat satu iterasi mesin simulasi (fetch -&gt; advance clock -&gt; accumulate area -&gt; execute handler -&gt; repeat).</p>
<details>
<summary><h3>A. Memajukan jam</h3></summary>
<p><strong>Catatan:</strong> Memahami urutan wajib lima tahap di dalam satu langkah simulasi agar statistik area tidak meleset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengurutkan pembaruan statistik sebelum pembaruan peubah keadaan.</p>
<h4>Poin bahasan</h4><p>Delta_t = t_baru - t_lama; Area_Q += Q x Delta_t; Area_B += B x Delta_t.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan urutan paling fatal dalam DES adalah mengubah Q/B dulu baru menghitung Area_Q/Area_B.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu lakukan: (1) pop event, (2) hitung Delta_t, (3) akumulasi area memakai state lama, (4) ubah state, (5) jadwalkan event baru.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum t = 5, Q = 2 dan B = 1. Di t = 5 muncul (D, 5). Delta_t = 5 - 3 = 2 menit. Tambahkan Area_Q += 2 x 2 = 4 dan Area_B += 1 x 2 = 2. BARU setelah itu turunkan Q dari 2 menjadi 1! Latihan: Berapa nilai Area_Q yang salah jika seseorang menurunkan Q menjadi 1 sebelum mengalikan Delta_t? Kunci: 1 x 2 = 2 (kurang setengahnya!).</p>
<h4>Batas Cakupan</h4><p>Urutan atomik 5 langkah inti DES.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju contoh penelusuran langkah demi langkah di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memperbarui peubah keadaan Q sebelum mengakumulasi Area_Q.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 3 langkah penuh lengkap dengan angka Area_Q dan Area_B di tiap langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rata-rata L_q = Area_Q / t dan utilisasi U = Area_B / t setelah tiap langkah.</p>
<h4>Poin bahasan</h4><p>L_q(t) = Area_Q / t; U(t) = Area_B / t.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai Area_Q selalu berupa luas persegi panjang bertumpuk di bawah kurva Q(t).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kolom t_lama, t_baru, Delta_t, Area_Q kumulatif, dan Area_B kumulatif.</p>
<h4>Contoh &amp; latihan</h4><p>Langkah 1 (0-&gt;2, A): Q_lama=0, B_lama=0 =&gt; dAQ=0, dAB=0; setel B=1,Q=0. Langkah 2 (2-&gt;5, A): dAQ=0, dAB=3; setel B=1,Q=1. Langkah 3 (5-&gt;8, D): dAQ=3, dAB=3 =&gt; Total AQ=3, AB=6 di t=8. Maka rata-rata Q sampai t=8 adalah 3/8 = 0,375 dan utilisasi 6/8 = 75%! Latihan: Bila tidak ada kejadian dari t=8 ke 10 (Q=0, B=1), berapa AQ dan AB di t=10? Kunci: AQ tetap 3 (3/10=0,30) dan AB menjadi 8 (8/10=80%).</p>
<h4>Batas Cakupan</h4><p>Akumulasi statistik time-persistent yang presisi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Membagi Area_Q dengan jumlah pelanggan (3) alih-alih total waktu simulasi t (10).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas atas statistik: Area_B &lt;= c x T dan rata-rata utilisasi U = Area_B / (c x T) berada di [0, 1].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi bug ganda Area_B bila utilisasi melewati 100%.</p>
<h4>Poin bahasan</h4><p>Batas fisik akumulasi waktu sibuk pelayan: Area_B berada pada selang 0 sampai c x T dan utilisasi U berada pada [0, 1].</p>
<h4>Definisi &amp; notasi</h4><p>Total waktu sibuk pelayan tidak mungkin melampaui total waktu tersedia c x T.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi Area_B dengan (c x T) dan periksa apakah di antara 0 dan 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab B (c = 1, T = 10): Area_B = 8 &lt;= 10 =&gt; U = 80% (sah!). Latihan: Apa penyebab bila pada T = 10 seorang analis mendapat Area_B = 12? Kunci: Pembaruan Area_B terpanggil dua kali atau B bernilai &gt; c.</p>
<h4>Batas Cakupan</h4><p>Audit batas fisik utilisasi.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan statistik berbasis waktu vs observasi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai Q mentah di tiap kejadian lalu membaginya dengan jumlah kejadian (salah bias waktu!).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Membedakan dua jenis statistik keluaran DES: time-persistent (L_q, U -&gt; rata-rata berbobot waktu) vs tally/observation-based (WQ_i -&gt; rata-rata per pelanggan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih rumus pembagi yang tepat bagi setiap metrik.</p>
<h4>Poin bahasan</h4><p>Time-persistent: Area / T. Observation-based: Sigma x_i / n.</p>
<h4>Definisi &amp; notasi</h4><p>L_q dihitung dengan membagi T (waktu), sedangkan W_q dihitung dengan membagi n (jumlah pelanggan).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai setiap metrik keluaran sebagai 'berbobot waktu' atau 'per observasi'.</p>
<h4>Contoh &amp; latihan</h4><p>Mengukur rata-rata panjang antrean L_q adalah statistik berbobot waktu (Area_Q / T), sedangkan mengukur rata-rata waktu tunggu W_q adalah statistik per observasi (Sigma WQ_i / n). Latihan: Apakah utilisasi pelayan U termasuk time-persistent atau tally? Kunci: Time-persistent (Area_B / (c T)).</p>
<h4>Batas Cakupan</h4><p>Pembedaan konseptual dua keluarga statistik simulasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menghitung rata-rata panjang antrean L_q sebagai rata-rata biasa nilai Q tiap baris kejadian.</p>
</details>
<details>
<summary><h3>E. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa saat menjalankan satu langkah, setiap perubahan state segera diikuti penjadwalan kejadian yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kondisi buntu (deadlock) akibat kejadian berikutnya lupa dijadwalkan.</p>
<h4>Poin bahasan</h4><p>Audit pasangan event-trigger.</p>
<h4>Definisi &amp; notasi</h4><p>Bila FEL mendadak kosong sebelum T_end, simulasi berhenti dini (bug penjadwalan).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa di akhir setiap langkah bahwa FEL tidak pernah kosong.</p>
<h4>Contoh &amp; latihan</h4><p>Jika setelah memproses (A, 2) FEL tidak lagi memiliki (A) baru, tidak akan pernah ada pelanggan kedua yang datang sampai T_end. Latihan: Apa tanda langsung bug ini pada hasil simulasi? Kunci: Total pelanggan datang sangat sedikit dan jam langsung melompat ke T_end.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju pencatatan keluaran simulasi di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju mencatat keluaran simulasi Bab 6. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan uji 'FEL tidak kosong sebelum END'.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Mencatat keluaran simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 6 merangkum metrik kinerja utama (KPI) yang wajib direkam dari simulasi antrean dan cara memverifikasinya memakai Hukum Little versi sampel.</p>
<details>
<summary><h3>A. Ukuran kinerja</h3></summary>
<p><strong>Catatan:</strong> Menyusun 5 metrik wajib simulasi antrean: L_q, L, W_q, W, dan utilisasi U (plus peluang penuh P_K bila terbatas).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi operasional dan rumus estimasi setiap metrik.</p>
<h4>Poin bahasan</h4><p>L_q = Area_Q/T; U = Area_B/(cT); W_q = Sigma WQ_i/n; W = Sigma W_i/n.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sistem yang cukup lama berjalan, estimasi L_q mendekati lambda_sampel x W_q (Hukum Little).</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam lima metrik tersebut di blok ringkasan akhir setiap replikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Simulasi 100 menit mencatat Area_Q = 60 orang-menit, Area_B = 80 menit, 20 pelanggan selesai dengan total WQ = 58 menit dan total layanan = 80 menit. Maka L_q = 0,60 orang, U = 80%, W_q = 2,9 menit, W = 2,9 + 4,0 = 6,9 menit. Latihan: Cek Hukum Little sampel: lambda_sampel x W_q = (20/100) x 2,9 = ? Kunci: 0,58 orang (sangat dekat dengan L_q = 0,60!).</p>
<h4>Batas Cakupan</h4><p>Standar keluaran simulasi antrean.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju contoh rekap lengkap di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Hanya mencatat waktu tunggu rata-rata W_q tanpa mencatat persentase utilisasi U atau waktu tunggu maksimum.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menambahkan metrik persentil/ekstrem (maksimum waktu tunggu, % pelanggan tunggu &gt; 5 menit) yang tak mudah didapat dari rumus analitik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung proporsi pelanggan yang melampaui SLA waktu tunggu.</p>
<h4>Poin bahasan</h4><p>SLA = #{i : WQ_i &lt;= tau} / n x 100%.</p>
<h4>Definisi &amp; notasi</h4><p>DES memudahkan pembacaan distribusi penuh waktu tunggu (bukan hanya nilai rata-rata).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah pelanggan dengan WQ_i &gt; 5 menit dan bagi dengan total n.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 20 pelanggan di sebuah loket, 3 pelanggan menunggu &gt; 5 menit (misal 6, 8, dan 12 menit). Maka % SLA &lt;= 5 menit adalah 17/20 = 85%, dan waktu tunggu maksimum = 12 menit. Latihan: Jika target bank adalah SLA &gt;= 90%, apakah konfigurasi tersebut lolos? Kunci: Belum lolos (85% &lt; 90%).</p>
<h4>Batas Cakupan</h4><p>Keunggulan distribusi penuh pada keluaran DES.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan konsistensi di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menilai sistem baik hanya dari rata-rata W_q = 2,9 menit padahal ada pelanggan menunggu 12 menit.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi sampel: Total_ST / n ≈ rata-rata distribusi input 1/mu, dan Total_IAT / n ≈ 1/lambda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi bias input sebelum menyimpulkan kinerja sistem.</p>
<h4>Poin bahasan</h4><p>Uji kecocokan input sampel vs input teoretis.</p>
<h4>Definisi &amp; notasi</h4><p>Bila rata-rata ST sampel melenceng jauh dari 1/mu pada replikasi pendek, hasil kinerja hanya mencerminkan keberuntungan acak.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rata-rata IAT dan ST aktual terhadap nilai rata-rata yang direncanakan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika rancangan menetapkan rata-rata layanan 4 menit tetapi sampel acak 20 pelanggan ternyata rata-rata 5,2 menit, waktu tunggu akan tampak jauh lebih buruk dari nilai sebenarnya. Latihan: Apa solusi utama bila sampel input terlalu menyimpang? Kunci: Perpanjang durasi simulasi dan jalankan lebih banyak ulangan (replikasi).</p>
<h4>Batas Cakupan</h4><p>Validasi masukan sampel simulasi.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pelaporan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Langsung menyalahkan kapasitas pelayan padahal deret ST acak kebetulan sangat besar.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa angka dari satu replikasi tunggal hanyalah satu titik sampel acak, bukan nilai harapan sejati sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melaporkan ketidakpastian hasil simulasi secara jujur.</p>
<h4>Poin bahasan</h4><p>Satu replikasi = 1 observasi acak.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk keputusan serius, gunakan rata-rata dan selang kepercayaan dari banyak replikasi independen (Bab 10).</p>
<h4>Rumus &amp; prosedur</h4><p>Beri catatan '1 replikasi ilustratif' pada latihan manual pendek.</p>
<h4>Contoh &amp; latihan</h4><p>Hasil W_q = 2,9 menit dari 100 menit pertama bukan kepastian; replikasi ke-2 dengan angka acak berbeda bisa saja menghasilkan 4,1 menit. Latihan: Mengapa kita tetap menjalankan 1 replikasi manual di awal? Kunci: Untuk memverifikasi kebenaran logika model (verifikasi) sebelum simulasi skala penuh.</p>
<h4>Batas Cakupan</h4><p>Disiplin statistik pelaporan DES.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan format keluaran di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyajikan hasil 1 replikasi pendek seolah-olah angka eksak teoretis.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merancang lembar ringkasan 1 baris per replikasi agar mudah diagregasi di Bab 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyiapkan struktur tabel lintas-replikasi.</p>
<h4>Poin bahasan</h4><p>Kolom: Replikasi | n | L_q | W_q | U | SLA%.</p>
<h4>Definisi &amp; notasi</h4><p>Struktur ini langsung memungkinkan perhitungan rata-rata dan simpangan baku antar-replikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat keluaran akhir setiap replikasi dalam baris yang seragam.</p>
<h4>Contoh &amp; latihan</h4><p>Rep 1: n=20 | L_q=0,60 | W_q=2,9 | U=80% | SLA=85%. Rep 2: n=22 | L_q=0,95 | W_q=4,1 | U=84% | SLA=77%. Latihan: Berapa rata-rata W_q dari kedua replikasi tersebut? Kunci: (2,9 + 4,1) / 2 = 3,5 menit.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju simulasi antrean satu pelayan lengkap di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju simulasi antrean satu pelayan Bab 7. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menimpa hasil replikasi lama dengan hasil baru tanpa menyimpannya.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Simulasi antrean satu pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mengeksekusi simulasi lengkap antrean satu pelayan (G/G/1) dari kedatangan pertama hingga pelanggan terakhir beserta seluruh metrik kinerjanya.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan simulasi 5 pelanggan pada satu loket FIFO menggunakan tabel kedatangan dan durasi layanan tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melengkapi kolom Arrival, Start, Departure, WQ, dan Idle Time pelayan.</p>
<h4>Poin bahasan</h4><p>5 pelanggan: IAT = [0, 3, 2, 6, 1]; ST = [4, 5, 3, 2, 4].</p>
<h4>Definisi &amp; notasi</h4><p>Start_i = max(Arr_i, Dep_{i-1}); Idle_i = max(Arr_i - Dep_{i-1}, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kelima baris secara berurutan dari P1 hingga P5.</p>
<h4>Contoh &amp; latihan</h4><p>P1(Arr=0,ST=4): Start=0,Dep=4,WQ=0,Idle=0. P2(3,5): Start=4,Dep=9,WQ=1,Idle=0. P3(5,3): Start=9,Dep=12,WQ=4,Idle=0. P4(11,2): Start=12,Dep=14,WQ=1,Idle=0. P5(12,4): Start=14,Dep=18,WQ=2,Idle=0. Total WQ=8 mnt, Total ST=18 mnt, Idle=0. Latihan: Berapa rata-rata waktu tunggu W_q dan utilisasi U sampai t = 18? Kunci: W_q = 8/5 = 1,6 menit; U = 18/18 = 100%.</p>
<h4>Batas Cakupan</h4><p>Simulasi satu pelayan klasik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju verifikasi keseimbangan waktu di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengira pelanggan 5 harus langsung dilayani di t = 12.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji identitas waktu sibuk: Total_ST + Total_Idle = Waktu Selesai Akhir (T_end).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit seluruh baris simulasi 1 pelayan dalam satu penjumlahan.</p>
<h4>Poin bahasan</h4><p>Sigma ST_i + Sigma Idle_i = Dep_n.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap menit dari t = 0 sampai Dep_n pelayan pasti berada dalam salah satu status: sibuk (ST) atau menganggur (Idle).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kolom ST dan Idle lalu cocokkan dengan Dep_5.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A: Total ST = 18, Total Idle = 0, Dep_5 = 18 (18 + 0 = 18, tepat!). Latihan: Bila P4 baru tiba di t = 15 (bukan 11), berapa Total Idle sampai P5 selesai? Kunci: Idle sebelum P4 = 15 - 12 = 3 menit; Dep_5 = 21; cek 18 + 3 = 21.</p>
<h4>Batas Cakupan</h4><p>Identitas konservasi waktu pelayan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pola penumpukan antrean di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan waktu menganggur sebelum kedatangan P1 bila Arr_1 &gt; 0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan efek domino (snowball effect): satu pelanggan berdurasi layanan panjang langsung memicu waktu tunggu besar pada pelanggan berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber utama antrean P3 (WQ = 4 menit).</p>
<h4>Poin bahasan</h4><p>Variabilitas layanan menyebabkan penumpukan sementara.</p>
<h4>Definisi &amp; notasi</h4><p>Bahkan saat rata-rata kedatangan lebih lambat dari layanan, kedatangan berdekatan (IAT 3 dan 2) langsung menciptakan antrean.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai pelanggan mana yang memicu lompatan WQ tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Kombinasi IAT pendek (P2 datang di 3, P3 datang di 5) dan ST panjang P2 (5 menit) membuat P3 harus menunggu 4 menit. Latihan: Jika ST P2 dipangkas dari 5 ke 3 menit, berapa WQ_3 baru? Kunci: P2 selesai 7, maka WQ_3 = 7 - 5 = 2 menit (turun separuhnya!).</p>
<h4>Batas Cakupan</h4><p>Pemahaman kausal variabilitas antrean.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan metrik lengkap di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menganggap antrean hanya terjadi bila rata-rata ST &gt; rata-rata IAT.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat kedua sisi waktu: pengalaman pelanggan (W_q, W) dan efisiensi pelayan (U, Total Idle).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan evaluasi berimbang bagi pelanggan dan pemilik usaha.</p>
<h4>Poin bahasan</h4><p>Metrik pelanggan vs metrik pelayan.</p>
<h4>Definisi &amp; notasi</h4><p>Utilisasi 100% bagus bagi efisiensi biaya gaji, tetapi biasanya buruk bagi waktu tunggu pelanggan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua baris kesimpulan terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A: Pelanggan (W_q=1,6 mnt, max WQ=4 mnt, W=5,2 mnt); Pelayan (U=100%, Idle=0 mnt). Latihan: Hitung W = Sigma (Dep_i - Arr_i) / 5. Kunci: (4 + 6 + 7 + 3 + 6) / 5 = 26 / 5 = 5,2 menit.</p>
<h4>Batas Cakupan</h4><p>Format pelaporan seimbang 1 pelayan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menjalankan jam simulasi di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Hanya mengejar U = 100% tanpa memantau waktu tunggu.</p>
</details>
<details>
<summary><h3>E. Latihan menjalankan jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Melatih pelacakan jam pada saat pelayan sempat menganggur (misal Arr_4 = 15 &gt; Dep_3 = 12).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Idle pelayan dari WQ pelanggan.</p>
<h4>Poin bahasan</h4><p>Start_4 = max(15, 12) = 15; Idle = 3; WQ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada 1 pelayan, tidak mungkin Idle_i &gt; 0 sekaligus WQ_i &gt; 0 pada pelanggan yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek: bila Arr_i &gt; Dep_{i-1}, maka Idle &gt; 0 dan WQ = 0; sebaliknya jika Arr_i &lt;= Dep_{i-1}, maka Idle = 0 dan WQ &gt;= 0.</p>
<h4>Contoh &amp; latihan</h4><p>P4 (Arr=15, ST=2): Start=15, Dep=17, Idle=3, WQ=0. P5 (Arr=16, ST=4): Start=17, Dep=21, Idle=0, WQ=1. Latihan: Berapa rata-rata WQ 5 pelanggan tersebut? Kunci: (0+1+4+0+1)/5 = 1,2 menit.</p>
<h4>Batas Cakupan</h4><p>Pencegahan kesalahan tanda pada jeda kosong.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab F. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menuliskan baik Idle maupun WQ bernilai positif pada pelanggan yang sama.</p>
</details>
<details>
<summary><h3>F. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan pelanggan yang di-start pada t = 15 segera menghapus status kosong pelayan dan menjadwalkan (D4, 17).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjaga transisi status B(t): 0 -&gt; 1 -&gt; 0.</p>
<h4>Poin bahasan</h4><p>Transisi status pelayan saat menganggur.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap periode idle berakhir tepat saat kejadian Arrival berikutnya tiba.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa durasi idle (12 -&gt; 15) sudah tercatat di statistik sebelum B(t) kembali jadi 1.</p>
<h4>Contoh &amp; latihan</h4><p>Di t = 12, B berubah 1 -&gt; 0. Di t = 15, tambahkan Idle 3 menit, lalu B berubah 0 -&gt; 1 dan jadwalkan (D4, 17). Latihan: Berapa total waktu sibuk dari t = 0 sampai 21? Kunci: 21 - 3 = 18 menit (85,7%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju simulasi dua pelayan di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju simulasi antrean dua pelayan Bab 8. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa mereset status B ke 0 saat antrean kosong di t = 12.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Simulasi antrean dua pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperluas simulasi ke dua pelayan paralel (c = 2) dengan satu antrean gabungan (single pooled queue) dan aturan pelayan mana yang dipilih lebih dulu.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan aturan penugasan: pelanggan selalu memilih pelayan yang selesai paling cepat (min(Dep_S1, Dep_S2)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbarui dua jam selesai pelayan S1 dan S2 secara paralel.</p>
<h4>Poin bahasan</h4><p>Jam tersedia pelayan: Free_1 dan Free_2.</p>
<h4>Definisi &amp; notasi</h4><p>Start_i = max(Arr_i, min(Free_1, Free_2)). Pilih pelayan dengan nilai Free terkecil (seri -&gt; pilih S1).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat dua kolom Free_1 dan Free_2 setelah tiap pelanggan ditempatkan.</p>
<h4>Contoh &amp; latihan</h4><p>4 pelanggan (Arr=[0,1,2,4], ST=[6,4,5,3]): P1-&gt;S1(0..6), Free=(6,0). P2-&gt;S2(1..5), Free=(6,5). P3-&gt;S2(5..10), Free=(6,10). P4-&gt;S1(6..9), Free=(9,10). WQ: P1=0, P2=0, P3=5-2=3, P4=6-4=2. Latihan: Berapa rata-rata WQ keempat pelanggan tersebut? Kunci: (0+0+3+2)/4 = 1,25 menit.</p>
<h4>Batas Cakupan</h4><p>Aturan pelacakan paralel 2 pelayan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil utilisasi tiap pelayan di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menugaskan pelanggan secara bergantian tetap (S1, S2, S1, S2) tanpa mengecek siapa yang kosong lebih dulu.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi total waktu kerja masing-masing pelayan dan total utilisasi gabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung utilisasi S1, S2, dan rata-rata sistem U.</p>
<h4>Poin bahasan</h4><p>U_1 = Busy_1 / T; U_2 = Busy_2 / T; U = (Busy_1 + Busy_2) / (2 T).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah waktu sibuk kedua pelayan tepat sama dengan jumlah seluruh ST pelanggan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan ST yang ditangani S1 dan S2 secara terpisah lalu cocokkan dengan Sigma ST.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab A (sampai T = 10): S1 tangani P1(6)+P4(3) = 9 mnt (U_1 = 90%); S2 tangani P2(4)+P3(5) = 9 mnt (U_2 = 90%). Cek: 9 + 9 = 18 = 6 + 4 + 5 + 3 (tepat!). Latihan: Berapa total waktu menganggur kedua pelayan dari t = 0 sampai 10? Kunci: S1 idle 1 mnt (9..10); S2 idle 1 mnt (0..1).</p>
<h4>Batas Cakupan</h4><p>Audit keseimbangan beban dua pelayan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan keuntungan pooling di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membagi total sibuk 18 dengan T = 10 (menghasilkan 180%!) alih-alih 2 x 10 = 20.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan hasil 2 pelayan paralel (W_q = 1,25 mnt) terhadap 1 pelayan (P1..P4 berurutan: W_q = 6,0 mnt) pada data yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat dampak nyata penambahan pelayan kedua.</p>
<h4>Poin bahasan</h4><p>Perbandingan c = 1 vs c = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan dua pelayan, waktu tunggu rata-rata turun lebih dari 75% (6,0 mnt -&gt; 1,25 mnt).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rata-rata WQ kedua skenario secara berdampingan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila hanya 1 pelayan (Arr=[0,1,2,4], ST=[6,4,5,3]): P1(0..6, WQ=0), P2(6..10, WQ=5), P3(10..15, WQ=8), P4(15..18, WQ=11) =&gt; rata-rata WQ = 24/4 = 6,0 mnt! Menambah pelayan ke-2 memangkas WQ dari 6,0 menjadi 1,25 mnt (hemat 4,75 mnt/pelanggan). Latihan: Apakah U total di c = 2 tetap sama tingginya bila dihitung per pelayan? Kunci: Ya, 90% hingga t = 10.</p>
<h4>Batas Cakupan</h4><p>Bukti manfaat penambahan pelayan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan aturan tie-breaking dan prioritas di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyangka 2 pelayan selalu menurunkan W_q tepat separuhnya.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat kebijakan pemilihan pelayan (misal: paling lama menganggur, atau kecepatan berbeda S1 cepat vs S2 lambat).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan aturan penugasan yang tepat untuk replikasi skala penuh.</p>
<h4>Poin bahasan</h4><p>Aturan: shortest free time / longest idle / fixed priority.</p>
<h4>Definisi &amp; notasi</h4><p>Jika dua pelayan memiliki kecepatan berbeda (heterogen), memilih pelayan lebih cepat lebih dulu akan menurunkan W_q.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan aturan penugasan di blok spesifikasi model.</p>
<h4>Contoh &amp; latihan</h4><p>Spesifikasi: 'Antrean tunggal FIFO, 2 pelayan identik; bila keduanya kosong, tugaskan ke S1 (atau yang paling lama menganggur agar beban kerja merata).' Latihan: Mana aturan yang lebih adil untuk beban kerja karyawan? Kunci: Longest idle time.</p>
<h4>Batas Cakupan</h4><p>Dokumentasi logika multi-pelayan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa mencatat aturan pemilihan saat kedua pelayan sama-sama kosong.</p>
</details>
<details>
<summary><h3>E. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi invarian FEL untuk sistem 2 pelayan: jumlah kejadian (D) di FEL berada di antara 0 dan 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak dua kejadian Departure yang berbeda pemilik (D-S1 dan D-S2).</p>
<h4>Poin bahasan</h4><p>Setiap kejadian D wajib membawa atribut ID pelayan.</p>
<h4>Definisi &amp; notasi</h4><p>Saat (D-S2, 5) terjadi, hanya S2 yang dibebaskan sementara S1 tetap sibuk sampai t = 6.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis label pelayan pada setiap kejadian keberangkatan di FEL.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 2 di Subbab A: FEL = [(A, 4), (D-S2, 5), (D-S1, 6)]. Jumlah D = 2 (maksimum tercapai!). Latihan: Bila t = 5 terjadi (D-S2), siapa yang diambil P3 dari antrean? Kunci: S2 langsung melayani P3 dan menjadwalkan (D-S2, 10).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju pemanasan awal (warm-up) di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju pemanasan awal simulasi Bab 9. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Tidak melabeli ID pelayan pada kejadian Departure sehingga pelayan yang salah dibebaskan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Pemanasan awal simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membahas bias kondisi awal (initialization bias) ketika simulasi dimulai dalam keadaan kosong-menganggur dan teknik membuang periode pemanasan (warm-up period).</p>
<details>
<summary><h3>A. Membuang data awal</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa memulai simulasi dari N = 0 membuat estimasi W_q awal terlalu rendah pada simulasi tunak (steady-state).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan simulasi terminasi (buka-tutup harian) dari simulasi non-terminasi (24/7 tunak).</p>
<h4>Poin bahasan</h4><p>Simulasi terminasi (no warm-up) vs steady-state (butuh warm-up T_0).</p>
<h4>Definisi &amp; notasi</h4><p>Pada simulasi bank yang memang mulai kosong tiap pukul 08.00, kondisi awal kosong adalah REALITA sehingga tidak perlu warm-up!</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah sistem nyata beroperasi 24 jam terus-menerus atau mulai kosong setiap pagi?</p>
<h4>Contoh &amp; latihan</h4><p>Call center 24 jam atau server web yang ingin diukur kondisi tunaknya wajib membuang data T_0 pertama (misal 2 jam awal) sebelum mengumpulkan statistik. Sebaliknya, loket bank 08.00-15.00 tidak perlu warm-up. Latihan: Apakah simulasi pelabuhan yang beroperasi 24/7 memerlukan warm-up? Kunci: Ya, untuk menghilangkan bias dermaga kosong awal.</p>
<h4>Batas Cakupan</h4><p>Pembedaan krusial kapan warm-up wajib vs dilarang.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju contoh perhitungan pasca warm-up di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membuang data awal pada simulasi toko yang memang selalu mulai kosong setiap pagi.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan rata-rata WQ dari seluruh 100 pelanggan vs hanya pelanggan 21-100 (membuang 20 pertama sebagai warm-up).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung efek bias kondisi kosong awal pada angka W_q.</p>
<h4>Poin bahasan</h4><p>Warm-up k = 20 pelanggan pertama.</p>
<h4>Definisi &amp; notasi</h4><p>Rata-rata sesudah warm-up = (Sigma_{i=21}^{100} WQ_i) / 80.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rata-rata penuh terhadap rata-rata setelah pemangkasan awal.</p>
<h4>Contoh &amp; latihan</h4><p>Pelanggan 1-20 punya rata-rata WQ hanya 1,8 mnt (efek loket kosong awal), sedangkan pelanggan 21-100 punya rata-rata WQ 5,4 mnt. Rata-rata penuh = (20x1,8 + 80x5,4)/100 = 4,68 mnt (bias turun 13% dibanding 5,4 mnt!). Latihan: Bila data T_0 = 2 jam dari total 12 jam dibuang, berapa jam data pengukuran bersih yang dipakai? Kunci: 10 jam.</p>
<h4>Batas Cakupan</h4><p>Kuantifikasi initialization bias.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan durasi warm-up di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Tetap membagi jumlah WQ pelanggan 21-100 dengan 100 alih-alih 80.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menggunakan plot rata-rata berjalan (moving average) untuk mengecek apakah kurva sudah mendatar setelah T_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali secara visual kapan sistem sudah melewati fase transien.</p>
<h4>Poin bahasan</h4><p>Plot rata-rata bergerak L_q(t) atau W_q(t) lintas replikasi.</p>
<h4>Definisi &amp; notasi</h4><p>T_0 dipilih pada titik waktu di mana kurva transien berhenti menanjak dan mulai berfluktuasi datar.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: bila kurva masih terus naik di T_0, perpanjang periode warm-up.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pada t = 0..60 mnt rata-rata WQ naik dari 0 -&gt; 3 -&gt; 5,2 mnt lalu pada t = 60..300 mnt stabil di 5,0-5,6 mnt, maka T_0 = 60 menit sudah memadai. Latihan: Apa risiko menetapkan T_0 terlalu panjang (misal 250 mnt dari 300 mnt)? Kunci: Data pengukuran tersisa terlalu sedikit sehingga variansi estimasi melonjak.</p>
<h4>Batas Cakupan</h4><p>Heuristik visual (gaya metode Welch) penentuan T_0.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan trade-off T_0 di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memilih T_0 secara acak tanpa melihat grafik rata-rata berjalan.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan aturan aman: lebih baik T_0 sedikit lebih panjang (sambil ikut memperpanjang T_end) daripada terlalu pendek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjaga keseimbangan antara bias rendah dan variansi rendah.</p>
<h4>Poin bahasan</h4><p>Trade-off bias (turun saat T_0 naik) vs variansi (turun saat T_end - T_0 naik).</p>
<h4>Definisi &amp; notasi</h4><p>Durasi pengumpulan bersih T_bersih = T_end - T_0 harus jauh lebih besar dari T_0 (misal rasio &gt;= 5:1).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan T_end &gt;= 6 x T_0 pada simulasi steady-state.</p>
<h4>Contoh &amp; latihan</h4><p>Jika T_0 = 2 jam, jalankan simulasi minimal T_end = 12 jam (sehingga data bersih = 10 jam). Latihan: Apakah keadaan sistem (pelanggan yang sedang antre) ikut dihapus saat T_0 tercapai? Kunci: TIDAK! Hanya akumulator statistik yang di-reset ke 0; pelanggan tetap melanjutkan prosesnya.</p>
<h4>Batas Cakupan</h4><p>Aturan operasional penting saat reset statistik.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan reset statistik di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengosongkan antrean dan pelayan saat T_0 tercapai sehingga menciptakan bias kosong baru!</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat parameter warm-up (T_0, T_end, T_bersih, alasan pemilihan T_0) pada laporan simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan hasil simulasi dapat direproduksi dan diaudit.</p>
<h4>Poin bahasan</h4><p>Metadata: T_0 | T_end | T_bersih | Jumlah Replikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Menyembunyikan T_0 membuat pembaca luar tidak bisa membedakan simulasi terminasi dari tunak.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan satu baris khusus warm-up pada tabel parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'Model steady-state: T_0 = 120 mnt (reset statistik saja), T_end = 720 mnt (bersih 600 mnt).' Latihan: Untuk simulasi toko 09.00-21.00, nilai apa yang ditulis pada T_0? Kunci: T_0 = 0 (simulasi terminasi harian).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju jumlah ulangan dan ketelitian di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju jumlah ulangan dan ketelitian Bab 10. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hasil steady-state tanpa menyebutkan durasi warm-up.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Jumlah ulangan dan ketelitian</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menjelaskan mengapa simulasi wajib dijalankan dalam beberapa replikasi independen (R) dan bagaimana menghitung selang kepercayaan (CI) dari rata-rata antar-replikasi.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung rata-rata x_bar, simpangan baku s, dan margin galat (half-width) dari R = 5 replikasi independen waktu tunggu W_q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung CI 95%: x_bar +/- t_{0,025, R-1} x (s / sqrt(R)).</p>
<h4>Poin bahasan</h4><p>R replikasi, rata-rata x_bar, simpangan baku s, half-width h = t x s / sqrt(R).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap replikasi menggunakan aliran bilangan acak independen (tidak tumpang tindih).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_bar dan s dari R nilai W_q, lalu cari t kritis untuk df = R - 1.</p>
<h4>Contoh &amp; latihan</h4><p>5 replikasi W_q (menit): [4,2; 5,8; 4,9; 6,1; 5,0]. x_bar = 5,20 menit; s = 0,758 menit; df = 4 =&gt; t_{0,025,4} = 2,776. Half-width h = 2,776 x (0,758 / sqrt(5)) = 0,941 menit. CI 95% = [4,26; 6,14] menit. Latihan: Bila R dinaikkan 4 kali lipat ke 20 (s sama), kira-kira mengecil berapa kali half-width h? Kunci: Sekitar setengahnya (sqrt(4) = 2 kali lebih sempit).</p>
<h4>Batas Cakupan</h4><p>Inferensi statistik lintas-replikasi DES.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan presisi di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap R replikasi sebagai 1 replikasi raksasa dan memakai rumus CI tanpa memisahkan antar-replikasi.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi apakah half-width h sudah cukup sempit terhadap target presisi epsilon (h &lt;= epsilon).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir jumlah replikasi tambahan R* ≈ (t x s / epsilon)^2.</p>
<h4>Poin bahasan</h4><p>Rumus ukuran replikasi: R* = ceil((z x s / epsilon)^2).</p>
<h4>Definisi &amp; notasi</h4><p>Memangkas margin galat menjadi separuhnya membutuhkan 4 kali lipat lebih banyak replikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan s dari studi pendahuluan dan target epsilon.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan s = 0,758 menit dan target presisi epsilon = 0,50 menit (t ~ 2,0): R* ≈ ceil((2,0 x 0,758 / 0,50)^2) = ceil(9,19) = 10 replikasi. Latihan: Bila target diperketat menjadi epsilon = 0,25 menit, berapa R* dibutuhkan? Kunci: 4 kali lipat (~36 replikasi).</p>
<h4>Batas Cakupan</h4><p>Perencanaan jumlah replikasi yang efisien.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan independensi di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan seed acak yang sama persis di semua 5 replikasi (menghasilkan s = 0!).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan aturan emas: satu replikasi berdurasi 100 jam tidak otomatis sama dengan 10 replikasi independen berdurasi 10 jam untuk mengukur variansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan replikasi independen pada penghitungan selang kepercayaan bebas autokorelasi.</p>
<h4>Poin bahasan</h4><p>Independensi antar-replikasi vs autokorelasi di dalam satu replikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Pelanggan berurutan dalam satu antrean saling berkorelasi kuat (WQ_i dan WQ_{i+1}), sedangkan rata-rata lintas replikasi bersifat independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu laporkan rata-rata bersama CI 95% dari R replikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Menjalankan 5 replikasi independen memungkinkan uji t yang sah terhadap selisih dua desain (misal 1 pelayan vs 2 pelayan). Latihan: Bila CI 95% W_q untuk c = 1 adalah [4,3; 6,1] dan untuk c = 2 adalah [1,0; 1,8], apakah perbedaannya signifikan secara statistik? Kunci: Ya, kedua selang terpisah jauh tanpa tumpang tindih.</p>
<h4>Batas Cakupan</h4><p>Statistik perbandingan dua skenario desain.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil antar-replikasi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan satu desain lebih baik hanya dari perbedaan rata-rata 0,1 menit saat CI masih tumpang tindih lebar.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan R, x_bar, s, half-width h, dan batas bawah-atas CI 95%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan pelaporan simulasi berstandar akademik.</p>
<h4>Poin bahasan</h4><p>Format: R | Mean | SD | HW 95% | [Lower, Upper].</p>
<h4>Definisi &amp; notasi</h4><p>Setiap angka rata-rata simulasi wajib ditemani ukuran ketidakpastiannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Sajikan kelima nilai dalam satu baris ringkas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'W_q (c=1): R=5 | Mean=5,20 | SD=0,76 | HW=0,94 | CI 95%=[4,26; 6,14] menit.' Latihan: Seberapa lebar total selang kepercayaan tersebut? Kunci: 2 x 0,94 = 1,88 menit.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan statistik DES.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menjalankan ulang jam simulasi di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Hanya menuliskan 5,20 menit tanpa mencantumkan s atau CI.</p>
</details>
<details>
<summary><h3>E. Latihan menjalankan jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Mengenal konsep common random numbers (CRN) untuk membandingkan dua desain secara lebih tajam dengan seed yang berpasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasangkan deret IAT dan ST identik ke skenario c = 1 dan c = 2.</p>
<h4>Poin bahasan</h4><p>CRN: selisih D_r = W_q(c=1, r) - W_q(c=2, r).</p>
<h4>Definisi &amp; notasi</h4><p>Dengan CRN, variansi selisih D_r jauh lebih kecil karena kedua sistem mengalami hari ramai dan sepi yang sama persis.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua skenario memakai pasangan seed yang sama pada replikasi r = 1..R.</p>
<h4>Contoh &amp; latihan</h4><p>Jika hari ke-1 sangat sibuk, baik c=1 maupun c=2 sama-sama mengalami antrean lebih panjang sehingga selisihnya D_1 tetap stabil dan akurat. Latihan: Apakah boleh memakai seed sama untuk dua skenario berbeda? Kunci: Ya (justru dianjurkan untuk CRN), namun TIDAK boleh memakai seed sama antar-replikasi dalam satu skenario!</p>
<h4>Batas Cakupan</h4><p>Teknik pengurangan variansi CRN.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Salah paham mengira CRN melarang independensi antar-replikasi.</p>
</details>
<details>
<summary><h3>F. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan tiap replikasi baru mereset jam t = 0, mengosongkan FEL lama, dan membersihkan akumulator statistik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kebocoran kejadian sisa dari replikasi r ke replikasi r + 1.</p>
<h4>Poin bahasan</h4><p>Reset penuh antar-replikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya stream bilangan acak yang berlanjut; seluruh state dan FEL wajib kembali ke kondisi awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa awal replikasi ke-2: apakah t = 0, N = 0, Area_Q = 0, Area_B = 0?</p>
<h4>Contoh &amp; latihan</h4><p>Jika kejadian (D, 485) dari replikasi 1 lupa dihapus dari FEL saat replikasi 2 mulai di t = 0, pelayan pada replikasi 2 langsung kacau! Latihan: Item apa yang TIDAK boleh direset ke nilai awal yang sama? Kunci: Posisi seed bilangan acak (harus maju ke stream baru).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju tabel jejak kejadian di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju tabel jejak kejadian Bab 11. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Melupakan pembersihan FEL di antara dua replikasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tabel jejak kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mempraktikkan pembuatan event trace table (tabel jejak kejadian) untuk mendokumentasikan dan memverifikasi jalannya simulasi langkah demi langkah.</p>
<details>
<summary><h3>A. Kolom jam</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kolom waktu t (sebelum/sesudah lompatan) dan kolom Delta_t untuk audit luas area statistik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa nilai kolom jam t bersifat tidak menurun (monotonic non-decreasing).</p>
<h4>Poin bahasan</h4><p>t_i &gt;= t_{i-1}; Delta_t = t_i - t_{i-1} &gt;= 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika muncul Delta_t &lt; 0 pada tabel jejak, ada bug besar di pengurutan FEL.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek seluruh baris kolom t dari atas ke bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Urutan jam sah: 0, 2, 5, 5, 7, 10 (seri waktu t=5 diperbolehkan!). Latihan: Bila total kolom Delta_t dijumlahkan dari baris awal sampai baris akhir, harus sama dengan angka apa? Kunci: Waktu berhenti T_end (misal 10 menit).</p>
<h4>Batas Cakupan</h4><p>Integritas kronologis tabel jejak.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kolom kejadian di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Tidak menyertakan kolom Delta_t sehingga kesalahan hitung Area_Q tersembunyi.</p>
</details>
<details>
<summary><h3>B. Kolom kejadian</h3></summary>
<p><strong>Catatan:</strong> Mencatat jenis kejadian beserta ID entitas dan ID pelayan (misal 'A-P2', 'D-P1-S1').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak nasib satu pelanggan tertentu dari datang hingga pergi.</p>
<h4>Poin bahasan</h4><p>Label terstruktur: Tipe-Pelanggan(-Pelayan).</p>
<h4>Definisi &amp; notasi</h4><p>Pelabelan lengkap mempermudah verifikasi bahwa setiap pelanggan yang datang tepat berangkat sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kode event singkat di tiap baris.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'INIT', 'A-P1', 'A-P2', 'D-P1-S1', 'END'. Latihan: Bila 'A-P3' muncul tetapi tidak pernah ada 'D-P3', apa kemungkinannya? Kunci: P3 masih berada di dalam sistem saat T_end (atau bug entitas hilang).</p>
<h4>Batas Cakupan</h4><p>Keterlacakan individual entitas.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kolom keadaan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Hanya menulis huruf 'A' atau 'D' tanpa nomor ID pelanggan.</p>
</details>
<details>
<summary><h3>C. Kolom keadaan</h3></summary>
<p><strong>Catatan:</strong> Merekam nilai N, Q, B, dan isi FEL tepat SETELAH kejadian baris tersebut selesai dieksekusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa konsistensi N = Q + B di setiap baris.</p>
<h4>Poin bahasan</h4><p>Invarian baris: N = Q + B.</p>
<h4>Definisi &amp; notasi</h4><p>Merekam keadaan 'sesudah' secara konsisten mencegah kebingungan dengan angka pra-kejadian.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek Q + B = N pada setiap baris tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Baris 'A-P2' di t = 5: setelah selesai dieksekusi, N = 2, Q = 1, B = 1 (1 + 1 = 2, cocok!). Latihan: Bila muncul baris N = 1, Q = 1, B = 0, apa artinya? Kunci: Ada bug besar (pelanggan antre padahal pelayan kosong!).</p>
<h4>Batas Cakupan</h4><p>Audit keadaan pasca-kejadian.</p>
<h4>Keterkaitan</h4><p>Menuju contoh pengisian penuh di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mencatat keadaan sebelum kejadian di satu baris dan sesudah kejadian di baris lain.</p>
</details>
<details>
<summary><h3>D. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Menyajikan satu tabel jejak utuh 6 baris (t = 0 hingga t = 10) untuk diverifikasi secara menyeluruh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereproduksi Area_Q dan Area_B langsung dari tabel jejak.</p>
<h4>Poin bahasan</h4><p>6 baris lengkap: INIT, A-P1, A-P2, D-P1, A-P3, END.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah Delta_t = 10; L_q = Area_Q / 10; U = Area_B / 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa baris demi baris dari INIT hingga END.</p>
<h4>Contoh &amp; latihan</h4><p>t=0(INIT): N=0,Q=0,B=0, AQ=0,AB=0. t=2(A-P1): d=2, AQ=0,AB=0 -&gt; N=1,Q=0,B=1. t=5(A-P2): d=3, AQ=0,AB=3 -&gt; N=2,Q=1,B=1. t=6(D-P1): d=1, AQ=1,AB=4 -&gt; N=1,Q=0,B=1. t=8(D-P2): d=2, AQ=1,AB=6 -&gt; N=0,Q=0,B=0. t=10(END): d=2, AQ=1,AB=6. Hasil: L_q=0,10, U=60%. Latihan: Cek jumlah Delta_t = 2+3+1+2+2 = ? Kunci: 10 menit (tepat!).</p>
<h4>Batas Cakupan</h4><p>Standar emas audit manual simulasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan daftar kejadian di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Melupakan pembaruan AQ dan AB pada interval terakhir (t=8 ke t=10).</p>
</details>
<details>
<summary><h3>E. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan tabel jejak sebagai alat debugging utama (verification) pada simulasi besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencetak hanya 20-30 kejadian pertama untuk memverifikasi kode simulasi sebelum menjalankan ribuan jam.</p>
<h4>Poin bahasan</h4><p>Trace inspection untuk verifikasi kode.</p>
<h4>Definisi &amp; notasi</h4><p>Jika 30 kejadian pertama lolos semua invarian (N=Q+B, Delta_t&gt;=0, FEL valid), kemungkinan besar logika simulasi benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa khusus baris pertama saat antrean terbentuk, saat antrean penuh (jika ada K), dan saat pelayan kembali kosong.</p>
<h4>Contoh &amp; latihan</h4><p>Ketiga momen transisi itu menangkap mayoritas bug logika pada kode simulasi antrean. Latihan: Perbedaan antara verifikasi dan validasi dibahas di bab mana? Kunci: Dibahas penuh di Bab 12.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju pemeriksaan kesahihan (validasi) di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju memeriksa kesahihan simulasi Bab 12. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Langsung menjalankan simulasi 10.000 jam tanpa pernah memeriksa tabel jejak 20 baris pertama.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Memeriksa kesahihan simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedakan secara tegas verifikasi (membangun model dengan benar / bebas bug) dari validasi (membangun model yang benar / cocok dengan kenyataan).</p>
<details>
<summary><h3>A. Membandingkan dengan kenyataan</h3></summary>
<p><strong>Catatan:</strong> Memahami uji validasi utama: membandingkan keluaran simulasi (L_q, W_q, U) dengan data historis sistem nyata atau rumus analitik pada kasus uji khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan verifikasi dan validasi dalam satu kalimat.</p>
<h4>Poin bahasan</h4><p>Verifikasi = bebas bug kode; Validasi = mencerminkan realitas lapangan.</p>
<h4>Definisi &amp; notasi</h4><p>Uji kasus khusus (special-case validation): masukkan distribusi eksponensial ke DES dan pastikan hasilnya mendekati rumus analitik M/M/c!</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan dua uji: (1) uji analitik kasus sederhana; (2) uji data historis nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Jika DES klinik diuji dengan input M/M/1 (lambda=4, mu=5 =&gt; teoretis W_q = 48 mnt) dan hasil 20 replikasi memberi CI 95% [45,5; 50,8] mnt, model tervalidasi pada kasus dasar tersebut. Latihan: Bila kode bebas bug namun menggunakan distribusi layanan seragam padahal nyatanya sangat miring kanan, apakah gagal verifikasi atau gagal validasi? Kunci: Gagal validasi.</p>
<h4>Batas Cakupan</h4><p>Kerangka standar verifikasi &amp; validasi (V&amp;V).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju contoh perbandingan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap simulasi yang berjalan tanpa error komputer otomatis sudah valid.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan hasil simulasi loket bank terhadap catatan aktual rata-rata waktu tunggu 1 minggu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menilai apakah selisih 0,6 menit masih dalam rentang kewajaran statistik.</p>
<h4>Poin bahasan</h4><p>Uji selang kepercayaan terhadap nilai aktual.</p>
<h4>Definisi &amp; notasi</h4><p>Model dianggap konsisten bila angka aktual jatuh di dalam CI 95% simulasi (atau selisihnya tak berarti secara operasional).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah nilai aktual berada di antara batas bawah dan atas CI 95%.</p>
<h4>Contoh &amp; latihan</h4><p>Data aktual bank mencatat W_q = 7,8 menit. Hasil 10 replikasi simulasi memberi CI 95% [7,1; 8,6] menit. Karena 7,8 berada di dalam selang [7,1; 8,6], model lolos uji validasi awal! Latihan: Apa yang harus diperiksa bila data aktual ternyata 14,5 menit (jauh di luar CI)? Kunci: Kemungkinan ada faktor lapangan yang belum dimodelkan (misal jeda makan siang, pelanggan prioritas, atau gangguan sistem).</p>
<h4>Batas Cakupan</h4><p>Uji validasi praktis terhadap data operasional.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan ekstrem di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyempurnakan model dengan menebak angka pengali buatan (fudge factor) alih-alih mencari penyebab nyata.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menggunakan uji kondisi ekstrem (extreme-condition test): setel lambda sangat kecil atau mu sangat besar dan amati perilaku model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan model merespons secara masuk akal di titik batas.</p>
<h4>Poin bahasan</h4><p>Extreme condition tests: lambda -&gt; 0 =&gt; W_q -&gt; 0; c naik -&gt; W_q turun.</p>
<h4>Definisi &amp; notasi</h4><p>Bila suatu input diubah ekstrem tetapi output tidak bereaksi sesuai intuisi, pasti ada kesalahan struktur.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji minimal dua perubahan ekstrem sebelum mempercayai hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Setel ST = 0,01 menit untuk semua pelanggan: W_q wajib anjlok mendekati 0. Setel 2 pelayan menjadi 10 pelayan: utilisasi dan W_q wajib turun drastis. Latihan: Apa yang terjadi pada uji lambda = 0? Kunci: Tidak ada pelanggan masuk, U = 0%, L_q = 0.</p>
<h4>Batas Cakupan</h4><p>Uji kewajaran sensitivitas model.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan batasan validasi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melewatkan uji kondisi ekstrem karena merasa angka normal sudah 'terlihat bagus'.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan bahwa validasi bukanlah bukti kebenaran mutlak, melainkan peningkatan keyakinan bahwa model layak untuk tujuan keputusan tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan batas berlakunya hasil simulasi.</p>
<h4>Poin bahasan</h4><p>Fitness-for-purpose validation.</p>
<h4>Definisi &amp; notasi</h4><p>Model yang valid untuk jam normal belum tentu valid untuk lonjakan ekstrem hari raya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ruang lingkup berlakunya kesimpulan bersama daftar asumsi utama.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Model tervalidasi untuk laju kedatangan 8-15 orang/jam pada hari kerja normal; tidak mencakup gangguan jaringan internet atau libur nasional.' Latihan: Sebutkan satu cara melibatkan operator lapangan dalam validasi (face validity). Kunci: Tunjukkan animasi atau tabel jejak ke petugas loket untuk menilai apakah alurnya masuk akal.</p>
<h4>Batas Cakupan</h4><p>Etika pemodelan dan batas validasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan hasil V&amp;V di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengklaim model simulasi sudah '100% akurat untuk semua situasi'.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat checklist V&amp;V: uji trace, uji ekstrem, uji analitik M/M/c, dan perbandingan data aktual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyimpan bukti validasi yang transparan bersama hasil simulasi.</p>
<h4>Poin bahasan</h4><p>Ringkasan 4 uji V&amp;V.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti V&amp;V wajib dilampirkan agar rekomendasi kapasitas dapat dipertanggungjawabkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai Lulus / Perlu Tinjau pada tiap item.</p>
<h4>Contoh &amp; latihan</h4><p>Checklist: [x] Trace 25 event; [x] Uji ekstrem lambda=0; [x] Uji M/M/1 cocok CI 95%; [x] Aktual 7,8 mnt di dalam [7,1; 8,6]. Latihan: Uji mana yang menangkap salah rumus pembagi Area_Q? Kunci: Uji analitik M/M/1 dan uji trace.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju kesalahan umum simulasi diskret di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju kesalahan umum simulasi diskret Bab 13. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyimpan output simulasi tanpa bukti V&amp;V.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum simulasi diskret</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah tiga kekeliruan teknis paling sering pada simulasi diskret (salah urutan kejadian, lupa memperbarui keadaan, hanya satu ulangan) beserta cara memperbaikinya.</p>
<details>
<summary><h3>A. Salah urutan kejadian</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi kesalahan akibat memproses FEL tidak berdasarkan waktu terkecil atau melupakan aturan tie-breaking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi bug urutan yang menghasilkan waktu tunggu negatif atau loncatan mundur.</p>
<h4>Poin bahasan</h4><p>Bug pengurutan FEL.</p>
<h4>Definisi &amp; notasi</h4><p>Delta_t negatif atau Arrival diproses setelah Departure masa depan langsung merusak seluruh statistik.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa fungsi pengurutan FEL dan aturan seri waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Arrival P3 di t = 9 diproses sebelum Departure P2 di t = 8, jam mundur dari 9 ke 8 (Delta_t = -1!) sehingga Area_Q berkurang secara tak masuk akal. Latihan: Cara paling sederhana mencegah error ini? Kunci: Gunakan struktur min-heap / priority queue yang teruji untuk FEL.</p>
<h4>Batas Cakupan</h4><p>Diagnosa bug kronologis DES.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju lupa memperbarui keadaan di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan daftar FIFO biasa untuk FEL padahal durasi layanan berbeda-beda.</p>
</details>
<details>
<summary><h3>B. Lupa memperbarui keadaan</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi bug ketika peubah N, Q, B tidak berubah sinkron atau Area_Q memakai state yang salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji invarian N = Q + B di setiap event handler.</p>
<h4>Poin bahasan</h4><p>Desinkronisasi state variable.</p>
<h4>Definisi &amp; notasi</h4><p>Lupa menurunkan B dari 1 menjadi 0 saat antrean kosong membuat pelayan 'sibuk selamanya'!</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang assert(N == Q + B) di akhir setiap fungsi event handler.</p>
<h4>Contoh &amp; latihan</h4><p>Saat P1 selesai dan Q = 0, jika B tetap dibiarkan 1, maka P2 yang tiba berikutnya akan langsung masuk antrean dan tak pernah dilayani (sistem mati/hang!). Latihan: Apa tanda visual bug ini pada output simulasi? Kunci: Utilisasi mendekati 100% sementara jumlah pelanggan selesai berhenti tumbuh.</p>
<h4>Batas Cakupan</h4><p>Pencegahan deadlock logika DES.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju bahaya hanya satu ulangan di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek angka hasil akhir tanpa memasang assert N = Q + B.</p>
</details>
<details>
<summary><h3>C. Hanya satu ulangan</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahaya menyimpulkan desain terbaik hanya dari 1 replikasi simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat besarnya variasi W_q antar-replikasi akibat angka acak.</p>
<h4>Poin bahasan</h4><p>Bias sampel tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Pada replikasi tunggal pendek, selisih acak 20%-40% sangat sering terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai minimum dan maksimum dari 5 replikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem identik, 5 replikasi dapat menghasilkan W_q = [3,8; 5,9; 4,5; 7,2; 4,6]. Mengambil keputusan hanya dari replikasi 1 (3,8 mnt) akan menyesatkan manajemen secara parah dibanding melihat rata-rata 5,2 mnt dengan CI 95%. Latihan: Berapa minimal replikasi praktis untuk pengambilan keputusan? Kunci: Umumnya minimal 10-30 replikasi independen (hingga half-width cukup sempit).</p>
<h4>Batas Cakupan</h4><p>Disiplin statistik inferensi simulasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan prosedur perbaikan di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mempresentasikan satu kali jalan simulasi tanpa s atau CI.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan daftar periksa 4 langkah perbaikan bug DES: trace 20 baris -&gt; assert invarian -&gt; uji analitik -&gt; tambah replikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki SOP debugging simulasi yang cepat dan sistematis.</p>
<h4>Poin bahasan</h4><p>4 langkah SOP debugging DES.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan ini menyelesaikan masalah logika dulu sebelum menghabiskan waktu menjalankan banyak replikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah memperbanyak replikasi sebelum model lolos uji trace dan uji analitik!</p>
<h4>Contoh &amp; latihan</h4><p>Memperbanyak replikasi pada kode ber-bug hanya memberi estimasi yang sangat presisi atas jawaban yang salah. Latihan: Langkah mana yang harus dilakukan tepat setelah tabel jejak 20 baris terlihat bersih? Kunci: Uji kasus khusus analitik (misal M/M/1).</p>
<h4>Batas Cakupan</h4><p>Urutan debugging profesional.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menjalankan jam di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menambah replikasi untuk 'memperbaiki' hasil aneh padahal masalahnya adalah bug logika.</p>
</details>
<details>
<summary><h3>E. Latihan menjalankan jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Melatih perbaikan satu potongan tabel jejak yang sengaja memiliki 1 kesalahan urutan dan 1 kesalahan Area_Q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan kedua bug dalam waktu kurang dari 2 menit.</p>
<h4>Poin bahasan</h4><p>Latihan audit tabel jejak.</p>
<h4>Definisi &amp; notasi</h4><p>Periksa Delta_t &gt;= 0, Q_lama pada Area_Q, dan N = Q + B.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai baris yang melanggar salah satu dari ketiga aturan.</p>
<h4>Contoh &amp; latihan</h4><p>Baris t=5 (A): Q berubah 0 -&gt; 1, namun Delta AQ tercatat 1 x 3 = 3 (salah! seharusnya 0 x 3 = 0 memakai Q_lama). Baris selanjutnya t=4 (D): mundur waktu (salah urutan FEL!). Latihan: Apa dampak bug Q_baru pada estimasi L_q? Kunci: L_q menjadi terlalu tinggi dari nilai sebenarnya.</p>
<h4>Batas Cakupan</h4><p>Latihan praktis menemukan bug DES.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab F. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perhitungan manual saat memeriksa angka keluaran komputer.</p>
</details>
<details>
<summary><h3>F. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada kesalahan penghapusan/duplikasi saat dua kejadian berbeda menggunakan waktu identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjaga kestabilan list FEL pada kondisi seri waktu.</p>
<h4>Poin bahasan</h4><p>Keamanan operasi pop/insert FEL.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu keluarkan tepat 1 kejadian dari indeks 0 setelah seluruh logika pengurutan selesai.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dengan skenario seluruh IAT = 5 dan seluruh ST = 5.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus deterministik seragam (IAT=5, ST=5), setiap t = 5, 10, 15, ... selalu terjadi seri waktu antara D dan A; ini adalah uji tekanan terbaik bagi aturan tie-breaking FEL. Latihan: Bila aturan D-sebelum-A berjalan benar, berapa W_q untuk seluruh pelanggan? Kunci: Tepat 0 menit!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju latihan satu pelayan di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju latihan satu pelayan Bab 14. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Tidak menguji kode FEL dengan skenario seri waktu deterministik.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan satu pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan latihan bertahap simulasi satu pelayan untuk 3 kedatangan, 5 kedatangan, dan kasus campuran berkapasitas terbatas.</p>
<details>
<summary><h3>A. Soal tiga kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan cepat 3 pelanggan: IAT = [1, 2, 2], ST = [4, 3, 2].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi Arrival, Start, Departure, WQ, dan W untuk 3 baris.</p>
<h4>Poin bahasan</h4><p>Arr = [1, 3, 5]; ST = [4, 3, 2].</p>
<h4>Definisi &amp; notasi</h4><p>P1(1..5, WQ=0, W=4), P2(5..8, WQ=2, W=5), P3(8..10, WQ=3, W=5).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata WQ, W, dan utilisasi U sampai t = 10.</p>
<h4>Contoh &amp; latihan</h4><p>Rata-rata WQ = (0+2+3)/3 = 1,67 menit; rata-rata W = (4+5+5)/3 = 4,67 menit; U = 9/10 = 90% (idle 1 menit di awal 0..1!). Latihan: Cek: WQ + ST_rata-rata = ? Kunci: 1,67 + 3,00 = 4,67 menit (identik dengan W!).</p>
<h4>Batas Cakupan</h4><p>Latihan pemanasan 3 pelanggan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal 5 kedatangan di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa menghitung idle awal 0..1 saat mencari utilisasi sampai t = 10.</p>
</details>
<details>
<summary><h3>B. Soal lima kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih simulasi 5 pelanggan dengan satu jeda idle di tengah: Arr = [0, 2, 9, 10, 11], ST = [3, 4, 2, 5, 3].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani transisi sibuk -&gt; kosong -&gt; sibuk dengan akurat.</p>
<h4>Poin bahasan</h4><p>Start_i = max(Arr_i, Dep_{i-1}).</p>
<h4>Definisi &amp; notasi</h4><p>P1(0..3), P2(3..7), jeda idle 7..9 (2 menit!), P3(9..11), P4(11..16), P5(16..19).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung WQ tiap pelanggan, Total Idle, dan U sampai t = 19.</p>
<h4>Contoh &amp; latihan</h4><p>WQ = [0, 1, 0, 1, 5] =&gt; rata-rata = 7/5 = 1,4 menit. Total ST = 17, Total Idle = 2 =&gt; cek 17 + 2 = 19 (tepat!). Utilisasi U = 17/19 = 89,5%. Latihan: Berapa panjang antrean maksimum yang pernah terjadi? Kunci: 1 orang (pada t = 11 P3 selesai dan P4 mulai dilayani, sehingga sepanjang t = 11..16 hanya P5 yang mengantre).</p>
<h4>Batas Cakupan</h4><p>Latihan kasus idle tengah periode.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran berkapasitas K = 2 di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Salah menaksir antrean maksimum karena lupa memeriksa apakah P3 sudah selesai di t = 11.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menambahkan batas ruang K = 2 (1 dilayani, 1 tunggu) pada data Subbab B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menolak pelanggan yang tiba saat N = 2 dan mengecualikannya dari perhitungan WQ.</p>
<h4>Poin bahasan</h4><p>Jika Arr_i &lt; Dep_{i-1} dan N == K, pelanggan ditolak.</p>
<h4>Definisi &amp; notasi</h4><p>Pada data Subbab B: P5 tiba di t = 11 tepat saat P3 berangkat (11) sehingga dengan tie-breaking D-dulu, P5 masuk; bila Arr_5 = 10,5 maka N = 2 (P3 dilayani, P4 antre) sehingga P5 ditolak!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua kasus: Arr_5 = 11 (D-dulu) vs Arr_5 = 10,5 (ditolak).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Arr_5 = 10,5 dan K = 2: di t = 10,5 ada P3 (selesai 11) dan P4 (antre), jadi N = 2 penuh =&gt; P5 DITOLAK! Total selesai = 4, ditolak = 1 (20%). Rata-rata WQ yang masuk = (0+1+0+1)/4 = 0,5 menit. Latihan: Berapa utilisasi baru sampai t = 16? Kunci: ST_masuk = 3+4+2+5 = 14 =&gt; U = 14/16 = 87,5%.</p>
<h4>Batas Cakupan</h4><p>Integrasi DES dan kapasitas terbatas K (Buku 32).</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan lengkap di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Tetap memasukkan pelanggan yang ditolak ke pembagi rata-rata WQ.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan cek silang seluruh hasil Subbab A-C menggunakan identitas Sigma ST + Sigma Idle = T_end.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memvalidasi konsistensi semua angka.</p>
<h4>Poin bahasan</h4><p>Uji konservasi waktu dan entitas.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Subbab C: Datang (5) = Selesai (4) + Ditolak (1).</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan kedua identitas pada tiap soal.</p>
<h4>Contoh &amp; latihan</h4><p>Subbab A: 9+1=10. Subbab B: 17+2=19. Subbab C: 14+2=16 (seluruhnya cocok!). Latihan: Apa dampak penambahan batas K = 2 pada Subbab C terhadap W_q dan penolakan? Kunci: W_q turun dari 1,4 ke 0,5 mnt, tetapi 20% pelanggan hilang.</p>
<h4>Batas Cakupan</h4><p>Verifikasi mandiri menyeluruh.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan cek Datang = Selesai + Ditolak.</p>
</details>
<details>
<summary><h3>E. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan pelanggan yang ditolak pada K = 2 tidak pernah memicu penambahan kejadian (D) ke dalam FEL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis percabangan 'if N &lt; K: proses; else: count_reject += 1'.</p>
<h4>Poin bahasan</h4><p>Aturan percabangan Arrival pada kapasitas terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Pelanggan yang ditolak hanya menaikkan pencacah penolakan dan tetap membiarkan penjadwalan Arrival berikutnya berjalan!</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan penjadwalan (A berikutnya) berada di luar blok if N &lt; K.</p>
<h4>Contoh &amp; latihan</h4><p>Jika penjadwalan Arrival berikutnya salah ditaruh di dalam blok 'if N &lt; K', maka begitu ruang penuh satu kali, tidak ada lagi pelanggan baru yang pernah tiba! Latihan: Akibat fatal apa yang muncul dari bug itu? Kunci: Seluruh simulasi seolah berhenti melayani pelanggan baru sampai T_end.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju latihan dua pelayan di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju latihan dua pelayan Bab 15. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menaruh jadwal kedatangan berikutnya di dalam blok penerimaan pelanggan.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan dua pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab 15 melatih simulasi paralel dua pelayan (S1 dan S2) untuk 3 dan 5 kedatangan, perbandingan terhadap 1 pelayan, dan rekap metrik.</p>
<details>
<summary><h3>A. Soal tiga kedatangan</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 3 kedatangan (Arr=[0, 1, 3], ST=[5, 6, 2]) pada 2 pelayan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih pelayan yang kosong paling awal (min(Free_1, Free_2)).</p>
<h4>Poin bahasan</h4><p>P1-&gt;S1(0..5), P2-&gt;S2(1..7), P3-&gt;S1(5..7).</p>
<h4>Definisi &amp; notasi</h4><p>Karena Free_1 = 5 &lt; Free_2 = 7 saat P3 tiba di t = 3, P3 masuk ke S1!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung WQ tiap pelanggan dan utilisasi sampai T = 7.</p>
<h4>Contoh &amp; latihan</h4><p>WQ: P1=0, P2=0, P3=5-3=2 =&gt; rata-rata 0,67 menit. Busy_1 = 5+2 = 7 (100%), Busy_2 = 6 (85,7%). Rata-rata U = 13/14 = 92,9%. Latihan: Berapa waktu tunggu P3 bila salah menugaskannya ke S2? Kunci: 7 - 3 = 4 menit (dua kali lebih lama!).</p>
<h4>Batas Cakupan</h4><p>Latihan dasar dua pelayan paralel.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju soal 5 kedatangan di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menugaskan P3 ke S2 hanya karena P2 baru masuk setelah P1.</p>
</details>
<details>
<summary><h3>B. Soal lima kedatangan</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 5 kedatangan (Arr=[0, 2, 3, 4, 8], ST=[6, 5, 4, 3, 2]) pada 2 pelayan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak Free_1 dan Free_2 sepanjang 5 baris tanpa tertukar.</p>
<h4>Poin bahasan</h4><p>Free awal = (0, 0).</p>
<h4>Definisi &amp; notasi</h4><p>P1-&gt;S1(0..6), P2-&gt;S2(2..7), P3-&gt;S1(6..10), P4-&gt;S2(7..10), P5-&gt;S1(10..12).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung WQ, W, dan U sampai T = 12.</p>
<h4>Contoh &amp; latihan</h4><p>WQ = [0, 0, 3, 3, 2] =&gt; rata-rata 8/5 = 1,6 menit. Busy_1 = 6+4+2 = 12 (100%), Busy_2 = 5+3 = 8 (66,7%). Total Busy = 20 = Sigma ST; U = 20/24 = 83,3%. Latihan: Berapa idle total kedua pelayan sampai T = 12? Kunci: 24 - 20 = 4 menit (S2 menganggur 0..2 dan 10..12).</p>
<h4>Batas Cakupan</h4><p>Latihan 5 kedatangan multi-pelayan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran pelayan heterogen di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membagi total ST = 20 dengan 12 (menghasilkan 167%) alih-alih 2 x 12 = 24.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Memodelkan dua pelayan berkecepatan berbeda: S1 cepat (0,8x ST dasar) dan S2 lambat (1,2x ST dasar).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu selesai yang bergantung pada pelayan mana yang terpilih.</p>
<h4>Poin bahasan</h4><p>ST_efektif = faktor_pelayan x ST_dasar.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan prioritas: bila keduanya kosong, tugaskan selalu ke S1 yang lebih cepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat faktor kecepatan pelayan pada kolom tambahan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan P1(Arr=0,ST=5)-&gt;S1(0..4, faktor 0,8); P2(Arr=1,ST=5)-&gt;S2(1..7, faktor 1,2); P3(Arr=5,ST=5)-&gt;S1(5..9, faktor 0,8). WQ seluruhnya 0! Latihan: Bila P3 tiba di t = 5 dan S1 baru selesai di t = 4, mengapa S1 dipilih? Kunci: Karena S1 kosong dan lebih cepat.</p>
<h4>Batas Cakupan</h4><p>Perluasan simulasi ke pelayan heterogen.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan lengkap di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai ST mentah tanpa mengalikan faktor kecepatan pelayan.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi Total Busy + Total Idle = c x T pada Subbab A-C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memverifikasi tidak ada selisih satu menit pun pada perhitungan.</p>
<h4>Poin bahasan</h4><p>Sigma Busy + Sigma Idle = c x T.</p>
<h4>Definisi &amp; notasi</h4><p>Subbab A: 13 + 1 = 14. Subbab B: 20 + 4 = 24.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua sisi persamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Semua perhitungan tepat dan konsisten. Pada Subbab C (T=9): S1 busy 8 (idle 1 di 4..5), S2 busy 6 (idle 3 di 0..1 dan 7..9); total 8+6+1+3 = 18 = 2x9! Latihan: Apa tanda apabila Sigma Busy != Sigma ST? Kunci: Ada kesalahan salin durasi ST pada salah satu baris.</p>
<h4>Batas Cakupan</h4><p>Audit menyeluruh dua pelayan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan hasil di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan verifikasi beban total per pelayan.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan performa perbandingan S1 vs S2 untuk evaluasi beban kerja karyawan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketimpangan beban kerja antar pelayan.</p>
<h4>Poin bahasan</h4><p>Kolom: U_S1 | U_S2 | Selisih | U_total | W_q.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Subbab B, U_S1 = 100% sedangkan U_S2 = 66,7% (selisih 33,3% akibat aturan seri -&gt; pilih S1).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat saran rotasi penugasan agar beban kerja seimbang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada jadwal panjang, menggunakan aturan 'pilih yang paling lama menganggur' (longest idle) membantu menyeimbangkan U_S1 dan U_S2. Latihan: Apakah aturan longest idle mengubah W_q pada pelayan identik? Kunci: Tidak mengubah W_q rata-rata, namun membuat beban kerja karyawan jauh lebih adil.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju soal cerita simulasi loket di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju soal cerita simulasi loket Bab 16. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi efisiensi hanya dari U_total tanpa mengecek ketimpangan U_S1 vs U_S2.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita simulasi loket</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menerapkan DES pada soal cerita layanan loket tiket dengan aturan pembukaan loket kedua secara dinamis bila antrean &gt;= 2 orang.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyaring aturan dinamis dari cerita: loket 1 selalu buka, loket 2 hanya dibuka ketika Q &gt;= 2 orang dan ditutup kembali saat Q = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa aturan dinamis ini sulit diselesaikan rumus analitik biasa.</p>
<h4>Poin bahasan</h4><p>Aturan hysteresis / threshold-based staffing.</p>
<h4>Definisi &amp; notasi</h4><p>Model dinamis berbasis ambang Q sangat ideal untuk simulasi peristiwa diskret.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kondisi pemicu buka dan tutup loket 2 secara tegas.</p>
<h4>Contoh &amp; latihan</h4><p>Pemicu buka: saat Arrival membuat Q &gt;= 2 dan S2 sedang tutup =&gt; buka S2 dan langsung layani pelanggan terdepan. Pemicu tutup: saat S2 selesai dan Q == 0 =&gt; tutup S2. Latihan: Apa manfaat aturan dinamis ini bagi manajemen loket? Kunci: Menekan biaya jam kerja staf ke-2 saat kondisi sepi sambil mencegah lonjakan antrean saat ramai.</p>
<h4>Batas Cakupan</h4><p>Pemodelan kebijakan operasional nyata.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju eksekusi simulasi di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membuka loket 2 secara permanen padahal cerita meminta berbasis ambang Q &gt;= 2.</p>
</details>
<details>
<summary><h3>B. Menjalankan simulasi</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 5 kedatangan (Arr=[0,1,2,3,4], ST=5 menit semua) dengan aturan ambang buka S2 saat Q &gt;= 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memicu pembukaan S2 tepat pada t = 2.</p>
<h4>Poin bahasan</h4><p>t=0(P1-&gt;S1 0..5); t=1(P2 antre, Q=1); t=2(P3 antre, Q=2 =&gt; BUKA S2! P2-&gt;S2 2..7, Q sisa=1!).</p>
<h4>Definisi &amp; notasi</h4><p>Dengan P2 langsung dipindah ke S2 di t = 2, P3 masuk antrean sendiri (Q=1).</p>
<h4>Rumus &amp; prosedur</h4><p>Lanjutkan hingga P5 selesai dan catat total jam aktif S2.</p>
<h4>Contoh &amp; latihan</h4><p>t=2: S2 buka, layani P2 (2..7). t=3(P4 antre, Q=2 =&gt; S2 sibuk). t=4(P5 antre, Q=3). t=5(S1 selesai P1-&gt;P3 5..10). t=7(S2 selesai P2-&gt;P4 7..12). t=10(S1 selesai P3-&gt;P5 10..15). t=12(S2 selesai P4, Q=0 =&gt; S2 TUTUP!). Latihan: Berapa menit S2 bekerja aktif? Kunci: Dari t = 2 sampai t = 12 (10 menit).</p>
<h4>Batas Cakupan</h4><p>Eksekusi kebijakan ambang dinamis.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi Q saat P2 langsung dipindahkan ke S2 di t = 2.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menghitung penghematan jam staf S2 dibanding membuka S2 penuh dari t = 0 sampai 15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menilai trade-off penghematan 5 menit gaji staf terhadap sedikit kenaikan W_q.</p>
<h4>Poin bahasan</h4><p>Buka penuh S2 (15 mnt) vs Dinamis (10 mnt -&gt; hemat 33%).</p>
<h4>Definisi &amp; notasi</h4><p>Pengaturan dinamis memangkas jam kerja S2 dari 15 menit menjadi 10 menit sambil tetap menjaga antrean terkendali.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan WQ masing-masing skenario.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dinamis: WQ = [0 (P1), 1 (P2), 3 (P3), 4 (P4), 6 (P5)] =&gt; rata-rata 2,8 menit. Dibanding hanya 1 loket (WQ = [0,4,8,12,16] =&gt; rata-rata 8,0 mnt!), aturan dinamis memangkas antrean 65% hanya dengan 10 menit kerja S2! Latihan: Mengapa P2 menunggu 1 menit di dinamis? Kunci: Karena ia tiba di t=1 dan baru memicu pembukaan S2 saat P3 tiba di t=2.</p>
<h4>Batas Cakupan</h4><p>Evaluasi nilai ekonomis kebijakan dinamis.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan konsistensi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan jeda waktu 1 menit P2 sebelum S2 dibuka.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi total jam layanan: Busy_S1 (15 mnt) + Busy_S2 (10 mnt) = 25 mnt = 5 x 5 mnt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada pelanggan hilang atau layanan ganda.</p>
<h4>Poin bahasan</h4><p>Sigma Busy = Sigma ST = 25 menit.</p>
<h4>Definisi &amp; notasi</h4><p>S1 melayani P1, P3, P5 (15 mnt); S2 melayani P2, P4 (10 mnt).</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan jumlah waktu kerja dengan total ST.</p>
<h4>Contoh &amp; latihan</h4><p>15 + 10 = 25 menit (cocok sempurna!). Latihan: Apakah aturan dinamis pernah menimbulkan bug jika S2 ditutup saat P4 sedang dilayani? Kunci: Ya, tutup S2 hanya boleh dieksekusi di kejadian (D-S2) saat Q = 0.</p>
<h4>Batas Cakupan</h4><p>Audit konservasi waktu kebijakan dinamis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menjalankan jam simulasi di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menutup S2 pada saat Arrival kosong padahal S2 masih melayani P4.</p>
</details>
<details>
<summary><h3>E. Latihan menjalankan jam simulasi</h3></summary>
<p><strong>Catatan:</strong> Menguji perubahan ambang buka S2 dari Q &gt;= 2 menjadi Q &gt;= 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan kapan S2 terbuka dan berapa W_q barunya.</p>
<h4>Poin bahasan</h4><p>Ambang Q &gt;= 1 membuka S2 tepat di t = 1 (saat P2 tiba).</p>
<h4>Definisi &amp; notasi</h4><p>P1-&gt;S1(0..5), P2-&gt;S2(1..6), P3-&gt;S1(5..10), P4-&gt;S2(6..11), P5-&gt;S1(10..15).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata WQ pada ambang Q &gt;= 1.</p>
<h4>Contoh &amp; latihan</h4><p>WQ = [0, 0, 3, 3, 6] =&gt; rata-rata 2,4 menit (turun 0,4 mnt dibanding ambang Q&gt;=2, dengan biaya S2 aktif tetap 10 menit!). Latihan: Pada kasus 5 pelanggan ini, mana ambang yang mendominasi? Kunci: Ambang Q &gt;= 1 (WQ lebih rendah dengan durasi kerja S2 sama 10 menit).</p>
<h4>Batas Cakupan</h4><p>Uji sensitivitas ambang keputusan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Tidak menguji ambang tetangga (Q &gt;= 1 vs Q &gt;= 2) sebelum mengambil kesimpulan.</p>
</details>
<details>
<summary><h3>F. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan status S2 (tutup / kosong / sibuk) tercatat tegas pada kolom keadaan tabel jejak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah S2 yang sedang 'tutup' tidak sengaja menerima pelanggan.</p>
<h4>Poin bahasan</h4><p>Tiga status pelayan dinamis: 0 (tutup), 1 (buka &amp; sibuk).</p>
<h4>Definisi &amp; notasi</h4><p>Saat Q mencapai ambang, status S2 beralih 0 -&gt; 1 dan segera menjadwalkan D-S2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kolom terpisah untuk status aktif S2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ambang Q&gt;=2: di t=0..2 status S2 = tutup; t=2..12 status S2 = aktif sibuk; t=12+ status S2 = tutup kembali. Latihan: Jika ada waktu persiapan membuka loket 2 menit, di mana itu dimasukkan? Kunci: Tambahkan +2 menit pada ST pelanggan pertama yang memicu pembukaan S2.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju penaksiran hasil simulasi di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju menaksir hasil simulasi Bab 17. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan waktu setup saat staf harus berjalan ke loket tambahan.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Menaksir hasil simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membahas teknik pemeriksaan kewajaran (sanity check) output simulasi menggunakan batas analitik cepat dan perbandingan skenario.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan hasil simulasi G/G/1 dengan rumus pendekatan Kingman: W_q ≈ (rho/(1-rho)) x ((C_a^2 + C_s^2)/2) x (1/mu).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir order besaran W_q untuk menguji kewajaran simulasi non-eksponensial.</p>
<h4>Poin bahasan</h4><p>Koefisien variasi kedatangan C_a = SD_IAT / mean_IAT dan layanan C_s = SD_ST / mean_ST.</p>
<h4>Definisi &amp; notasi</h4><p>Saat C_a = C_s = 1 (M/M/1), rumus Kingman tepat sama dengan rumus eksak M/M/1!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rho, rata-rata CV^2 = (C_a^2 + C_s^2)/2, lalu kalikan (1/mu).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem dengan rho = 0,8, 1/mu = 10 mnt, C_a = 1 (Poisson), C_s = 0,5 (lebih teratur dari eksponensial). Taksiran Kingman: (0,8/0,2) x ((1 + 0,25)/2) x 10 = 4 x 0,625 x 10 = 25 menit (jauh lebih cepat dari M/M/1 sebesar 40 menit!). Latihan: Bila simulasi Anda justru menghasilkan W_q = 80 menit, apa kesimpulannya? Kunci: Perlu audit bug logika atau cek adanya lonjakan non-stasioner.</p>
<h4>Batas Cakupan</h4><p>Sanity check Kingman untuk antrean umum G/G/1.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan kewajaran di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membandingkan simulasi layanan deterministik (C_s = 0) langsung dengan M/M/1 (C_s = 1).</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Menguji apakah hasil simulasi mematuhi hubungan linear terhadap penurunan variabilitas C_s^2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat manfaat menstandarkan waktu layanan (menurunkan C_s).</p>
<h4>Poin bahasan</h4><p>Variabilitas rendah -&gt; antrean jauh lebih pendek.</p>
<h4>Definisi &amp; notasi</h4><p>Menurunkan C_s dari 1 menjadi 0 (layanan tepat waktu konstan) memangkas separuh waktu tunggu M/M/1!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai W_q pada C_s = 1 vs C_s = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A (rho=0,8, 1/mu=10, C_a=1): M/M/1 (C_s=1) = 40 mnt; M/D/1 (C_s=0) = 20 mnt. Latihan: Apa dampak menjadwalkan kedatangan tepat waktu (C_a=0, C_s=0)? Kunci: D/D/1 memberi W_q = 0 menit selama rho &lt;= 1!</p>
<h4>Batas Cakupan</h4><p>Pemahaman nilai standarisasi proses.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan evaluasi di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengira hanya mempercepat rata-rata layanan 1/mu yang bisa mengurangi antrean.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa taksiran Kingman bukan pengganti simulasi untuk sistem kompleks, namun sangat ampuh menangkap bug orde besaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memposisikan heuristik analitik sebagai penjaga kualitas simulasi.</p>
<h4>Poin bahasan</h4><p>Heuristik = alat sanity check.</p>
<h4>Definisi &amp; notasi</h4><p>Jika output simulasi berbeda &gt; 50% dari taksiran Kingman pada sistem stasioner sederhana, selalu lakukan audit ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Sandingkan angka Kingman dan CI 95% simulasi di laporan V&amp;V.</p>
<h4>Contoh &amp; latihan</h4><p>Kingman 25 menit vs CI 95% simulasi [23,4; 26,8] menit mengonfirmasi tidak ada bug faktor satuan atau rumus. Latihan: Bila sistem punya 2 pelayan paralel, apakah rumus Kingman tunggal masih langsung dipakai? Kunci: Perlu disesuaikan faktor jumlah pelayan (aproksimasi Allen-Cunneen).</p>
<h4>Batas Cakupan</h4><p>Integrasi analitik cepat dan simulasi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan pembanding di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melewatkan sanity check cepat sebelum melaporkan angka simulasi.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel pembanding: Taksiran Cepat | Mean Simulasi | Selisih % | Catatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan lembar verifikasi yang ringkas dan meyakinkan.</p>
<h4>Poin bahasan</h4><p>Tabel audit kewajaran.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih besar hanya dapat diterima bila ada penjelasan struktural nyata (misal jeda makan siang atau prioritas).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi empat kolom tersebut pada ringkasan V&amp;V.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'G/G/1 | Kingman: 25,0 mnt | Simulasi: 25,1 mnt | Selisih: +0,4% | Wajar.' Latihan: Berapa toleransi selisih kasar pada 10 replikasi pendek? Kunci: Umumnya sekitar 10%-20% bila variansi tinggi.</p>
<h4>Batas Cakupan</h4><p>Dokumentasi pembanding analitik.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek daftar kejadian di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menerima selisih +300% tanpa menulis penjelasan teknis.</p>
</details>
<details>
<summary><h3>E. Memeriksa daftar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada kesalahan urutan satuan jam vs menit saat menghitung C_a dan C_s untuk Kingman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa koefisien variasi CV = SD / mean bersifat tak berdimensi.</p>
<h4>Poin bahasan</h4><p>CV = SD / mean (tak berdimensi).</p>
<h4>Definisi &amp; notasi</h4><p>Meskipun CV tak berdimensi, faktor (1/mu) di akhir rumus Kingman tetap harus cocok satuannya dengan W_q.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian satuan 1/mu (jam vs menit).</p>
<h4>Contoh &amp; latihan</h4><p>Bila lambda = 4/jam dan 1/mu = 10 menit, rho = (4/60) x 10 = 0,667 (bukan 4 x 10 = 40!). Latihan: Bila SD_ST = 5 menit dan mean_ST = 10 menit, berapa C_s^2? Kunci: (5/10)^2 = 0,25.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus pelabuhan di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus simulasi bongkar muat pelabuhan Bab 18. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mencampur jam dan menit ketika menghitung rho pada rumus Kingman.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus simulasi bongkar muat pelabuhan</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menerapkan seluruh kerangka DES Buku 33 pada satu studi kasus lengkap dermaga bongkar muat kontainer: mengevaluasi 1 crane vs 2 crane.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyusun parameter lengkap pelabuhan: kapal datang rata-rata setiap 8 jam (lambda = 1/8 = 0,125/jam), durasi bongkar muat 1 crane 7 jam (mu = 1/7 ≈ 0,143/jam), biaya demurrage kapal menunggu Rp10 juta/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh data biaya dan jadwal operasi 24/7 (memerlukan warm-up).</p>
<h4>Poin bahasan</h4><p>Operasi 24/7 (steady-state); rho = 7/8 = 0,875 (sangat padat!).</p>
<h4>Definisi &amp; notasi</h4><p>Pada 1 crane, biaya sewa crane Rp1,5 juta/jam; menambah crane ke-2 menambah biaya Rp1,5 juta/jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat input, biaya tunggu kapal (demurrage), dan kebutuhan warm-up T_0.</p>
<h4>Contoh &amp; latihan</h4><p>Karena kapal berlayar 24 jam penuh (non-terminating), simulasi dimulai kosong sehingga wajib membuang periode warm-up T_0 = 20 kapal pertama, lalu mengukur 100 kapal berikutnya pada R = 20 replikasi independen. Latihan: Mengapa pada rho = 0,875 antrean kapal sangat rentan melonjak panjang? Kunci: Karena rasio rho/(1-rho) = 0,875/0,125 = 7,0!</p>
<h4>Batas Cakupan</h4><p>Satu studi kasus terpadu sepanjang Bab 18.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju hasil simulasi di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memperlakukan pelabuhan 24/7 sebagai simulasi terminasi harian tanpa warm-up.</p>
</details>
<details>
<summary><h3>B. Menjalankan simulasi</h3></summary>
<p><strong>Catatan:</strong> Membandingkan keluaran 1 crane vs 2 crane (mean W_q, CI 95%, L_q, utilisasi U, dan total biaya/jam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengkuantifikasi penghematan demurrage saat menambah crane kedua.</p>
<h4>Poin bahasan</h4><p>Biaya total/jam = Biaya crane + lambda x W_q x Rp10 juta.</p>
<h4>Definisi &amp; notasi</h4><p>Pada 1 crane (M/M/1 acuan: W_q ≈ 49 jam!), demurrage sangat masif dibanding sewa crane.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total biaya per jam untuk kedua skenario dan bandingkan.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario 1 crane (aproksimasi tervalidasi: W_q = 49 jam, CI [44; 54] jam, U = 87,5%): biaya demurrage = 0,125 x 49 x 10 jt = Rp61,25 jt/jam + crane Rp1,5 jt = Rp62,75 jt/jam! Skenario 2 crane (M/M/2 acuan: a = 0,875, W_q ≈ 1,66 jam, CI [1,4; 1,9] jam, U = 43,8%): biaya demurrage = 0,125 x 1,66 x 10 jt = Rp2,08 jt/jam + crane Rp3,0 jt = Rp5,08 jt/jam! Latihan: Berapa penghematan bersih per jam dengan menambah crane ke-2? Kunci: 62,75 - 5,08 = Rp57,67 juta/jam!</p>
<h4>Batas Cakupan</h4><p>Analisis keputusan investasi crane berdasar DES.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan keputusan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menolak menambah crane ke-2 hanya karena utilisasi per crane turun dari 87,5% ke 43,8%.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa dalam layanan berbiaya tunggu ekstrem (demurrage kapal), menjaga utilisasi moderat (~44%) jauh lebih murah secara total daripada memaksa utilisasi tinggi (88%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaitkan hasil simulasi dengan keputusan kapasitas strategis.</p>
<h4>Poin bahasan</h4><p>Paradoks utilisasi tinggi pada aset bernilai mahal.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahan 1 crane seharga Rp1,5 juta/jam menyelamatkan Rp59,17 juta/jam biaya demurrage (ROI ~ 39 kali lipat!).</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan kedua angka berdampingan: biaya tambahan crane vs penghematan demurrage.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Wajib segera menambah crane ke-2 (atau menyewa mobile crane). Meski utilisasi tiap crane menjadi 43,8%, waktu tunggu kapal anjlok dari 49 jam ke 1,7 jam sehingga menghemat ~Rp57,7 juta/jam.' Latihan: Apakah hasil ini berubah bila biaya demurrage ternyata hanya Rp1 juta/jam? Kunci: 1 crane = 6,13+1,5 = Rp7,63 jt vs 2 crane = 0,21+3,0 = Rp3,21 jt (2 crane tetap jauh lebih hemat!).</p>
<h4>Batas Cakupan</h4><p>Wawasan strategis riset operasi pelabuhan.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan ringkas di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengambil keputusan kapasitas berdasarkan utilisasi crane semata.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan eksekutif satu paragraf berisi metodologi (warm-up, R = 20, CI 95%), perbandingan 1 vs 2 crane, dan rekomendasi investasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan laporan simulasi berstandar manajemen puncak.</p>
<h4>Poin bahasan</h4><p>Format: Konteks | Metode V&amp;V | Hasil CI 95% | Rekomendasi.</p>
<h4>Definisi &amp; notasi</h4><p>Cantumkan angka penghematan bersih dan ketidakpastian CI bersama-sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai 4 poin tersebut dalam Bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Simulasi DES 24/7 (warm-up 20 kapal, R=20 replikasi, tervalidasi uji M/M/c) menunjukkan 1 crane (U=87,5%) menyebabkan antrean kapal rata-rata 49 jam (CI 95%: 44-54 jam, biaya Rp62,75 jt/jam). Penambahan crane ke-2 (U=43,8%) memangkas tunggu ke 1,7 jam (CI: 1,4-1,9 jam) dan menekan biaya ke Rp5,08 jt/jam (hemat Rp57,7 jt/jam).' Latihan: Tambahkan 1 faktor dunia nyata yang disarankan diuji pada tahap lanjutan. Kunci: Jadwal pasang surut air laut atau jadwal perawatan rutin crane.</p>
<h4>Batas Cakupan</h4><p>Format pelaporan siap direksi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir seluruh Buku 33 di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyajikan rata-rata 49 jam tanpa menyebutkan selang kepercayaan 44-54 jam.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum empat pilar utama Buku 33 sebagai jembatan menuju Buku 34 (Simulasi Monte Carlo dan Pembangkitan Acak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan mesin simulasi waktu (DES di Buku 33) dari pembangkitan bilangan acak &amp; distribusi inputnya (Monte Carlo di Buku 34).</p>
<h4>Poin bahasan</h4><p>Sintesis Buku 33: FEL &amp; jam lompat, statistik Area_Q/U vs tally WQ, warm-up &amp; replikasi, V&amp;V.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh selang waktu acak IAT dan ST di dalam DES dihasilkan menggunakan teknik transformasi balik dan bilangan acak semu yang dibahas di Buku 34.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat hubungan antar kedua buku dalam satu kalimat penutup.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 33: pop FEL terkecil -&gt; akumulasi Area memakai state lama -&gt; perbarui state -&gt; jadwalkan event baru -&gt; buang warm-up bila tunak -&gt; jalankan R replikasi untuk CI 95%. Latihan: Metode apa yang mengubah bilangan acak seragam U(0,1) menjadi waktu antar-kedatangan eksponensial IAT di Buku 34? Kunci: Transformasi balik (-1/lambda) ln(U).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 33.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 33 dan mengantar ke Buku 34 (Simulasi Monte Carlo dan Pembangkitan Acak). Sumber: Hillier &amp; Lieberman (2021), Ch. 20; Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menutup pembelajaran tanpa memahami cara membangkitkan deret acak IAT/ST yang masuk ke FEL.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks riset operasi dan simulasi resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed., Ch. 20 Simulation). McGraw-Hill Education.</li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed., Ch. 21 Simulation). Thomson/Brooks/Cole.</li>
</ul>
</details>
