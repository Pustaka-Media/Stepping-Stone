<h1>Nitriding: Lapisan Paling Keras Tanpa Distorsi Berarti</h1>

<h2>Daftar Bab Buku 65</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 Teknik Mesin | Cabang 04 Material dan Metalurgi | Rumpun Perlakuan Panas dan Pengerasan | Nomor Buku 65 | Edisi Blueprint v1 (Terverifikasi Python &amp; Standar Resmi ASM/SAE/EN 2001–2015).</p>

<p><strong>Batas Cakupan:</strong> Mekanisme difusi nitrogen pada keadaan feritik di bawah suhu transformasi A<sub>c1</sub> (<em>nitriding</em> 490–560 &deg;C); potensi nitriding <em>K<sub>N</sub></em> dan diagram fasa Lehrer; kinetika parabolik dan Arrhenius; struktur <em>compound zone</em> (<em>white layer</em> &varepsilon; dan &gamma;') serta zona difusi; proses <em>gas nitriding</em> satu dan dua tahap (Floe), kontrol pipet disosiasi dan sensor H<sub>2</sub>, serta keselamatan amonia; <em>plasma/ion nitriding</em> DC pulsa (AMS 2759/8A) dan aplikasi baja tahan karat/<em>titanium</em>; <em>salt-bath</em> dan <em>nitrocarburizing</em> (FNC/QPQ) secara komparatif ringkas; pemilihan baja nitriding (EN 10085:2001 <code>34CrAlMo5-10 / 1.8507</code>, <code>4140</code>, <code>H13</code>) dan <em>pre-tempering</em>; prosedur pengujian kekerasan mikro, penentuan kedalaman efektif NHD/Nht, dan inspeksi <em>white layer</em>; serta perhitungan pertumbuhan dimensi (<em>growth</em>), <em>masking</em>, dan spesifikasi gambar kerja. TIDAK membahas <em>carburizing</em> atau <em>carbonitriding</em> (milik Buku 64), dan TIDAK membahas pengerasan induksi atau <em>flame hardening</em> (milik Buku 66).</p>

<p><strong>Peta Sumber Primer &amp; Daftar Pustaka Utama:</strong></p>
<ul>
<li><strong>Dossett, J. L., &amp; Totten, G. E. (Eds.). (2014).</strong> <em>ASM Handbook, Volume 4D: Heat Treating of Irons and Steels</em>. Materials Park, OH: ASM International. ISBN 978-1-62708-066-8. (Rujukan utama Ch. 7: <em>Nitriding Structure and Properties of Nitrided Layers</em>; Ch. 30: <em>Nitriding of Stainless Steels</em>).</li>
<li><strong>Mittemeijer, E. J., &amp; Somers, M. A. J. (Eds.). (2015).</strong> <em>Thermochemical Surface Engineering of Steels</em>. Woodhead Publishing / Elsevier. ISBN 978-0-85709-592-3 (cetak) / 978-0-85709-652-4 (daring). (Rujukan utama termodinamika potensi nitriding <em>K<sub>N</sub></em>, diagram Lehrer, kinetika difusi, dan evolusi <em>compound layer</em>).</li>
<li><strong>SAE International. (2007).</strong> <em>AMS 2759/8A: Ion Nitriding</em> (revisi Juni 2007). (Rujukan standar kontrol proses <em>plasma/ion nitriding</em>, kualitas permukaan, dan verifikasi uji).</li>
<li><strong>CEN. (2001).</strong> <em>EN 10085:2001: Nitriding steel, Technical delivery conditions</em>. (Rujukan komposisi dan sifat mekanis baja nitriding <code>34CrAlMo5-10 / 1.8507</code> kondisi <code>+QT</code>).</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Nitriding dalam Rekayasa Permukaan Termokimia</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan posisi unik nitriding feritik di bawah suhu eutektoid (~500–580 °C) dibanding proses suhu tinggi seperti karburisasi, sekaligus menegaskan batas cakupan Buku 65 terhadap Buku 64 (karburisasi/karbonitriding) dan Buku 66 (pengerasan induksi/flame).</p>
  <details>
  <summary><h3>A. Mengapa Nitriding Berjalan di Daerah Ferit (~500 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan utama difusi nitrogen pada fasa ferit tanpa transformasi austenit–martensit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisik mengapa nitriding menghasilkan kekerasan permukaan tinggi dengan distorsi dimensi sangat rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan suhu proses nitriding (`480–580 °C`, feritik) versus proses austenitik (`>850 °C`); ketiadaan *quench* cepat; mekanisme penguatan presipitasi nitrida paduan (`AlN`, `CrN`, `Mo2N`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengerasan feritik: difusi atom nitrogen (N) ke dalam matriks ferit ($\alpha$-Fe) tanpa mengubah struktur kristal menjadi austenit ($\gamma$-Fe).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi awal: (1) pastikan komponen memerlukan kekerasan aus tinggi (`800–1200 HV`) dan toleransi dimensi ketat; (2) pastikan baja sudah di-*quench & temper* pada suhu minimal `50–80 °C` di atas suhu nitriding agar inti tidak melunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros ekstrusi atau roda gigi presisi baja `34CrAlMo5-10` yang sudah digerinda akhir dinitriding pada `510 °C` hanya mengalami perubahan dimensi beberapa mikrometer sehingga tidak memerlukan penggerindaan berat ulang. Latihan: Mengapa baja karbon rendah polos tanpa Cr–Mo–Al tidak mampu mencapai kekerasan `1000 HV` saat dinitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia atmosfer karburisasi maupun karbonitriding yang menjadi cakupan Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konsep dari Buku 64 menuju rekayasa permukaan suhu rendah. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nitriding membutuhkan celupan oli (*oil quench*) setelah pemanasan agar permukaan menjadi keras.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Singkat: Nitriding vs Karburisasi vs Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menjajarkan parameter inti tiga proses pengerasan permukaan tanpa mengulang detail operasi Buku 64 dan 66.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih proses paling tepat berdasarkan target kekerasan, kedalaman lapisan, dan toleransi distorsi.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks perbandingan: suhu operasi, kekerasan permukaan tipikal, kedalaman lapisan efektif (*case depth*), kebutuhan *quench*, tingkat distorsi, dan lama siklus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Compound layer* (lapisan putih/senyawa nitrida $\varepsilon$/$\gamma'$) dan *diffusion zone* (zona difusi di bawahnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur saring: pilih nitriding untuk presisi tinggi, aus abrasif/adhesif ringan, ketahanan panas hingga `~500 °C`, dan *case depth* dangkal–sedang (`0,1–0,6 mm`); pilih proses lain bila menuntut beban kejut tinggi dengan *case depth* `>1,5 mm`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cetakan injeksi/die casting aluminium (`H13`) yang beroperasi panas dan menuntut tahan *soldering* hingga `500 °C`, nitriding unggul karena lapisan nitrida tidak melunak secepat martensit karburisasi di atas `200 °C`. Latihan: Tentukan pilihan terbaik (nitriding atau karburisasi) untuk roda gigi truk berat berbeban impak besar dengan *case depth* `1,8 mm`.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan parameter pemilihan tingkat tinggi; prosedur karburisasi tetap di Buku 64 dan induksi di Buku 66.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pembeda cakupan Buku 65 di dalam rumpun Perlakuan Panas dan Pengerasan. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 4 & Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nitriding untuk menggantikan karburisasi secara buta pada komponen yang menuntut *case depth* `>1,5 mm` tanpa menghitung lamanya siklus tungku.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Baja Nitriding Mengandung Al, Cr, dan Mo</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran kimiawi unsur paduan pembentuk nitrida stabil dalam menghasilkan kekerasan puncak hingga `~1200 HV`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghubungkan kandungan `Al`, `Cr`, dan `Mo` dengan kekerasan permukaan dan ketangguhan zona difusi.</p>
  <h4>Poin bahasan</h4>
  <p>Aluminum (`0,8–1,2%`) pembentuk `AlN` sangat keras; Kromium (`1,0–1,8%`) pembentuk `CrN` penyeimbang kekerasan dan ketebalan; Molibdenum (`0,15–0,35%`) pencegah *temper embrittlement* selama pemanasan panjang `500 °C`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Afinitas termodinamika nitrogen terhadap unsur paduan kuat (Al, Cr, V, Ti) mendorong presipitasi nitrida nanometer koheren yang mendistorsi kisi ferit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prediksi: baja `Cr–Mo` (seperti `4140`) umumnya mencapai `~650–800 HV`, baja `Cr–Mo–V` / perkakas (`H13`) mencapai `~900–1050 HV`, sedangkan baja khusus `Cr–Mo–Al` (`34CrAlMo5-10`) mencapai puncak `~1050–1200 HV`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja `34CrAlMo5-10` (EN 10085 / `1.8507`) memiliki `Cr 1,0–1,3%`, `Mo 0,15–0,25%`, dan `Al 0,8–1,2%` sehingga sanggup melampaui `1000–1150 HV` di zona difusi dekat permukaan. Latihan: Jelaskan fungsi spesifik penambahan `Mo` sekitar `0,2%` pada baja nitriding yang direndam `40` jam pada `510 °C`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan baja cair atau metalurgi ekstraktif di tungku EAF.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan baja nitriding secara rinci pada Bab 5. Sumber: EN 10085:2001; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kekerasan ekstrem `1200 HV` dengan kadar karbon baja yang tinggi, padahal pada nitriding pengerasan terutama lahir dari presipitasi `AlN` dan `CrN`.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip 'Hampir Tanpa Distorsi' dan Batas Nyatanya</h3></summary>
  <p><strong>Catatan:</strong> Membedakan antara distorsi termal besar (akibat *quench*) dengan pertumbuhan dimensi mikro terprediksi (*growth*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memperkirakan arah dan besaran perubahan dimensi khas setelah nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Penyerapan atom N ke kisi besi menaikkan volume spesifik permukaan sehingga komponen tumbuh tipis (`~0,005–0,025 mm` per sisi sesuai *case depth*); pelepasan tegangan sisa permesinan lama masih dapat melengkungkan benda tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Nitriding growth*: pertambahan dimensi seragam mikroskopis akibat masuknya nitrogen dan pembentukan fasa nitrida bervolume lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kendali: (1) lakukan *stress relief* di suhu `~550 °C` sebelum pemesinan akhir; (2) beri kelonggaran stok gerinda akhir sangat tipis atau *lapping* (`0,01–0,02 mm`) bila toleransi di bawah `IT5`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah poros silinder presisi berdiameter `50 mm` yang mengalami *growth* radial `0,010 mm` akan membesar menjadi `50,020 mm` setelah nitriding; nilai ini sangat seragam dan dapat diantisipasi saat pembubutan akhir. Latihan: Mengapa komponen pelat panjang berdinding tipis yang belum di-*stress relieve* tetap bisa sedikit melengkung meski dinitriding di `500 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan simulasi elemen hingga distorsi termomekanis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan toleransi bengkel sebelum masuk Bab 12 dan Bab 14. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan frasa 'tanpa distorsi' sebagai perubahan dimensi tepat `0,000 mm` sehingga lupa memperhitungkan *nitriding growth* pada pasangan lubang ketat.</p>
  </details>
  <details>
  <summary><h3>E. Peta Dua Teknologi Utama: Gas Nitriding dan Plasma Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas alur utama buku: nitriding gas berbasis amonia (NH$_3$) dan nitriding plasma/ion (*glow discharge*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan mekanisme pemasokan atom nitrogen pada nitriding gas dan plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Gas nitriding (disosiasi amonia pada permukaan baja panas); plasma nitriding (ionisasi campuran gas N$_2$/H$_2$ dalam medan listrik vakum bertekanan rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Disosiasi amonia: $2\text{NH}_3 \rightleftharpoons 2[\text{N}]_{\text{Fe}} + 3\text{H}_2$; plasma *sputtering*: ion H$_2^+$/N$_2^+$ menembak permukaan untuk membersihkan oksida pasif sekaligus memasok N aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah orientasi: pelajari mekanisme dasar di Bab 2–4, pemilihan baja di Bab 5, proses gas di Bab 6–7, proses plasma di Bab 8–10, serta inspeksi & aplikasi di Bab 11–16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada komponen baja tahan karat yang tertutup lapisan pasif $\text{Cr}_2\text{O}_3$, plasma nitriding lebih mudah memulai difusi nitrogen dibanding gas nitriding biasa tanpa *depassivation* kimia khusus. Latihan: Sebutkan satu keuntungan pengendalian *masking* (lapisan tahan nitriding) pada proses plasma dibanding gas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail keselamatan gas amonia beracun/mudah terbakar atau K3 pabrik penuh (ranah K3 dan Ergonomi Industri).</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan peta navigasi seluruh Buku 65. Sumber: Mittemeijer & Somers (2015); AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nitrocarburizing suhu tinggi maupun nitriding bak garam (*salt bath*) beracun sebagai satu proses identik dengan nitriding gas/plasma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Termodinamika dan Struktur Lapisan Hasil Nitriding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur lapisan ganda hasil nitriding (compound layer dan diffusion zone) serta aturan potensi nitriding (KN) berbasis diagram Lehrer untuk mencegah fasa getas tak diinginkan.</p>
  <details>
  <summary><h3>A. Arsitektur Dua Lapisan: Compound Layer dan Diffusion Zone</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat, ketebalan, dan fungsi mekanis lapisan putih terluar terhadap zona difusi di bawahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca profil mikrostruktur nitriding normal pada etsa Nital dan menjelaskan fungsi tiap lapisannya.</p>
  <h4>Poin bahasan</h4>
  <p>*Compound layer* (`white layer`, tebal `5–25 µm`, tahan aus luncur dan korosi ringan); *diffusion zone* (tebal `0,1–0,8 mm`, penopang beban kontak dan pengangkat batas lelah); inti (*core*, sifat Q&T awal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*White layer* disebut demikian karena tidak mudah teretsa gelap oleh larutan Nital `2–4%` sehingga tampak putih mengilap di mikroskop optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) identifikasi pita putih tipis di tepi luar; (2) ukur kedalaman transisi kekerasan dari bawah pita putih hingga kembali ke kekerasan inti `+50 HV`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Roda gigi presisi yang dinitriding `30` jam dapat memiliki lapisan putih tipis `8 µm` untuk tahan *scuffing*, ditopang zona difusi `0,35 mm` ber-kekerasan puncak `950 HV` yang menahan beban lelah gigi. Latihan: Mengapa lapisan putih terlalu tebal (`>25 µm`) pada komponen berbeban impak tinggi sering menjadi masalah?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pelapisan PVD/CVD eksternal yang bukan proses difusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pengujian metalografi dan mikro-kekerasan di Bab 11. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bagian keras hasil nitriding hanyalah lapisan putih tipis `10 µm` dan lupa peran penting zona difusi di bawahnya.</p>
  </details>
  <details>
  <summary><h3>B. Fasa Epsilon (ε) vs Gamma Prime (γ') pada Lapisan Senyawa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur kristal, kadar nitrogen, dan sifat mekanis kedua fasa nitrida besi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan kapan lapisan senyawa $\gamma'$ tunggal lebih dipilih dibanding campuran $\varepsilon + \gamma'$.</p>
  <h4>Poin bahasan</h4>
  <p>Fasa $\gamma'$ ($\text{Fe}_4\text{N}$, kubik *fcc*, ~`5,7–6,1 wt% N`, lebih tangguh/ulet); fasa $\varepsilon$ ($\text{Fe}_{2\text{–}3}\text{N}$, heksagonal *hcp*, ~`8–11 wt% N`, lebih keras dan lebih tahan aus serta korosi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan multifasa ($\varepsilon + \gamma'$) memiliki regangan batas fasa tinggi sehingga lebih mudah retak (*spalling*) bila terbebani kejut tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) untuk aplikasi lentur/kontak lelah tinggi (roda gigi presisi), arahkan ke $\gamma'$ tunggal tipis atau bebas *white layer*; (2) untuk keausan luncur/korosi ringan, manfaatkan $\varepsilon$ padat minim pori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses *plasma nitriding* presisi, pengaturan campuran gas N$_2$ rendah (`10–20%`) dapat menghasilkan lapisan $\gamma'$ tunggal tipis (`4–6 µm`) atau bahkan tanpa lapisan senyawa (*diffusion zone only*). Latihan: Mengapa lapisan $\varepsilon$ yang sangat berpori di bagian paling luar bisa merugikan keakuratan dimensi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan diagram terner Fe–N–C secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol gas Bab 6–9 dengan kualitas lapisan Bab 11. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan fasa $\varepsilon$ dan $\gamma'$ dan menganggap semua 'lapisan putih' memiliki sifat mekanis identik.</p>
  </details>
  <details>
  <summary><h3>C. Potensi Nitriding (KN) dan Diagram Lehrer</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan parameter kendali utama gas nitriding ($K_N$) untuk memprediksi fasa nitrida yang terbentuk pada suhu tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung potensi nitriding $K_N$ dari tekanan parsial NH$_3$ dan H$_2$ serta memetakan posisinya di diagram Lehrer.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram Lehrer (sumbu vertikal $K_N$ skala log, sumbu horizontal suhu `400–700 °C`) dengan batas kestabilan fasa $\alpha$, $\gamma'$, dan $\varepsilon$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensi nitriding: $K_N = \frac{p_{\text{NH}_3}}{p_{\text{H}_2}^{3/2}}$ (satuan $\text{atm}^{-1/2}$ atau $\text{bar}^{-1/2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) ukur fraksi volume gas buang NH$_3$ terdisosiasi; (2) hitung tekanan parsial $p_{\text{NH}_3}$ dan $p_{\text{H}_2}$ pada total `1 atm`; (3) hitung $K_N$ dan baca bidang fasa di diagram Lehrer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gas buang tungku (`P = 1 atm`) terdiri atas `60%` NH$_3$ sisa ($p_{\text{NH}_3}=0{,}60$) dan `30%` H$_2$ ($p_{\text{H}_2}=0{,}30$, sisanya `10%` N$_2$), maka $K_N = \frac{0{,}60}{0{,}30^{3/2}} = \frac{0{,}60}{0{,}1643} = 3{,}65\text{ atm}^{-1/2}$. Pada `520 °C`, nilai $K_N = 3{,}65$ cukup tinggi untuk menumbuhkan lapisan $\varepsilon + \gamma'$. Latihan: Hitung $K_N$ jika gas sisa `40%` NH$_3$ dan `45%` H$_2$ pada `1 atm`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kesetimbangan kimia kompleks multikomponen gas pembawa CO/CO$_2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis utama untuk kendali dua-tahap (Floe process) di Bab 6. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persen disosiasi amonia saja sudah cukup untuk menilai kekuatan nitriding tanpa mempertimbangkan pangkat $3/2$ pada $p_{\text{H}_2}$.</p>
  </details>
  <details>
  <summary><h3>D. Penguatan Presipitasi Nitrida vs Jaringan Nitrida Batas Butir</h3></summary>
  <p><strong>Catatan:</strong> Membedakan presipitasi halus intragranular (menguatkan) dari jaringan nitrida kasar di batas butir (menggetaskan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali tanda metalografi *grain boundary nitride network* yang wajib dihindari.</p>
  <h4>Poin bahasan</h4>
  <p>Presipitat koheren `AlN`/`CrN` skala nanometer di dalam butir ferit mengunci pergerakan dislokasi; jaringan $\text{Fe}_4\text{N}$ atau $\text{CrN}$ di sepanjang batas butir prior-austenit memicu retak getas intergranular.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemicu jaringan batas butir: potensi $K_N$ terlalu tinggi terlalu lama pada suhu tinggi atau kadar paduan batas butir pekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cegah: (1) kendalikan $K_N$ tepat di bawah ambang *over-nitriding* sesuai kurva Lehrer; (2) hindari pemanasan lokal sudut tajam yang menyerap N dari dua sisi sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sudut gigi runcing (`90°`) roda gigi yang dinitriding berlebihan, atom N masuk dari dua muka sehingga membentuk jaringan nitrida putih tebal di batas butir yang mudah terkelupas saat terkena beban kontak pertama. Latihan: Mengapa ujung tajam komponen harus diberi *chamfer* kecil (`0,3–0,5 mm`) sebelum dinitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode mikroskopi elektron transmisi (TEM) beresolusi atom.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cacat metalografi Bab 11 dengan prinsip kontrol desain Bab 14. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sudut komponen `90°` tajam tanpa *chamfer* lalu heran ketika ujungnya rontok setelah nitriding.</p>
  </details>
  <details>
  <summary><h3>E. Batas Suhu Reaksi Eutektoid Fe–N (~590 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa nitriding feritik dijaga di bawah `590 °C` agar tidak terbentuk fasa austenit nitrogen (*Braunite*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan batas suhu aman operasi tungku untuk mencegah distorsi dan fasa getas tak terduga.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sistem Fe–N, suhu eutektoid berada pada `~590 °C`; di atasnya fasa $\gamma$ (austenit kaya N) muncul dan saat didinginkan dapat bertransformasi menjadi fasa martensit/braunite yang mengubah dimensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang aman nitriding feritik standar: `480–560 °C` (paling umum `500–520 °C`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: (1) kalibrasi keseragaman suhu tungku (`±5 °C` atau lebih ketat sesuai AMS); (2) pastikan suhu *tempering* inti sebelumnya minimal `550–600 °C`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila sebuah tungku nitriding yang disetel `550 °C` mengalami *overshoot* lokal hingga `605 °C` akibat *thermocouple* rusak, terbentuk kantong *braunite* dan distorsi lokal pada komponen presisi. Latihan: Apa dua kerugian utama bila sebuah baja `34CrAlMo5-10` yang sudah ditemper di `500 °C` lalu dinitriding pada `530 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses *austenitic nitrocarburizing* di atas `600 °C`.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan jendela suhu Bab 6–9. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu nitriding ke `620 °C` dengan harapan mempercepat difusi tanpa menyadari melewati batas eutektoid Fe–N.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kinetika Difusi Nitrogen dan Estimasi Kedalaman Lapisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hukum difusi parabolik untuk memperkirakan tebal lapisan difusi (case depth) sebagai fungsi waktu dan suhu, sehingga insinyur dapat memprediksi lama siklus tungku secara realistis.</p>
  <details>
  <summary><h3>A. Hukum Parabolik Pertumbuhan Lapisan ($x = k\sqrt{t}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan hubungan dasar antara kedalaman penetrasi nitrogen dan akar kuadrat waktu proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memperkirakan waktu siklus nitriding tambahan jika target *case depth* dinaikkan.</p>
  <h4>Poin bahasan</h4>
  <p>Konsekuensi praktis: untuk menggandakan kedalaman lapisan dari `0,25 mm` menjadi `0,50 mm`, waktu tungku tidak cukup digandakan melainkan harus diperpanjang **4 kali lipat**!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan parabolik: $x = k(T) \sqrt{t}$, dengan $x$ kedalaman lapisan (mm), $t$ waktu (jam), dan $k(T)$ konstanta laju pertumbuhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) peroleh $k$ empiris untuk mutu baja dan suhu tertentu; (2) hitung $t = (x/k)^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pada `510 °C` baja `34CrAlMo5-10` mencapai `0,25 mm` dalam `12` jam ($k = 0{,}25 / \sqrt{12} = 0{,}0722\text{ mm/jam}^{1/2}$), maka untuk mencapai `0,50 mm` diperlukan waktu $t = (0{,}50 / 0{,}0722)^2 = 48\text{ jam}$ (`4×` lebih lama!). Latihan: Hitung estimasi waktu pada kondisi sama untuk mencapai *case depth* `0,40 mm`.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan $K_N$ dijaga konstan di atas batas permukaan dan tidak ada hambatan pasivasi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan biaya waktu dan energi tungku pada Bab 6–9 dan Bab 14. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkirakan waktu nitriding secara linear (misal menganggap `0,50 mm` cukup `2×` waktu `0,25 mm`).</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Suhu Terhadap Koefisien Difusi (Arrhenius)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kenaikan suhu `20–30 °C` dapat mempercepat laju difusi namun berisiko menurunkan kekerasan puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rasio perubahan koefisien difusi $D$ akibat pergeseran suhu operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi Arrhenius: $D = D_0 \exp(-Q / RT)$; *trade-off* suhu tinggi (`540–560 °C`): lapisan lebih dalam dalam waktu sama, tetapi presipitat nitrida lebih kasar sehingga kekerasan puncak sedikit turun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi aktivasi difusi nitrogen dalam ferit $\alpha$-Fe khas berada sekitar $Q \approx 76{,}8\text{–}78\text{ kJ/mol}$ ($R = 8{,}314\text{ J/mol}\cdot\text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: gunakan rasio $\frac{D_2}{D_1} = \exp\left[-\frac{Q}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)\right]$ dengan suhu dalam Kelvin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $Q = 77000\text{ J/mol}$, menaikkan suhu dari `500 °C` (`773,15 K`) ke `530 °C` (`803,15 K`) menghasilkan rasio $D_2/D_1 = \exp\left[-\frac{77000}{8{,}314}\left(\frac{1}{803{,}15}-\frac{1}{773{,}15}\right)\right] = 1{,}56$ (`+56%` lebih cepat!). Latihan: Hitung rasio $D_2/D_1$ bila suhu naik dari `500 °C` ke `550 °C`.</p>
  <h4>Batas Cakupan</h4>
  <p>Model berlaku untuk difusi N murni dalam ferit; paduan tinggi Cr/Al memperlambat laju efektif akibat efek *trapping*.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan pemilihan suhu dua-tahap (500 °C lalu 530 °C) di Bab 6. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka suhu dalam derajat Celsius langsung ke rumus eksponensial Arrhenius tanpa mengubahnya ke Kelvin.</p>
  </details>
  <details>
  <summary><h3>C. Efek Perangkap Paduan (Alloy Trapping) pada Kedalaman Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa baja karbon polos memiliki zona difusi dalam namun lunak, sedangkan baja paduan tinggi (`H13`, baja tahan karat) lapisan tipis namun sangat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi profil kekerasan (curam vs landai) berdasarkan kadar unsur pembentuk nitrida.</p>
  <h4>Poin bahasan</h4>
  <p>Atom N terikat kuat membentuk presipitat `AlN`/`CrN` sehingga pergerakan N ke inti melambat; profil *case* baja `34CrAlMo5-10` sangat keras (`>1000 HV`) tapi lebih dangkal dan transisinya lebih curam dibanding `4140`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kekekalan massa: semakin tinggi konsentrasi unsur pengikat (Al, Cr, V), semakin banyak N yang tertahan di dekat permukaan per mikrometer kedalaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: bandingkan kurva profil kekerasan mikro (`HV` vs kedalaman `mm`) antara baja `4140` (landai, puncak ~`700 HV`) terhadap `34CrAlMo5-10` (curam, puncak ~`1100 HV`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus plasma `510 °C / 20 jam` yang sama, baja `4140` dapat mencapai *case depth* `~0,40 mm` (`~680 HV`), sedangkan baja perkakas `H13` (~`5% Cr`, `1% V`) hanya mencapai `~0,18 mm` namun kekerasan puncaknya mencapai `~1000 HV`! Latihan: Mengapa baja tahan karat austenitik `316L` (`17% Cr`) memiliki lapisan nitriding yang jauh lebih tipis dibanding `4140`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan simulasi numerik difusi-reaksi multikomponen (Dictra).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menghindari salah target kedalaman pada Bab 5 dan Bab 14. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan baja perkakas `H13` mencapai kedalaman `0,6 mm` hanya dalam `15` jam karena melihat grafik baja `4140`.</p>
  </details>
  <details>
  <summary><h3>D. Definisi Kedalaman Lapisan Efektif (Nht) vs Total Case Depth</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara penentuan batas kedalaman lapisan nitriding sesuai standar industri agar spesifikasi gambar tidak bermakna ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan nilai *nitriding hardness depth* (NHD/Nht) dari tabel profil kekerasan mikro.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi umum ISO/DIN: kedalaman tegak lurus permukaan tempat kekerasan turun mencapai **kekerasan inti + 50 HV** (sering dinotasikan `Nht` atau `NHD = HV_core + 50 HV`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas uji kekerasan mikro: umumnya memakai beban Vickers `HV0.5` atau `HV1` (beban `0,5` atau `1,0 kgf`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ukur: (1) ukur rata-rata kekerasan inti jauh di dalam benda; (2) tambahkan `50 HV` sebagai garis potong; (3) interpolasi linear antara dua titik indentasi di sekitar garis potong tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila kekerasan inti terukur `300 HV`, maka garis potong NHD adalah `350 HV`. Jika pada kedalaman `0,30 mm` terukur `380 HV` dan pada `0,40 mm` terukur `330 HV`, maka interpolasi linear memberi $\text{NHD} = 0{,}30 + \frac{380-350}{380-330}\times(0{,}40-0{,}30) = 0{,}36\text{ mm}$. Latihan: Hitung NHD jika `HV_core = 280`, titik `0,20 mm = 370 HV`, dan titik `0,30 mm = 310 HV`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang tata cara kalibrasi mesin uji Vickers penuh (ASTM E384).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar inspeksi kualitas utama pada Bab 11. Sumber: AMS 2759/8A; Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan di gambar teknik 'case depth 0,3 mm' tanpa menyebut apakah itu batas `HV_core + 50 HV`, `500 HV`, atau total etsa mikroskop.</p>
  </details>
  <details>
  <summary><h3>E. Batas Tipis Komponen (Thin-Section) dan Penetrasi Dua Sisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko kegetasan penuh apabila komponen terlalu tipis sehingga zona difusi bertemu di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi rasio tebal komponen minimum terhadap target *case depth*.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen seperti bilah tipis, pegas, atau dinding tabung kecil yang dinitriding dari kedua sisi dapat kehilangan seluruh inti uletnya bila `2 × NHD` mendekati tebal dinding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah aman praktis: tebal dinding minimum sebaiknya `≥ 6 × NHD` (maksimum total kedalaman kedua sisi `≤ 1/3` tebal dinding).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: kalikan target NHD dengan `6` lalu bandingkan dengan tebal bagian tertipis benda kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk target NHD `0,30 mm` pada kedua sisi, tebal penampang minimum aman adalah `6 × 0,30 = 1,80 mm`. Bila dinding komponen hanya `0,80 mm`, maka dua zona difusi `0,30 mm` hanya menyisakan inti `0,20 mm` sehingga benda mudah patah getas! Latihan: Berapa batas maksimum NHD aman untuk rusuk pendingin setebal `1,2 mm` yang dinitriding kedua sisi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tegangan patah pelat tipis berbasis FEA.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan desain penting menuju Bab 14. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memerintahkan spesifikasi NHD `0,5 mm` yang sama untuk poros besar `80 mm` maupun dinding tipis `1,0 mm` dalam satu cetakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sifat Mekanis dan Tribologi Lapisan Nitriding</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas manfaat nyata nitriding pada ketahanan aus, batas lelah lentur, ketahanan panas hingga 500 °C, serta ketahanan korosi ringan sekaligus batas kerentanannya terhadap beban titik ekstrem.</p>
  <details>
  <summary><h3>A. Ketahanan Aus Adhesif, Abrasif, dan Anti-Galling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa permukaan bernitrida sangat efektif mencegah pengelasan dingin (*galling/seizing*) pada pasangan logam bergesek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fasa nitrida $\varepsilon$/$\gamma'$ menurunkan koefisien gesek dan keausan luncur.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan senyawa keramik-logam memiliki ikatan kovalen/campuran sehingga tidak mudah berdifusi atau menempel dengan baja pasangan; koefisien gesek kering lebih rendah dan ketahanan *scuffing* naik tajam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan permukaan `800–1200 HV` jauh melampaui kekerasan debu abrasif sedang maupun baja perkakas lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi: gunakan nitriding pada pasangan luncur presisi seperti *camshaft*, *plunger* pompa, batang katup, dan *dies* ekstrusi plastik/logam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada *screw* dan *barrel* mesin injeksi plastik berisi serat kaca abrasif, nitriding `34CrAlMo5-10` hingga `~1050 HV` mampu memperpanjang umur pakai dari hitungan bulan menjadi beberapa tahun. Latihan: Mengapa dua komponen bernitriding dengan kekerasan berbeda sedikit (misal `950 HV` vs `1100 HV`) bekerja lebih aman daripada pasangan identik lunak?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian tribo-pin-on-disk laboratorium penuh (ASTM G99).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur Bab 2 dengan aplikasi lapangan Bab 13. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lapisan nitriding sama dengan pelapis *hard chrome* tanpa pori yang bisa menahan asam kuat pekat.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan Sisa Tekan dan Kenaikan Batas Lelah Lentur</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana pertumbuhan volume spesifik zona difusi menanam tegangan sisa tekan tinggi di permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan nitriding mampu menaikkan batas lelah komponen ber-takik secara signifikan.</p>
  <h4>Poin bahasan</h4>
  <p>Profil tegangan sisa tekan (khas `-400` hingga `-800 MPa` di zona difusi dekat permukaan) menghambat pembukaan dan perambatan retak lelah pada poros, engkol (*crankshaft*), dan kaki gigi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan batas lelah lentur rotasi akibat nitriding umumnya berkisar `25–50%` (lebih tinggi lagi pada komponen ber-takik tajam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: pastikan tidak menggerinda terlalu dalam setelah nitriding agar zona tegangan tekan puncak dekat permukaan tidak terbuang habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poros engkol (*crankshaft*) otomotif beban tinggi, nitriding di area *fillet* jurnal secara langsung menunda inisiasi retak lelah lentur meskipun jari-jari *fillet* terbatas ruang mesin. Latihan: Mengapa tegangan sisa tekan permukaan justru diimbangi oleh tegangan sisa tarik kecil di bagian inti?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kurva difraksi sinar-X ($\sin^2\psi$) pengukuran tegangan sisa penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi argumen utama pemakaian nitriding pada *shaft* dan *gear* di Bab 13. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggerinda `0,2 mm` permukaan setelah nitriding dengan target *case depth* `0,3 mm`, sehingga membuang hampir seluruh lapisan keras dan tegangan sisa tekan.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan Panas (Hot Hardness) Hingga ~500 °C</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kestabilan kekerasan lapisan nitriding terhadap martensit karburisasi saat terpapar panas layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi keunggulan nitriding untuk komponen yang bekerja pada suhu `250–500 °C`.</p>
  <h4>Poin bahasan</h4>
  <p>Martensit hasil karburisasi mulai melunak cepat di atas `180–200 °C` akibat *over-tempering*; presipitat `AlN`/`CrN` hasil nitriding stabil secara termal hingga mendekati suhu pembentukannya (`~500 °C`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan *temper* nitriding jauh melampaui batas suhu layanan baja bantalan `52100` (`~150–180 °C`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: pilih nitriding ketika suhu layanan komponen terus-menerus berada di antara `200 °C` dan `480 °C` (misal katup gas buang, *dies hot forging*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada *dies die-casting* aluminium `H13` yang berulang kali tersentuh logam cair `~660 °C` (suhu permukaan die `~350–450 °C`), lapisan nitriding mempertahankan kekerasannya dan mencegah retak panas (*heat checking*). Latihan: Mengapa komponen hasil karburisasi tidak boleh dipakai di suhu kerja `350 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lapisan penghalang termal keramik (TBC) turbin gas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan dominasi aplikasi *dies* panas pada Bab 13. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai komponen bernitriding di lingkungan oksidasi udara bebas `>600 °C` terlalu lama yang merusak lapisan nitrida.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Korosi Atmosfer dan Oksidasi Pasca-Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran lapisan senyawa padat ($\varepsilon$) dan perlakuan pasca-oksidasi (ONC/OX) dalam meningkatkan tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan peningkatan tahan karat baja karbon/paduan bernitrida dari baja tahan karat murni.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan senyawa $\varepsilon$ padat menutup permukaan ferit terbuka; penambahan tahap oksidasi uap air/udara tipis membentuk film oksida hitam $\text{Fe}_3\text{O}_4$ magnetit (`1–3 µm`) yang meningkatkan uji semprot garam (*salt spray*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hati-hati pada baja tahan karat (`316L`/`17-4PH`): nitriding biasa di `>480 °C` memicu presipitasi `CrN` yang menarik keluar kromium matriks sehingga **menurunkan** ketahanan korosi aslinya!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kendali: bila korosi tetap kritis pada baja tahan karat, wajib memakai nitriding suhu rendah (`<430 °C` untuk fasa *S-phase*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Piston *gas strut* otomotif yang dinitriding dengan pasca-oksidasi magnetit mencapai ketahanan uji *salt spray* jauh lebih baik daripada baja Q&T biasa sekaligus tahan gores *seal*. Latihan: Jelaskan mengapa nitriding baja tahan karat `304` pada `520 °C` membuat baja itu justru mudah berkarat di lingkungan laut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelapisan elektroplating seng atau nikel penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan varian proses lanjutan di Bab 10. Sumber: Mittemeijer & Somers (2015); Dossett & Totten (2014), Vol. 4D Ch. 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan bahwa semua baja tahan karat bernitrida otomatis menjadi lebih tahan korosi asam tanpa memeriksa suhu prosesnya.</p>
  </details>
  <details>
  <summary><h3>E. Kelemahan: Efek Kulit Telur (Eggshell Effect) pada Beban Titik Berat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lapisan sangat keras `1100 HV` tetap dapat retak remuk jika ditopang inti yang terlalu lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kecukupan kekerasan inti untuk menopang beban kontak Hertz komponen bernitrida.</p>
  <h4>Poin bahasan</h4>
  <p>Analoginya seperti es tipis di atas lumpur lunak: beban titik/Hertz tinggi mendorong deformasi plastis pada inti sehingga lapisan nitriding tipis ikut retak pecah (*crushing/spalling*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat minimum kekerasan inti tipikal untuk komponen berbeban kontak tinggi: `≥30–34 HRC` (`~300–330 HBW`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: hitung kedalaman tegangan geser maksimum Hertz ($z_0$) lalu pastikan kekerasan inti di bawah zona difusi cukup tinggi untuk menahan luluh plastis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti baja inti `200 HBW` menjadi baja Q&T `320 HBW` pada poros *cam* langsung menghilangkan fenomena retak remuk *eggshell* meski lapisan nitridingnya memiliki ketebalan dan kekerasan yang persis sama. Latihan: Mengapa bantalan bola berbeban kontak Hertz ekstrem umumnya tetap memilih *through-hardening* `52100` (`62 HRC` inti) atau karburisasi dalam alih-alih nitriding tipis?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan distribusi tegangan Hertz penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan desain inti untuk Bab 5 dan Bab 14. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar kekerasan permukaan tertinggi `1200 HV` sambil mengorbankan kekerasan inti hingga terlalu lunak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemilihan Baja untuk Nitriding (Cr–Mo–Al, Cr–Mo, Perkakas, Tahan Karat)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan empat keluarga baja yang paling sering dinitriding di industri beserta respons kekerasan, kekuatan inti, dan persiapan perlakuan panas awal (Q&T) sebelum masuk tungku nitriding.</p>
  <details>
  <summary><h3>A. Baja Nitriding Khusus Cr–Mo–Al (34CrAlMo5-10 / Nitralloy)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas mutu baja standar EN 10085 (`34CrAlMo5-10` / `1.8507`) yang dirancang khusus untuk kekerasan puncak nitriding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi komposisi kunci, sifat mekanis inti `+QT`, dan batas kemampuan las baja `34CrAlMo5-10`.</p>
  <h4>Poin bahasan</h4>
  <p>Komposisi EN 10085:2001 (`Cr 1,0–1,3%`, `Mo 0,15–0,25%`, `Al 0,8–1,2%`); kondisi `+QT`: $R_m = 800\text{–}1000\text{ MPa}$, $R_{p0,2} \ge 600\text{ MPa}$, impak $KV \ge 35\text{ J}$; kekerasan permukaan hasil nitriding `1000–1200 HV`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode Eropa: `34CrAlMo5-10` (`1.8507`); padanan populer AS: keluarga `Nitralloy 135M`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: gunakan bila komponen menuntut ketahanan aus tertinggi dan tahan panas sedang (`≤500 °C`), dengan catatan bahwa pengelasan sangat tidak disarankan karena kadar Al/Cr tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros ekstrusi plastik dan *barrel* silinder hidrolik presisi sering memilih `34CrAlMo5-10` karena mampu mencapai `~1050–1150 HV` di permukaan tanpa distorsi besar. Latihan: Sebutkan batas kemampuan manufaktur utama baja `34CrAlMo5-10` bila seorang teknisi berniat menyambungnya dengan las.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci standar pemasokan batangan tempa penuh EN 10085.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi patokan pembanding kekerasan bagi keluarga baja lain di Bab 5B–5D. Sumber: EN 10085:2001; Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira baja `34CrAlMo5-10` mudah dilas seperti baja karbon struktural biasa.</p>
  </details>
  <details>
  <summary><h3>B. Baja Paduan Rekayasa Cr–Mo (AISI 4140 / 42CrMo4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa baja paduan serbaguna `4140` adalah material nitriding paling ekonomis dan luas pemakaiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kapan `4140` sudah cukup menggantikan `34CrAlMo5-10` yang lebih mahal.</p>
  <h4>Poin bahasan</h4>
  <p>Kekerasan permukaan hasil nitriding `4140` (`~650–800 HV`) lebih rendah daripada baja Al, namun inti jauh lebih mudah dikerjakan di bengkel, harganya ekonomis, dan *case depth* bisa lebih dalam/landai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baja `42CrMo4` (`1.7225`) adalah padanan Eropa paling umum untuk `AISI 4140`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: pilih `4140` Q&T (`280–320 HBW`) untuk poros penggerak, roda gigi ukuran besar, dan komponen otomotif yang lebih mementingkan batas lelah lentur dan ketangguhan daripada kekerasan aus ekstrem `1100 HV`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk poros transmisi industri yang tujuan utama nitriding-nya adalah menaikkan batas lelah *fillet* sebesar `30%`, `AISI 4140` memberi kinerja sangat optimal dengan biaya bahan lebih hemat dibanding `34CrAlMo5-10`. Latihan: Mengapa kekerasan permukaan `4140` hasil nitriding berhenti di sekitar `700 HV` dan tidak bisa menembus `1100 HV`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas seluruh peta paduan AISI 4340 atau baja karburisasi 8620.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan opsi ekonomis terhadap Bab 5A untuk aplikasi Bab 13. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa spesifikasi `1050 HV` pada gambar kerja yang memakai bahan `AISI 4140` tanpa menyadari keterbatasan unsur paduannya.</p>
  </details>
  <details>
  <summary><h3>C. Baja Perkakas Kerja Panas (H13 / 1.2344) dan Kerja Dingin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan respons nitriding tinggi pada baja perkakas kaya Cr–Mo–V yang sudah ditemper tinggi (`550–600 °C`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan suhu nitriding aman agar kekerasan inti baja perkakas tidak turun.</p>
  <h4>Poin bahasan</h4>
  <p>Baja `H13` (~`5% Cr`, `1,3% Mo`, `1,0% V`) mencapai `~950–1100 HV` setelah nitriding; wajib memakai *tempering* awal minimal `550–600 °C` dan suhu nitriding sedikit di bawahnya (`490–520 °C`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan senyawa tipis (`≤5–8 µm`) atau *compound-layer-free* sering diwajibkan pada *dies* agar tidak rontok akibat kejut termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: terapkan pada *die casting* aluminium, *extrusion dies*, dan *forging dies*; hindari menitriding baja perkakas bertemper rendah (`200 °C`) karena akan melunakkan inti total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cetakan ekstrusi profil aluminium `H13` yang ditemper di `580 °C` (inti `46–48 HRC`) lalu di-plasma nitriding di `490 °C` menghasilkan permukaan `~1050 HV` tanpa mengurangi kekerasan inti sedikit pun. Latihan: Mengapa baja perkakas kerja dingin bertemper `200 °C` (seperti `D2` *cold-temper*) tidak cocok langsung dinitriding pada `510 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perlakuan panas penuh baja perkakas (milik buku *Tool Steels*).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar studi kasus *dies* pada Bab 13. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menitriding baja perkakas dengan lapisan putih tebal pada sudut tajam *die*, memicu *spalling* di tembakan aluminium pertama.</p>
  </details>
  <details>
  <summary><h3>D. Baja Tahan Karat (Austenitik, Feritik, Martensitik) dan Tantangan Pasivasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua strategi nitriding baja tahan karat: suhu tinggi (tahan aus) vs suhu rendah (*S-phase*, tahan korosi tetap utuh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan munculnya lapisan pasif $\text{Cr}_2\text{O}_3$ dan pilihan suhu proses untuk baja `304`/`316L`.</p>
  <h4>Poin bahasan</h4>
  <p>Hambatan utama: lapisan pasif tipis $\text{Cr}_2\text{O}_3$ menghalangi masuknya N; solusi *sputtering* di plasma nitriding atau aktivasi kimia di gas; suhu `≤430 °C` membentuk *expanded austenite* (*S-phase*) bebas presipitat `CrN`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*S-phase* (austenit mengembang jenuh N): sangat keras (`~1000–1200 HV`) sekaligus mempertahankan ketahanan korosi baja tahan karat austenitik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) jika korosi kritis (industri pangan/medis/laut), wajib tentukan suhu rendah (`400–430 °C`); (2) jika hanya keausan kering suhu sedang tanpa korosi, suhu `500 °C` boleh dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Katup instrumen baja `316L` untuk lingkungan laut yang di-plasma nitriding suhu rendah (`420 °C`) membentuk lapisan *S-phase* tipis `20–30 µm` ber-kekerasan `~1100 HV` tanpa memicu karat celah. Latihan: Mengapa baja tahan karat `316L` sulit dinitriding dengan gas amonia biasa pada `500 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail baja tahan karat dupleks atau superalloy basis nikel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan catatan korosi dari Bab 4D dan keunggulan plasma di Bab 8. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 30–31; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur baja tahan karat `316L` ke dalam satu muatan tungku gas `520 °C` bersama baja `4140` lalu mengharapkan ketahanan korosinya tetap sama.</p>
  </details>
  <details>
  <summary><h3>E. Baja Karbon Polos dan Besi Cor: Kapan Tidak Ekonomis atau Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas bawah bahan baku yang masih masuk akal untuk nitriding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan perbedaan respons nitriding pada baja karbon rendah polos dibanding besi cor/baja paduan.</p>
  <h4>Poin bahasan</h4>
  <p>Baja karbon polos (`1020/1045`) hanya membentuk lapisan tipis $\varepsilon$/$\gamma'$ dengan zona difusi relatif lunak (`~300–400 HV`) karena tidak adanya Cr/Mo/Al; sering lebih cocok memakai *nitrocarburizing* cepat untuk tahan aus ringan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kekerasan terhadap biaya siklus: menjalankan tungku nitriding `40` jam pada baja karbon polos jarang memberikan nilai ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah saring: periksa sertifikat kimia baja sebelum memuat ke tungku nitriding; bila tidak ada unsur paduan pembentuk nitrida, evaluasi alternatif proses lebih murah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasukkan poros baja ringan `S45C` ke siklus gas nitriding panjang `30` jam hanya akan menghasilkan permukaan `~350–450 HV` di bawah lapisan putih tipis, jauh di bawah ekspektasi `900 HV`. Latihan: Sebutkan dua elemen paduan utama yang wajib ada dalam sertifikat baja agar hasil nitriding melampaui `700 HV`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas proses *ferritic nitrocarburizing* bak garam penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab seleksi baja sebelum masuk proses gas nitriding di Bab 6. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi 'nitriding 1000 HV' pada gambar poros yang materialnya tertulis `AISI 1045`.</p>
  </details>
  <details>
  <summary><h3>F. Urutan Wajib Pra-Perlakuan: Q&T, Pemesinan, dan Stress Relief</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rantai perlakuan panas sebelum komponen masuk ke tungku nitriding agar inti kuat dan dimensi stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun urutan proses manufaktur standar dari bahan baku hingga siap dinitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan baku: (1) pemesinan kasar; (2) *Quench & Temper* (suhu temper `≥50 °C` di atas suhu nitriding); (3) pemesinan semi-akhir; (4) *stress relief* (`~550 °C`); (5) pemesinan akhir & degreasing; (6) nitriding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa minyak pemotongan, karat, atau sidik jari (*grease*) di permukaan dapat memicu bintik lunak tak ternitriding (*soft spots*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek pra-tungku: pastikan suhu *tempering* inti tercatat di sertifikat (`≥550–580 °C`), bebas kerak oksida, dan permukaan dibersihkan tuntas dari oli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen baja `34CrAlMo5-10` yang ditemper pada `580 °C` untuk mencapai `300 HBW`, di-*stress relieve* `550 °C`, lalu dibersihkan ultrasonik sebelum dinitriding `510 °C` akan mempertahankan kekerasan inti stabil dan bebas bercak lunak. Latihan: Mengapa suhu *tempering* awal tidak boleh lebih rendah dari suhu proses nitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas standar kimia cairan *degreasing* pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang masuk langsung ke proses produksi gas nitriding di Bab 6. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7; EN 10085:2001.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim komponen yang masih dilapisi minyak pencegah karat tipis ke dalam tungku nitriding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gas Nitriding: Prinsip, Disosiasi Amonia, dan Proses Dua-Tahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proses gas nitriding konvensional dan modern: peralatan tungku retort, pengendalian disosiasi amonia dan potensi nitriding KN, serta teknik Floe dua-tahap untuk menekan ketebalan lapisan putih.</p>
  <details>
  <summary><h3>A. Komponen Utama Tungku Gas Nitriding dan Aliran Atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan anatomi tungku *pit/retort* gas nitriding untuk menjaga kerapatan, suhu seragam, dan sirkulasi gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi fungsi kipas sirkulasi, retort kedap gas, dan sensor gas buang pada tungku nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Retort baja paduan tahan panas kedap udara; kipas pengaduk untuk keseragaman aliran gas; pemanas multizona (`±5 °C`); *flowmeter* NH$_3$/N$_2$/H$_2$; penganalisis gas buang (*dissociation pipette* / sensor H$_2$ kontinu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan positif ringan di dalam retort mencegah udara luar (oksigen) bocor masuk dan merusak permukaan baja panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasi: (1) uji kebocoran retort sebelum pemanasan; (2) bilas (*purge*) udara memakai gas N$_2$ hingga oksigen aman; (3) naikkan suhu ke titik nitriding sambil mengalirkan gas terkontrol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tungku retort bervolume `1 m³`, kebocoran kecil pada paking tutup yang memasukkan oksigen saat suhu `510 °C` akan membentuk lapisan oksida biru-cokelat pada baja dan menghambat penetrasi nitrogen. Latihan: Apa fungsi utama kipas sirkulasi di dalam retort gas nitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak pipa keselamatan NH$_3$ pabrik penuh atau detektor kebocoran K3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman kendali reaksi Bab 6B–6E. Sumber: Mittemeijer & Somers (2015); Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalirkan amonia ke dalam retort sebelum udara (oksigen) dibilas tuntas dengan gas inert nitrogen.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Disosiasi Amonia dengan Pipet dan Sensor H2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan praktis antara angka persen disosiasi amonia ($\alpha_d$) dan nilai potensi nitriding ($K_N$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengonversi pembacaan pipet disosiasi air menjadi nilai $K_N$ pada tekanan `1 atm`.</p>
  <h4>Poin bahasan</h4>
  <p>Amonia mudah larut dalam air, sedangkan N$_2$ dan H$_2$ tidak larut; jika `30%` gas buang tidak larut air, disosiasi dikatakan `30%`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pengumpanan NH$_3$ murni pada `1 atm`, fraksi sisa $p_{\text{NH}_3} = \frac{1 - \alpha_d}{1 + \alpha_d}$ dan $p_{\text{H}_2} = \frac{1{,}5\,\alpha_d}{1 + \alpha_d}$ (karena 2 mol NH$_3$ pecah menjadi 4 mol gas: 1 mol N$_2$ + 3 mol H$_2$!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) baca fraksi tak larut air $y$ pada pipet (itu adalah $\frac{2\alpha_d}{1+\alpha_d}$!); (2) hitung $p_{\text{NH}_3} = 1 - y$ dan $p_{\text{H}_2} = 0{,}75 y$; (3) hitung $K_N = p_{\text{NH}_3} / p_{\text{H}_2}^{3/2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pembacaan pipet tak larut air adalah `y = 0,40` (`40%`), maka $p_{\text{NH}_3} = 0{,}60\text{ atm}$ dan $p_{\text{H}_2} = 0{,}75 \times 0{,}40 = 0{,}30\text{ atm}$, sehingga $K_N = 0{,}60 / 0{,}30^{3/2} = 3{,}65\text{ atm}^{-1/2}$! Jika disosiasi dinaikkan hingga `y = 0,80` (`80%`), $p_{\text{NH}_3} = 0{,}20$ dan $p_{\text{H}_2} = 0{,}60$, maka $K_N$ turun tajam ke $0{,}20 / 0{,}60^{3/2} = 0{,}43\text{ atm}^{-1/2}$! Latihan: Hitung $K_N$ saat pembacaan pipet menunjukkan `y = 0,60`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci prinsip fisika sensor konduktivitas termal H$_2$ elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung pengukuran lantai kerja dengan diagram Lehrer Bab 2C. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka `40%` pada pipet berarti `40%` amonia terdisosiasi langsung secara sederhana tanpa memperhitungkan ekspansi volume gas `2 mol → 4 mol`.</p>
  </details>
  <details>
  <summary><h3>C. Proses Satu-Tahap vs Dua-Tahap (Floe Process)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nitriding gas tunggal (lapisan putih tebal) terhadap proses Floe dua-tahap (menekan ketebalan lapisan putih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang logika dua tahap suhu dan disosiasi untuk menekan ketebalan *white layer*.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1 (`~500 °C`, $K_N$ tinggi, disosiasi `~15–30%`, waktu singkat): membentuk inti lapisan nitrida cepat; Tahap 2 (`~550–565 °C`, $K_N$ rendah, disosiasi `~80–85%`): menguraikan/menipiskan *white layer* sambil mendorong N masuk lebih dalam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuan Floe process: membatasi ketebalan lapisan senyawa (`≤5–10 µm`) sehingga risiko *spalling* di roda gigi turun drastis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasi: (1) jalankan Tahap 1 selama `5–10` jam; (2) naikkan suhu dan turunkan $K_N$ (alirkan H$_2$ atau kurangi laju NH$_3$) selama sisa siklus `20–40` jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siklus satu-tahap `510 °C / 40 jam` dapat menumbuhkan *white layer* rapuh setebal `20–25 µm`, sedangkan siklus dua-tahap Floe dengan total waktu sama memangkas *white layer* ke bawah `8 µm` tanpa mengorbankan kedalaman *case depth*. Latihan: Apa yang terjadi jika Tahap 2 dijalankan pada nilai $K_N$ yang tetap terlalu tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci paten proses komersial milik vendor tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kendala kerapuhan *white layer* dari Bab 2A–2B. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup aliran gas nitrogen/amonia sepenuhnya saat perpindahan dari Tahap 1 ke Tahap 2.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian Modern Gas Nitriding (Sensor KN Otomatis & ZeroFlow)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan kontrol atmosfer gas nitriding otomatis tertutup yang menghemat konsumsi amonia hingga puluhan persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan keuntungan sistem *closed-loop $K_N$ control* dibanding pengaturan katup manual.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor H$_2$ kontinu + katup solenoid PID mengatur pasokan NH$_3$/N$_2$ secara otomatis mengikuti kurva $K_N$ target sepanjang siklus; konsep *ZeroFlow* meminimalkan gas buang tak terpakai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengulangan hasil (*repeatability*): kontrol $K_N$ otomatis menjaga variasi ketebalan lapisan putih antar-batch dalam rentang beberapa mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah banding: evaluasi stabilitas *case depth* antar-batch bila beralih dari kontrol manual ke PID otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem gas nitriding terkontrol otomatis mampu memproduksi lapisan $\gamma'$ tunggal tipis secara konsisten pada roda gigi transmisi presisi dengan konsumsi gas amonia jauh lebih rendah daripada tungku aliran tetap manual. Latihan: Sebutkan satu alasan mengapa sensor H$_2$ elektronik tetap perlu dikalibrasi ulang secara berkala.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman PLC atau antarmuka perangkat lunak tungku.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perkembangan mutakhir gas nitriding dibanding tungku klasik. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kontroler $K_N$ canggih pada tungku tua yang retort-nya bocor atau kipasnya lemah.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Pasca-Siklus dan Pencegahan Oksidasi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur pendinginan aman agar permukaan bernitrida tidak berubah warna kusam atau melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan titik suhu aman pembukaan pintu tungku retort gas nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Pendinginan lambat terkontrol di bawah aliran gas N$_2$ (atau NH$_3$ rendah di tahap awal) hingga suhu di bawah `~150–200 °C` sebelum komponen bersentuhan dengan udara terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dibuka di atas `300 °C` ke udara bebas, permukaan besi panas langsung teroksidasi dan menimbulkan warna biru–cokelat tak seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tutup: (1) turunkan pemanas tungku sambil menjaga tekanan positif N$_2$; (2) tunggu suhu muatan `<150 °C`; (3) baru angkat tutup dan keluarkan muatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah *batch* poros presisi yang didinginkan dengan aliran N$_2$ hingga `140 °C` keluar dari retort dalam warna abu-abu perak seragam bersih tanpa kerak oksida tambahan. Latihan: Mengapa mendinginkan muatan gas nitriding dengan membuka tutup retort pada `450 °C` dapat menyebabkan sedikit kelengkungan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol penanganan limbah gas buang (*scrubber/flare*) K3 secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus gas nitriding sebelum bahasan masking di Bab 7. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka paksa tutup retort pada suhu `400 °C` untuk mempercepat jadwal produksi *shift* berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gas Nitriding: Masking, Muatan Tungku, dan Cacat Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik perlindungan area yang tidak boleh keras (stop-off/masking), aturan penataan muatan tungku retort agar aliran gas merata, serta diagnosis cepat cacat permukaan khas gas nitriding.</p>
  <details>
  <summary><h3>A. Masking (Stop-Off) pada Gas Nitriding: Pelapisan Tembaga dan Cat Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara melindungi ulir, lubang pin, atau permukaan yang masih harus dibubut setelah proses gas nitriding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih metode *masking* tepat antara *copper plating* dan cat *stop-off* timah/organik.</p>
  <h4>Poin bahasan</h4>
  <p>Pelapisan tembaga elektroplating (`20–40 µm`, bebas pori); cat *stop-off* berbasis timah/pigmen keramik (lebih cepat tapi sensitif goresan dan tepi menetes).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat utama *stop-off*: lapisan harus kedap atom nitrogen molekuler/atomik pada suhu `510 °C` selama puluhan jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) bersihkan permukaan yang akan ditutup; (2) aplikasikan lapisan merata dengan batas tepi tegas; (3) pastikan bebas retak atau gelembung sebelum masuk retort.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poros roda gigi yang bagian ulir ujungnya tidak boleh getas, pelapisan tembaga `30 µm` melindungi ulir tetap lunak (`~300 HV`) sementara roda gigi di sebelahnya mencapai `~950 HV`. Latihan: Mengapa satu goresan jarum pada cat *stop-off* dapat menimbulkan bintik keras lokal yang mematahkan mata bor pasca-nitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik *mechanical masking* vakum milik plasma nitriding (dibahas di Bab 9D).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding penting keunggulan masking mekanis plasma di Bab 9D. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selotip biasa atau cat tembok tahan panas untuk melindungi ulir di dalam tungku gas `510 °C`.</p>
  </details>
  <details>
  <summary><h3>B. Penataan Muatan Tungku (Racking) untuk Aliran Gas Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana jarak antar-benda dan arah semburan kipas menentukan keseragaman *case depth* di seluruh retort.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun aturan jarak aman pemuatan benda kerja di dalam tungku gas nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Hindari titik kontak logam-ke-logam (area tertindih tidak mendapat gas); susun benda berat di bawah dengan rangka pendukung rata; beri ruang aliran gas antar komponen dan hindari kantong gas mati (*dead zones*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lubang buta dalam dan sempit (`L/D > 5`) sulit mendapatkan pertukaran NH$_3$ segar tanpa bantuan pengadukan kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah susun: (1) gantung atau sangga komponen pada titik non-kritis; (2) pisahkan setiap benda minimal `10–20 mm`; (3) letakkan *test coupon* representatif di zona atas, tengah, dan bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dua *die plate* ditumpuk rata satu sama lain di dasar keranjang, bagian tengah yang saling menempel akan memiliki kekerasan hanya `350 HV` (*soft spot*) sedangkan bagian tepi mencapai `1050 HV`. Latihan: Di mana letak terbaik menempatkan *test coupon* untuk memverifikasi keseragaman seluruh muatan retort?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan CFD aliran gas di dalam retort industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan batch gas nitriding akibat salah muat. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk baut atau poros kecil saling tindih dalam satu keranjang rapat lalu berharap seluruh permukaannya mengeras seragam.</p>
  </details>
  <details>
  <summary><h3>C. Cacat Bercak Lunak (Soft Spots) dan Permukaan Berwarna Kusam</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab munculnya area tidak mengeras atau noda oksidasi gelap pada komponen pasca-nitriding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menelusuri apakah *soft spots* berasal dari sisa oli, kerak oksida, atau kebocoran retort.</p>
  <h4>Poin bahasan</h4>
  <p>Residu minyak/gemuk sidik jari; kerak pabrik (*mill scale*) yang belum digerinda; tetesan uap air atau kebocoran udara ke retort; pasivasi baja tahan karat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan bersih: permukaan baja yang hendak dinitriding harus menampilkan logam aktif bersih bebas oksida tebal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) periksa pola bercak (bentuk sidik jari = kontaminasi tangan; merata seluruh benda = kebocoran oksigen retort); (2) uji kekerasan mikro melintasi batas bercak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis lunak berbentuk bekas ikatan kawat atau tumpahan oli pemotong pada permukaan *shaft* langsung menunjuk ke kegagalan tahap *degreasing* sebelum muat tungku. Latihan: Apa perbedaan penyebab antara satu bintik lunak lokal terhadap seluruh *batch* yang berwarna cokelat gelap dan kurang keras?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode *etching* perbaikan kimia asam kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar cek pra-tungku dari Bab 5F. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan mutu baja pemasok setiap kali ditemukan bercak lunak lokal akibat residu oli.</p>
  </details>
  <details>
  <summary><h3>D. Cacat Over-Nitriding, Porositas Berlebih, dan Kulit Terkelupas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak buruk potensi $K_N$ terlalu tinggi atau waktu terlalu lama terhadap kerapuhan lapisan paling luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali tanda *spalling* tepi akibat lapisan putih berpori atau jaringan batas butir berlebih.</p>
  <h4>Poin bahasan</h4>
  <p>Porositas gas N$_2$ di tepi luar *compound layer* (terjadi akibat rekombinasi atom N menjadi molekul N$_2$ bertekanan di cacat mikro); jaringan nitrida putih tebal pada sudut tajam `90°`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan zona berpori tipis di paling luar sebaiknya dibatasi `<20–30%` dari total tebal *compound layer* untuk aplikasi kontak presisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kendali: (1) turunkan $K_N$ pada tahap difusi (Floe process); (2) tambahkan *chamfer* kecil pada sudut tajam benda; (3) periksa persentase porositas di mikroskop optik `500×`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Roda gigi yang memiliki ketebalan lapisan putih `28 µm` dengan `10 µm` pori terluar langsung melepaskan serbuk keras pada jam-jam pertama beroperasi, mempercepat keausan abrasif oli. Latihan: Mengapa gas nitrogen bertekanan dapat menumpuk menjadi gelembung pori di dalam lapisan senyawa $\varepsilon$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik *shot blasting* untuk memperbaiki porositas ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Lehrer Bab 2C dengan pemeriksaan metalografi Bab 11. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan aliran amonia ke batas maksimum dengan keyakinan bahwa lebih banyak gas pasti menghasilkan lapisan yang lebih kuat.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Pelunakan Inti dan Deformasi Pada Benda Ramping</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dua kegagalan dimensi akibat suhu *tempering* inti terlalu rendah atau penyangga tungku tidak rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi apakah komponen ramping aman dipasang vertikal (gantung) atau horizontal di dalam retort.</p>
  <h4>Poin bahasan</h4>
  <p>Creep lambat pada `510 °C` selama `40` jam dapat melengkungkan poros panjang yang hanya disangga di kedua ujungnya; suhu nitriding melampaui suhu temper menurunkan kekerasan inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah penyanggaan: poros ramping (`L/D > 8`) sebaiknya **digantung vertikal** dari ujungnya menggunakan kait tahan panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cegah: (1) verifikasi suhu temper inti di sertifikat baja (`≥550–580 °C`); (2) gantung poros panjang atau beri penyangga merata di beberapa titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros ekstrusi sepanjang `1200 mm` diameter `45 mm` (`L/D = 26,7`) yang dibaringkan horizontal hanya pada dua balok penopang melengkung `0,4 mm` setelah `36` jam pada `510 °C`, tetapi saat digantung vertikal kelengkungannya turun di bawah `0,03 mm`. Latihan: Mengapa kelengkungan poros akibat salah sangga sulit diperbaiki dengan *straightening* dingin setelah lapisan nitriding keras terbentuk?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan rak baja tahan panas (*alloy fixture*) detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup proses gas nitriding sebelum beralih ke plasma nitriding di Bab 8. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaringkan poros panjang presisi di atas balok kayu/baja tidak rata selama puluhan jam di suhu `510 °C`.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Plasma (Ion) Nitriding: Fisika Glow Discharge dan Standar AMS 2759/8A</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip kerja plasma (ion) nitriding bertekanan rendah di mana medan listrik mengionisasi campuran N2–H2 menjadi glow discharge yang membersihkan oksida sekaligus memasok nitrogen secara presisi.</p>
  <details>
  <summary><h3>A. Prinsip Glow Discharge dan Reaksi Permukaan Katoda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana komponen baja yang dijadikan katoda negatif (`-`) dikelilingi cahaya plasma ungu (*glow*) yang menyeragamkan panas dan nitrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menguraikan peran tegangan DC pulsa, tekanan vakum rendah, dan penembakan ion N$_2^+$/H$_2^+$.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang vakum (`0,5–10 mbar` / `50–1000 Pa`); komponen = katoda (`-`), dinding ruang = anoda (`+`); tegangan `~300–800 V` DC pulsa; dua fungsi ion: *sputter cleaning* dan pemasokan atom N aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode *anomalous glow discharge*: cahaya plasma membungkus rapat seluruh permukaan konduktif komponen secara seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasi: (1) vakumkan ruang hingga tekanan dasar; (2) jalankan *sputter cleaning* (H$_2$/Ar) sambil memanaskan komponen; (3) masukkan campuran N$_2$/H$_2$ untuk memulai difusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tekanan `2 mbar` dan tegangan DC pulsa `500 V`, ion nitrogen dan hidrogen yang dipercepat menumbuk permukaan baja untuk memecah oksida tipis dan menghasilkan panas sekaligus menjaga suhu komponen stabil di `510 °C` tanpa elemen pemanas eksternal besar. Latihan: Mengapa komponen harus diberi tegangan negatif (katoda) dan bukan positif (anoda)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan fisika plasma Townsend atau kurva Paschen secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kendali proses plasma di Bab 9. Sumber: Mittemeijer & Somers (2015); AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira plasma nitriding memanaskan komponen dengan api semburan seperti *flame hardening* di Buku 66.</p>
  </details>
  <details>
  <summary><h3>B. Peran DC Pulsa (Pulsed Plasma) vs DC Konvensional</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa teknologi plasma modern hampir seluruhnya menggunakan catu daya DC berpulsa untuk mencegah busur api (*arcing*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyebutkan tiga keunggulan praktis *pulsed DC plasma* untuk geometri komponen rumit.</p>
  <h4>Poin bahasan</h4>
  <p>Penekanan *arcing* (mencegah bekas gosong pada sudut tajam); pengurangan *hollow cathode effect* di dalam lubang sempit; kontrol rasio *duty cycle* (`t_on / (t_on + t_off)`) untuk mengatur panas terpisah dari aliran gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Hollow cathode effect*: pemanasan berlebih lokal di dalam lubang kecil saat plasma dari dua dinding bertabrakan dan saling memperkuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: sesuaikan frekuensi dan *duty cycle* pulsa sesuai geometri lubang dan jarak antar komponen di dalam ruang vakum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan pulsa *off-time* yang cukup (`t_on = 100 µs`, `t_off = 300 µs`, *duty cycle* `25%`), lubang kecil `Ø6 mm` pada *die* dapat terlapisi rata tanpa melelehkan tepinya akibat *arcing*. Latihan: Hitung *duty cycle* (dalam %) jika `t_on = 150 µs` dan `t_off = 350 µs`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sirkuit elektronika daya IGBT pada generator plasma.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas lapisan presisi pada komponen rumit di Bab 9. Sumber: Mittemeijer & Somers (2015); AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tegangan DC murni tak berpulsa pada cetakan presisi yang penuh alur sempit dan lubang buta.</p>
  </details>
  <details>
  <summary><h3>C. Sputter Cleaning untuk Baja Tahan Karat dan Baja Paduan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan mutlak *plasma sputtering* dalam memecah lapisan pasif $\text{Cr}_2\text{O}_3$ tanpa bahan kimia berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa baja `316L`, `17-4PH`, dan `H13` sangat cocok memakai plasma nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Bombardemen ion hidrogen/argon membersihkan permukaan dari sisa film oksida dan karbon mikro; memungkinkan nitriding suhu rendah (`400–430 °C`) pada baja tahan karat austenitik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan lingkungan: plasma nitriding tidak memakai gas amonia beracun dalam jumlah besar (hanya N$_2$, H$_2$, dan sedikit CH$_4$/Ar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah urutan: jalankan *sputter cleaning* pada tahap pemanasan awal hingga `~400 °C`, lalu alirkan N$_2$ pada suhu target tanpa pernah membuka ruang vakum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada *nozzle* instrumen baja tahan karat `316L`, *sputter cleaning* H$_2$/Ar menghapus film pasif secara merata sehingga tahap plasma `420 °C` membentuk *S-phase* seragam `25 µm` tanpa memerlukan pengasaman kimia pra-proses. Latihan: Mengapa ruang vakum tidak boleh dibuka ke udara antara tahap *sputter cleaning* dan tahap nitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembersihan plasma tekanan atmosfer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan solusi tantangan pasivasi yang diperkenalkan di Bab 5D. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 30; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen yang tertutup karat tebal atau minyak pelumas bisa dibersihkan seluruhnya hanya dengan *sputter cleaning*.</p>
  </details>
  <details>
  <summary><h3>D. Standar Industri AMS 2759/8A untuk Plasma/Ion Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan struktur persyaratan teknis standar *aerospace/presisi* AMS 2759/8A untuk kendali mutu proses plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyebutkan tiga aspek kendali mutu wajib di dalam spesifikasi AMS 2759/8A.</p>
  <h4>Poin bahasan</h4>
  <p>Manajemen suhu dan kalibrasi *thermocouple* (`pyrometry`); pengujian kekerasan permukaan & mikro-kekerasan profil (ASTM E384); evaluasi mikrostruktur lapisan senyawa dan batas ketebalan (ARP1820).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>AMS 2759/8A mencakup baja paduan, baja perkakas, baja nitriding, baja tahan karat (CRES), dan produk metalurgi serbuk besi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rujukan: cantumkan nomor spesifikasi `AMS 2759/8A` beserta target *case depth*, batas *white layer*, dan kekerasan minimum pada *purchase order* komponen presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pesanan poros aktuator dirgantara mencantumkan `Ion nitride per AMS 2759/8A, NHD 0,25–0,40 mm, white layer ≤ 5 µm, surface hardness ≥ 950 HV0.5, no arcs/burns`. Latihan: Sebutkan dua metode uji kekerasan ASTM yang dirujuk dalam standar AMS 2759/8A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mereproduksi isi lengkap berhak cipta SAE AMS 2759/8A.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan inspeksi resmi Bab 11 dan penulisan spesifikasi Bab 14. Sumber: SAE AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan pekerjaan plasma nitriding hanya dengan instruksi lisan 'nitriding keras standar' tanpa menyebut target *white layer* maupun NHD.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Energi, Keselamatan Gas, dan Keterbatasan Plasma</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara objektif keunggulan lingkungan sekaligus keterbatasan praktis tungku plasma (ukuran ruang, biaya investasi, efek bayangan sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan dua keterbatasan fisik plasma nitriding dibanding gas nitriding retort besar.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan: nol emisi NH$_3$ beracun, hemat gas/energi, *masking* mekanis mudah, kontrol *white layer* sangat presisi; Keterbatasan: biaya modal awal tinggi, lubang sangat sempit/dalam rawan tidak rata, *batch* komponen kecil massal kurang praktis dibanding gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip seimbang: plasma nitriding unggul pada **kualitas pola, baja tahan karat, dan masking**; gas nitriding sering unggul pada **volume massal murah dan lubang mikro dalam**.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: gunakan tabel keputusan Bab 10A untuk memilih antara plasma dan gas sesuai bentuk komponen dan jumlah produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik yang menitriding ribuan baut kecil saling rapat lebih efisien memakai gas retort besar (atau *nitrocarburizing*), sedangkan pabrik *dies* presisi `H13` berpola kompleks jauh lebih diuntungkan oleh plasma nitriding. Latihan: Mengapa lubang berdiameter `2 mm` sedalam `50 mm` (`L/D = 25`) sulit mendapat lapisan merata di proses plasma?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perbandingan analisis keuangan ROI pabrik tungku penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke teknik kontrol pola dan masking plasma di Bab 9. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim plasma nitriding selalu lebih unggul dari gas nitriding untuk semua bentuk komponen tanpa kecuali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Plasma Nitriding: Kontrol Pola, Kedalaman, dan Masking Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mengendalikan komposisi gas N2–H2–CH4, memantau suhu benda kerja di ruang vakum, mengatur jarak antar komponen, dan memanfaatkan masking mekanis sederhana khas plasma.</p>
  <details>
  <summary><h3>A. Mengatur Komposisi Gas N2 : H2 : CH4 untuk Pola Lapisan Target</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rasio nitrogen terhadap hidrogen mengatur terbentuknya zona difusi murni, lapisan $\gamma'$, atau lapisan $\varepsilon$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih rasio campuran gas dasar untuk menghasilkan target *white layer* tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio N$_2$ rendah (`5–15%`, sisa H$_2$): zona difusi murni tanpa lapisan putih (paling tangguh untuk *dies* dan roda gigi); rasio menengah (`20–30%` N$_2$): lapisan $\gamma'$ tunggal tipis; rasio tinggi (`>50%` N$_2$ + sedikit CH$_4$ `1–3%`): lapisan $\varepsilon$ keras tahan aus/korosi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sedikit metana (CH$_4$) membantu memicu pembentukan fasa karbonitrida $\varepsilon$ pada *plasma nitrocarburizing*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: atur *mass flow controller* (MFC) untuk N$_2$/H$_2$ secara independen tanpa perlu menebak disosiasi amonia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cetakan *forging* `H13` yang rawan retak akibat kejut termal, operator memilih rasio `10% N2 + 90% H2` pada `490 °C` agar mendapatkan zona difusi keras tanpa lapisan putih rapuh (*compound-layer-free*). Latihan: Mengapa menaikkan persen N$_2$ ke `80%` tidak cocok dipakai pada *die* yang sering menerima benturan palu tempa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram kesetimbangan plasma non-termal penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan praktis dari kontrol $K_N$ gas nitriding di Bab 6B. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio gas `100% N2` murni akan menghasilkan nitriding tercepat, padahal hidrogen wajib hadir untuk membersihkan oksida dan mengaktifkan permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Suhu di Ruang Plasma: Thermocouple Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tantangan unik mengukur suhu benda kerja bertegangan tinggi di dalam ruang vakum plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan *thermocouple* harus ditempel langsung pada benda contoh (*dummy/part*) dan dilindungi dari *arcing*.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan suhu permukaan vs inti; penggunaan *isolated sheath thermocouple* atau pirometer optik terkoreksi emisivitas; penempatan *thermocouple* ganda di beban atas dan bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan massa: komponen kecil ber-rasio luas/volume tinggi cepat memanas oleh plasma dibandingkan blok *die* masif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ukur: (1) pastikan tidak mencampur benda sangat tipis dan sangat tebal dalam satu *batch* tanpa kontrol pemanas bantu (*auxiliary heater*); (2) catat pembacaan seluruh *thermocouple* tiap siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah baut kecil `M10` dimuat bersama blok cetakan `200 kg` di ruang plasma tanpa *heater* tambahan, baut kecil akan cepat *overheat* ke `600 °C` sebelum blok cetakan mencapai `480 °C`. Latihan: Apa solusi teknis agar muatan dengan ukuran berbeda tetap mencapai suhu seragam di dalam tungku plasma modern?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur kalibrasi pyrometry AMS 2750 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kepatuhan AMS 2759/8A (Bab 8D) dengan pengoperasian harian. Sumber: AMS 2759/8A; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur suhu dinding luar tungku vakum untuk mewakili suhu sebenarnya dari *die* baja di tengah ruang.</p>
  </details>
  <details>
  <summary><h3>C. Active Screen Plasma Nitriding (ASPN) untuk Komponen Rumit</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan inovasi *active screen* yang memindahkan *glow discharge* dari benda kerja ke jaring logam (*screen*) di sekelilingnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa ASPN menghilangkan cacat *edge effect*, *arcing*, dan *hollow cathode* pada benda bermata tajam.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ASPN, tegangan tinggi diterapkan ke jaring baja (*active screen*), sementara komponen baja diletakkan di tengah pada potensial mengambang (*floating*) atau *bias* sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan utama: bahkan benda non-konduktif atau geometris super tajam (mata bor, roda gigi mikro, tumpukan padat) dapat dinitriding seragam tanpa bekas gosong plasma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: pertimbangkan ASPN bila perusahaan sering menitriding *batch* campuran ukuran berbeda atau komponen dengan sudut sangat tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada *batch* ribuan *gear* kecil berdampingan di tungku ASPN, panas dan spesies nitrogen aktif disebarkan merata secara konveksi/radiasi dari jaring sehingga variasi *case depth* antar-gigi jauh lebih sempit dibanding plasma DC langsung. Latihan: Sebutkan satu perbedaan utama posisi katoda tegangan tinggi antara plasma DC konvensional dan ASPN.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kelistrikan jaring ASPN secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan solusi mutakhir atas keterbatasan plasma DC di Bab 8E. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ASPN dengan pemanasan gas konvensional tanpa memahami peran spesies plasma aktif dari jaring.</p>
  </details>
  <details>
  <summary><h3>D. Masking Mekanis Sederhana pada Plasma Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan besar plasma nitriding: area yang tidak ingin dikeraskan cukup ditutup dengan selongsong baja, baut, atau *foil* tipis!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang metode penutupan mekanis sederhana untuk melindungi lubang atau ulir di proses plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip celah sempit: bila jarak tutup mekanis ke permukaan `<0,2–0,3 mm` (celah gelap/*dark space*), plasma tidak dapat masuk ke celah tersebut sehingga permukaan tetap lunak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan biaya: *masking* mekanis (tutup baja pakai ulang) jauh lebih cepat, murah, dan ramah lingkungan dibanding *copper plating* atau cat *stop-off*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain tutup: (1) buat tutup/cincin baja sederhana yang menempel rapat di zona terlindungi; (2) periksa kembali setelah siklus apakah ada sedikit *plasma creep* di tepi; (3) gunakan ulang untuk *batch* berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melindungi ulir dalam `M16` pada poros pompa, teknisi cukup memasang baut baja bekas ukuran `M16` masuk pas ke lubang tersebut selama proses plasma `510 °C`; ulir dalam tetap lunak 100% tanpa perlu cat atau *plating*! Latihan: Mengapa baut penutup mekanis tidak boleh dibiarkan longgar meninggalkan celah `2 mm` di area ulir?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain jig vakum kompleks multi-komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkontraskan langsung kemudahan plasma terhadap *masking* gas di Bab 7A. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pelapis *stop-off* cat berbahan organik berbau ke dalam ruang vakum plasma sehingga mencemari pompa vakum dan kestabilan *glow*.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Edge Effect dan Hollow Cathode pada Lubang</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan praktis mengontrol tekanan gas dan geometri celah agar tepi benda tidak *overheat*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan batas jarak aman antar dua permukaan komponen di dalam ruang plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Semakin tinggi tekanan kerja (`3–5 mbar`), semakin tipis selubung plasma (*sheath*), sehingga risiko *hollow cathode* pada lubang lebih kecil turun; komponen harus dipasang berjarak agar plasma tidak saling bertumpuk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan kualitatif: tekanan ruang rendah (`<1 mbar`) mempertebal selubung plasma (rawan *hollow cathode* di lubang `5–10 mm`); tekanan lebih tinggi memperkecil selubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah atur: (1) beri *plug* penutup bila ada lubang sempit yang tidak perlu keras; (2) naikkan tekanan sedikit bila mulai terlihat cahaya putih terlalu terang (*overheating*) di dalam celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada alur pasak (*keyway*) lebar `6 mm` di poros, menaikkan tekanan dari `1,0 mbar` ke `3,5 mbar` menyusutkan selubung plasma agar masuk rata ke dasar alur tanpa membakar kedua dinding atasnya. Latihan: Apa tanda visual langsung di jendela intip tungku plasma ketika terjadi *hollow cathode effect* di sebuah lubang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung persamaan tebal *sheath* Debye secara kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kontrol mutu operasional plasma sebelum perbandingan akhir di Bab 10. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan tekanan vakum serendah mungkin saat menitriding lubang-lubang kecil tanpa memperhatikan munculnya panas berlebih lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Memilih Gas vs Plasma Nitriding dan Varian Pasca-Oksidasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan kriteria teknis, bentuk benda, volume produksi, dan varian pasca-oksidasi (ONC) agar insinyur dapat memutuskan teknologi nitriding paling tepat guna tanpa bias pemasok.</p>
  <details>
  <summary><h3>A. Matriks Keputusan Pemilihan: Gas Nitriding vs Plasma Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Menjajarkan kedua proses lintas 7 parameter penting industri: kekerasan, kontrol *white layer*, geometri lubang, baja tahan karat, masking, volume *batch*, dan aspek lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih teknologi nitriding optimal untuk tiga skenario komponen nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Gas unggul: lubang dalam/sempit (`L/D > 10`), muatan padat komponen kecil murah, kedalaman *case* sangat dalam (`>0,6 mm`); Plasma unggul: kontrol *white layer* tipis/nol, *masking* mekanis, baja tahan karat suhu rendah, emisi bersih tanpa NH$_3$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan hasil inti: pada baja `34CrAlMo5-10` dengan NHD `0,35 mm` yang terkontrol baik, kekerasan puncak keduanya sama-sama bisa mencapai `~1050–1150 HV`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) periksa apakah materialnya baja tahan karat atau butuh *zero white layer* → pilih plasma; (2) jika lubang mikro sangat dalam `L/D > 15` → pertimbangkan gas; (3) bandingkan biaya per buah dan kemudahan *masking*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: *Die* injeksi aluminium `H13` berprofil rapi → plasma nitriding (bebas *white layer*, *masking* mudah); silinder hidrolik berlubang sangat panjang `L/D=20` → gas nitriding (difusi merata di dinding dalam). Latihan: Tentukan pilihan terbaik untuk poros baja `316L` katup makanan yang wajib tetap tahan karat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan *salt bath nitrocarburizing* (QPQ) sebagai fokus utama buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 6–9 menjadi alat bantu keputusan cepat. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih plasma hanya karena terdengar 'lebih modern' untuk pipa panjang sempit berlubang dalam `L/D = 30`.</p>
  </details>
  <details>
  <summary><h3>B. Nitriding + Pasca-Oksidasi (ONC / OX) untuk Tahan Korosi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penambahan tahap oksidasi tipis (`1–3 µm` magnetit $\text{Fe}_3\text{O}_4$) segera setelah nitriding selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan bagaimana film magnetit hitam menaikkan ketahanan korosi dan estetika komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan lapisan oksida magnetit padat $\text{Fe}_3\text{O}_4$ pada suhu `400–500 °C` memakai uap air atau campuran gas oksidasi terkontrol; mengisi pori mikro terluar lapisan senyawa $\varepsilon$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Warna khas: permukaan abu-abu perak berubah menjadi hitam kebiruan/hitam doff seragam (*black finish*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi: cocok untuk batang piston hidrolik luar ruang, komponen suspensi, dan poros pompa air tawar; pastikan pasca-oksidasi dilakukan tanpa merusak ketebalan lapisan senyawa di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan pasca-oksidasi pada batang *gas spring* meningkatkan ketahanan uji semprot garam (*salt spray* ISO 9227) jauh di atas permukaan bernitrida polos tanpa mengorbankan kekerasan aus `>800 HV`. Latihan: Mengapa pasca-oksidasi $\text{Fe}_3\text{O}_4$ harus membentuk oksida magnetit hitam dan bukan oksida merah karat ($\text{Fe}_2\text{O}_3$)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelapisan QPQ berbasis bak garam sianida/sianat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi varian ketahanan korosi yang disinggung di Bab 4D. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap warna hitam pasca-oksidasi sama dengan cat semprot tipis yang mudah terkelupas saat digosok.</p>
  </details>
  <details>
  <summary><h3>C. Nitriding Suhu Rendah (S-Phase) untuk Baja Tahan Karat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jendela proses khusus `380–430 °C` untuk mengeraskan baja tahan karat austenitik tanpa memicu karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan batas suhu nitriding baja tahan karat austenitik (`304`/`316L`) terhadap baja paduan biasa (`4140`).</p>
  <h4>Poin bahasan</h4>
  <p>Pada suhu `≤430 °C`, mobilitas atom Cr sangat lambat sementara atom N kecil masih mampu berdifusi masuk, membentuk larutan padat jenuh *expanded austenite* (*S-phase*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal lapisan *S-phase* khas: `15–40 µm` (jauh lebih tipis daripada `0,4 mm` pada `4140`), namun kekerasannya menembus `~1000–1200 HV`!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: uji etsa korosi/semprot garam atau uji *copper sulfate* untuk memastikan tidak terjadi presipitasi `CrN` (*sensitization*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sekrup pompa industri farmasi baja `316L` yang di-plasma nitriding di `410 °C` mencapai kekerasan permukaan `~1100 HV` tanpa kehilangan ketahanan korosi asam ringan. Latihan: Apa yang terjadi jika suhu proses *S-phase* tidak sengaja naik ke `490 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *low-temperature carburizing* (Kolsterising) milik ranah khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pengenalan baja tahan karat dari Bab 5D. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 30–31.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan kedalaman *case depth* `0,40 mm` pada baja `316L` dengan syarat 'tetap tahan korosi laut penuh'.</p>
  </details>
  <details>
  <summary><h3>D. Nitriding Sebagai Pre-Treatment Sebelum Pelapisan PVD (Duplex)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan konsep *duplex treatment* (plasma nitriding diikuti pelapisan keras PVD seperti TiN/CrN) untuk menopang beban *dies* ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisik mengapa *duplex treatment* mencegah fenomena *eggshell* pada pelapisan PVD tipis.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan PVD (`2–4 µm`, `~2000–3000 HV`) sangat tipis dan mudah pecah bila langsung menumpang pada baja lunak; zona difusi nitriding di bawahnya menjadi penyangga gradien kekerasan bertingkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak sebelum PVD: permukaan hasil plasma nitriding harus **bebas *white layer*** (*compound-layer-free*) agar daya lekat (adhesi) lapisan PVD tidak terkelupas!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah urut: (1) plasma nitriding `N2` rendah (`compound-layer-free`); (2) pemolesan ringan; (3) deposisi PVD pada suhu `≤450 °C`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: *Die* cetak panas aluminium `H13` ber-sistem *duplex* (`plasma nitriding + PVD CrN`) mencapai umur pakai berlipat ganda karena lapisan nitriding mencegah penyok plastis di bawah film keramik CrN. Latihan: Mengapa keberadaan *white layer* tebal justru merusak daya rekat pelapis PVD?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas fisika vakum deposisi busur katodik PVD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas *eggshell effect* Bab 4E dengan teknologi perkakas mutakhir. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melapiskan PVD keras di atas hasil gas nitriding satu-tahap yang penuh lapisan putih berpori.</p>
  </details>
  <details>
  <summary><h3>E. Aspek Energi, Limbah, dan Poin Keselamatan Inti (Batas Cakupan K3)</h3></summary>
  <p><strong>Catatan:</strong> Meringkas perbedaan jejak lingkungan gas vs plasma serta menegaskan batas cakupan terhadap ilmu K3 penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi satu risiko keselamatan proses utama dari gas nitriding dan plasma nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Gas nitriding: penyimpanan dan risiko kebocoran gas amonia (NH$_3$) beracun serta hidrogen mudah terbakar (butuh *scrubber/burn-off stack*); Plasma nitriding: tegangan listrik tinggi DC pulsa dan bahaya sesak napas gas N$_2$ di ruang tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengingat cakupan: keselamatan instalasi gas proses, izin kerja, ventilasi detektor gas, dan APD penuh diatur dalam rumpun **K3 dan Ergonomi Industri**.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi ringan: selalu pastikan sistem pembuangan (*exhaust/flare*) atau *interlock* pintu tegangan tinggi teruji sebelum memulai siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasangan *interlock* otomatis pada pintu ruang plasma langsung memutus catu daya tegangan tinggi apabila pintu dibuka, sementara pada gas nitriding detektor NH$_3$ dan N$_2$ menjaga ruang operator. Latihan: Sebutkan satu keunggulan lingkungan utama plasma nitriding dibandingkan gas nitriding konvensional.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual K3 penyimpanan bahan kimia beracun atau standar proteksi listrik pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan tertulis di awal berkas Buku 65. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gas N$_2$ murni sepenuhnya aman di ruang tertutup tanpa ventilasi padahal N$_2$ dapat mengusir oksigen (*asphyxiation hazard*).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Inspeksi Lapisan, Pengukuran Kekerasan, dan Uji Mutu Nitriding</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pemeriksaan wajib pasca-nitriding: mulai dari inspeksi visual warna, profil kekerasan mikro Vickers (NHD), pengukuran ketebalan white layer di mikroskop, hingga uji non-destruktif dan penerimaan kupon uji.</p>
  <details>
  <summary><h3>A. Inspeksi Visual dan Pengukuran Kekerasan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kenapa uji Rockwell C standar (`HRC`, beban `150 kgf`) **tidak boleh** dipakai langsung untuk mengukur lapisan nitriding tipis!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih skala dan beban uji kekerasan permukaan yang benar agar indentor tidak menembus *case*.</p>
  <h4>Poin bahasan</h4>
  <p>Beban besar `150 kgf` (HRC) menembus terlalu dalam hingga ke inti lunak sehingga angka yang terbaca salah/terlalu rendah; gunakan Vickers mikro/rendah (`HV0.5`, `HV1`, `HV5`) atau *Superficial Rockwell* (`HR15N` / `HR30N`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah praktis kedalaman indentor: tebal lapisan keras efektif idealnya `≥ 10×` kedalaman jejak indentasi (untuk Vickers `d_diag / 7`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) pastikan permukaan uji rata dan bersih; (2) pilih beban `HV0.5` atau `HV1` (atau `HR15N` di lapangan); (3) laporkan nilai beserta beban ujinya (misal `1020 HV0.5`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lapisan `34CrAlMo5-10` sedalam `0,35 mm` ber-kekerasan permukaan `1050 HV` (~`70 HRC` teoretis), uji `HRC` (`150 kgf`) dapat menembus terlalu dalam sehingga hanya membaca `56 HRC` semu, sedangkan uji `HV0.5` (`0,5 kgf`) membaca jujur `1045 HV`. Latihan: Hitung kedalaman jejak indentor Vickers jika panjang diagonal $d = 30\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang standar prosedur kalibrasi mesin uji kekerasan ASTM E18/E384.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan angka penerimaan kualitas di Bab 11B–11E. Sumber: AMS 2759/8A; Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak *batch* nitriding bagus hanya karena petugas QC mengukurnya dengan alat *Rockwell C* biasa dan mendapat angka `55 HRC`.</p>
  </details>
  <details>
  <summary><h3>B. Membuat Profil Kekerasan Mikro Melintang untuk Menentukan NHD</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah standar memotong *test coupon*, memasang (*mounting*), dan melakukan serangkaian indentasi dari tepi ke inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca kurva profil kekerasan mikro dan menghitung nilai NHD (`HV_core + 50 HV`) dengan benar.</p>
  <h4>Poin bahasan</h4>
  <p>Persiapan potongan tegak lurus permukaan dengan perlindungan tepi (*edge retention mounting*); jarak indentasi aman (`≥2,5–3×` panjang diagonal); pencatatan nilai tiap `0,05 mm` atau `0,10 mm`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus NHD standar: interpolasi linear tepat pada batas $HV_{\text{batas}} = HV_{\text{inti}} + 50\text{ HV}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) potong kupon uji yang ikut dinitriding bersama muatan; (2) ukur kekerasan inti (`HV_core`); (3) ukur titik bertingkat mulai `0,05 mm` dari tepi; (4) interpolasi titik potong NHD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $HV_{\text{core}} = 310\text{ HV}$ (batas NHD = `360 HV`), dan titik `0,35 mm = 395 HV`, `0,45 mm = 345 HV`, maka $\text{NHD} = 0{,}35 + \frac{395-360}{395-345}\times 0{,}10 = 0{,}42\text{ mm}$. Latihan: Tentukan NHD bila $HV_{\text{core}} = 320\text{ HV}$, titik `0,25 mm = 400 HV`, dan `0,35 mm = 340 HV`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci metode pemotongan metalografi bebas panas secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi teoritis Bab 3D langsung ke prosedur lab QC. Sumber: AMS 2759/8A; Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur titik indentasi terlalu rapat satu sama lain (`<2×` diagonal) sehingga efek pengerasan regangan jejak sebelumnya menggelembungkan pembacaan.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Ketebalan Compound Layer dan Uji Porositas</h3></summary>
  <p><strong>Catatan:</strong> Memandu pengamatan metalografi pada perbesaran `200–500×` setelah etsa Nital `2–4%` untuk mengukur pita putih terluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai apakah tebal *white layer* dan tingkat porositas memenuhi spesifikasi gambar kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Pita putih *compound layer* diukur tegak lurus dari tepi luar hingga batas zona difusi gelap di minimal `5` lokasi berbeda; evaluasi ketebalan pori terluar dan ada tidaknya jaringan nitrida batas butir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringatan persiapan sampel: jika tepi *mounting* membulat (*edge rounding*), ketebalan *white layer* akan tampak kabur atau lebih tebal dari aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ukur: (1) gunakan *mounting* resin keras berpengisi kaca/mineral; (2) etsa ringan Nital `2%` (atau *Murakami* untuk membedakan detail fasa); (3) foto `500×` berskala `µm` dan hitung rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foto mikroskop `500×` pada roda gigi hasil proses Floe menunjukkan *white layer* padat setebal `6,2 µm` (batas maks `8 µm`), zona pori `<1 µm`, dan bebas jaringan batas butir getas: dinyatakan **LULUS**. Latihan: Mengapa pemeriksaan mikroskop untuk *white layer* wajib menggunakan perbesaran minimal `400–500×`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode difraksi sinar-X (XRD) penentuan rasio $\varepsilon$/$\gamma'$ penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti utama untuk menerima atau menolak hasil Bab 6C dan Bab 9A. Sumber: Mittemeijer & Somers (2015); AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pengukuran ketebalan lapisan putih `8 µm` menggunakan perbesaran rendah `50×` sehingga ketidakpastian ukurnya sangat besar.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Kupon Uji (Test Coupon) yang Representatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat pemilihan ukuran dan mutu baja kupon uji agar benar-benar mencerminkan kondisi komponen utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memastikan bahwa hasil uji kupon sah mewakili komponen produksi yang tidak boleh dipotong.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kupon: (1) berasal dari mutu baja dan *heat lot*/kondisi Q&T yang **sama** dengan komponen; (2) tidak diberi *masking*; (3) ditempatkan di posisi paling menantang di dalam muatan tungku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Larangan kritis: memakai kupon `4140` untuk memvalidasi *batch* poros `34CrAlMo5-10` akan menghasilkan angka kekerasan dan NHD yang salah!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah QC: (1) potong beberapa kupon cadangan saat pembelian batang baja; (2) ikat/tandai nomor *batch* pada kupon; (3) arsipkan kupon hasil uji minimal beberapa tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah *batch* 10 cetakan `H13` yang bernilai mahal diverifikasi melalui `2` kupon `H13` dari perlakuan Q&T sama yang diletakkan di sudut atas dan bawah rak tungku. Latihan: Sebutkan dua kesalahan fatal yang membuat hasil uji kupon tidak sah mewakili poros utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema *statistical sampling* lot produksi massal ISO 2859.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemuatan tungku Bab 7B dan standar AMS 2759/8A. Sumber: AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan potongan baja bekas acak dari lantai bengkel sebagai kupon uji kualitas *batch* nitriding.</p>
  </details>
  <details>
  <summary><h3>E. Metode Uji Non-Destruktif: Eddy Current dan Uji Gores File</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua cara cek cepat tanpa merusak komponen jadi di lini produksi sebelum dikirim ke pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan kegunaan uji *file check* kasar terhadap instrumen *eddy current* atau ultrasonik permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>*Eddy current* (mendeteksi ketebalan lapisan/keberadaan *case* setelah dikalibrasi terhadap standar kupon sama); uji kikir kasar hanya mengecek 'keras vs lunak' (`>60 HRC` meluncur), tidak bisa membedakan `850 HV` dari `1150 HV`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi retak sudut tajam: *Magnetic Particle Testing* (MT) atau *Dye Penetrant* (PT) dipakai pada roda gigi dan *dies* kritis pasca-nitriding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: lakukan uji MT pada sudut kritis komponen presisi serta *eddy current* sebagai pemeriksaan silang cepat pasca-pelepasan dari tungku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengecek apakah area ulir yang di-*masking* benar-benar tetap lunak tanpa menggores permukaannya, teknisi dapat menggunakan *portable ultrasonic contact impedance* (UCI) pada beban kecil atau *eddy current* terkalibrasi. Latihan: Mengapa uji kikir (*file test*) tidak cukup untuk memvalidasi apakah kekerasan nitriding mencapai `1050 HV`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi level II/III NDT ASNT.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab inspeksi sebelum masuk toleransi dimensi dan pemesinan di Bab 12. Sumber: AMS 2759/8A; Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kikir keras pada permukaan cermin cetakan injeksi sehingga meninggalkan goresan yang langsung merusak permukaan produk cetak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Distorsi Mikro, Pertumbuhan Dimensi, dan Urutan Pemesinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mengantisipasi pertumbuhan dimensi (nitriding growth) sebesar beberapa hingga puluhan mikrometer agar poros, lubang presisi, dan roda gigi pas langsung setelah keluar dari tungku.</p>
  <details>
  <summary><h3>A. Menghitung Perkiraan Pertumbuhan Dimensi (Nitriding Growth)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan praktis memperkirakan pertambahan diameter luar dan penyempitan lubang dalam setelah nitriding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung penyesuaian ukuran pemesinan pra-nitriding berdasarkan data *growth* per sisi.</p>
  <h4>Poin bahasan</h4>
  <p>Kaidah arah: diameter luar (OD) **membesar** sebesar $+2\Delta r$; diameter lubang dalam (ID) **mengecil** sebesar $-2\Delta r$ karena lapisan tumbuh keluar ke permukaan bebas!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran tipikal $\Delta r$ per sisi: sekitar `0,005–0,015 mm` untuk NHD `0,20–0,35 mm` (lebih besar bila *white layer* tebal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) lakukan *trial* satu komponen atau gunakan data historis mutu baja & siklus sama; (2) kurangi OD target dengan $2\Delta r$ dan perbesar ID target dengan $2\Delta r$ sebelum masuk tungku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros presisi target akhir `Ø50,000 mm` dengan *growth* terukur $\Delta r = 0{,}010\text{ mm}$ per sisi perlu dibubut/digerinda pra-nitriding menjadi `49,980 mm` (`-0,020 mm`). Sebaliknya lubang target `Ø30,000 mm` dibuat `30,020 mm` pra-nitriding! Latihan: Hitung ukuran lubang pra-nitriding bila target akhir `Ø25,000 mm` dan *growth* `0,012 mm` per sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai *growth* pasti wajib diverifikasi dengan pengukuran aktual per geometri dan siklus tungku.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan prinsip Bab 1D ke aturan hitung bengkel yang dapat dieksekusi. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lubang dalam (*bore*) ikut membesar seperti diameter luar akibat pemanasan, padahal *nitriding growth* selalu menyusutkan diameter lubang dalam.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Tegangan Sisa Pemesinan Masih Bisa Melengkungkan Benda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab utama mengapa komponen tipis terkadang melengkung meski nitriding berjalan tanpa *quench*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun langkah *stress relief* pra-nitriding yang tepat sebelum penyelesaian dimensi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemesinan kasar berat meninggalkan tegangan sisa tidak seimbang; saat dipanaskan di `510 °C` selama `30` jam, tegangan sisa ini rileks sehingga benda tipis melengkung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu *stress relief* standar: `530–560 °C` (sedikit di atas suhu nitriding namun masih di bawah suhu *tempering* inti Q&T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kendali: (1) bubut kasar sisakan `0,5–1,0 mm`; (2) jalankan *stress relief* dan pendinginan lambat di tungku; (3) selesaikan pemesinan akhir; (4) baru jalankan nitriding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelat cetakan tipis `H13` yang langsung digerinda akhir tanpa *stress relief* melengkung `0,15 mm` di tungku nitriding `500 °C`, tetapi setelah disisipi *stress relief* `550 °C` sebelum gerinda akhir, kelengkungannya turun di bawah `0,02 mm`. Latihan: Mengapa suhu *stress relief* tidak boleh melebihi suhu *tempering* awal komponen?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik *vibration stress relief* mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi urutan produksi dari Bab 5F. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan proses nitriding ketika poros tipis melengkung padahal komponen tidak pernah di-*stress relieve* setelah pemesinan asimetris berat.</p>
  </details>
  <details>
  <summary><h3>C. Penggerindaan Akhir dan Lapping Pasca-Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas aman ketebalan logam yang boleh digerinda setelah nitriding agar *case* dan tegangan tekan tidak habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antara *zero grinding*, *light lapping* (`5–15 µm`), atau *grinding* tipis terkontrol (`≤0,05 mm`).</p>
  <h4>Poin bahasan</h4>
  <p>Keuntungan memoles/*lapping* tipis: hanya menghapus lapisan pori rapuh terluar sambil menjaga lapisan senyawa padat dan puncak kekerasan zona difusi; bahaya gerinda berat: membuang habis zona keras dan memicu *grinding burn*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aman: bila NHD `0,30 mm`, stok penggerindaan akhir tidak boleh melampaui `0,02–0,05 mm` per sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah finish: (1) antisipasi *growth* agar tidak perlu menggerinda tebal; (2) bila butuh *mirror finish* (misal batang hidrolik), cukup lakukan *lapping/polishing* `0,005–0,010 mm`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang operator gerinda tidak sengaja menggerinda `0,15 mm` pada poros `34CrAlMo5-10` ber-NHD `0,30 mm`, ia membuang seluruh *white layer* dan separuh zona difusi sehingga kekerasan permukaan turun drastis dari `1100 HV` ke `~650 HV`. Latihan: Mengapa roda gerinda yang tepat dan pendinginan melimpah mutlak diperlukan bila komponen bernitrida terpaksa digerinda?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan jenis butiran roda gerinda CBN secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peringatan Bab 4B agar tegangan sisa tekan permukaan tetap terjaga. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan stok gerinda `0,3 mm` seperti pada proses karburisasi dalam ketika mengirim poros ke proses nitriding tipis.</p>
  </details>
  <details>
  <summary><h3>D. Desain Geometri Ramah Nitriding: Chamfer, Fillet, dan Ketebalan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan geometri sederhana bagi perancang agar lapisan nitriding tidak pecah di sudut atau menembus dinding tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merevisi tiga detail geometri kecil pada gambar kerja agar ramah proses nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Berikan *chamfer* / *radius* `0,3–0,8 mm` pada setiap sudut `90°` tajam untuk mencegah *over-nitriding*; jaga tebal dinding minimum `≥6× NHD`; hindari lubang buta sangat dalam tanpa jalur gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sudut tajam: difusi masuk dari dua sisi tegak lurus melipatgandakan konsentrasi nitrogen di ujung sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek gambar: tinjau semua tepi potong tajam, ujung gigi, dan sekat tipis sebelum menandatangani instruksi nitriding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada alur *dies* `H13` yang semula dirancang bersudut tajam `r=0,05 mm`, penambahan *radius* kecil `r=0,5 mm` menghilangkan keretakan ujung alur selama pengujian tekan pertama. Latihan: Sebutkan batas tebal minimum aman untuk sirip komponen yang akan diberi target NHD `0,25 mm` dari kedua sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perancangan struktural penuh Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cacat sudut Bab 2D dan batas dinding tipis Bab 3E. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sudut `90°` tajam di gambar kerja tidak masalah selama operator tungku 'hati-hati'.</p>
  </details>
  <details>
  <summary><h3>E. Efek Penebalan Tepi pada Komponen Berlubang dan Roda Gigi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena penumpukan pertumbuhan dimensi (*growth buildup*) di sudut gigi dan tepi lubang komponen presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengantisipasi perlunya pelepasan *burr* (*deburring*) sebelum nitriding berlangsung.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tepi lubang atau *burr* sisa pemesinan yang sangat tipis, nitrogen masuk penuh dari semua arah hingga seluruh *burr* berubah menjadi serpihan keramik nitrida getas yang mudah rontok menggores mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Wajib bebas *burr*: *deburring* menyeluruh adalah syarat pra-nitriding sama pentingnya dengan *degreasing*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pra-proses: periksa seluruh tepi gigi dan lubang memakai jari bersarung tangan atau kaca pembesar untuk memastikan tidak ada *burr* tipis tertinggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah roda gigi yang masih memiliki *burr* tipis `0,05 mm` di ujung giginya pasca-*hobbing* akan melepaskan pecahan keras ber-kekerasan `1100 HV` ke dalam oli *gearbox* tepat saat baru berputar pertama kali! Latihan: Mengapa jauh lebih sulit menghilangkan *burr* *setelah* nitriding dibanding *sebelum* nitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode *thermal deburring* atau *electrochemical deburring*.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan komponen agar siap diterapkan di industri pada Bab 13. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap *burr* pemesinan tipis akan 'hilang sendiri' saat terpanaskan di dalam tungku nitriding.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Kesiapan Gambar Kerja dan Pra-Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Merangkum 8 butir verifikasi terakhir sebelum sebuah komponen dikirim ke vendor atau ruang tungku nitriding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan daftar cek 8 butir untuk mencegah kesalahan komunikasi bengkel–tungku.</p>
  <h4>Poin bahasan</h4>
  <p>Delapan butir: mutu baja terverifikasi, riwayat Q&T & suhu temper `≥550 °C`, *stress relief* selesai, bebas *burr* & sudut ber-*chamfer*, bebas minyak/oksida, area *masking* bertanda jelas, antisipasi *growth* (`OD/ID`), dan kupon uji se-lot terlampir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan lolos: 100% butir terisi agar hasil kekerasan, NHD, dan dimensi dapat terprediksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pakai: lampirkan daftar cek ini bersama *work order* atau *purchase order* nitriding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Checklist mencatat `Material 34CrAlMo5-10 | Core 300 HBW (temper 580°C) | OD pra-nitriding 49,980 mm | Masking ulir M16 | Kupon 2 buah se-lot | NHD 0,30–0,40 mm`. Latihan: Tambahkan satu butir khusus bila komponen yang dikirim adalah baja tahan karat `316L`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan formulir QA/ISO 9001 lengkap perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari teori dan proses menuju aplikasi nyata Bab 13–16. Sumber: AMS 2759/8A; Dossett & Totten (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim barang ke vendor perlakuan panas hanya dengan catatan kertas 'tolong di-nitriding biasa'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Industri: Dies, Shaft Presisi, dan Gear Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan seluruh prinsip nitriding ke tiga kelompok aplikasi utama industri yang disebut dalam cakupan Buku 65: cetakan/dies, poros presisi, serta roda gigi presisi.</p>
  <details>
  <summary><h3>A. Aplikasi 1: Dies Cetak Panas, Ekstrusi Aluminium, dan Injeksi Plastik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa nitriding (khususnya plasma *compound-layer-free* atau *white layer* tipis) memperpanjang umur *dies*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan pilihan baja dan target lapisan nitriding untuk *die casting* dan ekstrusi.</p>
  <h4>Poin bahasan</h4>
  <p>Baja `H13` (`1.2344`) untuk *die casting* & ekstrusi aluminium (tahan *soldering*, *erosion*, dan *heat checking*); `34CrAlMo5-10` untuk *barrel/screw* injeksi plastik serat kaca.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target *white layer* *dies* kejut termal: umumnya `≤3–5 µm` atau **bebas lapisan putih** agar tidak retak mengelupas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: (1) pastikan baja ditemper `≥580 °C`; (2) jalankan plasma nitriding `490–510 °C` dengan N$_2$ rendah; (3) pertimbangkan *renitriding* ulang saat *case* mulai aus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: *Die* ekstrusi aluminium `H13` ber-kekerasan inti `46 HRC` yang di-plasma nitriding di `490 °C` hingga `~1000 HV` (`NHD 0,15–0,20 mm`, bebas *white layer*) meningkatkan jumlah profil cetak per siklus perawatan hingga beberapa kali lipat dibanding *die* tak bernitrida. Latihan: Mengapa cetakan *die casting* sering di-renitriding setelah melewati ribuan tembakan aluminium?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelapisan CVD suhu tinggi pada *dies* karbida.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keunggulan *hot hardness* Bab 4C dan baja Bab 5C. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan lapisan putih tebal `20 µm` pada sudut tajam *die* aluminium yang memicu pengelupasan cepat.</p>
  </details>
  <details>
  <summary><h3>B. Aplikasi 2: Poros Presisi (Shaft), Crankshaft, dan Camshaft</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan manfaat kombinasi tahan aus jurnal, batas lelah *fillet*, dan rendah distorsi pada poros berputar panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih parameter nitriding tepat untuk *shaft* panjang ber-toleransi ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan vertikal di retort gas atau plasma; perlindungan ulir/ujung memakai *masking*; target NHD `0,25–0,45 mm` dengan baja `4140` (ekonomis) atau `34CrAlMo5-10` (aus tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan lelah: tegangan sisa tekan `−400` hingga `−800 MPa` langsung menaikkan ketahanan lelah lentur di *fillet* jurnal tanpa harus memperbesar diameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: (1) antisipasi *growth* OD sebesar $+2\Delta r$; (2) wajib *gantung vertikal* bila `L/D > 8`; (3) lakukan *light polishing* jurnal akhir untuk memelihara *seal* oli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros penggerak pompa presisi `34CrAlMo5-10` (`Ø40 mm × 800 mm`) yang digantung vertikal selama gas nitriding menghasilkan runout sangat kecil (`<0,03 mm`) dan kekerasan permukaan `1080 HV`, siap dipakai setelah *lapping* tipis `5 µm`. Latihan: Mengapa *crankshaft* yang mengalami kelelahan lentur pada *fillet* sangat diuntungkan oleh nitriding dibanding *hard chrome*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang ulang ukuran penuh poros (milik Perancangan Mekanikal).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keunggulan distorsi rendah Bab 1D & batas lelah Bab 4B. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan *lapping* tipis setelah nitriding pada permukaan kontak *oil seal* karet, sehingga kekasaran mikro cepat memakan bibir *seal*.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi 3: Roda Gigi Presisi (Precision Gears) Ringan–Menengah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan nitriding dipilih mengalahkan karburisasi untuk roda gigi ber-akurasi tinggi dan bebas *grinding* berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan syarat *case depth*, kekuatan inti, dan jenis fasa lapisan senyawa untuk roda gigi presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Cocok untuk roda gigi ber-modul kecil–sedang (`m ≤ 4–5 mm`) dengan toleransi profil ketat (`ISO 5–6`), beban aus/lelah kaki gigi tinggi, tetapi tanpa beban impak ekstrem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target ideal roda gigi presisi: lapisan $\gamma'$ tunggal tipis (`≤6–8 µm`) atau bebas lapisan putih, ditopang inti Q&T `≥30–34 HRC` agar bebas *eggshell*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: (1) periksa modulus gigi dan kebutuhan NHD (jangan sampai gigi kecil tembus getas dari dua sisi!); (2) gunakan proses Floe gas atau plasma N$_2$ rendah; (3) uji *profile runout* sebelum dan sesudah siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Roda gigi planetary presisi baja `42CrMo4` / `31CrMoV9` yang dikerjakan hingga toleransi akhir sebelum plasma nitriding mempertahankan kelas akurasi tinggi tanpa biaya penggerindaan profil mahal seperti pasca-karburisasi *oil quench*. Latihan: Kapan sebuah roda gigi **wajib** tetap memakai karburisasi (Buku 64) dan tidak cocok beralih ke nitriding?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus rating kapasitas beban gigi ISO 6336 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas batas pilihan terhadap Buku 64 (karburisasi). Sumber: Dossett & Totten (2014), Vol. 4D Ch. 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan lapisan nitriding dalam (`0,6 mm`) pada gigi ber-modul sangat kecil (`m = 1 mm`) hingga seluruh ujung gigi menjadi keramik getas.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi 4: Komponen Tahan Korosi dan Industri Pangan/Medis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penerapan *low-temperature plasma nitriding* (`S-phase`) pada katup, *nozzle*, dan poros baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih jendela suhu rendah untuk menjaga sifat tahan karat sekaligus menahan *galling*.</p>
  <h4>Poin bahasan</h4>
  <p>Baja `316L` atau `304`: *sputter cleaning* + plasma nitriding `400–420 °C`; tebal `15–35 µm`, kekerasan `~1000–1200 HV`, bebas presipitasi `CrN`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringatan layanan: jangan memakai komponen *S-phase* pada suhu operasi terus-menerus `>300 °C` karena nitrogen jenuh dapat mulai terurai membentuk `CrN`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah validasi: uji kekerasan `HV0.1` atau `HV0.05` (beban sangat rendah karena lapisan tipis!) serta uji semprot garam/asam ringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros katup baja `316L` di mesin pengisian minuman yang kerap macet akibat *galling* menjadi bebas macet dan tetap tahan cairan pembersih asam ringan setelah menerima perlakuan plasma *S-phase* `415 °C`. Latihan: Mengapa uji `HV1` (`1 kgf`) terlalu berat untuk mengukur kekerasan lapisan *S-phase* setebal `20 µm`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi material kontak pangan FDA secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan varian suhu rendah Bab 10C ke kasus lapangan nyata. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 30–31.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suhu nitriding standar `520 °C` untuk komponen katup pangan `316L`.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Renitriding (Perlakuan Ulang) pada Dies dan Perkakas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan ekonomis melakukan nitriding ulang pada cetakan atau poros yang lapisan kerasnya sudah mulai menipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai syarat permukaan sebelum melakukan *renitriding* agar lapisan tidak terkelupas.</p>
  <h4>Poin bahasan</h4>
  <p>Penghilangan menyeluruh sisa pelumas, oksida, dan lapisan putih lama (*polishing/blasting* ringan atau *activation*); siklus *renitriding* umumnya lebih pendek daripada siklus awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman: jumlah *renitriding* bergantung pada ketahanan *grain boundary* dan tidak adanya retak lelah termal (*heat checking*) yang dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) periksa retak mikro dengan PT/MT; (2) bersihkan/gerinda tipis permukaan lelah; (3) jalankan siklus plasma nitriding rendah N$_2$ untuk memulihkan kekerasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah *die* ekstrusi aluminium `H13` yang dibersihkan dari kerak oksida dan di-renitriding setiap beberapa ribu siklus mampu bertahan hingga `2–3×` lebih lama dibanding dibuang saat lapisan pertama menipis. Latihan: Mengapa *renitriding* tidak dapat 'menyembuhkan' retak *heat checking* yang sudah sedalam `2 mm`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan las pada *dies* retak berat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus hidup perkakas bernitrida sebelum masuk spesifikasi Bab 14. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan *die* kotor penuh sisa aluminium menempel ke ruang plasma untuk *renitriding*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Menyusun Spesifikasi Teknis Nitriding yang Tegas dan Dapat Diaudit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan kalimat spesifikasi pada gambar teknik dan dokumen pembelian agar pemasok perlakuan panas memberikan tepat seperti yang dirancang insinyur.</p>
  <details>
  <summary><h3>A. Enam Elemen Wajib pada Call-Out Gambar Teknik Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan instruksi kabur 'Nitriding' atau 'Nitride hard' yang sering memicu salah produksi di vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis satu *call-out* gambar teknik nitriding lengkap dan bebas tafsir ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Enam elemen: (1) Jenis proses & standar (`Gas` / `Plasma per AMS 2759/8A`), (2) Kekerasan permukaan & skala beban (`≥950 HV0.5`), (3) Kedalaman *case* & definisi (`NHD 0,25–0,40 mm at HV_core + 50`), (4) Batas *white layer* (`≤8 µm` atau `none`), (5) Kekerasan inti minimum (`≥30 HRC`), (6) Zona *masking*/bebas nitriding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format baku mencegah sengketa penerimaan antara tim QC pembeli dan vendor tungku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tulis: pastikan keenam elemen selaras dengan kemampuan paduan baja yang tertulis di *title block* gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh *call-out* baik: `PLASMA NITRIDE PER AMS 2759/8A; MATERIAL 34CrAlMo5-10 (CORE 28–33 HRC); SURFACE HARDNESS 1000–1150 HV0.5; NHD 0,30–0,40 mm (AT HV_CORE + 50); WHITE LAYER ≤ 5 µm; MASK THREAD M16×2`. Latihan: Tunjukkan 3 kekurangan dari catatan gambar kerja yang hanya berbunyi `Nitriding 0,3 mm, min 65 HRC`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan templat standar GD&T ISO 1101 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah seluruh parameter Bab 2–12 menjadi bahasa kontrak rekayasa. Sumber: AMS 2759/8A; Dossett & Totten (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan angka kekerasan permukaan nitriding memakai satuan `HRC` (`68–70 HRC`) padahal uji Rockwell C biasa menembus lapisan tipis.</p>
  </details>
  <details>
  <summary><h3>B. Menyelaraskan Target Spesifikasi dengan Kemampuan Mutu Baja</h3></summary>
  <p><strong>Catatan:</strong> Mencegah spesifikasi mustahil seperti meminta `1100 HV` pada baja `4140` atau `NHD 0,5 mm` pada `316L`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melakukan audit cepat konsistensi antara kolom material, target kekerasan, dan NHD pada gambar kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang realistis: `34CrAlMo5-10` (`1000–1200 HV`, `0,15–0,50 mm`); `4140` (`650–800 HV`, `0,20–0,60 mm`); `H13` (`950–1100 HV`, `0,10–0,25 mm`); `316L S-phase` (`1000–1200 HV`, `0,015–0,035 mm`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip realisme proses: bila target di luar kemampuan alamiah paduan, vendor hanya punya dua pilihan: gagal uji atau bernegosiasi ulang jadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: cocokkan nilai `HV`, `NHD`, dan jenis baja pada tabel referensi di atas sebelum merilis gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit gambar kerja menemukan permintaan `AISI 4140, min 1000 HV, NHD 0,3 mm`; insinyur segera merevisi material ke `34CrAlMo5-10` (bila memang butuh `1000 HV`) atau menurunkan target kekerasan menjadi `680–780 HV` (bila ingin tetap memakai `4140`). Latihan: Revisi spesifikasi mustahil `316L, NHD 0,35 mm, tetap tahan korosi air laut`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup seluruh baja khusus militer/aerospace (seperti maraging steel).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pengetahuan material Bab 5 dengan spesifikasi Bab 14A. Sumber: EN 10085:2001; Dossett & Totten (2014), Vol. 4D Ch. 7 & Ch. 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin-tempel *call-out* nitriding dari gambar lama `34CrAlMo5-10` ke gambar baru berbahan `4140` tanpa menyesuaikan target kekerasannya.</p>
  </details>
  <details>
  <summary><h3>C. Isi Wajib Sertifikat Uji Nitriding (Certificate of Conformance)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dokumen bukti minimum yang harus diterima tim QC dari vendor perlakuan panas bersama barang jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memeriksa kelengkapan satu lembar sertifikat hasil nitriding untuk memutuskan lolos/tolak.</p>
  <h4>Poin bahasan</h4>
  <p>Isi wajib: nomor *batch* & *heat lot*, rekaman kurva suhu–waktu–gas/tekanan, hasil kekerasan permukaan (beserta beban `HV`), profil NHD kupon uji, foto mikroskop *white layer* berskala `µm`, dan hasil cek MT bila disyaratkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketertelusuran: grafik rekaman tungku harus menunjukkan keseragaman suhu `±5 °C` sepanjang waktu tahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terima barang: (1) cocokkan identitas kupon uji terhadap nomor lot komponen; (2) periksa seluruh angka terhadap batas *call-out*; (3) arsipkan bersama dokumen inspeksi akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sertifikat yang hanya menulis kata `HARDNESS OK` tanpa melampirkan nilai `HV` terukur, profil NHD, maupun foto *white layer* wajib ditolak secara administratif hingga data lengkap diberikan. Latihan: Mengapa kurva rekaman suhu–waktu perlu diminta dari vendor dan tidak cukup hanya angka kekerasan akhir saja?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit akreditasi Nadcap penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan operasional bagi inspeksi Bab 11. Sumber: AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima pengiriman komponen mahal hanya berdasarkan surat jalan tanpa sertifikat uji kupon dan rekaman suhu tungku.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Toleransi Realistis dan Waktu Siklus Tungku</h3></summary>
  <p><strong>Catatan:</strong> Membantu perancang memahami hubungan antara target NHD, lama siklus tungku, dan biaya per komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai dampak menaikkan target NHD `0,2 mm` ke `0,5 mm` terhadap biaya dan jadwal pengiriman.</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai hukum parabolik $x = k\sqrt{t}$, menaikkan NHD terlalu jauh melonjakkan jam pemakaian tungku secara kuadratik (`6×` lipat untuk `2,5×` ketebalan!) dan memperbesar *nitriding growth*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah ekonomi rekayasa: tentukan NHD *minimum yang sudah aman* bagi mode beban komponen, bukan angka sebesar-besarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: tinjau kedalaman aus yang diizinkan sebelum penggantian komponen, lalu tetapkan target NHD seperlunya dengan rentang toleransi proses wajar (misal `±0,05 mm` atau `0,25–0,35 mm`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah target NHD poros dari `0,50 mm` (`~48 jam`) ke `0,35 mm` (`~24 jam`) pada beban keausan ringan memotong separuh waktu tungku dan menekan biaya sekaligus mengurangi *growth* dimensi. Latihan: Berapa kali lipat waktu tungku yang dibutuhkan jika seorang perancang menaikkan spesifikasi NHD dari `0,20 mm` menjadi `0,60 mm`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci daftar harga jasa tungku lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hukum kinetika Bab 3A ke keputusan biaya nyata. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan toleransi NHD terlalu sempit (misal `0,30 ± 0,01 mm`) yang hampir mustahil dicapai secara konsisten oleh tungku industri.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Komunikasi dengan Vendor Perlakuan Panas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun poin koordinasi awal sebelum mengirim sampel perdana (*first article*) agar tidak terjadi salah paham teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar 5 pertanyaan wajib sebelum memilih vendor gas atau plasma nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pertanyaan: (1) Jenis tungku (gas Floe / plasma DC / ASPN)? (2) Pengukuran suhu & kalibrasi? (3) Kemampuan *masking* (mekanis / Cu)? (4) Fasilitas lab uji internal (HV0.5, NHD, mikroskop `500×`)? (5) Prosedur *cooling* & perlindungan karat saat pengiriman?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah bijak: jalankan *trial* 1 komponen + kupon uji lebih dulu sebelum mengirim satu *batch* produksi bernilai tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: kirim gambar ber-*call-out* lengkap (Bab 14A) dan minta konfirmasi tertulis parameter sebelum barang dikirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menanyakan sejak awal apakah vendor memiliki *induction/active screen* dan mikroskop `500×` mencegah pengiriman *die* presisi `H13` ke bengkel yang tidak mampu memverifikasi ketebalan *white layer* `≤5 µm`. Latihan: Sebutkan satu pertanyaan penting tentang pengemasan pasca-nitriding agar komponen baja `4140` tidak berkarat di perjalanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas audit komersial vendor ISO 9001.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab spesifikasi sebelum mempelajari kegagalan lapangan di Bab 15. Sumber: AMS 2759/8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih vendor hanya berdasarkan harga termurah per kilogram tanpa mengecek kemampuan verifikasi NHD dan *white layer*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Mode Kegagalan di Lapangan pada Komponen Bernitrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola kerusakan khas yang tetap bisa muncul pada komponen bernitrida ketika desain, proses, atau kondisi layanan melampaui batas kemampuannya.</p>
  <details>
  <summary><h3>A. Spalling / Mengelupasnya Lapisan Putih (Compound Layer)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab pelepasan serpihan tipis di permukaan terluar roda gigi atau *dies* bernitrida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan *spalling* lapisan putih terlalu tebal/berpori dari *eggshell* akibat inti lunak.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan putih tebal (`>20 µm`) + pori tinggi + kejut beban kontak → serpihan tipis lepas meninggalkan permukaan kasar tapi bagian bawahnya masih keras (`~800–900 HV`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ciri pembeda utama: tebal serpihan `10–25 µm` (hanya *white layer*) versus `>100 µm` (*eggshell/core crushing*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) ukur tebal serpihan/kawah; (2) periksa penampang mikro di dekat tepi kawah pada `500×`; (3) cek nilai $K_N$ / rasio N$_2$ pada rekaman tungku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawah dangkal `15 µm` di garis puncak gigi roda gigi baru dengan sisa lapisan putih tebal berpori mengonfirmasi *compound layer spalling*, solusinya beralih ke proses Floe atau plasma N$_2$ rendah (`≤6 µm`). Latihan: Bagaimana cara membedakan *spalling* lapisan putih dari *eggshell effect* hanya dari kedalaman kawahnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas analisis fraktografi komponen non-nitrida (milik Buku 57).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori *white layer* Bab 2A–2B ke bukti kerusakan nyata. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengelupasan tipis `15 µm` berarti seluruh lapisan nitriding sudah gagal menempel seperti cat.</p>
  </details>
  <details>
  <summary><h3>B. Keretakan Tepi (Edge Chipping) akibat Over-Nitriding Sudut Tajam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme rontoknya sudut `90°` tajam dan gigi tipis yang menyerap nitrogen dari dua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendeteksi *over-nitriding* sudut pada penampang melintang dan merumuskan pencegahannya.</p>
  <h4>Poin bahasan</h4>
  <p>Difusi 2D pada sudut tajam menghasilkan jaringan nitrida putih tebal dan zona difusi getas berlebih; beban awal langsung mematahkan sudut sebagai serpihan segitiga kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencegahan ganda: beri *chamfer/radius* `0,3–0,8 mm` pada gambar kerja DAN turunkan potensi $K_N$ / pakai ASPN untuk geometri tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: potong melintang sudut yang tidak pecah, etsa Nital `2%`, amati apakah pita putih menebal tajam di puncak sudut dibanding permukaan datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pita putih pada bidang datar tebalnya `8 µm` namun di sudut tajam `90°` membengkak menjadi `35 µm` dengan cabang retak di batas butir, akar masalahnya adalah ketiadaan *chamfer* dan *edge effect*. Latihan: Sebutkan dua perubahan praktis yang sekaligus dapat menghilangkan *edge chipping* pada *die* pemotong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanika patah elemen hingga sudut tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan aturan geometri Bab 12D melalui bukti kegagalan lapangan. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membesarkan suhu atau waktu nitriding pada cetakan yang sudut-sudutnya sudah sering gompal.</p>
  </details>
  <details>
  <summary><h3>C. Eggshell Crushing dan Deformasi Plastis Inti Lunak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi ketika lapisan `1050 HV` remuk seperti cangkang telur karena inti tidak sanggup menopang beban Hertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membuktikan penyebab *eggshell* melalui uji kekerasan inti tepat di bawah zona difusi.</p>
  <h4>Poin bahasan</h4>
  <p>Retak bercabang dalam menembus zona difusi menuju inti lunak (`<25 HRC`); lekukan permanen terlihat jelas pada lintasan beban berat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan desain ulang: naikkan kekerasan inti Q&T (minimal `30–34 HRC`) atau ganti metode pengerasan ke karburisasi dalam (`>1,2 mm`) bila beban kontak terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: lakukan profil `HV` hingga kedalaman `1,0–1,5 mm` untuk memastikan kekerasan inti aktual di dalam benda sesuai sertifikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah rol penekan baja `4140` ber-inti `22 HRC` mengalami retak kulit telur meski permukaan nitridingnya keras `750 HV`; setelah inti dinaikkan ke `32 HRC` Q&T, masalah hilang sepenuhnya. Latihan: Mengapa menebalkan *case depth* dari `0,2 mm` menjadi `0,3 mm` sering belum cukup bila inti masih `20 HRC`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan beban kontak bola-lintasan ISO 281.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peringatan desain Bab 4E ke diagnosis kegagalan lapangan. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur hanya kekerasan permukaan dan melupakan pengujian kekerasan inti saat menyelidiki retak dalam pada poros/rol bernitrida.</p>
  </details>
  <details>
  <summary><h3>D. Keausan Tembus Lapisan dan Pelunakan akibat Panas Berlebih (>550 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua jalur habisnya umur pakai normal maupun abnormal komponen bernitrida saat operasi ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan keausan normal menembus NHD dari kerusakan akibat panas berlebih atau oksidasi udara.</p>
  <h4>Poin bahasan</h4>
  <p>Keausan normal: lapisan menipis perlahan hingga tersisa zona lunak inti sehingga laju aus melonjak tiba-tiba; panas berlebih (`>550–600 °C`): pengkasaran presipitat nitrida, oksidasi permukaan, dan pelunakan inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda visual panas berlebih: perubahan warna kebiruan–hitam kasar atau kerak oksida terkelupas disertai turunnya `HV` di bawah spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: ukur sisa profil kekerasan pada zona aus dibandingkan zona terlindungi di komponen yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros ekstrusi yang di zona kerjanya turun menjadi `450 HV` sementara di bagian belakang yang tidak bergesekan tetap `1050 HV` menunjukkan bahwa lapisan kerasnya sudah tergerus habis atau *overheat* lokal akibat gesekan kering. Latihan: Apa tanda paling jelas bahwa suatu *die* panas kehilangan kekerasan akibat *overheating* global dan bukan aus abrasif murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan laju aus Archard penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas *hot hardness* Bab 4C dengan pemantauan masa pakai. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus mengoperasikan komponen setelah lapisan kerasnya habis tergerus, sehingga inti lunak cepat rusak tak bisa di-*renitriding*.</p>
  </details>
  <details>
  <summary><h3>E. Karat Tak Terduga pada Baja Tahan Karat Bernitrida</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa komponen `304`/`316L` bernitrida justru cepat berkarat di lingkungan basah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membuktikan terjadinya *sensitization* (presipitasi `CrN`) akibat suhu proses nitriding terlalu tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu nitriding `>450–480 °C` menarik Cr dari matriks austenitik membentuk `CrN` → zona di sekitarnya miskin kromium (`<12%`) → korosi sumuran (*pitting*) dan karat merata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator lab: uji etsa menunjukkan zona gelap teretsa kuat (seharusnya *S-phase* yang baik tetap tampak cerah putih/tahan etsa ringan!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: wajib ulangi produksi menggunakan *low-temperature plasma nitriding* (`400–420 °C`) dan verifikasi ketiadaan presipitasi `CrN`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros katup `316L` yang ikut masuk dalam *batch* gas nitriding `510 °C` bersama komponen `4140` segera berkarat cokelat dalam uji kabut garam `24 jam`; setelah diproses terpisah di plasma `410 °C`, tidak ada karat setelah uji serupa. Latihan: Mengapa lapisan *S-phase* yang baik terlihat cerah tidak mudah teretsa pada mikroskop?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kimia korosi intergranular akibat pengelasan baja tahan karat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai risiko Bab 5D & Bab 10C. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 30–31.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuduh baja tahan karat yang dikirim pemasok 'palsu' ketika berkarat pasca-nitriding suhu `520 °C`.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan Hitung dan Skenario Keputusan Rekayasa Nitriding</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keterampilan kuantitatif (potensi KN, difusi parabolik, Arrhenius, NHD, pertumbuhan dimensi, duty cycle) dan pengambilan keputusan industri dalam enam skenario terapan.</p>
  <details>
  <summary><h3>A. Latihan Hitung 1: Potensi Nitriding (KN) dan Pembacaan Pipet</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi langsung pembacaan pipet disosiasi amonia lapangan ke nilai $K_N$ pada `1 atm`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $p_{\text{NH}_3}$, $p_{\text{H}_2}$, dan $K_N$ untuk menilai kekuatan atmosfer tungku gas.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: pembacaan pipet gas tak larut air menunjukkan `y = 0,25` (`Tahap 1`), lalu dinaikkan ke `y = 0,80` (`Tahap 2 Floe`) pada tekanan `1 atm`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan: $p_{\text{NH}_3} = 1 - y$; $p_{\text{H}_2} = 0{,}75 y$; $K_N = p_{\text{NH}_3} / p_{\text{H}_2}^{3/2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: hitung kedua tahap dan bandingkan berapa kali lipat penurunan $K_N$ dari Tahap 1 ke Tahap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: Tahap 1 (`y=0,25`): $p_{\text{NH}_3}=0{,}75$, $p_{\text{H}_2}=0{,}1875$, sehingga $K_N = 0{,}75 / 0{,}1875^{1{,}5} = 9{,}24\text{ atm}^{-1/2}$. Tahap 2 (`y=0,80`): $p_{\text{NH}_3}=0{,}20$, $p_{\text{H}_2}=0{,}60$, sehingga $K_N = 0{,}20 / 0{,}60^{1{,}5} = 0{,}43\text{ atm}^{-1/2}$ (turun `~21×` lipat untuk menghentikan pertumbuhan *white layer*!). Latihan: Hitung $K_N$ untuk kondisi tengah `y = 0,50`.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan umpan awal adalah NH$_3$ murni tanpa pengenceran gas N$_2$ tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penguasaan persamaan Bab 2C & Bab 6B. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka `y` sebagai pengganti langsung tekanan parsial H$_2$ tanpa mengalikannya dengan faktor `0,75`.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Hitung 2: Kinetika Parabolik, Waktu Tungku, dan Arrhenius</h3></summary>
  <p><strong>Catatan:</strong> Melatih estimasi durasi siklus nitriding untuk target kedalaman berbeda dan dampak menaikkan suhu tungku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung lama siklus baru ($t_2$) dari data *trial* ($x_1, t_1$) serta percepatan laju difusi Arrhenius.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: hasil *trial* pada `510 °C` menunjukkan NHD `0,24 mm` tercapai dalam `16 jam`; target baru adalah `0,48 mm`; cek pula efek naik suhu `500 °C` → `530 °C` ($Q=77\text{ kJ/mol}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan: $t_2 = t_1 (x_2/x_1)^2$; $D_2/D_1 = \exp\left[-\frac{Q}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)\right]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) hitung konstanta $k$ atau rasio kuadrat $(x_2/x_1)^2$; (2) konversi suhu ke Kelvin sebelum menghitung rasio Arrhenius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: $k = 0{,}24 / \sqrt{16} = 0{,}060\text{ mm/jam}^{1/2}$, sehingga untuk `0,48 mm` diperlukan $t_2 = (0{,}48/0{,}060)^2 = 64\text{ jam}$ (`4×` lipat!). Untuk kenaikan suhu `500 °C` (`773,15 K`) ke `530 °C` (`803,15 K`), rasio $D_2/D_1 = 1{,}56$. Latihan: Hitung waktu yang dibutuhkan pada `510 °C` bila target NHD adalah `0,36 mm`.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk mutu baja dan potensi permukaan yang sebanding.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih persamaan inti Bab 3A–3B. Sumber: Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan kuadrat pada rasio kedalaman saat menghitung waktu siklus tambahan.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Hitung 3: Penentuan NHD, Growth OD/ID, dan Tebal Dinding</h3></summary>
  <p><strong>Catatan:</strong> Melatih tiga perhitungan praktis penerimaan gambar kerja dan inspeksi QC sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menginterpolasi NHD dari tabel Vickers, menghitung ukuran bubut pra-nitriding, dan mengecek tebal dinding minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: `HV_core = 300`, titik `0,25 mm = 390 HV`, `0,35 mm = 320 HV`; target akhir poros `Ø40,000 mm` & lubang `Ø20,000 mm` dengan *growth* $\Delta r = 0{,}010\text{ mm}$ per sisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi NHD pada `HV_core + 50`; `OD_pra = OD_akhir - 2Δr`; `ID_pra = ID_akhir + 2Δr`; `t_min ≥ 6 × NHD`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) hitung NHD; (2) kalikan NHD dengan `6` untuk tebal dinding minimum; (3) tentukan target pemesinan OD dan ID sebelum masuk tungku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: Batas NHD = `350 HV`, maka $\text{NHD} = 0{,}25 + \frac{390-350}{390-320}\times 0{,}10 = 0{,}307\text{ mm}$. Tebal dinding minimum aman $= 6 \times 0{,}307 = 1{,}84\text{ mm}$. Ukuran pra-nitriding: `OD = 39,980 mm` dan `ID = 20,020 mm`. Latihan: Hitung ukuran pra-nitriding untuk poros `Ø60,000 mm` bila $\Delta r = 0{,}015\text{ mm}$ per sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan contoh numerik terarah; *growth* aktual selalu diverifikasi *trial* tungku.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan langsung dari Bab 3D, 3E, 11B, dan 12A. Sumber: AMS 2759/8A; Dossett & Totten (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $+2\Delta r$ pada OD sekaligus ID sehingga setelah nitriding keduanya melenceng dari toleransi.</p>
  </details>
  <details>
  <summary><h3>D. Skenario A: Memilih Gas vs Plasma untuk Batch Campuran Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan alokasi dua jenis pesanan berbeda: 2000 silinder berlubang dalam `L/D=18` vs 12 *die* `H13` berprofil tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merasionalisasi penggunaan kedua teknologi sesuai keunggulan masing-masing tanpa memaksakan satu proses tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Pertimbangan: penetrasi lubang sempit (`L/D=18`) vs kontrol *compound-layer-free* dan *masking* mekanis pada *dies*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan berbasis data fisik, bukan kebiasaan lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: kirim `2000` silinder ke gas retort berkapasitas besar (aliran gas merata ke lubang dalam) dan kirim `12` *die* `H13` ke plasma nitriding (kontrol N$_2$ rendah tanpa *white layer* dan *masking* mudah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memaksakan *die* `H13` berujung tajam ke gas satu-tahap berisiko memicu *over-nitriding* sudut, sedangkan memaksakan lubang `L/D=18` ke plasma DC langsung berisiko permukaan dalam tidak keras merata. Latihan: Ke proses mana Anda akan mengirim poros katup `316L` tahan karat?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci negosiasi tarif vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan matriks Bab 10A pada kasus nyata. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7; Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyeragamkan semua pesanan ke satu tungku tanpa mengevaluasi geometri dan batas fasa masing-masing komponen.</p>
  </details>
  <details>
  <summary><h3>E. Skenario B: Audit Masalah Distorsi dan Kekerasan Semu di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan keluhan lapangan: 'Poros baru melengkung `0,2 mm` dan alat *Rockwell C* hanya membaca `56 HRC`!'</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendiagnosis dua kesalahan berbeda (distorsi salah sangga/*stress relief* dan salah pilih metode uji `HRC`).</p>
  <h4>Poin bahasan</h4>
  <p>Bukti: poros `Ø35 mm × 900 mm` (`L/D = 25,7`) dibaringkan horizontal tanpa *stress relief*, lalu diuji memakai `HRC` (`150 kgf`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor verifikasi: ukur ulang dengan `HV0.5` dan periksa metode penopangan muatan di sertifikat vendor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: (1) uji ulang permukaan dengan `HV0.5` (atau `HR15N`) sebelum menolak lot; (2) untuk *batch* berikutnya wajibkan *stress relief* `550 °C` dan **gantung vertikal** di dalam tungku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji ulang `HV0.5` pada poros yang sama ternyata menunjukkan `1040 HV` (lolos spesifikasi!), sehingga satu-satunya cacat nyata adalah metode pemuatan horizontal dan ketiadaan *stress relief* awal. Latihan: Sebutkan satu alasan mengapa meluruskan poros `Ø35 mm` hasil nitriding secara paksa dengan *press* hidrolik sangat berisiko.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan mesin *straightening* otomatis khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 7E, Bab 11A, dan Bab 12B. Sumber: AMS 2759/8A; Dossett & Totten (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengirim ulang poros ke tungku nitriding kedua tanpa memperbaiki cara pemuatan dan tanpa mengecek metode uji kekerasan.</p>
  </details>
  <details>
  <summary><h3>F. Skenario C: Revisi Gambar Teknik Bermasalah Sebelum Produksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih insinyur mendeteksi empat kesalahan klasik dalam satu gambar rancangan sebelum dikirim ke pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menemukan dan memperbaiki kontradiksi material, kekerasan, NHD, dan geometri dalam satu *review* cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Gambar bermasalah: `Material: AISI 1045 | Proses: Nitriding 0,5 mm | Kekerasan: min 68 HRC | Tebal sirip: 1,5 mm | Sudut tajam R0,05 mm`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pelanggaran: (1) baja karbon polos `1045` tak bisa mencapai `~1000 HV`; (2) `HRC` salah skala; (3) `6 × 0,5 = 3,0 mm > 1,5 mm` (tembus getas); (4) sudut `R0,05 mm` rawan *edge chipping*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah revisi: ganti material ke `34CrAlMo5-10` atau `4140` (sesuai kebutuhan), ubah ke `HV0.5`, sesuaikan NHD menjadi `0,20 mm` (`6 × 0,2 = 1,2 mm ≤ 1,5 mm`), dan beri *chamfer/radius* `0,4 mm`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh versi benar: `34CrAlMo5-10 (core 28–33 HRC), Plasma Nitride per AMS 2759/8A, NHD 0,18–0,22 mm, 1000–1150 HV0.5, white layer ≤ 5 µm, break sharp edges R0,4 mm`. Latihan: Tunjukkan satu risiko tambahan bila sirip tipis `1,5 mm` tetap dipaksa dinitriding `0,5 mm`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tinjauan penuh toleransi posisi GD&T.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penguasaan spesifikasi Bab 14. Sumber: EN 10085:2001; AMS 2759/8A; Dossett & Totten (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui gambar teknik hanya karena ukuran panjang dan lebarnya benar tanpa membaca catatan perlakuan panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Integrasi Lintas Buku dalam Rumpun Perlakuan Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi Buku 65 di antara karburisasi (Buku 64) dan pengerasan induksi/flame (Buku 66), serta menetapkan batas jelas terhadap ilmu K3 gas proses.</p>
  <details>
  <summary><h3>A. Benang Merah dari Buku 64 (Carburizing) ke Buku 65 (Nitriding)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip difusi interstisial karbon (austenitik) dengan difusi nitrogen (feritik) sebagai dua strategi *case hardening* komplementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan dengan tegas kapan beralih dari Buku 64 ke Buku 65 pada suatu komponen mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Karburisasi (Buku 64): `~900–950 °C`, butuh *quench*, *case depth* dalam (`0,8–2,5 mm`), tahan beban impak/Hertz sangat besar, distorsi lebih tinggi; Nitriding (Buku 65): `~500 °C`, tanpa *quench*, *case depth* tipis–sedang (`0,1–0,6 mm`), sangat keras (`~1100 HV`), tahan panas `500 °C`, hampir tanpa distorsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keduanya menghasilkan tegangan sisa tekan permukaan untuk menaikkan batas lelah, namun lewat fasa mikrostruktur berbeda (martensit tinggi C vs presipitat nitrida dalam ferit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: gunakan diagram pohon 2 pertanyaan (perlu *case* `>0,8 mm` & impak berat? → Buku 64; perlu distorsi minimal, suhu layanan `250–500 °C`, atau tahan *galling* ekstrem? → Buku 65).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada *gearbox* otomotif utama berbeban torsi kejut tinggi, karburisasi (Buku 64) tetap mendominasi; pada *dies* aluminium panas dan poros ekstrusi presisi, nitriding (Buku 65) menjadi pemenang mutlak. Latihan: Sebutkan satu komponen yang dapat diproduksi oleh salah satu dari keduanya tergantung prioritas akurasi vs beban kejut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang resep atmosfer endotermik CO/CO$_2$ milik Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keterhubungan harmonis antar-buku berurutan di rumpun Perlakuan Panas dan Pengerasan. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 4–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nitriding adalah versi 'lebih baru' yang sepenuhnya menggantikan karburisasi di semua aplikasi baja.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan Menuju Buku 66 (Pengerasan Induksi dan Flame)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengerasan termokimia (mengubah komposisi kimia permukaan) dari pengerasan termal selektif lokal (tanpa difusi unsur baru).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antara nitriding dan induksi/flame untuk poros atau roda gigi berukuran besar.</p>
  <h4>Poin bahasan</h4>
  <p>Induksi/Flame (Buku 66): pemanasan austenit cepat setempat + *quench* → lapisan martensit tebal (`1–6 mm`), sangat cepat (detik–menit), biaya rendah untuk komponen raksasa, tanpa perubahan kimia permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan sifat kunci: induksi tidak sanggup menembus kekerasan `~1050 HV` atau ketahanan panas `500 °C`, tetapi jauh lebih cepat dan tebal untuk poros besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: bila komponen raksasa (`Ø200 mm`) hanya butuh permukaan `52–58 HRC` tahan aus cepat → beralih ke Buku 66.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Roda gigi derek berdiameter `1 m` jauh lebih ekonomis dikeraskan induksi gigi-demi-gigi (Buku 66) dibanding dimasukkan ke dalam tungku nitriding raksasa selama `60` jam. Latihan: Sebutkan dua keunggulan nitriding dibanding *induction hardening* untuk komponen instrumen kecil presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rumus kedalaman kulit arus eddy (*skin depth*) milik Buku 66.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar halus ke Buku 66 di rumpun yang sama. Sumber: Dossett & Totten (2014), Vol. 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah *case hardening* difusi dengan pengerasan permukaan termal induksi tanpa melihat perubahan komposisi kimia.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan dengan Cabang Pengujian Material & Analisis Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menautkan pemeriksaan *white layer*, profil `HV0.5`, dan cacat *eggshell* ke metode uji pada Buku 56–58.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan kapan investigasi kegagalan komponen bernitrida perlu dirujuk ke laboratorium fraktografi/metalografi.</p>
  <h4>Poin bahasan</h4>
  <p>Alur rujukan: cek visual/kekerasan awal (Buku 65 Bab 11) → bila muncul retak misterius, pakai prosedur preservasi dan investigasi sistematis (Buku 56) serta kuantifikasi struktur (Buku 58).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesinambungan bukti: sertifikat uji kupon Bab 14C menjadi bukti awal utama bila terjadi klaim kegagalan di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: selalu simpan satu kupon uji dari setiap *batch* komponen kritis untuk perbandingan bila suatu hari muncul kegagalan layanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika sebuah poros bernitrida patah lelah tak terduga, kupon arsip yang diuji ulang segera membuktikan apakah tungku gagal membentuk kedalaman NHD atau justru beban luarnya yang melebihi batas. Latihan: Sebutkan satu alasan mengapa menyimpan kupon uji se-lot jauh lebih murah daripada memotong komponen gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang metode SEM atau stereologi ASTM E112 dari cabang lain.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat jaringan lintas rumpun dalam cabang Material dan Metalurgi. Sumber: ASM Handbook Vol. 4D (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang semua kupon uji tepat setelah surat jalan diterima sehingga tidak ada arsip pembanding saat terjadi kegagalan.</p>
  </details>
  <details>
  <summary><h3>D. Batas Ranah terhadap K3 dan Ergonomi Industri</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas batas cakupan keselamatan gas amonia, hidrogen, nitrogen, dan tegangan tinggi listrik pada sistem tungku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi dokumen dan tim yang berwenang mengatur keselamatan operasional tungku nitriding.</p>
  <h4>Poin bahasan</h4>
  <p>Topik Buku 65: kesadaran bahaya teknis tingkat konsep (NH$_3$ beracun, H$_2$ mudah terbakar, N$_2$ sesak napas, DC pulsa tinggi). Ranah K3 penuh: klasifikasi zona bahaya, detektor gas berizin, APD, prosedur tanggap darurat, dan izin kerja ruang terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan hukum: setiap instalasi tungku gas maupun plasma wajib memenuhi regulasi K3 ketenagakerjaan dan standar keselamatan peralatan termal lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koordinasi: libatkan tim K3 (*HSE*) sebelum merancang tata letak pipa amonia maupun pembuangan *exhaust* pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum mengoperasikan tungku gas nitriding baru, insinyur material memastikan parameter aliran dan suhu memenuhi AMS/EN, sementara tim HSE memverifikasi sensor kebocoran NH$_3$, *scrubber*, serta jalur evakuasi operator. Latihan: Sebutkan satu risiko K3 spesifik yang tetap ada pada tungku plasma meskipun tidak menggunakan gas amonia.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan tertulis di awal berkas Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cabang Material dan Metalurgi dengan rumpun K3 dan Ergonomi Industri. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap panduan teknis buku teks perlakuan panas sudah cukup menggantikan SOP keselamatan pabrik dan pelatihan darurat operator.</p>
  </details>
  <details>
  <summary><h3>E. Peta Sumber Primer untuk Pendalaman Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat membuka bab atau standar resmi yang tepat saat menghadapi kasus nitriding baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencocokkan pertanyaan teknis lanjutan dengan rujukan primer terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Empat rujukan inti: *ASM Handbook Vol. 4D* (Dossett & Totten, 2014: proses, baja, dan aplikasi); *Thermochemical Surface Engineering of Steels* (Mittemeijer & Somers, 2015: fisika/termodinamika/kinetika mendalam); *SAE AMS 2759/8A* (kendali mutu plasma/ion nitriding); *EN 10085:2001* (standar baja nitriding Cr–Mo–Al).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keterbaruan: selalu periksa revisi terbaru standar AMS/EN/ISO saat dipakai untuk audit kontrak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pakai: mulai dari *ASM Vol. 4D* untuk keputusan praktis, beralih ke *Mittemeijer & Somers* untuk derivasi kinetika/diagram Lehrer, dan gunakan *AMS 2759/8A* saat menyusun spesifikasi pesanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghadapi masalah lapisan nitriding pada baja `316L` yang mulai berkarat, rujukan tercepat adalah *ASM Handbook Vol. 4D* Bab 30–31 (*Nitriding of Stainless Steels*). Latihan: Rujukan mana yang paling tepat untuk mengecek batas komposisi kimia baja `34CrAlMo5-10`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar pustaka di luar kebutuhan inti nitriding.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup integrasi lintas buku sebelum bab refleksi akhir. Sumber: Dossett & Totten (2014); Mittemeijer & Somers (2015); AMS 2759/8A; EN 10085:2001.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan brosur promosi satu pemasok tungku tanpa membandingkannya dengan buku pegangan akademik dan standar netral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Evaluasi Akhir dan Proyek Mini Rencana Proses Nitriding</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguji kesiapan pembaca merancang satu rencana proses nitriding utuh dari pemilihan baja hingga inspeksi penerimaan serta merefleksikan keunggulan presisi termokimia suhu rendah.</p>
  <details>
  <summary><h3>A. Daftar Cek Penguasaan Enam Pilar Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat evaluasi diri cepat terhadap seluruh materi inti Buku 65.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai penguasaan sendiri pada aspek termodinamika, kinetika, baja, proses, inspeksi, dan spesifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Enam pilar: (1) struktur *compound layer* & *diffusion zone*; (2) hitung $K_N$ & hukum parabolik; (3) pilih baja (`Cr–Mo–Al`, `4140`, `H13`, `316L`); (4) bedakan gas Floe vs plasma/ASPN; (5) baca profil `HV0.5`, NHD, & *white layer* `500×`; (6) tulis *call-out* 6 elemen & antisipasi *growth*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran siap: mampu menjelaskan alasan teknis di balik setiap keputusan tanpa menebak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tinjau: tandai dua pilar yang masih paling lemah lalu baca ulang contoh terhitung pada bab terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila masih ragu mengonversi pembacaan pipet disosiasi air `y` menjadi nilai $K_N$, ulangi latihan Bab 6B dan Bab 16A. Latihan: Tulis satu kalimat ringkas yang menjelaskan perbedaan inti *diffusion zone* dan *compound layer*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sertifikasi operator tungku resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Meninjau pencapaian Bab 1–17. Sumber: Dossett & Totten (2014); Mittemeijer & Somers (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perhitungan *growth* dimensi dan pemilihan beban uji `HV0.5` saat menilai kesiapan kerja.</p>
  </details>
  <details>
  <summary><h3>B. Proyek Mini: Rencana Proses Satu Komponen Presisi</h3></summary>
  <p><strong>Catatan:</strong> Mengajak pembaca menyusun satu lembar spesifikasi dan rencana proses nitriding lengkap untuk komponen pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun rencana 1 halaman yang mencakup pemilihan baja, pra-perlakuan, proses, *masking*, *growth*, dan uji penerimaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pilihan objek: poros pompa hidrolik `Ø30 mm`, roda gigi planetary kecil `m=2 mm`, *die* ekstrusi aluminium `H13`, atau katup instrumen `316L`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Enam bagian wajib: fungsi & lingkungan kerja, mutu baja & kondisi Q&T, pilihan proses (gas vs plasma) & alasan, *call-out* gambar 6 elemen, estimasi *growth* & urutan pemesinan, serta bukti sertifikat wajib.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: ikuti urutan Bab 5F → Bab 10A → Bab 12A → Bab 14A tanpa melewati uji konsistensi material–kekerasan (Bab 14B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek pada poros pompa `34CrAlMo5-10` memilih gas nitriding Floe (karena saluran oli dalam `L/D=14`), target `NHD 0,30–0,40 mm`, *white layer* `≤6 µm`, *masking* Cu pada ulir ujung, dan `OD_pra = OD_akhir - 0,020 mm`. Latihan: Pilih satu objek dari daftar di atas dan lengkapi 6 bagian rencana prosesnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengharuskan akses fisik ke tungku nitriding industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah bacaan menjadi keterampilan rekayasa praktis siap pakai. Sumber: AMS 2759/8A; EN 10085:2001.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis spesifikasi tanpa mencantumkan skala beban `HV` atau batas ketebalan *white layer*.</p>
  </details>
  <details>
  <summary><h3>C. Rubrik Penilaian Mandiri Rencana Proses</h3></summary>
  <p><strong>Catatan:</strong> Memberikan 5 tolok ukur objektif untuk memeriksa kualitas rencana proses proyek mini maupun dokumen kerja nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menemukan cacat logika pada rencana proses sebelum dikirim ke bengkel atau vendor.</p>
  <h4>Poin bahasan</h4>
  <p>Lima tolok ukur: (1) kesesuaian material dengan target `HV`/`NHD`, (2) kejelasan jenis proses & *masking*, (3) antisipasi *stress relief* & *nitriding growth*, (4) ketepatan skala uji (`HV0.5`, bukan `HRC`), (5) kelengkapan batas *white layer* dan keamanan dasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar lulus: nol kontradiksi antara mutu baja, suhu proses, dan target sifat akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: minta rekan teknik memeriksa apakah seorang vendor luar dapat langsung mengerjakan komponen tanpa harus menelepon balik untuk bertanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rencana proses yang mencantumkan suhu nitriding `510 °C` untuk `316L` tahan karat langsung gagal di tolok ukur (1) karena melewati ambang *S-phase* `≤430 °C`. Latihan: Periksa satu dokumen kerja lama dengan 5 tolok ukur ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit mutu ISO 9001 formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas keluaran proyek Bab 18B. Sumber: AMS 2759/8A; Dossett & Totten (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai rencana proses sudah baik hanya karena terlihat panjang tanpa mengecek konsistensi angkanya.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Lima Kesalahan Paling Mahal pada Proyek Nitriding</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan lima kekeliruan yang paling sering menimbulkan scrap komponen presisi bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali dan mencegah lima kesalahan klasik dalam proyek nitriding nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Lima kesalahan: (1) menguji lapisan tipis memakai `HRC` (`150 kgf`); (2) lupa *stress relief* dan menggantung poros panjang secara salah; (3) menggerinda tebal `>0,1 mm` pasca-nitriding; (4) meminta kekerasan `1100 HV` pada baja `4140` / `1045`; (5) membiarkan sudut tajam `90°` dan *burr* tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip hemat: menghindari lima kesalahan ini pada tahap gambar kerja jauh lebih murah daripada membuang satu *batch* *dies* jadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: jadikan kelima butir ini pengingat cepat tiap kali Anda meninjau gambar komponen bernitrida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menangkap kesalahan `HRC` dan `R0,05 mm` di meja gambar sebelum baja dipotong telah menghemat waktu tunggu produksi berminggu-minggu. Latihan: Kesalahan nomor berapa yang paling sering berisiko terjadi di lingkungan bengkel atau praktikum Anda?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kegagalan akibat kebakaran atau kebocoran pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum peringatan kesalahan umum sepanjang Bab 1–17. Sumber: Dossett & Totten (2014), Vol. 4D Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira masalah kualitas nitriding selalu disebabkan kesalahan operator tungku semata.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi Akhir: Presisi Tanpa Mengorbankan Geometri</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 65 dengan kesadaran bahwa nitriding adalah contoh elegan bagaimana rekayasa permukaan suhu rendah menyatukan kekerasan ekstrem dengan kestabilan dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merangkum nilai strategis nitriding dibanding metode pengerasan permukaan lain.</p>
  <h4>Poin bahasan</h4>
  <p>Sintesis akhir: kendali kimia (`Al/Cr/Mo`, $K_N$, rasio N$_2$/H$_2$), kendali suhu feritik (`~500 °C`), dan ketelitian persiapan bengkel (*stress relief*, *chamfer*, *degreasing*, *growth*) bekerja bersama menciptakan lapisan keras hingga `~1200 HV` tanpa mengorbankan presisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan tambahan; penutup reflektif yang siap digunakan sebagai ringkasan eksekutif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penutup: simpan tabel perbandingan Gas vs Plasma (Bab 10A) dan templat *call-out* 6 elemen (Bab 14A) sebagai acuan kerja sehari-hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah *die* presisi atau poros penggerak yang keluar dari tungku plasma pada `500 °C` langsung siap dipasang setelah *lapping* tipis membuktikan bahwa pengerasan hebat tidak selalu harus melalui api membara dan celupan *quench* yang melengkungkan logam. Latihan: Tulis satu paragraf pelajaran paling penting dari Buku 65 yang ingin Anda terapkan pada desain komponen presisi berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup secara utuh Buku 65 tanpa membuka bahasan baru di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Akhir resmi Blueprint Buku 65 (Rumpun Perlakuan Panas dan Pengerasan, Cabang Material dan Metalurgi, Bidang 02 Teknik Mesin). Sumber: Dossett & Totten (2014); Mittemeijer & Somers (2015); AMS 2759/8A; EN 10085:2001.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat nitriding sekadar sebagai 'pemanasan biasa' tanpa memahami keseimbangan rapuh antara *compound layer*, *diffusion zone*, dan kekerasan inti.</p>
  </details>
</details>

