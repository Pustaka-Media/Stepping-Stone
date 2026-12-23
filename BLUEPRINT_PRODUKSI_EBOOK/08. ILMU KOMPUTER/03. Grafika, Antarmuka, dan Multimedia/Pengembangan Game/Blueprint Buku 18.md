<h1>Game Design: MDA, Loop, dan Balance</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Bidang:</strong> 08. Ilmu Komputer — Grafika, Antarmuka, dan Multimedia — Pengembangan Game</p>
<p><strong>Batas Cakupan:</strong> Perancangan permainan (MDA: mechanics, dynamics, aesthetics; game loop; motivasi dan flow; struktur tujuan; progresi dan kurva XP; level design; feedback dan game feel; narasi terpadu; ekonomi faucet-sink dan probabilitas drop; keseimbangan DPS/TTK, counter, dan statistik win rate; retensi dan analitik desain; multipemain dan komunitas; playtesting terstruktur; GDD ringkas; serta studi kasus gim indie dan seluler Indonesia). Buku ini tidak membahas pemrograman mesin gim Unity, skrip C#, MonoBehaviour, Prefab, atau proses build perangkat keras yang dibahas di Buku 19 (Unity: C# dan Game Development), tidak membahas sistem komponen antarmuka aplikasi umum (Buku 16), tidak membahas psikologi kognitif umum antarmuka produk (Buku 17), serta tidak membahas audit aksesibilitas web WCAG (Buku 14).</p>

