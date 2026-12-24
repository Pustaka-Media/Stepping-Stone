<h1>Pembangkit Gas dan Siklus Gabungan: GTCC</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> siklus Brayton ideal dan aktual, komponen utama PLTG (kompresor aksial, ruang bakar DLN, turbin ekspansi superalloy dan pendinginan sudu), pengaruh kondisi lingkungan, integrasi siklus gabungan gas–uap (GTCC/PLTGU) dengan HRSG dan turbin uap bottoming cycle, kinerja operasional (heat rate, ramp rate, start–stop), perbandingan Rankine versus Brayton versus GTCC, kesiapan hidrogen, sistem kontrol DCS, serta studi kasus unit di Indonesia. Motor bakar ICE berada di <em>Blueprint Buku 24</em> dan pembangkit uap PLTU berada di <em>Blueprint Buku 25</em>.</p>

<details>
<summary><h2>Bab 1: Arsitektur dan Kedudukan PLTG serta PLTGU dalam Sistem Tenaga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan pembangkit listrik tenaga gas (PLTG) dan pembangkit listrik tenaga gas dan uap (PLTGU) dalam kebutuhan operasi sistem tenaga, dari penyediaan daya cepat hingga produksi energi yang lebih efisien. Pembahasan bergerak dari peran operasional dan evolusi teknologi menuju komponen utama serta perbandingan arsitektur siklus. Parameter daya neto, heat rate, dan ramp rate digunakan untuk menghubungkan konsep desain dengan kinerja pembangkit. Uraian berlandaskan prinsip rekayasa pembangkit dan termodinamika (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Peran PLTG sebagai pembangkit pemikul beban puncak dan cadangan putar</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram kurva beban harian yang menunjukkan periode beban puncak dan kontribusi PLTG sebagai cadangan putar. Sertakan inset neraca daya sederhana antara beban, daya unit yang beroperasi, dan kapasitas cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung cadangan putar PLTG dari selisih daya maksimum tersedia dan daya operasi, serta membedakannya dari kapasitas terpasang dan kemampuan ramp.</p>
  <h4>Poin bahasan</h4><p>Cadangan putar dihitung dari kapasitas unit yang sedang tersinkron dikurangi bebannya; respons aktual dibatasi ramp rate, temperatur komponen, dan kondisi lingkungan; daya tersedia harus dibedakan dari daya yang dapat dicapai seketika.</p>
  <h4>Definisi &amp; notasi</h4><p>PLTG dapat menaikkan daya keluaran dalam waktu relatif singkat sehingga sesuai untuk memenuhi kenaikan beban puncak dan mendukung keseimbangan daya sistem. Dalam peran cadangan putar, sebagian kapasitas unit yang telah tersinkronisasi disisakan agar daya dapat dinaikkan ketika unit lain mengalami gangguan atau beban berubah (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kemampuan respons tetap dibatasi oleh ramp rate, batas temperatur komponen, dan kondisi operasi turbin; karena itu, daya terpasang tidak selalu sama dengan daya yang dapat segera disediakan. Evaluasi operasi perlu memperhitungkan kapasitas tersedia, kebutuhan cadangan, serta konsumsi bahan bakar pada beban parsial (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua unit PLTG masing-masing berkapasitas 100 MW sedang beroperasi pada 75 MW dan 80 MW. Jika kapasitas tersedia tidak dibatasi oleh kondisi lingkungan, hitung daya cadangan putar dan persentasenya terhadap kapasitas total 200 MW. Jawaban: cadangan = (100−75)+(100−80) = 45 MW, atau 22,5% dari kapasitas total.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup pengaturan frekuensi dan kriteria cadangan sistem secara menyeluruh, yang diserahkan ke bab operasi sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menetapkan fungsi operasional PLTG sebelum subbab 1.B membandingkan siklus terbuka dengan pemanfaatan panas buang dalam GTCC.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah kapasitas terpasang yang belum dibangkitkan sebagai cadangan putar, padahal unit yang belum tersinkron atau terkendala ramp tidak serta-merta siap menyuplai daya.</p>
  </details>
  <details>
  <summary><h3>B. Evolusi teknologi turbin gas dari siklus terbuka ke siklus gabungan (GTCC)</h3></summary>
  <p><strong>Catatan:</strong> Gambar skema aliran energi yang membandingkan PLTG siklus terbuka dengan GTCC, termasuk jalur gas buang menuju pemulihan panas dan jalur uap menuju turbin uap. Gunakan panah energi untuk membedakan kerja turbin gas, panas yang dipulihkan, dan rugi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perubahan alur energi dari PLTG siklus terbuka ke GTCC dan menghitung efisiensi gabungan berdasarkan masukan bahan bakar yang sama.</p>
  <h4>Poin bahasan</h4><p>Siklus terbuka membuang energi gas turbin langsung ke atmosfer; GTCC memindahkan sebagian panas gas buang ke siklus uap melalui HRSG; daya tambahan turbin uap menaikkan keluaran total tanpa pembakaran utama tambahan pada turbin gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada siklus terbuka, udara dikompresi, bahan bakar dibakar, dan gas panas diekspansikan di turbin sebelum dibuang ke atmosfer; sebagian besar energi termal gas buang belum dikonversi menjadi kerja. Siklus gabungan memanfaatkan gas buang bertemperatur tinggi dalam pemulihan panas untuk menghasilkan uap yang menggerakkan turbin uap, sehingga keluaran listrik bertambah tanpa pembakaran utama baru pada siklus uap (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara termodinamik, konfigurasi ini menggabungkan siklus Brayton dan Rankine, dengan kecocokan tingkat temperatur gas buang dan kebutuhan pemanasan air-uap memengaruhi pemanfaatan panas. Peningkatan efisiensi GTCC bergantung pada rancangan turbin gas, temperatur gas buang, dan kinerja siklus uap (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit siklus terbuka menghasilkan 100 MW dengan efisiensi 35%, lalu ditambahkan bagian siklus uap yang menghasilkan 45 MW tanpa mengubah masukan bahan bakar turbin gas. Hitung efisiensi gabungan jika masukan bahan bakar tetap. Jawaban: masukan panas = 100/0,35 = 285,7 MW; daya total = 145 MW; efisiensi gabungan = 145/285,7 = 50,8%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rinci HRSG, turbin uap, dan kondensor dibahas pada bab siklus gabungan terkait, sedangkan siklus Rankine PLTU konvensional dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Setelah peran sistem pada 1.A, subbab ini memperkenalkan alasan termodinamik penggabungan Brayton–Rankine sebelum komponen PLTG diuraikan pada 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan daya siklus uap tetapi membandingkannya dengan masukan bahan bakar turbin gas saja tanpa memastikan batas sistem dan basis efisiensi konsisten.</p>
  </details>
  <details>
  <summary><h3>C. Komponen utama PLTG: kompresor aksial, ruang bakar, dan turbin ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Buat potongan skematik PLTG yang menandai kompresor aksial, ruang bakar, turbin, poros, dan arah aliran massa. Tambahkan diagram sederhana tahapan rotor-stator kompresor serta lokasi kenaikan tekanan dan temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan fungsi kompresor aksial, ruang bakar, dan turbin serta menghitung kebutuhan daya kompresor dari laju alir massa dan kenaikan entalpi.</p>
  <h4>Poin bahasan</h4><p>Rotor dan stator kompresor menaikkan tekanan udara dengan masukan kerja poros; ruang bakar menambahkan energi kimia disertai rugi tekanan; turbin mengekspansikan gas untuk menggerakkan kompresor dan menghasilkan daya poros sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompresor aksial menaikkan tekanan udara melalui deretan sudu rotor dan stator; kerja poros yang dibutuhkan dapat dinyatakan sebagai kenaikan entalpi udara, $\Delta h_c = h_2-h_1$. Di ruang bakar, bahan bakar bereaksi dengan udara berlebih pada tekanan yang mendekati konstan, menaikkan temperatur gas menuju temperatur masuk turbin tanpa mengonsumsi seluruh oksigen (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turbin mengekspansikan gas dan menghasilkan kerja poros, sebagian besar digunakan untuk menggerakkan kompresor, sedangkan sisanya menjadi kerja keluaran generator. Keseimbangan kerja kompresor-turbin, penurunan tekanan ruang bakar, dan batas temperatur material merupakan pertimbangan utama desain (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor mengalirkan udara 50 kg/s dengan kenaikan entalpi 250 kJ/kg. Jika efisiensi mekanis poros 98%, hitung daya yang diterima kompresor dari poros. Jawaban: daya fluida = 50×250 = 12.500 kW; daya poros = 12.500/0,98 = 12,76 MW.</p>
  <h4>Batas Cakupan</h4><p>Detail desain sudu, pembakaran, dan kendali emisi tidak diturunkan di sini; pembahasan pembakaran mesin torak diserahkan ke Blueprint Buku 24 untuk ICE.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memberi landasan komponen bagi perbandingan arsitektur pada 1.D dan bagi analisis kerja kompresor-turbin pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kerja turbin tersedia bagi generator, padahal sebagian besar kerja poros diperlukan untuk menggerakkan kompresor.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan arsitektur pembangkit Rankine murni, Brayton murni, dan GTCC</h3></summary>
  <p><strong>Catatan:</strong> Sajikan tiga diagram blok sejajar untuk Rankine, Brayton, dan GTCC dengan batas sistem serta arah masukan panas, keluaran kerja, dan pembuangan panas. Tambahkan tabel ringkas yang membandingkan komponen utama dan karakteristik operasi tanpa menyatakan angka kinerja universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan efisiensi termal Rankine, Brayton, dan GTCC dengan batas sistem serta basis masukan energi yang seragam.</p>
  <h4>Poin bahasan</h4><p>Rankine mengubah panas menjadi kerja melalui siklus air-uap; Brayton memakai kompresi dan ekspansi gas; GTCC memanfaatkan gas buang Brayton untuk memasok panas ke siklus uap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembangkit Rankine murni mengubah panas menjadi uap untuk menggerakkan turbin, sedangkan Brayton murni menggunakan kompresi udara, penambahan panas, dan ekspansi gas dalam turbin gas. GTCC menggabungkan kedua arsitektur dengan memanfaatkan gas buang siklus Brayton sebagai sumber panas bagi siklus Rankine (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan yang adil memerlukan batas sistem, kondisi lingkungan, jenis bahan bakar, dan basis masukan energi yang konsisten; efisiensi termal didefinisikan sebagai $\eta_{th}=W_{net}/Q_{in}$. Pilihan konfigurasi juga ditentukan oleh waktu mulai, kebutuhan pendinginan, fleksibilitas operasi, dan ketersediaan sumber panas (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pembangkit menerima masukan panas masing-masing 300 MW: Rankine menghasilkan 120 MW neto, Brayton 135 MW neto, dan GTCC 165 MW neto. Hitung efisiensi termal tiap konfigurasi. Jawaban: Rankine = 40%, Brayton = 45%, dan GTCC = 55%.</p>
  <h4>Batas Cakupan</h4><p>Rancangan terperinci boiler PLTU dan siklus Rankine murni berada di Blueprint Buku 25, sedangkan subbab ini membatasi diri pada perbandingan arsitektur dan kinerja termal.</p>
  <h4>Keterkaitan</h4><p>Sesudah komponen PLTG pada 1.C, perbandingan ini menempatkan GTCC di antara dua siklus dasar sebelum metrik kinerja diperkenalkan pada 1.E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi berdasarkan daya bruto pada satu konfigurasi dan daya neto pada konfigurasi lain sehingga peringkat kinerjanya menyesatkan.</p>
  </details>
  <details>
  <summary><h3>E. Peta bahasan dan parameter kinerja utama (daya neto, heat rate, ramp rate)</h3></summary>
  <p><strong>Catatan:</strong> Buat infografik definisi daya bruto dan neto, heat rate, serta ramp rate beserta satuan dan persamaan ringkasnya. Sertakan peta alur bab yang menghubungkan arsitektur pembangkit, siklus Brayton, dan pemanfaatan panas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya neto, efisiensi dari heat rate, dan waktu perubahan beban berdasarkan ramp rate dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Daya neto adalah daya bruto dikurangi beban bantu; heat rate menyatakan energi bahan bakar per energi listrik keluaran; ramp rate menyatakan laju perubahan daya, umumnya dalam MW/menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya neto adalah daya listrik yang tersisa setelah pemakaian internal pembangkit dikurangkan dari daya bruto, sehingga mencerminkan keluaran yang tersedia bagi sistem. Heat rate mengukur energi bahan bakar per satuan energi listrik; pada basis nilai kalor yang konsisten, efisiensi dapat dihitung dari $\eta_{th}=3600/HR$ jika $HR$ dinyatakan dalam kJ/kWh (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ramp rate menyatakan perubahan daya per satuan waktu, lazimnya dalam MW/menit, dan menunjukkan kemampuan unit mengikuti perubahan beban. Ketiganya menghubungkan bahasan arsitektur dan siklus termodinamika dengan penilaian operasi serta kinerja aktual (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit memiliki daya bruto 120 MW dan beban bantu 5 MW, heat rate 9.500 kJ/kWh, serta ramp rate 8 MW/menit. Hitung daya neto dan efisiensi berdasarkan heat rate; tentukan waktu untuk menaikkan daya 40 MW pada ramp rate tersebut. Jawaban: daya neto = 115 MW; efisiensi = 3600/9500 = 37,9%; waktu ramp = 40/8 = 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mendefinisikan indikator kinerja, bukan prosedur uji penerimaan atau koreksi kinerja terhadap kondisi acuan, yang dibahas pada bagian evaluasi performa.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum ukuran yang dipakai untuk menilai konfigurasi pada 1.D dan menyiapkan pembaca untuk kuantifikasi kerja serta efisiensi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengubah heat rate dalam kJ/kWh menjadi efisiensi tanpa menyamakan basis nilai kalor bahan bakar atau memakai daya bruto sebagai penyebut ketika heat rate berbasis keluaran neto.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Termodinamika Siklus Brayton Ideal dan Rasio Kerja Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model siklus Brayton ideal sebagai dasar analisis termodinamika turbin gas. Asumsi udara-standar dingin digunakan untuk menurunkan hubungan antara rasio tekanan, temperatur, efisiensi termal, dan kerja neto, dengan interpretasi pada diagram P-v dan T-s. Pembahasan juga menyoroti besarnya kerja kompresor relatif terhadap kerja turbin serta pengaruh rasio tekanan terhadap kerja neto pada batas temperatur tertentu. Contoh numerik SI memperkuat penggunaan model ideal sebagai tolok ukur, bukan pengganti analisis komponen nyata (Çengel, Boles, & Kanoğlu, 2019; Nag, 2017).</p>
  <details>
  <summary><h3>A. Asumsi udara-standar dingin dan siklus Brayton terbuka versus tertutup</h3></summary>
  <p><strong>Catatan:</strong> Buat gambar perbandingan jalur massa pada siklus terbuka dan tertutup, termasuk batas sistem, pemanas, pendingin, kompresor, dan turbin. Tambahkan kotak asumsi udara-standar dingin beserta nilai acuan $c_p$ dan $k$ yang digunakan dalam contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan model udara-standar dingin dari siklus terbuka dan tertutup serta menghitung perubahan entalpi dengan kalor jenis konstan.</p>
  <h4>Poin bahasan</h4><p>Model udara-standar mengganti pembakaran dan pembuangan dengan penambahan serta pelepasan panas; udara-standar dingin menganggap kalor jenis tetap pada nilai suhu acuan; siklus terbuka mengambil udara atmosfer, sedangkan siklus tertutup mengedarkan fluida kerja yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam model udara-standar, udara diperlakukan sebagai fluida kerja yang tetap bersirkulasi; proses pembakaran diganti dengan penambahan panas eksternal dan pembuangan panas. Asumsi udara-standar dingin menambahkan pendekatan bahwa kalor jenis dan konstanta gas bernilai konstan pada temperatur acuan, misalnya $c_p\approx1,004$ kJ/(kg·K) dan $k\approx1,4$ (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus terbuka aktual mengambil udara atmosfer dan membuang gas buang ke lingkungan, sedangkan siklus tertutup mengalirkan fluida kerja berulang melalui pemanas dan pendingin. Model ideal memudahkan perhitungan, tetapi mengabaikan perubahan sifat terhadap temperatur, pembakaran, penurunan tekanan, dan ketakidealan komponen (Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara dengan massa 2 kg dan kenaikan temperatur 300 K, hitung perubahan entalpi dengan asumsi $c_p=1,004$ kJ/(kg·K). Jawaban: $\Delta H=mc_p\Delta T=2×1,004×300=602,4$ kJ.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak memasukkan komposisi produk pembakaran, variasi kalor jenis, atau rugi komponen aktual; aspek tersebut dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menetapkan idealisasi dan jenis siklus sebelum empat proses Brayton pada diagram P-v dan T-s dibahas di 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan asumsi udara-standar dingin dengan pernyataan bahwa mesin nyata memakai udara yang sama secara tertutup, padahal asumsi model dan konfigurasi aliran adalah hal berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Empat proses dasar siklus Brayton pada diagram P-v dan T-s</h3></summary>
  <p><strong>Catatan:</strong> Gambar diagram T-s dan P-v dengan penomoran keadaan 1–4 yang sama dan arah siklus searah jarum jam. Tandai proses isentropik, proses tekanan konstan, serta area penambahan dan pembuangan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi empat proses siklus Brayton ideal pada diagram P-v dan T-s serta menghitung panas masuk, panas keluar, dan kerja neto spesifik.</p>
  <h4>Poin bahasan</h4><p>Proses 1–2 adalah kompresi isentropik; proses 2–3 penambahan panas pada tekanan tinggi konstan; proses 3–4 ekspansi isentropik; proses 4–1 pembuangan panas pada tekanan rendah konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus Brayton ideal terdiri atas kompresi isentropik 1–2, penambahan panas pada tekanan konstan 2–3, ekspansi isentropik 3–4, dan pembuangan panas pada tekanan konstan 4–1. Pada diagram T-s, proses isentropik ideal ditampilkan sebagai garis vertikal, sedangkan proses tekanan konstan mengubah entropi seiring perubahan temperatur (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada diagram P-v, kedua proses tekanan konstan berada pada tingkat tekanan tinggi dan rendah, sementara kompresi dan ekspansi menghubungkan keduanya. Panas dan kerja spesifik dapat dihitung sebagai $q_{in}=c_p(T_3-T_2)$, $q_{out}=c_p(T_4-T_1)$, dan $w_{net}=q_{in}-q_{out}$ (Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk siklus ideal dengan $c_p=1,004$ kJ/(kg·K), $T_1=300$ K, $T_2=500$ K, $T_3=1200$ K, dan $T_4=720$ K, hitung panas masuk, panas keluar, dan kerja neto spesifik. Jawaban: $q_{in}=702,8$ kJ/kg; $q_{out}=421,7$ kJ/kg; $w_{net}=281,1$ kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada siklus ideal dengan proses isentropik dan kalor jenis konstan; efisiensi komponen dan rugi tekanan dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Dengan asumsi udara-standar dari 2.A, subbab ini membentuk neraca energi yang diperlukan untuk menurunkan efisiensi sebagai fungsi rasio tekanan pada 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah panas masuk dan panas keluar atau menganggap proses 2–3 dan 4–1 berlangsung pada volume konstan, bukan tekanan konstan.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan efisiensi termal ideal sebagai fungsi rasio tekanan dan k</h3></summary>
  <p><strong>Catatan:</strong> Sajikan penurunan persamaan efisiensi dari rasio panas menuju bentuk fungsi $r_p$ dan $k$ dalam alur yang mudah diikuti. Buat grafik $\eta_{th}$ terhadap $r_p$ untuk beberapa nilai $k$, dengan sumbu dan rentang parameter yang dinyatakan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan ηth = 1 − 1/rp^((k−1)/k) dari relasi isentropik dan menghitung efisiensi Brayton ideal untuk nilai rp dan k tertentu.</p>
  <h4>Poin bahasan</h4><p>Rasio tekanan didefinisikan sebagai tekanan tinggi dibagi tekanan rendah; relasi temperatur isentropik memakai pangkat (k−1)/k; hasil efisiensi ideal berlaku untuk kalor jenis konstan dan tekanan konstan selama penambahan serta pembuangan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kompresor dan turbin isentropik dengan tekanan tinggi dan rendah yang sama, hubungan temperatur ideal mengikuti $T_2/T_1=T_3/T_4=r_p^{(k-1)/k}$, dengan $r_p=P_2/P_1$. Efisiensi termal adalah perbandingan kerja neto dengan panas masuk, $\eta_{th}=1-q_{out}/q_{in}$ (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan kalor jenis konstan dan tekanan konstan selama pemanasan serta pendinginan, substitusi hubungan isentropik menghasilkan $\eta_{th}=1-1/r_p^{(k-1)/k}$. Hasil ini menunjukkan efisiensi ideal meningkat terhadap rasio tekanan untuk $k$ tetap, tetapi tidak memasukkan batas temperatur, efisiensi komponen, atau rugi tekanan pembangkit nyata (Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung efisiensi termal ideal siklus Brayton udara-standar dingin untuk $r_p=10$ dan $k=1,4$. Jawaban: $\eta_{th}=1-10^{-0,2857}=0,482$, atau sekitar 48,2%.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh efisiensi isentropik komponen, rugi tekanan, dan kalor jenis berubah terhadap temperatur tidak termasuk dalam penurunan ideal ini dan dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Persamaan yang diturunkan dari proses 2.B menjadi acuan untuk menilai kebutuhan kerja kompresor pada 2.D dan pengaruh pemilihan rasio tekanan pada 2.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rasio tekanan sebagai P rendah/P tinggi atau menghilangkan pangkat (k−1)/k sehingga efisiensi yang dihitung tidak sesuai relasi isentropik.</p>
  </details>
  <details>
  <summary><h3>D. Konsep rasio kerja balik (back-work ratio) yang tinggi pada turbin gas</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram batang kerja turbin, kerja kompresor, dan kerja neto pada basis kJ/kg yang sama. Beri anotasi rasio kerja balik dan jelaskan secara visual bahwa kerja kompresor merupakan pemakaian internal siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio kerja balik wc/wt dan kerja neto Brayton dari kerja spesifik kompresor dan turbin.</p>
  <h4>Poin bahasan</h4><p>Rasio kerja balik menyatakan bagian kerja turbin yang diserap kompresor; kerja neto spesifik adalah wt dikurangi wc; perubahan kerja kompresor langsung memengaruhi daya poros yang tersisa untuk generator.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kerja balik didefinisikan sebagai kerja kompresor dibagi kerja turbin, $r_{bw}=w_c/w_t$. Pada siklus Brayton ideal, $w_c=c_p(T_2-T_1)$ dan $w_t=c_p(T_3-T_4)$; perbandingan tersebut menunjukkan bagian kerja turbin yang dikonsumsi untuk menggerakkan kompresor (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio ini dapat cukup besar karena kompresor harus menaikkan tekanan seluruh aliran udara, sehingga kerja neto poros jauh lebih kecil daripada kerja turbin bruto. Karena itu, perubahan kecil pada efisiensi kompresor atau turbin dapat berdampak nyata pada daya neto PLTG (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin menghasilkan kerja spesifik 500 kJ/kg dan kompresor memerlukan 300 kJ/kg. Hitung rasio kerja balik dan kerja neto spesifik. Jawaban: $r_{bw}=300/500=0,60$ atau 60%; $w_{net}=500-300=200$ kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menilai pembagian kerja poros pada siklus Brayton, bukan analisis mekanis transmisi, generator, atau kebutuhan daya bantu pembangkit.</p>
  <h4>Keterkaitan</h4><p>Setelah efisiensi ideal diturunkan pada 2.C, rasio kerja balik menjelaskan mengapa daya neto jauh lebih kecil daripada kerja turbin sebelum optimasi pada 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio kerja balik sebagai kerja turbin dibagi kerja kompresor atau melaporkan persentasenya sebagai efisiensi termal siklus.</p>
  </details>
  <details>
  <summary><h3>E. Rasio tekanan optimum untuk kerja neto maksimum pada batas TIT tetap</h3></summary>
  <p><strong>Catatan:</strong> Buat grafik kerja neto spesifik terhadap $r_p$ pada $T_1$ dan $T_3$ tetap, serta tandai puncak kurva dan $r_{p,opt}$. Tambahkan skema segitiga temperatur yang menjelaskan kondisi $T_2=\sqrt{T_1T_3}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan dan menggunakan rasio tekanan optimum untuk memaksimumkan kerja neto siklus Brayton ideal pada T1, T3, dan k tetap.</p>
  <h4>Poin bahasan</h4><p>Temperatur masuk kompresor dan temperatur masuk turbin ditahan tetap; optimum diperoleh dengan menyamakan temperatur keluar kompresor dan keluar turbin; rasio tekanan optimum ideal adalah (T3/T1)^(k/[2(k−1)]).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk siklus Brayton ideal dengan $T_1$, temperatur masuk turbin $T_3$, dan $k$ tetap, kerja neto spesifik dapat ditulis sebagai selisih kenaikan entalpi turbin dan kerja kompresor. Kondisi maksimum diperoleh saat temperatur keluar kompresor memenuhi $T_2=\sqrt{T_1T_3}$; hasil ini mengasumsikan proses isentropik dan $c_p$ konstan (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan relasi $T_2/T_1=r_p^{(k-1)/k}$, rasio tekanan optimum menjadi $r_{p,opt}=(T_3/T_1)^{k/[2(k-1)]}$. Nilai optimum ini memaksimumkan kerja neto pada batas temperatur yang ditetapkan dan tidak selalu sama dengan rasio tekanan yang memaksimumkan efisiensi atau kinerja instalasi nyata (Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan rasio tekanan optimum untuk $T_1=300$ K, $T_3=1400$ K, dan $k=1,4$, menggunakan persamaan ideal. Jawaban: $r_{p,opt}=(1400/300)^{1,75}\approx14,8$; temperatur keluar kompresor optimum sekitar $\sqrt{300×1400}=648$ K.</p>
  <h4>Batas Cakupan</h4><p>Optimum ini tidak mencakup batas temperatur material, efisiensi komponen, rugi tekanan, atau optimasi efisiensi termal pembangkit nyata.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan relasi isentropik dari 2.C dan konsep kerja balik dari 2.D sebelum prosedur hitung lengkap pada 2.F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio tekanan yang memaksimumkan kerja neto juga pasti memaksimumkan efisiensi termal atau menjadi setelan optimum turbin gas aktual.</p>
  </details>
  <details>
  <summary><h3>F. Contoh perhitungan numerik siklus Brayton ideal dengan data SI</h3></summary>
  <p><strong>Catatan:</strong> Susun tabel keadaan 1–4 berisi tekanan relatif, temperatur dalam K, dan entalpi spesifik dalam kJ/kg untuk contoh numerik. Sertakan diagram T-s yang konsisten dengan data dan kotak pemeriksaan satuan untuk panas, kerja, dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung T2, T4, kerja kompresor, kerja turbin, kerja neto, dan efisiensi siklus Brayton ideal dari data SI secara berurutan.</p>
  <h4>Poin bahasan</h4><p>T2 diperoleh dari kompresi isentropik dengan rp; T4 ditentukan dari ekspansi isentropik dengan rasio tekanan yang sama; kerja dan panas spesifik dihitung memakai cp dalam kJ/(kg·K), lalu efisiensi diperoleh dari kerja neto dibagi panas masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh siklus ideal dihitung berurutan mulai dari tekanan dan temperatur masuk kompresor, rasio tekanan, lalu keadaan keluar kompresor melalui relasi isentropik. Temperatur keluar turbin ditentukan dengan relasi ekspansi isentropik pada rasio tekanan yang sama, setelah temperatur masuk turbin ditetapkan (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $c_p$ konstan, kerja kompresor dan turbin, panas masuk, kerja neto, serta efisiensi dapat dihitung per satuan massa dalam kJ/kg dan tanpa dimensi. Hasil ideal berfungsi sebagai pembanding analitis; pembangkit nyata memerlukan koreksi efisiensi isentropik, penurunan tekanan, dan sifat gas yang berubah terhadap temperatur (Çengel, Boles, & Kanoğlu, 2019; Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $T_1=300$ K, $T_3=1400$ K, $r_p=8$, $k=1,4$, dan $c_p=1,004$ kJ/(kg·K), hitung $T_2$, $T_4$, kerja neto spesifik, dan efisiensi ideal. Jawaban: $T_2\approx543$ K; $T_4\approx773$ K; $w_{net}=c_p[(1400-773)-(543-300)]\approx385$ kJ/kg; $q_{in}\approx860$ kJ/kg; $\eta_{th}\approx44,7\%$.</p>
  <h4>Batas Cakupan</h4><p>Contoh numerik ini tidak memasukkan laju alir massa, efisiensi komponen, bahan bakar, atau rugi tekanan; penerapan aktual dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan persamaan proses 2.B, efisiensi 2.C, rasio kerja balik 2.D, dan pengaruh rp yang dibahas pada 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan absolut untuk satu keadaan dan tekanan ukur untuk keadaan lain, atau mencampur cp dalam kJ/(kg·K) dengan energi dalam joule tanpa konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ketidakidealan dan Analisis Siklus Brayton Aktual</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan analisis siklus Brayton dari model ideal menuju kondisi operasi turbin gas yang nyata. Pembahasan bergerak dari efisiensi komponen dan rugi tekanan ke perubahan sifat termodinamika gas, kebutuhan bahan bakar, serta pengaruh pendinginan sudu. Analisis eksergi digunakan untuk mengurutkan sumber ireversibilitas dan menilai peluang peningkatan kinerja. Materi ini relevan untuk evaluasi data operasi, perhitungan kinerja, dan identifikasi prioritas perbaikan pembangkit.</p>
  <details>
  <summary><h3>A. Efisiensi isentropik kompresor dan turbin pada operasi riil</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram $T$–$s$ yang membandingkan lintasan kompresi dan ekspansi isentropik dengan lintasan aktual. Tandai keadaan 1, 2s, 2, 3, 4s, dan 4, serta tunjukkan arah perubahan entropi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung temperatur keluar aktual kompresor dan turbin dari efisiensi isentropik serta keadaan isentropik pembanding pada tekanan keluar yang sama.</p>
  <h4>Poin bahasan</h4><p>Efisiensi kompresor membandingkan kenaikan entalpi isentropik dengan kenaikan aktual; efisiensi turbin membandingkan penurunan entalpi aktual dengan penurunan isentropik; ketidakidealan kompresor menaikkan temperatur keluar dan kebutuhan kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi isentropik membandingkan perubahan entalpi aktual dengan perubahan entalpi ideal pada tekanan keluar yang sama; untuk kompresor, $\eta_c=(h_{2s}-h_1)/(h_2-h_1)$, sedangkan untuk turbin, $\eta_t=(h_3-h_4)/(h_3-h_{4s})$. Nilai efisiensi di bawah satu mencerminkan gesekan, separasi aliran, kebocoran, dan ketidakseragaman kecepatan di dalam komponen (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pendekatan gas ideal berkalor jenis konstan, temperatur ideal diperoleh dari $T_{2s}/T_1=r_p^{(k-1)/k}$, lalu temperatur aktual ditentukan menggunakan efisiensi komponen. Kenaikan temperatur aktual kompresor memperbesar kerja kompresor dan dapat menurunkan kerja bersih serta $\eta_{th}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara masuk kompresor pada 288 K dan dikompresi dengan $r_p=10$, $k=1{,}4$, serta $\eta_c=0{,}86$. Dengan $T_{2s}=288(10)^{0{,}2857}=557$ K, hitung temperatur keluar aktual; jawaban sekitar 601 K.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengisolasi ketidakidealan kompresor dan turbin, sedangkan rugi tekanan jaringan aliran dibahas terpisah pada 3.B.</p>
  <h4>Keterkaitan</h4><p>Setelah hasil ideal Bab 2, subbab ini mengubah keadaan isentropik acuan menjadi prediksi komponen aktual sebelum tekanan antar-keadaan diperinci pada 3.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai bentuk persamaan efisiensi turbin untuk kompresor sehingga temperatur aktual kompresor justru diprediksi lebih rendah daripada temperatur isentropiknya.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh rugi tekanan pada saluran masuk, ruang bakar, dan gas buang</h3></summary>
  <p><strong>Catatan:</strong> Buat skema kompresor–ruang bakar–turbin–saluran buang dengan tekanan di setiap antarmuka dan panah penurunan tekanan. Sertakan grafik batang kecil yang membandingkan rasio ekspansi ideal dan aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan tekanan aktual masuk turbin setelah rugi ruang bakar dan menghitung rasio ekspansi turbin dari tekanan aktual masuk serta keluar.</p>
  <h4>Poin bahasan</h4><p>Rugi tekanan kompresor-masuk, ruang bakar, penukar kalor, dan saluran buang menurunkan tekanan yang tersedia; rasio ekspansi harus memakai tekanan masuk dan keluar turbin aktual; tekanan keluar turbin yang melebihi atmosfer dapat mencerminkan rugi saluran buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi tekanan menyebabkan tekanan aktual di sisi masuk turbin lebih rendah daripada tekanan keluar kompresor, sehingga rasio ekspansi turbin dan kerja spesifiknya berkurang. Penurunan tekanan juga dapat mengubah kondisi operasi kompresor dan mempersempit margin terhadap surge, terutama ketika sistem masuk tersumbat atau kondisi lingkungan berubah (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ruang bakar mengalami rugi tekanan akibat hambatan aliran, pencampuran, dan stabilisasi api; saluran buang serta penukar kalor juga menambah tahanan aliran. Neraca siklus perlu memakai tekanan pada setiap keadaan, bukan mengasumsikan tekanan konstan sepanjang proses penambahan dan pembuangan kalor.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan keluar kompresor 10,0 bar, rugi ruang bakar 0,35 bar, dan tekanan gas buang setelah turbin (keluaran turbin) 1,10 bar. Hitung rasio ekspansi turbin aktual; $r_{t}=9{,}65/1{,}10\approx8{,}77$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada neraca tekanan siklus, bukan pemodelan rinci aerodinamika ruang bakar atau saluran, yang diserahkan ke pembahasan desain komponen.</p>
  <h4>Keterkaitan</h4><p>Setelah efisiensi komponen pada 3.A, subbab ini menetapkan tekanan aktual untuk perhitungan temperatur dan kerja sebelum pengaruh kalor jenis dibahas pada 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan keluar kompresor sebagai tekanan masuk turbin tanpa mengurangkan rugi ruang bakar, sehingga rasio ekspansi dan kerja turbin terhitung terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Variasi panas jenis udara dan gas pembakaran terhadap temperatur tinggi</h3></summary>
  <p><strong>Catatan:</strong> Sajikan grafik $c_p$ terhadap temperatur untuk udara dan gas pembakaran secara skematis, dengan keterangan bahwa kurva bersifat ilustratif. Tambahkan tabel ringkas perbandingan hasil $\Delta h$ memakai $c_p$ konstan dan $c_p$ rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan entalpi udara atau gas pembakaran dengan kalor jenis rata-rata atau integrasi cp(T) pada rentang temperatur yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Kalor jenis gas meningkat terhadap temperatur; entalpi ditentukan dari integral cp(T) dT atau pendekatan kalor jenis rata-rata; komposisi gas pembakaran membuat sifat termodinamiknya berbeda dari udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada temperatur tinggi, panas jenis gas berubah terhadap temperatur sehingga asumsi $c_p$ konstan dapat menghasilkan perkiraan perubahan entalpi yang menyimpang. Perhitungan yang lebih akurat memakai $\Delta h=\int_{T_1}^{T_2}c_p(T)\,dT$ dan hubungan entropi yang konsisten dengan sifat termal tersebut (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gas hasil pembakaran juga berbeda komposisinya dari udara, sehingga nilai $c_p$ dan konstanta gasnya tidak selalu sama. Penggunaan nilai rata-rata $c_p$ dapat menjadi pendekatan praktis apabila rentang temperatur dan komposisi dinyatakan dengan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara yang dipanaskan dari 300 K ke 1400 K, gunakan $c_{p,avg}=1{,}15$ kJ/(kg·K). Hitung kenaikan entalpinya; $\Delta h=1{,}15(1400-300)=1265$ kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas koreksi sifat termodinamika aliran gas, bukan kesetimbangan kimia pembakaran atau kinetika reaksi bahan bakar, yang berada di pembahasan ruang bakar.</p>
  <h4>Keterkaitan</h4><p>Rugi tekanan pada 3.B menentukan keadaan masuk perhitungan; variasi entalpi pada subbab ini kemudian meningkatkan ketelitian neraca bahan bakar dan sudu pendingin pada 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai cp udara pada seluruh rentang suhu tinggi untuk gas pembakaran, lalu menganggap hasil entalpinya setara dengan perhitungan sifat gas aktual.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh rasio massa bahan bakar-udara dan kebocoran pendinginan sudu</h3></summary>
  <p><strong>Catatan:</strong> Buat potongan skematis ruang bakar dan turbin yang menunjukkan aliran udara utama, bahan bakar, udara pendingin sudu, dan titik pencampuran. Tambahkan diagram batang laju massa relatif untuk memperjelas neraca massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio bahan bakar-udara dari neraca energi ruang bakar dan menjelaskan pengaruh udara pendingin sudu terhadap aliran gas turbin.</p>
  <h4>Poin bahasan</h4><p>Rasio f adalah laju massa bahan bakar dibagi laju massa udara pembakaran; neraca ruang bakar melibatkan kenaikan entalpi, LHV, dan efisiensi pembakaran; udara pendingin diambil dari kompresor lalu bercampur dengan gas panas di turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio bahan bakar-udara $f=\dot m_f/\dot m_a$ ditentukan oleh kenaikan entalpi aliran di ruang bakar, nilai kalor bawah bahan bakar, serta efisiensi pembakaran. Dalam pendekatan sederhana, neraca energi ruang bakar dapat ditulis $h_2+f\eta_b LHV=(1+f)h_3$, dengan mengabaikan kehilangan panas ke lingkungan (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagian udara kompresor dialirkan untuk mendinginkan sudu turbin; aliran ini mengurangi massa udara yang tersedia untuk pembakaran dan bercampur kembali dengan gas panas di bagian turbin. Distribusi udara pendingin dan lokasi pencampuran memengaruhi temperatur lokal, kerja turbin, serta umur sudu.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan $T_2=700$ K, $T_3=1400$ K, $c_p=1{,}05$ kJ/(kg·K), $LHV=50{,}000$ kJ/kg, dan $\eta_b=0{,}99$. Dari neraca energi tersebut, hitung $f$; hasilnya $f=1{,}05(700)/(0{,}99(50{,}000)-1{,}05(1400))\approx0{,}0153$ kg bahan bakar/kg udara.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan sederhana tidak memodelkan distribusi pendinginan tiap baris sudu atau kimia pembakaran rinci; aspek siklus mesin pembakaran dalam diserahkan ke Blueprint Buku 24 untuk ICE.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai sifat gas bergantung temperatur dari 3.C untuk memperbaiki neraca ruang bakar dan menyiapkan identifikasi kehilangan kerja pada 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan HHV saat persamaan dan data bahan bakar berbasis LHV, atau menghitung udara pendingin seolah-olah seluruhnya ikut bereaksi di ruang bakar.</p>
  </details>
  <details>
  <summary><h3>E. Analisis eksergi untuk mengidentifikasi sumber ireversibilitas terbesar</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram aliran eksergi dengan kotak komponen utama dan panah kehancuran eksergi pada tiap komponen. Sediakan tabel untuk memasukkan nilai $\dot E_D$ dan persentasenya terhadap total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kehancuran eksergi komponen dari laju pembangkitan entropi dan mengurutkan komponen berdasarkan kehilangan potensi kerja.</p>
  <h4>Poin bahasan</h4><p>Kehancuran eksergi mengikuti laju Gouy–Stodola, ĖD = T0 Ṡgen; temperatur lingkungan menjadi acuan eksergi; penerapan neraca per komponen dapat mengungkap kontribusi ruang bakar, kompresor, turbin, dan penukar kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis eksergi menilai kemampuan aliran menghasilkan kerja relatif terhadap lingkungan acuan yang ditentukan oleh temperatur dan tekanan lingkungan. Kehancuran eksergi akibat ireversibilitas diberikan oleh hubungan Gouy–Stodola, $\dot E_D=T_0\dot S_{gen}$, dengan $T_0$ dalam K dan laju pembangkitan entropi dalam kW/K (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca eksergi dapat diterapkan terpisah pada kompresor, ruang bakar, turbin, dan penukar kalor untuk menunjukkan lokasi kehilangan potensi kerja terbesar. Ruang bakar sering memiliki kehancuran eksergi besar karena pembakaran dan perpindahan kalor dengan beda temperatur terbatas, tetapi urutan aktual harus ditentukan dari data dan kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah komponen beroperasi dengan $T_0=300$ K dan membangkitkan entropi $\dot S_{gen}=0{,}12$ kW/K. Hitung laju kehancuran eksergi; $\dot E_D=300(0{,}12)=36$ kW.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mencakup analisis ekonomi eksergi atau optimasi biaya; penerapan pada siklus uap PLTU Rankine dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Dengan keadaan aktual dan neraca energi dari 3.A–3.D, analisis ini mengidentifikasi lokasi ireversibilitas yang paling layak diprioritaskan dalam perbaikan siklus.</p>
  <h4>Kesalahan umum</h4><p>Memakai temperatur komponen sebagai T0 dalam persamaan kehancuran eksergi, padahal T0 harus merupakan temperatur lingkungan acuan yang konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Modifikasi Siklus Turbin Gas: Regenerasi, Intercooling, dan Reheat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas modifikasi siklus turbin gas yang mengubah perpindahan kalor dan pembagian proses kompresi maupun ekspansi. Regenerasi memanfaatkan kalor buang, intercooling menurunkan kerja kompresor, sedangkan reheat meningkatkan kerja turbin dengan menambah kalor antartahap. Kombinasi modifikasi dianalisis dengan memperhatikan batas termodinamika dan pengaruhnya terhadap efisiensi serta kerja spesifik. Penilaian teknis dilengkapi pertimbangan rugi tekanan, kompleksitas, dan kelayakan ekonomi penukar kalor.</p>
  <details>
  <summary><h3>A. Prinsip regenerasi (rekuperasi) dan definisi efektivitas regenerator</h3></summary>
  <p><strong>Catatan:</strong> Buat skema regenerator arus berlawanan dengan penandaan sisi panas dan dingin serta temperatur masuk-keluar. Sertakan diagram $T$–$x$ yang menunjukkan perbedaan temperatur terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efektivitas regenerator dari perubahan entalpi aliran udara bertekanan dan gas buang serta menjelaskan pengaruhnya terhadap kebutuhan bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Perpindahan kalor gas buang ke udara keluar kompresor; efektivitas berdasarkan kenaikan entalpi aktual dan maksimum; pengurangan kalor yang harus ditambahkan di ruang bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Regenerator memindahkan kalor dari gas buang turbin ke udara bertekanan yang keluar dari kompresor sebelum udara memasuki ruang bakar. Pemanasan awal ini mengurangi kebutuhan bahan bakar untuk mencapai temperatur masuk turbin yang ditentukan, tetapi tidak menambah kerja turbin secara langsung (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efektivitas regenerator didefinisikan sebagai rasio kenaikan entalpi aktual aliran dingin terhadap kenaikan maksimum yang mungkin, yakni $\varepsilon=(h_{c,out}-h_{c,in})/(h_{h,in}-h_{c,in})$ untuk laju kapasitas kalor yang sesuai. Regenerasi bermanfaat ketika temperatur gas buang turbin melebihi temperatur keluar kompresor; perbedaan temperatur terminal dan rugi tekanan membatasi pemulihan kalor.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara keluar kompresor pada 500 K, gas buang masuk regenerator pada 900 K, dan udara keluar regenerator pada 780 K. Dengan laju kapasitas kalor sama, hitung efektivitas; $\varepsilon=(780-500)/(900-500)=0{,}70$ atau 70%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini tidak mencakup desain mekanis regenerator atau analisis rinci susunan permukaan perpindahan kalor, yang dibahas pada bagian penukar kalor.</p>
  <h4>Keterkaitan</h4><p>Konsep ini menggunakan keadaan udara keluar kompresor dan gas buang turbin dari analisis siklus Brayton, lalu menjadi dasar evaluasi kombinasi regenerasi dengan intercooling dan reheat pada Subbab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selisih temperatur sebagai pengganti selisih entalpi tanpa memastikan kapasitas kalor kedua aliran sama dapat menghasilkan efektivitas yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Pendinginan antara (intercooling) bertingkat untuk menekan kerja kompresor</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan dua tahap kompresor dengan intercooler dan penurunan temperatur antartahap. Tambahkan grafik tekanan terhadap volume spesifik yang membandingkan kompresi satu tahap dan bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan pembagian rasio tekanan optimum pada kompresi dua tahap berpendinginan sempurna dan menghitung kerja kompresor ideal total.</p>
  <h4>Poin bahasan</h4><p>Pendinginan udara di antara tahap kompresor; rasio tekanan tahap optimum mendekati akar kuadrat rasio total; pengurangan kerja akibat penurunan temperatur masuk tahap berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Intercooling membagi kompresi menjadi beberapa tahap dan mendinginkan udara di antara tahap-tahap tersebut, sehingga temperatur masuk kompresor berikutnya turun. Pada kompresi ideal dengan pendinginan sempurna kembali ke temperatur awal, kerja total dapat berkurang dibandingkan kompresi satu tahap dengan rasio tekanan total yang sama (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua tahap dengan rasio tekanan optimum yang sama, pembagian idealnya memberi rasio tiap tahap mendekati akar kuadrat rasio tekanan total, dengan asumsi sifat gas dan efisiensi tahap seragam. Penukar kalor intercooler menimbulkan rugi tekanan dan memerlukan sistem pembuangan kalor, sehingga pengurangan kerja kompresor tidak otomatis meningkatkan efisiensi termal seluruh siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara pada 300 K dikompresi dengan rasio total 9 dalam dua tahap berpendinginan sempurna, dengan $k=1{,}4$ dan $c_p=1{,}005$ kJ/(kg·K). Untuk rasio 3 per tahap, kerja ideal total adalah $2c_pT[(3)^{0{,}2857}-1]\approx223$ kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada kerja kompresi dan tidak menghitung desain intercooler, daya pompa, atau integrasi rinci dengan siklus uap pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Intercooling mengubah keadaan udara keluar kompresor yang menjadi masukan bagi regenerasi pada Subbab 4.A dan kombinasi modifikasi siklus pada Subbab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pembagian rasio tekanan yang sama sebagai kondisi optimum tanpa menyatakan asumsi pendinginan sempurna dan sifat gas seragam dapat menyesatkan.</p>
  </details>
  <details>
  <summary><h3>C. Pemanasan ulang (reheat) untuk meningkatkan keluaran kerja spesifik turbin</h3></summary>
  <p><strong>Catatan:</strong> Buat skema dua turbin dengan ruang bakar ulang di antaranya, lengkap dengan tekanan dan temperatur keadaan. Tampilkan lintasan ekspansi dan pemanasan ulang pada diagram $T$–$s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung temperatur keluar tiap tahap ekspansi ideal dan membandingkan kenaikan kerja turbin akibat reheat dengan tambahan kalor yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Ekspansi dibagi oleh tekanan antara; pemanasan ulang menaikkan temperatur masuk turbin tahap berikutnya; kerja turbin bertambah tetapi temperatur gas buang dan kebutuhan bahan bakar juga dapat meningkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Reheat membagi ekspansi turbin menjadi beberapa tahap dan menambahkan kalor di antara tahap-tahap tersebut pada tekanan antara yang ditentukan. Peningkatan temperatur masuk tahap ekspansi berikutnya menaikkan entalpi yang tersedia untuk menghasilkan kerja, sehingga kerja spesifik turbin dapat meningkat (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan kalor itu juga dapat menaikkan temperatur buang dan kebutuhan bahan bakar, sehingga kenaikan kerja turbin belum tentu meningkatkan efisiensi termal siklus. Pada analisis ideal, temperatur masuk turbin ulang, rasio tekanan tiap tahap, dan efisiensi pembakaran menjadi variabel penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Gas dengan $c_p=1{,}11$ kJ/(kg·K) mengalami dua ekspansi ideal bertekanan sama, masing-masing dengan rasio 4 dan temperatur masuk tiap tahap 1400 K; gunakan $k=1{,}33$. Temperatur keluar tiap tahap sekitar $1400/4^{0{,}2481} = 1400/1{,}4105 \approx 992{,}6$ K, sehingga kerja turbin total sekitar $2(1{,}11)(1400-992{,}6) \approx 904{,}4$ kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rancangan ruang bakar ulang, batas temperatur material sudu, atau karakteristik pembakaran yang dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Hasil ekspansi bertahap menentukan temperatur gas buang yang dapat dimanfaatkan regenerator pada Subbab 4.A dan memengaruhi penilaian gabungan modifikasi siklus pada Subbab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan kerja turbin akibat reheat otomatis menaikkan efisiensi termal tanpa memperhitungkan kalor tambahan bahan bakar merupakan kesalahan analisis siklus.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi intercooling, reheat, dan regenerasi pada siklus Ericsson batas</h3></summary>
  <p><strong>Catatan:</strong> Sajikan skema konseptual rangkaian intercooling, pemanasan ulang, dan regenerasi, serta diagram $T$–$s$ siklus Ericsson ideal. Bedakan dengan warna lintasan isotermal dan regenerasi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi batas siklus Ericsson reversibel dari temperatur sumber panas dan lingkungan serta mengidentifikasi fungsi ideal regenerasi.</p>
  <h4>Poin bahasan</h4><p>Kompresi dan ekspansi isotermal sebagai batas reversibel; regenerasi internal untuk memulihkan kalor; efisiensi maksimum ditentukan oleh batas Carnot antara dua temperatur reservoir.</p>
  <h4>Definisi &amp; notasi</h4><p>Intercooling, reheat, dan regenerasi dapat dikombinasikan untuk menurunkan kerja kompresi, menaikkan kerja ekspansi, dan memanfaatkan kalor buang. Dalam batas ideal, kompresi dan ekspansi isotermal yang direalisasikan melalui tahapan sangat banyak dengan perpindahan kalor reversibel mengarah pada siklus Ericsson (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Regenerasi ideal memungkinkan kalor yang dilepas selama pendinginan internal dipulihkan untuk pemanasan, sehingga efisiensi siklus reversibel dibatasi oleh efisiensi Carnot antara temperatur sumber dan lingkungan. Siklus turbin gas nyata hanya mendekati perilaku tersebut karena jumlah tahap terbatas, beda temperatur penukar kalor, rugi tekanan, dan irreversibilitas komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk siklus reversibel antara sumber panas 1400 K dan lingkungan 300 K, hitung batas efisiensi Carnot yang juga menjadi batas siklus Ericsson ideal; $\eta_{max}=1-300/1400\approx0{,}786$, atau 78,6%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menetapkan batas termodinamika ideal, bukan kinerja unit GTCC nyata atau siklus Rankine yang menjadi cakupan Buku 25.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan dampak intercooling pada Subbab 4.B, reheat pada Subbab 4.C, dan regenerasi pada Subbab 4.A sebagai pembanding batas ideal.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan temperatur masuk turbin sebagai temperatur reservoir panas tanpa memeriksa definisi temperatur sumber dapat membuat efisiensi batas Carnot tidak mewakili sistem yang dianalisis.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan ekonomi dan penurunan tekanan akibat penambahan penukar kalor</h3></summary>
  <p><strong>Catatan:</strong> Buat bagan alir yang menandai rugi tekanan pada sisi panas dan dingin penukar kalor, disertai tabel perbandingan konfigurasi tanpa dan dengan penukar kalor. Sertakan grafik konseptual penghematan bahan bakar terhadap biaya investasi untuk menunjukkan kompromi ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung dampak rugi tekanan penukar kalor terhadap rasio tekanan aktual dan menilai penghematan bahan bakar terhadap biaya tambahan sistem.</p>
  <h4>Poin bahasan</h4><p>Rugi tekanan sisi udara dan gas buang mengubah keadaan operasi turbin dan kompresor; daya bantu pompa atau kipas mengurangi daya bersih; kelayakan ditentukan oleh biaya modal, operasi, dan penghematan bahan bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan regenerator dan intercooler dapat mengurangi kebutuhan bahan bakar atau kerja kompresor, tetapi menambah biaya modal, luas tapak, massa, kebutuhan pemeliharaan, dan kompleksitas sistem. Setiap penukar kalor menimbulkan penurunan tekanan pada satu atau kedua aliran, sehingga mengurangi tekanan yang tersedia untuk ekspansi turbin atau menaikkan beban kompresor (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kinerja bersih harus dihitung menggunakan tekanan aktual pada setiap simpul dan memasukkan daya bantu kipas atau pompa bila digunakan. Keputusan ekonomi dapat membandingkan penghematan bahan bakar tahunan dengan biaya investasi, operasi, dan pemeliharaan pada umur proyek yang ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan udara keluar kompresor 10,0 bar mengalami penurunan 0,25 bar pada penukar kalor, sedangkan tekanan gas buang turbin 1,00 bar. Hitung rasio tekanan sisi bertekanan tinggi setelah rugi tersebut terhadap tekanan buang; nilainya $9{,}75/1{,}00=9{,}75$, dibandingkan 10,0 tanpa rugi sisi bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup estimasi biaya proyek GTCC lengkap atau analisis ekonomi pembangkit ICE pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Evaluasi ini menguji manfaat regenerasi dan intercooling dari Subbab 4.A dan 4.B dengan memasukkan rugi aktual sebelum pembahasan aerodinamika kompresor pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan tekanan pada sisi udara atau gas buang saat menghitung rasio tekanan efektif akan melebihkan daya bersih dan manfaat penukar kalor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kompresor Aksial dan Aerodinamika Aliran Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kompresor aksial sebagai rangkaian rotor dan stator yang menaikkan tekanan udara melalui pertukaran kerja dan difusi aliran. Pembahasan bergerak dari segitiga kecepatan dan karakteristik tingkat menuju batas stabilitas, pengaturan sudut masuk, serta pengaruh kondisi udara masuk dan kebersihan sudu. Analisis tersebut menghubungkan parameter aerodinamika dengan daya kompresor dan kinerja siklus turbin gas. Pemahaman ini penting untuk pengoperasian, pemantauan, dan pemeliharaan kompresor pada pembangkit GTCC (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Geometri sudu rotor-stator, segitiga kecepatan, dan derajat reaksi</h3></summary>
  <p><strong>Catatan:</strong> Buat gambar potongan satu tingkat rotor-stator dengan sudut masuk dan keluar sudu serta segitiga kecepatan pada kedua baris sudu. Sertakan diagram sederhana yang menunjukkan bagaimana kerja rotor dan difusi stator berkontribusi pada kenaikan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan entalpi stagnasi tingkat kompresor dari persamaan Euler dan menghubungkannya dengan perubahan komponen pusaran absolut.</p>
  <h4>Poin bahasan</h4><p>Rotor menambahkan kerja melalui perubahan momentum sudut; stator mengarahkan aliran dan memulihkan tekanan statis; derajat reaksi menyatakan bagian kenaikan entalpi statis pada rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Rotor terdiri atas sudu bergerak yang menambahkan kerja ke udara, sedangkan stator mengurangi komponen pusaran dan mengubah sebagian energi kinetik menjadi tekanan statis. Segitiga kecepatan dibentuk oleh kecepatan absolut $C$, kecepatan relatif $W$, dan kecepatan keliling sudu $U$, dengan hubungan vektor $C=U+W$ (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan entalpi stagnasi ideal per tingkat mengikuti persamaan Euler, yaitu $\Delta h_0=U(C_{u2}-C_{u1})$, sehingga satuan hasilnya J/kg jika kecepatan dinyatakan dalam m/s. Derajat reaksi $R$ menyatakan bagian kenaikan entalpi statis tingkat yang terjadi pada rotor dan dipengaruhi oleh perubahan komponen aksial serta pusaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tingkat kompresor, kecepatan keliling rotor $U=300$ m/s, komponen pusaran absolut masuk $C_{u1}=40$ m/s, dan komponen keluar $C_{u2}=160$ m/s. Hitung kenaikan entalpi stagnasi ideal per satuan massa. Jawaban: $\Delta h_0=300(160-40)=36{,}000$ J/kg = 36 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kinematika tingkat aksial dan tidak menurunkan desain tiga dimensi sudu atau peta kinerja kompresor lengkap.</p>
  <h4>Keterkaitan</h4><p>Segitiga kecepatan dan kerja rotor menjadi dasar memahami kenaikan tekanan per tingkat pada Subbab 5.B serta perubahan sudut datang akibat VIGV pada Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan U dengan selisih kecepatan absolut total, bukan selisih komponen pusaran Cu, tidak memenuhi persamaan Euler kompresor.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik kenaikan tekanan per tingkat dan batas difusi aliran</h3></summary>
  <p><strong>Catatan:</strong> Sajikan grafik tekanan stagnasi sepanjang beberapa tingkat dan skema distribusi tekanan pada permukaan sudu dengan daerah gradien tekanan merugikan. Tambahkan ilustrasi perbandingan aliran melekat dan aliran yang mengalami separasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio tekanan stagnasi satu tingkat dan menjelaskan bagaimana difusi berlebihan memicu separasi serta menurunkan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Rasio tekanan tingkat berasal dari tekanan stagnasi keluar terhadap masuk; kenaikan tekanan dibatasi oleh kemampuan sudu memperlambat aliran; gradien tekanan merugikan dapat menebalkan lapisan batas hingga terjadi separasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap tingkat kompresor menghasilkan kenaikan tekanan terbatas karena aliran harus tetap melekat pada permukaan sudu selama perlambatan dan kenaikan tekanan. Rasio tekanan tingkat dapat ditulis $r_p=p_{02}/p_{01}$, dengan tekanan stagnasi masuk dan keluar dinyatakan dalam bar absolut (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Difusi yang terlalu kuat menimbulkan gradien tekanan merugikan, mempertebal lapisan batas, dan dapat memicu separasi sehingga efisiensi tingkat turun. Besarnya pembebanan dipengaruhi oleh geometri sudu, bilangan Mach, bilangan Reynolds, serta sudut datang aliran; karena itu kenaikan tekanan tidak dapat dinaikkan tanpa batas dengan sekadar menambah kelengkungan sudu.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara memasuki satu tingkat dengan tekanan stagnasi 1,00 bar dan meninggalkannya pada 1,25 bar. Hitung rasio tekanan tingkat dan kenaikan tekanannya. Jawaban: $r_p=1{,}25/1{,}00=1{,}25$ dan $\Delta p_0=0{,}25$ bar.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup pemetaan eksperimental seluruh peta kompresor atau analisis rinci kaskade sudu, yang memerlukan kajian aerodinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Kerja tingkat dan segitiga kecepatan pada Subbab 5.A menjelaskan sumber kenaikan tekanan, sedangkan batas difusi berkaitan dengan margin stabilitas pada Subbab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rasio tekanan stagnasi tingkat dengan kenaikan tekanan dalam bar menghilangkan perbedaan antara besaran tak berdimensi dan selisih tekanan.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena rotating stall, surge, dan kurva batas stabilitas kompresor</h3></summary>
  <p><strong>Catatan:</strong> Buat peta kompresor dengan sumbu laju alir terkoreksi dan rasio tekanan, garis putaran tetap, garis kerja, serta batas surge. Gambarkan pula perbedaan konseptual sel rotating stall dan osilasi aliran surge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan rotating stall dari surge berdasarkan skala gangguan dan menghitung margin surge dengan definisi laju alir yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Rotating stall berupa sel lokal terhambat yang merambat keliling annulus; surge melibatkan osilasi aliran seluruh kompresor dan saluran; margin operasi diukur terhadap batas surge pada kondisi putaran terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>Rotating stall adalah gangguan lokal berupa sel-sel aliran terhambat yang bergerak mengelilingi annulus, sedangkan surge merupakan osilasi tidak stabil yang melibatkan seluruh kompresor dan sistem salurannya. Keduanya dapat muncul saat laju alir turun hingga kompresor bekerja di luar batas stabil pada kurva tekanan terhadap aliran (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurva karakteristik menunjukkan bahwa pada putaran tertentu terdapat batas stall atau surge; jalur operasi normal dijaga dengan jarak aman dari batas tersebut. Margin surge dapat dinyatakan dengan ukuran relatif antara kondisi batas dan titik operasi, tetapi definisi kuantitatifnya bergantung pada konvensi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada putaran tetap, laju alir batas surge kompresor adalah 80 kg/s dan titik operasi berada pada 96 kg/s. Dengan definisi margin sebagai $(\dot m_{operasi}-\dot m_{surge})/\dot m_{surge}$, hitung margin surge. Jawaban: $(96-80)/80=0{,}20$, atau 20%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas algoritme kendali anti-surge khusus atau prosedur proteksi pabrikan yang bergantung pada konfigurasi unit.</p>
  <h4>Keterkaitan</h4><p>Batas stabilitas dipengaruhi pembebanan dan difusi tingkat pada Subbab 5.B serta berubah ketika sudut masuk diatur dengan VIGV pada Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengidentifikasi rotating stall sebagai osilasi seluruh sistem seperti surge mengaburkan perbedaan mekanisme dan skala gangguan.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan variable inlet guide vanes (VIGV) untuk pengaturan beban</h3></summary>
  <p><strong>Catatan:</strong> Ilustrasikan saluran masuk kompresor dengan VIGV pada dua posisi sudut dan tampilkan perubahan segitiga kecepatan rotor pertama. Sertakan grafik konseptual pengaruh posisi VIGV terhadap laju alir dan batas stabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan kerja Euler tingkat akibat perubahan komponen pusaran masuk yang ditimbulkan oleh penyetelan VIGV.</p>
  <h4>Poin bahasan</h4><p>VIGV mengatur pusaran dan sudut aliran sebelum rotor pertama; perubahan segitiga kecepatan mengubah sudut datang serta pembebanan; penyetelan beban parsial dibatasi oleh kehilangan aerodinamis dan stabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>VIGV mengubah sudut aliran udara sebelum rotor tingkat pertama sehingga komponen pusaran masuk dan sudut datang terhadap sudu rotor dapat disesuaikan. Perubahan sudut ini mengubah segitiga kecepatan, pembebanan tingkat, dan laju alir yang dapat ditangani secara stabil (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada beban parsial, penutupan VIGV umumnya membantu menyesuaikan debit dan mengurangi kerja kompresor, tetapi pengaturan berlebihan dapat meningkatkan kehilangan atau mendekatkan operasi ke batas stall. Dampak terhadap daya dan efisiensi harus dinilai bersama perubahan putaran, temperatur masuk, serta strategi pengendalian turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi awal, rotor mempunyai $U=280$ m/s dan perubahan komponen pusaran sebesar 110 m/s. Setelah VIGV disetel, perubahan itu menjadi 95 m/s pada $U$ yang sama. Hitung perubahan kerja spesifik Euler sebelum dan sesudah penyetelan serta penurunannya. Jawaban: semula 30,8 kJ/kg; setelah penyetelan 26,6 kJ/kg; penurunan 4,2 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup jadwal kendali VIGV berbasis peta pabrikan atau aktuator mekanis terperinci.</p>
  <h4>Keterkaitan</h4><p>Perubahan komponen pusaran diterjemahkan menjadi kerja rotor menurut persamaan Euler pada Subbab 5.A dan dapat menggeser jarak operasi dari batas surge pada Subbab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penutupan VIGV selalu menurunkan kerja kompresor tanpa memeriksa perubahan sudut datang, kehilangan, dan margin stall dapat menghasilkan prediksi yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Dampak fouling sudu dan sistem filtrasi udara masuk terhadap efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram jalur udara dari filter ke kompresor yang menunjukkan lokasi pengukuran beda tekanan dan kemungkinan deposit pada sudu. Tambahkan tabel perbandingan dampak filter bersih, filter tersumbat, dan sudu terfouling pada parameter kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan daya kompresor akibat persentase fouling tertentu dan menilai kompromi antara efisiensi filtrasi dengan rugi tekanan filter.</p>
  <h4>Poin bahasan</h4><p>Deposit mengubah kekasaran dan luas efektif sudu; fouling dapat menurunkan rasio tekanan dan menaikkan daya spesifik; filter mengurangi partikel tetapi menambah rugi tekanan masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Fouling menambahkan lapisan deposit dan kekasaran pada permukaan sudu, sehingga memperbesar kehilangan profil serta mengubah luas efektif dan sudut aliran. Dampaknya dapat berupa penurunan rasio tekanan, berkurangnya laju alir, dan meningkatnya kebutuhan kerja kompresor untuk kondisi operasi tertentu (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Filtrasi udara masuk mengurangi partikel yang mencapai kompresor, tetapi penurunan tekanan pada filter juga menjadi bagian dari rugi tekanan sistem masuk. Pemilihan filter perlu menyeimbangkan efisiensi penangkapan partikel, kehilangan tekanan, kapasitas penampungan debu, dan kondisi lingkungan setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi pembanding, daya kompresor adalah 12,0 MW. Fouling menaikkan kebutuhan daya sebesar 2,5% pada laju alir yang sama. Hitung daya setelah fouling dan daya tambahan yang diperlukan. Jawaban: daya setelah fouling $=12{,}0(1{,}025)=12{,}30$ MW; tambahan daya 0,30 MW.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menetapkan metode pencucian kompresor atau spesifikasi pemilihan filter untuk lokasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Kondisi sudu memengaruhi efisiensi dan tekanan yang dihasilkan kompresor, sehingga mengubah keadaan udara untuk ruang bakar pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya setelah fouling dengan menambahkan persentase langsung pada daya turbin, bukan pada daya kompresor pembanding, mencampur dua besaran berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ruang Bakar Turbin Gas dan Pengendalian Emisi NOx</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konfigurasi ruang bakar turbin gas, pengelolaan udara dan bahan bakar di dalam zona pembakaran, serta prinsip pengendalian emisi NOx. Urutannya menghubungkan geometri ruang bakar dengan pencampuran, kestabilan nyala, teknologi lean-premixed, dan pengaruh temperatur terhadap pembentukan NOx serta CO. Pembahasan menempatkan efisiensi pembakaran, batas operasi, dan emisi sebagai sasaran desain yang saling terkait. Materi ini relevan untuk mengevaluasi operasi ruang bakar pada pembangkit dan memahami kompromi antara kinerja termal dan kepatuhan emisi (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Tipe ruang bakar: can, annular, dan can-annular pada unit industri</h3></summary>
  <p><strong>Catatan:</strong> Buat tiga gambar potongan skematis can, annular, dan can-annular dengan arah aliran udara serta posisi injektor bahan bakar. Sertakan tabel ringkas tentang konfigurasi, akses inspeksi, dan ciri distribusi aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan konfigurasi can, annular, dan can-annular berdasarkan susunan tabung pembakaran, distribusi aliran, serta akses perawatan.</p>
  <h4>Poin bahasan</h4><p>Can memakai tabung pembakaran terpisah; annular menggunakan saluran cincin bersama; can-annular menempatkan tabung individual di dalam selubung bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang bakar tipe can menggunakan beberapa tabung pembakaran terpisah, tipe annular memakai satu saluran berbentuk cincin, sedangkan tipe can-annular menggabungkan tabung individual di dalam selubung bersama. Geometri tersebut memengaruhi panjang lintasan aliran, keseragaman distribusi bahan bakar, kebutuhan ruang, dan akses inspeksi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada unit industri, pemilihan konfigurasi juga mempertimbangkan jumlah burner, pola aliran dari kompresor, pemuaian termal, dan kemudahan perawatan. Semua konfigurasi harus menghasilkan pembakaran stabil serta profil temperatur keluar yang sesuai untuk turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit can-annular memiliki 12 tabung pembakaran identik dan menerima total udara 24 kg/s yang terbagi merata. Hitung laju udara rata-rata per tabung. Jawaban: $24/12=2{,}0$ kg/s per tabung.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup perhitungan emisi tiap konfigurasi atau desain rinci nosel bahan bakar dan liner.</p>
  <h4>Keterkaitan</h4><p>Konfigurasi ruang bakar menentukan pembagian udara dan bentuk aliran yang kemudian dibahas melalui zonasi primer, sekunder, dan dilusi pada Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menyebut can-annular sebagai ruang bakar annular murni mengabaikan keberadaan tabung pembakaran individual di dalam selubung bersama.</p>
  </details>
  <details>
  <summary><h3>B. Zonasi pembakaran: zona primer, sekunder, dan dilusi gas</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan potongan memanjang ruang bakar yang menandai zona primer, sekunder, dan dilusi beserta lokasi masuk udara dan injeksi bahan bakar. Tambahkan panah aliran untuk menjelaskan pencampuran dan penurunan temperatur gas menuju keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu tinggal rata-rata di zona primer dari volume efektif, laju alir massa, dan massa jenis campuran.</p>
  <h4>Poin bahasan</h4><p>Zona primer membentuk campuran yang dapat menyala; udara sekunder menyelesaikan oksidasi; udara dilusi mengatur temperatur dan keseragaman profil gas sebelum turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona primer menerima bahan bakar dan sebagian udara untuk membentuk campuran yang dapat menyala serta mempertahankan nyala. Udara sekunder masuk untuk menyelesaikan oksidasi bahan bakar dan membantu mengendalikan spesies hasil pembakaran yang belum bereaksi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Udara dilusi kemudian menurunkan dan meratakan temperatur gas sebelum aliran memasuki turbin, sehingga temperatur logam dan pola temperatur masuk turbin dapat dikendalikan. Pembagian udara harus menjaga waktu tinggal, pencampuran, dan kecukupan oksigen di setiap zona.</p>
  <h4>Contoh &amp; latihan</h4><p>Zona primer memiliki volume efektif 0,30 m³, menerima 2,0 kg/s udara, dan massa jenis rata-rata campuran 4,0 kg/m³. Dengan pendekatan aliran tunak, hitung waktu tinggal rata-rata berdasarkan laju alir volumetrik. Jawaban: laju volumetrik $=2{,}0/4{,}0=0{,}50$ m³/s; waktu tinggal $=0{,}30/0{,}50=0{,}60$ s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menghitung kinetika kimia rinci atau desain lubang liner, yang memerlukan analisis pembakaran dan pendinginan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Pembagian udara mengikuti konfigurasi ruang bakar pada Subbab 6.A dan memengaruhi temperatur nyala serta emisi yang dikaji pada Subbab 6.C dan 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu tinggal sebagai volume dibagi laju alir massa tanpa mengubahnya menjadi laju alir volumetrik melalui massa jenis akan menghasilkan satuan yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Teknologi Dry Low NOx (DLN) dengan pembakaran lean-premixed</h3></summary>
  <p><strong>Catatan:</strong> Buat skema burner lean-premixed yang menunjukkan saluran udara, injeksi bahan bakar, daerah pencampuran, dan zona nyala. Sertakan grafik konseptual temperatur puncak terhadap rasio ekuivalen serta wilayah operasi lean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan rasio ekuivalen campuran dari rasio udara-bahan bakar aktual dan stoikiometrik serta menjelaskan kaitannya dengan pembakaran lean-premixed.</p>
  <h4>Poin bahasan</h4><p>DLN menekan puncak temperatur nyala melalui campuran ramping yang dipremiks; keseragaman campuran mengurangi kantong lokal kaya; operasi dibatasi kestabilan nyala dan risiko flashback.</p>
  <h4>Definisi &amp; notasi</h4><p>Teknologi DLN menekan pembentukan NOx dengan membakar campuran udara-bahan bakar yang telah dicampur terlebih dahulu dan dibuat ramping, sehingga puncak temperatur nyala dapat dikurangi. Rasio ekuivalen $\phi$ didefinisikan sebagai rasio bahan bakar-udara aktual dibagi rasio stoikiometrik; campuran lean memiliki $\phi kurang dari 1$ (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencampuran awal yang baik membantu menghindari daerah lokal yang kaya bahan bakar dan bertemperatur tinggi, tetapi menuntut pengendalian kestabilan nyala serta pencegahan flashback. Sistem sering menggunakan tahapan operasi atau pembagian aliran untuk mempertahankan kestabilan pada berbagai beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahan bakar gas mempunyai rasio udara-bahan bakar stoikiometrik 17,2 kg/kg. Jika rasio aktual adalah 31,3 kg udara/kg bahan bakar, hitung rasio ekuivalen $\phi$. Jawaban: $\phi=17{,}2/31{,}3=0{,}55$; campuran berada pada kondisi lean.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup peta emisi terukur untuk bahan bakar tertentu atau strategi kendali tiap tahap burner pabrikan.</p>
  <h4>Keterkaitan</h4><p>Zonasi udara pada Subbab 6.B menentukan kondisi campuran, sedangkan batas kestabilan pembakaran premiks dijelaskan pada Subbab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Membalik rasio udara-bahan bakar aktual terhadap stoikiometrik saat menghitung rasio ekuivalen akan membuat campuran ramping terbaca kaya.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas nyala, flashback, blowout, dan dinamika pembakaran</h3></summary>
  <p><strong>Catatan:</strong> Buat skema burner yang menandai arah aliran dan rambat nyala untuk kondisi stabil, flashback, dan blowout. Tambahkan diagram tekanan terhadap waktu yang membandingkan pembakaran stabil dan osilasi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan flashback, blowout, dan dinamika pembakaran serta menghitung margin sederhana antara kecepatan aliran dan kecepatan rambat nyala.</p>
  <h4>Poin bahasan</h4><p>Flashback terjadi saat nyala merambat ke hulu; blowout terjadi saat nyala padam karena kondisi aliran atau pelepasan panas tidak memadai; dinamika pembakaran timbul dari kopling fluktuasi panas dan tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas nyala ditentukan oleh keseimbangan antara kecepatan rambat nyala, kecepatan aliran lokal, pencampuran, dan pelepasan panas. Flashback terjadi ketika nyala merambat ke arah hulu dan memasuki saluran premiks, sedangkan blowout terjadi ketika aliran atau kondisi campuran tidak lagi mampu mempertahankan nyala (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan beban, tekanan, temperatur masuk, dan komposisi bahan bakar dapat menggeser batas stabilitas. Dinamika pembakaran muncul ketika fluktuasi pelepasan panas berkopel dengan gelombang tekanan ruang bakar, sehingga dapat menghasilkan osilasi yang merusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suatu kondisi, kecepatan aliran rata-rata di saluran premiks adalah 35 m/s dan kecepatan rambat nyala efektif ke arah hulu adalah 8 m/s. Hitung margin sederhana kecepatan aliran terhadap rambat nyala, dengan asumsi keduanya searah pada garis aliran yang sama. Jawaban: margin $=35-8=27$ m/s; hasil ini bukan pengganti kriteria desain flashback lokal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup pemodelan akustik ruang bakar atau prosedur penalaan sistem kendali unit tertentu.</p>
  <h4>Keterkaitan</h4><p>Batas nyala menentukan rentang operasi campuran lean-premixed pada Subbab 6.C dan berhubungan dengan temperatur serta emisi pembakaran pada Subbab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan aliran rata-rata selalu cukup untuk menjamin bebas flashback mengabaikan kecepatan lokal, lapisan batas, dan kondisi rambat nyala.</p>
  </details>
  <details>
  <summary><h3>E. Korelasi temperatur nyala adiabatik dengan emisi NOx dan CO</h3></summary>
  <p><strong>Catatan:</strong> Sajikan grafik konseptual kecenderungan NOx termal dan CO terhadap temperatur nyala, dengan penanda bahwa kurva bersifat kualitatif dan bergantung kondisi pembakaran. Tambahkan tabel variabel yang memengaruhi temperatur adiabatik, waktu tinggal, dan kecenderungan emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan temperatur nyala adiabatik dari data kondisi campuran dan menjelaskan kompromi kualitatif antara pembentukan NOx dan CO.</p>
  <h4>Poin bahasan</h4><p>Temperatur nyala adiabatik bergantung pada komposisi, tekanan, temperatur awal, dan disosiasi; temperatur puncak tinggi mendorong pembentukan NOx; temperatur atau waktu tinggal terlalu rendah dapat meningkatkan CO.</p>
  <h4>Definisi &amp; notasi</h4><p>Temperatur nyala adiabatik merupakan temperatur teoritis hasil pembakaran tanpa perpindahan panas ke lingkungan, dengan nilai yang dipengaruhi oleh komposisi campuran, tekanan, temperatur awal, dan disosiasi kimia. Pada umumnya, kenaikan temperatur puncak mempercepat pembentukan NOx termal, terutama karena laju reaksi pembentukannya sangat sensitif terhadap temperatur (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebaliknya, penurunan temperatur atau waktu tinggal yang terlalu singkat dapat menghambat oksidasi sempurna dan meningkatkan emisi CO. Oleh karena itu, pengendalian emisi memerlukan kompromi antara temperatur puncak, waktu tinggal, pencampuran, dan kecukupan oksigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk analisis awal, temperatur nyala adiabatik pada kondisi A adalah 2.100 K dan pada kondisi B turun 100 K setelah penyesuaian campuran. Hitung temperatur kondisi B dan perubahan relatif terhadap kondisi A; jelaskan arah kecenderungan NOx. Jawaban: $T_{ad,B}=2.000$ K; penurunan relatif $=100/2.100\times100\%=4{,}76\%$; kecenderungan NOx termal menurun, tetapi besar penurunan emisi tidak dapat ditentukan dari persentase temperatur saja.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menghitung konsentrasi emisi dengan mekanisme kinetika kimia terperinci atau mengulas batas regulasi emisi wilayah tertentu.</p>
  <h4>Keterkaitan</h4><p>Pengaturan campuran DLN pada Subbab 6.C dan kestabilan nyala pada Subbab 6.D menentukan kondisi temperatur dan waktu tinggal yang memengaruhi NOx serta CO.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan temperatur nyala selalu mengurangi seluruh emisi mengabaikan bahwa oksidasi CO dapat terhambat pada temperatur rendah atau waktu tinggal singkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Turbin Ekspansi, Material Superalloy, dan Pendinginan Sudu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kelas turbin gas dan temperatur pembakaran dengan tuntutan material serta pengelolaan panas pada sudu turbin. Pembahasan bergerak dari superalloy dan pelapis penghalang termal menuju mekanisme pendinginan sudu, lalu menilai konsekuensi termodinamik aliran pendingin. Pemahaman ini relevan untuk menilai batas operasi, efisiensi, dan keandalan turbin gas dalam pembangkit GTCC (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Klasifikasi kelas turbin gas (E, F, G, H, J) berdasarkan firing temperature</h3></summary>
  <p><strong>Catatan:</strong> Buat tabel kelas E–J dengan kolom rentang firing temperature yang diberi label sebagai kisaran ilustratif dan kolom catatan bahwa klasifikasi produsen berbeda. Sertakan skema lintasan gas dari ruang bakar ke sudu pertama untuk menunjukkan lokasi definisi temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kelas E, F, G, H, dan J berdasarkan temperatur masuk turbin yang dinyatakan produsen serta menghitung kenaikan temperatur absolut antara dua kondisi operasi.</p>
  <h4>Poin bahasan</h4><p>Kelas turbin sebagai penanda generasi desain; temperatur firing tidak memiliki batas universal antarprodusen; kenaikan temperatur memperbesar kerja potensial sekaligus beban termal dan kebutuhan pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas E, F, G, H, dan J lazim dipakai untuk membedakan generasi desain turbin, tetapi batas temperatur firing tidak seragam antarprodusen sehingga perlu merujuk spesifikasi unit. Temperatur masuk turbin, yang sering dinyatakan sebagai firing temperature atau temperatur gas sebelum ekspansi, tidak identik dengan temperatur logam sudu karena terdapat pendinginan dan gradien temperatur (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan temperatur firing umumnya meningkatkan kerja spesifik turbin dan potensi efisiensi siklus, tetapi memperbesar beban termal, kebutuhan pendinginan, dan tuntutan material. Dalam analisis siklus Brayton, dampaknya dapat ditelusuri melalui temperatur masuk turbin $T_3$ dan rasio tekanan $r_p$, dengan tetap memperhitungkan efisiensi komponen dan batas temperatur material (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit kelas F beroperasi pada firing temperature 1.400 °C, sedangkan batas operasi evaluasi kelas yang lebih tinggi diasumsikan 1.500 °C. Hitung kenaikan temperatur absolut dalam K dan persentasenya terhadap temperatur awal dalam K. Jawaban: kenaikan 100 K; temperatur awal 1.673,15 K, sehingga kenaikan relatif sekitar 5,98%.</p>
  <h4>Batas Cakupan</h4><p>Penurunan efisiensi Brayton akibat perubahan rasio tekanan dibahas pada subbab siklus turbin gas, sedangkan rincian rancangan ruang bakar berada di luar subbab ini.</p>
  <h4>Keterkaitan</h4><p>Klasifikasi temperatur firing menjadi dasar pembahasan superalloy pada subbab 7.B dan perlindungan termal sudu pada subbab 7.C–7.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap label kelas F atau H menetapkan satu temperatur firing baku yang berlaku bagi semua produsen dan konfigurasi unit.</p>
  </details>
  <details>
  <summary><h3>B. Material superalloy berbasis nikel dan kristal tunggal (single-crystal)</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan perbandingan skematis mikrostruktur polikristalin dan kristal tunggal, termasuk arah pertumbuhan kristal serta lokasi batas butir. Tambahkan diagram konseptual fase matriks $γ$ dan presipitat $γ'$ tanpa mengklaim komposisi paduan khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan fungsi fase γ′ dan struktur kristal tunggal dalam menahan rayapan sudu serta menghitung pertambahan panjang bebas akibat pemuaian termal.</p>
  <h4>Poin bahasan</h4><p>Penguatan larutan padat dan presipitat γ′ pada superalloy nikel; pengurangan batas butir pada sudu kristal tunggal; kompromi kekuatan rayapan, lelah termal, dan kemudahan fabrikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Superalloy berbasis nikel mempertahankan kekuatan pada temperatur tinggi melalui penguatan larutan padat dan presipitat fase $γ'$, serta dirancang agar tahan terhadap oksidasi dan korosi panas. Pada sudu kristal tunggal, batas butir yang dapat menjadi jalur deformasi merayap dan difusi dihilangkan sepanjang arah pertumbuhan kristal yang dipilih (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan orientasi kristal dan komposisi paduan menyeimbangkan kekuatan merayap, ketahanan lelah termal, kemampuan fabrikasi, dan stabilitas mikrostruktur. Temperatur logam dan tegangan sentrifugal bersama-sama menentukan umur, sehingga data material harus dievaluasi pada kondisi operasi aktual, bukan hanya dari temperatur gas (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Sudu sepanjang 0,12 m mengalami beda temperatur 700 K dan mempunyai koefisien muai linear efektif $13\times10^{-6}$ K$^{-1}$. Hitung pertambahan panjang bebasnya dengan $\Delta L=\alpha L\Delta T$. Jawaban: $\Delta L=0,001092$ m atau sekitar 1,09 mm; ini adalah pemuaian bebas, bukan deformasi sudu yang terkekang.</p>
  <h4>Batas Cakupan</h4><p>Analisis umur rayapan terperinci dan prosedur pemeriksaan metalurgi diserahkan ke subbab keandalan turbin, sedangkan kimia korosi gas buang dibahas pada subbab korosi panas.</p>
  <h4>Keterkaitan</h4><p>Batas temperatur material yang dibahas di sini menjelaskan kebutuhan TBC pada subbab 7.C dan pendinginan aktif pada subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kristal tunggal menghilangkan seluruh mekanisme kerusakan, padahal oksidasi, lelah termal, dan rayapan tetap membatasi umur sudu.</p>
  </details>
  <details>
  <summary><h3>C. Pelapisan penghalang termal (Thermal Barrier Coating/TBC)</h3></summary>
  <p><strong>Catatan:</strong> Buat penampang berlapis yang memperlihatkan gas panas, TBC, lapisan ikat, substrat superalloy, serta arah fluks panas. Sertakan grafik profil temperatur melintasi lapisan dengan asumsi konduksi satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fluks panas konduksi ideal melintasi TBC dari konduktivitas, ketebalan, dan beda temperatur serta menjelaskan pengaruh lapisan terhadap temperatur substrat.</p>
  <h4>Poin bahasan</h4><p>Lapisan keramik berkonduktivitas rendah di atas lapisan ikat; tahanan termal ditentukan ketebalan dan konduktivitas; siklus termal dapat memicu retak dan pengelupasan antarmuka.</p>
  <h4>Definisi &amp; notasi</h4><p>TBC adalah sistem pelapis yang mengurangi fluks panas menuju substrat logam melalui lapisan keramik berkonduktivitas termal rendah, umumnya di atas lapisan ikat yang mendukung adhesi dan ketahanan oksidasi. Pada pendekatan konduksi satu dimensi tunak, tahanan termal lapisan adalah $R''=t/k$ dan fluks panas memenuhi $q''=\Delta T/\sum R''$ (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketebalan, konduktivitas, porositas, dan integritas antarmuka menentukan penurunan temperatur substrat, sementara siklus termal dapat memicu retak atau pengelupasan. TBC tidak menggantikan pendinginan internal; keduanya bekerja bersama untuk membatasi temperatur logam pada kondisi gas panas (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan TBC memiliki ketebalan 0,50 mm dan konduktivitas 1,2 W/(m·K), dengan beda temperatur melintasinya 300 K. Hitung fluks panas konduksi ideal menggunakan $q''=k\Delta T/t$. Jawaban: $q''=720.000$ W/m² atau 720 kW/m²; nilai ini mengabaikan tahanan lapisan lain dan efek transien.</p>
  <h4>Batas Cakupan</h4><p>Desain saluran udara pendingin internal diserahkan ke subbab 7.D, sementara pemilihan material substrat superalloy dijelaskan pada subbab 7.B.</p>
  <h4>Keterkaitan</h4><p>TBC mengurangi panas yang mencapai substrat superalloy, tetapi tetap memerlukan aliran pendingin yang dibahas pada subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap TBC menggantikan pendinginan sudu atau menggunakan fluks panas ideal sebagai prediksi langsung temperatur operasi substrat tanpa kondisi batas.</p>
  </details>
  <details>
  <summary><h3>D. Teknik pendinginan sudu: konveksi internal, impingement, dan film cooling</h3></summary>
  <p><strong>Catatan:</strong> Buat tiga skema berdampingan untuk saluran konveksi internal, jet impingement, dan lubang film cooling pada permukaan sudu. Gunakan panah untuk arah aliran dan gradasi warna untuk membedakan gas panas, udara pendingin, dan logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju perpindahan panas konveksi internal dari luas, koefisien perpindahan panas, dan beda temperatur serta membedakan fungsi impingement dan film cooling.</p>
  <h4>Poin bahasan</h4><p>Konveksi internal membuang panas melalui saluran sudu; impingement jet meningkatkan perpindahan panas lokal; film cooling membentuk selimut udara pelindung di permukaan gas panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendinginan konveksi internal mengalirkan udara kompresor melalui saluran di dalam sudu, sehingga panas berpindah dari dinding ke udara dengan laju lokal yang dapat ditulis $q=hA(T_w-T_c)$. Impingement menggunakan jet udara yang menumbuk permukaan internal untuk menaikkan koefisien perpindahan panas, terutama pada daerah tertentu seperti dinding depan sudu (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Film cooling mengeluarkan udara melalui lubang pada permukaan sehingga terbentuk lapisan pelindung yang menurunkan paparan langsung logam terhadap gas panas. Kinerja gabungan bergantung pada distribusi lubang, rasio momentum jet, debit pendingin, dan kehilangan tekanan; udara pendingin juga mengurangi massa yang tersedia untuk ekspansi utama (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan internal seluas 0,025 m² memiliki $h=900$ W/(m²·K), temperatur dinding 900 K, dan temperatur udara pendingin 700 K. Hitung laju panas yang diserap udara dengan $\dot Q=hA(T_w-T_c)$. Jawaban: $\dot Q=4.500$ W atau 4,5 kW.</p>
  <h4>Batas Cakupan</h4><p>Penentuan komposisi dan proses deposisi TBC dibahas pada subbab 7.C, sedangkan penalti termodinamik ekstraksi udara pendingin menjadi pokok subbab 7.E.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan udara untuk konveksi, impingement, dan film cooling menghubungkan desain sudu dengan kehilangan tekanan dan efisiensi yang dianalisis pada subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pendinginan internal dengan film cooling, padahal yang pertama menyerap panas di dalam saluran dan yang kedua melindungi permukaan luar.</p>
  </details>
  <details>
  <summary><h3>E. Dampak kehilangan tekanan pendinginan terhadap efisiensi termal siklus</h3></summary>
  <p><strong>Catatan:</strong> Sajikan diagram alir ekstraksi udara dari kompresor menuju saluran sudu dan titik injeksi ke turbin, dengan penanda tekanan sebelum dan sesudah rugi. Tambahkan grafik sensitivitas efisiensi Brayton ideal terhadap $r_p$ dan tegaskan bahwa kurva tersebut bukan model lengkap turbin berpendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan efisiensi Brayton ideal akibat perubahan rasio tekanan efektif serta mengidentifikasi penalti tambahan akibat ekstraksi dan pencampuran udara pendingin.</p>
  <h4>Poin bahasan</h4><p>Rugi tekanan menurunkan tekanan udara pada titik injeksi pendingin; udara ekstraksi mengurangi aliran utama kompresor-turbin; pencampuran pendingin mengubah kerja ekspansi dan efisiensi aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Udara pendingin diekstraksi dari kompresor dan harus melewati saluran serta lubang yang menimbulkan kehilangan tekanan, sehingga tekanan efektif aliran pendingin pada titik injeksi lebih rendah daripada tekanan sumbernya. Penurunan tekanan ini dapat mengurangi kemampuan film cooling dan mengubah pencampuran serta ekspansi di turbin, sementara debit ekstraksi mengurangi aliran yang menghasilkan kerja turbin (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada siklus Brayton ideal, efisiensi termal sederhana terkait rasio tekanan melalui $\eta_{th}=1-1/r_p^{(\gamma-1)/\gamma}$, tetapi hubungan tersebut tidak menangkap seluruh penalti pendinginan, pencampuran, dan efisiensi komponen. Karena itu, evaluasi GTCC perlu membandingkan kerja bersih dan panas masuk dengan model yang memasukkan aliran ekstraksi serta rugi tekanan (Çengel, Boles, & Kanoğlu, 2019; Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara dengan $\gamma=1,4$, hitung efisiensi Brayton ideal pada rasio tekanan efektif $r_p=16$ dan setelah rugi tekanan menurunkannya menjadi 14,4. Gunakan $\eta_{th}=1-1/r_p^{0,286}$. Jawaban: sekitar 54,8% pada $r_p=16$ dan 53,4% pada $r_p=14,4$, turun sekitar 1,4 poin persentase; hasil ini hanya ilustrasi siklus ideal.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rinci jaringan saluran pendingin berada pada subbab 7.D, sedangkan pemodelan kinerja aktual lengkap memerlukan peta kompresor dan turbin yang dibahas pada analisis kinerja unit.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup pembahasan pendinginan sudu dengan mengaitkan kebutuhan aliran pada 7.D terhadap kinerja siklus Brayton.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi Brayton ideal yang dihitung dari rasio tekanan saja telah mencakup rugi tekanan pendingin, ekstraksi udara, dan pencampuran di turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Kondisi Lingkungan dan Pengkondisian Udara Masuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana temperatur, tekanan barometrik, dan kelembapan udara memengaruhi massa aliran, daya, serta heat rate turbin gas. Uraian berlanjut ke teknologi pendinginan udara masuk, termasuk pendinginan evaporatif, fogging, dan chiller, dengan perhatian pada kebutuhan energi bantu dan batas operasinya. Bab ditutup dengan prinsip koreksi kinerja ke kondisi acuan ISO agar hasil pengujian dan perbandingan unit dapat ditafsirkan secara konsisten (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Sensitivitas daya keluaran dan heat rate terhadap temperatur ambien</h3></summary>
  <p><strong>Catatan:</strong> Buat grafik ilustratif daya bersih dan heat rate terhadap temperatur ambien, dengan sumbu dan kurva diberi keterangan bahwa bentuk serta sensitivitas aktual bergantung pada unit. Sertakan inset skema udara hangat yang masuk ke kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan perubahan densitas udara dan daya keluaran saat temperatur ambien berubah pada tekanan tetap serta membedakan estimasi awal dari koreksi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Kenaikan temperatur ambien menurunkan densitas dan laju massa udara; kapasitas kompresor membatasi perubahan aliran; daya dan heat rate aktual mengikuti kurva koreksi unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan temperatur ambien menurunkan densitas udara pada tekanan yang sama, sehingga untuk geometri dan putaran kompresor tertentu massa aliran udara cenderung berkurang. Temperatur masuk kompresor yang lebih tinggi juga menaikkan kerja kompresor per satuan massa, sehingga daya bersih turbin gas biasanya turun dan heat rate memburuk (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Besarnya sensitivitas bergantung pada desain kompresor, kontrol unit, kelembapan, dan kondisi operasi, sehingga angka koreksi harus berasal dari kurva kinerja pabrikan atau pengujian. Hubungan densitas ideal gas, $\rho=p/(RT)$, berguna untuk menjelaskan kecenderungan awal, tetapi bukan pengganti model kinerja unit (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai pendekatan densitas pada tekanan tetap, daya unit 200 MW pada 15 °C berubah sebanding dengan $T_{ref}/T_{amb}$ ketika temperatur naik menjadi 35 °C. Hitung estimasi daya baru dengan temperatur dalam K. Jawaban: $200(288,15/308,15)=187,0$ MW, atau penurunan sekitar 13,0 MW; pendekatan ini tidak memasukkan koreksi pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh tekanan barometrik dan kelembapan dibahas pada subbab 8.B, sedangkan strategi pendinginan udara masuk diuraikan pada subbab 8.C dan 8.D.</p>
  <h4>Keterkaitan</h4><p>Sensitivitas temperatur pada subbab ini menjadi acuan untuk menilai manfaat pendinginan evaporatif dan chiller pada subbab 8.C–8.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hubungan daya sebanding dengan 1/T sebagai koreksi kinerja final tanpa memperhitungkan kontrol kompresor, kelembapan, dan kurva pabrikan.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh ketinggian lokasi (tekanan barometrik) dan kelembapan relatif</h3></summary>
  <p><strong>Catatan:</strong> Sajikan diagram yang menghubungkan ketinggian, tekanan barometrik, densitas, dan massa aliran masuk. Tambahkan tabel psikrometrik ringkas yang membedakan kelembapan relatif dari rasio kelembapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan pengaruh tekanan barometrik terhadap daya dengan asumsi proporsionalitas yang dinyatakan serta menjelaskan peran kelembapan relatif dalam menentukan kandungan uap air.</p>
  <h4>Poin bahasan</h4><p>Tekanan lokasi memengaruhi densitas dan laju massa masuk; kelembapan relatif bersama temperatur menentukan tekanan parsial uap air; sifat campuran udara-uap memengaruhi koreksi kinerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketinggian lokasi umumnya menurunkan tekanan barometrik dan densitas udara, sehingga kapasitas massa aliran kompresor dan daya keluaran turbin gas dapat berkurang. Kelembapan relatif menentukan kandungan uap air melalui keadaan psikrometrik, tetapi tidak boleh disamakan langsung dengan fraksi massa uap tanpa mengetahui temperatur dan tekanan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uap air mengubah massa molekul campuran serta sifat termofisik udara masuk, sementara efek bersihnya pada kinerja bergantung pada kondisi lingkungan dan desain mesin. Perhitungan yang lebih teliti memakai tekanan parsial uap, rasio kelembapan, dan data psikrometrik bersama kurva koreksi unit (Çengel, Boles, & Kanoğlu, 2019; Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah turbin menghasilkan 180 MW pada tekanan barometrik 1,013 bar; untuk estimasi awal pada lokasi 0,90 bar, anggap daya sebanding dengan tekanan dan abaikan efek kelembapan. Hitung daya perkiraan. Jawaban: $180(0,90/1,013)=159,9$ MW atau sekitar 160 MW; ini pendekatan sederhana, bukan koreksi pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan temperatur bola basah untuk pendinginan evaporatif dibahas pada subbab 8.C, sementara koreksi gabungan ke kondisi ISO menjadi pokok subbab 8.E.</p>
  <h4>Keterkaitan</h4><p>Tekanan dan kelembapan lokasi yang ditentukan di sini merupakan data masukan untuk mengevaluasi pendinginan inlet pada subbab 8.C–8.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelembapan relatif sama dengan fraksi massa uap air atau menerapkan koreksi daya terhadap tekanan saja sebagai hasil lapangan yang presisi.</p>
  </details>
  <details>
  <summary><h3>C. Sistem pendinginan udara masuk: evaporative cooling dan fogging</h3></summary>
  <p><strong>Catatan:</strong> Buat skema aliran udara melalui media evaporatif dan sistem fogging, termasuk lokasi sensor temperatur, kelembapan, dan pemisah tetes. Tambahkan diagram psikrometrik dengan lintasan pendinginan evaporatif menuju garis temperatur bola basah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung temperatur keluar pendingin evaporatif dari temperatur bola kering, temperatur bola basah, dan efektivitas sistem serta memeriksa batas termodinamiknya.</p>
  <h4>Poin bahasan</h4><p>Penguapan air menurunkan temperatur bola kering menuju temperatur bola basah; efektivitas menentukan fraksi penurunan yang tercapai; fogging memerlukan kendali ukuran tetes dan risiko carryover.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendinginan evaporatif menurunkan temperatur udara dengan menguapkan air, sehingga temperatur keluar mendekati temperatur bola basah tanpa dapat melampauinya pada sistem ideal. Efektivitas evaporatif dapat didefinisikan sebagai $\varepsilon=(T_{db,in}-T_{out})/(T_{db,in}-T_{wb,in})$, dengan $T_{db}$ temperatur bola kering dan $T_{wb}$ temperatur bola basah (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fogging menyemprotkan tetes air halus yang menguap di saluran masuk; kinerja dipengaruhi ukuran tetes, waktu tinggal, distribusi semprotan, kualitas air, serta risiko terbawanya tetes ke kompresor. Kelembapan awal yang tinggi membatasi potensi pendinginan, dan sistem memerlukan pemantauan agar tidak menimbulkan erosi, korosi, atau gangguan operasi (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Udara masuk memiliki $T_{db}=35$ °C dan $T_{wb}=20$ °C; sistem evaporatif memiliki efektivitas 0,80. Hitung temperatur keluar dari definisi efektivitas. Jawaban: $T_{out}=35-0,80(35-20)=23$ °C.</p>
  <h4>Batas Cakupan</h4><p>Analisis daya chiller dan beban listrik pendinginan dibahas pada subbab 8.D, sedangkan koreksi kinerja ke kondisi acuan ditangani pada subbab 8.E.</p>
  <h4>Keterkaitan</h4><p>Temperatur dan kelembapan udara setelah evaporasi pada subbab ini menjadi pembanding untuk pendinginan lebih dalam menggunakan chiller pada subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung temperatur keluar di bawah temperatur bola basah untuk sistem evaporatif tanpa proses pendinginan tambahan.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan inlet air chiller berbasis absorpsi atau kompresi uap</h3></summary>
  <p><strong>Catatan:</strong> Buat dua diagram alir konseptual yang membedakan siklus chiller kompresi uap dan absorpsi serta menunjukkan antarmukanya dengan udara masuk turbin. Tambahkan neraca daya bersih yang memisahkan kenaikan daya turbin, konsumsi chiller, dan beban bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung beban pendinginan udara dan daya kompresor chiller dari laju massa, kalor jenis, perubahan temperatur, dan COP serta menentukan kenaikan daya bersih unit.</p>
  <h4>Poin bahasan</h4><p>Beban pendinginan mengikuti laju massa dan penurunan temperatur udara; daya chiller kompresi uap bergantung pada COP; manfaat pembangkitan harus dikurangi konsumsi listrik pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Chiller mendinginkan udara masuk melalui penukar panas dan dapat mencapai temperatur lebih rendah daripada pendinginan evaporatif, selama kondisi desain dan batas kelembapan memungkinkan. Chiller kompresi uap menggunakan kompresor refrigeran dan memerlukan daya listrik, sedangkan chiller absorpsi memanfaatkan panas penggerak, misalnya panas buang yang tersedia, dengan pompa larutan dan kebutuhan bantu lainnya (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban pendinginan udara dapat diperkirakan dari $\dot Q=\dot m c_p(T_{in}-T_{out})$, sedangkan kebutuhan daya chiller kompresi dapat ditaksir dari $\dot W=\dot Q/COP$. Evaluasi harus menggunakan kenaikan daya bersih setelah dikurangi konsumsi bantu serta mempertimbangkan sumber panas, air pendingin, dan integrasi dengan siklus gabungan (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Chiller kompresi uap menyediakan beban pendinginan 10 MW dengan COP 5. Hitung daya listrik kompresor dan daya bersih tambahan bila pendinginan menaikkan daya turbin 12 MW. Jawaban: daya kompresor $10/5=2$ MW; kenaikan daya bersih diperkirakan 10 MW, sebelum memperhitungkan beban bantu lain.</p>
  <h4>Batas Cakupan</h4><p>Pendinginan evaporatif dan fogging tanpa siklus refrigerasi dibahas pada subbab 8.C, sedangkan desain termodinamik chiller secara terperinci berada di luar cakupan pembangkit gas.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membandingkan konsumsi daya dan manfaat pendinginan dengan metode evaporatif pada 8.C sebelum hasil unit dinormalisasi pada 8.E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kenaikan daya turbin sebagai kenaikan daya bersih tanpa mengurangkan daya kompresor chiller dan beban bantu terkait.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi kurva kinerja ke kondisi standar ISO (15 °C, 1,013 bar, 60% RH)</h3></summary>
  <p><strong>Catatan:</strong> Buat tabel kondisi ukur dan kondisi acuan ISO dengan kolom temperatur, tekanan, kelembapan relatif, daya, dan heat rate. Sertakan diagram alir pengolahan data yang membedakan pengukuran aktual, koreksi pabrikan, dan hasil terkoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan kondisi pengujian dan kondisi acuan ISO yang ditentukan serta membedakan estimasi koreksi densitas sederhana dari koreksi kinerja bersertifikasi.</p>
  <h4>Poin bahasan</h4><p>Acuan yang digunakan ialah 15 °C, 1,013 bar, dan RH 60%; koreksi harus memakai data lapangan serentak; faktor densitas saja tidak menggantikan prosedur pabrikan atau standar uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi acuan ISO yang digunakan di sini adalah temperatur udara 15 °C, tekanan 1,013 bar, dan kelembapan relatif 60%; kondisi pengujian lapangan perlu dicatat secara bersamaan agar koreksi dapat diterapkan. Koreksi daya dan heat rate memakai kurva atau faktor koreksi khusus pabrikan karena respons kompresor, turbin, kontrol, dan sistem pendinginan tidak sepenuhnya mengikuti hukum gas ideal (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagai pemeriksaan orde pertama, rasio densitas udara kering pada tekanan tetap dapat dihitung dari temperatur absolut menggunakan $\rho\propto1/T$, tetapi faktor ini tidak menggantikan prosedur koreksi kinerja. Hasil terkoreksi berguna untuk membandingkan performa unit pada basis yang sama, sedangkan laporan tetap harus menyajikan hasil ukur aktual dan asumsi koreksinya (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi koreksi densitas saja, daya terukur 190 MW pada 30 °C, 1,013 bar, dan kelembapan relatif 60% dikoreksi ke 15 °C dengan tekanan serta kelembapan dianggap tetap. Gunakan $P_{corr}=P_{meas}(T_{meas}/T_{ISO})$ dengan temperatur absolut. Jawaban: $190(303,15/288,15)=199,9$ MW; nilai ini bukan pengganti faktor koreksi resmi pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh fisik temperatur, tekanan, dan kelembapan dijelaskan pada subbab 8.A–8.B, sedangkan prosedur pengujian penerimaan formal dan ketidakpastian instrumen berada di luar subbab ini.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan koreksi lingkungan dari 8.A–8.D agar daya terukur dapat dibandingkan pada basis kondisi acuan yang sama.</p>
  <h4>Kesalahan umum</h4><p>Mengoreksi daya hanya dengan rasio temperatur absolut lalu menyatakan hasilnya sebagai koreksi ISO lengkap, meskipun tekanan dan kelembapan juga memengaruhi kinerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Konsep Dasar Siklus Gabungan Gas–Uap (GTCC/PLTGU)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana siklus turbin gas sebagai topping cycle dipadukan dengan siklus uap sebagai bottoming cycle untuk meningkatkan pemanfaatan energi bahan bakar. Pembahasan bergerak dari prinsip termodinamika dan pemulihan panas gas buang menuju konfigurasi poros serta penurunan efisiensi gabungan. Contoh perhitungan menunjukkan pengaruh efisiensi masing-masing siklus terhadap kinerja keseluruhan. Konsep ini relevan untuk menilai operasi dan rancangan pembangkit listrik tenaga gas dan uap (PLTGU) dalam satuan SI.</p>
  <details>
  <summary><h3>A. Prinsip termodinamika topping cycle dan bottoming cycle</h3></summary>
  <p><strong>Catatan:</strong> Buat skema aliran energi yang memperlihatkan bahan bakar masuk ke turbin gas, gas buang menuju HRSG, dan uap menuju turbin uap. Sertakan diagram T-s sederhana yang membedakan proses topping dan bottoming.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi aliran energi pada topping cycle dan bottoming cycle serta menghitung efisiensi termal gabungan dari kerja bersih total dan masukan bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Turbin gas menghasilkan kerja dari pembakaran pada topping cycle; gas buang memasok panas ke bottoming cycle; efisiensi gabungan memakai batas sistem dan basis bahan bakar yang konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topping cycle, udara dikompresi, dipanaskan melalui pembakaran, lalu diekspansikan di turbin gas sehingga menghasilkan kerja bersih dan gas buang bertemperatur tinggi. Bottoming cycle memanfaatkan sebagian energi gas buang tersebut untuk membangkitkan uap yang mengembang di turbin uap, sehingga panas yang semula terbuang menghasilkan kerja tambahan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara umum, efisiensi termal gabungan adalah η_th = W_net,total/Q̇_fuel, dengan W_net,total mencakup kerja bersih turbin gas dan turbin uap setelah dikurangi konsumsi bantu. Kualitas pemulihan panas bergantung pada beda temperatur sumber dan fluida kerja serta keterbatasan perpindahan kalor di HRSG; prinsip evaluasi siklus dan neraca energi mengikuti Çengel, Boles, dan Kanoğlu (2019) serta Nag (2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu unit menerima masukan energi bahan bakar 100 MW, menghasilkan kerja bersih turbin gas 40 MW dan kerja bersih turbin uap 22 MW. Hitung efisiensi gabungan; jawaban: η_th = (40 + 22)/100 = 0,62 atau 62%.</p>
  <h4>Batas Cakupan</h4><p>Rincian pembangkitan uap dan siklus Rankine diserahkan ke Blueprint Buku 25 tentang PLTU Rankine, sedangkan siklus pembakaran mesin torak dibahas di Blueprint Buku 24 tentang ICE.</p>
  <h4>Keterkaitan</h4><p>Prinsip aliran energi pada subbab ini menjadi landasan neraca panas HRSG pada 9.B dan perumusan efisiensi gabungan pada 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan efisiensi turbin gas dan turbin uap secara langsung tanpa menyetarakan basis energi dan definisi efisiensi masing-masing.</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan energi antara gas buang turbin gas dan pembangkitan uap</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram neraca energi HRSG dengan aliran gas panas, air umpan, uap, dan kehilangan panas. Tambahkan tabel yang memisahkan beban ekonomiser, evaporator, dan superheater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung panas yang dilepas gas buang dari laju massa, kalor jenis rata-rata, dan penurunan temperatur serta menuliskan neraca energi HRSG.</p>
  <h4>Poin bahasan</h4><p>Panas tersedia mengikuti penurunan entalpi gas buang; panas tersebut terbagi menjadi pemanasan fluida kerja dan kehilangan; pinch serta batas temperatur membatasi pemulihan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi yang tersedia untuk HRSG dapat diperkirakan dari penurunan entalpi aliran gas buang, yaitu Q̇_gas = ṁ_gas(h_in − h_out), atau dengan pendekatan kalor jenis konstan Q̇_gas ≈ ṁ_gas c_p(T_in − T_out). Panas tersebut terbagi antara pemanasan air umpan, penguapan, dan pemanasan lanjut uap, sementara sebagian kecil hilang ke lingkungan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi keseluruhan HRSG dapat ditulis Q̇_gas = Q̇_uap + Q̇_loss; temperatur gas keluar juga dibatasi oleh kebutuhan pinch dan batas temperatur material. Pendekatan neraca energi dan sifat termodinamika fluida kerja dapat dirujuk pada Çengel et al. (2019) dan Nag (2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Gas buang mengalir 500 kg/s dengan c_p rata-rata 1,10 kJ/(kg·K) dan didinginkan dari 600 °C menjadi 250 °C. Abaikan kehilangan panas dan hitung panas yang tersedia; jawaban: Q̇_gas = 500 × 1,10 × 350 = 192.500 kW = 192,5 MW.</p>
  <h4>Batas Cakupan</h4><p>Perancangan detail evaporator, ekonomiser, dan superheater diserahkan ke Blueprint Buku 25 untuk PLTU Rankine, sedangkan karakterisasi aliran gas buang turbin dibahas pada bab turbin gas.</p>
  <h4>Keterkaitan</h4><p>Panas yang dihitung pada subbab ini menjadi masukan bottoming cycle dalam prinsip 9.A dan membatasi kerja turbin uap pada konfigurasi 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah hasil ṁcₚΔT dari kJ/s menjadi MW dengan faktor yang keliru atau mengabaikan kehilangan panas saat menyatakan energi gas buang sebagai panas uap.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi poros: single-shaft versus multi-shaft (1x1, 2x1, 3x1)</h3></summary>
  <p><strong>Catatan:</strong> Siapkan tiga skema berdampingan untuk 1x1, 2x1, dan 3x1, dengan jumlah turbin gas, HRSG, turbin uap, dan generator diberi label. Gunakan garis berbeda untuk aliran listrik dan aliran gas buang/uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan notasi 1x1, 2x1, dan 3x1 serta menghitung daya bersih gabungan dari daya unit gas, turbin uap, dan beban bantu.</p>
  <h4>Poin bahasan</h4><p>Notasi menyatakan jumlah turbin gas terhadap rangkaian turbin uap; single-shaft menggabungkan mesin pada satu rangkaian poros; multi-shaft memberi fleksibilitas pengoperasian dan tata letak berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konfigurasi single-shaft, turbin gas, turbin uap, dan generator tersusun pada satu rangkaian poros, sehingga tata letak dapat ringkas tetapi operasi turbin uap umumnya terkait dengan kondisi unit gas. Pada konfigurasi multi-shaft, turbin gas dan turbin uap memiliki generator atau rangkaian poros terpisah, yang memberi keleluasaan operasi dan pemeliharaan dengan kebutuhan tata letak berbeda (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Notasi 1x1 menyatakan satu turbin gas dan satu turbin uap, sedangkan 2x1 dan 3x1 lazim menyatakan dua atau tiga turbin gas yang memasok satu rangkaian turbin uap. Pilihan konfigurasi memengaruhi fleksibilitas beban, redundansi, biaya, dan pengaturan operasi, sebagaimana dibahas dalam konteks sistem pembangkit oleh Nag (2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah susunan 2x1 memiliki dua turbin gas masing-masing menghasilkan 250 MW dan satu turbin uap menghasilkan 240 MW. Jika beban bantu total 15 MW, hitung daya bersih saat seluruh unit beroperasi; jawaban: 250 + 250 + 240 − 15 = 725 MW.</p>
  <h4>Batas Cakupan</h4><p>Perincian sistem sinkronisasi generator dan proteksi poros berada pada bab sistem kelistrikan, sedangkan desain siklus uap turbin diserahkan ke Blueprint Buku 25 tentang PLTU Rankine.</p>
  <h4>Keterkaitan</h4><p>Daya bersih konfigurasi yang dibahas di sini menentukan batas sistem untuk neraca energi 9.B dan evaluasi efisiensi pada 9.D–9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan 2x1 sebagai dua turbin uap untuk satu turbin gas atau menjumlahkan daya bruto tanpa mengurangkan beban bantu.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan rumus efisiensi termal gabungan sebagai fungsi eta_GT dan eta_ST</h3></summary>
  <p><strong>Catatan:</strong> Tampilkan penurunan persamaan sebagai diagram aliran energi berurutan dari Q_f menjadi W_GT dan Q_sisa, lalu menjadi W_ST. Beri penekanan visual bahwa definisi η_ST pada persamaan harus dinyatakan secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan η_CC = η_GT + η_ST(1 − η_GT) dari definisi efisiensi yang dinyatakan dan menghitung efisiensi ideal gabungan.</p>
  <h4>Poin bahasan</h4><p>Kerja turbin gas dinyatakan terhadap masukan bahan bakar; energi sisa topping cycle menjadi basis η_ST; konsumsi bantu dan kehilangan tambahan menurunkan efisiensi pembangkit riil.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan masukan energi bahan bakar adalah Q_f, kerja bersih turbin gas W_GT = η_GT Q_f, dan energi yang tersisa setelah topping cycle tersedia bagi bottoming cycle sebesar Q_sisa = (1 − η_GT)Q_f. Jika η_ST didefinisikan sebagai rasio kerja turbin uap terhadap energi sisa tersebut, maka W_ST = η_ST(1 − η_GT)Q_f (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan demikian, efisiensi gabungan ideal pada definisi ini adalah η_CC = W_GT/Q_f + W_ST/Q_f = η_GT + η_ST(1 − η_GT); konsumsi bantu dan kehilangan tambahan perlu dimasukkan untuk analisis pembangkit riil. Untuk η_GT = 0,40 dan η_ST = 0,35, persamaan menghasilkan η_CC = 0,61 atau 61%, selaras dengan kerangka siklus dan neraca energi pada Çengel et al. (2019) dan Nag (2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan η_GT = 0,40 dan η_ST = 0,35, dengan η_ST didefinisikan terhadap energi sisa setelah siklus gas. Hitung efisiensi gabungan ideal; jawaban: η_CC = 0,40 + 0,35(1 − 0,40) = 0,61 atau 61%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan terperinci efisiensi Rankine dan definisi kerja bersih turbin uap diserahkan ke Blueprint Buku 25, sedangkan rugi pembakaran turbin gas dibahas pada bab siklus Brayton.</p>
  <h4>Keterkaitan</h4><p>Persamaan hasil penurunan ini menyediakan kerangka aljabar bagi contoh efisiensi di atas 60% pada subbab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan η_ST terhadap seluruh masukan bahan bakar, bukan terhadap energi sisa setelah kerja turbin gas, lalu memperoleh efisiensi gabungan yang tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>E. Contoh perhitungan numerik efisiensi siklus gabungan di atas 60%</h3></summary>
  <p><strong>Catatan:</strong> Buat lembar contoh hitungan yang menampilkan basis 900 MW, pembagian kerja turbin gas dan uap, serta hasil efisiensi. Sertakan diagram batang masukan energi, keluaran kerja, dan energi yang tidak menjadi kerja bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi gabungan dari daya bersih turbin gas dan turbin uap serta masukan bahan bakar, lalu menguji apakah hasilnya melampaui 60%.</p>
  <h4>Poin bahasan</h4><p>Efisiensi dihitung dari jumlah kerja bersih kedua siklus dibagi masukan bahan bakar; batas sistem harus mencakup beban bantu secara konsisten; ambang 60% dinilai dari hasil, bukan dari efisiensi komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan numerik siklus gabungan dimulai dengan menetapkan basis masukan energi bahan bakar dan menentukan kerja bersih tiap siklus pada batas sistem yang konsisten. Sebagai ilustrasi, jika η_GT = 0,42 dan η_ST = 0,33 terhadap energi sisa setelah siklus gas, maka η_CC = 0,42 + 0,33(1 − 0,42) = 0,6114 (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai tersebut setara dengan 61,14% sebelum koreksi terhadap beban bantu atau kehilangan lain yang belum tercakup dalam efisiensi komponen. Dalam evaluasi praktis, batas sistem, kondisi operasi, dan basis kalor bahan bakar harus dinyatakan agar perbandingan kinerja tidak menyesatkan (Nag, 2017; Çengel et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Pembangkit memiliki masukan bahan bakar 900 MW, kerja bersih turbin gas 378 MW, dan kerja bersih turbin uap 207 MW. Hitung efisiensi gabungan dan tentukan apakah nilainya melebihi 60%; jawaban: (378 + 207)/900 = 0,65 atau 65%, sehingga melebihi 60%.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci siklus uap diserahkan ke Blueprint Buku 25 untuk PLTU Rankine, sedangkan analisis efisiensi pembakaran ICE berada di Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Contoh numerik ini menerapkan definisi efisiensi 9.D dan menggunakan neraca gas buang 9.B sebagai konteks pemanfaatan energi bottoming cycle.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil terhadap ambang 60% setelah memasukkan daya bruto, padahal masukan atau keluaran yang digunakan tidak konsisten dengan batas efisiensi bersih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Heat Recovery Steam Generator (HRSG): Prinsip dan Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas HRSG sebagai penghubung termal antara gas buang turbin gas dan siklus uap pada PLTGU. Uraian dimulai dari susunan komponen dan profil temperatur, lalu membandingkan pilihan tingkat tekanan serta penggunaan pembakaran tambahan. Analisis perpindahan kalor dan pengendalian korosi dibahas sebagai batas penting dalam desain dan operasi. Materi ini membantu pembaca menilai kompromi antara pemulihan energi, fleksibilitas daya, dan keandalan peralatan, dengan acuan Nag (2017) dan Çengel et al. (2019).</p>
  <details>
  <summary><h3>A. Arsitektur HRSG horizontal dan vertikal serta komponen ekonomiser-evaporator-superheater</h3></summary>
  <p><strong>Catatan:</strong> Buat gambar potongan HRSG dengan label ekonomiser, evaporator, drum, dan superheater, disertai panah arah gas serta air/uap. Tampilkan inset yang membandingkan orientasi umum susunan horizontal dan vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan tata letak HRSG horizontal dan vertikal serta mengidentifikasi fungsi ekonomiser, evaporator, dan superheater pada lintasan gas-uap.</p>
  <h4>Poin bahasan</h4><p>Orientasi aliran gas dan pemasangan pipa menentukan konfigurasi permukaan; ekonomiser memanaskan air umpan, evaporator membangkitkan uap jenuh, dan superheater menaikkan temperatur uap; akses drainase dan pemeliharaan memengaruhi pemilihan tata letak.</p>
  <h4>Definisi &amp; notasi</h4><p>HRSG horizontal atau vertikal dibedakan berdasarkan orientasi aliran gas buang terhadap susunan permukaan perpindahan kalor dan arah pemasangan pipa, yang memengaruhi tata letak, drainase, serta akses pemeliharaan. Ekonomiser menaikkan temperatur air umpan tanpa mendidih, evaporator mengubah air jenuh menjadi campuran uap-air, dan superheater menaikkan temperatur uap di atas temperatur jenuh (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap bagian, laju perpindahan kalor dapat diperkirakan dengan Q̇ = U A ΔT_lm, dengan U dalam W/(m²·K), luas A dalam m², dan beda temperatur rata-rata logaritmik ΔT_lm dalam K. Susunan permukaan harus mempertimbangkan penurunan tekanan sisi gas dan air/uap serta ruang untuk pemuaian termal (Nag, 2017; Çengel et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah permukaan ekonomiser memiliki U = 80 W/(m²·K), A = 1.200 m², dan ΔT_lm = 90 K. Hitung laju perpindahan kalor; jawaban: Q̇ = 80 × 1.200 × 90 = 8.640.000 W = 8,64 MW.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rinci luas permukaan berbasis fouling dan desain mekanis pipa dibahas pada subbab 10.E, sedangkan desain boiler pembakaran PLTU Rankine dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Pengenalan susunan permukaan ini menjadi dasar membaca profil temperatur dan menentukan pinch serta approach point pada subbab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap orientasi horizontal atau vertikal mengubah urutan fungsi termodinamika ekonomiser, evaporator, dan superheater.</p>
  </details>
  <details>
  <summary><h3>B. Profil temperatur gas-uap dan definisi pinch point serta approach point</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram temperatur terhadap beban kalor dengan kurva gas dan kurva air-uap, serta tandai pinch point dan approach point. Sertakan tabel temperatur karakteristik yang menunjukkan lokasi pengukuran masing-masing beda temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan pinch point dari selisih temperatur gas keluar evaporator dan temperatur jenuh serta approach point dari selisih temperatur jenuh dan air keluar ekonomiser.</p>
  <h4>Poin bahasan</h4><p>Pinch point membandingkan gas keluar evaporator dengan temperatur jenuh; approach point membandingkan temperatur jenuh dengan air keluar ekonomiser; keduanya membatasi pemulihan kalor dan kebutuhan luas permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada diagram temperatur terhadap perpindahan kalor, kurva gas buang menurun saat panas dilepas, sedangkan lintasan air dan uap berubah melalui pemanasan, penguapan, dan pemanasan lanjut. Pinch point adalah beda temperatur antara gas keluar evaporator dan temperatur jenuh uap pada tekanan evaporator, sedangkan approach point adalah beda temperatur antara temperatur jenuh dan temperatur air keluar ekonomiser (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai pinch yang lebih kecil dapat meningkatkan pemulihan kalor, tetapi umumnya memerlukan luas permukaan perpindahan kalor lebih besar dan dapat menaikkan biaya. Profil temperatur juga harus menjaga beda temperatur positif di seluruh permukaan agar perpindahan kalor berlangsung dari gas ke fluida kerja (Nag, 2017; Çengel et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan evaporator tertentu, temperatur jenuh adalah 150 °C, gas keluar evaporator 165 °C, dan air keluar ekonomiser 138 °C. Hitung pinch point dan approach point; jawaban: pinch = 165 − 150 = 15 K dan approach = 150 − 138 = 12 K.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan jumlah tingkat tekanan berdasarkan pencocokan kurva temperatur dibahas pada subbab 10.C, sementara detail koefisien perpindahan kalor dan korosi dibahas pada subbab 10.E.</p>
  <h4>Keterkaitan</h4><p>Definisi pinch dan approach mengubah profil temperatur pada subbab ini menjadi kriteria pembanding konfigurasi HRSG pada subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pinch point dengan approach point atau menghitung keduanya menggunakan pasangan temperatur yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan HRSG tekanan tunggal, ganda, dan tiga tekanan dengan reheat</h3></summary>
  <p><strong>Catatan:</strong> Buat tiga diagram profil temperatur gas-uap yang sebanding untuk HRSG tekanan tunggal, ganda, dan tiga tekanan dengan reheat. Tambahkan tabel ringkas jumlah tingkat tekanan, kebutuhan komponen utama, dan asumsi efisiensi pemanfaatan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan HRSG tekanan tunggal, ganda, dan tiga tekanan dengan reheat berdasarkan kecocokan profil temperatur gas-uap dan pemanfaatan kalor.</p>
  <h4>Poin bahasan</h4><p>Tekanan tunggal memiliki satu tingkat penguapan; tekanan ganda dan tiga tekanan menambah tingkat evaporasi untuk mencocokkan kurva gas; reheat mengembalikan uap keluaran turbin HP ke HRSG sebelum ekspansi berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>HRSG tekanan tunggal memiliki satu tingkat penguapan, sedangkan rancangan tekanan ganda dan tiga tekanan menambahkan tingkat tekanan untuk mencocokkan profil temperatur gas dengan kebutuhan pemanasan air dan pembangkitan uap. Pencocokan yang lebih baik dapat mengurangi energi gas buang yang masih tersisa, tetapi menambah drum, permukaan pemanas, instrumentasi, dan kompleksitas pengendalian (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem tiga tekanan dengan reheat, uap dari turbin tekanan tinggi dikembalikan ke HRSG untuk dipanaskan kembali sebelum masuk ke tingkat turbin berikutnya. Evaluasi pilihan perlu mempertimbangkan temperatur gas masuk, kondisi uap, beban operasi, serta biaya dan kinerja keseluruhan siklus (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Gas buang memberikan panas 120 MW kepada HRSG; efisiensi pemanfaatan panas yang diasumsikan adalah 72% untuk tekanan tunggal, 80% untuk tekanan ganda, dan 84% untuk tiga tekanan. Hitung panas yang diterima fluida kerja pada tiap pilihan; jawaban: 86,4 MW, 96,0 MW, dan 100,8 MW, berturut-turut.</p>
  <h4>Batas Cakupan</h4><p>Analisis rinci ekspansi uap pada turbin HP-IP-LP diserahkan ke subbab 11.A, sedangkan pembangkitan uap pada boiler PLTU Rankine konvensional dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Pemilihan konfigurasi dan batas pemulihan panas menjadi acuan untuk menilai tambahan pembangkitan uap melalui duct burner pada subbab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan konfigurasi tiga tekanan selalu paling ekonomis tanpa memperhitungkan biaya permukaan tambahan, kondisi operasi, dan nilai daya keluaran.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan supplemental firing (duct burner) untuk fleksibilitas daya</h3></summary>
  <p><strong>Catatan:</strong> Buat skema saluran gas yang menunjukkan turbin gas, duct burner, permukaan HRSG, dan titik pengukuran temperatur sebelum serta sesudah pembakaran tambahan. Tambahkan diagram batang yang membedakan energi bahan bakar tambahan dari panas yang diterima aliran gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kebutuhan masukan bahan bakar duct burner dari kenaikan entalpi aliran gas dan efisiensi pemindahan energi pembakaran.</p>
  <h4>Poin bahasan</h4><p>Duct burner membakar bahan bakar di antara turbin gas dan HRSG; kenaikan temperatur gas memperbesar suplai kalor ke siklus uap; operasi dibatasi kapasitas komponen, emisi, dan temperatur material.</p>
  <h4>Definisi &amp; notasi</h4><p>Supplemental firing membakar bahan bakar tambahan pada saluran gas buang di antara turbin gas dan permukaan HRSG untuk menaikkan temperatur gas yang memasuki bagian pemulihan panas. Kenaikan temperatur tersebut dapat meningkatkan laju pembangkitan uap dan keluaran turbin uap, tetapi efisiensi terhadap bahan bakar tambahan harus dinilai bersama konsumsi bahan bakar keseluruhan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan awal energi bahan bakar dapat memakai Q̇_fuel = Q̇_add/η_burner, sementara temperatur gas aktual ditentukan oleh pencampuran dan perpindahan kalor serta batas material. Pembakaran tambahan juga memengaruhi emisi dan perlu dipertimbangkan dalam batas operasi peralatan (Nag, 2017; Heywood, 2018, untuk konteks pembakaran dan emisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Duct burner menaikkan temperatur aliran gas 500 kg/s dengan c_p = 1,10 kJ/(kg·K) sebesar 100 K. Jika efisiensi pemindahan energi pembakaran ke aliran gas adalah 90%, hitung masukan energi bahan bakar; jawaban: Q̇_add = 500 × 1,10 × 100 = 55 MW, sehingga Q̇_fuel = 55/0,90 = 61,1 MW.</p>
  <h4>Batas Cakupan</h4><p>Perancangan pembakar, kinetika pembakaran, dan sistem pengendalian emisi tidak diuraikan di sini; pembakaran pada mesin ICE dirujuk ke Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Tambahan kalor yang dihasilkan duct burner mengubah kondisi masuk permukaan HRSG, sehingga perlu dievaluasi bersama batas perpindahan kalor pada subbab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung energi bahan bakar sebagai laju kenaikan entalpi gas tanpa membagi dengan efisiensi burner.</p>
  </details>
  <details>
  <summary><h3>E. Analisis perpindahan kalor dan pencegahan korosi titik embun asam</h3></summary>
  <p><strong>Catatan:</strong> Buat grafik temperatur gas dan temperatur logam sepanjang permukaan HRSG dengan garis batas titik embun asam serta wilayah risiko kondensasi. Tambahkan diagram sebab-akibat yang menghubungkan temperatur rendah, kondensasi, dan korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi laju perpindahan kalor permukaan HRSG dan margin temperatur logam terhadap temperatur titik embun asam yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Laju kalor dipengaruhi U, luas permukaan, beda temperatur, aliran, dan fouling; kondensasi asam dapat terjadi pada permukaan gas buang yang cukup dingin; margin temperatur logam menjadi indikator awal risiko korosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan kalor pada HRSG dipengaruhi oleh koefisien perpindahan kalor menyeluruh, luas permukaan, beda temperatur, laju aliran, dan kondisi pengotoran pada sisi gas maupun air/uap. Pada sisi gas buang yang mengandung senyawa pembentuk asam, permukaan yang terlalu dingin dapat mengalami kondensasi asam dan korosi titik embun (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencegahan dilakukan dengan menjaga temperatur logam dan gas pada permukaan kritis di atas temperatur kondensasi yang relevan, sekaligus mengendalikan bahan bakar, deposit, dan kondisi operasi. Evaluasi batas temperatur harus menggunakan komposisi gas dan kondisi aktual; perhitungan dasar perpindahan kalor mengikuti Çengel et al. (2019), sedangkan pertimbangan desain pembangkit dirujuk pada Nag (2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk studi awal, gunakan temperatur titik embun asam asumsi 135 °C dan temperatur logam minimum terukur 148 °C. Hitung margin temperatur dan tentukan apakah batas minimum studi sebesar 10 K terpenuhi; jawaban: margin = 148 − 135 = 13 K, sehingga batas terpenuhi dengan kelebihan 3 K.</p>
  <h4>Batas Cakupan</h4><p>Analisis kimia rinci bahan bakar dan pemilihan material tahan korosi berada di luar cakupan subbab ini, sedangkan korosi boiler pembakaran PLTU dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Batas perpindahan kalor HRSG yang ditetapkan di sini menentukan kondisi uap yang kemudian mengembang pada turbin HP-IP-LP di subbab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan temperatur gas curah dengan titik embun asam lalu menganggapnya sebagai bukti bahwa temperatur logam permukaan juga aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Turbin Uap dan Sistem Kondensasi pada Bottoming Cycle</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aliran energi dan uap dari HRSG melalui turbin uap hingga sistem kondensasi pada siklus bawah PLTGU. Pembahasan bergerak dari konfigurasi turbin dan pengoperasian bypass menuju pilihan pendinginan, vakum kondensor, serta pengondisian air umpan. Hubungan antara tekanan kondensor, kerja turbin, dan mutu uap dijelaskan melalui prinsip termodinamika dan batas operasi peralatan. Materi ini membantu mahasiswa menilai kompromi kinerja, keandalan, dan kebutuhan air pada pembangkit nyata (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Konfigurasi turbin uap HP-IP-LP pada PLTGU modern</h3></summary>
  <p><strong>Catatan:</strong> Buat skema aliran HRSG tiga tekanan, reheater, dan lintasan uap HP-IP-LP yang menandai titik ekstraksi serta sambungan ke kondensor. Sertakan diagram T-s sederhana dengan tahapan ekspansi dan reheating.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kerja turbin uap gabungan dari laju alir massa dan penurunan entalpi aktual pada lintasan HP serta IP-LP.</p>
  <h4>Poin bahasan</h4><p>Uap HRSG tekanan tinggi mengembang di turbin HP; aliran dapat dikembalikan ke HRSG untuk reheat sebelum masuk IP; aliran IP dan LP menghasilkan kerja lanjutan hingga tekanan kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konfigurasi tiga tingkat tekanan, uap HP dari HRSG mengembang lebih dahulu di turbin HP, lalu dapat kembali ke HRSG untuk dipanaskan ulang sebelum memasuki turbin IP dan LP. Uap dari tingkat tekanan menengah HRSG dapat masuk ke turbin IP, sedangkan uap tekanan rendah memasok turbin LP sesuai tata letak dan kondisi operasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian ekspansi membantu memanfaatkan panas gas buang pada beberapa tingkat temperatur serta mengendalikan kelembapan uap di keluaran LP. Kerja ideal tiap lintasan dapat dinyatakan sebagai penurunan entalpi, sementara kerja aktual dipengaruhi efisiensi isentropik dan rugi tekanan; konsep ekspansi turbin dibahas oleh Nag (2017) dan Çengel, Boles, & Kanoğlu (2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin HP menerima uap 25 kg/s dengan penurunan entalpi aktual 420 kJ/kg, dan turbin IP-LP menerima 30 kg/s dengan penurunan entalpi aktual gabungan 500 kJ/kg. Abaikan rugi mekanis; hitung daya poros total. Jawaban: 25×420 + 30×500 = 25.500 kW = 25,5 MW.</p>
  <h4>Batas Cakupan</h4><p>Desain sudu, segel, dan analisis mekanis rotor tidak dibahas, sedangkan konfigurasi turbin uap pada PLTU Rankine dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Kondisi uap masuk turbin yang dibentuk HRSG pada subbab 10.C menjadi masukan ekspansi HP-IP-LP sebelum sistem bypass dibahas pada subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan penurunan entalpi beberapa lintasan tanpa mencocokkan laju alir massa masing-masing, khususnya setelah aliran reheat bercampur atau bercabang.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi steam bypass untuk operasi cepat dan perlindungan HRSG</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan skema katup bypass HP dan LP, desuperheater, jalur ke kondensor, serta interlock dasar dengan turbin dan HRSG. Tambahkan grafik tekanan dan temperatur selama start-up untuk membedakan jalur operasi normal dan bypass.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju energi termal yang harus ditangani sistem penerima ketika aliran uap dialihkan melalui bypass dan diturunkan entalpinya.</p>
  <h4>Poin bahasan</h4><p>Bypass mengalihkan uap saat turbin belum siap atau mengalami trip; katup mengatur tekanan dan desuperheater mengendalikan kondisi uap; pelepasan bypass mengurangi kerja ekspansi dan membebani sistem penerima.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem steam bypass mengalihkan uap dari header atau keluaran turbin menuju kondensor atau jalur pembuangan yang dirancang khusus ketika turbin belum siap menerima uap. Katup pengurang tekanan dan desuperheater mengendalikan tekanan serta temperatur uap agar kondisi masuk ke kondensor dan HRSG tetap dalam batas yang ditentukan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat start-up atau trip, bypass mengurangi perubahan tekanan mendadak dan membantu mencegah tegangan termal berlebih pada pipa, drum, dan komponen HRSG. Operasi bypass tetap menimbulkan kehilangan kerja ekspansi dan harus dikoordinasikan dengan laju pemanasan serta mutu uap (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran bypass 18 kg/s diturunkan entalpinya dari 3.400 menjadi 2.700 kJ/kg sebelum masuk ke sistem penerima. Hitung laju pelepasan energi termal yang harus ditangani, dengan mengabaikan perubahan energi kinetik. Jawaban: 18×(3.400−2.700) = 12.600 kW = 12,6 MW.</p>
  <h4>Batas Cakupan</h4><p>Logika interlock, instrumen keselamatan, dan desain rinci katup tidak dibahas; prosedur transien mesin ICE dirujuk ke Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Bypass melindungi HRSG dan turbin selama perubahan operasi, sedangkan pengelolaan panas setelah ekspansi normal bergantung pada pilihan sistem pendinginan di subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan entalpi pada bypass menjadi kerja turbin, padahal energi tersebut dilepas ke kondensor atau sistem penerima.</p>
  </details>
  <details>
  <summary><h3>C. Pilihan sistem pendinginan: once-through, cooling tower, dan ACC</h3></summary>
  <p><strong>Catatan:</strong> Buat tiga skema berdampingan untuk once-through, cooling tower, dan ACC, dengan arah aliran panas, air, dan udara. Sajikan tabel ringkas yang membandingkan kebutuhan air, konsumsi bantu, dan sensitivitas terhadap cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan jalur pembuangan kalor dan kebutuhan air pada sistem once-through, cooling tower, dan air-cooled condenser.</p>
  <h4>Poin bahasan</h4><p>Once-through melewatkan air sumber melalui kondensor sekali; cooling tower mensirkulasikan air dan membuang kalor melalui evaporasi; ACC memindahkan kalor ke udara melalui pipa bersirip dan kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem once-through mengambil air dalam jumlah besar, melewatkannya sekali melalui kondensor, lalu mengembalikannya dengan pengendalian temperatur dan dampak termal. Cooling tower mensirkulasikan air kondensor dan membuang panas terutama melalui penguapan, sehingga kebutuhan pengambilan air lebih rendah tetapi terdapat konsumsi air dan daya kipas atau pompa (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Air-cooled condenser (ACC) memindahkan panas langsung ke udara melalui pipa bersirip, mengurangi ketergantungan pada air tetapi kinerjanya sensitif terhadap temperatur udara dan daya kipas. Pemilihan sistem menimbang kondisi lokasi, kebutuhan air, tekanan kondensor, konsumsi bantu, dan dampak lingkungan (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Kondensor membuang panas 120 MW ke aliran air pendingin 4.000 kg/s. Dengan kalor jenis air 4,18 kJ/(kg·K), hitung kenaikan temperatur air. Jawaban: ΔT = 120.000/(4.000×4,18) = 7,18 K, atau sekitar 7,2 °C.</p>
  <h4>Batas Cakupan</h4><p>Perizinan pengambilan air, dampak ekologis lokasi, dan desain menara rinci berada di luar cakupan; sistem pendingin pembangkit uap PLTU dibahas dalam Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Pilihan media dan konfigurasi pendinginan menetapkan kondisi kondensor yang memengaruhi vakum serta kerja neto pada subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kenaikan temperatur air pendingin dengan laju kalor dalam MW tanpa mengonversinya ke kJ/s sebelum membagi dengan laju kapasitas kalor.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh tekanan vakum kondensor terhadap kerja neto bottoming cycle</h3></summary>
  <p><strong>Catatan:</strong> Sajikan diagram T-s yang membandingkan ekspansi ke dua tekanan kondensor dan menunjukkan kenaikan kerja serta perubahan kualitas uap. Tambahkan grafik konseptual tekanan kondensor terhadap daya neto dan batas kelembapan keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan kerja neto bottoming cycle akibat perubahan penurunan entalpi turbin setelah memperhitungkan tambahan daya bantu sistem vakum atau kipas.</p>
  <h4>Poin bahasan</h4><p>Tekanan kondensor lebih rendah umumnya memperbesar ekspansi turbin LP; daya tambahan peralatan vakum dan pendinginan mengurangi manfaat bruto; batasnya ditentukan kondisi pendingin, kelembapan uap, dan keandalan sudu LP.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kondensor yang lebih rendah memperbesar rasio ekspansi uap dan umumnya meningkatkan penurunan entalpi turbin LP, sehingga kerja spesifik turbin bertambah. Perbaikan tersebut dibatasi oleh temperatur air atau udara pendingin, kebocoran udara, kemampuan sistem vakum, serta meningkatnya kelembapan uap di ujung ekspansi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan yang terlalu rendah juga dapat memperbesar risiko erosi sudu LP dan menurunkan keandalan, sehingga tekanan optimum tidak selalu sama dengan tekanan minimum yang dapat dicapai. Perubahan kerja dapat diperkirakan dari laju uap dikalikan perubahan penurunan entalpi aktual, dengan tetap memperhitungkan daya bantu sistem kondensasi (Çengel, Boles, & Kanoğlu, 2019; Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju alir uap 40 kg/s, penurunan tekanan kondensor meningkatkan penurunan entalpi aktual turbin sebesar 25 kJ/kg. Pompa vakum dan kipas tambahan memakai daya 0,20 MW. Hitung kenaikan kerja neto. Jawaban: 40×25 = 1,00 MW bruto; kenaikan neto = 1,00−0,20 = 0,80 MW.</p>
  <h4>Batas Cakupan</h4><p>Desain aerodinamika sudu LP dan perhitungan sistem ejektor atau pompa vakum tidak dirinci, sedangkan siklus kondensor PLTU Rankine dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Kinerja tekanan kondensor bergantung pada kemampuan sistem pendinginan di subbab 11.C dan berdampak pada neraca daya yang dirangkum dalam Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap penurunan tekanan kondensor menaikkan daya neto sebesar kenaikan kerja turbin tanpa mengurangi daya tambahan peralatan.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan kualitas air umpan dan deaerasi terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Buat skema deaerator dengan aliran air, uap pemanas, ventilasi gas, tangki penyimpanan, dan pompa air umpan. Sertakan tabel parameter mutu air yang dipantau tanpa menetapkan batas numerik universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kebutuhan panas ideal deaerator dari laju alir air umpan, perubahan temperatur, dan kalor jenis air.</p>
  <h4>Poin bahasan</h4><p>Deaerator memanaskan air umpan dan melepaskan gas terlarut; ekstraksi uap memasok panas tetapi mengubah neraca massa dan energi turbin; pengendalian pH, konduktivitas, oksigen, dan blowdown melindungi HRSG.</p>
  <h4>Definisi &amp; notasi</h4><p>Air umpan HRSG perlu dikendalikan dari sisi oksigen terlarut, konduktivitas, pH, dan kontaminan agar korosi, pengendapan, serta kerusakan perpindahan panas dapat ditekan. Deaerator memanaskan air dan mengontakkannya dengan uap untuk mengurangi kelarutan gas nonkondensabel, terutama oksigen, sebelum air dipompa ke HRSG (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi deaerator dengan ekstraksi uap atau aliran uap tekanan rendah dapat mengurangi kebutuhan pemanasan eksternal, tetapi mengubah neraca massa dan energi siklus. Pemantauan kimia air dan pengendalian blowdown melengkapi desain termal dalam menjaga mutu operasi (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Air umpan 50 kg/s dipanaskan di deaerator dari 30 °C menjadi 105 °C. Dengan kalor jenis 4,18 kJ/(kg·K), hitung kebutuhan panas ideal, abaikan kehilangan. Jawaban: 50×4,18×75 = 15.675 kW, atau 15,7 MW.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi kimia lengkap air-uap dan analisis siklus blowdown tidak dikembangkan di sini, sedangkan pengolahan air boiler PLTU Rankine dirujuk ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Kualitas serta temperatur air dari sistem deaerasi menentukan kondisi masuk ekonomiser HRSG yang diperkenalkan pada subbab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panas deaerator dari kenaikan temperatur saja tanpa menyatakan asumsi kalor jenis konstan dan mengabaikan panas ekstraksi atau kehilangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kinerja Operasional: Keluaran Daya, Heat Rate, dan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka kuantitatif untuk menilai kinerja PLTG sederhana dan PLTGU melalui keluaran daya, heat rate, serta efisiensi pada berbagai kondisi beban. Definisi gross dan net serta basis LHV dan HHV dijelaskan agar hasil pengukuran dan perbandingan tidak rancu. Selanjutnya, kurva beban parsial, konsumsi daya bantu, dan perbedaan antara kinerja desain dengan capaian tahunan dianalisis. Bab ditutup dengan strategi pemeliharaan kinerja yang menghubungkan degradasi komponen dan mutu operasi dengan indikator termal pembangkit (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <details>
  <summary><h3>A. Definisi Gross/Net Output, Heat Rate (kJ/kWh), dan basis LHV versus HHV</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram batas ukur gross dan net yang menandai generator serta seluruh beban bantu. Tambahkan bagan konversi heat rate–efisiensi dan perbandingan konseptual LHV dengan HHV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung net output, heat rate, dan efisiensi listrik dengan batas ukur yang konsisten serta mengidentifikasi basis LHV atau HHV bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Gross output diukur pada terminal generator; net output mengurangi daya bantu; heat rate mengaitkan energi bahan bakar dengan listrik dan harus menyebut basis LHV atau HHV.</p>
  <h4>Definisi &amp; notasi</h4><p>Gross output adalah daya listrik pada terminal generator, sedangkan net output mengurangi konsumsi internal seperti pompa, kipas, sistem bahan bakar, dan peralatan pengendali emisi. Heat rate berbasis energi bahan bakar per energi listrik, sehingga untuk heat input dalam kJ/h dan keluaran dalam kW nilainya dinyatakan sebagai kJ/kWh setelah memperhitungkan satuan waktu secara konsisten (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi termal listrik terkait dengan heat rate melalui η = 3.600/HR apabila HR dinyatakan dalam kJ/kWh. Nilai berbasis HHV lebih rendah efisiensinya daripada basis LHV untuk masukan bahan bakar yang sama karena HHV mencakup panas kondensasi uap air, sedangkan LHV tidak (Çengel, Boles, & Kanoğlu, 2019; Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit PLTGU menerima energi bahan bakar 1.800 GJ/h (setara 500 MW termal), menghasilkan gross 300 MW, dan mengonsumsi daya bantu 15 MW. Hitung heat rate net dan efisiensi net. Jawaban: daya net = 285 MW (285.000 kW); HR_net = 1.800.000.000 kJ/h / 285.000 kW ≈ 6.316 kJ/kWh (efisiensi net ≈ 57,0%).</p>
  <h4>Batas Cakupan</h4><p>Metode pengujian penerimaan dan koreksi kondisi lingkungan tidak dibahas, sedangkan penilaian efisiensi mesin ICE dirujuk ke Blueprint Buku 24 dan pembangkit Rankine ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Definisi metrik kinerja pada subbab ini menjadi dasar membandingkan respons heat rate terhadap beban parsial pada subbab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konsumsi bahan bakar berbasis LHV dengan efisiensi berbasis HHV atau memakai gross output sebagai penyebut heat rate net.</p>
  </details>
  <details>
  <summary><h3>B. Kurva beban parsial (part-load) pada PLTG sederhana versus PLTGU</h3></summary>
  <p><strong>Catatan:</strong> Tampilkan kurva heat rate terhadap beban relatif untuk PLTG sederhana dan PLTGU, dengan sumbu dan basis pengukuran yang jelas. Tandai wilayah beban minimum serta catat bahwa bentuk kurva aktual bergantung pada desain unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju masukan panas PLTG dan PLTGU pada titik beban parsial dari keluaran listrik dan heat rate masing-masing.</p>
  <h4>Poin bahasan</h4><p>PLTG sederhana merespons pengurangan beban melalui perubahan aliran bahan bakar dan kondisi turbin; PLTGU turut dipengaruhi respons HRSG dan turbin uap; perbandingan memerlukan basis net atau gross dan kondisi lingkungan yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PLTG sederhana, penurunan beban biasanya dilakukan dengan mengurangi aliran bahan bakar dan mengatur kondisi turbin, yang dapat menurunkan temperatur masuk turbin serta efisiensi kompresor-turbin. PLTGU memperoleh tambahan daya dari uap HRSG, tetapi respons siklus bawah tertunda dan bergantung pada temperatur serta laju aliran gas buang (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibatnya, heat rate pada beban parsial umumnya berbeda dari nilai desain dan bentuk kurvanya dipengaruhi oleh konfigurasi, kondisi lingkungan, serta strategi pengaturan. Perbandingan harus menggunakan titik beban, basis bahan bakar, dan batas pengukuran yang sama (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban 50%, PLTG menghasilkan 100 MW dengan heat rate 9.000 kJ/kWh, sedangkan PLTGU menghasilkan 150 MW dengan heat rate 7.200 kJ/kWh. Hitung laju masukan panas masing-masing. Jawaban: PLTG = (100.000 kW × 9.000 kJ/kWh) / 3.600 s/h = 250.000 kJ/s = 250 MW termal (efisiensi 40%); PLTGU = (150.000 kW × 7.200 kJ/kWh) / 3.600 s/h = 300.000 kJ/s = 300 MW termal (efisiensi 50%).</p>
  <h4>Batas Cakupan</h4><p>Peta kendali rinci turbin gas dan pemodelan transien HRSG tidak diuraikan, sedangkan karakteristik beban parsial mesin ICE dirujuk ke Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Perubahan keluaran dan heat rate terhadap beban harus dibaca bersama konsumsi peralatan bantu yang dirinci pada subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan heat rate kedua konfigurasi tanpa memastikan titik beban, basis keluaran, dan batas pengukuran yang setara.</p>
  </details>
  <details>
  <summary><h3>C. Konsumsi daya bantu (auxiliary power) pada siklus gabungan</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram aliran daya dari generator ke bus gross dan net dengan cabang untuk kelompok beban bantu utama. Sajikan tabel kontribusi daya bantu dalam MW dan persentase dari gross.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjumlahkan beban pompa, kipas, dan peralatan lain untuk menghitung net output serta persentase daya bantu terhadap gross output.</p>
  <h4>Poin bahasan</h4><p>Beban bantu mencakup pompa kondensat dan air umpan, sistem air pendingin, kipas cooling tower atau ACC, serta peralatan bahan bakar; net output adalah gross output dikurangi seluruh beban dalam batas ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya bantu PLTGU mencakup pompa kondensat dan air umpan, pompa air pendingin, kipas menara pendingin atau ACC, sistem bahan bakar, dan peralatan kendali. Daya bersih diperoleh dengan mengurangkan total beban tersebut dari keluaran generator, sehingga perubahan konfigurasi pendinginan dapat mengubah kinerja net meskipun daya bruto hampir tetap (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsumsi pompa dipengaruhi laju alir, kenaikan tekanan, dan efisiensi; perkiraan hidrauliknya mengikuti P ≈ ṁΔp/(ρη). Kinerja harus dilaporkan dengan batas sistem yang konsisten agar perbandingan gross dan net tidak menyesatkan (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator menghasilkan 500 MW gross; pompa air pendingin memakai 8 MW, pompa umpan 5 MW, dan beban lainnya 7 MW. Hitung net output dan persentase daya bantu terhadap gross. Jawaban: net = 480 MW; daya bantu = 20/500×100% = 4%.</p>
  <h4>Batas Cakupan</h4><p>Perancangan motor dan analisis rinci hidraulika pompa tidak dibahas, sedangkan konsumsi bantu pembangkit ICE dan PLTU dirujuk masing-masing ke Blueprint Buku 24 dan Buku 25.</p>
  <h4>Keterkaitan</h4><p>Daya bantu yang dikurangkan dari gross output menentukan net output untuk perhitungan kinerja pada subbab 12.A dan perbandingan beban pada subbab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan sebagian beban bantu saja atau mencampur daya sesaat dalam MW dengan energi listrik dalam MWh.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi puncak desain dengan efisiensi rata-rata tahunan</h3></summary>
  <p><strong>Catatan:</strong> Buat grafik batang yang membedakan efisiensi desain, efisiensi saat kondisi aktual, dan rata-rata tahunan berbobot energi. Tambahkan kotak metodologi yang menjelaskan batas ukur serta basis LHV/HHV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi tahunan berbobot energi dari data keluaran listrik dan masukan bahan bakar tiap periode operasi.</p>
  <h4>Poin bahasan</h4><p>Efisiensi desain berlaku pada kondisi rujukan tertentu; efisiensi tahunan mencakup variasi beban, lingkungan, dan gangguan; rasio total listrik terhadap total energi bahan bakar berbeda dari rata-rata aritmetika efisiensi per jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi puncak desain biasanya ditetapkan pada kondisi rujukan tertentu, misalnya temperatur lingkungan, beban, mutu bahan bakar, dan kebersihan permukaan perpindahan panas. Efisiensi rata-rata tahunan mencerminkan operasi aktual berbobot energi, termasuk start-stop, beban parsial, variasi cuaca, degradasi, serta pemeliharaan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena itu, rata-rata aritmetika efisiensi tiap jam tidak selalu sama dengan efisiensi tahunan berbasis total listrik dibagi total energi bahan bakar. Perbandingan yang bermakna memerlukan periode, batas ukur, dan basis LHV atau HHV yang seragam (Nag, 2017; Çengel, Boles, & Kanoğlu, 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit beroperasi 2.000 jam pada efisiensi 60% dan 4.000 jam pada efisiensi 50%, dengan daya net konstan pada kedua periode. Hitung efisiensi rata-rata tahunan berbasis total energi listrik dibagi total masukan energi bahan bakar. Jawaban: η_tahunan = (2.000 + 4.000) / ((2.000/0,60) + (4.000/0,50)) = 6.000 / 11.333,33 ≈ 0,5294, atau 52,94%.</p>
  <h4>Batas Cakupan</h4><p>Metode verifikasi kontraktual dan audit energi lengkap berada di luar cakupan; pembandingan efisiensi tahunan unit ICE dirujuk ke Blueprint Buku 24 dan unit Rankine ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Hasil rata-rata tahunan mengukur dampak operasi aktual yang melengkapi kurva beban parsial pada subbab 12.B dan tren degradasi pada subbab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan efisiensi antarperiode tanpa pembobotan energi ketika daya keluaran atau lama operasi tiap periode berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pemeliharaan kinerja untuk meminimalkan degradasi jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram alir pemantauan kinerja dari pengumpulan data, koreksi kondisi lingkungan, analisis tren, hingga tindakan pemeliharaan dan verifikasi. Sertakan grafik tren heat rate dan vakum kondensor sebelum serta sesudah tindakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pengurangan laju masukan panas setelah pemeliharaan dari perubahan heat rate pada keluaran net yang tetap.</p>
  <h4>Poin bahasan</h4><p>Fouling kompresor, kebocoran, perubahan kelonggaran, deposit HRSG, dan kinerja kondensor dapat menaikkan heat rate; tren perlu dikoreksi terhadap kondisi lingkungan dan beban; evaluasi pemeliharaan membandingkan kondisi sebelum dan sesudah pada batas ukur yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Degradasi kinerja dapat berasal dari pengotoran kompresor, kebocoran, perubahan kelonggaran, fouling permukaan HRSG, serta penurunan kondisi kondensor. Pemantauan heat rate, keluaran terkoreksi terhadap kondisi lingkungan, tekanan diferensial, temperatur gas buang, dan vakum kondensor membantu membedakan perubahan proses dari variasi cuaca atau beban (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencucian kompresor, pembersihan sisi gas HRSG, pemeriksaan kebocoran, dan pemeliharaan sistem pendinginan perlu dijadwalkan berdasarkan tren serta rekomendasi operasi unit. Evaluasi sebelum-sesudah tindakan harus memakai batas ukur dan kondisi rujukan yang konsisten agar manfaat pemulihan dapat dihitung (Nag, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum pemeliharaan, heat rate unit 7.600 kJ/kWh; setelahnya 7.450 kJ/kWh pada daya net 400 MW. Hitung pengurangan laju masukan panas pada keluaran tetap. Jawaban: ΔHR = 150 kJ/kWh; pengurangan = 150×400.000/3.600 = 16.667 kW, atau sekitar 16,7 MW termal.</p>
  <h4>Batas Cakupan</h4><p>Prosedur inspeksi komponen dan penjadwalan overhaul rinci tidak dibahas, sedangkan pemeliharaan kinerja mesin ICE dirujuk ke Blueprint Buku 24 dan boiler Rankine ke Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Perubahan heat rate setelah tindakan pemeliharaan memengaruhi efisiensi rata-rata aktual yang dinilai pada subbab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan selisih heat rate dengan daya dalam MW tanpa mengonversi daya ke kW saat memperoleh laju masukan panas dalam kJ/s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fleksibilitas Operasi, Ramp Rate, dan Siklus Start–Stop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana kondisi termal peralatan dan batas operasi menentukan kemampuan PLTGU untuk memulai operasi, menaikkan atau menurunkan beban, serta bertahan pada beban minimum. Pembahasan bergerak dari klasifikasi start dan laju ramp, menuju tegangan termal, batas emisi, dan penggunaan bypass turbin uap. Pemahaman ini penting untuk mengoperasikan pembangkit secara aman sekaligus mendukung penyeimbangan sistem tenaga dengan porsi energi terbarukan yang berubah-ubah.</p>
  <details>
  <summary><h3>A. Klasifikasi hot start, warm start, dan cold start serta waktu sinkronisasi</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram garis waktu start yang membedakan tahap pemeriksaan, purging, penyalaan, akselerasi, sinkronisasi, dan pembebanan. Sertakan tabel perbandingan karakteristik hot, warm, dan cold start tanpa menetapkan ambang waktu universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan hot, warm, dan cold start berdasarkan kondisi termal logam turbin dan HRSG serta menentukan waktu dari awal prosedur sampai sinkronisasi.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi mengikuti temperatur komponen dan kriteria pabrikan; waktu sinkronisasi mencakup pemeriksaan, purging, penyalaan, akselerasi, dan pencocokan tegangan, frekuensi, serta sudut fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi start ditentukan terutama oleh temperatur logam turbin dan HRSG sebelum penyalaan, bukan semata-mata oleh lama unit berhenti; batas waktu hot, warm, dan cold bergantung pada desain pabrikan. Pada hot start, komponen masih panas sehingga pemanasan awal dan penyamaan temperatur dapat dipersingkat, sedangkan cold start memerlukan pemanasan bertahap untuk membatasi gradien temperatur dan tegangan termal (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu sampai sinkronisasi mencakup pemeriksaan kesiapan, purging, penyalaan, akselerasi, dan pencocokan tegangan, frekuensi, serta sudut fasa generator. Setelah sinkronisasi, kenaikan beban tetap dibatasi oleh respons turbin gas dan kemampuan HRSG serta turbin uap menerima energi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit memiliki jadwal start hot 45 menit dan cold 180 menit hingga sinkronisasi. Jika unit berhenti selama 8 jam dan prosedur operasi mengklasifikasikannya sebagai hot start, tentukan penghematan waktu terhadap cold start; jawaban: 180 − 45 = 135 menit.</p>
  <h4>Batas Cakupan</h4><p>Penetapan batas temperatur dan waktu antarjenis start mengikuti data pabrikan, sedangkan batas laju kenaikan beban setelah sinkronisasi dibahas pada Subbab 13.B.</p>
  <h4>Keterkaitan</h4><p>Klasifikasi start menetapkan kondisi awal untuk analisis ramp rate pada Subbab 13.B dan tegangan termal drum serta rotor pada Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menggolongkan start hanya dari lama unit berhenti dapat keliru karena temperatur logam sebelum penyalaan, bukan durasi henti semata, menentukan kategori sesuai kriteria pabrikan.</p>
  </details>
  <details>
  <summary><h3>B. Kemampuan ramp rate (MW/menit) untuk mengimbangi intermitensi EBT</h3></summary>
  <p><strong>Catatan:</strong> Sajikan grafik daya bersih terhadap waktu untuk respons cepat turbin gas dan respons tertunda turbin uap. Tandai ramp rate rata-rata serta batas perubahan temperatur HRSG secara skematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ramp rate rata-rata keluaran bersih PLTGU dalam MW/menit dan menjelaskan mengapa respons turbin gas tidak langsung menjadi respons daya gabungan.</p>
  <h4>Poin bahasan</h4><p>Ramp rate dihitung sebagai ΔP bersih/Δt; respons turbin gas, produksi uap HRSG, dan respons turbin uap memiliki dinamika berbeda; beban awal dan batas gradien termal membatasi laju perubahan daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ramp rate adalah perubahan daya bersih per waktu, yang dapat dinyatakan sebagai R = ΔP/Δt dalam MW/menit; nilai ini perlu dibedakan antara turbin gas, turbin uap, dan keluaran bersih PLTGU. Turbin gas dapat merespons perubahan masukan bahan bakar dengan cepat, tetapi batas temperatur masuk turbin T₃, laju perubahan temperatur HRSG, serta dinamika turbin uap membatasi respons blok gabungan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena itu, perubahan beban yang cepat pada turbin gas tidak selalu dapat diteruskan seketika menjadi perubahan daya gabungan tanpa menimbulkan gradien termal berlebih. Ramp rate efektif juga dipengaruhi oleh beban awal, konfigurasi unit, kondisi lingkungan, dan batas emisi pembakaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluaran bersih PLTGU naik dari 250 MW menjadi 340 MW dalam 18 menit. Hitung ramp rate rata-rata; jawaban: (340 − 250)/18 = 5,0 MW/menit.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perubahan daya saat unit beroperasi, bukan klasifikasi waktu start pada Subbab 13.A atau perhitungan umur lelah komponen secara rinci pada Subbab 13.C.</p>
  <h4>Keterkaitan</h4><p>Ramp rate aktual harus mematuhi batas pemanasan drum dan rotor pada Subbab 13.C, sekaligus membantu menentukan kemampuan unit mengikuti perubahan keluaran EBT.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ramp rate dari perubahan daya turbin gas saja sebagai ramp rate PLTGU mengabaikan keterlambatan aliran panas, pembentukan uap, dan respons turbin uap.</p>
  </details>
  <details>
  <summary><h3>C. Batas tegangan termal (thermal stress) pada drum uap dan rotor turbin</h3></summary>
  <p><strong>Catatan:</strong> Gambar penampang drum dengan gradien temperatur dinding dan rotor turbin dengan indikasi pemuaian terkekang. Tambahkan grafik konseptual tegangan termal terhadap ΔT dan beri label bahwa model merupakan pendekatan elastis sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengestimasi tegangan termal elastis pada komponen terkekang dari modulus elastisitas, koefisien muai, rasio Poisson, dan beda temperatur.</p>
  <h4>Poin bahasan</h4><p>Pemanasan tak seragam membentuk gradien temperatur pada drum dan rotor; pendekatan elastis terkekang menghubungkan tegangan dengan E, α, ν, dan ΔT; riwayat siklus memengaruhi kerusakan lelah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanasan yang tidak seragam menimbulkan gradien temperatur pada dinding drum dan rotor, sehingga pemuaian lokal berbeda dan menghasilkan tegangan termal. Untuk pendekatan elastis sederhana pada komponen terkekang, skala tegangan dapat diperkirakan dengan σ_th ≈ EαΔT/(1 − ν), dengan E modulus elastisitas, α koefisien muai, dan ν rasio Poisson (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada operasi nyata, distribusi temperatur, geometri, kondisi pengekangan, serta riwayat beban menentukan tegangan dan umur lelah, sehingga persamaan sederhana ini bukan pengganti analisis desain. Laju pemanasan dan perbedaan temperatur antara permukaan dan bagian dalam drum atau rotor perlu dikendalikan selama start dan perubahan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk estimasi awal, gunakan E = 200 GPa, α = 12 × 10⁻⁶ K⁻¹, ν = 0,30, dan ΔT = 40 K pada komponen yang dianggap terkekang. Hitung σ_th dengan pendekatan yang diberikan; jawaban: sekitar 137 MPa.</p>
  <h4>Batas Cakupan</h4><p>Persamaan pendekatan tidak menggantikan analisis tegangan, umur lelah, atau batas operasi desain pabrikan, dan subbab ini tidak membahas laju ramp sebagai besaran dispatch pada Subbab 13.B.</p>
  <h4>Keterkaitan</h4><p>Batas pemanasan komponen menentukan seberapa cepat unit dapat menaikkan beban setelah sinkronisasi sebagaimana dibahas pada Subbab 13.A dan 13.B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan komponen terkekang pada drum atau rotor nyata tanpa memperhitungkan geometri, distribusi temperatur, kondisi pengekangan, dan siklus beban menghasilkan estimasi yang tidak mewakili tegangan aktual.</p>
  </details>
  <details>
  <summary><h3>D. Operasi beban minimum lingkungan (minimum environmental load)</h3></summary>
  <p><strong>Catatan:</strong> Buat kurva emisi konseptual terhadap beban yang menandai daerah operasi stabil dan ambang minimum lingkungan. Sertakan skema aliran gas buang dan sistem pengendali emisi dengan keterangan bahwa batas aktual bergantung pada izin dan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan keluaran minimum lingkungan dari kapasitas bersih dan persentase batas minimum, lalu mengidentifikasi kendala emisi serta kestabilan pembakaran pada beban rendah.</p>
  <h4>Poin bahasan</h4><p>Batas minimum ditentukan oleh kestabilan pembakar dan kepatuhan emisi; perubahan rasio udara-bahan bakar dapat mengubah emisi pada beban rendah; penurunan panas gas buang membatasi produksi uap HRSG.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban minimum lingkungan adalah tingkat keluaran terendah yang masih dapat dipertahankan dengan memenuhi batas emisi dan kestabilan operasi yang berlaku bagi unit tersebut. Pada beban rendah, perubahan rasio udara-bahan bakar, temperatur pembakaran, dan kestabilan nyala dapat memengaruhi pembentukan serta pengendalian emisi; kinerja sistem pengendali emisi juga dapat bergantung pada temperatur gas buang (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penurunan beban turbin gas mengurangi aliran panas ke HRSG dan dapat membatasi produksi uap, sehingga operasi turbin uap dan konfigurasi bypass perlu dikoordinasikan. Batas praktis ditentukan oleh desain pembakar, sistem kendali, peralatan pengendali emisi, dan persyaratan izin, bukan oleh satu angka universal.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit berkapasitas bersih 500 MW memiliki batas minimum lingkungan sebesar 35% dari kapasitas tersebut. Hitung keluaran minimum; jawaban: 0,35 × 500 = 175 MW.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas operasi minimum yang memenuhi persyaratan lingkungan dan kestabilan unit, bukan penetapan batas emisi regulasi untuk lokasi tertentu atau optimasi biaya bahan bakar.</p>
  <h4>Keterkaitan</h4><p>Beban minimum melengkapi ramp rate pada Subbab 13.B dalam menentukan rentang dispatch PLTGU dan memengaruhi kesiapan unit menghadapi respons darurat pada Subbab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas minimum lingkungan sebagai persentase kapasitas yang berlaku universal mengabaikan desain pembakar, konfigurasi HRSG, batas emisi, dan ketentuan operasi unit.</p>
  </details>
  <details>
  <summary><h3>E. Peran mode siklus terbuka (open-cycle bypass) saat respons darurat</h3></summary>
  <p><strong>Catatan:</strong> Buat skema HRSG dengan jalur gas buang normal menuju cerobong dan jalur bypass menuju cerobong, lengkap dengan katup pengalih dan turbin uap. Tambahkan diagram alir energi yang menunjukkan panas buang yang dimanfaatkan atau dilewatkan pada kedua mode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan jalur gas buang pada mode bypass turbin uap dan membandingkan efisiensi bahan bakar mode tersebut dengan operasi siklus gabungan pada basis yang setara.</p>
  <h4>Poin bahasan</h4><p>Gas buang turbin gas melewati HRSG menuju saluran bypass atau cerobong; pembangkitan daya tidak menunggu kesiapan rangkaian uap; pembuangan panas tanpa ekspansi turbin uap umumnya menurunkan efisiensi keseluruhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konfigurasi bypass turbin uap, gas buang turbin gas dialirkan melalui HRSG menuju saluran bypass atau cerobong, sehingga turbin gas dapat menghasilkan daya tanpa menunggu kesiapan rangkaian uap. Mode ini dapat mempercepat penyediaan daya saat keadaan darurat, tetapi pemanfaatan panas buang untuk menghasilkan daya turbin uap menjadi terbatas atau tidak terjadi selama bypass digunakan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibatnya, efisiensi bahan bakar keseluruhan biasanya lebih rendah daripada operasi siklus gabungan pada kondisi pembanding yang sesuai. Peralihan mode harus mempertimbangkan batas temperatur, tekanan, aliran gas, proteksi HRSG, serta prosedur pengendalian emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam mode bypass, turbin gas menghasilkan 180 MW dengan masukan bahan bakar 450 MW termal. Jika setelah siklus uap siap keluaran bersih menjadi 270 MW pada masukan bahan bakar yang sama, hitung efisiensi kedua kondisi; jawaban: bypass 180/450 = 40%, siklus gabungan 270/450 = 60%.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fungsi bypass untuk respons darurat, bukan desain mekanis katup dan cerobong atau urutan proteksi terperinci yang ditetapkan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mode bypass memperluas pilihan respons setelah start pada Subbab 13.A, tetapi tetap tunduk pada batas ramp rate dan emisi yang dibahas pada Subbab 13.B dan 13.D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya turbin gas pada mode bypass dengan efisiensi siklus gabungan mengabaikan daya turbin uap yang belum dihasilkan dan energi gas buang yang tidak dimanfaatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Komprehensif: PLTU Rankine vs PLTG Brayton vs PLTGU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan PLTU, PLTG, dan PLTGU dari sisi kinerja termal, kebutuhan sumber daya, biaya, waktu pembangunan, fleksibilitas, serta keandalan. Perbandingan disusun dengan membedakan prinsip siklus dan asumsi operasi agar angka kinerja tidak dianggap sebagai nilai universal bagi semua pembangkit. Bab diakhiri dengan kerangka pemilihan teknologi berdasarkan karakteristik sistem tenaga dan kebutuhan layanan. Kerangka tersebut membantu menghubungkan analisis termodinamika dengan keputusan perencanaan dan pengoperasian pembangkit.</p>
  <details>
  <summary><h3>A. Perbandingan efisiensi termal, heat rate, dan intensitas emisi CO2 per kWh</h3></summary>
  <p><strong>Catatan:</strong> Buat tabel komparatif PLTU, PLTG, dan PLTGU yang menyediakan kolom η_th, heat rate, dan intensitas CO₂ dengan ruang untuk mencatat basis serta asumsi. Sertakan diagram aliran energi yang memperlihatkan pemanfaatan panas buang pada PLTGU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi termal bersih dan heat rate dari masukan panas serta keluaran listrik, lalu membandingkan intensitas CO₂ dengan basis bahan bakar dan batas sistem yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Efisiensi bersih adalah P_net/Q_in; heat rate memakai energi bahan bakar per energi listrik bersih; intensitas CO₂ bergantung pada komposisi bahan bakar dan emisi per kWh keluaran bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi termal pembangkit dapat dinyatakan sebagai η_th = P_net/Q_in, sedangkan heat rate adalah energi masukan bahan bakar per satuan energi listrik bersih; keduanya berbanding terbalik jika basis energi dan batas sistem konsisten. Siklus gabungan memanfaatkan panas gas buang turbin gas untuk membangkitkan uap, sehingga menambah keluaran listrik tanpa pembakaran utama terpisah pada HRSG (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Intensitas CO₂ per kWh bergantung pada jenis dan komposisi bahan bakar, efisiensi, serta batas perhitungan emisi, sehingga tidak dapat ditetapkan hanya dari nama teknologi. Perbandingan yang adil harus menyatakan basis nilai kalor bahan bakar, kondisi lingkungan, beban, dan apakah keluaran dihitung bruto atau bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua unit memakai masukan panas 1.000 MW termal; keluaran bersihnya masing-masing 400 MW dan 560 MW. Hitung efisiensi termal dan heat rate dalam kJ/kWh untuk tiap unit, gunakan 1 MW = 1.000 kJ/s; jawaban: efisiensi 40% dan 56%, heat rate 9.000 dan sekitar 6.429 kJ/kWh.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mencakup indikator energi dan emisi operasional, bukan inventaris daur hidup, biaya modal, atau konsumsi air yang dibahas pada Subbab 14.B.</p>
  <h4>Keterkaitan</h4><p>Indikator efisiensi dan emisi pada subbab ini menjadi dasar kuantitatif bagi perbandingan biaya operasi Subbab 14.D dan matriks pemilihan teknologi Subbab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan heat rate atau intensitas CO₂ tanpa menyamakan basis LHV atau HHV, keluaran bruto atau bersih, serta batas emisi dapat membalik kesimpulan kinerja.</p>
  </details>
  <details>
  <summary><h3>B. Analisis kebutuhan lahan, konsumsi air pendingin, dan biaya modal spesifik</h3></summary>
  <p><strong>Catatan:</strong> Sediakan diagram tata letak konseptual untuk ketiga teknologi dengan batas lahan proyek yang sama dan penanda sistem pendingin. Tambahkan tabel isian kebutuhan air serta biaya modal spesifik dengan kolom tahun harga dan lingkup proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung biaya modal spesifik per kW dan membedakan faktor tata letak serta sistem pendingin yang memengaruhi lahan dan konsumsi air pembangkit.</p>
  <h4>Poin bahasan</h4><p>Luas tapak mencakup peralatan, bahan bakar, pengolahan air, akses, dan zona keselamatan; konsumsi air dipengaruhi sistem pembuangan panas; biaya modal spesifik adalah biaya proyek dibagi kapasitas terpasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan lahan dipengaruhi oleh tata letak peralatan utama, sistem bahan bakar, penyimpanan, pengolahan air, akses, dan zona keselamatan, sehingga tidak dapat dibandingkan hanya dari luas pulau pembangkit. Konsumsi air pendingin terkait dengan pembuangan panas pada kondensor atau sistem pendinginan lain; kebutuhan aktual bergantung pada rancangan pendingin, kondisi lingkungan, dan konfigurasi siklus (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>PLTU, PLTG, dan PLTGU memiliki susunan peralatan serta kebutuhan pembuangan panas yang berbeda, sementara sistem pendingin kering dapat mengubah keseimbangan antara penggunaan air, lahan, dan kinerja. Biaya modal spesifik dapat dinyatakan sebagai biaya investasi dibagi kapasitas terpasang, misalnya dalam satuan mata uang per kW, dengan tahun harga dan batas lingkup proyek yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek A berkapasitas 600 MW dengan biaya modal 720 juta satuan mata uang, sedangkan proyek B berkapasitas 400 MW dengan biaya 520 juta satuan mata uang. Hitung biaya modal spesifik dalam satuan mata uang/kW; jawaban: A = 1.200 dan B = 1.300 satuan mata uang/kW.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan kebutuhan sumber daya tapak dan biaya modal, bukan menghitung biaya operasi sepanjang umur aset atau biaya bahan bakar yang dibahas pada Subbab 14.D.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan lahan, air, dan modal menjadi kendala masukan untuk matriks pemilihan teknologi pada Subbab 14.E, bersama kinerja energi pada Subbab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Membagi biaya proyek dengan angka kapasitas yang berbeda basisnya, misalnya kapasitas bruto untuk satu proyek dan kapasitas bersih untuk proyek lain, membuat biaya modal spesifik tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan waktu konstruksi, fleksibilitas bahan bakar, dan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram batang konseptual yang membandingkan tahapan proyek dan tabel matriks fleksibilitas bahan bakar serta indikator keandalan. Hindari angka universal; sediakan kolom untuk data proyek dan asumsi evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan waktu konstruksi, fleksibilitas bahan bakar, dan keandalan pembangkit dengan lingkup proyek serta definisi ketersediaan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Durasi konstruksi bergantung pada lingkup, tapak, perizinan, dan rantai pasok; fleksibilitas bahan bakar dibatasi sistem pembakaran dan suplai; ketersediaan dipengaruhi gangguan paksa serta pemeliharaan terencana.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu konstruksi dipengaruhi oleh skala dan kompleksitas proyek, kesiapan tapak, rantai pasok, perizinan, serta pekerjaan sipil dan jaringan, sehingga perbandingan teknologi harus menggunakan definisi lingkup dan kondisi proyek yang setara. Fleksibilitas bahan bakar bergantung pada rancangan pembakar, sistem penanganan bahan bakar, karakteristik bahan bakar, serta kemampuan pengendalian emisi dan keselamatan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keandalan dapat dinilai melalui ketersediaan, frekuensi gangguan paksa, dan durasi pemeliharaan, bukan hanya jumlah komponen atau tipe siklus. Pada PLTGU, keterkaitan turbin gas, HRSG, dan turbin uap dapat memengaruhi konsekuensi gangguan dan strategi pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu periode pengamatan 8.000 jam, sebuah unit mencatat gangguan paksa 240 jam dan pemeliharaan terencana 360 jam. Hitung ketersediaan berdasarkan waktu operasi tersedia, dengan menganggap kedua durasi tidak tumpang tindih; jawaban: (8.000 − 240 − 360)/8.000 = 92,5%.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perbandingan tingkat teknologi dan indikator keandalan, bukan evaluasi ekonomi rinci biaya pemeliharaan yang dibahas pada Subbab 14.D atau spesifikasi bahan bakar hidrogen pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Keandalan dan fleksibilitas bahan bakar melengkapi indikator efisiensi Subbab 14.A serta menjadi kriteria pemilihan sistem pada Subbab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ketersediaan dengan mengurangkan jam gangguan dan pemeliharaan dari periode pengamatan tanpa menyatakan definisi penyebut dan perlakuan waktu pemeliharaan menghasilkan indikator yang ambigu.</p>
  </details>
  <details>
  <summary><h3>D. Karakteristik biaya operasi, pemeliharaan, dan respons terhadap beban puncak</h3></summary>
  <p><strong>Catatan:</strong> Buat grafik konseptual biaya variabel terhadap beban dan kurva respons daya terhadap waktu untuk teknologi yang dibandingkan. Sertakan penanda biaya bahan bakar, pemeliharaan, waktu start, dan ramp rate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung biaya bahan bakar per kWh dari heat rate bersih dan harga energi bahan bakar serta mengaitkan respons beban dengan batas operasi unit.</p>
  <h4>Poin bahasan</h4><p>Biaya bahan bakar variabel ditentukan heat rate dan harga energi; pemeliharaan dipengaruhi inspeksi, suku cadang, serta frekuensi start; respons puncak dibatasi waktu start, ramp rate, beban minimum, dan batas emisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya operasi variabel terutama dipengaruhi oleh biaya bahan bakar dan heat rate, sedangkan biaya pemeliharaan mencakup komponen tetap, siklus inspeksi, suku cadang, serta dampak frekuensi start dan perubahan beban. Untuk membandingkan biaya energi, biaya bahan bakar per kWh dapat dihitung dari harga bahan bakar per satuan energi dikalikan heat rate pada basis satuan yang konsisten (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons terhadap beban puncak ditentukan oleh ramp rate, waktu start, beban minimum, dan kemampuan unit mempertahankan batas termal serta emisi. PLTG dan PLTGU dapat menawarkan karakteristik respons yang berbeda dari PLTU, tetapi hasil aktual bergantung pada desain dan kondisi operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit memiliki heat rate bersih 7.200 kJ/kWh dan harga energi bahan bakar 0,008 satuan mata uang/MJ. Hitung biaya bahan bakar per kWh; jawaban: 7,2 MJ/kWh × 0,008 = 0,0576 satuan mata uang/kWh.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas biaya operasi dan karakteristik respons, bukan estimasi biaya modal spesifik pada Subbab 14.B atau penilaian lengkap biaya siklus hidup proyek.</p>
  <h4>Keterkaitan</h4><p>Heat rate yang dibandingkan pada Subbab 14.A menjadi masukan biaya bahan bakar, sedangkan ramp rate dan beban minimum dari Bab 13 menentukan nilai operasional saat beban puncak.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan heat rate dalam kJ/kWh langsung dengan harga dalam satuan per MJ tanpa mengonversi 1.000 kJ menjadi 1 MJ menyebabkan biaya bahan bakar salah faktor seribu.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan teknologi pembangkit untuk berbagai skenario sistem tenaga</h3></summary>
  <p><strong>Catatan:</strong> Buat matriks pemilihan dengan baris skenario sistem tenaga dan kolom kriteria, skor, bobot, serta hasil berbobot untuk PLTU, PLTG, dan PLTGU. Tambahkan legenda skala penilaian dan ruang untuk uji sensitivitas bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks berbobot untuk memilih PLTU, PLTG, atau PLTGU berdasarkan profil beban dan kendala sumber daya, lalu menguji sensitivitas hasil terhadap perubahan bobot.</p>
  <h4>Poin bahasan</h4><p>Kriteria mencakup efisiensi, fleksibilitas, bahan bakar, air, lahan, dan emisi; skor berbobot menggabungkan penilaian kriteria; perubahan bobot dan asumsi harga dapat mengubah peringkat teknologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan teknologi perlu mengaitkan profil beban dan kebutuhan sistem dengan efisiensi, waktu start, ramp rate, beban minimum, ketersediaan bahan bakar, air, lahan, dan batas emisi. Untuk setiap skenario, bobot kriteria dapat ditetapkan secara eksplisit agar keputusan tidak bergantung pada satu indikator seperti efisiensi atau biaya modal (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pemilihan dapat memuat skor ordinal, tetapi hasilnya perlu diuji terhadap perubahan bobot dan asumsi harga bahan bakar agar sensitivitas keputusan terlihat. PLTU, PLTG, dan PLTGU dapat memiliki peran sistem yang berbeda, sehingga penilaian sebaiknya mempertimbangkan kombinasi teknologi dan kebutuhan operasi, bukan mengandaikan satu pilihan selalu unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah evaluasi memberi bobot 0,40 untuk efisiensi, 0,35 untuk fleksibilitas, dan 0,25 untuk keterbatasan air. Skor PLTGU berturut-turut 4, 3, dan 3 pada skala 1–5. Hitung skor berbobot; jawaban: 0,40(4) + 0,35(3) + 0,25(3) = 3,40.</p>
  <h4>Batas Cakupan</h4><p>Matriks ini merupakan alat penyaringan keputusan, bukan pengganti studi kelayakan, analisis jaringan, atau desain rinci PLTU Rankine yang dirujuk dalam Blueprint Buku 25.</p>
  <h4>Keterkaitan</h4><p>Pemilihan menggunakan hasil perbandingan efisiensi Subbab 14.A, kebutuhan tapak Subbab 14.B, keandalan Subbab 14.C, serta biaya dan respons Subbab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan skor ordinal tanpa memastikan arah skala dan konsistensi normalisasi dapat memberi peringkat keliru, terutama ketika kriteria seperti biaya atau konsumsi air memiliki arti skor terbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi Bahan Bakar Alternatif dan Kesiapan Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan operasi turbin gas dengan beragam bahan bakar, lalu menelaah perubahan pembakaran ketika hidrogen dicampurkan dengan gas alam. Pembahasan menghubungkan sifat nyala dan temperatur dengan emisi NOx, kebutuhan modifikasi sistem bahan bakar, deteksi kebocoran, serta keselamatan. Bagian akhir meninjau peluang penangkapan CO₂ pascapembakaran dan keterkaitannya dengan kinerja pembangkit. Materi ini membantu perencana dan operator mengevaluasi kelayakan teknis transisi bahan bakar dengan tetap memperhatikan batas operasi dan risiko.</p>
  <details>
  <summary><h3>A. Operasi multi-bahan bakar (gas alam, HSD/diesel, dan gas sintetis)</h3></summary>
  <p><strong>Catatan:</strong> Buat skema tiga jalur suplai gas alam, gas sintetis, dan HSD menuju ruang bakar, dengan penanda katup, pengondisian, serta titik pergantian bahan bakar. Sertakan tabel perbandingan fase, LHV, kebutuhan pengondisian, dan parameter kompatibilitas yang harus diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kebutuhan laju alir massa bahan bakar berdasarkan LHV untuk masukan termal yang sama serta mengidentifikasi pengaruh komposisi dan indeks Wobbe terhadap sistem suplai.</p>
  <h4>Poin bahasan</h4><p>Laju alir massa terkait masukan termal dan LHV; komposisi gas mengubah indeks Wobbe serta kapasitas katup dan nosel; HSD memerlukan sistem cairan dan atomisasi yang berbeda dari suplai gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan bahan bakar perlu menggunakan nilai kalor bawah (LHV), komposisi, tekanan suplai, dan indeks Wobbe, sebab nilai energi per satuan volume menentukan kapasitas katup dan nosel. Untuk kebutuhan daya termal tertentu, laju massa bahan bakar dapat diperkirakan dari ṁf = Q̇in/LHV; perubahan LHV atau efisiensi pembakaran mengubah laju yang diperlukan dan titik operasi sistem bahan bakar (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gas alam dan gas sintetis dapat berbeda dalam kandungan H₂, CO, CH₄, serta inert, sedangkan HSD disalurkan sebagai cairan dan memerlukan atomisasi yang memadai. Peralihan antarbahan bakar harus mempertimbangkan kestabilan nyala, batas temperatur turbin, emisi, dan logika kendali agar perubahan laju suplai tidak menimbulkan gangguan pembakaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah turbin memerlukan masukan termal 120 MW. Gas alam memiliki LHV 50 MJ/kg, sedangkan gas sintetis memiliki LHV 25 MJ/kg; anggap efisiensi pembakaran sama dan abaikan daya bantu. Hitung laju massa masing-masing bahan bakar. Jawaban: gas alam 2,40 kg/s dan gas sintetis 4,80 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perbandingan suplai gas alam, HSD, dan gas sintetis pada turbin gas, bukan desain pembakar campuran hidrogen yang dibahas pada Subbab 15.B atau mesin pembakaran dalam pada Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Karakterisasi komposisi dan laju suplai pada subbab ini menjadi dasar untuk menilai perubahan pembakaran campuran hidrogen-gas alam pada Subbab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan laju bahan bakar dengan mencampur nilai LHV berbasis massa dan berbasis volume tanpa mengonversi basis serta kondisi acuan menghasilkan kebutuhan suplai yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Tantangan pembakaran campuran hidrogen-gas alam (hydrogen co-firing)</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan pembakar dengan zona pencampuran, arah aliran, lokasi potensi flashback, dan titik pengukuran tekanan dinamis. Tambahkan grafik konseptual fraksi volume H₂ terhadap fraksi energi H₂, dengan sumbu dan kondisi acuan dinyatakan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fraksi energi hidrogen dalam campuran gas dari fraksi mol dan LHV volumetrik serta menjelaskan dampak hidrogen pada kestabilan nyala dan risiko flashback.</p>
  <h4>Poin bahasan</h4><p>Fraksi mol tidak sama dengan fraksi energi; hidrogen meningkatkan kecepatan rambat nyala dan mengubah kebutuhan udara serta karakteristik campuran; kecepatan nyala tinggi dapat mendorong flashback bila kondisi aliran dan pembakar tidak sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencampuran hidrogen dan gas alam mengubah sifat campuran, termasuk kecepatan rambat nyala, densitas, kebutuhan udara stoikiometrik, dan rentang mudah terbakar; akibatnya, pembagian bahan bakar pada nosel dan kestabilan nyala dapat berubah. Fraksi volume hidrogen tidak sama dengan fraksi energi karena LHV volumetrik hidrogen lebih rendah daripada metana pada kondisi acuan yang sama, sehingga basis komposisi harus selalu dinyatakan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan nyala hidrogen yang tinggi dapat meningkatkan risiko flashback pada geometri atau kecepatan aliran yang tidak sesuai, sedangkan distribusi campuran yang tidak seragam dapat menciptakan zona lokal bertemperatur tinggi. Evaluasi desain memerlukan pengujian kompatibilitas pembakar, pemantauan dinamika pembakaran, serta pemeriksaan batas operasi dan emisi menurut spesifikasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Campuran bahan bakar berisi 20% mol H₂ dan 80% mol CH₄ pada kondisi acuan. Gunakan LHV volumetrik masing-masing 10,8 MJ/Nm³ untuk H₂ dan 35,8 MJ/Nm³ untuk CH₄. Hitung fraksi energi hidrogen. Jawaban: 2,16/(2,16 + 28,64) = 0,0701, atau sekitar 7,0%.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas dampak co-firing pada pembakaran turbin gas, bukan desain rinci sistem deteksi kebocoran dan isolasi yang dibahas pada Subbab 15.D.</p>
  <h4>Keterkaitan</h4><p>Sifat campuran dan perubahan kecepatan nyala pada subbab ini mengantar analisis temperatur adiabatik serta emisi NOx pada Subbab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fraksi mol H₂ sebesar 20% berarti hidrogen menyumbang 20% energi mengabaikan perbedaan LHV volumetrik antara H₂ dan CH₄.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik kecepatan nyala, temperatur adiabatik, dan emisi NOx hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Sajikan grafik konseptual kecepatan nyala terhadap fraksi H₂ untuk beberapa rasio ekuivalen, serta diagram neraca entalpi reaktan-produk. Beri anotasi bahwa tren dan nilai aktual bergantung pada tekanan, temperatur awal, komposisi, dan geometri pembakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kecepatan nyala laminar dari kecepatan aliran campuran dan menjelaskan pengaruh kondisi pembakaran hidrogen terhadap temperatur lokal serta pembentukan NOx termal.</p>
  <h4>Poin bahasan</h4><p>Kecepatan nyala laminar dipengaruhi komposisi, temperatur, tekanan, dan rasio ekuivalen; perbandingan dengan kecepatan aliran membantu menilai kestabilan api; zona bertemperatur tinggi mendukung pembentukan NOx termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan nyala laminar merupakan laju rambat front api terhadap campuran belum terbakar dan dipengaruhi komposisi, temperatur awal, tekanan, serta rasio ekuivalen; besarnya menjadi salah satu masukan penting bagi desain pembakar. Temperatur nyala adiabatik diperoleh dari neraca entalpi reaktan dan produk tanpa perpindahan kalor ke lingkungan, yakni Σnᵣhᵣ = Σnₚhₚ, dengan komposisi produk ditentukan melalui kesetimbangan atau model pembakaran yang sesuai (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hidrogen dapat mempercepat pembakaran, tetapi temperatur lokal dan distribusi panas bergantung pula pada pengenceran, rasio udara-bahan bakar, dan konfigurasi pembakar. Pembentukan NOx termal meningkat kuat pada zona bertemperatur tinggi dan dipengaruhi waktu tinggal serta ketersediaan oksigen; karena itu, temperatur nyala adiabatik saja tidak cukup untuk memprediksi emisi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suatu kondisi uji, kecepatan nyala campuran gas alam terukur 0,40 m/s dan campuran dengan H₂ terukur 0,80 m/s. Kecepatan aliran campuran menuju pembakar adalah 1,20 m/s. Hitung rasio kecepatan aliran terhadap kecepatan nyala untuk kedua kondisi dan identifikasi kondisi yang memiliki margin lebih kecil terhadap rambatan nyala ke hulu. Jawaban: rasio masing-masing 3,0 dan 1,5; campuran berhidrogen memiliki rasio lebih kecil dan margin lebih rendah menurut perbandingan sederhana ini, tanpa menggantikan analisis pembakar lengkap.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pembakaran dan kecenderungan emisi, bukan pemetaan emisi bersertifikat untuk pembakar tertentu atau prosedur mitigasi bahaya kebocoran pada Subbab 15.D.</p>
  <h4>Keterkaitan</h4><p>Perubahan kecepatan nyala akibat co-firing yang dijelaskan pada Subbab 15.B menjadi masukan untuk menilai kestabilan api dan kecenderungan NOx pada subbab ini.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan api stabil hanya karena kecepatan aliran rata-rata melebihi kecepatan nyala terukur mengabaikan profil kecepatan lokal, geometri pembakar, dan kondisi operasi.</p>
  </details>
  <details>
  <summary><h3>D. Penyesuaian sistem penyaluran bahan bakar, deteksi kebocoran, dan keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Buat skema jalur bahan bakar dengan regulator, katup isolasi, katup ventilasi, sensor, detektor, dan arah ventilasi ruang. Sertakan diagram sebab-akibat sederhana untuk urutan deteksi, alarm, isolasi, dan purging, tanpa menyajikannya sebagai prosedur universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi bahaya utama pada sistem penyaluran hidrogen dan menjelaskan kebutuhan kompatibilitas material, ventilasi, deteksi, alarm, serta isolasi otomatis.</p>
  <h4>Poin bahasan</h4><p>Hidrogen dapat berdifusi melalui celah dan memerlukan verifikasi kompatibilitas material; akumulasi gas perlu dinilai terhadap ventilasi dan lokasi sensor; analisis bahaya mencakup sumber penyalaan serta urutan isolasi aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Molekul hidrogen yang kecil dan mudah berdifusi menuntut perhatian pada kompatibilitas material, sambungan, permeasi, serta potensi penggetasan pada material tertentu; pemilihan material dan tekanan desain harus diverifikasi terhadap standar dan persyaratan proyek. Sistem penyaluran dapat memerlukan perubahan katup, regulator, meter alir, nosel, dan perangkat pencampur karena densitas serta energi per satuan volume hidrogen berbeda dari gas alam (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deteksi kebocoran perlu mempertimbangkan lokasi pemasangan sensor, ventilasi, kemungkinan akumulasi di bagian atas ruang, alarm, dan urutan isolasi otomatis yang aman. Analisis bahaya harus mencakup sumber penyalaan, pelepasan tekanan, ventilasi, purging, serta prosedur kerja dan tanggap darurat; konfigurasi akhir tidak dapat ditetapkan hanya dari perhitungan laju alir.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah ruang tertutup bervolume 100 m³ mengalami kebocoran H₂ sebesar 0,010 kg/s. Dengan asumsi pencampuran sempurna, ventilasi 0,50 m³/s, densitas H₂ 0,083 kg/m³, dan laju ventilasi konstan, hitung konsentrasi massa tunak secara pendekatan. Jawaban: laju volume H₂ = 0,120 m³/s; fraksi volume pendekatan = 0,120/(0,50 + 0,120) = 19,4%. Nilai ini menunjukkan kondisi berbahaya; model campuran sederhana ini bukan pengganti analisis keselamatan rinci.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan pertimbangan keselamatan dan sistem penyaluran, bukan prosedur sertifikasi komponen atau perancangan rinci jaringan pipa sesuai kode tertentu.</p>
  <h4>Keterkaitan</h4><p>Penyesuaian suplai dan proteksi pada subbab ini mendukung penerapan bahan bakar alternatif pada Subbab 15.A hingga 15.C, sementara pemisahan CO₂ dibahas pada Subbab 15.E.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh sensor kebocoran dekat lantai tanpa mempertimbangkan daya apung hidrogen dapat gagal mendeteksi akumulasi pada bagian atas ruang.</p>
  </details>
  <details>
  <summary><h3>E. Peluang integrasi penangkapan karbon pasca-pembakaran (post-combustion CCUS)</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan alur gas buang dari HRSG menuju unit penangkapan, kemudian ke cerobong, serta jalur utilitas uap, listrik, pendingin, dan aliran CO₂ produk. Tambahkan diagram batang daya bruto, beban bantu penangkapan, dan daya bersih dengan asumsi yang dicantumkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju CO₂ tertangkap dari laju CO₂ masuk dan fraksi tangkap serta menentukan kebutuhan daya bantu spesifik berdasarkan laju penangkapan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan pascapembakaran mengolah CO₂ dalam gas buang setelah pembakaran; laju tangkap adalah laju CO₂ masuk dikalikan fraksi tangkap; pengenceran gas buang dan daya bantu memengaruhi kinerja bersih pembangkit.</p>
  <h4>Definisi &amp; notasi</h4><p>Penangkapan pascapembakaran memisahkan CO₂ dari gas buang setelah pembakaran, umumnya dengan proses absorpsi atau teknologi pemisahan lain yang sesuai dengan konsentrasi, tekanan, temperatur, dan laju alir gas buang. Integrasi dengan PLTGU harus memperhitungkan beban uap atau listrik proses penangkapan, penurunan daya bersih, kebutuhan pendinginan, serta perubahan tekanan dan temperatur pada jalur gas buang (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca karbon awal dapat dihitung dari laju alir bahan bakar, fraksi massa karbon, dan efisiensi penangkapan, dengan laju CO₂ yang ditangkap = laju CO₂ masuk × fraksi tangkap. Pengenceran gas buang oleh kelebihan udara dan komposisi bahan bakar berpengaruh terhadap ukuran peralatan serta kebutuhan energi pemisahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gas buang mengandung CO₂ sebesar 100 kg/s dan unit penangkap memiliki efisiensi tangkap 90%. Daya bantu sistem adalah 0,25 MW per kg/s CO₂ yang ditangkap. Hitung laju CO₂ tertangkap dan daya bantu. Jawaban: 90 kg/s CO₂ dan 22,5 MW.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas konsep neraca karbon dan beban energi penangkapan, bukan desain detail pelarut, kompresi, transportasi, atau penyimpanan geologis CO₂.</p>
  <h4>Keterkaitan</h4><p>Integrasi penangkapan CO₂ melengkapi perbandingan intensitas emisi pada Subbab 14.A dan memengaruhi konsumsi energi bersih yang digunakan dalam pemilihan teknologi pada Subbab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung CO₂ tertangkap sebagai fraksi tangkap dikalikan laju bahan bakar tanpa terlebih dahulu mengonversi kandungan karbon bahan bakar menjadi laju CO₂ masuk mengabaikan neraca karbon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sistem Kontrol, Proteksi, dan Otomasi PLTGU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas filosofi pengendalian beban dan temperatur buang serta koordinasi kontrol antara turbin gas, HRSG, dan turbin uap. Pembahasan dilanjutkan dengan fungsi proteksi terhadap overspeed, vibrasi, dan kegagalan nyala, kemudian metode pemantauan kondisi dan diagnostik digital. Bagian penutup meninjau peralihan operasi dari siklus gabungan ke siklus terbuka dan konsekuensinya terhadap kendali serta neraca energi. Pemahaman ini penting untuk menjaga keselamatan, keandalan, dan fleksibilitas operasi PLTGU.</p>
  <details>
  <summary><h3>A. Filosofi kontrol beban dasar (base load) dan pengaturan temperatur buang (exhaust temp)</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram blok kendali dengan setelan beban, pengendali bahan bakar, batas temperatur buang, aktuator, dan umpan balik sensor temperatur. Tambahkan grafik konseptual beban terhadap temperatur buang yang menunjukkan pembatas operasi, bukan kurva kinerja pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana kendali bahan bakar mempertahankan daya beban dasar sambil membatasi temperatur gas buang dan memahami keterlambatan respons termal komponen.</p>
  <h4>Poin bahasan</h4><p>Hubungan setelan bahan bakar dengan daya dan temperatur buang; batas temperatur sebagai kendala kendali beban; perbedaan respons aliran gas dan temperatur logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam kendali beban dasar, sistem mengatur masukan bahan bakar dan aliran udara agar keluaran daya memenuhi sasaran tanpa melampaui batas temperatur komponen maupun temperatur gas buang. Temperatur buang berkaitan dengan rasio tekanan kompresor, temperatur masuk turbin, laju aliran, dan kondisi lingkungan; karena itu, kendali dapat berpindah antara batas beban, batas temperatur, dan batas emisi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk turbin gas, perubahan bahan bakar mengubah masukan energi dan keadaan gas hasil pembakaran, sedangkan respons termal logam lebih lambat daripada perubahan aliran gas. Strategi kendali perlu menghindari perubahan setelan yang menyebabkan overshoot temperatur, ketidakstabilan pembakaran, atau pelampauan batas operasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Daya termal bahan bakar masuk adalah 300 MW dan efisiensi termal siklus 36%. Setelah batas temperatur buang membatasi masukan menjadi 270 MW, hitung daya keluaran ideal pada efisiensi yang sama dan penurunan daya. Jawaban: 97,2 MW dan penurunan 10,8 MW.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada filosofi pengaturan beban dan temperatur buang, sedangkan karakteristik pembakaran rinci dirujuk ke Blueprint Buku 24 untuk ICE dan pengendalian uap ke Blueprint Buku 25 untuk PLTU Rankine.</p>
  <h4>Keterkaitan</h4><p>Setelan beban dan temperatur buang menjadi masukan koordinasi DCS GT–HRSG–ST pada Subbab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap temperatur gas buang dan temperatur logam turbin berubah seketika dengan laju yang sama dapat mendorong perubahan bahan bakar terlalu cepat.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Distributed Control System (DCS) antara blok GT, HRSG, dan ST</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram arsitektur DCS yang menunjukkan sinyal dan setelan antara GT, HRSG, ST, serta sistem proteksi independen. Sertakan diagram aliran energi gas buang-ke-uap-ke-daya dengan titik ukur laju alir, temperatur, tekanan, dan level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan neraca energi sederhana HRSG untuk menghubungkan perubahan laju dan entalpi gas buang dengan produksi uap saat DCS mengoordinasikan GT, HRSG, dan ST.</p>
  <h4>Poin bahasan</h4><p>Pertukaran setelan dan status antarsubsistem; pengaruh beban GT terhadap aliran kalor HRSG dan produksi uap; interlok lokal untuk menjaga batas operasi tiap blok.</p>
  <h4>Definisi &amp; notasi</h4><p>DCS mengoordinasikan blok GT, HRSG, dan ST melalui pertukaran setelan serta status, tetapi setiap subsistem tetap memerlukan interlok dan kendali lokal yang menjaga batas operasinya. Perubahan beban GT mengubah laju dan temperatur gas buang yang menjadi sumber panas HRSG; perubahan produksi uap kemudian memengaruhi tekanan, temperatur, dan daya ST (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi pada HRSG dapat dinyatakan secara sederhana sebagai Q̇HRSG ≈ ṁg(hg,in − hg,out) = ṁs(hs,out − hs,in), dengan rugi panas dan beberapa tingkat tekanan diabaikan pada pendekatan awal. Koordinasi harus mengelola ramp beban, tekanan uap, temperatur uap, level drum, dan batas tegangan termal agar satu unit tidak memaksa unit lain melampaui rentang operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>HRSG menerima gas buang 400 kg/s dengan penurunan entalpi 300 kJ/kg. Uap yang dihasilkan memiliki kenaikan entalpi 2.400 kJ/kg; abaikan rugi panas. Hitung laju produksi uap. Jawaban: Q̇ = 120 MW dan ṁs = 120.000/2.400 = 50 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada koordinasi kendali dan neraca energi awal, bukan desain termal HRSG yang lengkap atau perancangan siklus uap yang dibahas dalam Blueprint Buku 25 untuk PLTU Rankine.</p>
  <h4>Keterkaitan</h4><p>Koordinasi antarblok memakai setelan operasi yang dibatasi filosofi beban pada Subbab 16.A dan harus mempertimbangkan tindakan proteksi pada Subbab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kalor yang dilepas gas dengan kalor yang diterima uap tanpa memperhatikan rugi panas, perubahan entalpi, dan tingkat tekanan dapat menghasilkan estimasi produksi uap yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Sistem proteksi overspeed, vibrasi poros, dan flame failure</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram logika proteksi yang memisahkan deteksi overspeed, vibrasi tinggi, dan flame failure dari kendali operasi normal, lalu menunjukkan keluaran trip dan isolasi bahan bakar. Tambahkan ilustrasi posisi sensor vibrasi pada poros dan detektor nyala pada ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan pemicu dan respons proteksi overspeed, vibrasi poros, serta flame failure berdasarkan variabel yang dipantau dan bahaya yang dicegah.</p>
  <h4>Poin bahasan</h4><p>Trip overspeed membatasi kenaikan energi kinetik rotor; pemantauan vibrasi mendeteksi kondisi mekanis abnormal; flame failure memerintahkan isolasi bahan bakar untuk mencegah akumulasi bahan bakar tak terbakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Proteksi overspeed mendeteksi kenaikan putaran rotor di atas batas aman dan memerintahkan pemutusan bahan bakar atau tindakan trip sesuai desain, sebab energi kinetik rotor meningkat sebanding kuadrat kecepatan sudut, E = ½Iω². Pemantauan vibrasi poros menggunakan sensor perpindahan, kecepatan, atau percepatan untuk mengenali perubahan kondisi bantalan, ketakseimbangan, ketidakselarasan, maupun gejala mekanis lain; interpretasi harus mempertimbangkan lokasi sensor dan komponen frekuensi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Flame failure dideteksi dengan perangkat pemantau nyala yang sesuai, kemudian logika keselamatan mengisolasi bahan bakar untuk mencegah akumulasi bahan bakar tak terbakar. Setelan alarm dan trip harus didasarkan pada desain, analisis risiko, serta persyaratan pabrikan, dengan pemisahan yang memadai antara kendali normal dan proteksi keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor dengan momen inersia 2.000 kg·m² berputar pada 3.000 rpm. Hitung energi kinetiknya, lalu hitung energi pada 3.300 rpm dan persentase kenaikannya. Jawaban: ω₁ = 314,16 rad/s, E₁ ≈ 98,7 MJ; ω₂ = 345,58 rad/s, E₂ ≈ 119,4 MJ; kenaikan ≈ 21,0%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada fungsi proteksi dan prinsip respons, bukan penetapan ambang trip khusus pabrikan atau rincian desain sistem pembakaran yang berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Logika proteksi menerima status dan perintah dari sistem kendali terkoordinasi pada Subbab 16.B, sedangkan tren kondisi sebelum trip dibahas pada Subbab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alarm vibrasi, trip overspeed, dan deteksi flame failure sebagai satu jenis pemicu yang dapat memakai logika serta ambang yang sama mengabaikan bahaya berbeda yang harus dikendalikan.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi dini gangguan melalui pemantauan kondisi dan diagnostik digital</h3></summary>
  <p><strong>Catatan:</strong> Buat grafik tren waktu vibrasi dengan data pengukuran, garis ambang analisis, dan proyeksi linear yang dibedakan jelas dari data aktual. Sertakan diagram alir akuisisi data, validasi sensor, koreksi kondisi operasi, deteksi anomali, dan penilaian teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju perubahan parameter kondisi dari data tren dan menilai penyimpangan sensor dalam kaitannya dengan gejala gangguan pembangkit.</p>
  <h4>Poin bahasan</h4><p>Tren vibrasi dan temperatur bantalan; korelasi antarparameter proses dan listrik; pemeriksaan kualitas data sebelum diagnostik atau alarm dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan kondisi menggabungkan data vibrasi, temperatur bantalan, tekanan, aliran, komposisi gas buang, dan parameter listrik untuk menemukan penyimpangan sebelum berkembang menjadi gangguan fungsi. Diagnostik membandingkan data terhadap garis dasar yang dikoreksi terhadap beban dan kondisi lingkungan, sebab perubahan beban dapat menimbulkan perubahan sinyal yang bukan merupakan kerusakan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tren, laju perubahan, korelasi antarsensor, serta pemeriksaan kualitas data lebih informatif daripada satu ambang alarm yang berdiri sendiri. Model digital dapat memperkirakan kinerja termodinamika, misalnya perubahan daya atau efisiensi, tetapi hasilnya harus divalidasi terhadap instrumen dan batas ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Amplitudo vibrasi bantalan naik dari 2,0 mm/s menjadi 3,2 mm/s selama 6 jam. Asumsikan kenaikan linear dan gunakan 4,0 mm/s sebagai ambang analisis dalam soal ini. Hitung laju kenaikan dan waktu perkiraan untuk mencapai ambang jika tren berlanjut. Jawaban: 0,20 mm/s per jam dan 4 jam dari pengukuran terakhir; ini proyeksi matematis, bukan setelan trip universal.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pemantauan kondisi dan interpretasi tren, bukan algoritme diagnostik proprietari atau prosedur inspeksi fisik komponen.</p>
  <h4>Keterkaitan</h4><p>Tren yang mengindikasikan bahaya dapat mendukung evaluasi alarm dan trip pada Subbab 16.C, sementara implikasinya bagi jadwal inspeksi diterapkan pada Subbab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kerusakan hanya dari satu nilai sesaat tanpa memeriksa tren, kualitas sensor, dan korelasi parameter lain dapat memicu diagnosis palsu.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen peralihan operasi dari siklus gabungan ke siklus terbuka</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram urutan konseptual transisi yang memperlihatkan status GT, HRSG, ST, katup uap, dan batas pemantauan, tanpa menetapkan urutan operasi universal. Tambahkan diagram batang daya bersih sebelum dan sesudah peralihan dengan kontribusi GT, ST, dan beban bantu dipisahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan daya neto ketika kontribusi turbin uap berkurang atau dihentikan dalam peralihan dari operasi siklus gabungan ke siklus terbuka.</p>
  <h4>Poin bahasan</h4><p>Perubahan neraca daya GT, ST, dan beban bantu; berkurangnya pemanfaatan kalor gas buang di HRSG; pengelolaan tekanan, temperatur, dan aliran uap selama transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Peralihan dari siklus gabungan ke siklus terbuka mengubah pemanfaatan gas buang: pada siklus gabungan, panasnya menghasilkan uap di HRSG untuk ST, sedangkan pada operasi siklus terbuka panas tersebut dilepas tanpa menghasilkan daya siklus uap. Urutan transisi harus menjaga operasi GT, mengendalikan aliran dan temperatur HRSG, serta menangani kondisi ST dan sistem uap sesuai rancangan instalasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca daya total berubah dari Ẇnet = ẆGT + ẆST − Ẇaux menjadi keluaran yang terutama berasal dari GT setelah kontribusi ST berkurang atau dihentikan. Perubahan tekanan, temperatur, dan aliran uap harus dikelola agar tidak menimbulkan kejutan termal, gangguan level drum, atau kondisi proteksi yang tidak diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada operasi siklus gabungan, GT menghasilkan 250 MW, ST menghasilkan 110 MW, dan beban bantu 10 MW. Setelah transisi ke siklus terbuka, GT menghasilkan 245 MW, ST tidak menghasilkan daya, dan beban bantu menjadi 6 MW. Hitung daya bersih sebelum dan sesudah transisi serta penurunannya. Jawaban: sebelum 350 MW; sesudah 239 MW; penurunan 111 MW.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup manajemen peralihan operasi, bukan urutan prosedur trip khusus pabrikan ataupun desain siklus Rankine yang dirujuk ke Blueprint Buku 25 untuk PLTU Rankine.</p>
  <h4>Keterkaitan</h4><p>Peralihan mengubah konfigurasi operasi yang dikoordinasikan DCS pada Subbab 16.B dan memberi konteks bagi profil dispatch PLTGU pada Subbab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya setelah transisi dengan mempertahankan keluaran ST sebelumnya akan melebihkan daya neto karena kontribusi uap dapat menurun atau hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Unit PLTG dan PLTGU di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan prinsip siklus gabungan dengan kondisi operasi pembangkit di Indonesia, khususnya kebutuhan sistem Jawa–Bali dan iklim tropis. Pembahasan bergerak dari profil operasi dan pengaruh cuaca menuju pasokan bahan bakar, dispatch, kontribusi transisi energi, serta keandalan dan pemeliharaan. Data numerik yang tidak ditetapkan sebagai data resmi diperlakukan sebagai asumsi studi, bukan sebagai catatan operasi unit tertentu. Kerangka analisisnya membantu pembaca menilai keputusan operasi dan perancangan secara termodinamika serta praktis.</p>
  <details>
  <summary><h3>A. Profil operasional pembangkit siklus gabungan di sistem Jawa–Bali</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram alir satu konfigurasi PLTGU yang menunjukkan turbin gas, HRSG, turbin uap, kondensor, dan aliran daya bersih. Tambahkan grafik konseptual daya total dan efisiensi terhadap beban, dengan keterangan bahwa kurva bukan data unit tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi listrik bersih PLTGU berbasis LHV dari daya neto, laju konsumsi gas, dan nilai kalor bahan bakar dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Pengaruh beban bersih sistem terhadap pola operasi; keterkaitan batas minimum dan laju ramp dengan konfigurasi satu atau multi-poros; perbandingan kinerja pada beban parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil operasi PLTGU dipengaruhi oleh beban bersih sistem, batas minimum operasi, laju ramp, dan ketersediaan unit gas serta uap. Pada konfigurasi satu poros atau multi-poros, gas buang turbin gas memasok kalor ke HRSG sehingga keluaran unit uap mengikuti kondisi termal dan pola operasi turbin gas (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi listrik bersih dapat ditulis sebagai $\eta_{th}=P_{net}/(\dot{m}_f LHV)$, dengan $P_{net}$ dalam MW, laju bahan bakar dalam kg/s, dan LHV dalam kJ/kg. Perbandingan beban parsial perlu memperhitungkan konsumsi bantu, temperatur gas buang, dan penalti start-stop; angka operasi suatu unit harus diambil dari data operator yang terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah PLTGU hipotetis menghasilkan daya bersih 600 MW dengan konsumsi gas 30 kg/s dan LHV 48.000 kJ/kg. Hitung efisiensi bersih berbasis LHV. Jawaban: masukan bahan bakar = 30 × 48.000 = 1.440.000 kJ/s = 1.440 MW, sehingga $\eta_{th}=600/1.440=0,4167$, atau sekitar 41,7%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berfokus pada profil operasi PLTGU di sistem Jawa–Bali, bukan uraian detail dispatch jaringan atau pembakaran mesin torak yang dirujuk ke Blueprint Buku 24 untuk ICE.</p>
  <h4>Keterkaitan</h4><p>Profil beban dan efisiensi unit menjadi konteks untuk menilai dampak kondisi tropis pada Subbab 17.B dan pilihan dispatch berdasarkan biaya pada Subbab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan daya bruto alih-alih daya neto atau mencampur nilai kalor LHV dengan HHV menghasilkan efisiensi yang tidak sebanding dengan basis yang dinyatakan.</p>
  </details>
  <details>
  <summary><h3>B. Adaptasi desain pembangkit terhadap temperatur ambien dan kelembapan tropis</h3></summary>
  <p><strong>Catatan:</strong> Buat skema saluran masuk yang memperlihatkan filter, pendingin evaporatif atau chiller sebagai opsi, kompresor, dan jalur drainase kondensat. Sertakan grafik konseptual densitas udara terhadap temperatur pada tekanan tetap dan bedakan pengaruh kelembapan secara kualitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan perkiraan densitas udara kering pada tekanan tetap ketika temperatur ambien naik, menggunakan persamaan gas ideal.</p>
  <h4>Poin bahasan</h4><p>Hubungan temperatur udara masuk dengan densitas dan laju massa kompresor; dampak kelembapan terhadap sifat udara; pertukaran kenaikan daya akibat pendinginan dengan konsumsi bantu sistem pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan temperatur udara masuk kompresor umumnya menurunkan densitas udara dan laju massa yang dapat ditelan, sehingga daya turbin gas dapat turun pada kondisi geometri dan batas operasi yang sama. Kelembapan memengaruhi rasio massa uap air terhadap udara kering dan sifat campuran, sedangkan efeknya pada daya dan pembakaran bergantung pada desain mesin serta kondisi lingkungan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi awal, densitas udara dapat didekati dengan $\rho=p/(RT)$; pada tekanan tetap, kenaikan $T$ menurunkan $\rho$. Pendinginan udara masuk dapat meningkatkan densitas, tetapi sistem pendingin menambah konsumsi bantu dan dapat menghadapi batas kondensasi, kualitas air, serta korosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan 100 kPa, hitung perkiraan densitas udara kering ideal pada 25 °C dan 35 °C dengan $R=287$ J/(kg·K). Jawaban: $T_1=298,15$ K memberi $\rho_1=100.000/(287×298,15)=1,168$ kg/m³; $T_2=308,15$ K memberi $\rho_2=1,131$ kg/m³, turun sekitar 3,2%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengaruh kondisi ambien terhadap operasi turbin gas, bukan desain rinci sistem pendingin udara masuk atau analisis iklim dan cuaca regional.</p>
  <h4>Keterkaitan</h4><p>Perubahan daya akibat temperatur dan kelembapan perlu dimasukkan dalam perbandingan efisiensi operasi pada Subbab 17.A serta pertimbangan keekonomian dispatch pada Subbab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu dalam derajat Celsius langsung pada persamaan ρ = p/(RT), bukan suhu mutlak dalam kelvin, menghasilkan densitas yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Tantangan pasokan gas pipa, LNG regasifikasi, dan keekonomian dispatch</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram rantai pasok pipa dan LNG yang berakhir pada sistem bahan bakar turbin gas, dengan penanda fasilitas regasifikasi dan kompresi. Sajikan tabel perbandingan biaya variabel hipotetis yang memisahkan harga gas, heat rate, biaya start, dan batasan dispatch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan biaya bahan bakar per kWh dua unit gas dengan menggabungkan heat rate dan harga bahan bakar pada basis energi yang sama.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tekanan dan fleksibilitas pasokan gas pipa serta LNG regasifikasi; hubungan heat rate dengan biaya energi listrik; pengaruh biaya start, batas ramp, dan minimum up/down time pada dispatch.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasokan gas pipa dan LNG regasifikasi dapat berbeda dalam tekanan pengiriman, fleksibilitas volume, biaya komoditas, serta kebutuhan kompresi dan fasilitas penerimaan. Untuk membandingkan dispatch, biaya bahan bakar per energi listrik dapat dihitung dari harga energi bahan bakar dikalikan heat rate; dengan heat rate dalam kJ/kWh dan harga dalam Rp/GJ, faktor konversi satuan harus diterapkan secara konsisten (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Heat rate berhubungan dengan efisiensi melalui $HR=3.600/\eta_{th}$ kJ/kWh, bila efisiensi dinyatakan sebagai fraksi dan batas sistemnya sama. Keputusan dispatch juga perlu memasukkan biaya start, batas ramp, minimum up/down time, ketersediaan bahan bakar, dan biaya variabel operasi, bukan hanya harga gas sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit A memiliki heat rate 7.200 kJ/kWh dan gas berharga Rp150.000/GJ; unit B memiliki heat rate 7.500 kJ/kWh dan gas berharga Rp135.000/GJ. Abaikan biaya lain dan tentukan biaya bahan bakar per kWh. Jawaban: A = $7.200×150.000/1.000.000=Rp1.080$/kWh; B = $7.500×135.000/1.000.000=Rp1.012,5$/kWh, sehingga B lebih murah berdasarkan asumsi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perbandingan pasokan bahan bakar dan biaya dispatch sederhana, bukan desain terminal LNG, jaringan pipa, atau model optimasi pasar listrik secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Perhitungan dispatch menggunakan kinerja dan batas operasi yang diperkenalkan pada Subbab 17.A, sedangkan pasokan gas turut menentukan kemampuan PLTGU mendukung transisi energi pada Subbab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga gas per GJ tanpa mengalikannya dengan heat rate masing-masing unit mengabaikan perbedaan konsumsi bahan bakar per kWh.</p>
  </details>
  <details>
  <summary><h3>D. Peran PLTGU dalam mendukung target bauran energi dan transisi energi nasional</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram konseptual interaksi PLTGU dengan pembangkit surya dan angin, termasuk fungsi ramping dan cadangan daya tanpa mengklaim besaran kontribusi nasional. Tambahkan diagram batang emisi ilustratif per MWh dengan label jelas bahwa faktor emisi merupakan asumsi latihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung emisi CO₂ pembakaran langsung dari produksi listrik, heat rate, dan faktor emisi bahan bakar pada satu basis energi yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Kemampuan PLTGU menyediakan daya terkendali untuk menyeimbangkan pembangkit variabel; pengaruh fleksibilitas dan pasokan bahan bakar pada peran sistem; keterkaitan rasio udara-bahan bakar dan temperatur nyala dengan emisi.</p>
  <h4>Definisi &amp; notasi</h4><p>PLTGU dapat menyediakan daya yang dapat dikendalikan dan membantu menyeimbangkan variasi pembangkit energi terbarukan variabel, tetapi manfaat sistemnya bergantung pada fleksibilitas teknis, pasokan bahan bakar, dan aturan operasi. Emisi langsung per kWh dapat diperkirakan dari konsumsi bahan bakar dan faktor emisi, sedangkan emisi siklus hidup mencakup pula ekstraksi, pengolahan, dan transportasi bahan bakar (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pembakaran gas, rasio udara-bahan bakar dan temperatur nyala memengaruhi pembentukan emisi, sehingga pengendalian harus dinilai bersama efisiensi dan batas emisi yang berlaku; dasar pembakaran dapat dirujuk pada Heywood (2018) secara terbatas untuk mekanisme pembakaran. Kontribusi terhadap bauran energi tidak sama dengan pengurangan emisi otomatis, karena hasilnya ditentukan oleh pembangkit yang digantikan, utilisasi, efisiensi, dan emisi rantai pasok.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit menghasilkan 1.000 MWh listrik dengan heat rate 7.200 kJ/kWh; gunakan faktor emisi ilustratif 56 kg CO₂/GJ bahan bakar. Hitung emisi pembakaran langsung. Jawaban: energi bahan bakar = 1.000.000 kWh × 7.200 kJ/kWh = 7.200 GJ; emisi = 7.200 × 56 = 403.200 kg CO₂, atau 403,2 ton CO₂.</p>
  <h4>Batas Cakupan</h4><p>Cakupan membahas peran sistem dan emisi pembakaran langsung, bukan inventaris emisi daur hidup, desain pembakaran rinci, atau karakteristik mesin torak dalam Blueprint Buku 24 untuk ICE.</p>
  <h4>Keterkaitan</h4><p>Peran PLTGU dalam menyeimbangkan sistem bergantung pada biaya dan ketersediaan bahan bakar yang dibahas pada Subbab 17.C serta keandalan unit pada Subbab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan faktor emisi kg CO₂/GJ dengan listrik dalam kWh tanpa terlebih dahulu mengubah listrik menjadi energi bahan bakar melalui heat rate akan menghasilkan emisi yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Pembelajaran operasional dari keandalan dan jadwal pemeliharaan berkala</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram garis waktu yang membedakan operasi, inspeksi terencana, dan gangguan paksa, serta tabel contoh pemicu inspeksi berbasis jam operasi dan jumlah start. Hindari mencantumkan interval OEM tertentu tanpa dokumen pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ketersediaan paksa dari jam layanan terjadwal dan jam gangguan paksa menggunakan definisi indikator yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Komponen kritis GTCC yang memengaruhi ketersediaan; pengaruh siklus start-stop dan perubahan beban terhadap kelelahan termal; penyeimbangan inspeksi berkala dengan risiko gangguan paksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan PLTGU ditentukan oleh ketersediaan komponen kritis seperti sudu turbin gas, ruang bakar, HRSG, turbin uap, kondensor, dan sistem kontrol. Indikator sederhana ketersediaan paksa dapat ditulis $A=1-FOH/(SH+FOH)$, dengan $FOH$ jam gangguan paksa dan $SH$ jam layanan terjadwal dalam periode yang didefinisikan secara konsisten (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus start-stop dan perubahan beban menimbulkan siklus termal yang dapat mempercepat kelelahan material, khususnya pada komponen dengan gradien temperatur tinggi. Penjadwalan pemeliharaan perlu menyeimbangkan inspeksi berbasis jam operasi, jumlah start, kondisi aktual, kebutuhan sistem, dan waktu tunggu suku cadang; interval nyata harus mengikuti pedoman OEM dan catatan unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam periode evaluasi, unit mempunyai 8.000 jam layanan terjadwal dan mengalami 120 jam gangguan paksa. Hitung ketersediaan paksa dengan definisi pada uraian. Jawaban: $A=1-120/(8.000+120)=0,9852$, atau sekitar 98,52%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada indikator keandalan dan prinsip penjadwalan pemeliharaan, bukan prosedur inspeksi atau kriteria penggantian komponen khusus pabrikan.</p>
  <h4>Keterkaitan</h4><p>Data kondisi dan tren diagnostik pada Subbab 16.D dapat membantu menetapkan prioritas inspeksi, sementara ketersediaan unit memengaruhi kontribusinya pada sistem di Subbab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ketersediaan paksa dengan membagi jam gangguan paksa oleh jam layanan terjadwal lalu menyebut hasilnya sebagai ketersediaan membalik makna indikator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Arah Pengembangan Masa Depan dan Sintesis Rekayasa GTCC</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau peluang peningkatan efisiensi GTCC dan pendekatan integrasi teknologi yang masih berkembang. Alurnya mencakup batas termodinamika dan komponen, integrasi sCO₂ serta penyimpanan termal, optimasi termoekonomi, dan sintesis aliran energi dari udara masuk hingga listrik ke grid. Bagian akhir merumuskan pertanyaan riset serta tantangan dekarbonisasi tanpa menganggap proyeksi kinerja sebagai hasil yang telah terbukti. Materi ini membekali pembaca untuk menyusun evaluasi konseptual dan kebutuhan validasi pada pengembangan pembangkit.</p>
  <details>
  <summary><h3>A. Menuju efisiensi siklus gabungan melampaui 64–65% LHV</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram Sankey konseptual untuk masukan bahan bakar, keluaran listrik bersih, kalor buang, dan rugi lain. Sajikan grafik sensitivitas efisiensi terhadap temperatur masuk turbin sebagai tren konseptual, bukan kurva kinerja pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi listrik neto berbasis LHV dari daya bruto, beban bantu, dan masukan energi bahan bakar serta membandingkannya dengan sasaran yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh temperatur masuk turbin gas dan rugi komponen terhadap efisiensi; peningkatan pemulihan kalor buang; perbedaan efisiensi bruto dan neto akibat beban bantu.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi siklus gabungan dapat ditingkatkan melalui kenaikan temperatur masuk turbin gas, pengurangan rugi kompresor dan turbin, pemulihan kalor buang yang lebih efektif, serta pengurangan konsumsi bantu. Namun, temperatur lebih tinggi menaikkan tuntutan pada material, pendinginan sudu, pelapisan, dan umur lelah termal, sehingga batas mekanik dan keandalan ikut menentukan efisiensi neto (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada basis LHV, $\eta_{net}=P_{net}/(\dot{m}_f LHV)$ harus membedakan daya bruto dari daya setelah beban bantu dan menyatakan kondisi acuan secara jelas. Angka sasaran di atas 64–65% merupakan konteks pengembangan, bukan jaminan kinerja semua konfigurasi atau kondisi ambien; verifikasinya memerlukan data desain dan protokol uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit hipotetis menerima masukan bahan bakar 1.500 MW berdasarkan LHV dan menghasilkan daya bruto 990 MW dengan beban bantu 25 MW. Hitung efisiensi bersih dan tentukan apakah melampaui 64%. Jawaban: $P_{net}=965$ MW; $\eta_{net}=965/1.500=64,33\%$, sehingga sedikit melampaui 64% pada asumsi ini.</p>
  <h4>Batas Cakupan</h4><p>Cakupan membahas sasaran dan tuas peningkatan efisiensi GTCC, bukan klaim bahwa suatu unit mencapai angka sasaran tanpa kondisi acuan dan data kinerja yang terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Neraca efisiensi neto merangkum konversi energi yang disintesis pada Subbab 18.D, sedangkan integrasi pemulihan kalor alternatif dibahas pada Subbab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Membagi daya bruto dengan masukan bahan bakar lalu menyebut hasilnya efisiensi neto mengabaikan beban bantu dan dapat melebihkan kinerja.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi siklus superkritis CO2 (sCO2) dan penyimpanan energi termal</h3></summary>
  <p><strong>Catatan:</strong> Buat skema konseptual integrasi gas buang, penukar kalor sCO₂, kompresor, turbin, recuperator, dan penyimpanan termal dengan arah aliran yang jelas. Tambahkan diagram temperatur-kalor untuk menunjukkan pencocokan sumber dan penerima panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi termal berguna dari massa media penyimpan, kalor jenis, rentang temperatur, dan efisiensi pelepasan panas.</p>
  <h4>Poin bahasan</h4><p>Sifat sCO₂ di sekitar titik kritis dan konsekuensinya bagi kompresi; kemungkinan integrasi sebagai siklus bawah atau jalur pemulihan kalor; pencocokan tingkat temperatur melalui neraca energi dan analisis pinch.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus sCO₂ memanfaatkan karbon dioksida pada kondisi di atas titik kritisnya, ketika perubahan sifat fluida terhadap tekanan dan temperatur dapat menghasilkan densitas tinggi di sekitar daerah kompresi. Sifat tersebut berpotensi mengurangi kerja kompresor dan ukuran peralatan, tetapi kinerja aktual ditentukan oleh recuperator, penurunan tekanan, temperatur sumber panas, dan kompleksitas kendali (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi dengan GTCC dapat dikaji sebagai siklus bawah atau jalur pemulihan kalor, dengan kecocokan temperatur yang dinilai melalui neraca energi dan analisis pinch, bukan dengan menganggap sCO₂ selalu lebih efisien. Penyimpanan energi termal dapat menyerap atau melepas kalor untuk menggeser waktu pemanfaatan energi, tetapi kapasitas efektif bergantung pada massa media, kalor jenis, rentang temperatur, dan rugi penyimpanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyimpanan termal berisi 20.000 kg media dengan kalor jenis 1,0 kJ/(kg·K) dan rentang temperatur berguna 250 K. Jika efisiensi pelepasan panas 90%, hitung energi termal yang dapat dimanfaatkan. Jawaban: $Q=0,90×20.000×1,0×250=4.500.000$ kJ = 4,5 GJ.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada prinsip integrasi sCO₂ dan penyimpanan termal, bukan desain turbomakina sCO₂ atau perancangan siklus uap konvensional dalam Blueprint Buku 25 untuk PLTU Rankine.</p>
  <h4>Keterkaitan</h4><p>Evaluasi pemanfaatan kalor buang melengkapi sasaran efisiensi pada Subbab 18.A dan menyediakan alternatif yang dapat dinilai secara ekonomi pada Subbab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sCO₂ selalu menghasilkan efisiensi lebih tinggi tanpa memeriksa kecocokan temperatur, sifat fluida, dan rugi sistem dapat menyesatkan pemilihan konfigurasi.</p>
  </details>
  <details>
  <summary><h3>C. Optimalisasi termodinamika-ekonomi (thermoeconomics) pada desain awal</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram Grassmann atau jaringan aliran eksergi untuk kompresor, ruang bakar, turbin, HRSG, dan kondensor. Sertakan tabel variabel desain, batasan teknis, serta indikator biaya agar hubungan optimasi terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju destruksi eksergi dari pembangkitan entropi dan temperatur lingkungan, lalu mengubahnya menjadi biaya berdasarkan tarif eksergi yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Neraca eksergi untuk mengidentifikasi irreversibilitas; pengaitan biaya investasi, bahan bakar, dan operasi dengan aliran eksergi; optimasi variabel desain di bawah batas efisiensi, emisi, dan ketersediaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis termoekonomi mengaitkan aliran energi dan eksergi dengan biaya investasi, operasi, serta bahan bakar untuk menilai kompromi antarkomponen. Neraca eksergi pada keadaan tunak dapat dinyatakan $\dot{E}_{D}=T_0\dot{S}_{gen}$, dengan $T_0$ temperatur lingkungan dalam K dan $\dot{S}_{gen}$ laju pembangkitan entropi dalam kW/K, sehingga irreversibilitas dapat diberi nilai ekonomi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi objektif desain dapat meminimalkan biaya tahunan total atau biaya listrik levelisasi dengan batasan efisiensi, emisi, ketersediaan, serta kondisi operasi. Variabel seperti rasio tekanan $r_p$, temperatur puncak, luas penukar kalor, dan penurunan tekanan saling memengaruhi; solusi optimum tidak selalu sama dengan efisiensi termal maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen mempunyai pembangkitan entropi 2,0 kW/K pada lingkungan 300 K. Dengan harga eksergi ilustratif Rp500/kWh-eksergi, hitung biaya eksergi yang dihancurkan selama 1 jam. Jawaban: daya eksergi hancur = $300×2,0=600$ kW; energi 1 jam = 600 kWh; biaya = 600 × Rp500 = Rp300.000.</p>
  <h4>Batas Cakupan</h4><p>Cakupan memperkenalkan kerangka termoekonomi untuk desain awal, bukan estimasi biaya proyek terperinci atau penetapan harga energi dan eksergi universal.</p>
  <h4>Keterkaitan</h4><p>Hasil analisis biaya-eksergi membantu membandingkan opsi pemulihan kalor pada Subbab 18.B dengan sasaran efisiensi GTCC pada Subbab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan temperatur lingkungan dalam °C pada hubungan destruksi eksergi T₀Ṡgen, atau menganggap kW/K sebagai kW, menghasilkan nilai yang tidak berdimensi benar.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis prinsip konversi energi dari udara masuk hingga grid listrik</h3></summary>
  <p><strong>Catatan:</strong> Buat diagram alir energi dari udara dan bahan bakar sampai generator serta grid, tandai lokasi pengukuran tekanan, temperatur, laju alir, dan daya. Tambahkan tabel daya bruto, beban bantu, rugi transformator, dan daya ekspor neto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun neraca daya dari keluaran bruto generator hingga daya neto yang diekspor ke grid, dengan mengurangkan beban bantu dan rugi transformator.</p>
  <h4>Poin bahasan</h4><p>Lintasan energi dari udara masuk, kompresi, pembakaran, dan turbin gas menuju HRSG serta turbin uap; pengurangan beban bantu dan rugi transformator dari daya bruto; kebutuhan sinkronisasi dan pengaturan saat ekspor ke grid.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai konversi GTCC dimulai dari kondisi udara masuk, dilanjutkan kompresi, penambahan kalor melalui pembakaran, ekspansi turbin gas, pemulihan kalor di HRSG, dan ekspansi uap dalam turbin uap. Pada setiap komponen, neraca massa dan energi menjelaskan perubahan entalpi $h$ serta daya, sedangkan neraca entropi mengidentifikasi irreversibilitas dan perpindahan kalor yang terbatas (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya listrik bruto dari generator dikoreksi dengan konsumsi bantu dan rugi transformator untuk memperoleh daya neto yang diekspor ke grid. Kualitas listrik dan integrasi grid menambahkan kebutuhan sinkronisasi, pengaturan tegangan, frekuensi, dan respons beban yang tidak ditangkap oleh efisiensi termal saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin menghasilkan 520 MW bruto, beban bantu pembangkit 18 MW, dan rugi transformator 2 MW. Hitung daya ekspor neto dan efisiensi jika masukan bahan bakar 1.300 MW LHV. Jawaban: daya ekspor = 520 − 18 − 2 = 500 MW; efisiensi neto = 500/1.300 = 38,46%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan menyintesis neraca konversi energi dan daya ekspor, bukan analisis kestabilan jaringan atau detail desain siklus uap yang diserahkan ke Blueprint Buku 25 untuk PLTU Rankine.</p>
  <h4>Keterkaitan</h4><p>Neraca daya neto menjadi dasar perhitungan efisiensi pada Subbab 18.A dan menyediakan batas sistem yang diperlukan untuk evaluasi termoekonomi pada Subbab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya ekspor hanya dengan mengurangi beban bantu dari daya bruto, tetapi mengabaikan rugi transformator, menghasilkan daya neto yang terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pertanyaan terbuka riset dan tantangan dekarbonisasi jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Buat matriks perbandingan opsi dekarbonisasi yang memisahkan emisi langsung, emisi rantai pasok, penalti efisiensi, dan kesiapan teknis. Sertakan diagram batas sistem untuk memperlihatkan bagian emisi yang dihitung dan yang dikecualikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung emisi langsung per MWh untuk skenario penangkapan CO₂ dengan membedakan emisi cerobong sebelum penangkapan dan fraksi emisi yang tertangkap.</p>
  <h4>Poin bahasan</h4><p>Pilihan dekarbonisasi melalui bahan bakar rendah karbon dan penangkapan karbon; pengaruh kesiapan bahan bakar terhadap pembakaran serta keandalan; kebutuhan membandingkan pengurangan emisi dengan biaya dan kinerja unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Tantangan dekarbonisasi GTCC mencakup pengurangan emisi pembakaran dan rantai pasok, kesiapan bahan bakar rendah karbon, integrasi penangkapan karbon, serta penurunan biaya tanpa mengorbankan keandalan. Pembakaran hidrogen atau campuran bahan bakar dapat mengubah kecepatan nyala, kebutuhan udara, temperatur nyala, dan kecenderungan emisi NOx, sehingga rancangan ruang bakar dan kendali harus divalidasi untuk komposisi bahan bakar yang ditentukan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip pembentukan emisi pada mesin pembakaran dapat dirujuk secara terbatas kepada Heywood (2018), tetapi pembuktian kinerja turbin gas memerlukan data dan sumber spesifik turbin yang tidak tercantum dalam daftar rujukan yang diizinkan. Pertanyaan riset penting meliputi daya tahan material, fleksibilitas pada beban rendah, kebocoran hidrogen, penalti energi penangkapan karbon, dan pengukuran emisi siklus hidup.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua skenario menghasilkan masing-masing 1 MWh: skenario A memakai 7,2 GJ gas dengan faktor emisi langsung ilustratif 56 kg CO₂/GJ; skenario B menangkap 90% emisi cerobong tanpa penalti energi. Hitung emisi langsung tersisa pada B dan pengurangan relatif terhadap A. Jawaban: A = 7,2 × 56 = 403,2 kg CO₂; B = 10% × 403,2 = 40,32 kg CO₂/MWh, sehingga pengurangan langsung 90%; hasil ini mengabaikan emisi siklus hidup dan energi tambahan.</p>
  <h4>Batas Cakupan</h4><p>Cakupan merumuskan tantangan riset dan perbandingan emisi langsung, bukan desain sistem penangkapan karbon, analisis emisi daur hidup, atau rincian pembakaran mesin torak dalam Blueprint Buku 24 untuk ICE.</p>
  <h4>Keterkaitan</h4><p>Evaluasi dekarbonisasi menggunakan batas emisi dan peran sistem PLTGU yang dibahas pada Subbab 17.D serta neraca energi neto yang dirangkum pada Subbab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi emisi cerobong sebesar persentase penangkapan tanpa membedakan emisi yang tertangkap dari emisi sisa dapat membuat hasil pengurangan emisi terhitung terbalik.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Heywood, J. B. (2018). <em>Internal Combustion Engine Fundamentals</em> (2nd ed.). McGraw-Hill Education. ISBN 978-1-260-11610-6.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed., SI Units). McGraw-Hill Education. ISBN 978-981-315-787-3.</li>
  <li>Nag, P. K. (2017). <em>Power Plant Engineering</em> (4th ed.). McGraw-Hill Education India. ISBN 978-93-392-0404-4.</li>
</ol>
