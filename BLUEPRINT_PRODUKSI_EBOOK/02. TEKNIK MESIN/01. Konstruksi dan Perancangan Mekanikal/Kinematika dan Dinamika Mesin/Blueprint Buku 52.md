<h1>Mesin yang Berdenyut: Diagram Momen Puntir, Roda Gila, dan Fluktuasi Energi</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin — Cabang 01. Konstruksi dan Perancangan Mekanikal — Rumpun Kinematika dan Dinamika Mesin — Blueprint Buku 52 (20 bab, 104 subbab).</p>

<p><strong>Batas Cakupan:</strong> Kapasitas kerja mesin per siklus; momen puntir poros engkol dan diagram momen puntir (turning moment diagram) untuk analisis usaha; fluktuasi energi maksimum; koefisien fluktuasi kecepatan (Cs) dan energi (Ce); pemilihan dan pemosisian roda gila berbasis inersia dan energi tersimpan; aplikasi pada punch press, mesin pembakaran, dan kompresor. Persamaan gerak multi-silinder penuh dibahas di Buku 55 (penyeimbangan; Konstruksi dan Perancangan Mekanikal) dan Buku 56 (gaya sendi; Konstruksi dan Perancangan Mekanikal). TIDAK membahas teori torsi pegas (belum dialokasikan — kandidat buku baru), maupun roda gila untuk penyimpanan energi kontinu tingkat lanjut (milik Buku 34 — Simpan untuk Nanti: Penyimpanan Energi Utilitas (Konversi Energi dan Termofluida)).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Bevan, T. (1984). <em>The Theory of Machines</em> (Ed. 3). Longman.</li>
<li>Mabie, H. H., &amp; Reinholtz, C. F. (1987). <em>Mechanisms and Dynamics of Machinery</em> (Ed. 4). Wiley.</li>
<li>Norton, R. L. (2020). <em>Design of Machinery</em> (Ed. 6). McGraw-Hill.</li>
<li>Rattan, S. S. (2014). <em>Theory of Machines</em> (Ed. 4). McGraw-Hill Education.</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2017). <em>Theory of Machines and Mechanisms</em> (Ed. 5). Oxford University Press.</li>
</ul>

<h2>Daftar Bab Buku 52</h2>

