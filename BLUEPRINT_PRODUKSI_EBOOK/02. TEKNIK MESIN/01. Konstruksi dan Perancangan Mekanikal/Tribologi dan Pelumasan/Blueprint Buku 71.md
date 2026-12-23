<h1>Musuh yang Tak Terlihat: Hukum Gesekan Amonton–Coulomb dan Adhesi</h1>
<h2>Daftar Bab Buku 71</h2>
<p><strong>Batas Cakupan:</strong> Hukum gesekan Amonton dan Coulomb; koefisien gesekan statik dan kinetik; faktor yang memengaruhi gesekan (material, beban, kecepatan, pelumasan sekilas); teori adhesi dan junction theory (permukaan asperity, area kontak nyata); gesekan gulir vs geser; gesekan pada roda gigi, bantalan, ulir daya, sabuk, rem, dan mekanisme. Hukum gesekan dan adhesi dibahas di sini; pembentukan film, EHL, dan parameter Λ ada di Buku 76 (Konstruksi dan Perancangan Mekanikal). TIDAK membahas rezim pelumasan (milik Buku 73 (Konstruksi dan Perancangan Mekanikal)), mekanisme keausan (milik Buku 77 (Konstruksi dan Perancangan Mekanikal)), dan pengukuran koefisien gesekan eksperimen (milik Buku 80 (Konstruksi dan Perancangan Mekanikal)).</p>
<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
<li><strong>Bowden, F. P., &amp; Tabor, D. (2001).</strong> <em>The Friction and Lubrication of Solids</em> (Oxford Classic Texts in the Physical Sciences; orig. 1950). Oxford University Press. ISBN 978-0-19-850777-2. <a href="https://global.oup.com/academic/product/the-friction-and-lubrication-of-solids-9780198507772">https://global.oup.com/academic/product/the-friction-and-lubrication-of-solids-9780198507772</a></li>
<li><strong>Bhushan, B. (2013).</strong> <em>Introduction to Tribology</em> (2nd ed.). John Wiley &amp; Sons. ISBN 978-1-119-94453-9. <a href="https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/introduction-to-tribology-2nd-edition-p-9781118403228">https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/introduction-to-tribology-2nd-edition-p-9781118403228</a></li>
<li><strong>Stachowiak, G. W., &amp; Batchelor, A. W. (2013).</strong> <em>Engineering Tribology</em> (4th ed.). Butterworth-Heinemann. ISBN 978-0-12-397047-3. <a href="https://shop.elsevier.com/books/engineering-tribology/stachowiak/978-0-12-397047-3">https://shop.elsevier.com/books/engineering-tribology/stachowiak/978-0-12-397047-3</a></li>
<li><strong>Hutchings, I., &amp; Shipway, P. (2017).</strong> <em>Tribology: Friction and Wear of Engineering Materials</em> (2nd ed.). Butterworth-Heinemann. ISBN 978-0-08-100910-9. <a href="https://shop.elsevier.com/books/tribology/hutchings/978-0-08-100910-9">https://shop.elsevier.com/books/tribology/hutchings/978-0-08-100910-9</a></li>
</ul>
</details>
<details>
<summary><h2>Bab 1: Hukum Gesekan Amonton dan Coulomb untuk Dua Permukaan Kering Bersentuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi klasik gesekan kering makroskopis berdasarkan hukum Amonton dan Coulomb, termasuk independensi terhadap luas kontak semu serta keseimbangan gaya pada bidang datar maupun miring.</p>
<details>
<summary><h3>A. Pengertian Gaya Gesek Kering dan Arah Kerja pada Bidang Kontak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan asal makroskopis gaya gesek tangensial yang menahan gerak relatif dua benda padat kering bersentuhan beserta konvensi tandanya.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi gaya gesek sebagai komponen tangensial gaya reaksi bidang kontak.</li><li>Perbedaan antara arah gaya gesek pada benda bergerak dan benda diam akibat kecenderungan gerak.</li><li>Peran gaya normal N tegak lurus bidang kontak sebagai syarat munculnya gesekan kering.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaya gesek tangensial dilambangkan F_f (newton, N) dan gaya normal dilambangkan N (N). Gaya gesek selalu berlawanan arah terhadap kecepatan relatif atau kecenderungan gerak relatif di antarmuka.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah menentukan arah F_f: (1) identifikasi dua permukaan bersentuhan; (2) tentukan arah gerak atau kecenderungan gerak relatif titik kontak; (3) gambarkan F_f tangensial berlawanan arah tersebut pada diagram benda bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Balok baja 5 kg di atas meja besi datar ditarik ke kanan dengan gaya 8 N namun tetap diam; reaksi gesek dari meja ke balok bernilai 8 N ke kiri. Latihan: gambarkan arah F_f pada roda penggerak mobil yang mempercepat ke kanan.</p>
<h4>Batas Cakupan</h4><p>Membahas definisi makroskopis gesekan kering pada benda kaku; tidak membahas distribusi tegangan kontak mikroskopis atau deformasi elastis lokal.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar bagi perumusan hukum proporsionalitas pada Subbab 1B. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menganggap arah gaya gesek selalu berlawanan dengan arah gerak pusat massa benda, padahal pada roda penggerak tanpa selip gaya gesek statik justru searah percepatan maju.</p>
</details>
<details>
<summary><h3>B. Hukum Pertama Amonton: Kesebandingan Gaya Gesek terhadap Gaya Normal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan hubungan linier F_f = μ·N untuk menghitung gaya gesek pada berbagai beban normal kering.</p>
<h4>Poin bahasan</h4>
<ul><li>Pernyataan hukum pertama Amonton: gaya gesek berbanding lurus dengan beban normal.</li><li>Koefisien gesekan μ sebagai bilangan tak berdimensi hasil eksperimen pasangan bahan.</li><li>Pengaruh penambahan beban mati atau komponen gaya vertikal miring terhadap N.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hukum pertama Amonton: F_f = μ·N, dengan μ tak berdimensi (rasio gaya tangensial terhadap gaya normal).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis kesetimbangan gaya arah tegak lurus bidang (ΣF_y = 0) untuk mencari N; (2) jangan menyamakan N dengan berat mg jika ada gaya dorong miring; (3) kalikan N dengan μ yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Balok 10 kg (g = 9,81 m/s², mg = 98,1 N) ditekan ke bawah oleh gaya tambahan 20 N sehingga N = 118,1 N. Bila μ = 0,40, maka F_f = 0,40 × 118,1 = 47,24 N. Latihan: hitung F_f jika gaya 20 N tadi menarik miring 30° ke atas.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada beban menengah ketika deformasi kontak belum menyebabkan pengelasan atau pelelehan permukaan; batas beban ekstrem dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep F_f dari Subbab 1A menuju hukum independensi luas pada Subbab 1C. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Langsung memakai rumus F_f = μ·m·g tanpa menghitung komponen vertikal gaya tarik miring yang mengurangi nilai gaya normal N.</p>
</details>
<details>
<summary><h3>C. Hukum Kedua Amonton: Independensi Gaya Gesek terhadap Luas Kontak Semu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa perubahan luas tampak permukaan kontak tidak mengubah gaya gesek total pada beban normal konstan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembedaan antara luas kontak semu (apparent area, A_a) dan luas kontak nyata (real area, A_r).</li><li>Mengapa memperlebar bantalan atau ban tidak otomatis memperbesar gaya gesek pada hukum klasik.</li><li>Pengantar kualitatif peran puncak kekasaran (asperities) dalam menanggung beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>A_a adalah luas geometri proyeksi benda (m²), sedangkan A_r adalah jumlah luas puncak asperity yang benar-benar bersentuhan (m²), biasanya A_r ≪ A_a.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah F_f berubah ketika posisi balok diputar dari sisi lebar ke sisi sempit: (1) pastikan massa dan beban normal tetap; (2) periksa pasangan bahan dan kekasaran sama; (3) gunakan F_f = μ·N sehingga gaya gesek tetap sama menurut model Amonton.</p>
<h4>Contoh &amp; latihan</h4><p>Bata besi 20 N memiliki sisi lebar 0,02 m² dan sisi sempit 0,005 m². Pada μ = 0,50, kedua sisi tetap memberi F_f = 0,50 × 20 = 10 N walau tekanan semunya berbeda empat kali lipat (1 kPa vs 4 kPa). Latihan: jelaskan mengapa teori ini nanti memerlukan revisi untuk karet ban pada Bab 18.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada hukum makroskopis klasik dan penjelasan konseptual awal; analisis statistik profil kekasaran dibahas di Buku 72.</p>
<h4>Keterkaitan</h4><p>Menjembatani Subbab 1B dengan penjelasan teori adhesi dan junction pada Bab 4. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Meyakini bahwa rem cakram dengan luas kampas dua kali lebih besar otomatis menggandakan gaya gesek untuk gaya tekan kaliper yang sama (padahal keuntungan utamanya adalah disipasi panas dan pengurangan tekanan keausan).</p>
</details>
<details>
<summary><h3>D. Hukum Coulomb: Independensi terhadap Kecepatan Luncur pada Rentang Rendah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan asumsi Coulomb bahwa gaya gesek kinetik relatif konstan terhadap kecepatan luncur serta mengenali batas berlakunya.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontribusi Coulomb membedakan gesekan diam (statik) dan gesekan gerak (kinetik).</li><li>Asumsi μ_k konstan terhadap kecepatan geser v pada rentang kecepatan sedang.</li><li>Pengaruh kenaikan suhu kontak saat kecepatan sangat tinggi yang mulai menyimpangkan hukum Coulomb.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hukum Coulomb untuk gerak geser kering: F_k = μ_k · N, dengan μ_k relatif bebas dari besarnya kecepatan relatif v pada rentang rendah hingga menengah.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan model Coulomb bila: (1) antarmuka kering tanpa film pelumas hidrodinamik; (2) kecepatan luncur tidak menimbulkan pemanasan gesek berlebihan; (3) hitung energi terdisipasi sebagai E_f = F_k · s atau daya panas P_f = F_k · v.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mekanisme geser baja kering (N = 200 N, μ_k = 0,30), gaya gesek tetap sekitar 60 N saat bergerak 0,2 m/s maupun 0,8 m/s, namun daya panasnya melonjak empat kali lipat dari 12 W menjadi 48 W. Latihan: hitung panas per detik jika kecepatan dinaikkan menjadi 1,5 m/s.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup penurunan μ akibat pelapisan film cair (kurva Stribeck milik Buku 73) ataupun fenomena stick-slip mendalam (Bab 9).</p>
<h4>Keterkaitan</h4><p>Melengkapi hukum pertama dan kedua Amonton serta menjadi pengantar perbedaan μ_s dan μ_k pada Bab 2. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap gaya gesek konstan berarti daya panas akibat gesekan juga konstan; kenyataannya daya panas selalu proporsional terhadap kecepatan.</p>
</details>
<details>
<summary><h3>E. Sudut Gesek dan Keseimbangan Balok pada Bidang Miring</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan sudut kemiringan kritis θ_c tempat benda mulai meluncur menggunakan hubungan tan θ_c = μ_s.</p>
<h4>Poin bahasan</h4>
<ul><li>Penurunan persamaan kesetimbangan pada bidang miring sudut θ.</li><li>Definisi sudut gesek statik (angle of repose) φ_s = arctan(μ_s).</li><li>Konsep kerucut gesek (friction cone) untuk menguji kondisi mengunci diri (self-locking).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada bidang miring: N = m·g·cos θ dan komponen gaya berat sejajar bidang = m·g·sin θ. Kondisi batas mulai meluncur: tan θ_c = μ_s, sehingga θ_c = arctan(μ_s).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur uji bidang miring: (1) hitung tan θ dari geometri tinggi/alas; (2) bandingkan dengan μ_s; (3) bila tan θ ≤ μ_s benda tetap diam; bila tan θ &gt; μ_s benda meluncur dengan percepatan a = g(sin θ − μ_k cos θ).</p>
<h4>Contoh &amp; latihan</h4><p>Papan baja dengan blok besi memiliki μ_s = 0,45 dan μ_k = 0,35. Sudut kritis mulai meluncur adalah θ_c = arctan(0,45) ≈ 24,23°. Jika bidang dimiringkan ke 30°, percepatan turun adalah 9,81(0,5 − 0,35 × 0,866) ≈ 1,93 m/s². Latihan: tentukan sudut kritis jika μ_s = 0,60.</p>
<h4>Batas Cakupan</h4><p>Asumsi bidang kaku dan tidak terjadi guling (benda cukup lebar dibanding tingginya); kondisi guling dibahas terpisah pada statika.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1 dan menjadi dasar eksperimen penentuan μ_s sederhana pada Bab 2. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menggunakan μ_k untuk mencari sudut mulai bergerak, atau memakai sin θ_c = μ_s alih-alih tan θ_c = μ_s.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Koefisien Gesekan Statik dan Kinetik serta Selisih Nilainya pada Satu Pasangan Bahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan secara kuantitatif koefisien gesekan statik (μ_s) dan kinetik (μ_k), mekanisme penguatan kontak diam (aging), serta dampaknya pada start mesin dan sistem rem.</p>
<details>
<summary><h3>A. Mekanisme Fisik Perbedaan μ_s dan μ_k pada Antarmuka Logam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa nilai μ_s umumnya lebih tinggi dari μ_k akibat pembentukan ikatan diam dan pertumbuhan asperity selama waktu tinggal.</p>
<h4>Poin bahasan</h4>
<ul><li>Peran waktu diam (dwell time) dalam meningkatkan luas kontak nyata akibat rangkak (creep) plastik lokal.</li><li>Pecahnya jembatan adhesi mikro saat gerak mulai berlangsung.</li><li>Perbandingan nilai tipikal μ_s dan μ_k pada baja–baja, baja–perunggu, dan aluminium–baja kering.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien gesekan statik μ_s = F_s,max / N dan kinetik μ_k = F_k / N, dengan umumnya μ_s &gt; μ_k untuk permukaan logam bersih atau teroksidasi ringan.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi gaya pemicu gerak: (1) pastikan sistem diam untuk memakai μ_s; (2) setelah gerak meluncur dimulai, segera beralih ke μ_k; (3) catat jeda waktu diam karena ikatan kontak menguat seiring logaritma waktu pada beberapa material.</p>
<h4>Contoh &amp; latihan</h4><p>Baja lunak kering di atas baja lunak memiliki nilai tipikal μ_s ≈ 0,74–0,80 dan μ_k ≈ 0,57. Untuk beban 500 N, gaya awal memecah diam sekitar 370 N, namun setelah bergerak hanya dibutuhkan sekitar 285 N. Latihan: hitung selisih persentase gaya start terhadap gaya luncur.</p>
<h4>Batas Cakupan</h4><p>Angka nilai μ merupakan rentang referensi literatur dan sensitif terhadap kebersihan permukaan serta kelembapan; pengujian laboratorium berada di Buku 80.</p>
<h4>Keterkaitan</h4><p>Meneruskan Bab 1 ke pemahaman energi start dan lonjakan torsi pada Subbab 2C. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu nilai tunggal μ di buku saku untuk menganalisis transisi dari diam ke meluncur sehingga torsi motor awal dirancang terlalu kecil.</p>
</details>
<details>
<summary><h3>B. Bentuk Kurva Gaya Gesek terhadap Perpindahan dan Waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca profil gaya tangensial dari kondisi diam elastis, puncak statik (breakaway force), hingga plato kinetik.</p>
<h4>Poin bahasan</h4>
<ul><li>Zona geser mikro (pre-sliding micro-displacement) sebelum selip makro.</li><li>Definisi gaya lepas atau breakaway force pada puncak kurva.</li><li>Fluktuasi sinyal gaya kinetik akibat patah-sambung asperity acak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>F_breakaway adalah nilai maksimum gaya tangensial tepat sebelum perpindahan makro dimulai; rasio puncak terhadap plato kinetik sering ditulis μ_s / μ_k.</p>
<h4>Rumus &amp; prosedur</h4><p>Interpretasi grafik uji geser: (1) kenali kemiringan linear awal sebagai kekakuan tangensial kontak; (2) baca puncak sebagai F_s,max; (3) ambil nilai rata-rata zona gerak stabil sebagai F_k.</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji blok besi 100 N yang ditarik pegas, gaya naik linier hingga puncak 62 N (μ_s = 0,62) lalu turun ke rata-rata 44 N (μ_k = 0,44) saat meluncur. Rasio lonjakan mencapai 1,41. Latihan: gambarkan kurva kualitatif bila permukaan diberi oli tipis sehingga μ_s dan μ_k mendekat.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembacaan kurva gaya-waktu konseptual; perancangan sensor load cell dan akuisisi data berada di Buku 80.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar langsung fenomena osilasi stick-slip pada Bab 9. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira tidak ada perpindahan sama sekali sebelum gaya mencapai F_s,max, padahal terjadi pergeseran elastis skala mikrometer.</p>
</details>
<details>
<summary><h3>C. Implikasi Rasio μ_s / μ_k terhadap Torsi Start dan Kejut Mekanis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kelebihan gaya atau torsi yang harus disediakan penggerak untuk memulai gerak beban berat kering.</p>
<h4>Poin bahasan</h4>
<ul><li>Lonjakan gaya percepatan seketika setelah benda lepas dari kondisi statik.</li><li>Pengaruh rasio μ_s / μ_k tinggi terhadap getaran awal meja mesin perkakas.</li><li>Strategi pemilihan material pelapis (seperti PTFE) yang merapatkan jarak μ_s dan μ_k.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketika gaya tarik F_tarik = μ_s · N tepat melepaskan benda, gaya bersih seketika menjadi ΔF = (μ_s − μ_k)·N, sehingga percepatan awal melompat a_0 = (μ_s − μ_k)·N / m.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lonjakan awal: (1) tentukan beban normal N dan massa gerak m; (2) hitung ΔF = (μ_s − μ_k)·N; (3) bagi dengan m untuk melihat besarnya hentakan awal; (4) jika hentakan tak diinginkan, pilih material kontak dengan selisih μ_s − μ_k kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Gerobak rel bermassa 200 kg (N = 1.962 N) dengan μ_s = 0,40 dan μ_k = 0,25 ditarik hingga tepat lepas (784,8 N). Sesaat setelah bergerak, ΔF = 0,15 × 1.962 = 294,3 N menghasilkan hentakan percepatan 1,47 m/s². Latihan: hitung ulang jika bantalan diganti PTFE (μ_s ≈ 0,06, μ_k ≈ 0,05).</p>
<h4>Batas Cakupan</h4><p>Mencakup analisis percepatan sesaat benda kaku; tidak membahas respons dinamika struktur fleksibel multi-derajat kebebasan.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan pemakaian gesekan pada luncuran mesin perkakas di Bab 13 dan kontrol stick-slip di Bab 9. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Merancang motor hanya untuk mengatasi daya gesek kinetik jalan tanpa memeriksa torsi lepas statik (breakaway torque).</p>
</details>
<details>
<summary><h3>D. Pengaruh Waktu Diam (Static Aging) dan Kebersihan Antarmuka</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis bagaimana durasi diam dan pembentukan lapisan oksida mengubah nilai μ_s dari waktu ke waktu.</p>
<h4>Poin bahasan</h4>
<ul><li>Pertumbuhan ikatan kimia dan rangkak mikro ketika dua logam diam berbeban lama.</li><li>Efek korosi lekat (stiction) pada lingkungan lembap atau berdebu.</li><li>Pengaruh pembersihan pelarut (ultrahigh vacuum vs udara ruangan) terhadap kenaikan tajam μ_s.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju kenaikan statik sering didekati secara logaritmik: μ_s(t) = μ_0 + c·ln(1 + t/t_0), dengan t adalah waktu diam (s) dan c parameter bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada sistem yang lama menganggur (mesin musiman): (1) gunakan faktor keamanan torsi start tambahan; (2) hindari pasangan logam identik yang mudah menyatu akibat korosi diam; (3) jadwalkan pemutaran berkala atau lapisan pencegah karat.</p>
<h4>Contoh &amp; latihan</h4><p>Sepasang baja tahan karat yang ditekan diam selama 1 jam pada suhu kamar mengalami kenaikan μ_s ringan dibanding kontak 1 detik, sedangkan logam bersih murni dalam ruang hampa dapat mengalami pengelasan dingin dengan μ &gt; 1,0. Latihan: sebutkan dua contoh mesin yang sering mengalami stiction setelah berhenti lama.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan kimia korosi elektrokimia penuh atau tribo-korosi laut.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sifat lapisan oksida permukaan dengan teori adhesi pada Bab 4 dan Bab 6. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai μ_s dari katalog laboratorium kering langsung berlaku tanpa cadangan pada poros yang diam berbulan-bulan di gudang lembap.</p>
</details>
<details>
<summary><h3>E. Menghitung Kebutuhan Gaya Penggerak Dua Tahap (Start vs Operasi Kontinu)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun perbandingan kebutuhan gaya dan daya mekanis antara fase start statik dan fase operasi kinetik kontinu.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan profil beban siklus kerja: mulai, jalan stabil, dan berhenti.</li><li>Pemilihan cadangan daya aktuator berdasarkan F_s,max dan kecepatan operasi.</li><li>Efisiensi mekanis dasar pada lintasan luncur datar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daya mekanis kontinu dihitung P = F_k · v = μ_k · N · v (watt, W), sedangkan gaya puncak aktuator minimal F_act ≥ F_s,max = μ_s · N.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah perancangan aktuator geser: (1) hitung F_s,max untuk memilih kapasitas gaya puncak atau torsi awal; (2) hitung P_k untuk memilih daya kontinu dan pendinginan; (3) periksa apakah rasio F_s,max / F_k memicu risiko lonjakan awal.</p>
<h4>Contoh &amp; latihan</h4><p>Meja geser 80 kg (N = 784,8 N) berkecepatan 0,5 m/s dengan μ_s = 0,22 dan μ_k = 0,14 membutuhkan gaya awal F_s = 172,7 N, gaya jalan F_k = 109,9 N, dan daya jalan P = 54,9 W. Latihan: hitung gaya awal dan daya jalan bila beban ditambah 40 kg.</p>
<h4>Batas Cakupan</h4><p>Membatasi perhitungan pada beban geser linear ideal tanpa efisiensi kotak roda gigi atau kehilangan bantalan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan mempersiapkan telaah faktor material, beban, serta kecepatan pada Bab 3. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menghitung daya kontinu menggunakan μ_s sehingga ukuran motor dan konsumsi daya terestimasi jauh lebih besar dari kebutuhan nyata.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Faktor yang Memengaruhi Gesekan: Material, Beban, Kecepatan, dan Kehadiran Pelumas Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan variabel operasi dan lingkungan utama yang menggeser koefisien gesekan menjauh dari nilai tabel standar, sebagai pengantar sebelum memasuki teori adhesi mikroskopis.</p>
<details>
<summary><h3>A. Pengaruh Pasangan Material: Logam Sejenis versus Tak Sejenis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kecenderungan gesekan dan lekatan antara pasangan logam identik yang mudah larut padat versus pasangan logam berbeda struktur.</p>
<h4>Poin bahasan</h4>
<ul><li>Kecenderungan adhesi tinggi pada pasangan logam identik (misalnya baja–baja kering).</li><li>Manfaat pasangan tak sejenis seperti baja keras dengan perunggu atau besi cor grafit.</li><li>Peran struktur kristal (HCP seperti kobalt vs FCC seperti aluminium/tembaga) terhadap gesekan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompatibilitas metalurgi (mutual solubility) memengaruhi kekuatan sambungan adhesif antarmuka: pasangan logam yang saling larut cenderung memberi μ dan keausan lebih tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan pasangan geser awal: (1) hindari dua komponen logam lunak identik tanpa pelumas; (2) pasangkan logam keras dengan paduan lunak berfase pelumas padat (contoh: grafit pada besi cor kelabu); (3) pertimbangkan keramik atau polimer bila pelumasan cair dilarang.</p>
<h4>Contoh &amp; latihan</h4><p>Besi cor kelabu terhadap baja memiliki gesekan dan ketahanan lecet jauh lebih baik dibanding baja lunak terhadap baja lunak karena serpihan grafit bebas bertindak sebagai pelumas padat alami. Latihan: pilih satu pasangan material terbaik untuk busing engsel pintu kering tanpa perawatan.</p>
<h4>Batas Cakupan</h4><p>Analisis metalurgi fase padat rinci dibahas pada rumpun Material Teknik; bab ini fokus pada tren koefisien gesek.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke mekanisme kekuatan geser sambungan pada Bab 4. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memilih dua komponen baja identik dengan kekerasan sama karena alasan penyederhanaan stok gudang, sehingga timbul risiko macet akibat pengelasan dingin.</p>
</details>
<details>
<summary><h3>B. Pengaruh Beban Normal dan Perubahan Rezim Deformasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kondisi ketika kenaikan beban normal mulai mengubah respon elastis ke deformasi plastis dan menggeser nilai μ.</p>
<h4>Poin bahasan</h4>
<ul><li>Rentang beban sedang saat hukum Amonton akurat.</li><li>Efek beban sangat ringan di mana gaya tarik permukaan (adhesi kapiler/van der Waals) menjadi dominan.</li><li>Efek beban sangat berat saat oksida pecah dan logam induk saling mengunci.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio beban terhadap luas kontak nyata mengendalikan tekanan kontak p_r; transisi terjadi saat p_r mendekati kekerasan material H (Pa atau MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi pengaruh beban: (1) periksa apakah tekanan nominal p_a = N / A_a jauh di bawah batas luluh material lunak; (2) bila tekanan naik ekstrem, antisipasi pecahnya film oksida dan kenaikan tajam μ.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kontak logam baja berlapis oksida tipis, di beban ringan oksida utuh menjaga μ ≈ 0,4–0,5; ketika beban diperbesar hingga lapisan oksida terkelupas, kontak logam–logam murni menaikkan μ mendekati 0,8–1,0. Latihan: jelaskan secara kualitatif mengapa perubahan μ saat beban naik ekstrem relevan pada proses pembentukan logam.</p>
<h4>Batas Cakupan</h4><p>Uraian rinci batas hukum Coulomb ekstrem dipelajari penuh pada Bab 19.</p>
<h4>Keterkaitan</h4><p>Melengkapi hukum pertama Amonton (Subbab 1B) dengan kesadaran rezim beban. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Mengekstrapolasi hasil uji beban 10 N ke rancangan komponen berbeban 50 kN tanpa memeriksa apakah lapisan oksida permukaan bertahan.</p>
</details>
<details>
<summary><h3>C. Pengaruh Kecepatan Luncur dan Pemanasan Gesek (Flash Temperature)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dampak kenaikan kecepatan luncur terhadap suhu sesaat di puncak asperity dan pelunakan material lokal.</p>
<h4>Poin bahasan</h4>
<ul><li>Konversi energi gesek menjadi panas terlokalisasi di titik kontak nyata.</li><li>Konsep suhu kilat (flash temperature) yang jauh melampaui suhu rata-rata badan benda.</li><li>Penurunan kekerasan lokal dan oksidasi cepat akibat kecepatan tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daya panas gesek persatuan luas semu adalah q" = μ · p_a · v (W/m²), di mana p_a tekanan nominal (Pa) dan v kecepatan luncur (m/s).</p>
<h4>Rumus &amp; prosedur</h4><p>Perkirakan risiko termal permukaan dengan 3 langkah: (1) hitung parameter p·v sebagai indikator awal keparahan panas; (2) bandingkan dengan batas p·v material (khususnya polimer seperti PTFE/nilon); (3) bila tinggi, tambahkan jalur pendinginan atau pelumas.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan polimer dengan p_a = 1,0 MPa dan v = 0,5 m/s memiliki nilai pv = 0,5 MPa·m/s. Jika kecepatan digandakan menjadi 1,5 m/s, pv melonjak menjadi 1,5 MPa·m/s dan dapat melampaui batas leleh polimer bila tanpa pendinginan. Latihan: hitung q" untuk kampas rem saat p_a = 0,8 MPa, v = 12 m/s, dan μ = 0,38.</p>
<h4>Batas Cakupan</h4><p>Perhitungan numerik temperatur kilat Blok–Jaeger rinci berada di rumpun perpindahan kalor dan tribologi lanjut.</p>
<h4>Keterkaitan</h4><p>Terkait erat dengan penurunan μ rem panas (brake fade) pada Bab 16. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengukur suhu badan blok dengan termometer luar lalu menyimpulkan suhu puncak asperity masih rendah, padahal di antarmuka panas bisa menembus ratusan derajat.</p>
</details>
<details>
<summary><h3>D. Pengaruh Kelembapan, Suhu Ruang, dan Gas Lingkungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis bagaimana molekul air, oksigen, dan debu di atmosfer mengubah lapisan tipis permukaan dan menggeser gesekan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembentukan lapisan uap air tipis dan gaya kapiler pada kontak halus di udara lembap.</li><li>Peran oksigen dalam memperbarui lapisan oksida pelindung.</li><li>Dampak debu abrasif atau suhu sangat rendah terhadap gesekan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelembapan relatif (RH, %) memengaruhi ketebalan lapisan air teradsorpsi pada permukaan padat; oksidasi ulang bergantung pada tekanan parsial oksigen lingkungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Checklist lingkungan untuk desain kontak kering: (1) catat suhu kerja dan kelembapan lingkungan operasi; (2) periksa kemungkinan masuknya debu atau pasir; (3) pilih pasangan bahan yang tidak sensitif terhadap uap air (misalnya hindari grafit biasa di ruang hampa kering).</p>
<h4>Contoh &amp; latihan</h4><p>Sikat karbon grafit pada motor listrik bekerja sangat mulus di udara lembap karena uap air membantu bidang geser grafit meluncur mudah; di ketinggian tinggi atau ruang hampa kering, gesekan dan ausnya melonjak drastis. Latihan: jelaskan mengapa rem kendaraan cenderung sedikit berubah performa setelah melewati genangan air.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem kedap debu (seal) yang dibahas pada elemen mesin atau Buku 79.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sifat lapisan permukaan pada Bab 6 dengan variasi nilai μ di lapangan. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan data koefisien gesek dari ruang ber-AC stabil (RH 45%) berlaku identik di lingkungan luar ruangan berdebu atau tropis lembap.</p>
</details>
<details>
<summary><h3>E. Kehadiran Pelumas Tipis Sekilas: Dari Kering ke Batas Film</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami secara ringkas bagaimana lapisan tipis minyak, gemuk, atau pelumas padat memutus kontak logam langsung dan menurunkan nilai μ.</p>
<h4>Poin bahasan</h4>
<ul><li>Perubahan tajam nilai μ dari kontak logam kering (~0,5–0,8) ke kontak terlumasi tipis (~0,08–0,15).</li><li>Fungsi molekul pelumas membentuk lapisan pembatas bertegangan geser rendah.</li><li>Batas cakupan tegas terhadap rezim pelumasan Stribeck yang dipelajari pada Buku 73.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Secara ringkas, dengan pelumas tipis kekuatan geser antarmuka τ_i turun jauh di bawah kekuatan geser logam induk τ_m sehingga μ = τ_i / H ikut turun drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat menilai kondisi antarmuka: (1) bedakan antarmuka benar-benar kering (bebas minyak) dari terlumasi tipis akibat sidik jari atau sisa oli pabrik; (2) jangan mencampur data katalog terlumasi ke desain rem atau sambungan baut yang mengandalkan gesekan kering.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah baut baja yang tampak 'kering' namun terkena lapisan tipis oli pencegah karat dapat mengalami penurunan μ dari ~0,20 menjadi ~0,12, sehingga torsi pengencangan yang sama justru menghasilkan gaya tarik baut 60% lebih tinggi dan berisiko memutus baut. Latihan: sebutkan dua komponen mesin yang justru rusak bila terkena sedikit oli.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kurva Stribeck, bilangan Hersey, ataupun rezim hidrodinamik/EHL (milik Buku 73 dan Buku 76).</p>
<h4>Keterkaitan</h4><p>Menutup tinjauan makroskopis Bab 1–3 dan membuka teori adhesi mikroskopis pada Bab 4. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menyebut semua keberadaan minyak sebagai 'pelumasan hidrodinamik', padahal selapis tipis oli hanya bekerja pada rezim batas (boundary).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Teori Adhesi dan Model Sambungan (Junction Theory) Bowden–Tabor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model fisik Bowden–Tabor yang menjelaskan asal mula hukum Amonton dari skala puncak kekasaran (asperity), luas kontak nyata plastis, dan pemutusan sambungan mikro.</p>
<details>
<summary><h3>A. Luas Kontak Nyata (A_r) pada Deformasi Plastis Puncak Asperity</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan hubungan A_r = N / H untuk puncak kekasaran logam lunak yang mengalami luluh plastis lokal saat diberi beban normal.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa dua permukaan rata secara kasatmata tetap hanya bersentuhan di puncak-puncak tertinggi.</li><li>Asumsi tekanan kontak nyata sama dengan kekerasan indentasi H material lebih lunak.</li><li>Mengapa A_r berbanding lurus dengan beban N dan bebas dari luas semu A_a.</li></ul>
<h4>Definisi &amp; notasi</h4><p>A_r = N / H, dengan N beban normal (N), H kekerasan penetrasi material lunak (Pa atau N/m²), dan A_r luas kontak nyata (m²).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung A_r: (1) identifikasi material mana yang lebih lunak pada pasangan kontak; (2) konversi kekerasan material tersebut (misal Brinell/Vickers) ke satuan Pa (1 MPa = 10⁶ N/m²); (3) hitung A_r = N / H dan bandingkan rasio A_r / A_a.</p>
<h4>Contoh &amp; latihan</h4><p>Blok baja lunak (H ≈ 1.500 MPa = 1,5 × 10⁹ Pa) diberi beban N = 150 N pada pelat dengan luas semu A_a = 100 cm² = 0,01 m². Luas kontak nyatanya hanya A_r = 150 / 1,5×10⁹ = 1,0×10⁻⁷ m² (0,1 mm²)—sekitar 1/100.000 dari luas semu! Latihan: hitung A_r untuk pin aluminium (H = 400 MPa) berbeban 80 N.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada model plastis ideal logam; deformasi elastis multi-asperity (Greenwood–Williamson) dibahas secara mendalam pada Buku 72.</p>
<h4>Keterkaitan</h4><p>Memberi bukti fisik langsung atas hukum kedua Amonton pada Subbab 1C. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menghitung tekanan kontak dengan membagi beban oleh luas semu lalu terkejut ketika keausan atau pengelasan lokal terjadi meski tekanan semu tampak sangat kecil.</p>
</details>
<details>
<summary><h3>B. Komponen Gesekan Adhesi dan Kekuatan Geser Antarmuka (τ)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan persamaan μ_a = τ / H dari gaya yang dibutuhkan untuk memutus sambungan adhesif seluas A_r.</p>
<h4>Poin bahasan</h4>
<ul><li>Terbentuknya ikatan mikro (cold welding / junction) di area kontak nyata.</li><li>Hubungan gaya gesek adhesi F_a = A_r · τ terhadap kekuatan geser antarmuka τ.</li><li>Substitusi A_r = N / H yang memulihkan bentuk hukum Amonton F_a = (τ / H) · N.</li></ul>
<h4>Definisi &amp; notasi</h4><p>F_a = A_r · τ = (τ / H) · N, sehingga komponen adhesi koefisien gesekan adalah μ_a = τ / H (tak berdimensi).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi μ_a: (1) tentukan kekuatan geser antarmuka τ (Pa) dari sifat bahan atau film pelapis; (2) tentukan kekerasan luluh H (Pa) dari material lunak penanggung beban; (3) hitung rasio τ / H.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk logam murni, τ ≈ 0,5·σ_y dan H ≈ 3·σ_y sehingga τ / H ≈ 0,17 (masih jauh di bawah nilai uji vakum karena penyatuan sambungan!). Bila dilapisi logam tipis lunak (seperti indium atau timah dengan τ rendah) di atas baja keras (H tinggi), rasio τ / H turun jauh lebih rendah. Latihan: hitung μ_a hipotetis bila τ = 120 MPa dan H = 1.200 MPa.</p>
<h4>Batas Cakupan</h4><p>Model dua suku sederhana belum menyertakan efek pembajakan (plowing) yang dibahas pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Melanjutkan rumus A_r dari Subbab 4A menuju mekanisme pertumbuhan sambungan di Subbab 4C. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Mengira μ_a kecil membutuhkan material lunak seluruhnya; sebenarnya kombinasi ideal adalah substrat sangat keras (H tinggi) dengan lapisan sangat tipis berkekuatan geser rendah (τ rendah).</p>
</details>
<details>
<summary><h3>C. Pertumbuhan Sambungan (Junction Growth) di Bawah Tegangan Gabungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa nilai μ logam bersih bisa melebihi 1,0 melalui mekanisme pertumbuhan luas kontak nyata akibat tegangan geser ditambah tegangan normal.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa prediksi sederhana τ / H ≈ 0,17 gagal pada logam bersih tanpa oksida.</li><li>Kriteria luluh von Mises gabungan p² + α·τ² = p_0² pada puncak asperity.</li><li>Pertumbuhan luas kontak A_r secara tajam saat gaya tangensial mulai diterapkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hubungan tegangan gabungan pada model Bowden–Tabor: p² + α·s² = p_0², di mana p tegangan normal aktual, s tegangan geser aktual, dan α konstanta geometri (biasanya α ≈ 9–25).</p>
<h4>Rumus &amp; prosedur</h4><p>Analisis kualitatif: ketika tegangan geser s naik saat benda hendak bergerak, agar tetap memenuhi kriteria luluh, tekanan normal aktual p harus turun; karena beban N konstan, luas kontak nyata A_r = N / p otomatis membesar drastis sebelum sambungan akhirnya putus.</p>
<h4>Contoh &amp; latihan</h4><p>Jika permukaan tembaga–tembaga dibersihkan sempurna dalam ruang hampa sehingga tidak ada film oksida pemutus ikatan, pertumbuhan sambungan dapat membuat A_r melonjak berlipat ganda sehingga menghasilkan koefisien gesek terukur μ &gt; 2,0 hingga terjadi macet (seizure). Latihan: jelaskan mengapa sedikit lapisan oksida atau kontaminan langsung menghentikan pertumbuhan sambungan ekstrem ini.</p>
<h4>Batas Cakupan</h4><p>Penurunan tensor tegangan plastis 3D penuh dibahas pada mekanika kontinum; di sini fokus pada intuisi fisis rasio α.</p>
<h4>Keterkaitan</h4><p>Menjelaskan anomali nilai μ logam murni pada Subbab 4B dan bertaut dengan peran oksida di Bab 6. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menganggap A_r tetap konstan dari awal beban normal dipasang hingga detik benda mulai meluncur.</p>
</details>
<details>
<summary><h3>D. Pemutusan Sambungan (Junction Shearing) dan Pengaruh Kekerasan Relatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis di mana bidang patahan geser terjadi—di antarmuka atau di dalam logam lunak—serta hubungannya dengan perpindahan material.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga skenario kekuatan sambungan: lebih lemah dari kedua logam, di antara keduanya, atau lebih kuat (pengerasan kerja).</li><li>Perpindahan material (material transfer) ketika patahan terjadi di dalam logam lunak.</li><li>Pengaruh permukaan akhir dan orientasi geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bila kekuatan sambungan τ_j &lt; τ_lunak, pemutusan berlangsung bersih di antarmuka dengan keausan rendah; bila τ_j &gt; τ_lunak, patahan terjadi di dalam logam lunak meninggalkan serpihan menempel.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan logika perbandingan tiga angka: bandingkan kekuatan geser antarmuka (lapisan kontaminan/oksida), logam A, dan logam B untuk memprediksi lokasi patahan dan risiko perpindahan material.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bantalan baja keras dengan selongsong timbal-perunggu, ikatan timbal tipis memiliki kekuatan geser lebih rendah dibanding baja sehingga patahan terjadi rapi di lapisan lunak tanpa menggores poros baja yang mahal. Latihan: sebutkan kerugian bila sambungan justru patah jauh di dalam material poros.</p>
<h4>Batas Cakupan</h4><p>Mekanisme kehilangan volume keausan adhesif (persamaan Archard) dipelajari penuh di Buku 77.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar bagi peran film tipis permukaan pada Bab 6 dan batas keausan pada Buku 77. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menyamakan kekuatan adhesi dengan kekerasan saja; adhesi juga ditentukan oleh komposisi kimia dan keberadaan film tipis di antarmuka.</p>
</details>
<details>
<summary><h3>E. Evaluasi Batas Model Adhesi Bowden–Tabor Sederhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai keberhasilan dan keterbatasan model adhesi klasik pada polimer, keramik, maupun permukaan berfilm tebal.</p>
<h4>Poin bahasan</h4>
<ul><li>Kekuatan model: menjelaskan hukum Amonton pertama dan kedua secara fisik dan elegan.</li><li>Keterbatasan: mengabaikan komponen pembajakan (plowing), deformasi elastis, serta energi permukaan (gaya van der Waals).</li><li>Mengapa model ini membutuhkan suku tambahan pada kontak kasar–lunak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model total gesekan kering dua suku: μ_total = μ_adhesi + μ_plowing (diperkenalkan lengkap pada Bab 5).</p>
<h4>Rumus &amp; prosedur</h4><p>Sebelum memakai model Bowden–Tabor murni untuk prediksi, periksa 3 syarat: (1) kontak didominasi logam; (2) asperity relatif tumpul (tidak ada partikel tajam membajak); (3) beban cukup tinggi untuk luluh plastis lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Bola baja keras halus di atas balok timbal lunak tetap menghasilkan gesekan tinggi meski dilumasi tipis; penyebabnya bukan adhesi melainkan bola yang membajak alur plastis di permukaan timbal—komponen yang tidak tercakup model adhesi murni. Latihan: tentukan satu contoh kontak non-logam yang gagal dijelaskan oleh model plastis murni.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup nanotribologi skala atom (AFM) atau teori kontak JKR/DMT lengkap.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka pembahasan komponen pembajakan (plowing) pada Bab 5. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap seluruh gaya gesek kering berasal dari adhesi semata sehingga mengabaikan peran goresan mekanis permukaan.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Komponen Pembajakan (Plowing) dan Deformasi Asperity pada Gesekan Total</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen mekanis kedua dari gaya gesek kering—pembajakan (plowing) oleh puncak asperity keras atau partikel asing—beserta analisis dua suku μ = μ_a + μ_p.</p>
<details>
<summary><h3>A. Model Dua Suku Gaya Gesek Kering: Adhesi ditambah Pembajakan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan gaya adhesi antarmuka dan gaya pembajakan mekanis menjadi satu kerangka gesekan kering yang lebih realistis.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembedaan mekanisme molekul (adhesi) dan mekanisme mekanis-geometris (pembajakan).</li><li>Persamaan gabungan F_f = F_a + F_p = A_r·τ + A_p·H.</li><li>Proporsi kontribusi adhesi versus pembajakan tergantung kekasaran dan rasio kekerasan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>μ_total = μ_a + μ_p = (F_a + F_p) / N, di mana F_a gaya pemutus ikatan adhesif dan F_p gaya pendorong material saat membentuk alur.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi kontribusi dominan: (1) jika permukaan sangat halus dan bersih, μ_a dominan; (2) jika satu permukaan jauh lebih keras dan runcing atau terdapat pasir/gram, μ_p menjadi signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pengujian pin baja kasar (μ_p ≈ 0,12) menggores pelat aluminium teroksidasi tipis (μ_a ≈ 0,25), koefisien gesek total mencapai 0,37. Saat kekasaran pin dipoles halus, μ_p turun mendekati 0,02 sehingga μ_total turun menjadi 0,27. Latihan: identifikasi skenario mana yang lebih efisien diturunkan lewat pelumasan versus pemolesan permukaan.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada gesekan kering satu lintasan (single pass) sebelum efek kelelahan permukaan berulang.</p>
<h4>Keterkaitan</h4><p>Melanjutkan batas model adhesi murni dari Subbab 4E. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Mengira menambah minyak pelumas otomatis menghapus seluruh gesekan akibat alur pembajakan kasar, padahal minyak hanya menekan suku μ_a.</p>
</details>
<details>
<summary><h3>B. Geometri Asperity Kerucut Keras yang Membajak Material Lunak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung nilai teoretis μ_p sebagai fungsi sudut kemiringan asperity kerucut θ yang bergerak di atas permukaan lunak.</p>
<h4>Poin bahasan</h4>
<ul><li>Penurunan gaya normal dan gaya dorong horizontal menggunakan luas proyeksi vertikal dan horizontal kerucut.</li><li>Hasil klasik μ_p = (2 / π) · tan θ untuk asperity kerucut bersudut serang θ.</li><li>Sensitivitas tajam μ_p terhadap ketajaman permukaan keras.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kerucut kaku bersudut kemiringan θ terhadap bidang datar: μ_p = (2 / π) · tan θ (≈ 0,637 · tan θ), dengan θ dalam radian atau derajat.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan estimasi: (1) ukur sudut kemiringan rata-rata puncak asperity dari profil permukaan; (2) pastikan kekerasan benda keras jauh di atas benda lunak; (3) substitusikan θ ke rumus (2/π)·tan θ.</p>
<h4>Contoh &amp; latihan</h4><p>Asperity tumpul permukaan mesin halus umumnya memiliki θ ≈ 5° sehingga μ_p = (2/π)·tan(5°) ≈ 0,056. Sebaliknya, butiran abrasif tajam bersudut θ = 30° memberi μ_p = (2/π)·tan(30°) ≈ 0,368—lebih dari enam kali lipat! Latihan: hitung μ_p untuk asperity kerucut bersudut θ = 12°.</p>
<h4>Batas Cakupan</h4><p>Asumsi deformasi plastis sempurna tanpa penumpukan material (pile-up) di depan kerucut dan mengabaikan efek sudut serang ekstrem.</p>
<h4>Keterkaitan</h4><p>Menghubungkan geometri kekasaran (dibahas lanjut di Buku 72) dengan komponen mekanis gesekan. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memakai rumus sudut puncak dari vertikal sebagai pengganti sudut kemiringan dari horizontal sehingga nilai tan θ menjadi terbalik.</p>
</details>
<details>
<summary><h3>C. Pembajakan oleh Partikel Ketiga (Third-Body Particles)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan lonjakan gaya gesek ketika debu, pasir silika, atau serpihan keausan keras terperangkap di antara dua permukaan bergerak.</p>
<h4>Poin bahasan</h4>
<ul><li>Asal partikel ketiga: debu lingkungan, produk oksidasi keras, dan gram keausan.</li><li>Transisi dari gesekan luncur murni ke penggoresan abrasif dua-benda atau tiga-benda.</li><li>Mengapa penyaringan udara/pelumas dan perapat (seal) penting mengendalikan μ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partikel ketiga keras bertindak sebagai baji abrasif yang meningkatkan μ_p dan memicu alur gores searah gerak.</p>
<h4>Rumus &amp; prosedur</h4><p>Diagnosa lonjakan gesekan tak terduga: (1) periksa perubahan warna/serbuk di sekitar jalur kontak; (2) amati apakah muncul goresan paralel tajam di permukaan lunak; (3) bila ya, prioritas perbaikan adalah pembersihan dan pencegahan masuknya partikel asing.</p>
<h4>Contoh &amp; latihan</h4><p>Masuknya debu kuarsa (kekerasan jauh melampaui baja karbon) pada rel luncur terbuka langsung menaikkan gaya geser dari μ ≈ 0,18 ke &gt; 0,45 sekaligus menciptakan suara geritan kasar. Latihan: sebutkan dua komponen mesin harian yang rentan mengalami gesekan third-body.</p>
<h4>Batas Cakupan</h4><p>Laju keausan abrasif mendalam milik Buku 77; bab ini hanya membahas peningkatan gaya geseknya.</p>
<h4>Keterkaitan</h4><p>Mengaitkan faktor lingkungan Bab 3D dengan mekanisme pembajakan mikro. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menambahkan lebih banyak oli ke rel yang penuh pasir tanpa membersihkannya dulu, sehingga terbentuk pasta abrasif yang justru memperparah gesekan dan goresan.</p>
</details>
<details>
<summary><h3>D. Interlocking Mekanis vs Pembajakan pada Permukaan Sangat Kasar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan gesekan akibat penguncian puncak-lembah (interlocking) pada benda kaku bergelombang dengan pembajakan plastis.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengangkatan benda saat puncak keras menaiki lereng puncak pasangan.</li><li>Energi yang hilang tidak kembali saat menuruni lereng sehingga menimbulkan gaya gesek bersih.</li><li>Contoh ekstrem: permukaan bergerigi, sol sepatu pada aspal, dan batu pada beton.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kontak miring lokal sudut α tanpa adhesi, komponen gaya angkat menaikkan koefisien gesek efektif menjadi μ_eff = tan(φ_0 + α).</p>
<h4>Rumus &amp; prosedur</h4><p>Saat merancang sambungan anti-selip (seperti pijakan tangga atau klem rahang): (1) gunakan tekstur bergerigi untuk meningkatkan sudut lereng lokal α; (2) verifikasi material cukup keras agar gigi tidak cepat patah/rata.</p>
<h4>Contoh &amp; latihan</h4><p>Permukaan klem rahang tang yang memiliki alur gerigi miring meningkatkan μ_eff jauh melampaui koefisien gesek baja–baja halus (~0,20 menjadi efektif &gt; 0,70) karena interlocking mekanis mencegah benda kerja tergelincir. Latihan: hitung μ_eff jika μ_0 = 0,25 (φ_0 ≈ 14°) dan sudut lereng interlocking α = 20°.</p>
<h4>Batas Cakupan</h4><p>Mekanisme cengkeraman khusus pada sistem penjepit tidak menggantikan analisis kekuatan patah gigi gerigi.</p>
<h4>Keterkaitan</h4><p>Memperjelas perbedaan antara teori kekasaran tua (Coulomb) dengan teori modern adhesi-pembajakan. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap interlocking mekanis merupakan penyebab utama gesekan pada dua kaca atau logam yang sangat halus (padahal pada permukaan sangat halus justru adhesi yang dominan).</p>
</details>
<details>
<summary><h3>E. Menentukan Strategi Penurunan Gesekan Berdasarkan Suku Dominan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih intervensi desain yang tepat—penghalusan, pelapisan tipis, pengerasan permukaan, atau pembersihan—berdasarkan apakah μ_a atau μ_p yang dominan.</p>
<h4>Poin bahasan</h4>
<ul><li>Keterkaitan antara peta diagnosis suku dominan dengan efisiensi biaya rekayasa.</li><li>Kapan pemolesan permukaan justru dapat menaikkan gesekan (efek wringing/adhesi permukaan ultra-halus).</li><li>Sinergi kekerasan substrat dan lapisan rendah geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Optimum kekasaran gesekan kering sering berbentuk huruf U ringan: terlalu kasar meningkatkan μ_p, terlalu ultra-halus meningkatkan A_r dan potensi adhesi kuat.</p>
<h4>Rumus &amp; prosedur</h4><p>Pohon keputusan singkat: (1) bila terdapat debu/goresan dalam → perbaiki filtrasi &amp; pengerasan; (2) bila permukaan halus tapi lengket/lekat → aplikasikan pelapis τ rendah (PTFE, MoS₂, grafit); (3) bila keduanya sedang → seimbangkan kekasaran dan kekerasan.</p>
<h4>Contoh &amp; latihan</h4><p>Dua blok ukur baja (gauge blocks) yang sangat halus (Ra &lt; 0,02 μm) dapat saling menempel erat (wringing) karena gaya adhesi molekuler bekerja di area kontak nyata yang besar. Karena itu pada banyak kontak mesin kering, penghalusan ekstrem justru tidak menguntungkan. Latihan: rekomendasikan strategi terbaik untuk menurunkan gesekan pada rel jendela aluminium berdebu.</p>
<h4>Batas Cakupan</h4><p>Bukan panduan lengkap proses manufaktur permukaan (polishing/grinding/honing).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan menjadi jembatan ke peran lapisan tipis oksida dan pelumas padat pada Bab 6. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan semakin halus suatu permukaan (semakin kecil Ra), gaya geseknya selalu turun tanpa batas.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Peran Lapisan Oksida, Kontaminan, dan Permukaan Bersih terhadap Gesekan Kering</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa hampir seluruh gesekan logam di udara normal dikendalikan oleh lapisan oksida dan adsorpsi tipis berskala nanometer, bukan oleh logam murni di bawahnya.</p>
<details>
<summary><h3>A. Anatomi Lapisan Permukaan Logam Nyata di Udara Terbuka</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi susunan lapisan dari dalam ke luar: logam induk, lapisan terdeformasi, lapisan oksida, dan lapisan molekul teradsorpsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Urutan lapisan permukaan logam teknik dari kedalaman ratusan mikrometer hingga nanometer.</li><li>Peran setiap lapisan dalam mencegah kontak logam–logam langsung.</li><li>Perbedaan perilaku baja tahan karat, aluminium, dan tembaga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketebalan lapisan oksida alami umumnya berada pada orde 1–10 nm, sedangkan lapisan molekul air/hidrokarbon teradsorpsi berkisar beberapa nanometer.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebelum menafsirkan tabel koefisien gesek, selalu tanyakan: apakah data tersebut diambil pada kondisi 'as-received' (beroksida dan sedikit kontaminasi udara) atau setelah pembersihan khusus di ruang hampa?</p>
<h4>Contoh &amp; latihan</h4><p>Sekeping baja karbon yang dibersihkan dengan kain kering tetap dilindungi lapisan tipis oksida besi dan uap air yang menekan koefisien gesek dari &gt; 1,5 (baja murni hampa) menjadi sekitar 0,45–0,65 di udara ruangan. Latihan: urutkan lapisan permukaan logam dari terdalam ke terluar.</p>
<h4>Batas Cakupan</h4><p>Karakterisasi spektroskopi permukaan (XPS/AES) tidak dibahas di buku ini.</p>
<h4>Keterkaitan</h4><p>Menjelaskan secara fisik nilai α dan τ rendah pada Bab 4. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menggambar dan menganalisis permukaan logam seolah-olah atom logam murni langsung saling bersentuhan di udara normal.</p>
</details>
<details>
<summary><h3>B. Efek Oksida Tipis pada Gesekan: Keras–Tipis vs Tebal–Rapuh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi bagaimana sifat mekanis oksida dibanding logam induk menentukan apakah oksida melindungi atau justru mudah pecah terkelupas.</p>
<h4>Poin bahasan</h4>
<ul><li>Peran rasio kekerasan oksida terhadap logam induk (contoh: Al₂O₃ sangat keras di atas aluminium lunak).</li><li>Fenomena 'efek kulit telur' (eggshell effect) saat substrat lunak melesak dan memecahkan oksida.</li><li>Sifat oksida besi (Fe₂O₃/Fe₃O₄) pada baja yang berbeda kelunakannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Oksida keras tipis di atas substrat lunak mudah retak ketika beban normal menyebabkan deformasi plastis substrat di bawahnya, memperlihatkan logam murni yang lengket.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi perlindungan oksida: (1) bandingkan kekerasan oksida vs logam dasar; (2) periksa beban apakah membuat substrat melesak; (3) bila oksida mudah pecah, tingkatkan kekerasan substrat (misal anodisasi tebal atau pengerasan) agar menopang lapisan.</p>
<h4>Contoh &amp; latihan</h4><p>Aluminium memiliki lapisan alami Al₂O₃ yang sangat keras (~20 GPa) di atas logam lunak (~0,3–1 GPa). Pada beban kecil lapisan ini mencegah lekat, tetapi begitu beban naik lapisan tipis retak bagai kulit telur di atas mentega sehingga logam aluminium murni saling mengelas dan μ melonjak. Latihan: jelaskan perbedaan risiko eggshell effect pada aluminium lunak versus baja perkakas keras.</p>
<h4>Batas Cakupan</h4><p>Analisis termodinamika oksidasi suhu tinggi dibahas di ilmu bahan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sifat lapisan tipis dengan transisi beban normal Bab 3B. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan lapisan oksida alami aluminium untuk kontak geser berbeban tinggi tanpa perlindungan tambahan.</p>
</details>
<details>
<summary><h3>C. Lapisan Tipis Logam Lunak dan Pelapis Kering (Solid Film)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan prinsip dasar pelapis rendah kekuatan geser (timah, perak, MoS₂, grafit, PTFE) untuk menurunkan suku adhesi μ_a.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa lapisan lunak sangat tipis di atas substrat keras menghasilkan gesekan sangat rendah.</li><li>Mekanisme geser mudah antar-lembar kristal lamelar pada grafit dan MoS₂.</li><li>Keunggulan pelapis kering untuk suhu ekstrem atau ruang hampa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada substrat keras (H_s besar) yang dilapisi film tipis lunak (τ_f kecil), luas kontak nyata tetap kecil karena beban ditopang substrat keras (A_r ≈ N/H_s), sementara pemutusan terjadi di film lunak, sehingga μ ≈ τ_f / H_s sangat kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria desain pelapis tipis: (1) pastikan substrat cukup keras; (2) jaga ketebalan film tetap tipis (umumnya mikrometer) agar tidak membesarkan A_r melalui penenggelaman; (3) sesuaikan jenis pelapis dengan kelembapan (grafit untuk lembap, MoS₂ untuk kering/hampa).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bantalan baja keras (H_s = 6.000 MPa) yang diberi film sangat tipis logam lunak atau pelapis padat (τ_f = 150 MPa) secara ideal menghasilkan μ ≈ 150 / 6.000 = 0,025—jauh lebih rendah daripada blok logam lunak utuh yang memiliki A_r besar! Latihan: pilih antara grafit dan MoS₂ untuk mekanisme satelit di ruang hampa, disertai alasannya.</p>
<h4>Batas Cakupan</h4><p>Metode deposisi PVD/CVD rinci tidak dibahas di buku ini.</p>
<h4>Keterkaitan</h4><p>Memperkuat rumus μ_a = τ / H pada Subbab 4B dengan aplikasi rekayasa nyata. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menebalkan lapisan lunak terlalu besar sehingga beban tidak lagi ditopang substrat keras dan gaya gesek malah meningkat.</p>
</details>
<details>
<summary><h3>D. Kontaminasi Minyak Tak Disengaja dan Ketidakkonsistenan Gesekan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis bagaimana residu tipis oli, sidik jari, atau lemak menyebabkan variasi besar nilai μ pada sambungan kering dan sistem pengereman.</p>
<h4>Poin bahasan</h4>
<ul><li>Dampak satu lapis molekul asam lemak (monolayer) yang mampu memangkas μ logam hampir separuhnya.</li><li>Masalah kritis pada kampas rem, kopling kering, dan permukaan gesek baut.</li><li>Prosedur pembersihan standar sebelum perakitan sambungan friksi kritis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lapisan tunggal hidrokarbon atau asam lemak tebal beberapa nanometer sudah cukup menurunkan interaksi adhesi langsung antarmuka secara drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Kendali kontaminasi pada desain friksi tinggi: (1) jauhkan saluran pelumas dan titik gemuk dari zona rem/kopling; (2) sediakan dinding penghalang tetesan (drip guard); (3) cantumkan instruksi pembersihan permukaan pada manual perakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Minyak sidik jari pada cakram rem atau piringan kopling dapat meninggalkan fluktuasi μ saat pemakaian awal hingga terbakar habis. Pada baut konstruksi baja, kontaminasi gemuk ringan memicu kelebihan tegangan tarik yang tak terkendali saat dikencangkan dengan kunci torsi. Latihan: sebutkan dua cara desain mekanis mencegah oli bantalan menetes ke piringan kopling kering.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kimia surfaktan pelumas boundary secara rinci (Buku 73/74).</p>
<h4>Keterkaitan</h4><p>Melanjutkan bahasan Subbab 3E ke pengendalian kualitas sambungan gesek nyata. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan lap kering biasa dapat membersihkan sempurna lapisan minyak tipis pada piringan rem atau sambungan gesek baut.</p>
</details>
<details>
<summary><h3>E. Perbandingan Gesekan di Udara Normal versus Ruang Hampa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan lonjakan dramatis gesekan dan risiko cold welding di ruang hampa ketika lapisan oksida tidak dapat terbentuk ulang.</p>
<h4>Poin bahasan</h4>
<ul><li>Tidak adanya regenerasi lapisan oksida begitu lapisan lama terkelupas akibat gesekan.</li><li>Lonjakan koefisien gesekan logam bersih di ruang hampa hingga μ &gt; 1,0–3,0.</li><li>Solusi desain tribologi vakum: pasangan keramik, pelapis MoS₂, dan bahan bebas penguapan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kondisi tekanan atmosfer sangat rendah (vakum tinggi), laju penyerapan oksigen jauh lebih lambat dari laju pembentukan permukaan baru sehingga kontak murni logam–logam terus terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan awal mekanisme vakum: (1) jangan gunakan pasangan logam lunak identik tanpa pelapis; (2) hindari pelumas cair biasa yang menguap dan mengontaminasi optik; (3) utamakan pelapis padat khusus vakum atau pasangan logam–keramik.</p>
<h4>Contoh &amp; latihan</h4><p>Pengunci mekanis di atmosfer memiliki μ ≈ 0,5, namun pada pengujian ruang hampa tanpa pelapis khusus dapat mengalami macet permanen akibat cold welding karena ikatan atom tak lagi terhalang lapisan oksida. Latihan: jelaskan mengapa pelumasan oli mesin biasa tidak dapat dipakai di luar angkasa.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain komponen aerospace rinci di luar prinsip gesekan dasar.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengaitkan kembali dengan mekanisme keausan serta permukaan bersih pada Bab 4. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menguji mekanisme ruang hampa di laboratorium udara terbuka lalu berasumsi nilai geseknya tidak akan berubah.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Gesekan Gulir versus Gesekan Geser dan Asal Tahanan Gulir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan mekanisme kehilangan energi pada gerak gulir (rolling) dibandingkan gerak geser (sliding), menjelaskan alasan koefisien gesek gulir jauh lebih kecil, serta mengenali mikro-selip dan histeresis.</p>
<details>
<summary><h3>A. Perbandingan Skala Koefisien Gesek Gulir (μ_r) dan Geser (μ)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan orde besar koefisien gesek gulir versus geser serta menghitung penghematan gaya tarik pada perpindahan beban.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi koefisien tahanan gulir tak berdimensi μ_r (c_rr) = F_r / N.</li><li>Rentang tipikal μ_r: roda baja pada rel baja (~0,001–0,002), bantalan bola (~0,001–0,005), ban karet di aspal (~0,01–0,02).</li><li>Penghematan energi 10–500 kali lipat dibandingkan luncuran kering.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaya tahanan gulir didekati sebagai F_r = μ_r · N = (c / R) · N, di mana c adalah lengan tahanan gulir (m) dan R adalah radius roda/elemen gulir (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung gaya tahanan gulir: (1) tentukan beban normal total N; (2) pilih μ_r sesuai pasangan material roda dan landasan (atau bagi lengan c dengan jari-jari R); (3) bandingkan dengan gaya geser kering untuk mengevaluasi manfaat pemakaian roda atau bantalan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kereta barang bermuatan beban 10.000 N jika diseret di atas pelat baja (μ = 0,40) membutuhkan gaya 4.000 N. Saat ditaruh di atas roda baja pada rel baja (μ_r = 0,002), gaya tahanan gulirnya hanya 20 N—hemat 200 kali lipat! Latihan: hitung gaya tahanan gulir untuk troli 800 N beroda karet pada lantai beton (μ_r = 0,015).</p>
<h4>Batas Cakupan</h4><p>Tidak memperhitungkan hambatan aerodinamika atau gesekan bantalan poros roda kecuali disebutkan.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar bagi pemahaman kerugian energi internal material pada Subbab 7B. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menyamakan satuan lengan tahanan gulir c (meter atau milimeter) dengan μ_r (tak berdimensi); pastikan membagi c dengan radius R dalam satuan yang sama.</p>
</details>
<details>
<summary><h3>B. Mekanisme Histeresis Elastis sebagai Sumber Utama Tahanan Gulir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana deformasi tekan di depan dan pemulihan tak sempurna di belakang daerah kontak menciptakan pergeseran resultan gaya normal.</p>
<h4>Poin bahasan</h4>
<ul><li>Asimetri distribusi tekanan kontak akibat rugi energi internal (histeresis) material.</li><li>Pergeseran garis kerja gaya normal sejauh c ke depan pusat roda.</li><li>Mengapa bahan berhisteresis rendah (baja keras) memiliki tahanan gulir jauh lebih kecil dari karet lunak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Momen tahanan gulir seimbang terhadap gaya dorong: M_r = N · c = F_r · R. Besarnya c proporsional terhadap fraksi kehilangan histeresis α_h dan panjang setengah kontak a.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memperkecil tahanan gulir: (1) kurangi deformasi kontak (pakai material ber-modulus E tinggi atau naikkan tekanan udara ban); (2) pilih kompon berhisteresis rendah; (3) perbesar jari-jari R roda.</p>
<h4>Contoh &amp; latihan</h4><p>Roda karet padat lembut memiliki lengkungan tekanan asimetris besar karena energi deformasi sebagian besar terbuang sebagai panas internal, sehingga ban terasa hangat setelah berjalan lama. Roda baja yang hampir elastis sempurna hanya kehilangan energi sangat kecil. Latihan: jelaskan mengapa mengempiskan ban sepeda membuat kayuhan terasa jauh lebih berat.</p>
<h4>Batas Cakupan</h4><p>Formulasi viskoelastisitas kompleks polimer dibahas dalam mekanika polimer lanjut.</p>
<h4>Keterkaitan</h4><p>Berlanjut langsung ke pembahasan mikro-selip kontak pada Subbab 7C dan ban karet pada Bab 18. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira tahanan gulir berasal dari 'gesekan diam yang terus diputus' saja; pada kenyataannya kerugian terbesar sering berupa histeresis deformasi material.</p>
</details>
<details>
<summary><h3>C. Mikro-Selip (Heathcote Slip dan Reynolds Slip) dalam Kontak Gulir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali mengapa pada kontak gulir nyata tetap terjadi sedikit geser lokal (micro-slip) di dalam area kontak.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan kecepatan keliling lokal pada lengkung alur bantalan (Heathcote slip).</li><li>Perbedaan regangan tangensial antara dua material bermodulus berbeda (Reynolds slip).</li><li>Peran pelumas dalam mengurangi aus akibat mikro-selip di bantalan bola.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kontak gulir terbeban melengkung (seperti bola di dalam alur lintasan), jari-jari efektif kontak berubah sepanjang lebar kontak sehingga tidak seluruh titik bisa bergulir murni tanpa selip.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi potensi mikro-selip: (1) periksa apakah kontak berupa silinder datar atau bola di alur cekung; (2) periksa apakah kedua material berbeda modulus elastisitas; (3) sediakan pelumasan untuk menekan gesekan lokal dan aus pada zona selip.</p>
<h4>Contoh &amp; latihan</h4><p>Bola baja yang bergulir di dalam alur cincin dalam bantalan bola mengalami dua pita sempit mikro-selip di tepi area kontak serta satu garis gulir murni di antaranya. Hal inilah yang menimbulkan sedikit panas geser bahkan pada bantalan baru yang berputar lambat. Latihan: bandingkan risiko mikro-selip pada bantalan rol silinder versus bantalan bola beralur dalam.</p>
<h4>Batas Cakupan</h4><p>Analisis elastisitas kontak tangensial Carter/Kalker penuh tidak diturunkan di buku ini.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan penting ke analisis gesekan pada bantalan gulir di Bab 12. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menganggap kontak gulir 100% bebas geser sehingga mengabaikan perlunya pelumasan atau ketahanan aus di jalur lintasan bantalan.</p>
</details>
<details>
<summary><h3>D. Pengaruh Jari-Jari Roda, Ketidakrataan Lintasan, dan Tanah Lunak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis hubungan terbalik tahanan gulir terhadap ukuran roda serta kerugian tambahan akibat tenggelamnya roda di permukaan lunak.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa roda berdiameter besar lebih mudah melewati rintangan kecil dan memiliki μ_r lebih rendah.</li><li>Kerugian kerja plastis ketika roda memadatkan lintasan tanah lunak atau pasir.</li><li>Peran permukaan keras halus dalam memaksimalkan efisiensi gulir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk lengan kontak c tetap, μ_r = c / R berbanding terbalik dengan radius roda R.</p>
<h4>Rumus &amp; prosedur</h4><p>Perhitungan desain roda troli/gerobak: (1) perbesar radius R bila lahan kerja bergelombang atau berlubang kecil; (2) perhatikan perbandingan kekakuan permukaan lantai dengan kekerasan ban; (3) hitung penghematan gaya dorong dengan rasio R_lama / R_baru.</p>
<h4>Contoh &amp; latihan</h4><p>Memperbesar jari-jari roda troli dari 50 mm menjadi 100 mm pada lengan tahanan c = 1 mm memangkas μ_r dari 0,020 menjadi 0,010 (gaya dorong berkurang tepat setengahnya). Latihan: hitung gaya dorong gerobak 500 N bila roda 75 mm diganti menjadi 150 mm pada lantai beton yang sama.</p>
<h4>Batas Cakupan</h4><p>Terramekanika tanah lunak (persamaan Bekker) dibahas dalam teknik alat berat.</p>
<h4>Keterkaitan</h4><p>Melengkapi rumus F_r = (c/R)·N dari Subbab 7A dengan pertimbangan ukuran geometri. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memasang roda troli sangat kecil demi menghemat tinggi rangka lalu membebani operator mendorong jauh lebih berat di lantai bengkel yang tidak rata.</p>
</details>
<details>
<summary><h3>E. Transisi Gulir ke Geser dan Pemilihan Sistem Tumpuan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kapan suatu desain mesin sebaiknya memakai tumpuan gulir versus tumpuan geser berdasarkan beban, kecepatan, getaran, dan ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Keunggulan tumpuan gulir: gaya start sangat rendah dan μ_r kecil.</li><li>Keunggulan tumpuan geser: tahan beban kejut, senyap, bentuk tipis/kompak, dan biaya murah.</li><li>Bahaya selip makro (skidding) pada bantalan gulir yang kekurangan beban minimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbandingan efisiensi daya rugi: P_r = μ_r · N · v versus P_s = μ · N · v.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan 4 kriteria seleksi tumpuan: (1) kebutuhan efisiensi energi &amp; torsi start rendah → gulir; (2) ruang radial sangat sempit atau beban kejut tinggi → geser; (3) pastikan bantalan gulir mendapat beban cukup agar elemen gulir tidak tergelincir tanpa berputar (skidding).</p>
<h4>Contoh &amp; latihan</h4><p>Pada mekanisme engsel pintu berat yang berayun lambat beberapa kali sehari, bantalan geser perunggu jauh lebih murah, sunyi, dan kompak daripada bantalan bola besar. Sebaliknya, pada roda konveyor kontinu, bantalan bola memangkas daya motor secara signifikan. Latihan: pilih tumpuan gulir atau geser untuk poros mesin pemeras tebu lambat dan jelaskan dua alasannya.</p>
<h4>Batas Cakupan</h4><p>Detail perancangan bantalan luncur hidrodinamik ada di Buku 06 dan katalog bantalan elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan menghubungkan konsep dasar dengan roda gigi (Bab 11) dan bantalan (Bab 12). Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Memilih bantalan bola mahal pada sambungan engsel berayun kecil 5° yang justru rentan rusak akibat false brinelling.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Energi Terdisipasi oleh Gesekan: Panas, Efisiensi Mekanis, dan Batas Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan gaya gesek kering menjadi energi terbuang (joule), daya panas (watt), serta penurunan efisiensi mekanis pada elemen pemindah gerak sederhana.</p>
<details>
<summary><h3>A. Perhitungan Kerja Gesek dan Daya Panas pada Gerak Lurus dan Putar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja terdisipasi E_f = F_f · s dan daya panas P_f = F_f · v maupun T_f · ω pada mekanisme dasar.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan gaya gesek dan perpindahan relatif untuk gerak translasi.</li><li>Bentuk rotasi kerja gesek memakai torsi gesek T_f dan kecepatan sudut ω.</li><li>Satuan SI konsisten: newton (N), meter (m), joule (J), watt (W), dan rad/s.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Translasi: E_f = F_f · s (J) dan P_f = F_f · v (W). Rotasi: P_f = T_f · ω (W), dengan ω = 2π·n / 60 (rad/s) dan n dalam rpm.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan kecepatan v dinyatakan dalam m/s dan ω dalam rad/s; (2) tentukan gaya/torsi gesek kinetik; (3) kalikan untuk memperoleh daya hilang (W) dan integralkan/kalikan waktu operasi untuk energi total (J).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah blok rem menekan cakram berjari-jari efektif 0,12 m dengan gaya normal 1.000 N (μ_k = 0,35). Gaya gesek F_f = 350 N menghasilkan torsi rem T_f = 350 × 0,12 = 42 N·m. Pada putaran 500 rpm (ω ≈ 52,36 rad/s), daya panas sesaat mencapai P_f = 42 × 52,36 ≈ 2.199 W (2,2 kW). Latihan: hitung energi panas yang terserap bila pengereman berlangsung konstan selama 3 detik.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan parameter konstan sesaat tanpa memodelkan penurunan kecepatan pengereman eksponensial.</p>
<h4>Keterkaitan</h4><p>Menerapkan hukum gesekan Bab 1–2 ke dalam neraca energi termal mekanis. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengalikan torsi N·m langsung dengan putaran rpm tanpa mengonversinya ke rad/s terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Efisiensi Mekanis Sistem yang Dipengaruhi Gesekan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efisiensi mekanis η = P_out / P_in untuk transmisi atau gerak linier tunggal maupun seri.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi rugi daya P_loss = P_in − P_out akibat gesekan.</li><li>Perkalian efisiensi pada rangkaian elemen seri: η_total = η_1 · η_2 · ... · η_k.</li><li>Dampak gesekan kecil yang menumpuk pada sistem multi-tahap.</li></ul>
<h4>Definisi &amp; notasi</h4><p>η = P_out / P_in = P_out / (P_out + P_f), atau dalam persen η(%) = 100% × P_out / P_in.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi efisiensi: (1) petakan seluruh antarmuka geser atau gulir pada jalur daya; (2) hitung rugi daya tiap antarmuka; (3) kalikan efisiensi tiap tahap jika disusun seri; (4) fokuskan perbaikan pada tahap dengan efisiensi terendah.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem penggerak tiga tahap masing-masing memiliki efisiensi 92%, 85%, dan 96%. Efisiensi totalnya adalah η_total = 0,92 × 0,85 × 0,96 ≈ 0,751 (75,1%). Artinya hampir seperempat daya motor berubah menjadi panas. Latihan: hitung berapa besar kenaikan efisiensi total jika tahap kedua (85%) ditingkatkan menjadi 94%.</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung kerugian elektrikal motor atau kerugian pompa fluida.</p>
<h4>Keterkaitan</h4><p>Melengkapi hitungan daya pada Subbab 8A dan menjadi pengantar efisiensi ulir daya pada Bab 14. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan persentase rugi secara langsung alih-alih mengalikan efisiensi tiap tahap secara beruntun.</p>
</details>
<details>
<summary><h3>C. Kenaikan Suhu Kontak dan Konsep Batas PV (Tekanan × Kecepatan)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan parameter pv untuk mengevaluasi cepat apakah kombinasi tekanan dan kecepatan aman dari kerusakan termal.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna fisik parameter pv sebagai ukuran laju pembangkitan panas per satuan luas.</li><li>Penggunaan batas pv katalog untuk bantalan luncur polimer dan perunggu kering.</li><li>Keterbatasan parameter pv: tidak memperhitungkan durasi kerja terputus atau pendinginan aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>pv = p_a · v (MPa·m/s atau N/(mm²·m/s)), di mana p_a = N / A_proj (MPa) dan v kecepatan luncur permukaan (m/s).</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan cepat PV: (1) hitung luas proyeksi bantalan A_proj = d · L (untuk busing silinder); (2) bagi beban N dengan A_proj untuk memperoleh p_a; (3) hitung kecepatan keliling poros v = π·d·n/60; (4) bandingkan hasil p_a·v terhadap batas pv katalog material.</p>
<h4>Contoh &amp; latihan</h4><p>Busing polimer kering berdiameter 20 mm dan panjang 20 mm (A_proj = 400 mm²) menahan beban 200 N (p_a = 0,50 MPa) pada 600 rpm (v = π×0,02×600/60 ≈ 0,628 m/s). Nilai pv = 0,50 × 0,628 ≈ 0,314 MPa·m/s. Bila batas material 0,50 MPa·m/s, operasi aman kontinu. Latihan: hitung nilai pv jika panjang busing diperpendek menjadi 10 mm.</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti analisis perpindahan panas 3D konduksi/konveksi penuh pada desain industri kritis.</p>
<h4>Keterkaitan</h4><p>Memperluas diskusi pemanasan gesek pada Subbab 3C menjadi alat bantu desain praktis. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai batas pv katalog yang diuji pada suhu 20 °C untuk mesin yang bekerja di dalam ruang tertutup bersuhu 60 °C.</p>
</details>
<details>
<summary><h3>D. Pembuangan Panas pada Mekanisme Gesek Kontinu versus Intermiten</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan strategi desain termal antara kontak gesek kerja kontinu (bantalan) dan kerja singkat berjeda (rem/kopling).</p>
<h4>Poin bahasan</h4>
<ul><li>Peran kapasitas panas (m·c_p) massa logam dalam menyerap energi pengereman sesaat.</li><li>Peran luas sirip dan konveksi udara dalam membuang panas operasi kontinu.</li><li>Risiko kelelahan termal akibat siklus panas-dingin berulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kenaikan suhu rata-rata sesaat benda (adiabatik) didekati dengan ΔT = E_f / (m · c_p), dengan m massa penyerap (kg) dan c_p kalor jenis (J/kg·K).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah estimasi pemanasan singkat: (1) hitung energi panas total E_f dari satu siklus rem/kopling; (2) bagi dengan massa efektif cakram dikali kalor jenisnya; (3) periksa apakah ΔT melampaui batas suhu bahan kampas.</p>
<h4>Contoh &amp; latihan</h4><p>Cakram rem baja bermassa 4 kg (c_p ≈ 460 J/kg·K) menyerap energi E_f = 50.000 J dalam satu pengereman mendadak. Kenaikan suhu rata-ratanya kira-kira ΔT = 50.000 / (4 × 460) ≈ 27,2 °C (di permukaan lokal suhunya jauh lebih tinggi sesaat). Latihan: hitung ΔT jika massa cakram dikurangi separuh menjadi 2 kg.</p>
<h4>Batas Cakupan</h4><p>Persamaan adiabatik mengabaikan konveksi selama pengereman singkat; hanya cocok untuk perkiraan konservatif awal.</p>
<h4>Keterkaitan</h4><p>Menghubungkan neraca energi Subbab 8A dengan aplikasi rem pada Bab 16. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengurangi ketebalan cakram rem secara berlebihan demi memangkas berat tanpa menghitung lonjakan ΔT per pengereman.</p>
</details>
<details>
<summary><h3>E. Menghitung Estimasi Rugi Energi Tahunan Akibat Gesekan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan selisih kecil koefisien gesekan menjadi total energi (kWh) dan biaya operasional sepanjang tahun.</p>
<h4>Poin bahasan</h4>
<ul><li>Konversi daya rugi watt ke konsumsi energi tahunan kWh.</li><li>Mengapa penurunan kecil μ pada mesin 24/7 memberi dampak besar.</li><li>Dasar pertimbangan finansial untuk berinvestasi pada pelapis atau bantalan lebih baik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Energi rugi tahunan: E_tahun = (P_f / 1.000) × t_operasi (kWh), dengan P_f dalam watt dan t_operasi dalam jam/tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dampak tahunan: (1) hitung P_f untuk desain awal dan desain alternatif; (2) kalikan selisih ΔP_f dengan jam operasi per tahun; (3) kalikan dengan tarif energi untuk membandingkan waktu balik modal.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah mesin konveyor beroperasi 4.000 jam/tahun. Perbaikan bantalan memangkas daya rugi gesek rata-rata sebesar 150 W. Energi yang dihemat mencapai (150/1.000) × 4.000 = 600 kWh per tahun per unit. Latihan: hitung penghematan energi tahunan untuk pabrik dengan 15 konveyor serupa.</p>
<h4>Batas Cakupan</h4><p>Hanya menghitung penghematan daya listrik langsung; tidak menghitung pengurangan biaya penggantian suku cadang atau perawatan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan mempersiapkan analisis getaran gesekan pada Bab 9. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan rugi daya gesek kecil sebesar 50–100 W hanya karena kecil dibanding daya motor 10 kW, padahal bekerja nonstop sepanjang tahun.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Fenomena Stick-Slip, Bunyi Decit, dan Getaran Akibat Gesekan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ketidakstabilan dinamis gesekan kering berupa gerak tersendat (stick-slip), penyebab fisisnya dari selisih μ_s–μ_k dan kemiringan negatif kurva μ–v, serta cara perancangan meredamnya.</p>
<details>
<summary><h3>A. Mekanisme Terjadinya Gerak Tersendat (Stick-Slip)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan siklus empat tahap pada sistem pegas-massa yang digerakkan lambat dengan gesekan kering: diam meregang, lepas, meluncur cepat, lalu diam kembali.</p>
<h4>Poin bahasan</h4>
<ul><li>Peran kekakuan penggerak (k) yang terbatas dalam menyimpan energi elastis selama fase stick.</li><li>Momen lepas saat gaya pegas mencapai μ_s·N.</li><li>Percepatan melompat akibat gaya gesek langsung anjlok ke μ_k·N.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sistem massa m terhubung pegas k ke titik penggerak berkecepatan rendah v_0: selama fase stick, gaya pegas tumbuh F_p = k·v_0·t hingga F_p = μ_s·N.</p>
<h4>Rumus &amp; prosedur</h4><p>Diagnosis stick-slip: (1) amati apakah gerak melompat-lompat terjadi terutama pada kecepatan sangat rendah; (2) periksa apakah struktur penggerak terlalu lentur (k kecil); (3) periksa rasio μ_s / μ_k permukaan.</p>
<h4>Contoh &amp; latihan</h4><p>Alat tulis kapur yang didorong miring di papan tulis atau pintu engsel kering yang bergetar saat dibuka pelan adalah contoh stick-slip harian: gaya elastis terakumulasi, lepas dengan loncatan cepat, berhenti, lalu terulang ratusan kali per detik menghasilkan bunyi decit. Latihan: sebutkan dua contoh fenomena stick-slip di bengkel atau rumah.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup analisis bifurkasi matematika non-linier penuh.</p>
<h4>Keterkaitan</h4><p>Menerapkan secara dinamis selisih μ_s dan μ_k dari Bab 2. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Mengira stick-slip hanya terjadi karena kekurangan daya motor; menaikkan ukuran motor tanpa menaikkan kekakuan atau memperbaiki rasio μ_s/μ_k tidak menyelesaikannya.</p>
</details>
<details>
<summary><h3>B. Syarat Kemiringan Negatif Kurva μ terhadap Kecepatan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa penurunan koefisien gesekan seiring bertambahnya kecepatan (dμ/dv &lt; 0) bersifat memompa energi ke getaran (self-excited vibration).</p>
<h4>Poin bahasan</h4>
<ul><li>Konsep redaman negatif (negative damping) saat gaya gesek turun ketika kecepatan naik.</li><li>Perbedaan antara kurva stabil (dμ/dv ≥ 0) dan kurva rawan getar (dμ/dv &lt; 0).</li><li>Peran aditif pengubah gesekan dalam membentuk kemiringan positif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat ketidakstabilan dinamis gesekan: dμ / dv &lt; 0 menimbulkan istilah peredaman efektif negatif yang memperbesar amplitudo getaran bebas hingga tercapai siklus batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Cara menguji kestabilan kurva: (1) ukur atau lihat data μ pada tiga kecepatan rendah bertingkat; (2) jika μ turun tajam saat kecepatan naik, prediksi potensi decit atau getaran; (3) ubah material/aditif atau tingkatkan redaman viskos sistem.</p>
<h4>Contoh &amp; latihan</h4><p>Banyak oli hidraulik biasa tidak mengandung aditif way-lubricant sehingga pada meja mesin bubut lambat menunjukkan dμ/dv &lt; 0 dan menimbulkan jejak getar (chatter) di benda kerja. Oli khusus rel luncur (slideway oil) dirancang memberi dμ/dv ≥ 0 pada kecepatan rendah. Latihan: jelaskan secara singkat mengapa rem basah sering lebih senyap daripada rem kering berkarat.</p>
<h4>Batas Cakupan</h4><p>Persamaan diferensial osilator Van der Pol / Rayleigh non-linier berada di luar lingkup buku ini.</p>
<h4>Keterkaitan</h4><p>Menghubungkan dinamika kurva μ–v dengan stabilitas penggerak lambat. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap getaran mesin berasal dari ketidakseimbangan rotor saja, sehingga mengabaikan getaran tereksitasi-sendiri akibat gesekan.</p>
</details>
<details>
<summary><h3>C. Pengaruh Kekakuan (k), Massa (m), dan Redaman (c) terhadap Amplitudo Stick-Slip</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan variabel mekanis mana yang dapat diubah perancang untuk menekan atau menghilangkan stick-slip tanpa mengganti pasangan bahan.</p>
<h4>Poin bahasan</h4>
<ul><li>Semakin besar kekakuan penggerak k, semakin kecil simpangan loncatan stick-slip.</li><li>Kenaikan kecepatan penggerak di atas kecepatan kritis v_c umumnya menghilangkan siklus diam.</li><li>Penambahan redaman viskos c untuk menyerap lonjakan energi elastis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perkiraan amplitudo loncatan pertama stick-slip tanpa redaman adalah Δx ≈ (μ_s − μ_k)·N / k.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritas perbaikan mekanis: (1) naikkan kekakuan penggerak (poros lebih tebal, sekrup bola, hindari sabuk karet lentur di sistem presisi); (2) kurangi selisih μ_s − μ_k lewat pelapis atau pelumas khusus; (3) tambahkan redaman struktural; (4) naikkan kecepatan di atas v_c bila proses mengizinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Meja mesin dengan beban N = 1.000 N, μ_s = 0,25, μ_k = 0,15 memiliki selisih gaya 100 N. Dengan kekakuan pegas penggerak k = 50.000 N/m, loncatan awalnya mencapai Δx ≈ 100 / 50.000 = 2,0 mm! Jika kekakuan dinaikkan sepuluh kali lipat menjadi 500.000 N/m, loncatan anjlok menjadi 0,2 mm. Latihan: hitung Δx jika pelapis PTFE menurunkan μ_s menjadi 0,06 dan μ_k menjadi 0,05.</p>
<h4>Batas Cakupan</h4><p>Rumus amplitudo merupakan pendekatan osilator satu derajat kebebasan ideal tanpa redaman.</p>
<h4>Keterkaitan</h4><p>Memperkuat pertimbangan kekakuan pada luncuran mesin perkakas di Bab 13. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan transmisi sabuk panjang yang lentur pada aktuator geser lambat berpresisi tinggi sehingga memicu gerak tersendat.</p>
</details>
<details>
<summary><h3>D. Bunyi Decit (Squeal) pada Rem, Wiper, dan Engsel Pintu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keterkaitan antara osilasi stick-slip frekuensi ratusan hingga ribuan hertz dengan munculnya suara decit nyaring.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengaruh resonansi struktur komponen (cakram rem tipis, bilah wiper) dalam memperkuat bunyi gesekan.</li><li>Mengapa perubahan suhu, kelembapan, dan keausan membuat bunyi decit datang dan pergi.</li><li>Solusi praktis peredaman suara: shim anti-squeal, chamfer tepi kampas, dan pelumasan engsel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika frekuensi siklus stick-slip atau eksitasi gesekan mendekati frekuensi alami f_n komponen struktur, resonansi terjadi dan amplitudo akustik melonjak drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah mengatasi bunyi decit gesekan: (1) pastikan apakah bunyi berasal dari frekuensi alami komponen tipis (uji tekan ringan saat bunyi muncul); (2) ubah geometri/kekakuan atau tambah shim peredam; (3) haluskan tepi serang (chamfer) kampas atau perbaiki kesejajaran bidang kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat belakang kampas rem mobil sering diberi pelapis karet-logam tipis (shim anti-squeal) dan alur tengah atau chamfer di tepi kampas untuk memutus kopling getaran resonansi cakram. Latihan: jelaskan mengapa bilah wiper karet tua yang mengeras lebih sering berdecit dibanding bilah baru.</p>
<h4>Batas Cakupan</h4><p>Analisis akustik elemen hingga (complex eigenvalue analysis) berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Mengaitkan ketidakstabilan gesekan dengan kasus nyata pengereman pada Bab 16. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengolesi oli pada permukaan cakram rem untuk menghilangkan bunyi decit—tindakan berbahaya yang merusak fungsi pengereman.</p>
</details>
<details>
<summary><h3>E. Checklist Pencegahan Stick-Slip pada Desain Mekanisme Presisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun daftar periksa praktis bagi perancang sistem penggerak lambat seperti meja CNC, aktuator katup, dan jendela geser.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat pilar anti-stick-slip: kekakuan tinggi, selisih μ_s−μ_k kecil, redaman cukup, dan kebersihan jalur.</li><li>Perbandingan biaya beralih dari luncuran logam kering ke luncuran polimer PTFE atau rel linier gulir.</li><li>Uji penerimaan sederhana pada kecepatan paling lambat rencana operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stabilitas gerak dinilai dari kelancaran perpindahan (smoothness) pada kecepatan minimum v_min yang ditetapkan dalam spesifikasi produk.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan checklist 4 butir: (1) uji gerak pada v_min saat prototipe; (2) ukur konsistensi arus motor sebagai indikator lonjakan gaya; (3) periksa rasio μ_s/μ_k ≤ 1,2 bila gerak sangat lambat; (4) jaga keselarasan rel agar tak terjadi penguncian sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pintu geser laboratorium presisi rendah kecepatan, mengganti jalur rel aluminium–aluminium dengan bantalan luncur polimer berbasis PTFE menurunkan μ_s/μ_k mendekati 1,05 sekaligus menghapus suara geritan kasar tanpa memerlukan sistem pelumasan cair. Latihan: susun dua rekomendasi anti-stick-slip untuk meja penyetel optik manual.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup desain sistem kendali umpan balik PID kompensasi gesekan elektronik.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar pembaca pada kajian gesekan aplikasi spesifik mulai Bab 10. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Hanya menguji mekanisme geser pada kecepatan nominal menengah sehingga masalah stick-slip baru terungkap saat pengguna mengoperasikan di kecepatan lambat.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Gesekan pada Kontak Datar, Cakram, dan Sambungan Baut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum gesekan kering pada geometri kontak planar nyata seperti pelat jepit, flens, dan pengencang berulir, menekankan mengapa gesekan ulir dan bawah kepala baut mengonsumsi sebagian besar torsi pengencangan.</p>
<details>
<summary><h3>A. Pengaruh Gesekan pada Pelat Jepit dan Sambungan Geser (Friction Joint)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kapasitas beban geser maksimum sebuah sambungan pelat yang dijepit gaya pratekan baut.</p>
<h4>Poin bahasan</h4>
<ul><li>Prinsip sambungan tahan-selip (slip-critical joint): beban geser ditahan oleh gaya gesek antar-pelat, bukan oleh geseran badan baut.</li><li>Pengaruh jumlah bidang geser n_s dan koefisien gesek permukaan kontak (slip factor).</li><li>Sensitivitas sambungan terhadap cat licin, oli, atau karat kasar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas tahan-selip sambungan baut: F_slip = n_s · μ_s · F_preload, di mana n_s jumlah bidang geser dan F_preload total gaya jepit (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan kondisi permukaan pelat (bersih kering, sandblasted, atau berlapis); (2) hitung gaya jepit total baut; (3) kalikan dengan jumlah bidang geser dan μ_s konservatif; (4) terapkan faktor keamanan.</p>
<h4>Contoh &amp; latihan</h4><p>Dua pelat baja dijepit oleh 2 baut ber-pratekan masing-masing 20 kN (total 40 kN) dengan 1 bidang geser dan μ_s = 0,30. Gaya geser maksimum sebelum selip adalah F_slip = 1 × 0,30 × 40 = 12 kN. Jika memakai pelat penyambung ganda (2 bidang geser), kapasitasnya berlipat menjadi 24 kN. Latihan: hitung F_slip jika satu permukaan pelat terkontaminasi oli sehingga μ_s turun ke 0,12.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup standar konstruksi baja berat (SNI/AISC) lengkap beserta detail faktor reduksi beban.</p>
<h4>Keterkaitan</h4><p>Menghubungkan hukum pertama Amonton ke sambungan struktural mekanis. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengecat mengkilap permukaan temu sambungan geser demi tampilan rapi, padahal hal tersebut menurunkan μ_s drastis dan membuat sambungan mudah selip.</p>
</details>
<details>
<summary><h3>B. Distribusi Gesekan antara Ulir dan Bawah Kepala Baut saat Dikencangkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan proporsi torsi kunci yang hilang untuk mengatasi gesekan bawah kepala baut, gesekan ulir, serta porsi kecil yang benar-benar menjadi gaya tarik baut.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga komponen torsi pengencangan: torsi tarik berguna (pitch), gesekan ulir, dan gesekan permukaan bawah kepala/mur.</li><li>Fakta klasik: sekitar 85–90% torsi kunci habis oleh gesekan dan hanya 10–15% yang menghasilkan gaya jepit.</li><li>Risiko baut putus atau sambungan longgar bila kondisi gesekan berubah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rumus praktis torsi–pratekan (nut factor): T = K · F_p · d, dengan K umumnya ~0,20 untuk baut baja kering, ~0,15–0,18 terlumasi ringan, dan d diameter nominal (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi gaya pratekan dari torsi: (1) periksa apakah baut dalam kondisi kering atau terlumasi; (2) pilih nilai K yang sesuai; (3) hitung F_p = T / (K · d); (4) sadari variasi K ±20–30% dapat mengubah gaya jepit secara signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah baut M10 (d = 0,010 m) dikencangkan pada torsi T = 40 N·m. Jika kering (K = 0,20), gaya pratekan F_p = 40 / (0,20 × 0,010) = 20 kN. Jika ulir tanpa sengaja terkena oli (K = 0,14), torsi yang sama justru menghasilkan F_p ≈ 28,6 kN (+43%) yang berpotensi meluluhkan baut! Latihan: hitung gaya pratekan baut M12 dengan T = 60 N·m pada K = 0,20 vs K = 0,15.</p>
<h4>Batas Cakupan</h4><p>Rumus K praktis merupakan pendekatan; analisis ulir trapesium/daya detail dibahas pada Bab 14 dan Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Mengkaitkan kembali bahasan kontaminasi minyak Subbab 6D dengan keselamatan perakitan baut. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai torsi katalog baut kering untuk baut yang sudah dilumasi pelumas anti-macet (anti-seize).</p>
</details>
<details>
<summary><h3>C. Penguncian Diri (Self-Locking) Baut terhadap Getaran dan Peran Ring</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa sudut kemiringan ulir kecil membantu baut mengunci sendiri dalam kondisi statis namun tetap bisa mengendur saat beban getar melintang.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbandingan sudut heliks ulir λ dengan sudut gesek ulir φ'.</li><li>Mengapa getaran melintang (transverse vibration) sesaat menurunkan gaya gesek efektif dan memicu pelonggaran.</li><li>Peran ring pegas, mur pengunci nilon, dan pelapis ulir cair (threadlocker).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat self-locking statis: sudut gesek efektif φ' &gt; sudut kemiringan ulir λ (sekitar 2,5°–4° untuk ulir metrik standar).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko kendor: (1) periksa apakah sambungan menerima getaran melintang atau kejutan termal; (2) jangan hanya mengandalkan ring per belah (split lock washer) pada getaran kuat; (3) gunakan pengunci mekanis positif, mur nilon, atau threadlocker kimia sesuai suhu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji getaran melintang Junker, baut biasa dapat kehilangan hampir seluruh gaya pratekan dalam puluhan detik meskipun sangat rapat di awal, karena pergeseran mikro lateral menghilangkan gesekan penahan sementara. Latihan: sebutkan dua solusi pengunci ulir yang tepat untuk lingkungan bersuhu tinggi.</p>
<h4>Batas Cakupan</h4><p>Pengujian kelelahan baut penuh berada di ranah elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar teori sudut heliks yang dikembangkan pada ulir daya Bab 14. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan klaim bahwa 'baut sudah dikencangkan sangat kuat sehingga tak mungkin lepas karena gesekan' pada mesin bergetar tinggi.</p>
</details>
<details>
<summary><h3>D. Gesekan pada Cakram Geser dan Bantalan Kerah (Collar Bearing)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung momen torsi gesek pada permukaan kontak berbentuk cincin/cakram dengan dua asumsi klasik: tekanan seragam dan keausan seragam.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan asumsi tekanan seragam (pelat baru) versus keausan seragam (pelat sudah 'in-run').</li><li>Rumus jari-jari gesek efektif R_f untuk cincin berjari-jari dalam r_i dan luar r_o.</li><li>Penerapan pada kopling pelat datar dan bantalan aksial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Asumsi keausan seragam (p·r = konstan): R_f = (r_o + r_i) / 2. Asumsi tekanan seragam (p = konstan): R_f = (2/3) · (r_o³ − r_i³) / (r_o² − r_i²). Torsi gesek: T_f = μ · F_a · R_f.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung T_f: (1) tentukan apakah pelat baru atau sudah aus merata (biasanya pakai keausan seragam untuk desain konservatif karena R_f sedikit lebih kecil); (2) hitung R_f; (3) kalikan dengan μ dan gaya aksial F_a.</p>
<h4>Contoh &amp; latihan</h4><p>Cakram cincin memiliki r_i = 0,05 m dan r_o = 0,10 m dengan μ = 0,30 dan F_a = 2.000 N. Pada asumsi keausan seragam: R_f = 0,075 m → T_f = 45,0 N·m. Pada asumsi tekanan seragam: R_f = (2/3)(0,001−0,000125)/(0,01−0,0025) ≈ 0,0778 m → T_f ≈ 46,7 N·m. Latihan: hitung R_f dan T_f untuk cakram r_i = 0,06 m, r_o = 0,12 m.</p>
<h4>Batas Cakupan</h4><p>Penurunan integral analitik penuh disediakan singkat sebagai referensi; fokus pada pemakaian rekayasa kedua rumus.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi perancangan dasar kopling dan rem cakram pada Bab 16. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira asumsi keausan seragam memberi torsi lebih besar; pada kenyataannya tekanan seragam selalu menghasilkan jari-jari efektif R_f sedikit lebih besar.</p>
</details>
<details>
<summary><h3>E. Evaluasi Pengaruh Permukaan Kasar dan Kekakuan Pelat pada Kontak Planar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana ketidakrataan permukaan (warpage) memusatkan tekanan pada tepi atau puncak sehingga mengurangi efektivitas sambungan geser.</p>
<h4>Poin bahasan</h4>
<ul><li>Risiko pelat melengkung atau ber-burr yang mengurangi luas tekan merata.</li><li>Mengapa penyisipan ring lebar keras membantu meratakan tekanan kontak baut.</li><li>Pentingnya pemeriksaan deburring sebelum perakitan sambungan friksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Distribusi tekanan nominal p = F_p / A_eff hanya valid bila kedua pelat cukup datar dan kaku sehingga tidak melengkung menjauh dari sumbu baut.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan perakitan planar: (1) bersihkan serpihan bekas bor (burr) di sekeliling lubang baut; (2) periksa kerataan flens bila panjang bentang besar; (3) pasang ring datar keras untuk menyebarkan beban tekan kepala baut.</p>
<h4>Contoh &amp; latihan</h4><p>Satu tonjolan burr setinggi 0,3 mm di sekitar lubang baut pelat baja menghalangi kedua pelat merapat penuh; setelah beberapa siklus getaran, burr memipih sehingga gaya pratekan baut langsung merosot dan sambungan selip. Latihan: sebutkan dua langkah manufaktur sederhana untuk menjamin kerataan bidang sambungan geser.</p>
<h4>Batas Cakupan</h4><p>Perhitungan toleransi kerataan GD&amp;T lengkap dibahas pada Buku 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar ke analisis gesekan elemen transmisi pada Bab 11 (roda gigi). Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menambah torsi pengencangan untuk memaksa pelat yang tidak rata agar merapat, yang justru menimbulkan tegangan lentur berlebih pada baut.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Gesekan pada Roda Gigi: Kombinasi Gulir dan Geser pada Gigi Involute</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana kecepatan geser berubah di sepanjang profil gigi involute—bernilai nol tepat di lingkaran jarak (pitch circle) dan maksimum di ujung akar maupun puncak gigi.</p>
<details>
<summary><h3>A. Kinematika Kontak Gigi Involute: Titik Pitch versus Akar dan Puncak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan lokasi gerak gulir murni (pitch point) dari daerah yang mengalami kecepatan geser relatif tinggi pada pasangan roda gigi lurus.</p>
<h4>Poin bahasan</h4>
<ul><li>Profil gigi involute yang selalu bertemu di sepanjang garis aksi (line of action).</li><li>Kecepatan luncur v_s = 0 tepat di titik jarak (pitch point).</li><li>Pembalikan arah gaya gesek tepat saat titik kontak melintasi pitch point.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kecepatan geser relatif pada kontak gigi: v_s = (ω_1 + ω_2) · x, dengan x adalah jarak titik kontak dari pitch point di sepanjang garis aksi (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan zona geser: (1) tandai titik awal kontak (ujung akar/puncak), titik pitch, dan titik lepas kontak; (2) perhatikan bahwa v_s membesar linier menjauhi titik pitch; (3) antisipasi keausan dan panas lebih tinggi di area addendum dan dedendum.</p>
<h4>Contoh &amp; latihan</h4><p>Sepasang roda gigi memiliki ω_1 = 100 rad/s dan ω_2 = 50 rad/s. Pada x = 0 (pitch point), v_s = 0 m/s (gulir murni). Pada jarak x = 4 mm (0,004 m), kecepatan geser mencapai v_s = (100 + 50) × 0,004 = 0,60 m/s. Latihan: hitung v_s pada x = 6 mm.</p>
<h4>Batas Cakupan</h4><p>Membahas kinematika kontak dasar roda gigi lurus; dinamika getaran roda gigi miring/hipoid dibahas pada elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep kombinasi gulir–geser Bab 7 ke elemen transmisi nyata. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh permukaan gigi roda gigi selalu bergulir murni tanpa gesekan luncur.</p>
</details>
<details>
<summary><h3>B. Pembalikan Arah Gaya Gesek dan Implikasinya pada Kebisingan Gigi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana gaya gesek berbalik arah tepat di pitch point sehingga menimbulkan fluktuasi beban tangensial dan suara dengung.</p>
<h4>Poin bahasan</h4>
<ul><li>Perubahan tanda v_s sebelum (approach) dan sesudah (recess) titik pitch.</li><li>Pengaruh fluktuasi gaya gesek pada getaran halus di gigi.</li><li>Mengapa bagian pendekatan (approach) umumnya terasa lebih kasar dari bagian keluar (recess).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada fase approach arah gaya gesek menghadap ke akar gigi pendorong; melewati pitch point arahnya langsung terbalik.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat menganalisis keausan/bunyi gigi: (1) periksa lokasi goresan pada sisi gigi; (2) pahami mengapa garis tipis di tengah tinggi gigi (pitch line) sering tampak berbeda kilapnya akibat geser nol.</p>
<h4>Contoh &amp; latihan</h4><p>Pada roda gigi berpelumasan tipis, pengamat sering melihat jalur pitting atau goresan terutama tepat di bawah pitch line (dedendum pendorong) tempat arah gaya gesek dan kecepatan luncur berlawanan arah gerak gulir. Latihan: sebutkan perbedaan arah gaya gesek di fase approach versus recess.</p>
<h4>Batas Cakupan</h4><p>Analisis kegagalan pitting kelelahan permukaan mendalam dibahas di elemen mesin dan Buku 77.</p>
<h4>Keterkaitan</h4><p>Melengkapi kinematika Subbab 11A dengan konsekuensi dinamisnya. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menganggap gaya gesek roda gigi bekerja searah sepanjang seluruh siklus temu sepasang gigi.</p>
</details>
<details>
<summary><h3>C. Efisiensi Roda Gigi Lurus dan Pengaruh Rasio Gigi serta Sudut Tekan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir rugi daya gesek pasangan roda gigi lurus (spur gear) dan menjelaskan mengapa roda gigi berjumlah gigi lebih banyak umumnya sedikit lebih efisien.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus pendekatan efisiensi roda gigi lurus berdasarkan koefisien gesek rata-rata μ dan jumlah gigi z_1, z_2.</li><li>Rentang efisiensi tipikal satu tingkat spur gear (97%–99% terlumasi baik; lebih rendah bila kering).</li><li>Peran pengurangan jarak x dari pitch point dengan jumlah gigi lebih banyak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pendekatan klasik rugi daya pasangan roda gigi lurus luar: P_loss/P_in ≈ π · μ · (1/z_1 + 1/z_2) · ε_faktor (umumnya berkisar μ·π·(1/z_1+1/z_2)/2 untuk kontak tunggal rata-rata).</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi tren desain: (1) gunakan jumlah gigi pinion z_1 memadai (tidak terlalu sedikit); (2) jaga μ tetap rendah dengan pelumasan sesuai; (3) bandingkan rugi satu tingkat reduksi besar vs dua tingkat.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan spur gear z_1 = 20, z_2 = 60 pada kondisi kering berkoefisien μ = 0,15 mengalami rugi daya perkiraan sekitar (π×0,15/2)×(1/20 + 1/60) ≈ 0,236 × 0,0667 ≈ 1,57%–3,1% per tingkat, jauh lebih besar dibandingkan terlumasi (μ ≈ 0,04 → rugi &lt; 1%). Latihan: bandingkan efisiensi relatif jika jumlah gigi digandakan menjadi z_1 = 40, z_2 = 120.</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti standar ISO 6336/AGMA untuk desain kekuatan lentur atau ketahanan kontak roda gigi.</p>
<h4>Keterkaitan</h4><p>Menerapkan perhitungan efisiensi Bab 8 pada roda gigi lurus. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai roda gigi berdiameter sangat kecil dengan z_1 &lt; 12 demi menghemat ruang sehingga kecepatan geser dan rugi panas di ujung gigi melonjak.</p>
</details>
<details>
<summary><h3>D. Gesekan Tinggi pada Roda Gigi Cacing (Worm Gear) dan Kondisi Mengunci Diri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa roda gigi cacing mengalami kecepatan geser sangat besar, efisiensi rendah, dan dapat mengunci diri bila sudut lead kecil.</p>
<h4>Poin bahasan</h4>
<ul><li>Dominasi gerak luncur tangensial pada ulir cacing dibanding roda gigi lurus.</li><li>Pengaruh sudut lead γ dan sudut gesek φ terhadap efisiensi η = tan γ / tan(γ + φ).</li><li>Syarat self-locking: sudut lead γ &lt; sudut gesek φ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi transmisi roda gigi cacing (cacing sebagai penggerak): η = tan γ / tan(γ + φ), dengan φ = arctan(μ).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi worm gear: (1) hitung sudut lead γ dari geometri ulir; (2) periksa koefisien gesek pasangan bahan (umumnya baja keras–perunggu fosfor); (3) hitung η maju; (4) jika γ &lt; φ, mekanisme mampu menahan beban balik secara statis namun tetap hati-hati pada getaran.</p>
<h4>Contoh &amp; latihan</h4><p>Roda gigi cacing ber-sudut lead γ = 8° dengan μ = 0,08 (φ ≈ 4,57°) memiliki efisiensi maju η = tan(8°)/tan(12,57°) ≈ 0,1405/0,2230 ≈ 63,0%. Sekitar 37% daya input langsung berubah menjadi panas! Jika γ = 4° (&lt; 4,57°), sistem bersifat self-locking statis. Latihan: hitung η jika μ turun menjadi 0,04 karena pelumas baik (γ = 8°).</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengaruh gesekan statis/kinematis; perhitungan sirip pendingin bak worm gear ada di perpindahan kalor.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sudut gesek Bab 1E dan self-locking ulir pada Bab 14. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan worm gear yang nyaris self-locking sebagai satu-satunya rem pengaman pada mesin pengangkat beban berat yang rentan getaran.</p>
</details>
<details>
<summary><h3>E. Pemilihan Pasangan Material Roda Gigi Kering Ringan (Logam–Polimer)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kapan pasangan baja–polimer (POM/nilon) atau polimer–polimer sesuai untuk gear ringan tanpa pelumasan cair.</p>
<h4>Poin bahasan</h4>
<ul><li>Keuntungan baja–POM: kebisingan rendah, tidak butuh pelumas cair, dan massa ringan.</li><li>Keterbatasan termal polimer terhadap panas gesek kontinu.</li><li>Larangan memasangkan dua gear plastik identik tanpa memperhitungkan titik panas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pasangan berbeda kekerasan dan konduktivitas termal (baja membuang panas, polimer meredam gesekan dan getaran) menekan risiko leleh gigi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih pasangan ringan: (1) gunakan roda gigi baja untuk pinion penggerak berkecepatan lebih tinggi; (2) pasangkan dengan roda gigi POM/asetal lebih besar; (3) periksa batas beban pv dan suhu lingkungan kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Pada printer atau alat dapur, pinion baja keras yang memutar roda gigi asetal (POM) memiliki μ kering sekitar 0,20–0,25 dengan suara halus dan tahan aus lama tanpa menodai komponen dengan gemuk. Latihan: jelaskan mengapa pinion penggerak sebaiknya dari baja, bukan plastik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas cetakan injeksi gigi plastik (Buku 64).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan melanjutkan ke gesekan pada bantalan gulir dan geser (Bab 12). Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Memasang dua roda gigi nilon berkecepatan tinggi di ruang tertutup tanpa pelumas sehingga panas terperangkap dan gigi melunak.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Gesekan pada Bantalan Gulir dan Bantalan Luncur Kering</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sumber torsi gesek pada bantalan bola/rol serta busing luncur kering (perunggu berpelumas padat dan polimer), termasuk perhitungan rugi daya dan panas.</p>
<details>
<summary><h3>A. Sumber Torsi Gesek pada Bantalan Bola dan Bantalan Rol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurai komponen torsi gesek bantalan gulir dari histeresis kontak, mikro-selip, gesekan sangkar (cage), dan gesekan perapat (seal).</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi gesek kontak gulir elastis dan mikro-selip bola–alur.</li><li>Gesekan geser antara elemen gulir dan sangkar penahan.</li><li>Kontribusi besar perapat karet kontak (2RS) pada putaran rendah dan beban ringan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pendekatan sederhana torsi gesek bantalan gulir: M_f = 0,5 · μ_b · F · d, di mana μ_b koefisien gesek bantalan ekivalen (~0,0015 untuk bantalan bola beralur dalam terbuka), F beban radial/ekivalen (N), dan d diameter lubang poros (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung cepat: (1) ambil μ_b dari tipe bantalan (misal 0,0015 bola alur dalam, 0,0011 rol silinder, 0,004–0,005 bantalan aksial bola); (2) hitung M_f = 0,5·μ_b·F·d; (3) kalikan dengan ω untuk memperoleh rugi daya.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan bola 6205 (d = 25 mm = 0,025 m, μ_b ≈ 0,0015) menahan beban 2.000 N pada 1.500 rpm (ω ≈ 157,1 rad/s). Torsi gesek beban M_f = 0,5 × 0,0015 × 2.000 × 0,025 = 0,0375 N·m; daya rugi P_f ≈ 0,0375 × 157,1 ≈ 5,89 W. Latihan: hitung torsi gesek jika beban naik menjadi 4.000 N.</p>
<h4>Batas Cakupan</h4><p>Model lengkap torsi gesek SKF (termasuk efek viskositas gemuk dan hambatan seal) dibahas pada katalog produsen dan elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep gulir dan mikro-selip dari Bab 7 pada elemen bantalan nyata. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan torsi gesek karet seal (2RS) pada aplikasi beban sangat ringan yang kadang justru melampaui gesekan bola itu sendiri.</p>
</details>
<details>
<summary><h3>B. Bantalan Luncur Kering (Dry Sliding Bearing): Perunggu Grafit dan Polimer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi karakteristik gesekan bantalan luncur kering berbahan PTFE, POM, atau perunggu bertabur grafit.</p>
<h4>Poin bahasan</h4>
<ul><li>Keunggulan tanpa sistem oli: bersih, bebas perawatan, cocok untuk lingkungan makanan/berdebu.</li><li>Rentang tipikal μ kering: PTFE komposit (~0,05–0,10), perunggu grafit (~0,10–0,18).</li><li>Peran panas sebagai pembatas kecepatan putar maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Torsi gesek busing luncur silinder: M_f = μ · F · (d / 2), di mana d diameter poros (m) dan F beban radial (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Seleksi busing kering: (1) pastikan kecepatan dan tekanan memenuhi batas pv (Subbab 8C); (2) periksa kekerasan dan kekasaran poros pasangan agar busing tidak cepat tergerus; (3) hitung rugi torsi M_f.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 25 mm (r = 0,0125 m) berbeban 2.000 N di dalam busing PTFE komposit (μ = 0,08) menghasilkan torsi gesek M_f = 0,08 × 2.000 × 0,0125 = 2,0 N·m—lebih dari 50 kali lipat torsi gesek bantalan bola 6205 di Subbab 12A! Latihan: bandingkan daya rugi kedua bantalan pada putaran 300 rpm.</p>
<h4>Batas Cakupan</h4><p>Desain bantalan hidrodinamik penuh dibahas pada Buku 06.</p>
<h4>Keterkaitan</h4><p>Menyambung perbandingan tumpuan gulir vs geser pada Subbab 7E. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memasang busing PTFE mahal di atas poros baja kasar penuh bekas bubutan sehingga permukaan polimer cepat terparut habis.</p>
</details>
<details>
<summary><h3>C. Torsi Start versus Torsi Jalan pada Sistem Bantalan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan rasio lonjakan torsi start terhadap torsi jalan pada bantalan gulir dibandingkan busing luncur kering.</p>
<h4>Poin bahasan</h4>
<ul><li>Bantalan gulir memiliki torsi start hampir sama dengan torsi jalan.</li><li>Busing luncur kering mengalami lonjakan torsi start akibat μ_s &gt; μ_k.</li><li>Dampak pada pemilihan motor dan presisi pemosisian posisi awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio lonjakan T_start / T_run mendekati 1,0–1,2 untuk bantalan gulir, sedangkan pada busing logam kering bisa mencapai 1,4–2,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertimbangan start: (1) jika alat sering berhenti-jalan di bawah beban penuh, prioritaskan bantalan gulir atau busing berbasis PTFE; (2) pastikan motor memiliki cadangan torsi start memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah katrol beban yang sering start-stop berbeban 1.500 N akan jauh lebih mudah dikendalikan motor berdaya kecil bila memakai bantalan bola dibanding busing kuningan kering yang menempel sesaat tiap berhenti. Latihan: jelaskan mengapa busing grafit-perunggu lebih baik dari kuningan murni untuk kondisi start sering.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan viskositas dingin gemuk pada suhu minus.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung materi Bab 2 tentang μ_s dan μ_k. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menilai performa bantalan hanya dari koefisien gesek jalan kontinu tanpa mempertimbangkan lonjakan torsi start saat beban diam.</p>
</details>
<details>
<summary><h3>D. Pengaruh Ketidaksejajaran (Misalignment) dan Beban Kejut</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis bagaimana poros miring atau rumah bantalan melendut menaikkan gesekan lokal secara tajam.</p>
<h4>Poin bahasan</h4>
<ul><li>Konsentrasi tekanan pada tepi busing atau pinggir lintasan rol (edge loading).</li><li>Solusi mekanis: bantalan bola swaselar (self-aligning ball bearing) atau busing sferis.</li><li>Gejala awal: suhu rumah bantalan meningkat di satu sisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketidaksejajaran sudut θ_m kecil sekalipun (misal &gt; 0,1°–0,2° pada bantalan rol silinder kaku) menaikkan tegangan tepi dan gesekan secara drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Pencegahan misalignment: (1) periksa kekakuan poros agar lendutan di bantalan kecil; (2) gunakan bantalan self-aligning bila rangka berpotensi melengkung atau pengelasan tidak presisi; (3) periksa torsi putar tangan saat perakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Rangka pengaduk las panjang yang agak melengkung memaksa bantalan bola kaku bekerja miring 0,5° sehingga poros terasa seret dan rumah bantalan memanas cepat. Mengganti ke bantalan bola self-aligning atau pillow block sferis langsung menormalkan torsi putar. Latihan: sebutkan perbedaan toleransi sudut antara bantalan rol silinder dan bantalan bola self-aligning.</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti prosedur laser shaft alignment.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ketidakrataan planar Bab 10E dengan kasus poros. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Memasang bantalan dengan palu pada cincin dalam/luar yang miring sehingga merusak lintasan dan memicu kenaikan gesekan permanen.</p>
</details>
<details>
<summary><h3>E. Evaluasi Panas dan Ketepatan Jarak Bebas (Clearance) Bantalan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana clearance terlalu sempit akibat ekspansi termal menaikkan beban radial internal dan memicu kegagalan macet (seizure).</p>
<h4>Poin bahasan</h4>
<ul><li>Panas gesek memuai cincin dalam lebih cepat daripada cincin luar yang tersambung rangka dingin.</li><li>Hilangnya jarak bebas radial (thermal preload) dan kenaikan umpan balik panas (thermal runaway).</li><li>Pemilihan kelas clearance (misal C3 untuk suhu tinggi).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbedaan suhu ΔT antara cincin dalam dan luar menyusutkan clearance radial kira-kira Δc ≈ α · d_m · ΔT.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) beri celah ekspansi aksial (floating bearing) pada salah satu ujung poros panjang; (2) gunakan clearance C3 bila suhu operasi diperkirakan tinggi; (3) pantau suhu rumah bantalan saat uji coba awal.</p>
<h4>Contoh &amp; latihan</h4><p>Poros sepanjang 600 mm yang dijepit mati (fixed-fixed) tanpa bantalan bebas akan menahan ekspansi termal sekitar ΔL = 12×10⁻⁶ × 0,6 × 40 ≈ 0,29 mm saat memanas 40 °C, menghasilkan gaya aksial besar yang menaikkan gesekan bantalan berkali lipat. Latihan: jelaskan peran pasangan fixed–floating bearing.</p>
<h4>Batas Cakupan</h4><p>Analisis termal penuh bantalan kecepatan tinggi ada pada katalog pabrikan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi jembatan ke luncuran mesin perkakas pada Bab 13. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira bantalan yang lebih rapat (nol celah) selalu lebih presisi dan lebih baik tanpa memperhitungkan ekspansi panas operasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Gesekan pada Rel Luncur, Panduan Linier, dan Mesin Perkakas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perbandingan mekanisme panduan luncur geser (dovetail/box way) versus rel linier gulir, termasuk efek beban eksentris yang memicu penguncian (binding/jamming).</p>
<details>
<summary><h3>A. Pengaruh Beban Eksentris dan Syarat Penguncian (Drawer Binding/Jamming)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan syarat geometri rasio panjang luncur terhadap jarak gaya tarik agar laci atau meja geser tidak mengunci sendiri saat didorong.</p>
<h4>Poin bahasan</h4>
<ul><li>Timbulnya momen kopel ketika gaya tarik bekerja pada jarak offset e dari garis geser.</li><li>Syarat agar laci/slider tidak macet: panjang bidang luncur L &gt; 2 · μ · e (untuk simetri dua sisi).</li><li>Mengapa selip lancar di tengah bisa macet total bila didorong dari pinggir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk peluncur berjarak tinggi/panjang L yang ditarik dengan offset e dari sumbu gesek, kondisi bebas macet (anti-jamming) mensyaratkan e / L &lt; 1 / (2 · μ_s), atau L &gt; 2 · μ_s · e.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa geometri slider: (1) ukur jarak offset e antara garis kerja aktuator/pegangan dan pusat bidang luncur; (2) ukur panjang bantalan luncur L sepanjang arah gerak; (3) pastikan L &gt; 2 · μ_s · e dengan faktor keamanan (umumnya pakai rasio L/d ≥ 1,5–2,0).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah laci atau slider dengan μ_s = 0,40 memiliki pegangan di pinggir dengan offset e = 250 mm. Panjang rel minimum agar tak macet adalah L &gt; 2 × 0,40 × 250 = 200 mm. Jika rel terlalu pendek (150 mm), semakin kuat didorong semakin keras gaya normal jepitnya sehingga laci mengunci mati! Latihan: hitung panjang L minimum bila μ_s diturunkan menjadi 0,15 memakai pelapis PTFE.</p>
<h4>Batas Cakupan</h4><p>Tidak memperhitungkan lendutan elastis rangka atau kelonggaran sudut ekstrem.</p>
<h4>Keterkaitan</h4><p>Menerapkan hukum gesekan kering Bab 1 ke fenomena binding mekanisme sehari-hari. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mendorong satu ujung meja geser lebar menggunakan satu aktuator tanpa pemandu tengah atau rel cukup panjang, lalu heran ketika meja macet saat baru mulai bergerak.</p>
</details>
<details>
<summary><h3>B. Panduan Luncur Geser (Box/Dovetail Way) versus Rel Linier Gulir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan trade-off gesekan, redaman getaran, kekakuan, dan ketahanan kotoran antara panduan luncur tradisional dan rel bola linier.</p>
<h4>Poin bahasan</h4>
<ul><li>Panduan box/dovetail: redaman getaran sangat tinggi, murah, tahan beban kejut, tetapi μ lebih tinggi (~0,05–0,15).</li><li>Rel linier gulir: μ sangat rendah (~0,002–0,005), bebas stick-slip, gerak cepat, namun lebih sensitif terhadap debu dan kurang meredam getaran.</li><li>Penggunaan lapisan polimer pengurang gesek (Turcite/PTFE) pada box way.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan panduan didasarkan pada perbandingan kebutuhan redaman getaran (mesin bubut/frais berat) vs kecepatan dan efisiensi energi (otomasi pick-and-place/CNC ringan).</p>
<h4>Rumus &amp; prosedur</h4><p>Panduan seleksi: (1) beban pemotongan berat penuh getaran → box way atau rel rol; (2) gerak cepat presisi, beban sedang, daya motor terbatas → rel linier bola; (3) lindungi kedua jenis dengan penutup lipat (bellow/wiper).</p>
<h4>Contoh &amp; latihan</h4><p>Mesin frais logam berat sering tetap mempertahankan panduan kotak (box way) berlapis PTFE karena mampu meredam getaran pahat tanpa chatter, sedangkan mesin 3D printer dan laser cutter memakai rel linier bola agar ringan dan cepat tanpa stick-slip. Latihan: pilih jenis panduan linier terbaik untuk pintu gerbang geser otomatis berdebu.</p>
<h4>Batas Cakupan</h4><p>Perhitungan umur nominal L10 rel linier bola dibahas pada katalog pabrikan.</p>
<h4>Keterkaitan</h4><p>Melengkapi bahasan perbandingan gulir vs geser pada Bab 7 dan Bab 12. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai rel bola tanpa wiper di bengkel kayu yang penuh serbuk sehingga bola tersumbat dan bergeser tanpa berputar.</p>
</details>
<details>
<summary><h3>C. Efek Penguatan Gaya Normal oleh Geometri Ekor Burung (Dovetail/V-Way)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bagaimana kemiringan bidang panduan berbentuk V atau dovetail menaikkan gaya gesek efektif dibanding bidang datar.</p>
<h4>Poin bahasan</h4>
<ul><li>Dekomposisi beban vertikal W menjadi dua gaya normal tegak lurus sisi miring V.</li><li>Koefisien gesek efektif μ_eff = μ / sin α (untuk sudut setengah V sebesar α).</li><li>Kompromi: stabilitas penuntun lurus lebih baik vs sedikit kenaikan gaya dorong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada alur V simetris bersudut setengah α terhadap bidang vertikal: N_total = W / sin α, sehingga F_f = μ · W / sin α = μ_eff · W.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) ukur sudut setengah puncak V (α); (2) hitung sin α; (3) bagi μ bahan dengan sin α untuk memperoleh μ_eff.</p>
<h4>Contoh &amp; latihan</h4><p>Meja mesin dengan alur V (sudut penuh 90°, sehingga α = 45°) dan μ = 0,10 mengalami μ_eff = 0,10 / sin(45°) ≈ 0,141—naik 41% dibandingkan panduan datar! Semakin runcing sudut V, semakin tinggi gaya geseknya. Latihan: hitung μ_eff jika sudut penuh alur V diperuncing menjadi 60° (α = 30°).</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung beban samping horizontal atau torsi guling meja.</p>
<h4>Keterkaitan</h4><p>Analog dengan peningkatan gaya normal pada sabuk-V (Bab 15). Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai μ datar langsung pada panduan berbentuk V atau dovetail sehingga meremehkan gaya dorong aktuator.</p>
</details>
<details>
<summary><h3>D. Pengaruh Wiper (Penyeka Debu) dan Perapat pada Gaya Gesek Rel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kontribusi gaya seret karet wiper yang sering diabaikan pada sistem aktuator ringan.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi wiper menjaga rel bersih dari serpihan logam dan debu.</li><li>Gaya seret konstan wiper karet yang dapat mendominasi beban pada meja tanpa muatan.</li><li>Keseimbangan keketatan wiper antara perlindungan bersih dan rugi gesek.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaya gerak total rel berpelindung: F_total = F_beban_gesek + F_wiper.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat merancang aktuator mini: (1) cek data gaya geser segel/wiper dari lembar data pabrikan; (2) pastikan motor mampu menggerakkan gaya konstan tersebut bahkan saat beban meja nol.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah blok rel linier kecil dengan muatan 100 N memiliki gesekan bola hanya ~0,3 N (μ_r = 0,003), tetapi gaya seret wiper karet gandanya bisa mencapai 2–4 N—sepuluh kali lebih besar dari gesekan bola itu sendiri! Latihan: sebutkan dampak melepas wiper demi mengurangi gaya gesek di bengkel logam.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup formulasi kimia elastomer wiper.</p>
<h4>Keterkaitan</h4><p>Menghubungkan peran partikel ketiga (Bab 5C) dengan proteksi rel nyata. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Merancang sistem gerak ultra-ringan hanya memakai rumus μ_r·N tanpa memasukkan konstanta hambatan wiper karet.</p>
</details>
<details>
<summary><h3>E. Menyelaraskan Gaya Gesek dan Kekakuan untuk Menghindari Chatter Meja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan pemahaman Bab 9 dan Bab 13 guna mencegah getaran potong pada panduan mesin perkakas.</p>
<h4>Poin bahasan</h4>
<ul><li>Kaitan kekakuan sambungan, pelumasan selip-rendah, dan beban preload.</li><li>Efek gesekan negatif pada gerak sangat lambat (umpan finish).</li><li>Pentingnya penyetelan gib strip (baji penyetel celah) secara seimbang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gib strip yang terlalu ketat menaikkan N internal dan risiko stick-slip/panas; terlalu longgar memungkinkan getaran lateral (chatter).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyetelan: (1) pastikan jalur bersih dan terlumasi; (2) kencangkan baut gib perlahan hingga celah goyang hilang; (3) uji kelancaran gerak lambat di seluruh panjang langkah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mesin bubut manual, gib strip yang disetel terlampau kencang demi 'kekakuan' justru memicu loncatan saat memutar roda tangan pelan sehingga permukaan benda kerja bergelombang. Latihan: sebutkan dua gejala bahwa penyetelan gib terlalu ketat vs terlalu longgar.</p>
<h4>Batas Cakupan</h4><p>Analisis modal dinamika struktur mesin perkakas berada di luar lingkup buku.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan menuju analisis ulir daya pada Bab 14. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengencangkan gib strip semaksimal mungkin dengan asumsi makin keras makin presisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Gesekan pada Ulir Daya, Dongkrak Sekrup, dan Baji</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan analisis keseimbangan bidang miring (Bab 1) ke dalam baji (wedge) dan ulir daya (power screw/lead screw), menunjukkan perhitungan torsi naik/turun, efisiensi, serta syarat penguncian diri.</p>
<details>
<summary><h3>A. Analogi Baji dan Ulir Persegi: Sudut Kemiringan Heliks (λ)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuka lilitan ulir menjadi bidang miring segitiga siku-siku dengan sudut heliks λ = arctan(l / (π·d_m)).</p>
<h4>Poin bahasan</h4>
<ul><li>Pembedaan pitch p (jarak antar-puncak ulir) dan lead l (jarak tempuh aksial satu putaran penuh).</li><li>Diameter rata-rata ulir d_m sebagai tempat kerja gaya tangensial.</li><li>Analogi langsung mengangkat beban pada ulir = mendorong balok naik bidang miring sudut λ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>tan λ = l / (π · d_m), dengan l = n_start · p (m) dan d_m diameter rata-rata ulir (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah geometri: (1) identifikasi jumlah awal ulir (single/double start) untuk mencari lead l; (2) ukur d_m; (3) hitung sudut heliks λ = arctan(l / (π·d_m)).</p>
<h4>Contoh &amp; latihan</h4><p>Ulir persegi tunggal ber-pitch 4 mm (l = 0,004 m) dan diameter rata-rata d_m = 20 mm (0,020 m) memiliki tan λ = 0,004 / (π × 0,020) ≈ 0,06366, sehingga sudut heliksnya λ ≈ 3,64°. Latihan: hitung sudut heliks jika ulir dijadikan double-start (l = 8 mm).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ulir persegi ideal; koreksi sudut sisi ulir trapesium dibahas di Subbab 14D.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung keseimbangan bidang miring Subbab 1E ke elemen mesin putar. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menyamakan pitch p dengan lead l pada ulir ganda (multi-start screw).</p>
</details>
<details>
<summary><h3>B. Torsi Mengangkat dan Menurunkan Beban pada Dongkrak Sekrup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung torsi input untuk mengangkat beban (T_R) dan menurunkan beban (T_L) memakai hubungan trigonometri sudut gesek.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan torsi naik: T_R = (F·d_m/2) · tan(λ + φ).</li><li>Persamaan torsi turun: T_L = (F·d_m/2) · tan(φ − λ).</li><li>Arti fisik ketika T_L bernilai positif (mengunci diri) versus negatif (turun sendiri/back-driving).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk ulir persegi: T_R = (F·d_m / 2) · (l + π·μ·d_m) / (π·d_m − μ·l); T_L = (F·d_m / 2) · (π·μ·d_m − l) / (π·d_m + μ·l).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) hitung sudut gesek φ = arctan(μ); (2) hitung sudut heliks λ; (3) gunakan T_R untuk gerak naik melawan beban; (4) periksa tanda T_L untuk mengetahui apakah sekrup butuh rem penahan agar beban tak melorot sendiri.</p>
<h4>Contoh &amp; latihan</h4><p>Dongkrak ulir persegi d_m = 20 mm, l = 4 mm (λ = 3,64°), μ = 0,15 (φ = 8,53°), mengangkat beban F = 5.000 N. Torsi naik T_R = (5.000×0,020/2) × tan(12,17°) = 50 × 0,2157 ≈ 10,78 N·m. Torsi turun T_L = 50 × tan(4,89°) ≈ 4,28 N·m (positif → self-locking). Latihan: hitung T_R bila μ diturunkan ke 0,08 dengan pelumas baik.</p>
<h4>Batas Cakupan</h4><p>Belum termasuk tambahan torsi gesek bantalan kerah (collar) yang dijelaskan pada Subbab 14E.</p>
<h4>Keterkaitan</h4><p>Melengkapi geometri Subbab 14A menuju efisiensi pada Subbab 14C. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira torsi menurunkan beban selalu nol atau tidak memerlukan tenaga pada ulir pengunci diri.</p>
</details>
<details>
<summary><h3>C. Efisiensi Ulir Daya dan Batas Maksimum 50% untuk Ulir Self-Locking</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan dan menafsirkan mengapa efisiensi ulir daya yang mampu mengunci diri tidak pernah melampaui 50%.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi efisiensi ulir η = T_ideal / T_R = tan λ / tan(λ + φ).</li><li>Syarat self-locking φ &gt; λ berkonsekuensi η &lt; tan λ / tan(2λ) &lt; 50%.</li><li>Pilihan sekrup bola (ball screw) ketika efisiensi tinggi (&gt;90%) dibutuhkan dan rem luar dipakai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>η = (F · l) / (2π · T_R) = tan λ / tan(λ + φ). Jika λ → φ⁻, maka η mendekati batas atas 50%.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi efisiensi: (1) hitung η dari pasangan λ dan φ; (2) bila efisiensi terlalu rendah (panas besar/motor boros), naikkan lead atau beralih ke sekrup bola (ball screw) dengan rem mekanis luar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dongkrak Subbab 14B (λ = 3,64°, φ = 8,53°), efisiensinya hanya η = tan(3,64°)/tan(12,17°) ≈ 0,0636/0,2157 ≈ 29,5%. Lebih dari 70% tenaga memutar dongkrak habis menjadi panas gesekan! Latihan: hitung efisiensi apabila dipakai sekrup dengan λ = 9° dan φ = 8,53° (tidak self-locking).</p>
<h4>Batas Cakupan</h4><p>Pembuktian batas 50% berlaku pada kondisi tanpa rugi kerah (collar); rugi kerah menurunkan efisiensi lebih jauh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan batas efisiensi worm gear (Bab 11D) dan ulir daya. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menuntut satu ulir daya sekaligus memiliki sifat self-locking DAN efisiensi 80%—hal yang secara fisika mustahil.</p>
</details>
<details>
<summary><h3>D. Koreksi Sudut Sisi Gigi pada Ulir Trapesium (Acme/Tr) dan Metrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung koefisien gesek ekivalen μ' = μ / cos β pada ulir yang memiliki kemiringan sisi gigi (thread angle).</p>
<h4>Poin bahasan</h4>
<ul><li>Gaya normal pada ulir miring lebih besar dibanding ulir persegi sebesar faktor 1 / cos β.</li><li>Nilai standar setengah sudut ulir: β = 14,5° (Acme), β = 15° (Trapesium ISO), β = 30° (Metrik V).</li><li>Mengapa ulir V lebih cocok untuk pengikat (mur-baut) dibanding pemindah daya berat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien gesek efektif ulir miring: μ' ≈ μ / cos β (pendekatan sangat akurat untuk sudut heliks kecil).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi cepat: (1) identifikasi jenis ulir dan setengah sudut sisinya β; (2) hitung μ' = μ / cos β; (3) masukkan μ' menggantikan μ ke rumus torsi dan efisiensi Subbab 14B–14C.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk μ = 0,15, ulir trapesium ISO (β = 15°) memberi μ' = 0,15 / cos(15°) ≈ 0,155 (+3,5%), sedangkan ulir V metrik (β = 30°) memberi μ' = 0,15 / cos(30°) ≈ 0,173 (+15,5%) sehingga lebih kuat mengunci tetapi kurang efisien untuk transmisi. Latihan: hitung μ' untuk ulir Acme (β = 14,5°) dengan μ = 0,12.</p>
<h4>Batas Cakupan</h4><p>Tidak memperhitungkan bentuk ulir gergaji (buttress) asimetris.</p>
<h4>Keterkaitan</h4><p>Menghubungkan penguncian baut Subbab 10C dengan ulir pemindah daya. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai rumus ulir persegi murni untuk ulir V metrik tanpa membagi μ dengan cos 30°.</p>
</details>
<details>
<summary><h3>E. Menambahkan Torsi Gesek Kerah/Bantalan Aksial dan Optimasi Total</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan torsi gesek ulir dengan torsi gesek permukaan bawah kerah atau bantalan dorong agar total kebutuhan torsi akurat.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan torsi total: T_total = T_ulir + T_collar.</li><li>Pengaruh besarnya pengurangan T_collar saat mengganti ring geser kering dengan bantalan bola aksial (thrust bearing).</li><li>Efisiensi keseluruhan dongkrak atau press ulir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>T_total = T_R + μ_c · F · (d_c / 2), di mana μ_c koefisien gesek kerah dan d_c diameter rata-rata kerah/bantalan aksial.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung total: (1) hitung T_R dari ulir; (2) hitung T_collar dari diameter rata-rata tumpuan aksial dan μ_c; (3) jumlahkan untuk menentukan ukuran motor/tuas; (4) evaluasi manfaat memasang thrust bearing.</p>
<h4>Contoh &amp; latihan</h4><p>Dongkrak Subbab 14B (T_R = 10,78 N·m, F = 5.000 N) memakai kerah baja kering berdiameter rata-rata d_c = 30 mm (μ_c = 0,15). T_collar = 0,15 × 5.000 × 0,015 = 11,25 N·m! Torsi total melonjak menjadi 22,03 N·m (lebih dari setengahnya habis di kerah). Memasang bantalan bola dorong (μ_c ≈ 0,005) memangkas T_collar menjadi hanya 0,38 N·m! Latihan: hitung kenaikan efisiensi total akibat penggantian kerah tersebut.</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti analisis tekuk (buckling) batang sekrup panjang.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dan memanfaatkan langsung rumus cakram geser Bab 10D. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menghitung efisiensi dongkrak sekrup hanya dari ulirnya saja sambil melupakan gesekan besar pada kerah penopang beban.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Gesekan pada Sabuk Datar, Sabuk-V, dan Tali pada Drum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan persamaan capstan/Euler–Eytelwein untuk sabuk datar, peningkatan cengkeraman pada sabuk-V, serta mekanisme pelilitan tali di sekitar drum atau bollard.</p>
<details>
<summary><h3>A. Persamaan Capstan (Euler–Eytelwein) untuk Sabuk Datar dan Tali</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan hubungan eksponensial F_1 / F_2 = e^(μ·θ) untuk menghitung rasio tegangan sisi kencang dan sisi kendor pada lilitan sabuk datar atau tali.</p>
<h4>Poin bahasan</h4>
<ul><li>Arti fisik pertumbuhan eksponensial gaya penahan saat sudut lilitan θ bertambah.</li><li>Kewajiban satuan sudut lilitan θ dalam radian (π rad = 180°).</li><li>Mengapa lilitan 2–3 kali pada tiang tambat mampu menahan gaya sangat besar dengan tarikan tangan kecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada ambang selip: F_1 / F_2 = e^(μ · θ), dengan F_1 tegangan sisi kencang (N), F_2 sisi kendor (N), μ koefisien gesek sabuk–puli, dan θ sudut lilitan kontak (radian).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) ubah sudut kontak dari derajat ke radian (θ_rad = θ_deg × π / 180); (2) kalikan μ × θ_rad; (3) hitung eksponensial e^(μ·θ) untuk memperoleh rasio F_1 / F_2 maksimum sebelum selip.</p>
<h4>Contoh &amp; latihan</h4><p>Tali rami pada drum besi (μ = 0,25) dililitkan 180° (θ = π ≈ 3,14 rad): rasio F_1/F_2 = e^(0,25×3,14) ≈ 2,19. Jika dililitkan 2 putaran penuh (θ = 4π ≈ 12,57 rad), rasionya meledak menjadi e^(3,14) ≈ 23,1! Artinya gaya tangan 50 N mampu menahan beban 1.155 N. Latihan: hitung rasio F_1/F_2 untuk tali 1,5 putaran pada μ = 0,30.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan efek gaya sentrifugal sabuk berkecepatan sangat tinggi (dibahas di Subbab 15D).</p>
<h4>Keterkaitan</h4><p>Menerapkan hukum Amonton diferensial pada permukaan melengkung. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memasukkan nilai sudut θ dalam satuan derajat (180) ke rumus eksponensial alih-alih radian (π).</p>
</details>
<details>
<summary><h3>B. Kapasitas Transmisi Torsi dan Efek Sudut Lilitan pada Puli Penggerak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung torsi maksimum dan daya yang dapat dipindahkan oleh penggerak sabuk datar sebelum mulai selip.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan gaya tarik efektif (F_1 − F_2) terhadap torsi T = (F_1 − F_2) · R dan daya P = (F_1 − F_2) · v.</li><li>Mengapa puli lebih kecil umumnya menjadi pembatas selip karena sudut lilitannya &lt; 180°.</li><li>Peran puli penegang (idler pulley) untuk menambah sudut kontak θ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daya maksimum sebelum selip: P = (F_1 − F_2)·v = F_1 · (1 − e^(−μ·θ)) · v, dengan v kecepatan linear sabuk (m/s).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kapasitas sabuk: (1) identifikasi puli dengan hasil kali μ·θ terkecil (biasanya puli kecil); (2) hitung rasio e^(μ·θ); (3) dari batas tegangan sabuk F_1,max hitung F_2 minimum dan torsi T = (F_1 − F_2)·R.</p>
<h4>Contoh &amp; latihan</h4><p>Sabuk datar memiliki tegangan izin sisi kencang F_1 = 600 N, sudut kontak puli kecil θ = 150° (2,62 rad), dan μ = 0,30. Rasio e^(0,30×2,62) ≈ 2,19, sehingga F_2 = 600/2,19 ≈ 274 N. Gaya efektif = 326 N; pada kecepatan sabuk 10 m/s daya maksimumnya P = 3.260 W (3,26 kW). Latihan: hitung kenaikan daya jika sudut kontak ditingkatkan menjadi 180° memakai idler.</p>
<h4>Batas Cakupan</h4><p>Tidak memperhitungkan kekuatan tarik sambungan sabuk atau umur lelah lentur.</p>
<h4>Keterkaitan</h4><p>Menghubungkan persamaan capstan Subbab 15A ke perhitungan daya Bab 8. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan sudut lilitan puli besar (&gt;180°) untuk menghitung kapasitas selip padahal puli kecil selip lebih dahulu.</p>
</details>
<details>
<summary><h3>C. Aksi Baji pada Sabuk-V (V-Belt Wedging Action)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dan menghitung peningkatan kapasitas gesek sabuk-V akibat sudut alur puli 2β melalui koefisien gesek efektif μ / sin β.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa gaya normal pada dua dinding miring alur sabuk-V jauh lebih besar dari gaya tekan radial sabuk datar.</li><li>Persamaan sabuk-V: F_1 / F_2 = e^(μ·θ / sin β), dengan sudut alur penuh standar umumnya 34°–40° (β = 17°–20°).</li><li>Mengapa dasar bawah sabuk-V tidak boleh menyentuh dasar alur puli (kehilangan aksi baji).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio tegangan ambang selip sabuk-V: F_1 / F_2 = e^(μ_eff · θ), di mana μ_eff = μ / sin β (β setengah sudut alur puli).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan sabuk duduk di dinding samping miring (tidak mentok bawah); (2) hitung μ_eff = μ / sin β; (3) masukkan ke persamaan eksponensial capstan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada alur puli 38° (β = 19°, sin 19° ≈ 0,3256) dengan μ = 0,25 dan θ = π rad, sabuk-V memiliki μ_eff = 0,25 / 0,3256 ≈ 0,768! Rasio F_1/F_2 = e^(0,768×3,14) ≈ 11,16—dibanding hanya 2,19 untuk sabuk datar! Latihan: hitung rasio F_1/F_2 sabuk-V bila sudut alur 34° (β = 17°).</p>
<h4>Batas Cakupan</h4><p>Asumsi dinding alur kaku dan sabuk cukup lentur membentuk kontak penuh.</p>
<h4>Keterkaitan</h4><p>Menunjukkan prinsip penguatan gaya normal baji yang paralel dengan alur V pada Bab 13C. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menggunakan sabuk yang sudah aus tipis hingga menyentuh dasar datar alur puli sehingga aksi baji hilang dan sabuk terus berdecit selip.</p>
</details>
<details>
<summary><h3>D. Tegangan Sentrifugal dan Selip Elastis (Creep) pada Sabuk Berjalan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa sabuk yang tidak selip total pun tetap mengalami selip elastis kecil (1–2%) serta kehilangan daya akibat gaya sentrifugal di kecepatan tinggi.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan selip elastis mikro (belt creep) yang normal akibat perbedaan regangan sisi kencang/kendor versus selip makro (gross slip).</li><li>Gaya sentrifugal F_c = m' · v² yang mengurangi gaya tekan efektif sabuk ke puli.</li><li>Kecepatan optimum transmisi sabuk sebelum kerugian sentrifugal mendominasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dengan efek sentrifugal massa per panjang sabuk m' (kg/m): (F_1 − F_c) / (F_2 − F_c) = e^(μ·θ), di mana F_c = m' · v² (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kecepatan tinggi: (1) hitung F_c = m'·v²; (2) kurangkan dari tegangan sisi kencang F_1; (3) bila F_c mendekati separuh F_1, pertimbangkan sabuk bergigi (timing belt) atau reduksi kecepatan.</p>
<h4>Contoh &amp; latihan</h4><p>Sabuk ber-massa 0,2 kg/m yang berjalan pada 25 m/s mengalami tegangan sentrifugal F_c = 0,2 × 25² = 125 N. Jika tegangan awal sabuk kecil, gaya tekan ke puli turun drastis dan sabuk mudah selip saat beban mendadak naik. Latihan: hitung F_c bila kecepatan sabuk dinaikkan ke 35 m/s.</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti perangkat lunak desain panjang/umur sabuk pabrikan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan deformasi elastis dengan rugi energi Bab 8. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menyetel tegangan awal sabuk berlebihan saat menghadapi selip kecepatan tinggi alih-alih mengecek gaya sentrifugal atau kondisi alur.</p>
</details>
<details>
<summary><h3>E. Bandingkan Transmisi Sabuk Gesek versus Sabuk Bergigi (Synchronous Belt)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kapan suatu perancangan sebaiknya memilih sabuk-V/datar berbasis gesekan dibanding sabuk bergigi positif.</p>
<h4>Poin bahasan</h4>
<ul><li>Keunggulan sabuk gesek: mampu selip saat macet (fail-safe alami), lebih murah, dan senyap.</li><li>Keunggulan sabuk bergigi: tanpa selip (sinkronisasi rasio tepat), tegangan pratekan rendah sehingga beban radial bantalan jauh lebih kecil.</li><li>Dampak pemilihan pada umur bantalan dan perlindungan motor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kecepatan sabuk gesek memiliki toleransi selip elastis kecil (~1–2%), sedangkan timing belt memiliki rasio kinematis tepat (0% selip).</p>
<h4>Rumus &amp; prosedur</h4><p>Keputusan desain: (1) jika butuh proteksi beban kejut alami (misal pencacah ranting) → sabuk-V; (2) jika butuh sinkronisasi posisi sudut (misal camshaft, printer 3D) atau beban bantalan rendah → sabuk bergigi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mesin pencacah kayu, sabuk-V sengaja dibiarkan bisa selip sesaat bila pisau menghantam batu sehingga poros motor terlindung. Pada poros pemindah waktu (camshaft) mesin mobil, selip sekecil apa pun merusak katup sehingga wajib memakai timing belt bergigi atau rantai. Latihan: pilih jenis sabuk untuk mesin bor duduk dan jelaskan dua alasannya.</p>
<h4>Batas Cakupan</h4><p>Detail gigi profil HTD/GT2 dibahas pada elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi jembatan ke aplikasi pengereman &amp; kopling kering (Bab 16). Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai sabuk-V untuk mekanisme pemosisian sudut presisi tanpa sensor umpan balik (encoder).</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Gesekan Terkendali pada Rem dan Kopling Kering</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan konseptual pasangan friksi yang justru memanfaatkan gesekan tinggi, stabil, dan tahan panas—yaitu rem cakram, rem tromol, dan kopling pelat kering.</p>
<details>
<summary><h3>A. Persyaratan Tribologi Khusus Rem dan Kopling: μ Tinggi dan Stabil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa bahan friksi rem menuntut nilai μ sedang-tinggi (0,30–0,50) yang stabil terhadap suhu, kecepatan, dan kelembapan.</p>
<h4>Poin bahasan</h4>
<ul><li>Stabilitas μ jauh lebih penting daripada nilai μ puncak sesaat yang sulit dikendalikan.</li><li>Kebutuhan ketahanan termal tinggi dan keausan kampas lebih dulu dibanding cakram mahal.</li><li>Sifat tanpa bunyi decit (NVH baik) dan tidak mencemari lingkungan secara berlebihan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Torsi pengereman ideal berbanding lurus dengan μ: T_b = n_s · μ · F_n · R_eff, di mana n_s jumlah bidang gesek aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat menilai bahan kampas: (1) periksa grafik μ terhadap suhu; (2) hindari bahan yang μ-nya melonjak tajam saat dingin (menyentak) atau jatuh drastis saat panas (fade); (3) cocokkan kekerasan terhadap cakram besi cor atau baja.</p>
<h4>Contoh &amp; latihan</h4><p>Kampas rem semi-metalik modern dirancang menjaga μ di kisaran stabil 0,35–0,42 dari suhu kamar hingga ~300 °C. Bahan ber-μ ekstrem 0,70 namun tidak stabil sering menyebabkan roda terkunci tak terduga saat hujan atau dingin. Latihan: sebutkan tiga sifat utama bahan kampas rem ideal.</p>
<h4>Batas Cakupan</h4><p>Komposisi kimia aditif organik/keramik resin kampas dibahas dalam teknik material.</p>
<h4>Keterkaitan</h4><p>Menerapkan rumus cakram geser Bab 10D ke aplikasi pengereman nyata. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menganggap semakin tinggi nilai μ suatu kampas, semakin baik kualitas rem tersebut tanpa melihat kestabilan terhadap suhu dan keausan cakram.</p>
</details>
<details>
<summary><h3>B. Perhitungan Torsi Rem Cakram dan Peran Radius Efektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya tekan kaliper yang diperlukan sebuah rem cakram untuk mencapai torsi pengereman target.</p>
<h4>Poin bahasan</h4>
<ul><li>Geometri bantalan rem cakram dengan dua sisi permukaan jepit (n_s = 2).</li><li>Pendekatan jari-jari efektif R_eff ≈ (r_i + r_o)/2 untuk bantalan sektor sempit.</li><li>Pengaruh penambahan diameter cakram terhadap penurunan gaya tekan kaliper.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Torsi rem cakram dua sisi: T_b = 2 · μ · F_n · R_eff, di mana F_n gaya tekan tiap sisi kaliper (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan torsi pengereman target T_b dari inersia dan perlambatan; (2) tetapkan R_eff cakram dan μ konservatif; (3) selesaikan gaya tekan kaliper F_n = T_b / (2·μ·R_eff).</p>
<h4>Contoh &amp; latihan</h4><p>Rem cakram (r_i = 0,10 m, r_o = 0,14 m → R_eff = 0,12 m) dengan μ = 0,35 membutuhkan torsi 168 N·m. Gaya tekan kaliper yang diperlukan tiap sisi adalah F_n = 168 / (2 × 0,35 × 0,12) = 2.000 N. Latihan: hitung ulang F_n jika diameter cakram diperbesar hingga R_eff = 0,15 m.</p>
<h4>Batas Cakupan</h4><p>Belum mencakup perancangan tekanan hidrolik master silinder atau kekakuan cakram.</p>
<h4>Keterkaitan</h4><p>Langsung memakai model cakram Bab 10D pada sistem keselamatan gerak. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Melupakan faktor 2 (dua sisi permukaan cakram yang dijepit kampas kanan dan kiri) sehingga gaya kaliper dihitung dua kali lipat dari semestinya.</p>
</details>
<details>
<summary><h3>C. Efek Self-Energizing pada Rem Tromol Sepatu (Leading vs Trailing Shoe)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara fisik bagaimana arah putaran tromol membantu menarik sepatu rem ke dinding drum (leading shoe) atau mendorongnya keluar (trailing shoe).</p>
<h4>Poin bahasan</h4>
<ul><li>Keseimbangan momen terhadap pin engsel sepatu rem.</li><li>Mengapa leading shoe menghasilkan gaya rem jauh lebih besar daripada trailing shoe untuk gaya dorong aktuator sama.</li><li>Risiko penguncian tiba-tiba (grabbing) bila efek self-energizing berlebihan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada sepatu pengarah (leading shoe), momen akibat gaya gesek mengurangi gaya aktuator yang dibutuhkan: F_act = (M_N − M_f) / c; pada trailing shoe keduanya saling menjumlah: F_act = (M_N + M_f) / c.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis sepatu: (1) periksa arah putar drum; (2) bila gaya gesek menarik sepatu makin menekan drum terhadap engselnya → leading shoe; (3) bila mendorong menjauhi drum → trailing shoe.</p>
<h4>Contoh &amp; latihan</h4><p>Rem tromol parkir dua sepatu memimpin (duo-servo/two-leading) sangat kuat pada satu arah putar karena kedua sepatu menikmati efek self-energizing, namun menjadi jauh lebih lemah saat kendaraan mundur. Latihan: sebutkan satu keuntungan dan satu kelemahan rem tromol dibanding rem cakram.</p>
<h4>Batas Cakupan</h4><p>Penurunan integral tekanan sinus pada sepatu panjang dibahas lengkap di elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menghubungkan geometri penguncian diri Bab 1 dan Bab 14 dengan pengereman tromol. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memasang mekanisme sepatu rem terbalik setelah servis sehingga efektivitas rem turun drastis saat bergerak maju.</p>
</details>
<details>
<summary><h3>D. Penurunan Gesekan akibat Panas (Brake Fade) dan Kontaminasi Air</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis dua penyebab utama kehilangan performa rem mendadak—panas berlebih (fade) dan film air—serta fitur desain mitigasinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Brake fade akibat penguraian resin pengikat organik dan pelepasan gas pada suhu ekstrem.</li><li>Efek aquaplaning film air tipis di permukaan cakram saat hujan.</li><li>Fitur mitigasi: cakram berventilasi (vented disc), alur/slot buang gas dan air, serta pemilihan kompon tahan panas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada brake fade, penurunan μ dari 0,40 ke 0,20 langsung memangkas kapasitas torsi pengereman hingga 50% untuk gaya tekan pedal yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Mitigasi desain: (1) hitung ΔT pengereman berulang memakai neraca energi Bab 8D; (2) sediakan ventilasi radial pada cakram untuk beban berat; (3) tambahkan slot pembersih air/debu kampas bila beroperasi di luar ruangan.</p>
<h4>Contoh &amp; latihan</h4><p>Menuruni jalan pegunungan panjang hanya dengan rem cakram tanpa bantuan engine braking dapat menaikkan suhu kampas di atas 350 °C hingga timbul bau hangus dan pedal terasa 'keras tapi tidak menggigit' (gas-layer fade). Latihan: sebutkan fungsi alur (slot) pada permukaan cakram rem performa tinggi.</p>
<h4>Batas Cakupan</h4><p>Analisis perpindahan panas CFD kipas internal cakram berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Mengaitkan pemanasan kontak Bab 3C dan neraca energi Bab 8D dengan keselamatan. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap rem yang memudar saat panas selalu disebabkan oleh minyak rem mendidih saja, padahal permukaan kampas bisa mengalami penurunan μ tajam secara fisik.</p>
</details>
<details>
<summary><h3>E. Kopling Pelat Kering: Transmisi Torsi, Selip Penyambungan, dan Keausan Merata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kapasitas torsi kopling kering tunggal/ganda serta memahami panas yang dilepaskan saat penyambungan (engagement slip).</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan kapasitas torsi kopling kering dengan n pasang bidang gesek.</li><li>Pentingnya faktor keamanan torsi (1,3–2,0) agar kopling tidak selip saat puncak beban.</li><li>Dampak panas tinggi akibat kebiasaan 'setengah kopling' terlalu lama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>T_c = n · μ_s · F_a · R_eff, dengan n jumlah pasang bidang gesek efektif dan F_a gaya pegas diafragma aksial.</p>
<h4>Rumus &amp; prosedur</h4><p>Desain awal kopling kering: (1) kalikan torsi maksimum motor dengan faktor keamanan; (2) gunakan asumsi keausan seragam R_eff = (r_o + r_i)/2; (3) periksa panas sesaat selama selip engagement 0,5–1,5 detik.</p>
<h4>Contoh &amp; latihan</h4><p>Kopling pelat tunggal kering dua sisi (n = 2) dengan r_i = 0,08 m, r_o = 0,12 m (R_eff = 0,10 m), μ = 0,32, dan gaya pegas 3.000 N mampu menahan T_c = 2 × 0,32 × 3.000 × 0,10 = 192 N·m sebelum selip. Latihan: hitung kapasitas torsi jika diubah menjadi kopling ganda (n = 4) dengan pegas sama.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup desain pegas diafragma atau aktuator hidrolik pelepasan kopling.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan rumus cakram geser Bab 10D bersama perhitungan daya panas Bab 8A. Sumber: Bowden &amp; Tabor (2001).</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai μ_k yang lebih kecil atau malah μ_s tanpa faktor keamanan pada kopling yang sering terkena beban kejut.</p>
</details>
<details>
<summary><h3>F. Batas Panas dan Pemeliharaan Celah pada Rem dan Kopling Kering</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan batas aus dan penyesuaian celah bebas (air gap) agar gesekan pengereman dan pelepasan tetap konsisten.</p>
<h4>Poin bahasan</h4>
<ul><li>Peran air gap kecil (0,3–1,0 mm) untuk menghindari gesekan seret (drag) saat rem dilepas.</li><li>Dampak panas dari rem yang sedikit menyeret terus-menerus.</li><li>Penanda aus kampas (wear indicator) untuk mencegah kontak logam–logam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bila celah bebas hilang (drag), daya rugi parasit kontinu P_drag = T_drag · ω terus memanaskan cakram bahkan tanpa pengereman.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi desain: (1) sediakan mekanisme pengembali pegas atau penyetel otomatis; (2) pastikan batas ketebalan minimum kampas mudah terlihat tanpa membongkar penuh kaliper.</p>
<h4>Contoh &amp; latihan</h4><p>Kampas rem yang habis total membuat pelat baja belakang langsung menggesek cakram besi cor; nilai μ menjadi tak stabil, muncul bunyi gesekan logam keras, dan cakram berisiko retak tergores dalam. Latihan: sebutkan dua kerugian langsung dari rem cakram yang sedikit menyeret (drag) saat berjalan normal.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 16 tentang pemanfaatan gesekan terkendali.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan kembali ke prinsip keterawatan dan pemantauan aus. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menyetel celah rem terlalu rapat agar respons pedal terasa instan sehingga menimbulkan panas gesek drag kontinu.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Gesekan pada Polimer, Elastomer, dan Permukaan Tekstil/Kertas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan perbedaan mendasar gesekan bahan non-logam lunak—khususnya polimer rekayasa seperti PTFE/nilon dan elastomer—yang sering menyimpang dari hukum Amonton plastis logam.</p>
<details>
<summary><h3>A. Perbedaan Gesekan Polimer terhadap Logam: Deformasi Viskoelastis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa polimer bermodulus rendah mengalami dominasi kontak elastis dan kebergantungan pada suhu serta kecepatan.</p>
<h4>Poin bahasan</h4>
<ul><li>Modulus elastisitas E dan kekerasan polimer jauh lebih kecil dari logam.</li><li>Pengaruh viskoelastisitas terhadap ketergantungan μ pada laju geser dan waktu kontak.</li><li>Mengapa koefisien gesek banyak polimer sedikit menurun saat beban naik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kontak elastis ideal Hertzian (bola pada bidang), A_r ∝ N^(2/3), sehingga μ ∝ N^(−1/3) (menurun seiring kenaikan beban normal).</p>
<h4>Rumus &amp; prosedur</h4><p>Saat menggunakan tabel μ polimer: (1) selalu catat beban, kecepatan, dan suhu uji katalog; (2) jangan berasumsi nilai μ tetap sama di beban mikro maupun beban besar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kontak polimer–baja dengan deformasi elastis dominan, menaikkan beban normal 8 kali lipat hanya memperbesar luas kontak nyata 4 kali lipat (8^(2/3) = 4), sehingga nilai μ cenderung turun dibanding prediksi hukum Amonton murni. Latihan: sebutkan satu perbedaan perilaku gesekan antara baja–baja dan nilon–baja.</p>
<h4>Batas Cakupan</h4><p>Analisis kontak viskoelastis penuh berada di ranah mekanika polimer lanjut.</p>
<h4>Keterkaitan</h4><p>Menyambung batas model plastis logam Bab 4E ke perilaku non-logam. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menerapkan langsung nilai μ logam kering atau asumsi A_r ∝ N tanpa syarat pada kontak polimer lunak berbeban bervariasi.</p>
</details>
<details>
<summary><h3>B. Mekanisme Gesekan Rendah pada PTFE (Teflon) dan Film Transfer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan struktur rantai molekul halus PTFE dan terbentuknya film transfer tipis pada logam pasangan yang menghasilkan μ sangat rendah.</p>
<h4>Poin bahasan</h4>
<ul><li>Sifat rantai polimer PTFE yang halus dan energi permukaan rendah.</li><li>Pembentukan transfer film PTFE setebal puluhan nanometer di atas logam pasangan.</li><li>Keterbatasan PTFE murni: kekuatan tekan rendah, mudah rangkak (creep), dan butuh pengisi (glass/bronze/carbon filled).</li></ul>
<h4>Definisi &amp; notasi</h4><p>PTFE murni melawan baja halus memiliki nilai tipikal μ ≈ 0,04–0,10 pada beban sedang dan kecepatan rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Panduan penerapan PTFE: (1) gunakan PTFE berpengisi (misal glass/bronze/carbon) untuk meningkatkan ketahanan beban dan aus; (2) pastikan kekasaran logam pasangan cukup halus agar transfer film tidak terkikis habis; (3) perhatikan bahwa μ naik di kecepatan sangat tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Busing komposit logam yang dilapisi campuran PTFE–perunggu mampu menahan beban jauh lebih tinggi daripada PTFE murni sekaligus mempertahankan μ di bawah 0,10 tanpa oli selama bertahun-tahun. Latihan: jelaskan mengapa sedikit kekasaran terukur justru membantu menahan transfer film PTFE dibanding kaca cermin sempurna.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kimia sintesis fluoropolimer.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan busing luncur kering Bab 12B dan anti-stick-slip Bab 9E. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memakai PTFE murni untuk bantalan beban tinggi kontinu hingga mengalami cold flow (tergencet melebar keluar dari rumah bantalan).</p>
</details>
<details>
<summary><h3>C. Komponen Adhesi dan Histeresis pada Elastomer (Karet)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurai dua sumber utama gesekan elastomer terhadap permukaan kasar: adhesi molekuler antarmuka dan rugi histeresis internal akibat lekukan berulang.</p>
<h4>Poin bahasan</h4>
<ul><li>Adhesi dominan pada permukaan kering bersih dan sangat halus.</li><li>Histeresis dominan pada permukaan kasar, bergelombang, atau basah ketika lapisan air memutus adhesi.</li><li>Pengaruh suhu kerja terhadap kekakuan dan puncak rugi histeresis karet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model gesekan karet: μ_karet = μ_adhesi + μ_histeresis.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan kompon elastomer: (1) untuk cengkeraman kering halus (suction/grip) → kompon lunak berdaya rekat tinggi; (2) untuk cengkeraman di permukaan kasar basah → perhatikan sifat histeresis kompon dan alur pembuangan air.</p>
<h4>Contoh &amp; latihan</h4><p>Di atas kaca kering halus, karet lunak memiliki cengkeraman adhesif yang sangat tinggi (μ &gt; 1,0). Begitu kaca dibasahi air sabun, adhesi anjlok dan karet menjadi licin; namun di atas aspal kasar basah, puncak batuan masih menekan karet sehingga histeresis tetap menyediakan traksi. Latihan: bedakan peran μ_adhesi dan μ_histeresis pada sol sepatu karet di lantai keramik basah vs aspal kasar.</p>
<h4>Batas Cakupan</h4><p>Pengantar umum untuk memahami perilaku ban karet pada Bab 18.</p>
<h4>Keterkaitan</h4><p>Menghubungkan histeresis Bab 7B ke gesekan geser elastomer. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap karet yang sangat licin di lantai keramik basah otomatis tidak memiliki daya cengkeram histeresis di jalan aspal kasar.</p>
</details>
<details>
<summary><h3>D. Pengaruh Pelumas, Air, dan Silikon terhadap Polimer dan Karet</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis sensitivitas polimer/elastomer terhadap pembengkakan (swelling), pelunakan, atau perubahan μ akibat cairan sekitar.</p>
<h4>Poin bahasan</h4>
<ul><li>Air sebagai pelumas tipis menurunkan μ banyak polimer (terkadang juga menyebabkan ekspansi dimensi seperti nilon/PA6).</li><li>Pembengkakan kimia elastomer karet akibat minyak mineral/bensin yang merusak cengkeraman.</li><li>Penggunaan gemuk silikon kompatibel untuk pasangan karet–plastik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilon (PA6/PA66) menyerap kelembapan hingga beberapa persen massa sehingga ukuran lubang busing bisa menyempit dan mengubah celah poros.</p>
<h4>Rumus &amp; prosedur</h4><p>Checklist kompatibilitas cairan: (1) cek ketahanan kimia polimer/elastomer terhadap cairan operasi (air, oli, pelarut); (2) beri cadangan kelonggaran radial lebih besar bagi busing nilon di lingkungan lembap; (3) hindari oli berbasis petroleum pada karet alam/EPDM.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang pemula mengganti O-ring tahan oli (NBR) dengan O-ring EPDM murah pada katup hidrolik; dalam beberapa minggu karet membengkak, gesekan katup melonjak drastis, dan mekanisme macet. Latihan: sebutkan satu polimer alternatif yang lebih stabil dimensi terhadap air dibanding nilon.</p>
<h4>Batas Cakupan</h4><p>Tabel ketahanan kimia lengkap dirujuk ke lembar data produsen elastomer.</p>
<h4>Keterkaitan</h4><p>Melengkapi pengaruh kelembapan lingkungan Bab 3D untuk bahan non-logam. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai minyak mesin biasa untuk melumasi seal karet EPDM atau komponen plastik yang tidak kompatibel.</p>
</details>
<details>
<summary><h3>E. Gesekan pada Kertas, Kain, dan Rol Pengumpan (Feed Rollers)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan hierarki koefisien gesek antar-lapisan untuk merancang pengumpan lembar (printer, mesin pengemas) agar menarik tepat satu lembar setiap kali.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat sukses pemisahan lembar tunggal: μ_rol-kertas &gt; μ_kertas-kertas &gt; μ_kertas-bantalan bawah (atau pemisah terbalik).</li><li>Pengaruh kelembapan kertas, debu serat, dan keausan permukaan karet rol.</li><li>Manfaat pola alur halus atau kompon poliuretan pada rol penarik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Agar lembar teratas tertarik tanpa menyeret lembar kedua: gaya gesek rol–lembar1 &gt; gaya gesek lembar1–lembar2, yakni μ_RK &gt; μ_KK (dengan tekanan normal sama).</p>
<h4>Rumus &amp; prosedur</h4><p>Perancangan pengumpan: (1) ukur atau estimasi μ antara dua lembar kertas/plastik; (2) pilih bahan rol (karet/poliuretan) dengan μ jauh lebih tinggi terhadap lembar; (3) gunakan bantalan pemisah (retard pad) di bawah tumpukan untuk menahan lembar kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Pada printer kantor, bila karet rol pengumpan kotor tertutup debu kertas putih, nilai μ_RK merosot mendekati μ_KK (~0,40–0,50) sehingga printer gagal menarik kertas (no-feed). Membersihkan karet rol dengan lap lembap segera memulihkan μ_RK &gt; 1,0. Latihan: tuliskan pertidaksamaan tiga koefisien gesek pada mekanisme pemisah lembar memakai retard pad.</p>
<h4>Batas Cakupan</h4><p>Analisis dinamika tekuk kertas berkecepatan tinggi berada di luar lingkup buku ini.</p>
<h4>Keterkaitan</h4><p>Penerapan praktis langsung konsep gesekan elastomer pada industri percetakan/pengemasan. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengira menambah kuat pegas tekan rol selalu memperbaiki penarikan kertas tunggal, padahal hal itu justru memperbesar kemungkinan double-feed bila μ_RK rendah.</p>
</details>
<details>
<summary><h3>F. Pengujian Kualitatif Kompatibilitas Pasangan Non-Logam Sebelum Produksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun prosedur skrining sederhana pada prototipe untuk mendeteksi bunyi decit, keausan serbuk, atau perubahan gaya pada pasangan plastik–logam/karet.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi awal tanda kegagalan non-logam: serbuk aus warna putih/hitam, suara decit stick-slip, dan lengket awal.</li><li>Pengaruh siklus suhu tinggi–rendah ringan terhadap penyusutan plastik.</li><li>Pencatatan asumsi nilai μ terukur sebagai batas desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skrining prototipe memeriksa stabilitas gaya tarik dan tampilan permukaan setelah ratusan hingga ribuan siklus kerja ringan.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan 4 cek cepat: (1) jalankan uji gerak berulang 500 siklus; (2) amati apakah gaya geser meningkat atau berfluktuasi; (3) cek adanya serbuk aus atau bekas leleh; (4) simpan catatan hasil sebelum pemesanan cetakan injeksi massal.</p>
<h4>Contoh &amp; latihan</h4><p>Menguji sepasang kait pengunci ABS terhadap rangka baja selama 200 siklus buka-tutup mengungkap suara berdecit nyaring akibat stick-slip. Menambahkan tekstur mikro halus atau mengganti salah satu sisi ke POM (asetal) menghilangkan bunyi tersebut sebelum produksi dimulai. Latihan: usulkan dua metrik sederhana yang diamati pada uji skrining engsel plastik 1.000 siklus.</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti uji tribometer ASTM penuh pada Buku 80.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dan mempersiapkan studi kasus ban karet pada Bab 18. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan klaim satu baris brosur 'low friction plastic' tanpa menguji langsung dengan pasangan permukaan dan kecepatan sebenarnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Gesekan Karet pada Ban dan Jalan Sekilas sebagai Gesekan yang Bergantung Beban Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kasus paling akrab dari penyimpangan hukum Amonton—gesekan ban karet pada jalan aspal/beton—yang menunjukkan penurunan μ seiring kenaikan beban vertikal (load sensitivity), pengaruh selip, dan drainase air.</p>
<details>
<summary><h3>A. Sensitivitas Beban (Load Sensitivity): Mengapa μ Ban Turun Saat Beban Naik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa menggandakan beban vertikal pada sebuah ban tidak menggandakan gaya cengkeram lateral/longitudinalnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Peningkatan luas kontak ban terhadap jalan tidak sebanding sempurna dengan beban karena kekakuan dinding samping dan sabuk.</li><li>Keterbatasan daya ikat molekul dan kelelahan puncak kompon saat tekanan kontak meningkat.</li><li>Konsekuensi pemindahan beban (weight transfer) saat mobil mengerem atau menikung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Karena μ efektif turun saat N bertambah, rata-rata cengkeraman pasangan ban kiri–kanan lebih tinggi saat beban terbagi merata daripada saat satu ban kelebihan beban dan satunya ringan.</p>
<h4>Rumus &amp; prosedur</h4><p>Penerapan prinsip: (1) sadari bahwa menambah beban mati di bagasi memang menambah gaya gesek absolut tetapi menurunkan rasio gaya/berat (percepatan maks); (2) jaga pusat gravitasi rendah agar perpindahan beban saat menikung kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah ban uji menghasilkan F_max = 4.000 N pada beban N = 4.000 N (μ = 1,00). Saat beban naik menjadi 6.000 N, gaya maksimumnya hanya naik ke 5.400 N (μ efektif = 0,90)—bukan 6.000 N. Latihan: hitung total gaya gesek lateral dua ban bila beban 8.000 N terbagi rata (4.000/4.000) vs tak rata (6.000/2.000, anggap μ(2kN) = 1,10).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan empiris Pacejka Magic Formula lengkap.</p>
<h4>Keterkaitan</h4><p>Menunjukkan contoh paling terkenal dari pelanggaran hukum Amonton Bab 1. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengira menambah beban berat di atas kendaraan selalu meningkatkan kemampuan menikung atau memendekkan jarak pengereman secara proporsional.</p>
</details>
<details>
<summary><h3>B. Rasio Selip Longitudinal (Slip Ratio) dan Puncak Cengkeraman Pengereman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca kurva gaya rem terhadap rasio selip dari 0% (gulir murni), puncak (sekitar 10–20% selip), hingga 100% (roda terkunci penuh).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi slip ratio s = (v_kendaraan − ω·R) / v_kendaraan saat pengereman.</li><li>Mengapa roda yang sedikit selip (10–20%) menghasilkan gaya rem lebih besar dibanding roda terkunci penuh (100%).</li><li>Peran sistem ABS (Anti-lock Braking System) menjaga selip di dekat puncak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada jalan kering, puncak μ_long umumnya terjadi sekitar s ≈ 10–20%, lalu turun menuju nilai luncur terkunci μ_lock (lebih rendah karena pemanasan lokal dan terputusnya kontak adhesi dinamis).</p>
<h4>Rumus &amp; prosedur</h4><p>Interpretasi kurva: (1) saat pengereman tanpa ABS hingga ban terkunci, jarak henti bertambah dan kendali setir hilang total; (2) sistem ABS melepaskan-menekan rem berulang untuk mempertahankan selip di zona puncak.</p>
<h4>Contoh &amp; latihan</h4><p>Bila puncak μ pada selip 15% bernilai 0,95 sedangkan saat terkunci penuh (100%) turun menjadi 0,72, pengereman terampil/ABS dapat memangkas jarak henti hingga lebih dari 20% sekaligus menjaga mobil tetap bisa dibelokkan menghindari rintangan. Latihan: hitung selisih jarak henti dari 20 m/s (v²/(2μg)) antara μ = 0,95 dan μ = 0,72.</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengabaikan hambatan udara dan perpindahan beban dinamis.</p>
<h4>Keterkaitan</h4><p>Menjelaskan padanan nyata dari perbedaan μ_s (puncak) vs μ_k (terkunci) pada Bab 2. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengira roda yang mengunci penuh menghasilkan pengereman paling cepat karena 'gesekan paling kasar'.</p>
</details>
<details>
<summary><h3>C. Alur Kembang Ban dan Bahaya Aquaplaning pada Jalan Basah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan fungsi alur tapak ban dalam mengevakuasi film air agar kontak padat karet–aspal tetap terjaga dan mencegah kehilangan traksi total.</p>
<h4>Poin bahasan</h4>
<ul><li>Tekanan hidrodinamik baji air di depan area kontak ban yang dapat mengangkat ban sepenuhnya (aquaplaning).</li><li>Peran kedalaman alur (tread depth) menampung dan menyalurkan air keluar ke samping.</li><li>Pengaruh kecepatan kendaraan terhadap ketebalan film air yang tersisa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saat tekanan baji air mendekati tekanan inflasi ban p, ban kehilangan kontak nyata dengan aspal sehingga μ efektif jatuh mendekati nol (&lt; 0,1).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi keselamatan basah: (1) kurangi kecepatan saat genangan dalam; (2) perhatikan batas aus alur ban (biasanya minimum 1,6 mm hukum, jauh lebih aman di atas 3 mm saat hujan deras); (3) periksa tekanan angin agar tapak tidak cekung di tengah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kecepatan tinggi di jalan tergenang air tipis, ban botak (slick) tanpa alur hampir seketika kehilangan kontak dengan aspal dan mobil meluncur tak terkendali walau roda masih berputar atau rem diinjak penuh. Latihan: jelaskan mengapa ban balap kering berbentuk licin (slick) namun berbahaya dipakai saat hujan.</p>
<h4>Batas Cakupan</h4><p>Bukan pembahasan dinamika fluida hidrodinamik penuh (fokus gesekan konseptual).</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan pemutusan adhesi oleh air pada Subbab 17C. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Mengira kompon karet lunak saja mampu menyingkirkan genangan air tanpa bantuan alur kembang ban.</p>
</details>
<details>
<summary><h3>D. Pengaruh Tekanan Udara Ban terhadap Tahanan Gulir dan Area Kontak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis pertukaran (trade-off) antara tahanan gulir rendah, bentuk jejak kontak, dan cengkeraman akibat tekanan inflasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Tekanan rendah: defleksi dinding besar, panas histeresis tinggi, tahanan gulir naik.</li><li>Tekanan berlebihan: bagian tengah tapak membulat menonjol, luas kontak berkurang, aus tengah tidak merata.</li><li>Tekanan rekomendasi pabrikan sebagai titik optimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk ban kendaraan penumpang, penurunan tekanan angin sebesar 20–30% dapat menaikkan tahanan gulir secara nyata akibat rugi histeresis yang membesar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan praktis: (1) ukur tekanan ban dalam kondisi dingin; (2) sesuaikan dengan beban muatan kendaraan; (3) periksa pola aus tapak (aus kedua bahu → kurang angin; aus tengah → kelebihan angin).</p>
<h4>Contoh &amp; latihan</h4><p>Menambah tekanan ban sepeda dari 3 bar menjadi 5 bar memperkecil jejak kontak dan menurunkan defleksi karet sehingga kayuhan terasa lebih ringan di aspal halus, namun menurunkan kenyamanan dan daya redam di jalan berbatu. Latihan: jelaskan trade-off tekanan angin ban mobil antara efisiensi bahan bakar dan stabilitas di jalan rusak.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan karkas baja internal ban.</p>
<h4>Keterkaitan</h4><p>Menyambung mekanisme histeresis tahanan gulir Bab 7B. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Memompa ban melebihi batas tekanan maksimum dinding ban demi mengejar irit bahan bakar sehingga mengorbankan keselamatan kontak jalan.</p>
</details>
<details>
<summary><h3>E. Pengaruh Suhu Operasi dan Kekerasan Kompon Karet</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan antara suhu kerja kompon, sifat viskoelastis, dan jendela performa cengkeraman ban.</p>
<h4>Poin bahasan</h4>
<ul><li>Ban jalan raya harian dirancang optimal pada suhu ruang hingga hangat sedang.</li><li>Ban balap membutuhkan suhu pemanasan tinggi untuk mencapai puncak adhesi dan histeresis.</li><li>Pengerasan kompon ban tua akibat oksidasi dan paparan sinar UV.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap kompon karet memiliki jendela suhu transisi optimum; terlalu dingin membuat karet kaku seperti plastik (μ rendah), terlalu panas membuatnya sobek atau meleleh (aus cepat).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan praktis: (1) sesuaikan jenis ban dengan iklim (musim dingin vs tropis); (2) ganti ban berdasarkan umur kalender (misalnya &gt; 5–6 tahun bila kompon sudah mengeras/retak halus) meski alurnya masih tebal.</p>
<h4>Contoh &amp; latihan</h4><p>Ban tua yang disimpan bertahun-tahun di ruang terbuka bisa memiliki kembang setebal 6 mm namun sangat licin saat hujan karena kompon karetnya telah mengeras dan kehilangan kemampuan menempel mikro (histeresis/adhesi) pada tekstur aspal. Latihan: sebutkan dua tanda visual atau rasa berkendara dari kompon ban yang sudah menua.</p>
<h4>Batas Cakupan</h4><p>Kimia vulkanisasi karet dan pengisi silika/carbon black berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman suhu elastomer pada Subbab 17C. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menilai kelayakan ban bekas hanya dari ketebalan alur kembang tanpa memeriksa tahun produksi dan kekerasan karet.</p>
</details>
<details>
<summary><h3>F. Ringkasan Implikasi Desain Sistem Kendaraan Ringan dan Troli Industri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menarik pelajaran praktis dari fisika gesekan ban ke pemilihan roda karet/poliuretan pada gerobak industri, kursi roda, dan robot ringan.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan roda poliuretan keras (tahanan gulir sangat rendah di lantai epoksi halus) vs karet lunak (traksi tinggi dan peredam getar).</li><li>Keterbatasan pengereman roda depan vs belakang pada troli berbeban miring.</li><li>Pentingnya uji coba di kondisi lantai basah atau beroli.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan roda kecil menuntut keseimbangan tiga metrik: gaya dorong awal (tahanan gulir), cengkeraman pengereman/anti-selip, dan kebisingan/kenyamanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Checklist seleksi roda: (1) cek jenis lantai (halus/kasar, kering/basah); (2) tentukan apakah prioritasnya efisiensi dorong atau cengkeraman; (3) perhatikan beban maksimum per roda agar ban tak gepeng permanen (flat-spotting).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah robot pengantar gudang yang melaju di lantai beton dipoles licin memilih roda poliuretan ber-durometer sedang karena memberi keseimbangan terbaik antara efisiensi baterai (histeresis rendah) dan traksi berhenti tanpa selip. Latihan: pilih material roda terbaik untuk troli dorong rumah sakit dan sebutkan alasannya.</p>
<h4>Batas Cakupan</h4><p>Menutup pembahasan studi kasus khusus ban sebelum masuk ke batas akhir hukum Coulomb pada Bab 19.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 7, Bab 17, dan Bab 18 menjadi keputusan rekayasa praktis. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memasang roda plastik keras licin pada troli beban berat di jalur tanjakan lantai basah sehingga mudah meluncur tak terkendali.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Batas Hukum Coulomb untuk Beban Sangat Ringan dan Sangat Berat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum batas keberlakuan hukum gesekan klasik Amonton–Coulomb pada dua ekstrem—beban sangat ringan berskala mikronewton (didominasi gaya adhesi permukaan) dan beban sangat berat (deformasi plastis massal/pemotongan)—serta memberikan panduan memilih model gesekan yang tepat.</p>
<details>
<summary><h3>A. Rezim Beban Sangat Ringan (Skala Mikro/Nano): Dominasi Gaya Adhesi Permukaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa pada beban mendekati nol, gaya gesek tidak ikut menuju nol akibat gaya tarik antarmolekul dan jembatan kapiler air.</p>
<h4>Poin bahasan</h4>
<ul><li>Kehadiran beban adhesi intrinsik F_adh (van der Waals, elektrostatik, dan meniskus air).</li><li>Rumus modifikasi sederhana F_f = μ · (N + F_adh) atau hukum Derjaguin.</li><li>Relevansi pada sensor MEMS, kepala baca hard disk, dan mekanisme jam tangan presisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada skala mikro ketika N sebanding dengan gaya tarik permukaan F_adh: F_f = μ · (N + F_adh), sehingga koefisien gesek tampak μ_app = F_f / N = μ · (1 + F_adh / N) dapat membesar tak terhingga saat N → 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah beban masuk rezim ekstrem rendah: (1) bandingkan besarnya beban normal N dengan estimasi gaya adhesi/kapiler; (2) bila F_adh signifikan, jangan gunakan F_f = μ·N murni; (3) kendalikan kelembapan atau gunakan lapisan hidrofobik untuk menekan gaya kapiler.</p>
<h4>Contoh &amp; latihan</h4><p>Di dalam perangkat MEMS silikon berskala mikrometer, dua bagian ringan berbeban normal beberapa mikronewton dapat langsung menempel permanen (stiction) akibat meniskus uap air yang menimbulkan gaya tarik puluhan mikronewton—jauh lebih besar dari berat komponennya sendiri! Latihan: jelaskan secara matematis mengapa rasio F_f/N meledak saat N → 0 bila terdapat gaya adhesi konstan F_adh &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Teori kontak nanomekanika JKR/DMT lengkap dibahas pada buku nanotribologi khusus.</p>
<h4>Keterkaitan</h4><p>Mengakhiri busur pemikiran yang dimulai pada Subbab 1B dan 3B. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap gaya gesek selalu sama dengan nol tepat ketika beban normal luar dilepas pada benda mikro ringan dan halus.</p>
</details>
<details>
<summary><h3>B. Rezim Beban Sangat Berat: Deformasi Plastis Massal dan Batas Geser Luluh (k)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa hukum Coulomb gagal ketika tekanan normal mencapai atau melampaui batas luluh material, sehingga gaya gesek dibatasi oleh kekuatan geser luluh bulk k.</p>
<h4>Poin bahasan</h4>
<ul><li>Prediksi mustahil Coulomb μ·p &gt; k pada proses penempaan, ekstrusi, dan pemesinan.</li><li>Model gesekan Tresca/konstan (friction factor m): τ_f = m · k, dengan 0 ≤ m ≤ 1 dan k ≈ σ_y / √3 (von Mises).</li><li>Transisi halus dari rezim Coulomb ke rezim plastis penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada batas plastis penuh, tegangan geser antarmuka tak dapat melampaui kekuatan geser luluh material lunak: τ_f = min(μ · p, m · k), dengan k ≈ σ_y / √3 (Pa).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi beban ekstrem: (1) hitung nilai prediksi Coulomb τ_C = μ · p; (2) hitung batas geser luluh material k ≈ σ_y / √3; (3) jika τ_C &gt; k, gunakan model batas geser plastis τ_f = m · k (biasanya m = 0,05–0,20 terlumasi, mendekati 1,0 kering melekat).</p>
<h4>Contoh &amp; latihan</h4><p>Baja lunak memiliki tegangan luluh σ_y = 250 MPa sehingga k ≈ 250 / 1,732 ≈ 144 MPa. Pada proses penempaan bertekanan p = 600 MPa dengan μ = 0,40, rumus Coulomb memprediksi tegangan geser 240 MPa—mustahil karena logam sudah mengalir luluh pada 144 MPa! Maka gaya gesek aktual dibatasi oleh kekuatan geser luluh bulk. Latihan: hitung batas tegangan geser luluh k untuk aluminium murni σ_y = 100 MPa.</p>
<h4>Batas Cakupan</h4><p>Analisis elemen hingga pembentukan logam (metal forming) penuh berada di rumpun manufaktur.</p>
<h4>Keterkaitan</h4><p>Menutup analisis batas beban berat pada Subbab 3B. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memasukkan model Coulomb tanpa batas atas ke dalam simulasi penempaan atau pemesinan hingga memunculkan gaya gesek tak realistis.</p>
</details>
<details>
<summary><h3>C. Penyimpangan pada Kecepatan Sangat Tinggi dan Efek Pelelehan Permukaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kondisi ketika kecepatan luncur sangat tinggi (puluhan m/s) melelehkan lapisan sangat tipis permukaan sehingga μ anjlok.</p>
<h4>Poin bahasan</h4>
<ul><li>Contoh ikonik: pisau sepatu seluncur es dan proyektil logam berkecepatan sangat tinggi.</li><li>Terbentuknya lapisan tipis cair (melt lubrication) akibat pemanasan gesek intens.</li><li>Mengapa asumsi Coulomb independen-kecepatan runtuh di rezim kecepatan ekstrem.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketika laju pembangkitan panas q" = μ·p·v melampaui kapasitas konduksi panas material, suhu permukaan menyentuh titik leleh T_m dan tegangan geser jatuh ke hambatan viskos cairan tipis.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi potensi melt lubrication: (1) periksa produk p·v yang sangat tinggi; (2) waspadai bahwa penurunan μ drastis di awal dapat langsung diikuti keausan leleh/kerusakan berat bila tidak terkendali.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kontak baja terhadap baja atau polimer di kecepatan ekstrem (misal bantalan peluncur kecepatan tinggi atau ban/rem), pelelehan permukaan tipis sesaat membuat gaya gesek turun mendadak namun meninggalkan jejak oksidasi dan alur gosong. Latihan: sebutkan satu contoh fenomena pelelehan gesek yang bermanfaat dalam proses manufaktur (misalnya friction stir welding).</p>
<h4>Batas Cakupan</h4><p>Pemodelan hidrodinamika lapisan leleh tidak diturunkan secara matematis di sini.</p>
<h4>Keterkaitan</h4><p>Melengkapi tinjauan batas kecepatan Subbab 1D dan 3C. Sumber: Stachowiak &amp; Batchelor (2013).</p>
<h4>Kesalahan umum</h4><p>Mengekstrapolasi koefisien gesek dari uji lambat 0,1 m/s langsung ke aplikasi luncur 50 m/s.</p>
</details>
<details>
<summary><h3>D. Peta Pemilihan Model Gesekan untuk Kebutuhan Rekayasa Praktis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan panduan cepat memilih model gesekan paling tepat berdasarkan rentang beban, kecepatan, material, dan kehadiran pelumas.</p>
<h4>Poin bahasan</h4>
<ul><li>Rezim beban sedang kering: hukum Amonton–Coulomb (F = μ·N) cukup akurat.</li><li>Rezim beban sangat ringan/mikro: tambahkan suku adhesi F_adh.</li><li>Rezim beban sangat berat/pembentukan: gunakan batas geser luluh (τ = m·k).</li><li>Rezim terlumasi cair: berpindah ke kurva Stribeck (Buku 73) dan teori hidrodinamika/EHL (Buku 76).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ringkasan 4 model: (1) Coulomb F = μ·N; (2) Derjaguin F = μ·(N+F_adh); (3) Plastis τ = min(μp, mk); (4) Fluida/Stribeck μ = f(ηN/P).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih model dalam 3 pertanyaan: (1) Apakah ada pelumas cair yang memisahkan permukaan? Bila ya, rujuk Buku 73/76; (2) Apakah beban normal skala mikro dan permukaan sangat halus? Bila ya, sertakan F_adh; (3) Apakah tekanan p melampaui batas luluh material? Bila ya, batasi dengan k.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sambungan baut baja berbeban kerja normal, model Coulomb (atau nut factor K) sudah memadai. Untuk proses tempa panas aluminium, wajib memakai model friction factor m·k. Latihan: tentukan model gesekan paling tepat untuk (a) balok rem sepeda, (b) sensor mikro MEMS, (c) ekstrusi batang aluminium.</p>
<h4>Batas Cakupan</h4><p>Peta ini merupakan sintesis tingkat pengantar tanpa mengulas metode numerik kontak elemen hingga.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–19 menjadi alat bantu keputusan rekayasa. Sumber: Bhushan (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai satu model tunggal F = μ·N di semua skala tanpa memeriksa rezim fisiknya terlebih dahulu.</p>
</details>
<details>
<summary><h3>E. Ketidakpastian Data Koefisien Gesek dan Praktik Faktor Keamanan Desain</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekankan bahwa koefisien gesek bukan konstanta fisika mutlak melainkan properti sistem (tribosystem) yang selalu memiliki sebaran statistik.</p>
<h4>Poin bahasan</h4>
<ul><li>Sumber variasi nilai μ di lapangan: kelembapan, oksida, debu, sisa oli, kekasaran berubah akibat aus.</li><li>Strategi memilih batas konservatif: pakai μ_min untuk keamanan pengereman/penahan beban, pakai μ_max untuk menghitung kebutuhan daya motor.</li><li>Kewajiban validasi uji prototipe nyata (Buku 80) bila gesekan bersifat kritis bagi keselamatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Desain aman gesekan memakai dua batas: (1) Skenario tahan/rem/self-lock → gunakan μ_min terendah yang mungkin terjadi; (2) Skenario daya penggerak/torsi start → gunakan μ_max tertinggi yang mungkin terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur menetapkan rentang desain: (1) ambil nilai referensi katalog ±20–30% (atau dari uji); (2) jalankan perhitungan daya dengan batas atas μ_max; (3) jalankan perhitungan keamanan selip/rem dengan batas bawah μ_min; (4) rencanakan uji eksperimen bila rentang terlalu lebar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pasangan rem kering diperkirakan memiliki μ dalam rentang 0,30–0,45, maka perancang wajib memastikan gaya kaliper cukup menghentikan beban bahkan saat μ = 0,30 (μ_min), sementara struktur dudukan kaliper harus tahan menahan gaya saat μ = 0,45 (μ_max)! Latihan: tentukan mana nilai μ (min atau max) yang dipakai untuk menghitung (a) torsi motor penggerak meja geser, (b) kapasitas tahan-selip sambungan baut.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas analisis probabilistik reliabilitas Weibull.</p>
<h4>Keterkaitan</h4><p>Melengkapi prinsip kehati-hatian rekayasa seluruh buku dan mengaitkan ke Buku 80. Sumber: Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Memakai satu angka titik rata-rata dari internet (misalnya μ = 0,35) tanpa memeriksa sensitivitas bila kondisi aktual turun ke 0,25 atau naik ke 0,45.</p>
</details>
<details>
<summary><h3>F. Peta Jalan Pembelajaran Lanjutan Rumpun Tribologi dan Pelumasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup Buku 71 dengan menghubungkan pemahaman gesekan kering dan adhesi ke seluruh rangkaian buku lanjut di rumpun Tribologi dan Pelumasan.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari hukum gesekan dan adhesi (Buku 71) menuju topografi kekasaran dan area kontak nyata (Buku 72).</li><li>Menuju kurva Stribeck dan tiga rezim pelumasan (Buku 73) serta pelumas dan aditif (Buku 74–75).</li><li>Menuju pembentukan film tebal dan EHL (Buku 76), mekanisme keausan (Buku 77), perapat/pelumasan sistem (Buku 78–79), dan pengukuran eksperimen tribologi (Buku 80).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien gesek adalah respons satu tribosistem utuh: pasangan bahan + kekasaran permukaan + kondisi pelumas + lingkungan + kinematika.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memperdalam topik setelah Buku 71: (1) pelajari pengukuran profil kekasaran (Ra, Rq, Rz) dan kurva Abbott–Firestone pada Buku 72; (2) lanjutkan ke rezim pelumasan Stribeck pada Buku 73; (3) rujuk standar ASTM pengujian gesek saat masuk ke Buku 80.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang insinyur yang merancang sistem poros–bantalan lengkap akan memadukan pemahaman gesekan kering saat start (Buku 71), kekasaran permukaan poros (Buku 72), transisi rezim pelumasan Stribeck (Buku 73), dan ketebalan film oli EHL (Buku 76). Latihan: tuliskan satu pertanyaan desain pada mesin di sekitar Anda yang membutuhkan gabungan Buku 71 dan Buku 72 sekaligus.</p>
<h4>Batas Cakupan</h4><p>Berfungsi sebagai penutup dan peta navigasi kurikulum rumpun Tribologi dan Pelumasan.</p>
<h4>Keterkaitan</h4><p>Menutup keseluruhan 19 bab Buku 71 dan membuka transisi mulus ke Buku 72. Sumber: Bowden &amp; Tabor (2001); Bhushan (2013); Stachowiak &amp; Batchelor (2013); Hutchings &amp; Shipway (2017).</p>
<h4>Kesalahan umum</h4><p>Menganggap masalah tribologi cukup diselesaikan hanya dengan mengganti bahan tanpa memikirkan kekasaran, pelumasan, dan keausan secara terpadu.</p>
</details>
</details>
