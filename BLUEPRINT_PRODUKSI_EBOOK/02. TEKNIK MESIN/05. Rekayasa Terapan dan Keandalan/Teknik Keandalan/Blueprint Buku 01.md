<h1>Hidup, Mati, dan Bathtub: Konsep Dasar Keandalan</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Buku ini mencakup definisi formal keandalan, perbandingan kualitas vs keandalan, fungsi R(t)/F(t)/f(t)/h(t), kurva bathtub dan pola Nowlan-Heap, metrik MTBF/MTTF/MTTR dan ketersediaan (Ai/Ao), sistem seri/paralel/k-out-of-n/RBD, pengantar keamanan fungsional IEC 61508 (SIL/PFDavg/CCF), interferensi beban-kekuatan, pengantar data lapangan dan penyensoran kanan, distribusi eksponensial, perbandingan mekanik vs elektronik, pengantar FMEA/FTA, dasar pemeliharaan (CM/PM/CBM), uji demonstrasi/ALT/HALT/ESS/FRACAS, alokasi dan prediksi awal, KPI keandalan, jebakan statistik, serta peta jalan ke Buku 02 dan Buku 03.</p>

<p><strong>Rujukan Utama:</strong> Ebeling, C. E. (2019) An Introduction to Reliability and Maintainability Engineering (3rd ed., Waveland Press); O'Connor, P. D. T. & Kleyner, A. (2012) Practical Reliability Engineering (5th ed., Wiley); Rausand, M. & Hoyland, A. (2004) System Reliability Theory (2nd ed., Wiley); ISO 14224 & IEC 61508.</p>