<details>
<summary><h2>Bab 1: Kapasitas Kerja Mesin per Siklus dan Usaha Momen Puntir terhadap Sudut Engkol</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan daya rata-rata, torsi rata-rata, dan usaha total yang dihasilkan atau diserap dalam satu siklus penuh.</p>
  <details>
  <summary><h3>A. Kerja total satu siklus dari luas di bawah kurva momen puntir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung energi kerja mekanis per siklus dari integral torsi terhadap sudut putar poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kerja mekanis per siklus dari integral torsi terhadap sudut putar poros engkol.</p>
  <h4>Poin bahasan</h4><p>W_siklus = ∫ T(θ) dθ untuk θ dari 0 sampai θ_siklus (2π atau 4π rad).</p>
  <h4>Definisi &amp; notasi</h4><p>Usaha yang dihasilkan atau dibutuhkan mesin selama satu siklus kerja lengkap sama dengan luas total di bawah kurva momen puntir terhadap sudut engkol dalam satuan radian (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sudut siklus θ_s dalam radian: 2π rad (360°) untuk motor 2-tak, kompresor, dan punch press; 4π rad (720°) untuk motor pembakaran 4-tak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin memiliki torsi rata-rata konstan T_mean = 150 N·m pada satu siklus 4-tak (4π = 12,566 rad), usaha per siklus adalah W = 150 × 12,566 = 1.885 J! Latihan: Hitung usaha per siklus bila T_mean = 200 N·m pada mesin 2-tak (θ_s = 2π rad).</p>
  <h4>Batas Cakupan</h4><p>Hanya kerja poros mekanis eksternal; kerugian panas termodinamika dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan momen puntir rata-rata pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan torsi terhadap sudut dalam satuan derajat tanpa mengonversinya ke radian.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan daya rata-rata P dengan torsi rata-rata T_mean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan garis torsi rata-rata T_mean yang dibutuhkan pada diagram momen puntir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan garis torsi rata-rata T_mean yang dibutuhkan pada diagram momen puntir.</p>
  <h4>Poin bahasan</h4><p>P = T_mean · ω_mean, dengan ω_mean = 2πN/60 (rad/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam kondisi tunak (kecepatan rata-rata tidak berubah dari siklus ke siklus), daya rata-rata keluaran sama dengan daya yang diserap beban, sehingga T_mean = P / ω_mean (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah P ke watt (W) dan putaran N (rpm) ke rad/s; kemudian hitung T_mean = P / ω_mean (N·m).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 15 kW (15.000 W) berputar N = 1.500 rpm (ω_mean = 157,1 rad/s) menghasilkan torsi rata-rata T_mean = 15.000 / 157,1 = 95,5 N·m. Latihan: Hitung T_mean untuk mesin 22 kW yang berputar 1.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi operasi stasioner tanpa percepatan bersih antar-siklus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penjelasan mengapa daya rata-rata berbeda dari torsi puncak pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan daya dalam satuan kW langsung ke rumus tanpa mengalikannya 1.000.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung kerja siklus dari daya dan jumlah siklus per detik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kapasitas kerja satu siklus langsung tanpa menggambar grafik lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas kerja satu siklus langsung tanpa menggambar grafik lebih dulu.</p>
  <h4>Poin bahasan</h4><p>W_siklus = P / n_siklus = P · 60 / N (2-tak) atau P · 120 / N (4-tak).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah siklus kerja per menit untuk mesin 4-tak adalah setengah putaran poros engkol (N/2), sehingga usaha per siklusnya dua kali lipat mesin 2-tak pada daya dan rpm yang sama (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pembagi N/60 untuk siklus 360° dan N/120 untuk siklus 720° agar memperoleh satuan joule per siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel 4-tak 12 kW pada 600 rpm menghasilkan 5 siklus/detik sehingga kerja satu siklus adalah W = 12.000 / 5 = 2.400 J! Latihan: Hitung W_siklus apabila mesin yang sama bekerja dengan siklus 2-tak pada 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup variasi beban mendadak di luar siklus periodik.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menghitung koefisien fluktuasi energi C_e pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua frekuensi siklus saat menghitung mesin pembakaran 4-tak.</p>
  </details>
  <details>
  <summary><h3>D. Makna keseimbangan energi antara penggerak dan beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa setiap kelebihan torsi mempercepat poros dan setiap kekurangan torsi memperlambat poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa setiap kelebihan torsi mempercepat poros dan setiap kekurangan torsi memperlambat poros.</p>
  <h4>Poin bahasan</h4><p>T(θ) lebih dari T_mean → percepatan sudut α lebih dari 0; T(θ) kurang dari T_mean → perlambatan α kurang dari 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila daya beban diasumsikan konstan sebesar T_mean, selisih torsi (T − T_mean) menjadi torsi percepatan bersih yang seluruhnya diubah menjadi perubahan energi kinetik rotasi poros dan roda gila (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsir luasan di atas garis T_mean sebagai surplus energi (+) dan di bawah garis sebagai defisit energi (−); pada kondisi tunak, jumlah seluruh luas (+) harus sama dengan seluruh luas (−).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika selama satu langkah usaha mesin menyumbang surplus +600 J, maka sisa siklus wajib menyerap −600 J agar putaran awal dan akhir siklus tetap sama. Latihan: Apa yang terjadi pada putaran mesin bila surplus energi satu siklus melebihi defisitnya?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan redaman gesek kecil sesaat di dalam satu siklus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode akumulasi loop energi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan sudut poros selalu konstan ketika T_mean sama dengan torsi beban rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan antara kapasitas kerja dan kebutuhan inersia awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memperkenalkan alasan fisik mengapa mesin berdenyut wajib memiliki roda gila (flywheel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan alasan fisik mengapa mesin berdenyut wajib memiliki roda gila (flywheel).</p>
  <h4>Poin bahasan</h4><p>Fluktuasi energi kecil pada poros ringan menyebabkan ayunan kecepatan yang merusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin besar porsi kerja siklus yang terkonsentrasi pada satu segmen sudut sempit, semakin besar pula kebutuhan momen inersia roda gila untuk menjaga kecepatan sudut tetap halus (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan profil usaha halus (motor listrik kontinu) terhadap profil usaha berdenyut tajam (punch press atau motor 1 silinder).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1 silinder 4-tak hanya menyalurkan daya selama 180° dari total 720° siklus (25% waktu) sehingga butuh roda gila jauh lebih berat dibanding motor 4 silinder berkapasitas sama. Latihan: Mengapa kompresor torak 1 silinder berpotensi tersendat bila dipasang tanpa roda gila?</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual sebelum penurunan grafik Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh tujuan Buku 52 menuju perhitungan roda gila Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor listrik yang menghasilkan daya sama otomatis membutuhkan roda gila sama besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Diagram Momen Puntir (Turning Moment Diagram) Mesin Satu Silinder</h2></summary>
<p><strong>Catatan:</strong> Membedah bentuk karakteristik kurva torsi terhadap sudut engkol 0°–720° pada motor pembakaran 4-tak satu silinder.</p>
  <details>
  <summary><h3>A. Empat langkah motor 4-tak pada sumbu sudut engkol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan zona hisap, kompresi, ekspansi (usaha), dan buang sepanjang 0°–4π rad.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan zona hisap, kompresi, ekspansi (usaha), dan buang sepanjang 0°–4π rad.</p>
  <h4>Poin bahasan</h4><p>Hisap (0°–180°), Kompresi (180°–360°), Usaha (360°–540°), Buang (540°–720°).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin satu silinder 4-tak, torsi positif besar hanya muncul pada langkah usaha (ekspansi), sedangkan langkah kompresi menciptakan lembah torsi negatif paling dalam (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar sumbu horizontal θ dari 0° hingga 720° dan tandai tiap kelipatan 180° dengan fase langkah dan tanda dominan torsinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Di tengah langkah kompresi (~270°–315°), tekanan gas melawan kenaikan torak sehingga torsi jatuh jauh di bawah nol; sesaat setelah 360° (pembakaran), torsi melonjak ke puncak positif. Latihan: Langkah mana yang paling kecil simpangan torsinya dari garis nol?</p>
  <h4>Batas Cakupan</h4><p>Hanya mesin satu silinder 4-tak; dinamika pembakaran termokimia di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan mesin multi-silinder pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan langkah kompresi dan langkah usaha saling meniadakan tanpa menyebabkan perubahan kecepatan.</p>
  </details>
  <details>
  <summary><h3>B. Menggambar garis torsi rata-rata T_mean di atas kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan posisi garis mendatar T_mean dari total luas bersih siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi garis mendatar T_mean dari total luas bersih siklus.</p>
  <h4>Poin bahasan</h4><p>T_mean = (Luas_positif − Luas_negatif) / 4π.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai torsi rata-rata T_mean diperoleh dengan menjumlahkan secara aljabar seluruh luas daerah positif dan negatif lalu membaginya dengan sudut total siklus 4π rad (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan Simpson atau luas segitiga/segi empat aproksimasi untuk memotong diagram menjadi luasan-luasan di atas dan di bawah T_mean.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila luas langkah usaha adalah +3.200 J, kompresi −900 J, buang −250 J, dan hisap −165 J, maka usaha bersih = 1.885 J sehingga T_mean = 1.885 / (4π) = 150 N·m. Latihan: Hitung T_mean jika luas ekspansi naik menjadi +3.600 J dengan kerugian lain tetap.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi grafis tingkat kinematika dan dinamika mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung penentuan energi maksimum Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan garis T_mean tepat di tengah-tengah antara nilai puncak positif dan puncak negatif.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan titik potong nol torsi bersih (kecepatan ekstrem)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bahwa kecepatan sudut mencapai maksimum dan minimum tepat di perpotongan kurva dengan T_mean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa kecepatan sudut mencapai maksimum dan minimum tepat di perpotongan kurva dengan T_mean.</p>
  <h4>Poin bahasan</h4><p>Pada T(θ) = T_mean: α = 0 → kandidat ω_max atau ω_min.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sudut poros mencapai nilai lokal maksimum ketika kurva torsi turun memotong garis T_mean dari atas ke bawah, dan mencapai minimum ketika kurva naik memotong T_mean dari bawah ke atas (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label A, B, C, D pada setiap perpotongan kurva dengan garis T_mean lalu tandai + (surplus) atau − (defisit) pada tiap daerah di antaranya.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah puncak pembakaran (sekitar 390°), kecepatan poros terus naik sampai kurva torsi akhirnya turun menyentuh garis T_mean (~500°); di titik inilah ω mencapai puncak maksimumnya! Latihan: Mengapa ω_max tidak terjadi tepat pada puncak torsi maksimum?</p>
  <h4>Batas Cakupan</h4><p>Asumsi beban rata-rata konstan T_mean.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan ω_max dan ω_min pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kecepatan sudut maksimum tepat pada puncak tertinggi kurva momen puntir.</p>
  </details>
  <details>
  <summary><h3>D. Kontribusi torsi gas dibanding torsi inersia torak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan dua sumber utama pembentuk diagram momen puntir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua sumber utama pembentuk diagram momen puntir.</p>
  <h4>Poin bahasan</h4><p>T_total(θ) = T_gas(θ) + T_inersia(θ).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen puntir total pada poros engkol adalah jumlah aljabar antara momen yang ditimbulkan tekanan gas di silinder dan momen yang dibutuhkan untuk mempercepat-memperlambat massa bolak-balik torak (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi mana yang dominan: pada rpm rendah tekanan gas mendominasi, sedangkan pada rpm tinggi torsi inersia (sebanding ω²) dapat menyamai atau melampaui torsi gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin kecil 600 rpm, torsi inersia mungkin hanya ±15% dari puncak gas; pada 3.600 rpm (6× lebih cepat), gaya inersia melonjak 36 kali lipat sehingga sangat mengubah bentuk diagram! Latihan: Sebutkan satu dampak pada T_total bila piston diganti bahan lebih ringan.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh kinematika slider-crank lintas silinder ada di Buku 55–56.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengaruh rasio batang penghubung Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggambar diagram momen puntir hanya dari grafik tekanan P-V silinder tanpa memasukkan inersia pada rpm tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi cepat area terbesar di atas garis rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari mengapa satu loop raksasa pada mesin satu silinder mendominasi kebutuhan roda gila.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari mengapa satu loop raksasa pada mesin satu silinder mendominasi kebutuhan roda gila.</p>
  <h4>Poin bahasan</h4><p>Rasio ΔE / W_siklus (C_e) sangat tinggi untuk mesin 1 silinder 4-tak.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena hampir seluruh usaha positif ditumpuk pada satu seperempat siklus ekspansi, selisih luas energi maksimum mesin 1 silinder 4-tak dapat melampaui kerja total satu siklusnya sendiri (C_e lebih dari 1,0) (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan luas loop ekspansi di atas T_mean terhadap luas total di bawah T_mean sepanjang 0°–720°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh motor 1 silinder 4-tak dengan W_siklus = 1.885 J, loop surplus langkah ekspansi di atas T_mean dapat mencapai ΔE = 2.600 J (C_e ≈ 1,38)! Latihan: Mengapa ΔE bisa lebih besar daripada usaha bersih W_siklus?</p>
  <h4>Batas Cakupan</h4><p>Gambaran orde nilai C_e tipikal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke metode menghitung ΔE Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira fluktuasi energi maksimum ΔE tidak mungkin melebihi usaha bersih satu siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fluktuasi Energi Maksimum antara Luasan Momen Kelebihan dan Kekurangan</h2></summary>
<p><strong>Catatan:</strong> Prosedur sistematis menghitung fluktuasi energi maksimum ΔE menggunakan metode energi kumulatif di setiap titik potong.</p>
  <details>
  <summary><h3>A. Definisi energi kumulatif E(θ) di setiap titik perpotongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencatat saldo energi kinetik poros relatif terhadap satu titik referensi awal E_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat saldo energi kinetik poros relatif terhadap satu titik referensi awal E_0.</p>
  <h4>Poin bahasan</h4><p>E_k = E_0 + Σ a_i (dengan a_i bertanda + untuk surplus dan − untuk defisit).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluktuasi energi maksimum ΔE dalam satu siklus bukanlah sekadar satu luas loop terbesar, melainkan selisih antara nilai energi kumulatif tertinggi dan terendah sepanjang siklus penuh (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan titik awal A dengan energi E_A = E; tambahkan atau kurangkan setiap luas loop berurutan menuju B, C, D, … hingga kembali ke A (verifikasi kembali tepat ke E).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila luas loop berurutan adalah +200, −350, +520, −410, +180, −140 J, maka energi kumulatifnya: E, E+200, E−150, E+370, E−40, E+140, E → E_max = E+370 dan E_min = E−150, sehingga ΔE = 370 − (−150) = 520 J! Latihan: Cek jumlah aljabar seluruh luas tersebut untuk memastikan kondisi tunak.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk diagram dengan banyak loop positif dan negatif.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pendekatan satu loop Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengambil loop terbesar (+520 atau −410) tanpa menghitung saldo kumulatif lintas beberapa loop.</p>
  </details>
  <details>
  <summary><h3>B. Mengidentifikasi kapan E_max dan E_min terjadi dalam satu siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan puncak dan lembah saldo energi langsung ke ω_max dan ω_min poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan puncak dan lembah saldo energi langsung ke ω_max dan ω_min poros.</p>
  <h4>Poin bahasan</h4><p>E_max ↔ ω_max; E_min ↔ ω_min; ΔE = E_max − E_min = ½ I (ω_max² − ω_min²).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena perubahan energi kumulatif sebanding dengan perubahan energi kinetik rotasi, titik saldo E_max selalu bertepatan dengan kecepatan sudut maksimum ω_max dan E_min dengan ω_min (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh nilai E pada tiap titik perpotongan, tandai satu titik terbesar sebagai E_max dan satu terkecil sebagai E_min, lalu kurangkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh Subbab 3.A, meskipun loop −410 J cukup besar, kecepatan sudut terendah tetap berada di akhir loop −350 J (saldo E−150) dan tertinggi di akhir loop +520 J (saldo E+370). Latihan: Jika E_max = E+480 J dan E_min = E−220 J, berapakah ΔE?</p>
  <h4>Batas Cakupan</h4><p>Asumsi momen inersia rotasi sistem konstan.</p>
  <h4>Keterkaitan</h4><p>Langsung masuk ke rumus pemilihan inersia Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira E_max selalu diikuti langsung oleh E_min pada loop yang bersebelahan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung luas loop sederhana (segitiga, trapesium, setengah sinus)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguasai rumus cepat luas loop agar diagram momen puntir sederhana dapat dihitung tanpa kalkulus rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai rumus cepat luas loop agar diagram momen puntir sederhana dapat dihitung tanpa kalkulus rumit.</p>
  <h4>Poin bahasan</h4><p>Segitiga: ½·Δθ·ΔT; Trapesium: ½·(ΔT_1+ΔT_2)·Δθ; Setengah sinus: (2/π)·Δθ·T_puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram momen puntir ideal pada latihan teknik sering disederhanakan menjadi kombinasi bangun datar sederhana sehingga luas surplus-defisit dapat dihitung akurat memakai sudut dalam radian (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi selalu alas Δθ dari derajat ke radian (× π/180) sebelum dikalikan tinggi torsi (N·m) untuk menghasilkan joule (J).</p>
  <h4>Contoh &amp; latihan</h4><p>Loop segitiga berlebar Δθ = 60° (1,047 rad) dan tinggi di atas T_mean sebesar ΔT = 400 N·m memiliki energi surplus ½ × 1,047 × 400 = 209,4 J! Latihan: Hitung luas loop setengah sinus berlebar 180° (π rad) dengan amplitudo 300 N·m di atas T_mean.</p>
  <h4>Batas Cakupan</h4><p>Metode aproksimasi analitis bentuk ideal.</p>
  <h4>Keterkaitan</h4><p>Menopang latihan segi empat sederhana Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan N·m langsung dengan derajat sehingga angka energi meleset 57,3 kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus kurva satu puncak simetris (kompresor / mesin sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat saat hanya ada satu loop (+) dan satu loop (−) sehingga ΔE langsung sama dengan luas loop tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat saat hanya ada satu loop (+) dan satu loop (−) sehingga ΔE langsung sama dengan luas loop tersebut.</p>
  <h4>Poin bahasan</h4><p>1 loop (+) dan 1 loop (−) → ΔE = Luas(+) = |Luas(−)|.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila diagram momen puntir dalam satu siklus hanya memiliki tepat dua perpotongan dengan garis T_mean, fluktuasi energi maksimum langsung sama dengan luas satu loop surplusnya (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan total jumlah loop sepanjang satu siklus hanya dua (satu positif dan satu negatif) sebelum memakai jalan pintas ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin penumbuk dengan torsi konstan selama 60° kerja dan nol selama 300° jeda, hanya ada satu loop surplus di atas T_mean sehingga ΔE langsung sama dengan energi yang diambil dari roda gila. Latihan: Mengapa jalan pintas ini gagal pada mesin 4-tak 1 silinder?</p>
  <h4>Batas Cakupan</h4><p>Khusus diagram dua area sederhana.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada perhitungan punch press Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan mesin multi-silinder selalu bisa memakai luas satu bukit tanpa menjumlahkan kumulatifnya.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan integritas kondisi tunak (loop tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi akurasi perhitungan dengan mengecek apakah energi kembali tepat ke titik awal E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi akurasi perhitungan dengan mengecek apakah energi kembali tepat ke titik awal E.</p>
  <h4>Poin bahasan</h4><p>ΔE_siklus_penuh = Σ a_i = 0 (toleransi pembulatan kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh energi yang ditimbun selama fase surplus harus dilepas habis selama fase defisit pada operasi kecepatan tunak sehingga selisih saldo awal dan akhir siklus wajib bernilai nol (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh luas positif dan bandingkan mutlaknya terhadap seluruh luas negatif sebelum menuliskan nilai akhir ΔE.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila total luas (+) = +1.450 J dan total luas (−) = −1.450 J, perhitungan Anda konsisten; bila berselisih 120 J, berarti garis T_mean salah posisi atau ada kesalahan konversi sudut. Latihan: Apa arti fisis jika total luas (+) selalu lebih besar dari total luas (−) pada setiap siklus?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi numerik wajib setiap soal turning moment.</p>
  <h4>Keterkaitan</h4><p>Menutup prosedur Bab 3 sebelum mendefinisikan koefisien C_s dan C_e Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan menghitung ukuran roda gila padahal saldo energi akhir tidak kembali ke nilai awal.</p>
  </details>
  <details>
  <summary><h3>F. Latihan tabel energi kumulatif mesin dua silinder tak simetris</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan tabel saldo energi E_k ketika luas loop tidak beraturan sepanjang satu siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penyusunan tabel saldo energi E_k ketika luas loop tidak beraturan sepanjang satu siklus.</p>
  <h4>Poin bahasan</h4><p>6 segmen berurutan: +180, −260, +410, −310, +190, −210 J.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyusun energi kumulatif dalam bentuk tabel memastikan tidak ada pergeseran referensi maupun kesalahan tanda saat menghitung ΔE = E_max − E_min (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat kolom segmen, nilai luas Δa_i, dan saldo akhir E_k = E_{k−1} + Δa_i; periksa saldo akhir kembali tepat ke E_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari saldo awal E_0: E_1 = +180, E_2 = −80, E_3 = +330 (maksimum), E_4 = +20, E_5 = +210, E_6 = 0 (seimbang!). Maka ΔE = 330 − (−80) = 410 J — sama dengan luas segmen ke-3 karena kedua titik ekstrem kebetulan bersebelahan! Latihan: Hitung ΔE jika urutannya menjadi +180, −260, +150, +260, −330.</p>
  <h4>Batas Cakupan</h4><p>Latihan numerik lanjutan tanpa menggambar grafik skala penuh.</p>
  <h4>Keterkaitan</h4><p>Menguatkan prosedur kumulatif Bab 3.A–3.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengambil selisih antara luas positif terbesar dan luas negatif terbesar tanpa menjumlahkan berurutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Koefisien Fluktuasi Kecepatan Cs dan Koefisien Fluktuasi Energi Ce</h2></summary>
<p><strong>Catatan:</strong> Memahami dua bilangan tak berdimensi terpenting yang merangkum tingkat kehalusan putaran dan karakter denyut mesin.</p>
  <details>
  <summary><h3>A. Definisi koefisien fluktuasi kecepatan (C_s)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur simpangan relatif kecepatan sudut maksimum terhadap minimum dibanding rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur simpangan relatif kecepatan sudut maksimum terhadap minimum dibanding rata-rata.</p>
  <h4>Poin bahasan</h4><p>C_s = (ω_max − ω_min) / ω_mean = (N_max − N_min) / N_mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien fluktuasi kecepatan C_s adalah tolok ukur rekayasa mengenai seberapa stabil kecepatan putar poros yang dituntut suatu mesin dalam satu siklus kerja (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rentang ω_max − ω_min lalu bagi dengan ω_mean (atau langsung dalam rpm karena satuan saling meniadakan); sering pula ditulis sebagai ± persen terhadap rata-rata (±½ C_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator yang berputar antara 1.497 rpm dan 1.503 rpm (N_mean = 1.500 rpm) memiliki C_s = 6/1.500 = 0,004 (atau fluktuasi ±0,2%)! Latihan: Hitung C_s apabila mesin penumbuk turun dari 210 rpm ke 170 rpm dengan rata-rata 190 rpm.</p>
  <h4>Batas Cakupan</h4><p>Nilai ω_mean biasa didekati sebagai ½(ω_max + ω_min).</p>
  <h4>Keterkaitan</h4><p>Input wajib persamaan inersia roda gila Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis C_s = 2% padahal yang dimaksud soal adalah ±2% (seharusnya rentang total C_s = 0,04).</p>
  </details>
  <details>
  <summary><h3>B. Nilai standar C_s untuk berbagai kelas mesin industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa generator listrik menuntut C_s jauh lebih ketat daripada mesin penumbuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa generator listrik menuntut C_s jauh lebih ketat daripada mesin penumbuk.</p>
  <h4>Poin bahasan</h4><p>Generator AC: 0,002–0,005; Mesin tekstil/alat presisi: 0,01–0,02; Punch press/pemecah batu: 0,05–0,20.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan batas izin C_s merupakan kompromi langsung antara mutu proses yang dihasilkan mesin dan berat serta biaya roda gila yang harus dipasang (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jenis mesin ke rentang C_s standar literatur: makin peka proses terhadap variasi frekuensi/putaran, makin kecil C_s yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Menetapkan C_s = 0,005 untuk mesin penumbuk pelat logam akan memaksa roda gila menjadi 20–40 kali lebih berat daripada nilai wajar C_s = 0,10–0,20 tanpa manfaat berarti bagi hasil potong! Latihan: Pilih rentang C_s yang wajar untuk mesin bubut bengkel vs generator pembangkit.</p>
  <h4>Batas Cakupan</h4><p>Angka panduan buku ajar; spesifikasi proyek aktual dapat berbeda.</p>
  <h4>Keterkaitan</h4><p>Menopang pemilihan mesin punch press Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai C_s super kecil untuk semua mesin demi keamanan tanpa memperhitungkan lonjakan massa roda gila.</p>
  </details>
  <details>
  <summary><h3>C. Definisi koefisien fluktuasi energi (C_e)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menormalkan fluktuasi energi maksimum terhadap usaha bersih satu siklus penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menormalkan fluktuasi energi maksimum terhadap usaha bersih satu siklus penuh.</p>
  <h4>Poin bahasan</h4><p>C_e = ΔE / W_siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien fluktuasi energi C_e menunjukkan seberapa besar porsi kerja satu siklus yang harus disimpan dan dilepas ulang oleh roda gila untuk meratakan denyut torsi (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi nilai ΔE (hasil Bab 3) dengan usaha bersih satu siklus W_siklus (hasil Bab 1); semakin banyak jumlah silinder, semakin kecil nilai C_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila motor 1 silinder 4-tak memiliki W_siklus = 2.000 J dan ΔE = 2.600 J, maka C_e = 1,30; pada motor 4 silinder sekelas, C_e bisa anjlok ke sekitar 0,08–0,12! Latihan: Hitung C_e bila mesin memiliki W_siklus = 5.000 J dan ΔE = 1.250 J.</p>
  <h4>Batas Cakupan</h4><p>Sifat khusus pola pembakaran/beban mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan multi-silinder Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan C_e (sifat bentuk kurva beban) dengan C_s (target kehalusan kecepatan).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung ΔE cepat dari daya mesin dan tabel C_e</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan rumus praktis ΔE = C_e · W_siklus untuk perancangan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus praktis ΔE = C_e · W_siklus untuk perancangan awal.</p>
  <h4>Poin bahasan</h4><p>ΔE = C_e · (P · 60 / N_siklus).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tahap desain awal ketika kurva tekanan silinder belum tersedia, nilai C_e tipikal dari literatur memungkinkan desainer langsung menaksir fluktuasi energi ΔE dan massa awal roda gila (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil W_siklus dari daya dan rpm, lalu kalikan dengan C_e standar sesuai jenis dan jumlah silinder mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2 silinder 4-tak 20 kW pada 1.200 rpm (600 siklus/menit = 10 siklus/s) memiliki W_siklus = 2.000 J; dengan taksiran C_e = 0,80 diperoleh ΔE ≈ 1.600 J! Latihan: Hitung taksiran ΔE untuk mesin 4 silinder 4-tak 40 kW, 1.800 rpm bila C_e = 0,10.</p>
  <h4>Batas Cakupan</h4><p>Hanya taksiran tahap awal sebelum diagram aktual tersedia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke hitungan inersia Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai angka taksiran C_e untuk desain akhir mesin berbeban sangat tidak lazim.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan hubungan C_s, C_e, dan sensitivitas massa roda gila</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat secara langsung bahwa memperkecil C_s separuh akan menggandakan berat roda gila.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat secara langsung bahwa memperkecil C_s separuh akan menggandakan berat roda gila.</p>
  <h4>Poin bahasan</h4><p>I = ΔE / (ω_mean² · C_s) = (C_e · W_siklus) / (ω_mean² · C_s).</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia roda gila yang diperlukan berbanding lurus dengan fluktuasi energi ΔE (sehingga sebanding C_e) dan berbanding terbalik terhadap C_s maupun kuadrat kecepatan sudut ω_mean² (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan rasio sensitivitas untuk menilai apakah lebih ekonomis menambah silinder (mengecilkan C_e), menaikkan putaran (memperbesar ω²), atau melonggarkan C_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan putaran kerja roda gila 2 kali lipat (misal dipasang di poros input cepat daripada poros lambat) memangkas kebutuhan momen inersia I hingga 4 kali lipat! Latihan: Jika ω tetap dan C_s diperketat dari 0,04 ke 0,01, berapa kali lipat I harus diperbesar?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan proporsional sebelum perhitungan dimensi roda gila Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pemosisian roda gila Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan roda gila di poros keluaran lambat tanpa menyadari penalti kuadratik 1/ω² terhadap inersia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemilihan Inersia Roda Gila dari Energi Fluktuasi dan Putaran Kerja</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menerapkan persamaan inti pemilihan momen inersia polar I dan massa rim roda gila.</p>
  <details>
  <summary><h3>A. Penurunan rumus ΔE = I · ω_mean² · C_s dari energi kinetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami asumsi di balik rumus klasik roda gila berbasis perubahan energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami asumsi di balik rumus klasik roda gila berbasis perubahan energi kinetik.</p>
  <h4>Poin bahasan</h4><p>ΔE = ½ I (ω_max² − ω_min²) = I · [(ω_max+ω_min)/2] · (ω_max−ω_min) = I · ω_mean² · C_s.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menyederhanakan rata-rata kecepatan sudut ω_mean = ½(ω_max + ω_min), hubungan perubahan energi kinetik rotasi terhadap koefisien fluktuasi kecepatan menjadi bentuk linier yang sangat mudah dipakai (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kelayakan asumsi ω_mean = ½(ω_max+ω_min) (sangat akurat untuk C_s kecil di bawah ~0,15), lalu susun ulang menjadi I = ΔE / (ω_mean² · C_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ΔE = 1.200 J, N_mean = 300 rpm (ω_mean = 31,42 rad/s), dan target C_s = 0,02: I = 1.200 / (31,42² × 0,02) = 1.200 / 19,74 = 60,8 kg·m²! Latihan: Hitung I yang diperlukan bila N_mean naik menjadi 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Asumsi C_s cukup kecil dan inersia poros/rotor lain diabaikan terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil ΔE Bab 3 dan C_s Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan ω_mean dalam penyebut rumus inersia roda gila.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung massa rim roda gila dari radius girasi k</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan kebutuhan inersia I (kg·m²) ke massa nyata roda gila m (kg).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kebutuhan inersia I (kg·m²) ke massa nyata roda gila m (kg).</p>
  <h4>Poin bahasan</h4><p>I = m · k² → m = I / k²; pada roda gila rim tipis k ≈ R_mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena momen inersia bergantung pada kuadrat radius girasi k, menempatkan mayoritas massa di lingkar luar (rim) membuat roda gila jauh lebih ringan dibandingkan cakram padat pejal (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih diameter rata-rata rim R sesuai batas ruang mesin dan kecepatan linier aman v = ω·R, lalu hitung m = I / R² (untuk rim; faktor ½R² untuk cakram padat).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk I = 60,8 kg·m² dengan radius girasi rim k = 0,60 m: massa rim m = 60,8 / 0,36 = 168,9 kg! Bila dibuat cakram pejal berjari-jari 0,60 m (k² = ½R² = 0,18), massa melonjak dua kali menjadi 337,8 kg! Latihan: Hitung massa rim jika k diperbesar menjadi 0,80 m.</p>
  <h4>Batas Cakupan</h4><p>Rincian bentuk jari-jari dan hub ada pada Buku 12 (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Merujuk silang langsung ke geometri fisik roda gila Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai I = ½ m R² untuk roda gila berbentuk cincin tipis yang sebagian besar massanya di tepi luar.</p>
  </details>
  <details>
  <summary><h3>C. Memperhitungkan kontribusi inersia rotor dan poros bawaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi beban ukuran roda gila tambahan dengan menghitung inersia komponen berputar lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi beban ukuran roda gila tambahan dengan menghitung inersia komponen berputar lain.</p>
  <h4>Poin bahasan</h4><p>I_roda_gila = I_total_perlu − I_poros_dan_rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin listrik, kompresor, atau motor multi-silinder, bagian berputar seperti rotor motor, puli, dan poros engkol sudah menyediakan sebagian inersia sehingga roda gila terpisah cukup menutupi sisanya (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan total I_total dulu, lalu kurangkan jumlah inersia semua elemen yang terpasang kaku pada poros yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila I_total = 12 kg·m² dan rotor motor ditambah kopling sudah menyumbang I_bawaan = 4,5 kg·m², maka roda gila cukup dirancang sebesar 7,5 kg·m² (hemat 37,5% massa). Latihan: Mengapa komponen di poros rasio gigi berbeda perlu dikonversi dengan kuadrat rasio gigi sebelum dijumlah?</p>
  <h4>Batas Cakupan</h4><p>Sistem satu poros sederhana; sistem beroda gigi dibahas konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi energi kinetik Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Merancang roda gila penuh tanpa memperhitungkan rotor besar motor penggerak.</p>
  </details>
  <details>
  <summary><h3>D. Faktor tambahan keamanan dan koreksi jari-jari lengan/hub</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengingat aturan praktis bahwa jari-jari dan hub menyumbang sekitar 10%–15% inersia roda gila rim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat aturan praktis bahwa jari-jari dan hub menyumbang sekitar 10%–15% inersia roda gila rim.</p>
  <h4>Poin bahasan</h4><p>Pendekatan praktis: I_rim ≈ 0,85–0,90 · I_total bila menggunakan roda gila berjari-jari.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam rancangan roda gila klasik berjari-jari, rim luar menyumbang sebagian besar inersia (sekitar 85–90%), sehingga hanya porsi tersebut yang dipakai menghitung luas penampang rim (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan I_perlu dengan 0,90 untuk menaksir target massa rim awal, sementara 10% sisanya disumbangkan hub dan jari-jari (spokes).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target total I = 60 kg·m² dengan asumsi 90% berasal dari rim, rim dirancang menampung 54 kg·m²; pada R = 0,6 m, massa rim m_rim = 54/0,36 = 150 kg. Latihan: Mengapa pendekatan 90% ini tidak akurat bila roda gila berbentuk cakram rata pejal?</p>
  <h4>Batas Cakupan</h4><p>Panduan proporsi rekayasa awal sebelum gambar detail CAD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke tegangan rim Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jari-jari dan hub memiliki massa nol saat menghitung berat total poros.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas energi kinetik tersimpan total E_mean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat rasio sederhana antara fluktuasi energi ΔE dan energi kinetik rata-rata E_mean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat rasio sederhana antara fluktuasi energi ΔE dan energi kinetik rata-rata E_mean.</p>
  <h4>Poin bahasan</h4><p>E_mean = ½ I ω_mean² → ΔE = 2 · C_s · E_mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ΔE = 2·C_s·E_mean menegaskan bahwa untuk membatasi fluktuasi kecepatan hingga 1% (C_s = 0,01), roda gila harus menyimpan energi kinetik rata-rata sebesar 50 kali lipat besar fluktuasi energinya (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan E_mean = ΔE / (2·C_s) untuk memperkirakan besar cadangan energi total yang berputar di poros mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meredam denyut ΔE = 1.000 J hingga C_s = 0,01, energi kinetik rata-rata yang harus berputar adalah E_mean = 1.000 / 0,02 = 50.000 J (50 kJ)! Latihan: Hitung E_mean bila C_s dilonggarkan menjadi 0,10.</p>
  <h4>Batas Cakupan</h4><p>Membantu pemahaman fisis cadangan energi.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan analisis cadangan beban kejut Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira roda gila hanya perlu menyimpan energi sebesar ΔE saja.</p>
  </details>
  <details>
  <summary><h3>F. Contoh perhitungan perbandingan massa rim besi cor vs baja pada I sama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengurangan ukuran penampang rim ketika bahan diganti dari besi cor ke baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pengurangan ukuran penampang rim ketika bahan diganti dari besi cor ke baja.</p>
  <h4>Poin bahasan</h4><p>I = 25 kg·m², R_mean = 0,50 m → m_rim = 100 kg; ρ_besi cor = 7.200 vs ρ_baja = 7.850 kg/m³.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan massa rim tetap m = I/R², material berdensitas lebih tinggi menghasilkan luas penampang rim sedikit lebih ramping sekaligus ketahanan tarik sentrifugal jauh lebih besar (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung volume V = m/ρ, bagi dengan keliling 2π·R_mean untuk mendapatkan luas penampang A.</p>
  <h4>Contoh &amp; latihan</h4><p>Keliling rata-rata = 3,142 m. Besi cor (ρ = 7.200) butuh A = 100/(7.200×3,142) = 44,2 cm²; baja (ρ = 7.850) hanya butuh A = 40,5 cm² (lebih ramping 8,3%) dengan batas kecepatan tepi aman hampir dua kali lipat! Latihan: Hitung luas penampang A jika dibuat dari paduan aluminium ρ = 2.700 kg/m³.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan material awal; detail coran dan hub ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5.B langsung ke Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira roda gila aluminium akan lebih ringan massanya untuk nilai I dan radius R yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemosisian Roda Gila dalam Siklus Mesin Penumbuk dan Kompresor</h2></summary>
<p><strong>Catatan:</strong> Menentukan posisi poros terbaik untuk memasang roda gila guna menghemat ukuran, mengurangi torsi kejut gearbox, dan menstabilkan beban.</p>
  <details>
  <summary><h3>A. Aturan emas: pasang sedekat mungkin dengan sumber denyut atau di poros cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menimbang dua lokasi pemasangan utama: dekat beban kejut vs di poros putaran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang dua lokasi pemasangan utama: dekat beban kejut vs di poros putaran tinggi.</p>
  <h4>Poin bahasan</h4><p>I_ekuivalen = I_cepat · (ω_cepat / ω_lambat)² = I_cepat · i².</p>
  <h4>Definisi &amp; notasi</h4><p>Memasang roda gila pada poros berkecepatan lebih tinggi menurunkan ukuran fisiknya sebesar kuadrat rasio transmisi i², sementara memasangnya dekat beban kejut melindungi roda gigi di belakangnya (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua prioritas: (1) lindungi sabuk/gearbox dari lonjakan torsi → pasang di sisi beban kejut; (2) hemat berat roda gila → pasang di sisi poros cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila 1 kg·m² di poros input motor (1.500 rpm) bertindak setara 25 kg·m² di poros output (300 rpm, rasio i = 5), tetapi roda gigi reduksi harus sanggup memikul seluruh torsi kejut beban! Latihan: Hitung rasio penghematan inersia jika rasio sabuk/pulley i = 4.</p>
  <h4>Batas Cakupan</h4><p>Analisis rasio kecepatan tanpa slip sabuk.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada tata letak punch press Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang roda gila kecil hanya di poros motor pada punch press berat sehingga roda gigi reduksinya patah akibat beban kejut.</p>
  </details>
  <details>
  <summary><h3>B. Tata letak roda gila pada mesin penumbuk (punch press) klasik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa punch press berkapasitas besar meletakkan roda gila di poros engkol atau poros antara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa punch press berkapasitas besar meletakkan roda gila di poros engkol atau poros antara.</p>
  <h4>Poin bahasan</h4><p>Motor → sabuk → roda gila (berkopling) → poros engkol → ram penekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin penumbuk berdaya besar, motor kecil mengisi energi roda gila selama fase jeda panjang; saat kopling aktif, roda gila langsung melepas energinya ke ram tanpa membebani motor (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti aliran energi: fase jeda (motor → roda gila); fase potong (roda gila → ram); cek posisi kopling berada sesudah roda gila agar roda gila tetap berputar penuh setiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan kopling sebelum roda gila akan memaksa motor mempercepat dan mengerem roda gila raksasa setiap pukulan — langsung merusak motor dan membakar kopling! Latihan: Mengapa sabuk V sering dipakai di antara motor dan roda gila punch press?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi mekanis standar tanpa sistem hidrolik.</p>
  <h4>Keterkaitan</h4><p>Diperdalam perhitungan angkanya di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan putaran roda gila setiap kali operator menekan rem berhenti siklus tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Pemosisian roda gila pada kompresor torak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan pemasangan puli-roda gila gabungan di poros engkol kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemasangan puli-roda gila gabungan di poros engkol kompresor.</p>
  <h4>Poin bahasan</h4><p>Denyut beban kompresi periodik; puli sabuk sekaligus difungsikan sebagai rim roda gila.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompresor torak berkecepatan sedang, roda gila ditempatkan langsung di poros engkol kompresor sehingga fluktuasi torsi kompresi teredam di sumbernya sebelum mencapai sabuk dan motor penggerak (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain puli penggerak kompresor dengan rim lebih tebal dan berjari-jari kipas agar berfungsi ganda sebagai roda gila sekaligus pendingin silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Puli besi cor Ø450 mm bermassa 18 kg pada kompresor udara 2 HP menyerap lonjakan kompresi langkah naik sehingga arus listrik motor tetap rata tanpa kedipan tajam. Latihan: Sebutkan 2 manfaat menempatkan roda gila sekaligus sebagai puli kipas di kompresor.</p>
  <h4>Batas Cakupan</h4><p>Konsep desain industri ringan-sedang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan kompresor dua silinder Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang sabuk tegang berlebih tanpa roda gila yang memadai sehingga sabuk cepat melompat dan aus.</p>
  </details>
  <details>
  <summary><h3>D. Efek jarak terhadap bantalan dan lendutan poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahaya menggantung roda gila berat terlalu jauh (overhung) di ujung poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahaya menggantung roda gila berat terlalu jauh (overhung) di ujung poros.</p>
  <h4>Poin bahasan</h4><p>Momen lentur M = W · L; sebaiknya diapit dua bantalan atau sedekat mungkin ke bantalan utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa roda gila yang besar menimbulkan beban gravitasi dan getaran giroskopik yang melendutkan poros jika dipasang menggantung jauh dari bantalan terdekat (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan bidang tengah roda gila sedekat mungkin dengan rumah bantalan; untuk massa ratusan kilogram, apit roda gila di antara dua bantalan penyangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila bermassa 200 kg (1.962 N) yang digantung 0,30 m dari bantalan menciptakan momen lentur konstan 589 N·m yang berulang bolak-balik di setiap putaran poros! Latihan: Mengapa posisi tengah di antara dua bantalan sangat mengurangi defleksi poros?</p>
  <h4>Batas Cakupan</h4><p>Prinsip tata letak poros; perhitungan fatik poros ada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan ruang fisik Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan momen lentur berat roda gila karena mengira poros hanya menerima torsi puntir.</p>
  </details>
  <details>
  <summary><h3>E. Kebutuhan pelindung (guard) dan arah orientasi roda gila</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menekankan aspek keselamatan mekanis dasar di sekitar roda gila berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan aspek keselamatan mekanis dasar di sekitar roda gila berputar.</p>
  <h4>Poin bahasan</h4><p>Selubung pengaman baja, penyelarasan sumbu, hindari risiko pecahan rim.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik tersimpan dalam roda gila dapat mencapai puluhan hingga ratusan kilojoule sehingga pelindung mekanis (flywheel guard) wajib dipasang menutup seluruh perimeter putarnya (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ruang bebas antara guard dan rim luar, pastikan ventilasi panas tidak terhalang, serta beri tanda arah putaran yang jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila 150 kg berkecepatan linier tepi 25 m/s menyimpan energi kinetik lebih dari 46 kJ — setara energi tumbukan mobil kecil pada kecepatan rendah! Latihan: Mengapa celah pemeliharaan di guard harus memakai sakelar pengaman?</p>
  <h4>Batas Cakupan</h4><p>Aspek keselamatan dasar tingkat buku ajar.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian tata letak sebelum melihat perataan multi-silinder Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan mesin uji tanpa memasang penutup roda gila.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Diagram Momen Puntir Mesin Multi Silinder Sekilas sebagai Perataan Alami</h2></summary>
<p><strong>Catatan:</strong> Memperlihatkan bagaimana penumpukan fase pembakaran antar-silinder memangkas fluktuasi energi dan ukuran roda gila.</p>
  <details>
  <summary><h3>A. Prinsip superposisi diagram momen puntir antar-silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjumlahkan kurva torsi silinder tunggal yang digeser fase sudut engkolnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan kurva torsi silinder tunggal yang digeser fase sudut engkolnya.</p>
  <h4>Poin bahasan</h4><p>T_total(θ) = Σ T_i(θ − φ_i), dengan jarak sudut pengapian φ = θ_siklus / z_sil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin multi-silinder, setiap silinder memiliki bentuk diagram momen puntir identik yang digeser secara seragam sepanjang siklus sehingga puncak pembakaran satu silinder menutup lembah kompresi silinder lain (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak pengapian: 4-tak = 720° / z_silinder; 2-tak = 360° / z_silinder, lalu jumlahkan ordinat torsinya di setiap sudut θ.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 4 silinder 4-tak memiliki jarak pengapian 720°/4 = 180° (tiap setengah putaran ada satu langkah usaha!); motor 6 silinder berjarak 120° sehingga langkah usaha saling tumpang tindih! Latihan: Hitung jarak sudut pengapian untuk mesin 3 silinder 4-tak dan 8 silinder 4-tak.</p>
  <h4>Batas Cakupan</h4><p>Persamaan gerak multi-silinder penuh berada di Buku 55–56 sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kompresor dua silinder Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua silinder mesin 4-silinder menembak bersamaan sehingga torsi puncaknya empat kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan drastis koefisien fluktuasi energi C_e</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan angka orde C_e dari 1 silinder hingga 6 dan 8 silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan angka orde C_e dari 1 silinder hingga 6 dan 8 silinder.</p>
  <h4>Poin bahasan</h4><p>4-tak: 1 sil (~1,3–2,0) → 2 sil (~0,6–1,0) → 4 sil (~0,08–0,15) → 6 sil (~0,04–0,08).</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan jumlah silinder menurunkan koefisien fluktuasi energi C_e secara jauh lebih cepat dari proporsional karena energi tidak lagi menumpuk pada satu seperempat siklus saja (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai C_e tipikal di atas saat merencanakan berat roda gila untuk dua kandidat arsitektur mesin berdaya sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada daya dan putaran yang sama, beralih dari mesin 1 silinder (C_e ≈ 1,30) ke 4 silinder (C_e ≈ 0,10) memangkas ΔE dan kebutuhan inersia roda gila hingga lebih dari 10 kali lipat! Latihan: Mengapa mesin mobil modern 4–6 silinder memiliki roda gila relatif tipis?</p>
  <h4>Batas Cakupan</h4><p>Angka panduan perbandingan orde; nilai aktual bergantung geometri pembakaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi definisi C_e Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan mesin 4 silinder membutuhkan roda gila 4 kali lebih berat daripada mesin 1 silinder.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan motor 2-tak dan 4-tak dalam kehalusan torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan keuntungan frekuensi langkah usaha motor 2-tak dibanding 4-tak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keuntungan frekuensi langkah usaha motor 2-tak dibanding 4-tak.</p>
  <h4>Poin bahasan</h4><p>2-tak: 1 usaha setiap 360°; 4-tak: 1 usaha setiap 720°.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan jumlah silinder yang sama, motor 2-tak menghasilkan dua kali lebih banyak pulsa usaha per putaran poros sehingga umumnya memiliki fluktuasi torsi jauh lebih kecil dibanding motor 4-tak (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan interval pengapian: 1 silinder 2-tak (360°) vs 2 silinder 4-tak (360° jika rata) untuk melihat kesetaraan periode pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 3 silinder 2-tak memiliki jarak pengapian 120° — setara dengan kehalusan interval pengapian mesin 6 silinder 4-tak! Latihan: Berapa jumlah silinder motor 4-tak yang dibutuhkan agar interval pengapiannya sama dengan motor 4 silinder 2-tak?</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan interval pulsa torsi tanpa aspek emisi atau efisiensi termal.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan definisi siklus Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan perbedaan pembagi 360° vs 720° saat membandingkan C_e mesin 2-tak dan 4-tak.</p>
  </details>
  <details>
  <summary><h3>D. Peran sisa roda gila pada mesin multi-silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa mesin 6 silinder pun tetap memasang roda gila ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mesin 6 silinder pun tetap memasang roda gila ringan.</p>
  <h4>Poin bahasan</h4><p>Permukaan gesek kopling, cincin gigi starter, peredam transien akselerasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Meski perataan alami antar-silinder membuat C_e sangat kecil, mesin multi-silinder tetap mempertahankan roda gila sebagai permukaan gesek kopling, dudukan gigi starter, dan penstabil putaran idle rendah (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga fungsi sekunder: starter ring gear, bidang kopling, dan stabilitas putaran stasioner saat beban AC menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mobil penumpang 4 silinder, roda gila 6–9 kg sudah cukup meredam getaran idle 750 rpm sekaligus berfungsi sebagai bidang tekan kopling kering. Latihan: Mengapa mesin mobil balap memakai roda gila jauh lebih ringan dari mobil harian?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan praktis aplikasi otomotif sekilas.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengaruh arus start motor Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melepas seluruh roda gila pada mesin 4 silinder berharap mobil lebih responsif tanpa memikirkan kestabilan putaran idle.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan dengan penyeimbangan getaran dan batas Buku 52</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan perataan torsi (flywheel) dari penyeimbangan gaya kocok (counterweight/balancing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perataan torsi (flywheel) dari penyeimbangan gaya kocok (counterweight/balancing).</p>
  <h4>Poin bahasan</h4><p>Roda gila meratakan pulsa torsi rotasi; balancing meratakan gaya inersia translasi/sentrifugal.</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah berat roda gila tidak pernah bisa menghilangkan getaran akibat ketidakseimbangan massa torak bolak-balik; masalah penyeimbangan gaya dan kopel inersia dibahas penuh di Buku 55 (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis sumber getaran: pulsa putaran memperlambat/mempercepat → roda gila; getaran mengguncang rangka lurus naik-turun → balancing silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin 1 silinder tetap akan bergetar hebat pada dudukannya meskipun dipasangi roda gila 100 kg apabila bobot penyeimbang (counterweight) poros engkolnya tidak sesuai. Latihan: Sebutkan buku rujukan lanjutan untuk analisis penyeimbangan gaya sendi multi-silinder.</p>
  <h4>Batas Cakupan</h4><p>Penegasan batas cakupan terhadap Buku 55 dan 56.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian struktur seri Kinematika dan Dinamika Mesin.</p>
  <h4>Kesalahan umum</h4><p>Memperberat roda gila untuk mengatasi getaran rangka akibat ketidakseimbangan massa piston.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Rasio Batang Penghubung terhadap Bentuk Momen Puntir Torak</h2></summary>
<p><strong>Catatan:</strong> Melihat bagaimana perbandingan panjang connecting rod terhadap radius engkol (λ = l/r) memodifikasi simetri diagram momen puntir.</p>
  <details>
  <summary><h3>A. Definisi rasio batang penghubung n = l/r dan sudut miring φ</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami parameter geometri slider-crank yang menentukan kemiringan batang penghubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami parameter geometri slider-crank yang menentukan kemiringan batang penghubung.</p>
  <h4>Poin bahasan</h4><p>n = l / r (biasanya 3,0–4,5 pada mesin torak); sin φ = (sin θ) / n.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio panjang batang penghubung terhadap jari-jari engkol n = l/r mengontrol seberapa miring batang menekan dinding silinder dan seberapa tidak simetris percepatan torak antara TMA dan TMB (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n = l/r dari gambar poros engkol; makin kecil n (batang makin pendek), makin besar sudut miring maksimum φ_max = sin⁻¹(1/n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4,0 (misal l = 200 mm, r = 50 mm): sudut miring maksimum φ_max = asin(0,25) = 14,5°; bila diperpendek menjadi n = 3,0, φ_max melonjak ke 19,5°! Latihan: Hitung φ_max untuk n = 3,5.</p>
  <h4>Batas Cakupan</h4><p>Analisis kinematika slider-crank satu silinder tanpa eksentrisitas pin.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi bentuk diagram momen puntir Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua posisi engkol θ menghasilkan gaya tangensial sebanding sin θ murni.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan lengan momen efektif torsi torak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan faktor koreksi rasio batang penghubung pada momen puntir T_gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan faktor koreksi rasio batang penghubung pada momen puntir T_gas.</p>
  <h4>Poin bahasan</h4><p>T_gas(θ) = F_p · r · [sin θ + sin(2θ) / (2√(n² − sin² θ))].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen puntir yang dihasilkan gaya piston F_p tidak hanya proporsional terhadap sin θ, melainkan memuat suku kedua harmonik ganda yang memiringkan puncak torsi mendekati TMA (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi faktor geometri G(θ) = sin θ + sin(2θ)/(2n) (pendekatan n cukup besar) pada beberapa sudut kunci: 30°, 60°, 90°, 120°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 60° dan n = 4: sin 60° = 0,866 dan suku koreksi sin 120°/(8) = 0,108 (+12,5% lebih besar dari pendekatan engkol tak terhingga!). Pada θ = 120°, suku koreksi bernilai −0,108 (lebih kecil). Latihan: Hitung faktor koreksi pada θ = 45° untuk n = 3,5.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan suku harmonik kedua untuk sudut θ sepanjang satu langkah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa puncak diagram T_gas lebih maju dari θ = 90°.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku kedua sehingga menaksir puncak torsi gas terlalu rendah di awal langkah ekspansi.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh n terhadap gaya inersia bolak-balik harmonik kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa rasio n lebih kecil memperbesar puncak percepatan torak di TMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa rasio n lebih kecil memperbesar puncak percepatan torak di TMA.</p>
  <h4>Poin bahasan</h4><p>a_p ≈ r·ω²·(cos θ + cos(2θ)/n).</p>
  <h4>Definisi &amp; notasi</h4><p>Di titik mati atas (θ = 0°), percepatan piston adalah r·ω²·(1 + 1/n), sehingga memperpendek batang penghubung (n kecil) memperbesar denyut torsi inersia secara nyata pada putaran tinggi (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio 1/n di TMA dan bandingkan nilainya terhadap percepatan harmonik murni (n → ∞).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n = 3,5, percepatan di TMA menjadi 28,6% lebih besar daripada gerak harmonik sederhana (1 + 1/3,5 = 1,286), sedangkan di TMB justru turun 28,6% (0,714)! Latihan: Hitung faktor percepatan TMA dan TMB bila n diperpanjang menjadi 4,5.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen percepatan harmonik pertama dan kedua.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan torsi inersia Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap percepatan piston selalu simetris besarnya antara TMA dan TMB.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran sudut puncak torsi dan dampaknya pada C_e</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan kemiringan batang pendek ke kenaikan fluktuasi energi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kemiringan batang pendek ke kenaikan fluktuasi energi maksimum.</p>
  <h4>Poin bahasan</h4><p>n kecil → torsi lebih tajam terkumpul di awal langkah usaha → C_e cenderung sedikit naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin pendek batang penghubung, semakin tajam konsentrasi momen puntir di dekat awal langkah ekspansi dan semakin tinggi komponen gaya samping pada dinding silinder (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva T(θ) untuk n = 3 dan n = 5 pada grafik yang sama untuk melihat kenaikan puncak awal dan penurunan bagian ekor.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih n = 3,0 dibanding n = 4,5 menambah kompak tinggi blok mesin, namun mengorbankan kehalusan torsi dan menaikkan gesekan dinding silinder akibat sudut φ lebih lebar. Latihan: Sebutkan 1 keuntungan mekanis bila n diperbesar dari 3,2 menjadi 4,2.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tren desain mekanis tingkat buku ajar.</p>
  <h4>Keterkaitan</h4><p>Kembali ke penentuan ΔE pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih batang penghubung sependek mungkin semata-mata demi menghemat tinggi rangka tanpa memeriksa sudut φ.</p>
  </details>
  <details>
  <summary><h3>E. Pedoman praktis memilih rasio batang penghubung pada desain awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui rentang aman n yang umum dipakai pada mesin industri dan kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui rentang aman n yang umum dipakai pada mesin industri dan kompresor.</p>
  <h4>Poin bahasan</h4><p>Kompresor/mesin stasioner: n = 3,5–4,5; mesin kompak berputaran tinggi: n ≈ 3,0–3,5.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam praktik rekayasa mekanikal, rasio batang penghubung dipilih di rentang 3,0 hingga 4,5 guna menyeimbangkan kekompakan tinggi mesin terhadap kehalusan torsi dan rendahnya gaya gesek samping piston (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa n ≥ 3,0 agar sudut miring φ selalu terjaga di bawah ~19,5° dan tekanan samping torak tetap wajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor udara stasioner berlangkah 100 mm (r = 50 mm) umumnya memakai batang sepanjang 190–210 mm (n = 3,8–4,2) untuk menekan keausan liner. Latihan: Tentukan rentang panjang batang penghubung ideal untuk engkol berjari-jari r = 40 mm.</p>
  <h4>Batas Cakupan</h4><p>Panduan proporsi rekayasa awal.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan slider-crank sebelum kasus punch press Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Merancang n = 2,0 yang membuat gaya dorong dinding silinder sangat besar dan berisiko macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Roda Gila pada Mesin Penumbuk (Punch Press) dan Siklus Beban Kejutnya</h2></summary>
<p><strong>Catatan:</strong> Analisis klasik penentuan roda gila pada mesin potong/tumbuk pelat logam yang menyerap energi sangat besar dalam waktu sangat singkat.</p>
  <details>
  <summary><h3>A. Karakteristik siklus daya punch press: jeda panjang, kerja sekejap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan siklus pengisian energi lambat dari motor terhadap pelepasan energi tajam saat melubangi pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan siklus pengisian energi lambat dari motor terhadap pelepasan energi tajam saat melubangi pelat.</p>
  <h4>Poin bahasan</h4><p>Kerja pelubangan E_punch = ½ · F_max · t (atau faktor k_f · F_max · t), durasi ~10%–20% siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dengan motor pembakaran yang menghasilkan lonjakan daya positif, mesin penumbuk memiliki beban kejut negatif yang besar dan sangat singkat sehingga roda gila bertindak sebagai baterai energi mekanis (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi pelubangan per langkah dari gaya geser maksimum F_max = π·d·t·τ_u dan tebal pelat t (sering didekati energi potong E_p = F_max·t·f_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Melubangi lubang Ø25 mm pada pelat baja t = 10 mm (τ_u = 350 MPa): luas geser = π×25×10 = 785,4 mm² → F_max = 274,9 kN! Jika energi potong efektif E_p = 0,5×274.900×0,010 = 1.375 J terjadi dalam 0,15 siklus, daya rata-rata motor hanya butuh sebagian kecil dari puncak potong. Latihan: Hitung F_max bila tebal pelat turun menjadi 6 mm.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi gaya potong segitiga; kurva geser material detail di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tata letak punch press Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor listrik berdasarkan daya puncak saat melubangi pelat (puluhan kW) alih-alih daya rata-rata siklus.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung daya motor penggerak rata-rata punch press</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan daya kontinu minimum motor listrik dari laju pukulan dan efisiensi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daya kontinu minimum motor listrik dari laju pukulan dan efisiensi mekanis.</p>
  <h4>Poin bahasan</h4><p>P_motor = (E_punch · n_pukulan_per_menit) / (60 · η).</p>
  <h4>Definisi &amp; notasi</h4><p>Motor penggerak punch press hanya perlu menyediakan daya rata-rata yang cukup untuk mengganti energi hilang per siklus beserta kerugian gesek mekanis η (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah laju pukulan ke pukulan per detik, kalikan dengan energi per pukulan E_p, lalu bagi dengan efisiensi mekanis η (tipikal 0,70–0,85).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila E_p = 1.375 J dilakukan 30 pukulan/menit (0,5 pukulan/s) dengan η = 0,75: daya motor P = (1.375×0,5)/0,75 = 917 W (pilih motor standar 1,1 kW atau 1,5 kW!). Latihan: Hitung daya motor yang dibutuhkan bila laju pukulan dinaikkan menjadi 60 pukulan/menit.</p>
  <h4>Batas Cakupan</h4><p>Belum termasuk arus start awal beban berat Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kesalahan memakai daya rata-rata sebagai torsi puncak Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai efisiensi 100% sehingga motor kelebihan beban dan panas.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung energi fluktuasi ΔE yang benar-benar diambil dari roda gila</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi energi yang ikut disumbang motor selama durasi pelubangan berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi energi yang ikut disumbang motor selama durasi pelubangan berlangsung.</p>
  <h4>Poin bahasan</h4><p>ΔE = E_punch · (1 − θ_potong / 360°).</p>
  <h4>Definisi &amp; notasi</h4><p>Selama perkakas memotong pelat pada sudut θ_potong, motor tetap ikut mendorong sehingga bagian energi yang wajib dilepas roda gila adalah sisa porsi di luar sumbangan motor (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi sudut potong f_p = θ_potong/360° (bila mesin bekerja sekali tiap putaran), lalu hitung ΔE = E_punch · (1 − f_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_p = 1.375 J dan durasi potong mencakup θ_potong = 36° (10% dari satu siklus 360°): motor menyumbang 137,5 J dan roda gila melepas ΔE = 1.375 × 0,90 = 1.237,5 J! Latihan: Hitung ΔE jika sudut potong diperpanjang menjadi 72°.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk motor torsi relatif rata pada satu siklus.</p>
  <h4>Keterkaitan</h4><p>Memperjelas contoh penentuan ΔE Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil seluruh E_punch tanpa memperhatikan apakah sudut potong cukup lebar atau tidak.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung ukuran roda gila untuk penurunan kecepatan 10%–20%</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan inersia I dan massa rim dari fluktuasi energi ΔE serta batas penurunan kecepatan C_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan inersia I dan massa rim dari fluktuasi energi ΔE serta batas penurunan kecepatan C_s.</p>
  <h4>Poin bahasan</h4><p>I = ΔE / (ω_mean² · C_s); pada punch press C_s tipikal 0,10–0,20.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena mesin penumbuk mengizinkan penurunan kecepatan yang cukup terasa di setiap pukulan, koefisien C_s = 0,10 hingga 0,20 memungkinkan ukuran roda gila tetap kompak dan ekonomis (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω_mean (atau nyatakan batas ω_max dan ω_min langsung), hitung I = ΔE/(ω_mean²·C_s), lalu tentukan massa rim m = I/R².</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ΔE = 1.238 J, putaran roda gila N = 240 rpm (ω_mean = 25,13 rad/s), dan target C_s = 0,12: I = 1.238 / (631,7 × 0,12) = 16,3 kg·m²; pada radius rim R = 0,45 m, massa rim m = 16,3 / 0,2025 = 80,6 kg! Latihan: Berapa massa rim jika roda gila dipasang di poros cepat 480 rpm?</p>
  <h4>Batas Cakupan</h4><p>Asumsi C_s kecil-sedang cukup akurat memakai rumus ω_mean².</p>
  <h4>Keterkaitan</h4><p>Menyambung ke contoh cadangan energi Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus tepat di N_max (misal 240 rpm dianggap maksimum padahal itu rata-rata) tanpa cek selisih.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa mesin penumbuk sering melambat tajam jika pukulan dipercepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengecek kecukupan waktu pengisian ulang energi roda gila di antara dua pukulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kecukupan waktu pengisian ulang energi roda gila di antara dua pukulan.</p>
  <h4>Poin bahasan</h4><p>Waktu jeda minimum t_jeda ≥ ΔE / (P_motor · η).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila operator mempercepat frekuensi pukulan melebihi kapasitas pengisian daya motor, kecepatan awal roda gila akan terus turun dari siklus ke siklus hingga akhirnya mesin macet (stalled) di tengah pelubangan (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi yang hilang per detik dengan daya bersih yang masuk dari motor untuk memastikan keseimbangan positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila motor 1,1 kW (daya bersih ~825 W) melayani ΔE = 1.238 J, waktu pengisian minimum adalah 1.238/825 = 1,50 s per pukulan (maksimal 40 pukulan/menit)! Latihan: Apa yang terjadi jika mesin tersebut dipaksa bekerja 50 pukulan/menit terus-menerus?</p>
  <h4>Batas Cakupan</h4><p>Batas keseimbangan energi makro.</p>
  <h4>Keterkaitan</h4><p>Menutup bab punch press sebelum koreksi kesalahan daya rata-rata Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar massa roda gila berharap bisa menaikkan laju pukulan maksimum padahal motor penggeraknya yang kurang daya.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi torsi puncak poros engkol pada saat pelubangan punch press</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi puncak yang wajib ditahan poros engkol dan kopling tepat di belakang roda gila.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi puncak yang wajib ditahan poros engkol dan kopling tepat di belakang roda gila.</p>
  <h4>Poin bahasan</h4><p>T_max = F_max · r_engkol · sin θ_masuk (atau lengan efektif maksimum).</p>
  <h4>Definisi &amp; notasi</h4><p>Walaupun daya motor rata-rata punch press kecil, torsi kejut saat perkakas menekan pelat dapat mencapai ribuan newton-meter pada poros engkol di belakang roda gila (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F_max = π·d·t·τ_u, lalu kalikan dengan jari-jari eksentrik engkol r_e dan faktor sudut sin θ saat pisau mulai menyentuh pelat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F_max = 274,9 kN, langkah engkol 100 mm (r_e = 0,05 m), dan sudut kontak θ = 30° (sin 30° = 0,5): torsi puncak poros engkol mencapai T_max = 274.900 × 0,05 × 0,5 = 6.873 N·m! Latihan: Hitung T_max jika sudut kontak terjadi lebih awal pada θ = 45°.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan torsi puncak di sisi beban kejut.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan pemosisian roda gila Bab 6.B dan peringatan Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran poros engkol punch press memakai torsi rata-rata motor listrik 1,1 kW.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Memakai Daya Rata-Rata sebagai Momen Puntir Konstan</h2></summary>
<p><strong>Catatan:</strong> Meluruskan kekeliruan desain umum yang menganggap poros mesin berdenyut hanya menanggung torsi rata-rata T_mean.</p>
  <details>
  <summary><h3>A. Perbandingan besar torsi puncak terhadap torsi rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan berapa kali lipat torsi puncak T_max melampaui T_mean pada mesin satu silinder maupun punch press.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan berapa kali lipat torsi puncak T_max melampaui T_mean pada mesin satu silinder maupun punch press.</p>
  <h4>Poin bahasan</h4><p>Faktor puncak k_p = T_max / T_mean (bisa mencapai 3× hingga 10×).</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun daya rata-rata hanya menentukan konsumsi energi total, kekuatan poros, pasak, kopling, dan baut pengikat wajib dirancang menghadapi torsi puncak T_max yang berulang di setiap siklus (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur rasio k_p = T_max / T_mean langsung dari grafik diagram momen puntir sebelum memulai desain elemen transmisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 1 silinder 4-tak berdaya 10 kW pada 1.500 rpm memiliki T_mean = 63,7 N·m, namun torsi puncak pembakarannya dapat melonjak hingga 250–380 N·m (4–6 kali lipat!)! Latihan: Jika poros hanya didesain untuk T_mean = 63,7 N·m, jelaskan mengapa pasaknya cepat patah.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan rekayasa beban dinamis dasar.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi salah tafsir penggunaan rumus Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling dan diameter poros hanya memakai angka torsi katalog dari rumus 9.550·P/N tanpa faktor kejut.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa arus listrik motor tampak rata padahal torsi beban melonjak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peran penyangga roda gila yang menyembunyikan denyut beban dari sisi sumber listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran penyangga roda gila yang menyembunyikan denyut beban dari sisi sumber listrik.</p>
  <h4>Poin bahasan</h4><p>Roda gila menyerap lonjakan tinggi dan menggantinya secara perlahan ke motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin beroda gila tepat ukuran, daya yang diminta dari jaringan listrik tampak tenang di sekitar P_mean karena puncak kebutuhan mekanis ditutup sementara oleh penurunan energi kinetik roda gila (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan pemeriksaan dua lokasi berbeda: poros antara motor → roda gila (relatif halus), dan poros antara roda gila → beban tumbuk (penuh torsi puncak tajam!).</p>
  <h4>Contoh &amp; latihan</h4><p>Sabuk motor punch press 1,5 kW hanya menyalurkan torsi ~10 N·m, tetapi poros engkol di belakang roda gila menyalurkan torsi kejut lebih dari 3.000 N·m saat menekan pelat! Latihan: Di sisi mana kopling pembatas beban harus dipasang?</p>
  <h4>Batas Cakupan</h4><p>Gambaran aliran torsi sebelum dan sesudah roda gila.</p>
  <h4>Keterkaitan</h4><p>Meneruskan tata letak Bab 6.A–B.</p>
  <h4>Kesalahan umum</h4><p>Memasang poros tipis yang sama di belakang roda gila hanya karena mengacu pada tenaga kuda motor penggerak.</p>
  </details>
  <details>
  <summary><h3>C. Contoh fatal pemilihan diameter poros hanya dari T_mean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung selisih tegangan geser puntir nyata terhadap perkiraan salah berbasis torsi rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih tegangan geser puntir nyata terhadap perkiraan salah berbasis torsi rata-rata.</p>
  <h4>Poin bahasan</h4><p>τ = 16·T / (π·d³) → tegangan naik sebanding lurus dengan faktor puncak T_max/T_mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena tegangan puntir maksimum berbanding lurus terhadap torsi puncak, penggunaan T_mean tanpa memperhitungkan bentuk diagram momen puntir menghasilkan kesalahan taksiran keamanan sebesar beberapa ratus persen (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan puntir menggunakan T_max dari diagram momen puntir (atau kalikan T_mean dengan faktor kejut sesuai jumlah silinder dan tipe beban).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja Ø30 mm (τ = 16·T / (π·30³)) yang menerima T_mean = 100 N·m tampak aman di 18,9 MPa; tetapi saat menerima puncak pembakaran 500 N·m, tegangan melonjak ke 94,3 MPa! Latihan: Berapa diameter poros minimum bila tegangan izin dibatasi 50 MPa pada T_max = 500 N·m?</p>
  <h4>Batas Cakupan</h4><p>Hitungan torsi murni; beban lentur gabungan dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan kegagalan fatik komponen poros.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa memperbesar faktor keamanan 1,2 saja sudah cukup untuk mesin 1 silinder.</p>
  </details>
  <details>
  <summary><h3>D. Dampak denyut torsi terhadap getaran torsional dan kebisingan roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa roda gigi cepat aus bila torsi berbalik tanda di setiap siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa roda gigi cepat aus bila torsi berbalik tanda di setiap siklus.</p>
  <h4>Poin bahasan</h4><p>Torsi negatif membuat gigi terlepas dan menabrak sisi sebaliknya (gear rattle/hammering).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila momen puntir memotong sumbu nol menjadi negatif di setiap siklus, kelonggaran antar-gigi (backlash) pada kotak transmisi akan memicu bunyi tumbukan berulang dan mempercepat kelelahan permukaan gigi (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah grafik T(θ) memiliki area negatif; bila ya, pertimbangkan roda gila memadai, peredam torsi karet, atau kopling fleksibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor 1 silinder tanpa roda gila memadai menimbulkan suara ketukan keras di gearbox akibat torsi berayun dari +40 N·m ke −15 N·m di setiap putaran. Latihan: Mengapa motor listrik dengan torsi positif rata tidak menimbulkan gear rattle seperti motor 1 silinder?</p>
  <h4>Batas Cakupan</h4><p>Fenomena getaran torsional pengantar; analisis frekuensi pribadi ada di buku Getaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi mesin berdenyut Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Mengira bunyi berisik gearbox selalu disebabkan oleh kurangnya oli pelumas.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa membedakan penggunaan P_mean vs T_max</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan aturan tegas kapan memakai nilai rata-rata dan kapan wajib memakai nilai puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan tegas kapan memakai nilai rata-rata dan kapan wajib memakai nilai puncak.</p>
  <h4>Poin bahasan</h4><p>Daya motor/energi termal → P_mean; Poros/pasak/baut/kopling → T_max.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas perancangan transmisi mekanis memisahkan besaran rata-rata untuk evaluasi energi dan motor dari besaran puncak untuk pemeriksaan kekuatan mekanis komponen (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan T_mean untuk menghitung W_siklus, daya listrik, dan posisi garis referensi; gunakan T_max untuk menghitung diameter poros, ukuran pasak, dan kapasitas torsi kopling.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek punch press 1,5 kW, motor dipilih dari P_mean = 1,5 kW, sedangkan pasak poros engkol dirancang menahan lonjakan T_max dari gaya potong pelat. Latihan: Besaran mana (T_mean atau T_max) yang dipakai untuk menentukan arus kabel listrik motor?</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis desain tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup bab klarifikasi sebelum menuju dimensi fisik Buku 12 di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan T_mean dan T_max pada satu lembar hitung perancangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hubungan Inersia Roda Gila dengan Bentuk Fisik Roda Gila Buku 12</h2></summary>
<p><strong>Catatan:</strong> Menjembatani hasil hitungan dinamika I (kg·m²) dari buku ini ke rancangan geometri fisik rim, jari-jari, dan hub di Elemen Mesin.</p>
  <details>
  <summary><h3>A. Tiga arsitektur fisik roda gila: cakram padat, rim berjari-jari, dan web berlubang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan efisiensi massa ketiga bentuk fisik roda gila yang umum dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi massa ketiga bentuk fisik roda gila yang umum dibuat.</p>
  <h4>Poin bahasan</h4><p>Cakram padat: I = ½ m R²; Rim cincin: I ≈ ½ m (R_o² + R_i²).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk fisik roda gila ditentukan oleh kompromi antara kebutuhan momen inersia I, batas ruang diameter luar, kemudahan pengecoran, serta keamanan kecepatan putar tinggi (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio efisiensi inersia I/(m·R_o²): rim tipis mendekati 0,90–0,95, cakram rata tepat 0,50.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target I = 10 kg·m² dan R_o = 0,50 m: roda gila rim (R_i = 0,40 m) memiliki k² = 0,205 m² sehingga butuh massa 48,8 kg, sedangkan cakram padat butuh 80 kg! Latihan: Hitung radius girasi k dari rim berdiameter luar 0,80 m dan dalam 0,64 m.</p>
  <h4>Batas Cakupan</h4><p>Pengantar geometri; gambar kerja dan toleransi pasak ada di Buku 12 (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Buku 12 Elemen Mesin.</p>
  <h4>Kesalahan umum</h4><p>Membuat roda gila pejal tebal untuk kecepatan rendah sehingga boros bahan dan memberatkan bantalan.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan lebar b dan tebal h penampang rim dari massa m_rim</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah massa rim menjadi ukuran penampang persegi panjang yang siap dicor atau dibubut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah massa rim menjadi ukuran penampang persegi panjang yang siap dicor atau dibubut.</p>
  <h4>Poin bahasan</h4><p>m_rim = ρ · (2π · R_mean) · (b · h); biasanya rasio b/h antara 0,6 hingga 2,0.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah massa rim dan radius rata-rata R_mean ditetapkan, luas penampang rim A = b·h langsung ditentukan dari massa jenis material ρ (besi cor kelabu ≈ 7.200 kg/m³, baja ≈ 7.850 kg/m³) (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung volume V = m_rim/ρ, bagi dengan keliling rata-rata 2π·R_mean untuk memperoleh luas A = b·h, lalu pilih proporsi b dan h yang proporsional terhadap ruang rangka.</p>
  <h4>Contoh &amp; latihan</h4><p>Rim besi cor (ρ = 7.200 kg/m³) bermassa 150 kg pada R_mean = 0,60 m (keliling 3,77 m) memiliki luas penampang A = 150 / (7.200×3,77) = 0,00553 m² (55,3 cm²), misal lebar b = 100 mm dan tebal h = 55 mm! Latihan: Hitung tebal h jika lebar dibatasi b = 80 mm.</p>
  <h4>Batas Cakupan</h4><p>Penampang persegi sederhana sebelum radius sudut coran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan massa rim Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan densitas besi cor (7.200) dengan aluminium (2.700) atau baja (7.850).</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan material rim berdasarkan kecepatan linier tepi aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa besi cor kelabu dibatasi di kecepatan tepi lebih rendah daripada baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa besi cor kelabu dibatasi di kecepatan tepi lebih rendah daripada baja.</p>
  <h4>Poin bahasan</h4><p>v = ω · R; batas aman tipikal besi cor ≈ 25–30 m/s, baja ≈ 50+ m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Walaupun besi cor kelabu sangat ekonomis untuk roda gila berputaran rendah hingga sedang, baja tempa atau baja tuang wajib dipilih pada kecepatan linier tepi tinggi karena ketahanan tariknya jauh melampaui besi cor (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek v = ω_max · R_outer terlebih dahulu; bila melampaui 30 m/s, segera pertimbangkan mengganti besi cor dengan baja atau memperkecil diameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila Ø1,0 m (R = 0,50 m) yang berputar 600 rpm (ω = 62,8 rad/s) memiliki kecepatan tepi v = 31,4 m/s — sudah menyentuh ambang batas aman besi cor kelabu! Latihan: Hitung kecepatan tepi pada putaran 900 rpm dengan R = 0,40 m.</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar seleksi material; perhitungan tegangan rim ringkas dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan tegangan rim Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai besi cor kelabu untuk roda gila berkecepatan tepi 60 m/s tanpa menghitung tegangan sentrifugal.</p>
  </details>
  <details>
  <summary><h3>D. Peran jari-jari (spokes) dan hub dalam mengalirkan torsi kejut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa jari-jari tidak hanya menggantung rim, tetapi menahan beban lentur torsi puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa jari-jari tidak hanya menggantung rim, tetapi menahan beban lentur torsi puncak.</p>
  <h4>Poin bahasan</h4><p>Jumlah jari-jari umumnya 4–6 (diameter kecil–sedang), penampang elips atau H.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika roda gila menyerap atau melepas energi secara tiba-tiba, seluruh torsi T_max melewati jari-jari menuju hub sehingga jari-jari mengalami tegangan lentur berulang di pangkalnya (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan transisi radius (fillet) lebar di pertemuan jari-jari dan hub untuk menekan konsentrasi tegangan serta mencegah retak coran.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila 6 jari-jari dengan penampang elips memotong hambatan udara (windage loss) lebih rendah dibanding penampang persegi tajam pada kecepatan putar tinggi. Latihan: Mengapa roda gila mesin kecil sering memakai web pelat tertutup daripada jari-jari terbuka?</p>
  <h4>Batas Cakupan</h4><p>Gambaran fungsional elemen; hitungan lengkap di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Membuat sudut pertemuan jari-jari dan rim siku tajam 90° yang memicu retak saat pengecoran.</p>
  </details>
  <details>
  <summary><h3>E. Penyeimbangan statis dan dinamis roda gila hasil produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menegaskan bahwa ketidakseimbangan massa sekecil apa pun menimbulkan gaya sentrifugal besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa ketidakseimbangan massa sekecil apa pun menimbulkan gaya sentrifugal besar.</p>
  <h4>Poin bahasan</h4><p>F_unb = m_e · e · ω².</p>
  <h4>Definisi &amp; notasi</h4><p>Roda gila yang dicor dan dibubut kasar wajib melalui uji penyeimbangan (balancing) agar pusat massanya berhimpit dengan sumbu putar poros sehingga bantalan tidak cepat rusak (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa ketidakseimbangan kecil sebesar 20 g pada radius 0,4 m menghasilkan gaya getar F = 0,02×0,4×ω² yang membahayakan pada putaran tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada putaran 1.500 rpm (ω = 157,1 rad/s), selisih massa 50 g saja di radius 0,30 m menimbulkan gaya getar sentrifugal 0,05×0,30×24.674 = 370 N yang mengguncang rangka mesin! Latihan: Mengapa lubang bor penyeimbang sering terlihat pada sisi rim roda gila mobil?</p>
  <h4>Batas Cakupan</h4><p>Pemahaman mutu perakitan dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup jembatan menuju Buku 12 sebelum studi penutup Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang roda gila hasil coran mentah tanpa proses pembubutan merata dan balancing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Penutup: Roda Gila Mesin Diesel Satu Silinder dan Gergaji Penumbuk</h2></summary>
<p><strong>Catatan:</strong> Membandingkan dua kasus nyata dengan sifat denyut berbeda: satu sumber pulsa positif (diesel) dan satu beban tumbuk negatif (gergaji/penumbuk).</p>
  <details>
  <summary><h3>A. Karakter denyut mesin diesel satu silinder berkecepatan rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat mengapa mesin diesel stasioner 1 silinder memiliki dua roda gila besar di kedua sisi engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat mengapa mesin diesel stasioner 1 silinder memiliki dua roda gila besar di kedua sisi engkol.</p>
  <h4>Poin bahasan</h4><p>Rasio kompresi tinggi → lembah negatif tajam; 4-tak → C_e besar; N rendah → ω² kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Mesin diesel satu silinder klasik menuntut roda gila sangat besar karena tiga faktor sekaligus memperberat kebutuhan inersia: rasio kompresi tinggi, satu langkah usaha per 720°, dan putaran kerja rendah (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi faktor pengali I = C_e·W / (ω²·C_s) pada diesel stasioner 600 rpm dibanding mesin bensin 3.000 rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada daya sama, putaran 600 rpm memiliki ω² sebesar 25 kali lebih kecil daripada 3.000 rpm — artinya inersia roda gila yang dibutuhkan melonjak 25 kali lipat! Latihan: Sebutkan 2 alasan mengapa mesin diesel kecil pertanian tetap menggunakan satu silinder beroda gila berat.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus terapan tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 1–5 ke mesin nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin diesel stasioner berat semata-mata karena kualitas bahan blok mesin yang tebal.</p>
  </details>
  <details>
  <summary><h3>B. Karakter denyut mesin gergaji/penumbuk beban intermiten</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan pola beban mesin penumbuk atau gergaji besi beroda gila yang terhubung ke motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pola beban mesin penumbuk atau gergaji besi beroda gila yang terhubung ke motor listrik.</p>
  <h4>Poin bahasan</h4><p>Motor mengisi merata; beban memotong tajam sesaat → roda gila menyelamatkan motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gergaji potong logam atau penumbuk mekanis, roda gila membalik peran dibanding diesel: ia tidak meratakan tenaga penggerak yang berdenyut, melainkan meratakan beban kerja luar yang berdenyut tajam (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan kurva daya masuk motor rata dan kurva daya keluar pemotongan tajam; daerah di atas garis motor adalah defisit yang dibayar roda gila.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama 20% siklus saat mata potong masuk ke logam keras, kebutuhan daya melonjak 5 kali rata-rata motor; roda gila menyerap defisit tersebut dan diisi ulang pada 80% waktu kosong berikutnya. Latihan: Apa tanda visual dan suara bahwa gergaji potong kekurangan inersia roda gila?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kualitatif dan energi makro.</p>
  <h4>Keterkaitan</h4><p>Memperluas studi punch press Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan ukuran motor listrik hingga 3× lipat padahal menambah massa rim jauh lebih murah.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan angka target C_s dan massa kedua mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkuantifikasi perbedaan ketatnya toleransi kecepatan pada generator diesel vs gergaji potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi perbedaan ketatnya toleransi kecepatan pada generator diesel vs gergaji potong.</p>
  <h4>Poin bahasan</h4><p>Diesel generator: C_s ≤ 0,01; Gergaji/penumbuk: C_s ≈ 0,10–0,15.</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun sama-sama memiliki energi fluktuasi besar, tuntutan ketenangan kecepatan generator listrik membuat diesel pembangkit memerlukan C_s 10 hingga 15 kali lebih ketat dibanding gergaji potong (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan I kedua mesin dengan memasukkan nilai ΔE dan C_s masing-masing pada satu tabel perbandingan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kedua mesin memiliki ΔE = 1.500 J dan putaran 300 rpm (ω² = 987), diesel (C_s = 0,01) membutuhkan I = 152 kg·m², sedangkan gergaji (C_s = 0,15) hanya butuh I = 10,1 kg·m²! Latihan: Hitung massa rim masing-masing jika radius girasi sama-sama k = 0,50 m.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terarah untuk intuisi skala.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ulang tabel C_s Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai ukuran C_s tunggal untuk membandingkan dua kelas mesin berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Cara kerja roda gila saat beban berubah dari tanpa beban ke beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perbedaan stabilitas sesaat (roda gila) dan stabilitas jangka panjang (governor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan stabilitas sesaat (roda gila) dan stabilitas jangka panjang (governor).</p>
  <h4>Poin bahasan</h4><p>Roda gila hanya menahan beberapa detik pertama; pengatur kecepatan menambah bahan bakar/daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin diesel, roda gila tidak dapat mencegah putaran turun permanen saat beban baru masuk; peran itu diemban governor yang menambah pasokan bahan bakar (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati respons transien 2 tahap: (1) lonjakan pertama ditahan inersia roda gila agar tidak langsung mati; (2) tuas governor membuka katup bahan bakar lebih lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu genset diesel menerima beban lampu tambahan 5 kW, roda gila memberi waktu berharga sekitar 0,5–1 detik bagi governor untuk bereaksi menaikkan suplai solar. Latihan: Mengapa generator tanpa governor tetap melambat terus meskipun roda gilanya sangat berat?</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke pembagian tugas Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 15 (Roda Gila vs Governor).</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar roda gila dapat menggantikan fungsi governor pengatur rpm.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis satu prinsip energi dari dua mesin berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyimpulkan bahwa semua roda gila mematuhi hukum kekekalan energi mekanis yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa semua roda gila mematuhi hukum kekekalan energi mekanis yang sama.</p>
  <h4>Poin bahasan</h4><p>Surplus energi → akselerasi; defisit energi → deselerasi; ΔE = I·ω²·C_s.</p>
  <h4>Definisi &amp; notasi</h4><p>Terlepas dari apakah denyut berasal dari pembakaran internal diesel maupun tumbukan pahat mesin potong, perhitungan inersia roda gila selalu berujung pada persamaan keseimbangan energi yang sama (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sumber denyut → hitung ΔE → tetapkan C_s sesuai kebutuhan → hitung I → periksa batas kecepatan tepi material.</p>
  <h4>Contoh &amp; latihan</h4><p>Alur 5 langkah tersebut berlaku seragam untuk merancang mesin diesel 1 silinder, mesin jahit industri, pompa piston, hingga mesin tempa berat. Latihan: Sebutkan 1 perbedaan utama arah aliran energi pada diesel vs punch press saat langkah kerja utama.</p>
  <h4>Batas Cakupan</h4><p>Penutup studi kasus utama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan hitung terpadu Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus terpisah untuk diesel dan punch press tanpa memahami satu prinsip ΔE yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Menghitung Inersia Perlu dari Diagram Momen Puntir Segi Empat Sederhana</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu langkah demi langkah mengubah diagram momen puntir berbentuk pulsa segi empat menjadi ukuran roda gila siap buat.</p>
  <details>
  <summary><h3>A. Data soal dan penghitungan torsi rata-rata T_mean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan garis torsi rata-rata dari kurva pulsa konstan berdurasi sebagian siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan garis torsi rata-rata dari kurva pulsa konstan berdurasi sebagian siklus.</p>
  <h4>Poin bahasan</h4><p>T_puncak = 600 N·m selama θ = 120° (2π/3 rad), T = 0 N·m selama 240° (4π/3 rad), N = 300 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada diagram berbentuk segi empat ideal, luas usaha satu siklus langsung diperoleh dari perkalian tinggi pulsa torsi terhadap lebar sudut kerjanya dalam radian (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung W_siklus = 600 × (120°/360° × 2π) → bagi dengan 2π untuk mendapatkan T_mean.</p>
  <h4>Contoh &amp; latihan</h4><p>W_siklus = 600 × 2,094 = 1.256,6 J, sehingga torsi rata-rata T_mean = 1.256,6 / 6,283 = 200 N·m (tepat sepertiga dari 600 N·m!). Latihan: Hitung T_mean bila durasi pulsa 600 N·m diubah menjadi 90°.</p>
  <h4>Batas Cakupan</h4><p>Contoh terpandu diagram persegi panjang ideal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung konsep Bab 1.A–B.</p>
  <h4>Kesalahan umum</h4><p>Membagi 600 N·m dengan 2 (300 N·m) tanpa memperhatikan rasio durasi 120°/360°.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung fluktuasi energi maksimum ΔE dari satu loop surplus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung luas daerah di atas garis T_mean dan memverifikasi keseimbangan dengan daerah di bawah garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas daerah di atas garis T_mean dan memverifikasi keseimbangan dengan daerah di bawah garis.</p>
  <h4>Poin bahasan</h4><p>Surplus: (600 − 200) × 2π/3; Defisit: (0 − 200) × 4π/3.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena hanya terdapat satu blok surplus di atas garis T_mean dan satu blok defisit di bawahnya, nilai fluktuasi energi maksimum ΔE langsung sama dengan luas blok surplus tersebut (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua luas secara terpisah untuk membuktikan besar mutlak keduanya sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Luas surplus = 400 × 2,0944 = +837,8 J; luas defisit = −200 × 4,1888 = −837,8 J! Terbukti seimbang dan ΔE = 837,8 J (C_e = 837,8 / 1.256,6 = 0,667). Latihan: Hitung ΔE jika pulsa berlangsung 90°.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi keseimbangan siklus tunak.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3.D dan 3.E secara konkret.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tinggi 600 N·m penuh (bukan selisih 600 − 200 = 400 N·m) saat menghitung luas surplus.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan inersia perlu I pada target C_s tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah ΔE dan putaran kerja menjadi kebutuhan momen inersia polar I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah ΔE dan putaran kerja menjadi kebutuhan momen inersia polar I.</p>
  <h4>Poin bahasan</h4><p>N_mean = 300 rpm → ω_mean = 31,416 rad/s; target C_s = 0,04 (±2%).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi langsung ΔE, ω_mean², dan C_s ke dalam persamaan roda gila memberikan nilai momen inersia minimum yang dibutuhkan sistem rotasi (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω_mean = 2π·300/60 = 31,416 rad/s → ω_mean² = 986,96 → I = ΔE / (ω_mean² · C_s).</p>
  <h4>Contoh &amp; latihan</h4><p>I = 837,8 / (986,96 × 0,04) = 837,8 / 39,48 = 21,22 kg·m²! Latihan: Hitung ulang I jika target fluktuasi kecepatan diperketat menjadi C_s = 0,02.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan inersia rotor motor bawaan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus inti Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai 0,02 (bukan 0,04) ketika soal menyebutkan variasi ±2%.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung massa rim dan kecepatan sudut ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan I = 21,22 kg·m² ke massa rim besi cor dan memeriksa ω_max serta ω_min.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan I = 21,22 kg·m² ke massa rim besi cor dan memeriksa ω_max serta ω_min.</p>
  <h4>Poin bahasan</h4><p>Radius girasi k = 0,45 m → m = I/k²; Δω = C_s·ω_mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah momen inersia ditetapkan, variasi putaran nyata (rpm maksimum dan minimum) langsung dapat diverifikasi dari selisih ±½·C_s·N_mean (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa rim m = 21,22 / 0,45² dan rentang putaran N_max = N_mean(1 + C_s/2), N_min = N_mean(1 − C_s/2).</p>
  <h4>Contoh &amp; latihan</h4><p>m_rim = 21,22 / 0,2025 = 104,8 kg (besi cor); rentang putaran N_max = 306 rpm dan N_min = 294 rpm (selisih total 12 rpm = 4% dari 300 rpm)! Latihan: Tentukan N_max dan N_min jika I diperbesar menjadi 42,4 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi rim tipis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 14 (kecepatan sudut ekstrem).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan N_max = 300 + 12 = 312 rpm padahal 12 rpm adalah rentang total dari minimum ke maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan dimensi rim dan kecepatan linier tepi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup latihan dengan memastikan roda gila muat secara fisik dan aman dari pecah rim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup latihan dengan memastikan roda gila muat secara fisik dan aman dari pecah rim.</p>
  <h4>Poin bahasan</h4><p>b = 0,09 m, ρ = 7.200 kg/m³, v = ω_max · R_outer.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi terakhir memastikan ukuran penampang rim wajar untuk diproduksi dan kecepatan kelilingnya jauh di bawah batas aman besi cor (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas A = m/(ρ·2π·R) dan cek kecepatan linier tepi v = ω_max·R.</p>
  <h4>Contoh &amp; latihan</h4><p>A = 104,8 / (7.200×2,827) = 0,00515 m² (51,5 cm²) → dengan lebar b = 90 mm, tebal rim h = 57 mm. Kecepatan tepi v = 32,04×0,48 ≈ 15,4 m/s (sangat aman di bawah 25–30 m/s!). Latihan: Cek ulang kecepatan tepi bila putaran kerja dinaikkan menjadi 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi desain konseptual lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup paket latihan utama Buku 52.</p>
  <h4>Kesalahan umum</h4><p>Berhenti menghitung di angka I (kg·m²) tanpa pernah mengecek ukuran fisik dan kecepatan linier roda gila.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh mengubah durasi pulsa dari 120° menjadi 180° terhadap I perlu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sensitivitas ukuran roda gila terhadap seberapa merata kerja tersebar sepanjang siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sensitivitas ukuran roda gila terhadap seberapa merata kerja tersebar sepanjang siklus.</p>
  <h4>Poin bahasan</h4><p>T_mean tetap 200 N·m (W_siklus = 1.256,6 J), durasi pulsa diperpanjang 120° → 180° (T_puncak = 400 N·m).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan usaha total satu siklus konstan, menyebarkan kerja ke sudut siklus yang lebih lebar langsung menurunkan ΔE dan memperkecil inersia roda gila secara proporsional (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang ΔE = (T_puncak − T_mean)·θ_pulsa untuk θ = π rad, lalu bandingkan dengan hasil 120°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pulsa 180° (π rad) dengan T_puncak = 400 N·m dan T_mean = 200 N·m: ΔE = 200×π = 628,3 J (turun 25% dari 837,8 J!). Inersia I turun dari 21,22 menjadi 15,92 kg·m² dan massa rim dari 104,8 kg menjadi 78,6 kg! Latihan: Hitung ΔE dan I jika pulsa diperlebar menjadi 240°.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas parameter pada latihan segi empat Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskusi penyebaran daya multi-silinder Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan lebar pulsa pada usaha siklus sama tidak memengaruhi berat roda gila.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kecepatan Sudut Maksimum dan Minimum dalam Satu Siklus Fluktuasi</h2></summary>
<p><strong>Catatan:</strong> Menelusuri secara tepat titik waktu terjadinya kecepatan ekstrem dan mengitung perubahannya menggunakan persamaan energi kinetik eksak.</p>
  <details>
  <summary><h3>A. Menggunakan rumus eksak vs rumus pendekatan C_s</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan akurasi rumus kuadratik penuh terhadap pendekatan linier untuk C_s besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akurasi rumus kuadratik penuh terhadap pendekatan linier untuk C_s besar.</p>
  <h4>Poin bahasan</h4><p>Eksak: ΔE = ½ I (ω_max² − ω_min²); Pendekatan: ΔE = I · ω_mean² · C_s.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus pendekatan ω_mean = ½(ω_max+ω_min) sangat tepat untuk C_s kecil (kurang dari 0,10), tetapi pada C_s besar seperti punch press lebih baik mengecek langsung nilai ω_max dan ω_min eksak dari energi kinetik (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan ω_max, hitung ω_min = √(ω_max² − 2·ΔE/I) secara eksak lalu bandingkan terhadap hasil pendekatan ω_max − C_s·ω_mean.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada roda gila I = 5 kg·m², ω_max = 25 rad/s, dan ΔE = 600 J: ω_min = √(625 − 240) = √385 = 19,62 rad/s (penurunan 5,38 rad/s). Latihan: Hitung selisih persen bila ω_min ditaksir lewat pendekatan C_s = ΔE/(I·ω_max²).</p>
  <h4>Batas Cakupan</h4><p>Penting khusus pada C_s di atas ~0,15.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus pendekatan linier untuk kasus ekstrem saat kecepatan turun lebih dari 40%.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung percepatan sudut sesaat dari torsi selisih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung laju perubahan kecepatan sudut α di titik puncak torsi kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perubahan kecepatan sudut α di titik puncak torsi kurva.</p>
  <h4>Poin bahasan</h4><p>α(θ) = [T(θ) − T_mean] / I.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gerak rotasi Hukum II Newton menghubungkan langsung selisih momen puntir terhadap garis rata-rata dengan percepatan sudut sesaat poros (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca tinggi simpangan terbesar ΔT = T_max − T_mean dari diagram momen puntir, lalu bagi dengan inersia polar I.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_max − T_mean = 400 N·m dan I = 20 kg·m², percepatan sudut puncak hanya α_max = 400/20 = 20 rad/s²; tanpa roda gila (I = 0,5 kg·m²), α melonjak liar menjadi 800 rad/s²! Latihan: Hitung α_min bila T_min = 0 dan T_mean = 200 N·m pada I = 20 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Poros dianggap kaku sempurna.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke perataan kurva Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira α_max selalu kecil apabila C_s kecil padahal itu sangat bergantung pada nilai I dan T_max.</p>
  </details>
  <details>
  <summary><h3>C. Posisi sudut ω_max dan ω_min dalam siklus berdenyut kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa banyak puncak kecil pada diagram tidak berarti puncak kecepatan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa banyak puncak kecil pada diagram tidak berarti puncak kecepatan global.</p>
  <h4>Poin bahasan</h4><p>Global ω_max berada di E_max tertinggi; global ω_min di E_min terendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada diagram dengan beberapa perpotongan T_mean, kecepatan sudut naik dan turun berkali-kali secara lokal, namun nilai ekstrem globalnya ditentukan semata oleh saldo kumulatif energi E(θ) (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai seluruh titik potong sebagai lokal maksimum (dari + ke −) atau lokal minimum (dari − ke +), lalu pilih satu yang tertinggi dan terendah dari daftar saldo energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin dua silinder mungkin memiliki 2 puncak lokal kecepatan dalam satu siklus, tetapi sedikit perbedaan gesekan menyebabkan satu puncak 0,5% lebih tinggi sebagai ω_max global. Latihan: Jelaskan apakah ω mungkin terus naik pada daerah di mana T(θ) lebih kecil dari T_mean.</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitatif dan kuantitatif lintas beberapa loop.</p>
  <h4>Keterkaitan</h4><p>Mengulang dan memperkuat prosedur Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sembarang titik potong dari + ke − sebagai ω_max global tanpa memeriksa nilai E kumulatif.</p>
  </details>
  <details>
  <summary><h3>D. Efek variasi beban terhadap pergeseran rata-rata kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa menurunkan beban kerja memicu ω_mean naik jika daya penggerak belum dikurangi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa menurunkan beban kerja memicu ω_mean naik jika daya penggerak belum dikurangi.</p>
  <h4>Poin bahasan</h4><p>Surplus bersih antar-siklus menaikkan E_0 secara kumulatif dari putaran ke putaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluktuasi kecepatan periodik terjadi di sekitar ω_mean selama daya masuk sama dengan daya beban; begitu beban tiba-tiba berkurang, kecepatan rata-rata terus merangkak naik hingga pengatur kecepatan memotong daya (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan dua gejala: ayunan cepat dalam satu putaran (fluktuasi → roda gila) vs kenaikan/penurunan lambat lintas banyak putaran (pergeseran beban → governor).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sabuk punch press putus saat mesin jalan, motor tanpa beban langsung menaikkan kecepatan rata-rata jauh melampaui N_mean sampai pengaman listrik atau governor memutusnya. Latihan: Apakah roda gila besar dapat menghentikan pergeseran rpm jika torsi beban terus berkurang?</p>
  <h4>Batas Cakupan</h4><p>Jembatan langsung ke Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke fungsi governor Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fluktuasi intra-siklus (satu putaran) dengan perubahan kecepatan antar-siklus.</p>
  </details>
  <details>
  <summary><h3>E. Contoh numerik perhitungan N_max dan N_min lengkap dari ΔE</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melatih konversi langsung fluktuasi energi ke batas rpm tertinggi dan terendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konversi langsung fluktuasi energi ke batas rpm tertinggi dan terendah.</p>
  <h4>Poin bahasan</h4><p>N_mean = 200 rpm, I = 30 kg·m², ΔE = 800 J.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan berpindah lancar antara satuan rad/s, rpm, joule, dan kg·m² adalah keterampilan wajib dalam memverifikasi batas operasi roda gila di lapangan (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω_mean = 2π·200/60 = 20,94 rad/s → C_s = ΔE/(I·ω_mean²) → hitung N_max dan N_min.</p>
  <h4>Contoh &amp; latihan</h4><p>ω_mean² = 438,6 → C_s = 800/(30×438,6) = 0,0608 (6,08%); rentang ΔN = 0,0608×200 = 12,16 rpm sehingga N_max ≈ 206,1 rpm dan N_min ≈ 193,9 rpm! Latihan: Hitung ulang C_s, N_max, dan N_min jika I diturunkan menjadi 15 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Contoh verifikasi akhir Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan N = 200 rpm langsung sebagai ω ke dalam rumus C_s = ΔE/(I·ω²).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Roda Gila versus Pengatur Kecepatan: Pembagian Tugas terhadap Skala Waktu Gangguan</h2></summary>
<p><strong>Catatan:</strong> Membedakan secara tajam peran pasif roda gila (skala satu siklus) dan peran aktif governor (skala banyak siklus).</p>
  <details>
  <summary><h3>A. Prinsip dasar perbedaan roda gila dan governor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa keduanya mengatur kecepatan tetapi dengan mekanisme dan skala waktu sangat berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa keduanya mengatur kecepatan tetapi dengan mekanisme dan skala waktu sangat berbeda.</p>
  <h4>Poin bahasan</h4><p>Roda gila: pasif, menyimpan energi, skala 1 siklus; Governor: aktif, mengatur bahan bakar/daya, skala multi-siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Roda gila meredam ketidakseragaman kecepatan yang timbul akibat fluktuasi momen puntir dalam satu siklus kerja, sedangkan pengatur kecepatan (governor) menjaga kecepatan rata-rata saat beban eksternal berubah (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan dua hal pada setiap gangguan kecepatan: apakah ia berulang setiap 1 putaran? (→ roda gila); apakah ia bertahan beberapa detik/menit akibat beban baru? (→ governor).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah genset diesel membutuhkan roda gila untuk meratakan 4 langkah pembakaran tiap 2 putaran, sekaligus membutuhkan governor sentrifugal/elektronik ketika satu gedung tiba-tiba menyalakan AC sentral. Latihan: Mengapa kedua alat itu tidak saling menggantikan?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konseptual tanpa penurunan dinamika bandul Watt penuh.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan kasus diesel Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira governor mampu bereaksi cukup cepat untuk meratakan lonjakan pembakaran di dalam satu putaran mesin.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan skala waktu respons kedua sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkuantifikasi selisih milidetik (roda gila) terhadap detik (governor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi selisih milidetik (roda gila) terhadap detik (governor).</p>
  <h4>Poin bahasan</h4><p>Pada 1.500 rpm: 1 siklus 4-tak = 80 ms (roda gila); respons governor ≈ 200–1.000 ms.</p>
  <h4>Definisi &amp; notasi</h4><p>Governor mekanis maupun katup bahan bakar memiliki keterlambatan inersia sendiri sehingga tidak mungkin memodulasi torsi pembakaran secara instan di dalam rentang waktu puluhan milidetik satu siklus (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung durasi satu siklus T_s = 120/N (4-tak) untuk melihat betapa cepat pulsa torsi berlangsung dibanding jeda buka-tutup katup governor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3.000 rpm, satu putaran hanya 20 ms — mustahil bagi governor mekanis membuka dan menutup katup gas 50 kali per detik; hanya energi kinetik roda gila yang mampu menanganinya seketika! Latihan: Hitung durasi satu siklus pada mesin 4-tak berkecepatan 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan orde waktu respons.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke fungsi stabilitas Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pengatur kecepatan elektronik cepat lalu melepas roda gila pada mesin 1 silinder.</p>
  </details>
  <details>
  <summary><h3>C. Konsekuensi jika salah satu dari keduanya dihilangkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat gejala kegagalan spesifik saat mesin kehilangan roda gila vs kehilangan governor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat gejala kegagalan spesifik saat mesin kehilangan roda gila vs kehilangan governor.</p>
  <h4>Poin bahasan</h4><p>Tanpa roda gila: putaran tersendat-sendat tiap langkah; tanpa governor: ngebut saat tanpa beban / mati saat beban berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Menghilangkan roda gila merusak kestabilan mikro setiap putaran, sementara menghilangkan governor menghilangkan keseimbangan makro antara daya masuk dan beban keluar (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan gejala kerusakan: lampu berkedip cepat tiap putaran → kurang inersia roda gila; frekuensi listrik merosot lama saat mesin pompa menyala → masalah governor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin potong rumput, roda gila magnet tipis menjaga langkah 4-tak tetap berputar lancar, sedangkan tuas pegas governor mencegah mesin berteriak melebihi 3.600 rpm saat rumput tipis. Latihan: Apa yang akan terjadi pada generator jika governor macet pada posisi gas penuh?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis gejala praktis tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan keselamatan operasional mesin.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan governor ketika mesin 1 silinder berdenyut kasar di setiap putaran konstan.</p>
  </details>
  <details>
  <summary><h3>D. Interaksi terkoordinasi antara inersia roda gila dan kepekaan governor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa roda gila yang terlalu raksasa justru memperlambat respons governor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa roda gila yang terlalu raksasa justru memperlambat respons governor.</p>
  <h4>Poin bahasan</h4><p>Terlalu besar I → mesin sangat halus sesaat tetapi lambat bereaksi mengejar rpm target baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Ada titik kompromi antara kehalusan intra-siklus dan kelincahan respons kontrol: memperbesar roda gila secara berlebihan membuat mesin terasa lamban saat kecepatan target perlu diubah cepat (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan batas C_s yang cukup saja (bukan sekecil mungkin) agar roda gila meredam denyut tanpa menghalangi manuver governor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada genset siaga darurat, roda gila harus cukup berat untuk menahan penurunan frekuensi awal tetapi cukup ringan agar mampu berakselerasi penuh mencapai putaran sinkron dalam beberapa detik! Latihan: Mengapa motor kendaraan balap menghindari roda gila terlalu berat?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan interaksi dinamis kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis fungsi ganda pengatur kecepatan.</p>
  <h4>Kesalahan umum</h4><p>Memilih inersia roda gila 5 kali lebih besar dari kebutuhan dengan alasan &#x27;makin berat makin baik&#x27;.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan matriks perbandingan Roda Gila vs Governor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyajikan perbedaan ringkas kedua perangkat dalam 4 parameter utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan perbedaan ringkas kedua perangkat dalam 4 parameter utama.</p>
  <h4>Poin bahasan</h4><p>Sumber energi, besaran yang dikendalikan, skala waktu, dan batas kegagalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan batas tugas antara roda gila dan governor memastikan insinyur memilih solusi tepat alih-alih memperberat massa logam untuk masalah pasokan daya (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 4 baris cek: (1) sifat aksi (pasif vs aktif); (2) target (Δω siklus vs ω_mean beban); (3) laju energi (0 bersih vs mengatur pasokan); (4) contoh (besi cor rim vs governor sentrifugal/ECU).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kompresor udara 2 silinder melambat dari 900 rpm menjadi 750 rpm selama 10 detik saat tekanan tangki memuncak, masalahnya ada di daya motor/governor, bukan kekurangan berat roda gila. Latihan: Sebutkan apakah penyimpangan frekuensi 50 Hz menjadi 48 Hz selama 5 detik adalah tugas roda gila atau governor.</p>
  <h4>Batas Cakupan</h4><p>Penutup konseptual Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan tegangan rim Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah governor dan flywheel dalam spesifikasi pengadaan mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pemeriksaan Tegangan Rim Roda Gila Hasil Pemilihan Inersia Sekilas Silang</h2></summary>
<p><strong>Catatan:</strong> Cek keselamatan cepat tegangan tarik sentrifugal pada rim roda gila guna memastikan ukuran hasil desain tidak meledak saat berputar.</p>
  <details>
  <summary><h3>A. Penurunan ringkas tegangan tarik cincin (hoop stress) σ = ρ·v²</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa tegangan sentrifugal rim hanya bergantung pada massa jenis dan kecepatan linier tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa tegangan sentrifugal rim hanya bergantung pada massa jenis dan kecepatan linier tepi.</p>
  <h4>Poin bahasan</h4><p>σ_t = ρ · v² = ρ · ω² · R² (satuan Pa, dengan ρ dalam kg/m³ dan v dalam m/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk roda gila berbentuk cincin bebas tanpa pengaruh jari-jari, gaya sentrifugal menimbulkan tegangan tarik melingkar yang berbanding lurus dengan massa jenis material dan kuadrat kecepatan linier tepi (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan SI murni: ρ (kg/m³) dan v = ω·R (m/s); hasil Pa dibagi 10⁶ menjadi MPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila besi cor (ρ = 7.200 kg/m³) pada kecepatan tepi v = 25 m/s mengalami tegangan rim σ_t = 7.200 × 625 = 4,5 MPa! Pada v = 50 m/s, tegangan melonjak 4× menjadi 18 MPa (belum termasuk lentur jari-jari!). Latihan: Hitung σ_t untuk baja (ρ = 7.850 kg/m³) pada v = 40 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya pemeriksaan silang tegangan hoop rim murni; tegangan lentur jari-jari ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi batas v Bab 11.C secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar tebal penampang rim h akan menurunkan tegangan sentrifugal σ = ρ·v².</p>
  </details>
  <details>
  <summary><h3>B. Mengapa menambah massa rim tidak menurunkan tegangan sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari sifat mengejutkan dari σ = ρ·v² yang bebas dari luas penampang A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari sifat mengejutkan dari σ = ρ·v² yang bebas dari luas penampang A.</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal ∝ massa ∝ A; penampang penahan juga ∝ A → saling meniadakan!</p>
  <h4>Definisi &amp; notasi</h4><p>Menebalkan atau melebarkan rim roda gila pada radius dan kecepatan sama tidak mengurangi tegangan tarik hoop karena penambahan luas penampang langsung diikuti penambahan massa penyebab gaya sentrifugal (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tiga tuas nyata untuk menurunkan tegangan: (1) turunkan kecepatan tepi v (kecilkan R atau ω); (2) pilih material lebih kuat tarik; (3) pakai material rasio kekuatan/densitas tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Melipatgandakan lebar rim dari 80 mm menjadi 160 mm menaikkan inersia 2× lipat, namun tegangan hoop tetap sama persis σ = ρ·v²! Latihan: Mengapa memperkecil radius R dari 0,6 m ke 0,4 m jauh lebih ampuh menekan tegangan rim daripada menebalkan rim?</p>
  <h4>Batas Cakupan</h4><p>Prinsip fisika penting pada komponen berputar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pilihan material Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menebalkan rim roda gila besi cor berharap kuat menahan kecepatan putar jauh lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Tambahan tegangan lentur akibat jari-jari (spokes)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa tegangan nyata rim roda gila berjari-jari lebih tinggi daripada rumus hoop murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa tegangan nyata rim roda gila berjari-jari lebih tinggi daripada rumus hoop murni.</p>
  <h4>Poin bahasan</h4><p>Pendekatan klasik: σ_total ≈ 0,75·ρ·v² + 0,25·σ_bentur (bergantung jumlah jari-jari n).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari roda gila menahan pemuaian bebas rim akibat gaya sentrifugal sehingga timbul tegangan lentur lokal di segmen rim di antara dua jari-jari yang dapat memperbesar tegangan gabungan (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan awal tanpa Buku 12, gunakan faktor keamanan tinggi terhadap kekuatan tarik material (misal besi cor kelabu memiliki kekuatan tarik ~150–250 MPa dengan batas izin rendah ~20–30 MPa).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika σ_hoop = 12 MPa dan tegangan lentur segmen rim menambah 14 MPa, tegangan gabungan 26 MPa sudah mendekati batas kerja aman besi cor kelabu! Latihan: Mengapa menambah jumlah jari-jari dari 4 menjadi 6 membantu menurunkan tegangan lentur di rim?</p>
  <h4>Batas Cakupan</h4><p>Pengingat silang sekilas; rumus penuh lentur rim berada di Buku 12 (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan roda gila 100% aman hanya karena σ_hoop = 15 MPa tanpa faktor keamanan retak coran.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung kecepatan batas pecah (burst speed) teoretis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencari kecepatan putar kritis di mana tegangan rim mencapai kekuatan tarik patah material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari kecepatan putar kritis di mana tegangan rim mencapai kekuatan tarik patah material.</p>
  <h4>Poin bahasan</h4><p>v_max = √(σ_izin / ρ); ω_max = v_max / R.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kecepatan linier tepi maksimum v_max menentukan radius terbesar yang aman dipakai untuk sebuah material sebelum risiko ledakan rim muncul (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan kekuatan tarik izin σ_izin (dalam Pa) dan massa jenis ρ (kg/m³), lalu tarik akar kuadratnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk besi cor dengan σ_izin = 18 MPa (18×10⁶ Pa) dan ρ = 7.200 kg/m³: v_max = √(2.500) = 50 m/s; dengan faktor tambahan lentur dan keselamatan, batas desain praktis dijaga di ~25–30 m/s! Latihan: Hitung v_max teoretis baja paduan jika σ_izin = 120 MPa dan ρ = 7.850 kg/m³.</p>
  <h4>Batas Cakupan</h4><p>Estimasi keamanan tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas keselamatan Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menguji putaran roda gila jauh melebihi batas desainnya tanpa pelindung baja tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas pemeriksaan silang menuju Buku 12</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup pemeriksaan cepat tegangan rim sebelum masuk ke batas pendekatan energi Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup pemeriksaan cepat tegangan rim sebelum masuk ke batas pendekatan energi Bab 17.</p>
  <h4>Poin bahasan</h4><p>Cek σ_hoop = ρ·v² → bandingkan dengan batas izin material → rinci sambungan di Buku 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang σ = ρ·v² selalu wajib dilakukan segera setelah dimensi rim didapat agar desainer tidak menyerahkan ukuran roda gila mustahil ke tim perancangan detail (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadikan baris terakhir lembar hitung roda gila berisi nilai v (m/s) dan σ_hoop (MPa) beserta rasio terhadap batas izin material.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hasil latihan Bab 13 (besi cor, v = 15,4 m/s), σ_hoop = 7.200 × 15,4² = 1,71 MPa — sangat aman dan layak dilanjutkan ke perancangan detail Buku 12! Latihan: Apa langkah pertama jika pemeriksaan silang menghasilkan σ_hoop = 35 MPa pada besi cor?</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan keamanan ringkas lintas buku.</p>
  <h4>Keterkaitan</h4><p>Merujuk silang resmi ke Buku 12 Elemen Mesin.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi tegangan rim pada roda gila berdiameter lebih dari 1 meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Pendekatan Energi untuk Mesin dengan Beban Luar Berdenyut Cepat</h2></summary>
<p><strong>Catatan:</strong> Mengenali kapan model energi skalar sederhana roda gila mulai kehilangan akurasi dan butuh analisis dinamika getaran.</p>
  <details>
  <summary><h3>A. Asumsi kekakuan poros sempurna (rigid body assumption)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa rumus ΔE = I·ω²·C_s menganggap seluruh poros dan roda gila bergerak sebagai satu benda kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa rumus ΔE = I·ω²·C_s menganggap seluruh poros dan roda gila bergerak sebagai satu benda kaku.</p>
  <h4>Poin bahasan</h4><p>Tidak ada puntiran elastis poros θ_1 ≠ θ_2 di antara beban dan roda gila.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode turning moment diagram klasik mengasumsikan poros penghubung antara sumber denyut dan roda gila bersifat kaku sempurna sehingga tidak ada energi regangan puntir yang disimpan sementara di poros (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa panjang dan diameter poros: pada poros panjang tipis berputaran tinggi, puntiran elastis dapat mengubah fase dan besaran torsi nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika poros penggerak sepanjang 2 meter berdiameter kecil menghubungkan mesin ke roda gila berat, energi yang tersimpan bisa berosilasi bolak-balik di dalam poros sendiri sebagai getaran torsional. Latihan: Mengapa roda gila idealnya diletakkan sedekat mungkin ke poros engkol beban?</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas model benda kaku Buku 52.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke prinsip pemosisian Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus roda gila tunggal pada sistem poros panjang elastis beresonansi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Risiko resonansi torsional pada frekuensi denyut tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bahaya ketika frekuensi pulsa beban cocok dengan frekuensi pribadi puntir poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya ketika frekuensi pulsa beban cocok dengan frekuensi pribadi puntir poros.</p>
  <h4>Poin bahasan</h4><p>f_pulsa ≈ f_n,torsional → amplitudo torsi membesar drastis melebihi T_max statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika frekuensi denyut momen puntir dari silinder atau mekanisme intermiten bertepatan dengan frekuensi pribadi puntir sistem poros-roda gila, terjadi resonansi torsional yang tidak dapat diprediksi oleh diagram energi statis (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah frekuensi gangguan f_e berada jauh dari perkiraan frekuensi pribadi f_n = (1/2π)√(k_t/I_ek).</p>
  <h4>Contoh &amp; latihan</h4><p>Beban intermiten 600 denyut/menit (10 Hz) yang terhubung ke poros berfrekuensi pribadi 10,2 Hz dapat mematahkan poros dalam hitungan jam meski perhitungan C_s terlihat aman! Latihan: Sebutkan 2 cara menggeser frekuensi pribadi poros agar menjauhi frekuensi denyut.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; analisis penuh resonansi berada di buku Getaran Mekanis.</p>
  <h4>Keterkaitan</h4><p>Menandai batas keilmuan Buku 52.</p>
  <h4>Kesalahan umum</h4><p>Menambah massa roda gila secara membabi buta ketika ternyata masalah utamanya adalah resonansi torsional.</p>
  </details>
  <details>
  <summary><h3>C. Batas aproksimasi ΔE untuk beban acak atau tak periodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa metode turning moment memerlukan siklus kerja berulang periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa metode turning moment memerlukan siklus kerja berulang periodik.</p>
  <h4>Poin bahasan</h4><p>Syarat model: T(θ + θ_siklus) = T(θ).</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur mencari garis T_mean dan saldo energi kumulatif hanya berlaku pasti pada beban yang berulang periodik; beban tumbukan acak (seperti mesin penghancur batu) menuntut analisis energi tumbukan tunggal (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban tak periodik, gunakan batas energi impak terburuk satu kejadian (E_worst) dan pastikan penurunan kecepatan tidak menghentikan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin penghancur batu (jaw crusher) mungkin kosong 30 detik lalu menghantam batu sangat keras secara acak sehingga harus dirancang berdasarkan skenario batu terkeras yang diizinkan mulut mesin. Latihan: Mengapa kurva T(θ) periodik murni tidak cukup untuk mendesain mesin pemecah batu?</p>
  <h4>Batas Cakupan</h4><p>Batas validitas asumsi periodik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke cadangan energi kejut Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata beban satu jam penuh untuk menghitung roda gila mesin yang bebannya datang sebagai tumbukan acak.</p>
  </details>
  <details>
  <summary><h3>D. Dampak redaman elastis dan kopling fleksibel terhadap kurva nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat bagaimana elemen karet atau hidrodinamik menyaring denyut tajam sebelum masuk ke poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana elemen karet atau hidrodinamik menyaring denyut tajam sebelum masuk ke poros.</p>
  <h4>Poin bahasan</h4><p>Kopling fleksibel menyerap puncak tajam frekuensi tinggi dan sedikit melunakkan bentuk T(θ).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin nyata berdenyut cepat, kopling karet atau peredam getaran torsional (harmonic balancer) sering dipasangkan untuk memutus energi lonjakan tinggi yang tidak efektif diredam hanya dengan menambah massa roda gila (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kombinasi solusi: roda gila untuk energi siklus rendah-menengah + kopling fleksibel/damper untuk kejutan tajam frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir semua mesin mobil modern memasang torsional damper di ujung depan poros engkol untuk melindungi poros dari lonjakan tajam pembakaran pada putaran tinggi. Latihan: Apa beda tugas flywheel dengan harmonic balancer?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kualitatif sistem nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian batas fisik energi.</p>
  <h4>Kesalahan umum</h4><p>Menolak pemasangan kopling fleksibel dengan anggapan hubungan baja kaku selalu paling efisien.</p>
  </details>
  <details>
  <summary><h3>E. Kapan harus beralih ke simulasi dinamika waktu nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi proyek yang melampaui perhitungan tangan diagram momen puntir sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi proyek yang melampaui perhitungan tangan diagram momen puntir sederhana.</p>
  <h4>Poin bahasan</h4><p>Multi-silinder kompleks, poros bertingkat panjang, kopling non-linier, atau beban acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem penggerak kompleks berporos panjang dengan banyak massa berputar dan beban berdenyut cepat, perhitungan analitis satu derajat kebebasan Buku 52 berfungsi sebagai validasi awal sebelum simulasi numerik (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil Buku 52 (nilai awal I, T_mean, T_max) sebagai input dan pengecekan kewajaran (sanity check) sebelum menjalankan simulasi perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah lini pemintal melibatkan 4 roda gigi, 2 sabuk elastis, dan beban kejut 20 Hz, hitungan tangan dipakai menetapkan ukuran dasar roda gila lalu diverifikasi lewat simulasi getaran torsional. Latihan: Sebutkan 1 keuntungan tetap menghitung tangan dulu sebelum simulasi komputer.</p>
  <h4>Batas Cakupan</h4><p>Pemosisian praktis metode analitis terhadap komputasi.</p>
  <h4>Keterkaitan</h4><p>Menjaga transparansi batas cakupan buku.</p>
  <h4>Kesalahan umum</h4><p>Langsung memercayai hasil simulasi tanpa memahami orde besar ΔE dan I secara manual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Diagram Momen Puntir untuk Kompresor Dua Silinder Sekilas Perataannya</h2></summary>
<p><strong>Catatan:</strong> Contoh konkret bagaimana menambahkan satu silinder kedua pada sudut engkol 180° meratakan beban torsi kompresor secara drastis.</p>
  <details>
  <summary><h3>A. Bentuk kurva torsi kompresor satu silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengingat kembali satu bukit beban tajam pada kompresor tunggal saat langkah kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat kembali satu bukit beban tajam pada kompresor tunggal saat langkah kompresi.</p>
  <h4>Poin bahasan</h4><p>Satu siklus 360°: hisap (~nol beban) 0°–180°, kompresi &amp; buang (puncak beban tinggi) 180°–360°.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompresor udara satu silinder kerja tunggal menyerap hampir seluruh kerja poros hanya pada setengah putaran kompresi sehingga membutuhkan roda gila relatif besar agar putaran tidak tersendat (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan dua segmen utama dalam 360°: 180° pertama sangat ringan, 180° kedua naik curam hingga katup keluar terbuka lalu jatuh saat TMA terlewati.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kerja kompresi satu siklus adalah 500 J dalam 360° (2π rad), torsi rata-rata T_mean = 500/6,283 = 79,6 N·m, tetapi puncak torsinya dapat menembus 220–260 N·m! Latihan: Mengapa kurva kompresor berbeda tanda/tujuan dengan motor bakar?</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi tingkat pengantar tanpa termodinamika politropik detail.</p>
  <h4>Keterkaitan</h4><p>Membandingkan kembali dengan motor 1 silinder Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresor menyerap daya merata sepanjang 360° putaran penuh.</p>
  </details>
  <details>
  <summary><h3>B. Menggabungkan dua silinder berbeda fase 180°</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan efek perataan langsung saat silinder 1 dan 2 bekerja bergantian setiap setengah putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan efek perataan langsung saat silinder 1 dan 2 bekerja bergantian setiap setengah putaran.</p>
  <h4>Poin bahasan</h4><p>T_total(θ) = T_1(θ) + T_1(θ + 180°).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompresor dua silinder segaris dengan sudut engkol 180°, ketika silinder pertama sedang menghisap (beban sangat rendah), silinder kedua tepat berada pada langkah kompresi sehingga torsi total jauh lebih merata (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser kurva silinder pertama sejauh 180° lalu jumlahkan ordinatnya pada setiap sudut 30° untuk melihat naiknya lembah terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor dua silinder berkapasitas total sama (masing-masing 250 J), T_mean tetap 79,6 N·m, namun puncak torsi total anjlok dari ~240 N·m menjadi sekitar ~130 N·m! Latihan: Mengapa dua silinder berengkol 0° (menekan serentak) gagal meratakan torsi?</p>
  <h4>Batas Cakupan</h4><p>Konsep superposisi fase sederhana.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip multi-silinder Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih konfigurasi engkol sejajar 0° yang justru menumpuk puncak kedua silinder.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan fluktuasi energi ΔE dan pengecilan roda gila</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkuantifikasi penghematan massa roda gila akibat beralih dari 1 silinder ke 2 silinder 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi penghematan massa roda gila akibat beralih dari 1 silinder ke 2 silinder 180°.</p>
  <h4>Poin bahasan</h4><p>Jeda kosong 180° hilang → luas surplus di atas T_mean terpangkas tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena durasi siklus berulang efektif memendek menjadi 180° (π rad) alih-alih 360°, amplitudo maupun lebar loop energi berkurang drastis sehingga C_e dan ukuran roda gila turun lebih dari separuh (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai C_e kompresor 1 silinder (~0,45–0,65) dengan 2 silinder 180° (~0,15–0,25) pada kapasitas udara total yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila ΔE turun dari 280 J menjadi 100 J pada putaran dan target C_s yang sama, massa roda gila langsung berkurang 64% (lebih ringan hampir dua pertiga)! Latihan: Hitung pengurangan kebutuhan inersia I jika ΔE turun dari 320 J menjadi 120 J.</p>
  <h4>Batas Cakupan</h4><p>Estimasi orde perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ulang konsep efisiensi C_e Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung roda gila kompresor dua silinder dengan menjumlahkan dua kali ukuran roda gila satu silinder.</p>
  </details>
  <details>
  <summary><h3>D. Manfaat sekunder: pengurangan pulsa aliran udara dan beban sabuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat keunggulan sistem selain pengurangan berat roda gila.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat keunggulan sistem selain pengurangan berat roda gila.</p>
  <h4>Poin bahasan</h4><p>Aliran udara lebih kontinu, umur sabuk penggerak lebih panjang, suara kompresor lebih halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Perataan torsi pada kompresor dua silinder sekaligus meredam pulsa tekanan pada pipa keluar dan menurunkan variasi tegangan sabuk penggerak yang sering menimbulkan selip atau bunyi berdecit (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau dampak sistemik ke tiga komponen sekitar: sabuk V, bantalan engkol, dan pipa saluran keluar menuju tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Puncak torsi 45% lebih rendah berarti beban tarik dinamis sabuk V juga jauh lebih tenang sehingga interval penggantian sabuk makin panjang. Latihan: Sebutkan satu keuntungan lain bila kompresor 2 silinder memakai sudut engkol V-90° vs segaris 180°.</p>
  <h4>Batas Cakupan</h4><p>Gambaran sistem mekanis terapan.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pembahasan tata letak kompresor Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan manfaat perataan aliran pipa saat membandingkan biaya kompresor 1 vs 2 silinder.</p>
  </details>
  <details>
  <summary><h3>E. Kapan kompresor dua silinder bertingkat (two-stage) tetap butuh roda gila</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengingat perbedaan dua silinder paralel sama besar vs dua silinder bertingkat tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat perbedaan dua silinder paralel sama besar vs dua silinder bertingkat tekanan.</p>
  <h4>Poin bahasan</h4><p>Tahap 1 (tekanan rendah besar) vs tahap 2 (tekanan tinggi kecil) → bentuk torsi tidak persis kembar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompresor dua tahap (two-stage) dengan pendingin antara (intercooler), distribusi beban torsi kedua silinder diupayakan seimbang tetapi tetap memerlukan roda gila yang memadai akibat fluktuasi kompresi di tiap setengah putaran (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa beban energi per tahap dibuat mendekati 50%–50% agar pulsa torsi tetap seimbang dan tidak berat sebelah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor industri 8 bar dua tahap, silinder tekanan rendah menaikkan udara ke ~2,8 bar dan silinder kedua dari 2,8 bar ke 8 bar agar beban torsi keduanya hampir identik. Latihan: Mengapa kedua tahap kompresi dirancang memiliki rasio tekanan seimbang?</p>
  <h4>Batas Cakupan</h4><p>Catatan sekilas terapan kompresor industri.</p>
  <h4>Keterkaitan</h4><p>Menutup bab kompresor sebelum beralih ke arus start motor Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresor dua silinder sama sekali tidak memerlukan puli roda gila berbobot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengaruh Memperbesar Roda Gila terhadap Arus Start Motor Penggerak Sekilas</h2></summary>
<p><strong>Catatan:</strong> Memahami konsekuensi listrik ketika inersia roda gila diperbesar: waktu start memanjang dan arus lonjakan motor bertahan lebih lama.</p>
  <details>
  <summary><h3>A. Energi kinetik yang wajib disuplai motor saat start dari diam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung energi total yang harus dipompakan ke roda gila untuk membawanya dari 0 rpm ke ω kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi total yang harus dipompakan ke roda gila untuk membawanya dari 0 rpm ke ω kerja.</p>
  <h4>Poin bahasan</h4><p>E_start = ½ I · ω².</p>
  <h4>Definisi &amp; notasi</h4><p>Walaupun roda gila sangat membantu meratakan kerja tunak, ia merupakan beban inersia penuh saat mesin pertama kali dinyalakan sehingga motor wajib menyuplai seluruh energi kinetik ½ I ω² selama fase start (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_start = ½ I ω² (joule) dan bagi dengan torsi percepatan bersih rata-rata motor untuk menaksir waktu start t_start.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila berinersia I = 40 kg·m² pada 600 rpm (ω = 62,83 rad/s) menyerap energi E_start = 0,5 × 40 × 3.948 = 78.957 J (79 kJ) hanya untuk mulai berputar sebelum satu potong pelat pun diproses! Latihan: Hitung E_start bila putaran kerja naik menjadi 900 rpm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada beban mekanis inersia; rangkaian kelistrikan motor detail di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke energi tersimpan Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan waktu akselerasi awal saat memilih roda gila super besar untuk mesin ringan.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi waktu start t_start dari inersia total dan torsi motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung berapa detik motor berputar keras sebelum mencapai kecepatan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa detik motor berputar keras sebelum mencapai kecepatan nominal.</p>
  <h4>Poin bahasan</h4><p>t_start = (I_total · ω) / T_acc_mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan asumsi torsi percepatan rata-rata T_acc_mean (torsi start motor dikurangi torsi gesek), waktu akselerasi berbanding lurus terhadap momen inersia roda gila I (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus α_avg = T_acc / I → t_start = ω / α_avg = I·ω / T_acc (detik).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I = 40 kg·m², ω = 62,83 rad/s, dan torsi percepatan rata-rata motor adalah 100 N·m, maka waktu start mencapai t_start = 40×62,83/100 = 25,1 detik! Latihan: Hitung t_start jika I diperkecil setengahnya menjadi 20 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Pendekatan torsi rata-rata konstan selama start.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dampak panas arus start di Subbab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua motor listrik langsung mencapai putaran penuh dalam 1 detik tanpa memandang besar roda gila.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa waktu start terlalu lama memicu panas berlebih &amp; trip proteksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bahaya arus start tinggi (5–7 kali arus nominal) yang bertahan puluhan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya arus start tinggi (5–7 kali arus nominal) yang bertahan puluhan detik.</p>
  <h4>Poin bahasan</h4><p>Panas lilitan motor ∝ I_listrik² · t_start.</p>
  <h4>Definisi &amp; notasi</h4><p>Selama rotor berakselerasi lambat akibat beban roda gila besar, motor induksi AC menarik arus tinggi jauh melampaui arus nominal sehingga panas pada kumparan melonjak tajam dan relai beban lebih (overload relay) mudah memutus arus (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan estimasi t_start dengan batas durasi start maksimum motor dari katalog (lazimnya di bawah 10–15 detik untuk start langsung DOL).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada waktu start 25 detik dengan arus 6× nominal, energi panas lilitan kumparan bisa melampaui batas isolasi termal bila motor tidak dibekali pengaman atau soft-starter! Latihan: Sebutkan 1 gejala yang terjadi di panel listrik saat roda gila punch press terlalu berat bagi motor DOL.</p>
  <h4>Batas Cakupan</h4><p>Kaitan praktis mekanika terhadap penggerak motor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan motor punch press Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih relai pengaman motor yang lebih besar secara paksa demi menghindari trip saat start.</p>
  </details>
  <details>
  <summary><h3>D. Solusi rekayasa mengatasi start berat roda gila</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenalkan cara umum industri menyalakan roda gila berat tanpa membakar motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan cara umum industri menyalakan roda gila berat tanpa membakar motor.</p>
  <h4>Poin bahasan</h4><p>Motor high-slip (NEMA D), starter bintang-segitiga, soft starter, VFD, atau kopling sentrifugal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mesin beroda gila berat seperti punch press dan pemecah batu, insinyur memilih motor ber-torsi awal tinggi atau memanfaatkan soft starter dan kopling terpisah agar arus lonjakan terkendali (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi opsi paling ekonomis: pastikan kopling beban dalam posisi lepas saat start sehingga motor hanya mempercepat roda gila, lalu pertimbangkan VFD atau star-delta bila t_start lebih dari 10 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan VFD, frekuensi motor dinaikkan bertahap mengikuti arus aman selama 20–30 detik sehingga roda gila 100 kg berputar penuh dengan arus hanya ~1,2–1,5× nominal tanpa hentakan listrik! Latihan: Mengapa kopling punch press harus selalu terbuka saat motor baru dinyalakan?</p>
  <h4>Batas Cakupan</h4><p>Gambaran solusi elektro-mekanis pengantar.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian start-up sebelum analisis cadangan kejut Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan motor dalam kondisi beban penuh tersambung ke roda gila.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan akhir desain: tidak terlalu ringan, tidak terlalu berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan batas bawah inersia (C_s tunak) dengan batas atas praktis (t_start &amp; biaya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan batas bawah inersia (C_s tunak) dengan batas atas praktis (t_start &amp; biaya).</p>
  <h4>Poin bahasan</h4><p>I_min ≤ I_desain ≤ I_max_start.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan momen inersia roda gila yang baik selalu berada di dalam jendela kerja: cukup besar untuk meredam fluktuasi energi siklus, namun tidak terlalu besar hingga membebani waktu start, bantalan, dan biaya material (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan dua pemeriksaan berpasangan pada akhir desain: cek C_s saat operasi normal (tidak boleh terlalu besar) dan cek t_start saat awal nyala (tidak boleh melampaui batas motor).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target C_s = 0,05 sudah memadai, menambah roda gila hingga C_s = 0,01 hanya menggandakan berat dan memperpanjang waktu start 5 kali lipat tanpa nilai tambah nyata. Latihan: Sebutkan 2 kerugian utama bila roda gila dirancang terlalu berat dari kebutuhan.</p>
  <h4>Batas Cakupan</h4><p>Sintesis kompromi rekayasa menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan akhir cadangan energi kejut Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan hanya satu kriteria (misal C_s terkecil) dan mengabaikan seluruh dampak sampingannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Cadangan Energi Roda Gila saat Beban Kejut Melebihi Pasokan Satu Siklus</h2></summary>
<p><strong>Catatan:</strong> Evaluasi akhir perilaku roda gila sebagai baterai mekanis penolong saat terjadi beban lebih mendadak serta sintesis menuju buku berikutnya.</p>
  <details>
  <summary><h3>A. Energi yang dapat dilepas roda gila pada penurunan kecepatan sementara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung berapa joule ekstra yang tersedia bila kecepatan diperbolehkan turun 20% atau 30%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa joule ekstra yang tersedia bila kecepatan diperbolehkan turun 20% atau 30%.</p>
  <h4>Poin bahasan</h4><p>E_lepas = ½ I (ω_1² − ω_2²).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena energi kinetik bergantung pada kuadrat kecepatan sudut, penurunan putaran roda gila sebesar 30% saja sudah melepaskan lebih dari separuh (51%!) seluruh energi kinetik tersimpannya untuk menembus beban kejut (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi energi lepas f_E = 1 − (ω_2/ω_1)² untuk penurunan kecepatan 10%, 20%, dan 30%.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan 10% (ω_2 = 0,9·ω_1) melepas 1 − 0,81 = 19% energi; penurunan 20% melepas 36%; penurunan 30% melepas 51% energi total! Pada roda gila E_1 = 50 kJ, penurunan sesaat 20% menyuntikkan 18 kJ ke beban kejut. Latihan: Berapa persen energi dilepas jika kecepatan roda gila turun hingga setengahnya?</p>
  <h4>Batas Cakupan</h4><p>Asumsi pasokan motor diabaikan sesaat untuk batas bawah konservatif.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus energi kinetik Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan kecepatan 20% hanya melepaskan tepat 20% energi kinetik roda gila.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung apakah roda gila sanggup melewati satu beban kejut berlebih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan putaran minimum setelah satu kejadian pelat terlalu tebal atau beban nyangkut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan putaran minimum setelah satu kejadian pelat terlalu tebal atau beban nyangkut.</p>
  <h4>Poin bahasan</h4><p>ω_2 = √(ω_1² − 2·E_kejut / I).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah beban kejut tak terduga datang dengan energi E_kejut lebih besar dari pasokan motor, rumus konservasi energi langsung memprediksi kecepatan akhir poros dan apakah mesin akan berhenti total (Rattan, 2014, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai di dalam akar: jika ω_1² lebih dari 2·E_kejut/I, mesin berhasil melewati tumbukan sambil melambat; jika bernilai negatif, roda gila tidak cukup dan mesin akan macet (stall).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada roda gila I = 20 kg·m², ω_1 = 30 rad/s (E_1 = 9.000 J), beban kejut tak terduga E_kejut = 5.400 J meninggalkan E_2 = 3.600 J → ω_2 = √(2×3.600/20) = 18,97 rad/s (turun 36,8%, mesin tetap lolos!). Latihan: Berapa energi kejut maksimum yang sanggup ditembus roda gila tersebut sebelum benar-benar berhenti?</p>
  <h4>Batas Cakupan</h4><p>Analisis energi skalar satu kejadian kejut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas punch press Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor selalu bisa menyelamatkan mesin dalam kejadian tumbukan singkat milidetik.</p>
  </details>
  <details>
  <summary><h3>C. Pemulihan kecepatan roda gila sesudah beban kejut berlalu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung berapa siklus kosong yang dibutuhkan motor untuk memulihkan putaran ke ω_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa siklus kosong yang dibutuhkan motor untuk memulihkan putaran ke ω_1.</p>
  <h4>Poin bahasan</h4><p>t_pulih = E_kejut / (P_motor · η − P_beban_dasar).</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah melepaskan sebagian besar energi cadangannya untuk melewati satu beban kejut besar, roda gila membutuhkan waktu pemulihan selama beberapa siklus tanpa beban penuh agar kecepatan kembali normal sebelum tumbukan berikutnya tiba (Bevan, 1984, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya bersih pengisian ulang P_isi = P_motor·η − P_rugi, lalu bagi energi defisit E_kejut dengan P_isi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_kejut = 5.400 J dan daya bersih pengisian motor hanya 900 W, maka roda gila memerlukan t_pulih = 5.400 / 900 = 6,0 detik untuk kembali ke putaran penuh ω_1! Latihan: Apa bahaya bila beban kejut berikutnya datang saat baru 2 detik berlalu?</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan energi makro antar-kejadian.</p>
  <h4>Keterkaitan</h4><p>Meneruskan analisis waktu jeda Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan memasukkan benda kerja baru ketika putaran roda gila masih jauh di bawah kecepatan kerja.</p>
  </details>
  <details>
  <summary><h3>D. Peran pengaman geser (shear pin) atau kopling slip saat macet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi poros dan rangka dari kehancuran saat energi raksasa roda gila terhenti mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi poros dan rangka dari kehancuran saat energi raksasa roda gila terhenti mendadak.</p>
  <h4>Poin bahasan</h4><p>Penghenti mendadak melepaskan torsi kejut amat besar → wajib pengaman mekanis pemutus beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Cadangan energi raksasa roda gila adalah pedang bermata dua: saat beban benar-benar macet (jammed), seluruh energi kinetiknya akan menghancurkan poros engkol atau rangka bila tidak ada shear pin atau kopling pembatas torsi (Mabie dan Reinholtz, 1987, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang kopling gesek pembatas torsi atau pin pengaman geser di jalur keluar tenaga roda gila menuju beban kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghentikan 50 kJ energi kinetik dalam jarak sudut hanya 0,05 rad (~3°) berarti menciptakan torsi rata-rata 50.000/0,05 = 1.000.000 N·m (1 MN·m!) yang langsung mematahkan poros baja! Latihan: Mengapa shear pin sengaja dibuat paling lemah daripada komponen poros utama?</p>
  <h4>Batas Cakupan</h4><p>Keselamatan beban kejut mekanis.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian cadangan energi dengan kesadaran keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Memasang pin pengaman pengganti dari baja keras berkekuatan tinggi sehingga merusak poros saat mesin macet.</p>
  </details>
  <details>
  <summary><h3>E. Latihan rangkuman akhir Buku 52 dan jembatan menuju topik lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyelesaikan audit kompetensi Buku 52 dan mengaitkannya ke buku penyeimbangan dan dinamika lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan audit kompetensi Buku 52 dan mengaitkannya ke buku penyeimbangan dan dinamika lanjut.</p>
  <h4>Poin bahasan</h4><p>Ringkasan W_siklus, T_mean, ΔE, C_s, C_e, I, σ_rim → Buku 55 (Penyeimbangan) &amp; Buku 56 (Gaya Sendi).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan tuntasnya diagram momen puntir, koefisien fluktuasi, dan perancangan inersia roda gila pada Buku 52, pembaca telah siap mendalami penyeimbangan massa berputar/bolak-balik (Buku 55) serta analisis gaya sendi dinamis (Buku 56) (Uicker et al., 2017, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan verifikasi ringkas 3 langkah: (1) hitung I dari ΔE, ω, C_s; (2) cek energi lepas saat turun 20%; (3) cek tegangan rim σ = ρ·v².</p>
  <h4>Contoh &amp; latihan</h4><p>Misal ΔE = 1.000 J, N = 300 rpm (ω = 31,42 rad/s), C_s = 0,05: I = 1.000/(987×0,05) = 20,26 kg·m²; jika turun 20%, roda gila melepas 36% energi kinetik rata-rata (3.600 J). Jembatan ke Buku 55 &amp; 56: sesudah torsi rotasi diratakan roda gila, langkah berikutnya adalah menyeimbangkan gaya kocok inersia di Buku 55 dan menghitung gaya pada sendi di Buku 56! Latihan: Sebutkan 1 perbedaan pokok antara masalah yang diselesaikan roda gila (Buku 52) dengan counterweight (Buku 55).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 52 (tidak mencakup penyimpanan energi utilitas Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 52 ke Buku 55 (Penyeimbangan) dan Buku 56 (Gaya Sendi).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua getaran mesin dapat dihilangkan dengan memperbesar roda gila tanpa menyeimbangkan massa torak.</p>
  </details>
</details>
