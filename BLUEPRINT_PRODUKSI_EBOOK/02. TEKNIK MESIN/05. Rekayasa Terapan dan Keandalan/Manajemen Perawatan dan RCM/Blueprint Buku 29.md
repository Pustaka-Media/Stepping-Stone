<h1>Perawatan Proaktif: Menghilangkan Akar Kegagalan Sebelum Terjadi</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas perawatan proaktif (<em>proactive maintenance</em>) secara terstruktur: identifikasi dan eliminasi akar penyebab kegagalan kronis sebelum kerusakan terjadi, pengendalian kontaminasi dan akar penyebab pelumasan buruk, prinsip penyelarasan (<em>alignment</em>) dan penyeimbangan (<em>balancing</em>) presisi (prosedur lapangan mendalam merujuk Buku 38 pada rumpun Perawatan Prediktif dan Condition Monitoring), instalasi presisi (<em>precision installation</em>), pemilihan komponen berkeandalan inheren, umpan balik ke rekayasa desain dan pengadaan (<em>feedback loop to engineering</em>), serta studi kasus pompa sentrifugal dan <em>belt conveyor</em>. Buku ini <strong>TIDAK</strong> membahas investigasi RCA per insiden mendalam (milik Buku 12), tribologi dan pelumasan penuh (milik rumpun Tribologi dan Pelumasan di Konstruksi dan Perancangan Mekanikal), FMEA desain produk baru (milik Buku 14), maupun diagnosis sinyal vibrasi operasional penuh (milik Buku 32–41).</p>

<h3>Daftar Pustaka Primer</h3>
<ul>
  <li><strong>[S1]</strong> ISO 14224:2016 — <em>Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment</em>.</li>
  <li><strong>[S2]</strong> ISO 21940-11:2016 — <em>Mechanical vibration — Rotor balancing — Part 11: Procedures and tolerances for rotors with rigid behaviour</em> (penerus ISO 1940-1:2003).</li>
  <li><strong>[S3]</strong> ISO 4406:2021 — <em>Hydraulic fluid power — Fluids — Method for coding the level of contamination by solid particles</em>.</li>
  <li><strong>[S4]</strong> Moubray, J. (1997) — <em>Reliability-Centered Maintenance</em> (2nd ed.). Industrial Press.</li>
  <li><strong>[S5]</strong> Nowlan, F. S. &amp; Heap, H. F. (1978) — <em>Reliability-Centered Maintenance</em>. U.S. Department of Defense (Report AD-A066579).</li>
</ul>

<p><strong>Peta Bab (18 Bab, 92 Subbab, 644 Brief):</strong> Bab 1–3 (Fondasi &amp; Strategi Eliminasi Cacat), Bab 4–6 (Akar Penyebab Pelumasan, Kontaminasi &amp; Filtrasi), Bab 7–9 (Penyelarasan, Penyeimbangan &amp; Instalasi Presisi), Bab 10–12 (Komponen Berkeandalan Inheren, <em>Redesign</em> Ringan &amp; Pemasok), Bab 13–15 (<em>Feedback Loop</em> ke Rekayasa, KPI Proaktif &amp; Studi Kasus Pompa), Bab 16–18 (Studi Kasus <em>Belt Conveyor</em>, Manajemen Perubahan &amp; Peta Jalan Implementasi).</p>

<details>
<summary><h2>Bab 1: Kedudukan Perawatan Proaktif dalam Hierarki Strategi Pemeliharaan</h2></summary>

<p><em>Konteks bab:</em> Bab ini memosisikan perawatan proaktif di antara perawatan reaktif, preventif berbasis waktu, dan prediktif berbasis kondisi agar pembaca membedakan deteksi gejala dari penghapusan akar kegagalan.</p>

  <details>
  <summary><h3>A. Pergeseran dari Deteksi Gejala ke Eliminasi Akar Penyebab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan mendasar antara perawatan prediktif (mendeteksi gejala dini) dan perawatan proaktif (menghilangkan akar pemicu gejala) sesuai kerangka [S4] dan [S5].</p>

  <h4>Konsep kunci</h4>
  <p><em>Proactive maintenance</em>, <em>root cause elimination</em>, pola kegagalan acak, dan biaya siklus hidup kegagalan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio eliminasi proaktif <em>R</em><sub>pro</sub> = <em>N</em><sub>diperbaiki di sumber</sub> / <em>N</em><sub>kegagalan berulang</sub> × 100%, dengan target industri &ge; 80% pada aset kritis.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pilah tiket kegagalan 12 bulan terakhir, (2) klasifikasi tiap mode kegagalan ke reaktif/PM/PdM/proaktif, (3) hitung <em>R</em><sub>pro</sub> per kelas aset, (4) prioritaskan tindakan eliminasi sumber pada mode berulang.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Memerlukan data histori CMMS yang memisahkan gejala dan kode mekanisme kegagalan mengacu [S1]; tidak berlaku untuk kegagalan tunggal akibat bencana eksternal.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 20 kegagalan segel mekanis pompa proses, 16 berasal dari <em>misalignment</em> dan kavitasi yang dikoreksi di sumber sehingga <em>R</em><sub>pro</sub> = 16/20 × 100% = 80%. Latihan: jika 18 dari 25 kerusakan bantalan dihilangkan akar penyebabnya, hitung <em>R</em><sub>pro</sub>. Kunci jawaban: 72%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi landasan konseptual bagi Bab 2 (klasifikasi sumber kegagalan) dan Bab 14 (KPI proaktif).</p>

  </details>

  <details>
  <summary><h3>B. Kurva Kegagalan Non-Linear dan Implikasinya bagi Pencegahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan enam pola kegagalan Nowlan-Heap [S5] untuk membuktikan bahwa mayoritas komponen kompleks tidak didominasi keausan terkait umur.</p>

  <h4>Konsep kunci</h4>
  <p>Enam kurva kegagalan (A–F), <em>infant mortality</em>, laju kegagalan konstan, dan efektivitas penggantian terjadwal.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Pada studi penerbangan sipil [S5], hanya sekitar 11% item menunjukkan zona keausan nyata (kurva A, B, C), sedangkan 89% didominasi laju acak dan kegagalan dini (kurva D, E, F; termasuk 68% kurva F).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) plot umur pakai saat rusak untuk satu kelas komponen, (2) bandingkan rasio kegagalan dini (&lt; 10% umur desain) terhadap total kerusakan, (3) identifikasi apakah intervensi PM justru memicu <em>infant mortality</em> baru.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Data sampel minimum 15–20 kejadian gagal agar tren pola terbaca; bila data sedikit, rujuk taksonomi mode kegagalan [S1].</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: 50 bantalan pompa gagal dalam 3 tahun, 34 unit rusak di bawah 6 bulan akibat salah pasang sehingga porsi kegagalan dini = 34/50 × 100% = 68%. Latihan: jika 12 dari 40 kegagalan motor merupakan kegagalan dini, berapa persen porsinya? Kunci jawaban: 30%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terkait langsung dengan Bab 7 (instalasi presisi untuk menekan kurva F) dan Bab 10 (keandalan inheren).</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Perawatan Proaktif dengan Taksonomi Data ISO 14224</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan struktur taksonomi peralatan dan kode mekanisme kegagalan [S1] sebagai fondasi pencatatan program proaktif yang konsisten.</p>

  <h4>Konsep kunci</h4>
  <p>Hierarki aset 9 tingkat, <em>failure mode</em>, <em>failure mechanism</em>, <em>failure cause</em>, dan kualitas data historis.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Indeks kelengkapan kode penyebab <em>C</em><sub>kode</sub> = <em>N</em><sub>WO dengan kode penyebab valid</sub> / <em>N</em><sub>WO korektif total</sub> × 100% (batas minimal analisis: 85%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) petakan aset ke kelas [S1], (2) wajibkan kolom kode penyebab (<em>design</em>, <em>installation</em>, <em>lubrication</em>, <em>operation</em>) pada penutupan WO, (3) audit acak 10% WO per bulan, (4) perbaiki aturan validasi CMMS.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Tidak menggantikan investigasi RCA formal Buku 12; hanya menstandarkan pengumpulan data untuk analisis tren lintas aset.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 120 WO korektif kuartal ini, 108 mencantumkan kode penyebab valid sehingga <em>C</em><sub>kode</sub> = 108/120 × 100% = 90%. Latihan: jika 64 dari 80 WO lengkap, hitung <em>C</em><sub>kode</sub> dan status kelayakannya. Kunci jawaban: 80% (di bawah ambang 85%).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mendukung Bab 3 (pemetaan kerugian kronis) dan Bab 13 (umpan balik ke rekayasa).</p>

  </details>

  <details>
  <summary><h3>D. Batas Ekonomis dan Prioritisasi Investasi Proaktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelayakan finansial intervensi proaktif menggunakan perbandingan biaya tahunan kegagalan berulang terhadap biaya eliminasi sumber [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Cost of Poor Reliability</em> (CoPR), periode pengembalian sederhana (<em>payback period</em>), dan penghematan tahunan bersih.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Payback</em> (bulan) = (<em>C</em><sub>investasi</sub> / <em>S</em><sub>tahunan bersih</sub>) × 12, di mana <em>S</em><sub>tahunan bersih</sub> = biaya kegagalan terhindar − biaya pemeliharaan tambahan tahunan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) jumlahkan biaya langsung suku cadang, jam kerja, dan kehilangan produksi per kejadian, (2) kalikan dengan frekuensi tahunan, (3) estimasi biaya modifikasi satu kali, (4) hitung <em>payback</em> dan urutkan proyek.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Perhitungan mengabaikan nilai waktu uang (NPV) untuk saringan awal di bawah 24 bulan; proyek jangka panjang wajib memakai analisis LCC.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: biaya modifikasi <em>breather</em> dan filtrasi Rp 36 juta menghindari kerugian Rp 12 juta/bulan (Rp 144 juta/tahun) dengan biaya kartrid Rp 24 juta/tahun; <em>S</em><sub>tahunan bersih</sub> = Rp 120 juta sehingga <em>payback</em> = (36/120) × 12 = 3,6 bulan. Latihan: investasi Rp 50 juta, penghematan bersih Rp 100 juta/tahun, berapa bulan <em>payback</em>? Kunci jawaban: 6,0 bulan.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjembatani Bab 15–16 (studi kasus pompa dan konveyor) serta Bab 18 (peta jalan pendanaan).</p>

  </details>

  <details>
  <summary><h3>E. Pemetaan Tanggung Jawab Lintas Fungsi Tanpa Tumpang Tindih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas peran antara operasi, pemeliharaan, keandalan, pengadaan, dan rekayasa desain dalam menjalankan siklus proaktif [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Matriks RACI proaktif, pemilik aset (<em>asset owner</em>), dan tata kelola penutupan tindakan eliminasi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Aturan kendali: setiap tindakan eliminasi memiliki tepat 1 <em>Accountable</em> (A) dan batas waktu verifikasi efektivitas (umumnya 90 hari operasi).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) petakan aktivitas (skrining, standar presisi, spesifikasi beli, audit verifikasi), (2) tetapkan satu A per aktivitas, (3) jadwalkan tinjauan bulanan, (4) tutup tindakan hanya setelah bukti stabilitas operasi tercatat.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Memerlukan dukungan sponsor manajemen operasi agar temuan pengoperasian di luar batas desain dapat ditindaklanjuti.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: 12 tindakan proaktif kuartal ini, 9 terverifikasi efektif tepat waktu sehingga kepatuhan = 9/12 × 100% = 75%. Latihan: dari 15 tindakan, 12 tuntas tepat waktu; hitung rasio kepatuhan. Kunci jawaban: 80%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diperdalam pada Bab 13 (tata kelola umpan balik desain) dan Bab 17 (manajemen perubahan).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Identifikasi dan Eliminasi Akar Kegagalan Kronis</h2></summary>