<details>
<summary><h2>Bab 1: Pengantar keandalan dan perbedaannya dengan kualitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar keandalan dan perbedaannya dengan kualitas melalui rangkaian materi: Definisi formal keandalan dalam empat unsur, Perbedaan kualitas awal versus keandalan sepanjang waktu, Dampak keandalan pada keselamatan, biaya, dan reputasi, Item dapat diperbaiki (repairable) vs tidak dapat diperbaiki, Standar dan taksonomi data kegagalan industri (ISO 14224).</p>

  <details>
  <summary><h3>A. Definisi formal keandalan dalam empat unsur</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami probabilitas, fungsi yang diminta, kondisi operasi, dan rentang waktu misi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami probabilitas, fungsi yang diminta, kondisi operasi, dan rentang waktu misi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Definisi formal keandalan dalam empat unsur: memastikan pembaca mampu memahami probabilitas, fungsi yang diminta, kondisi operasi, dan rentang waktu misi.</li><li>Fokus prosedur (3 langkah): Tentukan profil kondisi lingkungan (suhu, beban, getaran).</li><li>Batasan pembahasan: Tidak membahas estimasi parametrik Weibull yang dibahas pada Buku 02 dan Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan $R(t)$ adalah peluang suatu item menjalankan fungsi yang ditentukan tanpa gagal pada kondisi operasi tertentu selama interval waktu $[0, t]$ ($0 \le R(t) \le 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan fungsi minimum dan batas gagal yang terukur; 2. Tentukan profil kondisi lingkungan (suhu, beban, getaran); 3. Tetapkan durasi misi $t$ secara eksplisit sebelum menghitung $R(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $200$ pompa identik yang diuji selama $1000\text{ jam}$, sebanyak $190$ bertahan tanpa gagal. Berapa estimasi keandalan empiris $R(1000)$? <em>Kunci singkat:</em> $R(1000) = 190 / 200 = 0{,}95$ ($95\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi parametrik Weibull yang dibahas pada Buku 02 dan Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Perbedaan kualitas awal versus keandalan sepanjang waktu</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka keandalan seperti 98% tanpa mencantumkan durasi misi dan kondisi beban operasi.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan kualitas awal versus keandalan sepanjang waktu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan cacat manufaktur saat pengiriman dari kinerja selama masa pakai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cacat manufaktur saat pengiriman dari kinerja selama masa pakai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan kualitas awal versus keandalan sepanjang waktu: memastikan pembaca mampu membedakan cacat manufaktur saat pengiriman dari kinerja selama masa pakai.</li><li>Fokus prosedur (3 langkah): Pantau laju klaim garansi per periode operasi.</li><li>Batasan pembahasan: Tidak mengkaji bagan kendali mutu SPC pabrik secara rinci.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas memastikan produk sesuai spesifikasi pada $t = 0$, sedangkan keandalan menilai apakah fungsi tersebut tetap terpenuhi sepanjang $t > 0$ di tangan pengguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan data reject inspeksi akhir pabrik (yield) dari data kegagalan lapangan; 2. Pantau laju klaim garansi per periode operasi; 3. Audit apakah produk cacat laten lolos inspeksi kualitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batch produksi $1000$ unit memiliki $990$ lulus inspeksi awal (yield $99\%$), namun $50$ unit gagal pada tahun pertama. Berapa fraksi tahan hidup dari unit yang terkirim? <em>Kunci singkat:</em> $(990 - 50)/990 \approx 0{,}9495$ ($94{,}95\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji bagan kendali mutu SPC pabrik secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Definisi formal keandalan dalam empat unsur</em>, subbab ini menjadi fondasi langsung untuk <em>Dampak keandalan pada keselamatan, biaya, dan reputasi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira produk dengan nilai cacat nol saat dikirim otomatis memiliki keandalan tinggi selama 5 tahun.</p>

  </details>

  <details>
  <summary><h3>C. Dampak keandalan pada keselamatan, biaya, dan reputasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengkuantifikasi biaya kegagalan tidak terencana terhadap biaya pencegahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi biaya kegagalan tidak terencana terhadap biaya pencegahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Dampak keandalan pada keselamatan, biaya, dan reputasi: memastikan pembaca mampu mengkuantifikasi biaya kegagalan tidak terencana terhadap biaya pencegahan.</li><li>Fokus prosedur (3 langkah): Jumlahkan biaya tenaga kerja dan suku cadang perbaikan.</li><li>Batasan pembahasan: Tidak membahas analisis keuangan NPV multi-tahun secara penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total kepemilikan meliputi biaya investasi awal ditambah biaya downtime, perbaikan darurat, suku cadang, serta potensi risiko keselamatan kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung biaya produksi hilang per jam downtime; 2. Jumlahkan biaya tenaga kerja dan suku cadang perbaikan; 3. Bandingkan penghematan risiko terhadap tambahan biaya desain andal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini produksi kehilangan USD 2000/jam saat berhenti. Jika peningkatan keandalan memangkas downtime dari $40\text{ jam}$ menjadi $10\text{ jam}$ per tahun, berapa penghematannya? <em>Kunci singkat:</em> $(40 - 10) \times 2000 =$ USD $60.000$/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis keuangan NPV multi-tahun secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan kualitas awal versus keandalan sepanjang waktu</em>, subbab ini menjadi fondasi langsung untuk <em>Item dapat diperbaiki (repairable) vs tidak dapat diperbaiki</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai pembelian mesin hanya dari harga beli termurah tanpa menghitung biaya downtime tahunan.</p>

  </details>

  <details>
  <summary><h3>D. Item dapat diperbaiki (repairable) vs tidak dapat diperbaiki</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan penggunaan metrik MTTF versus MTBF secara tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan penggunaan metrik MTTF versus MTBF secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Item dapat diperbaiki (repairable) vs tidak dapat diperbaiki: memastikan pembaca mampu menentukan penggunaan metrik MTTF versus MTBF secara tepat.</li><li>Fokus prosedur (3 langkah): Gunakan MTTF untuk komponen sekali pakai.</li><li>Batasan pembahasan: Tidak membahas proses pembaruan renewal theory untuk sistem kompleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Item non-repairable (seperti sekring atau bantalan sekali pakai) diukur dengan MTTF (Mean Time To Failure), sedangkan item repairable (seperti kompresor atau pompa) diukur dengan MTBF (Mean Time Between Failures).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan apakah aset diganti total atau diperbaiki saat gagal; 2. Gunakan MTTF untuk komponen sekali pakai; 3. Gunakan MTBF hanya untuk sistem dapat diperbaiki dengan waktu antar-gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima bola lampu sekali pakai gagal masing-masing pada $800, 900, 1000, 1100, 1200\text{ jam}$. Berapa nilai MTTF? <em>Kunci singkat:</em> $(800+900+1000+1100+1200)/5 = 1000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses pembaruan renewal theory untuk sistem kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dampak keandalan pada keselamatan, biaya, dan reputasi</em>, subbab ini menjadi fondasi langsung untuk <em>Standar dan taksonomi data kegagalan industri (ISO 14224)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut umur pakai sekring atau chip sekali pakai sebagai MTBF padahal tidak pernah diperbaiki.</p>

  </details>

  <details>
  <summary><h3>E. Standar dan taksonomi data kegagalan industri (ISO 14224)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeragamkan pencatatan mode, mekanisme, dan akar penyebab kegagalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeragamkan pencatatan mode, mekanisme, dan akar penyebab kegagalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Standar dan taksonomi data kegagalan industri (ISO 14224): memastikan pembaca mampu menyeragamkan pencatatan mode, mekanisme, dan akar penyebab kegagalan.</li><li>Fokus prosedur (3 langkah): Catat tanggal gagal, waktu perbaikan, dan kode mode gagal baku.</li><li>Batasan pembahasan: Tidak membahas integrasi skema database CMMS perusahaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar ISO 14224 mengelompokkan batas peralatan, tingkat keparahan gagal (kritis, terdegradasi, insipien), dan mode gagal agar data antar-pabrik dapat dibandingkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas sistem peralatan secara konsisten; 2. Catat tanggal gagal, waktu perbaikan, dan kode mode gagal baku; 3. Pisahkan kegagalan kritis dari gangguan minor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $60$ catatan gangguan mesin, $12$ tergolong gagal kritis, $18$ terdegradasi, dan $30$ insipien. Berapa persen kegagalan kritis? <em>Kunci singkat:</em> $(12 / 60)\times 100\% = 20\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi skema database CMMS perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Item dapat diperbaiki (repairable) vs tidak dapat diperbaiki</em>, subbab ini menjadi fondasi langsung untuk <em>Hubungan matematis $R(t)$, $F(t)$, dan PDF $f(t)$</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis laporan kerusakan dengan kalimat kabur seperti mesin rusak tanpa kode mode dan durasi downtime.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi keandalan $R(t)$, kegagalan $F(t)$, dan laju gagal $h(t)$</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fungsi keandalan $R(t)$, kegagalan $F(t)$, dan laju gagal $h(t)$ melalui rangkaian materi: Hubungan matematis $R(t)$, $F(t)$, dan PDF $f(t)$, Definisi fungsi bahaya (hazard rate) $h(t)$, Konversi antara $h(t)$, bahaya kumulatif $H(t)$, dan $R(t)$, Satuan laju gagal: persen/1000 jam dan FIT, Peluang kegagalan bersyarat (conditional reliability) $R(t_0, t)$.</p>

  <details>
  <summary><h3>A. Hubungan matematis $R(t)$, $F(t)$, dan PDF $f(t)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung peluang gagal kumulatif dan bertahan hidup dari fungsi kepadatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang gagal kumulatif dan bertahan hidup dari fungsi kepadatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Hubungan matematis $R(t)$, $F(t)$, dan PDF $f(t)$: memastikan pembaca mampu menghitung peluang gagal kumulatif dan bertahan hidup dari fungsi kepadatan.</li><li>Fokus prosedur (3 langkah): Hitung $F(t) = 1 - R(t)$ untuk peluang gagal sebelum $t$.</li><li>Batasan pembahasan: Tidak membahas derivasi integral khusus distribusi gamma.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kegagalan kumulatif $F(t) = 1 - R(t) = \int_0^t f(u)\,du$, sehingga fungsi kepadatan peluang kegagalan memenuhi $f(t) = \frac{dF(t)}{dt} = -\frac{dR(t)}{dt}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi fungsi $f(t)$ atau $R(t)$ yang diberikan; 2. Hitung $F(t) = 1 - R(t)$ untuk peluang gagal sebelum $t$; 3. Pastikan syarat batas $R(0)=1$ dan $R(\infty)=0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peluang motor bertahan $5000\text{ jam}$ adalah $R(5000) = 0{,}82$, berapa peluang gagal sebelum $5000\text{ jam}$? <em>Kunci singkat:</em> $F(5000) = 1 - 0{,}82 = 0{,}18$ ($18\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi integral khusus distribusi gamma.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Standar dan taksonomi data kegagalan industri (ISO 14224)</em>, subbab ini menjadi fondasi langsung untuk <em>Definisi fungsi bahaya (hazard rate) $h(t)$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung persentase gagal di beberapa periode tanpa memperhitungkan populasi yang tersisa.</p>

  </details>

  <details>
  <summary><h3>B. Definisi fungsi bahaya (hazard rate) $h(t)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan laju gagal sesaat $h(t)$ dari kepadatan kegagalan $f(t)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan laju gagal sesaat $h(t)$ dari kepadatan kegagalan $f(t)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Definisi fungsi bahaya (hazard rate) $h(t)$: memastikan pembaca mampu membedakan laju gagal sesaat $h(t)$ dari kepadatan kegagalan $f(t)$.</li><li>Fokus prosedur (3 langkah): Bagi $f(t)$ dengan $R(t)$ menggunakan rumus $h(t) = f(t)/R(t)$.</li><li>Batasan pembahasan: Tidak mengulas metode estimasi non-parametrik Nelson-Aalen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi bahaya $h(t) = \frac{f(t)}{R(t)}$ menyatakan kecenderungan sesaat item gagal tepat pada waktu $t$ dengan syarat item masih hidup hingga saat itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $f(t)$ dan $R(t)$ pada titik waktu $t$ yang dievaluasi; 2. Bagi $f(t)$ dengan $R(t)$ menggunakan rumus $h(t) = f(t)/R(t)$; 3. Nyatakan satuan dalam gagal per jam atau FIT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t = 2000\text{ jam}$, diketahui $f(2000) = 0{,}0002/\text{jam}$ dan $R(2000) = 0{,}80$. Berapa laju gagal sesaat $h(2000)$? <em>Kunci singkat:</em> $h(2000) = 0{,}0002 / 0{,}80 = 0{,}00025/\text{jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode estimasi non-parametrik Nelson-Aalen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Hubungan matematis $R(t)$, $F(t)$, dan PDF $f(t)$</em>, subbab ini menjadi fondasi langsung untuk <em>Konversi antara $h(t)$, bahaya kumulatif $H(t)$, dan $R(t)$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai PDF $f(t)$ dengan laju gagal $h(t)$ padahal $R(t)$ sudah turun jauh di bawah $1$.</p>

  </details>

  <details>
  <summary><h3>C. Konversi antara $h(t)$, bahaya kumulatif $H(t)$, dan $R(t)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan keandalan langsung dari profil laju kegagalan terhadap waktu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan keandalan langsung dari profil laju kegagalan terhadap waktu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konversi antara $h(t)$, bahaya kumulatif $H(t)$, dan $R(t)$: memastikan pembaca mampu menurunkan keandalan langsung dari profil laju kegagalan terhadap waktu.</li><li>Fokus prosedur (3 langkah): Evaluasi eksponensial $R(t) = e^{-H(t)}$.</li><li>Batasan pembahasan: Tidak membahas aproksimasi deret Taylor tingkat lanjut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya kumulatif $H(t) = \int_0^t h(u)\,du$ terhubung langsung dengan keandalan melalui persamaan $R(t) = e^{-H(t)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Integralkan fungsi $h(t)$ sepanjang interval $[0, t]$ untuk memperoleh $H(t)$; 2. Evaluasi eksponensial $R(t) = e^{-H(t)}$; 3. Verifikasi nilai $R(t)$ selalu menurun monoton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bahaya kumulatif mencapai $H(1000) = 0{,}20$, berapa peluang bertahan $R(1000)$? <em>Kunci singkat:</em> $R(1000) = e^{-0{,}20} \approx 0{,}8187$ ($81{,}87\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aproksimasi deret Taylor tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Definisi fungsi bahaya (hazard rate) $h(t)$</em>, subbab ini menjadi fondasi langsung untuk <em>Satuan laju gagal: persen/1000 jam dan FIT</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $R(t) = 1 - H(t)$ pada nilai $H(t)$ besar sehingga berisiko menghasilkan peluang negatif.</p>

  </details>

  <details>
  <summary><h3>D. Satuan laju gagal: persen/1000 jam dan FIT</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengonversi satuan industri elektronik dan mekanik dengan presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan industri elektronik dan mekanik dengan presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Satuan laju gagal: persen/1000 jam dan FIT: memastikan pembaca mampu mengonversi satuan industri elektronik dan mekanik dengan presisi.</li><li>Fokus prosedur (3 langkah): Kalikan $\lambda \times 10^9$ untuk memperoleh FIT.</li><li>Batasan pembahasan: Tidak membahas faktor derating suhu Arrhenius pada elektronik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FIT (Failures In Time) didefinisikan sebagai jumlah kegagalan per $10^9$ jam operasi komponen; untuk laju konstan, $1\text{ FIT} = 10^{-9}\text{ gagal/jam}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan laju gagal dasar $\lambda$ dalam satuan gagal/jam; 2. Kalikan $\lambda \times 10^9$ untuk memperoleh FIT; 3. Bagi dengan $\lambda$ untuk memperoleh MTTF $= 1/\lambda$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen sensor memiliki laju gagal konstan $\lambda = 2\times 10^{-6}/\text{jam}$. Berapa nilainya dalam FIT dan MTTF? <em>Kunci singkat:</em> $2\times 10^{-6} \times 10^9 = 2000\text{ FIT}$; $\text{MTTF} = 500.000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas faktor derating suhu Arrhenius pada elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konversi antara $h(t)$, bahaya kumulatif $H(t)$, dan $R(t)$</em>, subbab ini menjadi fondasi langsung untuk <em>Peluang kegagalan bersyarat (conditional reliability) $R(t_0, t)$</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\lambda$ dengan $10^6$ alih-alih $10^9$ saat melaporkan angka FIT.</p>

  </details>

  <details>
  <summary><h3>E. Peluang kegagalan bersyarat (conditional reliability) $R(t_0, t)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung peluang bertahan misi lanjutan bagi aset yang sudah beroperasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang bertahan misi lanjutan bagi aset yang sudah beroperasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peluang kegagalan bersyarat (conditional reliability) $R(t_0, t)$: memastikan pembaca mampu menghitung peluang bertahan misi lanjutan bagi aset yang sudah beroperasi.</li><li>Fokus prosedur (3 langkah): Evaluasi $R(t_0)$ dan $R(t_0 + t)$.</li><li>Batasan pembahasan: Tidak membahas distribusi kondisional multivariat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk aset yang telah bekerja tanpa gagal selama $t_0$, peluang bertahan tambahan selama misi $t$ dirumuskan sebagai $R(t|t_0) = \frac{R(t_0 + t)}{R(t_0)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan umur berjalan $t_0$ dan durasi misi berikutnya $t$; 2. Evaluasi $R(t_0)$ dan $R(t_0 + t)$; 3. Hitung rasio $R(t_0 + t)/R(t_0)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gearbox memiliki $R(5000) = 0{,}85$ dan $R(6000) = 0{,}68$. Jika sudah hidup $5000\text{ jam}$, berapa peluang tahan $1000\text{ jam}$ lagi? <em>Kunci singkat:</em> $0{,}68 / 0{,}85 = 0{,}80$ ($80\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi kondisional multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Satuan laju gagal: persen/1000 jam dan FIT</em>, subbab ini menjadi fondasi langsung untuk <em>Rezim kegagalan dini (infant mortality, $\beta < 1$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh aset otomatis tidak mengenal umur (memoryless) padahal sudah memasuki fase keausan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kurva bathtub dan tiga rezim kegagalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kurva bathtub dan tiga rezim kegagalan melalui rangkaian materi: Rezim kegagalan dini (infant mortality, $\beta < 1$), Rezim umur berguna (useful life, laju gagal konstan), Rezim keausan (wear-out, $\beta > 1$), Pola kegagalan dunia nyata di luar kurva bathtub klasik, Strategi mitigasi teknis pada setiap rezim bathtub.</p>

  <details>
  <summary><h3>A. Rezim kegagalan dini (infant mortality, $\beta < 1$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali akar penyebab cacat manufaktur dan pemasangan di awal operasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali akar penyebab cacat manufaktur dan pemasangan di awal operasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Rezim kegagalan dini (infant mortality, $\beta < 1$): memastikan pembaca mampu mengenali akar penyebab cacat manufaktur dan pemasangan di awal operasi.</li><li>Fokus prosedur (3 langkah): Lakukan uji burn-in atau run-in terkendali sebelum pengiriman.</li><li>Batasan pembahasan: Tidak membahas desain statistik uji ESS (Environmental Stress Screening).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada awal masa pakai, laju gagal $h(t)$ menurun tajam seiring tersaringnya unit cacat akibat salah rakit, kotoran pelumas, atau cacat material laten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan kegagalan pada ratusan jam pertama operasi; 2. Lakukan uji burn-in atau run-in terkendali sebelum pengiriman; 3. Evaluasi akar masalah pemasangan di lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laju gagal pompa turun dari $0{,}008/\text{jam}$ pada bulan ke-1 menjadi $0{,}002/\text{jam}$ pada bulan ke-3. Berapa persen penurunannya? <em>Kunci singkat:</em> $((0{,}008 - 0{,}002)/0{,}008)\times 100\% = 75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain statistik uji ESS (Environmental Stress Screening).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peluang kegagalan bersyarat (conditional reliability) $R(t_0, t)$</em>, subbab ini menjadi fondasi langsung untuk <em>Rezim umur berguna (useful life, laju gagal konstan)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan jadwal penggantian preventif dini pada peralatan yang mengalami infant mortality justru memicu kesalahan rakit baru.</p>

  </details>

  <details>
  <summary><h3>B. Rezim umur berguna (useful life, laju gagal konstan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami sifat acak dan tidak bergantung umur pada periode operasi normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami sifat acak dan tidak bergantung umur pada periode operasi normal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Rezim umur berguna (useful life, laju gagal konstan): memastikan pembaca mampu memahami sifat acak dan tidak bergantung umur pada periode operasi normal.</li><li>Fokus prosedur (3 langkah): Hitung $R(t) = e^{-\lambda t}$ untuk estimasi misi.</li><li>Batasan pembahasan: Tidak membahas uji hipotesis chi-square untuk kebaikan suai eksponensial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bagian dasar kurva bathtub, laju gagal relatif datar ($h(t) = \lambda$ konstan) akibat beban kejutan acak atau variasi lingkungan sehingga berlaku sifat memoryless distribusi eksponensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi bahwa laju gagal bulanan stabil tanpa tren naik/turun; 2. Hitung $R(t) = e^{-\lambda t}$ untuk estimasi misi; 3. Fokuskan pemeliharaan pada inspeksi kondisi bukan overhaul terjadwal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan laju gagal konstan $\lambda = 0{,}0005/\text{jam}$, berapa keandalan selama $1000\text{ jam}$? <em>Kunci singkat:</em> $R(1000) = e^{-0{,}5} \approx 0{,}6065$ ($60{,}65\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis chi-square untuk kebaikan suai eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rezim kegagalan dini (infant mortality, $\beta < 1$)</em>, subbab ini menjadi fondasi langsung untuk <em>Rezim keausan (wear-out, $\beta > 1$)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan overhaul total periodik pada komponen elektronik berpola laju gagal acak konstan.</p>

  </details>

  <details>
  <summary><h3>C. Rezim keausan (wear-out, $\beta > 1$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan kapan pemeliharaan preventif berbasis umur menjadi efektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan pemeliharaan preventif berbasis umur menjadi efektif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Rezim keausan (wear-out, $\beta > 1$): memastikan pembaca mampu menentukan kapan pemeliharaan preventif berbasis umur menjadi efektif.</li><li>Fokus prosedur (3 langkah): Tentukan batas umur ekonomis atau aman sebelum puncak keausan.</li><li>Batasan pembahasan: Tidak membahas estimasi parameter Weibull 3-parameter yang dicakup Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di akhir masa pakai, laju gagal $h(t)$ meningkat tajam akibat mekanisme kumulatif seperti lelah logam, korosi, erosi, dan penuaan termal elastomer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi lonjakan laju gagal seiring bertambahnya jam kerja; 2. Tentukan batas umur ekonomis atau aman sebelum puncak keausan; 3. Rencanakan penggantian preventif terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila laju gagal bantalan naik dari $0{,}001/\text{jam}$ pada $10.000\text{ jam}$ ke $0{,}005/\text{jam}$ pada $15.000\text{ jam}$, berapa faktor kenaikannya? <em>Kunci singkat:</em> $0{,}005 / 0{,}001 = 5{,}0$ kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi parameter Weibull 3-parameter yang dicakup Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rezim umur berguna (useful life, laju gagal konstan)</em>, subbab ini menjadi fondasi langsung untuk <em>Pola kegagalan dunia nyata di luar kurva bathtub klasik</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu hingga seluruh armada masuk fase wear-out sebelum menyiapkan stok suku cadang pengganti.</p>

  </details>

  <details>
  <summary><h3>D. Pola kegagalan dunia nyata di luar kurva bathtub klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami temuan klasik Nowlan-Heap (enam pola kegagalan industri).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami temuan klasik Nowlan-Heap (enam pola kegagalan industri).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pola kegagalan dunia nyata di luar kurva bathtub klasik: memastikan pembaca mampu memahami temuan klasik Nowlan-Heap (enam pola kegagalan industri).</li><li>Fokus prosedur (3 langkah): Cocokkan strategi perawatan (preventif vs kondisional) dengan pola kegagalan aktual.</li><li>Batasan pembahasan: Tidak mengulas metodologi RCM tujuh langkah penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi aviasi Nowlan-Heap menunjukkan sebagian besar komponen kompleks tidak mengikuti kurva bathtub murni, melainkan didominasi kegagalan acak atau kombinasi infant mortality diikuti laju konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan langsung mengasumsikan seluruh aset punya batas umur keausan pasti; 2. Cocokkan strategi perawatan (preventif vs kondisional) dengan pola kegagalan aktual; 3. Gunakan sensor pemantau untuk pola acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari $100$ komponen pabrik hanya $11$ yang menunjukkan pola wear-out jelas, berapa persen yang sebaiknya dipantau berbasis kondisi bukan diganti berdasarkan umur? <em>Kunci singkat:</em> $89\%$ tidak cocok diganti terjadwal murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metodologi RCM tujuh langkah penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rezim keausan (wear-out, $\beta > 1$)</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi mitigasi teknis pada setiap rezim bathtub</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan jadwal penggantian berbasis jam tetap untuk semua katup dan sensor tanpa melihat pola datanya.</p>

  </details>

  <details>
  <summary><h3>E. Strategi mitigasi teknis pada setiap rezim bathtub</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih tindakan rekayasa tepat guna di tiap fase hidup produk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tindakan rekayasa tepat guna di tiap fase hidup produk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Strategi mitigasi teknis pada setiap rezim bathtub: memastikan pembaca mampu memilih tindakan rekayasa tepat guna di tiap fase hidup produk.</li><li>Fokus prosedur (3 langkah): Pilih intervensi yang sesuai mekanisme fisiknya.</li><li>Batasan pembahasan: Tidak mencakup analisis biaya audit pemasok komponen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Infant mortality dikurangi lewat kendali mutu dan commissioning presisi; useful life dijaga dengan margin desain dan derating; wear-out dikendalikan lewat pemilihan material tahan lelah serta pemeliharaan preventif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan mayoritas masalah armada saat ini ke salah satu rezim; 2. Pilih intervensi yang sesuai mekanisme fisiknya; 3. Ukur kembali laju gagal setelah perbaikan diterapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Program commissioning presisi memangkas gagal awal dari $16$ kasus menjadi $4$ kasus per $500$ unit. Berapa persen pengurangannya? <em>Kunci singkat:</em> $((16 - 4)/16)\times 100\% = 75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis biaya audit pemasok komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pola kegagalan dunia nyata di luar kurva bathtub klasik</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan MTTF dan MTBF dari data operasi aktual</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan frekuensi pelumasan untuk mengatasi kegagalan yang sebenarnya berasal dari cacat misalignment awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Metrik dasar MTBF, MTTF, MTTR, dan ketersediaan (availability)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Metrik dasar MTBF, MTTF, MTTR, dan ketersediaan (availability) melalui rangkaian materi: Perhitungan MTTF dan MTBF dari data operasi aktual, Mengukur kemampupeliharaan melalui MTTR, Ketersediaan inheren ($A_i$) vs operasional ($A_o$), Paradoks jumlah 'sembilan' (99% vs 99,9% vs 99,99%), Pengaruh MTBF vs MTTR terhadap peningkatan ketersediaan.</p>

  <details>
  <summary><h3>A. Perhitungan MTTF dan MTBF dari data operasi aktual</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rata-rata waktu antar-kegagalan dengan akurat tanpa bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata waktu antar-kegagalan dengan akurat tanpa bias.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perhitungan MTTF dan MTBF dari data operasi aktual: memastikan pembaca mampu menghitung rata-rata waktu antar-kegagalan dengan akurat tanpa bias.</li><li>Fokus prosedur (3 langkah): Hitung total kejadian kegagalan fungsional.</li><li>Batasan pembahasan: Tidak membahas penyesuaian sensor kanan (right-censoring) yang dibahas di Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTBF dihitung sebagai total waktu operasi efektif dibagi jumlah kegagalan teramati: $\text{MTBF} = \frac{\sum T_{\text{operasi}}}{n_{\text{gagal}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan hanya jam jalan aktif seluruh unit (bukan jam standby); 2. Hitung total kejadian kegagalan fungsional; 3. Bagi total jam operasi dengan jumlah kegagalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat kompresor berjalan masing-masing $2500\text{ jam}$ (total $10.000\text{ jam}$) dan mencatat $5$ kegagalan. Berapa MTBF-nya? <em>Kunci singkat:</em> $10.000 / 5 = 2000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian sensor kanan (right-censoring) yang dibahas di Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi mitigasi teknis pada setiap rezim bathtub</em>, subbab ini menjadi fondasi langsung untuk <em>Mengukur kemampupeliharaan melalui MTTR</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa MTBF $= 2000\text{ jam}$ berarti peluang bertahan $2000\text{ jam}$ adalah $100\%$ (pada eksponensial hanya $36{,}8\%$).</p>

  </details>

  <details>
  <summary><h3>B. Mengukur kemampupeliharaan melalui MTTR</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memecah waktu henti perbaikan menjadi deteksi, tunggu suku cadang, dan aksi teknis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah waktu henti perbaikan menjadi deteksi, tunggu suku cadang, dan aksi teknis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengukur kemampupeliharaan melalui MTTR: memastikan pembaca mampu memecah waktu henti perbaikan menjadi deteksi, tunggu suku cadang, dan aksi teknis.</li><li>Fokus prosedur (3 langkah): Pisahkan waktu aktif perbaikan dari waktu tunggu logistik (MDT).</li><li>Batasan pembahasan: Tidak mencakup pemodelan distribusi lognormal untuk waktu perbaikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTTR (Mean Time To Repair) menyatakan rata-rata durasi pemulihan fungsi dari saat gagal hingga siap operasi kembali: $\text{MTTR} = \frac{\sum T_{\text{perbaikan}}}{n_{\text{perbaikan}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu mulai perbaikan hingga uji coba pasca-perbaikan selesai; 2. Pisahkan waktu aktif perbaikan dari waktu tunggu logistik (MDT); 3. Hitung nilai rata-rata aritmetiknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat perbaikan memakan waktu masing-masing $2, 3, 5, 6\text{ jam}$. Berapa MTTR rata-ratanya? <em>Kunci singkat:</em> $(2+3+5+6)/4 = 4{,}0\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan distribusi lognormal untuk waktu perbaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan MTTF dan MTBF dari data operasi aktual</em>, subbab ini menjadi fondasi langsung untuk <em>Ketersediaan inheren ($A_i$) vs operasional ($A_o$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan waktu tunggu suku cadang $12\text{ jam}$ dari laporan MTTR sehingga kesiapan pabrik tampak tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Ketersediaan inheren ($A_i$) vs operasional ($A_o$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan kesiapan desain teoretis dari kesiapan nyata di pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kesiapan desain teoretis dari kesiapan nyata di pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Ketersediaan inheren ($A_i$) vs operasional ($A_o$): memastikan pembaca mampu membedakan kesiapan desain teoretis dari kesiapan nyata di pabrik.</li><li>Fokus prosedur (3 langkah): Hitung $A_o = \frac{\text{MTBM}}{\text{MTBM}+\text{MDT}}$ untuk kinerja operasi nyata.</li><li>Batasan pembahasan: Tidak membahas simulasi ketersediaan Monte Carlo sistem jaringan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketersediaan inheren hanya mempertimbangkan MTBF dan MTTR aktif: $A_i = \frac{\text{MTBF}}{\text{MTBF}+\text{MTTR}}$, sedangkan $A_o$ turut memasukkan waktu tunggu logistik dan perawatan preventif (MDT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $A_i$ untuk mengevaluasi mutu desain mesin; 2. Hitung $A_o = \frac{\text{MTBM}}{\text{MTBM}+\text{MDT}}$ untuk kinerja operasi nyata; 3. Analisis selisih antara $A_i$ dan $A_o$ sebagai peluang perbaikan logistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memiliki $\text{MTBF} = 980\text{ jam}$ dan $\text{MTTR} = 20\text{ jam}$. Berapa ketersediaan inheren $A_i$? <em>Kunci singkat:</em> $980 / (980 + 20) = 0{,}98$ ($98{,}0\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi ketersediaan Monte Carlo sistem jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengukur kemampupeliharaan melalui MTTR</em>, subbab ini menjadi fondasi langsung untuk <em>Paradoks jumlah 'sembilan' (99% vs 99,9% vs 99,99%)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan SLA $99{,}9\%$ berdasarkan nilai $A_i$ tanpa menyiapkan stok suku cadang kritis.</p>

  </details>

  <details>
  <summary><h3>D. Paradoks jumlah 'sembilan' (99% vs 99,9% vs 99,99%)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan persentase ketersediaan ke jam downtime per tahun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan persentase ketersediaan ke jam downtime per tahun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Paradoks jumlah 'sembilan' (99% vs 99,9% vs 99,99%): memastikan pembaca mampu menerjemahkan persentase ketersediaan ke jam downtime per tahun.</li><li>Fokus prosedur (3 langkah): Kalikan dengan $8760\text{ jam/tahun}$.</li><li>Batasan pembahasan: Tidak membahas kontrak penalti SLA pusat data TI.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $1$ tahun ($8760\text{ jam}$), setiap tambahan satu angka sembilan memangkas anggaran waktu henti sebesar faktor sepuluh: $99\%$ berarti $87{,}6\text{ jam/tahun}$, sedangkan $99{,}9\%$ hanya $8{,}76\text{ jam/tahun}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung fraksi ketidaktersediaan $1 - A$; 2. Kalikan dengan $8760\text{ jam/tahun}$; 3. Evaluasi kelayakan teknis target downtime terhadap MTTR nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa total jam downtime per tahun yang diizinkan pada target ketersediaan $99{,}5\%$? <em>Kunci singkat:</em> $(1 - 0{,}995) \times 8760 = 43{,}8\text{ jam/tahun}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrak penalti SLA pusat data TI.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ketersediaan inheren ($A_i$) vs operasional ($A_o$)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh MTBF vs MTTR terhadap peningkatan ketersediaan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan target ketersediaan $99{,}99\%$ tanpa mendesain redundansi padahal MTTR satu perbaikan saja $4\text{ jam}$.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh MTBF vs MTTR terhadap peningkatan ketersediaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan efektivitas menaikkan keandalan vs mempercepat perbaikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efektivitas menaikkan keandalan vs mempercepat perbaikan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pengaruh MTBF vs MTTR terhadap peningkatan ketersediaan: memastikan pembaca mampu membandingkan efektivitas menaikkan keandalan vs mempercepat perbaikan.</li><li>Fokus prosedur (3 langkah): Bandingkan dengan skenario MTTR dipangkas separuh.</li><li>Batasan pembahasan: Tidak mengulas metode stokastik manajemen inventori suku cadang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila downtime rata-rata didominasi MTTR panjang, investasi pada modularitas dan suku cadang siap pasang sering kali menaikkan ketersediaan lebih cepat dan lebih murah dibanding mendesain ulang komponen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sensitivitas kenaikan $A_i$ bila MTBF digandakan; 2. Bandingkan dengan skenario MTTR dipangkas separuh; 3. Pilih opsi dengan rasio kenaikan ketersediaan per biaya terbaik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\text{MTBF}=100\text{ jam}$ dan $\text{MTTR}=10\text{ jam}$ ($A_i=90{,}9\%$), bandingkan $A_i$ saat MTBF naik ke $200\text{ jam}$ vs MTTR turun ke $5\text{ jam}$. <em>Kunci singkat:</em> Keduanya menghasilkan $200/210 = 100/105 \approx 95{,}24\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode stokastik manajemen inventori suku cadang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Paradoks jumlah 'sembilan' (99% vs 99,9% vs 99,99%)</em>, subbab ini menjadi fondasi langsung untuk <em>Keandalan sistem seri (rantai terlemah)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu meminta desain ulang mahal untuk menaikkan MTBF sambil mengabaikan perbaikan cepat yang bisa memangkas MTTR.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Konfigurasi sistem seri dan paralel dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Konfigurasi sistem seri dan paralel dasar melalui rangkaian materi: Keandalan sistem seri (rantai terlemah), Efek jumlah komponen seri terhadap laju gagal total, Keandalan sistem paralel aktif (redundansi penuh), Redundansi $k$-out-of-$n$ (voting system), Blok diagram keandalan (RBD) gabungan seri-paralel.</p>

  <details>
  <summary><h3>A. Keandalan sistem seri (rantai terlemah)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penurunan keandalan saat komponen terpasang tanpa cadangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan keandalan saat komponen terpasang tanpa cadangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Keandalan sistem seri (rantai terlemah): memastikan pembaca mampu menghitung penurunan keandalan saat komponen terpasang tanpa cadangan.</li><li>Fokus prosedur (3 langkah): Kalikan seluruh nilai keandalan $R_i(t)$.</li><li>Batasan pembahasan: Tidak membahas kegagalan sebab bersama (common cause failure).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem seri yang komponennya saling bebas, seluruh komponen harus hidup agar sistem berfungsi: $R_s(t) = \prod_{i=1}^n R_i(t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi komponen yang bila gagal langsung menghentikan sistem; 2. Kalikan seluruh nilai keandalan $R_i(t)$; 3. Perhatikan bahwa $R_s$ selalu lebih kecil dari komponen terlemahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga sub-sistem seri masing-masing memiliki $R_1 = 0{,}90$, $R_2 = 0{,}95$, dan $R_3 = 0{,}98$. Berapa keandalan total sistem? <em>Kunci singkat:</em> $0{,}90 \times 0{,}95 \times 0{,}98 \approx 0{,}8379$ ($83{,}79\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kegagalan sebab bersama (common cause failure).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh MTBF vs MTTR terhadap peningkatan ketersediaan</em>, subbab ini menjadi fondasi langsung untuk <em>Efek jumlah komponen seri terhadap laju gagal total</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan nilai keandalan komponen seri alih-alih mengalikannya.</p>

  </details>

  <details>
  <summary><h3>B. Efek jumlah komponen seri terhadap laju gagal total</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penjumlahan laju gagal pada komponen eksponensial seri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penjumlahan laju gagal pada komponen eksponensial seri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Efek jumlah komponen seri terhadap laju gagal total: memastikan pembaca mampu menghitung penjumlahan laju gagal pada komponen eksponensial seri.</li><li>Fokus prosedur (3 langkah): Jumlahkan seluruh $\lambda_i$ untuk memperoleh $\lambda_s$.</li><li>Batasan pembahasan: Tidak mencakup penyederhanaan komponen non-eksponensial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk komponen berdistribusi eksponensial saling bebas dalam susunan seri, laju gagal sistem adalah jumlah seluruh laju gagal komponen: $\lambda_s = \sum_{i=1}^n \lambda_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi seluruh laju gagal ke satuan yang sama; 2. Jumlahkan seluruh $\lambda_i$ untuk memperoleh $\lambda_s$; 3. Hitung $\text{MTTF}_s = 1 / \lambda_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepuluh modul identik seri masing-masing punya $\lambda = 0{,}0002/\text{jam}$. Berapa $\lambda_s$ dan $\text{MTTF}_s$? <em>Kunci singkat:</em> $\lambda_s = 0{,}002/\text{jam}$; $\text{MTTF}_s = 500\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyederhanaan komponen non-eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Keandalan sistem seri (rantai terlemah)</em>, subbab ini menjadi fondasi langsung untuk <em>Keandalan sistem paralel aktif (redundansi penuh)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah fitur sensor tambahan yang bersifat kritis seri tidak menurunkan MTBF sistem.</p>

  </details>

  <details>
  <summary><h3>C. Keandalan sistem paralel aktif (redundansi penuh)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung lonjakan keandalan melalui jalur cadangan simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan keandalan melalui jalur cadangan simultan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Keandalan sistem paralel aktif (redundansi penuh): memastikan pembaca mampu menghitung lonjakan keandalan melalui jalur cadangan simultan.</li><li>Fokus prosedur (3 langkah): Kalikan seluruh $F_i$ untuk peluang gagal serentak.</li><li>Batasan pembahasan: Tidak membahas pembagian beban (load sharing) yang mengubah laju gagal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem paralel aktif tetap berfungsi selama sedikitnya satu cabang hidup: $R_p(t) = 1 - \prod_{i=1}^n (1 - R_i(t))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung peluang gagal tiap cabang $F_i = 1 - R_i$; 2. Kalikan seluruh $F_i$ untuk peluang gagal serentak; 3. Kurangkan dari $1$ untuk memperoleh $R_p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa paralel identik masing-masing memiliki $R = 0{,}90$. Berapa keandalan sistem paralelnya? <em>Kunci singkat:</em> $1 - (1 - 0{,}90)^2 = 1 - 0{,}01 = 0{,}99$ ($99\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian beban (load sharing) yang mengubah laju gagal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Efek jumlah komponen seri terhadap laju gagal total</em>, subbab ini menjadi fondasi langsung untuk <em>Redundansi $k$-out-of-$n$ (voting system)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai $R_1 + R_2$ untuk sistem paralel hingga menghasilkan peluang di atas $100\%$.</p>

  </details>

  <details>
  <summary><h3>D. Redundansi $k$-out-of-$n$ (voting system)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menganalisis sistem yang butuh minimal $k$ unit hidup dari $n$ unit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis sistem yang butuh minimal $k$ unit hidup dari $n$ unit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Redundansi $k$-out-of-$n$ (voting system): memastikan pembaca mampu menganalisis sistem yang butuh minimal $k$ unit hidup dari $n$ unit.</li><li>Fokus prosedur (3 langkah): Evaluasi suku binomial untuk $j = k, \dots, n$.</li><li>Batasan pembahasan: Tidak membahas analisis sistem k-out-of-n dengan komponen berbeda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem $k$-out-of-$n$ dengan komponen identik independen mengikuti distribusi binomial: $R(t) = \sum_{j=k}^n \binom{n}{j} R^j (1-R)^{n-j}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah minimum aktif $k$ dan total terpasang $n$; 2. Evaluasi suku binomial untuk $j = k, \dots, n$; 3. Jumlahkan seluruh peluang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem 2-out-of-3 memiliki keandalan tiap unit $R = 0{,}90$. Berapa keandalan sistemnya? <em>Kunci singkat:</em> $3(0{,}90)^2(0{,}10) + (0{,}90)^3 = 0{,}243 + 0{,}729 = 0{,}972$ ($97{,}2\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis sistem k-out-of-n dengan komponen berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Keandalan sistem paralel aktif (redundansi penuh)</em>, subbab ini menjadi fondasi langsung untuk <em>Blok diagram keandalan (RBD) gabungan seri-paralel</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sistem 2-out-of-3 dengan paralel murni 1-out-of-3.</p>

  </details>

  <details>
  <summary><h3>E. Blok diagram keandalan (RBD) gabungan seri-paralel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyederhanakan jaringan sistem nyata bertahap dari dalam ke luar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan jaringan sistem nyata bertahap dari dalam ke luar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Blok diagram keandalan (RBD) gabungan seri-paralel: memastikan pembaca mampu menyederhanakan jaringan sistem nyata bertahap dari dalam ke luar.</li><li>Fokus prosedur (3 langkah): Hitung keandalan tiap cabang paralel lokal.</li><li>Batasan pembahasan: Tidak mencakup metode cut-set untuk jaringan jembatan (bridge).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram blok keandalan (RBD) merepresentasikan logika keberhasilan sistem; blok paralel disederhanakan terlebih dahulu lalu dikalikan secara seri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar aliran logika keberhasilan dari input ke output; 2. Hitung keandalan tiap cabang paralel lokal; 3. Kalikan hasil cabang dengan blok seri tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua komponen paralel ($R=0{,}90$) dipasang seri dengan satu kontroler ($R=0{,}95$). Berapa keandalan totalnya? <em>Kunci singkat:</em> $R_p = 1 - 0{,}1^2 = 0{,}99$; $R_{\text{tot}} = 0{,}99 \times 0{,}95 = 0{,}9405$ ($94{,}05\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode cut-set untuk jaringan jembatan (bridge).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Redundansi $k$-out-of-$n$ (voting system)</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep kegagalan aman (fail-safe) vs berbahaya (fail-dangerous)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur gambar skematik listrik atau perpipaan fisik langsung sebagai RBD tanpa memeriksa logika sukses.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendahuluan keamanan fungsional dan risiko gagal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pendahuluan keamanan fungsional dan risiko gagal melalui rangkaian materi: Konsep kegagalan aman (fail-safe) vs berbahaya (fail-dangerous), Tingkat integritas keselamatan (SIL) menurut IEC 61508, Peran uji bukti (proof test) dalam menurunkan PFDavg, Risiko sebagai hasil kali peluang dan keparahan dampak, Pengaruh kegagalan sebab bersama (common cause failure).</p>

  <details>
  <summary><h3>A. Konsep kegagalan aman (fail-safe) vs berbahaya (fail-dangerous)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan arah kegagalan yang menghentikan proses vs memicu bahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arah kegagalan yang menghentikan proses vs memicu bahaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep kegagalan aman (fail-safe) vs berbahaya (fail-dangerous): memastikan pembaca mampu membedakan arah kegagalan yang menghentikan proses vs memicu bahaya.</li><li>Fokus prosedur (3 langkah): Pisahkan laju gagal aman ($\lambda_S$) dari laju gagal berbahaya ($\lambda_D$).</li><li>Batasan pembahasan: Tidak membahas perhitungan arsitektur perangkat lunak IEC 61508 Part 3.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem proteksi (seperti katup shutdown), fail-safe berarti sistem memicu penghentian saat rusak sehingga mengorbankan produksi, sedangkan fail-dangerous berarti proteksi gagal aktif saat bahaya datang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi posisi aman sistem saat kehilangan daya atau sinyal; 2. Pisahkan laju gagal aman ($\lambda_S$) dari laju gagal berbahaya ($\lambda_D$); 3. Prioritaskan penurunan $\lambda_D$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor memiliki total $\lambda = 1000\text{ FIT}$ dengan fraksi gagal aman $70\%$. Berapa laju gagal berbahayanya? <em>Kunci singkat:</em> $\lambda_D = 1000 \times (1 - 0{,}70) = 300\text{ FIT}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan arsitektur perangkat lunak IEC 61508 Part 3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Blok diagram keandalan (RBD) gabungan seri-paralel</em>, subbab ini menjadi fondasi langsung untuk <em>Tingkat integritas keselamatan (SIL) menurut IEC 61508</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan total laju gagal tanpa memisahkan antara gagal aman dan gagal berbahaya pada perhitungan keselamatan.</p>

  </details>

  <details>
  <summary><h3>B. Tingkat integritas keselamatan (SIL) menurut IEC 61508</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali rentang probabilitas gagal saat diminta (PFDavg) untuk SIL 1–4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali rentang probabilitas gagal saat diminta (PFDavg) untuk SIL 1–4.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Tingkat integritas keselamatan (SIL) menurut IEC 61508: memastikan pembaca mampu mengenali rentang probabilitas gagal saat diminta (PFDavg) untuk SIL 1–4.</li><li>Fokus prosedur (3 langkah): Cocokkan angka ke rentang SIL.</li><li>Batasan pembahasan: Tidak mengulas studi LOPA lengkap untuk industri kimia.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mode permintaan rendah (low demand), IEC 61508 menetapkan SIL 1 ($10^{-2}$ hingga $<10^{-1}$), SIL 2 ($10^{-3}$ hingga $<10^{-2}$), SIL 3 ($10^{-4}$ hingga $<10^{-3}$), dan SIL 4 ($10^{-5}$ hingga $<10^{-4}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai PFDavg fungsi pengaman dari data laju gagal berbahaya dan interval uji; 2. Cocokkan angka ke rentang SIL; 3. Verifikasi toleransi kesalahan perangkat keras (HFT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai PFDavg sebuah sistem pengaman terukur $4\times 10^{-3}$, tingkat SIL berapa yang dipenuhi? <em>Kunci singkat:</em> SIL 2 karena berada di rentang $10^{-3} \le 4\times 10^{-3} < 10^{-2}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas studi LOPA lengkap untuk industri kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep kegagalan aman (fail-safe) vs berbahaya (fail-dangerous)</em>, subbab ini menjadi fondasi langsung untuk <em>Peran uji bukti (proof test) dalam menurunkan PFDavg</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim komponen tunggal memenuhi SIL 3 tanpa verifikasi diagnostik dan redundansi.</p>

  </details>

  <details>
  <summary><h3>C. Peran uji bukti (proof test) dalam menurunkan PFDavg</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung pengaruh interval pengujian berkala terhadap keandalan proteksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengaruh interval pengujian berkala terhadap keandalan proteksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran uji bukti (proof test) dalam menurunkan PFDavg: memastikan pembaca mampu menghitung pengaruh interval pengujian berkala terhadap keandalan proteksi.</li><li>Fokus prosedur (3 langkah): Nyatakan interval proof test $T_I$ dalam jam.</li><li>Batasan pembahasan: Tidak membahas cakupan uji bukti tidak sempurna (imperfect proof test).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk arsitektur 1oo1 sederhana dengan laju gagal berbahaya tak terdeteksi $\lambda_{DU}$ dan interval uji $T_I$, nilai pendekatan adalah $\text{PFD}_{avg} \approx \frac{\lambda_{DU} T_I}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dapatkan nilai $\lambda_{DU}$ dalam satuan gagal/jam; 2. Nyatakan interval proof test $T_I$ dalam jam; 3. Hitung $\lambda_{DU} T_I / 2$ dan evaluasi kepatuhan SIL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor memiliki $\lambda_{DU} = 1\times 10^{-6}/\text{jam}$ dan diuji setahun sekali ($T_I = 8760\text{ jam}$). Berapa $\text{PFD}_{avg}$? <em>Kunci singkat:</em> $(1\times 10^{-6} \times 8760)/2 \approx 4{,}38\times 10^{-3}$ (SIL 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cakupan uji bukti tidak sempurna (imperfect proof test).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Tingkat integritas keselamatan (SIL) menurut IEC 61508</em>, subbab ini menjadi fondasi langsung untuk <em>Risiko sebagai hasil kali peluang dan keparahan dampak</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperpanjang jadwal uji berkala dua kali lipat tanpa menyadari nilai $\text{PFD}_{avg}$ ikut membengkak dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Risiko sebagai hasil kali peluang dan keparahan dampak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memprioritaskan tindakan rekayasa pada mode kegagalan berisiko tertinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprioritaskan tindakan rekayasa pada mode kegagalan berisiko tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Risiko sebagai hasil kali peluang dan keparahan dampak: memastikan pembaca mampu memprioritaskan tindakan rekayasa pada mode kegagalan berisiko tertinggi.</li><li>Fokus prosedur (3 langkah): Estimasikan biaya atau tingkat keparahan dampaknya.</li><li>Batasan pembahasan: Tidak membahas matriks risiko kualitatif korporasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko kuantitatif didekati sebagai $R_{\text{risiko}} = P_{\text{gagal}} \times C_{\text{dampak}}$, sehingga kegagalan berpeluang kecil tetapi berkonsekuensi katastropik tetap wajib dikendalikan ketat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung peluang terjadinya skenario gagal dalam setahun; 2. Estimasikan biaya atau tingkat keparahan dampaknya; 3. Peringkatkan seluruh skenario untuk alokasi anggaran mitigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario A punya peluang $0{,}2/\text{tahun}$ dengan dampak USD 10.000; skenario B punya peluang $0{,}01/\text{tahun}$ dengan dampak USD 500.000. Mana yang berisiko lebih tinggi? <em>Kunci singkat:</em> A = USD 2.000/tahun; B = USD 5.000/tahun (B lebih prioritas).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks risiko kualitatif korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran uji bukti (proof test) dalam menurunkan PFDavg</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh kegagalan sebab bersama (common cause failure)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memfokuskan perbaikan pada gangguan kecil yang sering muncul sambil mengabaikan bahaya langka berbiaya fatal.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh kegagalan sebab bersama (common cause failure)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengapa redundansi tidak selalu menghasilkan keandalan tak terbatas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapa redundansi tidak selalu menghasilkan keandalan tak terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pengaruh kegagalan sebab bersama (common cause failure): memastikan pembaca mampu mengapa redundansi tidak selalu menghasilkan keandalan tak terbatas.</li><li>Fokus prosedur (3 langkah): Kurangi risiko CCF lewat keberagaman teknologi (diversity) dan pemisahan fisik.</li><li>Batasan pembahasan: Tidak mencakup model multiple Greek letter (MGL) lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan sebab bersama (seperti lonjakan listrik, banjir, atau salah kalibrasi sama) mampu melumpuhkan beberapa jalur paralel sekaligus sehingga dimodelkan dengan faktor beta ($\beta$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan laju gagal independen $(1-\beta)\lambda$ dan sebab bersama $\beta\lambda$; 2. Kurangi risiko CCF lewat keberagaman teknologi (diversity) dan pemisahan fisik; 3. Periksa kembali angka PFD sistem redundan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem paralel memiliki $\lambda = 1000\text{ FIT}$ dan faktor $\beta = 0{,}10$ ($10\%$). Berapa laju gagal sebab bersama yang mematahkan redundansi? <em>Kunci singkat:</em> $0{,}10 \times 1000 = 100\text{ FIT}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model multiple Greek letter (MGL) lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Risiko sebagai hasil kali peluang dan keparahan dampak</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep margin keamanan deterministik vs probabilistik</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan $\beta = 0$ saat menghitung keandalan dua sensor identik yang dipasang pada satu pipa dan satu catu daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pengantar interferensi beban-kekuatan (load-strength)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar interferensi beban-kekuatan (load-strength) melalui rangkaian materi: Konsep margin keamanan deterministik vs probabilistik, Indeks keandalan ($\beta_R$) pada distribusi normal saling bebas, Dampak mempersempit variasi (kontrol mutu) terhadap keandalan, Bahaya nilai ekstrem (ekor distribusi) beban dan cacat, Aplikasi beban-kekuatan pada derating komponen.</p>

  <details>
  <summary><h3>A. Konsep margin keamanan deterministik vs probabilistik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa faktor keamanan tetap masih bisa menyisakan peluang gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa faktor keamanan tetap masih bisa menyisakan peluang gagal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep margin keamanan deterministik vs probabilistik: memastikan pembaca mampu memahami mengapa faktor keamanan tetap masih bisa menyisakan peluang gagal.</li><li>Fokus prosedur (3 langkah): Hitung margin keselamatan $M = S - L$.</li><li>Batasan pembahasan: Tidak membahas metode FORM/SORM struktural lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kenyataan, beban ($L$) dan kekuatan material ($S$) sama-sama berupa distribusi acak; kegagalan terjadi pada wilayah tumpang tindih di mana $L > S$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rata-rata dan standar deviasi beban serta kekuatan; 2. Hitung margin keselamatan $M = S - L$; 3. Evaluasi peluang tumpang tindih ekor distribusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata kekuatan material $\mu_S = 300\text{ MPa}$ dan beban puncak $\mu_L = 200\text{ MPa}$. Berapa faktor keamanan rata-rata dan margin rata-ratanya? <em>Kunci singkat:</em> $SF = 300/200 = 1{,}5$; margin $\mu_M = 100\text{ MPa}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode FORM/SORM struktural lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh kegagalan sebab bersama (common cause failure)</em>, subbab ini menjadi fondasi langsung untuk <em>Indeks keandalan ($\beta_R$) pada distribusi normal saling bebas</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap faktor keamanan $1{,}5$ otomatis menjamin nol kegagalan bila variasi beban dan kekuatan sangat lebar.</p>

  </details>

  <details>
  <summary><h3>B. Indeks keandalan ($\beta_R$) pada distribusi normal saling bebas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur jarak margin rata-rata terhadap sebaran gabungannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur jarak margin rata-rata terhadap sebaran gabungannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Indeks keandalan ($\beta_R$) pada distribusi normal saling bebas: memastikan pembaca mampu mengukur jarak margin rata-rata terhadap sebaran gabungannya.</li><li>Fokus prosedur (3 langkah): Hitung simpangan baku gabungan $\sigma_M$.</li><li>Batasan pembahasan: Tidak mencakup kasus beban dan kekuatan berkorelasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S$ dan $L$ berdistribusi normal independen, margin $M = S - L$ memiliki $\mu_M = \mu_S - \mu_L$ dan $\sigma_M = \sqrt{\sigma_S^2 + \sigma_L^2}$, sehingga indeks keandalan adalah $\beta_R = \frac{\mu_S - \mu_L}{\sqrt{\sigma_S^2 + \sigma_L^2}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih rata-rata $\mu_M$; 2. Hitung simpangan baku gabungan $\sigma_M$; 3. Bagi $\mu_M / \sigma_M$ untuk mendapatkan $\beta_R$ dan cari $R = \Phi(\beta_R)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui $\mu_S = 300\text{ MPa}$, $\sigma_S = 30\text{ MPa}$, $\mu_L = 200\text{ MPa}$, dan $\sigma_L = 40\text{ MPa}$. Berapa indeks keandalan $\beta_R$? <em>Kunci singkat:</em> $\sigma_M = \sqrt{900+1600} = 50\text{ MPa}$; $\beta_R = 100/50 = 2{,}0$ ($R \approx 97{,}7\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus beban dan kekuatan berkorelasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep margin keamanan deterministik vs probabilistik</em>, subbab ini menjadi fondasi langsung untuk <em>Dampak mempersempit variasi (kontrol mutu) terhadap keandalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung $\sigma_S + \sigma_L$ secara linier alih-alih akar jumlah kuadrat.</p>

  </details>

  <details>
  <summary><h3>C. Dampak mempersempit variasi (kontrol mutu) terhadap keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan mengapa penurunan standar deviasi sangat efektif menekan gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa penurunan standar deviasi sangat efektif menekan gagal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Dampak mempersempit variasi (kontrol mutu) terhadap keandalan: memastikan pembaca mampu membuktikan mengapa penurunan standar deviasi sangat efektif menekan gagal.</li><li>Fokus prosedur (3 langkah): Terapkan kendali proses statistik untuk memperkecil sebaran.</li><li>Batasan pembahasan: Tidak membahas estimasi biaya peralatan kendali mutu pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan variasi manufaktur ($\sigma_S$) atau meredam fluktuasi beban ($\sigma_L$) memperbesar indeks keandalan $\beta_R$ secara drastis tanpa harus menaikkan ketebalan atau harga material.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah $\sigma_S$ atau $\sigma_L$ yang paling dominan; 2. Terapkan kendali proses statistik untuk memperkecil sebaran; 3. Hitung ulang kenaikan $\beta_R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh sebelumnya ($\mu_M = 100$), bila $\sigma_S$ dan $\sigma_L$ berhasil ditekan hingga $\sigma_M$ turun ke $25\text{ MPa}$, berapa $\beta_R$ baru? <em>Kunci singkat:</em> $100 / 25 = 4{,}0$ ($R \approx 99{,}997\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi biaya peralatan kendali mutu pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Indeks keandalan ($\beta_R$) pada distribusi normal saling bebas</em>, subbab ini menjadi fondasi langsung untuk <em>Bahaya nilai ekstrem (ekor distribusi) beban dan cacat</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menaikkan nilai rata-rata kekuatan material sambil membiarkan proses fabrikasi tak terkendali.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya nilai ekstrem (ekor distribusi) beban dan cacat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali mengapa kegagalan sering dipicu kombinasi beban puncak dan cacat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa kegagalan sering dipicu kombinasi beban puncak dan cacat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Bahaya nilai ekstrem (ekor distribusi) beban dan cacat: memastikan pembaca mampu mengenali mengapa kegagalan sering dipicu kombinasi beban puncak dan cacat.</li><li>Fokus prosedur (3 langkah): Identifikasi potensi cacat mikro produksi.</li><li>Batasan pembahasan: Tidak mengulas teori nilai ekstrem Gumbel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan di lapangan jarang terjadi pada kondisi rata-rata, melainkan saat satu komponen dari ekor bawah distribusi kekuatan kebetulan menerima beban dari ekor atas distribusi operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan data beban puncak ekstrem (bukan hanya beban rata-rata); 2. Identifikasi potensi cacat mikro produksi; 3. Verifikasi desain terhadap skenario terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika batas bawah $S$ berada pada $\mu_S - 3\sigma_S$ ($300 - 90 = 210\text{ MPa}$) dan beban puncak di $\mu_L + 3\sigma_L$ ($100 + 120 = 220\text{ MPa}$), apa risikonya? <em>Kunci singkat:</em> Terjadi tumpang tindih ($220 > 210\text{ MPa}$) sehingga gagal mungkin terjadi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori nilai ekstrem Gumbel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dampak mempersempit variasi (kontrol mutu) terhadap keandalan</em>, subbab ini menjadi fondasi langsung untuk <em>Aplikasi beban-kekuatan pada derating komponen</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain komponen hanya menggunakan data beban rata-rata harian tanpa memperhitungkan lonjakan start-up.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi beban-kekuatan pada derating komponen</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu meningkatkan umur pakai dengan sengaja menurunkan beban kerja dibanding kapasitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan umur pakai dengan sengaja menurunkan beban kerja dibanding kapasitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Aplikasi beban-kekuatan pada derating komponen: memastikan pembaca mampu meningkatkan umur pakai dengan sengaja menurunkan beban kerja dibanding kapasitas.</li><li>Fokus prosedur (3 langkah): Terapkan faktor derating sesuai kekritisan aplikasi.</li><li>Batasan pembahasan: Tidak membahas standar derating militer MIL-STD lengkap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derating berarti mengoperasikan komponen jauh di bawah batas maksimumnya (mis. $50$–$70\%$ rating tegangan atau daya) guna menurunkan laju kegagalan akibat panas dan beban puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rating maksimum pabrikan; 2. Terapkan faktor derating sesuai kekritisan aplikasi; 3. Hitung ulang suhu operasi dan laju gagal pasca-derating.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitor berating $100\text{ V}$ dioperasikan pada tegangan kerja $60\text{ V}$. Berapa persen faktor derating tegangannya? <em>Kunci singkat:</em> $60 / 100 = 0{,}60$ ($60\%$ rating, margin $40\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar derating militer MIL-STD lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Bahaya nilai ekstrem (ekor distribusi) beban dan cacat</em>, subbab ini menjadi fondasi langsung untuk <em>Data gagal lengkap (complete data) vs tersensor kanan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan penggerak listrik pada $100\%$ arus puncak sepanjang hari di lingkungan bersuhu tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengantar pengumpulan data lapangan dan penyensoran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar pengumpulan data lapangan dan penyensoran melalui rangkaian materi: Data gagal lengkap (complete data) vs tersensor kanan, Perhitungan estimasi rata-rata sederhana dari data tersensor, Kualitas log pemeliharaan dan bias pencatatan, Perbedaan waktu kalender, jam jalan, dan siklus beban, Langkah awal menyusun profil keandalan armada.</p>

  <details>
  <summary><h3>A. Data gagal lengkap (complete data) vs tersensor kanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa unit yang masih hidup wajib ikut dihitung dalam analisis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa unit yang masih hidup wajib ikut dihitung dalam analisis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Data gagal lengkap (complete data) vs tersensor kanan: memastikan pembaca mampu memahami mengapa unit yang masih hidup wajib ikut dihitung dalam analisis.</li><li>Fokus prosedur (3 langkah): Tandai status F atau S pada lembar data.</li><li>Batasan pembahasan: Tidak membahas perhitungan regresi maksimum likelihood sensor interval.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data tersensor kanan (right-censored / suspended) adalah unit yang belum gagal saat pengamatan dihentikan atau dilepas untuk alasan lain; mengabaikannya akan membuat umur produk terlihat jauh lebih pendek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat setiap jam kerja unit hingga waktu gagal (F) atau akhir studi (S); 2. Tandai status F atau S pada lembar data; 3. Sertakan seluruh unit S dalam penyebut eksposur waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $10$ unit yang diuji $1000\text{ jam}$, $2$ gagal (pada $400$ dan $600\text{ jam}$) dan $8$ masih hidup. Berapa total jam operasi? <em>Kunci singkat:</em> $400 + 600 + 8(1000) = 9000\text{ jam}$ (bukan $1000\text{ jam}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan regresi maksimum likelihood sensor interval.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Aplikasi beban-kekuatan pada derating komponen</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan estimasi rata-rata sederhana dari data tersensor</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus $8$ unit yang masih sehat lalu melaporkan MTTF hanya $(400+600)/2 = 500\text{ jam}$.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan estimasi rata-rata sederhana dari data tersensor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung nilai laju gagal tak bias pada uji berbatas waktu (type-I censoring).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai laju gagal tak bias pada uji berbatas waktu (type-I censoring).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perhitungan estimasi rata-rata sederhana dari data tersensor: memastikan pembaca mampu menghitung nilai laju gagal tak bias pada uji berbatas waktu (type-I censoring).</li><li>Fokus prosedur (3 langkah): Pastikan jumlah kegagalan $r \ge 1$.</li><li>Batasan pembahasan: Tidak membahas kasus nol kegagalan ($r = 0$) dengan batas kepercayaan chi-square.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada asumsi laju gagal konstan dengan total jam eksposur $T_{\text{tot}}$ dan $r$ kegagalan, estimasi tak bias laju gagal adalah $\hat{\lambda} = r / T_{\text{tot}}$ dan $\widehat{\text{MTBF}} = T_{\text{tot}} / r$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan waktu gagal dan waktu unit tersensor untuk mendapatkan $T_{\text{tot}}$; 2. Pastikan jumlah kegagalan $r \ge 1$; 3. Hitung $\widehat{\text{MTBF}} = T_{\text{tot}}/r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh sebelumnya ($T_{\text{tot}} = 9000\text{ jam}$, $r = 2$), berapa estimasi $\hat{\lambda}$ dan $\widehat{\text{MTBF}}$? <em>Kunci singkat:</em> $\hat{\lambda} = 2/9000 \approx 2{,}22\times 10^{-4}/\text{jam}$; $\widehat{\text{MTBF}} = 4500\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus nol kegagalan ($r = 0$) dengan batas kepercayaan chi-square.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Data gagal lengkap (complete data) vs tersensor kanan</em>, subbab ini menjadi fondasi langsung untuk <em>Kualitas log pemeliharaan dan bias pencatatan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi total jam uji hanya dengan jumlah unit awal alih-alih jumlah kegagalan aktual.</p>

  </details>

  <details>
  <summary><h3>C. Kualitas log pemeliharaan dan bias pencatatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatasi data yang hilang, jam operasi tak tercatat, dan salah kode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatasi data yang hilang, jam operasi tak tercatat, dan salah kode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kualitas log pemeliharaan dan bias pencatatan: memastikan pembaca mampu mengatasi data yang hilang, jam operasi tak tercatat, dan salah kode.</li><li>Fokus prosedur (3 langkah): Latih operator membedakan perbaikan korektif dari inspeksi rutin.</li><li>Batasan pembahasan: Tidak mencakup desain alur kerja digital CMMS.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis keandalan sehebat apa pun akan menyesatkan bila teknisi lupa mencatat jam meteran, mencampur perawatan preventif dengan gagal tak terencana, atau tidak mencatat tanggal mulai downtime.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit kelengkapan kolom tanggal, jam jalan, mode gagal, dan tindakan; 2. Latih operator membedakan perbaikan korektif dari inspeksi rutin; 3. Bersihkan duplikat tiket kerja sebelum analisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $200$ tiket kerusakan, $30$ tidak memiliki data jam jalan mesin. Berapa persen data yang valid? <em>Kunci singkat:</em> $((200 - 30)/200)\times 100\% = 85\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain alur kerja digital CMMS.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan estimasi rata-rata sederhana dari data tersensor</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan waktu kalender, jam jalan, dan siklus beban</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan data tiket tanpa memverifikasi apakah penyebabnya gagal mesin atau kekurangan bahan baku.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan waktu kalender, jam jalan, dan siklus beban</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih metrik eksposur yang paling mewakili mekanisme degradasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metrik eksposur yang paling mewakili mekanisme degradasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan waktu kalender, jam jalan, dan siklus beban: memastikan pembaca mampu memilih metrik eksposur yang paling mewakili mekanisme degradasi.</li><li>Fokus prosedur (3 langkah): Pilih sumbu waktu eksposur yang relevan.</li><li>Batasan pembahasan: Tidak membahas regresi kovariat beban Cox Proportional Hazards.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen yang mengalami kelelahan mekanis (seperti engsel atau pegas) lebih tepat diukur berdasarkan jumlah siklus, pompa berdasarkan jam jalan aktif, dan segel karet berdasarkan umur kalender.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pemicu utama degradasi fisik komponen; 2. Pilih sumbu waktu eksposur yang relevan; 3. Konsistenkan satuan pada seluruh unit armada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katup buka-tutup beroperasi $12$ siklus/jam selama $8\text{ jam/hari}$. Dalam $300\text{ hari/tahun}$, berapa total siklus eksposurnya? <em>Kunci singkat:</em> $12 \times 8 \times 300 = 28.800\text{ siklus/tahun}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi kovariat beban Cox Proportional Hazards.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kualitas log pemeliharaan dan bias pencatatan</em>, subbab ini menjadi fondasi langsung untuk <em>Langkah awal menyusun profil keandalan armada</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis umur ban atau sabuk konveyor yang jarang dipakai berdasarkan umur kalender pembelian semata.</p>

  </details>

  <details>
  <summary><h3>E. Langkah awal menyusun profil keandalan armada</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah catatan mentah bengkel menjadi grafik Pareto dan ringkasan MTBF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah catatan mentah bengkel menjadi grafik Pareto dan ringkasan MTBF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Langkah awal menyusun profil keandalan armada: memastikan pembaca mampu mengubah catatan mentah bengkel menjadi grafik Pareto dan ringkasan MTBF.</li><li>Fokus prosedur (3 langkah): Urutkan dari terbesar ke terkecil dan hitung persen kumulatif.</li><li>Batasan pembahasan: Tidak membahas pemodelan data Weibull mendalam yang ada di Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah praktis pertama adalah mengurutkan aset berdasarkan total jam downtime (Pareto) sehingga insinyur segera fokus memperbaiki sedikit jenis masalah yang menimbulkan mayoritas kerugian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Agregasi total jam downtime per mode gagal atau per mesin; 2. Urutkan dari terbesar ke terkecil dan hitung persen kumulatif; 3. Fokuskan studi mendalam pada kelompok $20\%$ teratas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga mode gagal teratas menyumbang $180\text{ jam}$ dari total $240\text{ jam}$ downtime setahun. Berapa persentase kontribusinya? <em>Kunci singkat:</em> $(180 / 240)\times 100\% = 75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan data Weibull mendalam yang ada di Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan waktu kalender, jam jalan, dan siklus beban</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi awal keandalan sistem pompa pendingin pabrik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai analisis keandalan dari rumus statistik rumit sebelum menyusun tabel Pareto downtime sederhana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus terpadu dan dasar perencanaan keandalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi kasus terpadu dan dasar perencanaan keandalan melalui rangkaian materi: Evaluasi awal keandalan sistem pompa pendingin pabrik, Memilih strategi peningkatan: desain ulang vs redundansi vs perawatan, Menetapkan spesifikasi keandalan yang dapat diuji dalam kontrak, Peran manusia dan faktor kesalahan operasi dalam keandalan, Integrasi awal dengan siklus hidup desain untuk keandalan (DfR).</p>

  <details>
  <summary><h3>A. Evaluasi awal keandalan sistem pompa pendingin pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan seri, paralel, MTBF, dan ketersediaan dalam satu studi kasus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan seri, paralel, MTBF, dan ketersediaan dalam satu studi kasus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi awal keandalan sistem pompa pendingin pabrik: memastikan pembaca mampu menggabungkan seri, paralel, MTBF, dan ketersediaan dalam satu studi kasus.</li><li>Fokus prosedur (3 langkah): Kalikan dengan keandalan panel listrik seri.</li><li>Batasan pembahasan: Tidak membahas pemodelan hidrolik pipa dan kavitasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua pompa pendingin ($R = 0{,}92$ per unit) dipasang paralel untuk cadangan, disuplai satu panel listrik ($R = 0{,}98$) seri; analisis gabungan mengidentifikasi apakah titik terlemah ada di pompa atau suplai daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung keandalan cabang pompa paralel; 2. Kalikan dengan keandalan panel listrik seri; 3. Bandingkan kontribusi peluang gagal kedua blok tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa keandalan total sistem pompa pendingin tersebut? <em>Kunci singkat:</em> $R_p = 1 - (0{,}08)^2 = 0{,}9936$; $R_{\text{tot}} = 0{,}9936 \times 0{,}98 \approx 0{,}9737$ ($97{,}37\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan hidrolik pipa dan kavitasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Langkah awal menyusun profil keandalan armada</em>, subbab ini menjadi fondasi langsung untuk <em>Memilih strategi peningkatan: desain ulang vs redundansi vs perawatan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah pompa cadangan ketiga padahal peluang gagal terbesar justru berasal dari panel listrik tunggal seri.</p>

  </details>

  <details>
  <summary><h3>B. Memilih strategi peningkatan: desain ulang vs redundansi vs perawatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menimbang efektivitas teknis dan anggaran untuk memenuhi target $R(t)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang efektivitas teknis dan anggaran untuk memenuhi target $R(t)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Memilih strategi peningkatan: desain ulang vs redundansi vs perawatan: memastikan pembaca mampu menimbang efektivitas teknis dan anggaran untuk memenuhi target $R(t)$.</li><li>Fokus prosedur (3 langkah): Estimasi biaya dan dampak teknis ketiga opsi.</li><li>Batasan pembahasan: Tidak mencakup analisis arus kas diskon proyek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika target keandalan sistem tak tercapai, pilihan intervensi mencakup penggantian komponen lebih andal, penambahan redundansi paralel, atau pemangkasan MTTR lewat persediaan suku cadang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih antara keandalan saat ini dan target; 2. Estimasi biaya dan dampak teknis ketiga opsi; 3. Pilih opsi berbiaya total terendah yang lolos batas keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan satu unit paralel berbiaya USD 15.000 menaikkan $R$ dari $0{,}90$ menjadi $0{,}99$, sementara desain ulang berbiaya USD 40.000 hanya mencapai $0{,}96$. Mana lebih efektif? <em>Kunci singkat:</em> Redundansi paralel karena lebih murah USD 25.000 dan memberi $R$ lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis arus kas diskon proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi awal keandalan sistem pompa pendingin pabrik</em>, subbab ini menjadi fondasi langsung untuk <em>Menetapkan spesifikasi keandalan yang dapat diuji dalam kontrak</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih redundansi tanpa mengecek risiko kegagalan sebab bersama dan tambahan beban perawatan.</p>

  </details>

  <details>
  <summary><h3>C. Menetapkan spesifikasi keandalan yang dapat diuji dalam kontrak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari target kabur dengan menyatakan misi, kondisi, dan kriteria lulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari target kabur dengan menyatakan misi, kondisi, dan kriteria lulus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menetapkan spesifikasi keandalan yang dapat diuji dalam kontrak: memastikan pembaca mampu menghindari target kabur dengan menyatakan misi, kondisi, dan kriteria lulus.</li><li>Fokus prosedur (3 langkah): Lampirkan definisi apa yang terhitung gagal vs gangguan minor.</li><li>Batasan pembahasan: Tidak mengulas uji demonstrasi keandalan binomial berkepercayaan 95%.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi kontrak keandalan yang sah wajib memuat nilai target (mis. $R(1000) \ge 0{,}95$), tingkat kepercayaan statistik, definisi kegagalan, serta profil lingkungan operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan batas numerik MTBF atau $R(t)$ secara tegas; 2. Lampirkan definisi apa yang terhitung gagal vs gangguan minor; 3. Tetapkan metode uji penerimaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kontrak menuntut $\text{MTBF} \ge 2000\text{ jam}$ pada uji $6000\text{ jam}$ dengan $2$ kegagalan. Apakah nilai titiknya lulus? <em>Kunci singkat:</em> $\widehat{\text{MTBF}} = 6000/2 = 3000\text{ jam} \ge 2000\text{ jam}$ (lulus titik).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji demonstrasi keandalan binomial berkepercayaan 95%.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Memilih strategi peningkatan: desain ulang vs redundansi vs perawatan</em>, subbab ini menjadi fondasi langsung untuk <em>Peran manusia dan faktor kesalahan operasi dalam keandalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kalimat kontrak seperti produk harus tahan lama dan jarang rusak tanpa angka terukur.</p>

  </details>

  <details>
  <summary><h3>D. Peran manusia dan faktor kesalahan operasi dalam keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa kegagalan lapangan tidak hanya disebabkan keausan mekanik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa kegagalan lapangan tidak hanya disebabkan keausan mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran manusia dan faktor kesalahan operasi dalam keandalan: memastikan pembaca mampu memahami mengapa kegagalan lapangan tidak hanya disebabkan keausan mekanik.</li><li>Fokus prosedur (3 langkah): Terapkan desain anti-salah (poka-yoke) dan daftar periksa visual.</li><li>Batasan pembahasan: Tidak membahas analisis keandalan manusia (HRA) kuantitatif nuklir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan manusia saat perakitan, kalibrasi, atau pengoperasian sering memicu lonjakan infant mortality meskipun kualitas material dari pemasok sangat baik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi langkah rawan salah (mis. konektor simetris atau torsi baut kritis); 2. Terapkan desain anti-salah (poka-yoke) dan daftar periksa visual; 3. Pantau tren gagal pasca-pemeliharaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $40$ kegagalan setelah jadwal overhaul, $10$ berasal dari baut kurang kencang atau segel terjepit. Berapa persen porsi human error? <em>Kunci singkat:</em> $(10 / 40)\times 100\% = 25\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis keandalan manusia (HRA) kuantitatif nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menetapkan spesifikasi keandalan yang dapat diuji dalam kontrak</em>, subbab ini menjadi fondasi langsung untuk <em>Integrasi awal dengan siklus hidup desain untuk keandalan (DfR)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pemasok suku cadang ketika lonjakan kerusakan selalu terjadi tepat setelah perawatan internal.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi awal dengan siklus hidup desain untuk keandalan (DfR)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memasukkan pertimbangan keandalan sejak tahap konsep agar biaya perbaikan rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan pertimbangan keandalan sejak tahap konsep agar biaya perbaikan rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Integrasi awal dengan siklus hidup desain untuk keandalan (DfR): memastikan pembaca mampu memasukkan pertimbangan keandalan sejak tahap konsep agar biaya perbaikan rendah.</li><li>Fokus prosedur (3 langkah): Lakukan kajian risiko mode gagal pada tiap revisi gambar.</li><li>Batasan pembahasan: Tidak membahas standar manajemen mutu ISO 9001.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah desain pada tahap konsep jauh lebih murah dibandingkan memperbaiki kegagalan setelah produk diproduksi massal; aktivitas DfR mencakup FMEA, derating, dan uji awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target keandalan di awal perancangan; 2. Lakukan kajian risiko mode gagal pada tiap revisi gambar; 3. Validasi prototipe sebelum rilis produksi massal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya perbaikan cacat desain pada tahap konsep adalah USD 1.000, pada prototipe USD 10.000, dan di lapangan USD 100.000. Berapa rasio penalti bila terlambat ke lapangan? <em>Kunci singkat:</em> $100$ kali lebih mahal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar manajemen mutu ISO 9001.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran manusia dan faktor kesalahan operasi dalam keandalan</em>, subbab ini menjadi fondasi langsung untuk <em>Fungsi keandalan, PDF, dan MTTF distribusi eksponensial</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Baru memikirkan keandalan setelah ribuan produk sudah terlanjur terjual dan klaim garansi membengkak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemodelan kegagalan eksponensial dan sifat memoryless</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemodelan kegagalan eksponensial dan sifat memoryless melalui rangkaian materi: Fungsi keandalan, PDF, dan MTTF distribusi eksponensial, Makna peluang bertahan tepat pada umur MTTF ($36{,}8\%$), Implikasi sifat memoryless pada jadwal perawatan, Menghitung laju gagal dari batas target keandalan, Penjumlahan waktu antar-gagal dan proses Poisson homogen (HPP).</p>

  <details>
  <summary><h3>A. Fungsi keandalan, PDF, dan MTTF distribusi eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung parameter dasar distribusi eksponensial satu parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung parameter dasar distribusi eksponensial satu parameter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Fungsi keandalan, PDF, dan MTTF distribusi eksponensial: memastikan pembaca mampu menghitung parameter dasar distribusi eksponensial satu parameter.</li><li>Fokus prosedur (3 langkah): Evaluasi $R(t) = e^{-\lambda t}$ pada waktu misi.</li><li>Batasan pembahasan: Tidak membahas estimasi selang kepercayaan Weibull pada Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi eksponensial dengan laju gagal konstan $\lambda > 0$ memiliki $R(t) = e^{-\lambda t}$, $f(t) = \lambda e^{-\lambda t}$, $h(t) = \lambda$, dan $\text{MTTF} = 1/\lambda$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan laju gagal $\lambda$ dari data atau MTTF; 2. Evaluasi $R(t) = e^{-\lambda t}$ pada waktu misi; 3. Pastikan asumsi laju gagal konstan memang valid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen memiliki $\text{MTTF} = 4000\text{ jam}$ ($\lambda = 2{,}5\times 10^{-4}/\text{jam}$). Berapa $R(1000)$? <em>Kunci singkat:</em> $e^{-0{,}25} \approx 0{,}7788$ ($77{,}88\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi selang kepercayaan Weibull pada Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Integrasi awal dengan siklus hidup desain untuk keandalan (DfR)</em>, subbab ini menjadi fondasi langsung untuk <em>Makna peluang bertahan tepat pada umur MTTF ($36{,}8\%$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan distribusi eksponensial untuk keausan mekanik murni yang laju gagalnya terus menanjak.</p>

  </details>

  <details>
  <summary><h3>B. Makna peluang bertahan tepat pada umur MTTF ($36{,}8\%$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu meluruskan kesalahpahaman umum bahwa MTTF adalah umur median produk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meluruskan kesalahpahaman umum bahwa MTTF adalah umur median produk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Makna peluang bertahan tepat pada umur MTTF ($36{,}8\%$): memastikan pembaca mampu meluruskan kesalahpahaman umum bahwa MTTF adalah umur median produk.</li><li>Fokus prosedur (3 langkah): Hitung umur median $B_{50} = \ln(2)/\lambda \approx 0{,}693\,\text{MTTF}$.</li><li>Batasan pembahasan: Tidak membahas perhitungan median rank untuk data sampel kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada distribusi eksponensial, tepat di $t = \text{MTTF} = 1/\lambda$, nilai $R(\text{MTTF}) = e^{-1} \approx 0{,}3679$, artinya $63{,}2\%$ populasi justru sudah gagal sebelum mencapai MTTF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan umur misi terhadap nilai MTTF; 2. Hitung umur median $B_{50} = \ln(2)/\lambda \approx 0{,}693\,\text{MTTF}$; 3. Gunakan umur $B_{10}$ untuk perencanaan garansi konservatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\text{MTTF} = 10.000\text{ jam}$, berapa umur median $B_{50}$ dan umur $B_{10}$ ($-\ln(0{,}9)/\lambda$)? <em>Kunci singkat:</em> $B_{50} \approx 6931\text{ jam}$; $B_{10} \approx 1054\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan median rank untuk data sampel kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Fungsi keandalan, PDF, dan MTTF distribusi eksponensial</em>, subbab ini menjadi fondasi langsung untuk <em>Implikasi sifat memoryless pada jadwal perawatan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan masa garansi sama dengan nilai MTTF tanpa menyadari lebih dari separuh unit akan rusak sebelum garansi habis.</p>

  </details>

  <details>
  <summary><h3>C. Implikasi sifat memoryless pada jadwal perawatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan mengapa penggantian preventif tidak berguna bagi laju gagal konstan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa penggantian preventif tidak berguna bagi laju gagal konstan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Implikasi sifat memoryless pada jadwal perawatan: memastikan pembaca mampu membuktikan mengapa penggantian preventif tidak berguna bagi laju gagal konstan.</li><li>Fokus prosedur (3 langkah): Hentikan jadwal penggantian preventif berbasis jam bila laju benar-benar datar.</li><li>Batasan pembahasan: Tidak mencakup optimasi interval penggantian untuk sistem wear-out.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat tanpa ingatan menyatakan $R(t|t_0) = R(t)$, sehingga unit lama yang masih hidup memiliki peluang bertahan misi berikutnya persis sama dengan unit baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah laju gagal konstan terhadap waktu operasi; 2. Hentikan jadwal penggantian preventif berbasis jam bila laju benar-benar datar; 3. Alihkan sumber daya ke pemantauan kondisi atau redundansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modul elektronik ($\lambda = 0{,}001/\text{jam}$) sudah beroperasi $500\text{ jam}$. Berapa peluang bertahan $100\text{ jam}$ lagi dibanding unit baru? <em>Kunci singkat:</em> Sama-sama $e^{-0{,}1} \approx 0{,}9048$ ($90{,}48\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi interval penggantian untuk sistem wear-out.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Makna peluang bertahan tepat pada umur MTTF ($36{,}8\%$)</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung laju gagal dari batas target keandalan</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti modul elektronik sehat tiap tahun demi mencegah gagal padahal unit baru berisiko infant mortality sama.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung laju gagal dari batas target keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan batas maksimum $\lambda$ yang diizinkan untuk misi tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan batas maksimum $\lambda$ yang diizinkan untuk misi tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung laju gagal dari batas target keandalan: memastikan pembaca mampu menurunkan batas maksimum $\lambda$ yang diizinkan untuk misi tertentu.</li><li>Fokus prosedur (3 langkah): Hitung $\lambda_{\text{maks}} = -\ln(R_{\text{target}})/t$.</li><li>Batasan pembahasan: Tidak membahas alokasi keandalan antar subsistem ARINC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari $R(t) = e^{-\lambda t}$, nilai laju gagal maksimum agar memenuhi target $R_{\text{target}}$ selama misi $t$ adalah $\lambda_{\text{maks}} = \frac{-\ln(R_{\text{target}})}{t}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target $R_{\text{target}}$ dan durasi misi $t$; 2. Hitung $\lambda_{\text{maks}} = -\ln(R_{\text{target}})/t$; 3. Konversikan ke minimum $\text{MTTF} = 1/\lambda_{\text{maks}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Agar mencapai $R(1000) \ge 0{,}95$, berapa $\lambda_{\text{maks}}$ dan MTTF minimum yang dibutuhkan? <em>Kunci singkat:</em> $\lambda_{\text{maks}} = -\ln(0{,}95)/1000 \approx 5{,}13\times 10^{-5}/\text{jam}$; $\text{MTTF} \ge 19.496\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alokasi keandalan antar subsistem ARINC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Implikasi sifat memoryless pada jadwal perawatan</em>, subbab ini menjadi fondasi langsung untuk <em>Penjumlahan waktu antar-gagal dan proses Poisson homogen (HPP)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira target $R(1000) = 0{,}95$ cukup dipenuhi oleh $\text{MTTF} = 1000\text{ jam}$.</p>

  </details>

  <details>
  <summary><h3>E. Penjumlahan waktu antar-gagal dan proses Poisson homogen (HPP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memodelkan jumlah kejadian gagal berulang dalam selang waktu tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan jumlah kejadian gagal berulang dalam selang waktu tetap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Penjumlahan waktu antar-gagal dan proses Poisson homogen (HPP): memastikan pembaca mampu memodelkan jumlah kejadian gagal berulang dalam selang waktu tetap.</li><li>Fokus prosedur (3 langkah): Evaluasi $P(k)$ untuk menentukan kebutuhan stok suku cadang.</li><li>Batasan pembahasan: Tidak membahas proses Poisson tak homogen (NHPP) yang dibahas di buku repairable systems.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk item yang langsung diperbaiki ke kondisi sama baik dengan laju konstan $\lambda$, jumlah kegagalan dalam waktu $t$ mengikuti distribusi Poisson $P(k) = \frac{(\lambda t)^k e^{-\lambda t}}{k!}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata jumlah kegagalan $\mu = \lambda t$; 2. Evaluasi $P(k)$ untuk menentukan kebutuhan stok suku cadang; 3. Pastikan peluang kehabisan stok cukup rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata kegagalan katup adalah $\lambda t = 2$ kasus/bulan. Berapa peluang terjadi tepat $0$ kegagalan dalam sebulan? <em>Kunci singkat:</em> $P(0) = e^{-2} \approx 0{,}1353$ ($13{,}53\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses Poisson tak homogen (NHPP) yang dibahas di buku repairable systems.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung laju gagal dari batas target keandalan</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan mekanisme gagal elektronik vs mekanik</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan suku cadang hanya sebanyak rata-rata kegagalan bulanan sehingga risiko kehabisan stok mendekati 50%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pengantar analisis laju gagal komponen mekanik vs elektronik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar analisis laju gagal komponen mekanik vs elektronik melalui rangkaian materi: Perbedaan mekanisme gagal elektronik vs mekanik, Efek suhu pada laju gagal elektronik (faktor Arrhenius), Peran pelumasan dan kebersihan pada umur komponen mekanik, Konsep dasar umur kelelahan $L_{10}$ pada bantalan, Sumber data keandalan umum dan kehati-hatian pemakaiannya.</p>

  <details>
  <summary><h3>A. Perbedaan mekanisme gagal elektronik vs mekanik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa data katalog elektronik tak cocok diterapkan mentah pada mekanik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa data katalog elektronik tak cocok diterapkan mentah pada mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan mekanisme gagal elektronik vs mekanik: memastikan pembaca mampu memahami mengapa data katalog elektronik tak cocok diterapkan mentah pada mekanik.</li><li>Fokus prosedur (3 langkah): Gunakan model derating suhu/tegangan untuk elektronik.</li><li>Batasan pembahasan: Tidak membahas fisika kegagalan mikroelektronika secara mendalam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen elektronik banyak didominasi laju gagal mendekati konstan karena cacat dielektrik dan suhu, sedangkan komponen mekanik hampir selalu mengalami kelelahan siklik, keausan, dan korosi yang bergantung beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan daftar komponen elektronik dan mekanik dalam BOM; 2. Gunakan model derating suhu/tegangan untuk elektronik; 3. Gunakan model beban-umur untuk mekanik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin memiliki $80$ komponen elektronik ($\lambda$ konstan) dan $20$ komponen mekanik aus. Berapa persen komponen yang wajib dianalisis dengan distribusi wear-out? <em>Kunci singkat:</em> $(20/100)\times 100\% = 20\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika kegagalan mikroelektronika secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penjumlahan waktu antar-gagal dan proses Poisson homogen (HPP)</em>, subbab ini menjadi fondasi langsung untuk <em>Efek suhu pada laju gagal elektronik (faktor Arrhenius)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung umur bantalan rol memakai tabel laju gagal elektronik konstan tanpa memperhatikan beban dinamis.</p>

  </details>

  <details>
  <summary><h3>B. Efek suhu pada laju gagal elektronik (faktor Arrhenius)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperkirakan percepatan kegagalan setiap kenaikan suhu operasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan percepatan kegagalan setiap kenaikan suhu operasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Efek suhu pada laju gagal elektronik (faktor Arrhenius): memastikan pembaca mampu memperkirakan percepatan kegagalan setiap kenaikan suhu operasi.</li><li>Fokus prosedur (3 langkah): Tentukan energi aktivasi $E_a$ sesuai mekanisme gagal.</li><li>Batasan pembahasan: Tidak mengulas uji percepatan ALT penuh yang dicakup di buku pengujian umur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Arrhenius memodelkan percepatan reaksi degradasi termal: $AF = \exp\left[\frac{E_a}{k_B}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]$ dengan suhu absolut $T$ dalam Kelvin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah suhu ruang dan suhu operasi ke Kelvin ($T(\text{K}) = T(^\circ\text{C}) + 273{,}15$); 2. Tentukan energi aktivasi $E_a$ sesuai mekanisme gagal; 3. Hitung faktor percepatan $AF$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan praktis industri elektronik sering menyebut setiap kenaikan $10^\circ\text{C}$ menggandakan laju gagal ($AF \approx 2$). Jika suhu naik $20^\circ\text{C}$, berapa faktor perkalian laju gagalnya? <em>Kunci singkat:</em> $2^2 = 4$ kali lebih cepat gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji percepatan ALT penuh yang dicakup di buku pengujian umur.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan mekanisme gagal elektronik vs mekanik</em>, subbab ini menjadi fondasi langsung untuk <em>Peran pelumasan dan kebersihan pada umur komponen mekanik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu dalam derajat Celsius langsung ke rumus Arrhenius alih-alih Kelvin.</p>

  </details>

  <details>
  <summary><h3>C. Peran pelumasan dan kebersihan pada umur komponen mekanik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengendalikan keausan abrasif dan lelah kontak permukaan berputar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengendalikan keausan abrasif dan lelah kontak permukaan berputar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran pelumasan dan kebersihan pada umur komponen mekanik: memastikan pembaca mampu mengendalikan keausan abrasif dan lelah kontak permukaan berputar.</li><li>Fokus prosedur (3 langkah): Pastikan viskositas pelumas sesuai suhu kerja bantalan.</li><li>Batasan pembahasan: Tidak membahas tribologi kimia aditif oli secara rinci.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem berputar seperti bantalan dan roda gigi, partikel kontaminan keras dan penurunan viskositas pelumas memotong umur lelah secara drastis dibanding kondisi bersih teoretis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau kode kebersihan oli (ISO 4406) secara berkala; 2. Pastikan viskositas pelumas sesuai suhu kerja bantalan; 3. Gunakan filtrasi memadai pada sirkulasi oli tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peningkatan filtrasi oli memperpanjang umur bantalan dari $8000\text{ jam}$ menjadi $20.000\text{ jam}$, berapa faktor peningkatannya? <em>Kunci singkat:</em> $20.000 / 8000 = 2{,}5$ kali lebih lama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tribologi kimia aditif oli secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Efek suhu pada laju gagal elektronik (faktor Arrhenius)</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep dasar umur kelelahan $L_{10}$ pada bantalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti oli dengan viskositas lebih encer di lingkungan panas sehingga lapisan film pelumas putus.</p>

  </details>

  <details>
  <summary><h3>D. Konsep dasar umur kelelahan $L_{10}$ pada bantalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami arti $L_{10}$ sebagai umur saat 90% populasi bertahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami arti $L_{10}$ sebagai umur saat 90% populasi bertahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep dasar umur kelelahan $L_{10}$ pada bantalan: memastikan pembaca mampu memahami arti $L_{10}$ sebagai umur saat 90% populasi bertahan.</li><li>Fokus prosedur (3 langkah): Hitung beban ekuivalen $P$.</li><li>Batasan pembahasan: Tidak membahas faktor koreksi viskositas dan kebersihan ISO 281 lengkap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umur rating dasar bantalan $L_{10}$ mengikuti hubungan $L_{10} = \left(\frac{C}{P}\right)^p$ juta putaran, di mana $p = 3$ untuk bantalan bola dan $p = 10/3$ untuk bantalan rol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari kapasitas beban dinamis $C$ dari katalog; 2. Hitung beban ekuivalen $P$; 3. Evaluasi $L_{10} = (C/P)^p$ untuk mendapatkan umur $90\%$ tahan hidup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika beban radial $P$ turun menjadi setengah ($P_2 = 0{,}5 P_1$) pada bantalan bola ($p = 3$), berapa kali lipat kenaikan umur $L_{10}$? <em>Kunci singkat:</em> $2^3 = 8$ kali lebih panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas faktor koreksi viskositas dan kebersihan ISO 281 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran pelumasan dan kebersihan pada umur komponen mekanik</em>, subbab ini menjadi fondasi langsung untuk <em>Sumber data keandalan umum dan kehati-hatian pemakaiannya</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $L_{10}$ adalah umur rata-rata kegagalan padahal $10\%$ bantalan memang diperkirakan gagal sebelum angka tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Sumber data keandalan umum dan kehati-hatian pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan buku data industri (OREDA, NPRD, MIL-HDBK) secara kritis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan buku data industri (OREDA, NPRD, MIL-HDBK) secara kritis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Sumber data keandalan umum dan kehati-hatian pemakaiannya: memastikan pembaca mampu menggunakan buku data industri (OREDA, NPRD, MIL-HDBK) secara kritis.</li><li>Fokus prosedur (3 langkah): Periksa tanggal publikasi dan definisi batas peralatan.</li><li>Batasan pembahasan: Tidak membahas meta-analisis pembaruan data Bayesian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis data umum seperti OREDA (minyak & gas) atau NPRD sangat berguna untuk estimasi awal tahap desain, namun wajib dikalibrasi dengan data lapangan internal karena lingkungan operasi berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih sumber data yang paling dekat dengan jenis industri Anda; 2. Periksa tanggal publikasi dan definisi batas peralatan; 3. Catat rentang atas-bawah bukan hanya nilai rata-rata tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data katalog memberi $\lambda = 5\times 10^{-6}/\text{jam}$ sedangkan kondisi lapangan berat menaikkan faktor lingkungan $3\times$. Berapa laju gagal terkoreksi? <em>Kunci singkat:</em> $1{,}5\times 10^{-5}/\text{jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas meta-analisis pembaruan data Bayesian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep dasar umur kelelahan $L_{10}$ pada bantalan</em>, subbab ini menjadi fondasi langsung untuk <em>Posisi FMEA (bottom-up) versus FTA (top-down)</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka laju gagal dari fasilitas lepas pantai Eropa untuk memprediksi pompa di iklim gurun tanpa faktor koreksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengantar metode analisis kualitatif: FMEA dan FTA</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar metode analisis kualitatif: FMEA dan FTA melalui rangkaian materi: Posisi FMEA (bottom-up) versus FTA (top-down), Mengenal gerbang logika AND dan OR pada Fault Tree Analysis, Konsep Risk Priority Number (RPN) dan keterbatasannya, Identifikasi minimal cut set pada sistem sederhana, Menghubungkan temuan FMEA/FTA ke rencana kendali mutu.</p>

  <details>
  <summary><h3>A. Posisi FMEA (bottom-up) versus FTA (top-down)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih metode analisis risiko yang tepat sesuai pertanyaan rekayasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode analisis risiko yang tepat sesuai pertanyaan rekayasa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Posisi FMEA (bottom-up) versus FTA (top-down): memastikan pembaca mampu memilih metode analisis risiko yang tepat sesuai pertanyaan rekayasa.</li><li>Fokus prosedur (3 langkah): Gunakan FTA untuk menyelidiki kombinasi kegagalan ganda penyebab insiden kritis.</li><li>Batasan pembahasan: Tidak menggantikan panduan FMEA tujuh langkah AIAG-VDA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FMEA dimulai dari satu mode gagal komponen menuju dampaknya pada sistem (induktif/bottom-up), sedangkan FTA dimulai dari satu kejadian puncak tak diinginkan menuju kombinasi penyebabnya (deduktif/top-down).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan FMEA untuk memeriksa kelengkapan seluruh komponen baru; 2. Gunakan FTA untuk menyelidiki kombinasi kegagalan ganda penyebab insiden kritis; 3. Gabungkan keduanya pada sistem berisiko tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah katup darurat gagal terbuka bila sensor A DAN sensor B gagal bersamaan. Pendekatan mana yang paling tepat menggambarkan gerbang logika AND tersebut? <em>Kunci singkat:</em> FTA (top-down).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan panduan FMEA tujuh langkah AIAG-VDA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sumber data keandalan umum dan kehati-hatian pemakaiannya</em>, subbab ini menjadi fondasi langsung untuk <em>Mengenal gerbang logika AND dan OR pada Fault Tree Analysis</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memodelkan interaksi kegagalan ganda paralel memakai tabel FMEA baris tunggal tanpa bantuan FTA.</p>

  </details>

  <details>
  <summary><h3>B. Mengenal gerbang logika AND dan OR pada Fault Tree Analysis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung peluang kejadian puncak dari peristiwa dasar saling bebas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang kejadian puncak dari peristiwa dasar saling bebas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengenal gerbang logika AND dan OR pada Fault Tree Analysis: memastikan pembaca mampu menghitung peluang kejadian puncak dari peristiwa dasar saling bebas.</li><li>Fokus prosedur (3 langkah): Terapkan rumus perkalian untuk gerbang AND dan komplemen perkalian untuk gerbang OR.</li><li>Batasan pembahasan: Tidak mencakup penyederhanaan Boolean aljabar untuk pohon kesalahan besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang OR gagal bila sedikitnya satu input gagal ($P_{OR} = 1 - \prod (1-P_i)$), sedangkan gerbang AND gagal hanya bila seluruh input gagal bersamaan ($P_{AND} = \prod P_i$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi hubungan logika antar penyebab dasar; 2. Terapkan rumus perkalian untuk gerbang AND dan komplemen perkalian untuk gerbang OR; 3. Pastikan peristiwa dasar saling bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua jalur listrik ($P_1 = 0{,}05$, $P_2 = 0{,}04$) masuk gerbang AND menuju kejadian blackout. Berapa peluang blackout? <em>Kunci singkat:</em> $0{,}05 \times 0{,}04 = 0{,}002$ ($0{,}2\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyederhanaan Boolean aljabar untuk pohon kesalahan besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Posisi FMEA (bottom-up) versus FTA (top-down)</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep Risk Priority Number (RPN) dan keterbatasannya</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang OR pada dua sistem cadangan paralel sehingga risiko kegagalan tampak jauh lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Konsep Risk Priority Number (RPN) dan keterbatasannya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bobot Severity (S), Occurrence (O), dan Detection (D) secara sehat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bobot Severity (S), Occurrence (O), dan Detection (D) secara sehat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep Risk Priority Number (RPN) dan keterbatasannya: memastikan pembaca mampu memahami bobot Severity (S), Occurrence (O), dan Detection (D) secara sehat.</li><li>Fokus prosedur (3 langkah): Jangan hanya menyortir tabel berdasarkan nilai RPN tertinggi.</li><li>Batasan pembahasan: Tidak membahas matriks Action Priority (AP) AIAG-VDA terbaru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RPN klasik dihitung sebagai $\text{RPN} = S \times O \times D$ (skala 1–10 tiap faktor); kelemahannya, kombinasi berbeda (mis. $10\times 1\times 2$ vs $2\times 5\times 2$) menghasilkan angka sama meski risiko keselamatannya sangat berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi skor S terlebih dahulu untuk dampak keselamatan/lingkungan; 2. Jangan hanya menyortir tabel berdasarkan nilai RPN tertinggi; 3. Terapkan tindakan wajib untuk semua kasus dengan $S \ge 9$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mode A ($S=10, O=2, D=2$) dan Mode B ($S=4, O=5, D=2$) memiliki RPN berapa? <em>Kunci singkat:</em> Keduanya $\text{RPN} = 40$, namun Mode A wajib diprioritaskan karena berdampak fatal ($S=10$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks Action Priority (AP) AIAG-VDA terbaru.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengenal gerbang logika AND dan OR pada Fault Tree Analysis</em>, subbab ini menjadi fondasi langsung untuk <em>Identifikasi minimal cut set pada sistem sederhana</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mode gagal keselamatan fatal hanya karena nilai RPN-nya tampak kecil akibat skor kejadian rendah.</p>

  </details>

  <details>
  <summary><h3>D. Identifikasi minimal cut set pada sistem sederhana</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan kombinasi terkecil penyebab gagal yang langsung mematikan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kombinasi terkecil penyebab gagal yang langsung mematikan sistem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Identifikasi minimal cut set pada sistem sederhana: memastikan pembaca mampu menemukan kombinasi terkecil penyebab gagal yang langsung mematikan sistem.</li><li>Fokus prosedur (3 langkah): Tandai komponen tunggal yang langsung memutus sistem (orde-1).</li><li>Batasan pembahasan: Tidak membahas algoritma ekspansi MOCUS untuk sistem kompleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cut set minimal adalah himpunan terkecil peristiwa dasar yang bila terjadi bersamaan akan menyebabkan kejadian puncak; cut set orde-1 (single point of failure) adalah kerentanan paling berbahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Telusuri seluruh jalur kegagalan pada diagram sistem; 2. Tandai komponen tunggal yang langsung memutus sistem (orde-1); 3. Prioritaskan penghilangan atau penambahan redundansi pada orde-1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memiliki $1$ cut set orde-1 (katup utama) dan $3$ cut set orde-2 (pasangan pompa). Berapa total titik gagal tunggal (SPOF)? <em>Kunci singkat:</em> $1$ titik gagal tunggal yang wajib dilindungi pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma ekspansi MOCUS untuk sistem kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep Risk Priority Number (RPN) dan keterbatasannya</em>, subbab ini menjadi fondasi langsung untuk <em>Menghubungkan temuan FMEA/FTA ke rencana kendali mutu</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran untuk memperkuat pasangan orde-2 sambil membiarkan titik gagal tunggal orde-1 tetap terbuka.</p>

  </details>

  <details>
  <summary><h3>E. Menghubungkan temuan FMEA/FTA ke rencana kendali mutu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan hasil analisis tidak berhenti sebagai laporan arsip semata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hasil analisis tidak berhenti sebagai laporan arsip semata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghubungkan temuan FMEA/FTA ke rencana kendali mutu: memastikan pembaca mampu memastikan hasil analisis tidak berhenti sebagai laporan arsip semata.</li><li>Fokus prosedur (3 langkah): Verifikasi efektivitas aksi melalui uji prototipe atau audit lapangan.</li><li>Batasan pembahasan: Tidak membahas perangkat lunak manajemen proyek perusahaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap mode gagal berisiko tinggi wajib diterjemahkan menjadi tindakan nyata: perubahan desain, penambahan sensor diagnostik, instruksi kerja perakitan, atau jadwal inspeksi berkala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan penanggung jawab dan tenggat waktu untuk tiap aksi mitigasi; 2. Verifikasi efektivitas aksi melalui uji prototipe atau audit lapangan; 3. Perbarui skor risiko pasca-mitigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $20$ rekomendasi mitigasi FMEA, sebanyak $17$ selesai diverifikasi sebelum peluncuran. Berapa persen penyelesaiannya? <em>Kunci singkat:</em> $(17/20)\times 100\% = 85\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak manajemen proyek perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Identifikasi minimal cut set pada sistem sederhana</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi run-to-failure (korektif) yang disengaja</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat dokumen FMEA sangat tebal tepat sebelum peluncuran produk lalu tidak menindaklanjuti satupun rekomendasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Dasar pemeliharaan: korektif, preventif, dan prediktif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dasar pemeliharaan: korektif, preventif, dan prediktif melalui rangkaian materi: Strategi run-to-failure (korektif) yang disengaja, Pemeliharaan preventif berbasis waktu/jam (time-based PM), Pemeliharaan prediktif berbasis kondisi (CBM), Perbedaan interval P-F pada berbagai mode kegagalan, Mengukur efektivitas pemeliharaan melalui % PM compliance dan OEE.</p>

  <details>
  <summary><h3>A. Strategi run-to-failure (korektif) yang disengaja</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengetahui kapan membiarkan komponen murah gagal merupakan pilihan ekonomis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui kapan membiarkan komponen murah gagal merupakan pilihan ekonomis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Strategi run-to-failure (korektif) yang disengaja: memastikan pembaca mampu mengetahui kapan membiarkan komponen murah gagal merupakan pilihan ekonomis.</li><li>Fokus prosedur (3 langkah): Verifikasi biaya kerusakan tidak merembet ke komponen mahal lain.</li><li>Batasan pembahasan: Tidak membahas manajemen krisis darurat pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeliharaan korektif (run-to-failure) tepat dipilih untuk komponen non-kritis berbiaya rendah, mudah diganti, dan tidak menimbulkan risiko keselamatan maupun downtime mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kegagalan tidak mengancam keselamatan atau lingkungan; 2. Verifikasi biaya kerusakan tidak merembet ke komponen mahal lain; 3. Siapkan stok suku cadang cepat ganti di gudang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lampu indikator panel seharga USD 5 diganti saat putus ($1$ kali/2 tahun) dibanding inspeksi rutin USD 20/tahun. Berapa penghematan strategi korektif? <em>Kunci singkat:</em> USD $40 - 5 = 35$ per 2 tahun per lampu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen krisis darurat pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghubungkan temuan FMEA/FTA ke rencana kendali mutu</em>, subbab ini menjadi fondasi langsung untuk <em>Pemeliharaan preventif berbasis waktu/jam (time-based PM)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan strategi run-to-failure pada kompresor utama atau pompa boiler kritis tanpa cadangan.</p>

  </details>

  <details>
  <summary><h3>B. Pemeliharaan preventif berbasis waktu/jam (time-based PM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan overhaul terjadwal hanya bila pola keausan nyata terbukti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan overhaul terjadwal hanya bila pola keausan nyata terbukti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pemeliharaan preventif berbasis waktu/jam (time-based PM): memastikan pembaca mampu menerapkan overhaul terjadwal hanya bila pola keausan nyata terbukti.</li><li>Fokus prosedur (3 langkah): Bandingkan biaya PM terhadap biaya gagal mendadak.</li><li>Batasan pembahasan: Tidak membahas derivasi integral optimasi umur penggantian Barlow-Proschan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Preventive Maintenance (PM) efektif bila komponen memiliki fase wear-out yang jelas ($\beta > 1$) dan jadwal penggantian diletakkan tepat sebelum laju gagal melonjak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan data historis membuktikan kenaikan laju gagal terhadap umur; 2. Bandingkan biaya PM terhadap biaya gagal mendadak; 3. Evaluasi apakah PM justru menimbulkan kesalahan perakitan baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya penggantian preventif USD 500, sedangkan biaya gagal mendadak USD 2.500. Berapa rasio biaya kegagalan terhadap preventif? <em>Kunci singkat:</em> $2500 / 500 = 5{,}0$ kali lebih mahal bila gagal mendadak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi integral optimasi umur penggantian Barlow-Proschan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi run-to-failure (korektif) yang disengaja</em>, subbab ini menjadi fondasi langsung untuk <em>Pemeliharaan prediktif berbasis kondisi (CBM)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan jadwal PM terlalu sering tanpa alasan statistik sehingga biaya perawatan dan human error membengkak.</p>

  </details>

  <details>
  <summary><h3>C. Pemeliharaan prediktif berbasis kondisi (CBM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendeteksi gejala degradasi dini memakai sensor getaran, oli, dan termografi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi gejala degradasi dini memakai sensor getaran, oli, dan termografi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pemeliharaan prediktif berbasis kondisi (CBM): memastikan pembaca mampu mendeteksi gejala degradasi dini memakai sensor getaran, oli, dan termografi.</li><li>Fokus prosedur (3 langkah): Tetapkan ambang alarm peringatan dan ambang bahaya.</li><li>Batasan pembahasan: Tidak mengulas teknik spektrum FFT getaran lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Condition-Based Maintenance (CBM) memantau parameter kesehatan mesin secara berkala atau kontinu agar perbaikan dilakukan tepat saat gejala muncul pada interval P-F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih teknologi pemantau yang cocok dengan mode gagal dominan (mis. getaran untuk bantalan); 2. Tetapkan ambang alarm peringatan dan ambang bahaya; 3. Jadwalkan perbaikan sebelum titik gagal fungsional (F).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gejala getaran dini (P) muncul $6\text{ minggu}$ sebelum gagal (F), berapa interval inspeksi minimum praktis agar selalu tertangkap (aturan $P\text{-}F / 2$)? <em>Kunci singkat:</em> $6 / 2 = 3\text{ minggu}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik spektrum FFT getaran lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemeliharaan preventif berbasis waktu/jam (time-based PM)</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan interval P-F pada berbagai mode kegagalan</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sensor pemantau tanpa pernah menetapkan ambang batas alarm maupun prosedur tindak lanjut teknisi.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan interval P-F pada berbagai mode kegagalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyesuaikan frekuensi pemantauan dengan kecepatan perkembangan kerusakan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan frekuensi pemantauan dengan kecepatan perkembangan kerusakan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan interval P-F pada berbagai mode kegagalan: memastikan pembaca mampu menyesuaikan frekuensi pemantauan dengan kecepatan perkembangan kerusakan.</li><li>Fokus prosedur (3 langkah): Gunakan kombinasi teknik untuk memperpanjang jendela peringatan.</li><li>Batasan pembahasan: Tidak membahas konfigurasi sistem pemantau online SCADA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deteksi partikel oli dapat menangkap keausan beberapa bulan sebelum gagal, ultrasonik menangkap gesekan beberapa minggu sebelumnya, sedangkan panas berlebih ekstrem sering hanya tersisa hitungan hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali urutan sinyal peringatan awal untuk aset kritis; 2. Gunakan kombinasi teknik untuk memperpanjang jendela peringatan; 3. Lakukan aksi perbaikan saat sinyal sudah memasuki zona terencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Panel listrik menunjukkan titik panas termografi dengan interval P-F hanya $10\text{ hari}$. Berapa interval pemindaian aman maksimum ($P\text{-}F / 2$)? <em>Kunci singkat:</em> $10 / 2 = 5\text{ hari}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi sistem pemantau online SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemeliharaan prediktif berbasis kondisi (CBM)</em>, subbab ini menjadi fondasi langsung untuk <em>Mengukur efektivitas pemeliharaan melalui % PM compliance dan OEE</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan inspeksi termografi panel kritis setahun sekali padahal interval P-F panas sambungan hanya hitungan hari.</p>

  </details>

  <details>
  <summary><h3>E. Mengukur efektivitas pemeliharaan melalui % PM compliance dan OEE</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memantau kedisiplinan tim dan dampak nyata pemeliharaan pada produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau kedisiplinan tim dan dampak nyata pemeliharaan pada produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengukur efektivitas pemeliharaan melalui % PM compliance dan OEE: memastikan pembaca mampu memantau kedisiplinan tim dan dampak nyata pemeliharaan pada produksi.</li><li>Fokus prosedur (3 langkah): Hitung $\text{OEE} = A \times P \times Q$.</li><li>Batasan pembahasan: Tidak membahas kerangka implementasi TPM delapan pilar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PM Compliance mengukur persentase jadwal preventif yang selesai tepat waktu (target umum $\ge 90\%$), sedangkan OEE (Overall Equipment Effectiveness) menggabungkan Availability, Performance, dan Quality.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jumlah tugas PM selesai tepat waktu dibagi total tugas terjadwal; 2. Hitung $\text{OEE} = A \times P \times Q$; 3. Evaluasi faktor terendah dari ketiga komponen OEE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin memiliki Availability $90\%$, Performance $95\%$, dan Quality $98\%$. Berapa nilai OEE-nya? <em>Kunci singkat:</em> $0{,}90 \times 0{,}95 \times 0{,}98 \approx 0{,}8379$ ($83{,}79\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerangka implementasi TPM delapan pilar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan interval P-F pada berbagai mode kegagalan</em>, subbab ini menjadi fondasi langsung untuk <em>Uji demonstrasi keandalan (reliability demonstration test)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan tim pemeliharaan atas OEE rendah tanpa memisahkan kehilangan akibat jadwal tunggu atau cacat mutu bahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pengantar pengujian keandalan dan percepatan umur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar pengujian keandalan dan percepatan umur melalui rangkaian materi: Uji demonstrasi keandalan (reliability demonstration test), Mengapa diperlukan uji percepatan umur (ALT), Uji HALT (Highly Accelerated Life Test) untuk menemukan batas lemah, Uji burn-in (ESS) untuk menyaring infant mortality, Analisis akar masalah kegagalan (FRACAS) pasca-uji.</p>

  <details>
  <summary><h3>A. Uji demonstrasi keandalan (reliability demonstration test)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan klaim target $R(t)$ atau MTBF dengan jumlah sampel terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan klaim target $R(t)$ atau MTBF dengan jumlah sampel terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji demonstrasi keandalan (reliability demonstration test): memastikan pembaca mampu membuktikan klaim target $R(t)$ atau MTBF dengan jumlah sampel terukur.</li><li>Fokus prosedur (3 langkah): Untuk nol gagal ($r=0$), hitung jumlah sampel $n = \frac{\ln(1-C)}{\ln(R)}$.</li><li>Batasan pembahasan: Tidak membahas uji berurutan Wald (sequential probability ratio test).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian demonstrasi menggunakan rumus binomial untuk membuktikan target keandalan dengan tingkat kepercayaan tertentu; uji tanpa gagal (zero-failure) memudahkan perhitungan sampel minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target keandalan $R$ dan tingkat kepercayaan $C$ (mis. $90\%$); 2. Untuk nol gagal ($r=0$), hitung jumlah sampel $n = \frac{\ln(1-C)}{\ln(R)}$; 3. Jalankan seluruh sampel selama misi penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa sampel minimum uji tanpa gagal ($r=0$) untuk membuktikan $R \ge 0{,}90$ pada tingkat kepercayaan $C = 90\%$? <em>Kunci singkat:</em> $n = \frac{\ln(0{,}10)}{\ln(0{,}90)} \approx 21{,}85 \rightarrow 22$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji berurutan Wald (sequential probability ratio test).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengukur efektivitas pemeliharaan melalui % PM compliance dan OEE</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa diperlukan uji percepatan umur (ALT)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji hanya 3 prototipe tanpa gagal lalu mengklaim produk sudah terbukti memiliki keandalan 99%.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa diperlukan uji percepatan umur (ALT)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperoleh data kegagalan dalam hitungan minggu untuk produk berumur tahunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh data kegagalan dalam hitungan minggu untuk produk berumur tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa diperlukan uji percepatan umur (ALT): memastikan pembaca mampu memperoleh data kegagalan dalam hitungan minggu untuk produk berumur tahunan.</li><li>Fokus prosedur (3 langkah): Gunakan sedikitnya 2–3 tingkat stres berbeda.</li><li>Batasan pembahasan: Tidak mencakup regresi maksimum likelihood untuk pemodelan ALT penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk modern seperti LED atau pompa industri dapat hidup bertahun-tahun pada kondisi normal; Accelerated Life Testing (ALT) menaikkan tegangan stres (suhu, beban, kelembapan) agar mekanisme gagal muncul lebih cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tingkat stres uji tetap berada di bawah ambang yang memicu mode gagal baru tak realistis; 2. Gunakan sedikitnya 2–3 tingkat stres berbeda; 3. Ekstrapolasi umur kembali ke kondisi operasi normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji percepatan $AF = 15\times$ dijalankan selama $400\text{ jam}$. Berapa jam operasi kondisi normal yang diwakilinya? <em>Kunci singkat:</em> $15 \times 400 = 6000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi maksimum likelihood untuk pemodelan ALT penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji demonstrasi keandalan (reliability demonstration test)</em>, subbab ini menjadi fondasi langsung untuk <em>Uji HALT (Highly Accelerated Life Test) untuk menemukan batas lemah</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu uji melampaui titik leleh solder hingga memicu kegagalan yang tidak pernah terjadi di lapangan.</p>

  </details>

  <details>
  <summary><h3>C. Uji HALT (Highly Accelerated Life Test) untuk menemukan batas lemah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengguncang dan memanaskan prototipe untuk mengungkap kelemahan desain cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengguncang dan memanaskan prototipe untuk mengungkap kelemahan desain cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji HALT (Highly Accelerated Life Test) untuk menemukan batas lemah: memastikan pembaca mampu mengguncang dan memanaskan prototipe untuk mengungkap kelemahan desain cepat.</li><li>Fokus prosedur (3 langkah): Catat titik mulai gagal (operating limit) dan rusak permanen (destruct limit).</li><li>Batasan pembahasan: Tidak membahas desain meja getar multi-sumbu HALT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari ALT yang memprediksi angka umur, HALT bertujuan murni mendorong prototipe hingga gagal (step-stress) guna menemukan batas operasi dan batas destruksi agar desain diperkuat sebelum produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Naikkan stres suhu dingin, panas, getaran acak, dan gabungan secara bertahap; 2. Catat titik mulai gagal (operating limit) dan rusak permanen (destruct limit); 3. Perbaiki titik lemah desain yang ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prototipe awal gagal getaran pada $20\text{ Grms}$, lalu setelah penambahan penyangga meningkat ke $45\text{ Grms}$. Berapa persen peningkatan margin ketahanannya? <em>Kunci singkat:</em> $((45-20)/20)\times 100\% = 125\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain meja getar multi-sumbu HALT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa diperlukan uji percepatan umur (ALT)</em>, subbab ini menjadi fondasi langsung untuk <em>Uji burn-in (ESS) untuk menyaring infant mortality</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil jam gagal dari uji HALT sebagai klaim nilai MTBF atau masa garansi di brosur produk.</p>

  </details>

  <details>
  <summary><h3>D. Uji burn-in (ESS) untuk menyaring infant mortality</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menangkap cacat produksi laten sebelum barang dikirim ke pelanggan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap cacat produksi laten sebelum barang dikirim ke pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji burn-in (ESS) untuk menyaring infant mortality: memastikan pembaca mampu menangkap cacat produksi laten sebelum barang dikirim ke pelanggan.</li><li>Fokus prosedur (3 langkah): Pantau apakah laju gagal benar-benar turun setelah screening.</li><li>Batasan pembahasan: Tidak membahas optimasi biaya energi ruang burn-in massal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Burn-in atau Environmental Stress Screening (ESS) memberi paparan stres moderat singkat pada seluruh unit produksi untuk mempercepat munculnya cacat rakit tanpa mengurangi umur pakai unit sehat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan durasi burn-in berhenti tepat sebelum akhir fase infant mortality; 2. Pantau apakah laju gagal benar-benar turun setelah screening; 3. Hentikan burn-in bila mutu perakitan pabrik sudah bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $500$ unit yang melewati burn-in $24\text{ jam}$, sebanyak $8$ unit cacat tertangkap. Berapa persen tingkat kegagalan dini yang disaring? <em>Kunci singkat:</em> $(8 / 500)\times 100\% = 1{,}6\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi biaya energi ruang burn-in massal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji HALT (Highly Accelerated Life Test) untuk menemukan batas lemah</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis akar masalah kegagalan (FRACAS) pasca-uji</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperpanjang durasi burn-in berlebihan hingga justru menghabiskan umur pakai komponen wear-out.</p>

  </details>

  <details>
  <summary><h3>E. Analisis akar masalah kegagalan (FRACAS) pasca-uji</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menutup lingkaran umpan balik agar setiap kegagalan menghasilkan perbaikan nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup lingkaran umpan balik agar setiap kegagalan menghasilkan perbaikan nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Analisis akar masalah kegagalan (FRACAS) pasca-uji: memastikan pembaca mampu menutup lingkaran umpan balik agar setiap kegagalan menghasilkan perbaikan nyata.</li><li>Fokus prosedur (3 langkah): Lakukan uji fisik untuk membedakan penyebab dasar dari gejala.</li><li>Batasan pembahasan: Tidak membahas integrasi perangkat lunak pelacakan bug pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FRACAS (Failure Reporting, Analysis, and Corrective Action System) mewajibkan setiap kegagalan saat pengujian dilaporkan, dibedah akar penyebab fisiknya, diperbaiki desainnya, lalu diverifikasi ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dokumentasikan foto dan kondisi gagal segera saat terjadi; 2. Lakukan uji fisik untuk membedakan penyebab dasar dari gejala; 3. Tutup tiket hanya setelah perbaikan terbukti efektif pada uji ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama uji keandalan tercatat $12$ kegagalan; $10$ sudah memiliki tindakan perbaikan terverifikasi. Berapa persen penutupan FRACAS? <em>Kunci singkat:</em> $(10/12)\times 100\% \approx 83{,}3\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi perangkat lunak pelacakan bug pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji burn-in (ESS) untuk menyaring infant mortality</em>, subbab ini menjadi fondasi langsung untuk <em>Alokasi keandalan dari tingkat sistem ke subsistem</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti unit yang patah saat uji prototipe dengan unit baru tanpa menyelidiki penyebab patahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar alokasi dan prediksi keandalan desain</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar alokasi dan prediksi keandalan desain melalui rangkaian materi: Alokasi keandalan dari tingkat sistem ke subsistem, Prediksi keandalan awal berbasis jumlah komponen (parts count), Pertumbuhan keandalan (reliability growth) selama pengembangan, Peran margin desain pada kelelahan, panas, dan tegangan, Dokumentasi pohon target keandalan dan ulasan desain (design review).</p>

  <details>
  <summary><h3>A. Alokasi keandalan dari tingkat sistem ke subsistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membagi anggaran peluang gagal sistem ke setiap blok komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi anggaran peluang gagal sistem ke setiap blok komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Alokasi keandalan dari tingkat sistem ke subsistem: memastikan pembaca mampu membagi anggaran peluang gagal sistem ke setiap blok komponen.</li><li>Fokus prosedur (3 langkah): Bagi target ke seluruh subsistem seri (mis. alokasi setara $R_s^{1/n}$).</li><li>Batasan pembahasan: Tidak membahas alokasi berbasis optimasi biaya non-linier.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem seri, alokasi setara membagi target $R_s$ sama rata ke $n$ blok independen sehingga tiap blok wajib memenuhi $R_i = R_s^{1/n}$ (atau memakai bobot berdasarkan kerumitan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target keandalan sistem total $R_s$; 2. Bagi target ke seluruh subsistem seri (mis. alokasi setara $R_s^{1/n}$); 3. Verifikasi apakah tiap subsistem realistis memenuhi target tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem seri terdiri dari $4$ subsistem setara dengan target total $R_s = 0{,}92$. Berapa target minimum tiap subsistem? <em>Kunci singkat:</em> $R_i = 0{,}92^{1/4} \approx 0{,}9794$ ($97{,}94\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alokasi berbasis optimasi biaya non-linier.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis akar masalah kegagalan (FRACAS) pasca-uji</em>, subbab ini menjadi fondasi langsung untuk <em>Prediksi keandalan awal berbasis jumlah komponen (parts count)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi target keandalan sistem secara aritmetika rata-rata sehingga perkalian aktualnya jauh di bawah target.</p>

  </details>

  <details>
  <summary><h3>B. Prediksi keandalan awal berbasis jumlah komponen (parts count)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuat taksiran cepat laju gagal pada tahap desain konsep awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat taksiran cepat laju gagal pada tahap desain konsep awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Prediksi keandalan awal berbasis jumlah komponen (parts count): memastikan pembaca mampu membuat taksiran cepat laju gagal pada tahap desain konsep awal.</li><li>Fokus prosedur (3 langkah): Kalikan dengan laju gagal generik dan faktor mutu.</li><li>Batasan pembahasan: Tidak membahas model parts stress rinci untuk tiap jenis transistor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode parts count menjumlahkan perkalian jumlah tiap jenis komponen ($N_i$) dengan laju gagal dasarnya ($\lambda_{gi}$) dan faktor mutu ($\pi_{Qi}$): $\lambda_s = \sum N_i \lambda_{gi} \pi_{Qi}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan perkiraan jumlah komponen utama di tiap kelompok; 2. Kalikan dengan laju gagal generik dan faktor mutu; 3. Jumlahkan untuk estimasi awal $\lambda_s$ dan MTBF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Desain memuat $20$ resistor ($\lambda = 1\text{ FIT}$) dan $5$ IC ($\lambda = 50\text{ FIT}$) dengan $\pi_Q = 1$. Berapa total $\lambda_s$? <em>Kunci singkat:</em> $20(1) + 5(50) = 270\text{ FIT}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model parts stress rinci untuk tiap jenis transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Alokasi keandalan dari tingkat sistem ke subsistem</em>, subbab ini menjadi fondasi langsung untuk <em>Pertumbuhan keandalan (reliability growth) selama pengembangan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan angka prediksi parts count tahap awal sebagai jaminan akurasi pasti tanpa validasi uji.</p>

  </details>

  <details>
  <summary><h3>C. Pertumbuhan keandalan (reliability growth) selama pengembangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami kurva kenaikan MTBF seiring ditemukannya dan diperbaikinya cacat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami kurva kenaikan MTBF seiring ditemukannya dan diperbaikinya cacat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pertumbuhan keandalan (reliability growth) selama pengembangan: memastikan pembaca mampu memahami kurva kenaikan MTBF seiring ditemukannya dan diperbaikinya cacat.</li><li>Fokus prosedur (3 langkah): Terapkan perbaikan desain dari temuan FRACAS.</li><li>Batasan pembahasan: Tidak menurunkan parameter kemiringan Crow-AMSAA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model pertumbuhan seperti kurva Duane menggambarkan hubungan antara MTBF kumulatif dan total jam pengujian; setiap perbaikan akar masalah menurunkan laju gagal prototipe generasi berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat MTBF awal prototipe pada fase uji pertama; 2. Terapkan perbaikan desain dari temuan FRACAS; 3. Plot tren kenaikan MTBF terhadap akumulasi jam uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>MTBF prototipe naik dari $150\text{ jam}$ (generasi 1) menjadi $300\text{ jam}$ (generasi 2) lalu $450\text{ jam}$ (generasi 3). Berapa faktor pertumbuhan totalnya? <em>Kunci singkat:</em> $450 / 150 = 3{,}0$ kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan parameter kemiringan Crow-AMSAA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prediksi keandalan awal berbasis jumlah komponen (parts count)</em>, subbab ini menjadi fondasi langsung untuk <em>Peran margin desain pada kelelahan, panas, dan tegangan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap prototipe pertama langsung mencapai MTBF target akhir tanpa alokasi waktu uji perbaikan.</p>

  </details>

  <details>
  <summary><h3>D. Peran margin desain pada kelelahan, panas, dan tegangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah degradasi cepat dengan menjauhkan kondisi kerja dari batas kritis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah degradasi cepat dengan menjauhkan kondisi kerja dari batas kritis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran margin desain pada kelelahan, panas, dan tegangan: memastikan pembaca mampu mencegah degradasi cepat dengan menjauhkan kondisi kerja dari batas kritis.</li><li>Fokus prosedur (3 langkah): Identifikasi titik terpanas (hot spot) dengan kamera termal.</li><li>Batasan pembahasan: Tidak membahas simulasi CFD pendinginan elektronik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjaga tegangan kerja, suhu sambungan, atau beban getaran sedikit lebih rendah dari batas maksimum pabrikan sering kali memberikan penghematan kegagalan yang jauh lebih besar dibanding biaya komponen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai kerja terukur terhadap rating maksimum pada semua komponen kritis; 2. Identifikasi titik terpanas (hot spot) dengan kamera termal; 3. Tingkatkan pendinginan atau spesifikasi rating pada titik kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah regulator tegangan bekerja di $95^\circ\text{C}$ dari batas $105^\circ\text{C}$. Setelah dipasang heatsink, suhu turun ke $65^\circ\text{C}$. Berapa margin suhu barunya? <em>Kunci singkat:</em> $105 - 65 = 40^\circ\text{C}$ (naik $4$ kali lipat dari $10^\circ\text{C}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi CFD pendinginan elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pertumbuhan keandalan (reliability growth) selama pengembangan</em>, subbab ini menjadi fondasi langsung untuk <em>Dokumentasi pohon target keandalan dan ulasan desain (design review)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu udara ambien ruang alih-alih suhu permukaan komponen terpanas di dalam casing tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi pohon target keandalan dan ulasan desain (design review)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan seluruh tim teknik menyepakati risiko tersisa sebelum produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan seluruh tim teknik menyepakati risiko tersisa sebelum produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Dokumentasi pohon target keandalan dan ulasan desain (design review): memastikan pembaca mampu memastikan seluruh tim teknik menyepakati risiko tersisa sebelum produksi.</li><li>Fokus prosedur (3 langkah): Lakukan review bersama tim desain, manufaktur, dan kualitas.</li><li>Batasan pembahasan: Tidak membahas tata kelola organisasi manajemen risiko.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ulasan desain keandalan memeriksa kesesuaian alokasi target, status penutupan FRACAS, daftar SPOF, dan kecukupan margin derating secara terbuka lintas disiplin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan ringkasan prediksi MTBF, daftar SPOF, dan isu terbuka; 2. Lakukan review bersama tim desain, manufaktur, dan kualitas; 3. Putuskan lanjut produksi atau tahan perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ulasan desain terdapat $3$ SPOF kritis: $2$ sudah ditambahkan redundansi dan $1$ masih terbuka. Berapa persen SPOF kritis yang teratasi? <em>Kunci singkat:</em> $(2/3)\times 100\% \approx 66{,}7\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata kelola organisasi manajemen risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran margin desain pada kelelahan, panas, dan tegangan</em>, subbab ini menjadi fondasi langsung untuk <em>Membedakan indikator lagging vs leading dalam keandalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui pelepasan produksi massal hanya karena jadwal pemasaran meskipun SPOF keselamatan belum selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Indikator kinerja keandalan (KPI) dan pelaporan manajemen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Indikator kinerja keandalan (KPI) dan pelaporan manajemen melalui rangkaian materi: Membedakan indikator lagging vs leading dalam keandalan, Menghitung laju klaim garansi dan biaya kegagalan lapangan, Menyusun dasbor keandalan yang ringkas dan dapat ditindaklanjuti, Perhitungan Return on Investment (ROI) program keandalan, Membangun budaya pelaporan terbuka tanpa saling menyalahkan.</p>

  <details>
  <summary><h3>A. Membedakan indikator lagging vs leading dalam keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan ukuran hasil masa lalu dengan indikator pencegahan masa depan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan ukuran hasil masa lalu dengan indikator pencegahan masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membedakan indikator lagging vs leading dalam keandalan: memastikan pembaca mampu menyeimbangkan ukuran hasil masa lalu dengan indikator pencegahan masa depan.</li><li>Fokus prosedur (3 langkah): Padukan dengan 2–3 KPI leading untuk mendorong aksi harian.</li><li>Batasan pembahasan: Tidak membahas sistem insentif bonus sumber daya manusia.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator lagging (seperti MTBF, jumlah breakdown, biaya downtime) mengukur akibat yang sudah terjadi, sedangkan indikator leading (seperti % PM compliance, temuan inspeksi terselesaikan) memprediksi kesehatan ke depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih 2–3 KPI lagging untuk mengevaluasi kinerja bisnis; 2. Padukan dengan 2–3 KPI leading untuk mendorong aksi harian; 3. Hindari menilai tim hanya dari KPI lagging jangka pendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menetapkan $3$ KPI lagging dan $3$ KPI leading. Jika $2$ KPI leading hijau sementara $1$ merah (backlog PM membengkak), apa artinya? <em>Kunci singkat:</em> Risiko naiknya breakdown di bulan mendatang meskipun angka lagging saat ini masih baik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem insentif bonus sumber daya manusia.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dokumentasi pohon target keandalan dan ulasan desain (design review)</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung laju klaim garansi dan biaya kegagalan lapangan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan angka laporan breakdown dengan menyamarkan downtime sebagai waktu tunggu operasional.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung laju klaim garansi dan biaya kegagalan lapangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan metrik teknis ke bahasa keuangan yang dipahami manajemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan metrik teknis ke bahasa keuangan yang dipahami manajemen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung laju klaim garansi dan biaya kegagalan lapangan: memastikan pembaca mampu menerjemahkan metrik teknis ke bahasa keuangan yang dipahami manajemen.</li><li>Fokus prosedur (3 langkah): Hitung rasio klaim pada umur 12 bulan pertama.</li><li>Batasan pembahasan: Tidak membahas peramalan klaim garansi Weibull pada Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju klaim garansi dihitung dari jumlah klaim dibagi total populasi terjual pada kohort umur sama, lalu dikalikan biaya rata-rata perbaikan per klaim untuk mengestimasi cadangan anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan penjualan per bulan produksi (kohort); 2. Hitung rasio klaim pada umur 12 bulan pertama; 3. Kalikan dengan biaya rata-rata perbaikan per unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $5000$ unit terjual, sebanyak $100$ unit mengajukan klaim tahun pertama dengan biaya rata-rata USD 120/unit. Berapa tingkat klaim dan total biaya garansinya? <em>Kunci singkat:</em> Tingkat klaim $2{,}0\%$; total biaya $100 \times 120 =$ USD $12.000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peramalan klaim garansi Weibull pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membedakan indikator lagging vs leading dalam keandalan</em>, subbab ini menjadi fondasi langsung untuk <em>Menyusun dasbor keandalan yang ringkas dan dapat ditindaklanjuti</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi klaim bulan ini dengan penjualan bulan ini yang volumenya sedang melonjak sehingga masalah mutu tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun dasbor keandalan yang ringkas dan dapat ditindaklanjuti</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyajikan tren MTBF, Pareto downtime, dan ketersediaan secara jernih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan tren MTBF, Pareto downtime, dan ketersediaan secara jernih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyusun dasbor keandalan yang ringkas dan dapat ditindaklanjuti: memastikan pembaca mampu menyajikan tren MTBF, Pareto downtime, dan ketersediaan secara jernih.</li><li>Fokus prosedur (3 langkah): Tampilkan garis target pada setiap grafik tren.</li><li>Batasan pembahasan: Tidak membahas desain visual perangkat lunak BI tertentu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dasbor manajemen yang efektif menonjolkan tren waktu (apakah membaik atau memburuk), 5 aset terburuk (bad actors), serta status penutupan tindakan perbaikan dengan warna yang konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Batasi tampilan satu halaman pada maksimal 5–6 grafik kunci; 2. Tampilkan garis target pada setiap grafik tren; 3. Sertakan daftar singkat aksi prioritas minggu ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima mesin bad actor menyumbang $320\text{ jam}$ dari total $400\text{ jam}$ downtime pabrik. Berapa persen total downtime yang berasal dari 5 mesin tersebut? <em>Kunci singkat:</em> $(320/400)\times 100\% = 80\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain visual perangkat lunak BI tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung laju klaim garansi dan biaya kegagalan lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan Return on Investment (ROI) program keandalan</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memenuhi dasbor dengan puluhan grafik tabel angka mentah tanpa menunjukkan tren maupun prioritas tindakan.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Return on Investment (ROI) program keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membenarkan anggaran sensor, pelatihan, dan suku cadang secara finansial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membenarkan anggaran sensor, pelatihan, dan suku cadang secara finansial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perhitungan Return on Investment (ROI) program keandalan: memastikan pembaca mampu membenarkan anggaran sensor, pelatihan, dan suku cadang secara finansial.</li><li>Fokus prosedur (3 langkah): Kurangkan biaya operasional tahunan program pemantau.</li><li>Batasan pembahasan: Tidak mencakup analisis pajak atau depresiasi akuntansi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ROI program keandalan membandingkan penghematan bersih tahunan (downtime turun + suku cadang hemat) terhadap biaya investasi program: $\text{ROI} = \frac{\text{Manfaat Bersih}}{\text{Biaya Investasi}} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung estimasi penurunan jam downtime dan biaya per jam; 2. Kurangkan biaya operasional tahunan program pemantau; 3. Bagi manfaat bersih dengan investasi awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Investasi sensor getaran sebesar USD 40.000 menghasilkan penghematan bersih USD 60.000 di tahun pertama. Berapa ROI dan waktu balik modalnya? <em>Kunci singkat:</em> $\text{ROI} = (60.000/40.000)\times 100\% = 150\%$; payback $\approx 8\text{ bulan}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis pajak atau depresiasi akuntansi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyusun dasbor keandalan yang ringkas dan dapat ditindaklanjuti</em>, subbab ini menjadi fondasi langsung untuk <em>Membangun budaya pelaporan terbuka tanpa saling menyalahkan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengajukan proposal pembelian alat mahal hanya dengan argumen teknis tanpa estimasi penghematan biaya.</p>

  </details>

  <details>
  <summary><h3>E. Membangun budaya pelaporan terbuka tanpa saling menyalahkan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendorong teknisi dan operator melaporkan gejala dini dan kesalahan kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendorong teknisi dan operator melaporkan gejala dini dan kesalahan kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membangun budaya pelaporan terbuka tanpa saling menyalahkan: memastikan pembaca mampu mendorong teknisi dan operator melaporkan gejala dini dan kesalahan kecil.</li><li>Fokus prosedur (3 langkah): Beri apresiasi atas laporan temuan dini yang mencegah kerusakan.</li><li>Batasan pembahasan: Tidak membahas psikologi organisasi secara akademis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem keandalan terbaik bergantung pada laporan jujur tentang hampir gagal (near-miss) dan kesalahan perakitan; budaya menghukum membuat data penting disembunyikan hingga terjadi kecelakaan besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokuskan investigasi pada perbaikan proses dan desain bukan mencari kambing hitam; 2. Beri apresiasi atas laporan temuan dini yang mencegah kerusakan; 3. Bagikan pelajaran teknis lintas tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah diterapkan pelaporan terbuka, laporan near-miss naik dari $5$ menjadi $25$/bulan sementara gagal kritis turun dari $6$ menjadi $1$/bulan. Berapa persen penurunan gagal kritisnya? <em>Kunci singkat:</em> $((6 - 1)/6)\times 100\% \approx 83{,}3\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas psikologi organisasi secara akademis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan Return on Investment (ROI) program keandalan</em>, subbab ini menjadi fondasi langsung untuk <em>Kekeliruan mengasumsikan semua data berdistribusi eksponensial</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghukum operator yang melaporkan kesalahan kalibrasi kecil sehingga kegagalan besar baru ketahuan saat mesin meledak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Jebakan statistik dan kesalahan umum dalam keandalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Jebakan statistik dan kesalahan umum dalam keandalan melalui rangkaian materi: Kekeliruan mengasumsikan semua data berdistribusi eksponensial, Mengabaikan efek ukuran sampel kecil (tanpa selang kepercayaan), Survivorship bias akibat membuang unit yang belum gagal, Mencampur dua mode kegagalan berbeda ke satu kumpulan data, Korelasi palsu antara usia kalender dan beban operasi.</p>

  <details>
  <summary><h3>A. Kekeliruan mengasumsikan semua data berdistribusi eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali bahaya menyamaratakan laju gagal konstan pada kasus keausan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahaya menyamaratakan laju gagal konstan pada kasus keausan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kekeliruan mengasumsikan semua data berdistribusi eksponensial: memastikan pembaca mampu mengenali bahaya menyamaratakan laju gagal konstan pada kasus keausan.</li><li>Fokus prosedur (3 langkah): Bandingkan nilai parameter bentuk Weibull ($\beta$) terhadap $1$.</li><li>Batasan pembahasan: Pemodelan estimasi parameter Weibull lengkap dibahas pada Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memakai rumus eksponensial pada bantalan atau ban yang aus ($\beta > 1$) akan melebih-lebihkan peluang gagal di awal dan meremehkan lonjakan gagal tajam di akhir umur pakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu periksa plot data sebelum memilih distribusi; 2. Bandingkan nilai parameter bentuk Weibull ($\beta$) terhadap $1$; 3. Beralih ke model wear-out bila $\beta > 1$ signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data gagal menunjukkan $\beta = 3{,}0$ (keausan tajam), namun insinyur menghitung $R(t)$ memakai eksponensial ($\beta = 1$). Apa kesalahannya? <em>Kunci singkat:</em> Mengabaikan percepatan laju gagal sehingga umur aman awal dan jadwal penggantian menjadi salah hitung.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan estimasi parameter Weibull lengkap dibahas pada Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membangun budaya pelaporan terbuka tanpa saling menyalahkan</em>, subbab ini menjadi fondasi langsung untuk <em>Mengabaikan efek ukuran sampel kecil (tanpa selang kepercayaan)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus eksponensial pada bantalan atau segel wear-out dengan kemiringan Weibull jauh di atas 1.</p>

  </details>

  <details>
  <summary><h3>B. Mengabaikan efek ukuran sampel kecil (tanpa selang kepercayaan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami ketidakpastian besar di balik estimasi MTBF dari sedikit data.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami ketidakpastian besar di balik estimasi MTBF dari sedikit data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengabaikan efek ukuran sampel kecil (tanpa selang kepercayaan): memastikan pembaca mampu memahami ketidakpastian besar di balik estimasi MTBF dari sedikit data.</li><li>Fokus prosedur (3 langkah): Laporkan batas kepercayaan bawah (mis. lower 90% confidence bound).</li><li>Batasan pembahasan: Perhitungan selang kepercayaan Fisher Matrix dibahas pada Buku 02 dan Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTBF yang dihitung dari hanya 1 atau 2 kegagalan memiliki rentang ketidakpastian sangat lebar; melaporkan angka titik tunggal tanpa selang kepercayaan memberi rasa aman palsu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jumlah kegagalan aktual ($r$) di balik angka MTBF; 2. Laporkan batas kepercayaan bawah (mis. lower 90% confidence bound); 3. Tambahkan data operasi sebelum membuat komitmen kontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian mencatat $10.000\text{ jam}$ operasi dengan $1$ kegagalan ($\widehat{\text{MTBF}}=10.000\text{ jam}$) dibanding $100.000\text{ jam}$ dengan $10$ kegagalan. Mana yang lebih meyakinkan? <em>Kunci singkat:</em> $100.000\text{ jam}/10$ gagal karena selang kepercayaannya jauh lebih sempit.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan selang kepercayaan Fisher Matrix dibahas pada Buku 02 dan Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kekeliruan mengasumsikan semua data berdistribusi eksponensial</em>, subbab ini menjadi fondasi langsung untuk <em>Survivorship bias akibat membuang unit yang belum gagal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka MTBF tunggal dari satu atau dua kegagalan tanpa mencantumkan batas kepercayaan bawah.</p>

  </details>

  <details>
  <summary><h3>C. Survivorship bias akibat membuang unit yang belum gagal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan seluruh eksposur unit sehat tetap diperhitungkan dalam analisis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan seluruh eksposur unit sehat tetap diperhitungkan dalam analisis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Survivorship bias akibat membuang unit yang belum gagal: memastikan pembaca mampu memastikan seluruh eksposur unit sehat tetap diperhitungkan dalam analisis.</li><li>Fokus prosedur (3 langkah): Masukkan seluruh unit aktif sebagai data tersensor kanan.</li><li>Batasan pembahasan: Analisis data klaim garansi bertingkat dibahas pada Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya menganalisis unit yang dikembalikan rusak tanpa mengetahui total unit yang terjual dan masih bekerja baik membuat produk tampak jauh lebih rapuh daripada kenyataan sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu cocokkan jumlah klaim gagal dengan total populasi terjual di lapangan; 2. Masukkan seluruh unit aktif sebagai data tersensor kanan; 3. Evaluasi proporsi gagal per kohort waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $1000$ pompa terjual, $50$ rusak di bawah $2\text{ tahun}$ (rata-rata $1\text{ tahun}$) dan $950$ sehat. Jika $950$ sehat dibuang, berapa MTTF salahnya? <em>Kunci singkat:</em> Salah $= 1\text{ tahun}$, padahal eksposur aktual jauh lebih tinggi ($\approx 1950/50 = 39\text{ tahun}$ eksponensial).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis data klaim garansi bertingkat dibahas pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengabaikan efek ukuran sampel kecil (tanpa selang kepercayaan)</em>, subbab ini menjadi fondasi langsung untuk <em>Mencampur dua mode kegagalan berbeda ke satu kumpulan data</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang ratusan unit yang masih sehat sehingga estimasi umur produk tampak jauh lebih pendek dari kenyataan.</p>

  </details>

  <details>
  <summary><h3>D. Mencampur dua mode kegagalan berbeda ke satu kumpulan data</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari kurva aneh dengan memisahkan data berdasarkan akar penyebab.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kurva aneh dengan memisahkan data berdasarkan akar penyebab.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mencampur dua mode kegagalan berbeda ke satu kumpulan data: memastikan pembaca mampu menghindari kurva aneh dengan memisahkan data berdasarkan akar penyebab.</li><li>Fokus prosedur (3 langkah): Analisis masing-masing mode secara terpisah.</li><li>Batasan pembahasan: Model competing risk Weibull campuran dibahas pada Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan gagal dini akibat salah rakit dengan gagal keausan akhir dalam satu perhitungan menghasilkan nilai rata-rata yang tidak mewakili salah satu mekanisme pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan data kegagalan berdasarkan kode mode gagal (ISO 14224); 2. Analisis masing-masing mode secara terpisah; 3. Gabungkan kembali secara seri jika mode saling independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $40$ gagal terdiri dari $10$ bocor segel dan $30$ aus bantalan. Berapa proporsi masing-masing mode yang harus dipisah analisisnya? <em>Kunci singkat:</em> Segel $25\%$ dan bantalan $75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model competing risk Weibull campuran dibahas pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Survivorship bias akibat membuang unit yang belum gagal</em>, subbab ini menjadi fondasi langsung untuk <em>Korelasi palsu antara usia kalender dan beban operasi</em>. <em>Sumber:</em> ISO 14224 &amp; IEC 61508 (<em>Collection of Reliability Data &amp; Functional Safety</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan gagal dini akibat salah rakit dengan gagal keausan akhir dalam satu perhitungan tanpa pemisahan mode.</p>

  </details>

  <details>
  <summary><h3>E. Korelasi palsu antara usia kalender dan beban operasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari kesalahan menyalahkan faktor umur pada mesin beban berat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kesalahan menyalahkan faktor umur pada mesin beban berat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Korelasi palsu antara usia kalender dan beban operasi: memastikan pembaca mampu menghindari kesalahan menyalahkan faktor umur pada mesin beban berat.</li><li>Fokus prosedur (3 langkah): Bandingkan unit pada tingkat eksposur setara.</li><li>Batasan pembahasan: Analisis regresi kovariat beban dibahas pada buku pemodelan lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua mesin identik yang sama-sama berumur 3 tahun bisa memiliki jam jalan berbeda jauh; membandingkan keduanya memakai umur kalender menyembunyikan pengaruh beban kerja sesungguhnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot kegagalan terhadap jam jalan, siklus beban, dan suhu operasi; 2. Bandingkan unit pada tingkat eksposur setara; 3. Identifikasi apakah beban atau waktu yang paling kuat berkorelasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin A (3 tahun, $18.000\text{ jam}$) rusak lebih cepat dari Mesin B (3 tahun, $6000\text{ jam}$). Berapa rasio eksposur jam jalan keduanya? <em>Kunci singkat:</em> $18.000 / 6000 = 3{,}0$ kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis regresi kovariat beban dibahas pada buku pemodelan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mencampur dua mode kegagalan berbeda ke satu kumpulan data</em>, subbab ini menjadi fondasi langsung untuk <em>Audit cepat keandalan lini pengemasan dari log 12 bulan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua mesin identik berdasarkan umur kalender pembelian padahal jam jalan aktualnya berbeda jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus akhir dan peta jalan seri Teknik Keandalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi kasus akhir dan peta jalan seri Teknik Keandalan melalui rangkaian materi: Audit cepat keandalan lini pengemasan dari log 12 bulan, Membandingkan dua opsi arsitektur sistem cadangan, Daftar periksa keandalan untuk insinyur pemula, Penyusunan rencana perbaikan 90 hari di pabrik, Evaluasi mandiri pemahaman konsep inti keandalan, Peta jalan menuju Buku 02 (Statistik Umur) dan Buku 03 (Weibull Terapan).</p>

  <details>
  <summary><h3>A. Audit cepat keandalan lini pengemasan dari log 12 bulan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah data mentah pabrik menjadi keputusan perbaikan berurutan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah data mentah pabrik menjadi keputusan perbaikan berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Audit cepat keandalan lini pengemasan dari log 12 bulan: memastikan pembaca mampu mengubah data mentah pabrik menjadi keputusan perbaikan berurutan.</li><li>Fokus prosedur (3 langkah): Evaluasi MTBF, MTTR, dan $A_i$.</li><li>Batasan pembahasan: Tidak mencakup analisis getaran mesin pengemasan spesifik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengumpulkan jam jalan, jumlah henti, dan MTTR selama setahun, insinyur dapat langsung menghitung MTBF, ketersediaan inheren, serta peringkat Pareto penyumbang downtime terbesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total jam jalan dan total kegagalan fungsional; 2. Evaluasi MTBF, MTTR, dan $A_i$; 3. Pilih 2 mode gagal teratas untuk tindakan korektif segera.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini berjalan $4000\text{ jam}$ dengan $20$ gagal dan total downtime perbaikan $80\text{ jam}$. Hitung MTBF, MTTR, dan $A_i$. <em>Kunci singkat:</em> $\text{MTBF}=200\text{ jam}$, $\text{MTTR}=4\text{ jam}$, $A_i = 200/204 \approx 98{,}04\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis getaran mesin pengemasan spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Korelasi palsu antara usia kalender dan beban operasi</em>, subbab ini menjadi fondasi langsung untuk <em>Membandingkan dua opsi arsitektur sistem cadangan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan beli mesin baru sebelum menghitung apakah downtime disebabkan komponen murah yang mudah diperbaiki.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan dua opsi arsitektur sistem cadangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung trade-off keandalan, biaya, dan risiko sebab bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung trade-off keandalan, biaya, dan risiko sebab bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membandingkan dua opsi arsitektur sistem cadangan: memastikan pembaca mampu menghitung trade-off keandalan, biaya, dan risiko sebab bersama.</li><li>Fokus prosedur (3 langkah): Periksa pengaruh faktor $\beta$ sebab bersama.</li><li>Batasan pembahasan: Tidak membahas optimasi stok suku cadang multi-echelon.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur paralel penuh memberi keandalan tinggi namun berbiaya dua kali lipat dan tetap rentan pada kegagalan sebab bersama; keputusan akhir harus menyeimbangkan angka $R(t)$ dan anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R(t)$ masing-masing opsi arsitektur; 2. Periksa pengaruh faktor $\beta$ sebab bersama; 3. Bandingkan selisih biaya investasi dan perawatan tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Opsi 1 (tunggal) $R=0{,}90$ berbiaya USD 10.000; Opsi 2 (paralel) $R=0{,}99$ berbiaya USD 20.000. Jika satu gagal menimbulkan rugi USD 200.000, bandingkan ekspektasi rugi + biaya. <em>Kunci singkat:</em> Opsi 1: $10.000 + 20.000 = 30.000$; Opsi 2: $20.000 + 2.000 = 22.000$ (Opsi 2 lebih hemat USD 8.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi stok suku cadang multi-echelon.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Audit cepat keandalan lini pengemasan dari log 12 bulan</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar periksa keandalan untuk insinyur pemula</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga beli awal kedua opsi tanpa menghitung biaya ekspektasi kegagalan.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa keandalan untuk insinyur pemula</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan tidak ada langkah dasar yang terlewat saat menangani aset baru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada langkah dasar yang terlewat saat menangani aset baru.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Daftar periksa keandalan untuk insinyur pemula: memastikan pembaca mampu memastikan tidak ada langkah dasar yang terlewat saat menangani aset baru.</li><li>Fokus prosedur (3 langkah): Pastikan MTBF tidak dihitung dengan membuang unit sehat.</li><li>Batasan pembahasan: Tidak menggantikan audit sertifikasi ISO 55000 penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan wajib meliputi kejelasan definisi gagal, identifikasi rezim bathtub, kecukupan data tersensor, perhitungan MTBF/MTTR/availability, serta keberadaan titik gagal tunggal (SPOF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi satuan jam jalan dan kode mode gagal ISO 14224; 2. Pastikan MTBF tidak dihitung dengan membuang unit sehat; 3. Tinjau kembali apakah ada SPOF keselamatan tanpa proteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $8$ butir daftar periksa, $7$ terpenuhi dan $1$ (penghitungan unit tersensor kanan) terlewat. Apa dampaknya? <em>Kunci singkat:</em> Estimasi MTBF menjadi bias terlalu rendah sehingga keputusan investasi bisa salah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit sertifikasi ISO 55000 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membandingkan dua opsi arsitektur sistem cadangan</em>, subbab ini menjadi fondasi langsung untuk <em>Penyusunan rencana perbaikan 90 hari di pabrik</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil perhitungan MTBF langsung untuk keputusan bisnis tanpa memeriksa kelengkapan data dasar.</p>

  </details>

  <details>
  <summary><h3>D. Penyusunan rencana perbaikan 90 hari di pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membagi implementasi peningkatan keandalan menjadi tahap realistis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi implementasi peningkatan keandalan menjadi tahap realistis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Penyusunan rencana perbaikan 90 hari di pabrik: memastikan pembaca mampu membagi implementasi peningkatan keandalan menjadi tahap realistis.</li><li>Fokus prosedur (3 langkah): Libatkan operator lapangan agar data akurat.</li><li>Batasan pembahasan: Tidak membahas manajemen perubahan organisasi korporasi skala besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap 1 (hari 1–30) fokus merapikan pencatatan dan Pareto; Tahap 2 (hari 31–60) membasmi 2 mode gagal teratas; Tahap 3 (hari 61–90) memasang KPI leading dan review rutin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan 3 target kecil terukur untuk 30 hari pertama; 2. Libatkan operator lapangan agar data akurat; 3. Evaluasi penurunan downtime pada hari ke-90.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target 90 hari memangkas downtime bulanan dari $50\text{ jam}$ menjadi $35\text{ jam}$. Berapa persen target penurunannya? <em>Kunci singkat:</em> $((50 - 35)/50)\times 100\% = 30\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen perubahan organisasi korporasi skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar periksa keandalan untuk insinyur pemula</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi mandiri pemahaman konsep inti keandalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli perangkat lunak keandalan mahal sebelum disiplin pencatatan manual dasar berjalan rapi.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi mandiri pemahaman konsep inti keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji kemampuan menghubungkan $R(t)$, $h(t)$, seri-paralel, dan MTBF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kemampuan menghubungkan $R(t)$, $h(t)$, seri-paralel, dan MTBF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi mandiri pemahaman konsep inti keandalan: memastikan pembaca mampu menguji kemampuan menghubungkan $R(t)$, $h(t)$, seri-paralel, dan MTBF.</li><li>Fokus prosedur (3 langkah): Jelaskan makna hasil angka kepada rekan non-teknik.</li><li>Batasan pembahasan: Tidak membahas soal ujian sertifikasi CRE ASQ tingkat lanjut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman kokoh ditunjukkan saat pembaca mampu membedakan MTTF dari MTBF, menjelaskan mengapa $R(\text{MTTF})=36{,}8\%$ pada eksponensial, dan menghitung ketersediaan dari data lapangan nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan latihan perhitungan ulang tanpa melihat kunci; 2. Jelaskan makna hasil angka kepada rekan non-teknik; 3. Identifikasi bab mana yang perlu diulas kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen seri memiliki $R_1 = 0{,}95$ dan $R_2 = 0{,}95$. Jika digabung paralel penuh dengan sistem serupa, berapa $R$ totalnya? <em>Kunci singkat:</em> Satu cabang $0{,}9025$; paralel $1 - (1-0{,}9025)^2 \approx 0{,}9905$ ($99{,}05\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas soal ujian sertifikasi CRE ASQ tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penyusunan rencana perbaikan 90 hari di pabrik</em>, subbab ini menjadi fondasi langsung untuk <em>Peta jalan menuju Buku 02 (Statistik Umur) dan Buku 03 (Weibull Terapan)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus tanpa memahami arti fisik peluang dan syarat domain asumsinya.</p>

  </details>

  <details>
  <summary><h3>F. Peta jalan menuju Buku 02 (Statistik Umur) dan Buku 03 (Weibull Terapan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami kesinambungan materi dari konsep dasar ke statistik data nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami kesinambungan materi dari konsep dasar ke statistik data nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peta jalan menuju Buku 02 (Statistik Umur) dan Buku 03 (Weibull Terapan): memastikan pembaca mampu memahami kesinambungan materi dari konsep dasar ke statistik data nyata.</li><li>Fokus prosedur (3 langkah): Siapkan perangkat lunak pengolah data sederhana (spreadsheet/Python).</li><li>Batasan pembahasan: Tidak membahas analisis reliabilitas perangkat lunak berbasis AI.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 01 membangun fondasi probabilitas, bathtub, metrik MTBF/availability, dan seri-paralel; Buku 02 mendalami distribusi Weibull, eksponensial, dan lognormal; Buku 03 menerapkan Weibull pada data garansi dan prediksi umur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan seluruh konsep $R(t)$, $h(t)$, dan penyensoran kanan telah dikuasai; 2. Siapkan perangkat lunak pengolah data sederhana (spreadsheet/Python); 3. Lanjutkan ke pemodelan parametrik pada Buku 02.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Buku 01 mencakup 18 bab (91 subbab) sebagai fondasi, mengapa pemodelan Weibull wajib dipelajari di Buku 02? <em>Kunci singkat:</em> Karena mayoritas komponen mekanik memiliki laju gagal tak konstan ($\beta \ne 1$) yang tidak akurat dimodelkan eksponensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis reliabilitas perangkat lunak berbasis AI.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Evaluasi mandiri pemahaman konsep inti keandalan</em> sebagai panduan aplikasi rekayasa. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perangkat lunak Weibull komersial tanpa memahami konsep dasar $R(t)$, $F(t)$, dan $h(t)$.</p>

  </details>

</details>
