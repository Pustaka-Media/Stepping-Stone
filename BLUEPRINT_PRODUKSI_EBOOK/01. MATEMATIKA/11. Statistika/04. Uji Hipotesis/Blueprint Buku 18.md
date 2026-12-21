<h1>Interpretasi dan Pilihan Uji: nilai p, Signifikansi, dan Jebakannya</h1>

<p><strong>Posisi Seri:</strong> Statistika &amp;mdash; 04. Uji Hipotesis (Buku 18)</p>
<p><strong>Fokus Utama:</strong> Menyajikan kerangka lengkap untuk menghitung, membaca, menafsirkan, dan melaporkan nilai $p$, menghindari jebakan pengujian ganda serta salah tafsir signifikansi statistis, memilih uji yang tepat menurut tipe data, dan menutup siklus inferensi melalui rencana uji praregistrasi satu halaman.</p>
<p><strong>Prasyarat:</strong> Memahami peubah acak, sebaran normal baku $Z$, sebaran uji $t$, $\chi^2$, dan $F$, serta prinsip dasar uji hipotesis nol dan alternatif.</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa statistika, sains data, teknik, ekonomi, peneliti terapan, dan analis bisnis yang membaca maupun menyusun laporan pengujian hipotesis.</p>

<h2>Daftar Bab Buku 18</h2>
<ul>
  <li>Bab 1: Gagasan nilai p</li>
  <li>Bab 2: Menghitung nilai p satu sisi</li>
  <li>Bab 3: Menghitung nilai p dua sisi</li>
  <li>Bab 4: Membandingkan nilai p dan taraf nyata</li>
  <li>Bab 5: Tafsiran yang salah atas nilai p</li>
  <li>Bab 6: Signifikansi statistis dan kepentingan praktis</li>
  <li>Bab 7: Pengaruh ukuran contoh pada nilai p</li>
  <li>Bab 8: Masalah pengujian ganda</li>
  <li>Bab 9: Penyesuaian pada pengujian ganda</li>
  <li>Bab 10: Peta pemilihan uji</li>
  <li>Bab 11: Tabel peta uji menurut data</li>
  <li>Bab 12: Kesalahan umum penafsiran</li>
  <li>Bab 13: Latihan membaca nilai p</li>
  <li>Bab 14: Latihan memilih uji</li>
  <li>Bab 15: Soal cerita hasil uji yang dilaporkan</li>
  <li>Bab 16: Menaksir kekuatan bukti</li>
  <li>Bab 17: Nilai p dan pelaporan jujur</li>
  <li>Bab 18: Kajian kasus membaca artikel hasil uji</li>
  <li>Bab 19: Rencana uji yang ditetapkan sebelum data</li>
</ul>

<h2>Ringkasan Numerik Terverifikasi</h2>
<table>
  <thead><tr><th>Skenario Perhitungan</th><th>Parameter</th><th>Hasil Eksak</th></tr></thead>
  <tbody>
    <tr><td>Uji $Z$ satu &amp; dua sisi</td><td>$z_{\text{obs}} = 1{,}96$</td><td>$p_{\text{satu}} = 0{,}02500$; $p_{\text{dua}} = 0{,}05000$</td></tr>
    <tr><td>Uji $Z$ ekor kanan</td><td>$z_{\text{obs}} = 2{,}15$</td><td>$p_{\text{satu}} = 0{,}01578$; $p_{\text{dua}} = 0{,}03156$</td></tr>
    <tr><td>Uji $Z$ ekor kiri</td><td>$z_{\text{obs}} = -1{,}75$</td><td>$p_{\text{kiri}} = 0{,}04006$; $p_{\text{dua}} = 0{,}08012$</td></tr>
    <tr><td>Uji $t$ ($\text{df}=15$)</td><td>$t_{\text{obs}} = 2{,}20$</td><td>$p_{\text{satu}} = 0{,}02195$; $p_{\text{dua}} = 0{,}04390$</td></tr>
    <tr><td>Uji $t$ ($\text{df}=24$)</td><td>$t_{\text{obs}} = -2{,}80$</td><td>$p_{\text{kiri}} = 0{,}00496$; $p_{\text{dua}} = 0{,}00993$</td></tr>
    <tr><td>Uji $\chi^2$ dan $F$ global</td><td>$\chi^2(4)=9{,}49$; $F(2,15)=3{,}68$</td><td>$p = 0{,}04995$; $p = 0{,}05008$</td></tr>
    <tr><td>Inflasi FWER ($\alpha=0{,}05$)</td><td>$m = 5, 10, 20, 50$</td><td>$0{,}2262;\, 0{,}4013;\, 0{,}6415;\, 0{,}9231$</td></tr>
    <tr><td>Kuasa dua sampel ($d=0{,}50$)</td><td>$n = 20, 32, 64, 100$ per grup</td><td>$0{,}3526;\, 0{,}5160;\, 0{,}8074;\, 0{,}9424$</td></tr>
    <tr><td>PPV ($1-\beta=0{,}80, \alpha=0{,}05$)</td><td>prior $\pi = 0{,}05, 0{,}10, 0{,}30, 0{,}50$</td><td>$0{,}4571;\, 0{,}6400;\, 0{,}8727;\, 0{,}9412$</td></tr>
  </tbody>
</table>

