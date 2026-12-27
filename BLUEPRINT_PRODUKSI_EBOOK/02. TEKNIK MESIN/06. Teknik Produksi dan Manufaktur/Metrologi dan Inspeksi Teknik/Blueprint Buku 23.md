<h1>Blueprint Buku 23 — Ketelitian yang Bisa Dihitung: Ketidakpastian Pengukuran</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Teknik Produksi dan Manufaktur<br>
<strong>Rumpun:</strong> Metrologi dan Inspeksi Teknik<br>
<strong>Nomor / Berkas:</strong> Buku 23 — <code>Blueprint Buku 23.md</code><br>
<strong>Judul:</strong> Ketelitian yang Bisa Dihitung: Ketidakpastian Pengukuran<br>
<strong>Target Pembaca:</strong> Inspektur mutu, teknisi kalibrasi, insinyur manufaktur, mahasiswa teknik mesin, dan pengelola laboratorium pengukuran industri.<br>
<strong>Ringkasan Struktur:</strong> 18 bab, 91 subbab (masing-masing memuat 7 label Brief wajib dan 1 label opsional <em>Kesalahan umum</em> berurutan sesuai panduan).</p>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ketidakpastian pengukuran dimensi sesuai JCGM 100:2008 (GUM): pemisahan galat dan ketidakpastian, sumber 5M, evaluasi Tipe A dan Tipe B, propagasi ketidakpastian (jumlah, selisih, perkalian, sensitivitas, korelasi dasar), faktor cakupan dan Welch-Satterthwaite, penyusunan anggaran ketidakpastian di spreadsheet, studi kasus kaliper dan mikrometer, keterlacakan dan pembacaan sertifikat kalibrasi, pengantar Gage R&amp;R sederhana, aturan keputusan konformitas ISO 14253-1:2017 (<em>guard band</em> dan probabilitas konformitas), komunikasi hasil, aplikasi kondisi bengkel nyata, analisis biaya peningkatan alat, serta peta jalan implementasi 90 hari. TIDAK membahas statistik umum mendalam (milik Bidang 01 Matematika), TIDAK membahas MSA/ANOVA penuh (milik Buku 29), TIDAK membahas kalibrasi blok ukur dan interferometri teknis (milik Buku 24), serta TIDAK membahas desain eksperimen (milik Buku 56).</p>