<p><em>Konteks bab:</em> Bab ini memandu penyaringan kegagalan berulang (bad actors) menggunakan data histori CMMS tanpa memasuki metodologi investigasi insiden tunggal Buku 12.</p>

  <details>
  <summary><h3>A. Penyaringan Aset Bermasalah Menggunakan Prinsip Pareto</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan aset berdasarkan dampak kumulatif downtime dan biaya perbaikan guna memfokuskan sumber daya proaktif [S1].</p>

  <h4>Konsep kunci</h4>
  <p>Analisis Pareto, <em>bad actor list</em>, frekuensi kegagalan, dan MTBF operasional.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Proporsi dampak kumulatif <em>P</em><sub>k</sub> = (Σ<sub>i=1..k</sub> <em>D</em><sub>i</sub> / Σ<sub>total</sub> <em>D</em><sub>i</sub>) × 100%, dengan fokus awal pada 20% aset penyumbang &ge; 70% kerugian.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) tarik data downtime dan biaya 12 bulan, (2) urutkan dari nilai terbesar, (3) hitung persentase kumulatif, (4) kunci 5–10 aset teratas sebagai target proaktif kuartalan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Gunakan satuan moneter atau jam downtime yang seragam agar aset berfrekuensi tinggi namun berdampak kecil tidak menutupi aset kritis.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: total downtime 500 jam; 3 pompa teratas menyumbang 180, 110, dan 70 jam sehingga total 360 jam atau 360/500 × 100% = 72%. Latihan: total biaya Rp 400 juta, dua konveyor menyumbang Rp 160 juta dan Rp 120 juta; berapa persen kontribusinya? Kunci jawaban: 70%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengarah ke Bab 3 (hipotesis akar mekanisme) dan Bab 14 (tren pengurangan bad actors).</p>

  </details>

  <details>
  <summary><h3>B. Membedakan Kegagalan Akut Tunggal dan Kegagalan Kronis Berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kriteria kuantitatif untuk memisahkan kegagalan kronis (ranah proaktif) dari insiden akut tunggal [S1], [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kegagalan kronis, laju kegagalan <em>λ</em>, MTBF, dan ambang pengulangan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>MTBF</em> = Total jam operasi / Jumlah kegagalan; pola disebut kronis apabila &ge; 3 kegagalan bermekanisme sama terjadi dalam 12 bulan atau MTBF aktual &lt; 50% MTBF desain.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hitung MTBF aktual per aset, (2) bandingkan dengan target keandalan atau desain pabrikan, (3) tandai mode berulang &ge; 3 kejadian/tahun, (4) pisahkan insiden tunggal ke jalur investigasi insiden.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Aset yang jarang beroperasi (<em>standby</em>) dinilai dengan jumlah siklus <em>start-stop</em>, bukan jam kalender.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pompa beroperasi 8.000 jam/tahun dengan 4 kegagalan segel sehingga <em>MTBF</em> = 8.000/4 = 2.000 jam (target 6.000 jam &rarr; kronis). Latihan: motor berjalan 6.000 jam dengan 5 kerusakan bantalan; berapa MTBF-nya? Kunci jawaban: 1.200 jam.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menegaskan batas cakupan terhadap Buku 12 sekaligus menyiapkan input Bab 15 dan Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan Akar Penyebab Fisik, Manusia, dan Sistemik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan sumber kegagalan kronis ke tiga lapisan agar solusi tidak berhenti pada penggantian suku cadang [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Akar fisik, akar manusia (prosedur/keterampilan), dan akar sistemik (standar pengadaan/desain).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Skor ketuntasan eliminasi <em>E</em> = jumlah lapisan yang ditutup / 3 × 100%; solusi hanya stabil jangka panjang bila akar sistemik ikut ditutup (<em>E</em> = 100%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) identifikasi mekanisme fisik rusak, (2) telusuri penyimpangan praktik kerja atau pemasangan, (3) temukan celah spesifikasi beli atau instruksi kerja, (4) buat tindakan pencegahan pada ketiga lapisan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan menyalahkan individu tanpa memeriksa kelayakan alat kerja, toleransi gambar, dan pelatihan yang disediakan organisasi.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: kebocoran segel ditutup pada fisik (ganti segel), manusia (pelatihan <em>alignment</em>), dan sistemik (revisi SOP toleransi 0,05 mm) sehingga <em>E</em> = 3/3 × 100% = 100%. Latihan: jika hanya fisik dan manusia yang diperbaiki, berapa persen nilai <em>E</em>? Kunci jawaban: 66,7%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terhubung ke Bab 7 (standar pemasangan presisi) dan Bab 13 (perubahan standar rekayasa).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Beban Risiko Kegagalan Berulang untuk Prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung prioritas proyek proaktif memakai perkalian frekuensi tahunan dan dampak biaya per kejadian [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Risk Priority Number</em> finansial (<em>RPN</em><sub>fin</sub>), eksposur tahunan, dan peringkat portofolio.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>RPN</em><sub>fin</sub> = <em>f</em> × <em>D</em> (Rp/tahun), dengan <em>f</em> = frekuensi gagal/tahun dan <em>D</em> = dampak rata-rata per kegagalan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hitung <em>f</em> dari histori 2 tahun agar stabil, (2) masukkan biaya perbaikan dan kehilangan produksi ke <em>D</em>, (3) hitung <em>RPN</em><sub>fin</sub>, (4) alokasikan anggaran proaktif dari peringkat teratas.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Kejadian yang menyangkut keselamatan jiwa tetap diprioritaskan di atas peringkat biaya semata.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: konveyor slip sabuk 6 kali/tahun dengan biaya downtime Rp 25 juta/kejadian sehingga <em>RPN</em><sub>fin</sub> = 6 × 25 = Rp 150 juta/tahun. Latihan: pompa kavitasi 4 kali/tahun dengan dampak Rp 45 juta/kejadian; hitung <em>RPN</em><sub>fin</sub>. Kunci jawaban: Rp 180 juta/tahun.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Memandu seleksi studi kasus pada Bab 15 dan Bab 16.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Efektivitas Eliminasi dengan Uji Stabilitas Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan cara membuktikan bahwa tindakan proaktif benar-benar menaikkan umur pakai komponen [S1], [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Jendela verifikasi, perbandingan MTBF sebelum-sesudah, dan rasio peningkatan umur pakai.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Faktor peningkatan umur <em>K</em><sub>umur</sub> = <em>MTBF</em><sub>sesudah</sub> / <em>MTBF</em><sub>sebelum</sub>; tindakan dinyatakan berhasil bila <em>K</em><sub>umur</sub> &ge; 2,0 tanpa gejala berulang.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) catat <em>MTBF</em><sub>sebelum</sub> 12 bulan terakhir, (2) jalankan aset minimal 90 hari atau 1× siklus gagal lama, (3) pantau parameter suhu/vibrasi/kebersihan oli, (4) sahkan penutupan jika <em>K</em><sub>umur</sub> tercapai.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Periode observasi yang terlalu pendek dapat memberi hasil sukses semu pada komponen berumur menengah.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: MTBF bantalan naik dari 1.500 jam menjadi 4.500 jam pasca-penyelarasan presisi sehingga <em>K</em><sub>umur</sub> = 4.500/1.500 = 3,0. Latihan: jika MTBF naik dari 2.000 jam menjadi 5.000 jam, hitung <em>K</em><sub>umur</sub>. Kunci jawaban: 2,5.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi indikator utama pada Bab 14 (KPI proaktif).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Konsep Domain Kegagalan dan Batas Kondisi Operasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas bagaimana beban berlebih, suhu ekstrem, dan siklus start-stop di luar batas desain mempercepat kerusakan komponen sehingga perlu dikendalikan di sumber.</p>

  <details>
  <summary><h3>A. Pengendalian Beban Operasi terhadap Batas Desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak beban di atas rating desain terhadap percepatan kelelahan material dan umur bantalan [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Faktor beban <em>L</em>, umur fatik bantalan <em>L</em><sub>10</sub>, dan margin keamanan operasional.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Untuk bantalan bola, <em>L</em><sub>10</sub> = (<em>C</em> / <em>P</em>)<sup>3</sup> × 10<sup>6</sup> putaran; kenaikan beban dinamis <em>P</em> sebesar 20% menurunkan umur pakai menjadi (1/1,2)<sup>3</sup> = 0,579 atau berkurang 42,1%.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) catat beban aktual (arus, tekanan, laju umpan), (2) bandingkan dengan batas rating pabrikan, (3) identifikasi pemicu lonjakan beban, (4) pasang pembatas operasi atau <em>interlock</em> alarm.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Eksponen rumus adalah 3 untuk bantalan bola dan 10/3 untuk bantalan rol; pastikan jenis elemen gelinding sesuai.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: beban pompa naik dari 100% menjadi 125% akibat katup buang terlalu terbuka; faktor umur bantalan bola menjadi (1/1,25)<sup>3</sup> = 0,512 (turun 48,8%). Latihan: jika beban turun menjadi 80% (0,8), berapa kali lipat umur bantalan bola meningkat? Kunci jawaban: (1/0,8)<sup>3</sup> = 1,95 kali.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghubungkan desain operasi dengan Bab 10 (pemilihan komponen) dan Bab 15 (pompa sentrifugal).</p>

  </details>

  <details>
  <summary><h3>B. Dampak Kenaikan Suhu terhadap Pelumas dan Isolasi Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur percepatan degradasi oksidasi pelumas dan isolasi motor akibat suhu operasi berlebih [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Aturan Arrhenius sederhana (<em>10 °C rule</em>), laju oksidasi, dan batas suhu kerja aman.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Setiap kenaikan suhu 10 °C di atas batas referensi kira-kira memotong umur pelumas mineral maupun isolasi belitan sebesar 50% (faktor umur 0,5<sup>Δ<em>T</em>/10</sup>).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) ukur suhu rumah bantalan dan belitan pada beban puncak, (2) bandingkan dengan batas kelas isolasi/pelumas, (3) bersihkan sirip pendingin dan ventilasi, (4) perbaiki aliran pendingin bila Δ<em>T</em> &gt; 10 °C.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Aturan 10 °C merupakan pendekatan praktis untuk oksidasi termal; oli sintetis tertentu memiliki rentang stabilitas lebih lebar.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: suhu operasi rumah bantalan turun dari 85 °C ke 65 °C (Δ<em>T</em> = −20 °C), sehingga umur pelumas diperkirakan naik 2<sup>20/10</sup> = 4 kali lipat. Latihan: jika suhu naik 10 °C di atas batas desain, berapa persen sisa umur relatif isolasi? Kunci jawaban: 50%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi Bab 4 (akar penyebab pelumasan buruk) dan Bab 12 (verifikasi pemasok pendingin).</p>

  </details>

  <details>
  <summary><h3>C. Mengurangi Stres Siklus Start-Stop yang Merusak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan frekuensi <em>start-stop</em> dan kejut torsi yang memperpendek umur poros, kopling, serta motor [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kejut torsi awal, <em>inrush current</em>, kelelahan siklus rendah, dan penggunaan <em>soft starter</em>/VFD.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Jumlah siklus ekuivalen <em>N</em><sub>eq</sub> = jumlah <em>start</em> harian × 365; pada konveyor besar atau motor MV, 1 <em>direct-on-line start</em> menimbulkan stres termal setara beberapa jam operasi stabil.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) catat log frekuensi <em>start-stop</em> dari PLC/SCADA, (2) perbaiki logika level tangki atau buffer umpan untuk mencegah <em>cycling</em> cepat, (3) terapkan penundaan <em>restart</em> minimum, (4) evaluasi <em>soft starter</em> atau VFD bila diperlukan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan menunda <em>stop</em> pada kondisi darurat keselamatan proses; optimasi hanya untuk siklus normal.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: logika level tangki sempit memicu 12 <em>start</em>/hari (4.380/tahun); pelebaran <em>deadband</em> level menurunkannya menjadi 3 <em>start</em>/hari (1.095/tahun), pengurangan 75%. Latihan: dari 8 <em>start</em>/hari menjadi 2 <em>start</em>/hari, berapa persen penurunan siklus? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diterapkan pada studi kasus pompa (Bab 15) dan <em>belt conveyor</em> (Bab 16).</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Zona Operasi Berbahaya: Kavitasi dan Resirkulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi dan menghilangkan kondisi hidrolik merusak seperti kavitasi pompa sebelum merusak impeler dan segel [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Net Positive Suction Head</em> (NPSHa vs NPSHr), margin kavitasi, dan <em>Best Efficiency Point</em> (BEP).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Syarat bebas kavitasi: <em>NPSHa</em> &ge; <em>NPSHr</em> + margin (umumnya 0,5–1,5 m tergantung fluida); operasi ideal pada 70%–120% laju aliran BEP.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) ukur tekanan isap dan elevasi tangki, (2) hitung <em>NPSHa</em> pada suhu kerja puncak, (3) bersihkan <em>strainer</em> isap dan cek kebocoran udara, (4) sesuaikan laju aliran mendekati BEP.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Perhitungan hidrolik rinci sistem fluida mengacu literatur pompa dan tidak dibahas mendalam di luar aspek keandalan operasional.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pompa dengan <em>NPSHr</em> = 4,0 m dan <em>NPSHa</em> = 4,2 m memiliki margin 0,2 m (rawan kavitasi). Menurunkan kehilangan gesek isap 1,0 m menaikkan margin menjadi 1,2 m. Latihan: jika <em>NPSHa</em> = 5,5 m dan <em>NPSHr</em> = 3,8 m, berapa marginnya? Kunci jawaban: 1,7 m.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi inti analisis kasus pompa sentrifugal pada Bab 15.</p>

  </details>

  <details>
  <summary><h3>E. Standarisasi Jendela Operasi Aman (Operating Envelope)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun batas operasi hijau-kuning-merah yang dipahami operator guna mencegah eksposur stres kronis [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Jendela operasi aman, alarm peringatan dini, dan kepatuhan operator.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Indeks stabilitas operasi <em>O</em><sub>stab</sub> = jam operasi di zona hijau / total jam operasi × 100% (target &ge; 95%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) tetapkan batas atas/bawah arus, tekanan, suhu, dan getaran, (2) tampilkan batas di panel HMI/SCADA, (3) tulis respon operator untuk zona kuning, (4) audit penyimpangan setiap rapat mingguan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Batas alarm tidak boleh tumpang tindih dengan batas <em>trip</em> keselamatan agar operator memiliki waktu koreksi.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dalam 720 jam/bulan, pompa berjalan 684 jam di zona hijau sehingga <em>O</em><sub>stab</sub> = 684/720 × 100% = 95%. Latihan: jika 648 dari 720 jam berada di zona hijau, hitung <em>O</em><sub>stab</sub>. Kunci jawaban: 90%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mendukung Bab 13 (umpan balik ke operasi) dan Bab 14 (KPI proaktif).</p>

  </details>

  <details>
  <summary><h3>F. Audit Kondisi Lingkungan Kerja terhadap Integritas Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan faktor lingkungan seperti debu abrasif, kelembapan tinggi, dan panas radiasi yang mempercepat keausan [S1], [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Pengendalian sumber debu, segel labirin, pelindung cuaca, dan ventilasi ruang mesin.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Beban partikel lingkungan di sekitar rumah bantalan atau saluran isap udara motor idealnya dikendalikan melalui penghalang fisik sehingga frekuensi pembersihan tidak melewati 1×/minggu.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) inspeksi visual akumulasi debu/air di area mesin, (2) tutup kebocoran pipa/cerobong debu di sumbernya, (3) pasang kanopi/pelindung semprotan air, (4) tingkatkan proteksi IP motor atau rumah bantalan bila diperlukan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Langkah pembersihan rutin hanya bersifat sementara apabila sumber kebocoran material atau uap di lingkungan belum ditutup.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pemasangan tudung pelindung debu pada 4 bantal blok konveyor menurunkan kebutuhan ganti gemuk dari 7 hari menjadi 28 hari (faktor 4×). Latihan: jika interval naik dari 10 hari menjadi 30 hari, berapa faktor peningkatannya? Kunci jawaban: 3×.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi jembatan langsung ke Bab 4 (pencegahan kontaminasi pelumas) dan Bab 16 (konveyor di area berdebu).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Eliminasi Akar Penyebab Pelumasan Buruk</h2></summary>

<p><em>Konteks bab:</em> Bab ini fokus pada pencegahan akar kegagalan terkait pelumasan (kontaminasi, salah jenis, volume salah, dan penyimpanan buruk) tanpa memasuki teori tribologi penuh.</p>

  <details>
  <summary><h3>A. Pengendalian Kesalahan Pemilihan dan Pencampuran Pelumas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pencampuran oli atau gemuk yang tidak kompatibel yang menyebabkan degradasi aditif dan kerusakan bantalan [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kompatibilitas pengental gemuk, kode warna pelumas, dan label visual titik lumas.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Kesalahan titik lumas = 0% sebagai target; kode warna &amp; bentuk simbol standar memisahkan minimal viskositas ISO VG dan jenis basa oli (mineral vs sintetis).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) audit jumlah SKU pelumas dan rasionalisasi ke varian esensial, (2) tetapkan kode warna unik per SKU, (3) pasang label permanen pada drum, alat transfer, dan mesin, (4) terapkan aturan 1 wadah transfer per 1 jenis pelumas.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Teori formulasi kimia aditif dan mekanisme film hidrodinamik dibahas pada rumpun Tribologi dan Pelumasan.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: rasionalisasi gudang dari 18 SKU pelumas menjadi 9 SKU memangkas potensi salah pilih sebesar (18−9)/18 × 100% = 50%. Latihan: jika 16 SKU disederhanakan menjadi 10 SKU, berapa persen reduksi varian? Kunci jawaban: 37,5%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terhubung ke Bab 5 (pengendalian kontaminasi) dan Bab 6 (sistem filtrasi).</p>

  </details>

  <details>
  <summary><h3>B. Menghilangkan Kegagalan Akibat Pelumasan Berlebih dan Kurang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan volume dan interval pelumasan agar bantalan tidak mengalami <em>churning</em> panas maupun kelaparan film pelumas [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Over-greasing</em>, <em>under-greasing</em>, kapasitas pompa gemuk per tembakan, dan kalkulasi volume.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Volume gemuk pengisian ulang bantalan radial: <em>G</em> (gram) = 0,005 × <em>D</em> × <em>B</em>, dengan <em>D</em> = diameter luar bantalan (mm) dan <em>B</em> = lebar bantalan (mm).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) ukur diameter luar <em>D</em> dan lebar <em>B</em> tiap bantalan, (2) hitung <em>G</em>, (3) kalibrasi keluaran per pompaan <em>grease gun</em>, (4) cantumkan jumlah pompaan pada label titik lumas.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Rumus berlaku untuk pengisian ulang berkala pada rumah bantalan standar; ruang kosong tidak boleh diisi penuh 100%.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: bantalan dengan <em>D</em> = 100 mm dan <em>B</em> = 30 mm membutuhkan <em>G</em> = 0,005 × 100 × 30 = 15 gram. Bila keluaran <em>grease gun</em> 1,5 g/tembakan, gunakan 10 tembakan. Latihan: <em>D</em> = 120 mm, <em>B</em> = 40 mm, keluaran 2 g/tembakan; berapa gram dan berapa tembakan? Kunci jawaban: 24 gram (12 tembakan).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Relevan langsung dengan Bab 15 (bantalan pompa) dan Bab 16 (bantalan rol konveyor).</p>

  </details>

  <details>
  <summary><h3>C. Desain Ruang Penyimpanan dan Penanganan Pelumas Bersih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus jalur masuknya air dan debu sebelum pelumas mencapai mesin dengan menata ruang pelumasan (<em>lube room</em>) [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Penyimpanan tertutup, <em>desiccant breather</em> pada drum, dan prinsip FIFO (<em>First-In First-Out</em>).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Drum baru pabrikan umumnya memiliki kebersihan ISO 4406 sekitar 20/18/15 sehingga wajib disaring terlebih dahulu sebelum dituang ke mesin presisi yang menuntut 16/14/11.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) simpan drum horizontal atau miring dengan rak tertutup, (2) gunakan keran khusus dan wadah transfer tertutup berlabel, (3) pasang saringan <em>kidney-loop</em> pada pengisian, (4) rotasi stok dengan aturan FIFO.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan menggunakan corong terbuka atau kaleng bekas yang terpapar debu bengkel.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penggantian wadah terbuka ke sistem transfer tertutup bersaringan menurunkan jumlah partikel &gt; 4 μm dari 10.000/mL menjadi 1.250/mL (turun 87,5%). Latihan: dari 8.000/mL menjadi 1.000/mL, berapa persen penurunan partikel? Kunci jawaban: 87,5%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi syarat awal efektivitas target ISO 4406 pada Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Menghilangkan Sumber Masuknya Air ke Sistem Oli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah korosi, hidrolisis aditif, dan kelelahan mikro akibat kontaminasi air bebas maupun terlarut [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Air terlarut vs air bebas, kondensasi harian, <em>sight glass</em>, dan kebocoran <em>cooler</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Ambang praktis air total untuk oli turbin/hidrolik umumnya &lt; 100–200 ppm; kenaikan air mempercepat keausan fatik secara drastis.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pasang <em>desiccant breather</em> untuk mencegah udara lembap masuk saat mesin dingin, (2) uji tekanan penukar kalor oli secara berkala, (3) perbaiki segel poros dari semprotan air pencuci, (4) tiriskan kondensat dasar tangki bila ada.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pemisahan air dengan <em>centrifuge</em> atau <em>vacuum dehydrator</em> adalah tindakan korektif; sumber masuknya air tetap harus ditutup.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: mengganti tutup ventilasi standar menjadi <em>desiccant breather</em> pada gearbox menekan kadar air dari 600 ppm menjadi 150 ppm (reduksi 75%). Latihan: dari 800 ppm ke 200 ppm, berapa persen penurunannya? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terkait langsung dengan Bab 5 (kode kontaminasi) dan Bab 6 (filtrasi dan pemeliharaan oli).</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan Degradasi Oli Melalui Inspeksi Visual dan Rutin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa sederhana operator untuk menangkap anomali pelumasan sebelum merusak komponen [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kejernihan oli, level <em>sight glass</em>, kebocoran segel, dan kondisi <em>breather</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target rasio kebocoran minor: 0 tetesan aktif per menit pada mesin kritis; kebocoran 1 tetes/detik setara kira-kira 1.500 liter/tahun.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa level oli pada kondisi standar (berhenti/jalan sesuai tanda), (2) cek warna gel atau perubahan bau hangus, (3) catat perubahan warna butiran silika gel pada <em>breather</em>, (4) tindak lanjuti segera tetesan aktif.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pengambilan sampel laboratorium tetap diperlukan untuk validasi kuantitatif viskositas dan keausan logam.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: satu kebocoran 1 tetes setiap 2 detik (sekitar 750 L/tahun) pada oli Rp 40.000/L membuang Rp 30 juta/tahun. Latihan: bila kebocoran 1 tetes/detik (1.500 L/tahun) seharga Rp 35.000/L, berapa kerugian per tahun? Kunci jawaban: Rp 52,5 juta/tahun.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi penunjang inspeksi operator pada Bab 14 dan Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pengendalian Kontaminasi dan Target Kebersihan ISO 4406</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas standar kuantifikasi partikel padat dalam pelumas sesuai ISO 4406:2021 serta cara menetapkan target kebersihan guna memperpanjang umur bantalan dan sistem hidrolik.</p>

  <details>
  <summary><h3>A. Membaca dan Menafsirkan Kode Kebersihan Tiga Angka ISO 4406</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai pembacaan kode 3 angka partikel &gt; 4 μm, &gt; 6 μm, dan &gt; 14 μm sesuai [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Distribusi ukuran partikel, skala logaritmik basis 2, dan batas keausan <em>clearance</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Setiap kenaikan 1 angka kode [S3] menggandakan jumlah partikel per mL (faktor 2×); penurunan 3 angka kode mengurangi partikel menjadi 1/8 (turun 87,5%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) baca laporan penghitung partikel laboratorium, (2) bandingkan tiga angka aktual terhadap target komponen, (3) fokuskan perbaikan pada partikel seukuran celah film pelumas (umumnya 4–14 μm), (4) catat tren per kuartal.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Kode ISO 4406 hanya mengukur partikel padat dan tidak membedakan partikel logam keras dari gelembung udara atau tetesan air.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: kebersihan oli hidrolik turun dari kode 20/18/15 ke 17/15/12 (selisih −3 angka pada tiap kanal), sehingga jumlah partikel berkurang menjadi (1/2)<sup>3</sup> = 1/8 atau turun 87,5%. Latihan: jika kode turun 2 angka pada tiap kanal, berapa persen pengurangan jumlah partikel? Kunci jawaban: 75% (sisa 1/4).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi bahasa kuantitatif bagi Bab 6 (pemilihan filter) dan Bab 14 (KPI kebersihan oli).</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan Target Kebersihan Berdasarkan Kekritisan Komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan target ISO 4406 yang proporsional dengan celah pelumasan dan tekanan kerja komponen [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Celah film pelumas, katup servo, bantalan rol, dan <em>gearbox</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Contoh target praktis: katup servo tekanan tinggi 15/13/10, sistem hidrolik standar 17/15/12, bantalan pompa/motor 16/14/11, dan <em>gearbox</em> industri 18/16/13.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) kelompokkan aset berdasarkan sensitivitas celah internal, (2) tetapkan target kode ISO 4406 realistis, (3) dokumentasikan dalam standar pemeliharaan, (4) tinjau ulang bila terjadi kegagalan berulang.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Menetapkan target terlalu ketat pada aset non-kritis meningkatkan biaya elemen filter tanpa manfaat umur pakai sepadan.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: <em>gearbox</em> konveyor memiliki target 18/16/13 tetapi hasil uji menunjukkan 21/19/16 (selisih +3 angka &rarr; 8× lebih kotor). Latihan: jika target 16/14/11 dan aktual 18/16/13, berapa kali lipat kelebihan partikelnya? Kunci jawaban: 4×.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diterapkan pada pemilihan filter Bab 6 dan evaluasi pompa Bab 15.</p>

  </details>

  <details>
  <summary><h3>C. Prosedur Pengambilan Sampel Oli yang Bebas Kontaminasi Sekunder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan bias hasil uji akibat titik sampling mati atau botol sampel yang kotor [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Live zone sampling</em>, <em>flushing</em> jalur, dan kebersihan botol uji.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Volume <em>flushing</em> minimum umumnya 3–5× volume mati selang atau katup sampling sebelum botol diisi; pengisian botol sekitar 75%–80% kapasitas.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) ambil sampel saat mesin beroperasi pada suhu normal, (2) gunakan port sampling bertekanan di zona aliran turbulen, (3) bilas jalur 3–5× volume mati, (4) tutup rapat botol berlabel lengkap dan kirim segera.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan mengambil sampel dari dasar tangki atau keran pembuangan karena endapan akan membuat hasil palsu terlalu kotor.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: selang sampling bervolume 20 mL membutuhkan <em>flushing</em> 5 × 20 = 100 mL sebelum pengisian botol 120 mL (diisi ~95 mL). Latihan: jika volume mati port 15 mL dan faktor bilas 4×, berapa mL harus dibuang terlebih dahulu? Kunci jawaban: 60 mL.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Memastikan keabsahan data tren pada Bab 14.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Faktor Perpanjangan Umur Pakai dari Oli Bersih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengestimasi kenaikan umur bantalan dan komponen hidrolik dari perbaikan kode kebersihan oli [S3], [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Life extension factor</em> (LEF), pengurangan partikel abrasif, dan penghematan biaya penggantian.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Sebagai saringan konservatif berbasis referensi industri, penurunan 2 angka kode ISO 4406 pada bantalan/hidrolik dapat memperpanjang umur pakai komponen 1,5× hingga 2× lipat apabila tidak ada cacat pemasangan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) bandingkan kode awal dan target setelah filtrasi, (2) validasi bahwa faktor lain (<em>alignment</em>, beban) normal, (3) hitung estimasi penghematan suku cadang tahunan, (4) pantau realisasi kegagalan 12 bulan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Faktor pengali hanya berlaku bila mode kegagalan dominan sebelumnya adalah abrasi atau <em>spalling</em> akibat partikel padat.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: perbaikan kode <em>gearbox</em> dari 20/18/15 ke 18/16/13 (turun 2 angka) dengan estimasi konservatif 1,5× menaikkan interval penggantian bantalan dari 2 tahun menjadi 3 tahun. Latihan: bila umur naik dari 18 bulan menjadi 27 bulan, berapa persen kenaikan umurnya? Kunci jawaban: 50%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mendukung justifikasi finansial modifikasi filtrasi pada Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Audit Titik Masuk Kontaminan pada Mesin Eksisting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh celah fisik tempat debu dan air masuk ke dalam sistem pelumasan (<em>ingression audit</em>) [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Breather</em>, segel poros, pintu inspeksi, dan titik pengisian oli.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Indeks kerapian jalur masuk <em>I</em><sub>tutup</sub> = titik masuk terlindungi / total titik masuk × 100% (target &ge; 95%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) kelilingi mesin dan tandai semua bukaan tangki/rumah bantalan, (2) periksa kondisi <em>gasket</em>, segel, dan tutup, (3) prioritaskan perbaikan pada bukaan berisap udara saat dingin, (4) kunci standar inspeksi berkala.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pemasangan filter mahal tidak efektif bila penutup tangki dibiarkan terbuka atau segel poros sobek.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 20 titik masuk pada unit hidrolik, 19 telah tersegel atau memakai <em>desiccant breather</em> sehingga <em>I</em><sub>tutup</sub> = 19/20 × 100% = 95%. Latihan: jika 14 dari 20 titik terlindungi, hitung <em>I</em><sub>tutup</sub>. Kunci jawaban: 70%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terhubung langsung ke Bab 6 (sistem filtrasi terpadu) dan Bab 16 (studi kasus konveyor).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Strategi Filtrasi dan Penutupan Jalur Masuk Kontaminan</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan pemilihan efisiensi filter (beta ratio), konfigurasi offline kidney-loop, dan modifikasi breather agar kebersihan oli terjaga secara permanen.</p>

  <details>
  <summary><h3>A. Memahami Beta Ratio dan Efisiensi Penangkapan Filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rasio beta (β<sub>x</sub>) sebagai ukuran kuantitatif kemampuan filter menangkap partikel ukuran <em>x</em> mikron [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Beta ratio</em>, efisiensi penyaringan (%), dan rating mikron absolut vs nominal.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Efisiensi = ((β<sub>x</sub> − 1) / β<sub>x</sub>) × 100%. Contoh: β<sub>10</sub> = 200 berarti efisiensi 99,5% untuk partikel &ge; 10 μm.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) tentukan ukuran partikel kritis yang merusak komponen, (2) pilih filter dengan β<sub>x</sub> &ge; 200 (efisiensi &ge; 99,5%) pada ukuran tersebut, (3) periksa kapasitas tahan kotoran (<em>dirt holding capacity</em>), (4) hindari filter nominal yang tidak teruji.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Rating mikron terlalu halus pada jalur isap pompa dapat menyebabkan kavitasi bila penurunan tekanan (Δ<em>P</em>) tinggi.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: filter dengan β<sub>5</sub> = 100 memiliki efisiensi ((100−1)/100) × 100% = 99,0%. Latihan: hitung efisiensi filter dengan β<sub>6</sub> = 1.000. Kunci jawaban: 99,9%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi dasar desain sistem filtrasi Bab 6/B dan 6/C.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Filtrasi Offline Kidney-Loop untuk Tangki Besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang unit filtrasi sirkulasi independen (<em>kidney-loop</em>) yang bekerja kontinu pada laju aliran stabil [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Laju aliran <em>turnover</em>, penyaringan tanpa kejut tekanan, dan pembersihan oli baru.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Kapasitas pompa <em>kidney-loop</em> umumnya 10%–20% dari volume tangki per menit (siklus <em>turnover</em> 5–10 menit) agar seluruh isi tangki terolah berulang.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hitung volume tangki kerja, (2) pilih kapasitas pompa <em>kidney-loop</em>, (3) tempatkan isap di zona tenang bawah dan balik di sisi berlawanan, (4) lengkapi indikator Δ<em>P</em> untuk jadwal ganti elemen.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Sirkulasi <em>offline</em> tidak menggantikan filter tekanan tinggi tepat di hulu katup servo sensitif.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: tangki 1.000 L dengan target <em>turnover</em> 10 menit memerlukan pompa <em>kidney-loop</em> berkapasitas 1.000/10 = 100 L/menit (atau 20 L/menit jika memakai target 50 menit/siklus). Latihan: tangki 600 L dengan pompa 30 L/menit; berapa menit satu kali <em>turnover</em>? Kunci jawaban: 20 menit.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Digunakan pada unit hidrolik besar dan sistem pelumasan konveyor Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Desiccant Breather untuk Mencegah Pernapasan Udara Lembap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah masuknya debu dan uap air akibat perubahan volume oli selama siklus panas-dingin mesin [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Penyerapan silika gel, filter udara 3 μm, dan <em>check valve</em> satu arah.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio kapasitas udara <em>breather</em> harus melebihi laju perubahan volume oli puncak agar tidak menimbulkan tekanan atau vakum berlebih di ruang kepala tangki.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hitung laju pertukaran udara tangki, (2) pasang adaptor kedap pada lubang pengisian/ventilasi, (3) pilih <em>breather</em> berindikator warna silika, (4) jadwalkan penggantian saat 75%–80% media berubah warna.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pada lingkungan berpercik cairan kimia korosif, pastikan selongsong plastik tahan paparan atau gunakan jalur pipa ekstensi ke area bersih.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: perubahan suhu 30 °C memicu ekspansi oli pada tangki besar sehingga udara lembap terhisap setiap mesin berhenti; <em>desiccant breather</em> menangkap kelembapan hingga 70% lebih efektif dibanding tutup saringan kawat. Latihan: jika media berubah warna 80% pada minggu ke-10, kapan jadwal penggantian konservatif? Kunci jawaban: sekitar minggu ke-8 hingga 9.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi pencegahan masuknya air Bab 4/D.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Penggantian Elemen Filter Berdasarkan ΔP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan jadwal penggantian filter berdasarkan indikator perbedaan tekanan (Δ<em>P</em>), bukan sekadar kalender [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Bypass valve</em>, kurva jenuh filter, dan indikator Δ<em>P</em> visual/elektronik.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Elemen wajib diganti pada ambang Δ<em>P</em> sekitar 70%–80% dari tekanan bukaan <em>bypass valve</em> untuk mencegah oli kotor lolos tanpa tersaring.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) catat Δ<em>P</em> awal elemen bersih pada suhu kerja, (2) pasang penanda ambang ganti, (3) hindari penggantian prematur saat Δ<em>P</em> masih rendah, (4) selidiki bila Δ<em>P</em> melonjak tiba-tiba (indikasi keausan atau air).</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pembacaan Δ<em>P</em> saat oli masih dingin menghasilkan angka tinggi palsu akibat viskositas sementara.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: filter dengan katup <em>bypass</em> 3,5 bar diberi batas ganti 80% × 3,5 = 2,8 bar. Latihan: bila katup <em>bypass</em> membuka pada 2,5 bar, berapa batas Δ<em>P</em> penggantian pada 80%? Kunci jawaban: 2,0 bar.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghindari biaya filter berlebih sekaligus menjaga keamanan sistem Bab 14.</p>

  </details>

  <details>
  <summary><h3>E. Pemeliharaan Proaktif Segel Poros dan Bearing Isolator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti segel bibir konvensional (<em>lip seal</em>) berumur pendek dengan <em>bearing isolator</em> non-kontak untuk menutup jalur kontaminasi [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Lip seal</em> vs <em>labyrinth isolator</em>, keausan poros, dan proteksi IP.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Lip seal</em> menggesek poros sehingga berisiko melukai permukaan poros dan bocor setelah beberapa ribu jam, sedangkan <em>bearing isolator</em> non-kontak tidak aus oleh gesekan poros.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) identifikasi pompa/motor dengan riwayat kebocoran segel berulang, (2) periksa alur aus pada poros, (3) ukur dimensi rumah bantalan untuk opsi <em>bearing isolator</em>, (4) verifikasi kekedapan terhadap semprotan air pencuci.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Biaya awal lebih tinggi; kelayakan dihitung lewat penghematan penggantian bantalan dan perbaikan poros.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: peningkatan ke <em>bearing isolator</em> seharga Rp 6 juta pada pompa yang mengalami 2× kerusakan bantalan/tahun (Rp 12 juta/tahun) menghasilkan <em>payback</em> = (6/12) × 12 = 6 bulan. Latihan: biaya Rp 9 juta, penghematan Rp 18 juta/tahun; berapa bulan <em>payback</em>? Kunci jawaban: 6 bulan.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi opsi <em>redesign</em> ringan pada Bab 11 dan studi kasus pompa Bab 15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Penyelarasan (Alignment) Presisi dan Penghapusan Gaya Parasit</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan mengapa ketidaksejajaran poros dan kaki mesin tidak rata (soft foot) menjadi pemicu utama kegagalan dini bantalan dan segel; detail langkah lapangan laser alignment merujuk Buku 38.</p>

  <details>
  <summary><h3>A. Pengaruh Ketidaksejajaran Poros terhadap Beban Bantalan dan Segel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana <em>misalignment</em> sudut dan sejajar (<em>offset</em>) menimbulkan gaya siklik merusak di luar perhitungan beban desain [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Angular misalignment</em>, <em>parallel offset</em>, gaya reaksi kopling, dan kenaikan vibrasi 2× rpm.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Batas toleransi umum penyelarasan presisi pada 1.500 rpm adalah sekitar &le; 0,05 mm untuk <em>offset</em> dan &le; 0,05 mm/100 mm untuk sudut (makin ketat pada 3.000 rpm).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa jenis kopling dan kecepatan putar, (2) tentukan target toleransi presisi, (3) ukur kondisi awal sebelum pembongkaran, (4) koreksi sesuai prosedur Buku 38 hingga berada dalam zona hijau.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Prosedur langkah demi langkah operasi alat laser <em>alignment</em> dibahas penuh pada Buku 38.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: <em>offset</em> awal 0,25 mm pada motor 1.500 rpm adalah 5× di atas batas presisi 0,05 mm; koreksi menurunkan beban siklik dan suhu rumah bantalan. Latihan: jika batas 3.000 rpm adalah 0,03 mm dan aktual 0,12 mm, berapa kali lipat melebihi batas? Kunci jawaban: 4×.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Berpasangan erat dengan Bab 7/B (<em>soft foot</em>) dan Bab 15 (studi kasus pompa).</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi dan Koreksi Soft Foot Sebelum Alignment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus distorsi rangka motor atau pompa akibat kaki mesin tidak menumpu rata pada fondasi [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Soft foot</em> paralel, menyudut, dan <em>induced soft foot</em> akibat tegangan pipa.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Batas toleransi maksimum gerakan kaki mesin saat baut dikendurkan satu per satu umumnya &le; 0,05 mm (0,002 inci).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) bersihkan pelat dasar dari karat dan cat tebal, (2) pasang indikator jarum atau sensor laser pada tiap kaki, (3) kendurkan satu baut dan catat lonjakan, (4) sisipkan <em>shim</em> baja tahan karat bertahap (maksimum 3–4 lembar) hingga semua kaki &le; 0,05 mm.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan menggunakan <em>shim</em> berkarat, potongan kaleng, atau tumpukan lebih dari 4 lembar karena memicu efek pegas.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: kaki kanan depan terangkat 0,18 mm saat baut dikendurkan; penambahan <em>shim</em> 0,15 mm menurunkannya ke 0,03 mm (lulus &le; 0,05 mm). Latihan: jika lonjakan awal 0,12 mm dikoreksi dengan <em>shim</em> 0,10 mm, berapa sisa gerakan kaki? Kunci jawaban: 0,02 mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Prasyarat wajib sebelum Bab 7/C (tegangan pipa) dan penyelarasan akhir.</p>

  </details>

  <details>
  <summary><h3>C. Menghilangkan Tegangan Pipa (Pipe Strain) pada Mesin Rotasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah deformasi rumah pompa dan pergeseran poros akibat beban pipa yang ditarik paksa ke flensa pompa [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Pipe strain</em>, <em>pipe hanger</em>, ketidaksejajaran flensa, dan pemeriksaan indikator dial.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Kriteria penerimaan: saat baut flensa pipa dikencangkan, pergerakan poros atau rumah pompa pada indikator dial harus &le; 0,05 mm.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) lepas baut flensa saat pompa terkunci, (2) periksa celah dan kesejajaran alami flensa pipa, (3) sesuaikan posisi penyangga pipa (<em>support</em>) bila flensa meleset, (4) pasang kembali dan verifikasi pergeseran &le; 0,05 mm.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan pernah menggunakan baut flensa untuk menarik pipa yang tidak sejajar.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pengencangan flensa isap menarik poros pompa sebesar 0,15 mm; setelah penyangga pipa ditinggikan, pergeseran turun ke 0,02 mm. Latihan: jika pergeseran awal 0,10 mm dan batas 0,05 mm, berapa besar kelebihan tegangan gerak? Kunci jawaban: 0,05 mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi bagian tak terpisahkan dari studi kasus pompa Bab 15.</p>

  </details>

  <details>
  <summary><h3>D. Kompensasi Pertumbuhan Termal (Thermal Growth)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan target penyelarasan saat kondisi dingin agar poros sejajar sempurna ketika mesin mencapai suhu operasi [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Koefisien muai linier <em>α</em>, kenaikan tinggi pusat poros Δ<em>H</em>, dan penyelarasan target panas.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rumus muai vertikal: Δ<em>H</em> = <em>α</em> × <em>L</em> × Δ<em>T</em>, dengan <em>α</em> baja ≈ 12 × 10<sup>−6</sup> /°C, <em>L</em> = tinggi dari fondasi ke sumbu poros (mm), dan Δ<em>T</em> = kenaikan suhu (°C).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) ukur atau peroleh data pabrikan Δ<em>T</em> kerja, (2) hitung Δ<em>H</em> pompa dan motor, (3) tentukan selisih target vertikal dingin, (4) validasi ulang kesejajaran segera setelah <em>hot check</em>.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jika kedua mesin memuai sama besar (Δ<em>T</em> dan <em>L</em> sama), tidak diperlukan kompensasi selisih vertikal.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pompa baja dengan <em>L</em> = 400 mm dan Δ<em>T</em> = 80 °C memuai Δ<em>H</em> = 12 × 10<sup>−6</sup> × 400 × 80 = 0,384 mm. Latihan: bila <em>L</em> = 500 mm dan Δ<em>T</em> = 50 °C pada baja, hitung Δ<em>H</em>. Kunci jawaban: 0,30 mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Penting untuk pompa proses panas Bab 15.</p>

  </details>

  <details>
  <summary><h3>E. Standarisasi Pelat Dasar, Grouting, dan Toleransi Baut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kekakuan struktur fondasi sehingga hasil penyelarasan presisi tidak berubah akibat resonansi atau getaran [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Baseplate</em> kaku, <em>epoxy grout</em>, torsi baut jangkar, dan ruang gerak <em>jackbolt</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Setiap kaki motor harus memiliki <em>jackbolt</em> untuk penyetelan halus serta celah penyetelan horizontal minimal &plusmn; 3 mm sebelum pemasangan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa rongga kosong bawah pelat dasar dengan uji ketuk, (2) isi ulang rongga dengan <em>epoxy grout</em> bila ditemukan bunyi nyaring, (3) pastikan kelengkapan <em>jackbolt</em>, (4) kencangkan baut fondasi dengan kunci torsi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Fondasi retak atau berongga membatalkan hasil penyelarasan presisi dalam beberapa minggu operasi.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: ditemukan 2 rongga di bawah pelat dasar motor pompa 75 kW; pengisian <em>epoxy grout</em> menurunkan amplitudo getaran rangka hingga 40%. Latihan: jika getaran awal 5,0 mm/s turun 40%, berapa nilai getaran akhirnya? Kunci jawaban: 3,0 mm/s.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menyiapkan fondasi untuk instalasi presisi Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penyeimbangan Presisi Rotor Mengacu ISO 21940-11</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan dasar kelas kualitas keseimbangan (G-grade) dan penghapusan ketidakseimbangan massa rotor sebagai sumber getaran siklik kronis.</p>

  <details>
  <summary><h3>A. Konsep Ketidakseimbangan Massa dan Gaya Sentrifugal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besarnya gaya sentrifugal merusak akibat eksentrisitas pusat massa terhadap sumbu putar rotor [S2].</p>

  <h4>Konsep kunci</h4>
  <p><em>Unbalance</em> (<em>U</em>), massa koreksi <em>m</em>, jari-jari <em>r</em>, dan gaya sentrifugal <em>F</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>U</em> = <em>m</em> × <em>r</em> (g·mm), sedangkan gaya <em>F</em> = <em>m</em> × <em>r</em> × <em>ω</em><sup>2</sup> (N, dengan <em>m</em> kg, <em>r</em> m, dan <em>ω</em> = 2π<em>n</em>/60 rad/s).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) identifikasi sinyal vibrasi dominan pada frekuensi 1× rpm, (2) bersihkan kerak atau penumpukan material pada impeler/kipas, (3) ukur <em>unbalance</em> residual, (4) tambahkan/kurangi massa koreksi sesuai arah fase.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pastikan tidak terjadi kelonggaran mekanis atau poros bengkok sebelum melakukan penyeimbangan.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penumpukan kerak 20 g pada jari-jari 150 mm menimbulkan <em>U</em> = 20 × 150 = 3.000 g·mm. Latihan: jika kerak 15 g menempel pada jari-jari 200 mm, berapa <em>U</em> yang timbul? Kunci jawaban: 3.000 g·mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi dasar spesifikasi kelas keseimbangan pada Bab 8/B.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan Batas Unbalance Residual dengan Kelas G (ISO 21940-11)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kelas kualitas keseimbangan <em>G</em> sesuai [S2] agar batas penerimaan bengkel maupun lapangan terukur jelas.</p>

  <h4>Konsep kunci</h4>
  <p>Grade <em>G</em> (mis. G2,5 atau G6,3), eksentrisitas spesifik <em>e</em><sub>per</sub>, dan kecepatan sudut layanan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>e</em><sub>per</sub> (μm) = 1.000 × <em>G</em> / <em>ω</em>; batas <em>U</em><sub>per</sub> (g·mm) = <em>e</em><sub>per</sub> × <em>M</em> (kg).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pilih grade [S2] sesuai jenis mesin (umumnya G6,3 untuk pompa/kipas standar, G2,5 untuk motor presisi/kompresor), (2) hitung <em>ω</em> pada kecepatan operasi maksimum, (3) hitung <em>U</em><sub>per</sub> total, (4) bagi sesuai jumlah bidang koreksi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Berlaku untuk rotor kaku (beroperasi jauh di bawah kecepatan kritis pertamanya).</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: rotor pompa 100 kg, G6,3, 1.500 rpm (<em>ω</em> = 157,1 rad/s); <em>e</em><sub>per</sub> = 6.300/157,1 = 40,1 μm sehingga <em>U</em><sub>per</sub> = 4.010 g·mm. Latihan: jika massa rotor 50 kg dengan <em>e</em><sub>per</sub> yang sama (40,1 μm), berapa <em>U</em><sub>per</sub>? Kunci jawaban: 2.005 g·mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Digunakan sebagai kriteria penerimaan perbaikan bengkel pada Bab 12.</p>

  </details>

  <details>
  <summary><h3>C. Pencegahan Unbalance Sekunder Akibat Korosi dan Penumpukan Kerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus penyebab operasional yang membuat rotor seimbang kembali menjadi tidak seimbang dalam hitungan minggu [S2].</p>

  <h4>Konsep kunci</h4>
  <p><em>Fouling</em> tidak merata, erosi bilah impeler, dan pelapisan pelindung aus.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Laju penurunan kestabilan dinilai dari selisih amplitudo vibrasi 1× rpm per bulan; kenaikan &gt; 25%/bulan menandakan adanya penumpukan atau erosi aktif.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa pola deposit atau erosi saat overhaul, (2) perbaiki penyaringan udara/cairan hulu, (3) gunakan pelapis tahan aus atau bilah ganti cepat, (4) jadwalkan pembersihan ringan sebelum kerak menumpuk.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Menyeimbangkan ulang rotor yang dipenuhi kerak sementara akan langsung menciptakan <em>unbalance</em> baru ketika kerak rontok.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pemasangan <em>pre-filter</em> pada kipas exhaust menurunkan kebutuhan penyeimbangan ulang dari 4×/tahun menjadi 1×/tahun (turun 75%). Latihan: dari 6×/tahun menjadi 2×/tahun, berapa persen penurunannya? Kunci jawaban: 66,7%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terkait dengan Bab 3/F (lingkungan kerja) dan Bab 15 (pompa).</p>

  </details>

  <details>
  <summary><h3>D. Aturan Pasak (Key) dan Kesimetrian Komponen Kopling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah <em>unbalance</em> buatan yang muncul karena ketidaksesuaian konvensi pasak setengah (<em>half-key</em>) saat perakitan [S2].</p>

  <h4>Konsep kunci</h4>
  <p>Konvensi <em>half-key</em>, <em>full-key</em>, dan komponen kopling berputar.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Sesuai [S2], keseimbangan poros dan hub kopling diselaraskan memakai standar <em>half-key</em> agar kedua elemen yang dirakit bersama tetap netral.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) tandai konvensi pasak (H = <em>half-key</em>) pada poros motor baru, (2) pastikan hub kopling juga seimbang dengan konvensi sama, (3) hindari baut pengikat berbeda panjang pada kopling, (4) periksa run-out poros.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pemasangan pasak penuh pada komponen yang diseimbangkan tanpa pasak akan menimbulkan gaya sentrifugal besar pada 3.000 rpm.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pasak baja 20 g pada jari-jari 25 mm menimbulkan kesalahan <em>U</em> = 500 g·mm bila tidak dipotong/disesuaikan mengikuti konvensi <em>half-key</em>. Latihan: pasak 16 g pada jari-jari 30 mm menghasilkan <em>U</em> berapa? Kunci jawaban: 480 g·mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi checklist perakitan presisi pada Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Penerimaan dan Verifikasi Laporan Balancing Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap rotor yang kembali dari bengkel luar disertai laporan <em>balancing</em> yang sah dan terukur [S2].</p>

  <h4>Konsep kunci</h4>
  <p>Sertifikat <em>balancing</em>, massa awal vs residual, sudut fase, dan kecepatan uji.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio pengurangan <em>unbalance</em> harus memenuhi <em>U</em><sub>residual</sub> &le; <em>U</em><sub>per</sub> pada kedua bidang koreksi (<em>left &amp; right plane</em>).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) cantumkan grade G target dalam pesanan kerja (PO), (2) periksa laporan sebelum serah terima barang, (3) pastikan tidak ada bekas las sembarangan yang merusak perlakuan panas, (4) simpan laporan di histori aset CMMS.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jika bengkel tidak mencantumkan <em>U</em><sub>per</sub> dan satuan g·mm, minta revisi laporan sebelum rotor dipasang.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: rotor menerima laporan <em>U</em><sub>awal</sub> = 12.000 g·mm menjadi <em>U</em><sub>residual</sub> = 1.800 g·mm terhadap <em>U</em><sub>per</sub> = 2.000 g·mm (lulus). Latihan: jika <em>U</em><sub>residual</sub> = 2.400 g·mm dan <em>U</em><sub>per</sub> = 2.000 g·mm, apakah lulus? Kunci jawaban: tidak lulus (kelebihan 400 g·mm).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghubungkan Bab 8 dengan pengendalian mutu pemasok pada Bab 12.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Instalasi Presisi (Precision Installation) untuk Menekan Kurva F</h2></summary>

<p><em>Konteks bab:</em> Bab ini menstandardisasi prosedur pemasangan bantalan, pengencangan baut bertorsi, dan verifikasi pascaperakitan guna menghapus kegagalan dini akibat kesalahan pemasangan.</p>

  <details>
  <summary><h3>A. Metode Pemasangan Bantalan yang Benar (Dingin, Panas, Hidrolik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kerusakan dini lintasan bantalan (<em>brinelling</em>) akibat gaya tekan yang melewati elemen gelinding atau pukulan palu langsung [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Pemanas induksi, <em>sleeve</em> dorong merata, dan batas suhu pemanasan maksimum.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Suhu pemanasan induksi bantalan untuk <em>shrink fit</em> maksimum umumnya 110 °C (untuk bantalan standar tanpa komponen sintetis khusus; jangan melebihi 120 °C agar struktur baja tidak berubah).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa kebersihan dan toleransi poros/rumah bantalan, (2) pilih pemanas induksi untuk pemasangan poros, (3) pastikan bantalan menumpu penuh pada bahu poros setelah dingin, (4) periksa kelonggaran radial internal.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Dilarang memanaskan bantalan bersegel karet atau berpelumas permanen dalam bak oli panas karena merusak segel dan gemuk.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pemanasan bantalan baja berlubang 80 mm naik Δ<em>T</em> = 80 °C memuai sekitar 12 × 10<sup>−6</sup> × 80 × 80 = 0,077 mm sehingga masuk mulus tanpa dipukul. Latihan: lubang 100 mm dipanaskan Δ<em>T</em> = 80 °C, berapa pemuaian diameternya? Kunci jawaban: 0,096 mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Secara langsung menekan porsi kurva F (kegagalan dini) pada Bab 1/B.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur Pengencangan Baut Bertorsi dan Pola Bintang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kebocoran flensa, kelonggaran struktural, dan deformasi rumah bantalan akibat torsi tidak merata [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Nilai torsi desain, urutan pola silang (<em>star pattern</em>), dan pengencangan bertahap.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Pengencangan dilakukan dalam 3 tahap: 30% torsi target, 70% torsi target, dan 100% torsi target dengan urutan bersilangan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) bersihkan ulir dan tentukan kondisi ulir (kering atau berpelumas sesuai tabel torsi), (2) gunakan kunci torsi terkalibrasi, (3) terapkan 3 tahap pola silang, (4) beri tanda garis cat (<em>witness mark</em>) pada baut kritis.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Memberi pelumas pada baut yang dihitung untuk kondisi kering dapat menaikkan tegangan tarik hingga jauh di atas batas luluh.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: baut dengan torsi target 120 N·m dikencangkan bertahap pada 36 N·m (30%), 84 N·m (70%), dan 120 N·m (100%). Latihan: jika torsi target 200 N·m, berapa nilai ketiga tahap pengencangannya? Kunci jawaban: 60 N·m, 140 N·m, dan 200 N·m.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diterapkan pada perakitan rumah pompa Bab 15 dan <em>take-up</em> konveyor Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan Run-Out Poros dan Kebulatan Dudukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring poros bengkok atau dudukan aus sebelum perakitan dimulai agar umur segel dan bantalan tidak terpotong [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Total Indicator Reading</em> (TIR), <em>shaft run-out</em>, dan <em>face run-out</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Batas praktis TIR permukaan poros di area segel mekanis umumnya &le; 0,05 mm (0,002 inci) untuk mencegah kebocoran dan getaran muka segel.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pasang dial indikator pada dudukan magnet kaku, (2) putar poros 360° perlahan secara manual, (3) catat selisih pembacaan tertinggi dan terendah (TIR), (4) perbaiki atau ganti poros bila melewati batas.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pengukuran harus dilakukan sebelum memasang kopling atau beban sabuk yang menarik poros ke satu sisi.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dial indikator bergerak dari −0,02 mm ke +0,02 mm sehingga TIR = 0,04 mm (lulus &le; 0,05 mm). Latihan: jika pembacaan dari −0,04 mm ke +0,05 mm, berapa nilai TIR dan statusnya? Kunci jawaban: 0,09 mm (tidak lulus).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi persiapan penyelarasan presisi Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Kebersihan Perakitan dan Pencegahan Benda Asing (FME)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah serpihan logam, kain majun, atau debu bengkel terperangkap di dalam mesin saat perakitan ulang [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Foreign Material Exclusion</em> (FME), penutup plastik sementara, dan pembilasan awal.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target FME: 0 temuan benda asing saat inspeksi penutupan; setiap lubang pipa dan rumah bantalan terbuka wajib ditutup dalam 100% waktu jeda kerja.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) siapkan nampan bersih untuk komponen kecil, (2) tutup ujung pipa terbuka dengan penutup plastik (bukan kain majun), (3) periksa kelengkapan baut/alat sebelum menutup casing, (4) lakukan <em>flushing</em> sistem pelumas baru.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pemasangan kain majun sebagai penyumbat sementara sangat berisiko terlupa di dalam saluran isap pompa.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: audit 15 pekerjaan <em>overhaul</em> mencatat 14 patuh penuh FME (93,3%) dan 1 ditemukan memakai kain majun sehingga segera diperbaiki. Latihan: bila 18 dari 20 pekerjaan patuh FME, berapa persen kepatuhannya? Kunci jawaban: 90%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terkait langsung dengan Bab 5 (kebersihan awal oli) dan Bab 12 (mutu bengkel).</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Komisioning Presisi Sebelum Serah Terima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan gerbang verifikasi formal pascaperakitan sebelum aset dikembalikan ke operasi penuh [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Precision commissioning checklist</em>, putaran tangan bebas, arah putar motor, dan suhu stabilisasi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Syarat lulus <em>run-in</em>: poros berputar bebas tanpa gesekan, arah putar benar, tidak ada kebocoran aktif, suhu stabil (&Delta;<em>T</em> &lt; 2 °C dalam 15 menit terakhir), serta vibrasi dalam zona normal.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) putar poros dengan tangan sebelum listrik tersambung, (2) lakukan <em>bump test</em> arah putar motor tanpa kopling, (3) pasang kopling dan jalankan tanpa beban bertahap, (4) catat suhu dan vibrasi dasar (<em>baseline</em>).</p>

  <h4>Batas dan prasyarat</h4>
  <p>Data <em>baseline</em> wajib disimpan ke CMMS agar tim prediktif memiliki titik acuan akurat.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: motor pompa diuji 2 jam dengan suhu rumah bantalan 52 °C &rarr; 55 °C &rarr; 56 °C &rarr; 56 °C (kenaikan akhir 0 °C &lt; 2 °C &rarr; stabil). Latihan: jika suhu naik dari 50 °C ke 58 °C ke 63 °C dalam 15 menit terakhir, apakah sudah stabil? Kunci jawaban: belum stabil (kenaikan 5 °C &gt; 2 °C).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menutup blok instalasi presisi sebelum masuk ke Bab 10 (komponen inheren).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemilihan Komponen Berkeandalan Inheren</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan bagaimana memilih komponen dengan keandalan bawaan lebih tinggi (bantalan, kopling, sabuk, segel) agar frekuensi kegagalan turun langsung dari desain perangkat keras.</p>

  <details>
  <summary><h3>A. Prinsip Keandalan Inheren dan Derating Komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep keandalan bawaan (<em>inherent reliability</em>) dan penerapan margin <em>derating</em> saat mengganti komponen kritis [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Inherent reliability</em>, faktor <em>derating</em>, kapasitas beban dinamis, dan batas keamanan termal.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio pemanfaatan beban <em>U</em><sub>beban</sub> = beban aktual / kapasitas rating × 100%; target <em>derating</em> untuk aset kritis umumnya &le; 75%–80%.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) identifikasi komponen yang rusak berulang walau pemasangan presisi, (2) bandingkan beban kerja aktual terhadap kapasitas desain, (3) pilih spesifikasi tingkat di atasnya bila ruang memungkinkan, (4) catat perubahan pada BOM aset.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Penggantian ke komponen berkapasitas lebih besar tidak boleh melanggar batas dimensi poros atau sistem proteksi motor.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: motor bekerja pada arus 95 A dengan rating 100 A (<em>U</em><sub>beban</sub> = 95%); pemakaian motor berating 125 A menurunkan pemanfaatan menjadi 95/125 × 100% = 76%. Latihan: beban 60 kW pada motor 75 kW; berapa persen <em>U</em><sub>beban</sub>? Kunci jawaban: 80%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghubungkan Bab 3 (batas beban) ke Bab 11 (modifikasi ringan).</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan Bantalan dan Rumah Bantalan untuk Umur Pakai Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan seri bantalan, jenis sangkar, dan proteksi segel terhadap kondisi beban dan kontaminasi aktual [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Bantalan bersegel vs terbuka, seri kapasitas tinggi, dan <em>clearance</em> radial C3 untuk suhu tinggi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Kenaikan kapasitas dinamis <em>C</em> sebesar 15% pada bantalan bola meningkatkan umur fatik <em>L</em><sub>10</sub> sebesar (1,15)<sup>3</sup> = 1,52 kali (naik 52%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) cek apakah kerusakan dominan berupa kontaminasi, beban radial, atau panas, (2) pilih segel kontak/non-kontak yang sesuai, (3) pertimbangkan <em>clearance</em> C3 untuk poros panas, (4) verifikasi nomor suku cadang di katalog resmi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Penggunaan bantalan C3 pada mesin dingin tanpa interferensi poros besar dapat menimbulkan getaran awal berlebih.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: peningkatan seri bantalan bola menaikkan <em>C</em> dari 40 kN ke 46 kN (15%); faktor umur naik (46/40)<sup>3</sup> = 1,52×. Latihan: jika <em>C</em> naik dari 50 kN ke 60 kN (1,2×), berapa kali lipat kenaikan umur bantalan bola? Kunci jawaban: (1,2)<sup>3</sup> = 1,73×.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diterapkan pada pompa sentrifugal Bab 15 dan <em>pulley</em> konveyor Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Kopling Fleksibel Non-Pelumas yang Tahan Lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi perawatan berulang dan risiko kegagalan akibat pelumasan kopling kering dengan beralih ke kopling elemen elastomer atau cakram logam [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kopling roda gigi berpelumas vs kopling cakram baja (<em>disc coupling</em>) dan elastomer.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Kapasitas torsi kopling <em>T</em><sub>desain</sub> = <em>T</em><sub>nominal</sub> × faktor layanan (<em>service factor</em> umumnya 1,5–2,0 untuk pompa/konveyor berbeban kejut).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) audit riwayat kegagalan kopling berpelumas yang sering kering, (2) hitung torsi nominal dari daya dan rpm, (3) kalikan faktor layanan sesuai jenis beban, (4) pilih kopling tanpa pelumasan yang mudah diinspeksi visual.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Kopling fleksibel tidak boleh dijadikan alasan untuk mengabaikan penyelarasan presisi Bab 7.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: motor 45 kW pada 1.500 rpm menghasilkan <em>T</em><sub>nom</sub> = 9.550 × 45 / 1.500 = 286,5 N·m; dengan faktor layanan 1,5 dibutuhkan kopling minimal 430 N·m. Latihan: hitung <em>T</em><sub>nom</sub> untuk motor 30 kW pada 1.500 rpm. Kunci jawaban: 191 N·m.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi perbaikan <em>alignment</em> Bab 7 dan <em>overhaul</em> Bab 15.</p>

  </details>

  <details>
  <summary><h3>D. Standarisasi Segel Mekanis dan Sistem Bilas (Seal Flush)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih konfigurasi segel mekanis yang tahan terhadap fluida abrasif, suhu tinggi, atau risiko jalan kering (<em>dry running</em>) [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Segel tunggal vs ganda, <em>cartridge seal</em>, dan rencana pembilasan (<em>flush plan</em>).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Cartridge seal</em> terpasang prasetel di pabrik sehingga menurunkan risiko kesalahan penyetelan jarak tekan pegas di lapangan hingga mendekati nol.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) evaluasi sifat fluida (partikel padat, korosif, mudah menguap), (2) pilih material muka segel (mis. SiC vs SiC untuk fluida abrasif), (3) gunakan model <em>cartridge</em> bila memungkinkan, (4) pastikan suplai bilas bersih tersedia.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Penerapan segel ganda bertekanan memerlukan sistem fluida penghalang (<em>barrier fluid</em>) yang dipantau Operator.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penggantian segel <em>component</em> menjadi <em>cartridge seal</em> pada pompa lumpur memangkas waktu pasang dari 4 jam menjadi 1 jam (hemat 75%) dan menggandakan MTBF. Latihan: dari 6 jam turun menjadi 1,5 jam, berapa persen penghematan waktu pasang? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi inti studi kasus pompa pada Bab 15.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Biaya Siklus Hidup (LCC) untuk Komponen Premium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kelayakan komponen berkeandalan lebih tinggi dengan membandingkan total biaya kepemilikan, bukan harga beli termurah [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Life Cycle Cost</em> (LCC), harga beli awal, biaya pemasangan, dan biaya downtime.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>LCC</em> = <em>C</em><sub>beli</sub> + <em>N</em><sub>ganti</sub> × (<em>C</em><sub>beli</sub> + <em>C</em><sub>tenaga</sub> + <em>C</em><sub>downtime</sub>) selama horizon evaluasi (mis. 5 tahun).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hitung total kejadian ganti komponen standar selama 5 tahun, (2) jumlahkan biaya beli, tenaga, dan downtime, (3) bandingkan dengan komponen premium berumur lebih panjang, (4) sampaikan hasil ke tim pengadaan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Harga beli komponen premium hanya menjadi pertimbangan sekunder bila biaya downtime produksi jauh lebih besar.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: komponen standar Rp 2 juta gagal 5×/5 tahun (downtime Rp 8 juta/kali &rarr; LCC = 2 + 5×10 = Rp 52 juta). Komponen premium Rp 6 juta gagal 1×/5 tahun (&rarr; LCC = 6 + 1×14 = Rp 20 juta; hemat Rp 32 juta). Latihan: bila komponen standar Rp 3 juta diganti 4× dengan biaya pasang Rp 1 juta (tanpa downtime), berapa total 5 tahun termasuk beli awal? Kunci jawaban: 3 + 4×(3+1) = Rp 19 juta.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menyiapkan argumen pengadaan pada Bab 12 dan Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Modifikasi Ringan dan Eliminasi Mode Kegagalan di Sumber</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas perbaikan desain tingkat lapangan (redesign ringan / kaizen keandalan) yang menghilangkan sumber masalah kronis tanpa merancang ulang sistem pabrik secara menyeluruh.</p>

  <details>
  <summary><h3>A. Pengenalan Redesign Ringan Berbasis Risiko (Design-Out Maintenance)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konsep <em>design-out maintenance</em> (DOM) untuk menghapus kebutuhan perawatan pada titik yang terbukti rawan gagal [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Design-out maintenance</em>, eliminasi bagian rentan aus, dan penyederhanaan mekanis.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Penghematan jam kerja tahunan = (<em>N</em><sub>PM sebelum</sub> − <em>N</em><sub>PM sesudah</sub>) × durasi per tugas.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pilih tugas PM/korektif yang paling sering dan memakan waktu, (2) evaluasi apakah fungsi tersebut dapat dicapai tanpa elemen rawan aus, (3) buat sketsa modifikasi dan tinjau risikonya, (4) uji coba pada satu unit.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Modifikasi yang mengubah fungsi keselamatan, tekanan desain, atau beban struktural wajib melewati proses <em>Management of Change</em> (MOC).</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: mengganti rantai penggerak terbuka yang butuh lumas mingguan menjadi penggerak langsung berpelindung menurunkan jam kerja dari 52 jam/tahun menjadi 4 jam/tahun (hemat 48 jam/tahun). Latihan: dari 24 tugas × 2 jam menjadi 4 tugas × 2 jam, berapa jam dihemat per tahun? Kunci jawaban: 40 jam/tahun.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terhubung dengan Bab 17 (tata kelola perubahan/MOC).</p>

  </details>

  <details>
  <summary><h3>B. Perbaikan Akses Inspeksi dan Pemeliharaan (Maintainability)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambah <em>sight glass</em>, jendela inspeksi, dan titik sampling permanen agar inspeksi dapat dilakukan aman tanpa menghentikan mesin [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Maintainability</em>, inspeksi tanpa bongkar, dan <em>mean time to repair</em> (MTTR).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Efisiensi inspeksi meningkat apabila waktu akses turun; rasio waktu akses = <em>t</em><sub>sesudah</sub> / <em>t</em><sub>sebelum</sub>.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) catat hambatan akses pada inspeksi rutin (pelindung berat, posisi sempit), (2) pasang jendela jala/akrilik atau port ukur eksternal, (3) pastikan keamanan kontak putaran tetap terjaga, (4) perbarui instruksi inspeksi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan melemahkan kekuatan pelindung putaran mesin saat menambahkan jendela pandang.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pemasangan jendela inspeksi sabuk memangkas waktu pemeriksaan dari 30 menit menjadi 5 menit (hemat 83,3%). Latihan: dari 20 menit turun ke 4 menit, berapa persen penghematan waktu? Kunci jawaban: 80%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mendukung kelancaran inspeksi operator Bab 4/E dan Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Redesign Pelindung Debu, Pengikis Sabuk, dan Saluran Alir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus penumpukan material curah di sekitar bantalan dan rol konveyor dengan perbaikan pelindung fisik dan pengikis (<em>scraper</em>) [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Tumpahan material, pengikis sabuk ganda, <em>skirting</em> corong, dan umur rol.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target pengurangan tumpahan material pada zona muat minimal 80% diukur dari berat atau jam pembersihan manual per minggu.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) petakan titik jatuh/tumpahan material di sekitar rangka, (2) perbaiki penyelarasan <em>chute</em> agar material jatuh tepat di tengah sabuk, (3) pasang <em>primary</em> dan <em>secondary scraper</em> berpegas, (4) pantau kebersihan rol selama 30 hari.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pengikis terlalu keras tanpa kompensasi keausan dapat merobek lapisan karet sabuk.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: perbaikan <em>skirting</em> dan <em>chute</em> menurunkan jam bersih manual dari 15 jam/minggu menjadi 3 jam/minggu (turun 80%). Latihan: dari 20 jam/minggu menjadi 5 jam/minggu, berapa persen penurunannya? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diterapkan langsung pada studi kasus <em>belt conveyor</em> Bab 16.</p>

  </details>

  <details>
  <summary><h3>D. Menghapus Resonansi Struktural dan Getaran Rangka Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser frekuensi alami rangka penyangga ringan atau pipa kecil agar tidak beresonansi dengan kecepatan putar mesin [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Resonansi mekanis, kekakuan <em>stiffness</em> (<em>k</em>), dan frekuensi alami <em>f</em><sub>n</sub>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>f</em><sub>n</sub> ∝ √(<em>k</em> / <em>m</em>); penambahan pelat pengaku (<em>gusset</em>) menaikkan kekakuan <em>k</em> dan menggeser frekuensi alami menjauhi frekuensi eksitasi 1× rpm.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) identifikasi pipa/rangka yang bergetar hebat hanya pada kecepatan tertentu, (2) lakukan uji ketuk sederhana untuk memastikan resonansi, (3) tambah pengaku baja atau klem peredam, (4) verifikasi penurunan amplitudo getaran.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Untuk peralatan tekanan tinggi atau struktur penahan beban berat, wajib melibatkan insinyur struktur/pipa.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penambahan <em>gusset</em> menaikkan kekakuan <em>k</em> sebesar 44% sehingga frekuensi alami naik √1,44 = 1,20 kali (+20%), menjauh dari frekuensi putar 25 Hz. Latihan: bila <em>k</em> naik 1,69 kali pada massa tetap, berapa persen kenaikan <em>f</em><sub>n</sub>? Kunci jawaban: 30% (√1,69 = 1,30).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi stabilitas pelat dasar Bab 7/E.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi As-Built dan Validasi Pasca-Modifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap modifikasi ringan terdokumentasi di gambar kerja, daftar suku cadang, dan SOP agar tidak dikembalikan ke desain lama saat perbaikan [S1].</p>

  <h4>Konsep kunci</h4>
  <p>Gambar <em>as-built</em>, pembaruan BOM, dan pengendalian konfigurasi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Tingkat akurasi dokumentasi = jumlah modifikasi tercatat di BOM/gambar / total modifikasi terpasang × 100% (target 100%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) foto sebelum dan sesudah modifikasi, (2) perbarui nomor suku cadang dan gambar di CMMS, (3) informasikan tim gudang untuk menyesuaikan stok, (4) evaluasi ulang setelah 90 hari operasi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Modifikasi tanpa pembaruan BOM sangat sering gagal saat penggantian komponen berikutnya karena gudang memesan suku cadang versi lama.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 10 modifikasi lapangan tahun ini, 9 telah diperbarui pada BOM dan gambar (90%); 1 segera disusulkan agar mencapai 100%. Latihan: jika 12 dari 15 modifikasi tercatat lengkap, berapa persen akurasinya? Kunci jawaban: 80%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi syarat mutlak penutupan siklus <em>feedback loop</em> Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengendalian Mutu Suku Cadang dan Pemasok</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan cara mencegah masuknya cacat inheren melalui spesifikasi pengadaan yang tegas, inspeksi penerimaan barang, dan standar perbaikan bengkel luar.</p>

  <details>
  <summary><h3>A. Menyusun Spesifikasi Pembelian Berbasis Keandalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kriteria kinerja keandalan (grade keseimbangan, kode kebersihan, sertifikat material) ke dalam pesanan pembelian (PO) [S2], [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Spesifikasi teknis PO, larangan substitusi sepihak, dan keaslian merek.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio PO lengkap keandalan = PO mencantumkan standar teknis / total PO komponen kritis × 100% (target &ge; 95%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) daftar komponen kritis dan parameter mutunya, (2) cantumkan klausul dilarang substitusi merek tanpa izin rekayasa, (3) lampirkan syarat laporan uji (mis. G2,5/G6,3), (4) simpan templat PO di sistem pengadaan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Persyaratan terlalu rumit pada barang habis pakai murah dapat memperlambat proses pembelian tanpa nilai tambah.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 40 PO komponen kritis kuartal ini, 38 memuat spesifikasi keandalan penuh sehingga rasio = 38/40 × 100% = 95%. Latihan: jika 27 dari 30 PO lengkap, berapa persen rasionya? Kunci jawaban: 90%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terhubung langsung dengan Bab 8/E (sertifikat balancing) dan Bab 13 (pengadaan).</p>

  </details>

  <details>
  <summary><h3>B. Inspeksi Penerimaan Barang Kritis (Receiving Inspection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring cacat pabrik, salah spesifikasi, atau kerusakan pengiriman sebelum suku cadang masuk rak gudang [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Inspeksi dimensi, kemasan kedap air, kode seri bantalan, dan uji tahanan isolasi motor baru.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target cacat lolos ke lapangan = 0%; pemeriksaan sampel dilakukan untuk 100% unit kritis (motor, pompa, bantalan besar).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa kondisi fisik kemasan dan label spesifikasi, (2) cek bebas korosi dan putaran mulus bantalan, (3) ukur tahanan isolasi motor dengan megger sesuai standar, (4) beri tanda lulus sebelum disimpan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan mengeluarkan bantalan dari kemasan plastik aslinya sampai tepat saat pemasangan di bengkel.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: inspeksi penerimaan menemukan 1 motor cadangan memiliki tahanan isolasi rendah akibat lembap pengiriman; pengeringan dini mencegah kegagalan saat start. Latihan: jika 2 dari 50 bantalan ditolak saat penerimaan karena segel rusak, berapa persen tingkat penolakan awal? Kunci jawaban: 4%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi pencegahan kurva F pada Bab 9.</p>

  </details>

  <details>
  <summary><h3>C. Penyimpanan Suku Cadang Presisi di Gudang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kerusakan dini saat penyimpanan (<em>false brinelling</em>, karat, penuaan karet segel) sebelum suku cadang dipasang [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Rak bebas getaran, putaran berkala poros motor cadangan, kelembapan ruang, dan umur simpan karet.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Standar gudang umum: kelembapan relatif &lt; 60%, poros motor/pompa cadangan diputar seperempat putaran (90° atau 1,25 putaran agar tidak berhenti di titik yang sama) setiap 1–3 bulan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pisahkan rak komponen presisi dari jalur forklift bergetar, (2) simpan bantalan datar (horizontal), bukan berdiri, (3) jadwalkan pemutaran poros rutin, (4) beri tanggal kedaluwarsa untuk O-ring dan segel karet.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Bantalan besar yang disimpan berdiri dalam waktu lama dapat mengalami deformasi ringan akibat berat sendiri.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: gudang memiliki 24 motor cadangan; pemutaran poros dilakukan 100% setiap 30 hari untuk mencegah lekukan kontak pada lintasan bantalan. Latihan: jika 18 dari 24 motor sudah diputar bulan ini, berapa persen kepatuhan pemeliharaan gudang? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjaga keandalan bawaan komponen dari Bab 10.</p>

  </details>

  <details>
  <summary><h3>D. Standar Audit dan Kartu Skor Bengkel Perbaikan Luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kinerja bengkel perbaikan motor, pompa, atau <em>gearbox</em> eksternal berdasarkan data hasil operasi, bukan sekadar harga jasa [S2].</p>

  <h4>Konsep kunci</h4>
  <p>Laporan <em>as-found/as-left</em>, garansi keandalan, dan <em>mean time between repairs</em>.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Skor bengkel sederhana dapat dihitung dari ketepatan waktu (30%), kelengkapan laporan uji/balancing (30%), dan tidak ada kegagalan berulang &lt; 6 bulan (40%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) wajibkan laporan foto pembongkaran dan ukuran toleransi awal-akhir, (2) catat setiap pekerjaan yang gagal kembali sebelum 6 bulan, (3) hitung skor kuartalan, (4) beri umpan balik atau alihkan volume ke bengkel yang patuh.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Biaya perbaikan termurah sering menjadi paling mahal jika tidak dilengkapi penyelarasan presisi atau <em>balancing</em> yang benar.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: Bengkel A mendapat ketepatan 90 (×0,3 = 27), laporan 100 (×0,3 = 30), dan tanpa gagal berulang 100 (×0,4 = 40) sehingga total skor = 97. Latihan: jika ketepatan 80, laporan 70, dan bebas gagal 100 dengan bobot sama, hitung skor total. Kunci jawaban: 24 + 21 + 40 = 85.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengikat hasil Bab 8/E dan Bab 9 ke pengadaan.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan Suku Cadang Palsu dan Substitusi Berisiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi aset kritis dari risiko bantalan atau segel tiruan melalui jalur distribusi resmi dan verifikasi kemasan [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Distributor resmi, kode autentikasi pabrikan, dan pelacakan nomor lot.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Untuk aset kritis berisiko tinggi, 100% komponen penggerak utama (bantalan, segel mekanis, elemen filter presisi) wajib dibeli melalui saluran resmi yang terverifikasi.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) perbarui daftar distributor resmi setiap tahun, (2) verifikasi kode keaslian melalui aplikasi/situs pabrikan, (3) tolak penawaran dengan harga jauh tidak wajar tanpa penjelasan resmi, (4) arsipkan bukti asal barang.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pemeriksaan visual saja sering tidak cukup membedakan komponen tiruan berkualitas cetak tinggi dari barang asli.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pemeriksaan kode autentikasi menemukan 1 lot bantalan berharga 40% di bawah pasar tidak terdaftar pada sistem pabrikan sehingga segera dikarantina. Latihan: bila 19 dari 20 PO komponen kritis berasal dari distributor resmi, berapa persen kepatuhannya? Kunci jawaban: 95%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menutup blok manajemen mutu suku cadang sebelum Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Umpan Balik ke Rekayasa Desain dan Pengadaan (Feedback Loop)</h2></summary>

<p><em>Konteks bab:</em> Bab ini menjelaskan cara mengalirkan pelajaran kegagalan kronis kembali ke standar desain proyek baru agar pabrik tidak membeli kembali masalah lama di masa depan.</p>

  <details>
  <summary><h3>A. Arsitektur Feedback Loop dari Lapangan ke Tim Proyek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun jalur informasi resmi agar temuan lapangan memengaruhi spesifikasi peralatan pada proyek ekspansi atau penggantian [S1], [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Lessons learned register</em>, standar rekayasa internal, dan tinjauan desain awal.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Indeks adopsi pelajaran <em>A</em><sub>LL</sub> = temuan terverifikasi yang masuk standar desain / total temuan berulang mayor × 100% (target &ge; 80%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) dokumentasikan ringkasan akar masalah dan solusi yang terbukti efektif, (2) presentasikan dalam tinjauan berkala bersama tim proyek, (3) revisi standar spesifikasi pembelian peralatan baru, (4) audit penerapan pada tahap <em>design review</em>.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Tanpa keterlibatan tim keandalan pada tahap awal proyek (FEL/FEED), biaya perubahan desain di tahap konstruksi menjadi berlipat ganda.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 10 temuan kegagalan kronis pompa tahun lalu, 8 telah dimasukkan ke spesifikasi pengadaan proyek baru sehingga <em>A</em><sub>LL</sub> = 8/10 × 100% = 80%. Latihan: jika 9 dari 12 temuan berhasil masuk standar desain, hitung <em>A</em><sub>LL</sub>. Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi jembatan utama antara pengalaman operasional dan rekayasa desain.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun Daftar Periksa Design for Reliability (DfR) Sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat daftar periksa ringkas untuk meninjau kemudahan perawatan, akses inspeksi, dan ketahanan kontaminasi pada aset baru [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Design for Reliability</em>, <em>maintainability</em>, dan port sensor siap pakai.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Checklist minimal mencakup 5 aspek: (1) akses angkat/bongkar, (2) titik sampling oli &amp; <em>desiccant breather</em>, (3) <em>jackbolt</em> penyelarasan, (4) pelat dasar kaku, (5) pelindung debu/air.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) terapkan daftar periksa saat evaluasi proposal vendor, (2) beri skor kepatuhan 0–100%, (3) minta klarifikasi atau penyesuaian bila ada item kritis gagal, (4) verifikasi kembali saat <em>Factory Acceptance Test</em> (FAT).</p>

  <h4>Batas dan prasyarat</h4>
  <p>Fokuskan daftar periksa pada elemen yang terbukti paling sering memicu kegagalan di pabrik sendiri.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: proposal unit hidrolik baru memenuhi 4 dari 5 aspek (belum memiliki port sampling <em>live zone</em>); skor awal 80% dan diminta perbaikan sebelum tanda tangan PO. Latihan: jika memenuhi 5 dari 5 aspek setelah revisi, berapa skor kepatuhannya? Kunci jawaban: 100%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Diterapkan pada pengadaan pompa Bab 15 dan konveyor Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Umpan Balik ke Prosedur Operasi dan Pelatihan Operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan temuan keandalan ke dalam SOP operasi normal, <em>start-up</em>, dan <em>shutdown</em> untuk mencegah stres berulang [S4].</p>

  <h4>Konsep kunci</h4>
  <p>SOP terbarukan, batas operasi aman, dan pelatihan singkat berbasis kasus nyata.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Setiap perubahan prosedur dianggap tuntas hanya setelah 100% operator regu terkait selesai mengikuti sosialisasi singkat dan uji pemahaman.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) terjemahkan temuan teknis menjadi bahasa praktis operator, (2) perbarui langkah kerja di panel/ruang kontrol, (3) lakukan <em>briefing</em> langsung di lapangan selama 10–15 menit, (4) catat tanda bukti hadir.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Hindari bahasa terlalu akademis atau dokumen panjang yang sulit dirujuk operator di tengah shift.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pabrik memiliki 24 operator dalam 4 regu; 21 orang telah menerima pelatihan batas NPSHa pompa sehingga cakupan = 21/24 × 100% = 87,5%. Latihan: jika 18 dari 20 operator telah dilatih, berapa persen cakupannya? Kunci jawaban: 90%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Melengkapi pengendalian jendela operasi Bab 3/E.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Perulangan Masalah Saat Ekspansi Kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penggandaan kapasitas mesin tidak ikut menggandakan kegagalan desain lama yang belum diperbaiki [S1].</p>

  <h4>Konsep kunci</h4>
  <p>Audit sejarah aset serupa (<em>sister asset</em>), daftar eliminasi cacat, dan validasi vendor.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Sebelum memesan unit kembar, lakukan perbandingan MTBF aset lama terhadap target; bila MTBF aktual &lt; 70% target, wajib ada paket modifikasi desain.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) tarik laporan histori kegagalan 3 tahun aset sejenis, (2) tandai 3 mode kegagalan teratas, (3) diskusikan opsi peningkatan bersama vendor baru, (4) kunci perubahan ke dalam kontrak pembelian.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Kebiasaan membeli ulang spesifikasi lama demi kecepatan pengadaan adalah penyebab utama berlanjutnya kegagalan kronis.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pompa lama memiliki MTBF 2.800 jam dibanding target 5.000 jam (2.800/5.000 × 100% = 56% &lt; 70%), sehingga pemesanan unit baru wajib disertai <em>cartridge seal</em> dan pelat dasar kaku. Latihan: bila MTBF 4.000 jam dan target 5.000 jam, berapa persen pencapaiannya? Kunci jawaban: 80%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Terkait dengan analisis ekonomi Bab 1/D.</p>

  </details>

  <details>
  <summary><h3>E. Mengelola Basis Pengetahuan Keandalan yang Mudah Dicari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan hasil modifikasi, standar presisi, dan studi kasus internal dalam katalog ringkas satu halaman per kasus [S1].</p>

  <h4>Konsep kunci</h4>
  <p><em>One-page reliability case</em>, kata kunci standar ISO 14224, dan akses terbuka lintas tim.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Format satu halaman mencakup: identitas aset, masalah kronis, akar penyebab, tindakan eliminasi, hasil MTBF sebelum-sesudah, serta penghematan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) tetapkan templat baku satu halaman, (2) indeks berdasarkan jenis peralatan dan kode mekanisme [S1], (3) bagikan 1 kasus unggulan tiap rapat bulanan, (4) dorong tim lain mereplikasi solusi serupa.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Hindari menumpuk berkas laporan panjang tanpa ringkasan yang dapat dipindai cepat dalam 2 menit.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: katalog internal berisi 12 kasus sukses tahun ini yang telah direplikasi pada 18 aset sejenis (rata-rata 1,5 replikasi/kasus). Latihan: jika 8 kasus direplikasi masing-masing 2 kali, berapa total aset yang terbantu? Kunci jawaban: 16 aset.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menyiapkan data pendukung untuk KPI Bab 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pengukuran Kinerja dan KPI Perawatan Proaktif</h2></summary>

<p><em>Konteks bab:</em> Bab ini merancang indikator kinerja terdepan (leading indicators) dan tertinggal (lagging indicators) untuk mengukur kesehatan program proaktif secara objektif.</p>

  <details>
  <summary><h3>A. Membedakan Leading Indicators dan Lagging Indicators</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan indikator aktivitas pencegahan (<em>leading</em>) dengan indikator hasil keandalan (<em>lagging</em>) agar koreksi dapat dilakukan lebih awal [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Leading indicators</em> (kepatuhan presisi, kebersihan oli) vs <em>lagging indicators</em> (MTBF, biaya perbaikan).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Keseimbangan papan skor yang sehat memuat minimal 60% indikator <em>leading</em> agar manajemen tidak hanya bereaksi setelah kerusakan terjadi.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pilih 3–4 metrik <em>leading</em> yang mudah dihitung bulanan, (2) pilih 2–3 metrik <em>lagging</em> yang mencerminkan hasil bisnis, (3) tetapkan ambang hijau/kuning/merah, (4) tampilkan tren 6–12 bulan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Terlalu banyak KPI membuat tim kehilangan fokus; batasi dasbor utama pada 6–8 metrik inti.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 8 metrik dasbor proaktif, 5 merupakan <em>leading</em> (62,5%) dan 3 merupakan <em>lagging</em> (37,5%). Latihan: jika 4 dari 6 metrik adalah <em>leading</em>, berapa persen porsinya? Kunci jawaban: 66,7%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi ukuran keberhasilan bagi seluruh bab teknis sebelumnya.</p>

  </details>

  <details>
  <summary><h3>B. Metrik Kepatuhan Standar Presisi (Alignment, Balancing, Torsi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa konsisten pekerjaan lapangan memenuhi toleransi presisi sebelum aset dioperasikan kembali [S2], [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Precision compliance rate</em>, laporan laser terdokumentasi, dan tanda torsi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Kepatuhan Presisi</em> (%) = pekerjaan yang melampirkan bukti toleransi lulus / total pekerjaan perbaikan rotasi × 100% (target &ge; 95%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) wajibkan unggah foto laporan <em>alignment</em>/<em>balancing</em> ke CMMS saat menutup WO, (2) audit acak mingguan minimal 10% WO, (3) bahas penyebab ketidakpatuhan (alat kurang, waktu sempit), (4) bantu teknisi mengatasi hambatan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Ukur kepatuhan demi pembelajaran dan dukungan alat kerja, bukan sebagai dasar hukuman sepihak.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 20 perbaikan motor-pompa bulan ini, 18 dilengkapi laporan <em>alignment</em> lulus (&le; 0,05 mm) sehingga kepatuhan = 18/20 × 100% = 90%. Latihan: jika 19 dari 20 lulus, berapa persen kepatuhannya? Kunci jawaban: 95%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengawal penerapan Bab 7, Bab 8, dan Bab 9.</p>

  </details>

  <details>
  <summary><h3>C. Indeks Kepatuhan Kebersihan Pelumas Terhadap Target ISO 4406</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantau persentase aset kritis yang sampel oli terbarunya memenuhi kode target kebersihan [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Oil cleanliness compliance</em>, tren partikel &gt; 4 μm, dan laju kenaikan air.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Kepatuhan Kebersihan</em> (%) = sampel memenuhi target ISO 4406 / total sampel diuji × 100% (target &ge; 85%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) kelompokkan hasil uji laboratorium tiap bulan, (2) bandingkan ketiga kanal kode terhadap target aset, (3) tandai unit yang melebihi batas untuk tindakan filtrasi <em>kidney-loop</em>, (4) pantau tren kuartalan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Satu hasil kotor akibat kesalahan prosedur sampling wajib diambil ulang sebelum menaikkan alarm.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 40 sampel oli hidrolik, 34 memenuhi target ISO 4406 sehingga kepatuhan = 34/40 × 100% = 85%. Latihan: jika 28 dari 40 sampel memenuhi target, berapa persen kepatuhannya? Kunci jawaban: 70%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Memantau efektivitas program Bab 5 dan Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Melacak Penurunan Bad Actors dan Rasio Pekerjaan Proaktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur keberhasilan program dari menyusutnya jumlah kegagalan berulang dan naiknya rasio pekerjaan terencana [S1], [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Bad actor closure rate</em>, persentase jam kerja proaktif, dan rasio reaktif.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Rasio Kerja Reaktif</em> = jam kerja darurat tidak terencana / total jam kerja pemeliharaan × 100% (target &lt; 15% pada pabrik matang).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hitung total jam kerja korektif darurat setiap bulan, (2) bandingkan dengan total jam kerja pemeliharaan, (3) hitung jumlah <em>bad actor</em> yang berhasil keluar dari daftar (MTBF &ge; 2× lipat), (4) laporkan ke manajemen.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pastikan pencatatan kode prioritas WO jujur agar pekerjaan darurat tidak disamarkan sebagai pekerjaan terencana.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 1.000 jam kerja bulan ini, 120 jam bersifat darurat sehingga rasio reaktif = 120/1.000 × 100% = 12%. Latihan: jika 250 dari 1.000 jam bersifat darurat, berapa persen rasio reaktifnya? Kunci jawaban: 25%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengukur dampak gabungan Bab 2 dan Bab 13.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung Pengembalian Nilai Ekonomi Program Proaktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan peningkatan MTBF dan penurunan downtime menjadi penghematan rupiah yang transparan bagi manajemen [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Biaya terhindar (<em>cost avoidance</em>), pengurangan pemakaian suku cadang, dan ROI program.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>ROI</em> (%) = ((Penghematan tahunan bersih − Biaya program) / Biaya program) × 100%.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) bandingkan pengeluaran suku cadang dan jam lembur tahun berjalan vs tahun dasar, (2) hitung penghematan jam produksi dari berkurangnya downtime, (3) kurangi biaya alat/pelatihan/modifikasi, (4) validasi angka bersama tim keuangan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Gunakan asumsi konservatif agar angka manfaat tidak diperdebatkan dalam rapat anggaran.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: program menghabiskan Rp 200 juta dan menghemat Rp 500 juta/tahun sehingga <em>ROI</em> = ((500−200)/200) × 100% = 150%. Latihan: biaya Rp 150 juta, penghematan Rp 300 juta; hitung <em>ROI</em>. Kunci jawaban: 100%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mendukung pendanaan peta jalan pada Bab 18.</p>

  </details>

  <details>
  <summary><h3>F. Ritme Tinjauan Kinerja dan Pencegahan Kejenuhan Metrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jadwal rapat evaluasi yang ringkas serta berorientasi tindakan nyata guna menjaga momentum tim [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Tinjauan mingguan lapangan, tinjauan bulanan keandalan, dan audit kuartalan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio tindak lanjut tepat waktu = tindakan selesai sesuai tenggat / total tindakan yang dijadwalkan × 100% (target &ge; 85%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) batasi rapat mingguan 30 menit khusus hambatan tindakan berjalan, (2) gunakan tinjauan bulanan 60 menit untuk evaluasi KPI dan <em>bad actors</em>, (3) hapus metrik yang tidak pernah memicu keputusan, (4) rayakan pencapaian penurunan kegagalan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan mengadakan rapat KPI panjang hanya untuk membacakan angka tanpa menetapkan pemilik tindakan berikutnya.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 14 tindakan yang jatuh tempo bulan ini, 12 tuntas tepat waktu sehingga rasio = 12/14 × 100% = 85,7%. Latihan: jika 15 dari 20 tindakan selesai tepat waktu, berapa persen rasionya? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghubungkan pemantauan ke budaya perubahan Bab 17.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus 1: Eliminasi Kegagalan Kronis Pompa Sentrifugal</h2></summary>

<p><em>Konteks bab:</em> Bab ini mendemonstrasikan penerapan menyeluruh prinsip perawatan proaktif pada pompa proses yang mengalami kegagalan segel mekanis dan bantalan secara berulang.</p>

  <details>
  <summary><h3>A. Profil Masalah Kronis dan Perhitungan Kerugian Awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun garis dasar kuantitatif dari satu unit pompa proses 75 kW yang mengalami 5 kegagalan segel dan 3 kegagalan bantalan dalam 12 bulan [S1].</p>

  <h4>Konsep kunci</h4>
  <p>Analisis histori WO, MTBF awal, dan <em>Cost of Poor Reliability</em> pompa.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Total 8 kegagalan pada 8.000 jam operasi menghasilkan <em>MTBF</em> = 8.000 / 8 = 1.000 jam; dengan biaya rata-rata Rp 35 juta/kejadian, kerugian tahunan mencapai Rp 280 juta.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) pisahkan catatan gagal segel vs bantalan, (2) petakan kapan tiap kerusakan terjadi (terutama setelah <em>start-up</em> atau overhaul), (3) hitung biaya langsung dan kehilangan produksi, (4) jadikan pompa ini proyek percontohan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Angka contoh bersifat ilustratif terukur untuk mendemonstrasikan urutan kerja dari data ke keputusan.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: 5 gagal segel × Rp 35 juta = Rp 175 juta dan 3 gagal bantalan × Rp 35 juta = Rp 105 juta; total = Rp 280 juta/tahun. Latihan: jika biaya rata-rata Rp 30 juta dengan 6 kejadian/tahun, berapa kerugian tahunannya? Kunci jawaban: Rp 180 juta/tahun.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menerapkan metode Bab 2 pada aset nyata.</p>

  </details>

  <details>
  <summary><h3>B. Diagnosis Akar Penyebab Fisik, Instalasi, dan Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan temuan lapangan yang mengungkap 4 pemicu saling berkaitan: <em>soft foot</em>, <em>pipe strain</em>, <em>misalignment</em>, dan margin NPSHa tipis [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Akar majemuk pompa, distorsi flensa, dan kondisi hidrolik mendekati kavitasi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Hasil ukur awal: <em>soft foot</em> 0,20 mm (batas 0,05 mm), tegangan pipa menggeser poros 0,14 mm, <em>offset</em> 0,22 mm, dan margin <em>NPSHa</em> − <em>NPSHr</em> hanya 0,3 m.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) ukur kondisi <em>as-found</em> sebelum pembongkaran, (2) periksa bekas luka pada muka segel dan lintasan bantalan, (3) ukur tekanan isap aktual saat aliran puncak, (4) rangkum keempat akar pemicu dalam satu daftar.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Mengganti segel lebih mahal tanpa memperbaiki keempat pemicu tersebut hanya akan memindahkan kerusakan ke bantalan.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: <em>offset</em> 0,22 mm berada 4,4× di atas batas presisi 0,05 mm (pada 1.500 rpm). Latihan: jika <em>soft foot</em> 0,20 mm dibanding batas 0,05 mm, berapa kali lipat kelebihannya? Kunci jawaban: 4×.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengintegrasikan Bab 3/D dan Bab 7/A–C.</p>

  </details>

  <details>
  <summary><h3>C. Paket Tindakan Eliminasi Sumber dan Modifikasi Ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun paket perbaikan terpadu pada level perangkat keras, pemasangan presisi, dan kondisi operasi [S3], [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Cartridge seal</em>, <em>bearing isolator</em>, <em>epoxy grout</em>, dan koreksi penyangga pipa.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Total investasi paket: <em>cartridge seal</em> Rp 22 juta, <em>bearing isolator</em> Rp 8 juta, perbaikan penyangga pipa &amp; <em>grout</em> Rp 15 juta, serta <em>desiccant breather</em> &amp; filtrasi awal Rp 5 juta = Rp 50 juta.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) koreksi penyangga pipa hingga pergeseran &le; 0,05 mm, (2) perbaiki rongga pelat dasar, (3) pasang <em>cartridge seal</em> dan <em>bearing isolator</em>, (4) bersihkan <em>strainer</em> isap dan sesuaikan katup agar margin NPSHa &ge; 1,2 m, (5) lakukan <em>alignment</em> presisi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Urutan pekerjaan harus diselesaikan satu siklus penuh saat <em>turnaround</em> kecil atau penghentian terjadwal.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dibandingkan kerugian lama Rp 280 juta/tahun, investasi Rp 50 juta memiliki <em>payback</em> sederhana = (50 / 280) × 12 = 2,1 bulan (asumsi konservatif 80% kegagalan terhindar: penghematan Rp 224 juta/tahun &rarr; <em>payback</em> = 2,7 bulan). Latihan: investasi Rp 60 juta, penghematan Rp 240 juta/tahun; hitung <em>payback</em> (bulan). Kunci jawaban: 3,0 bulan.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menerapkan Bab 6, Bab 9, Bab 10, dan Bab 11 secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Lapangan Pasca-Perbaikan (Baseline Baru)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kestabilan operasi pompa selama 6 bulan pertama menggunakan parameter vibrasi, suhu, dan kebersihan oli [S3], [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Baseline vibrasi, suhu rumah bantalan, kode ISO 4406, dan pencapaian MTBF.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Hasil ukur 6 bulan: amplitudo vibrasi turun dari 6,2 mm/s ke 1,4 mm/s, suhu rumah bantalan turun dari 78 °C ke 56 °C, kebersihan oli membaik dari 20/18/15 ke 16/14/11, dan 0 kegagalan selama 4.200 jam operasi.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) catat parameter <em>baseline</em> pada hari pertama stabilisasi, (2) pantau ulang mingguan pada bulan pertama lalu bulanan, (3) bandingkan tren dengan batas alarm zona hijau, (4) sahkan hasil keandalan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pemantauan wajib berlanjut hingga melewati minimal 2× MTBF lama agar kesimpulan benar-benar kokoh.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penurunan vibrasi dari 6,2 mm/s menjadi 1,4 mm/s berarti reduksi (6,2−1,4)/6,2 × 100% = 77,4%. Latihan: suhu turun dari 78 °C ke 56 °C; berapa °C penurunannya dan berapa kali lipat estimasi kenaikan umur oli menurut aturan 10 °C? Kunci jawaban: 22 °C (&gt; 4× lipat).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghubungkan hasil lapangan dengan indikator Bab 14.</p>

  </details>

  <details>
  <summary><h3>E. Replikasi Pelajaran Pompa ke Aset Kembar dan Standar Beli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalirkan paket keberhasilan pompa percontohan ke 5 pompa proses sejenis lainnya dan spesifikasi pembelian baru [S1].</p>

  <h4>Konsep kunci</h4>
  <p>Replikasi <em>horizontal</em>, revisi SOP pemasangan, dan pembaruan spesifikasi PO.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Penerapan bertahap pada 5 pompa kembar dengan biaya sama (Rp 50 juta/unit = Rp 250 juta) diproyeksikan menghemat lebih dari Rp 800 juta/tahun bila pola kerugian serupa teratasi.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) rangkum kasus pompa ke format satu halaman Bab 13/E, (2) prioritaskan 5 pompa kembar berdasarkan <em>RPN</em><sub>fin</sub> tertinggi, (3) masukkan <em>cartridge seal</em>, <em>bearing isolator</em>, dan standar <em>alignment</em> ke PO baru, (4) evaluasi ulang setelah 12 bulan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Lakukan verifikasi kondisi masing-masing pompa sebelum menyalin modifikasi karena akar masalah bisa sedikit berbeda.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: 1 unit selesai + 3 unit sedang dijadwalkan dari total 6 unit pompa kembar berarti progres cakupan rencana = 4/6 × 100% = 66,7%. Latihan: bila 5 dari 6 unit telah selesai, berapa persen penyelesaiannya? Kunci jawaban: 83,3%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Memperkuat mekanisme <em>feedback loop</em> Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus 2: Eliminasi Kegagalan Kronis Belt Conveyor</h2></summary>

<p><em>Konteks bab:</em> Bab ini mendemonstrasikan penerapan perawatan proaktif pada sistem belt conveyor penanganan material curah yang mengalami keausan rol, misalignment sabuk, dan kerusakan bantalan pulley.</p>

  <details>
  <summary><h3>A. Profil Masalah Kronis Konveyor di Area Berdebu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kegagalan berulang pada <em>belt conveyor</em> sepanjang 120 m: penggantian 24 <em>idler roller</em>/tahun, 4 bantalan <em>pulley</em>, dan 6 penghentian akibat sabuk meleset (<em>mistracking</em>) [S1].</p>

  <h4>Konsep kunci</h4>
  <p>Keausan abrasif, <em>mistracking</em> sabuk, tumpahan material, dan downtime jalur produksi.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Total kehilangan produksi akibat gangguan konveyor mencapai 90 jam/tahun × Rp 5 juta/jam = Rp 450 juta/tahun (belum termasuk suku cadang).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) kumpulkan data lokasi kerusakan rol sepanjang jalur konveyor, (2) identifikasi zona paling kotor (umumnya zona muat dan titik balik), (3) hitung jam downtime dan biaya suku cadang, (4) tetapkan sasaran penurunan downtime &ge; 70%.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Kasus ini membahas sisi keandalan mekanis dan pengendalian sumber; desain kapasitas angkut curah penuh merujuk literatur penanganan material.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: 24 rol × Rp 1,5 juta = Rp 36 juta ditambah 4 bantalan <em>pulley</em> × Rp 10 juta = Rp 40 juta; total suku cadang Rp 76 juta/tahun di luar downtime. Latihan: jika biaya rol Rp 2 juta dan 18 rol diganti per tahun, berapa biaya rol tahunan? Kunci jawaban: Rp 36 juta/tahun.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menerapkan penyaringan Pareto Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Menghilangkan Akar Tumpahan Material di Zona Muat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki pusat jatuh material pada <em>chute</em> dan kekedapan <em>skirting</em> agar sabuk tidak tertarik miring dan debu tidak menimbun bantalan [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Off-center loading</em>, <em>impact bed</em>, <em>double-lip skirting</em>, dan pengikis sabuk.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Pergeseran jatuhnya material &gt; 10% lebar sabuk dari sumbu tengah menciptakan gaya lateral konstan yang memicu <em>mistracking</em> kronis.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) perbaiki <em>baffle</em> di dalam <em>chute</em> agar material turun tepat di tengah sabuk, (2) pasang <em>impact bed</em> di zona jatuh, (3) ganti karet <em>skirting</em> aus dengan sistem jepit presisi, (4) pasang pengikis ganda pada <em>head pulley</em>.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pastikan celah <em>skirting</em> cukup rapat menahan debu tanpa menggesek permukaan sabuk terlalu keras.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: setelah perbaikan <em>chute</em> dan <em>skirting</em>, insiden <em>mistracking</em> turun dari 6 kejadian/tahun menjadi 1 kejadian/tahun (reduksi 83,3%). Latihan: dari 8 kejadian turun menjadi 2 kejadian, berapa persen penurunannya? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengaplikasikan Bab 3/F dan Bab 11/C.</p>

  </details>

  <details>
  <summary><h3>C. Proteksi Bantalan Pulley dan Gearbox dari Debu dan Air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah masuknya partikel abrasif ke dalam rumah bantalan <em>pulley</em> serta meningkatkan kebersihan oli <em>gearbox</em> penggerak [S3].</p>

  <h4>Konsep kunci</h4>
  <p>Segel labirin, <em>desiccant breather</em>, <em>kidney-loop</em> portabel, dan penutup cuaca.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target kebersihan oli <em>gearbox</em> ditetapkan pada ISO 4406 18/16/13 (awal 22/20/17 &rarr; 16× lebih kotor dari target).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) bersihkan dan pasang pelindung debu tambahan di atas bantal blok <em>pulley</em>, (2) ganti tutup ventilasi standar <em>gearbox</em> dengan <em>desiccant breather</em>, (3) lakukan penyaringan oli berkala memakai <em>filter cart</em> portabel, (4) verifikasi volume gemuk sesuai rumus Bab 4/B.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pengisian gemuk berlebih pada bantal blok di area berdebu dapat mendorong segel keluar dan justru mengundang debu masuk.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penyaringan <em>filter cart</em> menurunkan kode oli dari 22/20/17 menjadi 18/16/13 (selisih −4 angka &rarr; partikel turun menjadi 1/16 atau berkurang 93,75%). Latihan: selisih −3 angka mengurangi partikel menjadi berapa persen sisanya? Kunci jawaban: 12,5% (1/8).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menerapkan standar Bab 4, Bab 5, dan Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Penyelarasan Rangka, Pulley, dan Kontrol Ketegangan Sabuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus gaya parasit pada poros <em>pulley</em> dan sabuk melalui pengukuran siku rangka, <em>alignment</em> penggerak, dan penyesuaian <em>take-up</em> [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kesikuan <em>pulley</em> (<em>squareness</em>), kelurusan <em>drive coupling</em>, dan ketegangan sabuk seimbang.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Batas kesikuan diagonal rangka pendukung <em>pulley</em> umumnya &le; 2–3 mm tergantung lebar sabuk; ketidaksejajaran memicu sabuk lari terus ke sisi tegangan rendah.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) periksa kesikuan <em>head</em> dan <em>tail pulley</em> terhadap garis tengah rangka, (2) pastikan mekanisme <em>take-up</em> bergerak bebas tidak macet karat, (3) selaraskan kopling motor ke <em>gearbox</em> hingga &le; 0,05 mm, (4) beri tanda garis posisi baut pengatur.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan mengompensasi <em>off-center loading</em> dengan memiringkan <em>pulley</em> karena mempercepat kerusakan sambungan sabuk.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: selisih diagonal awal rangka <em>tail pulley</em> 12 mm berhasil dikoreksi menjadi 2 mm (lulus &le; 3 mm). Latihan: jika selisih diagonal awal 10 mm dikoreksi 8 mm, berapa sisa selisihnya? Kunci jawaban: 2 mm.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Sejalan dengan prinsip Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Dampak Bisnis dan Pemeliharaan Berkelanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai hasil 12 bulan pascaprogram proaktif konveyor serta menyusun rutinitas inspeksi singkat agar manfaat tidak memudar [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Pengurangan downtime, penghematan suku cadang, dan inspeksi visual mingguan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Downtime turun dari 90 jam menjadi 18 jam/tahun (hemat 72 jam atau Rp 360 juta/tahun), sedangkan biaya modifikasi total Rp 120 juta sehingga <em>payback</em> = (120 / 360) × 12 = 4,0 bulan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) jalankan inspeksi visual 15 menit/minggu pada pengikis, <em>skirting</em>, dan <em>breather</em>, (2) cek suhu bantalan <em>pulley</em> dengan termometer inframerah bulanan, (3) catat tren kode oli tiap kuartal, (4) bagikan hasil ke tim produksi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Kepatuhan pembersihan dan penyetelan ringan pengikis adalah kunci utama mempertahankan hasil jangka panjang.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penurunan downtime dari 90 jam ke 18 jam setara peningkatan ketersediaan jalur sebesar (90−18)/90 × 100% = 80%. Latihan: jika biaya modifikasi Rp 90 juta dan penghematan Rp 270 juta/tahun, berapa bulan <em>payback</em>? Kunci jawaban: 4,0 bulan.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi contoh penutup studi kasus sebelum masuk ke Bab 17 (manajemen perubahan).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Manajemen Perubahan dan Budaya Keandalan Proaktif</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas cara mengelola aspek manusia, resistensi terhadap kebiasaan lama, dan tata kelola perubahan (MOC) agar program proaktif bertahan lama.</p>

  <details>
  <summary><h3>A. Mengatasi Budaya Heroik Pemadam Kebakaran (Firefighting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah sistem penghargaan organisasi dari memuji perbaikan darurat cepat menjadi menghargai pencegahan kerusakan senyap [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Budaya reaktif vs proaktif, pengakuan manajemen, dan insentif tim.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Rasio pengakuan positif dapat dipantau dari jumlah apresiasi terhadap proyek eliminasi cacat vs perbaikan darurat lembur.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) hentikan narasi bahwa lembur darurat tinggi adalah tanda dedikasi utama, (2) soroti keberhasilan tim yang berhasil meniadakan kerusakan selama 6–12 bulan, (3) lindungi waktu tim keandalan dari panggilan darurat rutin, (4) komunikasikan visi pimpinan secara konsisten.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Perubahan budaya memerlukan waktu berbulan-bulan dan konsistensi contoh dari manajer puncak.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: rapat pagi pabrik diubah urutannya dengan membuka agenda dari pencapaian <em>zero failure</em> dan penutupan <em>bad actor</em> sebelum membahas gangguan baru. Latihan: jika waktu rapat 30 menit dan 10 menit dipakai meninjau pencegahan, berapa persen porsinya? Kunci jawaban: 33,3%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mendukung keberlanjutan KPI Bab 14.</p>

  </details>

  <details>
  <summary><h3>B. Menerapkan Management of Change (MOC) untuk Modifikasi Aset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap perubahan desain ringan, pelumas, atau spesifikasi suku cadang melewati evaluasi risiko keselamatan dan teknis [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Management of Change</em>, persetujuan lintas fungsi, dan pembaruan dokumen.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>100% modifikasi perangkat keras atau perubahan spesifikasi pelumas pada aset kritis wajib memiliki dokumen MOC yang disetujui sebelum eksekusi.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) isi formulir singkat deskripsi perubahan dan alasannya, (2) tinjau dampak keselamatan, proses, dan keandalan, (3) peroleh tanda tangan persetujuan pengelola aset, (4) perbarui BOM, SOP, dan pelatihan setelah dipasang.</p>

  <h4>Batas dan prasyarat</h4>
  <p>MOC tidak boleh berubah menjadi birokrasi kaku untuk perbaikan kecil satu-ke-satu (<em>replacement in kind</em>).</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: penggantian tutup <em>breather</em> dan pemasangan <em>bearing isolator</em> diproses lewat MOC jalur cepat dalam 3 hari kerja tanpa mengorbankan tinjauan risiko. Latihan: jika 10 dari 10 modifikasi kritis memiliki MOC sah, berapa persen kepatuhannya? Kunci jawaban: 100%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengamankan pelaksanaan modifikasi ringan Bab 11.</p>

  </details>

  <details>
  <summary><h3>C. Pelatihan Kompetensi Praktis bagi Teknisi dan Operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan keterampilan lapangan secara bertahap melalui pelatihan praktis langsung di alat (<em>hands-on</em>), bukan sekadar teori kelas [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Matriks keterampilan, pelatihan <em>alignment</em>/torsi/pelumasan, dan sertifikasi internal.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Skor kesiapan kompetensi = jumlah teknisi lulus praktik standar / total teknisi relevan × 100% (target &ge; 85%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) petakan keterampilan wajib untuk pekerjaan presisi (Bab 4, 7, 9), (2) susun sesi praktik 2–4 jam di bengkel, (3) uji langsung kemampuan penggunaan kunci torsi dan pemanas induksi, (4) perbarui matriks kompetensi tiap 6 bulan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Alat presisi mahal akan tidak terpakai jika teknisi tidak diberi jam praktik cukup dan rasa percaya diri.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 16 teknisi mekanik, 14 telah lulus uji praktik instalasi presisi dan pelumasan sehingga kesiapan = 14/16 × 100% = 87,5%. Latihan: jika 12 dari 16 lulus, berapa persen kesiapannya? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjadi penentu keberhasilan kepatuhan presisi Bab 14/B.</p>

  </details>

  <details>
  <summary><h3>D. Komunikasi Visual di Lantai Pabrik (Visual Management)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan standar proaktif menjadi tanda visual intuitif yang langsung terbaca di area kerja tanpa membuka manual [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Kode warna pelumas, tanda batas level <em>sight glass</em>, dan garis <em>witness mark</em> baut.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Prinsip 5 detik: siapa pun harus dapat mengenali kondisi normal vs tidak normal suatu titik pelumasan atau baut kritis dalam waktu &le; 5 detik.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) beri garis hijau-merah pada pengukur tekanan dan level oli, (2) pasang label warna SKU pelumas pada titik pengisian, (3) beri tanda cat sejajar pada baut torsi kritis, (4) tinjau kejelasan label saat inspeksi.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Label harus memakai bahan tahan minyak, panas, dan air agar tidak cepat luntur.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pemberian garis hijau-merah pada 30 <em>sight glass</em> pompa memangkas waktu pengecekan harian dari 20 menit menjadi 6 menit (hemat 70%). Latihan: dari 15 menit menjadi 5 menit, berapa persen penghematannya? Kunci jawaban: 66,7%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menopang inspeksi visual Bab 4/E dan Bab 16/E.</p>

  </details>

  <details>
  <summary><h3>E. Mengelola Kolaborasi dengan Tim Produksi dalam Jadwal Akses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kesepakatan akses penghentian terencana agar tim pemeliharaan memiliki waktu cukup untuk melakukan instalasi presisi [S4].</p>

  <h4>Konsep kunci</h4>
  <p><em>Schedule compliance</em>, jendela akses mesin, dan perencanaan kerja terpadu.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p><em>Kepatuhan Jadwal</em> = pekerjaan presisi yang terlaksana sesuai jendela yang disepakati / total pekerjaan dijadwalkan × 100% (target &ge; 90%).</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) serahkan jadwal kerja proaktif 1–2 minggu sebelumnya, (2) jelaskan dampak biaya jika pemasangan presisi dipotong waktunya, (3) siapkan suku cadang dan alat lengkap sebelum mesin berhenti, (4) evaluasi kepatuhan akses tiap minggu.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Menyalahkan produksi karena menolak menghentikan mesin tidak akan berhasil tanpa data nilai ekonomi yang jelas.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 20 jendela perawatan terjadwal, 18 diberikan tepat waktu sehingga kepatuhan = 18/20 × 100% = 90%. Latihan: jika 15 dari 20 terlaksana tepat waktu, berapa persen kepatuhannya? Kunci jawaban: 75%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menyiapkan koordinasi lintas fungsi pada peta jalan Bab 18.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi Perawatan Proaktif 12 Bulan</h2></summary>

<p><em>Konteks bab:</em> Bab penutup ini merangkum langkah bertahap 12 bulan dari tahap persiapan data dan percontohan hingga pelembagaan penuh sistem perawatan proaktif di seluruh pabrik.</p>

  <details>
  <summary><h3>A. Tahap 1 (Bulan 1–3): Audit Awal, Data Dasar, dan Seleksi Percontohan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan fondasi data, daftar <em>bad actors</em>, serta memilih 2–3 aset percontohan berdaya ungkit tinggi [S1], [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Audit awal, kualitas kode CMMS, dan proyek percontohan (<em>pilot</em>).</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target akhir bulan ke-3: kelengkapan kode penyebab &ge; 85%, daftar 10 <em>bad actors</em> terurut <em>RPN</em><sub>fin</sub>, dan 2–3 proyek percontohan disetujui.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) rapikan kode mekanisme kegagalan [S1], (2) hitung kerugian tahunan dari histori 12 bulan, (3) lakukan audit penyimpanan pelumas dan alat presisi, (4) tetapkan sponsor manajemen serta jadwal percontohan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Hindari meluncurkan program secara serentak ke ratusan aset pada bulan pertama karena akan mengencerkan fokus.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: dari 100 aset kritis, dipilih 3 unit (2 pompa, 1 konveyor) yang menyumbang 45% total downtime tahunan sebagai proyek percontohan. Latihan: jika 2 aset menyumbang 180 jam dari total 500 jam downtime, berapa persen cakupannya? Kunci jawaban: 36%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menjalankan prinsip Bab 1 dan Bab 2 secara berurutan.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2 (Bulan 4–6): Eksekusi Pilot dan Standar Presisi Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan perbaikan kontaminasi, penyelarasan presisi, dan pelatihan praktik pada aset percontohan guna menghasilkan bukti cepat [S2], [S3].</p>

  <h4>Konsep kunci</h4>
  <p><em>Quick wins</em>, instalasi presisi, <em>desiccant breather</em>, dan pelatihan bengkel.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target akhir bulan ke-6: 100% aset pilot memenuhi toleransi <em>alignment</em> (&le; 0,05 mm) dan memiliki label pelumas standar.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) latih tim inti memakai alat ukur dan pemanas induksi, (2) selesaikan paket eliminasi sumber pada aset pilot, (3) pasang indikator visual dan <em>breather</em>, (4) mulai pengukuran <em>baseline</em> vibrasi dan sampel oli.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Pastikan ketersediaan <em>shim</em> baja tahan karat dan kunci torsi terkalibrasi sebelum memulai eksekusi.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: 3 aset pilot selesai diperbaiki pada bulan ke-5 dengan total biaya Rp 170 juta dan menunjukkan 0 gangguan dalam 60 hari pertama. Latihan: jika 2 dari 3 aset pilot sudah selesai di bulan ke-5, berapa persen kemajuan fisiknya? Kunci jawaban: 66,7%.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Mengimplementasikan Bab 4–9 dan Bab 15–16.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3 (Bulan 7–9): Evaluasi Hasil, Replikasi, dan Perbaikan Pemasok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi penghematan awal dari proyek percontohan, mereplikasi ke aset kembar, serta memperketat spesifikasi pembelian [S2], [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Verifikasi MTBF, replikasi <em>horizontal</em>, dan standar PO berbasis keandalan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target akhir bulan ke-9: peningkatan MTBF aset pilot &ge; 2× lipat (atau 0 kegagalan berulang) dan &ge; 95% PO kritis memuat spesifikasi keandalan.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) bandingkan performa pilot sebelum-sesudah, (2) presentasikan penghematan rupiah kepada manajemen untuk membuka anggaran replikasi, (3) terapkan skor bengkel luar Bab 12/D, (4) perbarui SOP pemasangan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Jangan mempercepat replikasi jika data bukti keberhasilan pilot belum stabil minimal 90 hari.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: MTBF rata-rata aset pilot naik dari 1.200 jam ke 3.600 jam (faktor 3,0×) sehingga manajemen menyetujui perluasan ke 15 aset berikutnya. Latihan: bila MTBF naik dari 1.500 jam menjadi 3.000 jam, apakah target 2× lipat tercapai? Kunci jawaban: ya (tepat 2,0×).</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menghubungkan Bab 12 dan Bab 13 ke ekspansi program.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4 (Bulan 10–12): Pelembagaan Sistem dan Feedback Loop Desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci hasil perbaikan menjadi cara kerja normal harian melalui audit rutin, KPI tetap, dan integrasi ke proyek baru [S1], [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Audit internal tahunan, papan skor permanen, dan daftar periksa DfR proyek.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Target akhir bulan ke-12: rasio kerja reaktif &lt; 15%–20%, kepatuhan kebersihan oli &ge; 85%, dan minimal 1 siklus tinjauan <em>feedback loop</em> bersama tim proyek terlaksana.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) resmikan papan skor <em>leading/lagging</em> Bab 14, (2) tetapkan jadwal audit tahunan penyimpanan pelumas dan alat presisi, (3) integrasikan checklist DfR ke prosedur proyek baru, (4) susun target tahun kedua.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Program yang tidak diaudit ulang secara berkala cenderung kembali ke kebiasaan reaktif lama dalam 12–18 bulan.</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: pabrik menurunkan rasio reaktif dari 32% (bulan 1) menjadi 14% (bulan 12), pengurangan sebesar 18 poin persentase. Latihan: dari 30% menjadi 15%, berapa poin persentase penurunannya? Kunci jawaban: 15 poin persentase.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Memadukan Bab 13, Bab 14, dan Bab 17.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Operasional dan Keberlanjutan Program</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan evaluasi diri akhir agar pembaca dapat menilai tingkat kematangan perawatan proaktif di fasilitasnya sendiri [S4].</p>

  <h4>Konsep kunci</h4>
  <p>Matriks kematangan 5 tingkat (reaktif &rarr; proaktif penuh), evaluasi kesenjangan, dan tinjauan tahunan.</p>

  <h4>Definisi, notasi, atau rumus</h4>
  <p>Skor kematangan total = rata-rata 5 pilar (Strategi &amp; Data, Kontaminasi &amp; Pelumasan, Presisi Instalasi, Komponen &amp; Pemasok, Budaya &amp; KPI) dalam skala 1,0–5,0.</p>

  <h4>Mekanisme dan langkah kerja</h4>
  <p>Langkah kerja: (1) beri nilai jujur 1–5 untuk tiap pilar bersama tim lintas fungsi, (2) identifikasi 2 pilar dengan skor terendah, (3) susun rencana kerja 90 hari khusus untuk menutup celah tersebut, (4) ulangi penilaian tiap 6 bulan.</p>

  <h4>Batas dan prasyarat</h4>
  <p>Hindari mengejar skor 5 pada satu pilar sementara pilar lain masih di angka 1 (efek mata rantai terlemah).</p>

  <h4>Contoh dan latihan</h4>
  <p>Contoh: skor pilar adalah 4,0; 3,5; 4,0; 3,0; dan 3,5 sehingga rata-rata = (4,0+3,5+4,0+3,0+3,5)/5 = 3,6 (tingkat Terkelola-Proaktif). Latihan: jika skor lima pilar adalah 3, 3, 4, 4, dan 4, hitung rata-ratanya. Kunci jawaban: 3,6.</p>

  <h4>Keterkaitan antarbab</h4>
  <p>Menutup keseluruhan struktur Buku 29 dengan peta tindak lanjut konkret.</p>

  </details>

</details>