<details>
<summary><h2>Bab 1: Gagasan nilai p</h2></summary>
<p><strong>Catatan:</strong> Fondasi konseptual nilai $p$ sebagai ukuran kesesuaian data terhadap hipotesis nol, bukan peluang kebenaran hipotesis.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Gagasan nilai p.</p>
<details>
<summary><h3>A. Peluang Hasil Seekstrem Ini bila Nol Benar</h3></summary>
<p><strong>Catatan:</strong> Fokus 1.1 pada Peluang Hasil Seekstrem Ini bila Nol Benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami nilai $p$ sebagai peluang ekor di bawah $H_0$ tanpa mencampurkannya dengan peluang $H_0$ benar.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari peluang hasil seekstrem ini bila nol benar dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya membahas peluang bersyarat di bawah $H_0$, belum menyentuh pembaruan posterior Bayes.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: membaca $p = 0{,}01578$ sebagai peluang $1{,}58\%$ bahwa hipotesis nol benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$p = P(T \ge t_{\text{obs}} \mid H_0)$ untuk ekor kanan; $p$ kecil menandakan ketidakcocokan data terhadap model nol (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $H_0$ dan sebaran statistik uji $T$ saat $H_0$ benar, hitung $t_{\text{obs}}$ dari data sampel, lalu evaluasi peluang memperoleh statistik minimal seekstrem $t_{\text{obs}}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk statistik baku $z_{\text{obs}} = 2{,}15$ pada uji ekor kanan, $p = P(Z \ge 2{,}15) = 0{,}01578$. Hanya $1{,}58\%$ sampel acak dari model nol yang menghasilkan $z \ge 2{,}15$. <strong>Latihan pembaca (1A):</strong> Tentukan apakah $p = 0{,}032$ pada uji ekor kanan berarti peluang $H_0$ benar sebesar $3{,}2\%$, lalu tuliskan satu kalimat interpretasi yang tepat.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas peluang bersyarat di bawah $H_0$, belum menyentuh pembaruan posterior Bayes.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar seluruh Bab 2–5 mengenai perhitungan dan penafsiran nilai $p$.</p>
<h4>Kesalahan umum</h4>
<p>Membaca $p = 0{,}01578$ sebagai peluang $1{,}58\%$ bahwa hipotesis nol benar.</p>
</details>
<details>
<summary><h3>B. Peran Asumsi Model dalam Menghitung Nilai p</h3></summary>
<p><strong>Catatan:</strong> Fokus 1.2 pada Peran Asumsi Model dalam Menghitung Nilai p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali bahwa nilai $p$ mengukur ketidakcocokan data terhadap seluruh paket asumsi model, termasuk independensi dan bentuk sebaran.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari peran asumsi model dalam menghitung nilai p dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak menurunkan uji diagnostik normalitas atau korelasi serial secara mendalam.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap nilai $p$ kecil otomatis membuktikan $H_0$ salah padahal asumsi sampel rusak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Paket model nol $M_0 = (H_0, \text{independensi}, \text{sebaran}, \text{protokol sampling})$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi empat lapisan asumsi sebelum menghitung $p$: pengacakan sampel, independensi observasi, kesesuaian bentuk sebaran, dan ketiadaan bias pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika rata-rata sampel besar berbeda dari $\mu_0$ karena duplikasi baris data, nilai $p = 0{,}001$ mencerminkan pelanggaran independensi, bukan bukti efek. <strong>Latihan pembaca (1B):</strong> Tentukan apakah $p = 0{,}032$ pada uji ekor kanan berarti peluang $H_0$ benar sebesar $3{,}2\%$, lalu tuliskan satu kalimat interpretasi yang tepat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan uji diagnostik normalitas atau korelasi serial secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan Bab 10 mengenai pemilihan uji parametrik vs nonparametrik.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai $p$ kecil otomatis membuktikan $H_0$ salah padahal asumsi sampel rusak.</p>
</details>
<details>
<summary><h3>C. Statistik Uji dan Daerah Ekor Sebaran</h3></summary>
<p><strong>Catatan:</strong> Fokus 1.3 pada Statistik Uji dan Daerah Ekor Sebaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan posisi nilai amatan $t_{\text{obs}}$ pada sumbu statistik uji terhadap luas daerah ekor sebaran nol.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari statistik uji dan daerah ekor sebaran dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: dibatasi pada sebaran kontinu univariat seperti $Z$, $t$, $\chi^2$, dan $F$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengarsir area tengah antara $-t_{\text{obs}}$ dan $+t_{\text{obs}}$ alih-alih daerah ekor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Statistik uji $T(X)$ memetakan data ke satu skalar; daerah ekor $E(t_{\text{obs}})$ memuat nilai minimal seekstrem amatan (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambar kurva sebaran nol, tandai $t_{\text{obs}}$, lalu arsir area ekor ke arah $H_1$. Luas arsiran itulah nilai $p$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebaran normal baku, $z_{\text{obs}} = 1{,}96$ tepat menyisakan luas ekor kanan $0{,}02500$ dan ekor kiri simetris $0{,}02500$. <strong>Latihan pembaca (1C):</strong> Tentukan apakah $p = 0{,}032$ pada uji ekor kanan berarti peluang $H_0$ benar sebesar $3{,}2\%$, lalu tuliskan satu kalimat interpretasi yang tepat.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada sebaran kontinu univariat seperti $Z$, $t$, $\chi^2$, dan $F$.</p>
<h4>Keterkaitan</h4>
<p>Memperluas konsep sebaran uji ke perhitungan nilai $p$ Bab 2–3.</p>
<h4>Kesalahan umum</h4>
<p>Mengarsir area tengah antara $-t_{\text{obs}}$ dan $+t_{\text{obs}}$ alih-alih daerah ekor.</p>
</details>
<details>
<summary><h3>D. Perbedaan Nilai p dengan Statistik Uji dan Nilai Kritis</h3></summary>
<p><strong>Catatan:</strong> Fokus 1.4 pada Perbedaan Nilai p dengan Statistik Uji dan Nilai Kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan ketiga besaran keputusan agar pembaca tidak menyamakan ambang $\alpha$, skor kritis $t_{\alpha}$, dan nilai $p$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perbedaan nilai p dengan statistik uji dan nilai kritis dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada ekuivalensi aljabar uji satu batas klasik.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyatakan nilai $p$ sebesar $0{,}05$ selalu identik dengan $z = 1{,}96$ tanpa memeriksa arah hipotesis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Taraf nyata $\alpha$ ditetapkan sebelum uji; nilai kritis $t_{\alpha}$ berada pada skala statistik; nilai $p$ berada pada skala peluang $[0, 1]$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan ekuivalensi ekor kanan: tolak $H_0 \iff t_{\text{obs}} \ge t_{\alpha} \iff p \le \alpha$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $z_{\text{obs}} = 2{,}15$ dan $\alpha = 0{,}05$ satu sisi ($z_{0{,}05} = 1{,}6449$), $z_{\text{obs}} \gt z_{0{,}05}$ sejalan dengan $p = 0{,}01578 \lt 0{,}05$. <strong>Latihan pembaca (1D):</strong> Tentukan apakah $p = 0{,}032$ pada uji ekor kanan berarti peluang $H_0$ benar sebesar $3{,}2\%$, lalu tuliskan satu kalimat interpretasi yang tepat.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekuivalensi aljabar uji satu batas klasik.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada Bab 4 saat membandingkan nilai $p$ dan taraf nyata.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan nilai $p$ sebesar $0{,}05$ selalu identik dengan $z = 1{,}96$ tanpa memeriksa arah hipotesis.</p>
</details>
<details>
<summary><h3>E. Membaca Nilai p pada Skala Kontinu Bukti</h3></summary>
<p><strong>Catatan:</strong> Fokus 1.5 pada Membaca Nilai p pada Skala Kontinu Bukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperlakukan nilai $p$ sebagai ukuran kontinu kekuatan ketidakcocokan, bukan sakelar biner kaku.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari membaca nilai p pada skala kontinu bukti dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak merumuskan ambang universal baru seperti $\alpha = 0{,}005$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyimpulkan studi A berhasil dan studi B gagal semata karena $0{,}049 \lt 0{,}05 \lt 0{,}051$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala kontinu $p \in (0, 1]$ tanpa jurang ajaib pada batas $0{,}05$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laporkan nilai $p$ eksak (misalnya $p = 0{,}048$ atau $p = 0{,}052$) bersama estimasi ukuran efek dan selang kepercayaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua eksperimen identik menghasilkan $p = 0{,}049$ dan $p = 0{,}051$: perbedaan $0{,}002$ pada peluang ekor tidak menunjukkan kontradiksi bukti ilmiah. <strong>Latihan pembaca (1E):</strong> Tentukan apakah $p = 0{,}032$ pada uji ekor kanan berarti peluang $H_0$ benar sebesar $3{,}2\%$, lalu tuliskan satu kalimat interpretasi yang tepat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merumuskan ambang universal baru seperti $\alpha = 0{,}005$.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi Bab 6 tentang signifikansi statistis vs kepentingan praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan studi A berhasil dan studi B gagal semata karena $0{,}049 \lt 0{,}05 \lt 0{,}051$.</p>
</details>
<details>
<summary><h3>F. Posisi Nilai p dalam Rangkaian Inferensi</h3></summary>
<p><strong>Catatan:</strong> Fokus 1.6 pada Posisi Nilai p dalam Rangkaian Inferensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menempatkan nilai $p$ berdampingan dengan selang kepercayaan dan taksiran parameter dalam pelaporan utuh.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari posisi nilai p dalam rangkaian inferensi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya menguraikan pelaporan deskriptif-inferensial klasik.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghapus selang kepercayaan dan satuan ukuran lalu hanya menampilkan $p \lt 0{,}05$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Inferensi komplementer memadukan taksiran titik $\hat{\theta}$, selang kepercayaan $(1-\alpha)$, dan nilai $p$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun laporan tiga lapis: arah dan besar efek $\hat{\theta}$, rentang ketidakpastian selang kepercayaan, serta nilai $p$ eksak untuk $H_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melaporkan kenaikan rata-rata $+4{,}2$ poin (SK $95\%$: $[0{,}8;\, 7{,}6]$; $p = 0{,}016$) jauh lebih informatif dibanding sekadar menulis signifikan. <strong>Latihan pembaca (1F):</strong> Tentukan apakah $p = 0{,}032$ pada uji ekor kanan berarti peluang $H_0$ benar sebesar $3{,}2\%$, lalu tuliskan satu kalimat interpretasi yang tepat.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menguraikan pelaporan deskriptif-inferensial klasik.</p>
<h4>Keterkaitan</h4>
<p>Jembatan menuju Bab 17 tentang pelaporan jujur dan Bab 19 praregistrasi.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus selang kepercayaan dan satuan ukuran lalu hanya menampilkan $p \lt 0{,}05$.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Menghitung nilai p satu sisi</h2></summary>
<p><strong>Catatan:</strong> Prosedur presisi menghitung nilai $p$ ekor kanan dan ekor kiri pada sebaran $Z$ dan $t$ sesuai arah hipotesis alternatif.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Menghitung nilai p satu sisi.</p>
<details>
<summary><h3>A. Perumusan Arah Hipotesis Alternatif Satu Sisi</h3></summary>
<p><strong>Catatan:</strong> Fokus 2.1 pada Perumusan Arah Hipotesis Alternatif Satu Sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kapan $H_1: \theta \gt \theta_0$ atau $H_1: \theta \lt \theta_0$ sah dipakai berdasarkan dasar substantif sebelum data dilihat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perumusan arah hipotesis alternatif satu sisi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup uji ekuivalensi dua satu sisi (TOST).</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memilih uji satu sisi sesudah melihat tanda selisih sampel agar nilai $p$ menjadi setengahnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji ekor kanan $H_1: \mu \gt \mu_0$ dan ekor kiri $H_1: \mu \lt \mu_0$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan arah uji dari pertanyaan penelitian dan konsekuensi keputusan sebelum melihat rata-rata sampel. Jika kedua arah relevan, wajib gunakan uji dua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengujian apakah masa pakai baterai baru lebih lama dari $10$ jam ($H_0: \mu \le 10$ vs $H_1: \mu \gt 10$) menggunakan ekor kanan. <strong>Latihan pembaca (2A):</strong> Pada uji $Z$ dengan $\bar{x} = 104$, $\mu_0 = 100$, $\sigma = 10$, dan $n = 25$, hitung statistik $z$ serta simpulkan apakah $H_0$ ditolak pada $\alpha = 0{,}05$ dua sisi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup uji ekuivalensi dua satu sisi (TOST).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat perhitungan ekor pada subbab B–E.</p>
<h4>Kesalahan umum</h4>
<p>Memilih uji satu sisi sesudah melihat tanda selisih sampel agar nilai $p$ menjadi setengahnya.</p>
</details>
<details>
<summary><h3>B. Perhitungan Nilai p Ekor Kanan Sebaran Z</h3></summary>
<p><strong>Catatan:</strong> Fokus 2.2 pada Perhitungan Nilai p Ekor Kanan Sebaran Z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung $p = 1 - \Phi(z_{\text{obs}})$ dengan ketelitian lima desimal dari skor $Z$ teramati.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perhitungan nilai p ekor kanan sebaran z dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: mengasumsikan simpangan baku populasi $\sigma$ diketahui atau $n$ sangat besar.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengambil nilai $\Phi(z_{\text{obs}}) = 0{,}98422$ langsung sebagai nilai $p$ ekor kanan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Phi(z) = P(Z \le z)$ adalah fungsi sebaran kumulatif normal baku (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $z_{\text{obs}} = (\bar{x} - \mu_0)/(\sigma/\sqrt{n})$, evaluasi $\Phi(z_{\text{obs}})$, lalu hitung $p = 1 - \Phi(z_{\text{obs}})$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $z_{\text{obs}} = 2{,}15$, diperoleh $\Phi(2{,}15) = 0{,}98422$, sehingga $p = 1 - 0{,}98422 = 0{,}01578$. <strong>Latihan pembaca (2B):</strong> Pada uji $Z$ dengan $\bar{x} = 104$, $\mu_0 = 100$, $\sigma = 10$, dan $n = 25$, hitung statistik $z$ serta simpulkan apakah $H_0$ ditolak pada $\alpha = 0{,}05$ dua sisi.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan simpangan baku populasi $\sigma$ diketahui atau $n$ sangat besar.</p>
<h4>Keterkaitan</h4>
<p>Sejajar dengan uji ekor kanan pada sebaran $t$ (subbab D).</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai $\Phi(z_{\text{obs}}) = 0{,}98422$ langsung sebagai nilai $p$ ekor kanan.</p>
</details>
<details>
<summary><h3>C. Perhitungan Nilai p Ekor Kiri Sebaran Z</h3></summary>
<p><strong>Catatan:</strong> Fokus 2.3 pada Perhitungan Nilai p Ekor Kiri Sebaran Z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung $p = \Phi(z_{\text{obs}})$ saat hipotesis alternatif mengarah ke nilai lebih kecil dari $\mu_0$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perhitungan nilai p ekor kiri sebaran z dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya berlaku untuk alternatif $H_1: \theta \lt \theta_0$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengurangkan $1 - 0{,}04006 = 0{,}95994$ untuk uji ekor kiri saat $z_{\text{obs}} = -1{,}75$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simetri normal baku: $\Phi(-z) = 1 - \Phi(z)$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $z_{\text{obs}}$ negatif lalu baca langsung $\Phi(z_{\text{obs}})$ sebagai luas ekor kiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $z_{\text{obs}} = -1{,}75$, nilai $p$ ekor kiri adalah $P(Z \le -1{,}75) = 0{,}04006$. <strong>Latihan pembaca (2C):</strong> Pada uji $Z$ dengan $\bar{x} = 104$, $\mu_0 = 100$, $\sigma = 10$, dan $n = 25$, hitung statistik $z$ serta simpulkan apakah $H_0$ ditolak pada $\alpha = 0{,}05$ dua sisi.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk alternatif $H_1: \theta \lt \theta_0$.</p>
<h4>Keterkaitan</h4>
<p>Dipasangkan dengan kasus uji dua sisi pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan $1 - 0{,}04006 = 0{,}95994$ untuk uji ekor kiri saat $z_{\text{obs}} = -1{,}75$.</p>
</details>
<details>
<summary><h3>D. Nilai p Satu Sisi pada Sebaran Student-t</h3></summary>
<p><strong>Catatan:</strong> Fokus 2.4 pada Nilai p Satu Sisi pada Sebaran Student-t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan ekor nilai $p$ menggunakan derajat bebas $\text{df} = n - 1$ ketika simpangan baku populasi tidak diketahui.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari nilai p satu sisi pada sebaran student-t dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: membahas uji satu sampel; sampel berpasangan menggunakan selisih $d_i$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memakai tabel $Z$ untuk $n = 16$ sehingga meremehkan tebal ekor sebaran $t$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$p = 1 - F_{t,\text{df}}(t_{\text{obs}})$ untuk ekor kanan dan $p = F_{t,\text{df}}(t_{\text{obs}})$ untuk ekor kiri (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $t_{\text{obs}} = (\bar{x} - \mu_0)/(s/\sqrt{n})$, tentukan $\text{df} = n - 1$, lalu evaluasi ekor sebaran $t$ dengan derajat bebas tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $t_{\text{obs}} = 2{,}20$ dengan $\text{df} = 15$, nilai $p$ satu sisi ekor kanan adalah $0{,}02195$. Untuk $t_{\text{obs}} = -2{,}80$ dengan $\text{df} = 24$, nilai $p$ ekor kiri adalah $0{,}00496$. <strong>Latihan pembaca (2D):</strong> Pada uji $Z$ dengan $\bar{x} = 104$, $\mu_0 = 100$, $\sigma = 10$, dan $n = 25$, hitung statistik $z$ serta simpulkan apakah $H_0$ ditolak pada $\alpha = 0{,}05$ dua sisi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas uji satu sampel; sampel berpasangan menggunakan selisih $d_i$.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan sebaran $t$ ke praktik pembacaan luaran perangkat lunak.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tabel $Z$ untuk $n = 16$ sehingga meremehkan tebal ekor sebaran $t$.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan Kesalahan Arah dan Tanda Statistik</h3></summary>
<p><strong>Catatan:</strong> Fokus 2.5 pada Pemeriksaan Kesalahan Arah dan Tanda Statistik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memvalidasi bahwa nilai $p$ yang sangat besar ($p \gt 0{,}5$) sering menandakan arah data berlawanan dengan $H_1$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pemeriksaan kesalahan arah dan tanda statistik dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: dibatasi pada uji hipotesis satu parameter skalar.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menukar arah $H_1$ setelah melihat $p = 0{,}95994$ menjadi $p = 0{,}04006$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sebaran simetris, $t_{\text{obs}} \lt 0$ pada uji ekor kanan selalu menghasilkan $p \gt 0{,}5$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek tanda $t_{\text{obs}}$ terhadap tanda ketidaksamaan pada $H_1$ sebelum menafsirkan $p$. Bila berlawanan, jangan balik $H_1$ pasca-data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji ekor kanan $H_1: \mu \gt 100$ dengan $z_{\text{obs}} = -1{,}75$, nilai $p = 1 - 0{,}04006 = 0{,}95994$; tidak ada bukti bahwa $\mu \gt 100$. <strong>Latihan pembaca (2E):</strong> Pada uji $Z$ dengan $\bar{x} = 104$, $\mu_0 = 100$, $\sigma = 10$, dan $n = 25$, hitung statistik $z$ serta simpulkan apakah $H_0$ ditolak pada $\alpha = 0{,}05$ dua sisi.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada uji hipotesis satu parameter skalar.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembaca menghadapi jebakan uji satu sisi pasca-data pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menukar arah $H_1$ setelah melihat $p = 0{,}95994$ menjadi $p = 0{,}04006$.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Menghitung nilai p dua sisi</h2></summary>
<p><strong>Catatan:</strong> Aturan penggandaan ekor simetris dan perhitungan nilai $p$ dua sisi bagi hipotesis alternatif tidak sama dengan.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Menghitung nilai p dua sisi.</p>
<details>
<summary><h3>A. Logika Ekor Ganda pada Hipotesis Tidak Sama Dengan</h3></summary>
<p><strong>Catatan:</strong> Fokus 3.1 pada Logika Ekor Ganda pada Hipotesis Tidak Sama Dengan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa $H_1: \theta \neq \theta_0$ mewajibkan penjumlahan kedua ekor ekstrem sebaran nol.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari logika ekor ganda pada hipotesis tidak sama dengan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: asumsi simetri berlaku tepat untuk $Z$ dan $t$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: melaporkan nilai $p$ satu sisi padahal rumusan masalah menanyakan perbedaan ke dua arah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$p_{\text{dua sisi}} = P(|T| \ge |t_{\text{obs}}| \mid H_0)$ untuk sebaran simetris di sekitar nol (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil nilai mutlak $|t_{\text{obs}}|$, hitung luas satu ekor $P(T \ge |t_{\text{obs}}|)$, lalu kalikan dua untuk kedua arah ekstrem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $z_{\text{obs}} = 1{,}96$, $p_{\text{dua sisi}} = 2 \times P(Z \ge 1{,}96) = 2 \times 0{,}02500 = 0{,}05000$. <strong>Latihan pembaca (3A):</strong> Hitung perubahan batas selang kepercayaan $95\%$ bila ukuran sampel naik dari $n = 25$ menjadi $n = 100$ dengan simpangan baku tetap $s = 12$.</p>
<h4>Batas Cakupan</h4>
<p>Asumsi simetri berlaku tepat untuk $Z$ dan $t$.</p>
<h4>Keterkaitan</h4>
<p>Berpasangan langsung dengan Bab 2 untuk membedakan faktor kali 2.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan nilai $p$ satu sisi padahal rumusan masalah menanyakan perbedaan ke dua arah.</p>
</details>
<details>
<summary><h3>B. Perhitungan Nilai p Dua Sisi pada Sebaran Z dan t</h3></summary>
<p><strong>Catatan:</strong> Fokus 3.2 pada Perhitungan Nilai p Dua Sisi pada Sebaran Z dan t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan rumus $2(1 - F(|t_{\text{obs}}|))$ secara konsisten untuk statistik bertanda positif maupun negatif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perhitungan nilai p dua sisi pada sebaran z dan t dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: mencakup statistik kontinu simetris.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengalikan ekor besar $0{,}98422$ dengan 2 sehingga memperoleh nilai $p$ tidak masuk akal ($1{,}96844$).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$p = 2 \cdot \min(F(t_{\text{obs}}), 1 - F(t_{\text{obs}}))$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu gunakan ekor terkecil (yang luasnya $\le 0{,}5$) lalu kalikan dua agar nilai $p$ tidak pernah melebihi $1$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $z_{\text{obs}} = 2{,}15$, $p_{\text{dua}} = 2 \times 0{,}01578 = 0{,}03156$. Untuk $t_{\text{obs}} = 2{,}20$ ($\text{df}=15$), $p_{\text{dua}} = 2 \times 0{,}02195 = 0{,}04390$. <strong>Latihan pembaca (3B):</strong> Hitung perubahan batas selang kepercayaan $95\%$ bila ukuran sampel naik dari $n = 25$ menjadi $n = 100$ dengan simpangan baku tetap $s = 12$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup statistik kontinu simetris.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan membaca keluaran uji dua sisi pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan ekor besar $0{,}98422$ dengan 2 sehingga memperoleh nilai $p$ tidak masuk akal ($1{,}96844$).</p>
</details>
<details>
<summary><h3>C. Perbandingan Nilai p Dua Sisi untuk Statistik Negatif</h3></summary>
<p><strong>Catatan:</strong> Fokus 3.3 pada Perbandingan Nilai p Dua Sisi untuk Statistik Negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan tanda negatif pada $z_{\text{obs}}$ atau $t_{\text{obs}}$ tidak mengubah rumus ekor ganda.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perbandingan nilai p dua sisi untuk statistik negatif dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berlaku pada sebaran nol yang simetris terhadap 0.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap nilai $t$ negatif selalu berarti efek tidak signifikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simetri sebaran: $P(Z \le -|z|) = P(Z \ge |z|)$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah $t_{\text{obs}}$ ke $|t_{\text{obs}}|$, cari ekor atas, dan kalikan dua; atau hitung $2 \cdot F(-|t_{\text{obs}}|)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $z_{\text{obs}} = -1{,}75$, $p_{\text{dua}} = 2 \times 0{,}04006 = 0{,}08012$. Pada $t_{\text{obs}} = -2{,}80$ ($\text{df}=24$), $p_{\text{dua}} = 2 \times 0{,}00496 = 0{,}00993$. <strong>Latihan pembaca (3C):</strong> Hitung perubahan batas selang kepercayaan $95\%$ bila ukuran sampel naik dari $n = 25$ menjadi $n = 100$ dengan simpangan baku tetap $s = 12$.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada sebaran nol yang simetris terhadap 0.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan konsistensi arah negatif dalam latihan Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai $t$ negatif selalu berarti efek tidak signifikan.</p>
</details>
<details>
<summary><h3>D. Perbedaan pada Sebaran Tak Simetris: Khi-Kuadrat dan F</h3></summary>
<p><strong>Catatan:</strong> Fokus 3.4 pada Perbedaan pada Sebaran Tak Simetris: Khi-Kuadrat dan F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa uji $\chi^2$ dan $F$ umumnya memakai ekor kanan meski hipotesisnya berbentuk perbedaan global.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perbedaan pada sebaran tak simetris: khi-kuadrat dan f dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: pengecualian uji ragam satu sampel dua sisi tetap memerlukan dua ekor terpisah.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengalikan dua nilai $p$ ekor kanan uji ANOVA atau uji kebebasan $\chi^2$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebaran $\chi^2_{\text{df}}$ dan $F_{d_1, d_2}$ bernilai tak negatif dan menceng kanan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk uji kecocokan, kebebasan tabel kontingensi, dan ANOVA, hitung $p = P(\chi^2 \ge \chi^2_{\text{obs}})$ atau $P(F \ge F_{\text{obs}})$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $\chi^2_{\text{obs}} = 9{,}49$ dengan $\text{df} = 4$, nilai $p = 0{,}04995$. Pada $F_{\text{obs}} = 3{,}68$ dengan $\text{df} = (2, 15)$, nilai $p = 0{,}05008$. <strong>Latihan pembaca (3D):</strong> Hitung perubahan batas selang kepercayaan $95\%$ bila ukuran sampel naik dari $n = 25$ menjadi $n = 100$ dengan simpangan baku tetap $s = 12$.</p>
<h4>Batas Cakupan</h4>
<p>Pengecualian uji ragam satu sampel dua sisi tetap memerlukan dua ekor terpisah.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sebaran uji ke peta pemilihan uji Bab 10–11.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan dua nilai $p$ ekor kanan uji ANOVA atau uji kebebasan $\chi^2$.</p>
</details>
<details>
<summary><h3>E. Konversi Hati-Hati antara Nilai p Satu dan Dua Sisi</h3></summary>
<p><strong>Catatan:</strong> Fokus 3.5 pada Konversi Hati-Hati antara Nilai p Satu dan Dua Sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengetahui kapan pembagian atau perkalian dua berlaku eksak dan kapan ia tidak valid.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari konversi hati-hati antara nilai p satu dan dua sisi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak berlaku untuk uji eksak diskrit asimetris.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: selalu membagi dua nilai $p$ dari laporan uji dua sisi tanpa memeriksa arah hipotesis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Relasi eksak $p_{\text{dua}} = 2 p_{\text{satu}}$ hanya berlaku bila sebaran simetris dan tanda statistik searah $H_1$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi tiga syarat sebelum mengonversi: sebaran nol simetris, parameter tunggal skalar, dan statistik amatan berada di ekor $H_1$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $z = 2{,}15$, $p_{\text{satu}} = 0{,}01578$ dan $p_{\text{dua}} = 0{,}03156 = 2 \times 0{,}01578$; tetapi jika $H_1$ ekor kiri, $p_{\text{satu}} = 0{,}98422 \neq p_{\text{dua}}/2$. <strong>Latihan pembaca (3E):</strong> Hitung perubahan batas selang kepercayaan $95\%$ bila ukuran sampel naik dari $n = 25$ menjadi $n = 100$ dengan simpangan baku tetap $s = 12$.</p>
<h4>Batas Cakupan</h4>
<p>Tidak berlaku untuk uji eksak diskrit asimetris.</p>
<h4>Keterkaitan</h4>
<p>Mencegah salah baca keluaran perangkat lunak pada Bab 15 dan 18.</p>
<h4>Kesalahan umum</h4>
<p>Selalu membagi dua nilai $p$ dari laporan uji dua sisi tanpa memeriksa arah hipotesis.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Membandingkan nilai p dan taraf nyata</h2></summary>
<p><strong>Catatan:</strong> Mekanisme keputusan formal berbasis perbandingan $p$ dengan $\alpha$, risiko galat Tipe I dan II, serta pilihan ambang kontekstual.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Membandingkan nilai p dan taraf nyata.</p>
<details>
<summary><h3>A. Aturan Keputusan Formal Tolak atau Gagal Tolak</h3></summary>
<p><strong>Catatan:</strong> Fokus 4.1 pada Aturan Keputusan Formal Tolak atau Gagal Tolak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan bahasa keputusan statistis yang tepat tanpa pernah mengklaim menerima atau membuktikan $H_0$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari aturan keputusan formal tolak atau gagal tolak dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya membahas kerangka Neyman–Pearson dasar dua keputusan.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menulis gagal tolak $H_0$ membuktikan tidak ada perbedaan sama sekali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tolak $H_0$ bila $p \le \alpha$; gagal tolak $H_0$ bila $p \gt \alpha$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan nilai $p$ terhadap $\alpha$ yang ditetapkan di muka, lalu tuliskan keputusan dalam konteks masalah beserta keterbatasan sampel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $\alpha = 0{,}05$ dan $p = 0{,}03156$ ($z = 2{,}15$ dua sisi), keputusannya tolak $H_0$; dengan $p = 0{,}08012$ ($z = -1{,}75$ dua sisi), gagal tolak $H_0$. <strong>Latihan pembaca (4A):</strong> Bandingkan keputusan statistik dan keputusan praktis jika efek $\hat{\Delta} = 0{,}8$ memiliki SK $95\%$ $[0{,}3;\, 1{,}3]$ dan ambang manfaat $\Delta_{\min} = 2{,}0$.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas kerangka Neyman–Pearson dasar dua keputusan.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada semua studi kasus Bab 13–15.</p>
<h4>Kesalahan umum</h4>
<p>Menulis gagal tolak $H_0$ membuktikan tidak ada perbedaan sama sekali.</p>
</details>
<details>
<summary><h3>B. Pemilihan Taraf Nyata Berdasarkan Biaya Galat</h3></summary>
<p><strong>Catatan:</strong> Fokus 4.2 pada Pemilihan Taraf Nyata Berdasarkan Biaya Galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan $\alpha$ secara proporsional terhadap dampak galat Tipe I (positif palsu) vs Tipe II (negatif palsu).</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pemilihan taraf nyata berdasarkan biaya galat dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak merumuskan teori keputusan Bayesian penuh dengan fungsi kerugian kontinu.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memilih $\alpha = 0{,}05$ secara refleks untuk semua bidang tanpa menimbang risiko galat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha = P(\text{tolak } H_0 \mid H_0 \text{ benar})$ dan $\beta = P(\text{gagal tolak } H_0 \mid H_1 \text{ benar})$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\alpha = 0{,}01$ saat positif palsu berbiaya fatal (misal keamanan obat), dan $\alpha = 0{,}05$ atau $0{,}10$ pada penapisan awal eksploratif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji konfirmasi keamanan struktural jembatan, memilih $\alpha = 0{,}01$ menekan laju positif palsu hingga seperlima dari $\alpha = 0{,}05$. <strong>Latihan pembaca (4B):</strong> Bandingkan keputusan statistik dan keputusan praktis jika efek $\hat{\Delta} = 0{,}8$ memiliki SK $95\%$ $[0{,}3;\, 1{,}3]$ dan ambang manfaat $\Delta_{\min} = 2{,}0$.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merumuskan teori keputusan Bayesian penuh dengan fungsi kerugian kontinu.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar keseimbangan kuasa uji pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Memilih $\alpha = 0{,}05$ secara refleks untuk semua bidang tanpa menimbang risiko galat.</p>
</details>
<details>
<summary><h3>C. Konsistensi Nilai p dengan Selang Kepercayaan</h3></summary>
<p><strong>Catatan:</strong> Fokus 4.3 pada Konsistensi Nilai p dengan Selang Kepercayaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan dualitas antara uji dua sisi taraf $\alpha$ dan selang kepercayaan $(1-\alpha)$ untuk validasi silang.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari konsistensi nilai p dengan selang kepercayaan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: dualitas eksak memerlukan rumus galat baku yang identik antara uji dan selang.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: melaporkan SK $95\%$ yang memuat $0$ sekaligus mengklaim uji dua sisi pada $\alpha = 0{,}05$ signifikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tolak $H_0: \theta = \theta_0$ pada taraf $\alpha \iff \theta_0 \notin \text{SK}_{1-\alpha}(\theta)$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah nilai nol hipotesis $\theta_0$ berada di luar selang kepercayaan $95\%$ ketika $p \lt 0{,}05$ dua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selisih rata-rata dengan SK $95\%$ $[0{,}8;\, 7{,}6]$ tidak memuat $0$, sehingga konsisten dengan $p_{\text{dua}} = 0{,}016 \lt 0{,}05$. <strong>Latihan pembaca (4C):</strong> Bandingkan keputusan statistik dan keputusan praktis jika efek $\hat{\Delta} = 0{,}8$ memiliki SK $95\%$ $[0{,}3;\, 1{,}3]$ dan ambang manfaat $\Delta_{\min} = 2{,}0$.</p>
<h4>Batas Cakupan</h4>
<p>Dualitas eksak memerlukan rumus galat baku yang identik antara uji dan selang.</p>
<h4>Keterkaitan</h4>
<p>Membantu audit artikel ilmiah pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan SK $95\%$ yang memuat $0$ sekaligus mengklaim uji dua sisi pada $\alpha = 0{,}05$ signifikan.</p>
</details>
<details>
<summary><h3>D. Menangani Kasus Batas Tepat di Sekitar Alfa</h3></summary>
<p><strong>Catatan:</strong> Fokus 4.4 pada Menangani Kasus Batas Tepat di Sekitar Alfa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun interpretasi jujur ketika nilai $p$ jatuh tepat di dekat ambang keputusan (misalnya $0{,}045$–$0{,}055$).</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menangani kasus batas tepat di sekitar alfa dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: bukan aturan matematis untuk memperluas ambang $\alpha$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memaksakan klaim kemenangan pada $p = 0{,}04995$ lalu menolak temuan serupa pada $p = 0{,}05008$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah abu-abu bukti menuntut pelaporan ketidakpastian alih-alih kepastian biner (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat $p \approx \alpha$, laporkan angka eksak, bandingkan besar efek terhadap ambang praktis, dan rekomendasikan replikasi berkuasa lebih tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Nilai $\chi^2_{\text{obs}} = 9{,}49$ ($\text{df}=4$) menghasilkan $p = 0{,}04995$, sedangkan $F_{\text{obs}} = 3{,}68$ ($\text{df}=2,15$) menghasilkan $p = 0{,}05008$: kekuatan bukti keduanya praktis setara. <strong>Latihan pembaca (4D):</strong> Bandingkan keputusan statistik dan keputusan praktis jika efek $\hat{\Delta} = 0{,}8$ memiliki SK $95\%$ $[0{,}3;\, 1{,}3]$ dan ambang manfaat $\Delta_{\min} = 2{,}0$.</p>
<h4>Batas Cakupan</h4>
<p>Bukan aturan matematis untuk memperluas ambang $\alpha$.</p>
<h4>Keterkaitan</h4>
<p>Mengurangi jebakan dikotomi kaku yang dibahas Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan klaim kemenangan pada $p = 0{,}04995$ lalu menolak temuan serupa pada $p = 0{,}05008$.</p>
</details>
<details>
<summary><h3>E. Mengapa Nilai p Kecil Bukan Ukuran Kekuatan Efek</h3></summary>
<p><strong>Catatan:</strong> Fokus 4.5 pada Mengapa Nilai p Kecil Bukan Ukuran Kekuatan Efek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan ambang keputusan statistis dari besaran parameter substantif di dunia nyata.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mengapa nilai p kecil bukan ukuran kekuatan efek dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: pengukuran lengkap efek dibahas lebih dalam pada Bab 6 dan Bab 7.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menulis temuan sangat kuat karena $p \lt 0{,}001$ tanpa menyebutkan besar perubahannya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai $p$ merupakan fungsi gabungan dari ukuran efek, variabilitas, dan ukuran sampel $n$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu dampingi $p$ dengan metrik ukuran efek bebas-skala (misalnya Cohen's $d$) atau selisih dalam satuan asli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Efek kecil $d = 0{,}10$ pada $n = 10.000$ menghasilkan $z = 10{,}000$ dan $p \approx 0$, meski besar perubahan nyatanya sangat tipis. <strong>Latihan pembaca (4E):</strong> Bandingkan keputusan statistik dan keputusan praktis jika efek $\hat{\Delta} = 0{,}8$ memiliki SK $95\%$ $[0{,}3;\, 1{,}3]$ dan ambang manfaat $\Delta_{\min} = 2{,}0$.</p>
<h4>Batas Cakupan</h4>
<p>Pengukuran lengkap efek dibahas lebih dalam pada Bab 6 dan Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Mengantar transisi dari keputusan teknis menuju makna praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menulis temuan sangat kuat karena $p \lt 0{,}001$ tanpa menyebutkan besar perubahannya.</p>
</details>
<details>
<summary><h3>F. Daftar Periksa Keputusan Sebelum Mengumumkan Hasil</h3></summary>
<p><strong>Catatan:</strong> Fokus 4.6 pada Daftar Periksa Keputusan Sebelum Mengumumkan Hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan protokol ringkas lima titik verifikasi sebelum menarik kesimpulan dari perbandingan $p$ dan $\alpha$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari daftar periksa keputusan sebelum mengumumkan hasil dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berlaku untuk analisis konfirmatori standar.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: langsung mengambil keputusan hanya dari simbol bintang signifikansi (<code>*</code>, <code>**</code>, <code>***</code>).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Protokol pra-keputusan mencakup arah uji, $\alpha$ awal, asumsi model, $p$ eksak, dan satuan efek (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Centang kelima item secara berurutan; apabila ada satu yang gagal (misal arah tidak ditetapkan di muka), beri catatan keterbatasan eksplisit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan yang menulis uji dua sisi, $\alpha = 0{,}05$, $t(15)=2{,}20$, $p = 0{,}0439$, selisih $+2{,}4$ unit memenuhi seluruh daftar periksa. <strong>Latihan pembaca (4F):</strong> Bandingkan keputusan statistik dan keputusan praktis jika efek $\hat{\Delta} = 0{,}8$ memiliki SK $95\%$ $[0{,}3;\, 1{,}3]$ dan ambang manfaat $\Delta_{\min} = 2{,}0$.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk analisis konfirmatori standar.</p>
<h4>Keterkaitan</h4>
<p>Terhubung ke rencana satu halaman Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengambil keputusan hanya dari simbol bintang signifikansi (<code>*</code>, <code>**</code>, <code>***</code>).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Tafsiran yang salah atas nilai p</h2></summary>
<p><strong>Catatan:</strong> Membongkar lima miskonsepsi paling umum tentang nilai $p$ yang berulang kali muncul dalam riset dan laporan bisnis.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Tafsiran yang salah atas nilai p.</p>
<details>
<summary><h3>A. Miskonsepsi Nilai p sebagai Peluang Hipotesis Nol Benar</h3></summary>
<p><strong>Catatan:</strong> Fokus 5.1 pada Miskonsepsi Nilai p sebagai Peluang Hipotesis Nol Benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Meluruskan kekeliruan pembalikan syarat antara $P(\text{data} \mid H_0)$ dan $P(H_0 \mid \text{data})$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari miskonsepsi nilai p sebagai peluang hipotesis nol benar dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: menggunakan ilustrasi biner sederhana Bayes.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyimpulkan $p = 0{,}05$ berarti hanya ada peluang $5\%$ bahwa hasil tersebut adalah kebetulan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kekeliruan jaksa: $P(E \mid H_0) \neq P(H_0 \mid E)$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan teorema Bayes untuk menunjukkan bahwa $P(H_0 \mid E)$ bergantung pada peluang awal $P(H_0)$ dan kuasa uji $1-\beta$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan peluang awal efek benar $10\%$, kuasa $80\%$, dan $\alpha = 5\%$, nilai prediksi positif $\text{PPV} = (0{,}80 \times 0{,}10)/(0{,}80 \times 0{,}10 + 0{,}05 \times 0{,}90) = 0{,}6400$. Peluang positif palsu mencapai $36{,}00\%$, bukan $5\%$. <strong>Latihan pembaca (5A):</strong> Jika tim melakukan $m = 10$ uji bebas pada $\alpha = 0{,}05$ saat semua $H_0$ benar, hitung peluang sedikitnya satu temuan positif palsu $1 - (1 - 0{,}05)^{10}$.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan ilustrasi biner sederhana Bayes.</p>
<h4>Keterkaitan</h4>
<p>Berlanjut pada analisis kekuatan bukti Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan $p = 0{,}05$ berarti hanya ada peluang $5\%$ bahwa hasil tersebut adalah kebetulan.</p>
</details>
<details>
<summary><h3>B. Miskonsepsi Nilai p Besar sebagai Bukti Nol Benar</h3></summary>
<p><strong>Catatan:</strong> Fokus 5.2 pada Miskonsepsi Nilai p Besar sebagai Bukti Nol Benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip ketiadaan bukti tidak sama dengan bukti ketiadaan saat ukuran sampel kecil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari miskonsepsi nilai p besar sebagai bukti nol benar dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: pembuktian kesetaraan memerlukan uji ekuivalensi formal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengklaim obat A tidak berbeda dari plasebo hanya karena $p = 0{,}21$ pada sampel kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gagal tolak $H_0$ dapat terjadi karena efek nol maupun karena kuasa uji rendah (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa lebar selang kepercayaan dan kuasa uji terhadap efek minimum bermakna sebelum menafsirkan $p \gt 0{,}05$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji dua sampel $n = 20$ per kelompok dan efek $d = 0{,}50$, kuasa uji hanya $0{,}3526$; hampir dua pertiga studi semacam ini gagal menolak $H_0$ meski efek nyata ada. <strong>Latihan pembaca (5B):</strong> Jika tim melakukan $m = 10$ uji bebas pada $\alpha = 0{,}05$ saat semua $H_0$ benar, hitung peluang sedikitnya satu temuan positif palsu $1 - (1 - 0{,}05)^{10}$.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian kesetaraan memerlukan uji ekuivalensi formal.</p>
<h4>Keterkaitan</h4>
<p>Mempersiapkan bahasan kuasa uji di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim obat A tidak berbeda dari plasebo hanya karena $p = 0{,}21$ pada sampel kecil.</p>
</details>
<details>
<summary><h3>C. Miskonsepsi Nilai p sebagai Peluang Replikasi Berhasil</h3></summary>
<p><strong>Catatan:</strong> Fokus 5.3 pada Miskonsepsi Nilai p sebagai Peluang Replikasi Berhasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoreksi anggapan bahwa $p = 0{,}05$ menjamin $95\%$ peluang studi ulang akan kembali signifikan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari miskonsepsi nilai p sebagai peluang replikasi berhasil dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: ilustrasi konseptual tanpa penurunan integral prediktif penuh.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menjanjikan kepada pemangku kepentingan bahwa hasil $p = 0{,}01$ pasti terulang $99\%$ kali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di bawah efek sejati tepat pada ambang kuasa $50\%$, replikasi berikutnya hanya signifikan sekitar $50\%$ waktu (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bedakan peluang ekor satu sampel dari sebaran acak nilai $p$ pada banyak replikasi independen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika efek sebenarnya sesuai nilai amatan saat $p = 0{,}05$, kuasa studi ulang dengan ukuran sampel sama hanya berkisar $50\%$, jauh dari $95\%$. <strong>Latihan pembaca (5C):</strong> Jika tim melakukan $m = 10$ uji bebas pada $\alpha = 0{,}05$ saat semua $H_0$ benar, hitung peluang sedikitnya satu temuan positif palsu $1 - (1 - 0{,}05)^{10}$.</p>
<h4>Batas Cakupan</h4>
<p>Ilustrasi konseptual tanpa penurunan integral prediktif penuh.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan pentingnya replikasi pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menjanjikan kepada pemangku kepentingan bahwa hasil $p = 0{,}01$ pasti terulang $99\%$ kali.</p>
</details>
<details>
<summary><h3>D. Miskonsepsi Taraf 0,05 sebagai Jaminan Kebenaran Ilmiah</h3></summary>
<p><strong>Catatan:</strong> Fokus 5.4 pada Miskonsepsi Taraf 0,05 sebagai Jaminan Kebenaran Ilmiah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengingatkan bahwa ambang $0{,}05$ hanyalah konvensi historis yang memerlukan konteks desain dan teori.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari miskonsepsi taraf 0,05 sebagai jaminan kebenaran ilmiah dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak merinci metode koreksi bias kausal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memperlakukan label terbukti secara statistis sebagai stempel kebenaran mutlak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai $p$ tidak mengukur kualitas desain eksperimen, validitas eksternal, atau kepentingan ilmiah (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinjau bias seleksi, pengacakan, ukuran efek, dan bukti independen selain angka $p$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah survei bias dengan $p = 0{,}0001$ tetap menghasilkan kesimpulan keliru karena galat sistematik tidak diukur oleh nilai $p$. <strong>Latihan pembaca (5D):</strong> Jika tim melakukan $m = 10$ uji bebas pada $\alpha = 0{,}05$ saat semua $H_0$ benar, hitung peluang sedikitnya satu temuan positif palsu $1 - (1 - 0{,}05)^{10}$.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci metode koreksi bias kausal.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan Bab 12 tentang jebakan mengejar $p$ kecil.</p>
<h4>Kesalahan umum</h4>
<p>Memperlakukan label terbukti secara statistis sebagai stempel kebenaran mutlak.</p>
</details>
<details>
<summary><h3>E. Cara Menulis Kalimat Penafsiran Nilai p yang Aman</h3></summary>
<p><strong>Catatan:</strong> Fokus 5.5 pada Cara Menulis Kalimat Penafsiran Nilai p yang Aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan formulasi baku Bahasa Indonesia yang akurat untuk laporan teknis maupun eksekutif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari cara menulis kalimat penafsiran nilai p yang aman dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada ketepatan kalimat inferensial.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menggunakan istilah ambigu seperti margin kesalahan hipotesis sebesar $2{,}6\%$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Formulasi baku: jika hipotesis nol dan asumsi model benar, peluang mengamati statistik minimal seekstrem $t_{\text{obs}}$ adalah $p$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti kalimat terlarang (probabilitas kebetulan adalah $p$) dengan kalimat bersyarat berbasis model dan sertakan ukuran efek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh tepat: selisih rata-rata sebesar $+3{,}2$ poin (SK $95\%$: $[0{,}4;\, 6{,}0]$; $p = 0{,}026$) menunjukkan ketidakcocokan sedang terhadap hipotesis nol tanpa perbedaan. <strong>Latihan pembaca (5E):</strong> Jika tim melakukan $m = 10$ uji bebas pada $\alpha = 0{,}05$ saat semua $H_0$ benar, hitung peluang sedikitnya satu temuan positif palsu $1 - (1 - 0{,}05)^{10}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ketepatan kalimat inferensial.</p>
<h4>Keterkaitan</h4>
<p>Dipakai ulang pada Bab 15 dan 18 saat menilai laporan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan istilah ambigu seperti margin kesalahan hipotesis sebesar $2{,}6\%$.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Signifikansi statistis dan kepentingan praktis</h2></summary>
<p><strong>Catatan:</strong> Membedakan perbedaan yang terdeteksi secara statistis dari perbedaan yang benar-benar bernilai secara ekonomis, klinis, atau operasional.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Signifikansi statistis dan kepentingan praktis.</p>
<details>
<summary><h3>A. Memisahkan Deteksi Statistis dari Manfaat Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus 6.1 pada Memisahkan Deteksi Statistis dari Manfaat Nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengajarkan kerangka evaluasi dua sumbu: bukti statistis ($p$) vs magnitudo dampak praktis.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari memisahkan deteksi statistis dari manfaat nyata dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: nilai $\Delta_{\min}$ bersifat domain-spesifik dan tidak ditetapkan oleh rumus statistika.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: meluncurkan perubahan sistem mahal hanya karena $p \lt 0{,}05$ padahal manfaatnya tak terasa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambang kepentingan praktis minimum $\Delta_{\min}$ ditentukan oleh domain masalah sebelum analisis (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Plot estimasi titik dan SK $95\%$ terhadap garis $0$ (nol statistis) dan garis $\Delta_{\min}$ (nol praktis).</p>
<h4>Contoh &amp; latihan</h4>
<p>Peningkatan skor kepuasan sebesar $+0{,}1$ skala $10$ dengan $p = 0{,}001$ signifikan secara statistis namun berada jauh di bawah $\Delta_{\min} = 0{,}5$. <strong>Latihan pembaca (6A):</strong> Bandingkan $p = 0{,}048$ dan $p = 0{,}052$ ketika ambang $\alpha = 0{,}05$ diterapkan secara kaku, lalu jelaskan mengapa pelaporan angka eksak lebih informatif.</p>
<h4>Batas Cakupan</h4>
<p>Nilai $\Delta_{\min}$ bersifat domain-spesifik dan tidak ditetapkan oleh rumus statistika.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan efek ukuran sampel pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Meluncurkan perubahan sistem mahal hanya karena $p \lt 0{,}05$ padahal manfaatnya tak terasa.</p>
</details>
<details>
<summary><h3>B. Ukuran Efek Baku Cohen's d dan Korelasi</h3></summary>
<p><strong>Catatan:</strong> Fokus 6.2 pada Ukuran Efek Baku Cohen's d dan Korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung ukuran efek bebas-satuan agar hasil antarstudi dapat dibandingkan secara adil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari ukuran efek baku cohen's d dan korelasi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya memperkenalkan metrik dasar $d$ dan perbandingan proporsi.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap nilai $t$ atau $z$ besar selalu berarti Cohen's $d$ besar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$d = (\bar{x}_1 - \bar{x}_2)/s_p$ mengukur selisih rata-rata dalam satuan simpangan baku (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung simpangan baku gabungan $s_p$, bagi selisih rata-rata oleh $s_p$, lalu laporkan bersama selang kepercayaannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selisih $0{,}5$ unit dengan simpangan baku $\sigma = 5$ menghasilkan $d = 0{,}5/5 = 0{,}10$ (efek sangat kecil), terlepas dari seberapa besar $n$. <strong>Latihan pembaca (6B):</strong> Bandingkan $p = 0{,}048$ dan $p = 0{,}052$ ketika ambang $\alpha = 0{,}05$ diterapkan secara kaku, lalu jelaskan mengapa pelaporan angka eksak lebih informatif.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memperkenalkan metrik dasar $d$ dan perbandingan proporsi.</p>
<h4>Keterkaitan</h4>
<p>Digunakan untuk menghitung kuasa uji pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai $t$ atau $z$ besar selalu berarti Cohen's $d$ besar.</p>
</details>
<details>
<summary><h3>C. Empat Kuadran Keputusan Praktis vs Statistis</h3></summary>
<p><strong>Catatan:</strong> Fokus 6.3 pada Empat Kuadran Keputusan Praktis vs Statistis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan temuan ke dalam empat skenario kombinasi signifikan/tidak signifikan dan penting/tidak penting.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari empat kuadran keputusan praktis vs statistis dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: alat bantu klasifikasi keputusan, bukan pengganti analisis biaya-manfaat.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghentikan proyek bernilai tinggi hanya karena jatuh pada kuadran tiga akibat sampel terlalu kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat kuadran: signifikan penting, signifikan sepele, tak signifikan potensi penting, dan tak signifikan sepele (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Posisikan setiap temuan uji pada salah satu kuadran memakai nilai $p$ dan perbandingan SK $95\%$ terhadap $\Delta_{\min}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Temuan dengan selisih besar namun SK $95\%$ $[-1;\, 12]$ dan $p = 0{,}09$ masuk kuadran ketiga, sehingga layak diteliti ulang dengan sampel lebih besar. <strong>Latihan pembaca (6C):</strong> Bandingkan $p = 0{,}048$ dan $p = 0{,}052$ ketika ambang $\alpha = 0{,}05$ diterapkan secara kaku, lalu jelaskan mengapa pelaporan angka eksak lebih informatif.</p>
<h4>Batas Cakupan</h4>
<p>Alat bantu klasifikasi keputusan, bukan pengganti analisis biaya-manfaat.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pedoman pada latihan soal cerita Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan proyek bernilai tinggi hanya karena jatuh pada kuadran tiga akibat sampel terlalu kecil.</p>
</details>
<details>
<summary><h3>D. Analisis Biaya dan Risiko Penerapan Hasil</h3></summary>
<p><strong>Catatan:</strong> Fokus 6.4 pada Analisis Biaya dan Risiko Penerapan Hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan selisih parameter teramati terhadap biaya implementasi dan potensi dampak negatif sampingan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari analisis biaya dan risiko penerapan hasil dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup pemodelan NPV diskonto multi-tahun.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menggunakan estimasi titik optimis tanpa mengecek batas bawah SK $95\%$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Manfaat bersih ekspektasian $= \text{manfaat}(\hat{\Delta}) - \text{biaya implementasi}$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan batas bawah selang kepercayaan manfaat terhadap biaya tetap agar keputusan tetap tahan uji skenario pesimis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika konversi situs naik $+0{,}05\%$ ($p = 0{,}002$) namun biaya pengembangan melampaui pendapatan tambahan dalam $2$ tahun, perubahan tidak layak dilaksanakan. <strong>Latihan pembaca (6D):</strong> Bandingkan $p = 0{,}048$ dan $p = 0{,}052$ ketika ambang $\alpha = 0{,}05$ diterapkan secara kaku, lalu jelaskan mengapa pelaporan angka eksak lebih informatif.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup pemodelan NPV diskonto multi-tahun.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani statistika inferensial ke pengambilan keputusan manajerial.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan estimasi titik optimis tanpa mengecek batas bawah SK $95\%$.</p>
</details>
<details>
<summary><h3>E. Menyajikan Temuan Secara Seimbang bagi Non-Statistikawan</h3></summary>
<p><strong>Catatan:</strong> Fokus 6.5 pada Menyajikan Temuan Secara Seimbang bagi Non-Statistikawan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan istilah statistis dan nilai $p$ ke bahasa keputusan yang mudah dipahami pembaca awam.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyajikan temuan secara seimbang bagi non-statistikawan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: dibatasi pada pelaporan ringkas satu indikator.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyembunyikan nilai selisih di balik jargon signifikan secara statistis pada taraf $1\%$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komunikasi utuh: satuan asli, selang kepercayaan, $p$ eksak, dan dampak praktis (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kalimat utama berbasis manfaat nyata terlebih dahulu, lalu lampirkan statistik pendukung di dalam kurung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Waktu tunggu turun rata-rata $3{,}4$ menit per pelanggan (SK $95\%$: $1{,}2$ hingga $5{,}6$ menit; $p = 0{,}004$), melampaui target penghematan minimum $2$ menit. <strong>Latihan pembaca (6E):</strong> Bandingkan $p = 0{,}048$ dan $p = 0{,}052$ ketika ambang $\alpha = 0{,}05$ diterapkan secara kaku, lalu jelaskan mengapa pelaporan angka eksak lebih informatif.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada pelaporan ringkas satu indikator.</p>
<h4>Keterkaitan</h4>
<p>Terhubung ke prinsip transparansi Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menyembunyikan nilai selisih di balik jargon signifikan secara statistis pada taraf $1\%$.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pengaruh ukuran contoh pada nilai p</h2></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana ukuran sampel $n$ mempersempit galat baku dan mendorong nilai $p$ menuju nol meski efek sejati sangat kecil.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Pengaruh ukuran contoh pada nilai p.</p>
<details>
<summary><h3>A. Mekanisme Penyusutan Galat Baku oleh Akar n</h3></summary>
<p><strong>Catatan:</strong> Fokus 7.1 pada Mekanisme Penyusutan Galat Baku oleh Akar n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara matematis mengapa memperbesar $n$ empat kali lipat menggandakan statistik uji $z$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mekanisme penyusutan galat baku oleh akar n dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berlaku pada sampel acak sederhana independen.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengira menggandakan sampel akan menggandakan statistik $z$ (padahal hanya faktor $\sqrt{2}$).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\text{SE} = \sigma / \sqrt{n}$, sehingga $z = (\bar{x} - \mu_0)\sqrt{n}/\sigma$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\text{SE}$ untuk beberapa nilai $n$ pada efek sejati konstan dan amati laju pertumbuhan $|z| \propto \sqrt{n}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk efek sejati tetap $\Delta = 0{,}5$ dan $\sigma = 5$: saat $n=25$, $\text{SE}=1{,}0000$; saat $n=100$, $\text{SE}=0{,}5000$; saat $n=400$, $\text{SE}=0{,}2500$. <strong>Latihan pembaca (7A):</strong> Hitung ukuran sampel per kelompok pendekatan normal untuk $\alpha = 0{,}05$ dua sisi, kuasa $0{,}80$ ($z_{\alpha/2}+z_\beta \approx 2{,}80$), dan efek baku $d = 0{,}60$ lalu bulatkan ke atas.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada sampel acak sederhana independen.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan fenomena data besar pada subbab B dan C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menggandakan sampel akan menggandakan statistik $z$ (padahal hanya faktor $\sqrt{2}$).</p>
</details>
<details>
<summary><h3>B. Efek Trivial yang Menjadi Signifikan pada Sampel Besar</h3></summary>
<p><strong>Catatan:</strong> Fokus 7.2 pada Efek Trivial yang Menjadi Signifikan pada Sampel Besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan lewat komputasi bahwa efek $d = 0{,}10$ berubah dari tak signifikan menjadi ekstrem signifikan seiring naiknya $n$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari efek trivial yang menjadi signifikan pada sampel besar dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: mengasumsikan simpangan baku $\sigma = 5$ tetap.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menafsirkan penurunan $p$ dari $0{,}31731$ ke $0{,}04550$ sebagai membesarnya efek padahal efeknya tetap $0{,}5$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $d = 0{,}10$ tetap, $z = 0{,}10\sqrt{n}$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi $p_{\text{dua}} = 2(1 - \Phi(0{,}10\sqrt{n}))$ pada $n = 25, 100, 400, 1.600, 10.000$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Nilai eksak: $n=25 \Rightarrow z=0{,}500, p=0{,}61708$; $n=100 \Rightarrow z=1{,}000, p=0{,}31731$; $n=400 \Rightarrow z=2{,}000, p=0{,}04550$; $n=1.600 \Rightarrow z=4{,}000, p=6{,}33\times 10^{-5}$; $n=10.000 \Rightarrow z=10{,}000, p \approx 0$. <strong>Latihan pembaca (7B):</strong> Hitung ukuran sampel per kelompok pendekatan normal untuk $\alpha = 0{,}05$ dua sisi, kuasa $0{,}80$ ($z_{\alpha/2}+z_\beta \approx 2{,}80$), dan efek baku $d = 0{,}60$ lalu bulatkan ke atas.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan simpangan baku $\sigma = 5$ tetap.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bukti utama argumen Bab 6 tentang jebakan sampel besar.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan penurunan $p$ dari $0{,}31731$ ke $0{,}04550$ sebagai membesarnya efek padahal efeknya tetap $0{,}5$.</p>
</details>
<details>
<summary><h3>C. Efek Penting yang Terlewatkan pada Sampel Kecil</h3></summary>
<p><strong>Catatan:</strong> Fokus 7.3 pada Efek Penting yang Terlewatkan pada Sampel Kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan risiko sebaliknya: galat baku yang lebar membuat efek besar gagal menembus batas $\alpha = 0{,}05$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari efek penting yang terlewatkan pada sampel kecil dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak menurunkan rumus ukuran sampel blok acak.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap sampel kecil $n = 15$ sudah memadai untuk membantah efek sedang $d = 0{,}5$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sampel kecil menekan kuasa uji $1 - \beta$ dan memperlebar SK $95\%$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan lebar selang kepercayaan $2 \times t_{\alpha/2} \times s/\sqrt{n}$ terhadap $\Delta_{\min}$ saat menilai hasil sampel kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji dua sampel $d = 0{,}50$ dengan $n = 20$ per kelompok, kuasa uji hanya $0{,}3526$; baru pada $n = 64$ per kelompok kuasa melampaui $80\%$ ($0{,}8074$). <strong>Latihan pembaca (7C):</strong> Hitung ukuran sampel per kelompok pendekatan normal untuk $\alpha = 0{,}05$ dua sisi, kuasa $0{,}80$ ($z_{\alpha/2}+z_\beta \approx 2{,}80$), dan efek baku $d = 0{,}60$ lalu bulatkan ke atas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan rumus ukuran sampel blok acak.</p>
<h4>Keterkaitan</h4>
<p>Mendahului perencanaan ukuran sampel pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sampel kecil $n = 15$ sudah memadai untuk membantah efek sedang $d = 0{,}5$.</p>
</details>
<details>
<summary><h3>D. Perencanaan Ukuran Sampel Sebelum Pengumpulan Data</h3></summary>
<p><strong>Catatan:</strong> Fokus 7.4 pada Perencanaan Ukuran Sampel Sebelum Pengumpulan Data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung $n$ minimal agar uji mampu mendeteksi efek bermakna $\Delta_{\min}$ tanpa memboroskan sumber daya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perencanaan ukuran sampel sebelum pengumpulan data dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: pendekatan normal asimtotik; untuk $n$ kecil gunakan sebaran $t$ non-sentral.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengumpulkan data seadanya lalu menghentikan pengambilan sampel tepat saat $p$ menyentuh $0{,}049$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk uji dua sisi dua sampel bervarian sama: $n \approx 2((z_{\alpha/2} + z_{\beta})/d)^2$ per kelompok (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $\alpha$, kuasa $1-\beta$, dan $d = \Delta_{\min}/\sigma$, substitusi ke rumus $n$, lalu bulatkan ke atas ke bilangan bulat terdekat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $\alpha = 0{,}05$ ($z_{0{,}025}=1{,}96$), kuasa $80\%$ ($z_{0{,}20}=0{,}84$), dan $d = 0{,}50$: $n \approx 2((2{,}80)/0{,}50)^2 = 62{,}72 \to 63$ per kelompok (kuasa eksak $0{,}8013$; atau $n=64$ bila dibulatkan ke kelipatan blok genap dengan kuasa $0{,}8074$). <strong>Latihan pembaca (7D):</strong> Hitung ukuran sampel per kelompok pendekatan normal untuk $\alpha = 0{,}05$ dua sisi, kuasa $0{,}80$ ($z_{\alpha/2}+z_\beta \approx 2{,}80$), dan efek baku $d = 0{,}60$ lalu bulatkan ke atas.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan normal asimtotik; untuk $n$ kecil gunakan sebaran $t$ non-sentral.</p>
<h4>Keterkaitan</h4>
<p>Wajib dicantumkan dalam rencana satu halaman Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengumpulkan data seadanya lalu menghentikan pengambilan sampel tepat saat $p$ menyentuh $0{,}049$.</p>
</details>
<details>
<summary><h3>E. Mengapa Nilai p Tidak Dapat Dibandingkan Antarukuran Sampel</h3></summary>
<p><strong>Catatan:</strong> Fokus 7.5 pada Mengapa Nilai p Tidak Dapat Dibandingkan Antarukuran Sampel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah kesalahan membandingkan signifikansi dua studi hanya berdasarkan urutan besar kecilnya nilai $p$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mengapa nilai p tidak dapat dibandingkan antarukuran sampel dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup meta-analisis berbobot varians terbalik.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyebut Studi A memiliki efek lebih besar hanya karena $p$ Studi A lebih kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$p_1 \lt p_2$ tidak mengimplikasikan $|\hat{\Delta}_1| \gt |\hat{\Delta}_2|$ bila $n_1 \neq n_2$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan studi melalui ukuran efek baku (misal Cohen's $d$) dan lebar selang kepercayaan, bukan melalui nilai $p$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Studi A ($n=1.600$, $d=0{,}10$, $p=6{,}33\times 10^{-5}$) memiliki bukti ekor lebih kecil tetapi efek lima kali lebih kecil daripada Studi B ($n=25$, $d=0{,}50$, $p=0{,}012$). <strong>Latihan pembaca (7E):</strong> Hitung ukuran sampel per kelompok pendekatan normal untuk $\alpha = 0{,}05$ dua sisi, kuasa $0{,}80$ ($z_{\alpha/2}+z_\beta \approx 2{,}80$), dan efek baku $d = 0{,}60$ lalu bulatkan ke atas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup meta-analisis berbobot varians terbalik.</p>
<h4>Keterkaitan</h4>
<p>Digunakan kembali pada kajian artikel Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut Studi A memiliki efek lebih besar hanya karena $p$ Studi A lebih kecil.</p>
</details>
<details>
<summary><h3>F. Penanganan Data Skala Besar dan Big Data</h3></summary>
<p><strong>Catatan:</strong> Fokus 7.6 pada Penanganan Data Skala Besar dan Big Data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan strategi pelaporan uji ketika $n$ mencapai puluhan ribu hingga jutaan amatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari penanganan data skala besar dan big data dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya menggarisbawahi interpretasi praktis tanpa algoritma subsampling.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menggunakan kata sangat signifikan untuk setiap tabel analitik situs berskala jutaan baris.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada $n$ sangat besar, uji titik $H_0: \Delta = 0$ hampir selalu ditolak; gunakan batas ekuivalensi $\Delta_{\min}$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alih-alih menguji $\Delta = 0$, tampilkan selang kepercayaan berpresisi tinggi dan ukur apakah seluruh rentang melampaui $\Delta_{\min}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari $n = 100.000$ transaksi, perbedaan waktu muat $0{,}02$ detik menghasilkan $p \lt 10^{-6}$ tetapi tidak melampaui ambang praktis $0{,}25$ detik. <strong>Latihan pembaca (7F):</strong> Hitung ukuran sampel per kelompok pendekatan normal untuk $\alpha = 0{,}05$ dua sisi, kuasa $0{,}80$ ($z_{\alpha/2}+z_\beta \approx 2{,}80$), dan efek baku $d = 0{,}60$ lalu bulatkan ke atas.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menggarisbawahi interpretasi praktis tanpa algoritma subsampling.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan skala sampel sebelum masuk ke masalah pengujian ganda Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kata sangat signifikan untuk setiap tabel analitik situs berskala jutaan baris.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Masalah pengujian ganda</h2></summary>
<p><strong>Catatan:</strong> Memahami lonjakan laju positif palsu ketika banyak hipotesis diuji serentak pada satu kumpulan data tanpa koreksi.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Masalah pengujian ganda.</p>
<details>
<summary><h3>A. Inflasi Laju Galat Keluarga Uji</h3></summary>
<p><strong>Catatan:</strong> Fokus 8.1 pada Inflasi Laju Galat Keluarga Uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung peluang munculnya minimal satu positif palsu saat melakukan $m$ pengujian independen pada taraf $\alpha$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari inflasi laju galat keluarga uji dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: asumsi independensi antar-uji; korelasi positif membuat FWER aktual lebih kecil dari batas atas ini.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengira menjalankan $20$ uji terpisah masing-masing pada $\alpha = 0{,}05$ menjaga risiko global tetap $5\%$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\text{FWER} = 1 - (1 - \alpha)^m$ untuk $m$ uji independen saat seluruh $H_{0i}$ benar (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusi jumlah uji $m$ dan taraf per uji $\alpha$ ke rumus FWER untuk mengukur risiko global.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $\alpha = 0{,}05$: $m=1 \Rightarrow 0{,}0500$; $m=5 \Rightarrow 0{,}2262$; $m=10 \Rightarrow 0{,}4013$; $m=20 \Rightarrow 0{,}6415$; $m=50 \Rightarrow 0{,}9231$. <strong>Latihan pembaca (8A):</strong> Dengan $m = 6$ uji simultan, tentukan ambang Bonferroni $\alpha_{\text{Bonf}} = 0{,}05/m$ dan urutkan nilai $p$: $0{,}004;\, 0{,}012;\, 0{,}030$ terhadap prosedur Holm.</p>
<h4>Batas Cakupan</h4>
<p>Asumsi independensi antar-uji; korelasi positif membuat FWER aktual lebih kecil dari batas atas ini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar kebutuhan koreksi pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menjalankan $20$ uji terpisah masing-masing pada $\alpha = 0{,}05$ menjaga risiko global tetap $5\%$.</p>
</details>
<details>
<summary><h3>B. Contoh Nyata Perburuan Korelasi Spurious</h3></summary>
<p><strong>Catatan:</strong> Fokus 8.2 pada Contoh Nyata Perburuan Korelasi Spurious.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengilustrasikan bagaimana menguji puluhan variabel acak hampir pasti melahirkan satu temuan signifikan palsu.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari contoh nyata perburuan korelasi spurious dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup koreksi dependensi korelasi genetik/spasial.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: melaporkan lima fitur kebetulan tersebut seolah-olah merupakan temuan kausal yang terkonfirmasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ekspektasi positif palsu $E[V] = m_0 \alpha$ bila seluruh $m_0$ hipotesis nol benar (Benjamini &amp; Hochberg, 1995).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $m_0 \times \alpha$ sebelum menafsirkan beberapa hasil signifikan yang muncul dari ratusan pengujian eksploratif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika seseorang memindai $100$ fitur produk acak pada $\alpha = 0{,}05$, secara rata-rata ia akan menemukan $5$ fitur signifikan semata akibat kebetulan. <strong>Latihan pembaca (8B):</strong> Dengan $m = 6$ uji simultan, tentukan ambang Bonferroni $\alpha_{\text{Bonf}} = 0{,}05/m$ dan urutkan nilai $p$: $0{,}004;\, 0{,}012;\, 0{,}030$ terhadap prosedur Holm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup koreksi dependensi korelasi genetik/spasial.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan jebakan $p$-hacking pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan lima fitur kebetulan tersebut seolah-olah merupakan temuan kausal yang terkonfirmasi.</p>
</details>
<details>
<summary><h3>C. Pengujian Berulang pada Subkelompok dan Waktu</h3></summary>
<p><strong>Catatan:</strong> Fokus 8.3 pada Pengujian Berulang pada Subkelompok dan Waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali bentuk terselubung pengujian ganda berupa pemecahan segmen dan pemantauan data harian.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pengujian berulang pada subkelompok dan waktu dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: metode desain sekuensial penuh seperti O'Brien-Fleming tidak diturunkan di buku ini.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap uji hanya dihitung satu kali walau data diuji ulang setiap minggu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap irisan subkelompok (usia, wilayah, kanal) atau titik tinjau waktu menambah jumlah uji efektif $m$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat total kombinasi subkelompok dan frekuensi intip data dalam log eksperimen; batasi klaim konfirmatori hanya pada uji utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memantau uji A/B setiap hari selama $20$ hari pada $\alpha = 0{,}05$ menaikkan peluang positif palsu jauh melampaui $5\%$ bahkan ketika tidak ada efek sama sekali. <strong>Latihan pembaca (8C):</strong> Dengan $m = 6$ uji simultan, tentukan ambang Bonferroni $\alpha_{\text{Bonf}} = 0{,}05/m$ dan urutkan nilai $p$: $0{,}004;\, 0{,}012;\, 0{,}030$ terhadap prosedur Holm.</p>
<h4>Batas Cakupan</h4>
<p>Metode desain sekuensial penuh seperti O'Brien-Fleming tidak diturunkan di buku ini.</p>
<h4>Keterkaitan</h4>
<p>Mendasari disiplin praregistrasi pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap uji hanya dihitung satu kali walau data diuji ulang setiap minggu.</p>
</details>
<details>
<summary><h3>D. Perbedaan Pengujian Ganda dengan Uji Global ANOVA</h3></summary>
<p><strong>Catatan:</strong> Fokus 8.4 pada Perbedaan Pengujian Ganda dengan Uji Global ANOVA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa ANOVA satu arah menghindari inflasi galat awal sebelum perbandingan pasangan dilakukan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari perbedaan pengujian ganda dengan uji global anova dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: khusus untuk pembandingan rata-rata lintas kelompok independen.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: langsung melakukan seluruh uji-$t$ berpasangan antar-kelompok tanpa uji global atau koreksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji omnibus $F$ menguji $H_0: \mu_1 = \mu_2 = \dots = \mu_k$ dalam satu pengujian tunggal bertaraf $\alpha$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan uji global $F$ terlebih dahulu. Hanya lanjutkan ke uji pasca-uji berpasangan (misal Tukey HSD) apabila uji global signifikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Membandingkan $k = 5$ perlakuan dengan uji-$t$ berpasangan membutuhkan $\binom{5}{2} = 10$ uji ($\text{FWER} = 0{,}4013$), sedangkan uji $F$ global menjaga $\alpha = 0{,}05$. <strong>Latihan pembaca (8D):</strong> Dengan $m = 6$ uji simultan, tentukan ambang Bonferroni $\alpha_{\text{Bonf}} = 0{,}05/m$ dan urutkan nilai $p$: $0{,}004;\, 0{,}012;\, 0{,}030$ terhadap prosedur Holm.</p>
<h4>Batas Cakupan</h4>
<p>Khusus untuk pembandingan rata-rata lintas kelompok independen.</p>
<h4>Keterkaitan</h4>
<p>Terhubung ke tabel peta uji Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melakukan seluruh uji-$t$ berpasangan antar-kelompok tanpa uji global atau koreksi.</p>
</details>
<details>
<summary><h3>E. Menilai Risiko Pengujian Ganda dalam Laporan Riset</h3></summary>
<p><strong>Catatan:</strong> Fokus 8.5 pada Menilai Risiko Pengujian Ganda dalam Laporan Riset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaudit apakah penulis sebuah artikel telah menghitung secara jujur berapa banyak hipotesis yang sebenarnya diuji.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menilai risiko pengujian ganda dalam laporan riset dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada identifikasi audit kualitatif-kuantitatif.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menelan klaim dua metrik meningkat signifikan tanpa mengecek total metrik yang diukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio pelaporan selektif memperbesar bias publikasi bila $m$ aktual disembunyikan (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari daftar variabel sekunder, hasil eksploratif, dan perbandingan pasangan pada bagian metode untuk menaksir $m$ sesungguhnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah laporan hanya menampilkan $2$ temuan dengan $p = 0{,}03$ dan $p = 0{,}04$ dari kuesioner berisi $20$ metrik: nilai FWER sejati mendekati $0{,}6415$. <strong>Latihan pembaca (8E):</strong> Dengan $m = 6$ uji simultan, tentukan ambang Bonferroni $\alpha_{\text{Bonf}} = 0{,}05/m$ dan urutkan nilai $p$: $0{,}004;\, 0{,}012;\, 0{,}030$ terhadap prosedur Holm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada identifikasi audit kualitatif-kuantitatif.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bekal penting untuk studi kasus Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menelan klaim dua metrik meningkat signifikan tanpa mengecek total metrik yang diukur.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Penyesuaian pada pengujian ganda</h2></summary>
<p><strong>Catatan:</strong> Menerapkan koreksi Bonferroni, Holm-Bonferroni, dan Benjamini-Hochberg (FDR) dengan perhitungan angka eksak.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Penyesuaian pada pengujian ganda.</p>
<details>
<summary><h3>A. Koreksi Bonferroni dan Batas Keluarga FWER</h3></summary>
<p><strong>Catatan:</strong> Fokus 9.1 pada Koreksi Bonferroni dan Batas Keluarga FWER.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga FWER tetap $\le \alpha$ dengan membagi taraf nyata oleh jumlah uji $m$ atau mengalikan nilai $p$ dengan $m$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari koreksi bonferroni dan batas keluarga fwer dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: sangat konservatif saat $m$ besar atau antar-uji berkorelasi kuat.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menggunakan Bonferroni untuk $m = 100$ tanpa menyadari lonjakan besar galat Tipe II.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tolak $H_{0i}$ bila $p_i \le \alpha / m$, setara dengan $p_{\text{adj},i} = \min(1, m \cdot p_i) \le \alpha$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\alpha_{\text{Bonf}} = \alpha / m$ atau kalikan tiap $p_i$ dengan $m$, pangkas di $1{,}000$, lalu bandingkan ke $\alpha$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $m = 5$ dan $\alpha = 0{,}05$, ambang Bonferroni adalah $0{,}01000$. Pada $p = [0{,}008;\, 0{,}019;\, 0{,}032;\, 0{,}044;\, 0{,}210]$, nilai $p_{\text{Bonf}} = [0{,}040;\, 0{,}095;\, 0{,}160;\, 0{,}220;\, 1{,}000]$ sehingga hanya uji ke-1 yang ditolak. <strong>Latihan pembaca (9A):</strong> Untuk $m = 4$ uji dengan nilai $p$: $0{,}005;\, 0{,}018;\, 0{,}031;\, 0{,}200$ dan $q = 0{,}05$, periksa uji mana yang lolos ambang Benjamini-Hochberg $(i/4)q$.</p>
<h4>Batas Cakupan</h4>
<p>Sangat konservatif saat $m$ besar atau antar-uji berkorelasi kuat.</p>
<h4>Keterkaitan</h4>
<p>Pembanding dasar untuk metode step-down Holm pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Bonferroni untuk $m = 100$ tanpa menyadari lonjakan besar galat Tipe II.</p>
</details>
<details>
<summary><h3>B. Prosedur Berjenjang Holm-Bonferroni</h3></summary>
<p><strong>Catatan:</strong> Fokus 9.2 pada Prosedur Berjenjang Holm-Bonferroni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Meningkatkan kuasa uji dibanding Bonferroni sembari tetap mengendalikan FWER secara ketat tanpa asumsi independensi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari prosedur berjenjang holm-bonferroni dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berlaku untuk struktur korelasi sembarang antar-uji.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: melompati $i=2$ yang gagal lalu tetap menolak $i=4$ padahal prosedur Holm wajib berhenti.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Urutkan $p_{(1)} \le \dots \le p_{(m)}$; bandingkan $p_{(i)}$ terhadap $\alpha / (m - i + 1)$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari $i=1$. Tolak selama $p_{(i)} \le \alpha/(m-i+1)$; berhenti menolak pada indeks pertama yang melanggar ambang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $m=5, \alpha=0{,}05$, ambang Holm: $0{,}0100, 0{,}0125, 0{,}0167, 0{,}0250, 0{,}0500$. Untuk $p = [0{,}008;\, 0{,}019;\, 0{,}032;\, 0{,}044;\, 0{,}210]$: hanya $i=1$ ($0{,}008 \le 0{,}0100$) ditolak; berhenti di $i=2$ ($0{,}019 \gt 0{,}0125$). <strong>Latihan pembaca (9B):</strong> Untuk $m = 4$ uji dengan nilai $p$: $0{,}005;\, 0{,}018;\, 0{,}031;\, 0{,}200$ dan $q = 0{,}05$, periksa uji mana yang lolos ambang Benjamini-Hochberg $(i/4)q$.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk struktur korelasi sembarang antar-uji.</p>
<h4>Keterkaitan</h4>
<p>Selalu setara atau lebih berkuasa dibanding Bonferroni standar.</p>
<h4>Kesalahan umum</h4>
<p>Melompati $i=2$ yang gagal lalu tetap menolak $i=4$ padahal prosedur Holm wajib berhenti.</p>
</details>
<details>
<summary><h3>C. Pengendalian False Discovery Rate Benjamini-Hochberg</h3></summary>
<p><strong>Catatan:</strong> Fokus 9.3 pada Pengendalian False Discovery Rate Benjamini-Hochberg.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengendalikan proporsi harapan temuan palsu di antara semua penolakan untuk studi eksploratif berdimensi besar.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pengendalian false discovery rate benjamini-hochberg dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: asumsi independensi atau PRDS (positive regression dependency).</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap FDR $q = 0{,}05$ identik dengan FWER $5\%$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\text{FDR} = E[V / \max(R, 1)] \le q$; ambang ke-$i$ adalah $(i/m)q$ (Benjamini &amp; Hochberg, 1995).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan $p_{(1)} \le \dots \le p_{(m)}$. Cari indeks terbesar $k$ dengan $p_{(k)} \le (k/m)q$, lalu tolak $H_{0(1)}, \dots, H_{0(k)}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $m=5, q=0{,}05$, ambang BH: $0{,}0100, 0{,}0200, 0{,}0300, 0{,}0400, 0{,}0500$. Untuk $p = [0{,}008;\, 0{,}019;\, 0{,}032;\, 0{,}044;\, 0{,}210]$: $k=2$ ($0{,}019 \le 0{,}0200$), sehingga $i=1$ dan $i=2$ ditolak. <strong>Latihan pembaca (9C):</strong> Untuk $m = 4$ uji dengan nilai $p$: $0{,}005;\, 0{,}018;\, 0{,}031;\, 0{,}200$ dan $q = 0{,}05$, periksa uji mana yang lolos ambang Benjamini-Hochberg $(i/4)q$.</p>
<h4>Batas Cakupan</h4>
<p>Asumsi independensi atau PRDS (positive regression dependency).</p>
<h4>Keterkaitan</h4>
<p>Kontras penting terhadap pengendalian FWER ketat pada subbab A–B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap FDR $q = 0{,}05$ identik dengan FWER $5\%$.</p>
</details>
<details>
<summary><h3>D. Memilih antara Bonferroni, Holm, dan BH</h3></summary>
<p><strong>Catatan:</strong> Fokus 9.4 pada Memilih antara Bonferroni, Holm, dan BH.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan metode koreksi paling sesuai berdasarkan tujuan konfirmatori vs penapisan eksploratif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari memilih antara bonferroni, holm, dan bh dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup prosedur koreksi permutasi resampling.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memilih metode BH semata karena menghasilkan penolakan lebih banyak daripada Holm setelah melihat data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konfirmatori ketat memakai FWER (Holm/Bonferroni); eksploratif ratusan fitur memakai FDR (BH) (Benjamini &amp; Hochberg, 1995).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tanyakan konsekuensi satu positif palsu: bila fatal bagi keputusan final, pilih Holm; bila studi lanjut akan memvalidasi ulang, pilih BH.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $5$ luaran utama uji klinis, gunakan Holm; pada penyaringan $500$ fitur pemasaran untuk eksperimen lanjutan, gunakan BH dengan $q = 0{,}05$. <strong>Latihan pembaca (9D):</strong> Untuk $m = 4$ uji dengan nilai $p$: $0{,}005;\, 0{,}018;\, 0{,}031;\, 0{,}200$ dan $q = 0{,}05$, periksa uji mana yang lolos ambang Benjamini-Hochberg $(i/4)q$.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup prosedur koreksi permutasi resampling.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada latihan pelaporan Bab 15 dan rencana Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memilih metode BH semata karena menghasilkan penolakan lebih banyak daripada Holm setelah melihat data.</p>
</details>
<details>
<summary><h3>E. Melaporkan Nilai p Mentah dan Tersesuaikan</h3></summary>
<p><strong>Catatan:</strong> Fokus 9.5 pada Melaporkan Nilai p Mentah dan Tersesuaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga transparansi dengan menampilkan nilai $p$ awal berdampingan dengan $p$ tersesuaikan beserta jumlah uji $m$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari melaporkan nilai p mentah dan tersesuaikan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berfokus pada penyajian tabel ringkas.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menampilkan hanya nilai $p$ yang telah disesuaikan tanpa menyebut berapa banyak hipotesis $m$ yang dikoreksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transparansi koreksi mensyaratkan $m$, metode koreksi, nilai $p$ mentah, dan nilai $p$ tersesuaikan (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat tabel empat kolom: Hipotesis, $p$ mentah, Ambang/metode koreksi, dan Keputusan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menuliskan Hipotesis 2: $p_{\text{mentah}} = 0{,}019$, $p_{\text{Holm}} = 0{,}076$ (gagal tolak FWER), lolos BH pada $q = 0{,}05$ memungkinkan pembaca menilai ulang sendiri. <strong>Latihan pembaca (9E):</strong> Untuk $m = 4$ uji dengan nilai $p$: $0{,}005;\, 0{,}018;\, 0{,}031;\, 0{,}200$ dan $q = 0{,}05$, periksa uji mana yang lolos ambang Benjamini-Hochberg $(i/4)q$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penyajian tabel ringkas.</p>
<h4>Keterkaitan</h4>
<p>Bagian integral dari Bab 17 tentang pelaporan jujur.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan hanya nilai $p$ yang telah disesuaikan tanpa menyebut berapa banyak hipotesis $m$ yang dikoreksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Peta pemilihan uji</h2></summary>
<p><strong>Catatan:</strong> Membangun alur berpikir sistematis untuk memilih uji hipotesis yang tepat sebelum menyentuh perangkat lunak statistika.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Peta pemilihan uji.</p>
<details>
<summary><h3>A. Identifikasi Jenis Variabel Respons dan Prediktor</h3></summary>
<p><strong>Catatan:</strong> Fokus 10.1 pada Identifikasi Jenis Variabel Respons dan Prediktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan skala kontinu/interval, ordinal, dan kategorik nominal sebagai cabang pertama pemilihan uji.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari identifikasi jenis variabel respons dan prediktor dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup data tersensor survival atau spasial.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghitung rata-rata dan uji-$t$ pada kode kategori wilayah (1=Barat, 2=Tengah, 3=Timur).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala ukur menentukan statistik uji yang bermakna (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan mana variabel hasil (dependen) dan variabel pembanding (independen), lalu petakan jenis skala masing-masing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Membandingkan waktu pengiriman (kontinu) antar-3 kurir (kategorik) menuntut ANOVA satu arah atau Kruskal-Wallis, bukan uji kebebasan $\chi^2$. <strong>Latihan pembaca (10A):</strong> Suatu sampel berukuran $n = 12$ menunjukkan kemencengan tajam; sebutkan apakah uji $t$ baku atau uji nonparametrik peringkat yang lebih aman dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup data tersensor survival atau spasial.</p>
<h4>Keterkaitan</h4>
<p>Langkah pertama sebelum tabel lengkap Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung rata-rata dan uji-$t$ pada kode kategori wilayah (1=Barat, 2=Tengah, 3=Timur).</p>
</details>
<details>
<summary><h3>B. Membedakan Sampel Independen dan Berpasangan</h3></summary>
<p><strong>Catatan:</strong> Fokus 10.2 pada Membedakan Sampel Independen dan Berpasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah pengamatan antarkelompok berasal dari unit berbeda atau pengukuran berulang pada unit yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari membedakan sampel independen dan berpasangan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: pengukuran berulang lebih dari dua waktu memerlukan ANOVA repeated measures atau model campuran.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memakai uji independen pada data sebelum-sesudah sehingga kehilangan efisiensi korelasi antar-pengamatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Desain berpasangan memodelkan korelasi dalam-unit melalui selisih $d_i = x_{i1} - x_{i2}$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah setiap subjek muncul pada kedua kondisi (sebelum-sesudah, kiri-kanan) atau hanya satu kondisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor siswa yang sama sebelum dan sesudah pelatihan memakai uji-$t$ berpasangan, bukan uji-$t$ dua sampel independen. <strong>Latihan pembaca (10B):</strong> Suatu sampel berukuran $n = 12$ menunjukkan kemencengan tajam; sebutkan apakah uji $t$ baku atau uji nonparametrik peringkat yang lebih aman dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Pengukuran berulang lebih dari dua waktu memerlukan ANOVA repeated measures atau model campuran.</p>
<h4>Keterkaitan</h4>
<p>Memengaruhi pilihan baris pada tabel peta uji Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai uji independen pada data sebelum-sesudah sehingga kehilangan efisiensi korelasi antar-pengamatan.</p>
</details>
<details>
<summary><h3>C. Jumlah Kelompok dan Struktur Pembandingan</h3></summary>
<p><strong>Catatan:</strong> Fokus 10.3 pada Jumlah Kelompok dan Struktur Pembandingan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih antara uji satu sampel, dua kelompok, dan tiga atau lebih kelompok untuk mencegah uji ganda.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari jumlah kelompok dan struktur pembandingan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: khusus desain faktor tunggal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menjalankan serangkaian uji-$t$ untuk $4$ kelompok sekaligus tanpa uji global.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satu parameter: uji-$z$/$t$; dua kelompok: uji-$t$ dua sampel/Welch; $\ge 3$ kelompok: ANOVA $F$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung berapa banyak grup yang dibandingkan secara serentak terhadap tujuan riset utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Membandingkan konversi di $4$ variasi halaman web memakai uji kebebasan $\chi^2$ global pada tabel $4 \times 2$, bukan enam uji proporsi terpisah. <strong>Latihan pembaca (10C):</strong> Suatu sampel berukuran $n = 12$ menunjukkan kemencengan tajam; sebutkan apakah uji $t$ baku atau uji nonparametrik peringkat yang lebih aman dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Khusus desain faktor tunggal.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pencegahan inflasi FWER di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan serangkaian uji-$t$ untuk $4$ kelompok sekaligus tanpa uji global.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan Asumsi Parametrik vs Nonparametrik</h3></summary>
<p><strong>Catatan:</strong> Fokus 10.4 pada Pemeriksaan Asumsi Parametrik vs Nonparametrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kapan uji klasik ($t$, ANOVA) cukup kokoh dan kapan alternatif berbasis peringkat wajib dipertimbangkan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pemeriksaan asumsi parametrik vs nonparametrik dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak merinci metode bootstrap nonparametrik.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menolak uji-$t$ semata karena uji normalitas signifikan pada $n = 2.000$ yang sebenarnya sudah kokoh oleh CLT.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji parametrik mengasumsikan sebaran pendekatan normal dan kehomogenan ragam; nonparametrik melonggarkan asumsi bentuk sebaran (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinjau plot histogram/Q-Q, pencilan ekstrem, dan ukuran sampel $n$. Untuk dua sampel ragam tak sama, utamakan uji Welch.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data waktu tunggu menceng kanan berat dengan $n = 12$ per kelompok lebih aman diuji memakai Mann-Whitney $U$ dibanding uji-$t$ klasik. <strong>Latihan pembaca (10D):</strong> Suatu sampel berukuran $n = 12$ menunjukkan kemencengan tajam; sebutkan apakah uji $t$ baku atau uji nonparametrik peringkat yang lebih aman dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci metode bootstrap nonparametrik.</p>
<h4>Keterkaitan</h4>
<p>Menentukan jalur alternatif pada Bab 11 dan 14.</p>
<h4>Kesalahan umum</h4>
<p>Menolak uji-$t$ semata karena uji normalitas signifikan pada $n = 2.000$ yang sebenarnya sudah kokoh oleh CLT.</p>
</details>
<details>
<summary><h3>E. Tujuan Inferensi: Beda Rata-Rata, Proporsi, atau Hubungan</h3></summary>
<p><strong>Catatan:</strong> Fokus 10.5 pada Tujuan Inferensi: Beda Rata-Rata, Proporsi, atau Hubungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelaraskan pertanyaan penelitian dengan jenis hipotesis (perbandingan pusat, perbandingan sebaran, atau asosiasi).</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari tujuan inferensi: beda rata-rata, proporsi, atau hubungan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: dibatasi pada analisis bivariat dasar.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memilih uji berdasarkan kemudahan tombol perangkat lunak, bukan pertanyaan penelitian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tujuan berbeda memanggil statistik berbeda: rata-rata ($t$/$F$), proporsi ($z$/$\chi^2$), asosiasi ($r$/$\rho$/$\chi^2$) (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis ulang pertanyaan penelitian menjadi kalimat kuantitatif tunggal sebelum membuka daftar uji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pertanyaan apakah ada hubungan antara lama belajar dan nilai ujian memerlukan uji korelasi Pearson atau Spearman, bukan uji beda rata-rata. <strong>Latihan pembaca (10E):</strong> Suatu sampel berukuran $n = 12$ menunjukkan kemencengan tajam; sebutkan apakah uji $t$ baku atau uji nonparametrik peringkat yang lebih aman dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada analisis bivariat dasar.</p>
<h4>Keterkaitan</h4>
<p>Mendasari soal cerita pemilihan uji Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memilih uji berdasarkan kemudahan tombol perangkat lunak, bukan pertanyaan penelitian.</p>
</details>
<details>
<summary><h3>F. Diagram Alir Ringkas Empat Keputusan</h3></summary>
<p><strong>Catatan:</strong> Fokus 10.6 pada Diagram Alir Ringkas Empat Keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun urutan empat pertanyaan standar untuk menemukan kandidat uji dalam kurang dari satu menit.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari diagram alir ringkas empat keputusan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berlaku sebagai alat bantu pemilihan awal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: langsung memeriksa normalitas sebelum memastikan apakah variabelnya kategorik atau kontinu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur: skala data $\to$ jumlah kelompok/tujuan $\to$ independensi $\to$ asumsi model (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jawab pertanyaan 1 hingga 4 berurutan; cocokkan kombinasi jawaban dengan baris tabel peta uji Bab 11.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kontinu + 2 kelompok + independen + ragam beda $\to$ uji-$t$ Welch dua sampel independen. <strong>Latihan pembaca (10F):</strong> Suatu sampel berukuran $n = 12$ menunjukkan kemencengan tajam; sebutkan apakah uji $t$ baku atau uji nonparametrik peringkat yang lebih aman dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku sebagai alat bantu pemilihan awal.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh Bab 10 sebelum memasuki matriks rujukan Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Langsung memeriksa normalitas sebelum memastikan apakah variabelnya kategorik atau kontinu.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tabel peta uji menurut data</h2></summary>
<p><strong>Catatan:</strong> Matriks rujukan praktis yang memasangkan kombinasi jenis data, desain sampel, dan asumsi terhadap uji statistika yang sah.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Tabel peta uji menurut data.</p>
<details>
<summary><h3>A. Kolom Jenis Data dan Desain Pengamatan</h3></summary>
<p><strong>Catatan:</strong> Fokus 11.1 pada Kolom Jenis Data dan Desain Pengamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan struktur kolom identifikasi data dalam matriks pemilihan uji.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari kolom jenis data dan desain pengamatan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: belum mencakup data deret waktu berkorelasi serial.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mencampuradukkan skala ordinal berperingkat dengan skala interval bernilai eksak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kategori: kuantitatif kontinu, ordinal, kategorik nominal; desain: satu sampel, dua independen, berpasangan, $k \ge 3$ kelompok (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi tipe variabel respons dan independensi unit pengamatan untuk menemukan kelompok baris yang relevan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data kepuasan bintang 1–5 pada pelanggan yang sama sebelum-sesudah masuk kategori ordinal berpasangan. <strong>Latihan pembaca (11A):</strong> Sebuah tabel menyajikan nilai $t = 2{,}15$ ($df = 28$) tanpa menyebut arah uji; bandingkan nilai $p$ pendekatan dua sisi dengan satu sisi.</p>
<h4>Batas Cakupan</h4>
<p>Belum mencakup data deret waktu berkorelasi serial.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kunci pembacaan subbab B dan C.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan skala ordinal berperingkat dengan skala interval bernilai eksak.</p>
</details>
<details>
<summary><h3>B. Kolom Uji Parametrik dan Padanan Nonparametrik</h3></summary>
<p><strong>Catatan:</strong> Fokus 11.2 pada Kolom Uji Parametrik dan Padanan Nonparametrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan setiap uji parametrik utama berdampingan dengan padanan nonparametriknya yang sebanding.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari kolom uji parametrik dan padanan nonparametrik dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya mencakup uji klasik satu faktor.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap uji nonparametrik bebas dari seluruh asumsi (padahal tetap butuh independensi).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan inti: $t$-satu sampel vs Wilcoxon signed-rank; $t$-Welch vs Mann-Whitney $U$; $t$-berpasangan vs Wilcoxon; ANOVA vs Kruskal-Wallis (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Siapkan kedua opsi di matriks agar pergeseran ke uji peringkat dapat dilakukan mulus saat sebaran sangat menceng pada $n$ kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $k = 3$ kelompok independen kontinu: gunakan ANOVA satu arah bila asumsi terpenuhi, atau Kruskal-Wallis bila muncul pencilan berat. <strong>Latihan pembaca (11B):</strong> Sebuah tabel menyajikan nilai $t = 2{,}15$ ($df = 28$) tanpa menyebut arah uji; bandingkan nilai $p$ pendekatan dua sisi dengan satu sisi.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mencakup uji klasik satu faktor.</p>
<h4>Keterkaitan</h4>
<p>Digunakan penuh dalam latihan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap uji nonparametrik bebas dari seluruh asumsi (padahal tetap butuh independensi).</p>
</details>
<details>
<summary><h3>C. Uji Data Kategorik dan Proporsi</h3></summary>
<p><strong>Catatan:</strong> Fokus 11.3 pada Uji Data Kategorik dan Proporsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum baris peta uji khusus untuk variabel biner dan tabel kontingensi $r \times c$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari uji data kategorik dan proporsi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak membahas regresi logistik multivariat.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memaksakan pendekatan $\chi^2$ pada tabel berfrekuensi sel harapan sangat kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satu proporsi: uji-$z$ atau binomial eksak; dua proporsi: uji-$z$ dua proporsi; tabel $r \times c$: uji $\chi^2$ atau Fisher eksak (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa nilai frekuensi harapan $E_{ij}$ di tiap sel. Jika ada sel dengan $E_{ij} \lt 5$ pada tabel $2 \times 2$, gunakan uji eksak Fisher.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel $2 \times 2$ uji efektivitas brosur dengan total $n = 18$ dan sel harapan minimum $3{,}2$ wajib memakai uji eksak Fisher, bukan $\chi^2$. <strong>Latihan pembaca (11C):</strong> Sebuah tabel menyajikan nilai $t = 2{,}15$ ($df = 28$) tanpa menyebut arah uji; bandingkan nilai $p$ pendekatan dua sisi dengan satu sisi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas regresi logistik multivariat.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kategori data diskrit di samping data kontinu.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan pendekatan $\chi^2$ pada tabel berfrekuensi sel harapan sangat kecil.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan Asumsi Minimal Sebelum Menjalankan Uji</h3></summary>
<p><strong>Catatan:</strong> Fokus 11.4 pada Pemeriksaan Asumsi Minimal Sebelum Menjalankan Uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun syarat wajib minimum untuk setiap baris matriks uji sebelum nilai $p$ boleh dipercaya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pemeriksaan asumsi minimal sebelum menjalankan uji dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak menjabarkan rumus lengkap uji Levene atau Shapiro-Wilk.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengabaikan dependensi klaster (misal banyak siswa dari kelas yang sama) saat memakai uji independen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Independensi observasi adalah asumsi lintas-uji yang wajib; normalitas dan ragam sama khusus uji parametrik klasik (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa daftar syarat pada kolom kanan matriks: sampel acak, tidak ada duplikasi unit, dan nilai harapan memadai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji-$t$ dua sampel independen, utamakan varian Welch agar tidak bergantung rapuh pada asumsi ragam populasi sama persis. <strong>Latihan pembaca (11D):</strong> Sebuah tabel menyajikan nilai $t = 2{,}15$ ($df = 28$) tanpa menyebut arah uji; bandingkan nilai $p$ pendekatan dua sisi dengan satu sisi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menjabarkan rumus lengkap uji Levene atau Shapiro-Wilk.</p>
<h4>Keterkaitan</h4>
<p>Mencegah penerapan mekanis matriks tanpa nalar data.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan dependensi klaster (misal banyak siswa dari kelas yang sama) saat memakai uji independen.</p>
</details>
<details>
<summary><h3>E. Contoh Pengisian Peta Uji pada Tiga Kasus Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus 11.5 pada Contoh Pengisian Peta Uji pada Tiga Kasus Nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mempraktikkan pengisian tabel peta uji dari deskripsi masalah nyata hingga pemilihan uji final.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari contoh pengisian peta uji pada tiga kasus nyata dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: ilustrasi terfokus pada skala studi dasar.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengisi kolom uji tanpa menuliskan alasan pemilihan desain dan pemeriksaan asumsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dokumentasi pilihan uji wajib mencatat data, desain, asumsi, uji utama, dan uji cadangan (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Isi lima kolom secara eksplisit untuk setiap pertanyaan bisnis sebelum mengeksekusi analisis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kasus 1 (waktu muat, 2 versi, independen, menceng) $\to$ Mann-Whitney $U$; Kasus 2 (beli/tidak, 3 kanal, $n=600$) $\to$ $\chi^2$ kebebasan; Kasus 3 (tekanan darah pra/pasca, $n=30$) $\to$ $t$-berpasangan. <strong>Latihan pembaca (11E):</strong> Sebuah tabel menyajikan nilai $t = 2{,}15$ ($df = 28$) tanpa menyebut arah uji; bandingkan nilai $p$ pendekatan dua sisi dengan satu sisi.</p>
<h4>Batas Cakupan</h4>
<p>Ilustrasi terfokus pada skala studi dasar.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembaca menghadapi soal campuran Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi kolom uji tanpa menuliskan alasan pemilihan desain dan pemeriksaan asumsi.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum penafsiran</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi praktik riset bermasalah seperti $p$-hacking, pelaporan selektif, dan HARKing beserta cara mencegahnya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Kesalahan umum penafsiran.</p>
<details>
<summary><h3>A. Menyimpulkan Peluang Hipotesis Benar dari Nilai p</h3></summary>
<p><strong>Catatan:</strong> Fokus 12.1 pada Menyimpulkan Peluang Hipotesis Benar dari Nilai p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan ulang kekeliruan pembalikan syarat dalam konteks nyata seperti uji medis dan berita sains.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyimpulkan peluang hipotesis benar dari nilai p dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: perhitungan Bayes sederhana dua hipotesis.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memercayai klaim luar biasa hanya bermodal satu eksperimen dengan $p = 0{,}04$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat temuan palsu $\text{FPRP} = 1 - \text{PPV}$ meningkat tajam saat peluang awal hipotesis rendah (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu tanyakan peluang awal sebelum melihat data: efek spekulatif membutuhkan bukti nilai $p$ jauh lebih ketat daripada hipotesis mapan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan kuasa $80\%$ dan $\alpha = 5\%$: jika prior $0{,}50$, $\text{FPRP} = 0{,}0588$; tetapi jika prior hanya $0{,}05$, $\text{FPRP} = 0{,}5429$ (lebih dari separuh temuan signifikan palsu). <strong>Latihan pembaca (12A):</strong> Dengan prevalensi hipotesis benar $\pi = 0{,}20$, $\alpha = 0{,}05$, dan kuasa $1 - \beta = 0{,}80$, hitung peluang prediksi positif (PPV).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan Bayes sederhana dua hipotesis.</p>
<h4>Keterkaitan</h4>
<p>Memperluas diskusi Bab 5 ke skenario berita populer.</p>
<h4>Kesalahan umum</h4>
<p>Memercayai klaim luar biasa hanya bermodal satu eksperimen dengan $p = 0{,}04$.</p>
</details>
<details>
<summary><h3>B. Mengejar Nilai p Kecil (p-Hacking)</h3></summary>
<p><strong>Catatan:</strong> Fokus 12.2 pada Mengejar Nilai p Kecil (p-Hacking).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali teknik manipulasi eksploratif yang secara artifisial menekan nilai $p$ di bawah $0{,}05$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mengejar nilai p kecil (p-hacking) dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup forensik $p$-curve penuh.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyebut uji coba ulang berulang kali terhadap data yang sama sebagai optimasi pemodelan biasa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Praktik $p$-hacking mencakup menghapus pencilan selektif, mengganti kovariat, mencoba banyak transformasi, atau mengintip sampel berulang (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan analisis konfirmatori (ditetapkan di muka) dari analisis eksploratif (dilabeli jelas sebagai pembangkit hipotesis baru).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika analis mencoba $10$ kombinasi penghapusan pencilan dan transformasi log sampai salah satunya memberi $p = 0{,}038$, taraf nyata sejatinya melampaui $0{,}40$, bukan $0{,}05$. <strong>Latihan pembaca (12B):</strong> Dengan prevalensi hipotesis benar $\pi = 0{,}20$, $\alpha = 0{,}05$, dan kuasa $1 - \beta = 0{,}80$, hitung peluang prediksi positif (PPV).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup forensik $p$-curve penuh.</p>
<h4>Keterkaitan</h4>
<p>Berlawanan langsung dengan disiplin Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut uji coba ulang berulang kali terhadap data yang sama sebagai optimasi pemodelan biasa.</p>
</details>
<details>
<summary><h3>C. Melaporkan Hasil Terpilih Saja (Cherry-Picking)</h3></summary>
<p><strong>Catatan:</strong> Fokus 12.3 pada Melaporkan Hasil Terpilih Saja (Cherry-Picking).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bias akibat menyembunyikan variabel, kondisi, atau studi gagal yang menghasilkan $p \gt 0{,}05$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari melaporkan hasil terpilih saja (cherry-picking) dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak merumuskan model koreksi trim-and-fill meta-analisis.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memangkas tabel hasil menjadi hanya baris bertanda bintang sebelum presentasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bias pelaporan selektif (<em>file-drawer problem</em>) mendistorsi literatur menjadi tampak lebih konsisten positif (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tampilkan seluruh luaran utama yang direncanakan termasuk yang tak signifikan beserta taksiran dan selang kepercayaannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari $8$ cabang percobaan, hanya cabang ke-3 dengan $p = 0{,}04$ yang dipublikasikan; tujuh cabang lain dengan $p \in [0{,}15;\, 0{,}85]$ tidak pernah dicatat. <strong>Latihan pembaca (12C):</strong> Dengan prevalensi hipotesis benar $\pi = 0{,}20$, $\alpha = 0{,}05$, dan kuasa $1 - \beta = 0{,}80$, hitung peluang prediksi positif (PPV).</p>
<h4>Batas Cakupan</h4>
<p>Tidak merumuskan model koreksi trim-and-fill meta-analisis.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan etika pelaporan jujur Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memangkas tabel hasil menjadi hanya baris bertanda bintang sebelum presentasi.</p>
</details>
<details>
<summary><h3>D. Menyusun Hipotesis Setelah Hasil Diketahui (HARKing)</h3></summary>
<p><strong>Catatan:</strong> Fokus 12.4 pada Menyusun Hipotesis Setelah Hasil Diketahui (HARKing).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengungkap bahaya menampilkan pola kebetulan pasca-data seolah-olah telah diprediksi sejak awal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyusun hipotesis setelah hasil diketahui (harking) dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada integritas logika pengujian hipotesis.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap narasi yang cocok dengan data otomatis meningkatkan validitas statistisnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>HARKing menghapus batas antara eksplorasi dan konfirmasi sehingga merusak validitas nilai $p$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beri label eksplisit temuan eksploratif pasca-data dan wajibkan uji konfirmasi pada sampel baru yang independen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menemukan perbedaan tak terduga pada kelompok usia 30–34 tahun lalu menulis ulang bagian latar belakang seolah memang menargetkan kelompok itu merusak validitas $p$. <strong>Latihan pembaca (12D):</strong> Dengan prevalensi hipotesis benar $\pi = 0{,}20$, $\alpha = 0{,}05$, dan kuasa $1 - \beta = 0{,}80$, hitung peluang prediksi positif (PPV).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada integritas logika pengujian hipotesis.</p>
<h4>Keterkaitan</h4>
<p>Dipecahkan secara struktural melalui rencana satu halaman Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap narasi yang cocok dengan data otomatis meningkatkan validitas statistisnya.</p>
</details>
<details>
<summary><h3>E. Langkah Konkret Memperbaiki Analisis yang Terlanjur Bias</h3></summary>
<p><strong>Catatan:</strong> Fokus 12.5 pada Langkah Konkret Memperbaiki Analisis yang Terlanjur Bias.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberikan panduan praktis memulihkan kredibilitas temuan ketika analisis awal tidak terstruktur.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari langkah konkret memperbaiki analisis yang terlanjur bias dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak menggantikan nilai ilmiah dari praregistrasi awal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghapus jejak analisis gagal lalu mengulangi klaim konfirmatori.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mitigasi pasca-data: pelaporan transparan seluruh percobaan, analisis sensitivitas, dan validasi silang pada sampel baru (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Akui derajat kebebasan peneliti yang terpakai, tampilkan rentang nilai $p$ lintas-spesifikasi, dan replikasi pada data segar sebelum keputusan besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyajikan analisis sensitivitas yang menunjukkan apakah kesimpulan bertahan dengan dan tanpa pencilan jauh lebih jujur dibanding diam-diam membuang pencilan. <strong>Latihan pembaca (12E):</strong> Dengan prevalensi hipotesis benar $\pi = 0{,}20$, $\alpha = 0{,}05$, dan kuasa $1 - \beta = 0{,}80$, hitung peluang prediksi positif (PPV).</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan nilai ilmiah dari praregistrasi awal.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok konseptual sebelum masuk ke blok latihan Bab 13–15.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus jejak analisis gagal lalu mengulangi klaim konfirmatori.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan membaca nilai p</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan terstruktur untuk membaca, menghitung, dan menafsirkan nilai $p$ satu sisi, dua sisi, maupun kasus campuran.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Latihan membaca nilai p.</p>
<details>
<summary><h3>A. Soal Hitung Nilai p Satu Sisi</h3></summary>
<p><strong>Catatan:</strong> Fokus 13.1 pada Soal Hitung Nilai p Satu Sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih kecepatan dan ketelitian menghitung luas ekor kanan dan kiri pada sebaran $Z$ dan $t$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari soal hitung nilai p satu sisi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada ketepatan teknis ekor tunggal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: lupa menyebutkan derajat bebas saat menghitung nilai $p$ dari statistik $t$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $1 - \Phi(z)$, $\Phi(z)$, dan fungsi kumulatif sebaran $t_{\text{df}}$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan $H_0$, $H_1$, nilai statistik uji, derajat bebas (bila $t$), lalu nilai $p$ eksak dan keputusan pada $\alpha = 0{,}05$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan inti: ekor kanan $z = 1{,}96 \Rightarrow p = 0{,}02500$ (tolak); ekor kiri $z = -1{,}75 \Rightarrow p = 0{,}04006$ (tolak); ekor kanan $t(15) = 2{,}20 \Rightarrow p = 0{,}02195$ (tolak). <strong>Latihan pembaca (13A):</strong> Ubah hasil SK $95\%$ $[1{,}2;\, 6{,}8]$ dengan $\Delta_{\min} = 2{,}0$ menjadi rekomendasi operasional satu paragraf bagi manajer nonteknis.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ketepatan teknis ekor tunggal.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyebutkan derajat bebas saat menghitung nilai $p$ dari statistik $t$.</p>
</details>
<details>
<summary><h3>B. Soal Hitung Nilai p Dua Sisi</h3></summary>
<p><strong>Catatan:</strong> Fokus 13.2 pada Soal Hitung Nilai p Dua Sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memantapkan kebiasaan menggandakan luas ekor terkecil pada hipotesis alternatif tidak sama dengan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari soal hitung nilai p dua sisi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: mencakup sebaran kontinu simetris.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: hanya menghitung luas satu sisi meski soal menulis apakah berbeda dari standar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$p_{\text{dua}} = 2 \cdot \min(F(t_{\text{obs}}), 1 - F(t_{\text{obs}}))$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan pula pemeriksaan konsistensi apakah nol berada di luar selang kepercayaan $95\%$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan inti: $z = 2{,}15 \Rightarrow p = 0{,}03156$; $z = -1{,}75 \Rightarrow p = 0{,}08012$; $t(24) = -2{,}80 \Rightarrow p = 0{,}00993$. <strong>Latihan pembaca (13B):</strong> Ubah hasil SK $95\%$ $[1{,}2;\, 6{,}8]$ dengan $\Delta_{\min} = 2{,}0$ menjadi rekomendasi operasional satu paragraf bagi manajer nonteknis.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup sebaran kontinu simetris.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menghitung luas satu sisi meski soal menulis apakah berbeda dari standar.</p>
</details>
<details>
<summary><h3>C. Soal Campuran Uji Z, t, Khi-Kuadrat, dan F</h3></summary>
<p><strong>Catatan:</strong> Fokus 13.3 pada Soal Campuran Uji Z, t, Khi-Kuadrat, dan F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih fleksibilitas berpindah antar-sebaran uji tanpa salah menerapkan faktor pengali dua.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari soal campuran uji z, t, khi-kuadrat, dan f dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: membatasi pada kasus satu nilai statistik uji terberi.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengalikan dua nilai $p$ ekor kanan dari statistik $\chi^2$ atau $F$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simetris ($Z, t$) mendukung satu/dua sisi; $\chi^2$ dan $F$ umumnya memakai ekor kanan global (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi terlebih dahulu bentuk sebaran nol sebelum menentukan rumus ekor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan campuran: $z = 1{,}96$ dua sisi ($p = 0{,}05000$); $\chi^2(4) = 9{,}49$ ($p = 0{,}04995$); $F(2,15) = 3{,}68$ ($p = 0{,}05008$). <strong>Latihan pembaca (13C):</strong> Ubah hasil SK $95\%$ $[1{,}2;\, 6{,}8]$ dengan $\Delta_{\min} = 2{,}0$ menjadi rekomendasi operasional satu paragraf bagi manajer nonteknis.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pada kasus satu nilai statistik uji terberi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sebaran uji ke keputusan uji Buku 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan dua nilai $p$ ekor kanan dari statistik $\chi^2$ atau $F$.</p>
</details>
<details>
<summary><h3>D. Pembahasan Langkah demi Langkah Soal Nilai p</h3></summary>
<p><strong>Catatan:</strong> Fokus 13.4 pada Pembahasan Langkah demi Langkah Soal Nilai p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menampilkan alur penalaran lengkap dari membaca kalimat soal hingga menyusun kesimpulan yang sah.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pembahasan langkah demi langkah soal nilai p dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berisi kunci analisis lengkap.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: hanya mencocokkan angka akhir tanpa memeriksa ketepatan kalimat interpretasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Struktur solusi: hipotesis $\to$ sebaran $\to$ perhitungan $p$ $\to$ perbandingan $\alpha$ $\to$ kalimat konteks (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa tiga kesalahan klasik di setiap jawaban: tanda arah, faktor dua, dan klaim menerima $H_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $z = -1{,}75$ dua sisi, keputusan pada $\alpha = 0{,}05$ adalah gagal tolak $H_0$ ($p = 0{,}08012 \gt 0{,}05$), namun tidak boleh ditulis bukti rata-rata sama persis. <strong>Latihan pembaca (13D):</strong> Ubah hasil SK $95\%$ $[1{,}2;\, 6{,}8]$ dengan $\Delta_{\min} = 2{,}0$ menjadi rekomendasi operasional satu paragraf bagi manajer nonteknis.</p>
<h4>Batas Cakupan</h4>
<p>Berisi kunci analisis lengkap.</p>
<h4>Keterkaitan</h4>
<p>Menjadi referensi evaluasi diri untuk subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mencocokkan angka akhir tanpa memeriksa ketepatan kalimat interpretasi.</p>
</details>
<details>
<summary><h3>E. Latihan Menulis Ulang Kalimat Interpretasi</h3></summary>
<p><strong>Catatan:</strong> Fokus 13.5 pada Latihan Menulis Ulang Kalimat Interpretasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih pembaca memperbaiki pernyataan nilai $p$ yang keliru menjadi formulasi statistis yang presisi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari latihan menulis ulang kalimat interpretasi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada literasi tulis Bahasa Indonesia baku.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: masih menyelipkan kata membuktikan atau peluang nol benar dalam perbaikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Standar kalimat: bersyarat pada $H_0$ benar dan dilengkapi arah efek (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah tiga kalimat cacat menjadi kalimat bebas miskonsepsi peluang hipotesis benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Perbaiki kalimat peluang hasil ini kebetulan hanya $3{,}2\%$ menjadi jika $H_0$ benar, peluang memperoleh $|Z| \ge 2{,}15$ adalah $0{,}03156$. <strong>Latihan pembaca (13E):</strong> Ubah hasil SK $95\%$ $[1{,}2;\, 6{,}8]$ dengan $\Delta_{\min} = 2{,}0$ menjadi rekomendasi operasional satu paragraf bagi manajer nonteknis.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada literasi tulis Bahasa Indonesia baku.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Bab 5 secara aktif.</p>
<h4>Kesalahan umum</h4>
<p>Masih menyelipkan kata membuktikan atau peluang nol benar dalam perbaikan.</p>
</details>
<details>
<summary><h3>F. Audit Cepat Keputusan terhadap Taraf Nyata Beragam</h3></summary>
<p><strong>Catatan:</strong> Fokus 13.6 pada Audit Cepat Keputusan terhadap Taraf Nyata Beragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji pemahaman bagaimana perubahan $\alpha$ dari $0{,}10$ ke $0{,}05$ dan $0{,}01$ memengaruhi keputusan atas $p$ yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari audit cepat keputusan terhadap taraf nyata beragam dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mendorong pemilihan $\alpha$ pasca-data.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengubah $\alpha$ ke $0{,}10$ setelah melihat $p = 0{,}08$ demi memaksakan kesimpulan signifikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai $p$ tidak berubah saat $\alpha$ berubah; hanya ambang keputusan yang bergeser (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks keputusan untuk $\alpha \in \{0{,}10;\, 0{,}05;\, 0{,}01\}$ terhadap satu kumpulan nilai $p$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Nilai $p = 0{,}03156$ ditolak pada $\alpha = 0{,}10$ dan $0{,}05$, tetapi gagal ditolak pada $\alpha = 0{,}01$. <strong>Latihan pembaca (13F):</strong> Ubah hasil SK $95\%$ $[1{,}2;\, 6{,}8]$ dengan $\Delta_{\min} = 2{,}0$ menjadi rekomendasi operasional satu paragraf bagi manajer nonteknis.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mendorong pemilihan $\alpha$ pasca-data.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok latihan komputasi sebelum beralih ke pemilihan uji Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah $\alpha$ ke $0{,}10$ setelah melihat $p = 0{,}08$ demi memaksakan kesimpulan signifikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan memilih uji</h2></summary>
<p><strong>Catatan:</strong> Latihan aplikatif memilih uji yang tepat untuk masalah data kuantitatif, kategorik, dan skenario campuran kompleks.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Latihan memilih uji.</p>
<details>
<summary><h3>A. Soal Pemilihan Uji pada Data Kuantitatif</h3></summary>
<p><strong>Catatan:</strong> Fokus 14.1 pada Soal Pemilihan Uji pada Data Kuantitatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih pemilihan antara uji-$t$ satu sampel, Welch, berpasangan, ANOVA, dan padanan nonparametriknya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari soal pemilihan uji pada data kuantitatif dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: membatasi pada desain eksperimen satu faktor.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memilih uji-$t$ independen untuk pengukuran ulang pada subjek yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kunci pilihan: jumlah kelompok, independensi, dan kewajaran asumsi sebaran (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Baca skenario, tandai jumlah grup, cek apakah ada subjek berulang, lalu periksa petunjuk pencilan atau kemencengan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor kecepatan atlet yang sama memakai dua model sepatu ($n=18$, selisih normal) $\to$ uji-$t$ berpasangan; membandingkan gaji $3$ kota (menceng kanan ekstrem) $\to$ Kruskal-Wallis. <strong>Latihan pembaca (14A):</strong> Sebuah artikel melaporkan $p = 0{,}02$ pada $n = 18$ dengan dua nilai ekstrem yang dihapus tanpa catatan; identifikasi satu uji sensitivitas yang perlu diminta.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pada desain eksperimen satu faktor.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan baris kuantitatif tabel Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Memilih uji-$t$ independen untuk pengukuran ulang pada subjek yang sama.</p>
</details>
<details>
<summary><h3>B. Soal Pemilihan Uji pada Data Kategorik</h3></summary>
<p><strong>Catatan:</strong> Fokus 14.2 pada Soal Pemilihan Uji pada Data Kategorik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih identifikasi uji proporsi, tabel kontingensi $\chi^2$, dan uji eksak Fisher pada sampel kecil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari soal pemilihan uji pada data kategorik dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup uji McNemar untuk data biner berpasangan lebih dari dua waktu.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menggunakan uji-$t$ pada persentase baris tabel kontingensi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat klasik $\chi^2$: seluruh frekuensi harapan tidak terlalu kecil (umumnya $E_{ij} \ge 5$) (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung dimensi tabel $r \times c$ dan perkirakan frekuensi harapan terkecil sebelum memilih antara $\chi^2$ dan Fisher.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data lulus/gagal pada $2$ metode ajar dengan total $n=16$ dan sel harapan minimum $3{,}5 \to$ uji eksak Fisher; survei $3$ kota $\times$ $4$ preferensi produk ($n=450$) $\to$ uji kebebasan $\chi^2$. <strong>Latihan pembaca (14B):</strong> Sebuah artikel melaporkan $p = 0{,}02$ pada $n = 18$ dengan dua nilai ekstrem yang dihapus tanpa catatan; identifikasi satu uji sensitivitas yang perlu diminta.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup uji McNemar untuk data biner berpasangan lebih dari dua waktu.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan baris kategorik tabel Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan uji-$t$ pada persentase baris tabel kontingensi.</p>
</details>
<details>
<summary><h3>C. Soal Campuran dengan Jebakan Desain</h3></summary>
<p><strong>Catatan:</strong> Fokus 14.3 pada Soal Campuran dengan Jebakan Desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih kepekaan mendeteksi detail tersembunyi seperti pengujian ganda atau pencampuran skala.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari soal campuran dengan jebakan desain dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berfokus pada diagnosis desain analisis.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: melewatkan perlunya koreksi pengujian ganda ketika ada banyak grup.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waspadai kata kunci beberapa wilayah, sebelum dan sesudah, rating 1–5, dan diuji tiap minggu (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Garis bawahi setiap jebakan desain sebelum menuliskan nama uji dan strategi koreksinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Membandingkan $5$ cabang toko sekaligus memerlukan ANOVA global dilanjutkan koreksi pasca-uji Tukey/Holm, bukan sepuluh uji-$t$ terpisah. <strong>Latihan pembaca (14C):</strong> Sebuah artikel melaporkan $p = 0{,}02$ pada $n = 18$ dengan dua nilai ekstrem yang dihapus tanpa catatan; identifikasi satu uji sensitivitas yang perlu diminta.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada diagnosis desain analisis.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 8–9 dengan Bab 10–11.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan perlunya koreksi pengujian ganda ketika ada banyak grup.</p>
</details>
<details>
<summary><h3>D. Pembahasan Lengkap Pemilihan Uji</h3></summary>
<p><strong>Catatan:</strong> Fokus 14.4 pada Pembahasan Lengkap Pemilihan Uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan alasan teknis mengapa satu uji terpilih dan mengapa uji tandingan terdekat kurang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari pembahasan lengkap pemilihan uji dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: solusi rujukan kualitatif.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghafal nama uji tanpa memahami syarat berlakunya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Justifikasi lengkap menyebut skala data, desain, asumsi utama, dan risiko galat (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan format: pilihan utama $\to$ alasan $\to$ alternatif cadangan bila asumsi gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji-$t$ Welch dipilih atas uji-$t$ pooled untuk dua kelompok independen berjumlah tak sama karena tidak rentan terhadap ketidaksamaan ragam. <strong>Latihan pembaca (14D):</strong> Sebuah artikel melaporkan $p = 0{,}02$ pada $n = 18$ dengan dua nilai ekstrem yang dihapus tanpa catatan; identifikasi satu uji sensitivitas yang perlu diminta.</p>
<h4>Batas Cakupan</h4>
<p>Solusi rujukan kualitatif.</p>
<h4>Keterkaitan</h4>
<p>Menguatkan konsistensi nalar pemetaan data.</p>
<h4>Kesalahan umum</h4>
<p>Menghafal nama uji tanpa memahami syarat berlakunya.</p>
</details>
<details>
<summary><h3>E. Merancang Peta Keputusan Mandiri untuk Tim Kerja</h3></summary>
<p><strong>Catatan:</strong> Fokus 14.5 pada Merancang Peta Keputusan Mandiri untuk Tim Kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membantu pembaca menyusun panduan singkat satu halaman agar tim non-statistikawan tidak salah memilih uji.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari merancang peta keputusan mandiri untuk tim kerja dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: disesuaikan pada konteks analitik umum.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: membuat peta uji tanpa menyertakan kolom pemeriksaan asumsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panduan standar mencegah pemilihan uji ad hoc pasca-data (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Petakan lima jenis pertanyaan paling sering muncul di tempat kerja ke uji utama, asumsi cek cepat, dan alternatif nonparametriknya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim pemasaran memetakan uji A/B konversi ke uji-$z$ dua proporsi dan uji durasi baca ke Mann-Whitney $U$ bila data miring. <strong>Latihan pembaca (14E):</strong> Sebuah artikel melaporkan $p = 0{,}02$ pada $n = 18$ dengan dua nilai ekstrem yang dihapus tanpa catatan; identifikasi satu uji sensitivitas yang perlu diminta.</p>
<h4>Batas Cakupan</h4>
<p>Disesuaikan pada konteks analitik umum.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teknis bagi rencana satu halaman Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membuat peta uji tanpa menyertakan kolom pemeriksaan asumsi.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita hasil uji yang dilaporkan</h2></summary>
<p><strong>Catatan:</strong> Melatih kemampuan kritis membaca, memverifikasi, dan menyimpulkan ringkasan hasil uji statistis yang terbit di laporan kerja atau media.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Soal cerita hasil uji yang dilaporkan.</p>
<details>
<summary><h3>A. Membaca Laporan Ringkas Berbasis Angka Kunci</h3></summary>
<p><strong>Catatan:</strong> Fokus 15.1 pada Membaca Laporan Ringkas Berbasis Angka Kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengekstrak lima elemen utama dari satu paragraf laporan: hipotesis, $n$, efek, selang kepercayaan, dan nilai $p$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari membaca laporan ringkas berbasis angka kunci dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: fokus pada ekstraksi informasi teks ringkas.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: langsung mempercayai kesimpulan laporan meski $n$ dan satuan efek tidak disebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan minimal lengkap mencakup estimasi efek, SK, statistik uji + df, nilai $p$ eksak, dan metode (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Baca teks laporan dan tandai elemen yang ada vs elemen yang hilang secara sengaja atau tidak sengaja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan pelatihan menaikkan skor ($p = 0{,}04$) kehilangan empat elemen kritis: ukuran sampel $n$, besar kenaikan, SK $95\%$, dan jenis uji. <strong>Latihan pembaca (15A):</strong> Dari $m = 5$ perbandingan pasca-uji ANOVA dengan $p$ mentah $0{,}009;\, 0{,}015;\, 0{,}024;\, 0{,}060;\, 0{,}410$, tentukan mana yang tetap signifikan pada Bonferroni $\alpha = 0{,}05$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekstraksi informasi teks ringkas.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan kritik mendalam pada kajian artikel Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mempercayai kesimpulan laporan meski $n$ dan satuan efek tidak disebut.</p>
</details>
<details>
<summary><h3>B. Menilai Kewajaran Tafsiran Penulis</h3></summary>
<p><strong>Catatan:</strong> Fokus 15.2 pada Menilai Kewajaran Tafsiran Penulis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi apakah kesimpulan penulis melampaui dukungan statistis dari angka yang dilaporkannya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menilai kewajaran tafsiran penulis dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: penilaian bersifat analitis terhadap klaim teks.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap bahasa laporan yang meyakinkan sebagai pengganti bukti ukuran efek.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Overklaim muncul saat penulis menyamakan korelasi dengan sebab-akibat atau $p$ kecil dengan manfaat besar (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kata kerja pada kesimpulan terhadap desain pengamatan dan besar efek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $n = 10.000$, laporan yang menyatakan perubahan $0{,}5$ poin ($\sigma = 5$, $p \approx 0$) sebagai terobosan besar melakukan overklaim signifikansi praktis. <strong>Latihan pembaca (15B):</strong> Dari $m = 5$ perbandingan pasca-uji ANOVA dengan $p$ mentah $0{,}009;\, 0{,}015;\, 0{,}024;\, 0{,}060;\, 0{,}410$, tentukan mana yang tetap signifikan pada Bonferroni $\alpha = 0{,}05$.</p>
<h4>Batas Cakupan</h4>
<p>Penilaian bersifat analitis terhadap klaim teks.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 5 dan Bab 6 ke dunia nyata.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap bahasa laporan yang meyakinkan sebagai pengganti bukti ukuran efek.</p>
</details>
<details>
<summary><h3>C. Memeriksa Konsistensi Aritmetika Angka Laporan</h3></summary>
<p><strong>Catatan:</strong> Fokus 15.3 pada Memeriksa Konsistensi Aritmetika Angka Laporan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan audit silang cepat antara statistik uji, nilai $p$, dan selang kepercayaan yang tertulis di laporan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari memeriksa konsistensi aritmetika angka laporan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup analisis data mentah yang tidak terlampir.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengabaikan inkonsistensi angka hanya karena laporan telah ditinjau pihak lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketidakcocokan antara $z$, $p$, dan SK $95\%$ mengindikasikan salah ketik atau kesalahan rumus (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ulang $p$ perkiraan dari $t$ dan df yang tertera, lalu cek apakah $0$ berada di luar SK $95\%$ bila $p \lt 0{,}05$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika laporan mencantumkan $z = 1{,}40$ tetapi mengklaim $p_{\text{dua}} = 0{,}03$, audit langsung menangkap kontradiksi karena $p_{\text{dua}}$ sebenarnya $0{,}1615$. <strong>Latihan pembaca (15C):</strong> Dari $m = 5$ perbandingan pasca-uji ANOVA dengan $p$ mentah $0{,}009;\, 0{,}015;\, 0{,}024;\, 0{,}060;\, 0{,}410$, tentukan mana yang tetap signifikan pada Bonferroni $\alpha = 0{,}05$.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup analisis data mentah yang tidak terlampir.</p>
<h4>Keterkaitan</h4>
<p>Keterampilan vital untuk peninjau sejawat dan manajer analitik.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan inkonsistensi angka hanya karena laporan telah ditinjau pihak lain.</p>
</details>
<details>
<summary><h3>D. Meninjau Kecukupan Penyesuaian Pengujian Ganda</h3></summary>
<p><strong>Catatan:</strong> Fokus 15.4 pada Meninjau Kecukupan Penyesuaian Pengujian Ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah sebuah studi yang menguji banyak indikator telah melaporkan koreksi Bonferroni, Holm, atau BH.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari meninjau kecukupan penyesuaian pengujian ganda dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: hanya berdasarkan informasi yang tersurat pada laporan.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: lupa mengecek berapa banyak uji gagal yang mungkin disembunyikan di lampiran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>FWER tak terkoreksi meruntuhkan klaim konfirmatori ketika jumlah uji $m$ besar (Benjamini &amp; Hochberg, 1995).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah baris tabel hasil bertanda $p$, lalu bandingkan apakah penulis mengoreksi taraf nyata sesuai $m$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan menampilkan $5$ uji subkelompok tanpa koreksi dengan satu $p = 0{,}032$; di bawah koreksi Bonferroni ($m=5$), $p_{\text{Bonf}} = 0{,}160$ (tidak signifikan). <strong>Latihan pembaca (15D):</strong> Dari $m = 5$ perbandingan pasca-uji ANOVA dengan $p$ mentah $0{,}009;\, 0{,}015;\, 0{,}024;\, 0{,}060;\, 0{,}410$, tentukan mana yang tetap signifikan pada Bonferroni $\alpha = 0{,}05$.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berdasarkan informasi yang tersurat pada laporan.</p>
<h4>Keterkaitan</h4>
<p>Menguji penerapan praktis Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek berapa banyak uji gagal yang mungkin disembunyikan di lampiran.</p>
</details>
<details>
<summary><h3>E. Menyusun Memo Tanggapan Kritis yang Konstruktif</h3></summary>
<p><strong>Catatan:</strong> Fokus 15.5 pada Menyusun Memo Tanggapan Kritis yang Konstruktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis ringkasan ulasan satu paragraf yang menyajikan temuan, keterbatasan, dan saran langkah lanjut.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyusun memo tanggapan kritis yang konstruktif dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup format review akademik panjang.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menolak seluruh laporan secara mentah tanpa memisahkan bagian yang sah dan bagian yang lemah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Struktur memo: kekuatan bukti $\to$ celah informasi $\to$ interpretasi seimbang $\to$ rekomendasi uji lanjutan (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sampaikan kritik pada angka dan desain, bukan personal, serta akhiri dengan usulan konkret seperti hitung SK $95\%$ atau ulangi studi berdaya tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Temuan penurunan waktu layanan layak dipertimbangkan, namun laporan perlu melampirkan ukuran sampel, SK $95\%$, dan penyesuaian Holm atas $5$ uji serentak. <strong>Latihan pembaca (15E):</strong> Dari $m = 5$ perbandingan pasca-uji ANOVA dengan $p$ mentah $0{,}009;\, 0{,}015;\, 0{,}024;\, 0{,}060;\, 0{,}410$, tentukan mana yang tetap signifikan pada Bonferroni $\alpha = 0{,}05$.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup format review akademik panjang.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani pembacaan kritis ke komunikasi profesional Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menolak seluruh laporan secara mentah tanpa memisahkan bagian yang sah dan bagian yang lemah.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir kekuatan bukti</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan kuasa uji, peluang awal (prior), faktor Bayes sederhana, dan selang kepercayaan untuk menimbang bobot bukti menyeluruh.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Menaksir kekuatan bukti.</p>
<details>
<summary><h3>A. Konsep Kuasa Uji dan Peluang Galat Tipe II</h3></summary>
<p><strong>Catatan:</strong> Fokus 16.1 pada Konsep Kuasa Uji dan Peluang Galat Tipe II.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kemampuan uji mendeteksi efek sejati ukuran $d$ ketika hipotesis nol benar-benar salah.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari konsep kuasa uji dan peluang galat tipe ii dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: asumsi varian diketahui dan sebaran normal.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghitung kuasa pasca-data memakai efek teramati (observed power) yang hanya menduplikasi nilai $p$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\text{Kuasa} = 1 - \beta = P(\text{tolak } H_0 \mid H_1 \text{ benar})$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $\alpha$, $n$, dan ukuran efek target $d$, lalu hitung peluang statistik uji menembus batas kritis $z_{\alpha/2}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji dua sisi dua sampel ($\alpha = 0{,}05, d = 0{,}50$): $n=20 \Rightarrow 0{,}3526$; $n=32 \Rightarrow 0{,}5160$; $n=64 \Rightarrow 0{,}8074$; $n=100 \Rightarrow 0{,}9424$. <strong>Latihan pembaca (16A):</strong> Evaluasi sebuah hasil dengan $p = 0{,}007$, $d = 0{,}42$, SK $95\%$ $[0{,}11;\, 0{,}73]$, dan $\Delta_{\min} = 0{,}50$ ke dalam tingkat bukti lemah, sedang, atau kuat.</p>
<h4>Batas Cakupan</h4>
<p>Asumsi varian diketahui dan sebaran normal.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan efek ukuran sampel pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kuasa pasca-data memakai efek teramati (observed power) yang hanya menduplikasi nilai $p$.</p>
</details>
<details>
<summary><h3>B. Memahami Nilai Prediksi Positif (PPV) Temuan</h3></summary>
<p><strong>Catatan:</strong> Fokus 16.2 pada Memahami Nilai Prediksi Positif (PPV) Temuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung seberapa besar kemungkinan temuan signifikan $p \le \alpha$ benar-benar mencerminkan efek sejati.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari memahami nilai prediksi positif (ppv) temuan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: model biner sederhana tanpa bias $p$-hacking.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengasumsikan PPV selalu $95\%$ semata karena $\alpha = 0{,}05$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\text{PPV} = \dfrac{(1-\beta)\pi}{(1-\beta)\pi + \alpha(1-\pi)}$ dengan peluang awal $\pi = P(H_1)$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masukkan prior realistis $\pi$, kuasa uji $1-\beta$, dan taraf $\alpha$ untuk menilai keandalan penolakan $H_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $1-\beta = 0{,}80, \alpha = 0{,}05$: $\pi=0{,}05 \Rightarrow \text{PPV}=0{,}4571$; $\pi=0{,}10 \Rightarrow 0{,}6400$; $\pi=0{,}30 \Rightarrow 0{,}8727$; $\pi=0{,}50 \Rightarrow 0{,}9412$. <strong>Latihan pembaca (16B):</strong> Evaluasi sebuah hasil dengan $p = 0{,}007$, $d = 0{,}42$, SK $95\%$ $[0{,}11;\, 0{,}73]$, dan $\Delta_{\min} = 0{,}50$ ke dalam tingkat bukti lemah, sedang, atau kuat.</p>
<h4>Batas Cakupan</h4>
<p>Model biner sederhana tanpa bias $p$-hacking.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara kuantitatif mengapa temuan spekulatif sering gagal direplikasi.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan PPV selalu $95\%$ semata karena $\alpha = 0{,}05$.</p>
</details>
<details>
<summary><h3>C. Membaca Lebar Selang Kepercayaan sebagai Ukuran Presisi</h3></summary>
<p><strong>Catatan:</strong> Fokus 16.3 pada Membaca Lebar Selang Kepercayaan sebagai Ukuran Presisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai ketegasan bukti melalui rentang ketidakpastian parameter, bukan sekadar letak angka $0$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari membaca lebar selang kepercayaan sebagai ukuran presisi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: membahas selang kepercayaan satu parameter.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengabaikan lebar SK yang ekstrem lebar pada sampel kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Presisi berbanding terbalik dengan lebar SK $95\% = 2 \cdot t_{\alpha/2} \cdot \text{SE}$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan batas bawah dan atas SK $95\%$ terhadap nilai nol sekaligus terhadap $\Delta_{\min}$ untuk melihat seluruh rentang efek yang masuk akal.</p>
<h4>Contoh &amp; latihan</h4>
<p>SK $95\%$ $[1{,}0;\, 2{,}0]$ jauh lebih tegas daripada SK $95\%$ $[0{,}1;\, 15{,}0]$ meskipun keduanya memiliki $p \lt 0{,}05$. <strong>Latihan pembaca (16C):</strong> Evaluasi sebuah hasil dengan $p = 0{,}007$, $d = 0{,}42$, SK $95\%$ $[0{,}11;\, 0{,}73]$, dan $\Delta_{\min} = 0{,}50$ ke dalam tingkat bukti lemah, sedang, atau kuat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas selang kepercayaan satu parameter.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan rekomendasi Bab 1 agar $p$ tidak berdiri sendiri.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan lebar SK yang ekstrem lebar pada sampel kecil.</p>
</details>
<details>
<summary><h3>D. Peran Konsistensi dan Bukti Lintas-Studi</h3></summary>
<p><strong>Catatan:</strong> Fokus 16.4 pada Peran Konsistensi dan Bukti Lintas-Studi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kekuatan bukti kolektif ketika beberapa studi independen menunjuk arah efek yang serupa.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari peran konsistensi dan bukti lintas-studi dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak menurunkan rumus meta-analisis efek acak.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menganggap ketidaksepakatan antara $p = 0{,}04$ dan $p = 0{,}06$ berarti dua studi saling bertentangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satu studi dengan $p = 0{,}001$ lebih rentan terhadap bias tersembunyi dibanding dua studi independen berdesain baik dengan $p = 0{,}02$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi arah efek, kesesuaian satuan, dan heterogenitas desain sebelum menggabungkan keyakinan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga replikasi independen di kota berbeda yang semuanya mencatat kenaikan konversi $+1{,}8\%$ hingga $+2{,}3\%$ memberikan bukti jauh lebih tangguh daripada satu uji tunggal. <strong>Latihan pembaca (16D):</strong> Evaluasi sebuah hasil dengan $p = 0{,}007$, $d = 0{,}42$, SK $95\%$ $[0{,}11;\, 0{,}73]$, dan $\Delta_{\min} = 0{,}50$ ke dalam tingkat bukti lemah, sedang, atau kuat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan rumus meta-analisis efek acak.</p>
<h4>Keterkaitan</h4>
<p>Mempersiapkan kerangka pelaporan komprehensif Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ketidaksepakatan antara $p = 0{,}04$ dan $p = 0{,}06$ berarti dua studi saling bertentangan.</p>
</details>
<details>
<summary><h3>E. Menguji Kewajaran Nilai p terhadap Konteks Domain</h3></summary>
<p><strong>Catatan:</strong> Fokus 16.5 pada Menguji Kewajaran Nilai p terhadap Konteks Domain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengasah intuisi skeptis saat menghadapi temuan bertaraf $p$ kecil yang bertentangan dengan mekanisme ilmiah.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menguji kewajaran nilai p terhadap konteks domain dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: pendekatan penilaian heuristik berbasis bukti.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengabaikan pengetahuan domain demi memuja satu angka $p$ kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Semakin rendah peluang awal $\pi$, semakin kecil nilai $p$ yang dibutuhkan untuk meyakinkan pembaca (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah besaran efek yang diklaim masuk akal secara fisika, biologi, atau ekonomi dibandingkan tolok ukur historis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Peningkatan pendapatan $40\%$ dari perubahan warna tombol tunggal dengan $p = 0{,}03$ kemungkinan besar dipicu bug pelacakan atau positif palsu, bukan efek sejati. <strong>Latihan pembaca (16E):</strong> Evaluasi sebuah hasil dengan $p = 0{,}007$, $d = 0{,}42$, SK $95\%$ $[0{,}11;\, 0{,}73]$, dan $\Delta_{\min} = 0{,}50$ ke dalam tingkat bukti lemah, sedang, atau kuat.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan penilaian heuristik berbasis bukti.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori PPV subbab B ke praktik audit bisnis.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pengetahuan domain demi memuja satu angka $p$ kecil.</p>
</details>
<details>
<summary><h3>F. Skor Kesiapan Bukti Tiga Tingkat untuk Keputusan</h3></summary>
<p><strong>Catatan:</strong> Fokus 16.6 pada Skor Kesiapan Bukti Tiga Tingkat untuk Keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum penilaian menyeluruh ke dalam kategori bukti lemah, sedang, atau kuat agar keputusan lebih disiplin.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari skor kesiapan bukti tiga tingkat untuk keputusan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: kerangka kualitatif terstruktur untuk diskusi tim.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: memberikan label bukti kuat kepada analisis eksploratif tanpa replikasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bukti kuat memadukan $p$ kecil, kuasa memadai, SK sempit melampaui $\Delta_{\min}$, dan ketiadaan bias desain (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan status keputusan akhir berdasarkan kombinasi kelima pilar bukti, bukan nilai $p$ semata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bukti kuat: estimasi $\bar{d} = 6{,}2$ poin melampaui $\Delta_{\min} = 4{,}0$, SK $95\%$ adalah $[4{,}5;\, 7{,}9]$, $p = 0{,}001$, kuasa rencana $0{,}85$, dan $m = 1$ uji terpraregistrasi; layak masuk implementasi penuh. <strong>Latihan pembaca (16F):</strong> Evaluasi sebuah hasil dengan $p = 0{,}007$, $d = 0{,}42$, SK $95\%$ $[0{,}11;\, 0{,}73]$, dan $\Delta_{\min} = 0{,}50$ ke dalam tingkat bukti lemah, sedang, atau kuat.</p>
<h4>Batas Cakupan</h4>
<p>Kerangka kualitatif terstruktur untuk diskusi tim.</p>
<h4>Keterkaitan</h4>
<p>Menjadi sintesis sebelum masuk ke etika pelaporan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan label bukti kuat kepada analisis eksploratif tanpa replikasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Nilai p dan pelaporan jujur</h2></summary>
<p><strong>Catatan:</strong> Standar etika dan teknis pelaporan inferensial yang utuh, transparan, dan mudah direproduksi oleh pembaca lain.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Nilai p dan pelaporan jujur.</p>
<details>
<summary><h3>A. Prinsip Transparansi Penuh dari Asumsi hingga Data</h3></summary>
<p><strong>Catatan:</strong> Fokus 17.1 pada Prinsip Transparansi Penuh dari Asumsi hingga Data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan pembaca dapat melacak seluruh keputusan analisis sejak pembersihan data hingga perhitungan nilai $p$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari prinsip transparansi penuh dari asumsi hingga data dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mewajibkan publikasi data pribadi sensitif.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menghapus baris data bermasalah tanpa mencatat kriteria maupun jumlahnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transparansi penuh mencakup prapemrosesan data, pengecualian pencilan, ukuran sampel, dan seluruh uji yang dijalankan (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan bagian metode yang mencantumkan aturan pembersihan data, paket perangkat lunak, dan alasan pemilihan uji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menulis tiga observasi sensor rusak dihapus sesuai aturan ambang $\gt 500$ ms yang ditetapkan sebelum uji jauh lebih jujur daripada diam-diam mengurangi $n$ dari $120$ ke $117$. <strong>Latihan pembaca (17A):</strong> Periksa kalimat laporan "hasil hampir signifikan ($p = 0{,}06$)" dan tulis ulang secara netral dengan mencantumkan arah efek dan selang kepercayaan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mewajibkan publikasi data pribadi sensitif.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pencegahan bias pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus baris data bermasalah tanpa mencatat kriteria maupun jumlahnya.</p>
</details>
<details>
<summary><h3>B. Melaporkan Nilai p Eksak, Bukan Hanya Ambang Bintang</h3></summary>
<p><strong>Catatan:</strong> Fokus 17.2 pada Melaporkan Nilai p Eksak, Bukan Hanya Ambang Bintang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengganti notasi biner kaku seperti $p \lt 0{,}05$ atau simbol <code>***</code> dengan angka desimal informatif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari melaporkan nilai p eksak, bukan hanya ambang bintang dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: untuk nilai ekstrem sangat kecil, notasi ilmiah $p = 6{,}33 \times 10^{-5}$ dapat disertakan.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menulis $p = 0{,}000$ karena peluang ekor distribusi kontinu tidak pernah tepat nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pelaporan angka eksak (misal $p = 0{,}032$, atau $p \lt 0{,}001$ bila sangat kecil) menjaga resolusi bukti (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan tiga desimal untuk $p \ge 0{,}001$ dan tuliskan $p \lt 0{,}001$ hanya jika nilai sebenarnya kurang dari $0{,}001$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Alih-alih menulis <code>p &lt; 0.05*</code>, tuliskan $t(15) = 2{,}20$, $p = 0{,}044$ (dua sisi) beserta SK $95\%$ selisihnya. <strong>Latihan pembaca (17B):</strong> Periksa kalimat laporan "hasil hampir signifikan ($p = 0{,}06$)" dan tulis ulang secara netral dengan mencantumkan arah efek dan selang kepercayaan.</p>
<h4>Batas Cakupan</h4>
<p>Untuk nilai ekstrem sangat kecil, notasi ilmiah $p = 6{,}33 \times 10^{-5}$ dapat disertakan.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat keterbukaan bukti pada kajian kasus Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menulis $p = 0{,}000$ karena peluang ekor distribusi kontinu tidak pernah tepat nol.</p>
</details>
<details>
<summary><h3>C. Memisahkan Temuan Konfirmatori dan Eksploratif</h3></summary>
<p><strong>Catatan:</strong> Fokus 17.3 pada Memisahkan Temuan Konfirmatori dan Eksploratif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan dua bagian terpisah pada laporan agar pembaca tahu mana hipotesis awal dan mana pola tak terduga.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari memisahkan temuan konfirmatori dan eksploratif dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berlaku pada riset akademik maupun eksperimen bisnis.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyatukan sepuluh hasil eksploratif ke dalam kesimpulan utama seolah semuanya direncanakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konfirmatori menguji rencana awal; eksploratif menemukan dugaan baru untuk diuji ulang pada sampel terpisah (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beri tajuk tegas pada tabel atau paragraf yang memuat hasil tambahan pasca-data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan menempatkan uji utama praregistrasi pada Tabel 1 dan seluruh analisis irisan usia tambahan pada Tabel 2 berlabel Eksploratif. <strong>Latihan pembaca (17C):</strong> Periksa kalimat laporan "hasil hampir signifikan ($p = 0{,}06$)" dan tulis ulang secara netral dengan mencantumkan arah efek dan selang kepercayaan.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada riset akademik maupun eksperimen bisnis.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembaca menerapkan praregistrasi pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menyatukan sepuluh hasil eksploratif ke dalam kesimpulan utama seolah semuanya direncanakan.</p>
</details>
<details>
<summary><h3>D. Menyertakan Hasil Negatif dan Tidak Signifikan</h3></summary>
<p><strong>Catatan:</strong> Fokus 17.4 pada Menyertakan Hasil Negatif dan Tidak Signifikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaporkan temuan dengan $p \gt 0{,}05$ secara sejajar untuk mencegah distorsi pemahaman kolektif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyertakan hasil negatif dan tidak signifikan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: berfokus pada transparansi pelaporan internal maupun publik.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyimpan laporan eksperimen gagal di arsip pribadi tanpa dibagikan kepada tim.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil tidak signifikan dengan kuasa memadai adalah informasi bernilai tinggi yang menghemat biaya riset ulang (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan seluruh hipotesis praregistrasi beserta ukuran efek dan SK $95\%$-nya, termasuk yang gagal menolak $H_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melaporkan fitur rekomendasi baru tidak menghasilkan kenaikan konversi berarti ($\Delta = +0{,}1\%$; SK $95\%$: $[-0{,}4\%;\, 0{,}6\%]$; $p = 0{,}71$) mencegah pengulangan eksperimen. <strong>Latihan pembaca (17D):</strong> Periksa kalimat laporan "hasil hampir signifikan ($p = 0{,}06$)" dan tulis ulang secara netral dengan mencantumkan arah efek dan selang kepercayaan.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada transparansi pelaporan internal maupun publik.</p>
<h4>Keterkaitan</h4>
<p>Mengurangi dampak masalah <em>file-drawer</em> yang diulas Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan laporan eksperimen gagal di arsip pribadi tanpa dibagikan kepada tim.</p>
</details>
<details>
<summary><h3>E. Format Reproduksibilitas Skrip dan Tabel Pendukung</h3></summary>
<p><strong>Catatan:</strong> Fokus 17.5 pada Format Reproduksibilitas Skrip dan Tabel Pendukung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan setiap angka dalam laporan dapat dihitung ulang secara eksak oleh rekan atau auditor.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari format reproduksibilitas skrip dan tabel pendukung dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak merinci tata kelola CI/CD kompleks.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyalin angka secara manual ke dokumen presentasi tanpa menyimpan skrip penghasilnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Reproduksibilitas komputasi menuntut kode sumber bersih, seed acak tetap, dan versi pustaka tercatat (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan data olahan, skrip analisis, dan log keluaran dalam satu folder repositori berpenanda tanggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyertakan versi <code>scipy</code> dan skrip Python yang menghasilkan $p = 0{,}04390$ membuat tim audit dapat memverifikasi angka dalam hitungan detik. <strong>Latihan pembaca (17E):</strong> Periksa kalimat laporan "hasil hampir signifikan ($p = 0{,}06$)" dan tulis ulang secara netral dengan mencantumkan arah efek dan selang kepercayaan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci tata kelola CI/CD kompleks.</p>
<h4>Keterkaitan</h4>
<p>Menjadi standar teknis sebelum memasuki kajian kasus Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin angka secara manual ke dokumen presentasi tanpa menyimpan skrip penghasilnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus membaca artikel hasil uji</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh keterampilan audit nilai $p$, ukuran efek, pengujian ganda, dan pemilihan uji pada simulasi artikel penelitian utuh.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai Kajian kasus membaca artikel hasil uji.</p>
<details>
<summary><h3>A. Memindai Desain, Variabel, dan Klaim Utama Artikel</h3></summary>
<p><strong>Catatan:</strong> Fokus 18.1 pada Memindai Desain, Variabel, dan Klaim Utama Artikel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan pembacaan strategis bagian abstrak dan metode untuk menangkap klaim utama serta struktur sampel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari memindai desain, variabel, dan klaim utama artikel dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: kajian kasus sintetis ilustratif berbasis prinsip statistik.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: langsung membaca kesimpulan abstrak tanpa memeriksa bagian metode.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit awal memeriksa desain studi, ukuran sampel $n$, definisi variabel utama, dan metode pengacakan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat jumlah kelompok, jumlah variabel luaran, dan apakah artikel menyebut rencana analisis awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Artikel simulasi mengklaim program belajar daring meningkatkan nilai ujian ($n = 800$, $4$ kelompok, $6$ indikator luaran) dengan sorotan utama satu nilai $p = 0{,}024$. <strong>Latihan pembaca (18A):</strong> Jika suatu makalah menyorot $1$ hasil $p = 0{,}03$ dari $8$ metrik tanpa koreksi, hitung batas bawah $p_{\text{Bonf}}$ yang seharusnya dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Kajian kasus sintetis ilustratif berbasis prinsip statistik.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan data bagi analisis mendalam subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Langsung membaca kesimpulan abstrak tanpa memeriksa bagian metode.</p>
</details>
<details>
<summary><h3>B. Mengaudit Uji Pilihan, Nilai p, dan Koreksi Ganda</h3></summary>
<p><strong>Catatan:</strong> Fokus 18.2 pada Mengaudit Uji Pilihan, Nilai p, dan Koreksi Ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah artikel memilih uji tepat, menghitung $p$ konsisten, serta menyesuaikan taraf nyata untuk banyak uji.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mengaudit uji pilihan, nilai p, dan koreksi ganda dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: analisis didasarkan pada angka ringkas yang disajikan artikel.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menerima satu indikator signifikan dari $6$ indikator tanpa memperhitungkan inflasi FWER.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kewajiban audit: kecocokan skala-uji, validitas asumsi, konsistensi SK, dan koreksi FWER/FDR (Benjamini &amp; Hochberg, 1995).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung FWER jika artikel menjalankan banyak uji tanpa koreksi, dan terapkan koreksi Holm atau Bonferroni ulang pada nilai $p$ tertera.</p>
<h4>Contoh &amp; latihan</h4>
<p>Artikel menjalankan $6$ uji terpisah tanpa koreksi ($\text{FWER} = 1 - 0{,}95^6 = 0{,}2649$); nilai terkecil $p = 0{,}024$ setelah Bonferroni menjadi $6 \times 0{,}024 = 0{,}144$ (gagal tolak). <strong>Latihan pembaca (18B):</strong> Jika suatu makalah menyorot $1$ hasil $p = 0{,}03$ dari $8$ metrik tanpa koreksi, hitung batas bawah $p_{\text{Bonf}}$ yang seharusnya dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Analisis didasarkan pada angka ringkas yang disajikan artikel.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 8, 9, 10, dan 15 sekaligus.</p>
<h4>Kesalahan umum</h4>
<p>Menerima satu indikator signifikan dari $6$ indikator tanpa memperhitungkan inflasi FWER.</p>
</details>
<details>
<summary><h3>C. Menilai Ukuran Efek dan Kepentingan Praktis Artikel</h3></summary>
<p><strong>Catatan:</strong> Fokus 18.3 pada Menilai Ukuran Efek dan Kepentingan Praktis Artikel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan klaim dampak dalam artikel terhadap besar perubahan sebenarnya pada satuan asli dan Cohen's $d$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menilai ukuran efek dan kepentingan praktis artikel dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: memerlukan pelaporan rerata dan simpangan baku.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengutip kata peningkatan signifikan dari artikel tanpa mengecek besar poin kenaikannya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesenjangan antara signifikansi statistis dan signifikansi praktis kerap terjadi pada $n$ besar (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ulang $d = \Delta / s$ dan bandingkan terhadap ambang kebermanfaatan praktis bidang pendidikan atau bisnis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $n = 800$, kenaikan nilai ujian sebesar $+0{,}8$ poin dari skala $100$ ($\text{SD} = 8$) hanya setara $d = 0{,}10$; jauh di bawah manfaat minimum biaya program. <strong>Latihan pembaca (18C):</strong> Jika suatu makalah menyorot $1$ hasil $p = 0{,}03$ dari $8$ metrik tanpa koreksi, hitung batas bawah $p_{\text{Bonf}}$ yang seharusnya dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan pelaporan rerata dan simpangan baku.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip Bab 6 dan Bab 7 pada kasus lengkap.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip kata peningkatan signifikan dari artikel tanpa mengecek besar poin kenaikannya.</p>
</details>
<details>
<summary><h3>D. Menyusun Laporan Audit Kritis Terstruktur</h3></summary>
<p><strong>Catatan:</strong> Fokus 18.4 pada Menyusun Laporan Audit Kritis Terstruktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum hasil pembedahan artikel dalam format audit empat bagian: temuan valid, kelemahan, koreksi, dan rekomendasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyusun laporan audit kritis terstruktur dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak mencakup kritik etik publikasi di luar statistika.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menyampaikan opini umum tanpa didukung perhitungan ulang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Format audit objektif memisahkan kekuatan desain dari kelemahan pelaporan statistis (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis poin temuan faktual lengkap dengan angka kalkulasi ulang (misal FWER, $p_{\text{Bonf}}$, Cohen's $d$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan audit menyimpulkan bahwa artikel memiliki ukuran sampel memadai ($n=800$) tetapi mengklaim efek terlalu tinggi karena mengabaikan koreksi $6$ uji dan kecilnya efek ($d=0{,}10$). <strong>Latihan pembaca (18D):</strong> Jika suatu makalah menyorot $1$ hasil $p = 0{,}03$ dari $8$ metrik tanpa koreksi, hitung batas bawah $p_{\text{Bonf}}$ yang seharusnya dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup kritik etik publikasi di luar statistika.</p>
<h4>Keterkaitan</h4>
<p>Menjadi model pelaporan profesional bagi pengguna buku.</p>
<h4>Kesalahan umum</h4>
<p>Menyampaikan opini umum tanpa didukung perhitungan ulang.</p>
</details>
<details>
<summary><h3>E. Merumuskan Pelajaran untuk Studi Pembaca Sendiri</h3></summary>
<p><strong>Catatan:</strong> Fokus 18.5 pada Merumuskan Pelajaran untuk Studi Pembaca Sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan celah yang ditemukan pada artikel kasus menjadi daftar pencegahan sebelum merancang riset baru.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari merumuskan pelajaran untuk studi pembaca sendiri dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: penguatan reflektif.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: berhenti pada mengkritik orang lain tanpa memperbaiki prosedur analisis sendiri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga pelindung utama: tetapkan luaran utama tunggal, hitung ukuran sampel berbasis $\Delta_{\min}$, dan terapkan koreksi ganda (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat maksimal lima aturan pribadi yang akan langsung dipakai pada proyek analisis berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menetapkan satu metrik primer ujian akhir ($\alpha = 0{,}05$) dan mencadangkan $m = 5$ metrik lain sebagai eksploratif mencegah inflasi $p_{\text{Bonf}} = 5 \times 0{,}0288 = 0{,}144$. <strong>Latihan pembaca (18E):</strong> Jika suatu makalah menyorot $1$ hasil $p = 0{,}03$ dari $8$ metrik tanpa koreksi, hitung batas bawah $p_{\text{Bonf}}$ yang seharusnya dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Penguatan reflektif.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung ke Bab 19 praregistrasi.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti pada mengkritik orang lain tanpa memperbaiki prosedur analisis sendiri.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Rencana uji yang ditetapkan sebelum data</h2></summary>
<p><strong>Catatan:</strong> Membangun disiplin ilmiah melalui praregistrasi rencana uji satu halaman guna melindungi validitas nilai $p$ sejak awal.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai Rencana uji yang ditetapkan sebelum data.</p>
<details>
<summary><h3>A. Mengapa Rencana Pra-Data Melindungi Nilai p</h3></summary>
<p><strong>Catatan:</strong> Fokus 19.1 pada Mengapa Rencana Pra-Data Melindungi Nilai p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara konseptual bagaimana mengunci hipotesis sebelum data dilihat memutus rantai $p$-hacking dan HARKing.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mengapa rencana pra-data melindungi nilai p dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: tidak menghalangi penemuan eksploratif asalkan diberi label terpisah.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menulis rencana analisis sesudah melihat ringkasan tabel deskriptif awal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai $p$ hanya sah secara nominal ketika ruang pilihan analisis dikunci sebelum pengamatan data (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dokumentasikan pertanyaan utama, definisi variabel, ukuran sampel target, uji utama, dan aturan penghentian pada berkas berpenanda waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan mengunci satu uji utama sebelum survei berjalan, taraf nyata nominal $\alpha = 0{,}05$ benar-benar merepresentasikan peluang positif palsu $5\%$. <strong>Latihan pembaca (19A):</strong> Susun satu baris log praregistrasi yang mencatat penambahan $m = 2$ analisis subkelompok eksploratif sehingga jumlah uji terpisah dari klaim primer.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menghalangi penemuan eksploratif asalkan diberi label terpisah.</p>
<h4>Keterkaitan</h4>
<p>Solusi struktural atas seluruh jebakan Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menulis rencana analisis sesudah melihat ringkasan tabel deskriptif awal.</p>
</details>
<details>
<summary><h3>B. Anatomi Rencana Uji Satu Halaman</h3></summary>
<p><strong>Catatan:</strong> Fokus 19.2 pada Anatomi Rencana Uji Satu Halaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan struktur baku ringkas yang memuat seluruh elemen wajib praregistrasi tanpa birokrasi berlebih.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari anatomi rencana uji satu halaman dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: cocok untuk eksperimen bisnis, riset akademik, maupun tugas akhir.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menulis rencana kabur seperti akan diuji dengan statistika yang cocok nanti.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tujuh komponen wajib: tujuan dan $H_0/H_1$, metrik primer, $\Delta_{\min}$ dan $n$, uji utama dan cadangan, koreksi ganda, aturan eksklusi, serta ambang keputusan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batasi setiap komponen pada 2–3 kalimat tegas agar rencana selesai ditulis dalam satu halaman dan mudah diaudit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh isian metrik primer: selisih rata-rata waktu penyelesaian tugas (detik); $\Delta_{\min} = 5$ detik; $n = 64$ per grup ($\alpha = 0{,}05$, kuasa $80\%$); uji-$t$ Welch dua sisi. <strong>Latihan pembaca (19B):</strong> Susun satu baris log praregistrasi yang mencatat penambahan $m = 2$ analisis subkelompok eksploratif sehingga jumlah uji terpisah dari klaim primer.</p>
<h4>Batas Cakupan</h4>
<p>Cocok untuk eksperimen bisnis, riset akademik, maupun tugas akhir.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh Bab 1–18 menjadi satu dokumen kerja.</p>
<h4>Kesalahan umum</h4>
<p>Menulis rencana kabur seperti akan diuji dengan statistika yang cocok nanti.</p>
</details>
<details>
<summary><h3>C. Menangani Penyimpangan dari Rencana Awal</h3></summary>
<p><strong>Catatan:</strong> Fokus 19.3 pada Menangani Penyimpangan dari Rencana Awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengajarkan cara mengelola perubahan tak terduga di lapangan (seperti data rusak atau sebaran sangat miring) secara jujur.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menangani penyimpangan dari rencana awal dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: membedakan penyimpangan teknis yang sah dari manipulasi nilai $p$.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengubah isi rencana awal diam-diam setelah data terkumpul.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyimpangan transparan dilaporkan dengan menyebutkan rencana awal, alasan perubahan, dan dampak pada hasil (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan dan laporkan kedua versi (sesuai rencana awal dan versi penyesuaian sensitivitas) agar pembaca menilai sendiri keteguhan kesimpulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketika data aktual ternyata menceng berat akibat gangguan sistem, beralih dari uji-$t$ Welch ke Mann-Whitney $U$ sah selama kedua hasil dilampirkan berdampingan. <strong>Latihan pembaca (19C):</strong> Susun satu baris log praregistrasi yang mencatat penambahan $m = 2$ analisis subkelompok eksploratif sehingga jumlah uji terpisah dari klaim primer.</p>
<h4>Batas Cakupan</h4>
<p>Membedakan penyimpangan teknis yang sah dari manipulasi nilai $p$.</p>
<h4>Keterkaitan</h4>
<p>Menjamin fleksibilitas realistis tanpa mengorbankan integritas.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah isi rencana awal diam-diam setelah data terkumpul.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan Disiplin Pengujian dan Ketahanan Bukti</h3></summary>
<p><strong>Catatan:</strong> Fokus 19.4 pada Menyimpulkan Disiplin Pengujian dan Ketahanan Bukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menegaskan bahwa keteguhan kesimpulan lahir dari perpaduan desain jujur, pilihan uji tepat, dan interpretasi utuh.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari menyimpulkan disiplin pengujian dan ketahanan bukti dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: sintesis filosofis dan praktis penutup buku.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: kembali menyandarkan seluruh mutu penelitian semata-mata pada $p \lt 0{,}05$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Inferensi sehat memadukan nilai $p$, ukuran efek, selang kepercayaan, konteks domain, dan keterbukaan proses (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan tiga pilar evaluasi di akhir setiap proyek: kesahihan proses (praregistrasi), kesahihan teknis (pilihan uji dan koreksi), serta kesahihan substansi ($\Delta_{\min}$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Studi dengan praregistrasi terkunci ($m = 1$), uji $t$ Welch ($p = 0{,}008$), estimasi efek $+5{,}4$ poin, dan SK $95\%$ $[1{,}8;\, 9{,}0]$ melampaui $\Delta_{\min} = 1{,}5$ memenuhi ketiga pilar secara serentak. <strong>Latihan pembaca (19D):</strong> Susun satu baris log praregistrasi yang mencatat penambahan $m = 2$ analisis subkelompok eksploratif sehingga jumlah uji terpisah dari klaim primer.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis filosofis dan praktis penutup buku.</p>
<h4>Keterkaitan</h4>
<p>Mengikat kembali seluruh narasi dari Bab 1 sampai Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Kembali menyandarkan seluruh mutu penelitian semata-mata pada $p \lt 0{,}05$.</p>
</details>
<details>
<summary><h3>E. Mencatat Log Keputusan dan Alasan Penyimpangan</h3></summary>
<p><strong>Catatan:</strong> Fokus 19.5 pada Mencatat Log Keputusan dan Alasan Penyimpangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun kebiasaan mendokumentasikan setiap perubahan teknis dalam catatan berurutan tanggal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari mencatat log keputusan dan alasan penyimpangan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: format ringan berbasis tabel teks.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: mengandalkan ingatan lisan saat ditanya mengapa dua analisis berbeda di akhir proyek.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Log audit mencakup tanggal, perubahan, pemicu teknis, dan dampaknya terhadap jumlah uji $m$ (Nosek dkk., 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan log singkat di lampiran laporan setiap kali ada penghapusan sampel atau penambahan analisis eksploratif baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Baris log: 2026-12-21, penambahan uji subkelompok usia ($+2$ uji); diberi label eksploratif dan tidak dipakai mengubah klaim uji utama. <strong>Latihan pembaca (19E):</strong> Susun satu baris log praregistrasi yang mencatat penambahan $m = 2$ analisis subkelompok eksploratif sehingga jumlah uji terpisah dari klaim primer.</p>
<h4>Batas Cakupan</h4>
<p>Format ringan berbasis tabel teks.</p>
<h4>Keterkaitan</h4>
<p>Mendukung reproduksibilitas penuh Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan ingatan lisan saat ditanya mengapa dua analisis berbeda di akhir proyek.</p>
</details>
<details>
<summary><h3>F. Daftar Periksa Akhir Siap Publikasi dan Keputusan</h3></summary>
<p><strong>Catatan:</strong> Fokus 19.6 pada Daftar Periksa Akhir Siap Publikasi dan Keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan daftar periksa final sebagai penutup operasional sebelum sebuah hasil uji dikirim ke pemangku kepentingan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kerangka konseptual dan alasan praktis mempelajari daftar periksa akhir siap publikasi dan keputusan dalam keputusan inferensi.</li>
  <li>Pembedaan cakupan operasional: penutup operasional seluruh seri buku uji hipotesis.</li>
  <li>Titik kritis pencegahan kekeliruan saat menerapkan langkah kerja: menerbitkan kesimpulan final hanya berdasarkan tabel mentah otomatis tanpa audit enam gerbang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Enam gerbang akhir: rencana awal terkunci, uji dan asumsi cocok, koreksi ganda jelas, $p$ eksak tercantum, efek dan SK dilaporkan, serta batasan ditulis jujur (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi keenam gerbang tanpa terkecuali. Jika satu item belum terpenuhi, lengkapi atau cantumkan sebagai keterbatasan eksplisit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan akhir yang mencantumkan $m = 3$ uji primer, $p_{\text{Holm}} = 0{,}012$, ukuran efek $d = 0{,}58$, SK $95\%$ $[0{,}21;\, 0{,}95]$, serta batasan sampel $n = 63$ per grup lolos keenam gerbang akhir. <strong>Latihan pembaca (19F):</strong> Susun satu baris log praregistrasi yang mencatat penambahan $m = 2$ analisis subkelompok eksploratif sehingga jumlah uji terpisah dari klaim primer.</p>
<h4>Batas Cakupan</h4>
<p>Penutup operasional seluruh seri buku uji hipotesis.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan Buku 18 menuju penerapan regresi dan korelasi di Buku 19.</p>
<h4>Kesalahan umum</h4>
<p>Menerbitkan kesimpulan final hanya berdasarkan tabel mentah otomatis tanpa audit enam gerbang.</p>
</details>
</details>

<h2>Daftar Rujukan</h2>
<ol>
  <li>Benjamini, Y., &amp; Hochberg, Y. (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. <em>Journal of the Royal Statistical Society: Series B (Methodological)</em>, 57(1), 289–300.</li>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (Edisi ke-2). Duxbury / Cengage Learning.</li>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (Edisi ke-9). Cengage Learning.</li>
  <li>Nosek, B. A., Ebersole, C. R., DeHaven, A. C., &amp; Mellor, D. T. (2018). The preregistration revolution. <em>Proceedings of the National Academy of Sciences</em>, 115(11), 2600–2606.</li>
  <li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2017). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Pearson.</li>
  <li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. <em>The American Statistician</em>, 70(2), 129–133.</li>
</ol>