<details>
<summary><h2>Bab 1: Fondasi Game Design dan Posisi Disiplin</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan batasan konseptual antara desain permainan, pemrograman mesin permainan, dan seni visual, sekaligus memperkenalkan kerangka kerja analitis utama yang menjadi benang merah buku ini.</p>
  <details>
  <summary><h3>A. Definisi Permainan, Aturan, dan Konflik Bermakna</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas akademik apa yang disebut permainan digital dibanding mainan atau simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan permainan, mainan, teka-teki, dan simulasi berdasarkan keberadaan tujuan, aturan formal, konflik, dan hasil terukur.</p>
  <h4>Poin bahasan</h4><p>Definisi formal permainan menurut para pakar desain; unsur aturan operasional, konstitutif, dan implisit; konsep lingkaran ajaib (magic circle); kriteria keputusan bermakna bagi pemain; contoh perbandingan aplikasi simulasi penerbangan dan gim aksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan (rules) adalah batas formal yang menentukan aksi sah; lingkaran ajaib (magic circle) adalah ruang sosial-psikologis tempat aturan permainan berlaku sementara; konflik bermakna terjadi ketika pilihan pemain memengaruhi hasil yang tidak pasti (Salen dan Zimmerman, 2004; Juul, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: periksa apakah artefak memiliki (1) aturan eksplisit yang mengikat, (2) kondisi menang-kalah atau tujuan terukur, (3) interaksi aktif yang mengubah keadaan sistem, dan (4) konsekuensi nilai atas keputusan pemain. Jika hanya memenuhi interaksi bebas tanpa tujuan, klasifikasikan sebagai mainan digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah aplikasi kota virtual tempat pengguna menata bangunan tanpa anggaran, batas ruang, atau target kebahagiaan warga diklasifikasikan sebagai mainan digital. Saat ditambahkan anggaran 10.000 koin, tagihan pemeliharaan harian, dan risiko kebangkrutan, ia berubah menjadi permainan manajemen kota. Latihan: pilih dua produk digital populer dan evaluasi keempat kriteria tersebut dalam tabel ringkas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sejarah panjang konsol atau perdebatan filosofis ontologi seni di luar kebutuhan perancangan gim; aspek sosiologi permainan multipemain diserahkan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan istilah bagi seluruh bab berikutnya, terutama pemisahan aturan dan pengalaman pada kerangka MDA di Bab 2 serta analisis konflik risiko-imbalan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan grafik realistis atau cerita panjang dengan kualitas desain permainan padahal inti permainan terletak pada struktur aturan dan keputusan.</p>
  </details>
  <details>
  <summary><h3>B. Peran Game Designer versus Programmer dan Artist</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembagian tanggung jawab lintas disiplin dalam studio pengembangan gim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tanggung jawab inti seorang desainer gim terhadap pemrogram, seniman visual, dan penata suara dalam siklus produksi.</p>
  <h4>Poin bahasan</h4><p>Arsitektur peran lintas disiplin pada tim indie kecil dan studio menengah; perbedaan keputusan desain versus keputusan implementasi kode; cara menulis spesifikasi aturan yang dapat langsung diterjemahkan tim teknis; studi pola kerja studio gim Indonesia.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen desain gim (Game Design Document / GDD) adalah acuan hidup berisi aturan, nilai awal, dan tujuan pengalaman; prototipe kertas (paper prototype) adalah uji awal mekanika tanpa kode (Fullerton, 2018; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kolaborasi: (1) desainer merumuskan masalah pengalaman dan aturan dalam bentuk terukur, (2) pemrogram mengevaluasi kelayakan arsitektur dan kinerja mesin, (3) seniman menyiapkan penanda visual agar aturan terbaca, (4) seluruh tim menguji prototipe tercepat sebelum produksi aset penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pembuatan gim platformer 2D oleh tim 3 orang, desainer menetapkan tinggi lompatan maksimum 3 ubin, durasi melayang 0,55 detik, dan toleransi tepi pijakan 0,10 detik. Pemrogram mengimplementasikan fisika dan kolisi tersebut tanpa menebak angka. Latihan: susun daftar spesifikasi 5 parameter untuk aksi menghindar (dash) agar dapat diuji tanpa ambiguitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintaks bahasa pemrograman C#, arsitektur komponen Unity, atau pembuatan shader grafis; implementasi teknis kode dibahas di Buku 19 (Unity: C# dan Game Development).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan Subbab 1.A mengenai aturan formal serta menjadi prasyarat penulisan GDD ringkas dan dokumentasi desain pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis spesifikasi naratif kabur seperti buat lompatan terasa enak tanpa menyertakan parameter numerik atau pembanding gerak yang dapat diuji.</p>
  </details>
  <details>
  <summary><h3>C. Desain Berpusat pada Pemain (Playcentric Design)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan proses iteratif yang menempatkan pengalaman pemain sebagai tolok ukur keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip perancangan iteratif berbasis uji main dini untuk mencegah pembangunan fitur yang tidak selaras dengan pengalaman pemain.</p>
  <h4>Poin bahasan</h4><p>Siklus ideasi, prototipe, uji main, evaluasi, dan revisi; perbedaan asumsi desainer dengan perilaku pemain nyata; teknik menetapkan tujuan pengalaman (player experience goals) sejak awal proyek; efisiensi biaya revisi pada fase praproduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan playcentric menempatkan pengalaman pemain sebagai pusat evaluasi desain; tujuan pengalaman adalah rumusan emosi atau sensasi target yang ingin dicapai pemain (Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur siklus iterasi 4 langkah: (1) tetapkan 1 sampai 3 tujuan pengalaman yang terukur, (2) bangun prototipe terendah biayanya dalam waktu kurang dari 48 jam, (3) amati 3 sampai 5 pemain tanpa memberi petunjuk lisan, (4) catat kesenjangan antara respons target dan perilaku nyata lalu ubah satu variabel mekanika.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim merancang gim teka-teki bertema kuliner Nusantara dengan target perasaan cerdik dan tenang. Uji main awal terhadap 4 peserta menunjukkan 3 peserta kebingungan membaca ikon resep dalam 30 detik pertama. Tim menyederhanakan penanda warna bahan sebelum menggambar ilustrasi akhir. Latihan: rumuskan 2 tujuan pengalaman dan 1 uji prototipe kertas untuk gim kartu strategi sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode penelitian usability UX formal untuk aplikasi bisnis maupun perhitungan metrik SUS; metode evaluasi antarmuka web dan aplikasi umum dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pola pikir iteratif untuk pengujian playtesting terstruktur di Bab 16 dan penyeimbangan ulang pascarilis di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menunda pengujian kepada pemain nyata hingga aset visual selesai dikerjakan sehingga biaya perbaikan mekanika inti menjadi sangat mahal.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi Genre dan Ekspektasi Pemain</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana kategori genre membentuk kontrak ekspektasi mekanis bagi pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara genre permainan, loop inti yang diharapkan pasar, dan risiko pencampuran genre yang tidak koheren.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan genre berbasis pola tantangan utama seperti aksi, strategi, teka-teki, simulasi, dan bermain peran; konsep kontrak genre dengan pemain; peluang hibridisasi mekanika pada pasar gim indie dan seluler; risiko kompleksitas kognitif berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Genre gim adalah konvensi ekspektasi terhadap jenis tantangan, kendali, dan ritme keputusan, bukan sekadar tema visual (Schell, 2019; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi keselarasan genre: (1) identifikasi tantangan dominan dalam 60 detik pertama, (2) cocokkan kecepatan reaksi dan beban memori kerja dengan ekspektasi platform, (3) uji apakah mekanika hibrida memperkuat tantangan inti atau justru saling menghambat, (4) tetapkan fitur inti wajib (core pillar).</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan genre roguelike dengan manajemen pertanian berhasil bila siklus panen berlangsung singkat selama 2 sampai 3 menit per ekspedisi, sehingga tempo aksi tetap terjaga. Sebaliknya, menambahkan teka-teki geser panjang di tengah pertarungan waktu nyata merusak momentum. Latihan: pilih dua genre berbeda dan rancang 1 titik temu mekanika beserta 1 potensi benturan temponya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi toko aplikasi atau strategi pemasaran berbayar ASO secara mendalam; aspek distribusi dan pasar dibahas seperlunya pada konteks studi kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemilihan kerangka tantangan dan pengalaman estetika pada Bab 2 serta penentuan target retensi platform seluler di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan fitur dari genre populer lain semata demi variasi tanpa menguji apakah fitur tersebut merusak fokus pengalaman inti.</p>
  </details>
  <details>
  <summary><h3>E. Peta Keterkaitan Buku dan Batas Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca memahami urutan belajar dari teori MDA menuju balance, ekonomi, dan studi kasus Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur progres buku dari kerangka konsep hingga verifikasi keseimbangan serta membedakan materi yang berada di luar cakupan buku ini.</p>
  <h4>Poin bahasan</h4><p>Peta 18 bab buku menjadi 4 blok logis yaitu fondasi dan MDA, loop dan progresi, keseimbangan dan ekonomi, serta evaluasi dan produksi; batas tegas terhadap pemrograman mesin gim, psikologi umum, dan desain antarmuka aplikasi non-gim; cara memanfaatkan latihan numerik dan kasus lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok konseptual (Bab 1 sampai 5) membangun bahasa analisis; blok dinamika dan progresi (Bab 6 sampai 10) merancang aliran bermain; blok keseimbangan dan ekonomi (Bab 11 sampai 14) mengendalikan parameter; blok pengujian dan praktik (Bab 15 sampai 18) memvalidasi rancangan (Crawford, 1984; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur belajar mandiri: pelajari setiap bab berurutan, kerjakan perhitungan pada contoh numerik memakai lembar lajur sederhana, terapkan pada satu proyek gim prototipe berukuran kecil, lalu lakukan revisi setiap akhir blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang sedang merancang gim aksi seluler dapat memulai dari Bab 1 sampai 3 untuk memetakan MDA, menyusun loop 30 detik di Bab 4, menghitung kurva XP di Bab 7, dan menguji laju drop item di Bab 11 sebelum menulis satu baris kode di Unity (Buku 19). Latihan: buat peta rencana belajar 6 pekan sesuai proyek gim pribadi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengodean skrip C# di Unity (Buku 19), pembuatan model 3D maupun rendering PBR (Buku 01 dan 02), atau teori psikologi kognitif umum untuk aplikasi produktivitas (Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar dan mengarahkan pembaca langsung menuju pembahasan formal kerangka Mechanics, Dynamics, dan Aesthetics di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke penyeimbangan angka ekonomi tanpa terlebih dahulu merumuskan pengalaman estetika dan loop inti yang ingin didukung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kerangka MDA (Mechanics, Dynamics, Aesthetics)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model analisis klasik MDA yang menghubungkan aturan buatan desainer dengan perilaku sistem saat dijalankan serta pengalaman emosional yang dirasakan pemain.</p>
  <details>
  <summary><h3>A. Mekanika sebagai Aturan, Data, dan Algoritma</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan lapisan Mechanics sebagai komponen paling dasar yang dikendalikan langsung oleh desainer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci elemen mekanika berupa objek data, aksi sah, batasan sumber daya, dan transisi keadaan sistem permainan.</p>
  <h4>Poin bahasan</h4><p>Representasi data permainan seperti nyawa, stamina, skor, dan inventaris; aksi pemain dan aturan interaksi antar-objek; perbedaan mekanika inti (core mechanics) dan mekanika pendukung; hubungan mekanika dengan ruang kemungkinan (possibility space).</p>
  <h4>Definisi &amp; notasi</h4><p>Mechanics adalah komponen khusus permainan pada tingkat representasi data dan algoritma yang menentukan aksi sah serta efek langsungnya di dalam sistem (Hunicke et al., 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur spesifikasi mekanika: (1) definisikan variabel status dan rentang nilainya, (2) tetapkan pemicu aksi (input atau kejadian), (3) tuliskan perubahan status yang dihasilkan, (4) cantumkan biaya dan syarat aktivasi, (5) identifikasi batas kegagalan atau kondisi tepi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mekanika tembak dengan amunisi terbatas memiliki variabel peluru saat ini (0 sampai 12), kapasitas magazin (12), waktu isi ulang (1,5 detik), dan aturan setiap tembakan mengurangi 1 peluru serta memicu jeda 0,5 detik. Latihan: rinci 1 mekanika kerajinan (crafting) menggunakan format lima langkah di atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur kelas berorientasi objek atau optimasi memori untuk menyimpan variabel tersebut dalam kode mesin gim (dibahas di Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk analisis Dynamics di Subbab 2.B dan pemodelan sistem ekonomi dengan sumber daya di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis deskripsi mekanika yang mencampurkan akibat emosional seperti tombol ini membuat pemain panik tanpa menyebut aturan pengurang waktu atau sumber daya yang memicunya.</p>
  </details>
  <details>
  <summary><h3>B. Dinamika sebagai Perilaku Sistem saat Dijalankan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana interaksi antar-mekanika melahirkan perilaku tak terduga selama sesi bermain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis munculnya perilaku sistemik (emergent dynamics) dari kombinasi aturan sederhana dan keputusan berulang pemain.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat statis mekanika dengan perilaku dinamis selama waktu nyata; fenomena strategi dominan dan eksploitasi aturan; interaksi umpan balik positif dan negatif yang memicu situasi ekstrem; pentingnya pemetaan dinamika untuk mendeteksi kebuntuan desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamics adalah perilaku waktu nyata (run-time behavior) dari mekanika yang bekerja atas masukan pemain dan keluaran sistem satu sama lain dari waktu ke waktu (Hunicke et al., 2004; Adams dan Dormans, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis dinamika: (1) petakan pasangan mekanika yang berbagi variabel sama, (2) simulasikan skenario perilaku ekstrem pemain (sangat agresif, sangat pasif, atau penimbun sumber daya), (3) identifikasi umpan balik yang memperkuat atau menekan perilaku tersebut, (4) tandai pola perilaku yang berlawanan dengan pengalaman target.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim arena multipemain, mekanika penyembuhan tinggi ditambah tidak adanya batas regenerasi energi melahirkan dinamika pertandingan seri berkepanjangan (stalling). Solusinya bisa berupa pembatasan jumlah penyembuhan per menit atau peningkatan kerusakan zona arena. Latihan: analisis dinamika apa yang muncul jika mekanika gerak melompat digabungkan dengan gravitasi rendah dan biaya stamina nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi fisika benda tegar tingkat mesin atau algoritma pencarian jalur NPC; pembahasan berfokus pada perilaku sistem aturan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi mekanika dari Subbab 2.A dan menjadi penghubung menuju estetika emosional di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap mekanika akan dimainkan secara terpisah sesuai niat desainer dan mengabaikan kombinasi cerdas pemain yang memecahkan keseimbangan.</p>
  </details>
  <details>
  <summary><h3>C. Estetika Pengalaman dan Delapan Kategori Keseruan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan lapisan Aesthetics sebagai respons emosional yang diinginkan pada diri pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan delapan kategori estetika MDA untuk merumuskan sasaran pengalaman pemain secara tajam dan dapat diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Delapan kategori keseruan MDA yaitu Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, dan Submission; kombinasi estetika dominan dan sekunder pada berbagai genre; mengapa istilah estetika di MDA berbeda dari keindahan visual semata.</p>
  <h4>Definisi &amp; notasi</h4><p>Aesthetics dalam kerangka MDA merujuk pada respons emosional yang diinginkan timbul dalam diri pemain saat berinteraksi dengan sistem permainan (Hunicke et al., 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan estetika: (1) pilih maksimal 2 estetika dominan dan 1 pendukung, (2) definisikan indikator perilaku pemain yang menandakan estetika tersebut tercapai, (3) pastikan setiap mekanika utama melayani minimal satu estetika terpilih, (4) pangkas mekanika yang tidak mendukung target estetika.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim kooperatif memasak menargetkan Fellowship dan Challenge; indikator keberhasilannya adalah komunikasi verbal yang intens dan tawa saat pesanan nyaris hangus. Menambahkan pohon keahlian rumit selama 15 menit di luar dapur justru mengganggu ritme Fellowship. Latihan: petakan 2 estetika dominan dan 1 indikator perilaku untuk dua gim yang sering Anda mainkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori estetika seni rupa murni, komposisi warna, atau teknik pencahayaan grafis 3D; aspek visual dibahas di kelompok Grafika Komputer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen ketiga MDA setelah Subbab 2.A dan 2.B serta menyiapkan analisis dua arah desain di Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan Aesthetics sebatas resolusi tekstur atau keindahan ilustrasi sehingga kehilangan fokus pada emosi interaksi yang dibangun oleh aturan.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Perspektif Desainer versus Pemain</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan arah alur kerja MDA yang berlawanan antara pencipta dan pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur analisis balik dari Aesthetics menuju Mechanics untuk merancang fitur baru maupun mendiagnosis kegagalan pengalaman.</p>
  <h4>Poin bahasan</h4><p>Alur desainer (Mechanics ke Dynamics ke Aesthetics) versus alur pemain (Aesthetics ke Dynamics ke Mechanics); risiko desain berbasis daftar fitur tanpa tujuan rasa; teknik rekayasa balik (reverse engineering) gim pesaing dari pengalaman menuju aturan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lensa dua arah MDA menyatakan desainer merancang dari aturan ke rasa, sedangkan pemain menilai gim dari rasa yang dirasakan kembali ke aturan yang menyebabkannya (Hunicke et al., 2004; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain mundur (A to M): (1) tulis target emosi pemain dalam satu kalimat tajam, (2) sebutkan perilaku atau dinamika yang secara alami melahirkan emosi itu, (3) rancang mekanika paling sederhana yang konsisten menghasilkan dinamika tersebut, (4) uji lewat prototipe untuk membuktikan arah M ke D ke A benar-benar tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila targetnya rasa tegang menjelang kehabisan waktu (Challenge), dinamika yang dibutuhkan adalah keputusan cepat dengan ruang salah sempit. Mekanika sederhananya adalah penghitung mundur 45 detik dan penalti waktu 3 detik untuk tiap jawaban keliru. Latihan: lakukan analisis mundur untuk target emosi Discovery pada gim eksplorasi ruang bawah tanah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas wawancara riset pasar komersial atau survei demografis konsumen; fokus tetap pada struktur sistem dan respons bermain.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja analitis bagi penyusunan loop inti di Bab 4 dan penentuan parameter kesulitan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memulai proyek dengan mengumpulkan puluhan mekanika keren sebelum menetapkan pengalaman emosional utama yang hendak dirasakan pemain.</p>
  </details>
  <details>
  <summary><h3>E. Kritik dan Perluasan Kerangka MDA Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji keterbatasan MDA dalam menangani gim naratif, sandbox, dan gim seluler modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan MDA dengan kerangka pendamping seperti lensa desain dan sistem formal untuk menutupi celah analisis pengalaman.</p>
  <h4>Poin bahasan</h4><p>Kritik bahwa MDA kurang menekankan lapisan antarmuka, umpan balik audiovisual, dan konteks sosial-ekonomi luar gim; pengayaan melalui perspektif sistem formal dan fiksi (Juul, 2005); penerapan model MDA pada gim naratif interaktif serta gim kasual Indonesia.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengayaan MDA berarti memadukan pemetaan aturan-dinamika-emosi dengan pemeriksaan lapisan representasi, rasa kendali (game feel), dan aturan meta-ekonomi (Juul, 2005; Swink, 2009; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit kerangka gabungan: (1) lakukan pemetaan dasar M-D-A, (2) periksa apakah hambatan berasal dari keterbacaan antarmuka atau rasa kendali alih-alih aturan, (3) pisahkan mana emosi dari sistem aturan dan mana emosi dari narasi atau komunitas luar gim.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim petualangan lokal bertema horor, pemain merasa takut bukan hanya karena mekanika senter kehabisan baterai (Dynamics kekurangan sumber daya), melainkan juga karena tata suara ruang sempit dan tempo kamera. Memperpanjang durasi baterai justru menurunkan ketegangan tanpa memperbaiki masalah pencahayaan. Latihan: beri 1 contoh kasus di mana MDA murni kurang memadai dan tentukan lapisan pelengkapnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pencampuran audio spasial di mesin gim maupun arsitektur UI berbasis komponen (dibahas di Buku 16 dan Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjembatani kerangka MDA dengan pembahasan Game Feel di Bab 10 dan analisis keterlibatan pemain di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MDA sebagai satu-satunya dogma kaku sehingga gagal mengenali peran besar presentasi audiovisual, keterbacaan UI, dan komunitas pemain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Mekanika Inti dan Dinamika Sistemik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah anatomi mekanika inti sebagai kata kerja utama permainan, bagaimana aturan dasar dirangkai menjadi sistem saling terhubung, serta cara menjaga kejelasan interaksi.</p>
  <details>
  <summary><h3>A. Kata Kerja Permainan (Game Verbs) dan Konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aksi dasar pemain sebagai kata kerja aktif yang jelas dan serbaguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring daftar aksi pemain menjadi sekumpulan kata kerja inti yang dapat digunakan ulang pada berbagai situasi tantangan.</p>
  <h4>Poin bahasan</h4><p>Konsep game verbs seperti melompat, menembak, menggeser, menukar, dan menangkis; prinsip kedalaman dari sedikit kata kerja (elegance); risiko kelebihan tombol dan beban belajar awal; contoh konsistensi kata kerja pada gim platformer dan teka-teki seluler.</p>
  <h4>Definisi &amp; notasi</h4><p>Kata kerja permainan (game verb) adalah aksi atomik yang dapat dilakukan pemain secara berulang untuk mengubah keadaan dunia permainan (Rogers, 2014; Koster, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kata kerja: (1) daftarkan seluruh aksi aktif pemain, (2) hitung berapa banyak konteks tantangan berbeda yang dapat diselesaikan tiap aksi, (3) gabungkan atau hapus aksi yang hanya terpakai satu kali, (4) pastikan tiap kata kerja memiliki umpan balik gerak dan suara yang khas.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim teka-teki yang hanya memakai satu kata kerja menggeser ubin namun menggabungkannya dengan ubin es, pintu berpintu, dan magnet menciptakan 30 level berbeda tanpa menambah satu pun tombol baru. Latihan: rancang 3 kata kerja inti untuk gim aksi seluler dua tombol dan tunjukkan 2 kombinasi kreatifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan input perangkat keras atau penanganan peristiwa sentuh di Unity (dibahas di Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi operasional bagi perancangan variasi mekanika pada subbab selanjutnya dan irama loop inti di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 8 sampai 10 aksi berbeda pada babak pertama sehingga pemain kelelahan menghafal kendali sebelum sempat merasakan keseruan inti.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Keputusan dan Pilihan Bermakna</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat agar pilihan pemain terasa penting dan tidak bersifat palsu atau sepele.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kualitas keputusan pemain berdasarkan visibilitas konsekuensi, keseimbangan opsi, dan tingkat ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Anatomi keputusan bermakna menurut Salen dan Zimmerman; perbedaan pilihan semu, pilihan jelas (no-brainer), dan dilema strategis; konsep trade-off antar-sumber daya; peran informasi parsial dalam menciptakan ketegangan taktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan bermakna (meaningful play) muncul ketika hubungan antara aksi pemain dan hasil sistem dapat dipahami dengan jelas (discernible) serta berdampak jangka pendek maupun panjang (integrated) (Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji mutu pilihan 3 syarat: (1) apakah setiap opsi memiliki keunggulan sekaligus pengorbanan nyata? (2) apakah pemain memiliki informasi cukup untuk menalar konsekuensinya sebelum memilih? (3) apakah pilihan tersebut mengubah keadaan permainan pada giliran atau menit berikutnya?</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih antara pedang dengan kerusakan 40 tanpa efek tambahan atau pedang kerusakan 30 dengan kecepatan serang 1,4 kali lebih tinggi menghasilkan DPS 40 versus 42 dengan perbedaan mobilitas nyata. Sebaliknya, pedang 40 versus pedang 25 tanpa keunggulan lain adalah pilihan sepele yang merusak makna. Latihan: ubah 1 pilihan sepele di gim favorit menjadi dilema bermakna.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori permainan matematika murni atau keseimbangan Nash tingkat lanjut; konsep trade-off matematis dibahas terapan di Bab 11 dan 12.</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsep konflik bermakna dari Bab 1.A dan mendukung analisis risiko-imbalan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan percabangan dialog atau pilihan peningkatan status yang pada akhirnya memberikan hasil statistik identik tanpa konsekuensi permainan.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik Positif dan Umpan Balik Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme pengendali stabilitas yang memperlebar atau mempersempit jarak kemampuan antar-pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang putaran umpan balik positif (snowball) dan negatif (rubber-banding) secara proporsional sesuai jenis pertandingan.</p>
  <h4>Poin bahasan</h4><p>Definisi sistem umpan balik positif yang mempercepat kemenangan pihak unggul; sistem umpan balik negatif untuk menjaga ketegangan hingga akhir; contoh penyeimbangan posisi balapan dan bonus beruntun; bahaya mengabaikan usaha pemain terampil akibat bantuan berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik positif memperkuat perubahan yang sudah terjadi (menguntungkan pemimpin), sedangkan umpan balik negatif menekan penyimpangan untuk menstabilkan persaingan (Adams dan Dormans, 2012; Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian umpan balik: (1) identifikasi sumber daya yang tumbuh bila pemain unggul, (2) tentukan batas wajar lama pertandingan atau dominasi, (3) sisipkan penahan alami seperti biaya pemeliharaan tinggi atau batas atas kapasitas, (4) uji apakah pemain yang tertinggal tetap memiliki jalur bangkit tanpa terasa tidak adil bagi pemimpin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim balap arkade, pemain di posisi terakhir menerima penguat kecepatan 10% lebih sering (umpan balik negatif) agar jarak rombongan tetap rapat. Namun jika bonus dibuat terlalu besar hingga pemain terdepan selalu kalah di tikungan akhir, rasa keadilan kompetisi runtuh. Latihan: tentukan satu contoh umpan balik positif dan satu penahannya untuk gim strategi waktu nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori sistem kendali elektro atau diagram blok Laplace; pembahasan terbatas pada sistem aturan permainan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan analisis dinamika di Bab 2.B dan menjadi fondasi penyeimbangan ekonomi serta kurva kesulitan di Bab 11 sampai 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan umpan balik positif berjalan tanpa batas hingga pemenang sebenarnya sudah pasti pada 20% awal durasi pertandingan.</p>
  </details>
  <details>
  <summary><h3>D. Mekanika Risiko-Imbalan Dasar dan Ketegangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menempatkan opsi berisiko tinggi agar memicu kegembiraan dan keputusan berani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan mekanisme push-your-luck dan pengorbanan aman-versus-berisiko menggunakan nilai harapan dasar.</p>
  <h4>Poin bahasan</h4><p>Pola dasar risiko tinggi untuk imbalan tinggi; perbedaan antara risiko keterampilan (skill risk) dan risiko peluang (chance risk); pemanfaatan nilai harapan sederhana untuk menakar daya tarik opsi berbahaya; keterbacaan bahaya sebelum pemain bertindak.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan (expected value / EV) adalah rata-rata tertimbang seluruh kemungkinan hasil dikalikan probabilitas terjadinya masing-masing hasil (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus dasar: EV = jumlah dari (p_i dikali x_i). Prosedur perancangan: (1) tetapkan imbalan jalur aman, (2) rancang jalur berisiko dengan peluang berhasil p dan penalti gagal, (3) hitung EV kedua jalur agar jalur berisiko sedikit lebih menguntungkan atau menawarkan hasil yang unik, (4) berikan penanda visual jelas agar pemain merasa keputusan ada di tangannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur aman memberi pasti 40 koin (EV = 40). Jalur berisiko memiliki peluang 60% memperoleh 90 koin dan 40% kehilangan 20 koin; nilai harapannya adalah (0,60 × 90) + (0,40 × -20) = 54 - 8 = 46 koin. Perbedaan 6 koin memancing pemain mengambil risiko terukur. Latihan: hitung ulang EV jika peluang berhasil jalur berisiko turun menjadi 50%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas probabilitas gacha tingkat lanjut atau regulasi kotak rampasan; pembahasan probabilitas drop item dan keacakan dikhususkan pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar kuantitatif risiko-imbalan bagi keseimbangan pertarungan di Bab 12 dan desain level berisiko di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan besarnya penalti kegagalan sehingga pemain merasa dihukum secara acak tanpa mampu menilai risiko sejak awal.</p>
  </details>
  <details>
  <summary><h3>E. Emergence, Sinergi, dan Eksploitasi Aturan</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana aturan sederhana saling berinteraksi melahirkan kombinasi taktis tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan emergence yang memperkaya strategi dari eksploitasi (exploit) yang merusak keseimbangan dan tujuan desain.</p>
  <h4>Poin bahasan</h4><p>Perbedaan permainan progresif (skrip berurutan) dengan permainan emergen (sistemik); contoh sinergi elemen api, air, dan angin dalam lingkungan interaktif; garis batas antara taktik cerdas pemain dan kerusakan aturan; prosedur menangani eksploitasi melalui perbaikan aturan.</p>
  <h4>Definisi &amp; notasi</h4><p>Emergence terjadi ketika sejumlah kecil aturan dasar saling berinteraksi menghasilkan jumlah variasi situasi yang jauh lebih besar dibanding daftar aturan tunggalnya (Juul, 2005; Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit sinergi: (1) buat matriks silang mekanika baris terhadap kolom, (2) tandai setiap sel yang memiliki interaksi bermakna, (3) cari kombinasi dengan daya rusak atau pendapatan jauh di atas rata-rata, (4) perbaiki aturan yang memicu ketimpangan ekstrem tanpa menghapus kreativitas pemain.</p>
  <h4>Contoh &amp; latihan</h4><p>Mekanika panah api yang menyulut rumput kering sekaligus menciptakan arus udara panas untuk melayang adalah contoh sinergi positif yang memperkaya pilihan pemain. Sebaliknya, celah menumpuk ramuan percepatan tanpa batas waktu hingga musuh tak dapat menyentuh pemain adalah eksploitasi yang wajib dibatasi durasi atau lapisannya. Latihan: buat matriks interaksi 3×3 untuk elemen air, listrik, dan tanah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bug memori, celah keamanan jaringan, atau peretasan biner klien; topik tersebut berada di ranah rekayasa perangkat lunak dan keamanan siber.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri pembahasan sistem mekanika dasar sebelum masuk ke perancangan ritme waktu melalui Game Loop di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambal eksploitasi dengan larangan keras yang terasa sewenang-wenang alih-alih merapikan interaksi aturan di sumbernya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Game Loop Inti, Sekunder, dan Meta</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur siklus bermain berulang mulai dari interaksi hitungan detik hingga tujuan jangka panjang mingguan yang menjaga motivasi kembali bermain.</p>
  <details>
  <summary><h3>A. Mikro-Loop (Core Loop) 30 Detik</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan aksi-tujuan-umpan balik terkecil yang harus terasa menyenangkan sejak menit pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun diagram inti 30 detik yang menjelaskan siklus berulang aksi pemain, tantangan instan, dan imbalan langsung.</p>
  <h4>Poin bahasan</h4><p>Anatomi mikro-loop terdiri atas pemicu tujuan, aksi inti, resolusi umpan balik, dan imbalan mikro; aturan keasyikan 30 detik pertama pada gim aksi dan seluler; cara menguji kualitas mikro-loop sebelum menambah sistem progresi atau ekonomi.</p>
  <h4>Definisi &amp; notasi</h4><p>Core loop adalah siklus aktivitas paling sering diulang yang menjadi inti keseruan langsung permainan, umumnya berlangsung antara beberapa detik hingga beberapa menit (Rogers, 2014; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi mikro-loop: (1) tuliskan 3 sampai 4 simpul aksi-tantangan-hasil secara melingkar, (2) ukur durasi satu putaran penuh, (3) pastikan tiap putaran memberi umpan balik audiovisual yang tegas, (4) uji apakah mengulangi siklus ini 10 kali berturut-turut tanpa narasi tambahan tetap terasa memuaskan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim aksi panahan seluler, mikro-loop berlangsung sekitar 12 detik: melihat target bergerak, menarik busur sambil memperhitungkan jarak, melepaskan panah untuk terkena sasaran, lalu menerima koin dan skor beruntun. Latihan: petakan mikro-loop berdurasi di bawah 30 detik untuk gim bertahan hidup atau teka-teki mencocokkan ubin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode siklus Update atau FixedUpdate pada mesin gim; arsitektur pemrograman loop berada di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung penggerak bagi loop sekunder di Subbab 4.B dan sasaran evaluasi ketertarikan awal pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menutupi mikro-loop yang membosankan dengan menempelkan sistem hadiah harian dan banyak animasi warna-warni.</p>
  </details>
  <details>
  <summary><h3>B. Loop Sekunder dan Perencanaan Sesi 15 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aktivitas cepat berulang dengan keputusan taktis dalam skala satu sesi bermain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang loop sekunder yang memanfaatkan hasil mikro-loop untuk membuka pilihan peningkatan atau tantangan baru dalam satu sesi.</p>
  <h4>Poin bahasan</h4><p>Peran loop sekunder seperti menyusun perlengkapan, mengelola inventaris, atau memilih rute peta; kecocokan durasi sesi terhadap platform seluler, PC, dan konsol; titik istirahat alami (exit points) agar pemain puas menutup sesi.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop sekunder atau meso-loop mengintegrasikan beberapa putaran core loop menjadi satu rangkaian tujuan menengah, lazimnya berlangsung 5 sampai 30 menit (Adams dan Dormans, 2012; Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan loop sekunder: (1) tetapkan keluaran dari mikro-loop yang menjadi bahan baku loop sekunder, (2) berikan minimal dua pilihan penggunaan bahan baku tersebut, (3) sesuaikan durasi satu sesi dengan kebiasaan platform sasaran, (4) sediakan ringkasan capaian di akhir sesi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim aksi kasual seluler mengumpulkan serpihan logam dari setiap gelombang musuh 2 menit (mikro-loop). Setiap 3 gelombang (sekitar 6 menit), pemain masuk ke layar bengkel untuk memilih peningkatan senjata atau perisai (loop sekunder). Latihan: rancang keterhubungan keluaran dan pilihan pada loop sekunder untuk gim kartu roguelike.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem monetisasi toko dalam aplikasi atau iklan berhadiah secara teknis; model bisnis disinggung khusus pada konteks etika dan pasar di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Meneruskan ritme dari mikro-loop di Subbab 4.A dan menyediakan bahan bakar bagi meta-loop jangka panjang di Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Membuat durasi satu sesi wajib terlalu panjang pada gim seluler sehingga pemain terpaksa memutus permainan di tengah progres dan kehilangan kepuasan.</p>
  </details>
  <details>
  <summary><h3>C. Meta-Loop dan Tujuan Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Membangun struktur tujuan harian, mingguan, dan musiman yang memberi makna pada kumpulan sesi bermain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun meta-loop berupa pengembangan markas, pohon keahlian, koleksi, atau liga peringkat yang menjaga retensi sehat.</p>
  <h4>Poin bahasan</h4><p>Jenis meta-loop antara lain pengembangan akun, koleksi ensiklopedia, narasi episodik, dan kompetisi peringkat; keterhubungan hasil loop sekunder menuju kemajuan akun permanen; risiko kelelahan akibat terlalu banyak tugas harian.</p>
  <h4>Definisi &amp; notasi</h4><p>Meta-loop adalah lingkaran progresi terluas yang melampaui satu sesi tunggal dan mengikat motivasi kembali pemain dalam skala hari hingga bulan (Koster, 2013; Deterding et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan meta-loop: (1) tentukan alasan utama pemain ingin kembali esok hari, (2) hubungkan prestasi sesi hari ini dengan tonggak capaian besok, (3) jaga agar tugas harian dapat selesai tanpa memaksa waktu bermain berlebihan, (4) hindari menaruh fitur inti di balik penguncian waktu yang panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim simulasi kedai kopi lokal, pemain melayani pesanan dalam sesi 5 menit (mikro dan sekunder) untuk mengumpulkan reputasi. Reputasi mingguan membuka lokasi cabang kota baru dan resep khas daerah (meta-loop). Latihan: rancang 1 tujuan mingguan dan 1 tujuan jangka panjang yang tetap selaras dengan estetika inti permainan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain arsitektur basis data server untuk menyimpan profil pemain lintas sesi (dibahas di bidang Rekayasa Perangkat Lunak).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan kurva retensi dan metrik keterlibatan pada Bab 14 serta arsitektur progresi di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merancang meta-loop berbasis daftar tugas mekanis yang memicu kewajiban (burnout) alih-alih rasa penasaran dan pencapaian.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Antar-Loop dan Pengendalian Pacing</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan aliran sumber daya dan ritme istirahat antara lapisan mikro, sekunder, dan meta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kemacetan (bottleneck) ketika laju produksi satu loop terlalu cepat atau terlalu lambat dibanding loop di atasnya.</p>
  <h4>Poin bahasan</h4><p>Pola ritme ketegangan dan kelegaan (pacing); keseimbangan antara fase aksi padat dan fase pengambilan keputusan tenang; contoh putusnya keterhubungan loop ketika mata uang sekunder menumpuk tak terpakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisasi loop adalah kesesuaian laju keluaran sumber daya dan waktu penyelesaian antara loop mikro, sekunder, dan meta sehingga tidak terjadi kebuntuan maupun inflasi cepat (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit sinkronisasi: (1) catat rata-rata perolehan sumber daya per menit di mikro-loop, (2) hitung berapa kali putaran dibutuhkan untuk menyelesaikan satu peningkatan di loop sekunder, (3) pastikan jeda antar-peningkatan terasa masuk akal bagi ritme target platform, (4) perbaiki jika sumber daya menumpuk tanpa fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu putaran mikro-loop 1 menit menghasilkan 50 koin dan peningkatan pertama di loop sekunder butuh 150 koin, pemain merasakan kemajuan setelah 3 menit. Namun jika peningkatan kedua melompat menjadi 5.000 koin (100 menit tanpa variasi), ritme patah. Latihan: audit rasio waktu perolehan terhadap biaya peningkatan pada satu gim pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan kurva animasi atau penjadwalan bingkai per detik di tingkat kode (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kuantitatif menuju sistem faucet-sink ekonomi di Bab 11 dan perancangan kurva kesulitan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan biaya peningkatan meta-loop secara tebak-tebakan tanpa mengukurnya sebagai kelipatan waktu penyelesaian mikro-loop.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Arsitektur Loop pada Gim Indie dan Seluler</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur loop tiga lapisan pada dua konteks produksi beranggaran terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta lengkap loop mikro, sekunder, dan meta untuk satu konsep gim indie PC dan satu gim kasual seluler.</p>
  <h4>Poin bahasan</h4><p>Perbandingan durasi sesi, kompleksitas kontrol, dan kedalaman meta antara gim indie PC berbayar sekali beli dan gim seluler gratis dimainkan; studi kasus adaptasi gim berbasis budaya Nusantara untuk pasar lokal maupun global.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta loop lintas platform harus menyesuaikan batas durasi perhatian, konteks gangguan lingkungan, dan harapan kedalaman konten masing-masing platform (Rogers, 2014; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur adaptasi platform: (1) petakan konteks fisik pemain saat bermain (duduk fokus di meja versus menunggu di transportasi), (2) potong atau persingkat fase pasif pada gim seluler, (3) pastikan kedua versi tetap mempertahankan kekuatan mikro-loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim indie PC petualangan dapat memakai sesi 45 menit dengan penyimpanan di titik aman (checkpoint) setiap 8 menit. Versi selulernya sebaiknya membagi tiap misi menjadi potongan 3 sampai 5 menit dengan penyimpanan otomatis setiap ruangan. Latihan: buat perbandingan tabel 3 lapisan loop untuk satu konsep gim indie dan versi adaptasi selulernya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses build dan penerbitan paket APK atau PC pada toko aplikasi (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menutup blok struktur mekanika-loop sebelum memasuki pembahasan arsitektur tujuan dan motivasi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyalin mentah-mentah ritme loop gim konsol berdurasi panjang ke perangkat seluler tanpa menyesuaikan singkatnya durasi sesi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Motivasi Pemain, Flow, dan Kurva Belajar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji prinsip motivasi internal, keseimbangan tantangan terhadap keterampilan agar pemain berada di zona optimal, serta cara mengajarkan mekanika secara bertahap tanpa ceramah panjang.</p>
  <details>
  <summary><h3>A. Motivasi Intrinsik versus Ekstrinsik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dorongan bermain yang lahir dari rasa senang menguasai tantangan dibanding hadiah luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem penghargaan yang memperkuat motivasi intrinsik tanpa menimbulkan efek ketergantungan pada hadiah eksternal.</p>
  <h4>Poin bahasan</h4><p>Konsep motivasi intrinsik (kompetensi, otonomi, keterhubungan) dan ekstrinsik (skor, lencana, mata uang); fenomena efek pembenaran berlebih (overjustification effect); contoh penggunaan lencana pencapaian yang sehat versus manipulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Motivasi intrinsik berasal dari kepuasan langsung atas aktivitas bermain itu sendiri, sedangkan motivasi ekstrinsik dipicu oleh imbalan terpisah seperti poin, peringkat, atau hadiah (Deterding et al., 2011; Koster, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit penghargaan: (1) uji apakah pemain tetap menikmati aktivitas inti jika seluruh angka skor dan hadiah disembunyikan, (2) gunakan hadiah ekstrinsik sebagai umpan balik atas penguasaan keterampilan, bukan paksaan pengulangan mekanis, (3) berikan ruang otonomi pilihan cara menyelesaikan tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memberikan lencana karena pemain menyelesaikan level tanpa terkena serangan memperkuat rasa kompetensi. Sebaliknya, memaksa pemain masuk setiap hari demi mengklaim hadiah login beruntun menumbuhkan motivasi ekstrinsik rapuh yang mudah berubah menjadi kejenuhan. Latihan: klasifikasikan 4 jenis imbalan pada gim favorit Anda ke dalam spektrum intrinsik dan ekstrinsik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas terapi perilaku klinis atau psikologi eksperimental umum yang menjadi wilayah Bidang 12 (Psikologi).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pertimbangan etis bagi perancangan sistem progresi di Bab 7 dan retensi sehat pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hujan hadiah harian dan notifikasi memaksa sebagai pengganti kesenangan belajar dan penguasaan mekanika.</p>
  </details>
  <details>
  <summary><h3>B. Teori Flow: Keseimbangan Tantangan dan Keterampilan</h3></summary>
  <p><strong>Catatan:</strong> Memahami kondisi psikologis optimal saat pemain larut sepenuhnya dalam aktivitas bermain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kurva tantangan sepanjang permainan agar pemain bertahan di koridor Flow tanpa jatuh ke kebosanan atau kecemasan.</p>
  <h4>Poin bahasan</h4><p>Model saluran Flow (Csikszentmihalyi, 1990) beserta sumbu tingkat keterampilan dan tingkat tantangan; gejala kebosanan saat tantangan terlalu rendah dan kecemasan saat tantangan melonjak; pola gelombang naik-turun (sawtooth) agar pemain sempat beristirahat.</p>
  <h4>Definisi &amp; notasi</h4><p>Flow adalah keadaan fokus optimal ketika tantangan yang dihadapi seimbang dengan keterampilan pemain, tujuan terasa jelas, dan umpan balik berlangsung seketika (Csikszentmihalyi, 1990; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan kurva Flow: (1) perkirakan tingkat keterampilan pemain di akhir tiap bab atau level, (2) tingkatkan satu dimensi tantangan secara bertahap (kecepatan, jumlah musuh, atau kombinasi aturan), (3) sisipkan area lebih ringan setelah puncak boss untuk pemulihan emosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim platformer 10 level, level 1 sampai 3 mengenalkan lompatan dan musuh diam. Level 4 menggabungkan pijakan bergerak (naik), level 5 menghadirkan jeda eksplorasi singkat (turun sedikit untuk napas), dan level 6 mulai menuntut waktu lompatan presisi. Latihan: gambar urutan 6 level gim aksi Anda beserta satu alasan mengapa level ke-4 menaikkan tantangan dan level ke-5 memberi jeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian neuropsikologi gelombang otak atau pengukuran fisiologis stres di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teori bagi pengaturan kurva kesulitan kuantitatif di Bab 12 dan ritme desain level di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tingkat kesulitan secara garis lurus tanpa pernah memberi jeda kemenangan kecil untuk merasakan hasil penguasaan baru.</p>
  </details>
  <details>
  <summary><h3>C. Onboarding dan Pengajaran Lewat Bermain (Kishotenketsu)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pengenalan mekanika secara alami tanpa membanjiri pemain dengan kotak teks tutorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip perancangan level pengajaran 4 babak (perkenalkan, kembangkan, putar, simpulkan) agar pemain belajar lewat praktik aman.</p>
  <h4>Poin bahasan</h4><p>Konsep pembelajaran implisit dalam gim (Koster, 2013); teknik ruang aman sebelum risiko nyata; struktur empat tahap pengenalan mekanika baru; perbedaan tutorial pasif berbasis teks dengan tutorial aktif melalui desain lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kishotenketsu dalam desain level adalah struktur empat tahap: pengenalan aman, pengembangan tantangan, pelintiran mekanika tak terduga, dan ujian penutup yang memadukan penguasaan (Rogers, 2014; Koster, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur merancang level pengajaran: (1) letakkan pemain di area tanpa bahaya kematian untuk mencoba kata kerja baru sekali, (2) hadirkan tantangan ringan yang menuntut aksi itu dua kali berurutan, (3) gabungkan mekanika tersebut dengan satu elemen lama untuk kejutan, (4) beri ujian akhir yang menguji ketepatan waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengajarkan mekanika pantulan dinding: tahap 1 berupa lorong vertikal aman tanpa duri; tahap 2 menuntut dua pantulan untuk meraih peti; tahap 3 menambahkan balok yang retak setelah dipantuli; tahap 4 meminta pemain naik cepat menghindari permukaan air naik. Latihan: rancang 4 tahap pengenalan untuk mekanika perisai penangkis serangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain antarmuka tooltip atau aturan tipografi UI yang sudah dibahas dalam Buku 16 dan 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori belajar dari Koster dan terhubung langsung dengan desain keterbacaan ruang level di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membuka permainan dengan 5 layar teks instruksi sebelum pemain sempat menggerakkan karakter atau merasakan kendali utama.</p>
  </details>
  <details>
  <summary><h3>D. Tipologi Pemain dan Keragaman Gaya Bermain</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahwa pemain berbeda mencari jenis kepuasan dan cara berinteraksi yang berbeda pula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanika dan tujuan sekunder agar mampu melayani lebih dari satu gaya bermain tanpa memecah fokus utama.</p>
  <h4>Poin bahasan</h4><p>Pengenalan pola gaya bermain seperti penakluk tantangan, penjelajah dunia, pembuat strategi, dan pencari interaksi sosial; cara menyisipkan tujuan opsional bagi tiap kelompok; peringatan menghindari stereotip sempit terhadap demografi pemain.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipologi pemain adalah lensa perancangan untuk memetakan kecenderungan interaksi dominan pemain, bukan kotak label kaku yang membatasi satu individu (Schell, 2019; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelarasan ragam pemain: (1) pastikan jalur utama (critical path) dapat dinikmati oleh pemain inti sasaran, (2) sisipkan tantangan opsional berimbalan kosmetik untuk penakluk skor tinggi, (3) tambahkan sudut rahasia atau detail cerita lingkungan bagi penjelajah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu level gim petualangan, pemain yang mengejar kecepatan dapat berlari langsung ke gerbang keluar dalam 90 detik, sementara penjelajah dapat mengambil jalan samping untuk menemukan 3 artefak tersembunyi dan catatan kisah kota kuno. Latihan: sebutkan 1 fitur opsional untuk penakluk dan 1 untuk penjelajah pada gim teka-teki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas segmentasi kampanye periklanan berbayar atau riset perilaku konsumen komersial.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan bagi desain konten multipemain di Bab 15 dan penyusunan kuesioner playtesting di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memuaskan semua tipe pemain secara merata pada jalur wajib sehingga kehilangan identitas kuat bagi audiens utama.</p>
  </details>
  <details>
  <summary><h3>E. Psikologi Kebosanan, Frustrasi, dan Titik Berhenti</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis alasan emosional yang membuat pemain meninggalkan gim lebih awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan frustrasi produktif yang mendorong percobaan ulang dari frustrasi merusak yang memicu penghapusan aplikasi.</p>
  <h4>Poin bahasan</h4><p>Penyebab umum kebosanan seperti pengulangan tanpa variasi dan ketiadaan pilihan; penyebab frustrasi merusak seperti kendali tak responsif, aturan tak konsisten, dan hukuman terlalu jauh (checkpoint buruk); waktu pemulihan setelah gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Frustrasi produktif terjadi saat pemain memahami kesalahan dirinya sendiri dan merasa mampu memperbaiki pada percobaan berikutnya; frustrasi merusak terjadi saat pemain menyalahkan sistem karena aturan terasa acak atau tidak adil (Norman, 2013; Swink, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kegagalan: (1) ukur waktu tunggu dari karakter kalah hingga pemain kembali mengendalikan aksi, (2) periksa apakah penyebab kekalahan terlihat jelas di layar, (3) pastikan jarak titik aman (checkpoint) sebanding dengan panjang tantangan sulit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pemain kalah menghadapi bos berdurasi 3 menit lalu dipaksa mengulang adegan pembuka 45 detik dan berjalan 2 menit melewati koridor kosong, frustrasi merusak melonjak. Meletakkan titik aman tepat di depan pintu bos memangkas waktu ulang menjadi 3 detik. Latihan: identifikasi 1 titik frustrasi pada gim yang pernah Anda hentikan dan tentukan solusi desainnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi waktu muat aset secara teknis di mesin gim (Buku 19) maupun pengujian aksesibilitas WCAG (Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip Flow di Bab 5.B dengan analisis retensi awal dan evaluasi playtesting pada Bab 14 serta 16.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tingkat kesulitan tinggi selalu berarti desain bagus padahal pemain sering berhenti akibat penalti waktu dan ketidakjelasan visual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tujuan, Tantangan, dan Struktur Konflik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merumuskan tujuan permainan yang memotivasi, menyusun variasi konflik antar-entitas, serta menjaga keterbacaan kondisi menang dan kalah.</p>
  <details>
  <summary><h3>A. Hierarki Tujuan Jangka Pendek, Menengah, dan Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rantai tujuan bertingkat agar pemain selalu tahu apa yang harus dicapai saat ini dan sesudahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan tujuan mikro (detik), tujuan level atau misi (menit), dan tujuan akhir permainan (jam) dalam satu narasi progres.</p>
  <h4>Poin bahasan</h4><p>Karakteristik tujuan yang baik yaitu konkret, tercapai, dan bermakna; penggunaan sub-tujuan sebagai penuntun alami agar pemain tidak tersesat; perbedaan tujuan eksplisit dari gim dan tujuan mandiri ciptaan pemain (player-driven goals).</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki tujuan adalah struktur bersarang di mana pencapaian sasaran jangka pendek menyumbang langsung pada kemajuan sasaran menengah dan akhir (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan hierarki: (1) tetapkan tujuan akhir permainan dalam 1 kalimat, (2) pecah menjadi 3 sampai 5 tujuan bab atau tonggak utama, (3) pastikan setiap menit bermain selalu memiliki 1 tujuan langsung yang terlihat di layar atau lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tujuan akhir gim petualangan adalah memulihkan menara mercusuar pulau (8 jam). Tujuan menengahnya adalah mengumpulkan 4 lensa kristal dari 4 wilayah (masing-masing 90 menit). Tujuan pendeknya adalah menyalakan obor gerbang kuil di depan pemain (2 menit). Latihan: rinci hierarki tujuan 3 tingkat untuk konsep gim strategi atau simulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek tim atau penyusunan OKR organisasi studio gim.</p>
  <h4>Keterkaitan</h4><p>Melengkapi struktur waktu Game Loop di Bab 4 dan menjadi panduan arah ruang saat merancang level di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya memberikan tujuan akhir yang terlalu jauh tanpa tonggak penuntun jangka pendek sehingga pemain bingung menentukan langkah pertama.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Tantangan Fisik, Kognitif, dan Sosial</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan ragam keterampilan yang diuji permainan agar variasi pengalaman terasa kaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan tantangan waktu reaksi, penalaran logika, pengelolaan sumber daya, dan interaksi sosial sesuai karakter gim.</p>
  <h4>Poin bahasan</h4><p>Tantangan fisik-motorik seperti ketepatan waktu dan bidikan; tantangan kognitif seperti pengenalan pola, teka-teki ruang, dan optimasi sumber daya; tantangan sosial seperti negosiasi, gertakan, dan koordinasi tim; beban kelelahan tiap jenis tantangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tantangan permainan adalah hambatan yang menuntut keterampilan nyata pemain untuk diselesaikan agar dapat mencapai tujuan (Adams dan Dormans, 2012; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keseimbangan tantangan: (1) tentukan 1 jenis tantangan dominan yang paling sesuai dengan genre, (2) sisipkan 1 tantangan pendukung untuk menyegarkan ritme, (3) pastikan transisi antar-tantangan tidak mengacaukan ekspektasi tombol dan aturan dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim strategi giliran mengutamakan tantangan kognitif berupa optimasi langkah dalam 10 giliran. Menambahkan adegan menekan tombol cepat secara tiba-tiba (tantangan motorik) berpotensi membuat kecewa pemain yang memilih gim ini untuk berpikir santai. Latihan: evaluasi kecocokan tantangan pendukung pada gim simulasi kota.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian waktu reaksi manusia di laboratorium atau desain ergonomis kontroler fisik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan klasifikasi keterampilan dengan kurva Flow Bab 5.B dan penentuan kurva kesulitan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampur tantangan berlawanan secara mendadak seperti ujian ketepatan milidetik di tengah gim teka-teki santai.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Konflik: Lawan, Lingkungan, dan Dilema</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sumber perlawanan yang membuat pencapaian tujuan terasa berharga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang konflik yang dapat berasal dari musuh aktif, rintangan lingkungan, batas waktu, atau pilihan moral dan sumber daya.</p>
  <h4>Poin bahasan</h4><p>Tiga bentuk klasik konflik menurut Fullerton yaitu rintangan (obstacles), lawan (opponents), dan dilema (dilemmas); penggunaan tekanan waktu sebagai pengali intensitas; keseimbangan agar konflik terasa menantang namun adil.</p>
  <h4>Definisi &amp; notasi</h4><p>Konflik muncul ketika prosedur dan aturan permainan mencegah pemain mencapai tujuannya secara langsung dan instan (Fullerton, 2018; Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan sumber konflik: (1) identifikasi apa yang menghalangi tujuan utama, (2) pilih kombinasi rintangan lingkungan, lawan aktif, atau dilema prioritas, (3) pastikan setiap bentuk konflik memiliki strategi penyelesaian atau cara menghindar yang dapat dipelajari pemain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim kurir sepeda kota, konfliknya mencakup rintangan lalu lintas padat, dilema memilih jalan pintas berbahaya atau jalan jauh aman, serta tekanan waktu sebelum makanan dingin. Tidak perlu ada monster untuk melahirkan ketegangan tinggi. Latihan: ubah satu misi sederhana dari konflik lawan menjadi konflik dilema sumber daya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penulisan naskah drama panjang atau pembangunan karakter fiksi sastra secara luas (kaitan naratif dibahas ringkas pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Memperkaya fondasi konflik bermakna di Bab 1.A dan mendukung perancangan skenario pertarungan atau rintangan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira konflik selalu harus berupa pertempuran bersenjata padahal dilema prioritas dan batas sumber daya sering jauh lebih menggigit.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Menang, Kalah, dan Kegagalan Parsial</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas akhir permainan yang tegas sekaligus merancang tingkat keberhasilan bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kondisi menang, kondisi kalah, dan gradasi hasil parsial (seperti sistem bintang atau peringkat) untuk mendorong ulangan main.</p>
  <h4>Poin bahasan</h4><p>Kondisi menang tunggal versus menang bercabang; kondisi kalah definitif dan kegagalan lembut (soft fail); sistem peringkat 1 sampai 3 bintang untuk memperpanjang nilai ulang (replayability) tanpa mengunci pemain pemula.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi menang-kalah (win/loss state) adalah aturan eksplisit yang mengakhiri suatu putaran permainan dan memberi penilaian atas kinerja pemain (Juul, 2005; Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan akhir putaran: (1) pastikan kriteria menang dan kalah bisa diuji secara objektif oleh sistem, (2) beri jalur penyelesaian dasar yang ramah pemula, (3) tambahkan target peringkat opsional untuk pemain mahir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim menara pertahanan, pemain menang dengan mempertahankan gerbang dari 10 gelombang musuh (1 bintang jika HP gerbang tersisa 1 sampai 39%, 2 bintang untuk 40 sampai 79%, 3 bintang untuk 80 sampai 100%). Pemain tetap dapat lanjut ke peta berikutnya meski hanya meraih 1 bintang. Latihan: rancang kriteria 3 tingkat keberhasilan untuk misi menyelamatkan warga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem papan peringkat daring atau pencegahan kecurangan skor pada server (dibahas di luar cakupan desain aturan dasar).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pengendalian frustrasi di Bab 5.E dan analisis kurva retensi pemain pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat syarat menang-kalah yang tersembunyi atau menuntut perolehan nilai sempurna hanya untuk membuka konten dasar.</p>
  </details>
  <details>
  <summary><h3>E. Agensi Pemain dan Ilusi vs Kendali Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara pengarahan desainer dan kebebasan pemain menentukan takdirnya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi apakah pemain benar-benar memiliki agensi bermakna dalam menyelesaikan tantangan dibanding sekadar mengikuti jalur sempit.</p>
  <h4>Poin bahasan</h4><p>Definisi agensi dalam permainan; perbedaan jalur tunggal ketat dengan penyelesaian terbuka; cara menjaga ilusi kebebasan secara etis pada gim naratif terbatas anggaran; dampak hilangnya agensi terhadap rasa kepemilikan kemenangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Agensi adalah perasaan nyata bahwa keputusan dan tindakan pemain memiliki pengaruh yang bermakna terhadap jalannya dan hasil permainan (Schell, 2019; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji agensi 3 pertanyaan: (1) bisakah dua pemain menyelesaikan level ini dengan pendekatan berbeda? (2) apakah kegagalan pemain benar-benar berasal dari keputusannya sendiri? (3) apakah dunia permainan memberi reaksi terlihat atas strategi yang dipilih pemain?</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebuah markas penjaga, memberikan 3 opsi masuk yaitu lorong ventilasi tersembunyi (diam-diam), gerbang depan (pertarungan), dan penyamaran penjaga menciptakan rasa agensi tinggi meski tujuan akhirnya sama. Latihan: tambahkan 1 jalur penyelesaian alternatif pada sebuah level linear yang Anda rancang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pohon perilaku AI atau penulisan dialog bercabang berbasis skrip mesin gim (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup blok tujuan dan motivasi sebelum beralih ke sistem progresi di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengambil alih kendali pemain secara mendadak saat momen klimaks hanya demi menampilkan adegan sinematik tanpa interaksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sistem Progresi, Kurva XP, dan Pacing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model perkembangan kekuatan dan konten pemain dari awal hingga akhir permainan secara matematis, baik progresi naik tingkat maupun progresi berbasis keterampilan.</p>
  <details>
  <summary><h3>A. Progresi Linear, Kuadratik, dan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rumus pertumbuhan kebutuhan pengalaman (XP) agar ritme kenaikan tingkat terasa pas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung serta membandingkan kebutuhan XP dari level 1 hingga 10 menggunakan model linear, kuadratik, dan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Fungsi matematis XP linear, kuadratik, dan eksponensial; kelebihan kenaikan cepat di level awal untuk memikat pemain; risiko dinding penggilingan (grind wall) pada pertumbuhan eksponensial yang terlalu curam; pemilihan konstanta dasar sesuai target jam bermain.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva XP adalah fungsi matematis XP(L) yang menentukan jumlah poin pengalaman yang diperlukan untuk naik dari level L ke L+1 (Schreiber dan Romero, 2021; Adams dan Dormans, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pembanding: Linear XP(L) = 100 × L; Kuadratik XP(L) = 50 × L kuadrat; Eksponensial XP(L) = 100 × (1,25 pangkat L-1). Hitung kebutuhan tiap level dan jumlah kumulatifnya untuk memeriksa kesesuaian dengan laju perolehan XP per menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada level 1, linear = 100, kuadratik = 50, eksponensial = 100. Pada level 5, linear = 500, kuadratik = 1.250, eksponensial = 244. Pada level 10, linear = 1.000, kuadratik = 5.000, eksponensial = 745. Jumlah XP dari level 1 menuju level 5 adalah 1.000 (linear) dan 1.500 (kuadratik). Jika rata-rata perolehan XP adalah 250 per 10 menit, level 1 menuju 5 pada model linear tercapai dalam 40 menit. Latihan: hitung total XP level 1 menuju 6 untuk kurva linear dan kuadratik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulus lanjutan atau pemodelan regresi data telemetri server; analisis pertumbuhan berbasis tabel sederhana sudah memadai.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sinkronisasi loop di Bab 4.D dan menjadi dasar penyeimbangan angka ekonomi serta kekuatan karakter di Bab 11 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih pertumbuhan eksponensial agresif misalnya rasio 2,0 per level sehingga waktu naik tingkat melonjak tak masuk akal setelah level 8.</p>
  </details>
  <details>
  <summary><h3>B. Progresi Vertikal (Angka) vs Horizontal (Pilihan)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peningkatan kekuatan mentah dari perluasan variasi taktis yang dapat dipilih pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan proporsi tepat antara peningkatan status numerik dan pembukaan opsi alat atau gaya bermain baru.</p>
  <h4>Poin bahasan</h4><p>Progresi vertikal seperti menaikkan serangan dari 20 menjadi 40; progresi horizontal seperti membuka senjata baru dengan daya serang setara namun jangkauan berbeda; bahaya inflasi angka tanpa makna (power creep) jika hanya memakai progresi vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Progresi vertikal meningkatkan efektivitas angka entitas, sedangkan progresi horizontal memperluas ragam alat dan opsi strategis tanpa membuat opsi lama langsung usang (Schreiber dan Romero, 2021; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi progresi: (1) pastikan tiap peningkatan vertikal mengubah jumlah serangan untuk mengalahkan musuh (TTK), bukan sekadar angka besar di layar, (2) rancang tiap bukaan horizontal dengan peran taktis yang unik, (3) jaga agar pilihan awal tetap relevan melalui peningkatan atau sinergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika senjata awal menghasilkan 20 kerusakan dan butuh 5 pukulan pada musuh HP 100, meningkatkan menjadi 22 kerusakan tetap butuh 5 pukulan sehingga terasa percuma. Sebaliknya, membuka busur jarak jauh berkerusakan 15 memberikan variasi taktis baru (horizontal). Latihan: rancang 2 contoh progresi horizontal untuk karakter penyihir elemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan skema pohon basis data akun pemain maupun sistem penyimpanan cloud.</p>
  <h4>Keterkaitan</h4><p>Menopang pengambilan keputusan bermakna Bab 3.B dan membantu mencegah inflasi nilai ekonomi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membesarkan angka HP dan serangan sepuluh kali lipat setiap babak padahal rasio waktu pertarungan sebenarnya tidak berubah sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Pohon Keahlian, Pembukaan Konten, dan Penguncian</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan bukaan fitur dan kemampuan baru agar kompleksitas permainan tumbuh seiring kesiapan pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur cabang keahlian (skill tree) dan jadwal pembukaan konten (unlock pacing) yang bersih dan bebas pilihan mati.</p>
  <h4>Poin bahasan</h4><p>Pola cabang pohon keahlian linear, bercabang, dan jaring bebas; teknik penguncian lunak (soft gating) berbasis keterampilan versus penguncian keras berbasis level; bahaya nodus peningkatan pasif yang membosankan (+1% serangan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembukaan konten bertahap (progressive disclosure) memperkenalkan sistem baru hanya setelah pemain menguasai sistem sebelumnya agar beban kognitif awal tetap rendah (Koster, 2013; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan pohon keahlian: (1) batasi simpul pembuka pada 2 sampai 3 pilihan jelas, (2) pastikan tiap simpul utama mengubah cara bermain bukan sekadar angka kecil, (3) beri opsi pengaturan ulang (respec) agar pemain berani bereksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim aksi RPG, cabang kiri fokus pada kecepatan tebasan dan menghindar, cabang tengah pada serangan area berat, dan cabang kanan pada jebakan jarak jauh. Pemain membuka poin pertama pada menit ke-8 ketika sudah nyaman dengan kontrol dasar. Latihan: rancang pohon keahlian mini 5 simpul dengan 2 gaya bermain berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi grafik antarmuka pohon keahlian di mesin gim Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep pembelajaran bertahap Bab 5.C dan terkait dengan kejelasan antarmuka keputusan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memenuhi pohon keahlian dengan 30 simpul pasif kecil seperti +2% ketahanan yang gagal mengubah pengalaman bermain nyata.</p>
  </details>
  <details>
  <summary><h3>D. Progresi Keterampilan Pemain versus Karakter</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertumbuhan yang terjadi di dalam statistik avatar dibanding peningkatan kemampuan nyata di tangan pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan pertumbuhan avatar dan pertumbuhan keterampilan pemain agar keduanya saling memperkuat kepuasan menang.</p>
  <h4>Poin bahasan</h4><p>Contoh gim yang bertumpu penuh pada keterampilan pemain seperti platformer murni versus gim RPG yang bertumpu pada statistik karakter; risiko grind yang menggantikan keterampilan; strategi memberi imbalan penguasaan teknik.</p>
  <h4>Definisi &amp; notasi</h4><p>Progresi karakter disimpan sebagai angka dalam sistem, sedangkan progresi keterampilan tersimpan sebagai memori motorik dan pemahaman pola di dalam diri pemain (Koster, 2013; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit keseimbangan: (1) uji apakah pemain mahir dengan perlengkapan dasar tetap mampu melewati level awal dengan lebih cepat, (2) pastikan pemain yang kurang terampil masih dapat maju lewat peningkatan perlengkapan secukupnya bila target audiens kasual.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim aksi pertarungan bos, mempelajari pola telegraf serangan memungkinkan pemain menang tanpa menerima satu pukulan pun (progresi keterampilan), sementara meningkatkan perisai memberi margin kesalahan tambahan bagi pemain baru (progresi karakter). Latihan: tentukan rasio target antara keterampilan dan statistik karakter untuk konsep gim Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penyeimbangan liga esports kompetitif lintas wilayah secara rinci (disinggung di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan koridor Flow Bab 5.B dan pengujian keadilan pertarungan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membuat bos akhir hanya bisa dikalahkan lewat angka serangan tertentu sehingga menghilangkan ruang bagi kecerdikan dan keterampilan pemain.</p>
  </details>
  <details>
  <summary><h3>E. Pacing Sesi, Babak, dan Titik Klimaks</h3></summary>
  <p><strong>Catatan:</strong> Mengatur naik-turun intensitas permainan dari tingkat ruangan hingga keseluruhan kampanye.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kurva intensitas babak menggunakan pergantian fase aksi, eksplorasi, pemecahan teka-teki, dan klimaks.</p>
  <h4>Poin bahasan</h4><p>Struktur intensitas tiga babak klasik dalam permainan; manfaat ruang tenang (safe room) sebagai pemisah ketegangan; pengaturan kepadatan musuh dan pengumuman konten baru agar pemain tidak jenuh pada pertengahan gim (mid-game slump).</p>
  <h4>Definisi &amp; notasi</h4><p>Pacing adalah pengaturan laju kejadian, kepadatan keputusan, dan perubahan intensitas emosi pemain sepanjang durasi permainan (Schell, 2019; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan pacing: (1) bagi durasi kampanye menjadi 5 sampai 8 segmen babak, (2) beri skor intensitas relatif 1 sampai 5 pada tiap segmen, (3) pastikan tidak ada 3 segmen berturut-turut berada pada intensitas maksimum 5, (4) akhiri tiap babak dengan puncak klimaks singkat diikuti jeda perayaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika durasi kampanye 10 jam, susunan intensitas bisa bergerak 2 (pengenalan), 3 (pengembangan), 4 (kejutan pertama), 2 (istirahat kota), 4 (ujian berat), 5 (klimaks tengah), 3 (penggalian misteri), 5 (klimaks akhir). Pola ini mencegah kelelahan emosional. Latihan: buat peta skor intensitas untuk 6 tahap misi pada gim aksi pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penyuntingan video sinematik atau komposisi musik orkestra adaptif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar struktur ritme sebelum beralih ke perancangan ruang fisik dan level di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan intensitas pertempuran penuh tanpa henti sepanjang permainan sehingga pemain kebal terhadap momen klimaks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Level Design dan Arsitektur Ruang Bermain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan mekanika dan ritme ke dalam ruang dua dimensi atau tiga dimensi yang memandu navigasi pemain, mengundang eksplorasi, serta menyusun pertemuan musuh secara adil.</p>
  <details>
  <summary><h3>A. Navigasi Alami, Landmark, dan Leading Lines</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan komposisi ruang agar pemain langsung tahu arah tujuan tanpa panah petunjuk raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip garis pemandu, penanda ruang tinggi (landmark), dan kontras cahaya untuk memandu navigasi intuitif.</p>
  <h4>Poin bahasan</h4><p>Peran landmark sebagai jangkar orientasi ruang 3D dan 2D; teknik leading lines melalui jalur lantai, pagar, atau aliran air; prinsip pencahayaan sebagai magnet perhatian mata; pencegahan kondisi pemain tersesat di persimpangan serupa.</p>
  <h4>Definisi &amp; notasi</h4><p>Navigasi lingkungan (environmental wayfinding) adalah pemanfaatan petunjuk arsitektural, warna, dan cahaya di dalam dunia permainan untuk memandu pemain secara alami (Rogers, 2014; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit navigasi ruang: (1) tempatkan pemain di titik awal level dan periksa apa objek pertama yang menarik mata dalam 3 detik, (2) pastikan tujuan besar terlihat jelas dari kejauhan meski terhalang sebagian, (3) bedakan bentuk dan warna persimpangan agar pemain ingat rute yang sudah dilalui.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat keluar dari gua gelap, kamera memperlihatkan menara bercahaya di atas bukit (landmark) dengan jalan setapak batu mengarah lurus ke jembatan kayu (leading line). Pemain secara naluriah berlari ke jembatan tanpa membutuhkan satu kalimat instruksi. Latihan: sketsa tata ruang 1 area awal yang memuat 1 landmark, 1 leading line, dan 1 penanda kontras.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemodelan geometri 3D, shader pencahayaan, atau optimasi occlusion culling (dibahas di kelompok Grafika Komputer).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip keterbacaan visual dengan pengajaran tanpa teks di Bab 5.C dan desain lingkungan bercerita di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membangun koridor berulang dengan tekstur dan cahaya identik sehingga pemain berputar-putar bingung mencari pintu yang sudah pernah dilewati.</p>
  </details>
  <details>
  <summary><h3>B. Metrik Ruang dan Hubungan dengan Kemampuan Karakter</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ukuran pijakan, jarak lompat, dan lebar pintu langsung dari angka kemampuan mekanika karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel metrik desain level (level metrics) agar setiap rintangan konsisten dapat dilewati dengan margin aman.</p>
  <h4>Poin bahasan</h4><p>Pengukuran jarak lompat maksimum, tinggi lompatan, jangkauan serangan, dan kecepatan lari; konsep unit acuan standar dalam peta level; penerapan margin toleransi 10% sampai 20% agar rintangan tidak terasa mustahil; bahaya mengubah kecepatan karakter di tengah produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik ruang adalah satuan baku jarak, tinggi, dan lebar yang diturunkan langsung dari parameter pergerakan karakter pemain (Rogers, 2014; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan metrik: (1) tetapkan ukuran tinggi dan lebar avatar sebagai 1 unit dasar, (2) ukur lompatan maksimum vertikal dan horizontal dalam satuan unit itu, (3) rancang celah normal pada 60% sampai 80% jarak maksimum dan celah sulit pada 85% sampai 95%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika avatar memiliki lompatan horizontal maksimum 5 unit dan lebar 1 unit, maka celah mudah dirancang selebar 2,5 sampai 3 unit, celah sedang 3,5 sampai 4 unit, dan celah tantangan opsional 4,5 unit. Mengubah kecepatan lari karakter nanti akan memengaruhi seluruh celah tersebut sekaligus. Latihan: hitung lebar lorong dan tinggi perlindungan untuk karakter berdimensi 1×2 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan ukuran collider fisik atau konversi satuan meter ke piksel di Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menegaskan disiplin numerik spesifikasi Subbab 1.B dan melindungi keterandalan kurva kesulitan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membangun seluruh peta level secara estetis terlebih dahulu sebelum mengunci metrik lompatan dan jangkauan gerak avatar.</p>
  </details>
  <details>
  <summary><h3>C. Tata Letak Encounter, Garis Pandang, dan Perlindungan</h3></summary>
  <p><strong>Catatan:</strong> Merancang ruang pertemuan musuh agar mendorong pergerakan taktis dan pilihan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur titik masuk, perlindungan (cover), jalur memutar (flanking), dan jarak tembak pada arena pertarungan.</p>
  <h4>Poin bahasan</h4><p>Peran garis pandang (sightline) dalam membantu pemain menilai situasi sebelum bertarung; penyediaan minimal 2 rute taktis pada arena penting; penempatan posisi tinggi (high ground) sebagai hadiah eksplorasi; bahaya arena sempit tanpa ruang menghindar.</p>
  <h4>Definisi &amp; notasi</h4><p>Encounter design adalah perancangan satu skenario konflik utuh yang menyatukan tata letak ruang, jenis musuh, dan titik berlindung agar menghasilkan keputusan taktis menarik (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan arena: (1) beri titik pandang aman di pintu masuk untuk mengamati komposisi musuh, (2) sediakan perlindungan rendah untuk musuh jarak jauh dan jalur memutar untuk pemain agresif, (3) beri titik sumber daya seperti kotak kesehatan di lokasi yang menuntut keberanian bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada arena 30×20 meter yang dijaga 2 pemanah di balkon dan 1 perisai di lantai bawah, pemain dapat berlindung di balik pilar batu lalu memilih tangga samping untuk menyingkirkan pemanah lebih dulu. Ketiadaan pilar akan memaksa pemain menerima kerusakan tanpa pilihan posisi. Latihan: rancang sketsa tata ruang pertemuan 3 musuh dengan 2 opsi pendekatan taktis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman navigasi NavMesh atau raycasting garis pandang pada kode permainan (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep pilihan bermakna dari Bab 3.B dan agensi pemain dari Bab 6.E ke dalam tata ruang nyata.</p>
  <h4>Kesalahan umum</h4><p>Menaruh musuh tepat di belakang pintu keluar kamera sehingga pemain langsung terkena pukulan tanpa sempat mengamati arena.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Peta: Linear, Hub-and-Spoke, dan Open</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arsitektur tata letak dunia permainan terhadap kendali pacing dan biaya produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih struktur peta yang paling tepat sesuai tujuan estetika, ukuran tim produksi, dan kebutuhan kebebasan eksplorasi.</p>
  <h4>Poin bahasan</h4><p>Peta linear berbasis koridor terarah; struktur hub pusat dengan cabang misi (hub-and-spoke); dunia saling terhubung (metroidvania); dunia terbuka luas (open world); konsekuensi biaya pembuatan aset dan risiko kehilangan fokus cerita pada tiap struktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi peta menentukan bagaimana area-area permainan terhubung dan seberapa besar kebebasan urutan kunjungan yang dimiliki pemain (Rogers, 2014; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan topologi: (1) nilai kekuatan tim dan target durasi permainan, (2) pilih linear untuk penekanan cerita dan tempo ketat, hub-and-spoke untuk variasi misi terkelola, atau saling terhubung jika eksplorasi dan rahasia menjadi estetika utama, (3) pastikan tiap simpul punya tujuan dan imbalan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio indie beranggotakan 4 orang yang membuat gim aksi bertema legenda lokal akan lebih aman memilih struktur hub-and-spoke (1 desa pusat menuju 4 kawasan berurutan) dibanding memaksa dunia terbuka raksasa yang rawan kosong. Latihan: bandingkan kelebihan dan risiko struktur linear versus hub-and-spoke untuk proyek gim berdurasi 3 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi streaming memori dunia terbuka atau pembagian scene di mesin gim (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan pertimbangan kapasitas produksi studio pada Bab 18 dan manajemen pacing Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Memilih format open world demi daya tarik pemasaran meski tim tidak memiliki kapasitas mengisi dunia dengan aktivitas bermakna.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Imbalan, Jalur Pintas, dan Rahasia</h3></summary>
  <p><strong>Catatan:</strong> Mendorong rasa ingin tahu pemain dengan menaruh hadiah eksplorasi dan kemudahan navigasi kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan jalur pintas (shortcut), jalan samping opsional, dan petunjuk rahasia yang menghargai ketelitian pengamatan.</p>
  <h4>Poin bahasan</h4><p>Psikologi pencapaian kecil saat menemukan jalur rahasia; peran gerbang satu arah (shortcut) untuk memangkas perjalanan ulang yang membosankan; prinsip penandaan rahasia agar terasa cerdas ditemukan bukan mustahil ditebak.</p>
  <h4>Definisi &amp; notasi</h4><p>Risk-reward spatial placement menaruh sumber daya bernilai lebih tinggi di rute yang menuntut keterampilan lebih besar atau pengamatan cermat atas petunjuk lingkungan (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penempatan hadiah: (1) beri penanda visual halus seperti retakan dinding atau lentera berbeda warna di depan area rahasia, (2) sesuaikan nilai hadiah dengan tingkat usaha menjangkaunya, (3) hubungkan ujung rute jauh kembali ke titik aman awal lewat pintu satu arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menaklukkan menara sisi timur selama 10 menit, pemain membuka gerbang besi satu arah yang ternyata langsung menghubungkan puncak menara ke alun-alun awal dalam 15 detik. Momen ini menghadirkan kepuasan penemuan struktur ruang. Latihan: tambahkan 1 petunjuk rahasia halus dan 1 jalur pintas pada rancangan peta sederhana Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem loot acak atau kurva probabilitas hadiah yang dikhususkan pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat konsep risiko-imbalan Bab 3.D dan estetika Discovery pada Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan jalan rahasia di balik dinding identik tanpa satu pun petunjuk visual sehingga hanya ditemukan secara kebetulan murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Feedback, Game Feel, dan Keterbacaan Aksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lapisan sensasi sentuhan virtual dan komunikasi responsif yang membuat aksi mekanis terasa memuaskan, jelas dibaca, serta bebas ambiguitas bagi pemain.</p>
  <details>
  <summary><h3>A. Anatomi Game Feel dan Responsivitas Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan unsur dasar yang membuat kontrol karakter terasa tajam, berbobot, dan menyenangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan peran jeda input, kurva akselerasi, dan konsistensi respon gerakan dalam membangun sensasi kendali prima.</p>
  <h4>Poin bahasan</h4><p>Tiga pilar game feel yaitu kendali waktu nyata, ruang tersimulasi, dan pemolesan (polish); konsep waktu tanggap input (input latency) dan toleransi tombol (input buffering dan coyote time); perbedaan gerak responsif cepat versus gerak berbobot lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Game feel adalah sensasi kinestetik dari mengendalikan objek virtual secara waktu nyata yang terbentuk dari kombinasi respons kendali, simulasi fisik, dan umpan balik audiovisual (Swink, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyetelan dasar rasa gerak: (1) ukur keterlambatan antara penekanan tombol dan perubahan bingkai pertama, (2) tambahkan toleransi tepi pijakan (coyote time) sekitar 0,08 sampai 0,12 detik, (3) tambahkan penyangga input (input buffer) sekitar 0,10 detik agar lompatan terasa tidak pernah macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim platformer 2D, pemain yang menekan tombol lompat 0,07 detik setelah kaki meninggalkan tepi jurang tetap berhasil melompat berkat coyote time 0,10 detik. Fitur tak terlihat ini secara drastis menurunkan keluhan kontrol licin. Latihan: rinci tiga parameter penyetelan rasa gerak untuk aksi menebas pedang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengodean input system atau pembacaan gamepad perangkat keras di Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar operasional untuk mengurangi frustrasi kendali Bab 5.E dan mendukung kualitas uji main di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasa kontrol kaku akan sembuh dengan menambahkan lebih banyak efek partikel tanpa membenahi waktu tanggap dan toleransi tombol.</p>
  </details>
  <details>
  <summary><h3>B. Signifiers, Affordances, dan Telegraf Aksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemain memahami apa yang dapat dilakukan terhadap objek dan bahaya apa yang akan segera terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penanda visual dan gerak awal (anticipation/telegraph) yang terbaca jelas dalam sepersekian detik.</p>
  <h4>Poin bahasan</h4><p>Konsep affordance dan signifier pada objek interaktif permainan; tiga fase gerak aksi yaitu persiapan (anticipation), benturan (action), dan pemulihan (recovery); pentingnya waktu peringatan yang adil sebelum serangan musuh mendarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Signifier adalah petunjuk yang terbaca agar pemain tahu bagaimana berinteraksi dengan objek; telegraf aksi adalah sinyal visual atau suara pada fase persiapan sebelum suatu serangan atau kejadian berbahaya aktif (Norman, 2013; Swink, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan keterbacaan aksi: (1) uji apakah pemain baru dapat menebak fungsi peti, saklar, dan permukaan berbahaya tanpa penjelasan teks, (2) pastikan serangan berat musuh memiliki fase persiapan 0,4 sampai 0,8 detik yang kontras dengan posisi diam, (3) pisahkan warna ancaman dari warna latar belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bos raksasa menarik palu ke belakang sambil menyala merah terang selama 0,6 detik sebelum menghantam lantai (fase telegraf). Pemain memiliki waktu cukup untuk membaca bahaya dan menghindar ke samping. Latihan: rancang tiga fase gerak dan sinyal visual untuk musuh penyerbu jarak dekat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori semiotika grafis umum atau prinsip tata letak tipografi aplikasi web (Buku 16 dan 17).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan navigasi lingkungan Bab 8.A dan pengurangan kebingungan visual saat bermain.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan serangan instan dari musuh tanpa sinyal persiapan sehingga pemain merasa menerima kerusakan yang mustahil dihindari.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik Visual, Audiovisual, dan Juice</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan efek penguatan singkat untuk mempertegas dampak benturan dan merayakan keberhasilan pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menakar proporsi efek pemolesan seperti hitstop, guncangan layar ringan, partikel, dan suara dampak agar tidak berlebihan.</p>
  <h4>Poin bahasan</h4><p>Definisi juice sebagai umpan balik berlebihan yang terkontrol; teknik jeda benturan (hitstop) berdurasi 30 sampai 80 milidetik untuk memberi rasa berat pukulan; guncangan kamera mikro; risiko kelelahan visual dan gangguan keterbacaan saat efek terlalu ramai.</p>
  <h4>Definisi &amp; notasi</h4><p>Juice adalah lapisan umpan balik audiovisual tambahan non-mekanis yang memperbesar kepuasan dan kejelasan dampak atas aksi pemain (Swink, 2009; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penakaran efek: (1) buat terlebih dahulu interaksi mekanis tanpa efek tambahan untuk memastikan fondasi kuat, (2) tambahkan suara benturan berbeda untuk serangan biasa dan kritis, (3) uji jeda hitstop 0,04 detik dan guncangan layar kecil, (4) pangkas efek bila menyembunyikan posisi musuh atau peluru.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat bola memukul bata dalam gim arkade, penambahan bunyi pecah bernada naik sesuai kombo, kilatan putih 2 bingkai pada bata, dan serpihan kecil membuat pukulan terasa jauh lebih bertenaga dibanding bata langsung lenyap diam-diam. Latihan: susun daftar 3 efek suara/visual proporsional untuk momen mengumpulkan koin emas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan sintesis audio tingkat rendah atau pembuatan shader partikel di mesin gim (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kepuasan mikro-loop di Bab 4.A dan mendukung keseimbangan antara rasa dampak dan keterbacaan pada Subbab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kilatan putih penuh layar dan guncangan kamera keras pada setiap tembakan kecil sehingga mengganggu pandangan dan kenyamanan pemain.</p>
  </details>
  <details>
  <summary><h3>D. Hierarki Informasi HUD dan Umpan Balik Diegetik</h3></summary>
  <p><strong>Catatan:</strong> Mengatur cara menyajikan angka status penting tanpa memutus keterlibatan pemain di dalam dunia permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih penempatan status kesehatan, amunisi, dan tujuan di antara model tradisional (HUD), diegetik, dan spasial.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antarmuka non-diegetik (ikon tepi layar), diegetik (menyatu di tubuh atau alat karakter), dan spasial (melayang di ruang dunia); prinsip meminimalkan informasi tidak mendesak agar ruang pandang inti tetap bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik diegetik menyajikan informasi status permainan secara langsung di dalam ruang fiksi yang sama dengan karakter sehingga memperkuat imersi dunia (Schell, 2019; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan hierarki status: (1) daftar semua informasi numerik pemain, (2) kelompokkan menjadi kritis (dilihat tiap detik), situasional (dilihat saat perlu), dan arsip (disimpan di menu jeda), (3) tampilkan hanya kelompok kritis di layar aktif dengan kontras tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menampilkan bilah energi besar di sudut atas, gim aksi sci-fi meletakkan indikator energi sebagai garis cahaya di punggung kostum karakter (diegetik). Angka total uang dan inventaris dipindahkan ke menu jeda (arsip). Latihan: klasifikasikan 6 informasi status pada gim aksi pilihan Anda ke dalam tiga kelompok prioritas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar aksesibilitas kontras teks WCAG atau pembaca layar untuk web/aplikasi (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan prinsip kesederhanaan antarmuka dengan desain keterbacaan psikologi UI pada Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh angka statistik, peta besar, obrolan, dan misi di sudut layar secara serentak hingga area bermain utama tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Umpan Balik Kegagalan dan Pembelajaran Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kekalahan menjadi informasi berguna yang mempercepat pemahaman strategi pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tampilan hasil kekalahan dan rekaman ringkas yang menjelaskan penyebab kalah secara objektif dan konstruktif.</p>
  <h4>Poin bahasan</h4><p>Pentingnya kejelasan penyebab kematian; penggunaan indikator lokasi sumber serangan (damage indicator); perbedaan layar game over yang menghukum versus layar evaluasi yang membantu perbaikan strategi; tombol ulang cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik kegagalan konstruktif adalah informasi langsung pascakekalahan yang menjelaskan penyebab utama gagal sekaligus memberi petunjuk perbaikan langkah berikutnya (Fullerton, 2018; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi layar kalah: (1) tampilkan penyebab spesifik kematian atau kekalahan (misalnya nama serangan atau jenis kerusakan), (2) cantumkan satu saran taktis singkat atau capaian terbaik saat ini, (3) sediakan tombol ulangi langsung yang aktif dalam satu klik.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih hanya menulis teks Kalah dengan tombol menu utama, gim teka-teki taktis menampilkan papan akhir dengan sorotan merah pada langkah yang membuka celah serangan musuh serta tombol Coba Ulang Instan yang mengembalikan aksi dalam 1 detik. Latihan: rancang isi layar pascakekalahan yang informatif untuk gim pertahanan menara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analitik telemetri kegagalan pada server jarak jauh (cakupan metrik dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengendalian frustrasi Bab 5.E dan menjaga momentum pengulangan pada mikro-loop Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Hanya menampilkan pesan gagal umum tanpa menunjukkan sumber ancaman yang mengalahkan pemain sehingga kesalahan serupa terus berulang.</p>
  </details>
  <details>
  <summary><h3>F. Aksesibilitas Dasar dalam Desain Interaksi Gim</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keterbacaan aturan dan kenyamanan kontrol dapat dinikmati lebih banyak pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisipkan opsi penyesuaian desain penting seperti alternatif warna, pengubahan ukuran teks, dan penyesuaian kecepatan atau kesulitan.</p>
  <h4>Poin bahasan</h4><p>Prinsip tidak mengandalkan warna tunggal untuk membedakan status atau ancaman (bentuk dan pola tambahan); opsi pengurangan guncangan kamera dan kilatan; kemungkinan tombol bantuan tanpa menghancurkan integritas tantangan inti.</p>
  <h4>Definisi &amp; notasi</h4><p>Aksesibilitas desain gim adalah upaya membuka hambatan persepsi, motorik, atau kognitif melalui pilihan representasi dan fleksibilitas aturan tanpa mengubah nilai pengalaman utama (Rogers, 2014; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek aksesibilitas awal: (1) ubah tampilan layar menjadi skala abu-abu untuk menguji apakah objek aman dan bahaya masih dapat dibedakan dari bentuknya, (2) sediakan pengaturan sensitivitas suara terpisah untuk efek, musik, dan dialog, (3) pertimbangkan mode kurangi guncangan layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim teka-teki mencocokkan permata, setiap warna dilengkapi bentuk geometris berbeda (merah segitiga, biru lingkaran, hijau persegi) sehingga pemain dengan buta warna merah-hijau tetap dapat bermain lancar tanpa perlu membuka menu khusus. Latihan: pilih 2 mekanika gim Anda dan tambahkan 1 penanda non-warna atau opsi kenyamanan bagi pemain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi teknis pembaca layar HTML atau audit kepatuhan WCAG 2.2 untuk aplikasi web (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menutup blok fondasi, loop, dan interaksi sebelum memasuki aspek narasi dunia pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan perbedaan musuh kawan atau status kunci pintu semata menggunakan perbedaan warna hijau dan merah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Desain Narasi Terpadu dan Lingkungan Bercerita</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana cerita dan dunia fiksi mendukung mekanika permainan secara harmonis tanpa merampas kendali pemain, termasuk penggunaan cerita yang melekat pada lingkungan.</p>
  <details>
  <summary><h3>A. Integrasi Narasi dengan Mekanika (Ludonarrative Harmony)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keselarasan antara apa yang dilakukan pemain secara mekanis dan apa yang diceritakan fiksi permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit potensi benturan antara cerita dan aturan (ludonarrative dissonance) lalu menyelaraskan keduanya.</p>
  <h4>Poin bahasan</h4><p>Pengertian keselarasan dan disonansi ludonaratif; hubungan antara aturan dan fiksi sebagai dua lapisan pengalaman (Juul, 2005); contoh di mana cerita memperlemah motivasi mekanika atau sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ludonarrative harmony tercapai ketika pesan tematik narasi diperkuat secara langsung oleh aksi mekanis yang paling sering dilakukan pemain (Juul, 2005; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit keselarasan: (1) tulis tema utama cerita dalam satu kalimat, (2) daftar 3 kata kerja permainan yang paling sering dipakai pemain, (3) uji apakah pengulangan kata kerja tersebut mencerminkan tema atau justru menentangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika cerita mengangkat tema pengorbanan dan empati namun seluruh sistem hadiah mendorong pemain merampok semua rumah desa demi skor tertinggi, muncul disonansi. Membalik sistem agar berbagi sumber daya membuka kemampuan baru menyatukan narasi dan aturan. Latihan: evaluasi keselarasan antara cerita dan mekanika inti pada satu gim favorit Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik sastra kreatif novel atau struktur penulisan skenario film panjang di luar interaksi gim.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan lapisan fiksi dengan kerangka MDA diperluas di Bab 2.E dan kata kerja permainan di Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis alur cerita dramatis yang berdiri sendiri terpisah jauh dari sistem tantangan dan imbalan permainan.</p>
  </details>
  <details>
  <summary><h3>B. Environmental Storytelling dan Detail Ruang</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan kisah masa lalu dunia lewat tata letak benda, kerusakan bangunan, dan jejak kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang satu adegan lingkungan yang mampu menceritakan kejadian sebelumnya tanpa membutuhkan dialog teks panjang.</p>
  <h4>Poin bahasan</h4><p>Prinsip bercerita lewat ruang dan benda mati; penempatan petunjuk berlapis untuk pemain yang sekadar lewat dan pemain yang mengamati teliti; hemat biaya produksi teks dan terjemahan lintas bahasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Environmental storytelling adalah teknik menyampaikan konteks naratif melalui susunan properti, kondisi arsitektur, pencahayaan, dan tanda visual dunia permainan (Rogers, 2014; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan adegan lingkungan: (1) tentukan satu peristiwa masa lalu yang ingin disiratkan, (2) pilih 3 objek bukti konkret yang saling menguatkan kisah tersebut, (3) tempatkan di jalur pandang alami pemain tanpa memaksa berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah dapur kosong di rumah terbengkalai memiliki dua mangkuk sup hangat, kursi yang terjatuh ke belakang, dan jejak cakaran di pintu belakang. Tanpa satu pun kalimat teks, pemain langsung menyimpulkan penghuninya pergi terburu-buru. Latihan: rancang 3 objek bukti lingkungan untuk menggambarkan sebuah pasar tradisional yang ditinggalkan saat banjir datang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan tekstur 3D beresolusi tinggi atau pembuatan efek partikel cuaca di mesin gim.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan navigasi alami dan landmark dari Bab 8.A untuk memperkaya estetika Discovery pada Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk catatan teks buku harian panjang di setiap sudut ruangan padahal kisah bisa diungkap lewat satu tata letak visual yang kuat.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Cerita Bercabang dan Manajemen Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Mengatur percabangan pilihan narasi agar tetap bermakna tanpa meledakkan biaya penulisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pola struktur cabang (branching, foldback, atau bottleneck) sesuai anggaran tim dan janji pengalaman.</p>
  <h4>Poin bahasan</h4><p>Ledakan kombinatorik pohon pilihan penuh (2 pangkat n cabang); pola kalung mutiara (string of pearls / foldback) yang menyatukan kembali percabangan; konsekuensi pilihan jangka pendek dan menengah yang terjangkau secara produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur foldback adalah arsitektur percabangan di mana pilihan pemain mengubah reaksi, dialog, atau status sementara sebelum bertemu kembali di simpul cerita utama (Fullerton, 2018; Adams dan Dormans, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan cabang: jika terdapat 5 pilihan biner tanpa penyatuan, jumlah jalur akhir mencapai 32 skenario berbeda. Gunakan pola foldback dengan 2 sampai 3 titik cabang utama dan simpan perubahan sikap karakter dalam variabel memori sederhana untuk memicu variasi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim misteri kampus, pemain dapat memilih menyelidiki perpustakaan atau laboratorium terlebih dahulu (cabang lokal), mengubah dialog NPC terkait, namun kedua jalur tetap bermuara pada pertemuan saksi utama di aula pada akhir babak pertama. Latihan: gambar skema struktur foldback dengan 2 cabang lokal dan 1 simpul temu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi alat penulisan dialog node berbasis skrip atau integrasi lokalisasi bahasa di Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip agensi terkendali Bab 6.E dan pembatasan lingkup studio indie pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan puluhan akhir cerita yang benar-benar berbeda di awal proyek tanpa menghitung beban aset, suara, dan pengujian.</p>
  </details>
  <details>
  <summary><h3>D. Narasi Emergensi dari Simulasi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Membiarkan kisah unik lahir secara otomatis dari interaksi pemain dengan mekanika dan karakter dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang catatan riwayat kejadian dan kepribadian sederhana agar pemain menciptakan cerita sendiri untuk dibagikan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan narasi tertanam (embedded) buatan penulis dan narasi emergen hasil bermain; contoh momen tak terlupakan dari gim strategi dan bertahan hidup; peran nama karakter dan efek acak kecil dalam memicu ikatan emosional.</p>
  <h4>Definisi &amp; notasi</h4><p>Narasi emergen adalah rangkaian kejadian bermakna yang lahir dari interaksi waktu nyata antar-aturan sistem dan keputusan pemain, bukan dari skrip dialog tetap (Juul, 2005; Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menumbuhkan narasi emergen: (1) berikan ciri pembeda atau sifat ringkas pada tiap unit/NPC, (2) simpan jejak 1 sampai 2 peristiwa penting yang dialami unit tersebut, (3) hadirkan situasi dilema di mana unit tersebut harus berkorban atau menang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim manajemen desa, seorang tukang kayu bernama Bima selamat dari serangan babi hutan dengan luka di kaki, lalu membangun pagar pertahanan tepat sebelum musim hujan. Pemain mengingat dan menceritakan kisah Bima sebagai cerita pribadinya meski tak satu baris dialog pun ditulis khusus. Latihan: usulkan 2 sifat unit dan 1 kejadian lingkungan yang dapat melahirkan kisah emergen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pembangkitan teks berbasis model bahasa besar (LLM) dalam waktu nyata di gim.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan emergence mekanika dari Bab 3.E dengan daya tarik komunitas dan nilai ulang di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya gim dengan adegan sinematik panjang yang bisa menghasilkan pengalaman emosional membekas.</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi Tema dan Budaya Lokal Nusantara</h3></summary>
  <p><strong>Catatan:</strong> Mengangkat kekayaan cerita rakyat, arsitektur, dan keseharian Indonesia secara otentik dalam mekanika gim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan unsur budaya lokal menjadi aturan bermain dan tujuan yang bermakna, bukan sekadar tempelan kostum.</p>
  <h4>Poin bahasan</h4><p>Peluang diferensiasi global lewat tema lokal; bahaya dangkalnya dekorasi visual tanpa keterkaitan mekanis; sensitivitas etis dalam mengolah kisah rakyat dan adat masyarakat; studi kasus inspirasi pasar indie Indonesia.</p>
  <h4>Definisi &amp; notasi</h4><p>Lokalisasi tematik mendalam terjadi ketika nilai, arsitektur sosial, atau pola kehidupan budaya tertentu diterjemahkan menjadi aturan dan dinamika sistem permainan (Schell, 2019; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur adaptasi autentik: (1) riset sumber budaya utama secara langsung atau literatur terpercaya, (2) ekstrak konflik atau tradisi yang memiliki pola kerja nyata, (3) terjemahkan pola itu menjadi mekanika interaksi atau tujuan bersama, (4) libatkan peninjau budaya bila mengangkat unsur adat sensitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengangkat tradisi gotong royong ke dalam gim simulasi kampung tidak hanya mengganti baju karakter menjadi batik, melainkan merancang mekanika di mana warga saling membantu mempercepat perbaikan jembatan sebelum banjir datang dengan imbalan reputasi bersama. Latihan: ambil 1 tradisi atau permainan tradisional Indonesia dan rumuskan 1 mekanika gim digital darinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum hak cipta kekayaan intelektual komunal atau perizinan usaha penerbitan gim nasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi konteks industri gim Indonesia secara utuh yang dibahas khusus pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan motif tradisional semata sebagai hiasan latar sementara seluruh mekanika dan dinamika meniru mentah gim asing tanpa relevansi tema.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ekonomi Permainan, Faucet-Sink, dan Probabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan pemodelan kuantitatif dasar untuk mengatur aliran mata uang, mencegah inflasi virtual, serta menghitung peluang drop item secara transparan dan adil.</p>
  <details>
  <summary><h3>A. Sumber (Faucet), Penyerap (Sink), dan Keseimbangan Aliran</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh arus masuk dan arus keluar mata uang serta sumber daya utama di dalam permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung saldo bersih harian dan rasio penyerap terhadap sumber untuk menjaga nilai ekonomi tetap sehat.</p>
  <h4>Poin bahasan</h4><p>Definisi faucet (hadiah misi, drop musuh, jual barang) dan sink (biaya perbaikan, beli perlengkapan, peningkatan level); konsep inflasi mata uang virtual akibat kelebihan pasokan; risiko kelangkaan ekstrem bagi pemain baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Faucet adalah setiap mekanisme yang menciptakan sumber daya baru ke dalam ekonomi gim; sink adalah setiap mekanisme yang menghapus sumber daya secara permanen dari peredaran (Adams dan Dormans, 2012; Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus dasar saldo harian: Bersih = Total Faucet - Total Sink. Rasio Serapan = Total Sink dibagi Total Faucet. Untuk ekonomi stabil pascamid-game, rasio serapan umumnya dijaga mendekati 0,85 sampai 1,00 agar pertumbuhan kekayaan terkendali namun tetap terasa berkembang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gim memiliki faucet harian 1.200 koin (misi) + 450 koin (loot) + 300 koin (login) = 1.950 koin. Sink hariannya 800 koin (perbaikan) + 500 koin (ramuan) + 400 koin (peningkatan) = 1.700 koin. Saldo bersih = +250 koin/hari dengan rasio serapan 1.700 / 1.950 = 0,87. Jika tidak ada sink baru untuk pemain senior, saldo mereka akan membengkak dan harga barang kehilangan makna. Latihan: rancang 1 sink tambahan bernilai 200 koin/hari untuk menahan inflasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pasar perdagangan bebas antarpemain dengan mata uang asli maupun regulasi finansial kripto.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti sinkronisasi sumber daya loop Bab 4.D dan menjadi basis penyeimbangan biaya peningkatan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membangun banyak cara menghasilkan koin namun melupakan biaya berulang untuk menyerap kelebihan mata uang dari dompet pemain.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Mata Uang Tunggal versus Ganda</h3></summary>
  <p><strong>Catatan:</strong> Memilih jumlah jenis mata uang yang tepat agar sistem ekonomi tetap terbaca namun tetap memberi ruang kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peran spesifik mata uang lunak (soft currency) dan mata uang keras (hard currency) serta larangan konversi yang merusak.</p>
  <h4>Poin bahasan</h4><p>Kelebihan sistem satu mata uang bagi gim premium sekali beli; fungsi pemisahan mata uang lunak (hasil bermain) dan mata uang keras (langka/terbatas) pada gim seluler; bahaya kebanyakan jenis mata uang (currency bloat) yang membingungkan pemain.</p>
  <h4>Definisi &amp; notasi</h4><p>Mata uang lunak diperoleh secara melimpah dari loop inti untuk biaya rutin, sedangkan mata uang keras berjumlah terbatas untuk item langka, kosmetik, atau percepatan terpilih (Schreiber dan Romero, 2021; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi mata uang: (1) mulai dari 1 mata uang saja pada prototipe awal, (2) tambahkan mata uang kedua hanya jika ada kebutuhan tegas memisahkan ritme progresi rutin dan konten langka, (3) pastikan tiap mata uang memiliki minimal 2 sumber dan 2 penyerap yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim indie RPG cukup memakai satu mata uang emas untuk membeli perlengkapan dan bahan makanan. Sementara gim strategi seluler memakai emas (lunak) untuk membangun gedung rutin dan permata (keras) yang diberikan terbatas tiap pekan untuk membuka skin dan slot tambahan. Latihan: petakan fungsi 1 soft currency dan 1 hard currency untuk gim simulasi restoran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi pembayaran Google Play Billing atau strategi penetapan harga iklan mikrotransaksi (sebatas konteks etika di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagram aliran sumber daya Subbab 11.A dan mendukung analisis nilai tukar di Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Membuat 7 jenis koin berbeda untuk tiap acara musiman tanpa perbedaan fungsi yang jelas sehingga inventaris pemain dipenuhi angka membingungkan.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Waktu (Time-to-Earn) dan Ekonomi Hadiah</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan seluruh harga barang dan biaya peningkatan ke dalam satuan jam atau menit bermain nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel rasio harga terhadap waktu perolehan (time-to-earn) untuk menguji keadilan usaha pemain.</p>
  <h4>Poin bahasan</h4><p>Mengapa angka nominal koin tidak berarti tanpa pembanding laju perolehan per menit; menetapkan target waktu kerja untuk membuka hadiah kecil, menengah, dan besar; menjaga konsistensi antara jerih payah dan kualitas hadiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Time-to-earn (TTE) adalah total estimasi waktu bermain aktif yang diperlukan pemain rata-rata untuk mengumpulkan cukup sumber daya guna membeli satu item atau peningkatan (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: TTE (menit) = Harga Item dibagi Laju Perolehan Bersih per Menit. Periksa apakah hadiah kecil berada di rentang 5 sampai 15 menit, hadiah menengah 30 sampai 90 menit, dan tonggak besar beberapa sesi tanpa terasa menjemukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju perolehan bersih adalah 40 koin/menit, maka ramuan seharga 200 koin memiliki TTE = 5 menit, pedang baru seharga 1.800 koin memiliki TTE = 45 menit, dan rumah kustomisasi seharga 7.200 koin memiliki TTE = 180 menit (3 jam). Latihan: hitung harga yang tepat untuk item tingkat menengah bila laju perolehan bersih berubah menjadi 60 koin/menit dan target TTE tetap 40 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan pendapatan iklan per seribu tayangan (eCPM) atau proyeksi keuangan perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sinkronisasi loop Bab 4.D dengan laju progresi XP Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan harga item berdasarkan perasaan angka bagus seperti 9.999 koin tanpa menghitung berapa jam yang dibutuhkan pemain untuk meraihnya.</p>
  </details>
  <details>
  <summary><h3>D. Probabilitas Drop Item dan Distribusi Geometrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang kumulatif mendapatkan barang langka agar ekspektasi pemain tidak melenceng jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus peluang komplemen dan nilai harapan jumlah percobaan pada tabel rampasan (loot table).</p>
  <h4>Poin bahasan</h4><p>Konsep peluang tetap p per percobaan independen; kekeliruan intuisi penjudi (gambler's fallacy) bahwa setelah 19 kali gagal dengan peluang 5% maka percobaan ke-20 pasti berhasil; cara menghitung peluang kumulatif minimal satu berhasil dalam n percobaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk percobaan acak independen dengan peluang berhasil p, peluang mendapatkan minimal satu sukses dalam n percobaan adalah P(>=1) = 1 - (1 - p) pangkat n, dengan rata-rata jumlah percobaan E[X] = 1 / p (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi loot table: (1) tetapkan peluang dasar p, (2) hitung rata-rata percobaan E[X] = 1 / p, (3) hitung peluang sukses pada n = 10, 20, dan 45 percobaan untuk memeriksa risiko nasib buruk ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk item langka dengan p = 5% (0,05): rata-rata percobaan E[X] = 1 / 0,05 = 20 kali. Pada n = 10, P(>=1) = 40,13%; pada n = 14, P(>=1) = 51,23%; pada n = 20, P(>=1) = 64,15%; pada n = 45, P(>=1) = 90,06%; pada n = 59, P(>=1) = 95,15%. Artinya hampir 1 dari 10 pemain masih gagal setelah 45 percobaan murni acak. Latihan: hitung P(>=1) untuk p = 10% setelah n = 10 dan n = 20 percobaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma generator bilangan acak kriptografis atau implementasi kelas Random di C# Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis langsung bagi sistem pengaman nasib buruk di Subbab 11.E dan evaluasi keadilan pemain.</p>
  <h4>Kesalahan umum</h4><p>Meyakini peluang 5% menjamin seluruh pemain mendapatkan item pada percobaan ke-20 padahal lebih dari 35% pemain tetap gagal pada titik itu.</p>
  </details>
  <details>
  <summary><h3>E. Keacakan Terkendali (Pseudo-Random dan Pity System)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengalaman buruk akibat rangkaian kegagalan panjang yang merusak kepercayaan pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pengaman seperti pity counter atau pseudo-random distribution (PRD) untuk menjaga keadilan rasa.</p>
  <h4>Poin bahasan</h4><p>Perbedaan keacakan murni (true RNG) dan keacakan terkendali; konsep jaminan batas atas kegagalan (hard pity) dan kenaikan peluang bertahap (soft pity); kewajiban etis menampilkan persentase peluang secara jujur kepada pemain.</p>
  <h4>Definisi &amp; notasi</h4><p>Pity system adalah mekanisme penyesuaian peluang yang menjamin keberhasilan drop setelah sejumlah kegagalan berturut-turut guna memangkas ekor nasib buruk ekstrem (Schreiber dan Romero, 2021; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan pengaman: (1) tentukan batas kegagalan maksimum yang masih dapat ditoleransi pemain tanpa merasa dirugikan, (2) naikkan peluang sedikit demi sedikit pada fase soft pity atau beri jaminan pasti pada percobaan ke-K, (3) pastikan perubahan peluang tertulis jelas pada antarmuka informasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh p = 5% pada Subbab 11.D di mana 9,94% pemain belum berhasil pada percobaan ke-45: desainer dapat menerapkan jaminan pasti (hard pity) di percobaan ke-40 atau memberikan sistem serpihan hadiah (1 serpihan pasti tiap gagal, 30 serpihan ditukar 1 item). Latihan: bandingkan dampak pengalaman pemain antara hard pity dan sistem penukaran serpihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kepatuhan hukum perjudian lintas negara secara yuridis formal; buku ini membatasi pada perancangan mekanika yang adil dan transparan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan ekonomi dan keacakan sebelum melangkah ke keseimbangan pertarungan dan kurva kesulitan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan mekanisme penyesuaian peluang di balik layar tanpa keterbukaan sehingga menimbulkan kecurigaan manipulasi dari komunitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Game Balance: Pertarungan, Kurva Kesulitan, dan Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode sistematis untuk menyeimbangkan kekuatan antar-entitas, merancang waktu pertarungan (TTK), mencegah strategi tunggal dominan, serta menjaga stabilitas parameter lintas level.</p>
  <details>
  <summary><h3>A. Konsep DPS, Effective HP, dan Time-to-Kill (TTK)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metrik pertarungan baku untuk mengatur tempo dan intensitas pertempuran secara objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerusakan per detik (DPS), kerusakan efektif setelah pertahanan, dan waktu mengalahkan lawan (TTK).</p>
  <h4>Poin bahasan</h4><p>Definisi Damage per Second (DPS), pengurang kerusakan berbasis zirah (armor mitigation), serta Time-to-Kill (TTK); perbedaan TTK pendek (aksi taktis cepat) dan TTK panjang (strategi daya tahan dan posisi); konsistensi jumlah pukulan (shots-to-kill).</p>
  <h4>Definisi &amp; notasi</h4><p>TTK adalah total waktu rata-rata yang dibutuhkan satu penyerang untuk menghabiskan seluruh poin nyawa (HP) sasaran di bawah kondisi akurasi dan zirah tertentu (Schreiber dan Romero, 2021; Adams dan Dormans, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus dasar: Kerusakan Efektif = Kerusakan × (1 - Pengurang Zirah); DPS Efektif = Kerusakan Efektif × Laju Serang (tembakan/detik); TTK = HP Sasaran dibagi DPS Efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Senjata menembakkan kerusakan dasar 25 dengan laju 2,0 tembakan/detik (DPS mentah = 50). Melawan musuh ber-HP 200 dengan pengurang zirah 20% (0,20): Kerusakan Efektif = 25 × 0,80 = 20 per tembakan, DPS Efektif = 20 × 2,0 = 40, TTK = 200 / 40 = 5,00 detik (butuh tepat 10 tembakan). Jika ingin pertarungan terasa lebih cepat menjadi 3,5 detik, desainer dapat menurunkan HP musuh menjadi 140 atau menaikkan kerusakan senjata. Latihan: hitung TTK baru jika zirah musuh meningkat menjadi 40%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman deteksi kolisi peluru atau perhitungan raycast lintasan balistik di Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti progresi vertikal Bab 7.B dan melengkapi analisis keseimbangan karakter asimetris pada Subbab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mengubah HP dan kerusakan secara terpisah tanpa melacak apakah jumlah tembakan (shots-to-kill) benar-benar berubah atau tetap sama.</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan Simetris, Asimetris, dan Segitiga Counter</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan menyeimbangkan karakter identik dibanding faksi atau kelas dengan peran berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang hubungan saling mengalahkan (rock-paper-scissors / counter matrix) agar tidak ada satu pilihan yang selalu menang.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan simetris (catur, sepak bola) versus keseimbangan asimetris (kelas petarung, pemanah, penyihir); desain matriks keuntungan-kelemahan; alasan ketidaksempurnaan ringan justru membuat meta kompetitif terus hidup.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan asimetris adalah kondisi di mana dua pihak memiliki perangkat dan statistik berbeda namun tetap memiliki peluang menang setara dalam situasi yang dirancang seimbang (Schreiber dan Romero, 2021; Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi matriks counter: (1) susun tabel peran A, B, C terhadap satu sama lain, (2) pastikan setiap peran unggul melawan minimal 1 peran lain dan rentan terhadap minimal 1 peran lain, (3) cegah satu peran memiliki jawaban sempurna atas semua ancaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim strategi klasik, pasukan berkuda cepat mengalahkan pemanah jarak jauh, pemanah mengalahkan tombak dari kejauhan, dan pasukan tombak menahan serbuan kuda. Keseimbangan tidak menuntut kekuatan sama rata, melainkan keterikatan kelemahan silang. Latihan: rancang matriks counter 3×3 untuk 3 kelas karakter dalam gim arena.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan server matchmaking kompetisi esports daring skala besar (dibahas konseptual di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas pilihan bermakna Bab 3.B dan menyiapkan teknik deteksi strategi dominan di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan seluruh kelemahan kelas yang jarang dipakai sampai semua karakter akhirnya terasa seragam tanpa identitas taktis.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi Strategi Dominan dan Power Creep</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola pilihan yang mengalahkan seluruh opsi lain serta dampak pembaruan konten berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi strategi dominan (degenerate strategy) melalui matriks efisiensi biaya-manfaat dan uji batas.</p>
  <h4>Poin bahasan</h4><p>Definisi strategi dominan yang membuat seluruh pilihan lain tidak rasional; penyebab power creep pada pembaruan berkala; dampak negatif terhadap variasi bermain dan rasa kecewa pemain lama; prinsip nerf ringan dan buff selektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi dominan terjadi ketika satu pilihan atau kombinasi aturan secara konsisten memberikan rasio hasil terhadap biaya lebih baik dibanding semua alternatif lain dalam hampir seluruh situasi (Schreiber dan Romero, 2021; Juul, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit dominansi: (1) hitung rasio efektivitas dibagi biaya waktu atau sumber daya untuk tiap opsi utama, (2) tandai opsi yang unggul jauh di luar rentang toleransi, (3) uji apakah kelemahan teoretis opsi tersebut benar-benar bisa dimanfaatkan lawan di permainan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kartu serang A berbiaya 2 energi memberi 8 kerusakan (rasio 4,0/energi) sementara kartu B berbiaya 3 energi memberi 9 kerusakan tanpa efek khusus (rasio 3,0/energi), kartu A mendominasi secara mutlak. Kartu B perlu diturunkan biayanya atau ditambah efek taktis unik. Latihan: analisis 3 item pada gim Anda memakai rasio efektivitas per biaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model pembelajaran mesin untuk pengujian bot bermain otomatis (di luar cakupan panduan pemula ini).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis emergence/eksploitasi Bab 3.E dengan pemantauan keseimbangan pascarilis pada Subbab 12.E dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki setiap ketidakseimbangan hanya dengan terus menguatkan karakter lain sehingga seluruh tempo gim rusak akibat inflasi kekuatan.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Kesulitan Dinamis (DDA) dan Mode Kesulitan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah permainan memakai pilihan kesulitan manual, penyesuaian otomatis tersembunyi, atau kombinasi keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perbedaan mode Mudah, Normal, dan Sulit yang mengubah parameter bermakna alih-alih sekadar menumpuk HP musuh.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Dynamic Difficulty Adjustment (DDA) otomatis dengan opsi manual; kelebihan DDA menjaga aliran Flow tanpa menghentikan pemain; risiko DDA menurunkan rasa pencapaian bila pemain sadar gim mengalah; perbedaan penyesuaian pintar (pola AI, waktu reaksi) dibanding penyesuaian malas (sponge HP).</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic Difficulty Adjustment (DDA) adalah mekanisme yang secara otomatis menyesuaikan parameter tantangan permainan berdasarkan performa waktu nyata pemain agar tetap berada di dekat zona Flow (Hunicke et al., 2004; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah merancang mode kesulitan bermakna: (1) ubah parameter keterbacaan seperti jeda telegraf serangan, agresi kelompok musuh, atau batas kesalahan (margin aman), (2) batasi kenaikan HP agar pertarungan tidak menjadi monoton, (3) beri kendali transparan kepada pemain bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode Santai, musuh memberi telegraf serangan 0,85 detik dan pemain menerima 25% kerusakan lebih kecil. Pada mode Tantangan, telegraf menjadi 0,45 detik dan musuh menyerang lebih terkoordinasi, namun HP musuh hanya naik 15% agar tempo tetap gesit. Latihan: rinci perbedaan 3 parameter bermakna antara mode Mudah dan Sulit untuk gim aksi Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma jaringan saraf untuk memprediksi tingkat kemampuan pemain secara daring.</p>
  <h4>Keterkaitan</h4><p>Berakar langsung pada koridor Flow Bab 5.B dan kontrol aksesibilitas kenyamanan bermain Bab 9.F.</p>
  <h4>Kesalahan umum</h4><p>Membuat mode sulit hanya dengan mengalikan HP seluruh musuh sebanyak tiga kali sehingga pertempuran terasa lambat dan melelahkan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Statistik Win Rate dan Ambang Revisi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip selang kepercayaan sederhana agar tidak terburu-buru mengubah angka berdasarkan sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat baku (standard error) proporsi tingkat kemenangan untuk membedakan penyimpangan nyata dari kebetulan.</p>
  <h4>Poin bahasan</h4><p>Kesalahan umum bereaksi berlebihan atas keluhan 5 pertandingan berturut-turut; rumus galat baku proporsi binomial; arti selang kepercayaan 95% saat mengevaluasi keseimbangan karakter atau peta; kriteria menetapkan batas revisi balance.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat baku (SE) untuk proporsi tingkat kemenangan p dari N pertandingan adalah SE = akar dari (p × (1 - p) dibagi N), dengan perkiraan selang kepercayaan 95% pada rentang p ± 1,96 × SE (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi data balance: (1) kumpulkan sampel cukup besar N, (2) hitung tingkat kemenangan teramati p, (3) hitung batas bawah dan batas atas selang kepercayaan 95%, (4) hanya lakukan perubahan parameter bila target 50% berada jelas di luar rentang tersebut atau efeknya terasa signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah karakter mencatat kemenangan 54% (p = 0,54) dari N = 400 pertandingan. Nilai SE = akar((0,54 × 0,46) / 400) = 0,0249 (2,49%). Selang kepercayaan 95% membentang dari 49,12% hingga 58,88%. Karena 50% masih berada di dalam selang tersebut, data belum cukup kuat membuktikan karakter terlalu unggul. Latihan: hitung ulang SE dan selang kepercayaan 95% jika N meningkat menjadi 1.600 pertandingan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian hipotesis multivariat atau metode analisis regresi logistik tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan keseimbangan kuantitatif dengan pembacaan metrik telemetri langsung di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengubah statistik senjata secara drastis setelah melihat hasil 20 pertandingan semata karena fluktuasi acak yang belum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sistem Umpan Balik Ekonomi dan Desain Meta-Live Ops</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan ritme pembaruan konten berkala, acara musiman, dan penghargaan keberlanjutan secara sehat untuk memperpanjang umur permainan tanpa merusak keadilan dasar.</p>
  <details>
  <summary><h3>A. Arsitektur Konten Berkala dan Siklus Musiman</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kalender pembaruan ringan agar komunitas memiliki alasan segar untuk kembali bermain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang satu siklus musiman berdurasi 4 sampai 8 pekan yang seimbang antara konten baru dan waktu istirahat pemain.</p>
  <h4>Poin bahasan</h4><p>Perbedaan konten permanen (ekspansi) dan konten musiman (acara waktu terbatas); risiko kelelahan pemain (FOMO burnout) jika setiap pekan penuh target berat; manajemen beban tim kecil dalam memproduksi variasi acara.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus musiman adalah rangkaian tema, tantangan khusus, dan tujuan koleksi yang diperbarui secara periodik guna menjaga kesegaran meta-loop jangka panjang (Rogers, 2014; Deterding et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan siklus: (1) tetapkan tema musiman tunggal yang memperkuat estetika inti, (2) susun 1 tantangan mingguan santai dan 1 tantangan prestasi bagi pemain mahir, (3) sisipkan jeda 1 pekan tenang di antara musim besar agar pemain merasa tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim kartu indie berkapasitas tim kecil merancang musim 6 pekan dengan satu aturan arena berganti tiap pekan dan satu kartu kosmetik gratis di akhir jalur pencapaian. Tidak ada tuntutan bermain 3 jam sehari sehingga pemain kasual tetap menikmati penuh. Latihan: susun garis besar 1 acara musiman berdurasi 4 pekan dengan beban tugas ramah pemain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi server cloud atau pengunggahan asset bundle jarak jauh (ranah DevOps dan Buku 19).</p>
  <h4>Keterkaitan</h4><p>Meneruskan struktur meta-loop Bab 4.C dan mendukung metrik keterlibatan retensi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tekanan waktu sempit (fear of missing out) ekstrem sehingga pemain baru merasa tertinggal selamanya dan enggan mencoba gim.</p>
  </details>
  <details>
  <summary><h3>B. Desain Battle Pass dan Jalur Hadiah Berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi struktur penghargaan bertingkat yang memadukan hadiah gratis dan jalur apresiasi berbayar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang proporsi jalur hadiah agar pemain gratis tetap merasa dihargai tanpa menciptakan keunggulan kekuatan tidak adil (pay-to-win).</p>
  <h4>Poin bahasan</h4><p>Struktur jalur gratis (free track) versus jalur premium (kosmetik/kemudahan); perhitungan waktu penyelesaian rata-rata agar pemain wajar dapat menuntaskan seluruh tingkat; bahaya menjual peningkatan statistik kuat secara eksklusif.</p>
  <h4>Definisi &amp; notasi</h4><p>Battle pass adalah sistem progresi berjenjang berbasis waktu bermain yang membuka rangkaian hadiah berurutan seiring pengumpulan poin aktivitas harian atau mingguan (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi keadilan jalur: (1) pastikan tidak ada keunggulan tempur eksklusif yang terkunci di balik pembayaran, (2) hitung total jam bermain yang dibutuhkan untuk mencapai tingkat maksimum (target ideal 20 sampai 40 jam dalam satu musim), (3) sediakan hadiah berguna secara merata di tingkat awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam battle pass 30 tingkat selama 6 pekan (42 hari), tiap tingkat butuh 1.000 poin. Jika pemain rata-rata memperoleh 800 poin per hari dari 30 menit bermain santai, seluruh jalur selesai dalam sekitar 37,5 hari dengan margin 4,5 hari cadangan. Latihan: hitung total poin per hari yang dibutuhkan agar battle pass 20 tingkat tuntas dalam 28 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi gerbang pembayaran aplikasi atau kebijakan pajak penjualan digital internasional.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan desain motivasi intrinsik/ekstrinsik Bab 5.A dengan keadilan ekonomi game Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Merancang target poin jalur hadiah yang hanya bisa dituntaskan oleh pemain ekstrem sehingga memicu frustrasi massal di akhir musim.</p>
  </details>
  <details>
  <summary><h3>C. Etika Monetisasi: Fair Play versus Dark Patterns</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batas antara model bisnis berkelanjutan dan praktik manipulatif yang merusak kepercayaan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pola desain gelap (dark patterns) seperti kelangkaan palsu, mata uang membingungkan, dan penalti sengaja.</p>
  <h4>Poin bahasan</h4><p>Prinsip etika monetisasi berkelanjutan pada gim seluler dan indie; ciri dark patterns termasuk tombol beli menyesatkan, penghitung waktu palsu, dan dinding pembayaran mendadak setelah pemain berinvestasi waktu; dampak reputasi pada komunitas lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dark patterns dalam desain gim adalah taktik antarmuka atau aturan yang dirancang secara sengaja untuk mendorong pemain menghabiskan waktu atau uang lebih banyak dibanding niat awal mereka (Schell, 2019; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist audit etis: (1) apakah harga barang ditampilkan jelas tanpa lapisan konversi mata uang membingungkan? (2) apakah jalur gratis tetap dapat menamatkan permainan inti dengan wajar? (3) apakah iklan muncul hanya di titik jeda alami atau pilihan sukarela pemain?</p>
  <h4>Contoh &amp; latihan</h4><p>Menawarkan iklan berhadiah opsional untuk menggandakan koin setelah menang level terasa adil dan memberi otonomi. Sebaliknya, memunculkan iklan penuh layar secara tiba-tiba tepat di tengah aksi sehingga pemain tidak sengaja mengetuknya adalah praktik gelap yang memicu ulasan bintang satu. Latihan: periksa 1 gim seluler gratis dan identifikasi 1 praktik monetisasi etis serta 1 praktik yang perlu diperbaiki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas nasihat hukum perlindungan konsumen atau regulasi transaksi elektronik per yurisdiksi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan integritas etis di samping perancangan ekonomi probabilistik Bab 11.E dan keberlanjutan studio Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengejar pemasukan cepat lewat dinding bayar agresif yang membunuh retensi minggu pertama dan merusak nama baik studio.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Kejenuhan Pemain dan Sistem Istirahat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga hubungan sehat antara pemain dan permainan dalam jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pengingat jeda alami dan batas efisiensi sesi agar bermain tetap menjadi hiburan positif.</p>
  <h4>Poin bahasan</h4><p>Peran titik berhenti alami (natural stopping points) setiap akhir misi; kelebihan sistem bonus awal sesi dibanding hukuman jika absen; dampak positif ulasan pemain terhadap pertumbuhan organik.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain sesi sehat memberi kepuasan tuntas di akhir tiap putaran pendek dan menghargai waktu istirahat pemain tanpa memakai rasa bersalah atau kehilangan progres saat libur sehari (Fullerton, 2018; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan jeda sehat: (1) sediakan ringkasan capaian rapi di akhir tiap putaran 10 sampai 20 menit, (2) gunakan sistem akumulasi bonus istirahat alih-alih menghukum akun yang tidak login, (3) pastikan penyimpanan otomatis bekerja di setiap titik aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain absen 2 hari, alih-alih memutus rantai hadiah kembali ke nol, gim memberi bonus istirahat kecil berupa pengganda XP 1,5 kali selama 3 misi pertama saat kembali. Hasilnya pemain merasa disambut bukan dihukum. Latihan: ubah 1 mekanisme berbasis hukuman absen menjadi insentif kembali yang ramah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnosis klinis kecanduan gim atau intervensi kesehatan mental (ranah Bidang 05 dan Bidang 12).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip kepuasan intrinsik Bab 5.A dan retensi jangka panjang sehat Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengikat pemain memakai penalti penghangusan progres jika melewatkan satu hari masuk sehingga menimbulkan stres dan pengunduran diri permanen.</p>
  </details>
  <details>
  <summary><h3>E. Desain Nilai Ulang (Replayability) Tanpa Inflasi Konten</h3></summary>
  <p><strong>Catatan:</strong> Memperpanjang daya hidup permainan dengan variasi keputusan strategis dan tantangan opsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan lapisan variasi seperti pengubah aturan (modifiers), mode tantangan harian, dan kombinasi pembangunan karakter.</p>
  <h4>Poin bahasan</h4><p>Teknik membangun nilai ulang hemat aset melalui kombinasi acak peta modular, opsi gaya bermain berbeda, dan target kecepatan (speedrun); perbedaan replayability organik dengan pengulangan paksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Replayability adalah kualitas desain yang membuat pengalaman mengulang permainan dari awal atau memainkan ulang level tetap terasa segar dan menantang (Rogers, 2014; Koster, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menambahkan nilai ulang: (1) rancang minimal 2 gaya bermain kontras dengan mekanika inti yang sama, (2) tambahkan pilihan pengubah kesulitan opsional (misalnya musuh lebih cepat atau nyawa terbatas), (3) sediakan pencatat rekor pribadi lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gim aksi indie berdurasi 2 jam mampu dimainkan selama 20 jam karena pemain dapat membuka 3 karakter berbeda serta tantangan harian dengan 1 aturan acak (misalnya gravitasi rendah atau amunisi terbatas). Latihan: rancang 2 modifier tantangan opsional yang mampu mengubah taktik pada level yang sudah ada.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan algoritma generasi dunia prosedural tingkat lanjut secara kode (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menutup blok ekonomi dan keberlanjutan konten sebelum melangkah ke metrik analitik retensi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim durasi main panjang dengan memperbanyak misi ambil-antar berulang (fetch quest) yang tidak memberi variasi keputusan baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Metrik Retensi, Analitik Desain, dan Iterasi Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan perilaku nyata ribuan pemain ke dalam metrik kunci yang dapat ditindaklanjuti untuk memperbaiki onboarding, keseimbangan, dan aliran sesi.</p>
  <details>
  <summary><h3>A. Memahami Retention Rate: D1, D7, dan D30</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa berhasil permainan mengikat pemain untuk kembali dari hari ke hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung retensi D1, D7, dan D30 serta rasio lengket D7 terhadap D1 dari data kohort pemain baru.</p>
  <h4>Poin bahasan</h4><p>Definisi klasik kohort retensi hari pertama (D1), hari ketujuh (D7), dan hari ketiga puluh (D30); apa yang diungkap masing-masing angka terhadap kualitas bagian gim tertentu (D1 mencerminkan onboarding dan core loop, D7 mencerminkan progresi dan meta-loop, D30 mencerminkan kedalaman konten dan komunitas).</p>
  <h4>Definisi &amp; notasi</h4><p>Retensi hari ke-N (DN) adalah persentase pemain dari suatu kelompok pasang baru (kohort hari 0) yang kembali aktif bermain tepat pada hari ke-N (Schreiber dan Romero, 2021; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: DN = (Jumlah pemain kohort aktif di hari ke-N dibagi Jumlah pemain kohort hari 0) × 100%. Rasio lengket menengah dapat ditinjau melalui D7 dibagi D1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10.000 pemain baru pada hari 0, sebanyak 3.800 kembali pada hari ke-1, 1.600 pada hari ke-7, dan 600 pada hari ke-30. Hasilnya: D1 = 38,0%, D7 = 16,0%, D30 = 6,0%, serta rasio D7/D1 = 1.600 / 3.800 = 42,1%. Jika D1 rendah tetapi rasio D7/D1 tinggi, masalah utama biasanya ada di pengenalan awal, bukan pada kualitas konten menengah. Latihan: hitung D1, D7, dan rasio D7/D1 untuk kohort 5.000 pemain dengan 1.500 aktif D1 dan 450 aktif D7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instalasi SDK analitik pihak ketiga atau desain pipa data ETL di awan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas mikro-loop Bab 4.A dan onboarding Bab 5.C dengan pengukuran objektif pascapengujian.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mendongkrak angka D30 dengan menambah puluhan acara akhir padahal 70% pemain bahkan tidak bertahan melewati 10 menit pertama (D1 rendah).</p>
  </details>
  <details>
  <summary><h3>B. Analisis Corong (Funnel) dan Titik Rontok Level</h3></summary>
  <p><strong>Catatan:</strong> Menemukan tahap spesifik tempat sebagian besar pemain berhenti bermain atau menyerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel corong progres langkah demi langkah untuk memprioritaskan perbaikan pada titik kebocoran terbesar.</p>
  <h4>Poin bahasan</h4><p>Definisi funnel dari instalasi, tutorial selesai, level 1 selesai, hingga level 5; perbedaan penurunan alami bertahap dengan jurang rontok tajam akibat lonjakan kesulitan atau bug; teknik membandingkan waktu penyelesaian rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Funnel analysis melacak persentase pemain yang berhasil melewati serangkaian tonggak berurutan guna menemukan titik keluar terbesar (drop-off point) dalam perjalanan bermain (Fullerton, 2018; Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosis funnel: (1) urutkan 6 sampai 10 tonggak awal permainan, (2) hitung persentase lolos dari tonggak sebelumnya ke tonggak berikutnya, (3) sorot satu langkah dengan penurunan terbesar yang tidak wajar, (4) periksa rekaman atau lakukan uji main terarah pada level tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 92% pemain menyelesaikan tutorial, 88% melewati level 1, 85% melewati level 2, namun hanya 48% yang melewati level 3, maka terjadi penurunan tajam 37 poin di level 3. Fokus seluruh energi revisi desain pada level 3 sebelum menyentuh level 4 ke atas. Latihan: identifikasi titik rontok prioritas dari tabel 5 level hipotetis buatan sendiri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelacakan atribusi iklan komersial atau optimasi harga perolehan pengguna (CPI).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan analisis kesulitan dan checkpoint Bab 5.E serta pengujian kualitatif langsung di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merombak seluruh desain gim dari awal padahal kebocoran retensi disebabkan satu teka-teki tak terbaca pada 5 menit pertama.</p>
  </details>
  <details>
  <summary><h3>C. Durasi Sesi, Frekuensi Main, dan Keterlibatan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kualitas ritme bermain harian untuk memastikan kesesuaian dengan platform sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kombinasi metrik rata-rata durasi sesi (session length) dan jumlah sesi per hari secara kontekstual.</p>
  <h4>Poin bahasan</h4><p>Interpretasi berbeda antara sesi panjang pada gim PC dibanding sesi pendek sering pada gim seluler; risiko salah baca jika sesi panjang ternyata disebabkan pemain tersesat atau gagal berulang di satu level.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi sesi adalah rata-rata waktu aktif pemain dari membuka hingga menutup permainan dalam satu kali duduk, sedangkan frekuensi sesi menghitung jumlah bukaan per pengguna aktif harian (Rogers, 2014; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi konteks: selalu pasangkan durasi sesi dengan rasio penyelesaian tujuan. Sesi 25 menit dengan 0 level selesai menandakan pemain buntu atau kesulitan berlebihan, bukan tanda keterlibatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim teka-teki kasual dengan rata-rata durasi sesi 8 menit dan 3 sesi per hari (total 24 menit/hari) menunjukkan kecocokan sangat baik dengan ritme istirahat singkat pemain seluler. Jika tiba-tiba durasi sesi melonjak menjadi 18 menit tetapi jumlah level selesai turun, periksa lonjakan frustrasi. Latihan: tentukan rentang target durasi dan frekuensi sesi untuk gim aksi seluler Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi konsumsi baterai atau pengukuran frame rate GPU per perangkat (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menguji secara nyata asumsi sinkronisasi durasi sesi dari Bab 4.B dan Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap durasi sesi lebih panjang selalu berarti pengalaman lebih baik tanpa memeriksa kemajuan penyelesaian tujuan pemain.</p>
  </details>
  <details>
  <summary><h3>D. Peta Panas (Heatmap) Kematian dan Navigasi Ruang</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan lokasi fisik paling sering terjadi kekalahan, kemacetan, atau eksplorasi sepi di dalam level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca pola klaster pada peta panas kematian untuk membedakan desain tantangan terarah dari cacat level.</p>
  <h4>Poin bahasan</h4><p>Cara memanfaatkan koordinat kematian dan jalur jalan pemain di atas denah peta; membedakan klaster wajar di depan bos dibanding klaster tak wajar di jurang awal atau sudut buntu; pemanfaatan data untuk merapikan penempatan checkpoint.</p>
  <h4>Definisi &amp; notasi</h4><p>Heatmap adalah visualisasi distribusi spasial dari kejadian berulang seperti titik kematian, serangan, atau pergerakan pemain di atas tata ruang level (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis spasial: (1) tandai semua titik kematian pada satu putaran pengujian 20 pemain, (2) cari area dengan kepadatan titik tinggi di luar pertemuan utama, (3) periksa apakah kamera, pencahayaan, atau metrik celah lompatan di titik itu tidak adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 14 dari 20 pemain mati tepat di satu lompatan mudah pada menit kedua level 1, kemungkinan besar jarak celah melampaui batas aman metrik lompatan atau warna lantai membingungkan dengan latar belakang. Latihan: gambarkan 1 skenario perbaikan tata ruang berdasarkan klaster kematian di tikungan buta.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan alat perekam telemetri heatmap di Unity (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan hasil data ruang ke pemeriksaan metrik lompatan Bab 8.B dan keterbacaan aksi Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh rintangan di titik klaster kematian padahal beberapa titik tersebut memang dirancang sebagai puncak tantangan yang adil.</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan Data Kuantitatif dengan Wawasan Kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa angka menunjukkan di mana masalah terjadi, sedangkan pengamatan manusia menjelaskan mengapa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang siklus iterasi gabungan yang memakai data analitik untuk memilih fokus dan uji main langsung untuk menemukan akar penyebab.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan angka murni yang tidak menangkap ekspresi bingung atau niat pemain; sinergi antara funnel/heatmap dan observasi playtest tatap muka; menghindari kesimpulan keliru akibat korelasi semu.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi berbasis bukti ganda memadukan data kuantitatif (skala besar untuk mengetahui lokasi dan besaran masalah) dengan temuan kualitatif (observasi langsung untuk memahami penyebab psikologisnya) (Fullerton, 2018; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur siklus perbaikan 4 langkah: (1) temukan titik turun terbesar dari funnel atau data balance, (2) buat 2 dugaan penyebab, (3) amati 3 sampai 5 pemain nyata di titik tersebut tanpa memberi tahu cara melewatinya, (4) terapkan satu revisi tepat sasaran lalu ukur ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Data menunjukkan 40% pemain menutup aplikasi saat masuk layar bengkel senjata. Angka itu tidak menjelaskan alasannya. Setelah mengamati 4 pemain langsung, terlihat mereka tidak sadar tombol rakit harus digeser ke bawah karena tertutup tepi layar. Solusinya cukup memperbaiki tata letak gulir. Latihan: tuliskan 1 pertanyaan kualitatif untuk mendampingi masing-masing metrik D1 dan funnel level 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode penelitian UX formal aplikasi non-gim seperti SUS atau kuesioner korporat (Buku 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju prosedur pelaksanaan playtesting sistematis pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan desain besar semata dari angka grafik tanpa pernah melihat satu pun pemain nyata menghadapi layar permainan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Desain Multipemain, Sosial, dan Ekosistem Komunitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip dasar merancang interaksi antar-pemain, baik kompetitif maupun kooperatif, termasuk pengelolaan keadilan awal pertandingan dan pencegahan perilaku toksik.</p>
  <details>
  <summary><h3>A. Desain Kompetitif versus Kooperatif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur ketegangan dan imbalan saat pemain saling melawan dibanding bekerja sama melawan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan mekanika saling ketergantungan yang mendorong kerja sama nyata pada gim kooperatif atau persaingan sehat pada mode lawan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tujuan menang bersama versus menang tunggal; cara mencegah satu pemain ahli mendominasi seluruh tugas dalam gim kooperatif (masalah quarterbacking); peran informasi asimetris untuk mempererat komunikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain kooperatif menuntut ketergantungan positif di mana setiap pemain memiliki peran saling melengkapi sehingga kemenangan tim lebih mudah dicapai lewat kolaborasi dibanding aksi tunggal (Fullerton, 2018; Salen dan Zimmerman, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan peran tim: (1) pisahkan informasi atau alat kerja sehingga tidak ada satu orang yang dapat melakukan semuanya sendirian, (2) berikan ruang komunikasi cepat melalui penanda visual (ping), (3) sediakan tujuan bersama yang jelas dan terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gim kooperatif memadamkan kebakaran, satu pemain memegang selang air jarak jauh, sementara pemain kedua membuka pintu dan memindahkan warga terjebak. Keduanya harus berkoordinasi waktu agar misi berhasil. Latihan: rancang 2 peran saling bergantung untuk gim kooperatif memasak atau pertahanan benteng.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol jaringan sinkronisasi posisi klien-server atau kompensasi lag (bidang Jaringan Komputer dan Buku 19).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan estetika Fellowship dan Challenge pada Bab 2.C dengan struktur konflik multipemain.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua pemain ke satu peta tanpa ketergantungan mekanis sehingga keduanya tetap bermain sendiri-sendiri seolah mode solo.</p>
  </details>
  <details>
  <summary><h3>B. Keadilan Pertandingan dan Desain Matchmaking Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemain berhadapan dengan lawan atau tantangan yang sepadan dengan tingkat kemampuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip dasar peringkat keterampilan (MMR) dan perlindungan pemain baru dari pertemuan melawan pemain veteran.</p>
  <h4>Poin bahasan</h4><p>Bahaya pemain pemula langsung dikalahkan pemain berpengalaman pada tiga pertandingan pertama; konsep peringkat keterampilan dasar versus level akun; cara menjaga waktu tunggu antrean tetap singkat bagi gim indie berukuran komunitas kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Matchmaking berbasis keterampilan berusaha memasangkan pemain dengan tingkat penguasaan setara sehingga peluang menang rata-rata mendekati seimbang dan pertandingan tetap menegangkan (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengamanan komunitas kecil: (1) beri pertandingan pemanasan melawan bot terkalibrasi pada 2 sampai 3 sesi perdana bila jumlah pemain daring rendah, (2) sediakan lobi kode ruang agar pemain dapat bermain langsung bersama teman, (3) hindari terlalu banyak mode permainan terpisah yang memecah populasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim strategi multipemain indie yang memiliki 200 pemain aktif sekaligus sebaiknya hanya membuka 1 mode antrean utama dan 1 mode ruang teman, bukan 6 mode berbeda yang membuat waktu tunggu melampaui 5 menit. Latihan: tentukan solusi desain agar pemain baru tidak langsung bertemu pemain peringkat atas pada hari pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus statistik Elo atau Glicko-2 tingkat riset maupun infrastruktur peladen daerah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keseimbangan asimetris Bab 12.B dan perlindungan frustrasi awal Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Memecah komunitas kecil ke terlalu banyak mode permainan sekaligus hingga setiap ruang antrean sepi tak berpenghuni.</p>
  </details>
  <details>
  <summary><h3>C. Ekonomi Sosial, Guild, dan Berbagi Sumber Daya</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan interaksi kelompok kecil untuk memperkuat keterikatan sosial tanpa memicu ketidakseimbangan ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme hadiah kelompok, bantuan antar-teman, dan batasan transfer sumber daya untuk mencegah eksploitasi akun ganda.</p>
  <h4>Poin bahasan</h4><p>Manfaat klan atau kelompok kecil dalam menumbuhkan rasa memiliki; fitur saling mengirim bantuan kecil harian; risiko akun ternak (smurf/alt account) yang merusak keseimbangan faucet-sink jika transfer bebas dibuka tanpa batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi sosial ekonomi menghubungkan kemajuan pemain dengan aktivitas kelompok melalui saling bantu, misi bersama, atau kontribusi pencapaian kolektif (Deterding et al., 2011; Adams dan Dormans, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan transfer: (1) utamakan hadiah bersama yang dihasilkan dari bermain aktif alih-alih kiriman koin bebas, (2) batasi nilai harian bantuan antar-pemain agar tidak meruntuhkan time-to-earn utama, (3) berikan imbalan kosmetik dan kebanggaan kelompok.</p>
  <h4>Contoh &amp; latihan</h4><p>Fitur menyumbangkan 5 poin energi gratis per hari kepada teman dan menyelesaikan misi kelompok mingguan untuk patung desa bersama meningkatkan kebersamaan tanpa menciptakan pasar gelap item. Latihan: rancang 1 aktivitas kelompok mingguan yang tahan terhadap eksploitasi akun ganda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur perdagangan daring berbasis lelang global atau pengamanan transaksi pembayaran antar-pengguna.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pengendalian faucet-sink Bab 11.A dan meta-loop jangka panjang Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Membuka fitur kirim mata uang tanpa batas di antara pemain hingga pasar internal hancur oleh akun otomatis.</p>
  </details>
  <details>
  <summary><h3>D. Mencegah Perilaku Toksik Lewat Desain Aturan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi peluang konflik emosional antar-pemain sejak dari struktur komunikasi dan aturan pertandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan mekanisme komunikasi non-verbal (ping), sistem apresiasi positif, dan isolasi pemicu saling menyalahkan.</p>
  <h4>Poin bahasan</h4><p>Sumber umum perilaku toksik seperti waktu tunggu pasif, ketergantungan penuh tanpa jalan keluar, dan obrolan teks bebas tanpa filter; keunggulan sistem penanda cepat (smart ping); memberi penghargaan pada perilaku suportif.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain anti-toksik proaktif memanfaatkan struktur aturan dan saluran komunikasi untuk mencegah gesekan sosial merusak sebelum membutuhkan sanksi moderasi (Schell, 2019; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan berbasis desain: (1) sediakan tombol penanda cepat kontekstual (misalnya Tolong, Bahaya, Menuju Sini) agar pemain kooperatif tak perlu mengetik saat panik, (2) jangan memunculkan papan statistik yang mempermalukan satu pemain terlemah secara berlebihan, (3) beri insentif apresiasi antar-rekan pascapertandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih membuka obrolan teks bebas lintas tim pada gim kartu cepat seluler, desainer menyediakan 6 stiker ekspresi ramah dan tombol bisukan (mute) sekali ketuk. Hasilnya suasana bermain jauh lebih bersahabat dan biaya moderasi turun drastis. Latihan: identifikasi 1 pemicu saling menyalahkan pada gim tim dan usulkan perbaikan desain aturannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan algoritma moderasi bahasa alami otomatis atau kebijakan hukum privasi pesan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pengalaman Fellowship sehat Bab 2.C dan prinsip kenyamanan pengguna pada Bab 9.F.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan aturan larangan kata di syarat penggunaan tanpa mengubah mekanika pemicu frustrasi sosial di dalam permainan.</p>
  </details>
  <details>
  <summary><h3>E. Peran Konten Buatan Komunitas dan Nilai Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Membuka peluang bagi pemain kreatif membuat variasi tantangan sendiri yang memperkaya ekosistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang batas sistem sederhana untuk editor level atau fitur berbagi kode tantangan bagi gim indie.</p>
  <h4>Poin bahasan</h4><p>Kekuatan keterlibatan saat pemain berubah peran dari penikmat menjadi pembuat tantangan; contoh sederhana berupa berbagi benih peta (map seed) atau kode teka-teki; syarat kestabilan aturan agar karya pemain tidak rusak saat ada pembaruan kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>User-generated content (UGC) adalah konten tantangan, peta, atau aturan tambahan yang dibuat dan dibagikan oleh pemain menggunakan alat atau parameter yang disediakan permainan (Koster, 2013; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memulai UGC ramah anggaran: (1) mulai dari berbagi kode konfigurasi atau benih peta acak, (2) sediakan uji otomatis agar pembuat wajib menamatkan level buatannya sendiri sebelum dapat dibagikan, (3) berikan fitur kurasi pilihan komunitas mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim teka-teki ubin indie, pemain dapat menyusun tata letak 8×8 memakai alat internal sederhana, mengujinya hingga tamat sekali, lalu membagikan tautan kode pendek untuk dimainkan teman. Latihan: usulkan 1 bentuk fitur berbagi buatan pemain yang realistis bagi tim 2 sampai 3 orang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangunan pasar jual-beli modifikasi berbayar atau sistem peninjauan hak cipta berkala.</p>
  <h4>Keterkaitan</h4><p>Menyambung prinsip replayability Bab 13.E dan menjadi penutup cakupan sistem sosial sebelum masuk ke protokol Playtesting di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merancang editor level raksasa yang penuh fitur sebelum mekanika inti dan level utama permainan sendiri terbukti menyenangkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Playtesting Terstruktur dan Iterasi Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pelaksanaan uji main yang bebas bias dari prototipe kertas hingga uji tertutup, termasuk cara mengamati perilaku nyata, mencatat masalah, dan menentukan prioritas revisi.</p>
  <details>
  <summary><h3>A. Tahapan Prototipe: Kertas, Digital Kasar, hingga Alpha</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat ketelitian prototipe yang paling hemat waktu untuk menjawab satu pertanyaan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun prototipe tercepat yang dapat menguji asumsi utama sebelum menghabiskan waktu pada aset visual.</p>
  <h4>Poin bahasan</h4><p>Fungsi prototipe kertas untuk menguji aturan giliran, ekonomi, dan peluang; prototipe kotak abu-abu (greybox) untuk menguji lompatan, rasa gerak, dan navigasi ruang; bahaya memoles visual terlalu dini pada mekanika yang masih belum teruji.</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe adalah versi percobaan paling sederhana yang dibangun khusus untuk menjawab satu pertanyaan desain atau risiko teknis spesifik dengan biaya serendah mungkin (Fullerton, 2018; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memilih prototipe: (1) tuliskan satu pertanyaan terpenting yang ingin diuji, (2) pilih media tercepat yang tetap merepresentasikan inti pertanyaan itu (kertas, lembar lajur, atau blok abu-abu), (3) buang atau revisi prototipe tanpa rasa sayang bila hipotesis terbukti gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji apakah mekanika risiko-imbalan kartu penjelajah terasa menegangkan, tim memotong 30 kartu kertas bertuliskan angka dalam 1 jam dan memainkannya 4 putaran bersama teman. Tidak perlu menunggu satu gambar karakter selesai. Latihan: tentukan bentuk prototipe tercepat untuk menguji mekanika pertarungan giliran baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi proyek Unity atau teknik penulisan kode prototipe C# cepat (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung pendekatan playcentric Bab 1.C dan menjadi input utama pelaksanaan sesi uji di Subbab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan dua bulan menggambar ilustrasi halus dan animasi hanya untuk menemukan bahwa aturan dasarnya tidak menyenangkan saat pertama kali dimainkan.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Jumlah Penguji dan Probabilitas Temuan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa banyak penguji yang dibutuhkan dalam satu putaran evaluasi agar masalah kritis segera terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan model deteksi masalah sederhana untuk menjadwalkan putaran uji kecil yang berulang dibanding satu uji besar di akhir.</p>
  <h4>Poin bahasan</h4><p>Perbandingan satu sesi besar 20 orang versus empat sesi kecil masing-masing 5 orang; peluang menemukan cacat besar berfrekuensi sedang (30%); mengapa keragaman penguji jauh lebih penting dibanding mengulang teman dekat yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk masalah desain yang dialami proporsi q dari pemain, peluang menemukannya pada minimal 1 dari n penguji independen adalah P(ditemukan) = 1 - (1 - q) pangkat n (Fullerton, 2018; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perencanaan putaran: jalankan pengujian dalam gelombang kecil berisi 5 orang baru per iterasi, perbaiki temuan besar di antara gelombang, lalu uji ulang dengan kelompok penguji segar untuk memastikan revisi benar-benar tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk masalah keterbacaan atau mekanika dengan probabilitas muncul q = 30% (0,30) per penguji: pada n = 3 peluang ditemukan = 65,7%; pada n = 5 peluang = 83,2%; pada n = 8 peluang = 94,2%; dan pada n = 10 peluang = 97,2%. Lima penguji per gelombang sudah sangat efisien untuk menangkap sebagian besar hambatan utama. Latihan: hitung peluang menemukan masalah berfrekuensi 25% pada 5 dan 8 penguji.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan ukuran sampel uji klinis atau survei nasional skala ribuan responden.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip efisiensi iterasi data Bab 14.E dan memandu pengorganisasian sesi observasi Subbab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan uji main sampai akhir proyek lalu mengundang 30 penguji sekaligus padahal waktu tersisa tidak cukup untuk merombak mekanika inti.</p>
  </details>
  <details>
  <summary><h3>C. Protokol Observasi Diam dan Pengendalian Bias Desainer</h3></summary>
  <p><strong>Catatan:</strong> Menghindari campur tangan lisan yang merusak keaslian hasil saat pemain sedang mencoba permainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan observasi tenang, teknik berpikir keras (think-aloud) ringan, dan pencatatan perilaku objektif.</p>
  <h4>Poin bahasan</h4><p>Mengapa desainer dilarang membela diri atau menjelaskan cara main saat penguji bingung; perbedaan apa yang dikatakan penguji (opini) dengan apa yang dilakukan penguji (perilaku nyata); cara memandu awal sesi agar penguji merasa aman memberi kritik jujur.</p>
  <h4>Definisi &amp; notasi</h4><p>Observasi netral adalah praktik mencatat tindakan, ekspresi, dan jeda kebingungan pemain secara objektif tanpa memberi petunjuk solusi maupun mempertahankan rancangan selama pengujian berlangsung (Fullerton, 2018; Norman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sesi 30 menit: (1) sambut penguji dan tekankan bahwa yang diuji adalah gim bukan kepintaran pemain, (2) minta penguji bermain sambil mengucapkan pikiran secukupnya, (3) catat detik dan lokasi setiap kebingungan atau kesalahan berulang tanpa menyela, (4) lakukan tanya jawab terbuka hanya setelah sesi bermain berakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika penguji berjalan melewati pintu kunci tiga kali tanpa sadar, desainer diam dan mencatat menit ke-4:20 penguji gagal melihat penanda pintu. Setelah sesi selesai, barulah ditanyakan apa yang menarik perhatiannya di ruangan itu. Latihan: susun 3 kalimat pembuka netral untuk menenangkan penguji baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelaksanaan laboratorium pelacakan mata atau wawancara mendalam UX produk komersial umum (Buku 15).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keterampilan diagnosis frustrasi Bab 5.E dan menghasilkan bahan mentah untuk triase temuan Subbab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil alih tetikus atau menjelaskan rahasia level di tengah sesi karena tak tahan melihat penguji salah jalan.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat, Mengelompokkan, dan Triase Temuan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah puluhan catatan pengamatan mentah menjadi daftar perbaikan terurut berdasarkan dampak dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks prioritas (severity vs effort) agar tim kecil selalu memperbaiki masalah paling genting terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan catatan menjadi masalah kejelasan (UI/visual), kesulitan (balance), kendali (game feel), atau bug teknis; membedakan masalah berfrekuensi luas dari selera pribadi satu orang; skala prioritas kritis, penting, dan opsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Triase playtest adalah penyaringan seluruh temuan uji main ke dalam kategori keparahan dan frekuensi agar revisi terfokus pada hambatan yang paling merusak pengalaman pemain (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah triase 4 kolom: catat (1) deskripsi kejadian objektif, (2) berapa penguji yang mengalami, (3) perkiraan tingkat dampak (memblokir maju, merusak rasa, kosmetik), dan (4) satu opsi solusi paling sederhana untuk diuji di iterasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 12 catatan uji main, temuan 4 dari 5 pemain gagal menemukan tombol ganti senjata mendapat prioritas kritis (dampak tinggi, usaha kecil). Sementara saran 1 pemain mengubah warna topi karakter ke biru masuk daftar opsional. Latihan: urutkan 4 contoh temuan hipotetis memakai kategori kritis, penting, dan opsional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan pelacak bug jaringan enterprise atau manajemen sprint scrum perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data kualitatif uji main dengan penyesuaian angka pada Bab 12 dan pelacakan revisi di GDD Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung merombak fitur besar hanya karena satu saran vokal dari seorang penguji tanpa memeriksa apakah penguji lain mengalami hal yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Uji Validasi Revisi dan Penghentian Iterasi</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan sebuah perbaikan benar-benar berhasil menyelesaikan masalah dan kapan waktu tepat mengunci fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria keluar (exit criteria) yang terukur agar tim terhindar dari lingkaran revisi tanpa akhir.</p>
  <h4>Poin bahasan</h4><p>Risiko mengubah terlalu banyak variabel sekaligus sehingga tidak tahu mana yang berhasil; uji regresi sederhana untuk memastikan perbaikan tak memicu masalah baru; penetapan tonggak beku fitur (feature freeze) menuju tahap produksi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Exit criteria adalah tolok ukur objektif yang menyatakan sebuah mekanika atau level sudah memenuhi standar mutu minimum sehingga siap dibekukan dan diproduksi penuh (Fullerton, 2018; Schell, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi: (1) pastikan tidak ada masalah kritis yang dialami mayoritas penguji segar, (2) verifikasi bahwa durasi penyelesaian level dan target emosi utama tercapai pada minimal 4 dari 5 penguji baru, (3) catat keputusan akhir di dokumen desain dan hentikan penambahan mekanika baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutorial awal dinyatakan lulus bila minimal 4 dari 5 penguji baru mampu menyelesaikan level pengenalan dalam waktu di bawah 3 menit tanpa satu pun pertanyaan lisan kepada pengamat. Setelah tercapai, tim berpindah memoles level berikutnya. Latihan: tulis 2 kriteria keluar objektif untuk sebuah arena pertarungan bos pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol jaminan mutu (QA) perangkat keras lintas ratusan model ponsel Android (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus uji main iteratif sebelum masuk ke penulisan dokumentasi desain bersih pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Terus mengotak-atik angka dan menambah ide fitur baru di minggu terakhir hingga proyek tak pernah sempat dirilis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dokumentasi Desain (GDD) dan Komunikasi Tim</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah cara menulis dokumentasi desain yang ringkas, hidup, dan mudah dipakai pemrogram maupun seniman tanpa jatuh pada jebakan dokumen raksasa yang tak pernah dibaca.</p>
  <details>
  <summary><h3>A. Dari GDD Raksasa Menuju Dokumen Hidup Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kebiasaan menulis ratusan halaman teori kaku menjadi dokumen kerja modular yang selalu mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur Game Design Document (GDD) satu halaman (one-pager) dan modul per fitur yang ringkas.</p>
  <h4>Poin bahasan</h4><p>Mengapa dokumen raksasa 200 halaman cepat usang di proyek iteratif; fungsi one-page design untuk menyamakan visi awal seluruh tim; pemisahan dokumen visi tingkat tinggi dari tabel parameter angka aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen hidup (living document) adalah panduan desain ringkas yang diperbarui setiap kali hasil prototipe atau playtesting menggeser aturan, sehingga selalu mencerminkan kondisi permainan sebenarnya (Rogers, 2014; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menyusun one-pager: cantumkan (1) judul dan premis satu kalimat, (2) dua estetika target MDA, (3) sketsa mikro-loop, (4) batas cakupan dan daftar fitur tidak dikerjakan, (5) platform sasaran dan durasi sesi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio indie 3 orang menjaga 1 halaman visi proyek sebagai acuan rapat mingguan serta 1 lembar lajur terpisah berisi seluruh tabel angka HP musuh, harga item, dan kurva XP agar mudah diubah bersama. Latihan: rangkum konsep gim pribadi Anda ke dalam format one-page design maksimal 350 kata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen kontrak kerja penerbit atau dokumentasi arsitektur kode UML tingkat rekayasa perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin komunikasi peran Bab 1.B dan merangkum seluruh komponen MDA, loop, serta ekonomi dari bab-bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menulis dokumen desain raksasa sebelum membuat satu pun prototipe lalu membiarkannya usang karena tidak ada anggota tim yang sempat membacanya.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Spesifikasi Mekanika yang Dapat Diuji</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kalimat deskripsi kreatif menjadi aturan teknis jelas beserta kasus tepi (edge cases).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun spesifikasi fitur menggunakan daftar status, input, perubahan angka, dan kondisi pengecualian yang terukur.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kalimat rasa dengan spesifikasi aturan; pentingnya mencantumkan kondisi batas seperti apa yang terjadi saat stamina habis di tengah animasi atau inventaris penuh saat mengambil hadiah; keterkaitan langsung dengan proses uji QA.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi desain yang dapat diuji (testable specification) adalah rincian mekanika yang dapat langsung diverifikasi kebenarannya oleh pemrogram maupun penguji melalui kriteria ya atau tidak (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan spesifikasi: (1) definisikan pemicu dan syarat awal, (2) tuliskan langkah perubahan status beserta angka dasar, (3) cantumkan minimal 2 kasus tepi dan perilaku sistem yang diharapkan, (4) hindari kata sifat kabur seperti cepat atau kuat tanpa nilai.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menulis karakter dapat lari cepat, tuliskan: menahan tombol Lari menaikkan kecepatan gerak dari 4 menjadi 7 unit/detik sambil mengurangi stamina 20 poin/detik. Kasus tepi: saat stamina mencapai 0, kecepatan kembali ke 4 unit/detik dan pemain harus menunggu stamina pulih di atas 25 poin sebelum bisa lari lagi. Latihan: tulis spesifikasi beserta 2 kasus tepi untuk aksi menghindar berguling.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan skrip pengujian otomatis unit test dalam C# (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan mekanika Bab 2.A dengan alur implementasi praktis bagi pemrogram.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan ide lisan tanpa spesifikasi kasus tepi sehingga pemrogram terpaksa menebak perilaku aturan saat terjadi benturan aksi.</p>
  </details>
  <details>
  <summary><h3>C. Diagram Alur Loop, Peta Sistem, dan Lembar Lajur Angka</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan representasi visual dan tabel terstruktur agar seluruh tim memahami sistem dalam sekejap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format visualisasi tepat untuk menggambarkan diagram loop, alur layar, dan tabel penyeimbangan ekonomi.</p>
  <h4>Poin bahasan</h4><p>Kegunaan diagram panah sederhana untuk loop dan sink-faucet; peta perpindahan layar (UI flow) agar tidak ada layar buntu; pemisahan seluruh angka parameter ke dalam lembar lajur terpusat agar dapat disetel tanpa menyusun ulang cerita.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar lajur penyeimbangan (balancing spreadsheet) adalah tabel kalkulasi terpusat tempat desainer menguji rumus kurva XP, DPS, TTK, dan aliran ekonomi sebelum memasukkannya ke mesin gim (Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah organisasi angka: (1) kelompokkan variabel konstan di satu kolom khusus berwarna, (2) bangun kolom perhitungan turunan seperti TTK dan TTE memakai rumus otomatis, (3) tinjau grafik pertumbuhan untuk menangkap lonjakan mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengubah nilai HP musuh dasar dari 100 ke 120 pada satu sel lembar lajur, seluruh estimasi waktu pertempuran dan total XP yang dibutuhkan untuk naik tingkat otomatis terhitung ulang dalam hitungan detik. Latihan: buat kerangka 5 kolom tabel perbandingan senjata sederhana yang memuat kolom turunan DPS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak sistem desain komponen UI figma atau gaya warna grafis (Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung rumus pertumbuhan Bab 7, ekonomi Bab 11, dan keseimbangan pertarungan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyebar angka penting permainan di dalam puluhan paragraf teks terpisah sehingga tidak pernah disinkronkan saat terjadi revisi keseimbangan.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Visual untuk Seniman dan Penata Suara</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan kebutuhan atmosfer, keterbacaan aksi, dan prioritas visual dengan bahasa yang dimengerti tim seni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun brief aset ringkas berisi fungsi mekanis, kebutuhan kontras, dan referensi suasana tanpa membatasi kreativitas teknis.</p>
  <h4>Poin bahasan</h4><p>Mengapa seniman perlu tahu fungsi mekanis sebuah objek sebelum menggambarnya; pentingnya ukuran relatif, siluet terbaca, dan pembagian warna aman versus bahaya; brief bunyi berdasarkan peristiwa aksi dan intensitas emosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Brief aset lintas disiplin menerjemahkan kebutuhan keterbacaan mekanika dan target estetika menjadi panduan praktis bagi seniman visual maupun penata suara (Schell, 2019; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan brief aset: (1) sebutkan peran objek di dalam permainan, (2) tetapkan ukuran atau proporsi acuan serta sudut kamera, (3) jelaskan sifat keterbacaan penting (misalnya kontras tinggi dari lantai), (4) sertakan referensi suasana dan batas durasi animasi bila terkait serangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk musuh penyerbu, brief mencantumkan: harus memiliki siluet bahu lebar yang langsung terbedakan dari warga desa, animasi ancang-ancang 0,6 detik agar pemain sempat menghindar, dan bunyi langkah berat yang meningkat menjelang tubrukan. Latihan: susun brief aset 4 poin untuk sebuah peti harta rahasia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak ilustrasi digital, rigging karakter 3D, atau teknik mastering audio studio.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan prinsip keterbacaan visual Bab 8.A dan telegraf aksi Bab 9.B langsung ke alur kerja produksi.</p>
  <h4>Kesalahan umum</h4><p>Hanya memberikan daftar nama benda seperti buat pedang keren tanpa menyebut sudut kamera, peran mekanis, atau kebutuhan keterbacaan layar.</p>
  </details>
  <details>
  <summary><h3>E. Riwayat Perubahan Desain dan Disiplin Lingkup (Scope Control)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus produksi dengan mencatat alasan di balik setiap perubahan besar dan berani memangkas fitur berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan pemotongan lingkup (feature cut) secara sehat berdasarkan keterkaitan fitur dengan pilar estetika inti.</p>
  <h4>Poin bahasan</h4><p>Fenomena melebarnya fitur (feature creep) yang menenggelamkan studio indie; pentingnya changelog keputusan desain agar tim tidak terus mengulang perdebatan lama; membedakan fitur inti wajib (must-have) dari tambahan pascarilis.</p>
  <h4>Definisi &amp; notasi</h4><p>Scope control adalah disiplin menjaga daftar fitur permainan tetap sebanding dengan waktu, dana, dan tenaga tim dengan selalu memprioritaskan pilar pengalaman utama (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian lingkup: (1) setiap usulan fitur baru wajib menyebut satu pilar estetika yang diperkuat, (2) jika menambah fitur besar di tengah produksi, hapus atau tunda satu fitur setara agar jadwal tidak runtuh, (3) catat tanggal dan alasan tiap pemangkasan dalam log keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua bulan sebelum target rilis, tim bersepakat memotong fitur memancing dan memelihara hewan peliharaan karena tidak mendukung pilar inti penjelajahan teka-teki waktu, sehingga waktu tersisa cukup untuk memoles 12 level utama sampai tuntas. Latihan: evaluasi 5 fitur pada konsep gim Anda dan kelompokkan ke dalam wajib rilis versus pembaruan lanjutan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penganggaran gaji studio atau perancangan perjanjian hukum produksi penerbit.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan mentalitas produksi realistis menuju analisis studi kasus industri gim Indonesia di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Terus menerima setiap ide baru tanpa pernah memangkas satu pun fitur sehingga proyek mandek pada tahap 70% selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Proyek dan Konteks Industri Game Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh kerangka MDA, loop, progresi, balance, ekonomi, dan uji main ke dalam satu studi kasus perancangan utuh serta memetakan konteks nyata ekosistem pengembangan gim di Indonesia.</p>
  <details>
  <summary><h3>A. Ekosistem Game Indie dan Seluler di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Memahami lanskap peluang, karakteristik tim kecil, dan kekuatan unik pengembang gim lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kecocokan pilihan genre, platform sasaran, dan skala lingkup bagi pengembang indie maupun studio seluler Indonesia.</p>
  <h4>Poin bahasan</h4><p>Karakteristik pasar gim seluler besar di Asia Tenggara dibanding ceruk gim indie PC premium global; keunggulan kompetitif pengembang lokal seperti biaya produksi awal terjangkau, komunitas aktif, dan kekayaan tema cerita Nusantara; tantangan akses pendanaan dan jangkauan pemasaran internasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi produksi adaptif bagi studio berkembang menuntut pemilihan skala lingkup realistis, validasi prototipe dini, serta pembedaan tema yang kuat untuk menembus persaingan pasar global (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan posisi produk: (1) pilih platform utama sesuai target durasi sesi dan kapasitas pengujian, (2) tentukan apakah mengincar pasar lokal bervolume tinggi atau ceruk indie global, (3) pastikan mekanika inti sudah dapat dipahami dalam bahasa visual minim teks agar mudah dilokalkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio kecil beranggotakan 3 orang lebih realistis merilis gim teka-teki atmosferik PC berdurasi 2 sampai 3 jam dengan keunikan budaya lokal untuk pasar global dibanding bersaing langsung membuat gim penembak daring raksasa melawan studio ratusan orang. Latihan: pilih satu target platform dan tuliskan 2 keunggulan sekaligus 2 tantangan nyata bagi proyek Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan angka proyeksi pendapatan pasar tahunan atau statistik investasi terbaru yang sifatnya berubah cepat setiap tahun.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali bahasan platform Bab 4.E dan adaptasi tema lokal Nusantara pada Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kapasitas tim saat menetapkan ambisi genre hingga proyek habis tenaga sebelum mencapai tahap rilis.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 1: Merancang Gim Kasual Seluler Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan seluruh alat analisis buku untuk menyusun cetak biru lengkap satu konsep gim seluler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta MDA, tiga lapisan loop, kurva XP awal, dan model ekonomi sederhana untuk gim manajemen warung lokal.</p>
  <h4>Poin bahasan</h4><p>Penerapan estetika Challenge dan Fantasy sehari-hari; perancangan mikro-loop 20 detik melayani pesanan, loop sekunder 5 menit meningkatkan peralatan dapur, serta meta-loop membuka resep daerah Nusantara; audit faucet-sink awal dan monetisasi etis.</p>
  <h4>Definisi &amp; notasi</h4><p>Cetak biru konsep terpadu merangkum estetika sasaran, aturan inti, ritme waktu, angka ekonomi dasar, dan kriteria keberhasilan uji main dalam satu lembar acuan kerja (Hunicke et al., 2004; Schreiber dan Romero, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) kunci 2 estetika MDA dan 1 premis tema, (2) gambar mikro-loop di bawah 30 detik, (3) tetapkan 1 target TTE untuk peningkatan pertama (10 sampai 15 menit), (4) rancang 1 jalur monetisasi etis non-pay-to-win, (5) tentukan kriteria lulus D1 dan tutorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim kedai minuman tradisional, mikro-loop meracik bahan dalam 15 detik memberi 25 koin. Peningkatan teko pertama seharga 250 koin tercapai dalam 10 putaran (sekitar 3 menit), memberi kepuasan cepat di sesi perdana. Iklan opsional hanya muncul bila pemain memilih menggandakan pendapatan akhir hari. Latihan: lengkapi 1 meta-loop mingguan untuk konsep kedai minuman tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan skrip penyimpanan data Android atau pengunggahan toko Google Play (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Mendemonstrasikan sintesis praktis dari Bab 2, 4, 7, 11, dan 13 ke dalam satu produk utuh.</p>
  <h4>Kesalahan umum</h4><p>Menjejalkan terlalu banyak tombol menu dan sistem energi ketat yang langsung menghalangi pemain baru menikmati sesi pertama.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 2: Merancang Gim Indie PC Naratif-Taktis</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan disiplin desain pada proyek PC premium sekali beli berdurasi pendek namun berkesan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang keterpaduan ludonaratif, struktur peta hub-and-spoke, metrik ruang, dan keseimbangan pertarungan dasar.</p>
  <h4>Poin bahasan</h4><p>Penerapan estetika Discovery dan Narrative; pemanfaatan environmental storytelling untuk menekan biaya teks panjang; pemilihan struktur 1 hub desa menuju 4 area ringkas; penyeimbangan TTK dan kesulitan terarah tanpa grind berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Gim indie premium bertumpu pada kedalaman pengalaman yang padat, kejujuran nilai beli, serta identitas kreatif khas tanpa mengandalkan sistem penahan waktu harian (Schell, 2019; Juul, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) tetapkan durasi target 3 sampai 4 jam yang solid, (2) gunakan 3 kata kerja inti yang diolah dalam berbagai kombinasi tantangan level, (3) terapkan struktur cerita foldback untuk menjaga lingkup penulisan, (4) uji keseimbangan TTK tiap encounter kunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 4 area utama berdurasi masing-masing 45 menit ditambah 1 desa hub interaktif, pemain memperoleh perjalanan emosional utuh sepanjang 3 jam dengan tempo ketat, di mana setiap sudut memancarkan cerita lewat tata letak properti. Latihan: susun satu alur encounter pembuka lengkap dengan telegraf musuh dan jalur alternatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kampanye pendanaan publik (crowdfunding) atau pengelolaan halaman etalase toko PC.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kontras penerapan buku ini antara model seluler gratis dan model indie PC premium.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan perluasan peta buatan menjadi puluhan jam kosong demi mengejar anggapan durasi panjang sama dengan nilai beli tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Menuju Implementasi Teknis di Mesin Gim</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan serah terima mulus dari dokumen desain Buku 18 menuju produksi kode di Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun paket aset spesifikasi awal yang siap diterjemahkan menjadi prototipe digital di Unity atau mesin gim serupa.</p>
  <h4>Poin bahasan</h4><p>Daftar berkas serah terima minimal yaitu one-page design, diagram loop, lembar lajur parameter awal, spesifikasi kata kerja inti beserta kasus tepi, dan daftar aset prioritas greybox; menjaga komunikasi dua arah saat pemrogram menemukan kendala teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket serah terima desain (design handoff package) adalah kumpulan ringkas acuan aturan, angka awal, dan tujuan rasa yang memungkinkan proses pengodean segera dimulai tanpa tebak-tebakan (Fullerton, 2018; Rogers, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kesiapan handoff: (1) setiap parameter gerak dan tempur sudah memiliki angka awal, (2) metrik ukuran level sudah disepakati bersama, (3) prototipe awal terfokus hanya pada mikro-loop utama dalam bentuk blok abu-abu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum membuka mesin gim Unity, desainer menyerahkan 1 halaman visi, 1 lembar lajur berisi 12 variabel gerak dan TTK, serta sketsa 1 level uji 5 menit. Pemrogram langsung membangun prototipe bergerak pertama dalam beberapa hari. Latihan: susun daftar 10 variabel angka pertama yang wajib diserahkan sebelum mulai mengode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kelas MonoBehaviour, Prefab, atau arsitektur skrip C# di Unity yang menjadi wilayah penuh Buku 19.</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan operasional bersih langsung menuju Buku 19 (Unity: C# dan Game Development) pada rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung membuat proyek di mesin gim dengan halaman kosong tanpa menyepakati tujuan pengalaman dan parameter awal terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Mutu Akhir dan Langkah Belajar Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alat audit mandiri untuk menilai kelayakan sebuah konsep permainan sebelum memasuki produksi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan peninjauan akhir menyeluruh terhadap koherensi MDA, loop, progresi, keseimbangan, ekonomi, etika, dan hasil uji main.</p>
  <h4>Poin bahasan</h4><p>Tinjauan 10 pertanyaan audit emas dari fondasi hingga aksesibilitas; cara memanfaatkan iterasi berkelanjutan sebagai kebiasaan seumur hidup; panduan mengevaluasi setiap proyek selesai (post-mortem) untuk memperkaya keterampilan buku berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-mortem desain adalah evaluasi objektif setelah satu proyek atau tonggak selesai guna mencatat apa yang berjalan baik, apa yang meleset dari rencana, dan pelajaran spesifik untuk iterasi mendatang (Schell, 2019; Fullerton, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit mandiri sebelum produksi penuh: periksa secara berurutan apakah (1) target estetika MDA jelas, (2) mikro-loop menyenangkan tanpa hadiah tambahan, (3) kurva XP dan ekonomi dihitung lewat TTE/faucet-sink, (4) TTK dan counter adil, (5) setidaknya 1 putaran playtest diam telah dilakukan dan ditindaklanjuti.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menuntaskan prototipe gim pertahanan menara lokal, tim menulis post-mortem 1 halaman: keberhasilan terbesar adalah kejelasan telegraf musuh, sedangkan kesalahan utama adalah menunda pengujian keseimbangan gelombang 5 hingga hari terakhir. Catatan ini langsung menjadi checklist proyek berikutnya. Latihan: isi 1 evaluasi post-mortem singkat atas proyek gim atau prototipe terakhir Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas materi lanjutan spesifik mesin gim lain atau strategi penerbitan korporat berskala besar.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 18 bab buku ini dan mengarahkan pembaca mempraktikkan rancangan secara teknis pada Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Merilis proyek tanpa pernah melakukan refleksi terstruktur sehingga kesalahan desain lingkup dan keseimbangan yang sama terulang pada karya berikutnya.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Kunci</h2>
<ul>
  <li>Adams, E., dan Dormans, J. (2012). Game Mechanics: Advanced Game Design. New Riders.</li>
  <li>Crawford, C. (1984). The Art of Computer Game Design. Osborne/McGraw-Hill.</li>
  <li>Csikszentmihalyi, M. (1990). Flow: The Psychology of Optimal Experience. Harper &amp; Row.</li>
  <li>Deterding, S., Dixon, D., Khaled, R., dan Nacke, L. (2011). From Game Design Elements to Gamefulness: Defining Gamification. MindTrek.</li>
  <li>Fullerton, T. (2018). Game Design Workshop: A Playcentric Approach to Creating Innovative Games (Edisi ke-4). CRC Press.</li>
  <li>Hunicke, R., LeBlanc, M., dan Zubek, R. (2004). MDA: A Formal Approach to Game Design and Game Research. AAAI Workshop on Challenges in Game AI.</li>
  <li>Juul, J. (2005). Half-Real: Video Games between Real Rules and Fictional Worlds. MIT Press.</li>
  <li>Koster, R. (2013). A Theory of Fun for Game Design (Edisi ke-2). O'Reilly Media.</li>
  <li>Norman, D. A. (2013). The Design of Everyday Things (Edisi Revisi). Basic Books.</li>
  <li>Rogers, S. (2014). Level Up! The Guide to Great Video Game Design (Edisi ke-2). Wiley.</li>
  <li>Salen, K., dan Zimmerman, E. (2004). Rules of Play: Game Design Fundamentals. MIT Press.</li>
  <li>Schell, J. (2019). The Art of Game Design: A Book of Lenses (Edisi ke-3). CRC Press.</li>
  <li>Schreiber, I., dan Romero, B. (2021). Game Balance. CRC Press.</li>
  <li>Swink, S. (2009). Game Feel: A Game Designer's Guide to Virtual Sensation. Morgan Kaufmann.</li>
</ul>
