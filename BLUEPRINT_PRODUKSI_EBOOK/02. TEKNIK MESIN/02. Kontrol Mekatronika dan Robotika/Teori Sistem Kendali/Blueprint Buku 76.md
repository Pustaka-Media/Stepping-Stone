<h1>Kompensasi dan Desain: Lead, Lag, dan Lag–Lead</h1>

<h2>Daftar Bab Buku 76</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas desain kompensator umpan balik seri secara terstruktur: kompensator lead (percepatan respons dan penambahan phase margin), kompensator lag (perbaikan steady-state error tanpa merusak stabilitas), dan kompensator lag–lead (gabungan keduanya); perancangan melalui metode root locus dan diagram Bode; pemilihan spesifikasi domain waktu dan frekuensi (phase margin, gain crossover, serta konstanta galat K_p, K_v, dan K_a); perbandingan dengan PID dan kapan masing-masing dipilih; penguat umpan balik sederhana dan keterbatasannya; trade-off penguatan derau frekuensi tinggi; serta tiga studi kasus terhitung lengkap dengan verifikasi dan implementasi rangkaian RC/op-amp. Buku ini <strong>tidak</strong> membahas kompensator feedforward (milik Buku 79), <strong>tidak</strong> membahas kendali diskrit dan transformasi-z (milik Buku 77), serta <strong>tidak</strong> membahas LQR atau kendali optimal (milik Buku 78).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>Ogata, K. (2010).</strong> <em>Modern Control Engineering</em> (Edisi ke-5). Upper Saddle River, NJ: Prentice Hall. (Rujukan utama Bab 6 analisis dan desain root locus serta Bab 7 desain domain frekuensi lead, lag, dan lag–lead.)</li>
  <li><strong>Nise, N. S. (2019).</strong> <em>Control Systems Engineering</em> (Edisi ke-8). Hoboken, NJ: John Wiley &amp; Sons. (Rujukan Bab 9 perancangan via root locus dan Bab 11 perancangan via diagram Bode.)</li>
  <li><strong>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019).</strong> <em>Feedback Control of Dynamic Systems</em> (Edisi ke-8). Harlow: Pearson Education. (Rujukan Bab 5–6 tentang kompensator dinamis, margin fasa, dan trade-off amplifikasi derau sensor.)</li>
  <li><strong>Dorf, R. C., &amp; Bishop, R. H. (2022).</strong> <em>Modern Control Systems</em> (Edisi ke-14). Harlow: Pearson Education. (Rujukan Bab 10 tentang desain sistem kendali umpan balik dan analisis sensitivitas.)</li>
  <li><strong>Åström, K. J., &amp; Murray, R. M. (2021).</strong> <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (Edisi ke-2). Princeton, NJ: Princeton University Press. (Rujukan Bab 10 dan 12 tentang domain frekuensi, fungsi sensitivitas S(s)/T(s), dan loop shaping.)</li>
</ul>