<details>
<summary><h2>Bab 1: Mengapa Ketidakpastian Menentukan Keputusan Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka cara pandang metrologi modern bahwa setiap angka ukur wajib disertai interval ketidakpastian sesuai JCGM 100:2008 (GUM) agar keputusan lulus-tolak memiliki risiko terukur.</p>
  <details>
  <summary><h3>A. Dari 'Nilai Benar' ke Interval Kepercayaan Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menggeser pola pikir bengkel dari satu angka mutlak menuju rentang nilai yang didukung bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan hasil ukur tunggal dari pernyataan hasil ukur lengkap yang mencakup besaran terbaik dan ketidakpastian diperluas.</p>
  <h4>Poin bahasan</h4><p>Konsep ketidakpastian menurut JCGM 100:2008; perbedaan nilai terbaik (estimate) dan interval cakupan; alasan tidak ada alat ukur dengan galat nol.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian pengukuran</em> (<em>measurement uncertainty</em>): parameter non-negatif yang mencirikan sebaran nilai yang secara wajar dapat diatribusikan ke <em>measurand</em> berdasarkan informasi tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format pelaporan baku: $y \pm U$ dengan faktor cakupan $k$ dan tingkat kepercayaan (umumnya $k=2$, $\approx 95{,}45\%$ untuk distribusi normal). Langkah: hitung estimasi $y$ → evaluasi $u_c(y)$ → kalikan $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diameter poros dilaporkan $(25{,}012 \pm 0{,}008)\,\text{mm}$ ($k=2$), artinya nilai wajar berada pada $25{,}004$–$25{,}020\,\text{mm}$. Latihan: ubah laporan tanpa ketidakpastian '12,50 mm' menjadi pernyataan lengkap bila $u_c=0{,}015\,\text{mm}$ dan $k=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sejarah metrologi kuno atau derivasi aksiomatik probabilitas Bayesian (milik Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi seluruh Bab 2–18 dan prasyarat pembacaan keputusan konformitas ISO 14253-1 di Bab 15. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka hasil pembacaan layar digital tanpa menyatakan resolusi atau ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Galat (Error) dan Ketidakpastian (Uncertainty)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyimpangan terhadap acuan dari keraguan atas hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan galat sistematis, galat acak, koreksi bias, dan ketidakpastian baku.</p>
  <h4>Poin bahasan</h4><p>Definisi galat ($e = y - y_{\text{ref}}$); koreksi bias sistematis; mengapa ketidakpastian tetap ada setelah bias dikoreksi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Galat</em> ($e$): selisih bertanda antara hasil ukur dan nilai acuan; <em>koreksi</em> ($c=-e$): nilai yang ditambahkan untuk mengompensasi efek sistematis yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur koreksi: ukur standar acuan $y_{\text{ref}}$ → hitung bias $\bar{y}-y_{\text{ref}}$ → terapkan koreksi pada pembacaan → tetap masukkan ketidakpastian acuan dan ketidakpastian koreksi ke anggaran $u_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaliper menunjukkan $50{,}04\,\text{mm}$ pada blok ukur $50{,}00\,\text{mm}$; bias $+0{,}04\,\text{mm}$, koreksi $-0{,}04\,\text{mm}$. Namun pembacaan tetap memiliki ketidakpastian dari resolusi dan pengulangan. Latihan: tentukan koreksi untuk mikrometer yang terbaca $24{,}97\,\text{mm}$ pada standar $25{,}00\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kalibrasi blok ukur dan wringing dibahas khusus pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis sumber kesalahan pada Bab 2 dan koreksi bias sertifikat di Bab 11. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai bias langsung ke $U$ tanpa mengoreksi estimasi $y$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Presisi, Akurasi, Repeatability, dan Reproducibility</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan empat istilah kualitas pengukuran yang sering tertukar di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan pola data target tembak ke dalam empat kategori akurasi dan presisi serta membedakan kondisi pengulangan.</p>
  <h4>Poin bahasan</h4><p>Definisi kualitatif dan kuantitatif presisi vs akurasi; perbedaan <em>repeatability</em> (operator/alat/sesi sama) dan <em>reproducibility</em> (berbeda operator/waktu/lingkungan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Repeatability</em>: kedekatan hasil pengukuran berurutan pada objek dan kondisi identik. <em>Reproducibility</em>: kedekatan hasil ketika satu atau lebih kondisi pengukuran berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis cepat: buat sebaran 10 pembacaan terhadap nilai referensi → cek posisi pusat (bias/akurasi) → cek lebar sebaran (presisi/$s$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 pembacaan poros $10{,}00\,\text{mm}$ memberi $10{,}12; 10{,}13; 10{,}12; 10{,}11; 10{,}12\,\text{mm}$ — presisi tinggi ($s=0{,}007\,\text{mm}$) tetapi akurasi rendah (bias $+0{,}12\,\text{mm}$). Latihan: hitung rata-rata dan simpangan baku sampel untuk seri $9{,}95; 10{,}05; 9{,}98; 10{,}03; 9{,}99\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas MSA/GRR lengkap multi-operator dan ANOVA (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas bengkel (Buku 22) dengan evaluasi Tipe A pada Bab 3. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alat berpresisi tinggi (digit banyak) pasti akurat tanpa kalibrasi.</p>
  </details>
  <details>
  <summary><h3>D. Model Pengukuran dan Measurand dalam Metrologi Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hubungan fungsional antara besaran terukur dan besaran input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan model pengukuran $Y = f(X_1, X_2, \dots, X_N)$ untuk kasus dimensi sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>measurand</em> pada suhu acuan $20\,^{\circ}\text{C}$; variabel pengaruh (suhu, resolusi, kalibrasi, gaya ukur, penyetelan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Model pengukuran</em>: fungsi matematis $Y=f(X_1,\dots,X_N)$ yang memetakan seluruh besaran input berpengaruh (termasuk suku koreksi bernilai nol) ke besaran output $Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh model panjang terkoreksi suhu: $L_{20} = L_m \cdot [1 - \alpha\,(T - 20)] + \delta_{\text{res}} + \delta_{\text{cal}} + \delta_{\text{rep}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros baja ($\alpha=11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1}$) terukur $100{,}020\,\text{mm}$ pada $25\,^{\circ}\text{C}$; koreksi suhu $-0{,}00575\,\text{mm}$ memberi $L_{20}\approx 100{,}014\,\text{mm}$. Latihan: susun model pengukuran luas pelat $A=p\cdot l$ dengan suku koreksi resolusi.</p>
  <h4>Batas Cakupan</h4><p>Derivasi hukum ekspansi termal padat berada pada Fisika Dasar dan Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjadi input wajib untuk propagasi ketidakpastian Bab 5 dan anggaran ketidakpastian Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku koreksi $\delta$ yang berekspektasi nol padahal memiliki ketidakpastian tak nol.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 23 dalam Rumpun Metrologi dan Inspeksi Teknik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan buku terhadap buku tetangga di rumpun Metrologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan topik mana yang diselesaikan di Buku 23 dan mana yang dirujuk ke Buku 22, 24, 26, atau 29.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan alat bengkel (Buku 22), blok ukur/interferometri (Buku 24), toleransi/fit (Buku 26), GD&amp;T (Buku 27), dan MSA penuh (Buku 29).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Peta batas rumpun</em>: matriks pemisahan cakupan antar-buku agar pembaca tidak mencari prosedur yang berada di buku lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur rujukan kerja: gunakan alat bengkel (Buku 22) → hitung $u_c$ dan $U$ (Buku 23) → bandingkan terhadap toleransi ISO 286 (Buku 26) → evaluasi kapabilitas sistem ukur penuh bila dibutuhkan (Buku 29).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspektur yang ragu menerima poros berjarak $0{,}003\,\text{mm}$ dari batas atas toleransi memakai aturan keputusan ISO 14253-1 di Buku 23, bukan menebak ulang dengan kaliper. Latihan: petakan tiga tugas inspeksi pabrik ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori statistika umum (Bidang 01 Matematika) atau desain eksperimen (Buku 56).</p>
  <h4>Keterkaitan</h4><p>Membuka struktur 18 bab buku dan mencegah duplikasi dengan buku tetangga. Sumber: [S1] JCGM 100:2008; [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah MSA 3-operator × 10-part hanya dengan rumus deviasi standar tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Taksonomi Sumber Ketidakpastian di Bengkel dan Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan seluruh sumber penyumbang ketidakpastian secara sistematis menggunakan kerangka 5M agar tidak ada komponen dominan yang terlewat.</p>
  <details>
  <summary><h3>A. Diagram Tulang Ikan (5M) untuk Sumber Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi pencarian sumber ketidakpastian dengan pendekatan terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar minimal 8 sumber ketidakpastian potensial pada pengukuran dimensi menggunakan kerangka alat, benda kerja, metode, operator, dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Lima kategori: <em>Man</em> (operator), <em>Machine</em> (alat ukur), <em>Material</em> (benda kerja), <em>Method</em> (prosedur), dan <em>Environment</em> (suhu, getaran, kelembapan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Daftar inventaris sumber</em>: daftar lengkap seluruh besaran pengaruh $X_i$ yang diuji signifikansinya sebelum dimasukkan ke anggaran ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tulis <em>measurand</em> di kepala diagram → isi 5 cabang → tandai mana yang acak (Tipe A) dan mana yang berbasis informasi (Tipe B) → saring komponen ganda (<em>double counting</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran lubang bantalan dengan <em>bore gauge</em> menghasilkan sumber: resolusi dial, sertifikat blok setel, pengulangan operator, perbedaan suhu $20\,^{\circ}\text{C}$, serta kebulatan lubang. Latihan: buat inventaris 5M untuk pengukuran tinggi dengan <em>height gauge</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis akar masalah kerusakan mesin (milik RCM/Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk tabel anggaran ketidakpastian di Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang pengaruh pengulangan operator sebagai Tipe A sekaligus memasukkannya lagi sebagai Tipe B.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian dari Alat Ukur: Resolusi, Histeresis, dan Drift</h3></summary>
  <p><strong>Catatan:</strong> Mengenali karakteristik bawaan instrumen yang membatasi ketelitian baca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber ketidakpastian internal alat analog maupun digital dari lembar spesifikasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Resolusi skala/digit terakhir ($d$); <em>maximum permissible error</em> (MPE); histeresis mekanik; <em>zero drift</em> dan stabilitas jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Resolusi</em> ($d$): selisih terkecil antara dua penunjukan yang masih dapat dibedakan pada indikator alat ukur (mm atau $\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan Tipe B resolusi digital: distribusi rektangular lebar $d$, setengah lebar $a=d/2$, sehingga $u_{\text{res}} = \frac{d}{2\sqrt{3}} \approx 0{,}2887\,d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrometer digital resolusi $0{,}001\,\text{mm}$ memiliki $u_{\text{res}} = 0{,}001/(2\sqrt{3}) \approx 0{,}000289\,\text{mm}$. Latihan: hitung $u_{\text{res}}$ untuk kaliper digital resolusi $0{,}01\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanisme roda gigi atau sensor internal alat ukur.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep alat bengkel (Buku 22) menuju evaluasi Tipe B di Bab 4. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $d/2$ langsung sebagai ketidakpastian baku tanpa membagi $\sqrt{3}$.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian dari Lingkungan: Suhu, Gradien, dan Getaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak deviasi suhu dari standar acuan $20\,^{\circ}\text{C}$ terhadap panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan dimensi akibat selisih suhu $\Delta T$ serta ketidakpastian ekspansi diferensial antara benda kerja dan alat.</p>
  <h4>Poin bahasan</h4><p>Suhu acuan ISO $20\,^{\circ}\text{C}$; koefisien ekspansi termal linier ($\alpha$); ekspansi diferensial ($\alpha_w - \alpha_s$); efek getaran dan debu bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Perubahan panjang termal</em>: $\Delta L = L \cdot \alpha \cdot (T - 20)$, dengan $L$ panjang nominal (mm), $\alpha$ koefisien muai ($^{\circ}\text{C}^{-1}$), dan $T$ suhu ($^{\circ}\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk selisih suhu $\pm \Delta T$ berdistribusi rektangular: $u_T = \frac{L \cdot \alpha \cdot \Delta T}{\sqrt{3}}$ (untuk ketidakpastian suhu ruang) ditambah suku ketidakpastian $\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros aluminium ($\alpha=23\times 10^{-6}\,^{\circ}\text{C}^{-1}$) sepanjang $200\,\text{mm}$ diukur dengan alat baja ($\alpha=11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1}$) pada $24\,^{\circ}\text{C}$ ($\Delta T=4\,^{\circ}\text{C}$) mengalami deviasi diferensial $200\times 11{,}5\times 10^{-6}\times 4 = 0{,}0092\,\text{mm}$. Latihan: hitung deviasi untuk poros baja $150\,\text{mm}$ pada $23\,^{\circ}\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ruang HVAC laboratorium terkontrol (milik Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen utama pada studi kasus industri Bab 16. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek suhu saat mengukur benda aluminium berukuran besar dengan alat baja di bengkel tanpa AC.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian dari Benda Kerja: Bentuk, Kekasaran, dan Defleksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ketidaksempurnaan geometri benda memengaruhi pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa benda berovality atau berkekasaran tinggi menaikkan variasi pengukuran antar-titik.</p>
  <h4>Poin bahasan</h4><p>Kesalahan bentuk (kebulatan/kedataran); puncak kekasaran permukaan ($R_z$); deformasi elastis akibat gaya ukur dan pencekaman.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Defleksi kontak</em>: perubahan dimensi elastis lokal benda berdinding tipis saat mendapat gaya kontak anvil mikrometer atau <em>probe</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: ukur pada minimal 3 posisi aksial dan 2 orientasi sudut ($90^{\circ}$) → catat rentang variasi sebagai kontribusi ketidakpastian bentuk bila tidak dipisahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa aluminium tipis yang ditekan terlalu kuat dengan mikrometer membaca $0{,}03\,\text{mm}$ lebih kecil dari diameter sebenarnya. Latihan: identifikasi tiga fitur benda kerja yang memicu variasi ukur non-alat.</p>
  <h4>Batas Cakupan</h4><p>Analisis profil kekasaran $R_a/R_z$ dibahas khusus pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ketidakpastian dimensi (Buku 23) dengan pengukuran permukaan (Buku 25). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan alat ukur ketika variasi pembacaan sebenarnya berasal dari kebulatan benda kerja.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakpastian dari Operator dan Metode Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengukur peran konsistensi teknik tangan, sudut paralaks, dan gaya tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyumbang acak dari kebiasaan operator dan kekurangan prosedur kerja (SOP).</p>
  <h4>Poin bahasan</h4><p>Sudut baca paralaks; gaya tekan tidak konsisten; penempatan rahang kaliper miring; kesalahan Abbe (<em>Abbe offset error</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kesalahan Abbe</em> ($e_A$): penyimpangan geometris saat sumbu ukur tidak segaris dengan sumbu skala instrumen, proporsional terhadap jarak <em>offset</em> $d$ dikali kemiringan sudut $\sin\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus estimasi: $e_A = d \cdot \tan\theta \approx d \cdot \theta$ (radian). Kurangi $d$ dan jaga kerataan rahang agar $\theta \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaliper dengan jarak offset rahang $40\,\text{mm}$ yang miring $0{,}5^{\circ}$ ($0{,}00873\,\text{rad}$) menghasilkan kesalahan Abbe $\approx 0{,}35\,\text{mm}$. Latihan: hitung $e_A$ untuk offset $30\,\text{mm}$ dan kemiringan $0{,}2^{\circ}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ergonomika tempat kerja inspeksi (milik K3 dan Ergonomi).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis Tipe A pengulangan (Bab 3) dan pengantar GRR (Bab 12). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengukur benda dengan ujung rahang luar kaliper dalam kondisi sedikit miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Evaluasi Ketidakpastian Tipe A: Data Pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengolah seri pengukuran berulang secara statistik sederhana untuk mendapatkan simpangan baku rata-rata sebagai ketidakpastian Tipe A.</p>
  <details>
  <summary><h3>A. Rata-Rata Aritmetik dan Simpangan Baku Sampel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung statistik dasar dari $n$ pembacaan berulang di bawah kondisi pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rata-rata $\bar{x}$ dan simpangan baku sampel $s$ secara manual maupun dengan spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Jumlah pengamatan $n$; nilai rata-rata $\bar{x}$; simpangan baku sampel $s$ dengan pembagi $(n-1)$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Simpangan baku eksperimental</em> ($s$): ukuran dispersi nilai pengamatan tunggal di sekitar rata-rata sampel (berdimensi sama dengan besaran ukur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $\bar{x}=\frac{1}{n}\sum_{i=1}^n x_i$, dan $s=\sqrt{\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar{x})^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 pembacaan $10{,}01; 10{,}02; 10{,}00; 10{,}03; 10{,}04\,\text{mm}$ memberi $\bar{x}=10{,}020\,\text{mm}$ dan $s=\sqrt{0{,}0010/4}=0{,}0158\,\text{mm}$. Latihan: hitung $\bar{x}$ dan $s$ untuk $25{,}10; 25{,}12; 25{,}09; 25{,}11; 25{,}13\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian matematis estimator tak bias (Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pertama sebelum menghitung $u_A$ pada subbab B. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi <code>STDEV.P</code> (pembagi $n$) alih-alih <code>STDEV.S</code> (pembagi $n-1$) untuk sampel kecil.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian Baku Tipe A dari Rata-Rata ($s/\sqrt{n}$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sebaran pembacaan tunggal dari ketidakpastian nilai rata-rata yang dilaporkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $u_A = s/\sqrt{n}$ dan menjelaskan mengapa menambah pengulangan memperkecil ketidakpastian rata-rata secara melambat.</p>
  <h4>Poin bahasan</h4><p><em>Experimental standard deviation of the mean</em> $u_A = s/\sqrt{n}$; derajat bebas $\nu = n - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian baku Tipe A</em> ($u_A$): estimasi simpangan baku dari rata-rata sampel $\bar{x}$ sebagai hasil pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $u_A = \frac{s}{\sqrt{n}}$ dengan derajat bebas $\nu_A = n-1$. Untuk menurunkan $u_A$ menjadi separuh, jumlah pengulangan harus dinaikkan menjadi 4 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data Subbab 3A ($n=5$, $s=0{,}0158\,\text{mm}$), diperoleh $u_A = 0{,}0158/\sqrt{5} = 0{,}0071\,\text{mm}$ dengan $\nu=4$. Latihan: hitung $u_A$ bila $n$ dinaikkan menjadi 20 dengan $s$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika pengamatan saling bebas dan tidak berkorelasi.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam kombinasi kuadratik dengan komponen Tipe B pada Bab 5. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $s$ langsung ke anggaran ketidakpastian saat yang dilaporkan adalah nilai rata-rata dari $n$ bacaan.</p>
  </details>
  <details>
  <summary><h3>C. Memilih Jumlah Pengulangan ($n$) yang Praktis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah bacaan optimal antara ketelitian statistik dan efisiensi waktu inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih $n$ yang tepat untuk inspeksi rutin, kalibrasi, dan verifikasi sengketa.</p>
  <h4>Poin bahasan</h4><p>Pengorbanan waktu vs $\nu = n-1$; aturan praktis $n=3$–$5$ (rutin), $n=10$ (karakterisasi awal), $n\ge 20$ (riset).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Derajat bebas</em> ($\nu$): jumlah nilai independen yang tersedia untuk mengestimasi variasi sampel ($\nu = n-1$ untuk satu kelompok rata-rata).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa perbandingan antara $u_A$ dan komponen Tipe B dominan → hentikan penambahan $n$ bila $u_A$ sudah kurang dari sepertiga komponen terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $u_{\text{cal}}=0{,}010\,\text{mm}$ dan $u_A$ pada $n=5$ sudah $0{,}002\,\text{mm}$, menaikkan ke $n=25$ tidak berarti menurunkan $u_c$. Latihan: evaluasi kapan $n=3$ cukup aman dipakai di lantai produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan <em>sample size</em> uji hipotesis lanjutan (Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efisiensi inspeksi dengan perhitungan $\nu_{\text{eff}}$ di Bab 6. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengulang pengukuran hingga 30 kali pada alat beresolusi kasar padahal ketidakpastian didominasi resolusi.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali dan Menangani Pencilan (Outlier) dengan Hati-Hati</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan penghapusan data yang justru menyembunyikan masalah proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan investigasi fisik sebelum menghapus titik data ekstrem.</p>
  <h4>Poin bahasan</h4><p>Pencilan akibat salah catat vs kejadian proses nyata; perbandingan rata-rata vs median; uji kehati-hatian.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pencilan</em> (<em>outlier</em>): titik pengamatan yang menyimpang jauh dari mayoritas seri data sehingga perlu investigasi penyebab fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: hentikan dan cek catatan/benda kerja → periksa apakah ada benturan, debu, atau salah ketik → hapus hanya jika ada bukti penyebab teknis jelas → laporkan penghapusan di lembar kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seri $12{,}01; 12{,}02; 12{,}00; 12{,}98; 12{,}01\,\text{mm}$ menunjukkan satu lonjakan $+0{,}97\,\text{mm}$ yang setelah dicek ternyata salah ketik dari $12{,}02$ atau salah baca skala vernier $1\,\text{mm}$. Latihan: bandingkan $s$ sebelum dan sesudah koreksi kesalahan transkripsi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji formal Dixon/Grubbs lanjutan (Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas data mentah untuk audit ISO/IEC 17025 pada Bab 11. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menghapus data ekstrem secara diam-diam hanya agar angka ketidakpastian tampak kecil.</p>
  </details>
  <details>
  <summary><h3>E. Data Pengulangan Terbatas pada Pengukuran Rutin ($n=1$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menyertakan variabilitas pengulangan ketika teknisi hanya sempat mengukur sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan simpangan baku tergabung (<em>pooled standard deviation</em> $s_p$) dari studi terdahulu.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>pooled standard deviation</em> $s_p$; syarat kesamaan kondisi alat, operator, dan metode.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Simpangan baku tergabung</em> ($s_p$): estimasi pengulangan jangka panjang yang digabungkan dari beberapa seri pengukuran sejenis di masa lalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m$ seri masing-masing $n_j$ pengulangan: $s_p = \sqrt{\frac{\sum_{j=1}^m (n_j-1)s_j^2}{\sum_{j=1}^m (n_j-1)}}$, lalu untuk pembacaan tunggal ($n=1$) gunakan $u_A = s_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua studi terdahulu ($n=5$ masing-masing) memberi $s_1=0{,}004\,\text{mm}$ dan $s_2=0{,}006\,\text{mm}$, maka $s_p=\sqrt{(4\cdot 0{,}004^2+4\cdot 0{,}006^2)/8}=0{,}0051\,\text{mm}$. Latihan: hitung $s_p$ jika $s_1=0{,}003$ ($n_1=4$) dan $s_2=0{,}005$ ($n_2=6$).</p>
  <h4>Batas Cakupan</h4><p>Jangan menggabungkan $s$ dari dua instrumen dengan resolusi berbeda.</p>
  <h4>Keterkaitan</h4><p>Membuka jembatan ke sertifikat kalibrasi (Bab 11) dan pemantauan jangka panjang (Bab 12). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $u_A=0$ pada anggaran ketidakpastian hanya karena operator hanya mengambil satu bacaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Evaluasi Ketidakpastian Tipe B: Informasi Non-Statistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengubah spesifikasi pabrikan, sertifikat kalibrasi, resolusi alat, dan batas suhu menjadi ketidakpastian baku melalui distribusi probabilitas yang sesuai.</p>
  <details>
  <summary><h3>A. Distribusi Normal dari Sertifikat Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi ketidakpastian diperluas $U$ pada sertifikat kembali menjadi ketidakpastian baku $u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak nilai $u_{\text{cal}} = U/k$ dengan benar dari sertifikat kalibrasi laboratorium.</p>
  <h4>Poin bahasan</h4><p>Nilai $U$ dan faktor cakupan $k$ di sertifikat (biasanya $k=2$); perbedaan tingkat kepercayaan 95% dan 99%.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian baku kalibrasi</em> ($u_{\text{cal}}$): hasil bagi ketidakpastian diperluas $U_{\text{sert}}$ oleh faktor cakupan $k_{\text{sert}}$ yang tercantum di sertifikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $u_{\text{cal}} = U_{\text{sert}} / k_{\text{sert}}$. Bila sertifikat hanya menulis '95%' tanpa $k$, gunakan $k=1{,}96$ (atau $k=2$ jika diasumsikan sesuai konvensi GUM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sertifikat blok ukur menyatakan $U=0{,}12\,\mu\text{m}$ dengan $k=2$; maka $u_{\text{cal}}=0{,}06\,\mu\text{m}$. Latihan: hitung $u_{\text{cal}}$ bila $U=0{,}004\,\text{mm}$ dengan $k=2{,}58$ (99%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur akreditasi KAN untuk laboratorium penerbit sertifikat.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam contoh anggaran ketidakpastian Bab 9 dan studi sertifikat Bab 11. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka $U$ sertifikat langsung sebagai $u_i$ tanpa membaginya dengan $k$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Rektangular (Seragam): Resolusi dan Batas Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah batas setengah-lebar $\pm a$ menjadi simpangan baku bila tidak ada informasi bentuk sebaran lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $u = a/\sqrt{3}$ untuk resolusi digital, batas MPE, dan toleransi suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Setengah-lebar $a$; pembagi $\sqrt{3}\approx 1{,}732$; derajat bebas efektif tak terhingga ($\nu=\infty$) bila batas pasti diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Distribusi rektangular</em>: model probabilitas datar di mana nilai sebenarnya memiliki peluang sama besar di seluruh rentang $[x-a, x+a]$ dan nol di luarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $u = \frac{a}{\sqrt{3}}$. Untuk resolusi total $d$, $a=d/2$ sehingga $u=\frac{d}{2\sqrt{3}}$. Untuk spesifikasi $\pm\text{MPE}$, $a=\text{MPE}$ sehingga $u=\frac{\text{MPE}}{\sqrt{3}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrometer memiliki MPE $\pm 2\,\mu\text{m}$ → $u_{\text{MPE}}=2/\sqrt{3}\approx 1{,}155\,\mu\text{m}$. Latihan: hitung $u$ untuk ruang inspeksi bersuhu $(20\pm 2)\,^{\circ}\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipilih bila tidak ada alasan fisik bahwa nilai lebih mungkin berada di tengah rentang.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus Tipe B yang paling sering dipakai dalam metrologi bengkel (Bab 9 &amp; 10). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara lebar penuh $2a$ dan setengah-lebar $a$ saat membagi $\sqrt{3}$.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Segitiga (Triangular) dan Distribusi U (Arcsine)</h3></summary>
  <p><strong>Catatan:</strong> Memilih distribusi Tipe B yang lebih realistis untuk efek tengah-dominan atau osilasi sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kapan memakai pembagi $\sqrt{6}$ (segitiga) dan $\sqrt{2}$ (arcsine/U).</p>
  <h4>Poin bahasan</h4><p>Distribusi segitiga ($u=a/\sqrt{6}$); distribusi U/arcsine ($u=a/\sqrt{2}$) untuk fluktuasi termal siklus kontrol AC.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Distribusi segitiga</em>: model simetris di $[-a,a]$ dengan puncak di tengah; <em>distribusi arcsine</em>: model untuk besaran berosilasi sinusoidal seperti suhu termostat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan pembagi untuk setengah-lebar $\pm a$: Normal $95\%$ ($/2$); Segitiga ($/\sqrt{6}\approx 2{,}449$); Rektangular ($/\sqrt{3}\approx 1{,}732$); Arcsine ($/\sqrt{2}\approx 1{,}414$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu ruang yang dikontrol AC berosilasi sinusoidal $\pm 1{,}0\,^{\circ}\text{C}$ memiliki $u_T = 1{,}0/\sqrt{2} = 0{,}707\,^{\circ}\text{C}$ (lebih besar dari rektangular $0{,}577\,^{\circ}\text{C}$). Latihan: hitung $u$ untuk efek setengah-lebar $a=0{,}012\,\text{mm}$ dengan distribusi segitiga.</p>
  <h4>Batas Cakupan</h4><p>Jangan mengganti rektangular ke segitiga tanpa alasan teknis bahwa nilai tengah lebih mungkin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel konversi Tipe B pada ringkasan anggaran ketidakpastian Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai distribusi segitiga semata-mata untuk memperkecil angka akhir ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Tipe A vs Tipe B Bukan 'Acak vs Sistematis'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahpahaman paling umum tentang klasifikasi ketidakpastian GUM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa pembagian Tipe A/B murni berdasarkan metode evaluasi, bukan asal fisik efek.</p>
  <h4>Poin bahasan</h4><p>Tipe A = evaluasi statistik dari seri data saat ini; Tipe B = evaluasi selain statistik (dokumen, spesifikasi, pengalaman terverifikasi).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Klasifikasi metode evaluasi</em>: konvensi JCGM 100:2008 yang menggantikan pembagian kuno 'galat acak vs sistematis' dalam penggabungan ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemahaman: suatu efek sistematis (misal bias kalibrasi) dievaluasi Tipe A jika ditaksir dari pengulangan kali ini, tetapi Tipe B jika dibaca dari sertifikat lama. Keduanya diperlakukan identik saat dikuadratkan menjadi $u_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: variasi pengulangan operator dari data <em>pooled</em> historis dimasukkan sebagai Tipe B jika tidak diukur ulang saat itu. Latihan: klasifikasikan 4 sumber berikut ke A atau B: resolusi, $s$ dari 5 bacaan, MPE katalog, sertifikat lab.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah fakta bahwa bias diketahui tetap wajib dikoreksi pada estimasi $y$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum menggabungkan A dan B pada Bab 5. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen Tipe B boleh diabaikan karena 'hanya perkiraan dokumen'.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Derajat Bebas Komponen Tipe B</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan $\nu_B = \infty$ dan kapan perlu estimasi terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan nilai derajat bebas $\nu_i$ untuk komponen Tipe B berdasarkan tingkat keandalan batas informasi.</p>
  <h4>Poin bahasan</h4><p>Rumus perkiraan Welch-Satterthwaite untuk Tipe B: $\nu_i \approx \frac{1}{2}\left(\frac{\Delta u(x_i)}{u(x_i)}\right)^{-2}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian relatif dari ketidakpastian</em> ($\Delta u/u$): perkiraan subjektif seberapa akurat nilai batas $a$ atau $u_i$ diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika batas pasti diketahui (misal resolusi digital), $\Delta u/u = 0 \Rightarrow \nu_i = \infty$. Jika batas hanya diperkirakan meleset $\pm 25\%$, maka $\nu_i = 0{,}5 / (0{,}25)^2 = 8$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perkiraan variasi suhu bengkel $\pm 2\,^{\circ}\text{C}$ yang diyakini meleset maksimal $20\%$ memberi $\nu_i = 0{,}5/(0{,}20)^2 = 12{,}5 \approx 12$. Latihan: hitung $\nu_i$ untuk perkiraan meleset $10\%$.</p>
  <h4>Batas Cakupan</h4><p>Untuk komponen kecil ($<10\%$ varians total), $\nu_i$ Tipe B umumnya tidak menggeser $k$ secara bermakna.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam perhitungan $\nu_{\text{eff}}$ pada Bab 6. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\nu_i = 0$ pada spreadsheet sehingga menyebabkan pembagian nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Propagasi Ketidakpastian: Kombinasi Jumlah, Selisih, dan Perkalian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum propagasi ketidakpastian GUM untuk menggabungkan banyak sumber input menjadi satu ketidakpastian baku gabungan $u_c(y)$.</p>
  <details>
  <summary><h3>A. Hukum Propagasi Ketidakpastian Umum (RSS)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan komponen independen secara akar jumlah kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dan menghitung $u_c(y)$ untuk model linier sederhana tanpa korelasi antar-input.</p>
  <h4>Poin bahasan</h4><p><em>Root Sum of Squares</em> (RSS); koefisien sensitivitas $c_i = \partial f/\partial x_i$; asumsi independensi input.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian baku gabungan</em> ($u_c(y)$): akar positif dari jumlah kuadrat kontribusi masing-masing komponen input $(c_i \cdot u(x_i))^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum independen: $u_c(y) = \sqrt{\sum_{i=1}^N \left(\frac{\partial f}{\partial x_i} u(x_i)\right)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua komponen independen $u_1=0{,}003\,\text{mm}$ dan $u_2=0{,}004\,\text{mm}$ menghasilkan $u_c=\sqrt{0{,}003^2+0{,}004^2}=0{,}005\,\text{mm}$ (bukan $0{,}007\,\text{mm}$). Latihan: hitung $u_c$ untuk $u_1=0{,}006$, $u_2=0{,}008$, $u_3=0{,}005\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat jika input tidak saling berkorelasi; kasus korelasi dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4><p>Inti seluruh Bab 5 dan kalkulasi anggaran Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan ketidakpastian baku secara linier ($u_1+u_2$) yang melebih-lebihkan ketidakpastian total.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Praktis Penjumlahan dan Pengurangan ($Y = X_1 \pm X_2$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketidakpastian gabungan untuk celah, tebal sisa, atau jumlah panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $u_c$ untuk operasi penjumlahan/pengurangan dengan koefisien sensitivitas $\pm 1$.</p>
  <h4>Poin bahasan</h4><p>Koefisien sensitivitas $c_1=1$, $c_2=\pm 1$; sifat varians selalu bertambah bahkan pada pengurangan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Celah (clearance)</em>: $C = D_{\text{lubang}} - d_{\text{poros}}$; meskipun nilai nominal dikurangi, variansnya tetap dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $u_c(Y) = \sqrt{u(X_1)^2 + u(X_2)^2}$. Jangan pernah mengurangi $u(X_1)^2 - u(X_2)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang $D=(50{,}040\pm 0{,}012)\,\text{mm}$ ($u_D=0{,}006$) dan poros $d=(49{,}990\pm 0{,}010)\,\text{mm}$ ($u_d=0{,}005$) memiliki celah $C=0{,}050\,\text{mm}$ dengan $u_c=\sqrt{0{,}006^2+0{,}005^2}=0{,}0078\,\text{mm}$. Latihan: hitung $U$ ($k=2$) untuk selisih panjang blok $100\,\text{mm}$ dan $40\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan seluruh besaran input memiliki satuan sama (semua mm atau semua $\mu\text{m}$).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada analisis perakitan dan celah suaian (Buku 26). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan ketidakpastian poros dari ketidakpastian lubang saat menghitung ketidakpastian celah.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Praktis Perkalian dan Pembagian ($Y = X_1 \cdot X_2$ atau $X_1/X_2$)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ketidakpastian relatif untuk luas, volume, kecepatan, dan kerapatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketidakpastian relatif $u_c(y)/|y|$ dan mengonversinya kembali ke satuan absolut.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian relatif tak berdimensi $u_r(x_i) = u(x_i)/|x_i|$; aturan penjumlahan kuadratik relatif.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian baku relatif</em> ($u_r$): rasio ketidakpastian baku terhadap nilai estimasi absolut, sering dinyatakan dalam persen (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $\frac{u_c(Y)}{|Y|} = \sqrt{\left(\frac{u(X_1)}{X_1}\right)^2 + \left(\frac{u(X_2)}{X_2}\right)^2}$. Lalu $u_c(Y) = |Y| \cdot u_r(Y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat panjang $p=(100{,}0\pm 0{,}2)\,\text{mm}$ ($u_p=0{,}1$) dan lebar $l=(50{,}0\pm 0{,}1)\,\text{mm}$ ($u_l=0{,}05$) memberi luas $A=5.000\,\text{mm}^2$; $u_r=\sqrt{(0{,}001)^2+(0{,}001)^2}=0{,}001414$, sehingga $u_c(A)=7{,}07\,\text{mm}^2$. Latihan: hitung $u_c$ volume silinder $V=\frac{\pi}{4}D^2 L$.</p>
  <h4>Batas Cakupan</h4><p>Untuk pangkat $X^m$, faktor $m$ masuk sebagai pengali: $m \cdot u_r(X)$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri dimensi dengan perhitungan massa/volume komponen teknik. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor kuadrat $m=2$ pada $D^2$ saat menghitung ketidakpastian luas lingkaran atau volume silinder.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien Sensitivitas ($c_i$) dan Analisis Dominansi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan turunan parsial untuk menemukan penyumbang terbesar dalam anggaran ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi varians persentase masing-masing sumber dan mengidentifikasi 1–2 sumber dominan.</p>
  <h4>Poin bahasan</h4><p>Turunan parsial $c_i=\partial f/\partial x_i$; indeks kontribusi $p_i = \frac{(c_i u_i)^2}{u_c^2}\times 100\%$; aturan 1:3.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kontribusi varians</em>: porsi persentase masing-masing sumber terhadap varians total $u_c^2$ yang menunjukkan ke mana perbaikan alat harus diarahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh model suhu: $c_T = \partial L_{20}/\partial T = -L \alpha$. Hitung $u_i(y)=|c_i|\cdot u(x_i)$ → kuadratkan → bagi dengan $u_c^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tiga sumber bernilai $u_1=0{,}010$, $u_2=0{,}002$, dan $u_3=0{,}001\,\text{mm}$, maka kontribusi varians sumber 1 mencapai $95{,}2\%$. Latihan: hitung porsi varians masing-masing untuk $u_1=0{,}008$ dan $u_2=0{,}006\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi sensitivitas numerik (beda hingga) dapat menggantikan turunan analitis untuk model rumit.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar prioritas investasi perbaikan alat ukur pada Bab 17. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Membeli mikrometer lebih mahal padahal kontribusi varians terbesar berasal dari suhu ruangan.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Korelasi Antar-Input (Kapan RSS Sederhana Meleset)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi praktis ketika dua pengukuran memakai acuan sama sehingga saling berkorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kasus korelasi positif (blok ukur sama) dan memahami dampak suku tambahan $2 c_1 c_2 u(x_1) u(x_2) r$.</p>
  <h4>Poin bahasan</h4><p>Koefisien korelasi $r(x_i,x_j) \in [-1,1]$; suku kovarians pada hukum propagasi GUM.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Korelasi input</em>: ketergantungan statistik antara dua besaran input akibat penggunaan standar kalibrasi, termometer, atau lingkungan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus dua input berkorelasi: $u_c^2(y)=c_1^2 u_1^2 + c_2^2 u_2^2 + 2 c_1 c_2 u_1 u_2 r$. Pada pengurangan dua panjang dengan termometer sama ($r\approx +1$), ketidakpastian suhu sebagian saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih dua dimensi terukur pada dua batang sejenis di suhu ruang yang sama cenderung memiliki korelasi tinggi sehingga efek bias suhu hilang pada selisihnya. Latihan: identifikasi satu kasus pengukuran selisih yang saling meniadakan bias.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks kovarians penuh multivariat (JCGM 102 / statistika lanjut).</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori propagasi Bab 5 sebelum masuk faktor cakupan Bab 6. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh pengukuran selalu independen padahal memakai standar kalibrasi yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ketidakpastian Diperluas ($U$), Faktor Cakupan ($k$), dan Welch-Satterthwaite</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah ketidakpastian baku gabungan $u_c$ menjadi interval pelaporan $U = k \cdot u_c$ yang sesuai tingkat kepercayaan.</p>
  <details>
  <summary><h3>A. Arti Faktor Cakupan $k$ dan Tingkat Kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa $k=2$ dipakai luas di industri dan kapan tidak tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan nilai $k=1$, $k=1{,}96$, $k=2$, dan $k=3$ dengan probabilitas cakupan distribusi normal.</p>
  <h4>Poin bahasan</h4><p>Hubungan $U = k \cdot u_c$; $k=1$ ($68{,}27\%$), $k=1{,}96$ ($95\%$), $k=2$ ($95{,}45\%$), $k=3$ ($99{,}73\%$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian diperluas</em> ($U$): besaran yang mendefinisikan interval di sekitar hasil pengukuran yang diharapkan mencakup sebagian besar distribusi nilai wajar <em>measurand</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $U = k \cdot u_c(y)$. Nilai $k=2$ valid jika distribusi output mendekati normal dan derajat bebas efektif cukup besar ($\nu_{\text{eff}} \ge 30$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u_c = 0{,}0045\,\text{mm}$ dengan $k=2$ menghasilkan $U = 0{,}0090\,\text{mm}$ ($pprox 95{,}45\%$). Latihan: tentukan $U$ untuk $99{,}73\%$ jika $u_c = 0{,}0025\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Distribusi non-normal ekstrem (satu rektangular dominan) perlu faktor cakupan khusus.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan hasil ukur di seluruh Bab 9–18. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menulis '$\pm 0{,}009$ mm' tanpa menyebutkan nilai $k$ atau tingkat kepercayaan.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Welch-Satterthwaite untuk Derajat Bebas Efektif ($\nu_{\text{eff}}$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derajat bebas gabungan ketika komponen Tipe A bernilai sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\nu_{\text{eff}}$ dari tabel anggaran ketidakpastian dan membaca faktor $t$ Student yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Persamaan Welch-Satterthwaite; pembulatan ke bawah (<em>truncate</em>) menjadi bilangan bulat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Derajat bebas efektif</em> ($\nu_{\text{eff}}$): ukuran kehandalan gabungan dari estimasi varians $u_c^2$ yang mempertimbangkan ukuran sampel komponen Tipe A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $\nu_{\text{eff}} = \frac{u_c^4(y)}{\sum_{i=1}^N \frac{u_i^4(y)}{\nu_i}}$. Lalu pilih $k = t_{0{,}9545}(\nu_{\text{eff}})$ (untuk $\approx 95{,}45\%$) atau $t_{0{,}95}(\nu_{\text{eff}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u_1=0{,}004$ ($\nu_1=4$) dan $u_2=0{,}003$ ($\nu_2=\infty$) memberi $u_c=0{,}005$, $\nu_{\text{eff}} = 0{,}005^4 / (0{,}004^4/4) = 9{,}76 \to 9$. Dari tabel $t$, $k_{95{,}45}(9) \approx 2{,}32$. Latihan: hitung $\nu_{\text{eff}}$ jika $u_1=0{,}003$ ($\nu_1=4$) dan $u_2=0{,}004$ ($\nu_2=\infty$).</p>
  <h4>Batas Cakupan</h4><p>Selalu bulatkan $\nu_{\text{eff}}$ ke bawah (konservatif) agar tingkat kepercayaan tidak diklaim lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran sampel Bab 3 dengan keamanan keputusan ISO 14253-1 di Bab 15. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Selalu memaksa memakai $k=2$ padahal $u_c$ didominasi pengulangan kecil $n=3$.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Distribusi Dominan Rektangular Mengubah $k$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa komponen resolusi tunggal yang sangat besar membuat distribusi output mendekati persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa faktor $k$ untuk distribusi rektangular murni pada $95\%$ adalah $1{,}65$, bukan $2{,}0$.</p>
  <h4>Poin bahasan</h4><p>Distribusi trapesium vs normal; $k=0{,}95\times\sqrt{3}=1{,}645$ untuk rektangular murni pada 95%.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dominansi komponen rektangular</em>: kondisi ketika satu sumber berdistribusi seragam menyumbang lebih dari $80\%$–$90\%$ total varians sehingga teorema limit pusat belum berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila satu sumber rektangular jauh mendominasi, tetap sebut asumsi distribusi secara transparan (beberapa industri tetap memakai $k=2$ sebagai angka konservatif aman).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur celah kasar $1\,\text{mm}$ dengan penggaris resolusi $1\,\text{mm}$ ($u=0{,}289\,\text{mm}$) memiliki sebaran datar, bukan lonceng normal. Latihan: bandingkan interval $k=1{,}65$ vs $k=2$ untuk $u=0{,}289\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo penuh JCGM 101.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah tafsir pada alat beresolusi kasar di bengkel. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan interval $k=2$ lebih lebar dari rentang fisik setengah-lebar $\pm a$ alat ukur tanpa penjelasan.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Pembulatan dan Angka Signifikan Sesuai GUM</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan cara menulis hasil akhir agar rapi, jujur, dan mudah dibaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membulatkan $U$ menjadi maksimal 2 angka signifikan dan menyamakan jumlah desimal $y$ dengan $U$.</p>
  <h4>Poin bahasan</h4><p>Maksimal 2 angka signifikan pada $U$; pembulatan ke atas (<em>round up</em>) konservatif pada $U$ bila diinginkan; penyelarasan tempat desimal $y$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kesesuaian tempat desimal</em>: aturan bahwa digit terakhir hasil ukur $y$ harus berada pada posisi desimal yang sama dengan digit terakhir $U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung seluruh proses dengan presisi penuh (tanpa pembulatan tengah) → bulatkan $U$ ke 2 angka signifikan → bulatkan $y$ mengikuti posisi desimal $U$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil mentah $y=25{,}01342\,\text{mm}$ dan $U=0{,}00837\,\text{mm}$ dilaporkan sebagai $(25{,}0134 \pm 0{,}0084)\,\text{mm}$ (atau $25{,}013 \pm 0{,}008$ untuk 1 angka signifikan). Latihan: rapikan $y=12{,}45678$ dengan $U=0{,}02431$.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh membulatkan komponen antara di dalam tabel anggaran ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan standar tata tulis laporan Bab 11 &amp; 18. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menulis $y=25{,}01342 \pm 0{,}01\,\text{mm}$ (digit desimal tidak sejajar dan terlalu banyak digit palsu).</p>
  </details>
  <details>
  <summary><h3>E. Contoh Lengkap Dari Data Mentah Hingga Pernyataan $y \pm U$</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh langkah Bab 3–6 pada satu kasus pengukuran tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi alur penuh dari 5 pembacaan mikrometer hingga laporan final terkoreksi.</p>
  <h4>Poin bahasan</h4><p>Alur 6 langkah GUM: model → Tipe A → Tipe B → $u_c$ → $\nu_{\text{eff}}$ &amp; $k$ → pembulatan $y\pm U$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pernyataan hasil lengkap</em>: satu kalimat atau baris laporan yang memuat estimasi, ketidakpastian diperluas, satuan, nilai $k$, dan tingkat kepercayaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: 5 bacaan memberi $\bar{x}=20{,}014\,\text{mm}$, $s=0{,}003\,\text{mm}$ ($u_A=0{,}00134\,\text{mm}$, $\nu=4$); resolusi $0{,}001\,\text{mm}$ ($u_{\text{res}}=0{,}00029\,\text{mm}$); sertifikat $U=0{,}002\,\text{mm}$ ($k=2$, $u_{\text{cal}}=0{,}0010\,\text{mm}$). Maka $u_c=\sqrt{0{,}00134^2+0{,}00029^2+0{,}0010^2}=0{,}00170\,\text{mm}$, $\nu_{\text{eff}}=0{,}00170^4/(0{,}00134^4/4)=10{,}3\to 10$, $k=2{,}28$, $U=0{,}0039\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil akhir: $(20{,}0140 \pm 0{,}0039)\,\text{mm}$ ($k=2{,}28$, $\approx 95{,}45\%$). Latihan: ulangi perhitungan jika $s$ turun menjadi $0{,}001\,\text{mm}$ dan amati kenaikan $\nu_{\text{eff}}$.</p>
  <h4>Batas Cakupan</h4><p>Faktor suhu diabaikan pada contoh cepat ini; dimasukkan penuh pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemanasan langsung menuju format tabel anggaran lengkap Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $u_A=0{,}00134$ menjadi $0{,}001$ sebelum dikuadratkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Menyusun Anggaran Ketidakpastian (Uncertainty Budget) di Spreadsheet</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan seluruh teori Bab 3–6 ke dalam format tabel anggaran ketidakpastian baku 8 kolom yang mudah diaudit.</p>
  <details>
  <summary><h3>A. Anatomi Tabel Anggaran Ketidakpastian Standar</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan kolom wajib sesuai praktik laboratorium terakreditasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun template tabel 8 kolom yang lengkap dan dapat diuji ulang.</p>
  <h4>Poin bahasan</h4><p>Kolom: Simbol, Sumber, Nilai/Batas, Distribusi, Pembagi, $u(x_i)$, $c_i$, $u_i(y)$, $\nu_i$, % Varians.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Uncertainty budget</em>: tabel terstruktur yang mendokumentasikan seluruh sumber ketidakpastian beserta kontribusinya terhadap $u_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun formula otomatis di Excel/Sheets tanpa mengetik ulang angka hasil antara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu baris resolusi kaliper <code>0,01 mm | Rektangular | 3,464 | 0,00289 | 1 | 0,00289 | inf</code>. Latihan: tambahkan baris sertifikat dan suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman Python/MATLAB otomatis.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada tiga studi kasus Bab 9–10. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan pembagi distribusi di dalam rumus sel sehingga auditor kesulitan memverifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Perhitungan Ganda (Double Counting)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar satu sumber fisik tidak masuk dua kali ke dalam tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring duplikasi antara MPE pabrik, bias kalibrasi, dan pengulangan.</p>
  <h4>Poin bahasan</h4><p>Hubungan resolusi vs repeatability; MPE vs hasil sertifikat kalibrasi terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Double counting</em>: memasukkan dua komponen yang sebenarnya berasal dari mekanisme fisik yang sama sehingga membesarkan $U$ secara artifisial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan saring: jika data kalibrasi aktual tersedia, pakai $u_{\text{cal}}$ dan biasnya; jangan menambah seluruh MPE lagi kecuali untuk memperhitungkan <em>drift</em> antar-kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan resolusi $0{,}01\,\text{mm}$ ketika pembacaan pengulangan alat beresolusi $0{,}01\,\text{mm}$ sudah menunjukkan sebaran $s=0{,}015\,\text{mm}$ umumnya diizinkan hanya bila dipilih nilai maksimum/kehati-hatian. Latihan: audit tabel 6 baris dan tandai potensi duplikasi.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan aturan konservatif harus didokumentasikan eksplisit.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan keputusan zona ragu ISO 14253-1 di Bab 15. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh MPE katalog sekaligus ketidakpastian sertifikat tanpa penjelasan.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Konsistensi Satuan (mm vs µm)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan skala faktor 1.000 pada tabel anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyeragamkan seluruh kolom $u(x_i)$ ke satu satuan target sebelum dikuadratkan.</p>
  <h4>Poin bahasan</h4><p>Konversi $1\,\text{mm}=1.000\,\mu\text{m}$; penyesuaian satuan koefisien sensitivitas $c_i$ (contoh: $\mu\text{m}/^{\circ}\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Homogenitas dimensi</em>: syarat wajib bahwa seluruh suku $c_i \cdot u(x_i)$ memiliki satuan identik dengan besaran output $Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: kalikan satuan $c_i$ dengan satuan $u(x_i)$ pada setiap baris. Bila output dalam $\mu\text{m}$, seluruh $u_i(y)$ wajib dalam $\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $c_T = 100\,\text{mm} \times 11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1} = 1{,}15\,\mu\text{m}/^{\circ}\text{C}$; jika $u_T = 1{,}15\,^{\circ}\text{C}$, kontribusinya $1{,}32\,\mu\text{m}$. Latihan: konversi anggaran campuran mm dan $\mu\text{m}$ ke $\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem satuan imperial inci/mikroinci.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung paling sering pada anggaran suhu Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kuadrat $0{,}002\,\text{mm}$ dengan $1{,}5\,\mu\text{m}$ langsung dalam satu kolom.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Rumus Spreadsheet dengan Uji Sensitivitas Nol</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kesalahan tautan sel pada template kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji 'nolkan semua kecuali satu' untuk memvalidasi setiap baris.</p>
  <h4>Poin bahasan</h4><p>Uji satu-komponen ($u_c$ harus sama persis dengan $|c_i|u_i$); proteksi sel rumus; catatan versi template.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Smoke test spreadsheet</em>: prosedur verifikasi cepat dengan mengisolasi satu baris untuk memastikan formula akhir responsif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan 3 tes: (1) nolkan semua sumber kecuali satu, cek $u_c=|u_i(y)|$; (2) kalikan semua input dengan 2, cek $u_c$ berlipat 2; (3) cek jumlah % varians tepat $100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan tanda kutip pada fungsi pembagi $\sqrt{3}$ langsung terdeteksi saat % varians tidak berjumlah $100\%$. Latihan: buat tiga pemeriksaan otomatis <code>SUM(%)=100%</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan validasi sistem perangkat lunak terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan lembar kerja yang dipakai berulang di laboratorium. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai template Excel lama dari rekan kerja tanpa pernah menguji ulang rumusnya.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Ringkasan Eksekutif Grafik Pareto Kontribusi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tabel angka menjadi grafik batang aksi perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat diagram batang % kontribusi varians untuk memandu prioritas peningkatan ketelitian.</p>
  <h4>Poin bahasan</h4><p>Pengurutan kontribusi varians terbesar ke terkecil; batas ambang signifikan ($>5\%$ varians).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pareto ketidakpastian</em>: visualisasi urutan sumber penyumbang varians terbesar agar sumber daya perbaikan fokus pada 1–2 faktor utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>% Varians = (u_i(y)^2 / u_c^2) * 100%</code> → urutkan menurun → buat grafik batang → tetapkan aksi hanya untuk penyumbang $\ge 10\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suhu menyumbang $78\%$ varians, menambah kalibrasi mikrometer hanya menurunkan $U$ kurang dari $2\%$. Latihan: urutkan 5 sumber dan pilih 1 aksi perbaikan paling hemat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas SPC proses manufaktur.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis teknis dengan keputusan manajemen biaya Bab 17. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menekan semua komponen kecil secara bersamaan sementara sumber dominan dibiarkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus Anggaran: Pengukuran dengan Kaliper Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan tabel anggaran lengkap pada alat ukur paling umum di bengkel, yaitu kaliper digital resolusi 0,01 mm.</p>
  <details>
  <summary><h3>A. Definisi Tugas dan Spesifikasi Kaliper 0–150 mm</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter tugas ukur tebal blok baja nominal 50 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan seluruh data spesifikasi yang dibutuhkan sebelum menghitung.</p>
  <h4>Poin bahasan</h4><p>Resolusi $0{,}01\,\text{mm}$; MPE $\pm 0{,}02\,\text{mm}$ ($\le 100\,\text{mm}$); suhu bengkel $(25\pm 3)\,^{\circ}\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kondisi batas studi kasus</em>: objek baja karbon panjang $50\,\text{mm}$ diukur di bengkel non-AC dengan kaliper digital terkalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat: data pengulangan $n=5$, resolusi, sertifikat kalibrasi, efek suhu diferensial, dan estimasi kelonggaran/Abbe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 bacaan $50{,}02; 50{,}03; 50{,}02; 50{,}04; 50{,}03\,\text{mm}$ memberi $\bar{x}=50{,}028\,\text{mm}$ dan $s=0{,}00837\,\text{mm}$. Latihan: identifikasi parameter mana yang berpotensi berubah bila mengukur benda 120 mm.</p>
  <h4>Batas Cakupan</h4><p>Bentuk rahang dalam dan pengukur kedalaman memiliki aturan berbeda (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip kaliper bengkel (Buku 22) ke analisis numerik. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan akurasi kaliper sama dengan resolusi layarnya ($0{,}01\,\text{mm}$).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Setiap Baris Kontribusi (A &amp; B)</h3></summary>
  <p><strong>Catatan:</strong> Mengisi nilai numerik setiap sumber ketidakpastian secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $u_A$, $u_{\text{res}}$, $u_{\text{cal}}$, dan $u_T$ dengan satuan $\mu\text{m}$.</p>
  <h4>Poin bahasan</h4><p>Komponen: $u_A = 8{,}37/\sqrt{5} = 3{,}74\,\mu\text{m}$; $u_{\text{res}} = 10/(2\sqrt{3}) = 2{,}89\,\mu\text{m}$; $u_{\text{cal}} = 12/2 = 6{,}00\,\mu\text{m}$; $u_T$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kontribusi suhu diferensial</em>: pada contoh kaliper baja terhadap benda baja, $\Delta\alpha$ kecil sehingga efek dominan berasal dari ketidakpastian beda suhu benda dan alat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: bila beda suhu benda–alat $\pm 2\,^{\circ}\text{C}$, $u_{\Delta T} = 50\cdot 11{,}5\times 10^{-3}\cdot 2/\sqrt{3} = 0{,}66\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggabungan empat komponen memberi $u_c = \sqrt{3{,}74^2+2{,}89^2+6{,}00^2+0{,}66^2} = 7{,}67\,\mu\text{m}$. Latihan: ganti benda menjadi aluminium ($\Delta\alpha=11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1}$) dan hitung kenaikan $u_T$.</p>
  <h4>Batas Cakupan</h4><p>Faktor bentuk benda dianggap ideal pada contoh dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan faktor cakupan $k$ di Subbab C. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen sertifikat kalibrasi karena merasa kaliper masih baru.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan $u_c$, $\nu_{\text{eff}}$, dan Pelaporan $U$</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan akhir kaliper digital dengan pembulatan resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\nu_{\text{eff}}$ dan memilih faktor $k$ yang tepat.</p>
  <h4>Poin bahasan</h4><p>Uji Welch-Satterthwaite: hanya $u_A$ yang memiliki $\nu=4$; komponen lain $\nu=\infty$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pelaporan final kaliper</em>: hasil akhir yang menyatakan estimasi dan ketidakpastian diperluas dalam satuan milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: $\nu_{\text{eff}} = 7{,}67^4 / (3{,}74^4/4) = 3.461 / 48{,}9 = 70{,}8 \to 70$, sehingga $k \approx 2{,}00$ dan $U = 15{,}3\,\mu\text{m} \approx 0{,}015\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan final: $(50{,}028 \pm 0{,}015)\,\text{mm}$ ($k=2$, tingkat kepercayaan $\approx 95{,}45\%$). Latihan: bandingkan dengan $U$ bila hanya memakai MPE $\pm 0{,}02\,\text{mm}$ sebagai batas kasar.</p>
  <h4>Batas Cakupan</h4><p>Contoh khusus benda 50 mm; untuk rentang penuh 150 mm, MPE meningkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur perbandingan terhadap mikrometer pada Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kaliper ini untuk menerima toleransi poros $\pm 0{,}010\,\text{mm}$.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Rasio Kemampuan Ukur (TUR / $U$ vs Toleransi)</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah kaliper cukup mumpuni untuk toleransi gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rasio ketidakpastian terhadap setengah toleransi ($U/T_{\text{setengah}}$).</p>
  <h4>Poin bahasan</h4><p>Aturan praktis metrologi: rasio $U$ terhadap setengah toleransi idealnya $\le 1:4$ (TUR $\ge 4$), minimal $1:3$ di industri.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Test Uncertainty Ratio</em> (TUR): perbandingan antara setengah-rentang toleransi spesifikasi terhadap ketidakpastian diperluas $U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $\text{TUR} = \frac{\text{USL}-\text{LSL}}{2U}$. Jika toleransi $\pm 0{,}10\,\text{mm}$ dan $U=0{,}015\,\text{mm}$, maka $\text{TUR}=6{,}67$ (layak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk toleransi $\pm 0{,}02\,\text{mm}$, $\text{TUR}=0{,}02/0{,}015=1{,}33$ — kaliper TIDAK layak dan harus diganti mikrometer! Latihan: tentukan toleransi simetris terkecil yang aman diukur kaliper ini dengan target $\text{TUR}\ge 4$.</p>
  <h4>Batas Cakupan</h4><p>Aturan rasio 4:1 adalah pedoman praktis; keputusan resmi tetap memakai ISO 14253-1 (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Langsung menghubungkan pemilihan alat (Buku 22) dengan keputusan lulus-tolak (Bab 15). Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Melihat angka resolusi $0{,}01\,\text{mm}$ lalu langsung menyimpulkan kaliper cukup untuk toleransi $\pm 0{,}02\,\text{mm}$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Cepat Pengukuran Kaliper</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pedoman praktis bagi inspektur lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan 5 pemeriksaan singkat sebelum mencatat hasil ukur kaliper.</p>
  <h4>Poin bahasan</h4><p>Cek nol, kelurusan rahang, kebersihan benda, suhu pegang tangan, dan status label kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cek pra-ukur</em>: verifikasi fisik 30 detik untuk mencegah kesalahan kasar yang tidak tertangkap rumus ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: bersihkan muka ukur → rapatkan rahang cek celah cahaya &amp; angka <code>0,00</code> → pastikan label kalibrasi aktif → ukur tanpa memiringkan rahang → catat suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kotoran geram setebal $0{,}05\,\text{mm}$ pada rahang merusak seluruh anggaran ketidakpastian yang sudah dihitung susah payah. Latihan: buat kartu cek laminasi 5 baris untuk stasiun inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi berkala laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum naik kelas ke mikrometer di Bab 9. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan kaliper di atas benda panas atau dekat serpihan logam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Anggaran: Pengukuran dengan Mikrometer Luar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan mengapa mikrometer menghasilkan ketidakpastian jauh lebih kecil dan kapan suhu menjadi penyumbang utama.</p>
  <details>
  <summary><h3>A. Spesifikasi Mikrometer Luar 25–50 mm</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan input untuk pengukuran poros baja presisi diameter nominal 30 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan spesifikasi resolusi dan MPE mikrometer terhadap kaliper.</p>
  <h4>Poin bahasan</h4><p>Resolusi $0{,}001\,\text{mm}$ ($1\,\mu\text{m}$); MPE $\pm 2\,\mu\text{m}$; <em>ratchet stop</em> untuk gaya ukur konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Batas ketelitian mikrometer</em>: instrumen ulir presisi yang dirancang untuk toleransi sempit (umumnya IT6–IT8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil 5 pengamatan menggunakan <em>ratchet stop</em> tiga klik pada suhu ruang $(20{,}5\pm 1{,}0)\,^{\circ}\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 bacaan memberi $\bar{x}=30{,}0042\,\text{mm}$ dan $s=0{,}0013\,\text{mm}$ ($1{,}3\,\mu\text{m}$). Latihan: sebutkan dua alasan mekanis mengapa mikrometer lebih presisi daripada kaliper.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran lubang menggunakan mikrometer dalam tidak dicakup di contoh ini.</p>
  <h4>Keterkaitan</h4><p>Perbandingan langsung terhadap Bab 8. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memutar thimble langsung tanpa ratchet sehingga gaya tekan berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Anggaran Mikrometer di Ruang Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seluruh kontribusi termasuk suhu, paralelisme anvil, dan sertifikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun anggaran lengkap 6 baris dalam satuan $\mu\text{m}$.</p>
  <h4>Poin bahasan</h4><p>Komponen: $u_A=0{,}58\,\mu\text{m}$, $u_{\text{res}}=0{,}29\,\mu\text{m}$, $u_{\text{cal}}=0{,}80\,\mu\text{m}$, $u_{\text{flat}}=0{,}35\,\mu\text{m}$, $u_T=0{,}40\,\mu\text{m}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian paralelisme</em>: kontribusi kesalahan geometri dua permukaan anvil mikrometer terhadap sumbu ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan: $u_c=\sqrt{0{,}58^2+0{,}29^2+0{,}80^2+0{,}35^2+0{,}40^2}=1{,}16\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\nu_{\text{eff}}=64\to k=2$, diperoleh $U=2{,}32\,\mu\text{m}\approx 0{,}0023\,\text{mm}$. Latihan: hitung porsi varians $u_{\text{cal}}$ terhadap $u_c^2$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi poros berbentuk silinder ideal tanpa ovality.</p>
  <h4>Keterkaitan</h4><p>Membuktikan penurunan $U$ sekitar 6,5 kali dibanding kaliper (Bab 8). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memegang rangka mikrometer langsung dengan tangan telanjang terlalu lama tanpa pelindung panas.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Efek Panas Tangan pada Rangka Mikrometer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perpindahan panas tubuh menggeser pembacaan mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi deviasi suhu saat rangka mikrometer naik $+2\,^{\circ}\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Koefisien muai rangka baja $\alpha\approx 11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1}$; pelat isolator panas pada rangka.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Thermal drift tangan</em>: pemuaian perlahan rangka mikrometer akibat konduksi panas telapak tangan selama sesi inspeksi panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: pada rentang 50 mm dan $\Delta T=+2\,^{\circ}\text{C}$, pemuaian $\Delta L=50\times 11{,}5\times 10^{-6}\times 2=1{,}15\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deviasi $+1{,}15\,\mu\text{m}$ sudah sebesar seluruh $u_c$ mikrometer itu sendiri! Latihan: sarankan dua prosedur untuk menekan efek panas tangan di bengkel.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan transien konduksi panas berada pada Termodinamika/Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pentingnya duduk mikrometer (<em>stand</em>) di ruang kalibrasi (Buku 24). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengukur 20 poros berturut-turut sambil menggenggam erat bagian logam rangka.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Kelayakan Mikrometer untuk Toleransi IT6</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil $U=2{,}3\,\mu\text{m}$ ke kelas toleransi ISO 286.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah mikrometer layak untuk poros $\varnothing 30\,\text{h6}$ ($0 / -13\,\mu\text{m}$).</p>
  <h4>Poin bahasan</h4><p>Setengah toleransi $\varnothing 30\,\text{h6}$ adalah $6{,}5\,\mu\text{m}$; hitung rasio $\text{TUR}=6{,}5/2{,}32=2{,}80$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Batas kelayakan presisi</em>: kondisi ketika instrumen masih dapat digunakan dengan aturan <em>guard band</em> ketat (TUR sekitar 2,8–3) namun mulai memakan zona penerimaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: untuk $\varnothing 30\,\text{h7}$ ($0/-21\,\mu\text{m}$), setengah toleransi $10{,}5\,\mu\text{m}$ memberi $\text{TUR}=4{,}53$ (sangat aman).</p>
  <h4>Contoh &amp; latihan</h4><p>Kesimpulan: pada $\text{h6}$, mikrometer masih bisa dipakai dengan <em>guard band</em> ISO 14253-1 (Bab 15), tetapi inspektur harus waspada terhadap penolakan palsu. Latihan: hitung lebar zona penerimaan tersisa pada $\text{h6}$.</p>
  <h4>Batas Cakupan</h4><p>Tabel lengkap kelas IT berada pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi langsung ke aturan keputusan ISO 14253-1. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua toleransi poros dapat diperiksa mikrometer luar tanpa cek TUR.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Kaliper vs Mikrometer</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan temuan Bab 8 dan Bab 9 dalam satu matriks keputusan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih alat berdasarkan toleransi, ukuran, dan biaya inspeksi.</p>
  <h4>Poin bahasan</h4><p>Tabel: resolusi, MPE tipikal, $U$ ($k=2$), dan toleransi simetris minimum untuk $\text{TUR}\ge 4$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Matriks pemilihan berbasis ketidakpastian</em>: aturan pengadaan dan alokasi alat ukur berdasarkan bukti numerik $U$, bukan kebiasaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaliper: $U\approx 15\,\mu\text{m}$, ideal untuk toleransi $\ge \pm 0{,}06\,\text{mm}$. Mikrometer: $U\approx 2{,}3\,\mu\text{m}$, ideal untuk toleransi $\ge \pm 0{,}010\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari mikrometer ke kaliper untuk toleransi kasar $\pm 0{,}5\,\text{mm}$ menghemat waktu inspeksi tanpa mengorbankan risiko. Latihan: pilihkan alat untuk tiga gambar teknik berbeda.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup komparator/blok ukur (Buku 24) atau CMM (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menutup blok studi kasus alat bengkel sebelum masuk keterlacakan &amp; sertifikat (Bab 10–11). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai mikrometer untuk mengukur semua dimensi kasar yang sebenarnya cukup dengan kaliper.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Keterlacakan Metrologi (Traceability) dan Piramida Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa angka ukur di pabrik hanya dapat dipercaya jika terhubung dalam rantai tak terputus ke definisi meter SI.</p>
  <details>
  <summary><h3>A. Konsep Rantai Keterlacakan Tak Terputus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alur kalibrasi dari lantai pabrik hingga standar primer SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan piramida keterlacakan panjang dan menjelaskan naiknya $U$ di tiap tingkat.</p>
  <h4>Poin bahasan</h4><p>Rantai: BIPM (meter SI) → NMI (SNSU-BSN/NPL/NIST) → Lab terakreditasi KAN → Standar kerja pabrik → Alat bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Keterlacakan metrologi</em>: sifat hasil pengukuran yang dapat dihubungkan ke acuan nasional/internasional melalui rantai kalibrasi terdokumentasi dan tak terputus, masing-masing menyumbang ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip emas: setiap anak tangga menaikkan $U$ (umumnya faktor 2–4) sehingga acuan kalibrasi harus selalu lebih teliti daripada alat yang dikalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok ukur Grade K (interferometri) → Grade 0 (lab) → Grade 1/2 (pabrik) → mikrometer bengkel. Latihan: susun 4 tingkat rantai keterlacakan untuk kaliper di lini produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur interferometri optik teknis (milik Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembacaan sertifikat kalibrasi Bab 11. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'pernah dikalibrasi pabrik' sudah cukup tanpa jejak rantai acuan dan $U$.</p>
  </details>
  <details>
  <summary><h3>B. Peran Komite Akreditasi Nasional (KAN) dan ISO/IEC 17025</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalibrasi internal rutin dari sertifikat laboratorium terakreditasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi logo akreditasi dan lingkup CMC (<em>Calibration and Measurement Capability</em>) laboratorium.</p>
  <h4>Poin bahasan</h4><p>Peran ISO/IEC 17025:2017; pentingnya memeriksa lingkup akreditasi (rentang ukuran dan nilai CMC terkecil).</p>
  <h4>Definisi &amp; notasi</h4><p><em>CMC</em>: ketidakpastian pengukuran terkecil yang secara resmi dapat dicapai oleh suatu laboratorium terakreditasi dalam kondisi normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek vendor: pastikan nama lab terdaftar di direktori KAN → cek apakah alat dan rentang ukur masuk lingkup → bandingkan CMC terhadap kebutuhan TUR pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laboratorium yang terakreditasi untuk blok ukur 0–100 mm belum tentu terakreditasi untuk CMM 1.000 mm. Latihan: periksa tiga poin wajib saat menerima sertifikat vendor baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses audit internal ISO 9001 menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Melindungi perusahaan dari temuan audit kualitas pelanggan otomotif/kedirgantaraan. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menerima sertifikat berlogo akreditasi tanpa mengecek apakah rentang ukur alat tercantum di lampiran lingkup.</p>
  </details>
  <details>
  <summary><h3>C. Memilih Interval Kalibrasi Berdasarkan Bukti Drift</h3></summary>
  <p><strong>Catatan:</strong> Mengganti aturan kaku 'setahun sekali' dengan evaluasi kestabilan aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua kriteria dasar untuk memperpanjang atau memperpendek interval kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Frekuensi pemakaian, lingkungan kerja, riwayat <em>drift</em> antar-kalibrasi, dan konsekuensi jika alat meleset.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Drift kalibrasi</em>: pergeseran bertahap bias instrumen dari waktu ke waktu akibat keausan ulir, pegas, atau suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: periksa hasil <em>as-found</em> (sebelum penyetelan) 3 kali beruntun; jika selalu dalam batas aman, interval dapat dipertimbangkan diperpanjang; bila pernah meleset, perpendek segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaliper yang dipakai 3 shift di bengkel basah mungkin perlu kalibrasi tiap 6 bulan, sedangkan blok ukur Grade 0 di lemari AC cukup tiap 24 bulan. Latihan: usulkan interval awal untuk tiga alat dengan beban pakai berbeda.</p>
  <h4>Batas Cakupan</h4><p>Metode statistik optimalisasi interval lanjut berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keterlacakan dengan manajemen perawatan alat ukur. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca hasil <em>as-left</em> setelah disetel sehingga tidak pernah tahu apakah alat sempat meleset di produksi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Antara (Intermediate Check) di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kerusakan alat lebih dini di antara dua jadwal kalibrasi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang cek antara mingguan sederhana memakai blok ukur kerja.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kalibrasi penuh vs cek antara (<em>verification</em>); penggunaan 1–2 titik cek dan batas kendali sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Intermediate check</em>: pemeriksaan cepat menggunakan artefak stabil untuk meyakinkan bahwa alat belum mengalami lonjakan bias di antara jadwal kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ukur blok ukur $25{,}000\,\text{mm}$ tiap Senin → catat di log → bila selisih melebihi batas kendali, karantina alat dan tarik produk sejak cek terakhir yang baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrometer jatuh ke lantai pada Rabu langsung diketahui meleset $+0{,}04\,\text{mm}$ melalui cek antara sebelum ratusan poros ditolak. Latihan: tentukan batas peringatan untuk cek antara kaliper.</p>
  <h4>Batas Cakupan</h4><p>Cek antara tidak menggantikan sertifikat kalibrasi resmi.</p>
  <h4>Keterkaitan</h4><p>Mengurangi risiko penarikan massal (<em>recall</em>) produk tidak sesuai. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menunggu jadwal kalibrasi tahunan setelah sebuah alat ukur pernah terjatuh.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Alat di Luar Toleransi (Out-of-Tolerance)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola dampak produk yang sudah terlanjur lolos saat alat ditemukan meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan alur analisis dampak (<em>impact assessment</em>) sesuai standar mutu.</p>
  <h4>Poin bahasan</h4><p>Langkah: karantina alat → catat data <em>as-found</em> → identifikasi periode sejak cek baik terakhir → evaluasi produk terdampak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Laporan OOT (Out-of-Tolerance)</em>: dokumen resmi yang mencatat besar penyimpangan alat dan status evaluasi risiko terhadap produk yang pernah diukur dengannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas: periksa produk dengan nilai ukur yang dekat dengan batas spesifikasi (jarak kurang dari besarnya OOT + $U$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaliper meleset $+0{,}05\,\text{mm}$ ditemukan saat kalibrasi; semua lot poros yang dulu terukur dalam jarak $0{,}05\,\text{mm}$ dari batas bawah wajib diperiksa ulang. Latihan: buat diagram alir 5 kotak penanganan OOT.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum/kontrak klaim pelanggan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sistem keterlacakan menuju audit sertifikat Bab 11. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetel ulang alat yang meleset tanpa mencatat nilai <em>as-found</em> terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Membaca dan Mengaudit Sertifikat Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah isi sertifikat kalibrasi baris demi baris agar inspektur tidak sekadar menyimpannya di map.</p>
  <details>
  <summary><h3>A. Elemen Wajib dalam Sertifikat Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali identitas alat, kondisi lingkungan, tanggal, hasil, dan pernyataan ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelengkapan 8 elemen wajib sertifikat kalibrasi sesuai ISO/IEC 17025.</p>
  <h4>Poin bahasan</h4><p>Nomor seri, tanggal kalibrasi, suhu/kelembapan, acuan standar, tabel <em>as-found/as-left</em>, koreksi, nilai $U$ &amp; $k$, serta tanda tangan teknis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sertifikat tanpa $U$</em>: dokumen kalibrasi yang tidak lengkap secara metrologis karena tidak memungkinkan perhitungan rantai keterlacakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 8 titik sebelum meloloskan pembayaran faktur kalibrasi vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sertifikat yang hanya menulis 'PASS' tanpa tabel angka koreksi dan $U$ tidak dapat dipakai menghitung anggaran ketidakpastian. Latihan: audit sampel sertifikat dan tandai tiga kelemahan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi ekspor-impor alat ukur.</p>
  <h4>Keterkaitan</h4><p>Memastikan data $u_{\text{cal}}$ Bab 4A sahih dan akurat. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan sertifikat dalam map arsip tanpa pernah menyalin bias/koreksi ke stasiun kerja.</p>
  </details>
  <details>
  <summary><h3>B. Menerapkan Koreksi Bias dari Tabel Sertifikat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menggunakan angka penyimpangan sertifikat pada pembacaan harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai terkoreksi dan tahu kapan koreksi boleh diabaikan atau dimasukkan.</p>
  <h4>Poin bahasan</h4><p>Rumus $L_{\text{terkoreksi}} = L_{\text{baca}} - \text{bias}$; pilihan koreksi penuh vs batas aman.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Bias tersertifikasi</em>: selisih sistematis antara penunjukan alat dan standar acuan yang tercatat pada sertifikat kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila koreksi $|b|$ lebih besar dari $U_{\text{cal}}$, wajib diterapkan pada hasil ukur. Bila tidak dikoreksi di bengkel, masukkan $|b|$ secara konservatif ke evaluasi ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok ukur $25{,}0000\,\text{mm}$ memiliki penyimpangan $+0{,}15\,\mu\text{m}$; panjang aktual yang dipakai untuk kalibrasi pembanding adalah $25{,}00015\,\text{mm}$. Latihan: hitung nilai aktual poros jika kaliper membaca $40{,}03\,\text{mm}$ dan bias sertifikatnya $+0{,}02\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan perangkat lunak kompensasi internal CMM (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk mengurangi bias sistematis di Bab 1B. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda (menambahkan bias positif bukannya mengurangkannya).</p>
  </details>
  <details>
  <summary><h3>C. Memahami Perbedaan As-Found dan As-Left</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti kedua kolom tersebut bagi evaluasi risiko masa lalu dan kinerja ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan <em>as-found</em> untuk analisis OOT dan <em>as-left</em> untuk pemakaian selanjutnya.</p>
  <h4>Poin bahasan</h4><p><em>As-found</em> (kondisi sebelum diservis/disetel); <em>as-left</em> (kondisi setelah penyetelan/verifikasi akhir).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Jejak kestabilan</em>: perbandingan antara <em>as-left</em> tahun lalu dan <em>as-found</em> tahun ini yang mengukur besarnya <em>drift</em> aktual selama satu periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus drift: $\text{drift} = \text{bias}_{\text{as-found}, t} - \text{bias}_{\text{as-left}, t-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alat ber-<em>as-left</em> $+0{,}002\,\text{mm}$ tahun lalu lalu terbaca <em>as-found</em> $+0{,}014\,\text{mm}$ tahun ini menunjukkan drift $+0{,}012\,\text{mm}/\text{tahun}$. Latihan: hitung laju drift tahunan bila interval kalibrasi 6 bulan.</p>
  <h4>Batas Cakupan</h4><p>Jika tidak ada penyetelan, <em>as-left</em> sama dengan <em>as-found</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sertifikat dengan penetapan interval kalibrasi Bab 10C. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap vendor otomatis menyediakan data <em>as-found</em> padahal harus diminta saat PO.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan Pernyataan Kesesuaian (Statement of Conformity)</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan keputusan yang dipakai laboratorium saat mencap 'LULUS'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan apakah laboratorium memakai <em>simple acceptance</em> atau <em>guard band</em> ISO 14253-1.</p>
  <h4>Poin bahasan</h4><p>Kewajiban mencantumkan aturan keputusan pada sertifikat ISO/IEC 17025; risiko penerimaan palsu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Aturan keputusan</em>: aturan tertulis yang menjelaskan bagaimana ketidakpastian pengukuran diperhitungkan saat menyatakan kesesuaian terhadap spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa catatan kaki sertifikat: bila tidak jelas, anggap laboratorium belum menerapkan <em>guard band</em> dan evaluasi ulang menggunakan tabel angka mentahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik uji MPE $+0{,}018\,\text{mm}$ dengan MPE $\pm 0{,}020\,\text{mm}$ dan $U=0{,}008\,\text{mm}$ masih berada di dalam zona ketidakpastian, bukan pasti lulus! Latihan: evaluasi status titik uji tersebut berdasarkan ISO 14253-1.</p>
  <h4>Batas Cakupan</h4><p>Rincian matematis <em>guard band</em> dibahas penuh di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 15. Sumber: [S2] ISO 14253-1:2017; [S3] EUROLAB TR 1/2017.</p>
  <h4>Kesalahan umum</h4><p>Percaya buta pada stempel hijau 'OK' di sertifikat tanpa mengecek kedekatan angka ke batas MPE.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Audit Satu Sertifikat Blok Ukur &amp; Kaliper</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh keterampilan Bab 11 dalam simulasi audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $u_{\text{cal}}$, bias, $\text{drift}$, dan status kesesuaian dari satu lembar sertifikat simulasi.</p>
  <h4>Poin bahasan</h4><p>Cek: identitas, tanggal, lingkungan $20\pm 1\,^{\circ}\text{C}$, $U/k$, koreksi per titik, dan aturan keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lembar ekstraksi sertifikat</em>: ringkasan satu kartu yang menempel pada arsip digital alat ukur untuk input langsung ke spreadsheet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi: periksa tanggal berlaku dan rentang ukur → hitung $u_{\text{cal}}=U/k$ → catat bias bertanda beserta satuan → simpan ringkasan pada kartu riwayat alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: diberikan data simulasi sertifikat (bias $+0{,}01\,\text{mm}$, $U=0{,}012\,\text{mm}$, $k=2$, suhu $20{,}4\,^{\circ}\text{C}$), hitung $u_{\text{cal}}$ dan tulis catatan pemakaian.</p>
  <h4>Batas Cakupan</h4><p>Sertifikat resmi selalu disimpan bersama lembar ekstraksi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok keterlacakan sebelum masuk GRR pengantar (Bab 12). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrak hanya nilai $U$ terbesar lalu mengabaikan perbedaan bias antar-titik rentang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Gage Repeatability and Reproducibility (GRR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara cepat memisahkan variasi alat dari variasi operator menggunakan studi rentang silang tanpa masuk ke ANOVA penuh (milik Buku 29).</p>
  <details>
  <summary><h3>A. Apa Itu Gage R&amp;R dan Mengapa Diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan variasi proses (part-to-part) dan variasi sistem ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sistem ukur dengan %GRR tinggi merusak keputusan produksi.</p>
  <h4>Poin bahasan</h4><p>Dua sumber: <em>Equipment Variation</em> (EV/Repeatability) dan <em>Appraiser Variation</em> (AV/Reproducibility).</p>
  <h4>Definisi &amp; notasi</h4><p><em>GRR</em>: metode empiris untuk mengestimasi porsi variasi total yang disumbangkan oleh alat ukur dan perbedaan cara kerja operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan varians: $\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua operator mengukur 5 poros yang sama sebanyak 2 kali; bila selisih antar-operator lebih besar dari selisih antar-poros, alat/metode perlu dibenahi. Latihan: sebutkan dua gejala di pabrik yang menandakan perlunya studi GRR.</p>
  <h4>Batas Cakupan</h4><p>Batas pembahasan: MSA/ANOVA penuh, bias, linearitas, dan stabilitas dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketidakpastian Tipe A operator (Bab 3) dengan pengujian silang. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan mesin CNC atas sebaran data yang ternyata berasal dari perbedaan cara ukur antar-operator.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung EV dan AV Sederhana dengan Metode Average &amp; Range</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan rumus dasar studi mini (2 operator × 5 part × 2 trial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung EV, AV, dan GRR gabungan memakai konstanta $K_1$ dan $K_2$.</p>
  <h4>Poin bahasan</h4><p>Rata-rata rentang $\bar{\bar{R}}$; selisih maksimum rata-rata operator $\bar{X}_{\text{diff}}$; konstanta $K_1$ ($n$ trial) dan $K_2$ ($m$ operator).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Metode Average &amp; Range</em>: pendekatan spreadsheet cepat untuk menaksir <em>Repeatability</em> (EV) dan <em>Reproducibility</em> (AV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $\text{EV} = \bar{\bar{R}} \cdot K_1$ (untuk 2 trial, $K_1=0{,}8862$); $\text{AV} = \sqrt{(\bar{X}_{\text{diff}} K_2)^2 - \frac{\text{EV}^2}{nr}}$; $\text{GRR} = \sqrt{\text{EV}^2+\text{AV}^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 2 trial ($ar{\bar{R}}=0{,}010\,\text{mm}$), $\text{EV}=0{,}00886\,\text{mm}$. Bila $\bar{X}_{\text{diff}}=0{,}004\,\text{mm}$ ($K_2=0{,}7071$, $n=5, r=2$), nilai di dalam akar AV negatif sehingga $\text{AV}=0$. Latihan: hitung EV jika $\bar{\bar{R}}=0{,}015\,\text{mm}$ dan 3 trial ($K_1=0{,}5908$).</p>
  <h4>Batas Cakupan</h4><p>Metode ini mengabaikan interaksi operator × part (ditangani ANOVA di Buku 29).</p>
  <h4>Keterkaitan</h4><p>Memberi angka input empiris bagi pemantauan mutu bengkel. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai akar bilangan negatif pada AV alih-alih menetapkannya sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>C. Menafsirkan %GRR Terhadap Toleransi (%Tolerance)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apakah sistem ukur layak untuk penerimaan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca ambang standar AIAG ($<10\%$, $10$–$30\%$, $>30\%$).</p>
  <h4>Poin bahasan</h4><p>Rumus: $\%\text{GRR} = \frac{6 \cdot \text{GRR}}{\text{USL}-\text{LSL}}\times 100\%$ (atau memakai $5{,}15$ pada konvensi lama).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ambang kelayakan %GRR</em>: $<10\%$ diterima baik; $10\%$–$30\%$ dapat diterima bersyarat sesuai risiko; $>30\%$ tidak dapat diterima dan harus diperbaiki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: bila $\text{GRR}=0{,}0089\,\text{mm}$ dan toleransi total $0{,}20\,\text{mm}$, maka $\%\text{GRR}=(6\times 0{,}0089/0{,}20)\times 100\%=26{,}7\%$ (batas bersyarat).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: hitung toleransi minimum agar sistem ukur dengan $\text{GRR}=0{,}005\,\text{mm}$ masuk kategori $<10\%$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam <em>number of distinct categories</em> (ndc) berada pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan evaluasi TUR pada Bab 8D. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan alat dengan %GRR 45% hanya karena tidak ada alat pengganti.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan GRR dengan Ketidakpastian Pengukuran GUM</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan antara istilah GRR di otomotif dan $u_c$ di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa GRR setara bagian pengulangan + reproduksibilitas di dalam $u_c$, bukan pengganti kalibrasi.</p>
  <h4>Poin bahasan</h4><p>GRR tidak menangkap bias sistematis terhadap standar SI maupun ketidakpastian sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Komplemen GRR–GUM</em>: GRR mengukur konsistensi relatif di lantai pabrik, sementara GUM mencakup bias, sertifikat, resolusi, dan suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengintegrasikan GRR ke GUM: gunakan $\text{GRR}$ (bukan $6\cdot\text{GRR}$) sebagai $u_{\text{GRR}}$, lalu pastikan tidak terjadi <em>double counting</em> dengan $u_A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua operator bisa memiliki AV=0 dan EV kecil (GRR bagus), namun keduanya salah membaca karena alat meleset $+0{,}10\,\text{mm}$ (tidak terdeteksi GRR). Latihan: sebutkan satu komponen wajib GUM yang tidak terukur oleh GRR.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur validasi metode ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menjaga keselarasan istilah antara tim produksi (MSA) dan laboratorium (GUM). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap %GRR &lt; 10% membuktikan alat ukur sudah terkalibrasi akurat.</p>
  </details>
  <details>
  <summary><h3>E. Tindakan Korektif Bila EV atau AV Terlalu Besar</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan perbaikan berdasarkan perbandingan EV vs AV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih aksi teknis berbeda ketika masalah berasal dari alat (EV) vs operator (AV).</p>
  <h4>Poin bahasan</h4><p>EV &gt; AV → perbaiki alat/resolusi/kekencangan fixture; AV &gt; EV → seragamkan SOP, pelatihan, dan gaya ukur.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Diagnosis EV vs AV</em>: pemisahan tanggung jawab perbaikan antara perangkat keras pengukuran dan prosedur manusia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: bila AV dominan, lakukan demonstrasi bersama di atas satu benda uji → kunci titik ukur dan gaya tekan → ulang studi mini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kaliper plastik, EV tinggi menuntut penggantian ke mikrometer; pada pengukuran lunak karet, AV tinggi menuntut pemasangan dudukan gaya konstan. Latihan: pilih satu aksi utama untuk kasus EV=2%, AV=24%.</p>
  <h4>Batas Cakupan</h4><p>Studi lanjutan atribut Go/No-Go berada di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum masuk ketidakpastian lanjutan &amp; ISO 14253-1. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli alat baru ketika penyebab utama sebenarnya adalah ketidakseragaman SOP antar-shift.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aturan Keputusan Konformitas: ISO 14253-1 dan Guard Band</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memakai ketidakpastian pengukuran untuk memutuskan LULUS atau TOLAK di dekat batas toleransi secara objektif.</p>
  <details>
  <summary><h3>A. Zona Spesifikasi, Penerimaan, Penolakan, dan Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan pembagian sumbu ukur menurut ISO 14253-1:2017.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar peta batas spesifikasi (LSL/USL) yang dikurangi <em>guard band</em> $w$ di kedua sisi.</p>
  <h4>Poin bahasan</h4><p>Batas spesifikasi LSL/USL; zona penerimaan (<em>acceptance zone</em>); zona penolakan (<em>rejection zone</em>); zona ketidakpastian (<em>uncertainty zone</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Guard band</em> ($w$): jarak pengaman yang ditarik ke dalam dari batas spesifikasi untuk membatasi risiko penerimaan palsu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penerimaan terproteksi (<em>guarded acceptance</em>) default ISO 14253-1:2017: $\text{AL}_{\text{atas}} = \text{USL} - g_U$ dan $\text{AL}_{\text{bawah}} = \text{LSL} + g_L$ (umumnya $g = U$ atau $1{,}645\,u_c$ untuk risiko 5% satu sisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi $50{,}00 \pm 0{,}05\,\text{mm}$ ($49{,}95$–$50{,}05$) dengan $g=0{,}010\,\text{mm}$ memiliki zona penerimaan bersih $49{,}96$–$50{,}04\,\text{mm}$. Latihan: hitung zona penolakan terproteksi (<em>guarded rejection</em>) untuk spesifikasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Batas probabilitas default ISO 14253-1:2017 adalah 95% untuk masing-masing pembuktian kesesuaian dan ketidaksesuaian.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar hukum dan kontrak paling penting dalam buku ini. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menerima benda yang terukur $50{,}048\,\text{mm}$ padahal $U=0{,}010\,\text{mm}$ tanpa menyadari risiko lolos palsu.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan Simple Acceptance vs Guarded Acceptance</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsekuensi bisnis antara risiko konsumen dan risiko produsen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih aturan keputusan bersama pemasok–pelanggan berdasarkan profil risiko.</p>
  <h4>Poin bahasan</h4><p>Risiko Tipe I ($\alpha$, penerimaan palsu) dan Tipe II ($\beta$, penolakan palsu); <em>shared risk</em> (<em>simple acceptance</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Simple acceptance</em>: aturan di mana zona penerimaan sama dengan zona spesifikasi ($w=0$); bila hasil tepat di batas, peluang salah terima mencapai 50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: pada <em>guarded acceptance</em> ($w=U$), pemasok melindungi pelanggan (risiko penerimaan palsu $\le 2{,}5\%$–$5\%$); pada <em>guarded rejection</em> ($w=-U$), pelanggan membuktikan cacat tak terbantahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk komponen keselamatan katup tekanan, gunakan <em>guarded acceptance</em>; untuk komponen non-kritis berbiaya rendah dengan TUR tinggi, kontrak dapat menyepakati <em>simple acceptance</em>. Latihan: hitung peluang lolos palsu bila $y=\text{USL}$ pada <em>simple acceptance</em>.</p>
  <h4>Batas Cakupan</h4><p>Kesepakatan tertulis pada kontrak/gambar selalu mengesampingkan aturan default.</p>
  <h4>Keterkaitan</h4><p>Mencegah sengketa pengiriman barang antar-pabrik. Sumber: [S2] ISO 14253-1:2017; [S3] EUROLAB TR 1/2017.</p>
  <h4>Kesalahan umum</h4><p>Mengubah aturan keputusan secara sepihak setelah sengketa penolakan sudah terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Probabilitas Konformitas ($P_c$) Secara Langsung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang sebenarnya sebuah benda memenuhi batas spesifikasi memakai distribusi normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P_c = \Phi\left(\frac{\text{USL}-y}{u_c}\right)$ dengan fungsi <code>NORM.S.DIST</code> di spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Variabel standar $z = (\text{USL}-y)/u_c$; batas default konformitas $P_c \ge 0{,}95$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Probabilitas konformitas</em> ($P_c$): integral fungsi kerapatan peluang (PDF) hasil ukur di dalam zona spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas atas tunggal: $P_c = \Phi\left(\frac{\text{USL}-y}{u_c}\right)$. Untuk batas ganda: $P_c = \Phi\left(\frac{\text{USL}-y}{u_c}\right) - \Phi\left(\frac{\text{LSL}-y}{u_c}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (EUROLAB TR 1/2017): $y=2{,}7\,\text{mm}$, $u_c=0{,}2\,\text{mm}$, $\text{USL}=3{,}0\,\text{mm}$ memberi $z=1{,}50 \Rightarrow P_c=\Phi(1{,}50)=93{,}3\%$ (di bawah batas 95%, belum dapat dinyatakan lulus!). Latihan: hitung $y$ maksimum agar $P_c \ge 95\%$ ($z \ge 1{,}645$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk PDF normal simetris; asimetri ekstrem butuh simulasi numerik.</p>
  <h4>Keterkaitan</h4><p>Memberi dasar kuantitatif yang lebih tajam daripada sekadar cek ya/tidak. Sumber: [S3] EUROLAB TR 1/2017.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil ukur $2{,}9\,\text{mm}$ di bawah $\text{USL}=3{,}0\,\text{mm}$ pasti memiliki $P_c > 95\%$.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Ketidakpastian Besar yang 'Memakan' Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan bahaya ketika $2U$ mendekati lebar toleransi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sisa zona penerimaan dan memutuskan kapan alat harus diganti.</p>
  <h4>Poin bahasan</h4><p>Lebar toleransi $T = \text{USL}-\text{LSL}$; zona penerimaan efektif $T_{\text{eff}} = T - 2g$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Konsumsi toleransi</em>: persentase lebar spesifikasi yang hilang karena harus disisihkan sebagai <em>guard band</em> di kedua ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: toleransi $\pm 0{,}020\,\text{mm}$ ($T=0{,}040\,\text{mm}$) diukur kaliper ($U=0{,}015\,\text{mm}$): sisa zona penerimaan hanya $0{,}040 - 2(0{,}015) = 0{,}010\,\text{mm}$ (hilang 75%!).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: hitung sisa zona penerimaan jika pengukuran dipindah ke mikrometer ($U=0{,}0023\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4><p>Perbaikan kemampuan mesin tidak menolong bila alat ukurlah yang terlalu kasar.</p>
  <h4>Keterkaitan</h4><p>Menyatukan argumen ekonomi pembelian alat ukur baru di Bab 17. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator produksi karena tingkat <em>scrap</em> tinggi padahal zona penerimaan menyempit akibat $U$ besar.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Negosiasi Sengketa Ukur Pemasok–Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perbedaan hasil ukur secara profesional menggunakan bukti $U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji tumpang tindih dua interval hasil ukur ($E_n$ score) antara dua pihak.</p>
  <h4>Poin bahasan</h4><p>Skor normalisasi kesalahan: $E_n = \frac{|y_1 - y_2|}{\sqrt{U_1^2 + U_2^2}}$ ($E_n \le 1$ berarti konsisten).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skor $E_n$</em>: indikator kuantitatif sederhana untuk menguji apakah dua pengukuran terhadap benda yang sama masih sepakat dalam batas ketidakpastiannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: verifikasi apakah keduanya mengukur di titik/suhu sama → hitung $E_n$ → jika $E_n\le 1$, perbedaan wajar secara statistik → jika $E_n>1$, cari bias alat atau perbedaan metode (rujuk lab ketiga terakreditasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok membaca $25{,}010 \pm 0{,}008\,\text{mm}$, pelanggan membaca $25{,}020 \pm 0{,}006\,\text{mm}$; $E_n = 0{,}010/\sqrt{0{,}008^2+0{,}006^2} = 1{,}00$ (tepat batas konsisten). Latihan: hitung $E_n$ bila pelanggan membaca $25{,}025\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur arbitrase hukum formal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan perangkat resolusi sengketa paling praktis di industri. Sumber: [S1] JCGM 100:2008; [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Langsung menolak kiriman pemasok hanya karena selisih $0{,}003\,\text{mm}$ tanpa menghitung $E_n$.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Perhitungan Guard Band untuk Kontrak Khusus (99%)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan lebar guard band bila pelanggan meminta tingkat keyakinan lebih ketat dari default 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor pengali $z_{0{,}99}=2{,}326$ untuk batas risiko penerimaan palsu 1%.</p>
  <h4>Poin bahasan</h4><p>Nilai $z_{0{,}95}=1{,}645$ (5%) vs $z_{0{,}99}=2{,}326$ (1%); perbandingan pengurangan zona penerimaan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Guard band risiko 1%</em>: pengaman lebih lebar ($g=2{,}326\,u_c$) untuk komponen kritis keselamatan atau kedirgantaraan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $\text{AL}_{\text{atas}} = \text{USL} - 2{,}326\,u_c$. Bandingkan langsung terhadap $g=1{,}645\,u_c$ (risiko 5%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\text{USL}=50{,}050\,\text{mm}$ dan $u_c=0{,}004\,\text{mm}$, guard band 5% adalah $0{,}0066\,\text{mm}$ ($\text{AL}=50{,}0434\,\text{mm}$), sedangkan guard band 1% menjadi $0{,}0093\,\text{mm}$ ($\text{AL}=50{,}0407\,\text{mm}$). Latihan: hitung batas bawah penerimaan untuk $\text{LSL}=49{,}950\,\text{mm}$ pada risiko 1%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan risiko Bayesian penuh (JCGM 106).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi ISO 14253-1:2017 untuk kontrak berisiko tinggi. Sumber: [S2] ISO 14253-1:2017; [S3] EUROLAB TR 1/2017.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai $g=1{,}645\,u_c$ padahal kontrak secara eksplisit meminta probabilitas konformitas minimal 99%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Mengomunikasikan Ketidakpastian di Gambar, Laporan, dan Rapat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan angka ketidakpastian yang benar juga dipahami dengan cepat oleh desainer, manajer produksi, dan pelanggan.</p>
  <details>
  <summary><h3>A. Cara Menulis Pernyataan Ketidakpastian di Laporan Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan kalimat teknis agar tidak menimbulkan salah tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis pernyataan hasil ukur lengkap beserta kondisi suhu dan nilai $k$.</p>
  <h4>Poin bahasan</h4><p>Komponen: nilai $y$, tanda $\pm$, nilai $U$, satuan, nilai $k$, tingkat kepercayaan, dan suhu rujukan $20\,^{\circ}\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pernyataan baku laporan</em>: kalimat standar yang mengikuti redaksi JCGM 100:2008 agar langsung diterima auditor internasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Template: 'Hasil pengukuran adalah $(y \pm U)\,\text{mm}$. Ketidakpastian diperluas diperoleh dari $u_c$ dikalikan faktor cakupan $k=2$, setara tingkat kepercayaan sekitar $95{,}45\%$ untuk distribusi normal.'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaiki tulisan kabur '50,02 ± 0,01' menjadi format lengkap dengan satuan, $k$, dan suhu acuan. Latihan: susun catatan kaki standar untuk formulir inspeksi masuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format laporan audit finansial.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri proses pelaporan yang dimulai di Bab 1A. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan satuan atau faktor $k$ di tabel ringkasan.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Visualisasi Interval Error Bar di Dashboard</h3></summary>
  <p><strong>Catatan:</strong> Membantu manajemen melihat seberapa dekat produk terhadap batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat grafik titik dengan <em>error bar</em> $\pm U$ terhadap garis putus USL/LSL.</p>
  <h4>Poin bahasan</h4><p>Garis batas LSL/USL; titik estimasi $y$; batang error $\pm U$; penanda warna untuk status zona ragu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Grafik konformitas ber-error-bar</em>: tampilan visual yang langsung menunjukkan apakah interval ketidakpastian memotong garis toleransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan visual: beri warna hijau bila seluruh batang di dalam batas; kuning bila batang memotong batas (zona ragu); merah bila seluruh batang di luar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 sampel poros yang semuanya memiliki titik $y$ di dalam batas ternyata 3 di antaranya memiliki batang error memotong USL (wajib perhatian). Latihan: gambarkan sketsa 5 titik data beserta batas USL/LSL.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan grafik kendali SPC (X-bar/R).</p>
  <h4>Keterkaitan</h4><p>Memperkuat komunikasi risiko keputusan ISO 14253-1 (Bab 13) dalam rapat harian. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan grafik batang hanya berdasarkan nilai rata-rata tanpa error bar.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Klaim Pemasaran Alat yang Menyesatkan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan resolusi layar, repeatability, dan akurasi sebenarnya pada brosur alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca spesifikasi brosur vendor secara kritis sebelum membeli alat ukur.</p>
  <h4>Poin bahasan</h4><p>Jebakan umum brosur: menulis 'Accuracy: 0,001 mm' padahal itu <em>resolution</em>; menyembunyikan kondisi suhu $20\pm 0{,}5\,^{\circ}\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Audit brosur teknis</em>: pemeriksaan apakah angka klaim pabrikan adalah MPE sepanjang rentang ukur pada suhu operasional nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek 4 hal: (1) apakah tertulis MPE atau hanya resolusi; (2) berlaku untuk rentang penuh atau hanya 10 mm pertama; (3) suhu uji acuan; (4) ketersediaan sertifikat terakreditasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alat murah bertuliskan 'ketelitian 0,01 mm' di kemasan ternyata hanya memiliki resolusi 0,01 mm dengan MPE $\pm 0{,}04\,\text{mm}$. Latihan: bandingkan dua kutipan spesifikasi vendor dan pilih yang lebih dapat dipercaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan merek dagang spesifik.</p>
  <h4>Keterkaitan</h4><p>Melindungi anggaran pengadaan alat ukur pabrik (Bab 17). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Membeli alat ukur presisi semata-mata karena angka digit paling banyak di layar.</p>
  </details>
  <details>
  <summary><h3>D. Menjelaskan Ketidakpastian kepada Non-Insinyur</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan analogi sederhana agar operator dan manajemen tidak menganggap ketidakpastian sebagai 'kelemahan'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti '$\pm U$' dalam 30 detik dengan bahasa sehari-hari.</p>
  <h4>Poin bahasan</h4><p>Analogi ramalan cuaca, lebar pita jalan, dan margin keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Literasi ketidakpastian</em>: kemampuan menerjemahkan angka statistik $U$ menjadi bahasa risiko bisnis yang dipahami pengambil keputusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalimat kunci: 'Ketidakpastian bukan tanda alat kita rusak, melainkan ukuran kejujuran seberapa jauh kita bisa mempercayai angka yang kita pakai untuk meloloskan barang.'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada menyebut '$\nu_{\text{eff}}=9$', katakan 'Karena sampel kita baru sedikit, kita perlu menambah bantalan pengaman agar tidak salah kirim barang.' Latihan: tulis dua kalimat penjelasan untuk operator baru.</p>
  <h4>Batas Cakupan</h4><p>Jangan menyederhanakan hingga mengorbankan kebenaran batas risiko.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan dukungan budaya mutu di lantai produksi. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan laporan penuh rumus turunan parsial di rapat direksi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Sebelum Mengirim Laporan ke Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi kualitas dokumen inspeksi keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau 6 titik akhir sebelum menandatangani laporan ukur.</p>
  <h4>Poin bahasan</h4><p>Cek: pembulatan 2 angka signifikan $U$, keselarasan desimal $y$, satuan, $k$, aturan keputusan, dan ID alat/sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gerbang rilis laporan</em>: tinjauan 1 menit yang mencegah kesalahan tulis merusak kredibilitas perusahaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa biner Ya/Tidak pada setiap template laporan final.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ditemukan desimal $y=10{,}0123$ dengan $U=0{,}02$; rapikan menjadi $10{,}01 \pm 0{,}02$ sebelum dikirim. Latihan: periksa satu laporan contoh yang memiliki 3 kesalahan format.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi manajer mutu resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum masuk blok aplikasi industri Bab 15–18. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui laporan otomatis tanpa memeriksa kesesuaian tanggal berlaku kalibrasi alat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Khusus: Pengukuran di Kondisi Industri Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kerangka ketidakpastian pada tiga tantangan bengkel nyata: suhu bengkel ekstrem, permukaan kasar, dan benda besar.</p>
  <details>
  <summary><h3>A. Pengukuran Logam Berbeda pada Suhu Bengkel Tropis (28–32 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi nyata bengkel Indonesia tanpa ruang ber-AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koreksi suhu dan sisa ketidakpastian saat mengukur aluminium $300\,\text{mm}$ dengan alat baja pada $30\,^{\circ}\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Selisih $\Delta T = 10\,^{\circ}\text{C}$; $\Delta\alpha = 11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kompensasi ekspansi diferensial</em>: koreksi ukuran terukur terhadap perbedaan koefisien muai antara benda kerja dan instrumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung deviasi nominal: $300\times 11{,}5\times 10^{-6}\times 10 = 0{,}0345\,\text{mm}$ ($34{,}5\,\mu\text{m}$!). Masukkan ketidakpastian pengukuran suhu $\pm 1{,}5\,^{\circ}\text{C}$ dan ketidakpastian $\alpha$ $\pm 10\%$ ke anggaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: hitung apakah deviasi tersebut melampaui toleransi poros $\pm 0{,}025\,\text{mm}$ bila tidak dikoreksi.</p>
  <h4>Batas Cakupan</h4><p>Bila toleransi sangat sempit ($<0{,}02\,\text{mm}$), wajib pindahkan benda ke ruang iklim $20\,^{\circ}\text{C}$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori Bab 2C pada realitas bengkel tropis. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengukuran pada $30\,^{\circ}\text{C}$ sudah benar asalkan benda dan alat sama-sama terasa hangat.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian Pengukuran Benda Berdinding Tipis dan Fleksibel</h3></summary>
  <p><strong>Catatan:</strong> Mengukur komponen plastik, karet, atau pipa tipis yang mudah melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber variasi gaya ukur dan merancang mitigasi fixture.</p>
  <h4>Poin bahasan</h4><p>Modulus elastisitas rendah; variasi gaya tekan rahang/anvil; pengaruh waktu tunda tekan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Deformasi elastis akibat kontak</em>: kesalahan sistematis yang selalu mengecilkan ukuran luar atau membesarkan ukuran dalam pada benda lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: gunakan mikrometer ber-<em>ratchet</em> gaya rendah atau pengukur optik non-kontak; lakukan pengukuran ulang dengan operator kedua untuk memeriksa efek AV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung PVC berdinding $1{,}5\,\text{mm}$ yang diukur dengan kaliper memberi beda bacaan $0{,}15\,\text{mm}$ hanya karena perbedaan tekanan jari. Latihan: usulkan dua metode pengukuran non-destruktif untuk cincin karet O-ring.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan analitis tegangan kontak Hertz berada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan benda kerja Bab 2D. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai rahang kaliper terlalu kuat lalu mengklaim dimensi benda selalu di bawah toleransi.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian pada Benda Berukuran Besar ($>500\,\text{mm}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola pembesaran kesalahan suhu, lendutan alat, dan ketidakrataan tumpuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek pemuaian panjang untuk batang baja $1.000\,\text{mm}$ dan posisi tumpuan Airy/Bessel.</p>
  <h4>Poin bahasan</h4><p>Titik tumpuan Bessel ($0{,}2203\,L$) untuk lenturan minimum; skalabilitas galat suhu linier terhadap $L$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Titik tumpuan Bessel</em>: posisi penopang simetris yang meminimalkan perubahan panjang horizontal akibat lenturan berat sendiri batang panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek suhu: pada $L=1.000\,\text{mm}$ baja, setiap $1\,^{\circ}\text{C}$ mengubah panjang $11{,}5\,\mu\text{m}$. Selalu ukur suhu benda di minimal 3 titik sepanjang bentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gradien suhu $2\,^{\circ}\text{C}$ dari ujung ke ujung menghasilkan ketidakpastian ekstra $13{,}3\,\mu\text{m}$ meski suhu tengah terlihat ideal. Latihan: tentukan posisi dua penopang Bessel untuk batang $1.200\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Interferometri laser panjang penuh dibahas di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung ke metrologi panjang laboratorium (Buku 24). Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur suhu ruangan di dinding tanpa pernah menempelkan termometer kontak ke benda besar.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Ketidakpastian dari Data Inspeksi Historis</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan log mutu lama ketika studi eksperimen khusus belum sempat dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak estimasi konservatif pengulangan dari riwayat pengukuran berulang.</p>
  <h4>Poin bahasan</h4><p>Penyaringan data produksi normal; perhitungan $s_p$ historis; kehati-hatian terhadap perubahan lot.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Estimasi retrospektif</em>: penggunaan data arsip sebagai batas awal Tipe A/B sementara hingga eksperimen karakterisasi formal selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan hanya data dari metode, alat, dan operator sejenis yang digabungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: catatan cek antara mingguan blok $50\,\text{mm}$ selama 6 bulan (26 data) memberi $s=0{,}004\,\text{mm}$ sebagai bukti stabilitas nyata alat. Latihan: identifikasi syarat agar data arsip sah dipakai sebagai $u_i$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan karakterisasi formal untuk akreditasi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan log cek antara Bab 10D dengan pembaruan anggaran. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data dari dua kaliper berbeda merek tanpa pemisahan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Cepat Mengurangi Ketidakpastian Tanpa Belanja Mahal</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan ketelitian melalui disiplin prosedur sebelum membeli instrumen baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan langkah biaya-rendah untuk memangkas 1–2 kontributor varians terbesar.</p>
  <h4>Poin bahasan</h4><p>Stabilisasi suhu (<em>soaking time</em>); koreksi bias sertifikat; pengulangan $n=3$–$5$; pelatihan gaya tekan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hirarki pengurangan $U$</em>: urutan perbaikan dari murah (koreksi bias, SOP, aklimatisasi suhu) ke mahal (ruang AC, alat baru).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis: beri waktu aklimatisasi benda 30–60 menit → bersihkan permukaan → ukur $n=3$ alih-alih $n=1$ → baru pertimbangkan upgrade alat bila masih belum memenuhi TUR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membiarkan blok baja beristirahat 1 jam di ruang inspeksi memangkas komponen suhu $60\%$ tanpa biaya modal. Latihan: urutkan 4 opsi perbaikan untuk anggaran dengan dominansi $u_T=70\%$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ROI penuh pengadaan alat berada pada Buku 17/Ekonomi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke keputusan investasi Bab 17. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengajukan pembelian CMM baru padahal masalah utama adalah benda panas langsung diukur dari mesin CNC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Dari Gambar Teknik ke Keputusan Lulus-Tolak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alur kerja Buku 23 dalam tiga kasus nyata end-to-end.</p>
  <details>
  <summary><h3>A. Kasus 1: Poros Presisi Dekat Batas Atas Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi satu poros $\varnothing 40{,}000 \pm 0{,}015\,\text{mm}$ yang terukur $40{,}013\,\text{mm}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan keputusan lulus-tolak penuh mulai dari $u_c$ hingga $P_c$ ISO 14253-1.</p>
  <h4>Poin bahasan</h4><p>Data: $y=40{,}013\,\text{mm}$, $u_c=0{,}0022\,\text{mm}$, $k=2$, $U=0{,}0044\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Keputusan batas atas</em>: evaluasi posisi estimasi $y$ terhadap batas penerimaan terproteksi $\text{USL}-U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek: $\text{AL}_{\text{atas}} = 40{,}015 - 0{,}0044 = 40{,}0106\,\text{mm}$. Karena $y=40{,}013 > 40{,}0106$, poros masuk <strong>zona ketidakpastian</strong> ($z=(40{,}015-40{,}013)/0{,}0022=0{,}91 \Rightarrow P_c=81{,}8\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Tindakan: jangan loloskan berdasarkan default 95%; lakukan pengukuran ulang memakai instrumen lebih teliti (misal komparator lab, $U=0{,}0008\,\text{mm}$). Latihan: hitung ulang $P_c$ jika $U$ turun menjadi $0{,}0008\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kontrak memakai default ISO 14253-1:2017 (95%).</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh Bab 6, 9, dan 13. Sumber: [S2] ISO 14253-1:2017; [S3] EUROLAB TR 1/2017.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan poros semata-mata karena $40{,}013 < 40{,}015$.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Perakitan Celah (Clearance) Lubang dan Poros</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi ketidakpastian celah aktual dari pengukuran dua komponen terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan $u_c$ lubang dan poros lalu mengevaluasi batas celah minimum.</p>
  <h4>Poin bahasan</h4><p>Lubang $D=50{,}050\pm 0{,}008\,\text{mm}$ ($U$, $k=2$); Poros $d=50{,}010\pm 0{,}006\,\text{mm}$ ($U$, $k=2$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian celah perakitan</em>: propagasi pengurangan $C=D-d$ yang menjumlahkan varians keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: $C=0{,}040\,\text{mm}$, $u_D=0{,}004$, $u_d=0{,}003 \Rightarrow u_C=\sqrt{0{,}004^2+0{,}003^2}=0{,}005\,\text{mm} \Rightarrow U_C=0{,}010\,\text{mm}$ ($k=2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi: bila syarat celah minimum $C_{\min}=0{,}025\,\text{mm}$, batas bawah penerimaan adalah $0{,}025+0{,}010=0{,}035\,\text{mm}$; nilai $0{,}040\,\text{mm}$ lulus aman ($z=3{,}0$). Latihan: tentukan $C$ minimum agar tetap lulus aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi tumpukan 3D kompleks.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5B dan 13C secara bersamaan. Sumber: [S1] JCGM 100:2008; [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $U_d$ dari $U_D$ saat mencari $U_C$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Menyelesaikan Sengketa Supplier Berkat Skor $E_n$</h3></summary>
  <p><strong>Catatan:</strong> Menengahi perbedaan laporan dimensi antara QC pabrik pemasok dan QC pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai konsistensi dua laboratorium menggunakan skor $E_n$ dan merumuskan tindak lanjut.</p>
  <h4>Poin bahasan</h4><p>Pemasok: $80{,}012 \pm 0{,}006\,\text{mm}$; Pelanggan: $80{,}028 \pm 0{,}008\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Diagnosis sengketa terukur</em>: memisahkan perbedaan wajar akibat ketidakpastian dari adanya bias sistematis nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: $E_n = \frac{|80{,}012-80{,}028|}{\sqrt{0{,}006^2+0{,}008^2}} = \frac{0{,}016}{0{,}010} = 1{,}60 > 1$. Kesimpulan: kedua hasil <strong>tidak konsisten</strong>!</p>
  <h4>Contoh &amp; latihan</h4><p>Tindakan: periksa perbedaan suhu ruang uji, titik kontak, dan sertifikat kalibrasi terbaru keduanya sebelum memutuskan penolakan lot. Latihan: berapa perbedaan maksimum yang masih konsisten ($E_n\le 1$) untuk kedua alat tersebut?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aspek klaim denda komersial.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 13E. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan sengketa dengan 'membagi dua rata-rata' tanpa mencari sumber bias.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Audit Pra-Produksi Anggaran Ketidakpastian Baru</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara meninjau anggaran buatan insinyur junior dalam 5 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan 4 kesalahan umum pada satu contoh tabel anggaran yang disengaja cacat.</p>
  <h4>Poin bahasan</h4><p>Cek: pembagi Tipe B, konversi $U_{\text{sert}}/k$, konsistensi satuan, dan pembulatan $y\pm U$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Inspeksi sejawat anggaran</em>: peninjauan cepat untuk menangkap salah ketik rumus sebelum dipakai memutuskan ribuan produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temuan klasik: lupa membagi $k=2$ pada sertifikat, mencampur $\mu\text{m}$ dengan mm, memakai pembagi $n$ alih-alih $n-1$, dan tidak membulatkan $U$ ke 2 angka signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: koreksi keempat kesalahan dalam satu tabel simulasi dan bandingkan $U$ sebelum vs sesudah koreksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit eksternal KAN.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh jebakan Bab 3–7. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui tabel anggaran hanya karena terlihat rapi tanpa mengecek formula sel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pelajaran dari Seluruh Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menarik tiga prinsip emas metrologi yang dapat diingat setiap saat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan prinsip inti buku dalam tiga kalimat kerja operasional.</p>
  <h4>Poin bahasan</h4><p>Prinsip: (1) setiap angka wajib punya $\pm U$; (2) fokuskan perbaikan pada 1–2 penyumbang varians terbesar; (3) putuskan lulus-tolak berdasarkan aturan tertulis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tiga prinsip emas</em>: pegangan ringkas untuk rapat produksi dan inspeksi harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ketiga prinsip tersebut sebagai daftar periksa keputusan setiap menghadapi dimensi kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketiga kasus di atas semuanya terpecahkan dengan 5 menit analisis spreadsheet yang disiplin. Latihan: identifikasi satu dimensi kritis di tempat kerja Anda dan terapkan ketiga prinsip ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan teori baru.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju keputusan investasi alat Bab 17. Sumber: [S1] JCGM 100:2008; [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Kembali ke kebiasaan menebak batas aman tanpa perhitungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keputusan Ekonomi: Kapan Harus Meningkatkan Alat Ukur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu manajer menyeimbangkan biaya alat ukur baru terhadap kerugian akibat penolakan palsu (<em>false reject</em>) dan lolos palsu (<em>false escape</em>).</p>
  <details>
  <summary><h3>A. Biaya Penolakan Palsu vs Lolos Palsu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak finansial nyata akibat ketidakpastian yang terlalu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan biaya pengerjaan ulang (<em>rework</em>) akibat <em>guard band</em> lebar terhadap risiko klaim pelanggan.</p>
  <h4>Poin bahasan</h4><p>Biaya <em>false reject</em> (scrap internal); biaya <em>false escape</em> (garansi, reputasi, keselamatan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Titik keseimbangan ekonomi ukur</em>: tingkat ketidakpastian $U$ optimal ketika biaya investasi alat/waktu seimbang dengan penurunan risiko salah keputusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar $U$, semakin lebar <em>guard band</em>, sehingga barang bagus yang berada di dekat batas ikut tertolak (menaikkan biaya <em>scrap</em> internal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika <em>guard band</em> yang terlalu lebar membuang 3% produksi senilai Rp50 juta/bulan, investasi mikrometer atau komparator Rp30 juta balik modal kurang dari 1 bulan. Latihan: hitung perkiraan penghematan bulanan bila scrap turun dari 3% ke 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan NPV/IRR keuangan lengkap berada di Ekonomi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 13D ke pengambilan keputusan manajemen. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menganggap biaya kalibrasi dan alat presisi selalu merupakan 'biaya beban' tanpa melihat penghematan scrap.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Target TUR yang Proporsional (3:1, 4:1, atau 10:1)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari investasi berlebihan (<em>over-engineering</em>) pada toleransi longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan target TUR dengan kekritisan produk.</p>
  <h4>Poin bahasan</h4><p>TUR 10:1 (kalibrasi standar primer); TUR 4:1 (industri presisi); TUR 3:1 (batas ekonomis umum).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stratifikasi target TUR</em>: pembagian tuntutan ketelitian berdasarkan fungsi komponen, bukan satu angka seragam untuk seluruh pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan: jangan memaksa TUR 10:1 untuk dimensi non-kritis berbiaya rendah; alokasikan anggaran untuk fitur kritis keselamatan dan antarmuka perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen bantalan turbin menuntut TUR $\ge 4$, sedangkan braket luar cukup TUR $\ge 2$–$3$. Latihan: tetapkan target TUR untuk 3 kelompok komponen berbeda.</p>
  <h4>Batas Cakupan</h4><p>Kontrak pelanggan khusus dapat menetapkan TUR wajib.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pemilihan alat Bab 9E. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mengharuskan seluruh alat di gudang memiliki ketelitian yang sama tanpa melihat toleransi produk.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Biaya-Manfaat Perbaikan Ruang vs Alat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan investasi AC ruang inspeksi terhadap pembelian instrumen baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Pareto varians Bab 7E untuk memilih opsi investasi paling efektif.</p>
  <h4>Poin bahasan</h4><p>Biaya kontrol suhu $20\pm 2\,^{\circ}\text{C}$; biaya upgrade alat; biaya pelatihan operator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Efektivitas biaya per $\mu\text{m}$ reduksi</em>: rasio biaya modal terhadap besarnya penurunan $U$ yang dihasilkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila komponen suhu menyumbang $70\%$ varians, membeli alat baru hanya menurunkan $U$ sedikit — perbaikan isolasi dan kontrol suhu jauh lebih efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: opsi A (AC stabilisasi Rp40 juta, turunkan $U$ dari 18 ke 8 $\mu\text{m}$); opsi B (alat digital mahal Rp120 juta, turunkan $U$ dari 18 ke 15 $\mu\text{m}$). Jelas pilih opsi A! Latihan: hitung rasio biaya per $\mu\text{m}$ reduksi untuk dua opsi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain sistem HVAC teknis.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Pareto ketidakpastian Bab 7E. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Berinvestasi pada alat mahal di ruang yang suhunya naik-turun $10\,^{\circ}\text{C}$ setiap hari.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Justifikasi Pembelian Alat Berbasis Bukti $U$</h3></summary>
  <p><strong>Catatan:</strong> Menulis proposal ringkas satu halaman yang mudah disetujui manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun argumen berbasis data TUR, zona ragu, dan estimasi balik modal.</p>
  <h4>Poin bahasan</h4><p>Isi memo: masalah sekarang (TUR &amp; % scrap zona ragu), solusi yang diusulkan, biaya, dan perkiraan <em>payback</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Memo justifikasi metrologi</em>: dokumen keputusan 1 halaman yang menerjemahkan $u_c$ menjadi bahasa finansial manajemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari jargon berlebihan; tampilkan grafik perbandingan <em>guard band</em> lama vs baru di samping estimasi penghematan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memo menunjukkan bahwa dengan investasi Rp25 juta, zona penerimaan bersih naik dari 25% menjadi 85% lebar toleransi. Latihan: susun 4 butir utama proposal upgrade kaliper ke mikrometer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur lelang atau pengadaan korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek manajerial Bab 17. Sumber: [S1] JCGM 100:2008; [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mengajukan pembelian alat baru hanya dengan alasan 'alat lama sudah jelek'.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Metrologi Proyek Baru</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kebutuhan pengukuran sejak tahap desain produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah pabrik sudah memiliki alat yang memadai sebelum menerima pesanan baru.</p>
  <h4>Poin bahasan</h4><p>Tinjau toleransi terketat pada gambar → hitung target $U$ maksimum → cek daftar alat &amp; CMC vendor → rencanakan investasi lebih awal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Metrological readiness check</em>: verifikasi kapabilitas ukur saat tinjauan kontrak sebelum produksi dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan: tolak komitmen toleransi gambar bila belum ada jalur pengukuran dengan TUR memadai dan sertifikat terlacak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek baru menuntut kerataan $0{,}005\,\text{mm}$ padahal pabrik belum memiliki CMM atau <em>optical flat</em>; temukan celah ini saat penawaran, bukan saat pengiriman. Latihan: cek 3 toleransi kritis satu gambar contoh.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan toleransi geometris lengkap berada di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerugian besar akibat menerima gambar di luar kemampuan ukur. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menerima proyek presisi tinggi lalu baru memikirkan cara mengukurnya saat barang sudah jadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi Sistem Ketidakpastian di Perusahaan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyediakan langkah bertahap 90 hari agar tim QC dan produksi dapat menerapkan seluruh isi buku tanpa birokrasi berlebih.</p>
  <details>
  <summary><h3>A. Bulan 1: Standarisasi Template dan 3 Alat Utama</h3></summary>
  <p><strong>Catatan:</strong> Memulai dari ruang lingkup kecil yang paling sering dipakai di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meluncurkan template anggaran tervalidasi untuk kaliper, mikrometer, dan <em>height gauge</em>.</p>
  <h4>Poin bahasan</h4><p>Target: 1 template Excel baku, 3 anggaran ketidakpastian perdana, dan 1 sesi pelatihan 2 jam.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pilot project 30 hari</em>: implementasi terbatas pada 3 alat ukur utama guna membuktikan manfaat sebelum diperluas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: kumpulkan sertifikat kalibrasi terbaru → susun anggaran masing-masing → lakukan uji <em>smoke test</em> Bab 7D → terapkan pembulatan resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di akhir Bulan 1, setiap kaliper di lini kritis sudah memiliki angka $U$ rujukan tertulis. Latihan: tulis jadwal mingguan 4 minggu untuk tim QC Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perangkat lunak LIMS enterprise.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh alur Bab 7–9 secara nyata. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung anggaran seluruh 200 alat pabrik sekaligus di minggu pertama.</p>
  </details>
  <details>
  <summary><h3>B. Bulan 2: Terapkan Cek Antara &amp; Aturan Keputusan ISO 14253-1</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan angka $U$ dengan keputusan lulus-tolak harian dan pengendalian drift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang batas <em>guard band</em> pada lembar inspeksi fitur kritis.</p>
  <h4>Poin bahasan</h4><p>Target: log cek antara mingguan aktif, tabel <em>acceptance limits</em> untuk 5 fitur paling kritis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Integrasi operasional</em>: penerjemahan teori ketidakpastian menjadi batas terima–tolak berwarna hijau/kuning/merah di meja inspektur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan sederhana: hijau (pasti lulus), kuning (cek ulang dengan alat lab lebih teliti), merah (tolak/analisis akar masalah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspektur tidak lagi perlu menghitung rumus $z$ setiap jam karena batas angka terima sudah dicetak pada lembar kerja. Latihan: siapkan 1 lembar kerja fitur kritis lengkap dengan zona kuning.</p>
  <h4>Batas Cakupan</h4><p>Penerapan kontrak eksternal tetap memerlukan persetujuan tertulis pelanggan.</p>
  <h4>Keterkaitan</h4><p>Operasionalisasi penuh Bab 10D dan Bab 13. Sumber: [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Membuat dokumen anggaran tebal yang hanya disimpan di komputer manajer.</p>
  </details>
  <details>
  <summary><h3>C. Bulan 3: Audit Sertifikat, Mini-GRR, dan Evaluasi Vendor</h3></summary>
  <p><strong>Catatan:</strong> Menutup lingkaran mutu dengan memverifikasi rantai keterlacakan dan konsistensi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan 1 studi mini-GRR dan 1 audit sertifikat vendor lengkap.</p>
  <h4>Poin bahasan</h4><p>Target: 100% sertifikat alat kritis diperiksa 8 elemen wajib, 1 studi mini-GRR 2×5×2 selesai.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Verifikasi triwulan pertama</em>: evaluasi menyeluruh apakah angka $U$ teoritis sesuai dengan variasi operator dan drift aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $u_A$ anggaran terhadap hasil EV studi mini-GRR; perbarui tabel bila variasi lapangan ternyata lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi mini-GRR mengungkap perbedaan gaya ukur antar-shift yang langsung diperbaiki melalui pelatihan 15 menit. Latihan: susun agenda rapat tinjauan hasil Bulan 3.</p>
  <h4>Batas Cakupan</h4><p>Studi MSA penuh diserahkan ke Buku 29.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali Bab 11 dan Bab 12 ke siklus perbaikan kontinu. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan audit sertifikat hanya setahun sekali sehari sebelum kedatangan auditor eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Sistem Tetap Ringkas dan Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sistem mutu berubah menjadi beban kertas yang ditinggalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan jadwal tinjauan tahunan dan kriteria pembaruan anggaran.</p>
  <h4>Poin bahasan</h4><p>Pemicu revisi anggaran: kalibrasi baru dengan drift besar, alat jatuh/servis, perubahan suhu ruang, atau pergantian operator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pemeliharaan sistem hidup</em>: kebijakan bahwa anggaran ketidakpastian hanya direvisi saat ada perubahan nyata, bukan rutinitas kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan catatan revisi ringkas (tanggal, alasan perubahan, $U$ lama vs $U$ baru).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan dari AC rusak menjadi AC baru otomatis memicu pembaruan baris suhu dan penurunan $U$ resmi. Latihan: daftar 4 pemicu revisi anggaran untuk SOP internal Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek korporat.</p>
  <h4>Keterkaitan</h4><p>Menjamin keberlanjutan penerapan jangka panjang. Sumber: [S1] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan angka $U$ lima tahun lalu tetap dipakai padahal alat sudah diganti merek.</p>
  </details>
  <details>
  <summary><h3>E. Peta Lanjutan ke Buku 24, 25, 26, 28, dan 29</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah belajar berikutnya dalam rumpun Metrologi dan Inspeksi Teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buku lanjutan sesuai tantangan pengukuran di tempat kerjanya.</p>
  <h4>Poin bahasan</h4><p>Buku 24 (blok ukur &amp; interferometri); Buku 25 (kekasaran permukaan); Buku 26 (toleransi &amp; fit ISO); Buku 28 (CMM); Buku 29 (MSA penuh).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Peta kompetensi rumpun</em>: panduan transisi terstruktur agar setiap pembaca tahu kapan membutuhkan pendalaman spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lompat ke Buku 24 untuk ketertelusuran laboratorium panjang; Buku 26 untuk menetapkan batas toleransi gambar; Buku 29 untuk evaluasi sistem ukur multi-operator penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi lab kalibrasi melanjutkan ke Buku 24, sedangkan insinyur kualitas otomotif melanjutkan ke Buku 29. Latihan: pilih satu buku lanjutan prioritas berdasarkan pekerjaan Anda saat ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas materi di luar rumpun Metrologi.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran konsistensi batas cakupan sejak Bab 1E. Sumber: [S1] JCGM 100:2008; [S2] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mencari materi GD&amp;T atau CMM di dalam buku pengantar ketidakpastian ini.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> JCGM / BIPM (2008, koreksi minor 2010) — <em>JCGM 100:2008: Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections)</em> (<a href="https://www.bipm.org/en/doi/10.59161/jcgm100-2008e">DOI: 10.59161/JCGM100-2008E</a>; <a href="https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf">PDF resmi BIPM</a>).</li>
<li><strong>[S2]</strong> ISO (2017) — <em>ISO 14253-1:2017: Geometrical product specifications (GPS) — Inspection by measurement of workpieces and measuring equipment — Part 1: Decision rules for verifying conformity or nonconformity with specifications</em> (<a href="https://cdn.standards.iteh.ai/samples/70137/31920dd05e78484d92aa4c03f205469b/ISO-14253-1-2017.pdf">Cuplikan resmi ISO 14253-1:2017</a>).</li>
<li><strong>[S3]</strong> EUROLAB (2017) — <em>Technical Report No. 1/2017: Decision rules applied to conformity assessment</em> (<a href="https://eurolab-d.de/files/eurolab_technical_report_no.1-decision_rules_applied_to_conformity_assessment-2017_final.pdf">PDF EUROLAB</a>).</li>
</ol>
