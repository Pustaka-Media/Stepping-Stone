<h1>Model Populasi, Interaksi, dan Keseimbangan</h1>

**Bidang:** 01. MATEMATIKA | **Cabang:** 08. Matematika Terapan | **Rumpun:** 02. Model Pertumbuhan, Populasi, dan Perubahan | **Buku:** 10

**Struktur:** 19 Bab, 100 Subbab (variasi 5–6 subbab per bab). **Batas Cakupan Buku 10:** Populasi, interaksi antarspesies, pemanenan, dan titik-keseimbangan sebagai hasil model; model pertumbuhan dasar menjadi milik Buku 09, medan arah serta isoklin planar menjadi milik Buku 11, persamaan beda diskret menjadi milik Buku 12, dan teori kestabilan sistem serta analisis titik tetap formal menjadi milik cabang Persamaan Diferensial serta cabang Calculus Buku 37.

<h2>Daftar Bab Buku 10</h2>

<details>
<summary><h2>Bab 1: Neraca Populasi dan Perubahan Netto</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka buku "Model Populasi, Interaksi, dan Keseimbangan" ini membangun fondasi akuntansi jumlah individu sebelum masuk ke hukum pertumbuhan terbatas maupun interaksi antarspesies. Seluruh uraian bergerak dari persamaan neraca kelahiran, kematian, imigrasi, dan emigrasi menuju laju per kapita serta pengujian kewajaran data sensus.</p>

<details>
<summary><h3>A. Persamaan neraca kelahiran, kematian, dan migrasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merumuskan perubahan jumlah individu dalam suatu wilayah sebagai selisih arus masuk dan arus keluar pada selang waktu tertentu.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Komponen arus masuk: jumlah kelahiran hidup B dan imigrasi I</li>
  <li>Komponen arus keluar: jumlah kematian D dan emigrasi E</li>
  <li>Bentuk neraca diskret ΔN = (B − D) + (I − E) untuk selang waktu Δt</li>
  <li>Pembedaan populasi tertutup (I = E = 0) dari populasi terbuka</li>
</ul>

<h4>Definisi & notasi</h4>
<p>N(t) menyatakan cacah individu pada waktu t (satuan: individu). B dan D berturut-turut adalah banyaknya kelahiran dan kematian pada selang [t, t+Δt], sedangkan I dan E menyatakan arus imigrasi dan emigrasi. Pertumbuhan alami ialah B − D dan migrasi netto ialah I − E.</p>

<h4>Rumus & prosedur</h4>
<p>Gunakan persamaan N(t+Δt) = N(t) + (B − D) + (I − E). Periksa bahwa keempat arus menggunakan selang waktu dan batas geografis yang sama sebelum dijumlahkan.</p>

<h4>Contoh & latihan</h4>
<p>Kota pesisir mencatat 2.400 individu awal, B = 180 kelahiran, D = 95 kematian, I = 60 imigran, dan E = 45 emigran dalam satu tahun. Perubahan netto adalah ΔN = (180 − 95) + (60 − 45) = 85 + 15 = 100 individu, sehingga N(1) = 2.500 individu. Latihan: hitung N(1) bila emigrasi meningkat menjadi 170 individu.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 1A (Persamaan neraca kelahiran, kematian, dan migrasi) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Neraca Populasi dan Perubahan Netto. Menjadi landasan langsung bagi laju pertumbuhan kontinu di subbab 1B–1D; pertumbuhan eksponensial murni tetap menjadi cakupan Buku 09. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi landasan langsung bagi laju pertumbuhan kontinu di subbab 1B–1D; pertumbuhan eksponensial murni tetap menjadi cakupan Buku 09. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1 (Population Growth); Kot (2001), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan paling sering adalah menjumlahkan persentase kelahiran dengan jumlah kematian mutlak, atau mencampur data kelahiran tahunan dengan data migrasi triwulanan.</p>

</details>

<details>
<summary><h3>B. Laju pertumbuhan alami dan laju per kapita</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengubah perubahan mutlak menjadi laju relatif per individu agar populasi dengan ukuran awal berbeda dapat dibandingkan secara adil.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Definisi laju kelahiran per kapita b = B/(N·Δt) dan kematian per kapita d = D/(N·Δt)</li>
  <li>Laju pertumbuhan intrinsik netto r = b − d</li>
  <li>Tanda r: bertumbuh (r > 0), tetap (r = 0), dan menyusut (r < 0)</li>
  <li>Pengaruh satuan waktu (hari, bulan, tahun) terhadap nilai numerik r</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Notasi b dan d bersatuan individu/(individu·waktu) atau waktu⁻¹. Selisih r = b − d disebut laju pertumbuhan per kapita (intrinsic rate of increase) pada kondisi tanpa batasan sumber daya (Kot, 2001).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung b = B/(N₀·Δt), d = D/(N₀·Δt), lalu r = b − d. Jika diperlukan konversi satuan dari tahun ke bulan pada aproksimasi laju kontinu, bagi r dengan 12 (bukan dengan membagi pertumbuhan persentase majemuk).</p>

<h4>Contoh & latihan</h4>
<p>Koloni ragi berjumlah N₀ = 1.000 sel menghasilkan B = 240 sel baru dan D = 40 sel mati dalam 2 jam. Maka b = 240/(1.000×2) = 0,12 jam⁻¹, d = 40/(1.000×2) = 0,02 jam⁻¹, dan r = 0,10 jam⁻¹. Latihan: bandingkan dengan koloni kedua berukuran 5.000 sel dengan B = 900 dan D = 300 selama 2 jam.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 1B (Laju pertumbuhan alami dan laju per kapita) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Neraca Populasi dan Perubahan Netto. Menjadi jembatan antara neraca empiris (Bab 1) dan penurunan hukum logistik (Bab 2); penyelesaian ODE eksponensial dirujuk ke Buku 09 dan Calculus Buku 35–37. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi jembatan antara neraca empiris (Bab 1) dan penurunan hukum logistik (Bab 2); penyelesaian ODE eksponensial dirujuk ke Buku 09 dan Calculus Buku 35–37. <strong>Sumber:</strong> Kot (2001), Bab 1, hlm. 3–6; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah lupa membagi dengan ukuran populasi awal N₀ atau mengabaikan panjang selang waktu Δt sehingga satuan r keliru.</p>

</details>

<details>
<summary><h3>C. Migrasi netto dalam populasi terbuka</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyertakan arus imigrasi dan emigrasi ke dalam persamaan laju agar model wilayah nyata tidak bias akibat perpindahan penduduk atau satwa.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Migrasi netto per kapita m = (I − E)/(N·Δt)</li>
  <li>Arus imigrasi konstan M sebagai suku sumber tambahan</li>
  <li>Perbedaan migrasi proporsional terhadap N dari migrasi tetap</li>
  <li>Interpretasi ekologi konsep sumber–rosot (source–sink)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Laju perubahan populasi terbuka berbentuk dN/dt = (b − d)N + I − E. Bila arus masuk dan keluar sebanding dengan populasi lokal, ditulis dN/dt = (r + m)N; bila berupa pasokan konstan dari luar, ditulis dN/dt = rN + M.</p>

<h4>Rumus & prosedur</h4>
<p>Pisahkan terlebih dahulu apakah arus perpindahan bergantung pada N (misalnya persentase kawanan bermigrasi) atau tetap (misalnya restocking bibit ikan sebanyak M ekor per tahun).</p>

<h4>Contoh & latihan</h4>
<p>Danau ikan memiliki r = −0,05 tahun⁻¹ (kematian alami melebihi kelahiran) tetapi menerima tebar benih konstan M = 400 ekor/tahun. Persamaan laju adalah dN/dt = −0,05N + 400. Titik keseimbangan dicapai saat dN/dt = 0, yaitu N* = 400/0,05 = 8.000 ekor. Latihan: tentukan N* jika M diturunkan menjadi 250 ekor/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 1C (Migrasi netto dalam populasi terbuka) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Neraca Populasi dan Perubahan Netto. Persamaan dengan suku tetap serupa muncul kembali pada model pemanenan konstan di Bab 10; di sini fokusnya adalah pasokan masuk. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Persamaan dengan suku tetap serupa muncul kembali pada model pemanenan konstan di Bab 10; di sini fokusnya adalah pasokan masuk. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan klasik ialah memasukkan restocking tetap M ke dalam laju per kapita r, yang menyebabkan prediksi ledakan atau kepunahan yang salah ketika N berubah.</p>

</details>

<details>
<summary><h3>D. Asumsi populasi homogen dan batas agregasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali kondisi saat pengelompokan semua individu dalam satu variabel N sah dipakai dan kapan struktur umur atau ruang mulai diperlukan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Asumsi pencampuran merata dan tidak adanya struktur umur</li>
  <li>Kapan nilai N harus berupa populasi efektif atau biomassa total</li>
  <li>Tanda awal kegagalan model agregat (perubahan rasio muda terhadap dewasa)</li>
  <li>Perbedaan antara model deterministik dan fluktuasi acak populasi kecil</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Variabel keadaan N(t) dapat menyatakan cacah individu (ekor, orang, sel) atau biomassa (kg, ton). Model agregat menganggap semua individu memiliki rata-rata laju lahir b dan mati d yang identik.</p>

<h4>Rumus & prosedur</h4>
<p>Sebelum memilih model Buku 10, periksa tiga syarat: (1) ukuran populasi cukup besar untuk meredam gangguan acak, (2) komposisi umur relatif stabil, dan (3) habitat cukup seragam.</p>

<h4>Contoh & latihan</h4>
<p>Stok ikan tuna di laut lepas dimodelkan memakai biomassa total B (ton) karena ikan dewasa jauh lebih berat daripada juvenil. Sebaliknya, sensus rusa di pulau kecil dapat memakai cacah ekor N jika rasio anak–induk stabil antar tahun. Latihan: evaluasi dua kasus lapangan yang tepat atau tidak tepat memakai model agregat.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 1D (Asumsi populasi homogen dan batas agregasi) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Neraca Populasi dan Perubahan Netto. Model berstruktur umur (matriks Leslie) dan model spasial berada di luar cakupan Buku 10 dan dirujuk ke literatur lanjutan seperti Kot (2001) Bagian II. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Model berstruktur umur (matriks Leslie) dan model spasial berada di luar cakupan Buku 10 dan dirujuk ke literatur lanjutan seperti Kot (2001) Bagian II. <strong>Sumber:</strong> Kot (2001), Bab 1 & Bab 19; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan sering terjadi ketika model deterministik kontinu diterapkan pada populasi yang tinggal 3–5 ekor; pada ukuran sekecil itu peluang kepunahan acak mendominasi.</p>

</details>

<details>
<summary><h3>E. Audit kewajaran neraca dan satuan sensus</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memeriksa konsistensi internal tabel sensus populasi sebelum angka digunakan untuk menaksir parameter pertumbuhan maupun interaksi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji tutup buku: N(t+1) dibandingkan dengan N(t) + B − D + I − E</li>
  <li>Deteksi selisih sensus (under-reporting atau migrasi tak tercatat)</li>
  <li>Konsistensi dimensi setiap suku dalam persamaan laju</li>
  <li>Membedakan satuan laju mutlak (individu/tahun) dari laju relatif (tahun⁻¹)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Setiap suku dalam dN/dt = rN + M wajib berdimensi [individu]/[waktu]. Bila N diukur dalam ribuan ekor, maka r tetap berdimensi [waktu]⁻¹ tetapi M harus dalam satuan ribuan ekor per satuan waktu.</p>

<h4>Rumus & prosedur</h4>
<p>Lakukan tiga cek cepat: (1) bandingkan selisih neraca terhadap sensus aktual, (2) catat residu ε = N_sensus − N_neraca, dan (3) selidiki bila |ε|/N lebih besar dari ambang galat survei.</p>

<h4>Contoh & latihan</h4>
<p>Sensus rusa awal N(0) = 500 ekor, tercatat B = 120, D = 70, I = 10, E = 20, sehingga neraca memprediksi N(1) = 540 ekor. Bila survei akhir mencatat 518 ekor, selisih ε = −22 ekor (−4,1%) mengindikasikan kematian atau emigrasi tak tercatat. Latihan: hitung galat relatif bila N_sensus = 565 ekor.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 1E (Audit kewajaran neraca dan satuan sensus) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Neraca Populasi dan Perubahan Netto. Prosedur audit satuan ini dipakai berulang pada pembacaan tabel populasi (Bab 13) dan penaksiran parameter lapangan (Bab 14). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Prosedur audit satuan ini dipakai berulang pada pembacaan tabel populasi (Bab 13) dan penaksiran parameter lapangan (Bab 14). <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah langsung menyesuaikan nilai r agar cocok dengan sensus akhir tanpa memeriksa kemungkinan data migrasi yang hilang.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Model Pertumbuhan Logistik dan Daya Dukung</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari pertumbuhan tanpa batas (Buku 09) ke pertumbuhan yang dikendalikan oleh ketersediaan sumber daya lingkungan. Pembaca menurunkan makna fisis daya dukung K, titik belok N = K/2, serta waktu yang dibutuhkan populasi untuk mendekati kesetimbangan.</p>

<details>
<summary><h3>A. Dari pertumbuhan eksponensial ke keterbatasan lingkungan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan secara fisis mengapa pertumbuhan eksponensial pasti berhenti dan bagaimana faktor kepadatan menekan laju per kapita.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gejala keterbatasan ruang, pangan, dan akumulasi limbah</li>
  <li>Pengertian ketergantungan kepadatan (density dependence) negatif</li>
  <li>Perbandingan kurva J (eksponensial) dan kurva S (sigmoid/logistik)</li>
  <li>Transisi konseptual dari Buku 09 ke Buku 10</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada model eksponensial, (1/N)(dN/dt) = r konstan. Pada model logistik Verhulst (1838), laju per kapita ditulis sebagai fungsi linear menurun: (1/N)(dN/dt) = r(1 − N/K) dengan r &gt; 0 dan K &gt; 0.</p>

<h4>Rumus & prosedur</h4>
<p>Tentukan dulu apakah laju pertumbuhan per kapita tetap atau menurun saat N membesar. Jika data menunjukkan penurunan proporsional terhadap N, model logistik lebih layak daripada eksponensial.</p>