<details>
<summary><h2>Bab 1: Kedudukan Kompensasi Umpan Balik dalam Desain Sistem Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka untuk memilih dan menilai kompensasi umpan balik kontinu, tanpa menggantikan kajian khusus kendali diskrit, LQR, atau feedforward.</p>
<details>
<summary><h3>A. Pengertian kompensasi seri versus umpan balik sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan perubahan dinamika melalui kompensator seri dari perilaku sistem umpan balik tanpa kompensator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan posisi kompensator dalam lintasan maju dan membedakan fungsi kompensasi dari fungsi umpan balik. Pembaca mengenali bahwa perubahan pengendali mengubah karakteristik loop tertutup.</p>
<h4>Poin bahasan</h4><p>Bahas plant, pengendali, sensor, sinyal referensi, dan sinyal galat. Bandingkan umpan balik sederhana dengan kompensator seri yang dipasang sebelum plant dalam lintasan maju.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk umpan balik negatif, T(s) = C(s)G(s) ÷ [1 + C(s)G(s)H(s)]. Kompensator seri C(s) membentuk loop terbuka bersama plant G(s); H(s) mewakili sensor. (Rujukan: Ogata, 2010, Bab 6–7; Dorf &amp; Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan model plant dan sensor, bentuk loop terbuka L(s) = C(s)G(s)H(s), lalu periksa kestabilan dan respons tertutup. Bandingkan hasil dengan C(s) = 1 menggunakan spesifikasi yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam sumbu robot, pengendali proporsional tanpa kompensator menjadi acuan untuk menilai perubahan respons setelah jaringan kompensasi seri ditambahkan. Latihan: gambarkan lintasan sinyal untuk satu sumbu robot dengan kompensator seri dan umpan balik sensor enkoder.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengenalkan struktur dan fungsi, bukan prosedur lengkap penempatan pole, penalaan kompensator, atau pemilihan perangkat keras sensor dan aktuator.</p>
<h4>Keterkaitan</h4><p>Pembedaan struktur ini menjadi landasan bagi spesifikasi waktu pada subbab B, spesifikasi frekuensi pada subbab C, dan perbandingan bentuk kompensator pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan kompensator seri dengan sensor umpan balik. Kompensator membentuk dinamika lintasan maju, sedangkan sensor mengukur keluaran dan menentukan sinyal yang dibandingkan dengan referensi.</p>
</details>
<details>
<summary><h3>B. Spesifikasi domain waktu: overshoot, settling time, dan rise time</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendefinisikan ukuran respons waktu yang digunakan untuk menilai kinerja sistem kendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan overshoot, settling time, dan rise time dengan bentuk respons keluaran. Pembaca memahami bahwa setiap ukuran memerlukan definisi pengukuran dan kondisi uji yang dinyatakan jelas.</p>
<h4>Poin bahasan</h4><p>Ulas respons langkah, nilai akhir, pita toleransi, waktu puncak, dan pengaruh redaman. Tegaskan bahwa perubahan satu ukuran dapat memperburuk ukuran lain, bergantung pada model dan kompensator.</p>
<h4>Definisi &amp; notasi</h4><p>Overshoot maksimum dinyatakan sebagai persentase di atas nilai akhir; settling time adalah waktu memasuki dan bertahan dalam pita toleransi; rise time mengukur kenaikan respons menurut batas yang ditentukan. (Rujukan: Nise, 2019, Bab 9; Ogata, 2010, Bab 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk model orde dua standar, Mp = exp[−πζ ÷ √(1 − ζ²)] × 100%. Ukur waktu pada respons simulasi atau eksperimen dengan amplitudo langkah, nilai akhir, dan pita toleransi yang dicatat.</p>
<h4>Contoh &amp; latihan</h4><p>Respons posisi meja linear dapat dinilai dengan langkah referensi 5 mm dan pita settling ±2% dari nilai akhir. Latihan: tentukan overshoot persentase dan settling time dari data respons meja yang masuk pita tersebut pada 0,42 s.</p>
<h4>Batas Cakupan</h4><p>Rumus orde dua merupakan pendekatan untuk sistem dengan dinamika dominan yang sesuai. Sistem berorde lebih tinggi, nonlinier, atau memiliki saturasi perlu dinilai memakai respons aktual.</p>
<h4>Keterkaitan</h4><p>Ukuran waktu menetapkan sasaran desain yang kemudian diuji bersama margin kestabilan dan frekuensi crossover. Kompromi tersebut membantu menentukan apakah kompensasi lead atau lag layak dipertimbangkan.</p>
<h4>Kesalahan umum</h4><p>Jangan melaporkan settling time tanpa menyebut pita toleransi atau menganggap rise time memiliki satu definisi universal. Pastikan nilai akhir dan kondisi awal respons juga dinyatakan.</p>
</details>
<details>
<summary><h3>C. Spesifikasi domain frekuensi: phase margin, gain margin, dan crossover</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan ukuran domain frekuensi untuk menilai kestabilan relatif dan kecepatan respons loop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara membaca phase margin, gain margin, dan frekuensi crossover dari respons frekuensi loop terbuka serta memahami kegunaannya sebagai sasaran desain.</p>
<h4>Poin bahasan</h4><p>Bahas frekuensi crossover penguatan dan fase, pergeseran fase, margin kestabilan, serta hubungan umum bandwidth dengan kecepatan respons. Ulas keterbatasan penilaian saat terdapat dinamika nonminimum-phase atau penundaan.</p>
<h4>Definisi &amp; notasi</h4><p>ω_gc adalah frekuensi saat |L(jω)| = 1; PM = 180° + ∠L(jω_gc). Gain margin dinilai pada frekuensi fase −180°. (Rujukan: Åström &amp; Murray, 2021, Bab 10 dan 12; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Plot magnitudo dan fase L(jω), cari persilangan 0 dB untuk ω_gc, lalu hitung PM. Cari persilangan fase −180° untuk gain margin; nyatakan frekuensi dan konvensi pengukuran.</p>
<h4>Contoh &amp; latihan</h4><p>Plant G(s) = 10 ÷ [s(s + 1)] memiliki ω_gc ≈ 3,08 rad/s dan PM awal ≈ 17,96°. Latihan: dari diagram Bode terukur suatu aktuator, identifikasi kedua crossover dan tentukan marginnya.</p>
<h4>Batas Cakupan</h4><p>Analisis ini memakai pendekatan loop linear dan tidak membuktikan kinerja semua kondisi operasi. Pengaruh saturasi, perubahan parameter besar, serta batas aktuator perlu pemeriksaan tambahan.</p>
<h4>Keterkaitan</h4><p>Margin dan crossover melengkapi spesifikasi waktu subbab B. Sasaran margin fase juga menjadi dasar konseptual pemilihan lead, sedangkan kebutuhan akurasi dapat mengarahkan penggunaan lag.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan gain margin dengan penguatan loop pada sembarang frekuensi. Pastikan crossover yang digunakan sesuai definisi, fase telah dibaca dengan benar, dan satuan frekuensi konsisten.</p>
</details>
<details>
<summary><h3>D. Konstanta galat tunak K_p, K_v, dan K_a menurut tipe sistem</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan tipe sistem dan konstanta galat dengan akurasi tunak untuk masukan uji standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung galat tunak masukan langkah, ramp, dan parabola pada sistem umpan balik satuan. Pembaca dapat membedakan konstanta galat dari koefisien pengendali.</p>
<h4>Poin bahasan</h4><p>Ulas tipe sistem berdasarkan jumlah integrator loop terbuka, konstanta posisi, kecepatan, dan percepatan. Jelaskan bahwa nilai galat tunak bergantung pada kestabilan loop tertutup dan bentuk umpan balik.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk loop terbuka G(s) dengan umpan balik satuan, K_p = lim s→0 G(s), K_v = lim s→0 sG(s), dan K_a = lim s→0 s²G(s). (Rujukan: Ogata, 2010, Bab 6; Dorf &amp; Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan tipe dari jumlah pole di asal, hitung konstanta yang sesuai, lalu gunakan e_ss langkah = 1 ÷ (1 + K_p), ramp = 1 ÷ K_v, dan parabola = 1 ÷ K_a bila batasnya bermakna.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 4 ÷ [s(s + 2)], sistem tipe satu memiliki K_v = 2 dan galat ramp satuan 0,5. Latihan: tentukan tipe sistem dan galat tunak langkah satuan untuk G(s) = 6 ÷ [s²(s + 3)].</p>
<h4>Batas Cakupan</h4><p>Hasil tersebut berlaku bagi sistem linear kontinu yang stabil dalam loop tertutup dan umpan balik satuan. Sensor non-satuan memerlukan penggunaan fungsi loop yang sesuai.</p>
<h4>Keterkaitan</h4><p>Konstanta galat membantu menerjemahkan kebutuhan akurasi posisi atau lintasan menjadi sasaran desain. Kompensator lag dapat meningkatkan penguatan frekuensi rendah, tetapi tetap harus memenuhi margin kestabilan.</p>
<h4>Kesalahan umum</h4><p>Jangan menentukan tipe dari jumlah pole seluruh fungsi tertutup. Tipe ditentukan oleh integrator loop terbuka, dan galat tak hingga dapat terjadi ketika konstanta relevan bernilai nol.</p>
</details>
<details>
<summary><h3>E. Perbandingan konseptual lead, lag, dan lag–lead serta batas buku</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan fungsi dasar tiga bentuk kompensator dan menetapkan kedalaman pembahasan buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali peran relatif lead, lag, dan gabungan lag–lead dalam membentuk respons frekuensi serta memahami bahwa pemilihan bentuk harus mengikuti spesifikasi dan kendala implementasi.</p>
<h4>Poin bahasan</h4><p>Lead menambah fase pada rentang frekuensi tertentu; lag meningkatkan penguatan relatif frekuensi rendah terhadap frekuensi lebih tinggi; lag–lead menggabungkan sasaran fase dan akurasi dengan perhatian pada noise.</p>
<h4>Definisi &amp; notasi</h4><p>Salah satu bentuk lead adalah C(s) = (1 + Ts) ÷ (1 + αTs), dengan 0 kurang dari α kurang dari 1. Parameter letak pole-zero menentukan rentang perubahan fase. (Rujukan: Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5–6; Ogata, 2010, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih sasaran PM dan crossover, tentukan kompensasi fase, lalu tempatkan jaringan lead. Untuk lag, tetapkan peningkatan penguatan rendah dan evaluasi dampak fase; untuk lag–lead, ulangi pemeriksaan keseluruhan loop.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sasaran kenaikan fase maksimum 45,0°, pendekatan lead kanonik memberi α = 0,1716, 1 ÷ α = 5,83, dan penguatan ekuivalen 7,66 dB. Latihan: pilih jenis kompensator untuk kebutuhan margin fase dan akurasi posisi yang dinyatakan pada rig robot.</p>
<h4>Batas Cakupan</h4><p>Bab ini memberi perbandingan konseptual dan landasan pemilihan, bukan resep desain universal. Penalaan numerik lengkap, sensitivitas parameter, dan implementasi digital berada di luar bahasan ini.</p>
<h4>Keterkaitan</h4><p>Keputusan kompensator merangkum sasaran waktu, margin frekuensi, dan galat tunak dari subbab sebelumnya. Noise pengukuran dan batas aktuator menjadi pertimbangan sebelum desain diterapkan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap lead selalu memperbaiki semua ukuran atau lag tidak mengubah fase. Periksa penguatan, noise frekuensi tinggi, crossover, serta kestabilan tertutup setelah kompensator ditambahkan.</p>
</details>
<details>
<summary><h3>F. Batas cakupan terhadap Buku 77 (diskrit), 78 (LQR), dan 79 (feedforward)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membatasi isi buku pada kompensasi umpan balik klasik kontinu dan membedakannya dari tiga topik lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas materi agar pembaca dapat memilih jalur belajar berikutnya tanpa mencampur asumsi, tujuan optimasi, dan struktur kendali yang berbeda.</p>
<h4>Poin bahasan</h4><p>Buku ini berfokus pada lead, lag, dan lag–lead kontinu. Buku 77 membahas kendali diskrit, Buku 78 membahas LQR, sedangkan Buku 79 membahas feedforward sebagai jalur materi terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Kendali diskrit merepresentasikan sinyal pada waktu pencuplikan; LQR memilih umpan balik melalui fungsi biaya kuadratik; feedforward membentuk aksi berdasarkan referensi atau gangguan tanpa menggantikan umpan balik korektif. (Rujukan: Åström &amp; Murray, 2021, Bab 10 dan 12; Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5–6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk topik buku ini, tetapkan model kontinu, struktur umpan balik, dan spesifikasi, lalu evaluasi kompensator dalam domain waktu serta frekuensi. Alihkan pembahasan bila persoalan utama menuntut pencuplikan, optimasi keadaan, atau feedforward.</p>
<h4>Contoh &amp; latihan</h4><p>Pengendali posisi motor yang dirancang dengan kompensator lead kontinu termasuk cakupan buku ini sebelum konversi digital. Latihan: klasifikasikan tiga kebutuhan desain, yaitu sampling encoder, minimisasi biaya keadaan, dan antisipasi lintasan referensi, menurut buku yang tepat.</p>
<h4>Batas Cakupan</h4><p>Konversi ke bentuk diskrit, penyusunan regulator LQR, dan perancangan feedforward tidak dikembangkan di sini. Pembaca memerlukan model, notasi, dan asumsi khusus dari buku terkait.</p>
<h4>Keterkaitan</h4><p>Batas ini menjaga pembahasan kompensasi klasik tetap terarah. Hasil desain kontinu dapat menjadi titik pembanding saat mempelajari kendali diskrit, LQR, atau feedforward pada materi lanjutan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap feedforward menggantikan koreksi umpan balik atau menganggap kompensator kontinu langsung setara dengan implementasi diskrit. Periksa asumsi model dan sasaran setiap pendekatan.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Penguat Umpan Balik Sederhana dan Keterbatasannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dampak penguatan proporsional K pada akurasi tunak dan dinamika loop tertutup, serta batas penggunaannya sebelum kompensasi lead, lag, atau lag–lead diperlukan.</p>
<details>
<summary><h3>A. Pengaruh penguatan proporsional K terhadap galat keadaan tunak</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah hubungan K, tipe sistem, dan galat keadaan tunak untuk masukan standar pada umpan balik satuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana perubahan penguatan proporsional memengaruhi galat keadaan tunak, dengan membedakan pengaruhnya terhadap masukan langkah, ramp, dan parabola berdasarkan tipe sistem.</p>
<h4>Poin bahasan</h4><p>Bahas fungsi transfer loop terbuka, konstanta galat posisi, kecepatan, dan percepatan, serta syarat kestabilan yang perlu dipenuhi sebelum nilai galat tunak digunakan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk umpan balik satuan, E(s) adalah galat dan G(s) adalah fungsi transfer loop terbuka; konstanta galat posisi Kₚ = lim s→0 G(s). (Rujukan: Ogata, 2010, Bab 6; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk masukan langkah satuan pada sistem stabil tipe 0, e_ss = 1 ÷ (1 + Kₚ). Kalikan G(s) dengan K, hitung Kₚ, lalu evaluasi galat; jangan menyimpulkan galat hanya dari besar K.</p>
<h4>Contoh &amp; latihan</h4><p>Jika G(s) = K ÷ (s + 2), maka e_ss = 2 ÷ (K + 2); pada K = 6, galat langkah adalah 0,25. Latihan: hitung galat langkah saat K = 10.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan umpan balik satuan, model linear, masukan standar, dan keadaan tunak yang tercapai; saturasi aktuator, gangguan tak terukur, serta galat pemodelan memerlukan analisis tersendiri.</p>
<h4>Keterkaitan</h4><p>Hasil subbab ini menjadi dasar menilai apakah peningkatan K cukup untuk memenuhi akurasi, sebelum subbab berikutnya menimbang dampaknya terhadap margin fasa dan respons transien.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menganggap K yang makin besar selalu membuat galat nol, tanpa memeriksa tipe sistem, kestabilan, batas aktuator, dan pengaruh gangguan.</p>
</details>
<details>
<summary><h3>B. Pertukaran penguatan K terhadap penurunan margin fasa dan osilasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan kompromi antara penguatan loop, akurasi, margin fasa, dan kecenderungan respons berosilasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantu pembaca memahami mengapa peningkatan K dapat mempercepat respons sekaligus mengurangi ketahanan terhadap ketidakpastian dan memperbesar overshoot atau osilasi.</p>
<h4>Poin bahasan</h4><p>Uraikan frekuensi silang gain, margin fasa, frekuensi osilasi, redaman, dan hubungan kualitatifnya; tegaskan bahwa hubungan tepat bergantung pada dinamika plant dan letak pole serta zero.</p>
<h4>Definisi &amp; notasi</h4><p>Margin fasa φₘ adalah tambahan fasa yang diperlukan agar loop mencapai kondisi batas kestabilan pada frekuensi silang gain ω_gc. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5–6; Åström dan Murray, 2021, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk L(s) = K G(s), tentukan ω_gc saat magnitudo L(jω) bernilai satu, lalu hitung φₘ = 180° + arg L(jω_gc). Bandingkan margin, overshoot, dan waktu tunak untuk beberapa K.</p>
<h4>Contoh &amp; latihan</h4><p>Pada plant dengan pole berdekatan, kenaikan K dapat menggeser ω_gc ke wilayah dengan lag fasa lebih besar; uji tiga nilai K melalui diagram Bode sebelum memilih kompromi. Latihan: tentukan arah perubahan φₘ dari kurva yang disediakan.</p>
<h4>Batas Cakupan</h4><p>Margin fasa memberi ukuran kestabilan relatif bagi sistem linear, tetapi tidak menjamin kinerja saat saturasi, gesekan, penundaan berubah, atau dinamika nonlinier mendominasi.</p>
<h4>Keterkaitan</h4><p>Margin fasa menghubungkan pilihan K dengan lokasi pole dominan dan karakter transien yang dibahas pada subbab C, serta memotivasi pembentukan kompensator lead.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan margin fasa dengan rasio redaman secara langsung, atau menganggap osilasi pasti meningkat monoton terhadap K tanpa memeriksa perubahan seluruh respons frekuensi loop.</p>
</details>
<details>
<summary><h3>C. Penguatan K terhadap lokasi kutub loop tertutup pada sumbu s</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan perubahan lokasi pole loop tertutup akibat K melalui persamaan karakteristik dan konsep root locus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara menautkan nilai penguatan dengan lokasi pole loop tertutup, kestabilan, redaman, dan kecepatan respons pada bidang s.</p>
<h4>Poin bahasan</h4><p>Bahas persamaan karakteristik 1 + K G(s) = 0, cabang root locus, pole dan zero loop terbuka, serta makna bagian real dan imajiner pole kompleks.</p>
<h4>Definisi &amp; notasi</h4><p>Bidang s memetakan pole sebagai s = σ + jω; σ menentukan laju peluruhan atau pertumbuhan, sedangkan ω menunjukkan frekuensi osilasi pole kompleks. (Rujukan: Ogata, 2010, Bab 6; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk persamaan 1 + K G(s) = 0, gambarkan root locus, lalu pilih K yang menempatkan pole pada wilayah stabil dan memenuhi sasaran transien; verifikasi semua pole, bukan hanya pole dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1 ÷ [s(s + 3)] dan K = 3, persamaan karakteristik s² + 3s + 3 = 0 menghasilkan pole −1,5 ± j0,87. Latihan: tentukan pole untuk K = 2.</p>
<h4>Batas Cakupan</h4><p>Root locus klasik mengasumsikan model rasional linear dan variasi satu penguatan skalar; perubahan struktur, penundaan, atau beberapa parameter memerlukan metode analisis tambahan.</p>
<h4>Keterkaitan</h4><p>Lokasi pole membantu menerangkan kompromi margin fasa dan osilasi, sekaligus memperlihatkan mengapa penambahan K saja tidak selalu dapat memenuhi spesifikasi galat dan transien secara bersamaan.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memilih K dari satu pole yang tampak dominan tanpa memastikan pole lain stabil, cukup teredam, dan tidak menimbulkan dinamika cepat yang berpengaruh.</p>
</details>
<details>
<summary><h3>D. Keterbatasan sistem tipe 0, tipe 1, dan tipe 2 hanya dengan gain K</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan kemampuan akurasi tunak berdasarkan tipe sistem dan menjelaskan mengapa K tidak dapat menggantikan perubahan struktur kompensator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kinerja tipe 0, tipe 1, dan tipe 2 terhadap masukan standar serta mengenali batas yang timbul ketika hanya penguatan proporsional yang diubah.</p>
<h4>Poin bahasan</h4><p>Jelaskan tipe sistem dari jumlah integrator loop terbuka, konstanta galat yang relevan, kestabilan, dan konsekuensi integrator tambahan terhadap respons serta margin kestabilan.</p>
<h4>Definisi &amp; notasi</h4><p>Tipe sistem adalah jumlah pole di titik asal pada G(s) untuk loop terbuka; e_ss menyatakan galat keadaan tunak setelah respons transien mereda. (Rujukan: Dorf dan Bishop, 2022, Bab 10; Ogata, 2010, Bab 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk masukan langkah, tipe 0 memiliki galat terbatas dan tipe 1 idealnya nol; untuk ramp, tipe 1 memiliki galat terbatas dan tipe 2 idealnya nol. Pastikan sistem stabil sebelum memakai hasil ini.</p>
<h4>Contoh &amp; latihan</h4><p>Plant tipe 0 dengan Kₚ = 4 menghasilkan galat langkah 0,2; menaikkan K dapat mengecilkannya, tetapi tidak mengubah tipe sistem. Latihan: bandingkan respons ramp ideal sistem tipe 1 dan tipe 2.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan ideal tidak mencakup gesekan, bias sensor, saturasi, perubahan beban, atau gangguan; integrator tambahan dapat memperburuk kestabilan dan meningkatkan risiko windup.</p>
<h4>Keterkaitan</h4><p>Subbab ini menunjukkan batas peningkatan K untuk spesifikasi galat; subbab E menerjemahkan batas tersebut menjadi kriteria praktis pemilihan penguat sederhana di industri.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut sistem tipe 1 hanya karena penguatnya proporsional, atau menyimpulkan galat nol tanpa memeriksa tipe loop terbuka, jenis masukan, dan kestabilan.</p>
</details>
<details>
<summary><h3>E. Kapan penyesuaian penguat sederhana masih memadai di industri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi kriteria praktis untuk menentukan kapan pengaturan K layak dipertahankan dan kapan desain kompensator lebih tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan keputusan rekayasa yang menyeimbangkan akurasi, kestabilan, waktu respons, keterbatasan perangkat keras, dan biaya pemeliharaan dalam aplikasi industri.</p>
<h4>Poin bahasan</h4><p>Nilai rentang beban dan operasi, variasi model, margin kestabilan, noise sensor, batas aktuator, target galat, serta kebutuhan respons; dokumentasikan kondisi pengujian dan kriteria penerimaan.</p>
<h4>Definisi &amp; notasi</h4><p>Pengaturan K adalah penyesuaian penguatan proporsional tanpa menambah pole atau zero kompensator; kelayakannya ditentukan oleh spesifikasi dan margin yang terukur. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5–6; Åström dan Murray, 2021, Bab 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Uji beberapa nilai K pada model dan perangkat, ukur galat tunak, overshoot, waktu tunak, margin fasa, dan sinyal kendali; terima hanya nilai yang memenuhi seluruh batas pada kondisi operasi terburuk.</p>
<h4>Contoh &amp; latihan</h4><p>Pada konveyor berkecepatan rendah dengan beban stabil, K sederhana dapat memadai bila galat dan overshoot memenuhi batas tanpa saturasi. Latihan: susun kriteria uji penerimaan untuk pengendali kecepatan motor.</p>
<h4>Batas Cakupan</h4><p>Contoh ini bukan jaminan bagi semua konveyor; perubahan beban, backlash, penundaan, persyaratan keselamatan, atau variasi parameter dapat menuntut desain dan validasi yang lebih luas.</p>
<h4>Keterkaitan</h4><p>Jika penyesuaian K gagal memenuhi akurasi dan margin kestabilan sekaligus, tahap berikutnya ialah menilai kompensasi lead, lag, atau lag–lead sesuai kebutuhan sistem.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menetapkan K dari satu kondisi operasi saja, mengabaikan variasi beban, batas arus, noise pengukuran, prosedur keselamatan, dan kebutuhan pemantauan setelah penerapan.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Struktur Matematis dan Karakteristik Kompensator Lead</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model, letak kutub dan nol, respons frekuensi, serta realisasi lead; perancangan lengkap untuk plant dan evaluasi kinerja sistem berada di luar cakupan.</p>
<details>
<summary><h3>A. Fungsi alih standar kompensator lead dan parameter atenuasi α</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan bentuk fungsi alih lead dan arti parameter α dalam mengatur kenaikan fasa serta magnitudo.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami fungsi alih standar kompensator lead, syarat parameter α, dan hubungan antara α, kenaikan fasa maksimum, serta rasio magnitudo frekuensi tinggi terhadap frekuensi rendah.</p>
<h4>Poin bahasan</h4><p>Bentuk standar C(s) = (Ts + 1) ÷ (αTs + 1), dengan T lebih dari nol dan 0 kurang dari α kurang dari satu; pembahasan menekankan normalisasi penguatan DC menjadi satu.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter α adalah rasio konstanta waktu penyebut terhadap pembilang; nilai lebih kecil dari satu menghasilkan jaringan lead. Bentuk ini dan interpretasi respons frekuensinya dibahas pada Ogata (2010), Bab 7, serta Nise (2019), Bab 11. (Rujukan: Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7; Nise, N. S. (2019). Control Systems Engineering, Edisi ke-8, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk s = jω, magnitudo pada frekuensi rendah mendekati satu dan pada frekuensi tinggi mendekati 1 ÷ α; rasio puncak terhadap nilai rendah adalah 1 ÷ √α, setara 20 log₁₀(1 ÷ √α) dB.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk α = 0,25, rasio magnitudo frekuensi tinggi adalah 4 dan kenaikan magnitudo puncak terhadap nilai rendah adalah 2, setara sekitar 6,02 dB. Latihan: hitung kedua rasio untuk α = 0,16.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak memilih α berdasarkan spesifikasi plant dan tidak membahas penalaan penguatan keseluruhan sistem; fokusnya hanya bentuk fungsi alih dan konsekuensi parameter atenuasi.</p>
<h4>Keterkaitan</h4><p>Bentuk standar menjadi dasar untuk menentukan letak nol dan kutub pada subbab B, serta memperoleh frekuensi puncak fasa dan kurva Bode pada subbab C dan D.</p>
<h4>Kesalahan umum</h4><p>Menyamakan α dengan rasio magnitudo frekuensi tinggi terhadap rendah, atau menganggap α lebih dari satu sebagai kompensator lead dalam konvensi fungsi alih standar ini.</p>
</details>
<details>
<summary><h3>B. Posisi kutub dan nol pada bidang s serta efek sudut positif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan lokasi kutub dan nol real negatif dengan kontribusi sudut positif kompensator pada lintasan frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan posisi nol dan kutub dari fungsi alih standar, membandingkan jarak keduanya dari titik asal, dan menjelaskan mengapa selisih kontribusi sudut menghasilkan fasa positif.</p>
<h4>Poin bahasan</h4><p>Nol berada di s = −1 ÷ T dan kutub di s = −1 ÷ (αT); karena α kurang dari satu, kutub terletak lebih jauh ke kiri daripada nol pada sumbu real.</p>
<h4>Definisi &amp; notasi</h4><p>Pada s = jω, faktor nol memberi sudut arctan(ωT), sedangkan faktor kutub mengurangi arctan(ωαT); selisih keduanya adalah fasa lead. (Rujukan: Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7; Dorf, R. C., &amp; Bishop, R. H. (2022). Modern Control Systems, Edisi ke-14, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung z = −1 ÷ T dan p = −1 ÷ (αT); periksa 0 kurang dari α kurang dari satu, lalu pastikan |p| lebih besar daripada |z|. Selisih sudut nol dan kutub positif untuk ω positif.</p>
<h4>Contoh &amp; latihan</h4><p>Jika T = 0,2 s dan α = 0,4, nol berada di −5 rad/s dan kutub di −12,5 rad/s; posisi kutub lebih jauh dari asal. Latihan: tentukan kedua posisi untuk T = 0,1 s dan α = 0,2.</p>
<h4>Batas Cakupan</h4><p>Penjelasan ini terbatas pada kompensator lead orde satu dan sumbu real negatif; tidak mencakup akar tertutup plant, pole-zero cancellation, atau penarikan lintasan akar keseluruhan.</p>
<h4>Keterkaitan</h4><p>Pemisahan letak nol dan kutub membentuk selisih sudut yang mencapai nilai maksimum pada frekuensi tertentu; hubungan kuantitatifnya diturunkan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menempatkan kutub lebih dekat ke asal daripada nol, mengabaikan tanda sudut kontribusi kutub, atau menyebut posisi pada bidang s sebagai frekuensi sudut tanpa satuan.</p>
</details>
<details>
<summary><h3>C. Penurunan frekuensi puncak sudut fasa ω_m dan nilai φ_m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan frekuensi terjadinya fasa maksimum dan hubungan langsung antara fasa maksimum dengan parameter α.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan ω_m dan φ_m dari bentuk standar, memahami ketergantungan keduanya pada α dan T, serta menggunakan hasilnya untuk memilih parameter berdasarkan sasaran fasa.</p>
<h4>Poin bahasan</h4><p>Fasa adalah φ(ω) = arctan(ωT) − arctan(ωαT); maksimumnya terjadi ketika ω_m T = 1 ÷ √α, sehingga ω_m = 1 ÷ (T√α).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai maksimum memenuhi sin φ_m = (1 − α) ÷ (1 + α), sehingga α = (1 − sin φ_m) ÷ (1 + sin φ_m). Ogata dan Franklin membahas hubungan ini dalam desain lead berbasis respons frekuensi. (Rujukan: Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7; Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). Feedback of Dynamic Systems, Edisi ke-8, Bab 5 &amp; 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sasaran φ_m, hitung α dari persamaan sinus, lalu gunakan T = 1 ÷ (ω_m√α). Nilai ω_m menentukan lokasi puncak fasa, sedangkan α menentukan besarnya puncak tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk φ_m = 45,0°, α ≈ 0,1716 dan 1 ÷ α ≈ 5,83; kenaikan magnitudo puncak adalah 10 log₁₀(5,83) ≈ 7,66 dB. Latihan: tentukan α untuk sasaran φ_m = 30,0°.</p>
<h4>Batas Cakupan</h4><p>Penurunan berlaku bagi kompensator lead orde satu dengan parameter positif dan α kurang dari satu; pemilihan frekuensi silang untuk memenuhi spesifikasi plant dibahas terpisah.</p>
<h4>Keterkaitan</h4><p>Nilai ω_m dan φ_m memprediksi lokasi serta tinggi puncak fasa pada plot Bode subbab D, dan menjadi parameter acuan saat menentukan komponen realisasi.</p>
<h4>Kesalahan umum</h4><p>Menggunakan ω_m = 1 ÷ T tanpa faktor √α, memasukkan derajat langsung ke fungsi sinus tanpa konversi, atau mencampur puncak fasa dengan frekuensi silang penguatan.</p>
</details>
<details>
<summary><h3>D. Plot Bode magnitudo dan fasa kompensator lead standar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerangkan bentuk asimtot dan kurva eksak Bode untuk magnitudo maupun fasa kompensator lead standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca frekuensi patah, perubahan kemiringan magnitudo, dan rentang kenaikan fasa; membedakan pendekatan asimtot dari nilai kurva eksak untuk analisis respons frekuensi.</p>
<h4>Poin bahasan</h4><p>Frekuensi patah nol adalah ω_z = 1 ÷ T, sedangkan frekuensi patah kutub adalah ω_p = 1 ÷ (αT); untuk α kurang dari satu berlaku ω_z kurang dari ω_p.</p>
<h4>Definisi &amp; notasi</h4><p>Magnitudo eksak dalam dB adalah 10 log₁₀[(1 + (ωT)²) ÷ (1 + (ωαT)²)]; fasa adalah arctan(ωT) − arctan(ωαT). (Rujukan: Nise, N. S. (2019). Control Systems Engineering, Edisi ke-8, Bab 11; Åström, K. J., &amp; Murray, R. M. (2021). Feedback Systems, Edisi ke-2, Bab 10 &amp; 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Plot magnitudo mulai mendatar, naik dengan kemiringan sekitar 20 dB per dekade di antara patahan, lalu mendatar pada 20 log₁₀(1 ÷ α) dB; plot fasa berpuncak di ω_m.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk T = 0,5 s dan α = 0,25, ω_z = 2 rad/s, ω_p = 8 rad/s, dan ω_m = 4 rad/s; kemiringan naik di antara patahan sekitar 20 dB per dekade. Latihan: tentukan ω_z dan ω_p untuk T = 0,25 s dan α = 0,5.</p>
<h4>Batas Cakupan</h4><p>Plot dibahas untuk kompensator itu sendiri, bukan hasil perkalian dengan plant; efek penguatan loop, noise terukur, dan spesifikasi margin sistem tidak dihitung di sini.</p>
<h4>Keterkaitan</h4><p>Kurva Bode memvisualisasikan persamaan dan parameter subbab A hingga C, lalu menjadi acuan untuk memahami dampak jaringan fisik yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap asimtot sebagai kurva eksak tepat di frekuensi patahan, membaca frekuensi pada skala linear padahal sumbu logaritmik, atau menyatakan kenaikan magnitudo sebagai atenuasi.</p>
</details>
<details>
<summary><h3>E. Realisasi fisik jaringan pasif RC dan penguat operasional aktif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan model lead dengan jaringan RC pasif serta realisasi berbantuan penguat operasional, tanpa membahas desain rangkaian lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bagaimana resistor dan kapasitor membentuk nol serta kutub lead, dan memahami fungsi penguat operasional saat penguatan atau isolasi impedansi diperlukan.</p>
<h4>Poin bahasan</h4><p>Jaringan pasif RC lead dapat memiliki fungsi alih (1 + sR₁C) ÷ (1 + s(R₁ + R₂)C), dengan α = R₁ ÷ (R₁ + R₂) dan T = R₁C.</p>
<h4>Definisi &amp; notasi</h4><p>R₁ dan R₂ adalah resistansi, C adalah kapasitansi, dan konstanta waktu menetapkan patahan jaringan; topologi serta pembebanan menentukan model aktual. Franklin membahas kompromi lead dan penguatan noise. (Rujukan: Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). Feedback of Dynamic Systems, Edisi ke-8, Bab 5 &amp; 6; Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk jaringan pasif tersebut, pilih R₁ dan C agar R₁C = T, lalu tentukan R₂ dari α = R₁ ÷ (R₁ + R₂); verifikasi pengaruh impedansi sumber dan beban terhadap respons.</p>
<h4>Contoh &amp; latihan</h4><p>Jika R₁ = 10 kΩ dan R₂ = 30 kΩ, α = 0,25; dengan C = 20 μF, T = 0,2 s. Latihan: hitung α dan T untuk R₁ = 15 kΩ, R₂ = 45 kΩ, dan C = 10 μF.</p>
<h4>Batas Cakupan</h4><p>Contoh mengasumsikan model jaringan ideal tanpa toleransi komponen; pemilihan penguat operasional, catu daya, batas laju perubahan, dan analisis kestabilan perangkat keras tidak dirancang di sini.</p>
<h4>Keterkaitan</h4><p>Nilai komponen menentukan α dan T pada fungsi alih standar, sehingga letak patahan serta puncak fasa yang diprediksi pada subbab C dan D dapat dibandingkan dengan realisasi.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan pembebanan jaringan pasif, menukar definisi α dan 1 ÷ α, atau menganggap penguat operasional menghilangkan batas bandwidth dan konsekuensi penguatan noise.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Struktur Matematis dan Karakteristik Kompensator Lag</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model, respons frekuensi, dan realisasi RC kompensator lag standar, tanpa merancang kompensator lengkap untuk plant tertentu.</p>
<details>
<summary><h3>A. Fungsi alih standar kompensator lag dan parameter penguatan β</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah bentuk fungsi alih lag dan makna parameter β pada penguatan frekuensi rendah serta tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan fungsi alih standar kompensator lag dan hubungan parameter β dengan rasio magnitudo antara frekuensi rendah dan frekuensi tinggi.</p>
<h4>Poin bahasan</h4><p>Bahas bentuk rasional orde satu, syarat β lebih dari satu, penguatan arus searah, serta nilai penguatan asimtotik ketika frekuensi meningkat.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan C(s) = (βTs + 1)/(Ts + 1), dengan T positif, β lebih dari satu, dan s variabel Laplace. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi C(0) = 1 dan limit magnitudo saat ω menuju tak hingga, yaitu 1/β; karena itu, rasio magnitudo rendah terhadap tinggi adalah β.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk β = 8 dan T = 0,4 s, nilai magnitudo arus searah adalah satu dan asimtot frekuensi tinggi adalah 0,125. Latihan: tentukan kedua nilai tersebut untuk β = 6.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan model kompensator lag standar dan tidak membahas pemilihan parameter berdasarkan spesifikasi galat keadaan tunak atau kestabilan sistem tertutup.</p>
<h4>Keterkaitan</h4><p>Parameter β pada subbab ini menjadi dasar untuk menentukan jarak kutub dan nol, serta untuk membaca atenuasi pada diagram Bode berikutnya.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan β dengan penguatan arus searah; untuk bentuk standar ini, penguatan arus searah bernilai satu, sedangkan β menentukan rasio atenuasi asimtotik.</p>
</details>
<details>
<summary><h3>B. Posisi kutub dekat titik asal dan nol di sebelah kirinya</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah lokasi kutub dan nol lag pada sumbu nyata serta hubungan lokasinya dengan parameter T dan β.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan posisi kutub dan nol dari fungsi alih lag, lalu menjelaskan mengapa kutub berada lebih dekat ke titik asal daripada nol.</p>
<h4>Poin bahasan</h4><p>Uraikan faktor linear pembilang dan penyebut, koordinat titik singularitas pada sumbu nyata, urutan jarak dari asal, serta pengaruh perubahan β.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi C(s) = (βTs + 1)/(Ts + 1) memiliki nol s = −1/(βT) dan kutub s = −1/T. (Rujukan: Ogata, 2010, Bab 7; Dorf dan Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk T positif dan β lebih dari satu, bandingkan 1/(βT) dengan 1/T; nilai pertama lebih kecil, sehingga kutub lebih dekat ke asal dan nol berada di sebelah kirinya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika β = 5 dan T = 0,2 s, nol berada di −1 rad/s dan kutub di −5 rad/s. Latihan: hitung kedua lokasi untuk β = 4 dan T = 0,5 s.</p>
<h4>Batas Cakupan</h4><p>Analisis hanya mencakup letak singularitas kompensator lag ideal pada bidang s, bukan lokasi kutub sistem tertutup setelah kompensator dirangkai dengan plant.</p>
<h4>Keterkaitan</h4><p>Pemisahan kutub dan nol menjelaskan perubahan magnitudo pada rentang frekuensi tertentu dan menjadi landasan pembahasan bentuk asimtot pada diagram Bode.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar posisi kutub dan nol: untuk β lebih dari satu, nilai mutlak kutub lebih besar, sehingga kutub terletak lebih jauh ke kiri pada sumbu nyata.</p>
</details>
<details>
<summary><h3>C. Atenuasi magnitudo frekuensi tinggi tanpa banyak menggeser fasa</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah atenuasi pada frekuensi tinggi dan perubahan fasa lag yang menyertainya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana kompensator lag menurunkan magnitudo frekuensi tinggi sambil membatasi pergeseran fasa pada frekuensi jauh di bawah atau di atas transisi.</p>
<h4>Poin bahasan</h4><p>Bahas magnitudo asimtotik, sudut fasa sebagai selisih argumen pembilang dan penyebut, serta letak fasa paling negatif terhadap frekuensi transisi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C(jω), magnitudo menuju 1/β pada frekuensi tinggi; fasa φ(ω) = arctan(βωT) − arctan(ωT). (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Magnitudo atenuasi asimtotik dalam desibel adalah −20 log₁₀ β; fasa minimum terjadi pada ω = 1/(T√β), dengan φ minimum = −arcsin((β − 1)/(β + 1)).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk β = 4, atenuasi tinggi adalah −12,0 dB dan fasa minimum sekitar −36,9°. Latihan: tentukan atenuasi asimtotik untuk β = 7.</p>
<h4>Batas Cakupan</h4><p>Pernyataan tentang pergeseran fasa kecil berlaku pada pita jauh dari transisi; di sekitar frekuensi fasa minimum, perubahan fasa tidak boleh diabaikan.</p>
<h4>Keterkaitan</h4><p>Atenuasi frekuensi tinggi berkaitan dengan penekanan komponen cepat, sedangkan karakteristik fasa tersebut membantu menilai dampak kompensator terhadap margin fasa.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut fasa lag selalu nol atau selalu kecil; besar pergeseran bergantung pada β dan frekuensi pengamatan relatif terhadap transisi.</p>
</details>
<details>
<summary><h3>D. Plot Bode magnitudo dan fasa kompensator lag standar</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah membaca dan menyusun plot Bode magnitudo serta fasa dari fungsi alih lag standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun sketsa Bode dengan frekuensi patah yang benar dan menghubungkan bentuk kurva magnitudo maupun fasa dengan posisi kutub dan nol.</p>
<h4>Poin bahasan</h4><p>Tentukan frekuensi sudut nol dan kutub, kemiringan asimtot, perubahan magnitudo bersih, serta rentang frekuensi tempat fasa menjadi negatif.</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi sudut nol adalah ωz = 1/(βT), sedangkan frekuensi sudut kutub adalah ωp = 1/T. (Rujukan: Nise, 2019, Bab 11; Åström dan Murray, 2021, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari 0 dB; setelah ωz, kemiringan menjadi −20 dB per dekade, lalu setelah ωp kembali menjadi 0 dB dengan selisih asimtot −20 log₁₀ β.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk β = 3 dan T = 0,3 s, ωz ≈ 1,11 rad/s dan ωp ≈ 3,33 rad/s. Latihan: tentukan kedua frekuensi patah untuk β = 6 dan T = 0,25 s.</p>
<h4>Batas Cakupan</h4><p>Plot yang dibahas adalah respons kompensator lag tunggal dalam bentuk ideal, bukan respons gabungan plant, sensor, aktuator, dan umpan balik.</p>
<h4>Keterkaitan</h4><p>Plot Bode merangkum akibat parameter yang telah dibahas, sedangkan jaringan RC pada subbab berikutnya menunjukkan cara memperoleh bentuk respons serupa secara fisik.</p>
<h4>Kesalahan umum</h4><p>Jangan menempatkan patahan kutub sebelum patahan nol; karena β lebih dari satu, ωz lebih kecil daripada ωp dan kemiringan negatif muncul di antaranya.</p>
</details>
<details>
<summary><h3>E. Realisasi fisik jaringan RC dan batas praktis nilai β maksimum</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah pemetaan elemen RC ke parameter lag serta batas praktis pembesaran β.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan realisasi pasif jaringan RC yang menghasilkan fungsi lag standar dan mengenali alasan praktis pembatasan nilai β.</p>
<h4>Poin bahasan</h4><p>Bahas rasio resistor, konstanta waktu, pengaruh toleransi komponen, pembebanan tahap berikutnya, serta kebutuhan impedansi masukan tinggi atau penyangga.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk jaringan dengan C seri dan R₁ serta R₂ sebagai pembagi keluaran, C(s) = (1 + sR₂C)/(1 + s(R₁ + R₂)C), dengan β = (R₁ + R₂)/R₂. (Rujukan: Ogata, 2010, Bab 7; Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi T = (R₁ + R₂)C dan β = (R₁ + R₂)/R₂; periksa toleransi, impedansi sumber dan beban, lalu verifikasi respons aktual melalui pengukuran atau simulasi rangkaian.</p>
<h4>Contoh &amp; latihan</h4><p>Jika R₁ = 30 kΩ, R₂ = 10 kΩ, dan C = 2 μF, β = 4 dan T = 0,08 s. Latihan: hitung β dan T untuk R₁ = 24 kΩ, R₂ = 8 kΩ, dan C = 1 μF.</p>
<h4>Batas Cakupan</h4><p>Batas β maksimum bergantung pada komponen, impedansi antartahap, derau, dan kebutuhan desain; tidak ada satu nilai universal yang berlaku bagi seluruh implementasi.</p>
<h4>Keterkaitan</h4><p>Realisasi RC menerjemahkan parameter matematis menjadi komponen, sementara respons Bode membantu memeriksa apakah rangkaian nyata mendekati karakteristik ideal yang dirancang.</p>
<h4>Kesalahan umum</h4><p>Jangan menaikkan β hanya dengan memperbesar rasio resistor tanpa memeriksa pembebanan dan toleransi; keduanya dapat menggeser frekuensi patah serta mengubah respons aktual.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Struktur Matematis dan Karakteristik Kompensator Lag–Lead</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model, pemisahan pita frekuensi, interaksi parameter, geometri kutub–nol, dan implikasi perangkat keras kompensator lag–lead, tanpa merancang sistem lengkap.</p>
<details>
<summary><h3>A. Fungsi alih gabungan dua tahap lag dan lead dalam bentuk seri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan kompensator lag–lead sebagai hasil kali dua tahap dan menjelaskan arti parameter setiap tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana fungsi alih lag dan lead disusun secara seri, serta bagaimana parameter tiap tahap menentukan letak kutub, letak nol, dan penguatan frekuensi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup bentuk kanonik kedua tahap, fungsi alih total, penguatan frekuensi rendah dan tinggi, serta asumsi bahwa kedua tahap terhubung tanpa dinamika tambahan.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan C_lag(s) = (1 + αT₁s)/(1 + T₁s) dan C_lead(s) = (1 + βT₂s)/(1 + T₂s), dengan 0 &lt; α &lt; 1 dan β &gt; 1. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi gabungan ialah C(s) = K C_lag(s)C_lead(s). Kalikan pembilang dan penyebut, lalu catat empat frekuensi sudut: 1/T₁, 1/(αT₁), 1/(βT₂), dan 1/T₂.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk α = 0,25, T₁ = 4 s, β = 3, dan T₂ = 0,2 s, tulis C(s) dengan K = 1 dan tentukan frekuensi sudut setiap faktor. Latihan: ulangi dengan K = 2.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan model linear kontinu dan tidak membahas realisasi rangkaian op-amp, pembatas aktuator, kuantisasi, ataupun penalaan parameter berdasarkan spesifikasi plant tertentu.</p>
<h4>Keterkaitan</h4><p>Bentuk seri menjadi dasar untuk membahas pemisahan pita pada subbab B, membaca perubahan Bode pada subbab C, dan menafsirkan lokasi kutub–nol pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar pembilang dan penyebut saat menetapkan tahap lag atau lead; pastikan pula konstanta penguatan K dinyatakan terpisah dari rasio frekuensi tiap tahap.</p>
</details>
<details>
<summary><h3>B. Pemisahan pita frekuensi kerja antara bagian lag dan bagian lead</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerangkan penempatan frekuensi sudut agar kontribusi lag dan lead terutama bekerja pada wilayah frekuensi berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pemisahan pita sebagai strategi mengurangi tumpang tindih kontribusi kedua tahap, sehingga koreksi keadaan tunak dan margin kestabilan dapat dirancang lebih terarah.</p>
<h4>Poin bahasan</h4><p>Uraikan pita frekuensi sudut lag, pita kenaikan fase lead, jarak antarpita, serta konsekuensi praktis ketika kedua daerah perubahan magnitudo atau fase saling bertumpang tindih.</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi sudut lag adalah 1/T₁ dan 1/(αT₁); frekuensi sudut lead adalah 1/(βT₂) dan 1/T₂. (Rujukan: Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung keempat frekuensi sudut, urutkan dari rendah ke tinggi, lalu periksa jarak logaritmik antardaerah. Pilih pemisahan yang meminimalkan tumpang tindih tanpa mengabaikan kebutuhan respons sistem.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan α = 0,2 dan T₁ = 5 s, sudut lag berada pada 0,2 dan 1 rad/s. Dengan β = 4 dan T₂ = 0,1 s, sudut lead berada pada 2,5 dan 10 rad/s. Latihan: bandingkan jarak antarpita jika T₂ = 0,05 s.</p>
<h4>Batas Cakupan</h4><p>Pemisahan pita di sini merupakan pedoman pembacaan dan penataan frekuensi, bukan jaminan kestabilan atau kinerja; verifikasi tetap memerlukan analisis sistem lingkar terbuka dan tertutup.</p>
<h4>Keterkaitan</h4><p>Hasil pemisahan membantu menafsirkan interaksi parameter pada Bode total dalam subbab C, sementara geometri kutub–nol yang bersesuaian dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap kedua tahap sepenuhnya independen hanya karena frekuensi sudutnya berjauhan; penjumlahan fase dan magnitudo tetap berlangsung pada seluruh rentang frekuensi.</p>
</details>
<details>
<summary><h3>C. Interaksi parameter α, β, T_1, dan T_2 pada plot Bode total</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan perubahan parameter lag dan lead dengan perubahan magnitudo serta fase pada plot Bode gabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi pengaruh kualitatif setiap parameter terhadap frekuensi sudut, kedalaman atenuasi, puncak fase, dan posisi perubahan pada respons frekuensi total.</p>
<h4>Poin bahasan</h4><p>Bandingkan peran α terhadap lag, β terhadap lead, serta T₁ dan T₂ sebagai parameter skala waktu; tekankan bahwa respons total merupakan penjumlahan magnitudo dalam dB dan fase.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk lag, α mengatur rasio penguatan frekuensi tinggi terhadap rendah; untuk lead, β menentukan rasio tersebut secara terbalik pada bentuk kanonik di subbab A. (Rujukan: Dorf &amp; Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi C(jω) dengan mengganti s oleh jω. Magnitudo total dalam dB dijumlahkan per tahap, demikian pula fase; geser T₁ atau T₂ untuk memindahkan sudut tanpa mengubah rasio tetap tahap.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lag dengan α = 0,1, rasio magnitudo frekuensi tinggi terhadap rendah ialah 0,1 atau −20,0 dB. Latihan: tentukan rasio tersebut dalam dB untuk lead dengan β = 5.</p>
<h4>Batas Cakupan</h4><p>Uraian membatasi diri pada interpretasi asimtotik dan bentuk umum Bode, bukan perhitungan numerik lengkap respons tertutup, margin kestabilan, derau sensor, atau sensitivitas parameter.</p>
<h4>Keterkaitan</h4><p>Plot Bode total memperlihatkan akibat pemisahan pita dari subbab B, sedangkan frekuensi sudut yang sama dapat dipetakan sebagai jarak kutub–nol pada bidang s.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan magnitudo linear seolah-olah berada dalam dB, atau menganggap perubahan T hanya mengubah penguatan; T menggeser frekuensi sudut dan fase terhadap frekuensi.</p>
</details>
<details>
<summary><h3>D. Geometri kutub–nol dipol berdekatan pada bidang kompleks s</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan pasangan kutub dan nol yang berdekatan dengan pendekatan pembatalan dinamika pada bidang kompleks s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan lokasi kutub dan nol tahap lag–lead serta memahami kapan pasangan berdekatan memberi pengaruh terbatas pada respons, tanpa menyamakan kedekatan dengan pembatalan sempurna.</p>
<h4>Poin bahasan</h4><p>Bahas sumbu real negatif, frekuensi sudut sebagai jarak dari titik asal, dipol kutub–nol, serta dampak ketidakpastian model ketika pembatalan direncanakan terlalu rapat.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor 1 + τs memiliki nol di s = −1/τ; faktor penyebut 1 + τs memiliki kutub di titik yang sama. (Rujukan: Ogata, 2010, Bab 6 dan 7; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap faktor, hitung s = −1/τ, tandai kutub dengan × dan nol dengan ○, lalu bandingkan jarak pasangan. Periksa juga stabilitas internal plant dan pengendali sebelum menyimpulkan pembatalan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada faktor lag dengan T₁ = 6 s dan α = 0,2, kutub berada di −0,1667 rad/s dan nol di −0,8333 rad/s. Latihan: gambarkan keduanya pada sumbu real dan tentukan urutannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menggunakan model rasional kontinu dan tidak membahas lintasan akar lengkap, pole-zero cancellation pada perangkat digital, atau jaminan ketahanan terhadap ketidakpastian plant.</p>
<h4>Keterkaitan</h4><p>Geometri kutub–nol memberikan pandangan bidang s terhadap frekuensi sudut dalam Bode; pertimbangan realisasi dan sensitivitas berlanjut pada perbandingan perangkat keras di subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut kutub dan nol berdekatan sebagai identik, dan jangan menghapus dinamika plant yang tidak stabil hanya karena tampak hampir dibatalkan oleh pengendali.</p>
</details>
<details>
<summary><h3>E. Perbandingan kompleksitas perangkat keras lag–lead terhadap PID</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan kebutuhan realisasi dan penalaan lag–lead dengan PID tanpa menetapkan satu struktur sebagai pilihan universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kompleksitas implementasi, jumlah parameter, kemudahan penalaan, dan konsekuensi derau pada kompensator lag–lead dibandingkan pengendali PID dalam konteks kendali mekatronika.</p>
<h4>Poin bahasan</h4><p>Bahas blok dinamika, pilihan realisasi analog atau digital, kebutuhan penapisan derivatif PID, serta pengaruh derau dan keterbatasan aktuator terhadap keputusan implementasi.</p>
<h4>Definisi &amp; notasi</h4><p>PID ideal memiliki aksi proporsional, integral, dan derivatif; kompensator lag–lead menyusun dua jaringan orde satu. (Rujukan: Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 6; Åström &amp; Murray, 2021, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah keadaan dinamis, parameter yang perlu ditala, kebutuhan penyaring, dan batas implementasi. Nilai realisasi terhadap sasaran margin, galat tunak, rentang frekuensi, derau, serta kemampuan perangkat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kendali posisi robot dengan encoder berderau, bandingkan kebutuhan penyaring derivatif PID dengan pemilihan pita lead dan lag. Latihan: buat tabel kriteria untuk pengendali digital dengan satu masukan aktuator.</p>
<h4>Batas Cakupan</h4><p>Perbandingan bersifat konseptual; biaya komponen, kode kendali, waktu komputasi, sertifikasi keselamatan, dan kinerja kuantitatif harus dinilai untuk perangkat serta aplikasi yang ditentukan.</p>
<h4>Keterkaitan</h4><p>Model seri, pemisahan pita, plot Bode, dan geometri kutub–nol dari subbab sebelumnya menyediakan dasar analisis untuk memilih struktur implementasi yang sesuai.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan PID selalu lebih sederhana karena namanya ringkas, atau menganggap lag–lead selalu lebih rumit; realisasi aktual bergantung pada arsitektur, spesifikasi, dan perangkat.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Prinsip Desain Kompensator Lead Menggunakan Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang kompensator lead dengan root locus untuk sasaran kutub dominan, tanpa membahas perancangan lag atau validasi perangkat keras.</p>
<details>
<summary><h3>A. Translasi spesifikasi ζ dan ω_n menjadi kutub dominan sasaran s_d</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah spesifikasi redaman dan frekuensi alami menjadi lokasi kutub kompleks yang diinginkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pasangan kutub dominan sasaran dari persyaratan rasio redaman ζ dan frekuensi alami takteredam ω_n, lalu menghubungkannya dengan perkiraan respons transien sistem orde dua.</p>
<h4>Poin bahasan</h4><p>Bahas bagian real dan imajiner kutub, pengaruh ζ terhadap overshoot, hubungan ω_n dengan skala waktu, serta asumsi bahwa pasangan kutub sasaran mendominasi dinamika sistem.</p>
<h4>Definisi &amp; notasi</h4><p>ζ adalah rasio redaman, ω_n adalah frekuensi alami dalam rad/s, dan s_d adalah kutub sasaran. Untuk pasangan underdamped, s_d = −ζω_n ± jω_n√(1 − ζ²). (Rujukan: Ogata, 2010, Bab 6; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan ζ dari overshoot yang diizinkan bila tersedia, pilih ω_n berdasarkan kebutuhan kecepatan, lalu hitung σ = ζω_n dan ω_d = ω_n√(1 − ζ²); tetapkan s_d = −σ ± jω_d.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk ζ = 0,5 dan ω_n = 4 rad/s, diperoleh s_d = −2 ± j3,46 rad/s. Latihan: hitung pasangan kutub sasaran untuk ζ = 0,6 dan ω_n = 5 rad/s.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini menetapkan sasaran berdasarkan pendekatan orde dua; pengaruh kutub, nol, saturasi, keterlambatan, dan ketidakpastian model perlu diperiksa terpisah sebelum menerima spesifikasi.</p>
<h4>Keterkaitan</h4><p>Pasangan s_d yang dipilih menjadi titik evaluasi syarat sudut pada subbab B dan menyediakan sasaran kinerja yang akan diperiksa kembali terhadap respons tangga pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan lazim ialah mengabaikan faktor √(1 − ζ²), memakai frekuensi dalam satuan tidak konsisten, atau menganggap kutub sasaran pasti dominan tanpa meninjau kutub sistem lainnya.</p>
</details>
<details>
<summary><h3>B. Perhitungan kekurangan sudut (angle deficiency) menuju titik s_d</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung sudut yang perlu disediakan kompensator agar titik sasaran memenuhi syarat sudut root locus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan besar kekurangan sudut dari pole dan zero plant pada s_d, sebagai dasar kuantitatif untuk memilih zero dan pole kompensator lead.</p>
<h4>Poin bahasan</h4><p>Bahas kontribusi sudut setiap pole dan zero, konvensi tanda, penjumlahan sudut cabang root locus, serta pemeriksaan kuadran ketika menghitung sudut dari vektor kompleks.</p>
<h4>Definisi &amp; notasi</h4><p>Angle deficiency adalah sudut tambahan yang diperlukan agar jumlah sudut pole dikurangi sudut zero bernilai kelipatan ganjil 180°. θ_i dan φ_i menyatakan sudut vektor dari pole dan zero ke s_d. (Rujukan: Ogata, 2010, Bab 6; Dorf dan Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan plant menjadi pole dan zero, hitung sudut tiap vektor menuju s_d, lalu evaluasi Δφ = (2k + 1)180° − [Σθ_i − Σφ_i] dengan memilih k agar kekurangan sudut dinyatakan konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1/[s(s + 2)] pada s_d = −1 + j√3, sudut pole adalah 120° dan 60°; jumlahnya 180°, sehingga kekurangan sudutnya 0°. Latihan: hitung kekurangan sudut G(s) = 1/[s(s + 4)] pada s_d = −2 + j2.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini mengasumsikan model rasional kontinu dan umpan balik negatif satuan; perubahan konfigurasi umpan balik mengubah persamaan karakteristik serta penerapan syarat sudut.</p>
<h4>Keterkaitan</h4><p>Nilai kekurangan sudut menjadi masukan bagi metode bisektor pada subbab C; kesalahan sudut akan menggeser lokasi pole kompensator dan menghalangi s_d berada pada root locus.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum meliputi memakai sudut tanpa memperhatikan kuadran, mencampur kontribusi pole dan zero, atau memilih kelipatan 180° yang tidak memenuhi cabang root locus yang dimaksud.</p>
</details>
<details>
<summary><h3>C. Aturan penempatan nol dan kutub lead dengan metode bisektor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan geometri sudut untuk menempatkan zero dan pole lead berdasarkan kekurangan sudut pada titik sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan lokasi zero dan pole real kompensator lead yang menyumbangkan sudut yang diperlukan di s_d, sambil menjaga pole kompensator lebih ke kiri daripada zeronya.</p>
<h4>Poin bahasan</h4><p>Bahas garis real negatif, sudut kompensator di s_d, pembagian sudut melalui geometri bisektor, serta pilihan lokasi praktis yang tetap harus diuji pada root locus lengkap.</p>
<h4>Definisi &amp; notasi</h4><p>Kompensator lead ditulis G_c(s) = K_c(s + z_c)/(s + p_c), dengan z_c dan p_c positif serta z_c kurang dari p_c. Sudut tambahannya adalah sudut dari zero dikurangi sudut dari pole. (Rujukan: Nise, 2019, Bab 9; Franklin, Powell, dan Emami-Naeini, 2019, Bab 5.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kekurangan sudut Δφ, tetapkan posisi awal zero dan pole pada sumbu real negatif, gambar vektor ke s_d, lalu sesuaikan jaraknya sampai selisih sudut sama dengan Δφ; verifikasi posisi melalui syarat sudut.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk s_d = −2 + j3, zero −1 memberi sudut 71,6° dan pole −5 memberi 36,9°, sehingga kompensator menyumbang sekitar 34,7°. Latihan: tentukan pasangan sudut untuk s_d = −3 + j4, zero −1, dan pole −7.</p>
<h4>Batas Cakupan</h4><p>Metode bisektor memberi konstruksi geometris, bukan jaminan kinerja keseluruhan; lokasi yang dipilih tetap memerlukan pemeriksaan magnitudo, dinamika pole lain, batas aktuator, dan sensitivitas derau.</p>
<h4>Keterkaitan</h4><p>Lokasi zero dan pole yang memenuhi syarat sudut menentukan bentuk G_c(s); subbab D kemudian menghitung K_c agar syarat magnitudo juga terpenuhi di s_d.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah membalik urutan zero dan pole lead, menyamakan kontribusi sudut dengan sudut vektor tunggal, atau tidak menguji kembali jumlah sudut setelah pembulatan lokasi.</p>
</details>
<details>
<summary><h3>D. Penentuan penguatan K_c melalui syarat magnitudo root locus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung penguatan kompensator dari syarat magnitudo setelah lokasi zero dan pole memenuhi syarat sudut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan K_c yang menempatkan s_d pada root locus sistem terkompensasi, dengan memperhitungkan magnitudo plant dan faktor zero-pole kompensator.</p>
<h4>Poin bahasan</h4><p>Bahas syarat magnitudo loop terbuka, perhitungan magnitudo kompleks, pemisahan penguatan plant dari K_c, serta verifikasi hasil melalui substitusi kembali ke persamaan karakteristik.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat magnitudo root locus adalah |G_c(s_d)G(s_d)| = 1 untuk umpan balik negatif satuan. K_c menyatakan penguatan skalar kompensator; magnitudo setiap faktor dihitung dari jarak kompleks ke s_d. (Rujukan: Ogata, 2010, Bab 6; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Jika G_c(s) = K_c(s + z_c)/(s + p_c), hitung K_c = 1/|G(s_d)| × |s_d + p_c|/|s_d + z_c|; gunakan nilai positif dan pastikan syarat sudut tetap terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1/[s(s + 2)], s_d = −1 + j√3, dan G_c(s) = K_c(s + 1)/(s + 4), diperoleh |G(s_d)| = 0,25 serta rasio jarak kompensator 2; maka K_c = 2. Latihan: hitung K_c untuk G(s) = 2/[s(s + 3)] pada s_d = −1 + j2 dengan zero −1 dan pole −5.</p>
<h4>Batas Cakupan</h4><p>Hasil ini berlaku pada model linear kontinu dan umpan balik negatif satuan; implementasi digital, saturasi, variasi parameter, serta keterbatasan aktuator dapat mengubah kinerja aktual.</p>
<h4>Keterkaitan</h4><p>Penguatan hasil perhitungan melengkapi desain geometri subbab C. Pole loop tertutup yang terbentuk kemudian harus dibandingkan dengan asumsi dominansi dan respons tangga pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai kebalikan rasio jarak, menghitung magnitudo tanpa akar jumlah kuadrat, atau mencampur K_c dengan penguatan plant yang sudah tercakup dalam G(s).</p>
</details>
<details>
<summary><h3>E. Pemeriksaan pengaruh kutub non-dominan dan nol terhadap respons tangga</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah dinamika selain pasangan kutub sasaran mengubah respons tangga secara berarti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai validitas pendekatan kutub dominan dengan membandingkan seluruh pole dan zero loop tertutup serta mengamati respons tangga sistem terkompensasi.</p>
<h4>Poin bahasan</h4><p>Bahas jarak pole non-dominan dari s_d, pengaruh zero dekat pasangan dominan, perubahan overshoot dan waktu naik, serta perbandingan simulasi dengan perkiraan orde dua.</p>
<h4>Definisi &amp; notasi</h4><p>Kutub non-dominan adalah pole loop tertutup yang pengaruh transiennya relatif lebih cepat daripada pasangan sasaran; zero adalah pembilang fungsi alih yang dapat membentuk respons. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6; Dorf dan Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung semua pole dan zero loop tertutup, bandingkan skala bagian realnya, lalu simulasikan masukan tangga dan ukur overshoot, waktu naik, serta waktu tunak; ulangi untuk model tanpa zero sebagai pembanding.</p>
<h4>Contoh &amp; latihan</h4><p>Model dengan pole sasaran −2 ± j3,46 dan pole tambahan −10 memiliki pole tambahan yang lebih cepat; simulasi tetap diperlukan untuk menilai dampak zero. Latihan: bandingkan respons tangga model dengan zero −1 dan tanpa zero, untuk pole tertutup sama −2 ± j3.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini berfokus pada model linear dan respons tangga; analisis derau, margin kestabilan, saturasi, dan ketahanan terhadap variasi parameter memerlukan evaluasi tersendiri.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan dapat mengharuskan penyesuaian lokasi kompensator pada subbab C atau pengulangan perhitungan K_c pada subbab D agar perilaku keseluruhan mendekati spesifikasi.</p>
<h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menyimpulkan dominansi dari letak pole saja, mengabaikan zero dekat pole sasaran, atau menerima respons berdasarkan simulasi tanpa memeriksa kestabilan dan seluruh pole loop tertutup.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Desain Kompensator Lag Menggunakan Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan kompensator lag dengan root locus untuk meningkatkan akurasi keadaan tunak sambil membatasi pergeseran kutub dominan dan menilai konsekuensi respons transien.</p>
<details>
<summary><h3>A. Peningkatan konstanta galat tunak dengan syarat pergeseran kutub kecil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan peningkatan konstanta galat tunak dengan penempatan kutub dan zero lag yang tidak mengubah lokasi kutub dominan secara berarti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan sasaran peningkatan konstanta galat tunak tanpa mengorbankan karakteristik transien yang sudah memenuhi spesifikasi. Perancangan mempertahankan titik kerja root locus dekat kutub dominan pilihan.</p>
<h4>Poin bahasan</h4><p>Konstanta galat tunak bergantung pada tipe sistem dan penguatan frekuensi rendah. Lag meningkatkan penguatan frekuensi rendah relatif terhadap daerah kutub dominan, dengan tambahan sudut kecil di titik desain.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan C(s) = K_c(s + z_c)/(s + p_c), dengan p_c dan z_c positif serta p_c kurang dari z_c. Rasio z_c/p_c menaikkan penguatan frekuensi rendah. (Rujukan: Ogata, 2010, Bab 6–7; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan K_p, K_v, atau K_a sesuai tipe sistem, lalu hitung konstanta sasaran. Tempatkan z_c dan p_c dekat titik asal, dengan p_c lebih dekat, agar kontribusi sudut pada s_d kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sistem tipe 0 memiliki K_p awal 4 dan sasaran 20, peningkatan yang diperlukan ialah lima kali. Latihan: tentukan konstanta posisi sasaran bila K_p awal 3 dan galat tunak langkah perlu diperkecil empat kali.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan sasaran dan prinsip kompromi, bukan menyelesaikan seluruh root locus atau membuktikan kestabilan untuk semua nilai penguatan. Model harus memenuhi asumsi umpan balik yang dinyatakan.</p>
<h4>Keterkaitan</h4><p>Rasio peningkatan yang diperoleh menjadi dasar pemilihan z_c/p_c pada subbab B. Syarat sudut pada s_d kemudian diperiksa pada subbab C sebelum K_c dihitung ulang.</p>
<h4>Kesalahan umum</h4><p>Menyamakan peningkatan konstanta galat dengan penurunan galat dalam rasio yang sama tanpa memeriksa tipe sistem. Mengabaikan kestabilan lup tertutup dan spesifikasi transien juga dapat menghasilkan rancangan yang tidak layak.</p>
</details>
<details>
<summary><h3>B. Aturan penempatan rasio z_c/p_c mendekati nisbah kenaikan galat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara memilih rasio zero terhadap kutub lag dari kebutuhan peningkatan konstanta galat tunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan rasio z_c/p_c dari perbandingan konstanta galat sasaran terhadap konstanta awal. Aturan ini memberi nilai awal desain, bukan pengganti pemeriksaan respons lup tertutup.</p>
<h4>Poin bahasan</h4><p>Pada frekuensi rendah, faktor kompensator mendekati K_c z_c/p_c. Jika K_c dipertahankan saat perbandingan awal, rasio zero terhadap kutub mendekati faktor peningkatan konstanta galat yang dibutuhkan.</p>
<h4>Definisi &amp; notasi</h4><p>Nyatakan M = K_sasaran/K_awal untuk konstanta galat yang sama. Dengan K_c tetap dan frekuensi rendah, z_c/p_c ≈ M; rujukan: Nise (2019), Bab 9; Dorf dan Bishop (2022), Bab 10. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung M, pilih z_c/p_c ≈ M, lalu pilih z_c cukup dekat titik asal dan tetapkan p_c = z_c/M. Verifikasi bahwa p_c &lt; z_c dan evaluasi sudut kompensator di s_d.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kenaikan konstanta posisi lima kali, pilih rasio awal z_c/p_c ≈ 5; jika z_c = 0,10 rad/s, maka p_c = 0,02 rad/s. Latihan: rancang pasangan z_c dan p_c untuk M = 4 dengan z_c = 0,08 rad/s.</p>
<h4>Batas Cakupan</h4><p>Aturan rasio mengasumsikan penguatan K_c yang sama saat membandingkan konstanta awal dan sasaran. Jika K_c berubah, konstanta harus dihitung kembali dari fungsi alih lup terbuka yang telah dikompensasi.</p>
<h4>Keterkaitan</h4><p>Nilai z_c dan p_c yang dipilih menentukan sumbangan sudut lag di s_d. Subbab C membatasi sumbangan tersebut, sedangkan subbab D memeriksa penguatan dan kutub dominan hasil desain.</p>
<h4>Kesalahan umum</h4><p>Menggunakan p_c/z_c sebagai faktor peningkatan tanpa mengubah definisi rasio. Kekeliruan lain ialah memilih pasangan zero dan kutub berjauhan dari titik asal sehingga sudut di s_d tidak lagi kecil.</p>
</details>
<details>
<summary><h3>C. Batasan sudut sumbangan negatif kurang dari 5 derajat di titik s_d</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji apakah pasangan zero dan kutub lag memberi kontribusi sudut negatif yang cukup kecil pada titik desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan kompensator lag tidak menggeser secara berarti syarat sudut root locus pada titik s_d. Pemeriksaan ini membantu menjaga kutub dominan terpilih tetap dekat dengan sasaran transien awal.</p>
<h4>Poin bahasan</h4><p>Zero lag menghasilkan sudut dari s_d menuju −z_c, sedangkan kutubnya menghasilkan sudut menuju −p_c. Karena p_c &lt; z_c, selisih kontribusinya negatif; besar selisih perlu dibatasi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk s_d = σ_d + jω_d, sudut lag ialah φ_lag = arg(s_d + z_c) − arg(s_d + p_c). Rujukan: Ogata (2010), Bab 6–7; Franklin, Powell, dan Emami-Naeini (2019), Bab 5–6. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung φ_lag dari argumen vektor menuju zero dan kutub, dengan konvensi sudut yang konsisten. Terima rancangan bila besar sudut negatif kurang dari 5°; jika tidak, dekatkan keduanya ke titik asal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk s_d = −2 + j3 dan z_c = 0,10, p_c = 0,02, hitung selisih argumen dari vektor menuju −0,10 dan −0,02, lalu bandingkan besar sudut negatifnya dengan 5°. Latihan: ulangi pemeriksaan untuk s_d = −1 + j2 dengan pasangan yang sama.</p>
<h4>Batas Cakupan</h4><p>Batas 5° merupakan kriteria praktis desain, bukan jaminan universal bahwa pergeseran kutub pasti dapat diabaikan. Pemeriksaan sudut tidak menggantikan analisis kestabilan, margin, atau simulasi respons.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan menentukan apakah pasangan lag dapat dipertahankan atau perlu dipindahkan. Setelah memenuhi batas sudut, rancangan dilanjutkan dengan perhitungan K_c serta pencarian kutub dominan baru.</p>
<h4>Kesalahan umum</h4><p>Menghitung sudut kutub dikurangi sudut zero dengan urutan terbalik sehingga tanda kontribusi keliru. Sudut harus dihitung dari vektor yang benar dan memakai satuan derajat secara konsisten.</p>
</details>
<details>
<summary><h3>D. Verifikasi ulang penguatan K_c dan lokasi kutub dominan baru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memvalidasi syarat besar dan sudut setelah kompensator ditambahkan, lalu menentukan perubahan lokasi kutub lup tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan penguatan yang memenuhi syarat besar root locus untuk titik kandidat, kemudian memeriksa apakah kutub dominan aktual tetap sesuai spesifikasi transien dan peningkatan galat tunak.</p>
<h4>Poin bahasan</h4><p>Penambahan lag mengubah besar dan sudut fungsi alih lup terbuka. Karena itu, nilai penguatan awal tidak boleh dianggap otomatis memenuhi syarat root locus setelah kompensasi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk L(s) = K_c C_0(s)(s + z_c)/(s + p_c), syarat root locus ialah ∠L(s_d) = (2k + 1)180° dan |L(s_d)| = 1. Rujukan: Nise (2019), Bab 9; Dorf dan Bishop (2022), Bab 10. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan syarat sudut untuk memeriksa s_d, lalu hitung K_c = 1/|C_0(s_d)(s_d + z_c)/(s_d + p_c)|. Bentuk polinom karakteristik tertutup dan cari semua akarnya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 6/[s(s + 2)] dan pasangan z_c = 0,10, p_c = 0,02, hitung K_c pada s_d = −1 + j2 setelah memastikan syarat sudut. Latihan: tentukan akar lup tertutup dan identifikasi pasangan dominannya.</p>
<h4>Batas Cakupan</h4><p>Perhitungan di titik s_d hanya sah bila syarat sudut terpenuhi. Jika tidak, titik tersebut bukan titik root locus untuk penguatan real positif dan rancangan perlu disesuaikan.</p>
<h4>Keterkaitan</h4><p>Lokasi akar baru menguji asumsi pergeseran kecil yang digunakan sejak subbab A. Perubahan akar dan bentuk respons mengantar pada pembahasan ekor lambat di subbab E.</p>
<h4>Kesalahan umum</h4><p>Menghitung K_c dari syarat besar saja tanpa memeriksa syarat sudut. Mengabaikan akar non-dominan atau menyebut kutub kandidat sebagai kutub aktual tanpa mencari akar karakteristik juga keliru.</p>
</details>
<details>
<summary><h3>E. Efek ekor respons lambat (long tail) akibat dipol dekat titik asal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai konsekuensi zero dan kutub lag yang berdekatan dekat titik asal terhadap komponen lambat respons waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa kompensator yang memperbaiki galat tunak dapat memperpanjang waktu mencapai keadaan tunak. Evaluasi respons harus mencakup kontribusi modus lambat, bukan hanya kutub dominan awal.</p>
<h4>Poin bahasan</h4><p>Kutub lag dekat titik asal menghasilkan modus dengan peluruhan lambat. Zero yang berdekatan dapat mengurangi residu modus dalam kondisi tertentu, tetapi tidak menjamin ekor respons hilang pada semua masukan dan keluaran.</p>
<h4>Definisi &amp; notasi</h4><p>Dipol adalah pasangan pole-zero yang berdekatan; pada lag, keduanya berada di −p_c dan −z_c dengan p_c kurang dari z_c. (Rujukan: Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5–6; Åström &amp; Murray, 2021, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa semua pole tertutup dan residu respons. Untuk pole riil −p_c, skala waktu lokalnya sekitar 1/p_c; validasi waktu tunak dengan simulasi dan kriteria galat yang dinyatakan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan p_c = 0,02 rad/s, skala waktu lokal pole lag sekitar 50 s; nilai ini menunjukkan potensi dinamika lambat, bukan waktu tunak pasti. Latihan: bandingkan skala waktu untuk p_c = 0,05 rad/s.</p>
<h4>Batas Cakupan</h4><p>Perkiraan 1/p_c hanya menggambarkan skala waktu pole tersebut, bukan prediksi lengkap waktu tunak. Respons aktual bergantung pada residu, pole lain, zero, masukan, dan toleransi galat.</p>
<h4>Keterkaitan</h4><p>Temuan ini melengkapi verifikasi kutub dominan pada subbab D: desain yang memenuhi galat tunak dan sudut tetap harus dinilai dari seluruh respons waktu dan spesifikasi waktu tunak.</p>
<h4>Kesalahan umum</h4><p>Menganggap dipol dekat pasti saling meniadakan sempurna, atau mengabaikan pole lambat karena residunya tampak kecil. Validasi numerik dan respons simulasi diperlukan untuk memastikan dampaknya.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Desain Kompensator Lag–Lead Menggunakan Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan berurutan kompensator lag–lead dengan root locus untuk memenuhi sasaran respons transien dan galat tunak, tanpa menggantikan verifikasi lengkap kestabilan serta kinerja implementasi.</p>
<details>
<summary><h3>A. Urutan dua tahap: penempatan kutub dominan dulu lalu koreksi galat</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan urutan desain agar kompensasi galat tunak tidak menggeser sasaran respons transien secara tidak terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan alur desain dua tahap: tentukan kutub dominan berdasarkan spesifikasi transien, lalu tambahkan koreksi galat tunak dengan jaringan lag yang dirancang agar pengaruhnya pada sudut relatif kecil.</p>
<h4>Poin bahasan</h4><p>Ubah waktu tunak, rasio redaman, dan galat yang diizinkan menjadi sasaran kutub; susun root locus lead; kemudian evaluasi konstanta galat dan kebutuhan lag sebelum menguji keseluruhan sistem.</p>
<h4>Definisi &amp; notasi</h4><p>Kutub dominan ialah kutub loop tertutup yang paling menentukan respons; ζ menyatakan rasio redaman, ωₙ frekuensi alami, dan K_v konstanta galat kecepatan. (Rujukan: Ogata, 2010, Bab 6; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pasangan dominan, gunakan s_d = −ζωₙ ± jωₙ√(1−ζ²) dan pendekatan T_s ≈ 4/(ζωₙ) untuk kriteria 2%; rancang lead pada s_d, lalu hitung ulang akar sesudah penambahan lag.</p>
<h4>Contoh &amp; latihan</h4><p>Jika T_s sasaran ialah 2 s dan ζ = 0,5, pendekatan memberi ζωₙ = 2 rad/s serta ωₙ = 4 rad/s. Latihan: tentukan pasangan kutub sasaran untuk T_s = 3 s dan ζ = 0,6.</p>
<h4>Batas Cakupan</h4><p>Pendekatan kutub dominan berlaku bila kutub lain cukup jauh dan tidak menimbulkan residu besar; subbab ini belum membahas batas aktuator, saturasi, derau pengukuran, maupun ketidakpastian model.</p>
<h4>Keterkaitan</h4><p>Hasil penetapan sasaran transien menjadi masukan bagi subbab B untuk menghitung kekurangan sudut lead, lalu menjadi acuan bagi pemilihan lag dan pemeriksaan akar lengkap.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menganggap pasangan kutub sasaran pasti berada pada root locus, memakai pendekatan T_s tanpa menyebut kriteria, atau mengabaikan pengaruh kutub tambahan terhadap respons aktual.</p>
</details>
<details>
<summary><h3>B. Integrasi kekurangan sudut tahap lead dengan target K_v baru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan syarat sudut root locus untuk lead dengan target K_v yang kelak dipenuhi melalui tahap lag.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kekurangan sudut pada titik kutub sasaran, menentukan kontribusi jaringan lead, dan memisahkan pekerjaan peningkatan galat tunak agar tidak membebani tahap penempatan kutub transien.</p>
<h4>Poin bahasan</h4><p>Evaluasi sudut plant pada s_d, pilih nol dan kutub lead yang menyumbang sudut positif, lalu hitung K_v awal dan K_v target untuk memperoleh rasio peningkatan yang dibutuhkan oleh lag.</p>
<h4>Definisi &amp; notasi</h4><p>Kekurangan sudut adalah selisih terhadap kelipatan ganjil 180° pada syarat sudut root locus; untuk sistem tipe satu, K_v = lim s→0 sG(s)C(s). (Rujukan: Nise, 2019, Bab 9; Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5–6.)</p>
<h4>Rumus &amp; prosedur</h4><p>At s_d, tentukan φ_req = 180° − |φ_plant| modulo 360°; pilih z_lead dan p_lead sehingga arg(s_d+z_lead) − arg(s_d+p_lead) ≈ φ_req, lalu hitung rasio K_v,target ÷ K_v,awal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk K_v awal 4 dan target 12, galat ramp berubah dari 1/4 menjadi 1/12, sehingga peningkatan K_v yang diminta ialah 3 kali. Latihan: hitung rasio untuk K_v awal 2,5 dan target 10.</p>
<h4>Batas Cakupan</h4><p>Perhitungan sudut dan K_v ini merupakan tahap sintesis awal; nilai komponen belum dinyatakan layak sebelum persamaan karakteristik lengkap, kestabilan, serta sensitivitas terhadap variasi parameter diperiksa.</p>
<h4>Keterkaitan</h4><p>Kekurangan sudut menentukan pasangan nol-kutub lead, sedangkan rasio konstanta galat menjadi sasaran penempatan pasangan lag pada subbab C tanpa mengubah sudut dominan secara berarti.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan rasio peningkatan K_v dengan nilai β tanpa memeriksa bentuk jaringan, dan jangan menghitung sudut lead pada titik yang berbeda dari kutub sasaran terpilih.</p>
</details>
<details>
<summary><h3>C. Penentuan kutub dan nol tahap lag agar tidak merusak sudut lead</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menempatkan nol dan kutub lag dekat titik asal agar K_v naik dengan gangguan sudut yang terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih parameter lag berdasarkan rasio K_v yang diperlukan, menjaga pasangan lag cukup dekat dengan asal dibanding kutub dominan, dan mengukur kembali perubahan sudut pada titik desain.</p>
<h4>Poin bahasan</h4><p>Definisikan faktor lag dengan β lebih dari satu; letakkan nol pada −z_lag dan kutub pada −z_lag/β; kemudian periksa kontribusi sudut, penguatan frekuensi rendah, serta akar loop tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C_lag(s) = (s+z_lag)/(s+p_lag), p_lag = z_lag/β dan β lebih dari satu; rasio magnitudo frekuensi rendah terhadap tinggi mendekati 1/β. (Rujukan: Ogata, 2010, Bab 7; Åström &amp; Murray, 2021, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih β ≈ K_v,target/K_v,awal, tetapkan z_lag jauh lebih kecil daripada |s_d|, lalu p_lag = z_lag/β; hitung arg((s_d+z_lag)/(s_d+p_lag)) dan sesuaikan z_lag bila sudutnya terlalu besar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk β = 8 dan z_lag = 0,1 rad/s, p_lag = 0,0125 rad/s; nol serta kutub berada dekat asal. Latihan: tentukan p_lag ketika β = 6 dan z_lag = 0,12 rad/s.</p>
<h4>Batas Cakupan</h4><p>Aturan penempatan dekat asal bukan jaminan bahwa akar ekstra aman; efek fase, batas frekuensi, derau, dan dinamika aktuator tetap memerlukan analisis serta validasi terpisah.</p>
<h4>Keterkaitan</h4><p>Parameter lag yang diperoleh digunakan dalam contoh perancangan serentak pada subbab D, kemudian seluruh akar yang dihasilkan diperiksa menurut prosedur subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah meletakkan lag terlalu dekat dengan kutub dominan, memakai β tanpa memperbarui penguatan total, atau mengabaikan akar ekstra yang muncul akibat orde kompensator.</p>
</details>
<details>
<summary><h3>D. Contoh terhitung perbaikan settling time dan galat ramp serentak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun contoh spesifikasi yang mengkuantifikasi sasaran perbaikan transien dan galat ramp sekaligus, tanpa mengklaim pemenuhan sebelum verifikasi akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan cara menerjemahkan kondisi awal dan sasaran desain menjadi kebutuhan kutub dominan serta peningkatan K_v, kemudian menguji apakah kedua sasaran dapat dicapai bersama oleh kompensator lag–lead.</p>
<h4>Poin bahasan</h4><p>Gunakan plant tipe satu G(s) = K/[s(s+2)] dengan K = 4 sebagai acuan; hitung galat ramp awal, tetapkan sasaran T_s dan galat baru, lalu turunkan kebutuhan K_v tanpa menyamakan sasaran dengan hasil akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk plant tersebut, K_v = K/2 = 2 dan galat ramp tunak e_ss = 1/K_v = 0,5; T_s adalah waktu tunak dengan kriteria 2%. (Rujukan: Dorf &amp; Bishop, 2022, Bab 10; Ogata, 2010, Bab 6–7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan T_s sasaran 2 s dan e_ss sasaran 0,1; pendekatan memberi ζωₙ = 2 rad/s, sedangkan K_v,target = 1/0,1 = 10, yakni lima kali nilai awal; desain lead dan lag, lalu hitung semua akar.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan sasaran menunjukkan T_s turun dari acuan desain 4 s menjadi 2 s, sementara galat ramp turun dari 0,5 menjadi 0,1; kedua perbaikan menuntut verifikasi bersama. Latihan: untuk e_ss sasaran 0,08, hitung K_v,target dan rasionya terhadap nilai awal 2.</p>
<h4>Batas Cakupan</h4><p>Perbandingan angka ini menetapkan sasaran, bukan bukti bahwa satu kompensator tertentu telah mencapainya; nilai lead dan lag final harus diperoleh dari root locus dan diuji terhadap model lengkap.</p>
<h4>Keterkaitan</h4><p>Kebutuhan K_v lima kali menjadi dasar pemilihan β awal, sedangkan pasangan kutub yang memenuhi sasaran T_s menjadi titik evaluasi sudut dan acuan pemeriksaan akar ekstra.</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan settling time hasil hanya dari letak kutub yang direncanakan, jangan memakai galat langkah sebagai galat ramp, dan jangan mengabaikan perubahan penguatan saat kompensator dipasang.</p>
</details>
<details>
<summary><h3>E. Verifikasi posisi semua kutub loop tertutup termasuk akar ekstra</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menutup desain dengan verifikasi semua kutub loop tertutup, termasuk akar tambahan dari jaringan kompensator dan kemungkinan dominasi yang berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan sistem hasil desain stabil, memenuhi sasaran transien dan galat, serta tidak memiliki akar ekstra yang memperlambat respons atau membuat pendekatan kutub dominan tidak sah.</p>
<h4>Poin bahasan</h4><p>Bentuk persamaan karakteristik lengkap, cari seluruh akarnya, kelompokkan pasangan kompleks dan akar real, bandingkan laju peluruhan, lalu validasi respons waktu serta konstanta galat dari fungsi loop tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Akar ekstra ialah kutub loop tertutup selain pasangan dominan yang direncanakan; kestabilan kontinu mensyaratkan seluruh kutub memiliki bagian real negatif. (Rujukan: Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5–6; Nise, 2019, Bab 9.)</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan 1+G(s)C(s)=0 setelah menyamakan penyebut; hitung semua akar numerik, periksa bagian real, jarak akar ekstra dari pasangan dominan, nilai T_s dan e_ss, lalu ulangi untuk variasi parameter relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika akar yang dihitung ialah −2 ± j3, −8, dan −0,15, akar −0,15 meluruh lebih lambat sehingga pasangan kompleks tidak dominan. Latihan: klasifikasikan akar −3 ± j4, −15, dan −0,4 berdasarkan laju peluruhan.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan akar linear tidak mencakup respons nonlinier, saturasi, derau, atau variasi tak termodelkan; untuk klaim kinerja perangkat keras diperlukan simulasi dan pengujian implementasi yang sesuai.</p>
<h4>Keterkaitan</h4><p>Verifikasi ini menguji semua hasil subbab A sampai D dan dapat mengharuskan iterasi ulang pemilihan lead, lag, atau penguatan bila akar ekstra menggagalkan sasaran.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memeriksa hanya pasangan yang direncanakan, mengabaikan pole-zero hampir saling meniadakan, atau menyimpulkan kestabilan dari grafik root locus tanpa menghitung akar akhir.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Desain Kompensator Lead Menggunakan Diagram Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rancangan kompensator lead berbasis diagram Bode, dari pemenuhan galat tunak hingga pemeriksaan kinerja akhir, tanpa membahas sintesis lag atau implementasi perangkat keras.</p>
<details>
<summary><h3>A. Penyesuaian gain awal K untuk memenuhi syarat konstanta galat tunak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menentukan gain awal dari spesifikasi galat tunak sebelum kompensator lead dirancang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan gain K agar konstanta galat tunak memenuhi spesifikasi, sekaligus mempertahankan model sistem yang menjadi dasar analisis frekuensi berikutnya.</p>
<h4>Poin bahasan</h4><p>Identifikasi tipe sistem, konstanta posisi, kecepatan, atau percepatan, hubungan konstanta dengan K, serta pengaruh perubahan gain terhadap kurva magnitudo dan frekuensi crossover.</p>
<h4>Definisi &amp; notasi</h4><p>K adalah gain awal; Kₚ, Kᵥ, dan Kₐ berturut-turut menyatakan konstanta galat posisi, kecepatan, dan percepatan. Untuk umpan balik satuan, rujukan dasar mencakup Ogata, Bab 7, dan Nise, Bab 11. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk umpan balik satuan, hitung konstanta galat dari lim s→0 bagi sG(s), s²G(s), atau s³G(s), sesuai tipe masukan. Sesuaikan K sampai galat tunak yang dihitung memenuhi batas spesifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada G(s) = K/[s(s + 2)], konstanta kecepatan Kᵥ = K/2; untuk galat ramp tunak tidak lebih dari 0,05, diperlukan K ≥ 40. Latihan: tentukan K minimum untuk G(s) = K/[s(s + 4)] dengan batas galat ramp 0,025.</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan sistem linear, umpan balik satuan, dan keadaan tunak stabil; efek saturasi aktuator, gangguan tak terukur, serta perubahan parameter tidak dihitung pada tahap ini.</p>
<h4>Keterkaitan</h4><p>Gain yang memenuhi spesifikasi menjadi titik awal pembentukan diagram Bode sistem terbuka. Perubahan K juga mengubah frekuensi crossover, sehingga margin fasa perlu diperiksa pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah salah mengenali tipe sistem, memakai konstanta galat yang tidak sesuai bentuk masukan, atau menganggap pemenuhan galat tunak otomatis menjamin kestabilan relatif.</p>
</details>
<details>
<summary><h3>B. Pembacaan phase margin awal dan penentuan sudut fasa tambahan φ_m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai margin fasa sistem setelah gain awal ditetapkan dan menentukan kebutuhan tambahan fasa untuk rancangan lead.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca margin fasa awal pada diagram Bode serta menghitung sudut fasa tambahan yang diperlukan agar sistem memenuhi sasaran kestabilan relatif.</p>
<h4>Poin bahasan</h4><p>Bahas frekuensi crossover gain, fasa sistem pada frekuensi tersebut, margin fasa, sasaran desain, dan cadangan praktis untuk ketidakpastian pemodelan serta efek kompensator.</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi crossover gain ωgc adalah frekuensi saat magnitudo loop terbuka bernilai satu atau 0 dB. Margin fasa PM diukur terhadap −180°; rujukan: Nise, Bab 11, dan Åström serta Murray, Bab 10. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Baca ωgc dari perpotongan kurva magnitudo dengan 0 dB, lalu PM = 180° + ∠L(jωgc). Tetapkan sasaran PM dan hitung φ_m = PM sasaran − PM awal + cadangan desain.</p>
<h4>Contoh &amp; latihan</h4><p>Jika PM awal 24°, sasaran 50°, dan cadangan 6°, maka φ_m = 32°. Latihan: hitung φ_m untuk PM awal 31°, sasaran 55°, dan cadangan 5°.</p>
<h4>Batas Cakupan</h4><p>Pembacaan menganggap diagram Bode berasal dari model loop terbuka yang konsisten dan memakai derajat untuk fasa. Penilaian ini tidak menggantikan pemeriksaan kestabilan internal sistem tertutup.</p>
<h4>Keterkaitan</h4><p>Sudut φ_m menjadi masukan bagi perhitungan α pada subbab C. Pemilihan cadangan yang memadai penting karena frekuensi crossover dapat bergeser setelah kompensator ditambahkan.</p>
<h4>Kesalahan umum</h4><p>Jangan membaca fasa pada frekuensi selain ωgc, mencampur margin fasa dengan sudut fasa absolut, atau mengabaikan cadangan yang diperlukan untuk perubahan crossover dan ketidakpastian model.</p>
</details>
<details>
<summary><h3>C. Perhitungan faktor α dan penentuan frekuensi crossover baru ω_m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah kebutuhan fasa menjadi parameter kompensator dan memperkirakan frekuensi crossover yang diinginkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan faktor α dari sudut fasa maksimum kompensator lead, lalu memilih frekuensi ω_m sebagai lokasi puncak tambahan fasa.</p>
<h4>Poin bahasan</h4><p>Bahas hubungan α dengan fasa maksimum, letak puncak fasa, penguatan magnitudo pada ω_m, dan pemilihan titik kerja pada kurva sistem sebelum kompensator.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C(s) = (1 + Ts)/(1 + αTs), kompensator lead memenuhi 0 kurang dari α kurang dari 1. ω_m adalah frekuensi fasa maksimum; rujukan: Ogata, Bab 7, dan Franklin dkk., Bab 5. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan α = [1 − sin(φ_m)]/[1 + sin(φ_m)]. Frekuensi puncak memenuhi ω_m = 1/(T√α); pilih ω_m pada wilayah yang memungkinkan magnitudo loop terkompensasi mendekati 0 dB.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk φ_m = 32°, α ≈ 0,307; rasio 1/α ≈ 3,26 dan penguatan puncak ≈ 10,25 dB. Latihan: hitung α dan rasio 1/α untuk φ_m = 28°.</p>
<h4>Batas Cakupan</h4><p>Rumus menganggap satu tahap lead ideal dan fasa tambahan telah ditetapkan. Rancangan bertingkat, keterbatasan aktuator, serta pembatasan lebar pita sensor memerlukan analisis terpisah.</p>
<h4>Keterkaitan</h4><p>Nilai α dan ω_m menentukan konstanta waktu T, yang digunakan untuk menempatkan sudut nol dan kutub pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai α sebagai bilangan lebih dari satu, menghitung sinus dengan satuan yang keliru, atau menempatkan puncak fasa pada frekuensi yang tidak mendukung crossover sasaran.</p>
</details>
<details>
<summary><h3>D. Penempatan frekuensi sudut nol z = 1/T dan kutub p = 1/(αT)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan α dan ω_m menjadi lokasi sudut nol serta kutub kompensator pada diagram Bode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan konstanta waktu dan frekuensi sudut kompensator, lalu memeriksa urutan nol dan kutub yang menghasilkan perilaku lead.</p>
<h4>Poin bahasan</h4><p>Bahas hubungan frekuensi puncak dengan kedua sudut, selisih magnitudo asimtotik, kenaikan fasa, dan pengaruh posisi pasangan sudut terhadap bentuk diagram Bode.</p>
<h4>Definisi &amp; notasi</h4><p>z = 1/T adalah frekuensi sudut nol dan p = 1/(αT) adalah frekuensi sudut kutub. Karena 0 kurang dari α kurang dari 1, p lebih besar daripada z; rujukan: Dorf dan Bishop, Bab 10. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan T = 1/(ω_m√α), kemudian hitung z = 1/T dan p = 1/(αT). Verifikasi bahwa √(zp) = ω_m dan bahwa kutub terletak di atas nol pada sumbu frekuensi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk α = 0,25 dan ω_m = 8 rad/s, T = 0,25 s, z = 4 rad/s, dan p = 16 rad/s. Latihan: tentukan T, z, dan p untuk α = 0,36 serta ω_m = 10 rad/s.</p>
<h4>Batas Cakupan</h4><p>Penempatan ini memakai frekuensi sudut dalam rad/s dan model kompensator orde satu. Dinamika parasitik komponen serta batas frekuensi sampling tidak termasuk perhitungan sudut ideal.</p>
<h4>Keterkaitan</h4><p>Pasangan z dan p membentuk C(s) yang ditambahkan pada sistem. Diagram Bode hasil gabungan menjadi dasar evaluasi margin dan bandwidth akhir pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar posisi nol dan kutub, memakai ω_m = 1/T, atau mengabaikan satuan. Kesalahan tersebut mengubah kompensator lead menjadi respons yang tidak sesuai rancangan.</p>
</details>
<details>
<summary><h3>E. Evaluasi margin penguatan, margin fasa, dan bandwidth akhir</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memvalidasi respons loop terbuka dan karakteristik sistem tertutup setelah kompensator lead diterapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan rancangan memenuhi margin kestabilan dan sasaran bandwidth, serta menilai konsekuensi peningkatan kecepatan respons terhadap penguatan derau.</p>
<h4>Poin bahasan</h4><p>Evaluasi mencakup frekuensi crossover baru, margin fasa, margin penguatan, bandwidth sistem tertutup, dan kemungkinan penguatan derau frekuensi tinggi akibat kompensator lead.</p>
<h4>Definisi &amp; notasi</h4><p>Margin penguatan menyatakan perubahan gain menuju batas kestabilan; bandwidth adalah frekuensi batas respons sistem tertutup sesuai kriteria yang ditetapkan. Rujukan: Franklin dkk., Bab 6, serta Åström dan Murray, Bab 12. (Rujukan: Ogata, 2010; Nise, 2019.)</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun L(s) = C(s)G(s), lalu baca seluruh crossover pada diagram Bode untuk memperoleh margin fasa dan penguatan. Periksa bandwidth dari respons tertutup T(s) = L(s)/[1 + L(s)].</p>
<h4>Contoh &amp; latihan</h4><p>Jika bandwidth sasaran 12 rad/s, ukur frekuensi respons tertutup pada −3 dB relatif terhadap nilai frekuensi rendah dan bandingkan dengan sasaran. Latihan: evaluasi margin serta bandwidth model tertutup yang diberikan pengajar setelah kompensator dipasang.</p>
<h4>Batas Cakupan</h4><p>Evaluasi berbasis model linear dan kriteria bandwidth −3 dB. Simulasi nonlinear, pengukuran eksperimental, batas derau sensor, serta variasi beban perlu dianalisis sebelum penerapan.</p>
<h4>Keterkaitan</h4><p>Hasil evaluasi menentukan apakah α, ω_m, atau gain awal perlu disetel ulang. Pemeriksaan ini menutup alur desain Bode dan menghubungkan analisis frekuensi dengan kinerja sistem tertutup.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bandwidth dari frekuensi crossover tanpa memeriksa respons tertutup, mengabaikan crossover tambahan, atau menilai margin tanpa mempertimbangkan penguatan derau dan batas fisik aktuator.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Desain Kompensator Lag Menggunakan Diagram Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rancangan kompensator lag berbasis diagram Bode untuk memenuhi sasaran galat tunak sambil menjaga margin fasa, bukan rancangan lead atau lag–lead.</p>
<details>
<summary><h3>A. Penetapan gain awal sesuai konstanta galat tunak K_p atau K_v</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan gain loop awal dari konstanta galat tunak yang sesuai dengan tipe sistem dan masukan uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gain awal yang memenuhi spesifikasi galat tunak sebelum bentuk kompensator lag disusun, dengan tetap memeriksa kestabilan loop tertutup dan kesesuaian model plant.</p>
<h4>Poin bahasan</h4><p>Bahas konstanta posisi K_p untuk masukan langkah dan konstanta kecepatan K_v untuk masukan ramp, tipe sistem, gain loop terbuka, serta keterbatasan penggunaan konstanta galat.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk umpan balik satuan, K_p = lim s→0 G(s) dan K_v = lim s→0 sG(s); galat langkah tunak adalah 1/(1+K_p). (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan batas galat, hitung konstanta yang diperlukan, lalu pilih gain K agar K_p atau K_v tercapai. Verifikasi bahwa tipe sistem dan limit frekuensi rendah menghasilkan konstanta berhingga yang dimaksud.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk plant 2/[s(s+4)] dan umpan balik satuan, K_v = K/2; galat ramp 0,1 memerlukan K_v = 10 dan K = 20. Latihan: tentukan K bagi galat ramp maksimum 0,05 pada plant 3/[s(s+2)].</p>
<h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan plant linear kontinu dan umpan balik satuan; pengaruh saturasi aktuator, gangguan tak termodelkan, serta perubahan parameter tidak dihitung dalam penetapan gain awal.</p>
<h4>Keterkaitan</h4><p>Gain awal menetapkan kinerja frekuensi rendah yang harus dipertahankan. Setelah itu, frekuensi crossover baru dipilih agar kompensator lag dapat memperbaiki margin fasa.</p>
<h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memakai K_p untuk menilai galat ramp, mengabaikan tipe sistem, atau menaikkan gain tanpa mengecek apakah gain crossover dan margin kestabilan masih dapat diterima.</p>
</details>
<details>
<summary><h3>B. Penentuan frekuensi crossover baru ω_gc dari kurva fasa plant</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memilih frekuensi crossover sasaran dari kurva fasa, dengan mempertimbangkan margin fasa yang diinginkan serta tambahan keterlambatan fasa kompensator lag.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih ω_gc baru pada kurva Bode plant sehingga sistem memiliki margin fasa memadai setelah efek lag dan toleransi desain diperhitungkan.</p>
<h4>Poin bahasan</h4><p>Bahas pembacaan fasa plant pada crossover, hubungan margin fasa dengan fasa loop, sasaran margin fasa, serta pemilihan frekuensi yang menjaga bandwidth sesuai kebutuhan kendali.</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi crossover gain ω_gc adalah frekuensi ketika magnitudo loop terbuka bernilai 0 dB; margin fasa PM = 180° + φ(ω_gc), dengan φ sebagai fasa loop. (Rujukan: Nise, 2019, Bab 11; Åström dan Murray, 2021, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan PM sasaran, kurangi cadangan fasa lag dari sasaran itu, lalu cari pada kurva fasa frekuensi dengan φ plant yang sesuai. Pastikan kurva magnitudo dapat disetel ke 0 dB di frekuensi tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sasaran PM 50° dan anggaran kehilangan fasa lag 8°, cari ω saat fasa plant mendekati −122°; frekuensi itu menjadi kandidat crossover baru. Latihan: pilih kandidat untuk PM 55° dengan cadangan kehilangan fasa 7° dari kurva fasa yang diberikan.</p>
<h4>Batas Cakupan</h4><p>Metode ini memakai kurva frekuensi plant linear dan mengasumsikan perubahan fase lag dapat diperkirakan; validasi akhir tetap memerlukan kurva lengkap loop terbuka dan pemeriksaan respons tertutup.</p>
<h4>Keterkaitan</h4><p>Frekuensi crossover baru menentukan tingkat atenuasi yang diperlukan pada langkah berikutnya serta menjadi acuan penempatan nol dan kutub lag.</p>
<h4>Kesalahan umum</h4><p>Jangan memilih ω_gc hanya dari kurva magnitudo atau mengabaikan fasa yang hilang akibat lag; kedua kekeliruan dapat menghasilkan margin fasa akhir di bawah spesifikasi.</p>
</details>
<details>
<summary><h3>C. Pemilihan atenuasi 20 log(β) untuk menurunkan magnitudo ke 0 dB</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menentukan β dari selisih magnitudo pada crossover sasaran agar kontribusi atenuasi lag membawa loop ke 0 dB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan selisih magnitudo plant pada ω_gc baru dengan rasio β, sehingga crossover loop bergeser ke frekuensi yang telah dipilih dari kurva fasa.</p>
<h4>Poin bahasan</h4><p>Bahas pembacaan magnitudo dalam desibel, makna atenuasi lag, hubungan β dengan rasio kutub terhadap nol, serta pengaruh pilihan β pada margin fasa dan kinerja frekuensi rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C_lag(s) = (1+sT)/(1+sβT), β lebih dari 1; di atas daerah transisi, magnitudo kompensator mendekati −20 log₁₀(β) dB. (Rujukan: Ogata, 2010, Bab 7; Dorf dan Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Baca magnitudo loop sebelum lag pada ω_gc. Jika nilainya M dB di atas 0 dB, pilih β = 10^(M/20), sehingga kontribusi lag mendekati −M dB dan magnitudo loop menjadi 0 dB.</p>
<h4>Contoh &amp; latihan</h4><p>Jika magnitudo loop pada ω_gc adalah 12 dB, β = 10^(12/20) ≈ 3,98 dan atenuasi lag ≈ −12 dB. Latihan: hitung β untuk selisih magnitudo 9 dB pada frekuensi crossover yang ditetapkan.</p>
<h4>Batas Cakupan</h4><p>Perkiraan atenuasi ini berlaku ketika ω_gc berada cukup jauh di atas frekuensi patah lag; dekat daerah transisi, magnitudo aktual harus dihitung dari fungsi alih kompleks.</p>
<h4>Keterkaitan</h4><p>Nilai β menentukan jarak relatif kutub dan nol lag. Dengan frekuensi crossover sasaran, nilai tersebut dipakai untuk menempatkan nol satu dekade di bawah crossover.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah membalik tanda atenuasi, memakai logaritma natural, atau membaca magnitudo pada frekuensi selain ω_gc yang telah dipilih.</p>
</details>
<details>
<summary><h3>D. Penempatan nol satu dekade di bawah frekuensi crossover baru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan frekuensi nol dan kutub lag berdasarkan ω_gc baru serta rasio β yang telah dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan lokasi nol dan kutub kompensator lag agar atenuasi yang diperlukan tercapai di sekitar crossover, sementara penguatan frekuensi rendah meningkat sesuai rasio desain.</p>
<h4>Poin bahasan</h4><p>Bahas hubungan konstanta waktu dengan frekuensi patah, penempatan nol satu dekade di bawah crossover, posisi kutub relatif terhadap nol, dan verifikasi magnitudo aktual pada ω_gc.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C_lag(s) = (1+sT)/(1+sβT), frekuensi nol ω_z = 1/T dan frekuensi kutub ω_p = 1/(βT), sehingga ω_p = ω_z/β. (Rujukan: Nise, 2019, Bab 11; Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan ω_z = ω_gc/10, lalu hitung T = 1/ω_z dan ω_p = ω_z/β. Evaluasi magnitudo dan fasa kompensator pada ω_gc; sesuaikan lokasi bila pendekatan jauh dari transisi tidak memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk ω_gc = 4 rad/s dan β = 5, diperoleh ω_z = 0,4 rad/s, T = 2,5 s, serta ω_p = 0,08 rad/s. Latihan: hitung T dan ω_p untuk ω_gc = 6 rad/s serta β = 4.</p>
<h4>Batas Cakupan</h4><p>Penempatan satu dekade merupakan kaidah desain awal, bukan jaminan universal; dinamika plant, kedekatan pole-zero, serta kebutuhan respons transien dapat menuntut lokasi berbeda.</p>
<h4>Keterkaitan</h4><p>Lokasi kutub dan nol merealisasikan atenuasi β yang dirancang dan menentukan kehilangan fasa aktual yang harus diperiksa pada langkah pemeriksaan margin keamanan.</p>
<h4>Kesalahan umum</h4><p>Jangan menempatkan kutub di atas nol untuk kompensator lag, mengabaikan faktor β, atau menganggap jarak satu dekade menghilangkan kebutuhan menghitung ulang magnitudo dan fasa.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan margin keamanan fasa 5 hingga 12 derajat pada lag</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa kehilangan fasa tambahan lag dan memastikan rancangan akhir tetap memenuhi margin fasa sasaran dengan cadangan keamanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan margin fasa setelah kompensasi tidak turun di bawah batas desain, dengan memperhitungkan kehilangan fasa lag dan ketidakpastian pembacaan atau pemodelan.</p>
<h4>Poin bahasan</h4><p>Bahas fasa aktual kompensator pada crossover, margin keamanan 5 hingga 12 derajat, evaluasi ulang crossover 0 dB, serta pemeriksaan kestabilan dan respons tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Kehilangan fasa lag adalah besar sudut negatif fasa C_lag pada ω_gc; margin keamanan 5 hingga 12 derajat merupakan cadangan desain, bukan nilai pengganti margin fasa minimum. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6; Åström dan Murray, 2021, Bab 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung φ_lag(ω_gc) = arctan(ω_gcT) − arctan(βω_gcT). Gunakan fasa total untuk memperoleh PM akhir, lalu pastikan sasaran PM ditambah cadangan 5 hingga 12 derajat telah dipenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika margin sasaran 45° dan cadangan 8°, desain perlu menunjukkan margin sekitar 53° sebelum kehilangan tak terduga; hitung ulang setelah kurva loop dikompensasi. Latihan: nilai kecukupan rancangan dengan PM akhir 51° terhadap sasaran 42° dan cadangan 7°.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak menggantikan analisis kestabilan robust, simulasi ketidakpastian, atau pengujian perangkat keras; margin yang memadai pada model nominal belum menjamin kinerja semua kondisi.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan menutup prosedur desain Bode: bila margin kurang, revisi ω_gc, β, atau lokasi patah, kemudian verifikasi ulang target galat tunak dan crossover.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan cadangan 5 hingga 12 derajat dengan margin fasa keseluruhan, memakai fasa perkiraan tanpa verifikasi, atau tidak menghitung ulang frekuensi crossover aktual.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Desain Kompensator Lag–Lead Menggunakan Diagram Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas urutan desain lag–lead melalui diagram Bode untuk meningkatkan galat keadaan tunak dan margin fasa, tanpa menggantikan verifikasi stabilitas sistem tertutup.</p>
<details>
<summary><h3>A. Pemilihan frekuensi crossover sasaran yang lebih tinggi dari lag murni</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan crossover sasaran sebagai kompromi antara kecepatan respons, margin stabilitas, dan keterbatasan aktuator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan frekuensi crossover sasaran ω_gc baru yang lebih tinggi daripada crossover hasil desain lag murni, sambil menjaga sasaran margin fasa dan batas bandwidth yang sesuai.</p>
<h4>Poin bahasan</h4><p>Bahas hubungan crossover dengan bandwidth, waktu respons, dan sensitivitas terhadap derau; nilai sasaran ditetapkan dari spesifikasi, bukan dipilih hanya untuk mempercepat respons.</p>
<h4>Definisi &amp; notasi</h4><p>ω_gc adalah frekuensi saat magnitudo fungsi loop terbuka mencapai 0 dB; PM adalah margin fasa pada ω_gc. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Plot L₀(s)=K G(s), lalu tentukan ω_gc sasaran berdasarkan bandwidth yang diinginkan. Periksa bahwa fase plant dan batas aktuator masih memungkinkan PM sasaran setelah kompensasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sistem servo dengan crossover lag murni 1,2 rad/s, tetapkan sasaran awal 2,0 rad/s hanya jika respons aktuator dan derau pengukuran mendukungnya. Latihan: pilih rentang ω_gc sasaran untuk servo yang dibatasi bandwidth sensor 8 rad/s.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan koefisien kompensator maupun menjamin kinerja transien; pemilihan akhir memerlukan analisis magnitudo, fase, aktuator, dan respons tertutup.</p>
<h4>Keterkaitan</h4><p>ω_gc sasaran menjadi acuan penempatan pole dan zero lag pada subbab B, serta titik kerja untuk penambahan fase lead pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaikkan crossover tanpa memeriksa fase plant, derau sensor, saturasi aktuator, atau puncak sensitivitas yang dapat memperburuk kinerja sistem.</p>
</details>
<details>
<summary><h3>B. Perancangan tahap lag untuk menjaga fasa dasar dan menaikkan K_v</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merancang lag agar penguatan frekuensi rendah meningkat, sedangkan perubahan fase di sekitar crossover sasaran tetap kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaikkan konstanta kecepatan K_v dan mengurangi galat keadaan tunak ramp, dengan menempatkan pole serta zero lag cukup rendah agar fase dasar di sekitar ω_gc sasaran relatif terjaga.</p>
<h4>Poin bahasan</h4><p>Bahas faktor β, perubahan penguatan frekuensi rendah, penurunan fase lag, dan penempatan pasangan pole-zero. Pertimbangkan kompensasi magnitudo yang diperlukan pada frekuensi crossover sasaran.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C_lag(s)=(s+z_l)/(s+p_l), β=z_l/p_l lebih dari satu; penguatan frekuensi rendah adalah β dan penguatan frekuensi tinggi mendekati satu. K_v=lim s→0 sL(s). (Rujukan: Ogata, 2010, Bab 7; Franklin dkk., 2019, Bab 5–6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sistem tipe satu, pilih β dari rasio K_v sasaran terhadap K_v awal. Tetapkan z_l jauh di bawah ω_gc sasaran, lalu p_l=z_l/β; evaluasi kembali magnitudo dan fase loop pada crossover.</p>
<h4>Contoh &amp; latihan</h4><p>Jika K_v awal 2 s⁻¹ dan sasaran 8 s⁻¹, pilih β=4; penempatan pole-zero tetap harus diuji terhadap fase di crossover. Latihan: rancang β untuk menaikkan K_v dari 1,5 s⁻¹ menjadi 6 s⁻¹.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini mengasumsikan sistem tipe satu dan parameter plant diketahui; sistem dengan tipe berbeda memerlukan definisi galat keadaan tunak serta konstanta galat yang sesuai.</p>
<h4>Keterkaitan</h4><p>Keluaran tahap ini ialah kompensator lag dan diagram Bode sementara; pergeseran magnitudo yang tersisa menentukan kebutuhan penguatan lead pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menempatkan pole lag terlalu dekat dengan crossover, sehingga penurunan fase menjadi besar, atau menganggap kenaikan K_v otomatis menjamin margin stabilitas memadai.</p>
</details>
<details>
<summary><h3>C. Perancangan tahap lead untuk menambahkan margin fasa di ω_gc baru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menempatkan puncak fase lead dekat crossover baru untuk menambah margin fasa yang hilang akibat dinamika plant dan tahap lag.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan parameter lead yang memberikan tambahan fase pada ω_gc baru sekaligus memenuhi kondisi magnitudo 0 dB, tanpa mengabaikan kenaikan penguatan frekuensi tinggi.</p>
<h4>Poin bahasan</h4><p>Uraikan hubungan α dengan tambahan fase, penguatan puncak, serta lokasi pole dan zero. Bahas kebutuhan menghitung kembali magnitudo setelah fase tambahan ditetapkan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk C_lead(s)=(1+sT)/(1+sαT), dengan 0 kurang dari α kurang dari 1, φ_max=sin⁻¹((1−α)/(1+α)); frekuensi puncak fase ω_m=1/(T√α). (Rujukan: Nise, 2019, Bab 11; Dorf dan Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan fase tambahan dari PM sasaran dikurangi PM terukur dan cadangan desain. Hitung α, tetapkan ω_m=ω_gc baru, lalu cari T; sesuaikan penguatan agar magnitudo loop bernilai 0 dB pada crossover.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk tambahan fase 35°, α≈0,271; penguatan lead frekuensi tinggi 1/α≈3,69 atau 11,3 dB. Latihan: hitung α dan ω_m bila kebutuhan fase tambahan 25° dan crossover sasaran 3 rad/s.</p>
<h4>Batas Cakupan</h4><p>Rumus fase maksimum berlaku untuk bentuk lead ideal tersebut; batas penguatan aktuator, derau frekuensi tinggi, serta orde model tetap perlu diperiksa pada desain lengkap.</p>
<h4>Keterkaitan</h4><p>Parameter lead yang diperoleh digabung dengan lag pada subbab D; apabila lag menggeser puncak fase efektif, lakukan penyesuaian iteratif pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan fase maksimum dengan fase aktual di crossover, atau mengabaikan bahwa penguatan lead mengubah lokasi perpotongan magnitudo 0 dB.</p>
</details>
<details>
<summary><h3>D. Penggabungan kedua kurva Bode dan verifikasi margin stabilitas total</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa kompensator gabungan sebagai satu fungsi loop terbuka, bukan sekadar menjumlahkan sasaran desain tiap tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan kompensator lag–lead memenuhi frekuensi crossover, margin fasa, dan margin penguatan sasaran setelah seluruh dinamika controller serta plant digabungkan.</p>
<h4>Poin bahasan</h4><p>Bahas penjumlahan magnitudo dalam dB, penjumlahan fase, seluruh perpotongan 0 dB, margin stabilitas, serta pemeriksaan respons sistem tertutup dan keterbatasan aktuator.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi loop terbuka gabungan ialah L(s)=K C_lag(s) C_lead(s) G(s); PM dihitung pada perpotongan 0 dB, sedangkan margin penguatan ditentukan pada frekuensi fase −180°. (Rujukan: Åström dan Murray, 2021, Bab 10 dan 12; Franklin dkk., 2019, Bab 5–6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kurva magnitudo dan fase L(jω), cari semua perpotongan 0 dB, lalu hitung PM dan margin penguatan. Verifikasi pole tertutup, respons langkah, sensitivitas, serta batas kendali.</p>
<h4>Contoh &amp; latihan</h4><p>Jika plot gabungan menunjukkan dua perpotongan 0 dB, evaluasi kestabilan berdasarkan seluruh perpotongan yang relevan, bukan hanya crossover yang direncanakan. Latihan: audit margin sistem dengan PM sasaran 50° dan dua perpotongan 0 dB.</p>
<h4>Batas Cakupan</h4><p>Margin Bode adalah ukuran kestabilan relatif untuk model linear; pemeriksaan ini tidak menggantikan uji nonlinear, variasi parameter, atau validasi perangkat keras.</p>
<h4>Keterkaitan</h4><p>Hasil verifikasi menentukan apakah desain diterima atau perlu diulang; ketidakcocokan fase maupun crossover menjadi masukan langsung untuk iterasi subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memeriksa margin tiap kompensator secara terpisah, mengabaikan perpotongan tambahan, atau menyimpulkan kestabilan tertutup hanya dari nilai PM tunggal.</p>
</details>
<details>
<summary><h3>E. Penyesuaian iteratif apabila puncak fasa lead tergeser oleh lag</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun iterasi praktis ketika interaksi tahap lag dan lead menyebabkan puncak fase atau crossover aktual berbeda dari nilai rancangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memulihkan fase dan crossover sasaran dengan memperbarui penempatan pole-zero, parameter lead, atau penguatan, lalu menguji kembali seluruh spesifikasi loop gabungan.</p>
<h4>Poin bahasan</h4><p>Bahas selisih antara ω_m rancangan dan crossover aktual, perubahan fase lag pada frekuensi kerja, koreksi T dan α, serta pengulangan plot dan verifikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Puncak fase lead terjadi di ω_m=1/(T√α); fase total pada frekuensi tertentu merupakan jumlah fase plant, lag, lead, dan tanda penguatan positif. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur fase dan magnitudo pada crossover aktual; hitung ulang fase tambahan yang dibutuhkan, α, dan T. Koreksi penguatan untuk crossover, lalu ulangi verifikasi PM, margin penguatan, serta respons tertutup.</p>
<h4>Contoh &amp; latihan</h4><p>Jika puncak fase lead terletak pada 2,4 rad/s sedangkan crossover aktual 3 rad/s, perbarui T agar ω_m mendekati crossover, kemudian evaluasi ulang magnitudo. Latihan: susun dua iterasi koreksi untuk selisih crossover 0,6 rad/s.</p>
<h4>Batas Cakupan</h4><p>Iterasi Bode merupakan prosedur desain berbasis model; perubahan besar parameter atau respons nonlinear menuntut pemodelan ulang dan analisis tambahan sebelum penerapan.</p>
<h4>Keterkaitan</h4><p>Iterasi menghubungkan pemilihan crossover, desain lag, desain lead, dan verifikasi total; hasil akhir harus memenuhi spesifikasi serentak, bukan satu sasaran secara terpisah.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menggeser puncak fase tanpa menghitung ulang crossover, mengubah penguatan tanpa memeriksa K_v, atau menerima satu iterasi tanpa validasi margin total.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Hubungan Phase Margin, Damping Ratio, dan Bandwidth</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan phase margin, rasio redaman, dan bandwidth sebagai ukuran respons desain kendali, dengan batas pembahasan pada pendekatan sistem orde dua dan efek praktis kompensasi serta ketidakpastian plant.</p>
<details>
<summary><h3>A. Aproksimasi linear PM ≈ 100ζ dan rumus eksak sistem orde dua</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan pendekatan empiris phase margin terhadap rasio redaman dari rumus eksak untuk model orde dua tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan antara phase margin dan rasio redaman, serta mengenali asumsi yang diperlukan sebelum memakai pendekatan linear dalam perancangan atau evaluasi sistem kendali.</p>
<h4>Poin bahasan</h4><p>Bahas definisi ζ, pengukuran PM pada frekuensi gain crossover, pendekatan PM dalam derajat, dan rumus eksak untuk plant orde dua tanpa nol dengan umpan balik satuan.</p>
<h4>Definisi &amp; notasi</h4><p>ζ adalah rasio redaman; PM adalah tambahan fase hingga −180° pada ω_gc. Untuk L(s)=ω_n²/[s(s+2ζω_n)], hubungan eksaknya diturunkan dari kondisi |L(jω_gc)|=1. (Rujukan: Ogata, 2010, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk model tersebut, PM=arctan[2ζ/√(√(1+4ζ⁴)−2ζ²)]. Pendekatan PM≈100ζ derajat hanya perkiraan pada rentang redaman praktis; hitung nilai eksak jika akurasi desain diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk ζ=0,5, rumus eksak memberi PM sekitar 51,8°, sedangkan pendekatan linear memberi 50°. Latihan: hitung kedua nilai untuk ζ=0,4 dan bandingkan selisihnya dalam derajat.</p>
<h4>Batas Cakupan</h4><p>Rumus eksak berlaku pada model orde dua yang dinyatakan, bukan untuk sembarang plant dengan dinamika tambahan, waktu tunda, pole tak dominan, atau nol yang memengaruhi respons frekuensi.</p>
<h4>Keterkaitan</h4><p>Nilai PM memberi petunjuk tentang redaman dan overshoot, sedangkan bandwidth membantu memperkirakan kecepatan respons; keterkaitan itu perlu ditafsirkan bersama struktur sistem dan lokasi pole tertutup.</p>
<h4>Kesalahan umum</h4><p>Menganggap PM≈100ζ sebagai identitas universal, mencampur derajat dengan radian, atau memakai rumus eksak tanpa memastikan bentuk plant dan konfigurasi umpan balik sesuai asumsi.</p>
</details>
<details>
<summary><h3>B. Kaitan bandwidth loop tertutup ω_BW dengan rise time dan kecepatan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas cara bandwidth loop tertutup mengindikasikan kecepatan respons tanpa menjadikannya pengganti analisis transien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan ω_BW untuk memperkirakan skala waktu respons dan menilai kompromi kecepatan, overshoot, serta sensitivitas noise pada sistem loop tertutup.</p>
<h4>Poin bahasan</h4><p>Definisikan bandwidth dari respons frekuensi tertutup, jelaskan perkiraan rise time, dan identifikasi faktor yang membuat hubungan bandwidth dengan respons waktu berbeda antarsistem.</p>
<h4>Definisi &amp; notasi</h4><p>ω_BW adalah frekuensi ketika magnitudo fungsi alih tertutup turun 3 dB dari nilai frekuensi rendah, untuk sistem yang memiliki respons low-pass. Rise time diukur pada respons langkah dengan batas persentase yang ditetapkan. (Rujukan: Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sistem dominan orde dua dengan redaman yang tidak ekstrem, tr≈1,8/ω_BW dapat menjadi perkiraan awal. Tentukan bandwidth dari respons tertutup, lalu verifikasi rise time dengan simulasi atau pengukuran.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ω_BW=8 rad/s, perkiraan awal rise time ialah 0,225 s. Latihan: untuk ω_BW=12 rad/s, hitung perkiraan rise time dan jelaskan satu alasan hasil aktual dapat berbeda.</p>
<h4>Batas Cakupan</h4><p>Perkiraan tersebut bukan rumus universal; sistem dengan pole tak dominan, nol, saturasi aktuator, atau waktu tunda dapat memiliki rise time yang tidak sebanding secara sederhana dengan bandwidth.</p>
<h4>Keterkaitan</h4><p>Bandwidth yang lebih besar biasanya mempercepat respons, tetapi dapat meningkatkan transmisi noise dan menuntut aktuator lebih kuat; kaitkan pemilihan bandwidth dengan batas sensor, aktuator, dan margin stabilitas.</p>
<h4>Kesalahan umum</h4><p>Menyamakan frekuensi gain crossover dengan bandwidth tertutup tanpa pemeriksaan, atau menganggap bandwidth besar selalu menghasilkan sistem lebih baik tanpa mengevaluasi noise dan batas fisik.</p>
</details>
<details>
<summary><h3>C. Pengaruh nol ekstra kompensator lead terhadap puncak resonansi M_r</h3></summary>
<p><strong>Catatan:</strong> Subbab ini meninjau bagaimana nol kompensator lead dapat mengubah puncak resonansi melalui perubahan dinamika loop dan pole tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai dampak nol tambahan pada respons resonansi, serta membedakan kontribusi kompensator dari pengaruh lokasi pole tertutup terhadap puncak respons sistem.</p>
<h4>Poin bahasan</h4><p>Uraikan bentuk kompensator lead, penempatan nol dan pole, perubahan fase serta gain, dan pengukuran M_r pada fungsi alih tertutup terhadap frekuensi.</p>
<h4>Definisi &amp; notasi</h4><p>Kompensator lead dapat ditulis C(s)=K(1+Ts)/(1+αTs), dengan α bernilai di antara 0 dan 1; M_r adalah nilai puncak magnitudo respons tertutup. Nol ekstra mengubah bentuk respons dan bukan secara terpisah menentukan M_r. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T(s)=C(s)G(s)/[1+C(s)G(s)], lalu cari maksimum |T(jω)| untuk memperoleh M_r. Bandingkan model sebelum dan sesudah kompensasi dengan gain serta kondisi pengukuran yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk suatu desain lead, evaluasi kurva |T(jω)| sebelum dan sesudah penambahan kompensator, lalu catat perubahan frekuensi dan tinggi puncak. Latihan: tentukan M_r numerik dari data respons tertutup yang diberikan pengajar.</p>
<h4>Batas Cakupan</h4><p>Penambahan nol tidak menjamin M_r naik atau turun dengan arah tetap; hasil bergantung pada plant, letak pole kompensator, gain, serta interaksi pole dan nol tertutup.</p>
<h4>Keterkaitan</h4><p>Perubahan M_r berkaitan dengan redaman dan overshoot, sedangkan peningkatan bandwidth dapat memengaruhi puncak resonansi; evaluasi ketiganya pada model loop tertutup yang sama.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan nol kompensator secara langsung dengan nilai M_r tanpa menghitung fungsi alih tertutup, atau menyimpulkan overshoot hanya dari bentuk kompensator tanpa memeriksa pole tertutup.</p>
</details>
<details>
<summary><h3>D. Sensitivitas margin fasa terhadap pergeseran parameter plant nyata</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan perubahan margin fasa ketika parameter plant menyimpang dari model nominal akibat variasi operasi atau ketidakpastian fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur dampak perubahan parameter plant pada frekuensi gain crossover dan margin fasa, lalu menggunakan hasilnya untuk menilai ketahanan desain terhadap variasi yang masuk akal.</p>
<h4>Poin bahasan</h4><p>Bahas variasi massa, redaman, kekakuan, gesekan, dan konstanta aktuator; jelaskan bahwa perubahan parameter dapat menggeser magnitudo maupun fase loop terbuka.</p>
<h4>Definisi &amp; notasi</h4><p>PM nominal dihitung pada model acuan, sedangkan PM terburuk adalah nilai minimum pada himpunan variasi parameter yang diuji. Sensitivitas dapat dinilai melalui perubahan PM terhadap perubahan parameter. (Rujukan: Dorf dan Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Variasikan parameter p dalam rentang p_min hingga p_maks, hitung ulang ω_gc dan PM untuk tiap kasus, lalu laporkan nilai minimum. Gunakan penyapuan parameter atau analisis ketidakpastian yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Model aktuator mengalami kenaikan konstanta waktu sebesar 15 persen dari nilai nominal; hitung ulang PM dan ω_gc pada model tersebut. Latihan: bandingkan hasil nominal dengan hasil saat konstanta waktu turun 10 persen.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan beberapa variasi parameter bukan bukti kestabilan untuk semua ketidakpastian; model yang diuji harus mencakup rentang operasi, dinamika aktuator, dan efek plant yang relevan.</p>
<h4>Keterkaitan</h4><p>Margin fasa terburuk membantu memilih target PM dan kompensasi, sementara analisis bandwidth memastikan kecepatan yang diminta tetap tercapai di tengah perubahan karakteristik plant nyata.</p>
<h4>Kesalahan umum</h4><p>Menghitung PM hanya pada model nominal, mengubah satu parameter sambil mengabaikan variasi lain, atau menyebut desain robust tanpa menyatakan rentang ketidakpastian dan metode evaluasinya.</p>
</details>
<details>
<summary><h3>E. Pemilihan target phase margin praktis antara 45 hingga 60 derajat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi dasar pemilihan target PM praktis dengan mempertimbangkan respons, ketidakpastian, noise, dan kemampuan perangkat keras.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih target PM awal dalam rentang 45° hingga 60° berdasarkan prioritas respons dan ketahanan, kemudian memvalidasinya terhadap spesifikasi sistem secara menyeluruh.</p>
<h4>Poin bahasan</h4><p>Bandingkan implikasi target PM rendah dan tinggi, pertimbangkan ketidakpastian model, noise pengukuran, batas aktuator, dan kebutuhan waktu respons pada aplikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Target PM adalah nilai desain yang ingin dicapai pada ω_gc, bukan jaminan tunggal kestabilan atau mutu transien. Nilainya perlu disandingkan dengan gain margin, bandwidth, dan batas operasi. (Rujukan: Åström dan Murray, 2021, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan spesifikasi, pilih target awal 45° hingga 60°, bentuk kompensator, lalu evaluasi PM aktual, bandwidth, overshoot, noise, dan variasi parameter. Iterasikan desain hingga semua batas terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk servo dengan ketidakpastian parameter sedang dan batas noise ketat, bandingkan rancangan bertarget 50° dan 58° melalui simulasi. Latihan: tentukan rancangan yang lebih sesuai berdasarkan bandwidth serta PM terburuk hasil simulasi.</p>
<h4>Batas Cakupan</h4><p>Rentang 45° hingga 60° merupakan pedoman praktis, bukan kewajiban universal; sistem dengan tunda besar, dinamika nonminimum-phase, atau persyaratan keselamatan khusus memerlukan analisis tersendiri.</p>
<h4>Keterkaitan</h4><p>Pemilihan target menghubungkan PM dengan damping ratio, bandwidth, puncak resonansi, dan sensitivitas plant; keputusan akhir harus memenuhi respons transien serta batas perangkat nyata.</p>
<h4>Kesalahan umum</h4><p>Memilih target PM hanya berdasarkan kebiasaan, mengabaikan bandwidth dan noise, atau menganggap nilai PM nominal yang sesuai otomatis tetap memadai setelah parameter plant berubah.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Penguatan Derau Frekuensi Tinggi dan Trade-Off Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jalur derau, batas aktuator, dan pilihan desain kompensator lead, lag, serta lag–lead tanpa menggantikan analisis kestabilan sistem secara menyeluruh.</p>
<details>
<summary><h3>A. Mekanisme amplifikasi derau sensor sebesar 1/α oleh kompensator lead</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penguatan asimtotik frekuensi tinggi kompensator lead dan konsekuensinya bagi sinyal sensor serta kendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan mengapa kompensator lead dapat memperbesar komponen derau sensor berfrekuensi tinggi dan bagaimana parameter α menentukan batas penguatan tersebut.</p>
<h4>Poin bahasan</h4><p>Bahas bentuk kompensator, letak pole dan zero, penguatan frekuensi rendah dan tinggi, serta hubungan penguatan dengan kebutuhan fase dan sensitivitas terhadap derau.</p>
<h4>Definisi &amp; notasi</h4><p>Kompensator lead ditulis C(s) = (1 + Ts)/(1 + αTs), dengan 0 kurang dari α kurang dari 1 dan T positif; penguatan asimtotik saat frekuensi menuju tinggi adalah 1/α. (Rujukan: Ogata, 2010, Bab 7; Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan α dari kebutuhan desain, hitung 1/α, lalu ubah penguatan menjadi desibel dengan 20 log₁₀(1/α); untuk α = 0,1716, hasilnya 5,83 atau 15,3 dB.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kebutuhan fase maksimum 45,0°, α sekitar 0,1716 menghasilkan penguatan frekuensi tinggi 5,83 kali atau 15,3 dB. Latihan: hitung penguatan linear dan desibel jika α = 0,25.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini mengasumsikan model lead ideal dan tidak mencakup derau kuantisasi, dinamika sensor, penundaan komputasi, maupun pembatasan frekuensi akibat perangkat keras nyata.</p>
<h4>Keterkaitan</h4><p>Penguatan dari lead menjadi masukan bagi evaluasi atenuasi lag, kebutuhan filter low-pass, dan besarnya sinyal kendali ketika derau ukur masuk ke lingkar umpan balik.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan penguatan asimtotik 1/α dengan penguatan pada semua frekuensi; di sekitar frekuensi patah, besar penguatan bergantung pada frekuensi dan bentuk aktual kompensator.</p>
</details>
<details>
<summary><h3>B. Dampak atenuasi lag terhadap penekanan derau di frekuensi tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengaruh pole lag terhadap penguatan frekuensi tinggi dan konsekuensi penempatannya terhadap respons sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Uraikan bagaimana kompensator lag dapat menurunkan penguatan pada rentang frekuensi tinggi serta mengapa manfaat itu harus dinilai bersama dampak fase.</p>
<h4>Poin bahasan</h4><p>Jelaskan rasio pole-zero, faktor atenuasi β, penempatan frekuensi patah, dan trade-off antara pengurangan derau, bandwidth, serta margin fase.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk lag yang digunakan ialah C(s) = (1 + sT)/(1 + sβT), dengan β lebih dari 1; pada frekuensi jauh di atas kedua patahan, penguatan relatifnya mendekati 1/β. (Rujukan: Nise, 2019, Bab 11; Ogata, 2010, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung atenuasi frekuensi tinggi sebagai 20 log₁₀(1/β); untuk β = 10, rasio amplitudo 0,1 setara dengan −20,0 dB, setelah frekuensi melampaui kedua patahan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan β = 10, komponen jauh di atas kedua frekuensi patah turun menjadi sepersepuluh amplitudo sebelum kompensator. Latihan: tentukan atenuasi desibel untuk β = 4 dan nyatakan asumsi frekuensinya.</p>
<h4>Batas Cakupan</h4><p>Nilai asimtotik tidak menjamin penekanan yang sama di sekitar patahan; respons sensor, aktuator, noise shaping, dan dinamika plant dapat mengubah hasil terukur.</p>
<h4>Keterkaitan</h4><p>Lag dapat mengimbangi penguatan lead pada rentang tertentu, tetapi penempatan pole terlalu dekat dengan frekuensi silang berisiko menambah keterlambatan fase dan memperlambat respons.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap lag selalu menghilangkan derau atau menurunkan derau sebelum sensor; kompensator hanya mengubah jalur sinyal dalam batas model dan konfigurasi sistem.</p>
</details>
<details>
<summary><h3>C. Saturasi aktuator akibat lonjakan sinyal kendali dari komponen lead</h3></summary>
<p><strong>Catatan:</strong> Fokus pada hubungan antara penguatan frekuensi tinggi, lonjakan perintah kendali, dan batas fisik aktuator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kenali bagaimana komponen lead dapat mendorong sinyal kendali melewati batas aktuator, sehingga respons aktual menyimpang dari prediksi model linear.</p>
<h4>Poin bahasan</h4><p>Bahas puncak sinyal kendali, lonjakan derau, batas amplitudo dan laju aktuator, clipping, windup pada pengendali berintegrator, serta pemantauan margin kendali.</p>
<h4>Definisi &amp; notasi</h4><p>Saturasi terjadi ketika perintah u(t) melampaui rentang aktuator, misalnya −Uₘₐₓ sampai Uₘₐₓ; besar C(jω) sendiri tidak menentukan puncak u tanpa spektrum masukan dan dinamika lingkar. (Rujukan: Dorf &amp; Bishop, 2022, Bab 10; Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pengujian, hitung U(jω) dari model jalur derau ke kendali, lalu bandingkan nilai puncak waktu u(t) dan laju perubahannya dengan batas spesifikasi aktuator.</p>
<h4>Contoh &amp; latihan</h4><p>Jika aktuator dibatasi ±8 V dan simulasi menghasilkan puncak kendali 9,2 V, sistem memasuki saturasi selama puncak tersebut. Latihan: usulkan dua ukuran desain untuk mengurangi puncak tanpa mengabaikan margin fase.</p>
<h4>Batas Cakupan</h4><p>Contoh tidak memodelkan friksi, dead zone, histeresis, atau dinamika motor; evaluasi perangkat nyata memerlukan data aktuator, profil beban, dan pengujian aman.</p>
<h4>Keterkaitan</h4><p>Analisis ini menghubungkan penguatan lead pada Subbab A dengan filter low-pass dan evaluasi jalur derau ukur melalui fungsi sensitivitas komplementer.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan aktuator aman hanya karena keluaran sistem tampak halus; sinyal kendali dapat memiliki puncak singkat atau laju perubahan tinggi yang tidak terlihat pada keluaran.</p>
</details>
<details>
<summary><h3>D. Batas praktis penguatan frekuensi tinggi dan opsi filter low-pass</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penetapan batas penguatan yang dapat direalisasikan dan penggunaan filter low-pass dengan pertimbangan fase serta bandwidth.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tetapkan cara menilai batas penguatan frekuensi tinggi dan memilih filter low-pass tanpa merusak stabilitas, kinerja transien, atau kemampuan aktuator.</p>
<h4>Poin bahasan</h4><p>Ulas keterbatasan derau sensor, resolusi konverter, bandwidth aktuator, frekuensi sampling, pole filter, penambahan fase tertinggal, dan verifikasi robustnes.</p>
<h4>Definisi &amp; notasi</h4><p>Filter low-pass orde satu F(s) = ωf/(s + ωf) memiliki penguatan DC satu dan frekuensi patah ωf; di atas patahan, magnitudo turun dengan kemiringan asimtotik −20 dB per dekade. (Rujukan: Åström &amp; Murray, 2021, Bab 10 dan 12; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih ωf berdasarkan spektrum derau dan bandwidth kendali, lalu hitung F(jω) serta fase tambahannya pada frekuensi silang; validasi margin fase, waktu naik, dan puncak kendali.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk filter dengan ωf = 20 rad/s, pada ω = 200 rad/s rasio magnitudo adalah 1/√101, sekitar 0,0995 atau −20,0 dB. Latihan: hitung rasio magnitudo pada ω = 20 rad/s.</p>
<h4>Batas Cakupan</h4><p>Filter orde satu tidak mewakili seluruh implementasi digital; penundaan sampling, kuantisasi, aliasing, dan filter anti-alias harus diperiksa pada perangkat yang digunakan.</p>
<h4>Keterkaitan</h4><p>Filter dapat mengurangi derau sebelum masuk ke jalur kendali, tetapi perubahan fase dan bandwidth harus dievaluasi bersama kompensator lead, lag, serta fungsi T(s).</p>
<h4>Kesalahan umum</h4><p>Jangan menempatkan frekuensi patah filter hanya berdasarkan derau; pole terlalu rendah dapat mengurangi margin fase dan memperlambat respons terhadap perintah maupun gangguan.</p>
</details>
<details>
<summary><h3>E. Evaluasi fungsi sensitivitas komplementer T(s) terhadap derau ukur</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemetaan derau ukur ke keluaran melalui T(s), dengan membedakan jalur keluaran dari jalur sinyal kendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Gunakan fungsi sensitivitas komplementer untuk menilai frekuensi ketika derau pengukuran diteruskan ke keluaran dan membandingkan hasil desain kompensator.</p>
<h4>Poin bahasan</h4><p>Bahas definisi loop terbuka L(s), fungsi T(s), tanda jalur derau pada umpan balik negatif, respons magnitudo, dan perbedaan keluaran dengan usaha kendali.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk umpan balik satuan, L(s) = C(s)G(s) dan T(s) = L(s)/(1 + L(s)); jika derau n ditambahkan pada pengukuran, kontribusinya pada keluaran adalah −T(s)n. (Rujukan: Åström &amp; Murray, 2021, Bab 10 dan 12; Dorf &amp; Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi |T(jω)| pada pita derau, plot magnitudo terhadap frekuensi, lalu hitung keluaran derau dari spektrum masukan; untuk usaha kendali, analisis jalur −C(s)/(1 + L(s)) secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Jika |T(jω)| = 0,2 pada suatu frekuensi dan amplitudo derau ukur 0,05 satuan, amplitudo kontribusi keluaran adalah 0,01 satuan. Latihan: tentukan kontribusi keluaran jika |T| = 1,5 dan derau 0,02 satuan.</p>
<h4>Batas Cakupan</h4><p>Hubungan tersebut mengasumsikan sistem linear dan umpan balik satuan; sensor dengan dinamika, jalur feedforward, atau lokasi injeksi derau berbeda memerlukan fungsi transfer tersendiri.</p>
<h4>Keterkaitan</h4><p>Evaluasi T(s) menyatukan efek kompensator dan plant pada keluaran, sedangkan pemeriksaan jalur kendali mengungkap risiko saturasi yang tidak tersirat hanya dari T(s).</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan T(s) sebagai transfer derau ke sinyal kendali; untuk konfigurasi yang dinyatakan, transfer ke keluaran bertanda negatif dan jalur kendali memiliki bentuk berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Kompensator Lead, Lag, Lag–Lead, dan PID</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan struktur, perilaku, kriteria pemilihan, konteks industri, dan batas implementasi kompensator klasik tanpa membahas penyetelan lengkap PID digital.</p>
<details>
<summary><h3>A. Kesepadanan struktural lead–PD dan lag–PI serta lag–lead–PID</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah kesamaan bentuk fungsi alih dan perbedaan antara kesepadanan struktural dengan kesetaraan perilaku pada semua frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana pasangan kutub–zero kompensator lead atau lag menyerupai bagian derivatif atau integral PID, serta mengidentifikasi batas kesepadanan tersebut.</p>
<h4>Poin bahasan</h4><p>Lead memberi fase maju dan dapat mendekati PD berfilter; lag memberi penguatan relatif pada frekuensi rendah dan dapat mendekati PI berfilter; gabungan lag–lead menyediakan dua mekanisme pembentukan respons.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk lead Cₗ(s)=K(1+Ts)/(1+αTs), dengan α bernilai di antara 0 dan 1; lag Cₐ(s)=K(1+Ts)/(1+βTs), dengan β&gt;1. Keduanya memiliki kutub hingga. (Rujukan: Ogata, K. (2010), Modern Control Engineering, edisi ke-5, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>PD berfilter Kp(1+Tᵈs)/(1+Tᶠs) menyerupai lead jika letak zero dan pole sesuai; PI berfilter Kp(1+1/(Tᵢs))/(1+Tᶠs) menyerupai lag pada rentang frekuensi tertentu, bukan sebagai identitas ideal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk T=0,2 s dan α=0,25, lead memiliki zero di −5 rad/s dan pole di −20 rad/s. Latihan: tentukan letak zero dan pole lag dengan T=0,4 s dan β=6.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membandingkan struktur fungsi alih orde pertama dan analogi PID; penentuan parameter berdasarkan spesifikasi transien rinci serta implementasi diskret tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Kesepadanan ini menjadi dasar memahami perbedaan kutub terbatas dan integrator ideal pada subbab B, lalu membantu menyusun pilihan praktis melalui matriks kriteria subbab C.</p>
<h4>Kesalahan umum</h4><p>Menyebut lead sebagai PD ideal atau lag sebagai PI ideal mengabaikan kutub pembatas dan perubahan fase, sehingga dapat menghasilkan perkiraan yang keliru terhadap noise serta galat tunak.</p>
</details>
<details>
<summary><h3>B. Perbedaan kutub terbatas lead–lag dengan integrator ideal PID</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan kompensator dengan kutub dan zero berhingga dari aksi integral ideal yang memiliki kutub tepat di titik asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan dampak kutub berhingga terhadap penguatan frekuensi rendah, galat tunak, realisasi fisik, dan perbedaan respons terhadap integrator ideal dalam PID.</p>
<h4>Poin bahasan</h4><p>Lag dapat menaikkan penguatan relatif frekuensi rendah dalam rentang tertentu, tetapi penguatannya tetap berhingga pada arus searah; integrator ideal terus meningkat saat frekuensi menuju nol.</p>
<h4>Definisi &amp; notasi</h4><p>PID ideal memiliki C(s)=Kp+Ki/s+Kd s; suku Ki/s menghasilkan kutub di s=0. Kompensator lead–lag orde pertama memiliki kutub berhingga. (Rujukan: Nise, N. S. (2019), Control Systems Engineering, edisi ke-8, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi batas frekuensi dengan C(jω): integrator ideal memiliki magnitudo Ki/ω, sedangkan lead–lag mendekati nilai hingga saat ω menuju nol; periksa pula jenis sistem dan kestabilan loop tertutup.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lag dengan β=8, penguatan relatif pita rendah terhadap pita tinggi dapat mencapai faktor 8, tetapi tidak menjadi tak hingga. Latihan: bandingkan tren magnitudo saat ω menuju nol untuk lag dan Ki/s.</p>
<h4>Batas Cakupan</h4><p>Pembahasan tidak mengasumsikan bahwa lag sendirian menjamin galat tunak nol; hasil galat bergantung pada plant, jalur umpan balik, masukan, dan tipe sistem keseluruhan.</p>
<h4>Keterkaitan</h4><p>Perbedaan perilaku batas frekuensi ini menjelaskan mengapa kriteria galat dan penolakan gangguan pada subbab C perlu dibedakan dari kebutuhan memperbaiki fase.</p>
<h4>Kesalahan umum</h4><p>Menyamakan kenaikan penguatan pita rendah lag dengan aksi integral ideal dapat menyesatkan, terutama ketika menilai galat tunak terhadap masukan langkah atau gangguan konstan.</p>
</details>
<details>
<summary><h3>C. Matriks kriteria pemilihan berdasarkan noise, kecepatan, dan galat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun perbandingan kualitatif untuk memilih kompensator berdasarkan sensitivitas noise, kebutuhan kecepatan respons, dan sasaran galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantu pembaca menautkan kebutuhan sistem dengan kecenderungan lead, lag, lag–lead, dan PID tanpa menganggap satu jenis kompensator unggul untuk seluruh kondisi.</p>
<h4>Poin bahasan</h4><p>Lead mendukung margin fase dan respons lebih cepat, tetapi dapat memperkuat noise frekuensi tinggi; lag membantu akurasi frekuensi rendah dengan kompromi kecepatan; PID menawarkan aksi integral dan derivatif yang perlu dibatasi.</p>
<h4>Definisi &amp; notasi</h4><p>Noise ialah gangguan pengukuran; kecepatan dapat dinilai melalui waktu naik atau lebar pita; galat dinilai terhadap masukan dan gangguan yang ditetapkan. (Rujukan: Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019), Feedback Control of Dynamic Systems, edisi ke-8, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Matriks ringkas: noise tinggi—utamakan pembatasan aksi derivatif; kecepatan tinggi—pertimbangkan lead; galat rendah frekuensi—pertimbangkan lag atau integral; kebutuhan gabungan—evaluasi lag–lead atau PID berfilter.</p>
<h4>Contoh &amp; latihan</h4><p>Servo berencoder bising dengan tuntutan waktu naik 0,3 s memerlukan kompromi antara lead berfilter dan lebar pita. Latihan: pilih kompensator awal untuk aktuator lambat dengan galat posisi menetap yang harus dikurangi.</p>
<h4>Batas Cakupan</h4><p>Matriks ini merupakan panduan penyaringan awal, bukan jaminan kinerja; keputusan akhir memerlukan model plant, batas aktuator, margin kestabilan, dan pengujian terhadap variasi parameter.</p>
<h4>Keterkaitan</h4><p>Kriteria tersebut diterapkan pada konteks industri subbab D, sedangkan subbab E menambahkan pertimbangan catu daya, komponen, dan kemudahan implementasi analog.</p>
<h4>Kesalahan umum</h4><p>Mengejar waktu naik tercepat tanpa memeriksa noise, overshoot, saturasi, dan kestabilan dapat menghasilkan rancangan yang tidak layak meskipun respons nominal tampak cepat.</p>
</details>
<details>
<summary><h3>D. Skenario industri yang mengutamakan lead–lag dibanding PID murni</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini ialah kondisi industri ketika pembentukan fase dan penguatan terarah lebih sesuai daripada penggunaan PID murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali situasi ketika lead–lag menjadi pilihan yang masuk akal, khususnya pada sistem dengan sasaran margin fase tertentu, kebutuhan penguatan pita rendah, atau kendala integrasi.</p>
<h4>Poin bahasan</h4><p>Contohnya mencakup penguat servo dengan dinamika terukur, sistem regulasi yang memerlukan koreksi fase, serta loop analog yang parameternya telah divalidasi; kelayakan selalu bergantung pada model dan batas perangkat.</p>
<h4>Definisi &amp; notasi</h4><p>Loop shaping membentuk penguatan dan fase loop terbuka terhadap frekuensi untuk memenuhi sasaran stabilitas dan respons. (Rujukan: Åström, K. J., &amp; Murray, R. M. (2021), Feedback Systems, edisi ke-2, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan diagram Bode loop terbuka, margin fase, margin penguatan, dan sensitivitas; tempatkan lead di sekitar frekuensi silang sasaran, lalu atur lag pada frekuensi lebih rendah sambil memeriksa kembali kestabilan.</p>
<h4>Contoh &amp; latihan</h4><p>Loop posisi pada mesin pengemas dengan pengendali analog tervalidasi dapat memakai lead–lag untuk memenuhi margin fase dan koreksi frekuensi rendah. Latihan: tentukan pengukuran yang diperlukan sebelum mengusulkan penggantian PID dengan lead–lag.</p>
<h4>Batas Cakupan</h4><p>Contoh tidak menyatakan bahwa lead–lag selalu lebih baik; PID tetap dapat unggul jika diperlukan integrasi galat, penjadwalan parameter, diagnostik, atau antarmuka digital.</p>
<h4>Keterkaitan</h4><p>Pemilihan berbasis loop shaping melengkapi matriks kriteria subbab C, sedangkan keputusan akhir juga mempertimbangkan keterbatasan perangkat keras yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengganti PID hanya karena lead–lag memiliki bentuk sederhana mengabaikan kebutuhan integral, perubahan beban, batas aktuator, serta kemampuan pemeliharaan dan pemantauan sistem yang sudah ada.</p>
</details>
<details>
<summary><h3>E. Kelebihan implementasi pasif/analog tanpa kebutuhan catu pemroses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai manfaat rangkaian pasif atau analog yang tidak memerlukan pemroses digital, sekaligus menjelaskan batas catu dan pembebanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alasan memilih jaringan analog sederhana untuk kompensasi tertentu tanpa menyamakan ketiadaan pemroses dengan ketiadaan seluruh kebutuhan daya atau pengondisian sinyal.</p>
<h4>Poin bahasan</h4><p>Jaringan RC pasif dapat ringkas, cepat, dan tidak memerlukan catu pemroses; rangkaian aktif dapat memberi isolasi atau penguatan, tetapi memerlukan catu dan perhatian pada derau serta saturasi.</p>
<h4>Definisi &amp; notasi</h4><p>Jaringan pasif menggunakan unsur seperti resistor dan kapasitor tanpa penguatan aktif; impedansi sumber dan beban dapat mengubah letak kutub serta zero rancangan. (Rujukan: Dorf, R. C., &amp; Bishop, R. H. (2022), Modern Control Systems, edisi ke-14, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk jaringan RC sederhana, konstanta waktu T=RC; ukur impedansi sumber dan beban, hitung respons aktual, lalu verifikasi fase, penguatan, toleransi komponen, dan stabilitas saat dipasang pada loop.</p>
<h4>Contoh &amp; latihan</h4><p>Jaringan RC di masukan pengendali dapat membentuk kompensasi fase tanpa prosesor, tetapi pembebanan sensor perlu diuji. Latihan: hitung T untuk R=22 kΩ dan C=4,7 μF, lalu jelaskan pengaruh toleransi kapasitor.</p>
<h4>Batas Cakupan</h4><p>Implementasi pasif memiliki rugi sisipan dan tidak menyediakan penguatan daya; rangkaian analog aktif tetap memerlukan catu, sedangkan ketepatan akhir bergantung pada komponen dan lingkungan.</p>
<h4>Keterkaitan</h4><p>Pertimbangan implementasi melengkapi pemilihan skenario industri subbab D dan menghubungkan struktur kompensator subbab A dengan keterbatasan praktis perangkat kendali.</p>
<h4>Kesalahan umum</h4><p>Menganggap rangkaian pasif tidak dipengaruhi beban atau toleransi dapat menggeser kutub dan zero, mengubah margin fase, serta membuat kinerja terpasang berbeda dari perhitungan nominal.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terhitung: Kompensator Lead pada Plant Servo Orde Dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung desain kompensator lead untuk plant servo yang diberikan, memeriksa kinerja loop terbuka, dan membahas batas amplifikasi derau tanpa membahas implementasi perangkat keras.</p>
<details>
<summary><h3>A. Model plant G(s) = 10/[s(s+1)] dan evaluasi respons tanpa kompensator</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan model, asumsi umpan balik satuan, dan kinerja frekuensi awal sebagai dasar perancangan lead.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan karakteristik loop terbuka plant servo dan margin kestabilan awal sebelum kompensator ditambahkan pada sistem dengan umpan balik satuan.</p>
<h4>Poin bahasan</h4><p>Plant memiliki satu integrator dan satu kutub pada −1 rad/s; evaluasi mencakup frekuensi crossover penguatan, sudut fase, phase margin, dan konstanta kecepatan.</p>
<h4>Definisi &amp; notasi</h4><p>G(s) = 10/[s(s+1)] adalah fungsi alih plant, ω_gc adalah frekuensi saat magnitudo loop terbuka satu, dan PM adalah selisih fase terhadap −180° pada ω_gc. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>|G(jω)| = 10/[ω√(ω²+1)]; penyelesaian |G(jω)| = 1 memberi ω_gc ≈ 3,084 rad/s. Fase −90° − arctan(ω_gc) menghasilkan PM ≈ 17,96°.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ω_gc ≈ 3,084 rad/s, fase plant ≈ −162,04° dan PM ≈ 17,96°; K_v = lim s→0 sG(s) = 10. Latihan: hitung magnitudo plant pada 2 rad/s.</p>
<h4>Batas Cakupan</h4><p>Analisis mengasumsikan model linear kontinu, parameter plant tepat, umpan balik satuan, dan tidak ada keterlambatan, saturasi aktuator, atau dinamika sensor tambahan.</p>
<h4>Keterkaitan</h4><p>Nilai crossover dan PM awal menjadi tolok ukur untuk menentukan tambahan fase serta frekuensi desain pada subbab B, sementara K_v menjadi syarat penguatan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan fase plant pada crossover dengan phase margin; PM diperoleh dari 180° ditambah fase loop terbuka, dan frekuensi crossover harus dihitung dari magnitudo, bukan fase.</p>
</details>
<details>
<summary><h3>B. Penentuan α, sudut tambah φ_m, dan frekuensi crossover baru ω_m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memilih parameter lead dan frekuensi desain yang menempatkan puncak fase kompensator pada crossover baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan α dari tambahan fase yang dipilih dan mencari ω_m sehingga magnitudo plant tepat mengimbangi penguatan kompensator pada frekuensi tersebut.</p>
<h4>Poin bahasan</h4><p>Desain memakai φ_m = 45,0° sebagai tambahan fase maksimum; hasilnya α = 0,1716 dan rasio penguatan frekuensi tinggi terhadap frekuensi rendah sebesar 1/α.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk jaringan lead (Ts+1)/(αTs+1), dengan 0 kurang dari α kurang dari 1, φ_m adalah fase maksimum dan terjadi pada ω_m = 1/(T√α). (Rujukan: Ogata, 2010, Bab 7; Åström dan Murray, 2021, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>α = (1−sin φ_m)/(1+sin φ_m) = 0,1716. Pada ω_m, magnitudo lead adalah 1/√α; syarat crossover memberi 10/[ω_m√(ω_m²+1)] = √α, sehingga ω_m ≈ 4,862 rad/s.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk φ_m = 45,0°, diperoleh 1/α ≈ 5,83 dan 20 log₁₀(1/α) ≈ 15,31 dB. Latihan: tentukan α untuk tambahan fase maksimum 35,0°.</p>
<h4>Batas Cakupan</h4><p>Pemilihan ini menggunakan tambahan fase maksimum 45,0° tanpa faktor cadangan tambahan; toleransi parameter dan penurunan fase akibat keterlambatan belum dimasukkan.</p>
<h4>Keterkaitan</h4><p>Nilai α dan ω_m menentukan konstanta waktu T serta lokasi nol dan kutub yang dihitung pada subbab C, lalu menjadi dasar pemeriksaan Bode akhir.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai α = (1+sin φ_m)/(1−sin φ_m) untuk bentuk lead ini; bentuk tersebut membalik rasio dan menghasilkan jaringan lag, bukan lead.</p>
</details>
<details>
<summary><h3>C. Perhitungan lokasi nol, kutub, dan penguatan kompensator K_c</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah hasil desain menjadi fungsi alih kompensator dan menetapkan penguatan agar konstanta kecepatan tetap 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung konstanta waktu, lokasi nol dan kutub lead, serta K_c berdasarkan syarat akurasi keadaan tunak untuk masukan ramp.</p>
<h4>Poin bahasan</h4><p>Jaringan lead memiliki nol pada −1/T dan kutub pada −1/(αT); normalisasi DC jaringan adalah satu, sehingga K_c mengatur penguatan frekuensi rendah loop.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan C(s) = K_c(Ts+1)/(αTs+1), dengan ω_m = 1/(T√α). K_v adalah limit sC(s)G(s) saat s mendekati nol. (Rujukan: Nise, 2019, Bab 11; Franklin, Powell, dan Emami-Naeini, 2019, Bab 5.)</p>
<h4>Rumus &amp; prosedur</h4><p>T = 1/(ω_m√α) ≈ 0,496 s; nol berada pada −2,016 rad/s dan kutub pada −11,75 rad/s. Karena K_v = 10K_c dan syarat K_v = 10, K_c = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Fungsi kompensatornya C(s) ≈ (0,496s+1)/(0,0851s+1), dengan penguatan DC satu. Latihan: hitung posisi nol dan kutub jika α tetap dan ω_m diturunkan menjadi 4,5 rad/s.</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengabaikan pembulatan komponen dan variasi plant; angka lokasi pole dinyatakan dalam rad/s, sedangkan T dinyatakan dalam sekon.</p>
<h4>Keterkaitan</h4><p>Kompensator hasil subbab ini digunakan untuk menghitung kembali respons loop terbuka pada subbab D dan untuk menilai penguatan derau pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menempatkan kutub lead lebih dekat ke asal daripada nol; jangan pula mengalikan K_c dengan 1/α saat menghitung K_v, sebab rasio jaringan pada DC adalah satu.</p>
</details>
<details>
<summary><h3>D. Verifikasi Bode akhir: phase margin, gain margin, dan K_v = 10</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa hasil desain melalui magnitudo, fase, margin kestabilan, dan konstanta kecepatan loop terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan crossover baru sesuai perhitungan, phase margin meningkat, gain margin dapat ditafsirkan dari kurva fase, dan syarat K_v = 10 tetap terpenuhi.</p>
<h4>Poin bahasan</h4><p>Di ω_m, plant bermagnitudo √α dan lead bermagnitudo 1/√α, sehingga magnitudo total satu; fase total menentukan margin fase aktual.</p>
<h4>Definisi &amp; notasi</h4><p>Loop terbuka L(s) = C(s)G(s); gain margin mengukur faktor penguatan sebelum fase mencapai −180°, sedangkan K_v mengukur galat keadaan tunak ramp pada sistem tipe satu. (Rujukan: Dorf dan Bishop, 2022, Bab 10; Åström dan Murray, 2021, Bab 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Pada ω_m ≈ 4,862 rad/s, fase plant ≈ −168,38° dan fase lead = 45,0°, sehingga PM ≈ 56,62°. Fase loop tetap di atas −180° pada frekuensi berhingga; GM tidak berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>K_v = lim s→0 sL(s) = 10K_c = 10; crossover baru tepat pada ω_m menurut syarat magnitudo. Latihan: evaluasi fase total dan PM pada ω_m = 4,862 rad/s dengan pembulatan dua desimal.</p>
<h4>Batas Cakupan</h4><p>Margin yang dilaporkan berasal dari model analitis ideal; pengukuran Bode diskret, keterlambatan, derau sensor, dan ketidakpastian parameter dapat mengubah margin aktual.</p>
<h4>Keterkaitan</h4><p>Verifikasi ini menutup rantai desain dari pemilihan fase hingga performa loop; hasil penguatan frekuensi tinggi yang sama menjadi pokok evaluasi derau pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan PM akhir sama dengan 45,0°; angka tersebut adalah fase maksimum kompensator, sedangkan PM akhir juga bergantung pada fase plant di crossover baru.</p>
</details>
<details>
<summary><h3>E. Analisis trade-off amplifikasi derau frekuensi tinggi sebesar 1/α</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan peningkatan fase dan bandwidth dengan penguatan frekuensi tinggi yang dapat memperbesar derau pengukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan rasio 1/α sebagai penguatan asimtotik kompensator terhadap sinyal frekuensi tinggi dan mengidentifikasi implikasinya bagi derau sensor.</p>
<h4>Poin bahasan</h4><p>Untuk α = 0,1716, penguatan frekuensi tinggi mendekati 5,83 atau 15,31 dB relatif terhadap penguatan DC; manfaat fase datang bersama sensitivitas derau yang meningkat.</p>
<h4>Definisi &amp; notasi</h4><p>Limit |C(jω)| saat ω meningkat tanpa batas adalah K_c/α; relatif terhadap nilai DC K_c, rasionya 1/α. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 6; Ogata, 2010, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>|C(jω)|/|C(0)| menuju 1/α = 5,83, setara 20 log₁₀(5,83) ≈ 15,31 dB. Bandingkan spektrum derau sensor dengan respons loop tertutup sebelum menetapkan implementasi.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen derau pada frekuensi jauh di atas kutub kompensator dapat mengalami penguatan relatif hingga sekitar 5,83 pada jalur kompensator. Latihan: hitung rasio desibel untuk α = 0,25.</p>
<h4>Batas Cakupan</h4><p>Nilai 1/α adalah limit kompensator, bukan penguatan derau keluaran sistem secara otomatis; hasil keluaran juga bergantung pada plant, sensor, dan struktur umpan balik.</p>
<h4>Keterkaitan</h4><p>Trade-off ini melengkapi verifikasi subbab D: kenaikan PM dan pergeseran crossover harus dipertimbangkan bersama kebisingan pengukuran serta kebutuhan penyaringan praktis.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut 1/α sebagai atenuasi derau; untuk jaringan lead ini nilainya merupakan amplifikasi relatif frekuensi tinggi, dan desibelnya dihitung dengan 20 log₁₀.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terhitung: Kompensator Lag untuk Peningkatan K_v</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung kompensator lag untuk menaikkan konstanta kecepatan sepuluh kali pada sistem umpan balik satuan, dengan perhatian pada margin fasa, settling time, dan respons tunak.</p>
<details>
<summary><h3>A. Spesifikasi target K_v = 10× lipat tanpa menaikkan overshoot berlebih</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan plant, konstanta kecepatan awal, dan batas kinerja yang menjadi dasar desain lag terhitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tentukan peningkatan K_v sepuluh kali melalui kompensator lag, sambil menjaga margin fasa dan overshoot agar respons transien tidak memburuk secara berlebihan dibandingkan sistem awal.</p>
<h4>Poin bahasan</h4><p>Gunakan umpan balik satuan negatif dan plant G(s) = 1/[s(s + 1)]. Tetapkan K_v awal sama dengan 1, sasaran K_v sama dengan 10, serta evaluasi overshoot melalui margin fasa sebagai indikator desain.</p>
<h4>Definisi &amp; notasi</h4><p>K_v = lim s→0 sG(s) untuk sistem tipe satu; kompensator C_lag(s) memiliki rasio β antara nol dan kutub. Hubungan tipe sistem dan respons frekuensi dibahas dalam sumber kendali standar. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk plant yang dipilih, K_v awal = lim s→0 1/(s + 1) = 1. Agar K_v target = 10, pilih penguatan frekuensi rendah kompensator β = 10, lalu periksa ulang frekuensi crossover dan margin fasa.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan umpan balik satuan, sasaran galat tunak ramp adalah e_ss = 1/K_v = 0,1 setelah kompensasi. Latihan: hitung e_ss ramp jika target K_v dinaikkan menjadi 8 untuk plant bertipe satu.</p>
<h4>Batas Cakupan</h4><p>Analisis dibatasi pada model linear kontinu, umpan balik satuan, dan masukan ramp untuk penetapan K_v; saturasi aktuator, gangguan beban, ketidakpastian parameter, serta dinamika sensor tidak dimodelkan.</p>
<h4>Keterkaitan</h4><p>Nilai target K_v dan plant ini menjadi acuan untuk memilih crossover baru pada subbab B, menempatkan pasangan kutub-nol pada subbab C, lalu menguji kompromi waktu tunak pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan peningkatan K_v dengan penguatan semua frekuensi secara seragam; lag menaikkan penguatan frekuensi rendah relatif terhadap pita tinggi, tetapi tetap mengubah crossover serta fase loop terbuka.</p>
</details>
<details>
<summary><h3>B. Pembacaan kurva fasa plant dan pemilihan frekuensi crossover baru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menentukan crossover dari magnitudo plant yang diperlukan untuk mengimbangi atenuasi lag sekitar 20 dB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih frekuensi crossover baru dari kurva magnitudo dan fasa plant, sehingga atenuasi kompensator mendekati 20 dB sambil mempertahankan cadangan fase yang memadai.</p>
<h4>Poin bahasan</h4><p>Magnitudo plant adalah 1/[ω√(1 + ω²)] dan fasanya −90° − arctan(ω). Crossover baru dipilih dekat 0,1 rad/s, tempat magnitudo plant mendekati 10 atau 20 dB.</p>
<h4>Definisi &amp; notasi</h4><p>ω_gc adalah frekuensi ketika magnitudo loop terbuka mencapai satu, setara 0 dB; PM = 180° ditambah fase loop pada ω_gc. Pembacaan Bode dan desain respons frekuensi merupakan metode standar. (Rujukan: Nise, 2019, Bab 11; Åström &amp; Murray, 2021, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan ω√(1 + ω²) = 0,1, sehingga ω_gc ≈ 0,0995 rad/s untuk magnitudo plant 10. Fase plant di titik itu ≈ −95,7°; sisa PM sebelum lag sekitar 84,3°.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 0,1 rad/s, magnitudo plant = 1/[0,1√1,01] ≈ 9,950, atau 19,96 dB, sehingga hampir tepat mengimbangi atenuasi lag. Latihan: hitung fase plant pada 0,2 rad/s.</p>
<h4>Batas Cakupan</h4><p>Perhitungan menggunakan respons frekuensi eksak plant dan pendekatan crossover sasaran; koreksi kecil akibat magnitudo lag yang belum tepat 0,1 diperiksa kembali pada subbab D.</p>
<h4>Keterkaitan</h4><p>Frekuensi sekitar 0,1 rad/s menjadi dasar penempatan nol dan kutub satu dekade di bawah crossover pada subbab C serta titik evaluasi magnitudo dan fase pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan membaca crossover baru dari kurva plant tanpa memperhitungkan atenuasi lag; kondisi desain menuntut magnitudo plant sekitar β, bukan satu, pada frekuensi crossover kompensasi.</p>
</details>
<details>
<summary><h3>C. Perhitungan β = 10, peletakan nol dan kutub satu dekade di bawah ω_gc</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung rasio lag dan menetapkan posisi nol serta kutub berdasarkan crossover sekitar 0,1 rad/s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bangun kompensator lag dengan rasio β = 10 yang meningkatkan K_v sepuluh kali, sementara frekuensi sudut nol dan kutub ditempatkan cukup rendah agar pengaruh fase di crossover terbatas.</p>
<h4>Poin bahasan</h4><p>Pilih ω_z = 0,01 rad/s dan ω_p = 0,001 rad/s, sehingga ω_z/ω_p = 10. Bentuk kompensator C_lag(s) = (s + 0,01)/(s + 0,001), dengan penguatan DC sebesar 10.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk bentuk C_lag(s) = (s + ω_z)/(s + ω_p), β = ω_z/ω_p lebih dari satu; kutub terletak lebih dekat ke titik asal daripada nol. Bentuk ini mengikuti desain kompensasi lag klasik. (Rujukan: Ogata, 2010, Bab 7; Dorf &amp; Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Atur ω_z = ω_gc/10 ≈ 0,01 rad/s dan ω_p = ω_z/10 = 0,001 rad/s. Maka C_lag(0) = ω_z/ω_p = 10, sedangkan C_lag(s) mendekati satu ketika frekuensi jauh di atas nol.</p>
<h4>Contoh &amp; latihan</h4><p>Konstanta kecepatan kompensasi menjadi K_v = lim s→0 sC_lag(s)G(s) = 10. Latihan: tentukan ω_z dan ω_p untuk β = 8 jika crossover yang diinginkan 0,16 rad/s.</p>
<h4>Batas Cakupan</h4><p>Pemilihan satu dekade merupakan aturan desain praktis, bukan syarat universal; posisi komponen dapat diubah bila batas fase, bandwidth, atau dinamika aktuator menuntut kompromi berbeda.</p>
<h4>Keterkaitan</h4><p>Pasangan kutub-nol ini menghasilkan kenaikan K_v yang ditetapkan pada subbab A; pengaruh aktualnya terhadap magnitudo crossover dan fase dihitung langsung pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar posisi kutub dan nol atau memakai rasio ω_p/ω_z sebagai β; kesalahan tersebut membalik efek frekuensi rendah dan dapat menurunkan, bukan menaikkan, K_v.</p>
</details>
<details>
<summary><h3>D. Verifikasi penurunan magnitudo −20 dB dan sisa pergeseran fasa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa besarnya atenuasi lag serta fase total pada crossover yang dirancang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Verifikasi bahwa kompensator memberikan atenuasi mendekati −20 dB di sekitar crossover baru dan menghitung fase lag tersisa untuk memperkirakan margin fasa sistem kompensasi.</p>
<h4>Poin bahasan</h4><p>Pada ω = 0,1 rad/s, magnitudo kompensator adalah √(0,1² + 0,01²)/√(0,1² + 0,001²) ≈ 0,1005, setara −19,96 dB. Fasenya sekitar −5,14°.</p>
<h4>Definisi &amp; notasi</h4><p>Fase lag adalah φ_lag = arctan(ω/ω_z) − arctan(ω/ω_p), bernilai negatif untuk ω_p lebih kecil daripada ω_z. Loop terbuka menggabungkan fase plant dan kompensator. (Rujukan: Franklin, Powell, &amp; Emami-Naeini, 2019, Bab 5–6; Ogata, 2010, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Di 0,1 rad/s, fase lag = arctan(10) − arctan(100) ≈ 84,29° − 89,43° = −5,14°. Fase total sekitar −100,85°, sehingga PM di titik itu sekitar 79,15°.</p>
<h4>Contoh &amp; latihan</h4><p>Magnitudo plant 19,96 dB dan lag −19,96 dB menghasilkan loop sekitar 0 dB di 0,1 rad/s. Latihan: hitung atenuasi lag pada 0,05 rad/s untuk kutub 0,001 dan nol 0,01 rad/s.</p>
<h4>Batas Cakupan</h4><p>Nilai PM 79,15° merupakan evaluasi pada 0,1 rad/s; crossover eksak dapat bergeser sedikit karena magnitudo lag 0,1005, sehingga verifikasi numerik lengkap perlu mencari titik 0 dB sebenarnya.</p>
<h4>Keterkaitan</h4><p>Hasil fase menunjukkan bahwa kompensator hanya mengurangi margin fasa secara terbatas pada crossover baru; hasil ini melengkapi pemilihan frekuensi subbab B dan mendukung evaluasi overshoot.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut −20 dB sebagai perubahan fase atau mengabaikan fase lag saat menghitung PM; atenuasi dan fase adalah besaran berbeda, walaupun keduanya berasal dari pasangan kutub-nol yang sama.</p>
</details>
<details>
<summary><h3>E. Evaluasi perlambatan settling time dan efek ekor respons tunak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai konsekuensi bandwidth lebih rendah dan dinamika kutub lambat terhadap respons waktu setelah K_v ditingkatkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan pertukaran antara galat tunak ramp yang lebih kecil dan settling time yang cenderung lebih panjang, termasuk ekor respons yang dipengaruhi kutub lag dekat titik asal.</p>
<h4>Poin bahasan</h4><p>K_v naik dari 1 menjadi 10, sehingga galat tunak ramp turun dari 1 menjadi 0,1. Kutub kompensator pada −0,001 rad/s membawa dinamika lambat yang dapat menimbulkan ekor respons panjang.</p>
<h4>Definisi &amp; notasi</h4><p>Settling time adalah waktu hingga respons masuk dan tetap dalam pita toleransi tertentu di sekitar nilai akhir; ekor lambat berasal dari mode dengan konstanta waktu besar. Loop shaping menilai kompromi bandwidth dan respons. (Rujukan: Åström &amp; Murray, 2021, Bab 12; Dorf &amp; Bishop, 2022, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Skala waktu kutub lag adalah 1/0,001 = 1000 s, tetapi ini bukan prediksi langsung settling time tertutup. Bandingkan respons langkah dan ramp sebelum-sesudah kompensasi dengan pita toleransi sama serta kondisi awal yang setara.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk ramp satuan, galat akhir ideal berubah dari 1 menjadi 0,1; ekor transien dapat tetap tampak meski galat tunak membaik. Latihan: jelaskan perubahan galat ramp jika K_v naik dari 2 menjadi 12.</p>
<h4>Batas Cakupan</h4><p>Tanpa simulasi atau analisis akar tertutup, settling time dan overshoot numerik tidak dapat dipastikan hanya dari kutub lag; nilai aktual bergantung pada seluruh pole-zero sistem dan kriteria pengukuran.</p>
<h4>Keterkaitan</h4><p>Subbab ini menutup studi kasus dengan menimbang sasaran K_v subbab A terhadap crossover dan PM subbab B–D, serta mengarahkan validasi akhir pada simulasi respons waktu.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan settling time sama dengan 1000 s hanya dari skala waktu kutub lag; mode tertutup, residu modal, masukan, dan pita toleransi menentukan seberapa nyata ekor terlihat.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Kompensator Lag–Lead Lengkap dengan Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang kompensator lag–lead untuk plant orde dua dengan integrator, lalu memeriksa kinerja frekuensi, sensitivitas, dan kebutuhan aktuator tanpa menganggap hasil simulasi sebagai bukti.</p>
<details>
<summary><h3>A. Spesifikasi ganda: percepatan respons sekaligus kenaikan K_v tinggi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan plant dan spesifikasi agar peningkatan akurasi keadaan tunak tidak mengorbankan kecepatan respons dan kestabilan relatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kasus desain yang menuntut galat ramp kecil melalui kenaikan K_v, sekaligus mempertahankan frekuensi persilangan yang memadai sebagai indikator awal kecepatan respons.</p>
<h4>Poin bahasan</h4><p>Plant kasus ialah G(s) = 8/[s(s + 2)] dengan umpan balik satuan. K_v awal bernilai 4; sasaran K_v ialah 20, frekuensi persilangan target 1 rad/s, dan phase margin akhir sekurang-kurangnya 50°.</p>
<h4>Definisi &amp; notasi</h4><p>K_v = lim s→0 sL(s), dengan L(s) sebagai fungsi alih loop terbuka; untuk masukan ramp satuan, galat keadaan tunak ialah 1/K_v. Frekuensi persilangan gain, ω_gc, memenuhi |L(jω_gc)| = 1. (Rujukan: Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7; Nise, N. S. (2019). Control Systems Engineering, Edisi ke-8, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung K_v awal dari limit frekuensi rendah, lalu tentukan rasio kenaikan yang diperlukan. Pisahkan sasaran: lag menaikkan penguatan frekuensi rendah, sedangkan lead menambah phase margin di sekitar ω_gc target.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 8/[s(s + 2)], K_v awal = 8/2 = 4 dan galat ramp awal = 0,25; sasaran K_v = 20 memerlukan kenaikan lima kali. Latihan: tentukan K_v dan galat ramp jika sasaran dinaikkan menjadi 32.</p>
<h4>Batas Cakupan</h4><p>Spesifikasi ini menjadi tolok ukur rancangan, bukan jaminan kinerja transien atau ketahanan terhadap gangguan. Beban, saturasi, ketidakpastian plant, dan batas kecepatan aktuator perlu diperiksa terpisah.</p>
<h4>Keterkaitan</h4><p>Rasio K_v sasaran terhadap K_v awal menentukan faktor lag β pada subbab B. Frekuensi persilangan target menjadi titik evaluasi fase awal dan penempatan puncak fase lead pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap kenaikan K_v otomatis mempercepat respons adalah keliru; lag dapat memperlambat respons bila ditempatkan sembarangan. Kinerja harus dinilai dari spesifikasi ramp, frekuensi persilangan, dan margin kestabilan bersama.</p>
</details>
<details>
<summary><h3>B. Perhitungan tahap lag dan verifikasi margin fasa awal di ω_gc target</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memilih lag untuk memenuhi K_v dan menghitung fase tersisa pada frekuensi persilangan target sebelum penambahan lead.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang tahap lag dengan rasio penguatan frekuensi rendah lima, mempertahankan ω_gc dekat 1 rad/s, dan memperoleh nilai phase margin awal yang menjadi dasar kebutuhan fase lead.</p>
<h4>Poin bahasan</h4><p>Gunakan C_lag(s) = (s + 0,1)/(s + 0,02), sehingga β = 0,1/0,02 = 5. Pada frekuensi tinggi, besar lag mendekati satu; pada frekuensi rendah, besar penguatannya mendekati lima.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk bentuk lag (s + z)/(s + p), β = z/p ketika z lebih besar daripada p; penguatan frekuensi rendah ialah β dan penguatan frekuensi tinggi mendekati satu. Fase lag di ω ialah atan(ω/z) − atan(ω/p). (Rujukan: Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7; Dorf, R. C., &amp; Bishop, R. H. (2022). Modern Control Systems, Edisi ke-14, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Pada ω = 1 rad/s, besar lag ialah √(1,01/1,0004) ≈ 1,0048 dan fasenya ≈ −4,57°. Besar plant ialah 8/√5 ≈ 3,5777; pilih K = 1/(3,5777 × 1,0048) ≈ 0,2782 agar crossover tetap di sekitar target.</p>
<h4>Contoh &amp; latihan</h4><p>K_v setelah lag ialah 0,2782 × 5 × 4 ≈ 5,56, belum 20 karena K disetel untuk mempertahankan crossover; faktor penguatan keseluruhan perlu diperhiksa saat menyelesaikan rancangan. Latihan: hitung fase lag pada 0,5 rad/s.</p>
<h4>Batas Cakupan</h4><p>Nilai crossover dan margin pada tahap ini merupakan evaluasi loop dengan gain yang dinyatakan, bukan hasil akhir setelah lead dan penyetelan ulang gain. Efek diskretisasi dan keterlambatan aktuator belum dimasukkan.</p>
<h4>Keterkaitan</h4><p>Fase plant pada 1 rad/s ialah −153,43°; setelah lag menjadi sekitar −158,00°, sehingga margin fase awal sekitar 22,00°. Selisih terhadap sasaran 50° menetapkan kebutuhan fase lead berikutnya.</p>
<h4>Kesalahan umum</h4><p>β = 5 tidak berarti penguatan pada crossover juga lima; pada crossover yang jauh di atas lag pole-zero, besar lag hampir satu. Mengabaikan fase lag akan melebihkan margin fase awal.</p>
</details>
<details>
<summary><h3>C. Perhitungan tahap lead untuk mencapai phase margin sasaran ≥ 50°</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menempatkan puncak fase lead di sekitar crossover dan menyetel ulang gain agar sasaran phase margin tercapai tanpa menggeser frekuensi target secara berarti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambahkan fase positif yang cukup untuk membawa margin fase rancangan melewati 50°, lalu mengompensasi kenaikan besar lead pada crossover melalui penyesuaian gain loop.</p>
<h4>Poin bahasan</h4><p>Pilih tambahan fase puncak 35° sebagai cadangan terhadap kebutuhan minimum. Untuk bentuk lead (1 + sT)/(1 + αsT), tetapkan α = (1 − sin 35°)/(1 + sin 35°) ≈ 0,2710, dengan puncak fase pada 1 rad/s.</p>
<h4>Definisi &amp; notasi</h4><p>Fase maksimum lead memenuhi sin φ_m = (1 − α)/(1 + α); frekuensi puncaknya ω_m = 1/(T√α). Untuk menempatkan ω_m pada 1 rad/s, T = 1/√α ≈ 1,921 s. (Rujukan: Nise, N. S. (2019). Control Systems Engineering, Edisi ke-8, Bab 11; Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). Feedback Control of Dynamic Systems, Edisi ke-8, Bab 5 &amp; 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor besar lead pada ω_m ialah 1/√α ≈ 1,921, setara 5,67 dB. Sesuaikan gain dari 0,2782 menjadi 0,2782/1,921 ≈ 0,1448; fase total pada target menjadi sekitar −123,00°, sehingga margin fase sekitar 57,00°.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan zero lead sekitar 0,521 rad/s dan pole sekitar 1,921 rad/s, puncak fase berada pada 1 rad/s; pemeriksaan numerik akhir tetap diperlukan karena pembulatan dan karakteristik loop aktual. Latihan: tentukan α untuk puncak fase 30°.</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan model kontinu, umpan balik satuan, dan plant nominal. Margin fase hasil hitung bukan pengganti pemeriksaan pole loop tertutup, variasi parameter, serta respons terhadap keterlambatan.</p>
<h4>Keterkaitan</h4><p>Penyetelan ulang gain menjaga crossover mendekati 1 rad/s setelah lead menaikkan besar loop. Setelah tahap ini, pemeriksaan sensitivitas dan tuntutan sinyal kendali diperlukan agar kelayakan implementasi dapat dinilai.</p>
<h4>Kesalahan umum</h4><p>Menghitung tambahan fase tanpa memperhitungkan kenaikan besar lead dapat menggeser crossover dan membatalkan margin yang diperkirakan. Penempatan zero dan pole harus konsisten dengan rumus ω_m, bukan dipilih terpisah.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan fungsi sensitivitas S(s), T(s), dan lonjakan aktuator</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan pemeriksaan pelengkap untuk sensitivitas, pelacakan, dan kebutuhan aktuator agar margin fase tidak menjadi satu-satunya ukuran kelayakan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa bagaimana kompensator memengaruhi penolakan gangguan, pelacakan keluaran, amplifikasi noise, dan lonjakan kendali yang dapat membebani aktuator sistem mekatronika.</p>
<h4>Poin bahasan</h4><p>Untuk L(s) = C(s)G(s), sensitivitas S(s) = 1/[1 + L(s)] dan sensitivitas komplementer T(s) = L(s)/[1 + L(s)]. Evaluasi puncak keduanya serta sinyal aktuator u(t) pada skenario masukan dan gangguan yang ditentukan.</p>
<h4>Definisi &amp; notasi</h4><p>S menggambarkan pengaruh gangguan keluaran dan galat, sedangkan T menggambarkan respons pelacakan serta transmisi noise pengukuran. Identitas S + T = 1 berlaku untuk model umpan balik satuan. (Rujukan: Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). Feedback Control of Dynamic Systems, Edisi ke-8, Bab 6; Åström, K. J., &amp; Murray, R. M. (2021). Feedback Systems, Edisi ke-2, Bab 10 &amp; 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung puncak |S(jω)| dan |T(jω)| pada rentang frekuensi relevan, lalu simulasikan masukan ramp dan langkah dengan saturasi aktuator. Catat puncak u(t), waktu naik, waktu tunak, dan galat keadaan tunak untuk tiap konfigurasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sistem ini, K_v nominal akhir dari gain 0,1448 dan penguatan lag lima ialah sekitar 2,90, bukan 20; karena itu target K_v belum terpenuhi dan rancangan harus diiterasi. Latihan: hitung K_v bila gain akhir disetel menjadi 1.</p>
<h4>Batas Cakupan</h4><p>Tanpa batas tegangan, torsi, laju aktuator, model noise, dan data simulasi, besar lonjakan aktuator serta puncak S dan T tidak dapat dinyatakan sebagai hasil numerik terverifikasi.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini mengungkap kompromi yang tidak terlihat dari phase margin saja. Temuannya menjadi dasar revisi β, gain, atau frekuensi crossover sebelum perbandingan akhir pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyatakan desain telah memenuhi K_v hanya karena faktor lag β sesuai rasio sasaran mengabaikan gain akhir. Mengklaim lonjakan aktuator atau puncak sensitivitas tanpa parameter dan hasil simulasi juga tidak dapat dibenarkan.</p>
</details>
<details>
<summary><h3>E. Rangkuman tabel perbandingan sebelum dan sesudah kompensasi penuh</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum angka yang dapat diverifikasi, membedakan hasil tahap antara dari rancangan penuh, dan menunjukkan parameter yang masih perlu disetel agar seluruh spesifikasi terpenuhi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan perbandingan yang transparan antara plant awal dan tahapan lag–lead, termasuk penandaan eksplisit bahwa rancangan hitung awal belum memenuhi sasaran K_v sehingga belum layak disebut kompensasi penuh.</p>
<h4>Poin bahasan</h4><p>Bandingkan K_v, galat ramp, crossover, phase margin, serta status verifikasi S, T, dan aktuator. Pisahkan hasil nominal yang dihitung dari kriteria yang masih menunggu simulasi atau penyetelan ulang.</p>
<h4>Definisi &amp; notasi</h4><p>Perbandingan sebelum-sesudah hanya sah bila model, umpan balik, dan definisi metrik sama. Status terpenuhi berarti nilai hasil evaluasi memenuhi ambang spesifikasi, bukan sekadar nilai desain yang diperkirakan. (Rujukan: Ogata, K. (2010). Modern Control Engineering, Edisi ke-5, Bab 7; Dorf, R. C., &amp; Bishop, R. H. (2022). Modern Control Systems, Edisi ke-14, Bab 10.)</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel dengan kolom kondisi, K_v, galat ramp 1/K_v, ω_gc, phase margin, dan verifikasi implementasi. Tandai nilai yang belum tersedia sebagai belum diverifikasi dalam teks, bukan mengisinya dengan perkiraan.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel ringkas: awal, K_v = 4, galat = 0,25; lag dengan K = 0,2782, K_v ≈ 5,56; lag–lead dengan K = 0,1448, K_v ≈ 2,90 dan PM ≈ 57° pada target. Latihan: tentukan gain yang diperlukan agar K_v = 20.</p>
<h4>Batas Cakupan</h4><p>Kasus hitung ini memverifikasi margin fase nominal sekitar target, tetapi belum memenuhi K_v sasaran 20 dan belum memuat hasil numerik sensitivitas atau aktuator. Klaim kompensasi penuh memerlukan iterasi dan pengujian lanjutan.</p>
<h4>Keterkaitan</h4><p>Rangkuman menghubungkan spesifikasi awal, penempatan lag, penambahan lead, dan pemeriksaan implementasi. Revisi gain untuk mencapai K_v harus diikuti evaluasi ulang crossover, margin fase, S, T, serta lonjakan kendali.</p>
<h4>Kesalahan umum</h4><p>Menyebut desain berhasil hanya karena PM melewati 50° mengabaikan kegagalan K_v. Menggabungkan nilai dari tahap berbeda tanpa mencantumkan gain dan konfigurasi membuat tabel tidak dapat direproduksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Implementasi Praktis, Sensitivitas Komponen, dan Peta Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas realisasi, pengujian, dan pemeriksaan sensitivitas kompensator analog lead, lag, serta lag–lead; perancangan kendali digital dan metode kendali lanjutan hanya dipetakan secara konseptual.</p>
<details>
<summary><h3>A. Pemilihan toleransi resistor dan kapasitor untuk jaringan op-amp</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengaruh toleransi komponen pasif terhadap letak pole, zero, penguatan, dan keterulangan jaringan kompensator berbasis op-amp.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan toleransi resistor dan kapasitor berdasarkan batas perubahan frekuensi karakteristik kompensator, lalu memastikan nilai komponen yang tersedia mempertahankan sasaran fase dan penguatan rancangan.</p>
<h4>Poin bahasan</h4><p>Bahas hubungan frekuensi pole-zero dengan hasil kali RC, toleransi independen dan berkorelasi, pilihan seri komponen, pengaruh suhu, serta konsekuensi rasio komponen terhadap respons jaringan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk jaringan RC, frekuensi karakteristik ω₀ = 1/(RC); R dan C adalah nilai nominal, sedangkan toleransi relatif δR dan δC menyatakan penyimpangan dari nilai tersebut. (Rujukan: Ogata, 2010, Bab 7; Nise, 2019, Bab 11.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk perubahan kecil, Δω₀/ω₀ ≈ −(δR + δC). Tetapkan batas frekuensi, hitung kombinasi toleransi terburuk, pilih komponen dengan margin, lalu ukur nilai aktual sebelum perakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Jaringan nominal R = 10 kΩ dan C = 10 nF memiliki ω₀ = 10.000 rad/s. Latihan: hitung batas ω₀ terburuk untuk resistor bertoleransi 1% dan kapasitor 5%.</p>
<h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada sensitivitas komponen pasif dan perilaku jaringan op-amp linear; derating termal, tata letak papan, serta model nonideal rinci penguat dibahas hanya sebagai pertimbangan desain.</p>
<h4>Keterkaitan</h4><p>Hasil toleransi menjadi rentang parameter untuk simulasi sensitivitas pada subbab E dan membantu menentukan komponen pengganti yang tetap memenuhi sasaran respons pada prosedur uji bangku subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai toleransi nominal tanpa memeriksa rasio komponen, mengabaikan perubahan suhu, serta menganggap nilai seri terdekat identik dengan nilai desain tanpa menghitung ulang pole dan zero.</p>
</details>
<details>
<summary><h3>B. Taktik menghindari saturasi penguat operasional dan efek beban RC</h3></summary>
<p><strong>Catatan:</strong> Fokus pada headroom keluaran penguat operasional dan perubahan fungsi kompensator akibat impedansi beban serta interaksi antartahap RC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kliping keluaran dan memastikan jaringan kompensator bekerja mendekati model linear, termasuk saat terhubung ke tahap berikutnya, sensor, atau masukan plant.</p>
<h4>Poin bahasan</h4><p>Tinjau rentang tegangan catu, ayunan keluaran, arus keluaran, slew rate, impedansi masukan-beban, pembebanan antartahap, serta penggunaan buffer dan penguatan yang sesuai.</p>
<h4>Definisi &amp; notasi</h4><p>Saturasi terjadi ketika keluaran meminta tegangan di luar ayunan linear op-amp. Impedansi keluaran tahap sebelumnya dan masukan tahap berikutnya dapat mengubah konstanta waktu RC. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa |vₒ(t)| ≤ Vₒ,max dengan margin terhadap rel catu, serta |dvₒ/dt| ≤ SR. Hitung ulang konstanta waktu menggunakan impedansi ekuivalen saat beban terpasang dan sisipkan buffer bila diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk keluaran sinus 4 V puncak pada 2 kHz, slew rate minimum ideal ialah 2πfVₚ ≈ 0,0503 V/µs. Latihan: tentukan margin jika op-amp memiliki SR 0,08 V/µs.</p>
<h4>Batas Cakupan</h4><p>Analisis menekankan batas operasi dan pembebanan dasar, bukan pemilihan komponen op-amp secara menyeluruh, kompensasi kestabilan internal, perlindungan listrik, atau perancangan tata letak PCB berkecepatan tinggi.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi pemilihan komponen subbab A dan mencegah hasil step response maupun frequency sweep subbab C disalahartikan sebagai sifat kompensator ideal.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap keluaran dapat mencapai rel catu, mengabaikan arus beban dan slew rate, serta memakai rumus RC tanpa memasukkan impedansi masukan dan keluaran tahap yang saling terhubung.</p>
</details>
<details>
<summary><h3>C. Prosedur uji bangku menggunakan step response dan frequency sweep</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengukuran laboratorium yang aman dan dapat diulang untuk membandingkan respons aktual dengan model kompensator dan sasaran desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan uji step response dan frequency sweep yang mendokumentasikan kondisi rangkaian, memeriksa perilaku transien, serta mengestimasi penguatan dan fase pada rentang frekuensi relevan.</p>
<h4>Poin bahasan</h4><p>Bahas kalibrasi instrumen, amplitudo masukan kecil, titik ukur, pencatatan catu dan beban, pengamatan overshoot dan waktu tunak, serta pengukuran rasio amplitudo dan beda fase.</p>
<h4>Definisi &amp; notasi</h4><p>Step response adalah keluaran terhadap perubahan masukan bertingkat; frequency sweep mengukur respons sinusoidal terhadap frekuensi. Penguatan magnitudo dinyatakan 20 log₁₀(|Y|/|U|) dB. (Rujukan: Åström dan Murray, 2021, Bab 10 dan 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari inspeksi sambungan dan batas catu, masukkan step kecil, rekam keluaran tanpa kliping, lalu sapu frekuensi bertahap. Catat magnitudo, fase, konfigurasi beban, dan ketidakpastian ukur.</p>
<h4>Contoh &amp; latihan</h4><p>Jika amplitudo masukan 0,20 V dan keluaran 0,50 V pada satu frekuensi, penguatan terukur ialah 20 log₁₀(2,5) ≈ 7,96 dB. Latihan: hitung penguatan untuk rasio amplitudo 1,8.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini merupakan uji komponen dan sistem kendali bertegangan rendah; pengujian tidak menggantikan analisis kestabilan formal, kalibrasi laboratorium tersertifikasi, atau evaluasi keselamatan mesin secara lengkap.</p>
<h4>Keterkaitan</h4><p>Data ukur memvalidasi asumsi toleransi subbab A dan pembebanan subbab B, serta menyediakan pembanding praktis bagi pemeriksaan variasi plant sebesar ±20% pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum meliputi amplitudo uji terlalu besar, probe menambah beban, fase tidak dirujuk ke kanal masukan, frekuensi sapuan terlalu renggang, dan kondisi catu atau beban tidak dicatat.</p>
</details>
<details>
<summary><h3>D. Daftar periksa kesalahan umum desain lead, lag, dan lag–lead</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeriksaan keputusan desain yang sering menghasilkan margin fase, penguatan frekuensi rendah, atau respons noise yang tidak sesuai sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan daftar periksa untuk menemukan ketidaksesuaian antara spesifikasi, model plant, parameter kompensator, respons frekuensi, dan implementasi sebelum desain diterapkan pada sistem fisik.</p>
<h4>Poin bahasan</h4><p>Periksa konvensi fase, frekuensi crossover, margin fase, atenuasi lag, amplifikasi noise lead, beban aktuator, validitas pendekatan frekuensi, serta kesesuaian hasil simulasi dengan rangkaian aktual.</p>
<h4>Definisi &amp; notasi</h4><p>Lead menambah fase di sekitar rentang desain; lag meningkatkan penguatan frekuensi rendah relatif terhadap frekuensi tinggi. Lag–lead menggabungkan keduanya. (Rujukan: Dorf dan Bishop, 2022, Bab 10; Ogata, 2010, Bab 7.)</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan fungsi loop terbuka, satuan, serta tanda umpan balik benar; hitung ulang crossover dan margin, periksa puncak penguatan dan batas aktuator, lalu cocokkan respons simulasi dengan spesifikasi transien.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lag dengan β = 8, atenuasi frekuensi tinggi terhadap rendah adalah −20 log₁₀(8) ≈ −18,06 dB. Latihan: susun tiga pemeriksaan untuk memastikan atenuasi tersebut tidak menggeser crossover secara berlebihan.</p>
<h4>Batas Cakupan</h4><p>Daftar ini memeriksa kesalahan konseptual dan perhitungan kompensator klasik, bukan pembuktian kestabilan nonlinear, penanganan kendala multivariabel, atau sertifikasi keselamatan pada sistem robotik.</p>
<h4>Keterkaitan</h4><p>Daftar periksa menggabungkan konsep desain frekuensi dari bab sebelumnya dengan praktik pengujian subbab C dan analisis sensitivitas subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengejar margin fase tanpa memeriksa penguatan loop, mengabaikan amplifikasi noise oleh lead, menempatkan lag terlalu dekat crossover, serta mencampur derajat dengan radian.</p>
</details>
<details>
<summary><h3>E. Verifikasi kestabilan terhadap variasi parameter plant sebesar ±20%</h3></summary>
<p><strong>Catatan:</strong> Fokus pada uji ketahanan desain terhadap perubahan parameter plant sebesar ±20% melalui evaluasi kasus batas, tanpa mengklaim jaminan kestabilan robust umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah kompensator mempertahankan kestabilan dan kinerja yang dapat diterima ketika parameter plant berubah dalam rentang yang ditentukan, serta mengidentifikasi kasus yang paling membatasi.</p>
<h4>Poin bahasan</h4><p>Uji gain, konstanta waktu, dan parameter dominan secara terpisah maupun kombinasi; bandingkan pole, margin fase, crossover, overshoot, serta waktu tunak untuk setiap skenario.</p>
<h4>Definisi &amp; notasi</h4><p>Variasi ±20% berarti parameter nominal p diuji pada 0,8p dan 1,2p. Margin fase dan margin penguatan mengukur jarak tertentu terhadap kondisi kritis loop terbuka. (Rujukan: Nise, 2019, Bab 11; Åström dan Murray, 2021, Bab 12.)</p>
<h4>Rumus &amp; prosedur</h4><p>Buat model nominal dan kasus batas, pertahankan kompensator tetap, hitung pole loop tertutup serta respons frekuensi, lalu tandai setiap kasus yang kehilangan kestabilan atau melanggar batas kinerja.</p>
<h4>Contoh &amp; latihan</h4><p>Jika gain plant nominal 2,0, nilai uji batasnya 1,6 dan 2,4. Latihan: evaluasi tiga nilai itu dengan kompensator tetap dan catat margin fase minimum dari hasil analisis.</p>
<h4>Batas Cakupan</h4><p>Pengujian titik batas ±20% bukan bukti untuk semua ketidakpastian kontinu, dinamika tak termodelkan, variasi tundaan, atau interaksi multivariabel; batas tersebut harus sesuai asumsi fisik sistem.</p>
<h4>Keterkaitan</h4><p>Rentang komponen dari subbab A dan hasil pengukuran subbab C dapat ditambahkan sebagai variasi tambahan, sehingga model uji lebih dekat dengan perangkat yang dirakit.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah hanya mengubah gain, tidak menguji kombinasi parameter, menghitung margin dari model yang keliru, serta menyatakan desain robust tanpa mendefinisikan rentang ketidakpastian dan kriteria penerimaan.</p>
</details>
<details>
<summary><h3>F. Peta lanjutan ke kendali diskrit (Buku 77), LQR (78), dan feedforward (79)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemetaan prasyarat dan hubungan konsep menuju kendali diskrit, LQR, dan feedforward; uraian ini tidak menggantikan pembahasan teknis pada Buku 77, 78, dan 79.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca memilih jalur studi berikutnya berdasarkan kebutuhan implementasi, banyaknya variabel keadaan, keterbatasan perangkat keras, dan kebutuhan memperbaiki respons terhadap referensi atau gangguan.</p>
<h4>Poin bahasan</h4><p>Kendali diskrit menghubungkan rancangan kontinu dengan sampling dan komputasi; LQR merumuskan optimasi umpan balik keadaan; feedforward menambah aksi berbasis referensi atau model gangguan.</p>
<h4>Definisi &amp; notasi</h4><p>Periode sampling T mengubah model kontinu menjadi model waktu diskrit; LQR meminimalkan indeks kuadratik keadaan dan masukan; feedforward membentuk masukan pendahulu dari referensi. (Rujukan: Franklin, Powell, dan Emami-Naeini, 2019, Bab 5 dan 6.)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kendali diskrit, tetapkan T dan diskretkan plant; untuk LQR, tentukan matriks bobot Q dan R; untuk feedforward, turunkan pemetaan referensi berdasarkan model dan validasi terhadap galat serta gangguan.</p>
<h4>Contoh &amp; latihan</h4><p>Robot sumbu tunggal dengan pengendali analog dapat beralih ke kendali diskrit setelah periode sampling dan batas aktuator ditentukan. Latihan: jelaskan kebutuhan utama yang membedakan jalur Buku 77, 78, dan 79.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya memberi orientasi dan prasyarat; diskretisasi rinci, penyelesaian Riccati, penaksir keadaan, kompensasi gangguan, serta implementasi numerik dipelajari pada buku lanjutan terkait.</p>
<h4>Keterkaitan</h4><p>Pengalaman merancang dan menguji lead, lag, serta lag–lead menyediakan dasar membaca respons frekuensi, batas aktuator, dan kebutuhan model yang muncul pada ketiga jalur tersebut.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap feedforward menggantikan umpan balik, memilih periode sampling tanpa mempertimbangkan dinamika, atau menerapkan LQR tanpa model keadaan dan bobot yang bermakna secara fisik.</p>
</details>
</details>