<h4>Contoh & latihan</h4>
<p>Populasi bakteri pada cawan petri mula-mula menggandakan diri tiap jam (r ≈ 0,69 jam⁻¹), tetapi melambat tajam ketika kepadatan mencapai setengah kapasitas cawan. Latihan: jelaskan dua penyebab biologis penurunan laju per kapita pada kepadatan tinggi.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 2A (Dari pertumbuhan eksponensial ke keterbatasan lingkungan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pertumbuhan Logistik dan Daya Dukung. Menjadi fondasi bagi seluruh model interaksi spesies (Bab 4–9) dan pemanenan (Bab 10–11). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi seluruh model interaksi spesies (Bab 4–9) dan pemanenan (Bab 10–11). <strong>Sumber:</strong> Murray (2002), Bab 1, hlm. 1–4; Kot (2001), Bab 1, hlm. 3–7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap K sebagai 'pagar keras' yang mendadak menghentikan kelahiran; dalam model logistik, perlambatan terjadi mulus sejak N masih jauh di bawah K.</p>

</details>

<details>
<summary><h3>B. Persamaan Verhulst dan makna daya dukung K</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami arti setiap parameter pada persamaan logistik dan bagaimana perubahan K menggeser batas populasi jangka panjang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk baku dN/dt = rN(1 − N/K)</li>
  <li>Tiga daerah perilaku: N &lt; K (tumbuh), N = K (setimbang), N &gt; K (menyusut)</li>
  <li>Dua titik keseimbangan: N* = 0 dan N* = K</li>
  <li>Pengaruh perubahan musiman atau perbaikan habitat terhadap K</li>
</ul>

<h4>Definisi & notasi</h4>
<p>dN/dt = rN(1 − N/K) dengan N ≥ 0. Faktor (1 − N/K) disebut fraksi kapasitas lingkungan yang masih tersedia; bila N &gt; K, faktor ini bernilai negatif sehingga dN/dt &lt; 0.</p>

<h4>Rumus & prosedur</h4>
<p>Substitusikan nilai N terhadap K: bila N = 0,2K maka fraksi ruang tersisa 0,8 sehingga laju pertumbuhan sebesar 0,8rN. Bila N = 1,2K maka laju menjadi −0,2rN (populasi menyusut kembali ke K).</p>

<h4>Contoh & latihan</h4>
<p>Kolam budidaya memiliki K = 2.000 ikan dan r = 0,4 tahun⁻¹. Pada N = 500, dN/dt = 0,4(500)(1 − 500/2.000) = 150 ikan/tahun. Pada N = 2.500, dN/dt = 0,4(2.500)(1 − 1,25) = −250 ikan/tahun. Latihan: hitung dN/dt untuk N = 0, N = 1.000, dan N = 2.000.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 2B (Persamaan Verhulst dan makna daya dukung K) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pertumbuhan Logistik dan Daya Dukung. Persamaan Verhulst menjadi dasar kurva surplus produksi perikanan Schaefer pada Bab 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Persamaan Verhulst menjadi dasar kurva surplus produksi perikanan Schaefer pada Bab 11. <strong>Sumber:</strong> Kot (2001), Bab 1, hlm. 6–8; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang kerap muncul ialah menyatakan bahwa populasi dengan N₀ &gt; K tidak mungkin terjadi; pada kenyataannya populasi bisa melampaui K sementara waktu lalu turun menuju K.</p>

</details>

<details>
<summary><h3>C. Laju pertumbuhan maksimum dan titik belok N = K/2</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan pada ukuran populasi berapa laju pertambahan mutlak dN/dt mencapai nilai terbesar sebagai dasar pengelolaan sumber daya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk kuadratik f(N) = rN − (r/K)N²</li>
  <li>Turunan pertama f'(N) = r(1 − 2N/K) = 0 menghasilkan N = K/2</li>
  <li>Nilai laju maksimum (dN/dt)_maks = rK/4</li>
  <li>Makna geometris titik belok pada kurva sigmoid N(t)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Fungsi laju pertumbuhan f(N) = rN(1 − N/K) adalah parabola terbuka ke bawah dengan akar di N = 0 dan N = K. Puncaknya berada tepat di tengah, yaitu N_inf = K/2, dengan tinggi f(K/2) = rK/4.</p>

<h4>Rumus & prosedur</h4>
<p>Untuk mencari laju pertumbuhan mutlak maksimum: (1) pastikan K dan r positif, (2) hitung N_puncak = K/2, dan (3) hitung Laju_maks = rK/4. Bila N₀ &lt; K/2, laju mula-mula naik lalu turun; bila N₀ &gt; K/2, laju terus menurun sejak awal.</p>

<h4>Contoh & latihan</h4>
<p>Untuk kolam ikan dengan K = 2.000 dan r = 0,4 tahun⁻¹, titik belok terjadi di N = 1.000 ekor dengan laju pertambahan maksimum 0,4×2.000/4 = 200 ekor/tahun. Latihan: bandingkan laju di N = 800, N = 1.000, dan N = 1.200 untuk membuktikan simetri parabola.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 2C (Laju pertumbuhan maksimum dan titik belok N = K/2) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pertumbuhan Logistik dan Daya Dukung. Nilai puncak rK/4 menjadi angka ambang kritis pemanenan konstan pada Bab 10 dan nilai MSY pada Bab 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Nilai puncak rK/4 menjadi angka ambang kritis pemanenan konstan pada Bab 10 dan nilai MSY pada Bab 11. <strong>Sumber:</strong> Murray (2002), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan populer adalah mengacaukan laju per kapita maksimum (di N → 0, nilainya r) dengan laju total maksimum (di N = K/2, nilainya rK/4).</p>

</details>

<details>
<summary><h3>D. Solusi tertutup kurva sigmoid dan pembacaan grafik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan rumus eksplisit N(t) untuk memprediksi ukuran populasi pada waktu tertentu tanpa menurunkan ulang integralnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rumus N(t) = K / (1 + ((K − N₀)/N₀) e^(−rt))</li>
  <li>Perilaku batas saat t → ∞ menuju K untuk setiap N₀ &gt; 0</li>
  <li>Sifat kurva ketika N₀ &lt; K/2, N₀ = K/2, dan N₀ &gt; K</li>
  <li>Pencocokan cepat titik data terhadap grafik sigmoid</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Konstanta posisi awal sering diringkas sebagai C = (K − N₀)/N₀ sehingga N(t) = K/(1 + C e^(−rt)). Perhatikan C &gt; 0 jika N₀ &lt; K, C = 0 jika N₀ = K, dan −1 &lt; C &lt; 0 jika N₀ &gt; K.</p>

<h4>Rumus & prosedur</h4>
<p>Langkah prediksi: (1) hitung C = (K − N₀)/N₀, (2) hitung e^(−rt), (3) evaluasi 1 + C e^(−rt), dan (4) bagi K dengan hasil tersebut. Verifikasi N(0) = N₀.</p>

<h4>Contoh & latihan</h4>
<p>Misalkan K = 1.000, N₀ = 100, dan r = 0,5 tahun⁻¹. Maka C = (1.000−100)/100 = 9. Pada t = 2 tahun, e^(−1) ≈ 0,3679, sehingga N(2) = 1.000/(1 + 9×0,3679) ≈ 1.000/4,311 ≈ 232 individu. Latihan: hitung N(4) dan N(6).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 2D (Solusi tertutup kurva sigmoid dan pembacaan grafik) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pertumbuhan Logistik dan Daya Dukung. Penurunan metode pemisahan variabel untuk rumus ini menjadi ranah Calculus Buku 35–37; Buku 10 fokus pada penerapan dan pembacaan nilainya. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Penurunan metode pemisahan variabel untuk rumus ini menjadi ranah Calculus Buku 35–37; Buku 10 fokus pada penerapan dan pembacaan nilainya. <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Kot (2001), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan rumus dengan tanda +rt pada eksponen, atau lupa tanda kurung pada penyebut 1 + C e^(−rt).</p>

</details>

<details>
<summary><h3>E. Menghitung waktu menuju fraksi daya dukung</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjawab pertanyaan perencanaan seperti berapa lama populasi mencapai 50%, 80%, atau 90% dari daya dukung lingkungan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rumus waktu t = (1/r) ln(C · p/(1 − p)) dengan p = N/K</li>
  <li>Waktu mencapai titik belok N = K/2 ketika N₀ &lt; K/2</li>
  <li>Ketidaksamaan logaritma: populasi tidak pernah persis mencapai K dalam waktu berhingga</li>
  <li>Pengaruh memperbesar r dibandingkan memperkecil N₀</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Tetapkan target p = N(t)/K dengan 0 &lt; p &lt; 1. Dari N(t) = K/(1 + C e^(−rt)) diperoleh t_p = (1/r) ln[(K−N₀)p / (N₀(1−p))].</p>

<h4>Rumus & prosedur</h4>
<p>Pastikan target fraksi p memenuhi p &lt; 1 bila N₀ &lt; K. Jika ditanya waktu menuju 50% K, substitusi p = 0,5 sehingga faktor p/(1−p) = 1 dan t_{0,5} = (1/r) ln((K−N₀)/N₀).</p>

<h4>Contoh & latihan</h4>
<p>Dengan K = 1.000, N₀ = 100, r = 0,5 tahun⁻¹ (C = 9): waktu menuju N = 500 (p = 0,5) adalah t = (1/0,5) ln(9) ≈ 2 × 2,197 = 4,39 tahun. Menuju N = 900 (p = 0,9) adalah t = 2 ln(9×9) = 2 ln(81) ≈ 8,79 tahun. Latihan: hitung waktu menuju N = 800.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 2E (Menghitung waktu menuju fraksi daya dukung) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pertumbuhan Logistik dan Daya Dukung. Konsep waktu pencapaian fraksi K sangat relevan untuk proyeksi pemulihan stok konservasi pada Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Konsep waktu pencapaian fraksi K sangat relevan untuk proyeksi pemulihan stok konservasi pada Bab 18. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan sering terjadi ketika mencoba memasukkan p = 1 ke dalam rumus, yang menghasilkan pembagian dengan nol di ln(·/0).</p>

</details>

<details>
<summary><h3>F. Pembandingan langsung logistik dan eksponensial</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengkuantifikasi galat prediksi apabila model eksponensial tetap dipaksakan pada populasi yang sebenarnya dibatasi daya dukung.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rentang awal N₀ ≪ K saat kedua model hampir berimpit</li>
  <li>Menghitung rasio prediksi N_eks(t)/N_log(t) pada beberapa nilai t</li>
  <li>Dampak overestimate bagi anggaran pakan atau fasilitas konservasi</li>
  <li>Kriteria praktis kapan mengganti model Buku 09 ke model logistik</li>
</ul>

<h4>Definisi & notasi</h4>
<p>N_eks(t) = N₀ e^(rt), sedangkan N_log(t) = K N₀ / (N₀ + (K−N₀) e^(−rt)). Selisih relatifnya ialah (N_eks − N_log)/N_log = (N₀/K)(e^(rt) − 1).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung nilai N₀/K pada data awal. Bila N(t)/K sudah melampaui 0,2, bandingkan selisih prediksi kedua model untuk melihat apakah asumsi eksponensial masih aman.</p>

<h4>Contoh & latihan</h4>
<p>Pada K = 1.000, N₀ = 100, r = 0,5 tahun⁻¹: pada t = 4 tahun, model eksponensial memprediksi 100 e² ≈ 739, sedangkan model logistik memprediksi 1.000/(1+9e^(−2)) ≈ 451 (eksponensial melebihi +64%). Latihan: ulangi pada t = 1 tahun untuk melihat seberapa kecil selisih di fase awal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 2F (Pembandingan langsung logistik dan eksponensial) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pertumbuhan Logistik dan Daya Dukung. Menutup jembatan konseptual langsung dengan Buku 09 sekaligus membuka pintu ke modifikasi efek Allee di Bab 3. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menutup jembatan konseptual langsung dengan Buku 09 sekaligus membuka pintu ke modifikasi efek Allee di Bab 3. <strong>Sumber:</strong> Kot (2001), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira model eksponensial 'salah total'; pada t sangat kecil atau N ≪ K ia tetap merupakan aproksimasi lokal yang sangat berguna.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Variasi Daya Dukung dan Efek Allee</h2></summary>

<p><strong>Catatan:</strong> Tidak semua populasi bertumbuh cepat ketika jumlahnya sangat kecil. Bab ini memperluas model logistik dengan memasukkan ambang kepadatan minimum (efek Allee) serta kapasitas lingkungan yang berubah menurut musim atau degradasi habitat.</p>

<details>
<summary><h3>A. Mekanisme biologis efek Allee</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengidentifikasi penyebab ekologis yang membuat laju per kapita justru turun ketika populasi terlalu jarang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kesulitan menemukan pasangan pada satwa berhabitat luas</li>
  <li>Kegagalan pertahanan berkelompok atau berburu kooperatif</li>
  <li>Penurunan efektivitas penyerbukan pada tumbuhan jarang</li>
  <li>Perbedaan efek Allee lemah dan efek Allee kuat</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada efek Allee lemah, laju per kapita menurun saat N kecil namun tetap positif (g(N) &gt; 0 untuk N &gt; 0). Pada efek Allee kuat, terdapat ambang kritis A &gt; 0 sehingga g(N) &lt; 0 saat 0 &lt; N &lt; A (Kot, 2001).</p>

<h4>Rumus & prosedur</h4>
<p>Periksa tanda dN/dt pada kepadatan sangat rendah: bila individu terisolasi gagal berkembang biak sehingga kematian melampaui kelahiran, gunakan model dengan ambang Allee kuat.</p>

<h4>Contoh & latihan</h4>
<p>Spesies koral laut pemijah massal mengalami penurunan keberhasilan fertilisasi bila kepadatan koloni turun di bawah ambang tertentu. Latihan: sebutkan dua contoh satwa darat yang rentan terhadap efek Allee kuat.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 3A (Mekanisme biologis efek Allee) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Variasi Daya Dukung dan Efek Allee. Berkaitan erat dengan penetapan populasi minimum layak (MVP) pada kebijakan konservasi di Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan penetapan populasi minimum layak (MVP) pada kebijakan konservasi di Bab 18. <strong>Sumber:</strong> Kot (2001), Bab 2; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menyamakan ukuran kecil akibat bencana dengan efek Allee; efek Allee mensyaratkan laju per kapita benar-benar turun saat N mengecil.</p>

</details>

<details>
<summary><h3>B. Model kubik dengan ambang kepadatan minimum A</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan tiga titik keseimbangan pada model logistik yang dimodifikasi efek Allee kuat serta menafsirkan perannya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan dN/dt = rN(1 − N/K)(N/A − 1) dengan 0 &lt; A &lt; K</li>
  <li>Tiga titik keseimbangan: N* = 0, N* = A, dan N* = K</li>
  <li>Arah perubahan N pada selang (0, A), (A, K), dan (K, ∞)</li>
  <li>Peran A sebagai batas jurang kepunahan (Allee threshold)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Model kubik baku ditulis dN/dt = rN(1 − N/K)(N/A − 1). Parameter r &gt; 0 mengatur skala laju, A adalah ambang minimum lestari, dan K adalah daya dukung.</p>

<h4>Rumus & prosedur</h4>
<p>Uji tanda di tiap selang: (1) untuk 0 &lt; N &lt; A, (1−N/K) &gt; 0 dan (N/A−1) &lt; 0 sehingga dN/dt &lt; 0 (menuju 0); (2) untuk A &lt; N &lt; K, keduanya positif (menuju K); (3) untuk N &gt; K, dN/dt &lt; 0 (kembali ke K).</p>

<h4>Contoh & latihan</h4>
<p>Populasi burung laut memiliki A = 200 pasang dan K = 1.200 pasang dengan r = 0,2 tahun⁻¹. Pada N = 150, (1−150/1.200)(150/200−1) = 0,875×(−0,25) &lt; 0 sehingga populasi punah. Pada N = 300, dN/dt = 0,2×300×0,75×0,5 = +22,5 pasang/tahun. Latihan: hitung dN/dt pada N = 500 dan N = 1.400.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 3B (Model kubik dengan ambang kepadatan minimum A) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Variasi Daya Dukung dan Efek Allee. Analisis formal bifurkasi dan kestabilan parameternya menjadi cakupan cabang Persamaan Diferensial; di sini penekanan pada pembacaan hasil model. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Analisis formal bifurkasi dan kestabilan parameternya menjadi cakupan cabang Persamaan Diferensial; di sini penekanan pada pembacaan hasil model. <strong>Sumber:</strong> Murray (2002), Bab 1, hlm. 4–7; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira faktor (N/A − 1) tetap berlaku jika N = 0; pada N = 0, faktor pengali N di depan membuat dN/dt = 0.</p>

</details>

<details>
<summary><h3>C. Menafsirkan risiko kepunahan di dekat ambang A</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menilai margin keamanan populasi apabila gangguan lingkungan atau perburuan sewaktu-waktu menurunkan N.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jarak penyangga populasi d_aman = N − A</li>
  <li>Sifat asimetris: pulih perlahan di atas A, runtuh cepat di bawah A</li>
  <li>Mengapa program restocking harus melewati ambang A sekaligus</li>
  <li>Konsekuensi ketidakpastian penaksiran nilai A</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Margin keamanan didefinisikan sebagai N_sekarang − A. Bila terdapat guncangan musiman sebesar Δ_g, syarat aman mengharuskan N_sekarang − Δ_g &gt; A.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung selisih N terhadap A sebelum menyusun program pelepasliaran. Bila jumlah bibit yang dilepas kurang dari A, seluruh populasi berisiko gagal bertahan.</p>

<h4>Contoh & latihan</h4>
<p>Spesies dengan A = 200 dipulihkan dengan melepas 150 individu; model meramalkan penurunan bertahap menuju kepunahan. Melepas 260 individu dalam satu musim melewati ambang aman 200 sehingga populasi tumbuh menuju K. Latihan: hitung jumlah minimum pelepasan jika tingkat kematian awal 20%.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 3C (Menafsirkan risiko kepunahan di dekat ambang A) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Variasi Daya Dukung dan Efek Allee. Menjadi argumen kuantitatif utama dalam penetapan batas bawah konservasi pada Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi argumen kuantitatif utama dalam penetapan batas bawah konservasi pada Bab 18. <strong>Sumber:</strong> Kot (2001), Bab 2; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan manajemen ialah membagi pelepasan 260 individu menjadi 2 tahap terpisah (130 ekor per tahun), yang keduanya berada di bawah ambang A.</p>

</details>

<details>
<summary><h3>D. Daya dukung musiman dan fluktuasi K(t)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami dampak perubahan ketersediaan pangan atau curah hujan yang membuat daya dukung naik turun sepanjang tahun.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Fungsi periodik K(t) = K₀ + ΔK sin(ωt)</li>
  <li>Fenomena keterlambatan fase (lag) antara puncak K(t) dan puncak N(t)</li>
  <li>Pengaruh rasio r/ω: respons cepat vs rata-rata lingkungan</li>
  <li>Risiko kepunahan saat nilai minimum K₀ − ΔK terlalu kecil</li>
</ul>

<h4>Definisi & notasi</h4>
<p>K₀ menyatakan daya dukung rata-rata tahunan, ΔK &lt; K₀ adalah amplitudo variasi musim, dan ω = 2π/T dengan T periode satu tahun.</p>

<h4>Rumus & prosedur</h4>
<p>Periksa rasio K_min/K_max = (K₀ − ΔK)/(K₀ + ΔK). Bila spesies bereproduksi lambat (r kecil dibanding ω), populasi cenderung mengikuti rata-rata harmonik K bukan puncak musiman.</p>

<h4>Contoh & latihan</h4>
<p>Padang rumput memiliki K₀ = 1.000 ternak dan ΔK = 350 ternak (K berayun 650–1.350 antara kemarau dan hujan). Jika peternak menjaga jumlah ternak pada 1.200 ekor sepanjang tahun, pada musim kemarau N jauh melampaui K_min = 650 sehingga terjadi kelaparan. Latihan: hitung rata-rata harmonik dari K_min = 650 dan K_max = 1.350.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 3D (Daya dukung musiman dan fluktuasi K(t)) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Variasi Daya Dukung dan Efek Allee. Konsep K musiman langsung diterapkan dalam soal pengelolaan ternak dan lahan penggembalaan di Bab 16. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Konsep K musiman langsung diterapkan dalam soal pengelolaan ternak dan lahan penggembalaan di Bab 16. <strong>Sumber:</strong> Murray (2002), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan populer ialah menyamakan kapasitas aman tahunan dengan daya dukung puncak musim hujan.</p>

</details>

<details>
<summary><h3>E. Degradasi dan fragmentasi habitat pada parameter K</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memodelkan penyusutan luas habitat secara proporsional terhadap kapasitas K dan menilai konsekuensinya bagi populasi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Hubungan proporsional K = κ · L_habitat dengan κ densitas maksimum</li>
  <li>Dampak penurunan K bertahap terhadap populasi yang semula di N = K_awal</li>
  <li>Interaksi berbahaya antara penurunan K dan ambang Allee A</li>
  <li>Kapan penyusutan habitat mendorong populasi melewati ambang punah</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika luas habitat L menyusut dengan faktor f (0 &lt; f &lt; 1), maka kapasitas baru menjadi K_baru = f · K_awal. Pada model Allee kuat, kondisi koeksistensi lestari mensyaratkan K_baru &gt; A.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung rasio K_baru/A. Bila penyusutan habitat memaksa K_baru turun mendekati A, bahkan tanpa perburuan pun populasi kehilangan daya pulih.</p>

<h4>Contoh & latihan</h4>
<p>Hutan seluas 500 ha mendukung K = 1.000 ekor rusa (κ = 2 ekor/ha) dengan ambang Allee A = 250 ekor. Jika konversi lahan mengurangi hutan menjadi 180 ha, maka K_baru = 360 ekor (masih di atas A). Bila tersisa 110 ha, K_baru = 220 &lt; A sehingga kepunahan tak terhindarkan. Latihan: tentukan luas hutan minimum agar K_baru ≥ 2A.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 3E (Degradasi dan fragmentasi habitat pada parameter K) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Variasi Daya Dukung dan Efek Allee. Menutup analisis satu spesies sebelum melangkah ke interaksi dua spesies (mangsa–pemangsa) pada Bab 4. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menutup analisis satu spesies sebelum melangkah ke interaksi dua spesies (mangsa–pemangsa) pada Bab 4. <strong>Sumber:</strong> Kot (2001), Bab 1 & Bab 15; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap penurunan luas habitat sebesar 50% hanya menurunkan populasi sementara; jika ada ambang Allee, efeknya bisa memicu kepunahan permanen.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Interaksi Mangsa dan Pemangsa Lotka–Volterra</h2></summary>

<p><strong>Catatan:</strong> Mulai bab ini, model melibatkan dua populasi yang saling memengaruhi secara langsung. Fokusnya ialah perumusan model klasik Lotka (1925) dan Volterra (1926) untuk interaksi mangsa–pemangsa serta makna fisik setiap parameter pertemuannya.</p>

<details>
<summary><h3>A. Asumsi dasar dan sejarah model Lotka–Volterra</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami konteks biologis di balik persamaan pasangan pertama dalam ekologi matematika dan batasan asumsi idealnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Latar belakang kajian perikanan Laut Adriatik (Volterra, 1926) dan biokimia (Lotka, 1925)</li>
  <li>Asumsi mangsa tumbuh eksponensial tanpa pemangsa</li>
  <li>Asumsi pemangsa punah eksponensial tanpa mangsa</li>
  <li>Hukum aksi massa: laju pertemuan sebanding dengan hasil kali N·P</li>
</ul>

<h4>Definisi & notasi</h4>
<p>N(t) menyatakan jumlah mangsa dan P(t) menyatakan jumlah pemangsa. Sistem dasar berbentuk dN/dt = αN − βNP dan dP/dt = δNP − γP dengan keempat parameter α, β, δ, γ &gt; 0.</p>

<h4>Rumus & prosedur</h4>
<p>Identifikasi secara terpisah peran tiap suku: αN (pertumbuhan mangsa sendiri), −βNP (kematian mangsa akibat dimangsa), δNP (penambahan pemangsa dari konsumsi mangsa), dan −γP (kematian alami pemangsa).</p>

<h4>Contoh & latihan</h4>
<p>Pada ekosistem kelinci–rubah, jika rubah lenyap (P = 0), kelinci mengikuti dN/dt = αN. Jika kelinci lenyap (N = 0), rubah mengikuti dP/dt = −γP. Latihan: tuliskan makna dan satuan fisis dari α, β, δ, dan γ jika N dan P bersatuan ekor serta t bersatuan tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 4A (Asumsi dasar dan sejarah model Lotka–Volterra) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Interaksi Mangsa dan Pemangsa Lotka–Volterra. Untuk pengenalan teori kestabilan Jacobiannya dirujuk ke cabang Persamaan Diferensial; Buku 10 fokus pada model dan interpretasinya. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Untuk pengenalan teori kestabilan Jacobiannya dirujuk ke cabang Persamaan Diferensial; Buku 10 fokus pada model dan interpretasinya. <strong>Sumber:</strong> Volterra (1926), Nature 118: 558–560; Lotka (1925), Elements of Physical Biology.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan paling sering adalah menukar tanda suku interaksi (menjadikan δ bertanda negatif atau β bertanda positif) atau mencampur satuan β dengan α.</p>

</details>

<details>
<summary><h3>B. Arti koefisien laju serang β dan efisiensi konversi δ</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menafsirkan hubungan kuantitatif antara mangsa yang tertangkap dan biomassa pemangsa baru yang terbentuk.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Koefisien serang/tangkap β (satuan: 1/(pemangsa·waktu))</li>
  <li>Rasio efisiensi konversi e = δ/β</li>
  <li>Mengapa pada sistem nyata e biasanya jauh lebih kecil dari 1</li>
  <li>Pengaruh luas wilayah terhadap nilai efektif β</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Banyaknya mangsa yang dimakan per satuan waktu adalah βNP. Banyaknya pemangsa baru yang lahir akibat konsumsi itu adalah δNP = e(βNP), sehingga e = δ/β mengukur berapa pemangsa yang dihasilkan per satu mangsa yang dimakan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung e = δ/β untuk menguji kewajaran biologis: bila 100 kelinci diperlukan untuk membesarkan 1 rubah dewasa baru, maka e ≈ 0,01 rubah/kelinci.</p>

<h4>Contoh & latihan</h4>
<p>Diketahui sistem dN/dt = 0,8N − 0,02NP dan dP/dt = 0,004NP − 0,4P. Maka efisiensi konversi e = 0,004/0,02 = 0,2 pemangsa/mangsa (rata-rata 5 mangsa untuk menghasilkan 1 pemangsa baru). Latihan: hitung laju konsumsi total saat N = 150 dan P = 30.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 4B (Arti koefisien laju serang β dan efisiensi konversi δ) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Interaksi Mangsa dan Pemangsa Lotka–Volterra. Parameter efisiensi konversi e ini tetap dipakai ketika daya dukung mangsa ditambahkan pada Bab 6. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Parameter efisiensi konversi e ini tetap dipakai ketika daya dukung mangsa ditambahkan pada Bab 6. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 79–82; Kot (2001), Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menetapkan δ &gt; β dalam soal ikan kecil vs hiu tanpa sadar itu berarti 1 ikan kecil melahirkan lebih dari 1 hiu baru.</p>

</details>

<details>
<summary><h3>C. Garis nol (nullcline) mangsa dan pemangsa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan kondisi saat masing-masing populasi berhenti bertambah atau berkurang sementara.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Garis nol mangsa (dN/dt = 0): N = 0 atau P = α/β</li>
  <li>Garis nol pemangsa (dP/dt = 0): P = 0 atau N = γ/δ</li>
  <li>Empat kuadran arah perubahan populasi di sekitar perpotongan</li>
  <li>Mengapa perubahan mangsa selalu mendahului perubahan pemangsa</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Nullcline adalah himpunan pasangan (N, P) yang membuat salah satu laju perubahan nol. Pada Lotka–Volterra klasik, kedua garis nol nontrivial berupa garis mendatar P* = α/β dan garis tegak N* = γ/δ.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi tanda dN/dt dan dP/dt di tiap kuadran: (1) N &lt; N*, P &lt; P* → mangsa naik, pemangsa turun; (2) N &gt; N*, P &lt; P* → keduanya naik; (3) N &gt; N*, P &gt; P* → mangsa turun, pemangsa naik; (4) N &lt; N*, P &gt; P* → keduanya turun.</p>

<h4>Contoh & latihan</h4>
<p>Untuk dN/dt = 0,8N − 0,02NP dan dP/dt = 0,004NP − 0,4P, garis nol nontrivial adalah P* = 0,8/0,02 = 40 dan N* = 0,4/0,004 = 100. Pada titik (N,P) = (120, 30), mangsa bertambah (+12) dan pemangsa bertambah (+2,4). Latihan: tentukan tanda dN/dt dan dP/dt di (80, 50).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 4C (Garis nol (nullcline) mangsa dan pemangsa) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Interaksi Mangsa dan Pemangsa Lotka–Volterra. Konstruksi medan arah dan isoklin planar yang lengkap dikembangkan secara khusus pada Buku 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Konstruksi medan arah dan isoklin planar yang lengkap dikembangkan secara khusus pada Buku 11. <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Brauer & Castillo-Chavez (2012), Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira titik perpotongan pada salah satu nullcline saja sudah menjadi keseimbangan total; kedua laju wajib nol serentak.</p>

</details>

<details>
<summary><h3>D. Menghitung laju sesaat dari keadaan awal tertentu</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Melatih substitusi langsung pasangan (N, P) ke sistem persamaan untuk membaca arah perubahan jangka pendek.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Evaluasi dN/dt dan dP/dt pada titik (N₀, P₀)</li>
  <li>Langkah aproksimasi Euler sederhana untuk satu selang pendek Δt</li>
  <li>Kapan aproksimasi langkah pendek mulai menyimpang</li>
  <li>Verifikasi konsistensi tanda terhadap kuadran nullcline</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dengan selang Δt cukup kecil, N(t+Δt) ≈ N(t) + Δt·(dN/dt) dan P(t+Δt) ≈ P(t) + Δt·(dP/dt).</p>

<h4>Rumus & prosedur</h4>
<p>Tuliskan (N₀, P₀), hitung suku pertumbuhan dan interaksi secara terpisah, jumlahkan untuk memperoleh dN/dt dan dP/dt, lalu kalikan dengan Δt.</p>

<h4>Contoh & latihan</h4>
<p>Dengan α = 0,8, β = 0,02, δ = 0,004, γ = 0,4, dari (N₀, P₀) = (120, 50): dN/dt = 96 − 120 = −24 dan dP/dt = 24 − 20 = +4. Untuk Δt = 0,1 tahun, estimasi N(0,1) ≈ 117,6 dan P(0,1) ≈ 50,4. Latihan: lanjutkan satu langkah lagi ke t = 0,2.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 4D (Menghitung laju sesaat dari keadaan awal tertentu) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Interaksi Mangsa dan Pemangsa Lotka–Volterra. Pembuatan tabel iterasi diskret yang lebih terstruktur dipelajari pada Bab 13 dan secara formal di Buku 12. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pembuatan tabel iterasi diskret yang lebih terstruktur dipelajari pada Bab 13 dan secara formal di Buku 12. <strong>Sumber:</strong> Kot (2001), Bab 7; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai Δt terlalu besar (misalnya Δt = 2 tahun) sehingga nilai populasi bisa melompat menjadi negatif secara tidak fisis.</p>

</details>

<details>
<summary><h3>E. Membaca siklus fase mangsa mendahului pemangsa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menafsirkan urutan naik-turun kedua spesies sebagai siklus berulang tanpa membutuhkan faktor musim dari luar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Urutan empat fase siklus: mangsa melimpah → pemangsa meledak → mangsa anjlok → pemangsa kelaparan</li>
  <li>Pergeseran fase (phase lag) sekitar seperempat periode</li>
  <li>Ciri kurva deret waktu yang berosilasi tanpa henti</li>
  <li>Membedakan siklus internal interaksi dari siklus cuaca tahunan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dalam satu periode T, puncak populasi pemangsa P terjadi sesudah puncak populasi mangsa N (keterlambatan sekitar T/4 di sekitar keseimbangan).</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan tanggal atau indeks waktu puncak N dan puncak P pada tabel data. Jika puncak P selalu mengikuti puncak N secara konsisten, interaksi mangsa–pemangsa patut dicurigai sebagai penggerak utama.</p>

<h4>Contoh & latihan</h4>
<p>Pada data historis klasik kelinci salju (snowshoe hare) dan lynx Kanada, puncak populasi lynx kerap muncul 1–2 tahun sesudah puncak kelinci. Latihan: buat sketsa urutan empat fase untuk pasangan hama kutu daun dan kepik.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 4E (Membaca siklus fase mangsa mendahului pemangsa) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Interaksi Mangsa dan Pemangsa Lotka–Volterra. Hubungan antara osilasi klasik ini dan data empiris dijelaskan ulang pada Bab 13. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Hubungan antara osilasi klasik ini dan data empiris dijelaskan ulang pada Bab 13. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 83–86; Volterra (1926).</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan penafsiran ialah menyimpulkan bahwa setiap puncak pemangsa langsung menekan mangsa seketika; penurunan mangsa telah dimulai sebelum pemangsa mencapai puncaknya.</p>

</details>

<details>
<summary><h3>F. Skala dimensi dan penyederhanaan parameter</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengurangi banyaknya parameter dengan normalisasi terhadap nilai keseimbangan agar pola umum mudah dibandingkan antarekosistem.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Normalisasi u = N/N* dan v = P/P*</li>
  <li>Menghilangkan β dan δ dari bentuk luar persamaan</li>
  <li>Bentuk tak berdimensi du/dt = αu(1 − v) dan dv/dt = γv(u − 1)</li>
  <li>Manfaat membandingkan dua ekosistem berbeda lewat rasio γ/α</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dengan u = N/(γ/δ) dan v = P/(α/β), titik keseimbangan selalu jatuh di (u*, v*) = (1, 1) sehingga kedua kurva menjadi langsung sebanding.</p>

<h4>Rumus & prosedur</h4>
<p>Bagi setiap persamaan dengan nilai keseimbangannya: u = N/N* menyatakan kelipatan mangsa relatif terhadap keseimbangan, dan v = P/P* menyatakan kelipatan pemangsa.</p>

<h4>Contoh & latihan</h4>
<p>Pada sistem α = 0,8, γ = 0,4, N* = 100, P* = 40: kondisi (N, P) = (150, 20) menjadi (u, v) = (1,5, 0,5). Maka du/dt = 0,8(1,5)(0,5) = +0,6 dan dv/dt = 0,4(0,5)(0,5) = +0,1. Latihan: nyatakan titik (50, 60) dalam koordinat (u, v).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 4F (Skala dimensi dan penyederhanaan parameter) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Interaksi Mangsa dan Pemangsa Lotka–Volterra. Bentuk ternormalisasi mempermudah analisis konstanta gerak pertama pada Bab 5. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Bentuk ternormalisasi mempermudah analisis konstanta gerak pertama pada Bab 5. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 80–82; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah lupa bahwa satuan waktu tetap menentukan nilai numerik α dan γ dalam bentuk semi-tak berdimensi ini.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Titik Keseimbangan dan Osilasi Mangsa–Pemangsa</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperdalam sifat keseimbangan dan hukum kekekalan pada model Lotka–Volterra klasik, termasuk fenomena terkenal Prinsip Volterra yang menjelaskan mengapa pengurangan kedua spesies secara seragam justru dapat menguntungkan mangsa.</p>

<details>
<summary><h3>A. Menentukan dua titik keseimbangan sistem</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyelesaikan syarat dN/dt = 0 dan dP/dt = 0 secara serentak untuk mendapatkan semua keadaan diam model.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Keseimbangan trivial (0, 0): kedua spesies punah</li>
  <li>Keseimbangan koeksistensi (γ/δ, α/β): kedua spesies bertahan</li>
  <li>Mengapa nilai N* justru ditentukan oleh parameter pemangsa (γ, δ)</li>
  <li>Mengapa nilai P* justru ditentukan oleh parameter mangsa (α, β)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Syarat keseimbangan serentak ialah N(α − βP) = 0 dan P(δN − γ) = 0, menghasilkan tepat dua titik: E₀ = (0, 0) dan E* = (γ/δ, α/β).</p>

<h4>Rumus & prosedur</h4>
<p>Jangan mencampur kasus N = 0 dengan δN − γ = 0 karena γ &gt; 0 tidak mungkin dipenuhi oleh N = 0. Pasangkan faktor yang sah saja.</p>

<h4>Contoh & latihan</h4>
<p>Sistem dN/dt = 1,0N − 0,025NP dan dP/dt = 0,005NP − 0,5P memiliki E₀ = (0, 0) dan E* = (0,5/0,005, 1,0/0,025) = (100, 40). Latihan: periksa bagaimana E* berubah bila laju tumbuh mangsa α naik menjadi 1,5.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 5A (Menentukan dua titik keseimbangan sistem) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Titik Keseimbangan dan Osilasi Mangsa–Pemangsa. Sifat 'paradoxical' perubahan α dan γ menjadi dasar Prinsip Volterra pada subbab 5E. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Sifat 'paradoxical' perubahan α dan γ menjadi dasar Prinsip Volterra pada subbab 5E. <strong>Sumber:</strong> Volterra (1926); Brauer & Castillo-Chavez (2012), Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan intuitif ialah menduga kenaikan laju tumbuh mangsa α akan menaikkan N*; pada kenyataannya seluruh tambahan α justru menaikkan P* sedangkan N* tetap 100.</p>

</details>

<details>
<summary><h3>B. Besaran kekal (konstanta gerak pertama) H(N, P)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali mengapa orbit Lotka–Volterra selalu berupa kurva tertutup yang ditentukan penuh oleh kondisi awal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk besaran kekal H(N, P) = δN − γ ln N + βP − α ln P</li>
  <li>Makna setiap lintasan berada pada satu kontur nilai H(N₀, P₀)</li>
  <li>Mengapa tidak ada amplitudo tunggal yang menarik semua orbit</li>
  <li>Kelemahan struktural model klasik terhadap gangguan kecil</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Sepanjang lintasan model Lotka–Volterra, nilai H(N, P) = δN − γ ln N + βP − α ln P tetap konstan (dH/dt = 0). Nilai H mencapai minimum global tepat di E*.</p>

<h4>Rumus & prosedur</h4>
<p>Untuk menguji apakah dua titik (N₁, P₁) dan (N₂, P₂) berada pada siklus yang sama, hitung H(N₁, P₁) dan bandingkan dengan H(N₂, P₂).</p>

<h4>Contoh & latihan</h4>
<p>Untuk α = 0,8, β = 0,02, δ = 0,004, γ = 0,4 (E* = (100, 40)): nilai H minimum di E* adalah 0,4 − 0,4 ln(100) + 0,8 − 0,8 ln(40) ≈ 1,2 − 1,842 − 2,951 = −3,593. Latihan: hitung H di (120, 40) dan pastikan nilainya lebih besar dari −3,593.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 5B (Besaran kekal (konstanta gerak pertama) H(N, P)) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Titik Keseimbangan dan Osilasi Mangsa–Pemangsa. Derivasi dH/dt = 0 lewat aturan rantai dirujuk ke Calculus dan Persamaan Diferensial. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Derivasi dH/dt = 0 lewat aturan rantai dirujuk ke Calculus dan Persamaan Diferensial. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 82–84; Kot (2001), Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira lintasan akan kembali ke E* setelah diganggu; dalam model tanpa redaman, gangguan malah memindahkan sistem ke orbit tertutup baru dengan amplitudo berbeda.</p>

</details>

<details>
<summary><h3>C. Periode osilasi kecil di sekitar keseimbangan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menaksir lama satu siklus lengkap mangsa–pemangsa ketika amplitudo osilasi masih dekat dengan titik keseimbangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rumus aproksimasi periode T ≈ 2π / √(α·γ)</li>
  <li>Faktor yang mempercepat siklus (α atau γ besar)</li>
  <li>Mengapa periode osilasi kecil tidak bergantung pada β dan δ</li>
  <li>Batas keakuratan rumus ketika amplitudo siklus sangat lebar</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Untuk fluktuasi kecil di dekat E*, periode siklus mendekati T = 2π/√(αγ) dengan satuan yang sama seperti kebalikan satuan α dan γ.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung √(αγ), lalu bagi 2π ≈ 6,2832 dengan akar tersebut. Perhatikan satuan harus cocok sebelum dikalikan.</p>

<h4>Contoh & latihan</h4>
<p>Dengan α = 0,8 tahun⁻¹ dan γ = 0,4 tahun⁻¹, √(αγ) = √0,32 ≈ 0,5657 tahun⁻¹, sehingga T ≈ 6,2832/0,5657 ≈ 11,1 tahun. Latihan: hitung T bila α = 1,2 dan γ = 0,3 tahun⁻¹.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 5C (Periode osilasi kecil di sekitar keseimbangan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Titik Keseimbangan dan Osilasi Mangsa–Pemangsa. Penurunan nilai eigen ±i√(αγ) berada pada cabang Persamaan Diferensial. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Penurunan nilai eigen ±i√(αγ) berada pada cabang Persamaan Diferensial. <strong>Sumber:</strong> Kot (2001), Bab 7; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan T = 2π/√(α+γ) (menjumlahkan alih-alih mengalikan) atau mengira menaikkan β akan mengubah periode osilasi kecil.</p>

</details>

<details>
<summary><h3>D. Rata-rata waktu selama satu siklus penuh</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menunjukkan bahwa walaupun populasi berosilasi naik turun, rata-rata jangka panjangnya tepat sama dengan titik keseimbangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Definisi rata-rata waktu (1/T) ∫₀ᵀ N(t) dt dan (1/T) ∫₀ᵀ P(t) dt</li>
  <li>Bukti intuitif dari pembagian d(ln P)/dt = δN − γ sepanjang satu periode</li>
  <li>Hasil utama: rata-rata N = γ/δ dan rata-rata P = α/β</li>
  <li>Perbandingan rata-rata waktu dengan rata-rata aritmetika titik puncak dan lembah</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Karena ln P(T) = ln P(0) setelah satu siklus penuh, rata-rata δN(t) − γ bernilai nol, sehingga N̄ = γ/δ. Dengan cara serupa, P̄ = α/β.</p>

<h4>Rumus & prosedur</h4>
<p>Gunakan rata-rata titik keseimbangan untuk menilai stok jangka panjang dari data siklus yang berfluktuasi lebar.</p>

<h4>Contoh & latihan</h4>
<p>Bila mangsa berayun antara 40 dan 220 dengan E* = (100, 40), rata-rata waktu N sepanjang satu siklus penuh tetap tepat 100 (bukan (40+220)/2 = 130, sebab kurva menghabiskan waktu lebih lama di dekat lembah). Latihan: jelaskan secara verbal mengapa kurva bertahan lebih lama di kepadatan rendah.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 5D (Rata-rata waktu selama satu siklus penuh) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Titik Keseimbangan dan Osilasi Mangsa–Pemangsa. Hasil rata-rata waktu ini dipakai langsung untuk membuktikan Prinsip Volterra pada subbab 5E. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Hasil rata-rata waktu ini dipakai langsung untuk membuktikan Prinsip Volterra pada subbab 5E. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 4; Volterra (1926).</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah merata-ratakan nilai maksimum dan minimum begitu saja tanpa memperhitungkan asimetri kecepatan gerak pada orbit.</p>

</details>

<details>
<summary><h3>E. Prinsip Volterra dan dampak pemanenan seragam</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan model untuk menjelaskan mengapa penangkapan ikan atau penyemprotan pestisida berspektrum luas justru dapat meningkatkan populasi mangsa.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memasukkan laju pemanenan proporsional h pada kedua spesies</li>
  <li>Parameter efektif baru: α' = α − h dan γ' = γ + h</li>
  <li>Kenaikan N̄_baru = (γ + h)/δ dan penurunan P̄_baru = (α − h)/β</li>
  <li>Relevansi pada sejarah Perang Dunia I di Laut Adriatik dan resistensi hama</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika kedua spesies terkena laju kematian tambahan h (0 &lt; h &lt; α), sistem menjadi dN/dt = (α−h)N − βNP dan dP/dt = δNP − (γ+h)P. Keseimbangan rata-rata bergeser ke N̄' = (γ+h)/δ &gt; N̄ dan P̄' = (α−h)/β &lt; P̄.</p>

<h4>Rumus & prosedur</h4>
<p>Substitusikan h ke parameter α dan γ. Bandingkan nisbah N̄'/N̄ = 1 + h/γ dan P̄'/P̄ = 1 − h/α untuk mengukur besarnya efek samping kebijakan.</p>

<h4>Contoh & latihan</h4>
<p>Pada sistem α = 0,8, γ = 0,4, N̄ = 100, P̄ = 40: jika diterapkan pemanenan/pestisida h = 0,1 pada keduanya, maka N̄' = (0,5/0,4)×100 = 125 (+25% mangsa!) sedangkan P̄' = (0,7/0,8)×40 = 35 (−12,5% pemangsa). Latihan: hitung ambang h yang membuat pemangsa punah total.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 5E (Prinsip Volterra dan dampak pemanenan seragam) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Titik Keseimbangan dan Osilasi Mangsa–Pemangsa. Pembahasan lebih lanjut mengenai pengelolaan pemanenan satu spesies dilanjutkan pada Bab 10 dan Bab 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pembahasan lebih lanjut mengenai pengelolaan pemanenan satu spesies dilanjutkan pada Bab 10 dan Bab 11. <strong>Sumber:</strong> Volterra (1926), Nature 118: 558–560; Kot (2001), Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan kebijakan klasik ialah menganggap penurunan laju tangkap selama perang atau moratorium selalu merugikan pemangsa; menurut Prinsip Volterra, justru pemangsa yang pulih paling pesat.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional</h2></summary>

<p><strong>Catatan:</strong> Model Lotka–Volterra klasik mengasumsikan mangsa tumbuh tak terbatas dan pemangsa tidak pernah kenyang. Bab ini memperbaiki realisme biologis dengan menambahkan daya dukung mangsa K serta respons fungsional Holling tipe II.</p>

<details>
<summary><h3>A. Menambahkan daya dukung K pada mangsa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggabungkan persaingan sesama mangsa ke dalam model pemangsaan dan melihat bagaimana garis nol mangsa berubah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan dN/dt = rN(1 − N/K) − βNP dan dP/dt = δNP − γP</li>
  <li>Bentuk baru nullcline mangsa: garis miring P = (r/β)(1 − N/K)</li>
  <li>Pergeseran titik keseimbangan interior terhadap K</li>
  <li>Syarat koeksistensi pemangsa: K &gt; γ/δ</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Penambahan faktor logistik menggantikan αN dengan rN(1 − N/K). Nullcline mangsa nontrivial kini turun linear dari (0, r/β) ke (K, 0).</p>

<h4>Rumus & prosedur</h4>
<p>Periksa posisi N* = γ/δ terhadap K. Jika K ≤ γ/δ, pemangsa tidak mendapat cukup makanan bahkan saat mangsa penuh sehingga pemangsa punah dan keseimbangan jatuh di (K, 0).</p>

<h4>Contoh & latihan</h4>
<p>Dengan r = 0,8, K = 400, β = 0,02, δ = 0,004, γ = 0,4: N* = 0,4/0,004 = 100 (&lt; K = 400) dan P* = (0,8/0,02)(1 − 100/400) = 40×0,75 = 30. Latihan: hitung K minimum agar pemangsa dapat bertahan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 6A (Menambahkan daya dukung K pada mangsa) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional. Merupakan jembatan alami menuju model Rosenzweig–MacArthur yang ditambahkan kejenuhan makan pada subbab 6C. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Merupakan jembatan alami menuju model Rosenzweig–MacArthur yang ditambahkan kejenuhan makan pada subbab 6C. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 87–89; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira menaikkan K hanya menambah mangsa; karena N* tetap γ/δ, seluruh kenaikan K terserap menjadi kenaikan P*.</p>

</details>

<details>
<summary><h3>B. Respons fungsional Holling tipe I vs tipe II</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan laju konsumsi linear tak terbatas dari laju konsumsi yang melandai akibat waktu penanganan mangsa.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Holling tipe I: f(N) = aN (tanpa kejenuhan)</li>
  <li>Holling tipe II: f(N) = aN / (1 + a h N) dengan waktu penanganan h</li>
  <li>Bentuk alternatif memakai konstanta setengah jenuh c: f(N) = mN / (c + N)</li>
  <li>Arti fisis batas asimtot maksimum 1/h saat N sangat besar</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Fungsi respons fungsional f(N) menyatakan banyaknya mangsa yang dimakan oleh satu pemangsa per satuan waktu. Pada tipe II, laju maksimum per pemangsa ialah m = 1/h dan kepadatan setengah jenuh ialah c = 1/(ah).</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi f(N) saat N kecil (mendekati aN, perilaku linear) dan saat N besar (mendekati 1/h, perilaku jenuh). Pastikan satuan N cocok dengan satuan c.</p>

<h4>Contoh & latihan</h4>
<p>Seekor pemangsa memiliki laju serang a = 0,05/hari dan waktu penanganan h = 0,2 hari/mangsa. Maka laju makan maksimum = 1/0,2 = 5 mangsa/hari dan c = 1/(0,05×0,2) = 100 mangsa. Pada N = 100, f(100) = 2,5 mangsa/hari. Latihan: hitung f(300) dan f(1.000).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 6B (Respons fungsional Holling tipe I vs tipe II) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional. Bentuk fungsi jenuh yang sama dipakai kembali pada model mutualisme jenuh di Bab 9. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Bentuk fungsi jenuh yang sama dipakai kembali pada model mutualisme jenuh di Bab 9. <strong>Sumber:</strong> Kot (2001), Bab 8; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melupakan bahwa pemangsa membutuhkan waktu mencerna dan menangkap sehingga kurva tipe I selalu terlalu optimistis saat mangsa melimpah.</p>

</details>

<details>
<summary><h3>C. Model Rosenzweig–MacArthur dan garis nol lengkung</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menulis sistem mangsa–pemangsa realistis dengan logistik pada mangsa sekaligus kejenuhan Holling tipe II.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan dN/dt = rN(1 − N/K) − (mNP)/(c + N)</li>
  <li>Persamaan dP/dt = (emNP)/(c + N) − γP</li>
  <li>Bentuk parabola nullcline mangsa P(N) = (r/m)(1 − N/K)(c + N)</li>
  <li>Posisi puncak parabola pada N_puncak = (K − c)/2</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Parameter e &gt; 0 adalah efisiensi konversi dan γ &gt; 0 kematian alami pemangsa. Nullcline pemangsa nontrivial tetap garis vertikal pada N* = γc / (em − γ) dengan syarat em &gt; γ.</p>

<h4>Rumus & prosedur</h4>
<p>Tentukan tiga besaran kunci: (1) N* = γc/(em − γ), (2) puncak parabola N_puncak = (K − c)/2, dan (3) bandingkan apakah N* jatuh di sebelah kanan atau kiri puncak parabola.</p>

<h4>Contoh & latihan</h4>
<p>Misalkan r = 1, K = 500, m = 2, c = 100, e = 0,5, γ = 0,6. Maka em = 1,0 &gt; 0,6, sehingga N* = (0,6×100)/(1,0−0,6) = 150. Puncak parabola di N_puncak = (500−100)/2 = 200. Karena N* = 150 &lt; 200, ia berada di sisi kiri (menanjak) parabola. Latihan: hitung nilai P* di N* = 150.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 6C (Model Rosenzweig–MacArthur dan garis nol lengkung) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional. Analisis bifurkasi Hopf yang muncul saat N* melintasi N_puncak menjadi pokok lanjutan cabang Persamaan Diferensial. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Analisis bifurkasi Hopf yang muncul saat N* melintasi N_puncak menjadi pokok lanjutan cabang Persamaan Diferensial. <strong>Sumber:</strong> Kot (2001), Bab 8; Murray (2002), Bab 3, hlm. 89–92.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengabaikan syarat em &gt; γ; bila laju asimilasi maksimum em tidak melebihi kematian γ, pemangsa pasti punah berapa pun banyaknya mangsa.</p>

</details>

<details>
<summary><h3>D. Paradoks pengayaan secara konseptual</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan hasil tak terduga bahwa memperkaya nutrisi atau menaikkan K justru dapat menggeser sistem ke osilasi ekstrem.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Ketika K membesar, puncak parabola N_puncak = (K − c)/2 bergeser ke kanan</li>
  <li>Posisi N* = γc/(em − γ) tidak bergantung pada K</li>
  <li>Perbedaan kualitatif antara N* di sisi kanan (teredam) dan sisi kiri (berosilasi)</li>
  <li>Risiko kepunahan pada lembah siklus beramplitudo besar</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Syarat intuitif teredam menuju titik keseimbangan ialah N* &gt; (K − c)/2, atau setara dengan K &lt; c + 2N*.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan nilai K dengan ambang c + 2N*. Jika program pengayaan (misalnya pemupukan kolam) menaikkan K melewati c + 2N*, sistem berisiko memasuki siklus batas yang mengancam stok saat palung siklus.</p>

<h4>Contoh & latihan</h4>
<p>Dengan c = 100 dan N* = 150, ambang K adalah 100 + 300 = 400. Saat K = 300 (&lt; 400), populasi menuju keseimbangan tenang. Ketika K digandakan menjadi 600 (&gt; 400), sistem berosilasi tajam. Latihan: hitung ambang K jika c naik menjadi 160.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 6D (Paradoks pengayaan secara konseptual) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional. Pengantar ini hanya menilai posisi titik keseimbangan sebagai hasil model; pembuktian stabilitas siklus batas diserahkan ke Persamaan Diferensial. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pengantar ini hanya menilai posisi titik keseimbangan sebagai hasil model; pembuktian stabilitas siklus batas diserahkan ke Persamaan Diferensial. <strong>Sumber:</strong> Murray (2002), Bab 3; Kot (2001), Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan kebijakan adalah menganggap 'lebih banyak makanan pasti lebih aman'; dalam model dengan kejenuhan pemangsa, lonjakan K bisa memperbesar risiko runtuh.</p>

</details>

<details>
<summary><h3>E. Membandingkan model klasik dan model terealisasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merangkum perbedaan utama ketiga varian model mangsa–pemangsa agar pembaca tepat memilih model sesuai data.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tabel ringkasan: Lotka–Volterra klasik, logistik-tipe I, dan Rosenzweig–MacArthur</li>
  <li>Jumlah parameter yang harus ditaksir (4, 5, hingga 6 parameter)</li>
  <li>Kepekaan terhadap gangguan dan keberadaan daya dukung</li>
  <li>Prinsip parsimoni: memakai model paling sederhana yang mampu menjelaskan pola data</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Model klasik memiliki 4 parameter (α, β, δ, γ), varian logistik-tipe I memiliki 5 (tambah K), sedangkan Rosenzweig–MacArthur memiliki 6 (r, K, m, c, e, γ).</p>

<h4>Rumus & prosedur</h4>
<p>Pilih model berdasarkan data yang tersedia: jika data hanya sedikit dan hanya menunjukkan tren naik-turun awal, hindari memaksakan model 6 parameter yang rentan overfitting.</p>

<h4>Contoh & latihan</h4>
<p>Dalam kajian laboratorium cawan petri dengan bakteri dan protozoa selama 2 minggu, model logistik-tipe I sering cukup untuk memprediksi keseimbangan awal tanpa memerlukan taksiran waktu penanganan h. Latihan: tentukan model yang paling cocok untuk danau dengan pemupukan berlebih.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 6E (Membandingkan model klasik dan model terealisasi) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional. Prinsip parsimoni ini juga menjadi acuan pada pemilihan model persaingan dan mutualisme di Bab 7–9. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Prinsip parsimoni ini juga menjadi acuan pada pemilihan model persaingan dan mutualisme di Bab 7–9. <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Brauer & Castillo-Chavez (2012), Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pemodel adalah selalu memilih model paling rumit dengan anggapan semakin banyak parameter otomatis semakin akurat.</p>

</details>

<details>
<summary><h3>F. Respons fungsional tipe III dan perlindungan mangsa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenal secara singkat peran kurva sigmoid Holling tipe III ketika mangsa dapat bersembunyi pada kepadatan rendah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk kurva tipe III: f(N) = mN² / (c² + N²)</li>
  <li>Efek perlindungan alami (refuge) saat mangsa jarang</li>
  <li>Perbedaan perilaku dekat N = 0 dibanding tipe II</li>
  <li>Dampak meredam kepunahan mangsa pada kepadatan rendah</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada Holling tipe III, laju makan awal naik kuadratik sehingga pemangsa kurang efisien mencari mangsa yang sangat jarang dan beralih ke mangsa alternatif.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan nilai f(N) pada N = 0,2c: tipe II memberi 0,167m sedangkan tipe III hanya memberi 0,038m (jauh lebih aman bagi mangsa jarang).</p>

<h4>Contoh & latihan</h4>
<p>Dengan m = 5 mangsa/hari dan c = 100 mangsa, pada N = 20 mangsa tipe II menghasilkan 5×20/120 = 0,83 mangsa/hari, sedangkan tipe III hanya 5×400/10.400 ≈ 0,19 mangsa/hari. Latihan: hitung keduanya pada N = 100 dan N = 200.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 6F (Respons fungsional tipe III dan perlindungan mangsa) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Mangsa–Pemangsa dengan Daya Dukung dan Respons Fungsional. Menutup rangkaian variasi mangsa–pemangsa sebelum masuk ke persaingan dua spesies di Bab 7. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menutup rangkaian variasi mangsa–pemangsa sebelum masuk ke persaingan dua spesies di Bab 7. <strong>Sumber:</strong> Kot (2001), Bab 8; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira tipe III tidak pernah jenuh; untuk N sangat besar keduanya tetap mendekati batas atas m.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Model Persaingan Dua Spesies</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas situasi ketika dua spesies berebut sumber daya terbatas yang sama (makanan, cahaya, ruang). Model Lotka–Volterra kompetitif mengubah daya dukung efektif masing-masing spesies melalui koefisien persaingan α₁₂ dan α₂₁.</p>

<details>
<summary><h3>A. Merumuskan persaingan antarspesies dari logistik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memperluas persamaan logistik satu spesies dengan menambahkan beban persaingan dari spesies kedua.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan dN₁/dt = r₁N₁(1 − (N₁ + α₁₂N₂)/K₁)</li>
  <li>Persamaan dN₂/dt = r₂N₂(1 − (N₂ + α₂₁N₁)/K₂)</li>
  <li>Makna koefisien persaingan α₁₂ (dampak spesies 2 terhadap 1)</li>
  <li>Kasus khusus tidak ada persaingan (α₁₂ = α₂₁ = 0)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>N₁, N₂ menyatakan populasi spesies 1 dan 2; r₁, r₂ laju intrinsik; K₁, K₂ daya dukung tunggal; α₁₂ adalah jumlah individu spesies 1 yang setara beban sumber dayanya dengan 1 individu spesies 2.</p>

<h4>Rumus & prosedur</h4>
<p>Periksa indeks dengan teliti: α₁₂ selalu mengalikan N₂ di dalam persamaan untuk N₁; α₂₁ selalu mengalikan N₁ di dalam persamaan untuk N₂.</p>

<h4>Contoh & latihan</h4>
<p>Jika 1 ekor kambing menghabiskan rumput setara 0,5 ekor sapi, maka dalam persamaan sapi (spesies 1) koefisien α₁₂ = 0,5. Jika 1 ekor sapi setara 2 ekor kambing, maka α₂₁ = 2. Latihan: tuliskan sistem lengkap jika K₁ = 100 sapi, K₂ = 250 kambing, r₁ = 0,2, r₂ = 0,5.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 7A (Merumuskan persaingan antarspesies dari logistik) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Persaingan Dua Spesies. Analisis lengkap keempat skenario keseimbangannya dikembangkan pada Bab 8. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Analisis lengkap keempat skenario keseimbangannya dikembangkan pada Bab 8. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 94–96; Kot (2001), Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan paling sering adalah menukar letak α₁₂ dan α₂₁ sehingga spesies besar dan spesies kecil bertukar peran.</p>

</details>

<details>
<summary><h3>B. Makna biologis dan dimensi koefisien α₁₂ dan α₂₁</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan persaingan sesama jenis (intraspesifik) dari persaingan antarjenis (interspesifik) memakai nilai koefisien α.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kasus α₁₂ &lt; 1: persaingan intra lebih kuat dari inter</li>
  <li>Kasus α₁₂ = 1: dua spesies identik dalam kebutuhan sumber daya</li>
  <li>Kasus α₁₂ &gt; 1: spesies 2 lebih agresif menekan spesies 1</li>
  <li>Uji satuan α₁₂: [individu₁]/[individu₂]</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Bila dinyatakan dalam cacah individu, α₁₂ bersatuan individu₁/individu₂. Jika N₁ dan N₂ sama-sama dinyatakan dalam biomassa (kg), α₁₂ menjadi tak berdimensi.</p>

<h4>Rumus & prosedur</h4>
<p>Uji kesetaraan beban: (N₁ + α₁₂N₂) wajib bersatuan sama dengan K₁. Bila K₁ = 500 ekor dan α₁₂ = 2, maka 250 ekor spesies 2 sudah cukup menghabiskan seluruh kapasitas lingkungan spesies 1.</p>

<h4>Contoh & latihan</h4>
<p>Dua spesies serangga memiliki K₁ = 600, K₂ = 400, α₁₂ = 0,8, α₂₁ = 0,5. Satu ekor spesies 2 setara 0,8 ekor spesies 1. Saat N₁ = 200 dan N₂ = 250, beban efektif pada spesies 1 adalah 200 + 0,8(250) = 400 (&lt; 600, sehingga spesies 1 masih tumbuh). Latihan: hitung beban efektif pada spesies 2.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 7B (Makna biologis dan dimensi koefisien α₁₂ dan α₂₁) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Persaingan Dua Spesies. Menentukan arah relatif kemiringan garis nol pada subbab 7C. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menentukan arah relatif kemiringan garis nol pada subbab 7C. <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Brauer & Castillo-Chavez (2012), Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira α₁₂ = α₂₁ selalu berlaku; di alam persaingan hampir selalu asimetris.</p>

</details>

<details>
<summary><h3>C. Menggambar garis nol lurus dua pesaing</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mencari titik potong sumbu dari kedua nullcline persaingan untuk memetakan daerah tumbuh dan menyusut.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Nullcline spesies 1: N₁ + α₁₂N₂ = K₁ → potong (K₁, 0) dan (0, K₁/α₁₂)</li>
  <li>Nullcline spesies 2: N₂ + α₂₁N₁ = K₂ → potong (K₂/α₂₁, 0) dan (0, K₂)</li>
  <li>Daerah di bawah garis berarti populasi bertambah; di atas garis berkurang</li>
  <li>Memeriksa apakah kedua garis berpotongan di kuadran pertama</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Kedua garis nol nontrivial adalah ruas garis lurus di kuadran pertama: L₁ menghubungkan (K₁, 0) dengan (0, K₁/α₁₂), sedangkan L₂ menghubungkan (K₂/α₂₁, 0) dengan (0, K₂).</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan dua pasang titik potong sumbu: (1) bandingkan K₁ dengan K₂/α₂₁ di sumbu mendatar N₁, dan (2) bandingkan K₂ dengan K₁/α₁₂ di sumbu tegak N₂.</p>

<h4>Contoh & latihan</h4>
<p>Untuk K₁ = 600, K₂ = 400, α₁₂ = 0,8, α₂₁ = 0,5: L₁ memotong (600, 0) dan (0, 750); L₂ memotong (800, 0) dan (0, 400). Karena 600 &lt; 800 dan 400 &lt; 750, kedua garis berpotongan di kuadran pertama. Latihan: cari koordinat perpotongan L₁ dan L₂.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 7C (Menggambar garis nol lurus dua pesaing) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Persaingan Dua Spesies. Visualisasi medan arah lengkapnya berada di Buku 11; di sini titik potong digunakan untuk klasifikasi hasil persaingan. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Visualisasi medan arah lengkapnya berada di Buku 11; di sini titik potong digunakan untuk klasifikasi hasil persaingan. <strong>Sumber:</strong> Kot (2001), Bab 12; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah tertukar antara titik potong K₁/α₁₂ di sumbu tegak dan K₂/α₂₁ di sumbu mendatar.</p>

</details>

<details>
<summary><h3>D. Empat skenario konfigurasi garis nol</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengklasifikasikan semua kemungkinan posisi relatif L₁ dan L₂ sebelum menghitung angka keseimbangan interior.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Skenario 1: L₁ sepenuhnya di atas L₂ → spesies 1 selalu menang</li>
  <li>Skenario 2: L₂ sepenuhnya di atas L₁ → spesies 2 selalu menang</li>
  <li>Skenario 3: L₁ lebih tinggi di sumbu tegak, L₂ lebih jauh di sumbu mendatar → koeksistensi</li>
  <li>Skenario 4: L₂ lebih tinggi di sumbu tegak, L₁ lebih jauh di sumbu mendatar → bistabilitas</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Keempat skenario ditentukan penuh oleh tanda dua pertidaksamaan: apakah K₁ &lt; K₂/α₂₁ dan apakah K₂ &lt; K₁/α₁₂.</p>

<h4>Rumus & prosedur</h4>
<p>Buat tabel 2×2 tanda dua pertidaksamaan di atas. Hasilnya langsung memetakan apakah kedua spesies hidup berdampingan atau salah satu menyingkirkan yang lain.</p>

<h4>Contoh & latihan</h4>
<p>Dari contoh subbab 7C: K₁ = 600 &lt; 800 = K₂/α₂₁ (Benar) dan K₂ = 400 &lt; 750 = K₁/α₁₂ (Benar). Keduanya terpenuhi sehingga masuk Skenario 3 (koeksistensi). Latihan: klasifikasikan kasus K₁ = 600, K₂ = 500, α₁₂ = 1,5, α₂₁ = 1,2.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 7D (Empat skenario konfigurasi garis nol) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Persaingan Dua Spesies. Detail numerik dan penafsiran ekologi tiap skenario dibahas lengkap pada Bab 8. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Detail numerik dan penafsiran ekologi tiap skenario dibahas lengkap pada Bab 8. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 96–98; Kot (2001), Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah hanya memeriksa apakah kedua garis berpotongan tanpa membedakan Skenario 3 (koeksistensi stabil) dari Skenario 4 (bistabilitas tak stabil).</p>

</details>

<details>
<summary><h3>E. Prinsip pengecualian kompetitif Gause</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan implikasi klasik bahwa dua spesies yang menempati relung ekologi identik hampir tidak mungkin bertahan bersama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kasus α₁₂ · α₂₁ = 1 ketika kedua nullcline sejajar</li>
  <li>Pemenang ditentukan oleh perbandingan K₁ terhadap K₂/α₂₁</li>
  <li>Pengamatan eksperimen Paramecium (Gause)</li>
  <li>Strategi diferensiasi relung untuk menurunkan α₁₂ dan α₂₁</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika spesies memiliki kebutuhan identik (α₁₂ = α₂₁ = 1), koeksistensi membutuhkan K₁ = K₂ secara persis; jika K₁ &gt; K₂ maka spesies 1 menyingkirkan spesies 2.</p>

<h4>Rumus & prosedur</h4>
<p>Untuk mencegah kepunahan lokal dalam budidaya tumpang sari, turunkan koefisien persaingan α dengan memisahkan zona akar, waktu tanam, atau jenis nutrisi.</p>

<h4>Contoh & latihan</h4>
<p>Dua kultivar tanaman berkebutuhan hara sama (α₁₂ = α₂₁ = 1) dengan K₁ = 120 dan K₂ = 100 akan berakhir dengan kultivar 1 menguasai penuh lahan seiring waktu. Latihan: berapa nilai α₁₂ dan α₂₁ simetris maksimum agar keduanya dapat koeksis?</p>

<h4>Batas Cakupan</h4>
<p>Subbab 7E (Prinsip pengecualian kompetitif Gause) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Persaingan Dua Spesies. Relevan langsung dengan soal cerita tumpang sari dan gulma di Bab 17. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Relevan langsung dengan soal cerita tumpang sari dan gulma di Bab 17. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 4; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan penafsiran ialah menganggap dua spesies selalu saling membunuh; model menunjukkan spesies kalah tersingkir pelan-pelan akibat laju pertumbuhan bersih yang negatif.</p>

</details>

<details>
<summary><h3>F. Evaluasi laju perubahan sesaat persaingan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mempraktikkan substitusi angka ke persamaan dua pesaing untuk memeriksa apakah koeksistensi berlangsung naik atau turun dari kondisi awal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Hitung faktor tekanan (1 − (N₁ + α₁₂N₂)/K₁) untuk kedua spesies</li>
  <li>Membaca kasus satu spesies naik sementara yang lain turun</li>
  <li>Sensitivitas terhadap perbedaan laju intrinsik r₁ vs r₂</li>
  <li>Verifikasi bahwa arah vektor menuju keseimbangan yang diprediksi</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Meskipun titik keseimbangan akhir tidak bergantung pada r₁ dan r₂, kecepatan mendekati keseimbangan dan spesies mana yang unggul lebih dulu sangat dipengaruhi oleh r₁ dan r₂.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi dN₁/dt dan dN₂/dt secara paralel lalu bandingkan tanda keduanya terhadap kuadran garis nol.</p>

<h4>Contoh & latihan</h4>
<p>Dengan r₁ = 0,4, r₂ = 0,6, K₁ = 600, K₂ = 400, α₁₂ = 0,8, α₂₁ = 0,5 dari (N₁, N₂) = (100, 100): dN₁/dt = 40(1 − 180/600) = +28 dan dN₂/dt = 60(1 − 150/400) = +37,5. Latihan: hitung keduanya saat (N₁, N₂) = (350, 300).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 7F (Evaluasi laju perubahan sesaat persaingan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Persaingan Dua Spesies. Persiapan hitungan langsung bagi penyelesaian titik keseimbangan interior di Bab 8. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Persiapan hitungan langsung bagi penyelesaian titik keseimbangan interior di Bab 8. <strong>Sumber:</strong> Kot (2001), Bab 12; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira nilai r₁ yang lebih besar selalu memenangkan persaingan jangka panjang; bila K₁ terlalu kecil dibanding K₂/α₂₁, spesies cepat tumbuh tetap kalah.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Keseimbangan pada Model Persaingan Dua Spesies</h2></summary>

<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada rumus aljabar titik keseimbangan persaingan, syarat numerik koeksistensi vs dominansi, dan fenomena ketergantungan kondisi awal ketika persaingan antarspesies melampaui persaingan intraspesifik.</p>

<details>
<summary><h3>A. Menghitung koordinat keseimbangan interior</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyelesaikan sistem linear 2×2 untuk memperoleh populasi koeksistensi (N₁*, N₂*).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sistem linear N₁* + α₁₂N₂* = K₁ dan α₂₁N₁* + N₂* = K₂</li>
  <li>Determinan D = 1 − α₁₂α₂₁</li>
  <li>Rumus N₁* = (K₁ − α₁₂K₂)/(1 − α₁₂α₂₁) dan N₂* = (K₂ − α₂₁K₁)/(1 − α₁₂α₂₁)</li>
  <li>Uji positif N₁* &gt; 0 dan N₂* &gt; 0</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Sistem linear hanya memiliki solusi positif interior bila pembilang dan penyebut memiliki tanda yang sama (keduanya positif atau keduanya negatif).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung dulu D = 1 − α₁₂α₂₁. Pastikan D ≠ 0, lalu hitung kedua pembilang dan periksa apakah keduanya positif atau keduanya negatif.</p>

<h4>Contoh & latihan</h4>
<p>Untuk K₁ = 600, K₂ = 400, α₁₂ = 0,8, α₂₁ = 0,5: D = 1 − 0,4 = 0,6. Maka N₁* = (600 − 320)/0,6 = 280/0,6 ≈ 466,7 dan N₂* = (400 − 300)/0,6 = 100/0,6 ≈ 166,7. Cek: 466,7 + 0,8(166,7) = 600. Latihan: selesaikan untuk K₁ = 600, K₂ = 500, α₁₂ = 1,5, α₂₁ = 1,2.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 8A (Menghitung koordinat keseimbangan interior) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Keseimbangan pada Model Persaingan Dua Spesies. Tanda D langsung menentukan koeksistensi (D &gt; 0) atau bistabilitas (D &lt; 0) pada subbab 8B–8C. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Tanda D langsung menentukan koeksistensi (D &gt; 0) atau bistabilitas (D &lt; 0) pada subbab 8B–8C. <strong>Sumber:</strong> Kot (2001), Bab 12; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan aritmetika tersering adalah lupa mengalikan silang α₁₂ dengan K₂ atau salah tanda pada determinan ketika α₁₂α₂₁ &gt; 1.</p>

</details>

<details>
<summary><h3>B. Syarat koeksistensi: persaingan internal lebih dominan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menafsirkan makna ekologis di balik kondisi α₁₂ &lt; K₁/K₂ dan α₂₁ &lt; K₂/K₁.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Keduanya menghambat diri sendiri lebih keras daripada menghambat pesaing</li>
  <li>Implikasi hasil kali α₁₂α₂₁ &lt; 1</li>
  <li>Jumlah total populasi N₁* + N₂* dibanding masing-masing K</li>
  <li>Keunggulan tahan banting terhadap gangguan kecil di sekitar E*</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Koeksistensi terjadi bila K₁ − α₁₂K₂ &gt; 0 dan K₂ − α₂₁K₁ &gt; 0, yang secara otomatis menjamin α₁₂α₂₁ &lt; 1.</p>

<h4>Rumus & prosedur</h4>
<p>Susun nisbah K₁/K₂ dan bandingkan dengan α₁₂ serta 1/α₂₁. Koeksistensi terwujud jika α₁₂ &lt; K₁/K₂ &lt; 1/α₂₁.</p>

<h4>Contoh & latihan</h4>
<p>Pada contoh subbab 8A, K₁/K₂ = 1,5. Karena α₁₂ = 0,8 &lt; 1,5 &lt; 2,0 = 1/α₂₁, koeksistensi di (466,7; 166,7) bersifat lestari. Total populasi adalah 633,3 individu. Latihan: hitung rentang K₁/K₂ yang menghasilkan koeksistensi jika α₁₂ = 0,4 dan α₂₁ = 0,5.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 8B (Syarat koeksistensi: persaingan internal lebih dominan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Keseimbangan pada Model Persaingan Dua Spesies. Menjadi dasar desain pertanian tumpang sari yang stabil pada Bab 17. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar desain pertanian tumpang sari yang stabil pada Bab 17. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 4; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira syarat α₁₂α₂₁ &lt; 1 sudah cukup; meskipun produknya kurang dari 1, salah satu spesies tetap bisa menang mutlak bila K₁ jauh melampaui K₂.</p>

</details>

<details>
<summary><h3>C. Persaingan tak stabil (bistabilitas) dan kondisi awal</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami situasi ketika siapa yang lebih dulu menguasai lahan menentukan pemenang akhir.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Syarat α₁₂ &gt; K₁/K₂ dan α₂₁ &gt; K₂/K₁ (sehingga α₁₂α₂₁ &gt; 1)</li>
  <li>Peran titik keseimbangan interior sebagai batas pemisah (separatrix)</li>
  <li>Hasil akhir hanya ada dua: (K₁, 0) atau (0, K₂)</li>
  <li>Efek prioritas (priority effect) dalam kolonisasi pulau</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Ketika D = 1 − α₁₂α₂₁ &lt; 0 dan kedua pembilang negatif, titik interior ada di kuadran pertama tetapi menjadi pemisah antara daerah kemenangan spesies 1 dan spesies 2.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan kondisi awal (N₁₀, N₂₀) dengan rasio posisi titik pemisah. Spesies dengan populasi awal besar dan keunggulan laju r akan menyingkirkan lawannya.</p>

<h4>Contoh & latihan</h4>
<p>Untuk K₁ = 600, K₂ = 500, α₁₂ = 1,5, α₂₁ = 1,2: D = 1 − 1,8 = −0,8. Pembilang: 600−750 = −150 dan 500−720 = −220. Titik pemisah E* = (187,5; 275). Bila (N₁₀, N₂₀) = (300, 100), spesies 1 menang menuju (600, 0). Latihan: uji titik awal (100, 350).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 8C (Persaingan tak stabil (bistabilitas) dan kondisi awal) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Keseimbangan pada Model Persaingan Dua Spesies. Garis pemisah kurva fase secara geometris dipelajari lebih mendalam pada Buku 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Garis pemisah kurva fase secara geometris dipelajari lebih mendalam pada Buku 11. <strong>Sumber:</strong> Kot (2001), Bab 12; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan manajemen ialah berasumsi spesies baru yang jumlahnya sedikit selalu gagal masuk; jika gangguan menurunkan populasi lama ke bawah titik pemisah, spesies baru justru mengambil alih.</p>

</details>

<details>
<summary><h3>D. Dominansi mutlak satu spesies</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali kondisi aljabar saat satu spesies selalu menyingkirkan pesaingnya tanpa mempedulikan jumlah awal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Spesies 1 selalu menang: K₁ &gt; α₁₂K₂ dan α₂₁K₁ &gt; K₂</li>
  <li>Spesies 2 selalu menang: K₂ &gt; α₂₁K₁ dan α₁₂K₂ &gt; K₁</li>
  <li>Tidak ada titik keseimbangan interior positif di kuadran pertama</li>
  <li>Kecepatan penyingkiran bergantung pada r spesies kalah dan selisih daya dukung</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dalam kasus dominansi mutlak, rumus titik interior menghasilkan salah satu atau kedua koordinat bernilai negatif sehingga harus ditolak sebagai solusi populasi.</p>

<h4>Rumus & prosedur</h4>
<p>Periksa tanda N₁* dan N₂*. Bila keduanya berbeda tanda, berarti kedua nullcline berpotongan di luar kuadran pertama dan salah satu spesies dominan total.</p>

<h4>Contoh & latihan</h4>
<p>Untuk K₁ = 800, K₂ = 400, α₁₂ = 0,8, α₂₁ = 0,6: K₁ = 800 &gt; 320 = α₁₂K₂ dan α₂₁K₁ = 480 &gt; 400 = K₂. Spesies 1 selalu menang menuju (800, 0) dari kondisi awal mana pun yang positif. Latihan: uji kasus K₁ = 300, K₂ = 500, α₁₂ = 0,9, α₂₁ = 0,5.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 8D (Dominansi mutlak satu spesies) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Keseimbangan pada Model Persaingan Dua Spesies. Relevan untuk menilai keberhasilan pengendalian gulma atau spesies invasif di Bab 17. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Relevan untuk menilai keberhasilan pengendalian gulma atau spesies invasif di Bab 17. <strong>Sumber:</strong> Murray (2002), Bab 3; Brauer & Castillo-Chavez (2012), Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah tetap melaporkan koordinat negatif sebagai 'jumlah ikan minus' tanpa menerjemahkan artinya bahwa salah satu spesies punah.</p>

</details>

<details>
<summary><h3>E. Menilai sensitivitas keseimbangan terhadap perubahan K</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung seberapa jauh perubahan kecil pada kapasitas lingkungan dapat mengubah hasil persaingan dari koeksistensi ke kepunahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Batas perubahan K₁ sebelum α₁₂ &lt; K₁/K₂ dilanggar</li>
  <li>Perbandingan pengaruh mengubah K vs mengubah α</li>
  <li>Penggunaan rentang koeksistensi sebagai indikator ketahanan ekosistem</li>
  <li>Penerapan praktis pada pemantauan perubahan iklim</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Rentang aman koeksistensi bagi spesies 1 adalah α₁₂K₂ &lt; K₁ &lt; K₂/α₂₁. Lebar rentang relatifnya ialah 1/α₂₁ − α₁₂.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung jarak K₁ saat ini ke batas bawah α₁₂K₂ dan batas atas K₂/α₂₁. Batas yang paling dekat menunjukkan ancaman kepunahan paling mendesak.</p>

<h4>Contoh & latihan</h4>
<p>Pada α₁₂ = 0,8, α₂₁ = 0,5, K₂ = 400: rentang aman K₁ adalah (320, 800). Jika K₁ awal = 600 turun akibat kekeringan sebesar 300 menjadi 300 (&lt; 320), koeksistensi runtuh dan spesies 2 mengambil alih. Latihan: hitung batas perubahan K₂ bila K₁ tetap 600.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 8E (Menilai sensitivitas keseimbangan terhadap perubahan K) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Keseimbangan pada Model Persaingan Dua Spesies. Menutup topik persaingan sebelum melangkah ke interaksi saling menguntungkan di Bab 9. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menutup topik persaingan sebelum melangkah ke interaksi saling menguntungkan di Bab 9. <strong>Sumber:</strong> Kot (2001), Bab 12; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah hanya memantau populasi spesies terancam tanpa memantau daya dukung spesies pesaingnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Model Simbiosis dan Mutualisme</h2></summary>

<p><strong>Catatan:</strong> Jika persaingan ditandai tanda negatif pada kedua persamaan, mutualisme justru memberi tanda positif bagi kedua pihak. Bab ini menunjukkan cara memodelkan kerja sama spesies secara realistis tanpa terjebak pada pertumbuhan tak hingga.</p>

<details>
<summary><h3>A. Mutualisme linear dan jebakan ledakan populasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami alasan model mutualisme linear sederhana sering menghasilkan prediksi tak realistis berupa ledakan populasi ke tak hingga.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan linear dN₁/dt = r₁N₁(1 − (N₁ − b₁₂N₂)/K₁) dan pasangannya</li>
  <li>Determinan D = 1 − b₁₂b₂₁</li>
  <li>Syarat koeksistensi berhingga: b₁₂b₂₁ &lt; 1</li>
  <li>Ledakan tak hingga ('orgy of mutual benefaction') bila b₁₂b₂₁ ≥ 1</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Koefisien manfaat timbal balik b₁₂ &gt; 0 dan b₂₁ &gt; 0 menyatakan kenaikan kapasitas efektif akibat kehadiran pasangan. Model linear hanya memiliki titik keseimbangan positif berhingga bila b₁₂b₂₁ &lt; 1.</p>

<h4>Rumus & prosedur</h4>
<p>Periksa nilai b₁₂b₂₁ terlebih dahulu sebelum memakai rumus keseimbangan linear. Bila b₁₂b₂₁ ≥ 1, model harus diperbaiki dengan efek jenuh.</p>

<h4>Contoh & latihan</h4>
<p>Dengan K₁ = 100, K₂ = 80, b₁₂ = 0,5, b₂₁ = 0,4: b₁₂b₂₁ = 0,2 &lt; 1 sehingga keseimbangan interior adalah N₁* = (100 + 0,5×80)/0,8 = 175 dan N₂* = (80 + 0,4×100)/0,8 = 150. Latihan: uji apa yang terjadi bila b₁₂ = 1,2 dan b₂₁ = 1,0.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 9A (Mutualisme linear dan jebakan ledakan populasi) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Simbiosis dan Mutualisme. Perbaikan matematisnya memakai suku jenuh diuraikan langsung pada subbab 9B. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Perbaikan matematisnya memakai suku jenuh diuraikan langsung pada subbab 9B. <strong>Sumber:</strong> Murray (2002), Bab 3, hlm. 99–101; Kot (2001), Bab 13.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melaporkan solusi negatif (ketika D &lt; 0) seolah populasi akan punah, padahal pada model mutualisme linear solusi negatif berarti ledakan menuju ∞.</p>

</details>

<details>
<summary><h3>B. Mutualisme jenuh (tipe Holling) yang realistis</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membatasi manfaat dari pasangan agar daya dukung efektif selalu memiliki batas atas yang masuk akal secara ekologis.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk suku manfaat jenuh: b₁₂ N₂ / (c₁ + N₂)</li>
  <li>Batas atas manfaat saat N₂ sangat besar adalah b₁₂</li>
  <li>Keseimbangan N₁* selalu terbatas di atas oleh K₁ + b₁₂</li>
  <li>Mengapa penambahan kejenuhan menghilangkan ledakan tak hingga</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dengan kejenuhan tipe Holling, dN₁/dt = r₁N₁(1 − N₁/(K₁ + b₁₂N₂/(c₁ + N₂))). Kapasitas maksimum tak mungkin melampaui K₁ + b₁₂ meskipun N₂ → ∞.</p>

<h4>Rumus & prosedur</h4>
<p>Substitusikan N₂ = c₁ untuk melihat separuh manfaat maksimum (0,5b₁₂) tercapai, lalu cek batas atas K₁ + b₁₂.</p>

<h4>Contoh & latihan</h4>
<p>Kebun apel memiliki daya dukung alami K₁ = 200 ton tanpa lebah. Kehadiran lebah memberi manfaat jenuh b₁₂ = 150 ton dengan c₁ = 50 koloni. Pada 50 koloni lebah, kapasitas menjadi 200 + 75 = 275 ton; batas maksimumnya tetap 350 ton berapa pun banyaknya koloni. Latihan: hitung kapasitas pada 150 koloni.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 9B (Mutualisme jenuh (tipe Holling) yang realistis) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Simbiosis dan Mutualisme. Memakai bentuk fungsi rasional yang identik dengan respons fungsional Holling tipe II pada Bab 6B. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Memakai bentuk fungsi rasional yang identik dengan respons fungsional Holling tipe II pada Bab 6B. <strong>Sumber:</strong> Kot (2001), Bab 13; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menambahkan suku jenuh hanya pada satu spesies padahal spesies kedua pun menerima keterbatasan ruang.</p>

</details>

<details>
<summary><h3>C. Mutualisme fakultatif dan obligat</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan kerja sama yang sekadar membantu dari kerja sama yang mutlak menentukan kelangsungan hidup.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mutualisme fakultatif: r₁ &gt; 0 dan r₂ &gt; 0 (tetap hidup sendiri)</li>
  <li>Mutualisme obligat: r₁ &lt; 0 atau r₂ &lt; 0 (punah tanpa pasangan)</li>
  <li>Keseimbangan ambang pada mutualisme obligat</li>
  <li>Risiko kepunahan berantai ketika satu spesies pasangan hilang</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada mutualisme fakultatif, titik (K₁, 0) dan (0, K₂) tetap bermakna secara biologis. Pada mutualisme obligat murni, tanpa pasangan laju pertumbuhan bersih bernilai negatif sehingga menuju (0, 0).</p>

<h4>Rumus & prosedur</h4>
<p>Periksa tanda laju pertumbuhan masing-masing spesies saat populasi pasangannya bernilai nol untuk mengklasifikasikan fakultatif vs obligat.</p>

<h4>Contoh & latihan</h4>
<p>Hubungan antara beberapa anggrek tropis dan lebah penyerbuk tunggalnya bersifat obligat; tanpa lebah tersebut, biji tak terbentuk. Sebaliknya, tanaman jagung dengan bakteri tanah tertentu bersifat fakultatif karena tetap tumbuh meski hasil menurun. Latihan: berikan dua contoh lain masing-masing.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 9C (Mutualisme fakultatif dan obligat) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Simbiosis dan Mutualisme. Sangat penting pada kebijakan perlindungan penyerbuk di Bab 17 dan Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Sangat penting pada kebijakan perlindungan penyerbuk di Bab 17 dan Bab 18. <strong>Sumber:</strong> Murray (2002), Bab 3; Brauer & Castillo-Chavez (2012), Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menerapkan persamaan K₁ &gt; 0 pada spesies obligat tanpa memastikan keberadaan ambang minimum agar kedua spesies tidak punah bersama.</p>

</details>

<details>
<summary><h3>D. Komensalisme dan amensalisme sebagai kasus batas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menunjukkan bahwa seluruh spektrum interaksi ekologi dapat ditulis dalam satu kerangka tanda (+, 0, −).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Komensalisme (+, 0): spesies 1 terbantu (b₁₂ &gt; 0), spesies 2 netral (α₂₁ = 0)</li>
  <li>Amensalisme (−, 0): spesies 1 terhambat (α₁₂ &gt; 0), spesies 2 netral (α₂₁ = 0)</li>
  <li>Penyelesaian berurutan karena salah satu persamaan berdiri sendiri</li>
  <li>Ringkasan matriks tanda interaksi: (−,−), (+,−), (+,+), (+,0), (−,0)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada interaksi searah (salah satu koefisien nol), hitung keseimbangan spesies bebas lebih dulu (N₂* = K₂), lalu substitusikan langsung ke persamaan spesies yang dipengaruhi.</p>

<h4>Rumus & prosedur</h4>
<p>Untuk komensalisme dengan α₂₁ = 0: N₂* = K₂, sehingga N₁* = K₁ + b₁₂K₂. Untuk amensalisme dengan α₂₁ = 0: N₁* = maks(0, K₁ − α₁₂K₂).</p>

<h4>Contoh & latihan</h4>
<p>Burung pemakan serangga mengikuti kawanan kerbau (komensalisme): K₂ = 40 kerbau, K₁ = 15 burung, b₁₂ = 0,5 → N₁* = 15 + 0,5(40) = 35 burung. Sebaliknya, pohon besar menaungi rumput di bawahnya (amensalisme): K₂ = 10 pohon, K₁ = 100 m² rumput, α₁₂ = 8 → N₁* = 20 m². Latihan: hitung K₂ yang menghabiskan seluruh rumput.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 9D (Komensalisme dan amensalisme sebagai kasus batas) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Simbiosis dan Mutualisme. Menyempurnakan taksonomi interaksi sebelum memasuki pengelolaan pemanenan di Bab 10. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menyempurnakan taksonomi interaksi sebelum memasuki pengelolaan pemanenan di Bab 10. <strong>Sumber:</strong> Kot (2001), Bab 13; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai rumus determinan rumit untuk kasus searah padahal substitusi langsung satu langkah sudah eksak.</p>

</details>

<details>
<summary><h3>E. Menilai manfaat bersih kerja sama dalam praktik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung peningkatan hasil atau biomassa total berkat mutualisme dibandingkan budidaya terpisah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mengukur rasio hasil gabungan (N₁* + N₂*)/(K₁ + K₂)</li>
  <li>Menilai sensitivitas terhadap hilangnya sebagian pasangan</li>
  <li>Menentukan batas biaya ekonomis pemeliharaan pasangan mutualis</li>
  <li>Contoh ringkas penempatan koloni lebah pada kebun buah</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Indeks keuntungan mutualisme (relative yield total) adalah RYT = N₁*/K₁ + N₂*/K₂. Nilai RYT &gt; 2 menandakan sinergi melampaui hasil dua lahan terpisah.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan nilai keseimbangan dengan dan tanpa pasangan, lalu terjemahkan selisih tonase ke nilai rupiah dibandingkan biaya pengelolaan.</p>

<h4>Contoh & latihan</h4>
<p>Pada kebun apel (K₁ = 200 ton), penempatan 50 koloni lebah menaikkan hasil menjadi 275 ton (naik +75 ton atau +37,5%). Jika margin bersih Rp10.000/kg, tambahan pendapatan bruto Rp750 juta. Latihan: hitung jumlah koloni minimum untuk mencapai hasil ≥ 290 ton.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 9E (Menilai manfaat bersih kerja sama dalam praktik) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Simbiosis dan Mutualisme. Diterapkan kembali secara terpadu pada Bab 17. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Diterapkan kembali secara terpadu pada Bab 17. <strong>Sumber:</strong> Kot (2001), Bab 13; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan praktis ialah menambah pasangan mutualis melampaui titik jenuh c₁ tanpa menghitung biaya tambahan yang semakin tidak sebanding dengan kenaikan hasil.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Model Populasi dengan Pemanenan Konstan</h2></summary>

<p><strong>Catatan:</strong> Ketika manusia memanen populasi secara tetap per tahun tanpa peduli seberapa besar stok tersisa, muncul risiko keruntuhan mendadak. Bab ini menganalisis pergeseran titik keseimbangan logistik akibat laju panen konstan H.</p>

<details>
<summary><h3>A. Persamaan logistik dengan kuota panen tetap H</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merumuskan model populasi yang dipanen sebanyak jumlah tetap per satuan waktu dan memeriksa sifat fisisnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan dN/dt = rN(1 − N/K) − H dengan H &gt; 0</li>
  <li>Interpretasi geometris: menggeser kurva parabola ke bawah sebesar H</li>
  <li>Dua akar positif ketika 0 &lt; H &lt; rK/4</li>
  <li>Mengapa N = 0 tidak lagi menjadi titik keseimbangan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>H menyatakan jumlah individu atau biomassa yang diambil secara konstan tiap satuan waktu (satuan: individu/waktu atau ton/tahun).</p>

<h4>Rumus & prosedur</h4>
<p>Gambarkan atau bayangkan parabola f(N) = rN(1 − N/K) berhadapan dengan garis mendatar y = H. Titik potong keduanya adalah keseimbangan baru.</p>

<h4>Contoh & latihan</h4>
<p>Hutan jati atau kolam ikan dengan r = 0,4 tahun⁻¹ dan K = 2.000 ton memiliki puncak pertumbuhan rK/4 = 200 ton/tahun. Jika ditetapkan panen tetap H = 150 ton/tahun, garis mendatar y = 150 memotong parabola di dua titik positif. Latihan: tuliskan persamaan kuadratnya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 10A (Persamaan logistik dengan kuota panen tetap H) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dengan Pemanenan Konstan. Dibandingkan langsung dengan pemanenan proporsional (upaya tetap E) pada Bab 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Dibandingkan langsung dengan pemanenan proporsional (upaya tetap E) pada Bab 11. <strong>Sumber:</strong> Kot (2001), Bab 2, hlm. 13–17; Brauer & Castillo-Chavez (2012), Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap H = 0,1 sebagai persentase; dalam pemanenan konstan, H wajib bersatuan jumlah mutlak per waktu.</p>

</details>

<details>
<summary><h3>B. Menghitung dua titik keseimbangan panen tetap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan rumus kuadrat untuk menemukan keseimbangan atas (aman) dan keseimbangan bawah (kritis).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan kuadrat (r/K)N² − rN + H = 0</li>
  <li>Diskriminan Δ = r²(1 − 4H/(rK))</li>
  <li>Akar N_± = (K/2)(1 ± √(1 − 4H/(rK)))</li>
  <li>Makna N_+ (tujuan lestari) dan N_- (ambang bahaya keruntuhan)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dua titik keseimbangan nyata ada selama 4H/(rK) ≤ 1. Ketika H meningkat, N_+ bergeser ke kiri (turun) sementara N_- bergeser ke kanan (naik).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung nilai tak berdimensi h = 4H/(rK). Kemudian evaluasi s = √(1 − h), dan hitung N_+ = (K/2)(1 + s) serta N_- = (K/2)(1 − s).</p>

<h4>Contoh & latihan</h4>
<p>Untuk r = 0,4, K = 2.000, H = 150: h = 600/800 = 0,75. Maka s = √0,25 = 0,5. Diperoleh N_+ = 1.000(1,5) = 1.500 ton dan N_- = 1.000(0,5) = 500 ton. Verifikasi: f(1.500) = 0,4(1.500)(0,25) = 150. Latihan: hitung N_+ dan N_- jika H = 128 ton/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 10B (Menghitung dua titik keseimbangan panen tetap) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dengan Pemanenan Konstan. Sifat kritis N_- serupa dengan ambang efek Allee pada Bab 3B. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Sifat kritis N_- serupa dengan ambang efek Allee pada Bab 3B. <strong>Sumber:</strong> Kot (2001), Bab 2; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah hanya mengambil akar atas N_+ dan melupakan akar bawah N_- yang sebenarnya menjadi batas jurang kepunahan.</p>

</details>

<details>
<summary><h3>C. Ambang panen kritis H_maks = rK/4</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan batas atas pemanenan konstan sebelum kedua titik keseimbangan bertemu dan menghilang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Titik temu ganda saat H = rK/4 → N_+ = N_- = K/2</li>
  <li>Tidak ada keseimbangan nyata saat H &gt; rK/4</li>
  <li>Gejala keruntuhan: dN/dt &lt; 0 untuk semua N ≥ 0</li>
  <li>Mengapa beroperasi tepat di H = rK/4 sangat berbahaya</li>
</ul>

<h4>Definisi & notasi</h4>
<p>H_maks = rK/4 disebut hasil maksimum teoretis. Bila H melebihi nilai ini sekecil apa pun, stok pasti turun tanpa henti menuju nol.</p>

<h4>Rumus & prosedur</h4>
<p>Selalu periksa rasio H/H_maks. Pengelolaan kehati-hatian biasanya membatasi kuota tetap di bawah 0,75–0,85 H_maks agar tersisa jarak antara N_+ dan N_-.</p>

<h4>Contoh & latihan</h4>
<p>Dengan r = 0,4 dan K = 2.000, H_maks = 200 ton/tahun. Pada H = 200, kedua titik menyatu di N* = 1.000 ton. Gangguan cuaca apa pun yang menurunkan stok ke 950 ton membuat dN/dt = 0,4(950)(0,525) − 200 = −0,5 &lt; 0 sehingga stok terus merosot sampai habis. Latihan: hitung H_maks untuk K = 3.200 dan r = 0,25.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 10C (Ambang panen kritis H_maks = rK/4) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dengan Pemanenan Konstan. Pengaturan kuota aman di bawah H_maks dibahas sebagai kebijakan konservasi pada Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pengaturan kuota aman di bawah H_maks dibahas sebagai kebijakan konservasi pada Bab 18. <strong>Sumber:</strong> Schaefer (1954; repr. 1991); Kot (2001), Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan klasik dalam kebijakan kuota tetap ialah menyamakan kuota operasional dengan angka maksimum teoretis rK/4 tanpa margin keamanan.</p>

</details>

<details>
<summary><h3>D. Mekanisme keruntuhan mendadak dan pemulihan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menilai mengapa stok yang telah jatuh di bawah N_- tidak dapat pulih hanya dengan menurunkan panen sedikit.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menghitung dN/dt negatif saat N &lt; N_-</li>
  <li>Membandingkan laju penurunan saat N makin kecil</li>
  <li>Solusi pemulihan: moratorium sementara (H = 0) atau penurunan drastis H</li>
  <li>Mengapa keterlambatan pemantauan memperparah krisis stok</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika stok berada pada N_sekarang &lt; N_-, maka untuk membalik tren menjadi positif dibutuhkan pemotongan panen sehingga H_baru &lt; r N_sekarang (1 − N_sekarang/K).</p>

<h4>Rumus & prosedur</h4>
<p>Substitusikan N_sekarang ke parabola f(N) untuk mengetahui laju pertumbuhan alami sesaat; nilai H_baru wajib lebih kecil dari angka itu.</p>

<h4>Contoh & latihan</h4>
<p>Dari contoh H = 150 (N_- = 500), bila stok merosot ke N = 400 ton, pertumbuhan alami hanya f(400) = 0,4(400)(0,8) = 128 ton/tahun. Mempertahankan H = 150 menyebabkan defisit −22 ton/tahun dan makin dalam. Panen harus diturunkan di bawah 128 (atau moratorium H = 0). Latihan: hitung f(300).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 10D (Mekanisme keruntuhan mendadak dan pemulihan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dengan Pemanenan Konstan. Menjadi pengantar langsung mengapa banyak perikanan beralih ke skema upaya tangkap proporsional di Bab 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi pengantar langsung mengapa banyak perikanan beralih ke skema upaya tangkap proporsional di Bab 11. <strong>Sumber:</strong> Kot (2001), Bab 2; Brauer & Castillo-Chavez (2012), Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menunggu hingga stok nyaris nol sebelum memotong kuota; makin kecil N, makin lambat laju pemulihan alami.</p>

</details>

<details>
<summary><h3>E. Menguji sensitivitas kuota tetap terhadap guncangan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan berapa besar penurunan stok mendadak yang masih mampu ditahan oleh suatu kuota panen tetap H.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jarak aman ΔN_aman = N_+ − N_- = K √(1 − 4H/(rK))</li>
  <li>Tabel hubungan rasio H/H_maks dengan lebar jarak aman</li>
  <li>Dampak penurunan sementara K atau r selama musim buruk</li>
  <li>Pemilihan kuota berdasarkan toleransi risiko</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Lebar jarak aman antara keseimbangan stabil dan kritis adalah ΔN_aman = K√(1 − H/H_maks). Pada H = 0,75 H_maks, jarak aman hanya 0,5K.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung ΔN_aman untuk setiap opsi kuota. Apabila sejarah mencatat fluktuasi stok sebesar 400 ton akibat iklim, pilih H yang memberi ΔN_aman jauh di atas 400 ton.</p>

<h4>Contoh & latihan</h4>
<p>Pada K = 2.000, r = 0,4 (H_maks = 200): H = 150 (75%) memberi ΔN_aman = 1.000 ton (N_+ = 1.500, N_- = 500); H = 192 (96%) menyempitkan ΔN_aman menjadi 400 ton (N_+ = 1.200, N_- = 800). Latihan: hitung ΔN_aman untuk H = 100 ton/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 10E (Menguji sensitivitas kuota tetap terhadap guncangan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dengan Pemanenan Konstan. Menutup analisis kuota tetap dan membuka kajian model Schaefer proporsional di Bab 11. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menutup analisis kuota tetap dan membuka kajian model Schaefer proporsional di Bab 11. <strong>Sumber:</strong> Schaefer (1954; repr. 1991); Kot (2001), Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira menaikkan kuota dari 150 ke 192 (+28%) hanya meningkatkan risiko sedikit; padahal jarak aman justru menyusut 60%.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Model Pemanenan Proporsional dan Hasil Lestari Maksimum</h2></summary>

<p><strong>Catatan:</strong> Setelah mengkaji kuota pemanenan tetap pada Bab 10, bab ini membahas pemanenan yang sebanding dengan upaya tangkap dan ukuran stok. Formulasi Schaefer (1954) menjadi inti untuk menentukan hasil lestari maksimum (MSY), upaya tangkap optimum, serta perbedaan antara target biologis dan target ekonomi (MEY).</p>

<details>
<summary><h3>A. Laju pemanenan proporsional terhadap upaya dan stok</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merumuskan panen yang bergantung pada kapasitas armada maupun kepadatan populasi melalui koefisien tangkapabilita.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Definisi upaya tangkap E (trip, jam pukat, atau hari kapal melaut)</li>
  <li>Pengertian koefisien tangkapabilita q pada hubungan hasil Y = qEB</li>
  <li>Persamaan pertumbuhan logistik dengan panen proporsional</li>
  <li>Perbandingan risiko kepunahan terhadap model kuota tetap</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Biomassa stok dinyatakan dengan B(t) (satuan: ton), upaya tangkap dengan E (satuan: kapal·hari/tahun), dan koefisien tangkapabilita q (satuan: (kapal·hari)⁻¹). Hasil panen per tahun ialah Y = qEB dengan laju perubahan dB/dt = rB(1 − B/K) − qEB.</p>

<h4>Rumus & prosedur</h4>
<p>Faktorkan persamaan menjadi dB/dt = B[r(1 − B/K) − qE]. Jika qE &lt; r, upaya masih memungkinkan populasi bertahan pada biomassa positif; jika qE ≥ r, laju panen melebihi kapasitas pemulihan sejak stok kecil.</p>

<h4>Contoh & latihan</h4>
<p>Perikanan pantai memiliki r = 0,6 tahun⁻¹, K = 2.000 ton, q = 0,002 (kapal·hari)⁻¹, dan E = 100 kapal·hari/tahun. Saat B = 1.000 ton, laju pertumbuhan alami ialah 0,6×1.000×(1 − 0,5) = 300 ton/tahun, sedangkan panen ialah 0,002×100×1.000 = 200 ton/tahun, sehingga dB/dt = +100 ton/tahun. Latihan: hitung dB/dt jika E dinaikkan menjadi 200 kapal·hari/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 11A (Laju pemanenan proporsional terhadap upaya dan stok) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pemanenan Proporsional dan Hasil Lestari Maksimum. Mengganti suku kuota tetap H pada Bab 10 menjadi suku proporsional qEB yang secara alami menurunkan panen saat stok menipis. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Mengganti suku kuota tetap H pada Bab 10 menjadi suku proporsional qEB yang secara alami menurunkan panen saat stok menipis. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), Bulletin of Mathematical Biology 53, hlm. 253–262; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan sering terjadi ketika koefisien q disamakan dengan persentase panen tanpa mencantumkan satuan upaya E yang digunakan.</p>

</details>

<details>
<summary><h3>B. Keseimbangan biomassa sebagai fungsi upaya tangkap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menurunkan posisi keseimbangan B*(E) dan melacak bagaimana penambahan armada menekan cadangan populasi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Penyelesaian dB/dt = 0 untuk memperoleh B* = 0 dan B*(E) = K(1 − qE/r)</li>
  <li>Penurunan linear biomassa keseimbangan terhadap kenaikan E</li>
  <li>Ambang upaya kritis E_kritis = r/q saat stok jatuh menuju nol</li>
  <li>Tafsir pengurangan biomassa dari kondisi alami B* = K</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Keseimbangan nontrivial model Schaefer memenuhi r(1 − B*/K) = qE, menghasilkan B*(E) = K(1 − qE/r) untuk 0 ≤ E &lt; r/q. Ketika E ≥ r/q, satu-satunya keseimbangan tak negatif ialah B* = 0 (kepunahan stok).</p>

<h4>Rumus & prosedur</h4>
<p>Substitusikan r, K, q, dan nilai upaya E ke rumus B*(E) = K(1 − qE/r). Bandingkan rasio B*(E)/K terhadap patokan pengelolaan konservatif seperti 0,4K atau 0,5K.</p>

<h4>Contoh & latihan</h4>
<p>Dengan r = 0,6 tahun⁻¹, K = 2.000 ton, dan q = 0,002 (kapal·hari)⁻¹, ambang kritis adalah E_kritis = 0,6/0,002 = 300 kapal·hari/tahun. Pada E = 120, biomassa keseimbangan adalah B* = 2.000×(1 − 0,24/0,6) = 1.200 ton (60% dari K). Latihan: tentukan nilai E agar biomassa keseimbangan tetap di 50% dari K.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 11B (Keseimbangan biomassa sebagai fungsi upaya tangkap) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pemanenan Proporsional dan Hasil Lestari Maksimum. Hubungan B*(E) digunakan langsung untuk menyusun kurva hasil lestari terhadap upaya pada subbab 11C. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Hubungan B*(E) digunakan langsung untuk menyusun kurva hasil lestari terhadap upaya pada subbab 11C. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), hlm. 256–265; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan klasik ialah mengasumsikan bahwa stok baru habis jika panen awal melebihi K, padahal E = r/q sudah cukup melenyapkan stok secara bertahap.</p>

</details>

<details>
<summary><h3>C. Kurva hasil lestari dan maksimum MSY</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mencari kombinasi upaya dan biomassa yang menghasilkan panen tahunan tertinggi secara berkelanjutan tanpa menguras stok.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Substitusi B*(E) ke Y = qEB* menghasilkan parabola Y(E) = qKE(1 − qE/r)</li>
  <li>Penentuan upaya maksimum lestari E_MSY = r/(2q)</li>
  <li>Nilai biomassa B_MSY = K/2 dan hasil lestari maksimum MSY = rK/4</li>
  <li>Simetri parabola: hasil Y sama dapat muncul pada dua tingkat upaya berbeda</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Kurva hasil lestari Y(E) = qKE − (q²K/r)E² berbentuk parabola terbuka ke bawah dengan puncak di E_MSY = r/(2q) dan tinggi puncak MSY = rK/4. Pada titik puncak tersebut, biomassa berada tepat di B_MSY = K/2.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung E_MSY = r/(2q), lalu evaluasi MSY = rK/4 dan B_MSY = K/2. Jika hasil aktual Y lebih kecil dari MSY, periksa apakah stok berada di sisi kiri (E &lt; E_MSY, belum optimal) atau sisi kanan (E &gt; E_MSY, tangkap berlebih).</p>

<h4>Contoh & latihan</h4>
<p>Untuk r = 0,6 tahun⁻¹, K = 2.000 ton, dan q = 0,002 (kapal·hari)⁻¹, diperoleh E_MSY = 0,6/(2×0,002) = 150 kapal·hari/tahun, B_MSY = 1.000 ton, dan MSY = (0,6×2.000)/4 = 300 ton/tahun. Pada E = 100 dan E = 200, hasil sama-sama 266,7 ton/tahun, tetapi biomassa jatuh dari 1.333,3 ton menjadi 666,7 ton. Latihan: hitung Y(E) pada E = 250 kapal·hari/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 11C (Kurva hasil lestari dan maksimum MSY) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pemanenan Proporsional dan Hasil Lestari Maksimum. Menjadi acuan langsung bagi pembedaan target biologis (MSY) dan ekonomi (MEY) pada subbab 11D serta kajian kasus Bab 19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi acuan langsung bagi pembedaan target biologis (MSY) dan ekonomi (MEY) pada subbab 11D serta kajian kasus Bab 19. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), hlm. 265–272; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pengelola sering terjadi ketika hasil tangkap menurun lalu armada ditambah karena mengira stok masih di sisi kiri parabola.</p>

</details>

<details>
<summary><h3>D. Keseimbangan ekonomi dan hasil ekonomi maksimum (MEY)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memasukkan harga jual hasil panen dan biaya operasi armada untuk melihat mengapa target ekonomi lebih konservatif dari MSY.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Fungsi pendapatan total TR(E) = p·Y(E) dengan harga satuan p</li>
  <li>Fungsi biaya total TC(E) = c·E dengan biaya per satuan upaya c</li>
  <li>Titik akses terbuka (open access) saat laba nol: TR = TC</li>
  <li>Maksimum laba bersih MEY terjadi pada E_MEY &lt; E_MSY dan B_MEY &gt; B_MSY</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Laba lestari ialah π(E) = p·qKE(1 − qE/r) − cE. Syarat dπ/dE = 0 memberikan upaya ekonomi maksimum E_MEY = (r/(2q))(1 − c/(pqK)). Titik akses terbuka terjadi pada E_OA = (r/q)(1 − c/(pqK)) = 2·E_MEY.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan nilai E_MEY, E_MSY, dan E_OA secara berurutan. Hitung selisih laba antara E_MEY dan E_MSY untuk menilai insentif finansial pengurangan armada.</p>

<h4>Contoh & latihan</h4>
<p>Lanjutkan kasus subbab 11C dengan harga ikan p = 10 (juta rupiah/ton) dan biaya operasi c = 4 (juta rupiah per kapal·hari). Maka c/(pqK) = 4/(10×0,002×2.000) = 0,1. Diperoleh E_MEY = 150×0,9 = 135 kapal·hari/tahun, sedangkan E_OA = 270 kapal·hari/tahun (biomassa tinggal 200 ton!). Pada E_MEY, laba mencapai 2.430 juta rupiah/tahun; pada E_OA laba jatuh menjadi nol. Latihan: hitung E_MEY bila biaya bahan bakar naik menjadi c = 8.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 11D (Keseimbangan ekonomi dan hasil ekonomi maksimum (MEY)) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pemanenan Proporsional dan Hasil Lestari Maksimum. Menjelaskan secara matematis fenomena kelebihan armada yang dikupas pada Bab 19 (Kajian Kasus Penangkapan Ikan Berlebih). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan secara matematis fenomena kelebihan armada yang dikupas pada Bab 19 (Kajian Kasus Penangkapan Ikan Berlebih). <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan umum ialah menyamakan target laba maksimum (MEY) dengan volume produksi maksimum (MSY) padahal biaya operasi positif selalu menggeser upaya optimal ke kiri.</p>

</details>

<details>
<summary><h3>E. Hasil tangkap per satuan upaya (CPUE) sebagai indikator stok</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memanfaatkan rasio tangkapan terhadap upaya melaut sebagai proksi biomassa ketika sensus langsung di laut sulit dilakukan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Definisi CPUE = Y/E dan kaitannya dengan biomassa B melalui CPUE = qB</li>
  <li>Hubungan linear CPUE*(E) = qK − (q²K/r)E pada keseimbangan Schaefer</li>
  <li>Kapan CPUE dapat menyesatkan (hyperstability pada kawanan ikan pelagis)</li>
  <li>Penggunaan tren CPUE tahunan sebagai peringatan dini penipisan stok</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Catch Per Unit Effort didefinisikan sebagai U = Y/E. Dalam asumsi penangkapan acak dengan q konstan, berlaku U = qB sehingga perubahan persentase CPUE mencerminkan perubahan persentase biomassa.</p>

<h4>Rumus & prosedur</h4>
<p>Plot data pasangan (E_t, U_t) selama beberapa tahun. Kemiringan negatif yang konsisten menandakan penurunan kepadatan stok; apabila U turun di bawah 0,5·qK, stok kemungkinan sudah melewati B_MSY.</p>

<h4>Contoh & latihan</h4>
<p>Pada perikanan dengan q = 0,002 dan K = 2.000 ton, CPUE kondisi alami adalah U₀ = 4,0 ton per kapal·hari, sedangkan di B_MSY bernilai U_MSY = 2,0 ton per kapal·hari. Bila catatan pelabuhan turun dari 3,2 menjadi 1,4 ton per kapal·hari dalam lima tahun, biomassa diduga turun dari 1.600 ton ke 700 ton. Latihan: taksir rasio B/K saat CPUE tercatat 1,8 ton per kapal·hari.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 11E (Hasil tangkap per satuan upaya (CPUE) sebagai indikator stok) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pemanenan Proporsional dan Hasil Lestari Maksimum. Rasio CPUE menjadi sumber data utama dalam penaksiran parameter model pada Bab 14. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Rasio CPUE menjadi sumber data utama dalam penaksiran parameter model pada Bab 14. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), hlm. 254–262; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan berbahaya ialah menganggap CPUE stabil pada ikan berkelompok (seperti teri atau tuna) selalu berarti stok aman, padahal nelayan memakai sonar untuk mencari kawanan terakhir.</p>

</details>

<details>
<summary><h3>F. Perbandingan strategi pemanenan: kuota tetap vs upaya tetap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membandingkan kelebihan dan kelemahan kebijakan kuota tonase versus pembatasan hari melaut menghadapi ketidakpastian alam.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Ketahanan terhadap fluktuasi acak nilai r atau K antar musim</li>
  <li>Risiko titik lipat (saddle-node) pada kuota tetap dekat MSY</li>
  <li>Dampak terhadap stabilitas pasokan pasar dari tahun ke tahun</li>
  <li>Skema hibrida: kuota yang disesuaikan dengan ambang biomassa minimum</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Strategi kuota tetap menjaga Y = H konstan namun membiarkan fraksi panen H/B melonjak saat B turun. Strategi upaya tetap menjaga laju tangkap per kapita qE konstan sehingga Y ikut turun ketika B menyusut.</p>

<h4>Rumus & prosedur</h4>
<p>Uji kedua kebijakan dengan skenario penurunan r sementara sebesar 30% akibat anomali iklim (misalnya El Niño). Catat apakah populasi masih memiliki keseimbangan positif atau langsung mengalami kolaps.</p>

<h4>Contoh & latihan</h4>
<p>Pada r = 0,6, K = 2.000, MSY = 300 ton/tahun. Misalkan pengelola memilih 90% MSY: kuota tetap H = 270 ton/tahun atau upaya tetap E = 135 (qE = 0,27). Jika r turun 30% menjadi 0,42, MSY baru menjadi 210 ton/tahun: kuota tetap 270 ton memicu kolaps total karena H &gt; 210, sedangkan upaya tetap masih memberi keseimbangan B* = 2.000×(1 − 0,27/0,42) = 714 ton. Latihan: hitung hasil tahunan pada strategi upaya tetap saat r turun menjadi 0,42.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 11F (Perbandingan strategi pemanenan: kuota tetap vs upaya tetap) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Pemanenan Proporsional dan Hasil Lestari Maksimum. Menjadi sintesis langsung dari Bab 10 dan Bab 11 sebelum melangkah ke penilaian keseimbangan di Bab 12. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi sintesis langsung dari Bab 10 dan Bab 11 sebelum melangkah ke penilaian keseimbangan di Bab 12. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan kebijakan umum ialah mematok kuota tetap pada angka 95%–100% MSY tanpa memperhitungkan variasi tahunan laju pertumbuhan.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Menilai Keseimbangan dari Model: Intuitif vs Analitis</h2></summary>

<p><strong>Catatan:</strong> Sebelum mengambil kesimpulan kebijakan dari suatu persamaan populasi, seorang pemodel perlu mengetahui tidak hanya letak titik keseimbangan, tetapi juga bagaimana perilaku populasi di dekat titik tersebut. Bab ini membandingkan intuisi tanda laju dengan uji analitis sederhana sambil menjaga batas ruang lingkup terhadap cabang Persamaan Diferensial.</p>

<details>
<summary><h3>A. Uji tanda laju pada garis fase satu dimensi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membaca arah gerak populasi (bertambah atau berkurang) di kiri dan kanan titik keseimbangan tanpa menyelesaikan ODE secara eksplisit.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Penandaan titik nol f(N*) = 0 pada sumbu horizontal N</li>
  <li>Evaluasi tanda f(N) = dN/dt pada setiap interval antar titik keseimbangan</li>
  <li>Panah arah ke kanan (f &gt; 0) dan ke kiri (f &lt; 0)</li>
  <li>Pengenalan titik penarik (sink), penolak (source), dan titik pelana satu dimensi</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Untuk model otonom satu dimensi dN/dt = f(N), garis fase memetakan tanda f(N) terhadap N ≥ 0. Titik N* menarik bila f(N) &gt; 0 di kiri N* dan f(N) &lt; 0 di kanan N*; menolak bila pola tandanya terbalik.</p>

<h4>Rumus & prosedur</h4>
<p>Urutkan seluruh akar tak negatif N* dari kecil ke besar, pilih satu titik uji di dalam setiap selang terbuka, hitung tanda f(N_uji), lalu gambar panah arah pada garis bilangan N.</p>

<h4>Contoh & latihan</h4>
<p>Model logistik dN/dt = 0,4N(1 − N/500) memiliki akar N* = 0 dan N* = 500. Uji N = 200 memberi f(200) = +48 &gt; 0 (panah ke kanan); uji N = 700 memberi f(700) = −112 &lt; 0 (panah ke kiri). Oleh sebab itu N* = 0 bersifat menolak dan N* = 500 bersifat menarik. Latihan: gambar garis fase untuk model dengan efek Allee f(N) = 0,2N(N/100 − 1)(1 − N/600).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 12A (Uji tanda laju pada garis fase satu dimensi) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menilai Keseimbangan dari Model: Intuitif vs Analitis. Menjadi alat intuisi cepat sebelum pembaca mempelajari analisis kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi alat intuisi cepat sebelum pembaca mempelajari analisis kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37. <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah lupa menguji nilai N &gt; N*_terbesar atau salah tanda negatif pada faktor (1 − N/K) saat N &gt; K.</p>

</details>

<details>
<summary><h3>B. Kriteria turunan f'(N*) untuk gangguan kecil</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerjemahkan kemiringan grafik laju di titik keseimbangan menjadi ukuran respons lokal terhadap usikan populasi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Makna geometris kemiringan f'(N*) pada plot f(N) terhadap N</li>
  <li>Hubungan f'(N*) &lt; 0 (pulih kembali) dan f'(N*) &gt; 0 (menjauh dari keseimbangan)</li>
  <li>Kasus marginal f'(N*) = 0 yang membutuhkan pemeriksaan tanda lanjutan</li>
  <li>Taksiran waktu pemulihan orde pertama τ ≈ 1/|f'(N*)|</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Di sekitar titik keseimbangan N*, hampiran linear memberi d(δN)/dt ≈ f'(N*)·δN dengan simpangan δN = N − N*. Kemiringan negatif menyebabkan simpangan menyusut eksponensial; kemiringan positif menyebabkan simpangan membesar.</p>

<h4>Rumus & prosedur</h4>
<p>Turunkan fungsi f(N) terhadap N, evaluasi di setiap N*, dan tafsirkan tanda f'(N*). Jika f'(N*) = 0, kembali ke uji tanda garis fase subbab 12A.</p>

<h4>Contoh & latihan</h4>
<p>Untuk model logistik f(N) = rN(1 − N/K), turunannya ialah f'(N) = r(1 − 2N/K). Di N* = 0 diperoleh f'(0) = +r &gt; 0 (tak stabil), sedangkan di N* = K diperoleh f'(K) = −r &lt; 0 (stabil lokal). Jika r = 0,5 tahun⁻¹, waktu pemulihan khas ialah τ ≈ 1/0,5 = 2 tahun. Latihan: evaluasi f'(N*) untuk model pemanenan kuota tetap di kedua akar N*.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 12B (Kriteria turunan f'(N*) untuk gangguan kecil) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menilai Keseimbangan dari Model: Intuitif vs Analitis. Pembahasan nilai eigen dan pembuktian formal stabilitas Lyapunov menjadi ranah Persamaan Diferensial dan Calculus Buku 37. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pembahasan nilai eigen dan pembuktian formal stabilitas Lyapunov menjadi ranah Persamaan Diferensial dan Calculus Buku 37. <strong>Sumber:</strong> Kot (2001), Bab 2; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan klasik ialah menerapkan rumus turunan di luar titik keseimbangan atau mengira nilai f'(N*) = 0 otomatis berarti stabil.</p>

</details>

<details>
<summary><h3>C. Membedakan keseimbangan biologis dan artifak aljabar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyaring akar persamaan f(N) = 0 yang valid secara ekologi dari solusi matematis yang tidak masuk akal di lapangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Syarat tak negatif: N* ≥ 0 pada setiap variabel populasi</li>
  <li>Pemeriksaan akar negatif dan akar kompleks pada persamaan kuadratik</li>
  <li>Validasi terhadap batas fisik ruang dan kapasitas daya dukung</li>
  <li>Akar semu akibat penyederhanaan penyebut nol pada fungsi rasional</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Domain biologis suatu model populasi adalah ortan tak negatif Ω = {N : N ≥ 0}. Hanya titik keseimbangan di dalam Ω yang relevan sebagai prediksi populasi nyata.</p>

<h4>Rumus & prosedur</h4>
<p>Setelah menyelesaikan sistem aljabar f(N) = 0, coret semua solusi negatif, imajiner, atau yang membuat penyebut fungsi respons menjadi nol. Catat alasan penolakan di samping solusi.</p>

<h4>Contoh & latihan</h4>
<p>Model panen kuota tetap rN(1 − N/K) − H = 0 dengan r = 0,4, K = 500, H = 60 menghasilkan diskriminan Δ = 0,16 − 4(0,0008)(60) = 0,16 − 0,192 = −0,032 &lt; 0 sehingga akar bersifat kompleks. Secara biologis artinya tidak ada keseimbangan positif dan stok punah. Latihan: uji nilai H = 40 untuk mendapatkan dua akar riil positif.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 12C (Membedakan keseimbangan biologis dan artifak aljabar) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menilai Keseimbangan dari Model: Intuitif vs Analitis. Penyaringan domain ini wajib dilakukan pada seluruh model kuota (Bab 10), persaingan (Bab 7), serta soal cerita terapan (Bab 16–17). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Penyaringan domain ini wajib dilakukan pada seluruh model kuota (Bab 10), persaingan (Bab 7), serta soal cerita terapan (Bab 16–17). <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan mahasiswa ialah membiarkan jawaban N* = −30 ekor tertulis sebagai hasil akhir model tanpa penafsiran domain biologis.</p>

</details>

<details>
<summary><h3>D. Batas interpretasi intuitif pada sistem dua variabel</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menunjukkan mengapa intuisi satu dimensi sering gagal memprediksi perilaku dua spesies yang saling memengaruhi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Perubahan arah vektor saat dua variabel bergerak bersamaan</li>
  <li>Kasus osilasi siklus tertutup dan spiral yang tak terlihat dari garis fase 1D</li>
  <li>Sensitivitas terhadap kondisi awal pada persaingan kuat</li>
  <li>Pengantar kualitatif ke diagram fase planar di Buku 11</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada sistem dua variabel (x, y) dengan dx/dt = f(x, y) dan dy/dt = g(x, y), keseimbangan berada di perpotongan isoklin nol f(x, y) = 0 dan g(x, y) = 0. Perilaku dekat (x*, y*) dapat berupa simpul, pelana, spiral, maupun pusat.</p>

<h4>Rumus & prosedur</h4>
<p>Mulailah dengan memeriksa posisi titik potong kedua garis nol. Jika perpotongan berada di kuadran pertama (x* &gt; 0, y* &gt; 0), tandai arah gerak di keempat sektor sekitar titik potong untuk membaca kecenderungan awal sebelum memakai analisis planar Buku 11.</p>

<h4>Contoh & latihan</h4>
<p>Pada sistem predator–mangsa Lotka–Volterra (Bab 6), intuisi bahwa menambah mangsa akan menaikkan kedua populasi secara tetap justru keliru: dalam model murni, lonjakan mangsa diikuti lonjakan predator yang kembali menekan mangsa sehingga terbentuk siklus berulang. Latihan: bandingkan dampak penambahan mangsa pada dua model (logistik tunggal vs Lotka–Volterra).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 12D (Batas interpretasi intuitif pada sistem dua variabel) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menilai Keseimbangan dari Model: Intuitif vs Analitis. Menjadi jembatan transisi yang bersih menuju Buku 11 (Model Dinamik Planar: Medan Arah dan Isoklin). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi jembatan transisi yang bersih menuju Buku 11 (Model Dinamik Planar: Medan Arah dan Isoklin). <strong>Sumber:</strong> Lotka (1925); Volterra (1926); Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menilai kestabilan sistem dua spesies hanya dari tanda ∂f/∂x dan ∂g/∂y sambil mengabaikan suku silang ∂f/∂y dan ∂g/∂x.</p>

</details>

<details>
<summary><h3>E. Daftar periksa uji kewajaran keseimbangan model</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merangkum langkah audit singkat untuk memastikan setiap klaim keseimbangan telah diuji secara nalar maupun hitungan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Verifikasi substitusi ulang: masukkan N* ke persamaan laju asli</li>
  <li>Pemeriksaan satuan dan tanda parameter (r &gt; 0, K &gt; 0)</li>
  <li>Uji kasus batas (misalnya K → ∞, H = 0, atau c = 0)</li>
  <li>Dokumentasi asumsi yang menyebabkan titik keseimbangan valid</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Residu substitusi adalah |f(N*)|. Secara numerik, titik keseimbangan hasil hitungan harus menghasilkan residu nol (atau mendekati nol dalam batas pembulatan desimal).</p>

<h4>Rumus & prosedur</h4>
<p>Jalankan empat langkah berurutan: (1) substitusi balik N* ke f(N), (2) cek domain tak negatif, (3) uji kasus batas ekstrem, dan (4) bandingkan hasil dengan arah panah garis fase.</p>

<h4>Contoh & latihan</h4>
<p>Misalkan hitungan tangan memberi keseimbangan Schaefer B* = 1.250 ton untuk r = 0,6, K = 2.000, q = 0,002, E = 120. Uji substitusi: rB*(1 − B*/K) − qEB* = 0,6(1.250)(0,375) − 0,24(1.250) = 281,25 − 300 = −18,75 ≠ 0. Galat tersebut langsung mengungkap kekeliruan hitung; nilai benar ialah B* = 1.200 ton. Latihan: lakukan uji residu serupa pada model mutualisme Bab 8.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 12E (Daftar periksa uji kewajaran keseimbangan model) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menilai Keseimbangan dari Model: Intuitif vs Analitis. Prosedur ini melengkapi audit neraca Bab 1 dan dipakai sebagai standar verifikasi pada kajian kasus Bab 16–19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Prosedur ini melengkapi audit neraca Bab 1 dan dipakai sebagai standar verifikasi pada kajian kasus Bab 16–19. <strong>Sumber:</strong> Kot (2001), Bab 2; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan yang sering terlewat adalah mempercayai hasil rumus tanpa substitusi balik ke persamaan asal.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Membaca Tabel Populasi per Waktu</h2></summary>

<p><strong>Catatan:</strong> Model populasi sering diuji menggunakan deret waktu sensus tahunan atau bulanan yang tersaji dalam tabel. Bab ini membekali pembaca dengan teknik membaca selisih, laju pertumbuhan relatif, titik belok, dan tanda-tanda interaksi antarspesies langsung dari data tabel.</p>

<details>
<summary><h3>A. Menghitung selisih pertama dan rasio pertumbuhan berurutan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengubah deret cacah individu mentah menjadi dua indikator utama: perubahan mutlak dan faktor pengali antar periode.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Selisih pertama ΔN_t = N(t+Δt) − N(t)</li>
  <li>Rasio pertumbuhan R_t = N(t+Δt)/N(t) dan laju relatif ΔN_t/N(t)</li>
  <li>Mengenali pertumbuhan eksponensial dari rasio R_t yang hampir konstan</li>
  <li>Mengenali pertumbuhan logistik dari ΔN_t yang naik lalu turun</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Untuk tabel dengan selang seragam Δt, selisih pertama didefinisikan ΔN_t = N_{t+1} − N_t (individu/periode) dan laju per kapita empiris didefinisikan g_t = ΔN_t/(N_t·Δt) (periode⁻¹).</p>

<h4>Rumus & prosedur</h4>
<p>Tambahkan dua kolom di sebelah kanan kolom N(t): satu kolom untuk ΔN_t dan satu kolom untuk g_t. Amati pola g_t seiring membesarnya N_t.</p>

<h4>Contoh & latihan</h4>
<p>Diberikan tabel N = [100, 145, 200, 260, 310, 345] pada t = 0, 1, 2, 3, 4, 5. Selisih ΔN = [45, 55, 60, 50, 35] mencapai puncak di selang t = 2–3 (indikasi titik belok sekitar N = 200–260). Laju per kapita g = [0,45; 0,38; 0,30; 0,19; 0,11] terus menurun, ciri kuat model logistik. Latihan: taksir kira-kira daya dukung K dari pola penurunan g terhadap N.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 13A (Menghitung selisih pertama dan rasio pertumbuhan berurutan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Membaca Tabel Populasi per Waktu. Deret g_t ini menjadi masukan langsung untuk regresi penaksiran parameter r dan K di Bab 14. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Deret g_t ini menjadi masukan langsung untuk regresi penaksiran parameter r dan K di Bab 14. <strong>Sumber:</strong> Kot (2001), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan pertumbuhan masih eksponensial hanya karena nilai N(t) masih meningkat setiap tahun, tanpa melihat penurunan g_t.</p>

</details>

<details>
<summary><h3>B. Mendeteksi titik belok dan dugaan daya dukung dari tabel</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memperkirakan lokasi puncak kecepatan pertumbuhan K/2 dan batas jenuh K hanya dengan membaca perubahan selisih kedua.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tanda titik belok: ΔN_t berubah dari meningkat menjadi menurun</li>
  <li>Hampiran K ≈ 2·N_belok untuk model logistik simetris</li>
  <li>Selisih kedua Δ²N_t = ΔN_{t+1} − ΔN_t sebagai detektor kecekungan</li>
  <li>Keterbatasan bila kurva pertumbuhan bersifat asimetris (seperti Gompertz)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika Δ²N_t positif lalu berubah menjadi negatif, kurva berubah dari cekung ke atas menjadi cekung ke bawah. Pada kurva logistik simetris, perubahan tanda terjadi tepat pada N ≈ K/2.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung Δ²N_t sepanjang tabel. Ambil nilai rata-rata N di antara periode terakhir ber-Δ²N_t positif dan periode pertama ber-Δ²N_t negatif sebagai taksiran N_belok, lalu kalikan dua untuk menduga K.</p>

<h4>Contoh & latihan</h4>
<p>Pada tabel subbab 13A (N = [100, 145, 200, 260, 310, 345]), selisih ΔN = [45, 55, 60, 50, 35] memberi Δ²N = [+10, +5, −10, −15]. Pergantian tanda terjadi di sekitar N = 200 sampai 260 (titik tengah ≈ 230), sehingga dugaan awal daya dukung ialah K ≈ 460 individu. Latihan: bandingkan taksiran tersebut jika tabel dilanjutkan dengan N(6) = 368.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 13B (Mendeteksi titik belok dan dugaan daya dukung dari tabel) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Membaca Tabel Populasi per Waktu. Taksiran awal K sangat berguna sebagai tebakan awal saat mencocokkan kurva logistik pada Bab 14. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Taksiran awal K sangat berguna sebagai tebakan awal saat mencocokkan kurva logistik pada Bab 14. <strong>Sumber:</strong> Murray (2002), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan klasik ialah menyangka daya dukung sudah tercapai tepat pada nilai pengamatan terakhir padahal ΔN masih cukup besar.</p>

</details>

<details>
<summary><h3>C. Membaca pola lag fase pada tabel dua spesies</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali hubungan mangsa–pemangsa atau persaingan langsung dari keterlambatan puncak populasi kedua spesies.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Indikator predator–mangsa: puncak predator selalu tertinggal di belakang puncak mangsa</li>
  <li>Indikator persaingan: kenaikan spesies A bertepatan dengan penurunan spesies B</li>
  <li>Indikator mutualisme: kedua spesies tumbuh atau menyusut secara serempak</li>
  <li>Mengukur pergeseran fase (lag) dalam satuan baris tabel</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pergeseran fase Δt_lag = t_puncak,Y − t_puncak,X. Pada interaksi mangsa (X) dan pemangsa (Y), umumnya Δt_lag ≈ seperempat periode osilasi T/4 (sekitar 90°).</p>

<h4>Rumus & prosedur</h4>
<p>Tandai sel maksimum dan minimum lokal untuk setiap kolom spesies. Bandingkan waktu terjadinya puncak serta arah tanda ΔX dan ΔY secara berpasangan.</p>

<h4>Contoh & latihan</h4>
<p>Tabel sepuluh tahun menunjukkan puncak kelinci pada t = 2 dan t = 10 (periode T ≈ 8 tahun), sedangkan puncak rubah pada t = 4 dan t = 12. Keterlambatan Δt_lag = 2 tahun = T/4, sesuai pola klasik siklus mangsa–pemangsa Lotka–Volterra. Latihan: tentukan jenis interaksi yang paling mungkin jika kedua spesies mencapai puncak selalu pada tahun yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 13C (Membaca pola lag fase pada tabel dua spesies) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Membaca Tabel Populasi per Waktu. Pengamatan keterlambatan fase ini menghubungkan tabel data nyata dengan model Bab 6 (Predator–Mangsa) dan Bab 7 (Persaingan). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pengamatan keterlambatan fase ini menghubungkan tabel data nyata dengan model Bab 6 (Predator–Mangsa) dan Bab 7 (Persaingan). <strong>Sumber:</strong> Volterra (1926), Nature 118, hlm. 558–560; Kot (2001), Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah langsung menyatakan hubungan sebab–akibat predator–mangsa dari satu pasangan puncak tanpa memeriksa siklus berikutnya atau faktor cuaca bersama.</p>

</details>

<details>
<summary><h3>D. Menangani selang waktu tak seragam dan data hilang</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menormalkan perbandingan laju pertumbuhan ketika sensus lapangan tidak dilaksanakan tepat pada jadwal tahunan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Penggunaan pembagi waktu sesungguhnya Δt_i = t_{i+1} − t_i</li>
  <li>Mengapa membandingkan ΔN mentah pada selang 1 tahun dan 3 tahun menyesatkan</li>
  <li>Interpolasi linear sebagai hampiran kasar untuk data yang hilang</li>
  <li>Bahaya interpolasi melewati puncak osilasi atau gangguan mendadak</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Laju per kapita logaritmik antara dua sensus berjarak Δt_i = t_{i+1} − t_i dirumuskan sebagai r_eff = ln(N_{i+1}/N_i) / Δt_i, sehingga nilainya tetap sebanding meskipun Δt_i berubah-ubah.</p>

<h4>Rumus & prosedur</h4>
<p>Selalu periksa kolom selisih waktu Δt_i sebelum menghitung laju. Jika Δt_i berbeda antar baris, gunakan rumus r_eff berbasis logaritma natural.</p>

<h4>Contoh & latihan</h4>
<p>Sensus satwa dilakukan pada tahun 2020 (N = 200), tahun 2021 (N = 220), dan tahun 2024 (N = 280). Perubahan mentah tampak lebih besar di baris kedua (+60 vs +20), tetapi r_eff baris pertama = ln(220/200)/1 = 0,095 tahun⁻¹ dan baris kedua = ln(280/220)/3 = 0,080 tahun⁻¹. Pertumbuhan justru melambat. Latihan: hitung r_eff jika sensus tahun 2024 mencatat 300 ekor.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 13D (Menangani selang waktu tak seragam dan data hilang) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Membaca Tabel Populasi per Waktu. Normalisasi waktu ini menjadi prasyarat wajib dalam pengolahan data lapangan pada Bab 14 dan kajian kasus Bab 19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Normalisasi waktu ini menjadi prasyarat wajib dalam pengolahan data lapangan pada Bab 14 dan kajian kasus Bab 19. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan paling sering ialah lupa membagi perubahan dengan panjang jeda 3 tahun sehingga menafsirkan lonjakan angka mentah sebagai percepatan pertumbuhan.</p>

</details>

<details>
<summary><h3>E. Membedakan tren struktural dari derau sensus tahunan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mencegah salah baca terhadap fluktuasi sementara yang muncul akibat kesalahan pencacahan atau cuaca sesaat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Ciri derau acak: perubahan tanda ΔN bolak-balik tanpa pola jelas</li>
  <li>Penggunaan rata-rata bergerak tiga periode untuk memperhalus tren</li>
  <li>Perbedaan gangguan sementara (banjir/musim kering) dari penurunan K permanen</li>
  <li>Kapan tabel perlu ditambah catatan peristiwa lapangan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Rata-rata bergerak 3-titik didefinisikan sebagai N̄_t = (N_{t−1} + N_t + N_{t+1})/3 untuk meredam fluktuasi acak berfrekuensi tinggi.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan deret asli terhadap deret N̄_t. Bila nilai mentah melonjak satu periode lalu kembali ke lintasan asal, perlakukan sebagai derau atau kejadian luar biasa sebelum merevisi parameter model.</p>

<h4>Contoh & latihan</h4>
<p>Populasi tercatat [400, 440, 415, 460, 480, 470, 505]. Angka t = 2 turun 25 ekor dan t = 5 turun 10 ekor. Namun rata-rata bergerak tiga titik memberi [418,3; 438,3; 451,7; 470,0; 485,0] yang terus meningkat mulus. Latihan: hitung rata-rata bergerak 3-titik jika pengamatan t = 6 adalah 540.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 13E (Membedakan tren struktural dari derau sensus tahunan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Membaca Tabel Populasi per Waktu. Pemisahan tren dan derau menjadi dasar kehati-hatian ketika menilai keseimbangan dan menaksir parameter di Bab 14. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan tren dan derau menjadi dasar kehati-hatian ketika menilai keseimbangan dan menaksir parameter di Bab 14. <strong>Sumber:</strong> Kot (2001), Bab 1; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyesuaikan seluruh persamaan populasi hanya untuk mengejar satu titik data yang melenceng akibat galat pencacahan.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Menaksir Parameter Model dari Data Lapangan</h2></summary>

<p><strong>Catatan:</strong> Persamaan logistik, Lotka–Volterra, dan Schaefer baru berguna secara praktis setelah parameter seperti r, K, q, dan koefisien interaksi diisi angka dari pengukuran nyata. Bab ini membahas teknik penaksiran langsung yang dapat dijalankan dengan kalkulator maupun lembar kerja sederhana.</p>

<details>
<summary><h3>A. Linearisasi model logistik untuk menaksir r dan K</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengubah hubungan lengkung antara kepadatan dan laju per kapita menjadi garis lurus agar r dan K terbaca dari intersep dan kemiringan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk linear g(N) = (1/N)(dN/dt) = r − (r/K)N</li>
  <li>Identifikasi sumbu datar x = N dan sumbu tegak y = g</li>
  <li>Ekstraksi parameter: r = intersep a dan K = −a/b dari garis y = a + b·x</li>
  <li>Syarat tanda: intersep positif (a &gt; 0) dan kemiringan negatif (b &lt; 0)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Persamaan regresi linear sederhana berbentuk y = a + bx dengan x = N dan y = ΔN/(N·Δt). Hasil taksiran parameter adalah r̂ = a dan K̂ = −a/b (valid bila a &gt; 0 dan b &lt; 0).</p>

<h4>Rumus & prosedur</h4>
<p>Susun pasangan data (N_t, g_t), lakukan regresi garis lurus y = a + bx (dengan rata-rata titik tengah (N_t + N_{t+1})/2 bila selisih besar), lalu hitung r̂ = a dan K̂ = −a/b.</p>

<h4>Contoh & latihan</h4>
<p>Misalkan regresi dari lima periode menghasilkan garis y = 0,48 − 0,0012·N. Maka taksiran laju intrinsik ialah r̂ = 0,48 tahun⁻¹ dan daya dukung ialah K̂ = 0,48/0,0012 = 400 individu. Latihan: tafsirkan arti fisis bila kemiringan regresi justru positif (b &gt; 0).</p>

<h4>Batas Cakupan</h4>
<p>Subbab 14A (Linearisasi model logistik untuk menaksir r dan K) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menaksir Parameter Model dari Data Lapangan. Melanjutkan pengolahan kolom g_t dari Bab 13 dan menjadi metode dasar untuk model perikanan pada subbab 14B. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan pengolahan kolom g_t dari Bab 13 dan menjadi metode dasar untuk model perikanan pada subbab 14B. <strong>Sumber:</strong> Kot (2001), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai sumbu y berupa ΔN mentah alih-alih ΔN/N, yang membuat hubungan seharusnya berbentuk parabola tetapi dipaksa menjadi garis lurus.</p>

</details>

<details>
<summary><h3>B. Menaksir parameter model perikanan dari data upaya dan CPUE</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan regresi linear keseimbangan Schaefer pada data tangkapan dan hari melaut yang tersedia di catatan pelabuhan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan garis lurus CPUE terhadap upaya: U = a − bE</li>
  <li>Kaitan parameter: a = qK dan b = q²K/r</li>
  <li>Rumus langsung MSY = a²/(4b) dan E_MSY = a/(2b) tanpa perlu mengetahui q</li>
  <li>Kelemahan asumsi keseimbangan bila upaya berubah cepat dari tahun ke tahun</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada kondisi keseimbangan Schaefer, U = Y/E = qK − (q²K/r)E. Dengan memfitkan U = a − bE (b &gt; 0), nilai maksimum lestari dapat dihitung langsung melalui E_MSY = a/(2b) dan MSY = a²/(4b).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung kolom U_t = Y_t/E_t dari laporan tangkapan dan upaya tahunan. Regresikan U terhadap E untuk memperoleh a dan b, lalu substitusi ke rumus E_MSY dan MSY.</p>

<h4>Contoh & latihan</h4>
<p>Data tangkapan menghasilkan persamaan garis U = 6,0 − 0,02·E (U dalam ton/hari, E dalam hari melaut). Maka E_MSY = 6,0/(2×0,02) = 150 hari melaut dan MSY = 6,0²/(4×0,02) = 36/0,08 = 450 ton/tahun. Latihan: hitung nilai CPUE yang diharapkan saat upaya berada tepat di E_MSY.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 14B (Menaksir parameter model perikanan dari data upaya dan CPUE) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menaksir Parameter Model dari Data Lapangan. Mengoperasionalkan konsep teoretis Bab 11 langsung pada data historis perikanan pada kajian kasus Bab 19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Mengoperasionalkan konsep teoretis Bab 11 langsung pada data historis perikanan pada kajian kasus Bab 19. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), hlm. 256–272; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan besar terjadi ketika data berasal dari fase transisi penurunan stok cepat (bukan keseimbangan), yang membuat nilai MSY hasil regresi terlalu optimistis.</p>

</details>

<details>
<summary><h3>C. Taksiran parameter interaksi dari data eksperimen terpisah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan mengapa r dan K biasanya diukur melalui uji monokultur terlebih dahulu sebelum menaksir koefisien persaingan α dan β.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji monokultur (spesies sendiri) untuk mengunci nilai r₁, K₁, r₂, K₂</li>
  <li>Uji kultur campuran untuk menaksir efek tekan α₁₂ dan α₂₁</li>
  <li>Pemisahan gangguan: mengapa fitting semua parameter sekaligus rentan tumpang tindih</li>
  <li>Contoh desain percobaan sederhana dengan cawan laboratorium</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada model persaingan Lotka–Volterra, persamaan pertama dapat ditulis (1/N₁)(dN₁/dt) = r₁ − (r₁/K₁)N₁ − (r₁α₁₂/K₁)N₂. Bila r₁ dan K₁ sudah diketahui dari monokultur, maka α₁₂ = [K₁(1 − g₁/r₁) − N₁]/N₂.</p>

<h4>Rumus & prosedur</h4>
<p>Tentukan r₁ dan K₁ dari percobaan tanpa pesaing. Selanjutnya masukkan data kultur campuran (N₁, N₂, g₁) ke rumus isolasi α₁₂ dan ambil nilai rata-ratanya.</p>

<h4>Contoh & latihan</h4>
<p>Dari monokultur diketahui r₁ = 0,5 hari⁻¹ dan K₁ = 200 sel. Dalam kultur campuran saat N₁ = 80 dan N₂ = 100, laju per kapita terukur g₁ = 0,15 hari⁻¹. Maka α₁₂ = [200(1 − 0,15/0,5) − 80]/100 = [200(0,7) − 80]/100 = 60/100 = 0,6. Latihan: hitung ulang nilai α₁₂ apabila g₁ terukur 0,05 hari⁻¹.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 14C (Taksiran parameter interaksi dari data eksperimen terpisah) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menaksir Parameter Model dari Data Lapangan. Mengisi angka empiris ke model persaingan Bab 7 dan soal terpadu Bab 17. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Mengisi angka empiris ke model persaingan Bab 7 dan soal terpadu Bab 17. <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Kot (2001), Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mencoba menaksir enam parameter (r₁, r₂, K₁, K₂, α₁₂, α₂₁) hanya dari lima baris data campuran sehingga menghasilkan solusi tak unik.</p>

</details>

<details>
<summary><h3>D. Analisis residu dan ukuran kecocokan model</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menilai apakah garis atau kurva model benar-benar menangkap pola data atau menyembunyikan galat sistematis.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Definisi residu e_i = y_amati − y_model pada setiap waktu</li>
  <li>Pola residu baik (tersebar acak di sekitar nol) vs pola buruk (melengkung)</li>
  <li>Penggunaan galat mutlak rata-rata (MAE) dan akar rata-rata kuadrat (RMSE)</li>
  <li>Kapan residu melengkung menandakan perlunya model lain (misalnya efek Allee)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Galat prediksi dirumuskan e_i = N_i − N̂_i. RMSE = √[(1/n)Σ e_i²] memiliki satuan yang sama dengan populasi N, sedangkan MAE = (1/n)Σ |e_i| lebih tahan terhadap satu pencilan ekstrem.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung e_i untuk seluruh titik data, lalu periksa tanda (+/−) secara berurutan. Jika tanda residu membentuk pola '−, −, +, +, −, −', bentuk kurva model belum cocok.</p>

<h4>Contoh & latihan</h4>
<p>Model memprediksi populasi [100, 150, 220, 300] sedangkan pengamatan mencatat [104, 145, 225, 290]. Residu ialah [+4, −5, +5, −10], sehingga MAE = (4+5+5+10)/4 = 6,0 individu dan RMSE = √[(16+25+25+100)/4] = √41,5 ≈ 6,44 individu. Latihan: bandingkan MAE dan RMSE bila titik terakhir menjadi 270.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 14D (Analisis residu dan ukuran kecocokan model) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menaksir Parameter Model dari Data Lapangan. Menjadi tolok ukur verifikasi objektif sebelum model dipakai dalam simulasi kebijakan Bab 18–19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi tolok ukur verifikasi objektif sebelum model dipakai dalam simulasi kebijakan Bab 18–19. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah terpaku pada angka R² yang tinggi untuk data kumulatif yang selalu menanjak, padahal pola residu jelas melengkung.</p>

</details>

<details>
<summary><h3>E. Sensitivitas prediksi terhadap ketidakpastian parameter</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengukur seberapa jauh kesimpulan keseimbangan bergeser apabila nilai taksiran r atau K meleset ±10% sampai ±20%.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pengujian rentang (skenario pesimis, dasar, optimis)</li>
  <li>Dampak galat pada r dan K terhadap nilai MSY = rK/4</li>
  <li>Mengapa galat pada parameter ambang panen lebih berbahaya dari galat di daerah aman</li>
  <li>Penyajian keluaran model sebagai selang, bukan angka tunggal kaku</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika r memiliki galat relatif ε_r dan K memiliki galat relatif ε_K, maka untuk suku hasil kali rK/4 berlaku hampiran orde pertama ε_MSY ≈ ε_r + ε_K.</p>

<h4>Rumus & prosedur</h4>
<p>Jalankan perhitungan keseimbangan atau MSY tiga kali: pada nilai dasar (r, K), batas bawah (r_min, K_min), dan batas atas (r_max, K_max). Laporkan seluruh rentang hasil.</p>

<h4>Contoh & latihan</h4>
<p>Bila r = 0,5 ± 10% (0,45–0,55) dan K = 1.000 ± 10% (900–1.100), maka MSY dasar adalah 125 ton/tahun. Namun batas bawah ialah (0,45×900)/4 = 101,25 ton/tahun (−19%) dan batas atas ialah (0,55×1.100)/4 = 151,25 ton/tahun (+21%). Latihan: hitung rentang MSY apabila ketidakpastian K mencapai ±20%.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 14E (Sensitivitas prediksi terhadap ketidakpastian parameter) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Menaksir Parameter Model dari Data Lapangan. Prinsip pelaporan selang ketidakpastian ini diterapkan langsung pada rekomendasi kebijakan konservasi Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Prinsip pelaporan selang ketidakpastian ini diterapkan langsung pada rekomendasi kebijakan konservasi Bab 18. <strong>Sumber:</strong> Kot (2001), Bab 6; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan komunikasi yang sering muncul ialah menyerahkan satu angka MSY tepat hingga dua desimal seolah-olah tidak ada galat pengukuran.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Pemodelan Populasi</h2></summary>

<p><strong>Catatan:</strong> Model matematika yang tampak rapi tetap dapat menghasilkan keputusan fatal apabila melanggar asumsi dasar atau salah menafsirkan satuan dan domain. Bab ini mengkatalogkan kesalahan pemodelan paling sering beserta cara cepat mendeteksi dan memperbaikinya.</p>

<details>
<summary><h3>A. Ekstrapolasi model eksponensial melampaui batas lingkungan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali bahaya memproyeksikan kurva eksponensial jangka panjang tanpa memasukkan faktor keterbatasan daya dukung.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kapan model eksponensial sah (fase awal N ≪ K)</li>
  <li>Gejala ekstrapolasi tak masuk akal (kepadatan melebihi ruang fisik)</li>
  <li>Perbandingan ramalan eksponensial dan logistik pada t besar</li>
  <li>Cara menambahkan pemeriksaan ambang batas kepadatan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Rasio penyimpangan antara ramalan eksponensial N_eks(t) = N₀e^{rt} dan logistik N_log(t) membesar tajam ketika N_eks(t) mendekati 0,2K.</p>

<h4>Rumus & prosedur</h4>
<p>Selalu periksa rasio N/K sebelum meneruskan ramalan melampaui dua kali lipat populasi awal. Jika sumber daya terbatas, beralihlah ke model logistik (Bab 2).</p>

<h4>Contoh & latihan</h4>
<p>Koloni serangga dimulai dari N₀ = 50 ekor dengan r = 0,5 minggu⁻¹ dan daya dukung lahan K = 5.000 ekor. Pada minggu ke-4, N_eks = 50·e² ≈ 369 ekor (masih cukup dekat dengan logistik ≈ 346 ekor). Pada minggu ke-15, N_eks = 50·e^{7,5} ≈ 90.402 ekor (18× daya dukung!), sedangkan logistik mendekati 4.980 ekor. Latihan: tentukan minggu saat ramalan eksponensial mulai melampaui K.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 15A (Ekstrapolasi model eksponensial melampaui batas lingkungan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kesalahan Umum dalam Pemodelan Populasi. Menegaskan batas cakupan antara Buku 09 (pertumbuhan dasar) dan Buku 10 (populasi berdaya dukung). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menegaskan batas cakupan antara Buku 09 (pertumbuhan dasar) dan Buku 10 (populasi berdaya dukung). <strong>Sumber:</strong> Murray (2002), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan populer ialah menghitung angka pertumbuhan 10 tahun ke depan dengan rumus bunga majemuk padahal lahan atau pangan terbatas.</p>

</details>

<details>
<summary><h3>B. Mencampur satuan waktu, populasi, dan laju per kapita</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghilangkan galat dimensi yang sering tersembunyi di balik nilai numerik yang tampak wajar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kesalahan klasik: mencampur r tahunan dengan panen H bulanan</li>
  <li>Kesalahan konversi satuan persentase pertumbuhan majemuk ke laju kontinu r</li>
  <li>Uji homogenitas dimensi pada setiap suku penjumlahan dan pengurangan</li>
  <li>Daftar satuan baku untuk biomassa (ton, kg) dan cacah (individu, sel)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada dN/dt = rN(1 − N/K) − H, jika t dalam bulan maka r bersatuan bulan⁻¹, N dan K dalam individu, serta H dalam individu/bulan. Hubungan pertumbuhan tahunan g dengan laju kontinu adalah r = ln(1 + g).</p>

<h4>Rumus & prosedur</h4>
<p>Tuliskan satuan tepat di sebelah setiap angka sebelum menghitung. Bila muncul persentase tahunan 12%, gunakan r = ln(1,12) ≈ 0,1133 tahun⁻¹ (bukan 0,12 jika memakai fungsi eksponensial kontinu).</p>

<h4>Contoh & latihan</h4>
<p>Seorang analis memakai r = 0,6 tahun⁻¹ dengan K = 1.000 ton, tetapi memasukkan kuota bulanan H = 20 ton/bulan langsung sebagai H = 20. Ia menyimpulkan panen jauh di bawah MSY = 150 ton/tahun. Padahal panen tahunan sesungguhnya ialah 20×12 = 240 ton/tahun, melampaui MSY sebesar 90 ton/tahun. Latihan: periksa satuan pada model Schaefer bila q memakai jam melaut dan E memakai hari melaut.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 15B (Mencampur satuan waktu, populasi, dan laju per kapita) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kesalahan Umum dalam Pemodelan Populasi. Menerapkan disiplin audit dimensi yang sudah diperkenalkan sejak subbab 1E. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan disiplin audit dimensi yang sudah diperkenalkan sejak subbab 1E. <strong>Sumber:</strong> Kot (2001), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan satuan merupakan penyebab tunggal paling umum dari ketidaksesuaian angka di lembar kerja pengelola lapangan.</p>

</details>

<details>
<summary><h3>C. Mengabaikan ambang kepunahan (efek Allee) dan stok kecil</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan mengapa model logistik terlalu optimistis terhadap pemulihan spesies langka yang jumlahnya sudah merosot tajam.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Asumsi salah logistik: laju per kapita tertinggi saat populasi nyaris nol</li>
  <li>Realitas biologis: kesulitan mencari pasangan dan hilangnya pertahanan kelompok</li>
  <li>Peran model efek Allee (Bab 4) dalam mengidentifikasi ambang minimum A</li>
  <li>Risiko kepunahan acak ketika populasi kurang dari beberapa puluh individu</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada model logistik, lim_{N→0⁺} (1/N)(dN/dt) = r &gt; 0. Pada model Allee kuat, laju per kapita bernilai negatif untuk 0 &lt; N &lt; A sehingga populasi menyusut menuju nol bila berada di bawah ambang A.</p>

<h4>Rumus & prosedur</h4>
<p>Sebelum menyatakan suatu spesies langka 'akan pulih otomatis jika perburuan dihentikan', periksa apakah ada bukti efek Allee atau batas populasi minimum efektif (MVP).</p>

<h4>Contoh & latihan</h4>
<p>Spesies burung laut memiliki daya dukung K = 2.000 dan ambang Allee A = 200 ekor. Setelah badai, populasi tersisa 160 ekor. Model logistik memprediksi pemulihan cepat, tetapi model Allee memprediksi laju pertumbuhan negatif dan penurunan terus-menerus menuju kepunahan. Latihan: sebutkan dua intervensi lapangan untuk mengangkat populasi melewati ambang A.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 15C (Mengabaikan ambang kepunahan (efek Allee) dan stok kecil) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kesalahan Umum dalam Pemodelan Populasi. Merujuk langsung ke Bab 4 (Efek Allee) dan diteruskan ke evaluasi kebijakan konservasi di Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Merujuk langsung ke Bab 4 (Efek Allee) dan diteruskan ke evaluasi kebijakan konservasi di Bab 18. <strong>Sumber:</strong> Kot (2001), Bab 1; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan ini sering berakibat fatal pada kebijakan konservasi satwa endemik dengan koloni kecil.</p>

</details>

<details>
<summary><h3>D. Salah menafsirkan keseimbangan matematis sebagai kepastian mutlak</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengingatkan batas antara hasil model deterministik ideal dan kenyataan ekologi yang penuh guncangan lingkungan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Perbedaan kestabilan lokal (gangguan kecil) dan global (gangguan besar)</li>
  <li>Pengaruh variasi acak cuaca, wabah penyakit, dan perubahan habitat</li>
  <li>Arti 'titik keseimbangan dinamis' di alam (fluktuasi di sekitar N*)</li>
  <li>Pentingnya margin pengaman (buffer) dalam pengelolaan praktis</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika model memberi keseimbangan N*, pengamatan lapangan yang sehat biasanya berfluktuasi di selang N* ± σ akibat variasi lingkungan tahunan.</p>

<h4>Rumus & prosedur</h4>
<p>Selalu sertakan syarat batas: pada rentang gangguan berapa besar keseimbangan masih mampu pulih, dan sediakan penyangga keamanan (misalnya 20%–30% di bawah ambang kritis).</p>

<h4>Contoh & latihan</h4>
<p>Model kuota perikanan menyebut batas kritis H_max = MSY = 150 ton/tahun. Karena simpangan cuaca bisa menekan stok hingga 25%, mematok kuota tepat di 150 ton membuat risiko kolaps tinggi; praktik kehati-hatian mematok kuota di sekitar 105–120 ton/tahun. Latihan: jelaskan mengapa titik keseimbangan N* = 1.000 pada lahan penggembalaan jarang tepat bernilai 1.000 setiap bulan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 15D (Salah menafsirkan keseimbangan matematis sebagai kepastian mutlak) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kesalahan Umum dalam Pemodelan Populasi. Menjaga konsistensi batas cakupan terhadap analisis kestabilan formal cabang Persamaan Diferensial. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjaga konsistensi batas cakupan terhadap analisis kestabilan formal cabang Persamaan Diferensial. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Schaefer (1954; repr. 1991).</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan pengambil keputusan ialah menyangka meleset 5% dari N* berarti model gagal total, atau sebaliknya menganggap kuota di 99% MSY dijamin aman.</p>

</details>

<details>
<summary><h3>E. Mengabaikan umpan balik dan struktur interaksi antarspesies</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menunjukkan kegagalan model satu spesies ketika predator, kompetitor, atau penyakit ikut berubah seiring waktu.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bahaya menganggap laju kematian predator sebagai konstanta tetap</li>
  <li>Fenomena ledakan hama sekunder akibat pembasmian predator alami</li>
  <li>Kapan model satu spesies (Bab 2–4) harus ditingkatkan ke model dua spesies (Bab 6–8)</li>
  <li>Studi singkat tentang efek berantai trofik (trophic cascade)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Mengasumsikan predator konstan P = P₀ mengubah suku −αNP menjadi −(αP₀)N (seolah hanya mortalitas tetap), padahal secara nyata P ikut naik dan turun mengikuti ketersediaan N.</p>

<h4>Rumus & prosedur</h4>
<p>Sebelum menetapkan parameter mortalitas sebagai tetap, tanyakan: 'Apakah musuh alami atau pesaing utama juga berubah jumlahnya pada skala waktu yang sama?' Jika ya, gunakan model interaksi.</p>

<h4>Contoh & latihan</h4>
<p>Pengendalian hama tikus di kebun dilakukan dengan racun yang kebetulan membasmi burung hantu (predator). Karena r_tikus jauh lebih tinggi dari r_burung hantu, populasi tikus pulih jauh lebih cepat dan meledak melebihi jumlah semula. Latihan: rangkum perbedaan prediksi antara model logistik tunggal dan model predator–mangsa pada kasus tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 15E (Mengabaikan umpan balik dan struktur interaksi antarspesies) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kesalahan Umum dalam Pemodelan Populasi. Menghubungkan kegagalan model tunggal dengan kebutuhan model interaksi Bab 6–9. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan kegagalan model tunggal dengan kebutuhan model interaksi Bab 6–9. <strong>Sumber:</strong> Volterra (1926); Lotka (1925); Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan reduksionis ini sering memicu efek bumerang pada pertanian, kehutanan, maupun pengelolaan taman nasional.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Soal Cerita Pengelolaan Ternak dan Lahan Penggembalaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan persamaan logistik, daya dukung musiman, pemanenan tetap, dan pemanenan proporsional dalam rangkaian soal cerita terapan pengelolaan padang penggembalaan serta peternakan semi-intensif.</p>

<details>
<summary><h3>A. Menentukan kapasitas tampung ternak dari produktivitas rumput</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerjemahkan hasil produksi hijauan lahan menjadi batas daya dukung K ternak tanpa merusak akar rumput.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Konversi laju produksi hijauan tahunan (ton bahan kering/ha) ke satuan ternak</li>
  <li>Faktor sisa wajib (residu vegetasi 30%–40%) agar rumput tetap beregenerasi</li>
  <li>Pemisahan antara kebutuhan pakan pemeliharaan dan produksi</li>
  <li>Validasi satuan luas (hektare) dan satuan ternak (ST)</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika lahan seluas A ha menghasilkan P ton bahan kering/ha/tahun, fraksi layak makan adalah f (misalnya 0,65), dan satu satuan ternak (ST) membutuhkan C ton/tahun, maka daya dukung kasar ialah K = (A·P·f)/C.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung total produksi pakan lestari, bagi dengan kebutuhan tahunan per ekor, lalu bulatkan ke bawah agar tetap berada pada batas konservatif.</p>

<h4>Contoh & latihan</h4>
<p>Lahan penggembalaan 120 ha menghasilkan 4,0 ton bahan kering/ha/tahun dengan fraksi layak makan f = 0,60. Setiap ekor sapi dewasa (1 ST) memerlukan 3,6 ton/tahun. Maka K = (120×4,0×0,60)/3,6 = 288/3,6 = 80 ekor sapi. Latihan: hitung K baru bila rotasi padang meningkatkan produksi menjadi 4,5 ton/ha/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 16A (Menentukan kapasitas tampung ternak dari produktivitas rumput) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Cerita Pengelolaan Ternak dan Lahan Penggembalaan. Mengisi nilai K secara realistis ke model logistik dan pemanenan di subbab 16B–16E. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Mengisi nilai K secara realistis ke model logistik dan pemanenan di subbab 16B–16E. <strong>Sumber:</strong> Kot (2001), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai fraksi f = 1,0 (seluruh rumput dianggap habis dimakan), yang menyebabkan erosi tanah dan penurunan K drastis tahun berikutnya.</p>

</details>

<details>
<summary><h3>B. Jadwal jual ternak tahunan dengan kuota tetap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyelesaikan soal cerita penentuan batas penjualan sapi tahunan yang masih mempertahankan kawanan stabil.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pemodelan pertumbuhan kawanan logistik r dan K</li>
  <li>Evaluasi kuota jual tahunan H terhadap batas H_max = rK/4</li>
  <li>Penentuan dua keseimbangan populasi akibat kuota H &lt; rK/4</li>
  <li>Peringatan terhadap keseimbangan bawah yang rentan jatuh</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Keseimbangan memenuhi N*² − K·N* + (HK/r) = 0 dengan solusi N* = [K ± √(K² − 4HK/r)]/2.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung terlebih dahulu batas maksimum rK/4. Jika H ≤ rK/4, cari kedua akar N*_atas dan N*_bawah lalu nyatakan syarat agar kawanan tidak turun di bawah N*_bawah.</p>

<h4>Contoh & latihan</h4>
<p>Peternakan memiliki r = 0,4 tahun⁻¹, K = 100 ekor, dan berencana menjual H = 8 ekor/tahun. Batas maksimum adalah rK/4 = 10 ekor/tahun (aman). Persamaan N*² − 100N* + 2.000 = 0 memberi akar N* = 50 ± √500 ≈ 50 ± 22,36, yaitu N*_bawah ≈ 27,6 ekor dan N*_atas ≈ 72,4 ekor. Jadi kawanan aman selama ukuran awal ≥ 28 ekor. Latihan: hitung apa yang terjadi bila target penjualan dinaikkan menjadi 12 ekor/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 16B (Jadwal jual ternak tahunan dengan kuota tetap) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Cerita Pengelolaan Ternak dan Lahan Penggembalaan. Aplikasi langsung model kuota tetap Bab 10 dalam konteks peternakan rakyat. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi langsung model kuota tetap Bab 10 dalam konteks peternakan rakyat. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengira batas aman cukup dengan membandingkan H terhadap jumlah anak lahir saat N = 100 tanpa memakai titik puncak parabola N = K/2.</p>

</details>

<details>
<summary><h3>C. Strategi afkir proporsional per tahun</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan pemanenan proporsional hN pada kawanan ternak untuk menjaga ukuran stabil sambil menjamin fleksibilitas saat kemarau.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Persamaan pertumbuhan dengan rasio jual tahunan h (fraksi dari stok)</li>
  <li>Keseimbangan tunggal positif N* = K(1 − h/r)</li>
  <li>Penentuan rasio jual optimal h* = r/2 yang memberi panen maksimum</li>
  <li>Perbandingan stabilitas kawanan dibanding strategi kuota tetap</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dengan laju afkir proporsional h (tahun⁻¹), persamaan menjadi dN/dt = rN(1 − N/K) − hN. Keseimbangan positif berada di N* = K(1 − h/r) dengan hasil tahunan Y = hK(1 − h/r).</p>

<h4>Rumus & prosedur</h4>
<p>Gunakan h* = r/2 untuk memaksimalkan penjualan jangka panjang. Jika tujuan peternak juga menjaga kepadatan induk di atas 0,6K, pilih h ≤ 0,4r.</p>

<h4>Contoh & latihan</h4>
<p>Pada kawanan r = 0,4 tahun⁻¹ dan K = 100 ekor, laju jual optimal adalah h* = 0,2 tahun⁻¹ (jual 20% populasi per tahun), memberi keseimbangan N* = 50 ekor dan hasil Y = 10 ekor/tahun. Jika peternak menjual 16% per tahun (h = 0,16), keseimbangan naik menjadi 60 ekor dengan hasil 9,6 ekor/tahun. Latihan: bandingkan hasil dan ukuran kawanan saat musim kemarau menurunkan r menjadi 0,25.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 16C (Strategi afkir proporsional per tahun) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Cerita Pengelolaan Ternak dan Lahan Penggembalaan. Menerapkan konsep hasil lestari Bab 11 tanpa memerlukan koefisien tangkapabilita laut q. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan konsep hasil lestari Bab 11 tanpa memerlukan koefisien tangkapabilita laut q. <strong>Sumber:</strong> Schaefer (1954; repr. 1991); Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah tetap memotong 20 ekor pada tahun ketika kawanan turun menjadi 60 ekor, yang berarti mengubah aturan proporsional menjadi kuota tetap berbahaya.</p>

</details>

<details>
<summary><h3>D. Dampak kemarau musiman terhadap daya dukung K(t)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis kasus padang rumput yang mengalami penurunan daya dukung tajam selama musim kemarau berkepanjangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Representasi dua musim: K_hujan dan K_kemarau (K_kemarau &lt; K_hujan)</li>
  <li>Mengapa laju pertumbuhan berubah menjadi negatif saat N &gt; K_kemarau</li>
  <li>Strategi pakan cadangan atau penjualan darurat sebelum puncak kemarau</li>
  <li>Estimasi kehilangan bobot bila stok tidak disesuaikan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Selama musim kemarau dengan K_kemarau &lt; N, faktor (1 − N/K_kemarau) bernilai negatif sehingga dN/dt &lt; 0 tanpa ada penambahan pakan dari luar.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan ukuran kawanan akhir musim hujan N_awal terhadap K_kemarau. Hitung selisih N_awal − K_kemarau sebagai dasar kebutuhan pakan simpanan (silase/jerami) atau pengurangan ternak.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah lahan memiliki K_hujan = 100 ekor tetapi K_kemarau = 60 ekor. Jika peternak mempertahankan 80 ekor dengan r = 0,4 tahun⁻¹ saat kemarau masuk, laju awal adalah dN/dt = 0,4×80×(1 − 80/60) = −10,67 ekor/tahun. Untuk menghindari stres lahan, 20 ekor perlu dipindah/dijual atau diberi pakan tambahan. Latihan: hitung defisit pakan selama 4 bulan bila kebutuhan per ekor 3,6 ton/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 16D (Dampak kemarau musiman terhadap daya dukung K(t)) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Cerita Pengelolaan Ternak dan Lahan Penggembalaan. Menunjukkan peran parameter K berubah terhadap waktu sebagai perluasan praktis dari Bab 2. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan peran parameter K berubah terhadap waktu sebagai perluasan praktis dari Bab 2. <strong>Sumber:</strong> Murray (2002), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memelihara jumlah ternak maksimum musim hujan sepanjang tahun dengan harapan hujan datang tepat waktu.</p>

</details>

<details>
<summary><h3>E. Soal terpadu pembagian jatah lahan penggembalaan bersama</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memodelkan tragedi milik bersama (tragedy of the commons) ketika beberapa peternak memakai satu padang rumput yang sama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Model gabungan: N_total = N₁ + N₂ dan tekanan terhadap K bersama</li>
  <li>Insentif individu untuk menambah ternak vs kerugian kolektif penurunan rumput</li>
  <li>Perbandingan hasil akses terbuka terhadap pengelolaan koperasi optimal</li>
  <li>Perhitungan batas kuota kepemilikan ternak per anggota</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada lahan milik bersama dengan daya dukung K dan nilai tambah per ternak yang turun seiring kepadatan, total populasi akses terbuka cenderung mendorong nilai bersih mendekati nol sementara laba kolektif mencapai puncak pada kepadatan lebih rendah.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung total batas optimal N*_koperasi terlebih dahulu, lalu bagi secara proporsional kepada anggota berdasarkan aturan kesepakatan bersama.</p>

<h4>Contoh & latihan</h4>
<p>Dua peternak berbagi lahan berdaya dukung K = 100 ekor dengan kurva nilai bersih total V(N) = 2N(1 − N/100) (dalam juta rupiah). Total nilai maksimum tercapai pada N = 50 ekor (V = 50 juta, masing-masing 25 juta dengan 25 ekor). Jika salah satu menambah ternak hingga total 80 ekor, V turun menjadi 32 juta meskipun jumlah ternak bertambah. Latihan: hitung V total bila jumlah ternak didorong sampai 95 ekor.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 16E (Soal terpadu pembagian jatah lahan penggembalaan bersama) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Cerita Pengelolaan Ternak dan Lahan Penggembalaan. Menyiapkan intuisi sosial–ekonomi yang juga mendasari masalah akses terbuka perikanan di Bab 19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi sosial–ekonomi yang juga mendasari masalah akses terbuka perikanan di Bab 19. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan klasik ialah menilai keberhasilan koperasi dari total jumlah ternak yang merumput alih-alih dari produktivitas dan pendapatan bersih per hektare.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Soal Terpadu Persaingan dan Mutualisme Terapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan model persaingan Lotka–Volterra (Bab 7) dan mutualisme (Bab 8) ke dalam soal terpadu ekologi pertanian, mikrobiologi pangan, serta restorasi ekosistem.</p>

<details>
<summary><h3>A. Uji syarat koeksistensi dua gulma di lahan tanaman pangan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan ketidaksamaan persaingan untuk memprediksi apakah satu spesies gulma akan menyingkirkan yang lain atau hidup berdampingan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pengelompokan empat kasus hasil persaingan Lotka–Volterra</li>
  <li>Pemeriksaan rasio daya dukung K₁/α₁₂ terhadap K₂ dan K₂/α₂₁ terhadap K₁</li>
  <li>Menghitung posisi keseimbangan koeksistensi (N₁*, N₂*)</li>
  <li>Strategi pengendalian lahan untuk menggeser keseimbangan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Syarat koeksistensi stabil pada model persaingan Lotka–Volterra adalah K₁/α₁₂ &gt; K₂ dan K₂/α₂₁ &gt; K₁ (persaingan intraspesies lebih kuat dari interspesies).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung nilai banding K₁/α₁₂ vs K₂ serta K₂/α₂₁ vs K₁. Jika keduanya bertanda '&gt;', selesaikan sistem linear N₁* + α₁₂N₂* = K₁ dan α₂₁N₁* + N₂* = K₂.</p>

<h4>Contoh & latihan</h4>
<p>Gulma A memiliki K₁ = 500, α₁₂ = 0,8 dan gulma B memiliki K₂ = 400, α₂₁ = 0,5. Cek: K₁/α₁₂ = 625 &gt; 400 dan K₂/α₂₁ = 800 &gt; 500, sehingga keduanya koeksistensi. Penyelesaian linear menghasilkan N₁* = (500 − 0,8×400)/(1 − 0,4) = 180/0,6 = 300 dan N₂* = 400 − 0,5×300 = 250. Latihan: tentukan pemenang jika α₁₂ meningkat menjadi 1,5.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 17A (Uji syarat koeksistensi dua gulma di lahan tanaman pangan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Terpadu Persaingan dan Mutualisme Terapan. Menerapkan langsung hasil analitis Bab 7 pada masalah agronomi praktis. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan langsung hasil analitis Bab 7 pada masalah agronomi praktis. <strong>Sumber:</strong> Kot (2001), Bab 7; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menukar posisi α₁₂ dan α₂₁ saat membandingkan dengan K₁ dan K₂.</p>

</details>

<details>
<summary><h3>B. Dominasi kompetitif dan dampak kondisi awal (bistabilitas)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis situasi ketika pemenang persaingan ditentukan sepenuhnya oleh spesies mana yang lebih dulu mendominasi lahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Syarat bistabilitas: K₁/α₁₂ &lt; K₂ dan K₂/α₂₁ &lt; K₁</li>
  <li>Arti titik keseimbangan koeksistensi sebagai batas pemisah</li>
  <li>Pentingnya waktu tanam lebih awal (priority effect)</li>
  <li>Tindakan penyiangan awal untuk menggeser kondisi awal melewati batas</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada kasus bistabilitas (α₁₂α₂₁ &gt; 1 dengan kedua ketidaksamaan '&lt;'), titik interior (N₁*, N₂*) tetap ada tetapi tidak stabil; sistem menuju (K₁, 0) atau (0, K₂) bergantung pada posisi awal.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan K₁/α₁₂ vs K₂ dan K₂/α₂₁ vs K₁. Apabila kedua tanda ialah '&lt;', hitung (N₁*, N₂*) sebagai penanda posisi separatriks kasar.</p>

<h4>Contoh & latihan</h4>
<p>Dua kultivar mikroba memiliki K₁ = K₂ = 100 dengan α₁₂ = α₂₁ = 1,25. Karena 100/1,25 = 80 &lt; 100 di kedua arah, muncul bistabilitas. Titik potong interior ialah (44,4; 44,4). Jika kultur 1 dimulai pada 60 dan kultur 2 pada 30, kultur 1 memenangkan wadah. Latihan: tafsirkan apa yang terjadi pada kultur yang sama bila ditanam dalam perbandingan 50 : 50.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 17B (Dominasi kompetitif dan dampak kondisi awal (bistabilitas)) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Terpadu Persaingan dan Mutualisme Terapan. Membantu pembaca bersiap memahami diagram separatriks pada Buku 11 (Medan Arah dan Isoklin). Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Membantu pembaca bersiap memahami diagram separatriks pada Buku 11 (Medan Arah dan Isoklin). <strong>Sumber:</strong> Edelstein-Keshet (2005), Bab 6; Murray (2002), Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan klasik ialah melihat adanya solusi positif (44,4; 44,4) lalu langsung menyimpulkan kedua spesies hidup rukun selamanya.</p>

</details>

<details>
<summary><h3>C. Tumpang sari polong-polongan dan tanaman serealia (mutualisme)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung peningkatan daya dukung efektif ketika bakteri penambat nitrogen di akar polong-polongan membantu tanaman pangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Parameter mutualisme positif β₁₂ dan β₂₁ dengan batas jenuh</li>
  <li>Mengapa model mutualisme linear tanpa batas memicu ledakan tak terhingga</li>
  <li>Keseimbangan positif pada model mutualisme berdaya dukung kuat (β₁₂β₂₁ &lt; 1)</li>
  <li>Perbandingan total hasil tumpang sari vs monokultur</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada model mutualisme Lotka–Volterra sederhana, dN₁/dt = r₁N₁(1 − (N₁ − β₁₂N₂)/K₁) dan dN₂/dt = r₂N₂(1 − (N₂ − β₂₁N₁)/K₂). Keseimbangan positif terbatas ada jika β₁₂β₂₁ &lt; 1.</p>

<h4>Rumus & prosedur</h4>
<p>Periksa syarat β₁₂β₂₁ &lt; 1. Bila terpenuhi, selesaikan N₁* = (K₁ + β₁₂K₂)/(1 − β₁₂β₂₁) dan N₂* = (K₂ + β₂₁K₁)/(1 − β₁₂β₂₁), lalu bandingkan terhadap K₁ dan K₂.</p>

<h4>Contoh & latihan</h4>
<p>Lahan mampu menopang monokultur jagung K₁ = 100 dan kacang K₂ = 80. Karena saling menguntungkan, β₁₂ = 0,4 dan β₂₁ = 0,25 (hasil kali 0,1 &lt; 1). Keseimbangan gabungan memberi N₁* = (100 + 32)/0,9 = 146,7 dan N₂* = (80 + 25)/0,9 = 116,7. Latihan: cek apa yang terjadi pada persamaan bila β₁₂ = 1,2 dan β₂₁ = 1,0.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 17C (Tumpang sari polong-polongan dan tanaman serealia (mutualisme)) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Terpadu Persaingan dan Mutualisme Terapan. Menerapkan pembatasan realistis model mutualisme Bab 8 pada desain pertanian berkelanjutan. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan pembatasan realistis model mutualisme Bab 8 pada desain pertanian berkelanjutan. <strong>Sumber:</strong> Kot (2001), Bab 7; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan populer ialah memakai mutualisme linear tanpa batas jenuh ketika efek saling menguntungkan sangat besar sehingga model menghasilkan populasi tak terhingga.</p>

</details>

<details>
<summary><h3>D. Pemulihan ekosistem yang melibatkan penyerbuk dan tumbuhan berbunga</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengukur kerentanan hubungan mutualisme wajib ketika salah satu pihak berkurang akibat pestisida atau alih fungsi lahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pembedaan mutualisme fakultatif (bisa hidup sendiri) dan obligat (wajib)</li>
  <li>Efek berantai: jatuhnya populasi penyerbuk menarik turun K tumbuhan</li>
  <li>Ambang minimum restorasi agar kedua pihak saling menguatkan kembali</li>
  <li>Perbandingan menanam bunga saja vs memulihkan bunga dan sarang lebah</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada mutualisme fakultatif, nilai K₁, K₂ tetap positif meski pasangan absen. Pada mutualisme obligat, ketiadaan pasangan membuat laju pertumbuhan intrinsik bernilai negatif.</p>

<h4>Rumus & prosedur</h4>
<p>Identifikasi jenis ketergantungan terlebih dahulu. Selanjutnya evaluasi apakah intervensi menaikkan populasi awal kedua spesies melampaui ambang pemulihan.</p>

<h4>Contoh & latihan</h4>
<p>Tumbuhan berbunga dan lebah penyerbuk mengalami mutualisme kuat: daya dukung bunga naik 50% ketika lebah berlimpah, tetapi jatuh ke ambang kritis ketika koloni lebah hilang 80%. Program restorasi terpadu menanam koridor bunga sambil melindungi sarang alami terbukti mengembalikan kedua populasi lebih cepat daripada penanaman tunggal. Latihan: tuliskan sistem dua persamaan sederhana untuk model penyerbuk fakultatif.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 17D (Pemulihan ekosistem yang melibatkan penyerbuk dan tumbuhan berbunga) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Terpadu Persaingan dan Mutualisme Terapan. Memadukan konsep Bab 8 (Mutualisme) dengan kebijakan konservasi pada Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Memadukan konsep Bab 8 (Mutualisme) dengan kebijakan konservasi pada Bab 18. <strong>Sumber:</strong> Murray (2002), Bab 3; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan program restorasi sering terjadi ketika pengelola hanya menanam satu spesies tanpa mengembalikan mitra mutualismenya.</p>

</details>

<details>
<summary><h3>E. Evaluasi sensitivitas pada koefisien interaksi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguji seberapa dekat suatu sistem persaingan atau mutualisme terhadap batas pergeseran kasus (misalnya dari koeksistensi menjadi tersingkir).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menghitung jarak keamanan terhadap nilai kritis α_kritis = K₁/K₂</li>
  <li>Mengidentifikasi parameter mana yang paling menentukan pemenang</li>
  <li>Interpretasi perubahan iklim terhadap laju r dan daya dukung K</li>
  <li>Ringkasan format tabel untuk pelaporan studi perbandingan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Margin keamanan koeksistensi spesies 1 didefinisikan sebagai Δα₁ = (K₁/K₂) − α₁₂. Semakin kecil Δα₁, semakin rentan spesies 2 menyingkirkan spesies 1 akibat gangguan kecil.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung margin Δα₁ dan Δα₂ serta catat persentase perubahan yang diperlukan untuk mengubah tanda ketidaksamaan koeksistensi.</p>

<h4>Contoh & latihan</h4>
<p>Pada soal gulma subbab 17A (K₁ = 500, K₂ = 400, α₁₂ = 0,8, α₂₁ = 0,5), nilai kritis α₁₂ ialah K₁/K₂ = 1,25 dan α₂₁ ialah K₂/K₁ = 0,80. Marginnya adalah Δα₁ = 0,45 (naik 56%) dan Δα₂ = 0,30 (naik 60%), artinya koeksistensi cukup kokoh. Latihan: hitung margin serupa jika kekeringan menurunkan K₁ menjadi 360.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 17E (Evaluasi sensitivitas pada koefisien interaksi) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Soal Terpadu Persaingan dan Mutualisme Terapan. Menjadi jembatan kuantitatif menuju penentuan kebijakan pengelolaan di Bab 18. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi jembatan kuantitatif menuju penentuan kebijakan pengelolaan di Bab 18. <strong>Sumber:</strong> Kot (2001), Bab 7; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah hanya menyebut hasil 'koeksistensi' tanpa menyebutkan seberapa dekat sistem dengan ambang kepunahan salah satu spesies.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Model Populasi dan Kebijakan Konservasi</h2></summary>

<p><strong>Catatan:</strong> Model matematika berfungsi paling baik ketika membantu penentu kebijakan menetapkan kawasan lindung, target pemulihan satwa terancam, dan batas panen tahunan yang terukur. Bab ini merangkum penerjemahan keluaran model menjadi instrumen regulasi yang transparan.</p>

<details>
<summary><h3>A. Menetapkan populasi minimum layak (MVP) dari ambang model</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan batas bawah cacah individu untuk menghindari perangkap efek Allee dan kepunahan acak pada satwa terancam.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pembedaan ambang Allee deterministik (A) dari populasi minimum layak (MVP)</li>
  <li>Penggunaan faktor pengaman di atas ambang A untuk meredam gangguan acak</li>
  <li>Evaluasi status zona bahaya (merah, kuning, hijau) berdasar rasio N/K</li>
  <li>Kapan translokasi individu diperlukan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Jika model menunjukkan ambang Allee A, patokan operasional sering ditetapkan sebagai MVP ≥ k·A (dengan k faktor pengaman, umumnya bergantung pada besarnya fluktuasi tahunan) agar populasi tetap berada jauh di wilayah pertumbuhan positif.</p>

<h4>Rumus & prosedur</h4>
<p>Petakan posisi sensus aktual N_aktual terhadap tiga patokan: A (batas krisis), B_MSY atau K/2 (batas produksi), dan K (daya dukung alami). Tentukan kategori tindakan sesuai zona.</p>

<h4>Contoh & latihan</h4>
<p>Satwa endemik pulau memiliki K = 1.000 ekor dan ambang Allee A = 120 ekor. Dengan faktor pengaman konservatif k = 2,5, target minimum layak ditetapkan MVP = 300 ekor. Jika sensus saat ini mencatat 210 ekor, status berada di zona kuning (di atas A tetapi di bawah MVP), sehingga prioritasnya adalah perlindungan habitat dan pemantauan ketat. Latihan: usulkan batas zona hijau bila target konservasi ialah 0,6K.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 18A (Menetapkan populasi minimum layak (MVP) dari ambang model) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dan Kebijakan Konservasi. Menerapkan konsep efek Allee Bab 4 dan prinsip ketidakpastian Bab 14–15. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan konsep efek Allee Bab 4 dan prinsip ketidakpastian Bab 14–15. <strong>Sumber:</strong> Kot (2001), Bab 1; Brauer & Castillo-Chavez (2012), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menetapkan target konservasi hanya sedikit di atas ambang A (misalnya 125 ekor saat A = 120), yang membuat satu musim kering cukup memicu kepunahan.</p>

</details>

<details>
<summary><h3>B. Menghitung waktu pemulihan spesies terancam di bawah perlindungan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menaksir berapa tahun yang diperlukan suatu populasi untuk bangkit dari tingkat kritis ke target aman setelah gangguan dihentikan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Penggunaan rumus waktu tempuh model logistik t = (1/r)·ln[(N_target(K−N₀))/(N₀(K−N_target))]</li>
  <li>Dampak besar nilai laju pertumbuhan r terhadap durasi pemulihan</li>
  <li>Mengapa mamalia besar (r kecil) butuh dekade sementara ikan kecil butuh tahun</li>
  <li>Pengaruh perlindungan habitat dalam menaikkan K dan mempercepat pemulihan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Waktu pemulihan logistik dari N₀ ke N_target (dengan 0 &lt; N₀ &lt; N_target &lt; K) diberikan oleh T_pulih = (1/r)·ln([N_target/(K − N_target)] / [N₀/(K − N₀)]).</p>

<h4>Rumus & prosedur</h4>
<p>Substitusikan nilai r, K, N₀, dan N_target ke rumus T_pulih. Uji sensitivitas dengan menghitung ulang menggunakan r yang 20% lebih kecil untuk skenario hati-hati.</p>

<h4>Contoh & latihan</h4>
<p>Spesies mamalia laut pulih dari N₀ = 100 menuju target N_target = 500 ekor dengan K = 1.000 dan r = 0,10 tahun⁻¹. Maka rasio peluang ialah (500/500)/(100/900) = 9, sehingga T_pulih = (1/0,10)·ln(9) ≈ 10×2,197 = 22,0 tahun. Jika r meleset menjadi 0,08 tahun⁻¹, durasi melonjak menjadi 27,5 tahun. Latihan: hitung T_pulih untuk populasi ikan dengan r = 0,50 tahun⁻¹.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 18B (Menghitung waktu pemulihan spesies terancam di bawah perlindungan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dan Kebijakan Konservasi. Memakai solusi tertutup model logistik Bab 2 untuk perencanaan anggaran konservasi jangka panjang. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Memakai solusi tertutup model logistik Bab 2 untuk perencanaan anggaran konservasi jangka panjang. <strong>Sumber:</strong> Murray (2002), Bab 1; Kot (2001), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan pengambil kebijakan ialah mengharapkan hasil pemulihan dalam 2–3 tahun untuk spesies berumur panjang dengan laju r rendah.</p>

</details>

<details>
<summary><h3>C. Dampak ukuran kawasan lindung (no-take reserve) terhadap stok</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memodelkan bagaimana penutupan sebagian wilayah menjadi zona inti lindung memasok individu ke zona pemanfaatan di luarnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pembagian ruang sederhana: fraksi lindung f dan fraksi tangkap 1 − f</li>
  <li>Efek luberan (spillover) melalui arus perpindahan keluar zona inti</li>
  <li>Peran kawasan lindung sebagai asuransi terhadap kelebihan tangkap</li>
  <li>Keseimbangan antara kebutuhan konservasi dan mata pencaharian lokal</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada model dua petak sederhana, zona lindung seluas f·K berfungsi sebagai sumber (source) yang mengirim aliran individu proporsional m·(B_lindung − B_luar) ke zona tangkap.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi manfaat kawasan lindung dengan membandingkan total biomassa dan hasil tangkap jangka panjang sebelum dan sesudah penetapan fraksi f (misalnya 20%–30% luas habitat).</p>

<h4>Contoh & latihan</h4>
<p>Jika 30% habitat perairan pesisir ditutup sebagai zona inti tanpa penangkapan, stok ikan dewasa terlindungi dan dapat mencapai kepadatan mendekati K di dalam zona inti. Luberan larva dan individu dewasa ke 70% area tersisa menjaga tangkapan tetap stabil meski upaya di area terbuka tinggi. Latihan: jelaskan risiko jika fraksi lindung terlalu kecil (misalnya 2%) dibanding ukuran jelajah ikan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 18C (Dampak ukuran kawasan lindung (no-take reserve) terhadap stok) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dan Kebijakan Konservasi. Menerapkan konsep migrasi sumber–rosot yang diperkenalkan sejak subbab 1C. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan konsep migrasi sumber–rosot yang diperkenalkan sejak subbab 1C. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Kot (2001), Bab 19.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap kawasan lindung selalu mengurangi hasil tangkap total sebesar persentase luas yang ditutup, mengabaikan efek luberan dan perlindungan induk.</p>

</details>

<details>
<summary><h3>D. Pengelolaan adaptif dengan aturan kontrol panen</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang kebijakan tangkap yang otomatis melambat ketika stok mendekati ambang bahaya tanpa menunggu revisi undang-undang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bentuk kurva aturan kontrol panen (Harvest Control Rule / HCR)</li>
  <li>Tiga titik patokan: B_lim (tutup tangkap), B_target (laju normal), dan r_max</li>
  <li>Kelebihan HCR berjenjang dibanding kuota tetap kaku</li>
  <li>Siklus tahunan: pantau sensus → perbarui parameter → sesuaikan kuota</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Aturan kontrol panen linear menetapkan laju panen h(B) = 0 jika B ≤ B_lim, naik linear dari 0 ke h_target untuk B_lim &lt; B &lt; B_target, dan konstan h_target bila B ≥ B_target.</p>

<h4>Rumus & prosedur</h4>
<p>Tetapkan B_lim (misalnya 0,2K) dan B_target (misalnya 0,5K), kemudian hitung h(B) menggunakan interpolasi garis lurus di antara kedua titik tersebut.</p>

<h4>Contoh & latihan</h4>
<p>Perikanan menetapkan B_lim = 400 ton, B_target = 1.000 ton, dan h_target = 0,25 tahun⁻¹. Jika survei tahun ini mencatat stok B = 700 ton (tepat di tengah antara 400 dan 1.000), maka laju panen otomatis ialah h = 0,25×(700−400)/(1.000−400) = 0,125 tahun⁻¹, sehingga kuota tahunan adalah 0,125×700 = 87,5 ton. Latihan: hitung kuota otomatis jika B naik menjadi 1.200 ton.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 18D (Pengelolaan adaptif dengan aturan kontrol panen) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dan Kebijakan Konservasi. Menjadi solusi operasional terhadap kelemahan kuota tetap yang dibedah pada Bab 10 dan Bab 11F. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menjadi solusi operasional terhadap kelemahan kuota tetap yang dibedah pada Bab 10 dan Bab 11F. <strong>Sumber:</strong> Schaefer (1954; repr. 1991); Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan implementasi terjadi ketika indikator B_lim hanya menjadi catatan laporan tanpa kewajiban hukum untuk memangkas laju tangkap.</p>

</details>

<details>
<summary><h3>E. Menyusun ringkasan model untuk pemangku kepentingan non-teknis</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerjemahkan persamaan, grafik, dan batas ketidakpastian menjadi rekomendasi kebijakan yang jelas dan dapat dipertanggungjawabkan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Struktur laporan singkat: status stok, pilihan skenario, risiko, dan rekomendasi</li>
  <li>Penggunaan grafik perbandingan dua skenario dibanding halaman penuh persamaan</li>
  <li>Pengungkapan asumsi utama dan data yang masih kurang</li>
  <li>Menghindari jargon teknis yang menghambat keputusan lapangan</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Komunikasi kebijakan efektif menyajikan tiga angka utama secara konsisten: (1) status saat ini terhadap target (N/N_target), (2) rentang hasil aman (Y_min–Y_max), dan (3) perkiraan waktu pemulihan (T_pulih).</p>

<h4>Rumus & prosedur</h4>
<p>Susun satu tabel perbandingan berisi minimal tiga opsi (tetap seperti biasa, penyesuaian sedang, konservasi ketat) lengkap dengan dampak jangka pendek (1 tahun) dan jangka panjang (10 tahun).</p>

<h4>Contoh & latihan</h4>
<p>Dalam rapat dewan perikanan, alih-alih menampilkan dB/dt = 0,6B(1 − B/2.000) − qEB, pemodel menyajikan tabel: 'Jika upaya dipertahankan 220 hari, stok jatuh ke 533 ton dalam 5 tahun; jika dikurangi ke 135 hari, stok pulih ke 1.100 ton dengan laba naik 40%.' Latihan: ringkas hasil soal ternak Bab 16 menjadi tiga kalimat keputusan untuk peternak.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 18E (Menyusun ringkasan model untuk pemangku kepentingan non-teknis) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Model Populasi dan Kebijakan Konservasi. Mempersiapkan kerangka pelaporan menyeluruh untuk Kajian Kasus Terpadu di Bab 19. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Mempersiapkan kerangka pelaporan menyeluruh untuk Kajian Kasus Terpadu di Bab 19. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Edelstein-Keshet (2005), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membanjiri rapat keputusan dengan derivasi aljabar sehingga rekomendasi inti justru tenggelam.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Terpadu Penangkapan Ikan Berlebih</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menggabungkan seluruh perangkat buku—neraca populasi, model logistik, pemanenan Schaefer, pembacaan tabel waktu, penaksiran parameter dari CPUE, serta aturan kebijakan adaptif—dalam satu kajian kasus penangkapan ikan berlebih yang utuh dari data mentah hingga rencana pemulihan.</p>

<details>
<summary><h3>A. Kronologi data tangkapan dan upaya armada</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menelaah deret waktu 10 tahun tangkapan (Y) dan upaya melaut (E) untuk mendeteksi gejala awal kelebihan tangkap.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pembacaan kolom tahun, jumlah hari melaut E, hasil tangkap Y, dan CPUE</li>
  <li>Identifikasi fase ekspansi (E naik, Y naik) vs fase penipisan (E naik, Y turun)</li>
  <li>Pengenalan ilusi pertumbuhan ketika total hasil masih tinggi sesaat</li>
  <li>Pencatatan kejadian eksternal seperti subsidi bahan bakar atau teknologi baru</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Gejala klasik tangkap berlebih terbagi menjadi dua tanda pada tabel: (1) CPUE turun tajam saat E meningkat, dan (2) total tangkapan Y mencapai puncak lalu merosot meskipun armada terus ditambah.</p>

<h4>Rumus & prosedur</h4>
<p>Tambahkan kolom CPUE = Y/E dan rasio perubahan tahunan pada tabel mentah. Tandai tahun saat upaya melaut mulai memproduksi hasil total yang lebih rendah daripada tahun sebelumnya.</p>

<h4>Contoh & latihan</h4>
<p>Tabel simulasi 6 titik keseimbangan menunjukkan: E = [50, 100, 150, 200, 250, 280] hari/tahun dengan Y = [250, 400, 450, 400, 250, 112] ton/tahun. Nilai CPUE berturut-turut ialah [5,0; 4,0; 3,0; 2,0; 1,0; 0,4] ton/hari. Total hasil puncak di E = 150 (450 ton), lalu jatuh tajam di atas E = 200 sementara CPUE menyusut 92% dari awal. Latihan: identifikasi pasangan tahun pada tabel saat nelayan merasakan krisis biaya bahan bakar.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 19A (Kronologi data tangkapan dan upaya armada) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kajian Kasus Terpadu Penangkapan Ikan Berlebih. Menerapkan keterampilan membaca tabel Bab 13 pada rangkaian data kasus akhir. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan keterampilan membaca tabel Bab 13 pada rangkaian data kasus akhir. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), hlm. 253–279; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan kronis ialah terus memberi subsidi penangkapan ketika Y turun dengan alasan 'menjaga produksi nelayan', padahal hal itu mempercepat kolaps stok.</p>

</details>

<details>
<summary><h3>B. Menaksir parameter stok r, K, dan MSY dari catatan kasus</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjalankan prosedur linearisasi Schaefer untuk memperoleh estimasi kuantitatif daya dukung dan hasil maksimum lestari.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Fit garis lurus CPUE = a − bE dari pasangan data subbab 19A</li>
  <li>Ekstraksi nilai E_MSY = a/(2b) dan MSY = a²/(4b)</li>
  <li>Uji konsistensi nilai r dan K bila koefisien tangkapabilita q diketahui</li>
  <li>Pencatatan margin galat dan asumsi keseimbangan data</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dari pasangan (E, U) pada subbab 19A, kemiringan tepat ialah b = −0,02 dan intersep a = 6,0, membentuk persamaan garis U = 6,0 − 0,02E.</p>

<h4>Rumus & prosedur</h4>
<p>Gunakan rumus MSY = a²/(4b) dan E_MSY = a/(2b). Bila informasi survei akustik memberi q = 0,002, hitung K = a/q dan r = q·a/b (diturunkan dari b = q²K/r = q·a/r).</p>

<h4>Contoh & latihan</h4>
<p>Dengan a = 6,0 dan b = 0,02 diperoleh E_MSY = 6,0/(2×0,02) = 150 hari/tahun dan MSY = 36/(4×0,02) = 450 ton/tahun. Bila diketahui q = 0,002 (hari)⁻¹, maka K = a/q = 6,0/0,002 = 3.000 ton dan r = q·a/b = (0,002×6,0)/0,02 = 0,6 tahun⁻¹. Uji silang: rK/4 = (0,6×3.000)/4 = 450 ton/tahun (cocok). Latihan: hitung ulang E_MSY dan MSY jika a turun 10% menjadi 5,4 akibat perubahan iklim.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 19B (Menaksir parameter stok r, K, dan MSY dari catatan kasus) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kajian Kasus Terpadu Penangkapan Ikan Berlebih. Menyatukan prosedur regresi Bab 14B dengan verifikasi residu dan dimensi Bab 1E dan 12E. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menyatukan prosedur regresi Bab 14B dengan verifikasi residu dan dimensi Bab 1E dan 12E. <strong>Sumber:</strong> Schaefer (1954; repr. 1991), hlm. 265–272; Kot (2001), Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan aljabar yang sering terjadi ialah membalik rumus r menjadi b/(q·a), yang langsung terbongkar saat dilakukan uji dimensi maupun uji silang rK/4.</p>

</details>

<details>
<summary><h3>C. Membandingkan skenario krisis, MSY, dan MEY</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung posisi stok, hasil tahunan, dan laba ekonomi untuk tiga pilihan kebijakan pengelolaan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Posisi krisis saat ini (upaya berlebihan E = 250 hari/tahun)</li>
  <li>Posisi biologis maksimum (MSY pada E = 150 hari/tahun)</li>
  <li>Posisi ekonomi maksimum (MEY dengan harga p dan biaya c)</li>
  <li>Rangkuman trade-off volume tangkap versus keuntungan bersih</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Dengan harga ikan p = 10 juta/ton dan biaya c = 6 juta/hari melaut, rasio c/(pqK) = 6/(10×0,002×3.000) = 6/60 = 0,10. Nilai MEY berada pada E_MEY = E_MSY(1 − 0,10).</p>

<h4>Rumus & prosedur</h4>
<p>Susun tabel tiga baris (Krisis E = 250, MSY E = 150, MEY E = 135) lalu hitung B* = K(1 − qE/r), Y = qEB*, pendapatan pY, biaya cE, dan laba pY − cE.</p>

<h4>Contoh & latihan</h4>
<p>Pada E = 250: B* = 500 ton, Y = 250 ton, pendapatan 2.500 juta, biaya 1.500 juta, laba 1.000 juta. Pada E_MSY = 150: B* = 1.500 ton, Y = 450 ton, pendapatan 4.500 juta, biaya 900 juta, laba 3.600 juta. Pada E_MEY = 135: B* = 1.650 ton, Y = 445,5 ton, pendapatan 4.455 juta, biaya 810 juta, laba 3.645 juta. Terlihat bahwa mengurangi upaya dari 250 ke 135 justru melipatgandakan laba lebih dari tiga kali lipat! Latihan: hitung titik akses terbuka E_OA saat laba = 0.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 19C (Membandingkan skenario krisis, MSY, dan MEY) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kajian Kasus Terpadu Penangkapan Ikan Berlebih. Mengintegrasikan rumus Bab 11C dan 11D secara utuh dalam perbandingan ekonomi nyata. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Mengintegrasikan rumus Bab 11C dan 11D secara utuh dalam perbandingan ekonomi nyata. <strong>Sumber:</strong> Brauer & Castillo-Chavez (2012), Bab 1; Schaefer (1954; repr. 1991).</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah hanya meninjau pendapatan kotor pY tanpa mengurangkan biaya bahan bakar cE, sehingga melewatkan keuntungan besar dari target MEY.</p>

</details>

<details>
<summary><h3>D. Rencana pemulihan bertahap dengan aturan kontrol panen</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang peta jalan pengurangan upaya selama beberapa tahun agar dampak sosial bagi nelayan tetap terkelola.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Alasan praktis mengapa pemotongan upaya mendadak dari 250 ke 135 sulit dilakukan</li>
  <li>Simulasi dua opsi: moratorium sementara vs pemotongan upaya bertahap</li>
  <li>Perkiraan tahun pemulihan biomassa dari 500 ton ke target 1.500 ton</li>
  <li>Program pendukung seperti diversifikasi mata pencaharian dan zona inti</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Pada penutupan total (E = 0), waktu pemulihan logistik dari B₀ = 500 ke B_target = 1.500 ton dengan K = 3.000 dan r = 0,6 ialah T_0 = (1/0,6)·ln[(1.500/1.500)/(500/2.500)] = (1/0,6)·ln(5).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung waktu pemulihan tanpa penangkapan T_0 sebagai batas bawah tercepat, lalu bandingkan dengan pemulihan bertahap menggunakan laju r_eff = r − qE.</p>

<h4>Contoh & latihan</h4>
<p>Dengan penutupan total (E = 0), stok bangkit dari 500 ton ke 1.500 ton hanya dalam T_0 = ln(5)/0,6 ≈ 2,68 tahun. Jika dilakukan pengurangan bertahap ke E = 100 (qE = 0,2), biomassa pulih lebih lambat karena sebagian pertumbuhan masih dipanen, namun nelayan tetap memperoleh pendapatan tahunan sambil stok terus naik. Latihan: hitung waktu pemulihan ke 1.200 ton dengan E = 0.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 19D (Rencana pemulihan bertahap dengan aturan kontrol panen) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kajian Kasus Terpadu Penangkapan Ikan Berlebih. Menggabungkan rumus waktu pemulihan Bab 18B dan aturan adaptif Bab 18D. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menggabungkan rumus waktu pemulihan Bab 18B dan aturan adaptif Bab 18D. <strong>Sumber:</strong> Kot (2001), Bab 6; Murray (2002), Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Kekeliruan kebijakan ialah melarang penangkapan sepenuhnya tanpa rencana kompensasi, sehingga memicu penangkapan ilegal yang menggagalkan pemulihan.</p>

</details>

<details>
<summary><h3>E. Audit akhir model dan batas cakupan untuk kajian lanjutan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menutup seluruh rangkaian Buku 10 dengan memverifikasi konsistensi model, memeriksa asumsi yang perlu dilonggarkan, dan mengarahkan ke cabang lanjutan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Verifikasi silang seluruh angka kunci (B*, MSY, MEY, T_pulih, satuan)</li>
  <li>Daftar keterbatasan model Schaefer (struktur umur, suhu laut, predator lain)</li>
  <li>Peta rujukan ke Buku 11 (Diagram Fase Planar) dan Buku 12 (Model Diskret)</li>
  <li>Peta rujukan ke cabang Persamaan Diferensial dan Calculus Buku 37</li>
</ul>

<h4>Definisi & notasi</h4>
<p>Audit penutup memastikan tidak ada residu hitung pada persamaan dB/dt = 0, satuan seragam pada seluruh kolom tabel, serta klaim kebijakan tidak melampaui rentang data.</p>

<h4>Rumus & prosedur</h4>
<p>Periksa kembali empat pertanyaan: (1) apakah seluruh angka kunci konsisten antara teks dan tabel, (2) apakah ketidakpastian ±15% sudah diuji, (3) apakah rekomendasi aman terhadap skenario buruk, dan (4) apakah batas cakupan buku lain sudah dihormati.</p>

<h4>Contoh & latihan</h4>
<p>Pada kasus akhir: (1) uji substitusi di E_MSY = 150 dan B* = 1.500 memberi 0,6(1.500)(0,5) − 0,3(1.500) = 450 − 450 = 0 (sah); (2) bila r turun 15% menjadi 0,51, MSY baru menjadi 382,5 ton/tahun; (3) target E_MEY = 135 tetap mempertahankan keseimbangan positif B* = 1.412 ton bahkan saat r turun 15%. Latihan: susun satu halaman ringkasan eksekutif untuk memaparkan hasil audit kasus ini.</p>

<h4>Batas Cakupan</h4>
<p>Subbab 19E (Audit akhir model dan batas cakupan untuk kajian lanjutan) dibatasi pada pemodelan, interpretasi parameter, dan analisis keseimbangan dalam konteks Kajian Kasus Terpadu Penangkapan Ikan Berlebih. Menutup Buku 10 dan mengarahkan pembaca yang ingin mendalami diagram fase planar ke Buku 11, model diskret ke Buku 12, serta analisis kestabilan formal ke Persamaan Diferensial dan Calculus Buku 37. Di luar cakupan Buku 10, pertumbuhan dasar tetap berada di Buku 09, diagram fase planar di Buku 11, persamaan beda diskret di Buku 12, serta teori kestabilan formal di cabang Persamaan Diferensial dan Calculus Buku 37.</p>

<h4>Keterkaitan</h4>
<p>Menutup Buku 10 dan mengarahkan pembaca yang ingin mendalami diagram fase planar ke Buku 11, model diskret ke Buku 12, serta analisis kestabilan formal ke Persamaan Diferensial dan Calculus Buku 37. <strong>Sumber:</strong> Schaefer (1954; repr. 1991); Brauer & Castillo-Chavez (2012); Edelstein-Keshet (2005); Kot (2001); Lotka (1925); Murray (2002); Volterra (1926).</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan terakhir seorang pemodel ialah menganggap satu studi kasus sudah menutup seluruh realitas laut tanpa memantau struktur umur, variabilitas iklim, maupun spesies mangsa lain.</p>

</details>

</details>

### Daftar Pustaka

1. Brauer, F., & Castillo-Chavez, C. (2012). *Mathematical Models in Population Biology and Epidemiology* (2nd ed., Texts in Applied Mathematics, Vol. 40). Springer, New York. DOI: `10.1007/978-1-4614-1686-9`.
2. Edelstein-Keshet, L. (2005). *Mathematical Models in Biology* (Classics in Applied Mathematics, Vol. 46). SIAM, Philadelphia. ISBN `978-0-89871-554-5`; eISBN `978-0-89871-914-7`; DOI: `10.1137/1.9780898719147`. Tautan: https://epubs.siam.org/doi/book/10.1137/1.9780898719147
3. Kot, M. (2001). *Elements of Mathematical Ecology*. Cambridge University Press, Cambridge. ISBN `978-0-521-00150-2` (paperback) / `978-0-521-80213-0` (hardback).
4. Lotka, A. J. (1925). *Elements of Physical Biology*. Williams & Wilkins, Baltimore.
5. Murray, J. D. (2002). *Mathematical Biology: I. An Introduction* (3rd ed., Interdisciplinary Applied Mathematics, Vol. 17). Springer-Verlag, New York. ISBN `0-387-95223-3`.
6. Schaefer, M. B. (1954; repr. 1991). Some aspects of the dynamics of populations important to the management of the commercial marine fisheries. *Bulletin of Mathematical Biology*, 53, 253–279. DOI: `10.1016/S0092-8240(05)80049-7`.
7. Volterra, V. (1926). Fluctuations in the abundance of a species considered mathematically. *Nature*, 118, 558–560. DOI: `10.1038/118558a0`.
