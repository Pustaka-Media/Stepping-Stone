<h1>Bilangan Kompleks dan Analisis Kompleks: Bentuk Polar, De Moivre, Akar Persatuan, Integral Kontur, Residu, dan Transformasi Möbius</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan buku:</strong> Buku ini memuat dua lapis materi: aljabar bilangan kompleks (bentuk polar, de Moivre, akar dan akar persatuan, Bab 1–10) dan analisis kompleks (limit dan turunan kompleks, integral kontur, formula Cauchy, deret Taylor–Laurent, residu, dan transformasi Möbius, Bab 11–22). Prasyarat Bab 11–22 adalah kalkulus real satu variabel (limit, turunan, dan integral) serta Bab 1–10 buku ini; pembaca yang hanya memerlukan aljabar kompleks dapat berhenti setelah Bab 10 beserta tugas audit domain pada Bab 22 yang relevan.</p>

<details>
<summary><h2>Bab 1: Struktur dan aritmetika kompleks</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun bilangan kompleks dari pasangan bilangan real, lalu menurunkan operasi dasarnya dari definisi. Penekanan pada makna setiap komponen dan pemeriksaan hasil membantu mencegah kesalahan tanda sebelum konsep modulus dan konjugasi dikembangkan lebih lanjut.</p>

  <details>
  <summary><h3>A. Pasangan real dan satuan imajiner</h3></summary>

  <p><strong>Catatan:</strong> Dua komponen harus dibandingkan serentak saat menyamakan bilangan. Definisi melalui pasangan juga menjelaskan bahwa simbol i merujuk pada objek tertentu, bukan aturan hitung yang berdiri sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bilangan kompleks sebagai pasangan real dan menjelaskan peran i.</p>

  <h4>Poin bahasan</h4>
  <p>Bilangan kompleks dibangun dari pasangan berurutan bilangan real dengan aturan operasi yang ditetapkan. Kesamaan pasangan menuntut kesamaan kedua komponennya, sedangkan satuan i diturunkan dari pasangan (0,1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ℂ terdiri atas pasangan (a,b), dengan a,b∈ℝ; perkalian ditetapkan oleh (a,b)(c,d)=(ac−bd,ad+bc), dan i=(0,1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan perkalian pasangan untuk menghitung i². Bandingkan hasilnya dengan pasangan (−1,0), lalu kenali (a,b) sebagai bentuk a+bi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan kuadrat pasangan i=(0,1). Langkah 1: gunakan rumus perkalian dengan a=0, b=1, c=0, dan d=1. Langkah 2: diperoleh (0·0−1·1, 0·1+1·0)=(−1,0). Hasil akhir: i²=−1. Verifikasi: pasangan (−1,0) bersesuaian dengan −1+0i. Latihan: hitung (1,2)(2,−1) sebagai pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini menetapkan operasi pasangan kompleks dan tidak membangun teori umum medan atau membahas geometri bidang kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi pasangan menjadi dasar untuk membaca komponen pada bagian B dan menghitung operasi pada bagian C–E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Bagian real dan imajiner</h3></summary>

  <p><strong>Catatan:</strong> Istilah imajiner tidak berarti koefisiennya bukan real. Dalam bentuk baku, Im z adalah koefisien real yang mengalikan i, bukan keseluruhan suku imajiner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan Re z dan Im z dengan membedakan koefisien dari suku yang memuat i.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk baku z=a+bi memisahkan komponen real dan imajiner secara tunggal. Kesamaan dua bilangan kompleks dapat diperiksa dengan menyamakan komponen realnya dan komponen imajinernya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=a+bi, dengan a,b∈ℝ, Re z=a dan Im z=b; keduanya bernilai real, dan z=w tepat ketika Re z=Re w serta Im z=Im w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bilangan dalam bentuk a+bi dengan koefisien real. Baca koefisien tanpa i sebagai Re z dan koefisien i sebagai Im z, lalu gunakan keduanya untuk memeriksa kesamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan bagian real dan imajiner z=−6+5i. Langkah 1: cocokkan z dengan bentuk baku a+bi. Langkah 2: identifikasi a=−6 dan b=5, tanpa menyertakan i pada b. Hasil akhir: Re z=−6 dan Im z=5. Verifikasi: −6+5i tersusun dari komponen real −6 dan suku 5i. Latihan: tentukan Re dan Im dari 8−3i.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini membahas komponen untuk bilangan kompleks berhingga dalam bentuk baku, bukan pemetaan kompleks atau fungsi dengan nilai kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan komponen dipakai dalam penjumlahan pada bagian C dan dalam pemisahan persamaan kompleks pada Bab 3A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Penjumlahan dan pengurangan</h3></summary>

  <p><strong>Catatan:</strong> Penjumlahan dan pengurangan dilakukan secara terpisah pada komponen real dan imajiner. Pemeriksaan dengan operasi balik dapat mendeteksi perubahan tanda yang keliru sebelum perhitungan dilanjutkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan dan mengurangkan bilangan kompleks dengan mengoperasikan kedua komponennya.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan pasangan mempertahankan urutan komponen, sedangkan pengurangan dapat dipandang sebagai penjumlahan dengan lawan. Unsur nol dan pemeriksaan operasi balik menegaskan konsistensi hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=a+bi dan w=c+di, z±w=(a±c)+(b±d)i; unsur nol ialah 0+0i dan lawan z adalah −a−bi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun suku real dan suku berkoefisien i secara terpisah. Hitung masing-masing komponen dengan tanda yang tepat, tulis kembali dalam bentuk baku, lalu periksa dengan operasi balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung (−5+2i)−(3−7i). Langkah 1: kurangkan bagian real, yaitu −5−3=−8. Langkah 2: kurangkan koefisien i, yaitu 2−(−7)=9. Hasil akhir: −8+9i. Verifikasi: (−8+9i)+(3−7i)=−5+2i, sama dengan bilangan semula. Latihan: hitung (4−6i)+(−9+2i).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini mencakup operasi aditif pada ℂ dalam bentuk baku dan tidak membahas perkalian, pembagian, atau sifat metrik modulus.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil pengelompokan komponen menjadi landasan perkalian distributif pada bagian D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Perkalian dan siklus pangkat i</h3></summary>

  <p><strong>Catatan:</strong> Siklus pangkat berlaku untuk i karena i²=−1, bukan sebagai pola umum bagi semua bilangan kompleks. Kembangkan perkalian terlebih dahulu, kemudian sederhanakan pangkat i dengan identitas tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan bilangan kompleks dan menyederhanakan pangkat bulat taknegatif dari i.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian menggunakan sifat distributif dan identitas i²=−1 untuk mengembalikan hasil ke bentuk baku. Pangkat i berulang dalam siklus empat, sehingga pangkat besar cukup direduksi menurut sisanya saat dibagi empat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k≥0 dan r∈{0,1,2,3}, i^(4k+r)=i^r; hasil kali (a+bi)(c+di)=(ac−bd)+(ad+bc)i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan hasil kali dengan sifat distributif. Ganti setiap i² dengan −1, gabungkan komponen sejenis, lalu sederhanakan pangkat i dengan menghitung sisa pembagian pangkatnya oleh empat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: sederhanakan (1−3i)(4+2i)+i^18. Langkah 1: hasil kali pertama ialah 4+2i−12i−6i²=10−10i. Langkah 2: 18=4·4+2, sehingga i^18=i²=−1. Hasil akhir: 9−10i. Verifikasi: perkalian memberi bagian real 4+6=10 dan bagian imajiner 2−12=−10. Latihan: hitung (2−i)(−1+5i).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini membahas hasil kali dan pangkat taknegatif i; pangkat negatif serta rumus pangkat kompleks belum dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Perkalian ini mendasari pembagian melalui konjugat pada bagian E dan rumus de Moivre pada Bab 5. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.1 dan §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Pembagian melalui pasangan konjugat</h3></summary>

  <p><strong>Catatan:</strong> Penyebut nol tidak menjadi sah hanya karena pembilang juga nol. Mengalikan pembilang dan penyebut dengan konjugat penyebut menghasilkan penyebut real, selama bilangan yang dibagi bukan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil bagi kompleks dengan konjugat dan memeriksanya melalui perkalian balik.</p>

  <h4>Poin bahasan</h4>
  <p>Konjugat mengubah tanda komponen imajiner dan membantu merasionalkan penyebut kompleks. Hasil bagi diperoleh dengan mengalikan pembilang serta penyebut oleh konjugat penyebut yang tidak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk w=u+vi≠0, konjugatnya ialah w̄=u−vi dan w w̄=u²+v²; maka z/w=z w̄/(u²+v²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan penyebut tidak nol, lalu kalikan pembilang dan penyebut dengan konjugatnya. Sederhanakan penyebut menjadi bilangan real, susun pembilang dalam bentuk baku, lalu uji dengan perkalian balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung (5−i)/(2+3i). Langkah 1: kalikan pembilang dan penyebut dengan konjugat penyebut 2−3i. Langkah 2: pembilang menjadi (5−i)(2−3i)=7−17i dan penyebut menjadi 2²+3²=13. Hasil akhir: 7/13−17i/13. Verifikasi: (7/13−17i/13)(2+3i)=[(7−17i)(2+3i)]/13=(65−13i)/13=5−i. Latihan: hitung (1+4i)/(3−2i).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini membahas pembagian dengan penyebut taknol melalui konjugat, bukan definisi lengkap modulus atau sifat geometrisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas hasil kali dengan konjugat dikembangkan menjadi modulus pada Bab 2B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Konjugasi, modulus, dan estimasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan identitas aljabar bilangan kompleks dengan batas ukuran yang diperlukan untuk memahami limit dan estimasi.</p>

  <details>
  <summary><h3>A. Hukum konjugasi</h3></summary>

  <p><strong>Catatan:</strong> Konjugasi mempertahankan penjumlahan dan perkalian, tetapi bukan perkalian dengan setiap skalar kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hukum konjugasi untuk jumlah, hasil kali, dan invers bilangan kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Konjugasi mengubah tanda bagian imajiner dan merupakan operasi involutif. Operasi ini mempertahankan penjumlahan serta perkalian, tetapi hanya linear terhadap skalar real.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=x+iy∈ℂ, konjugatnya adalah z̄=x−iy; berlaku z̄̄=z, (z+w)̄=z̄+w̄, dan (zw)̄=z̄w̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap bilangan dalam bentuk x+iy, lalu terapkan definisi konjugat. Kembangkan kedua ruas dan cocokkan bagian real serta imajiner untuk membuktikan identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan konjugat (4−i)(2+3i). Langkah 1: kembangkan hasil kali menjadi 11+10i. Langkah 2: ubah tanda bagian imajiner dengan hukum konjugasi. Hasil akhir: ((4−i)(2+3i))̄=11−10i=(4+i)(2−3i). Verifikasi: (4+i)(2−3i)=11−10i. Latihan: buktikan (z/w)̄=z̄/w̄ untuk w≠0.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membahas identitas konjugasi aljabar, bukan sifat pemetaan konjugasi sebagai fungsi kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Hukum ini mendukung pembahasan modulus pada subbab B dan mengantar ke fungsi kompleks pada Bab 12. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §1.1; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Modulus dan kuadrat modulus</h3></summary>

  <p><strong>Catatan:</strong> Modulus menyatakan panjang, sedangkan kuadrat modulus menyatakan kuadrat panjang; keduanya tidak boleh tertukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung modulus dan menjelaskan hubungannya dengan kuadrat modulus suatu bilangan kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus adalah panjang vektor yang mewakili bilangan kompleks pada bidang. Nilainya selalu tak negatif dan nol tepat ketika bilangan tersebut nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika z=x+iy∈ℂ, maka |z|=√(x²+y²) dan |z|²=z z̄=x²+y²; akar yang dipakai tak negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi bagian real x dan imajiner y, hitung x²+y², lalu ambil akar kuadrat tak negatif. Periksa bahwa hasilnya nol hanya jika x=y=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung modulus z=5−12i. Langkah 1: kuadratkan komponennya, sehingga x²+y²=5²+(−12)²=25+144=169. Langkah 2: ambil akar tak negatif dari 169. Hasil akhir: |5−12i|=13 dan |5−12i|²=169. Verifikasi: (5−12i)(5+12i)=25+144=169. Latihan: tentukan |−8+15i| dan kuadrat modulusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada modulus titik kompleks, tanpa memperkenalkan norma fungsi atau ukuran himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Modulus menjadi radius dalam bentuk polar pada Bab 4A dan dasar estimasi pada subbab D. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §1.2; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Modulus hasil kali dan invers</h3></summary>

  <p><strong>Catatan:</strong> Hukum modulus hasil kali dapat diturunkan langsung dari konjugasi dan definisi kuadrat modulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hukum modulus pada perkalian, pembagian, dan invers bilangan kompleks tak nol.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus hasil kali merupakan hasil kali modulus masing-masing faktor. Untuk pembagian, penyebut harus tak nol dan modulus invers merupakan kebalikan modulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z,w∈ℂ berlaku |zw|=|z||w|; jika z≠0, maka |1/z|=1/|z| dan |w/z|=|w|/|z|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan (zw)̄=z̄w̄ untuk menghitung kuadrat modulus hasil kali. Ambil akar tak negatif pada kedua ruas, lalu gunakan |z|&gt;0 untuk membuktikan rumus invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung modulus (2−i)/(1+2i). Langkah 1: |2−i|=√5 dan |1+2i|=√5. Langkah 2: gunakan hukum modulus pembagian karena penyebut tak nol. Hasil akhir: |(2−i)/(1+2i)|=√5/√5=1. Verifikasi: hasil bagi itu sama dengan −i, yang bermodulus 1. Latihan: hitung |(3+4i)/(2−i)|.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus pembagian dan invers hanya berlaku jika penyebutnya tak nol; pembahasan tidak mencakup norma matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Hukum ini memeriksa ukuran hasil kali bentuk polar pada Bab 4 dan akar pada Bab 6B. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §1.3; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Ketaksamaan segitiga kompleks</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan dapat terjadi untuk bilangan kompleks yang searah, bukan hanya untuk bilangan real positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketaksamaan segitiga kompleks dan mengenali keadaan terjadinya kesamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Kuadrat modulus jumlah memuat bagian real dari hasil kali dengan konjugat. Batas bagian real menghasilkan ketaksamaan segitiga bagi dua bilangan kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z,w∈ℂ, |z+w|²=|z|²+|w|²+2Re(z w̄), sehingga |z+w|≤|z|+|w|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan |z+w|² dan gunakan Re(z w̄)≤|z w̄|=|z||w|. Bandingkan dengan (|z|+|w|)², lalu ambil akar tak negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: taksir |(2+i)+(−1+3i)|. Langkah 1: jumlahkan bilangan, diperoleh 1+4i, sehingga modulusnya √17. Langkah 2: jumlahkan batas modulus, yaitu √5+√10. Hasil akhir: √17≤√5+√10. Verifikasi: kuadrat ruas kanan adalah 15+2√50=15+10√2&gt;17. Latihan: tentukan kapan kesamaan terjadi untuk z=3−6i dan w=−1+2i.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketaksamaan berlaku untuk dua bilangan kompleks dan dapat diperluas berulang kali; kasus integral belum dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ketaksamaan ini dipakai untuk estimasi limit pada Bab 11C dan integral pada Bab 15. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §1.5; Stein dan Shakarchi, <em>Complex Analysis</em>, §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Ketaksamaan segitiga terbalik</h3></summary>

  <p><strong>Catatan:</strong> Ketaksamaan ini menunjukkan bahwa perubahan modulus tidak melebihi jarak antara dua bilangan kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan ketaksamaan segitiga terbalik untuk membatasi selisih dua modulus.</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan segitiga diterapkan bergantian pada z=(z−w)+w dan w=(w−z)+z. Kedua batas tersebut memberi satu estimasi simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z,w∈ℂ berlaku ||z|−|w||≤|z−w|; nilai mutlak di kiri adalah nilai mutlak bilangan real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan ketaksamaan segitiga pada z=(z−w)+w untuk membatasi |z|−|w|. Tukar peran z dan w, lalu gabungkan kedua batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: bandingkan modulus 7+24i dan 7+20i. Langkah 1: hitung |7+24i|=25 dan |7+20i|=√449. Langkah 2: hitung jaraknya, |(7+24i)−(7+20i)|=4. Hasil akhir: |25−√449|≤4. Verifikasi: √449≈21,19, sehingga selisihnya ≈3,81. Latihan: uji ketaksamaan untuk z=−5+12i dan w=−5+9i.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini mengukur perubahan nilai modulus pada titik-titik kompleks, bukan perubahan argumen atau keterdiferensialan.</p>

  <h4>Keterkaitan</h4>
  <p>Estimasi ini membantu membuktikan kontinuitas modulus dan melengkapi limit fungsi pada Bab 12E. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §3.1; Stein dan Shakarchi, <em>Complex Analysis</em>, §1.1.</p>

  </details>

  <details>
  <summary><h3>F. Matriks perkalian oleh kompleks</h3></summary>

  <p><strong>Catatan:</strong> Perkalian dengan satu bilangan kompleks dapat dinyatakan sebagai transformasi linear pada bidang real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks real yang mewakili perkalian oleh bilangan kompleks tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian oleh a+bi bertindak pada pasangan koordinat real sebagai rotasi yang disertai perubahan skala. Determinan matriksnya sama dengan kuadrat modulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk c=a+bi, pemetaan z↦cz di ℝ² diwakili matriks M(c)=[[a,−b],[b,a]], dengan det M(c)=a²+b².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan a+bi dengan x+iy dan pisahkan bagian real serta imajiner. Susun koefisien x dan y menurut koordinat, lalu hitung determinan matriksnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: susun matriks perkalian oleh c=−1+2i dan tentukan determinannya. Langkah 1: (−1+2i)(x+iy)=(−x−2y)+i(2x−y). Langkah 2: baca koefisien keluaran real dan imajiner. Hasil akhir: M(c)=[[-1,−2],[2,−1]] dan det M(c)=1+4=5. Verifikasi: |c|²=|−1+2i|²=5. Latihan: susun matriks untuk c=3−4i.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks ini menyatakan perkalian kompleks sebagai pemetaan ℝ²; pembahasan tidak mencakup diagonalisasi atau nilai eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk matriks ini mengantar ke persamaan Cauchy–Riemann pada Bab 13E dan pemetaan konformal. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §3.3; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Persamaan dan polinomial atas kompleks</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas persamaan kompleks melalui komponen real dan imajiner, termasuk kendala yang melibatkan konjugat serta akar polinomial. Bedakan persamaan kompleks, yang setara dengan dua persamaan real, dari operasi yang linear terhadap bilangan kompleks.</p>

  <details>
  <summary><h3>A. Kesamaan kompleks sebagai dua persamaan</h3></summary>

  <p><strong>Catatan:</strong> Menyamakan modulus saja menghilangkan informasi fase; kesamaan kompleks menuntut kedua komponennya sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kesamaan kompleks menjadi sistem real dan menentukan semua variabel real yang memenuhi.</p>

  <h4>Poin bahasan</h4>
  <p>Kesamaan dua bilangan kompleks mensyaratkan bagian real dan bagian imajiner yang bersesuaian sama. Syarat tersebut menghasilkan dua persamaan real yang dapat diselesaikan bersama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a,b,c,d∈ℝ, a+bi=c+di jika dan hanya jika a=c dan b=d; Re(z)=a serta Im(z)=b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap bilangan dalam bentuk a+bi, lalu kelompokkan suku real dan imajiner. Samakan komponen sejenis, selesaikan sistem real, dan periksa hasilnya pada persamaan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan x,y∈ℝ jika (2x−y)+i(2x+3y)=7+11i. Langkah 1: samakan bagian real sehingga 2x−y=7. Langkah 2: samakan bagian imajiner sehingga 2x+3y=11; dari dua persamaan diperoleh x=4 dan y=1. Hasil akhir: (x,y)=(4,1). Verifikasi: 8−1=7 dan 8+3=11. Latihan: tentukan u,v∈ℝ jika (u+2v)+i(3u−v)=1+7i.</p>

  <h4>Batas Cakupan</h4>
  <p>Variabel yang dicari diasumsikan real; persamaan kompleks diubah menjadi sistem, bukan diselesaikan dengan membandingkan modulus saja.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan komponen ini digunakan kembali saat membahas persamaan dengan konjugat pada Subbab 3B. Sumber: James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 1; Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan yang melibatkan konjugat</h3></summary>

  <p><strong>Catatan:</strong> Jawaban dapat berupa keluarga bilangan, bukan selalu satu bilangan; konjugasi umumnya bukan operasi ℂ-linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kendala yang melibatkan z dan konjugatnya serta menyatakan seluruh keluarga solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Penulisan z=x+iy mengubah konjugat menjadi x−iy, sehingga kedua komponen dapat dibandingkan. Sistem yang diperoleh dapat menentukan satu nilai, keluarga solusi, atau tidak memiliki solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika z=x+iy dengan x,y∈ℝ, maka konjugatnya z̄=x−iy, z+z̄=2x, dan z−z̄=2iy.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan z=x+iy dan z̄=x−iy ke persamaan. Pisahkan bagian real serta imajiner, selesaikan kendalanya, lalu nyatakan semua pasangan (x,y) yang memenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan semua z∈ℂ yang memenuhi z+2z̄=9−3i. Langkah 1: tetapkan z=x+iy dan z̄=x−iy, sehingga z+2z̄=3x−iy. Langkah 2: samakan komponen, yakni 3x=9 dan −y=−3, maka x=3 dan y=3. Hasil akhir: z=3+3i. Verifikasi: (3+3i)+2(3−3i)=9−3i. Latihan: tentukan semua z jika 2z−z̄=5+9i.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas persamaan aljabar yang melibatkan konjugat, bukan analisis diferensial atau klaim bahwa konjugasi linear atas ℂ.</p>

  <h4>Keterkaitan</h4>
  <p>Persamaan ini memakai pemisahan komponen dari Subbab 3A dan mengantar pembahasan sifat konjugasi pada Bab 11D serta Bab 12B. Sumber: James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 1; Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Akar kuadrat melalui komponen</h3></summary>

  <p><strong>Catatan:</strong> Tanda kedua komponen tidak boleh dipilih secara bebas karena bagian imajiner kuadrat ditentukan oleh hasil kali keduanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan akar kuadrat bilangan kompleks dengan menyamakan komponen dan memeriksa kedua hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Dengan menulis akar sebagai u+iv, penguadratan menghasilkan komponen real u²−v² dan komponen imajiner 2uv. Persamaan komponen menentukan akar beserta pasangan tandanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk u,v∈ℝ, (u+iv)²=(u²−v²)+2uvi; akar kuadrat w adalah bilangan z yang memenuhi z²=w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis z=u+iv, kuadratkan, lalu samakan bagian real dan imajiner dengan w. Selesaikan sistem yang terbentuk dan substitusikan calon akar untuk memeriksa hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan semua akar kuadrat −15+8i. Langkah 1: misalkan akar u+iv; diperoleh u²−v²=−15 dan 2uv=8. Langkah 2: pasangan u=1, v=4 memenuhi kedua persamaan; pasangan u=−1, v=−4 juga memenuhi. Hasil akhir: akar-akarnya 1+4i dan −1−4i. Verifikasi: (1+4i)²=−15+8i dan kuadrat lawannya sama. Latihan: tentukan semua akar kuadrat 5−12i.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini mencari semua akar melalui komponen; nilai utama akar kuadrat merupakan pilihan tunggal yang memerlukan konvensi tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan komponen memperkuat Subbab 3A, sedangkan bentuk polar untuk mencari semua akar dibahas pada Bab 6A. Sumber: James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 1; Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §1.4.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan kuadrat dan multiplisitas</h3></summary>

  <p><strong>Catatan:</strong> Banyaknya akar berbeda tidak selalu sama dengan jumlah akar menurut multiplisitas; akar kembar dihitung dua kali untuk persamaan kuadrat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan kuadrat kompleks dan membedakan akar berbeda dari akar menurut multiplisitas.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus kuadrat berlaku atas ℂ setelah koefisien utama dipastikan tidak nol. Diskriminan menentukan bentuk akar, sedangkan faktorisasi memperlihatkan apakah suatu akar berulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk az²+bz+c=0 dengan a,b,c∈ℂ dan a≠0, diskriminan Δ=b²−4ac dan akar-akarnya z=(−b±√Δ)/(2a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi a,b,c, hitung Δ, lalu tentukan akar kuadrat kompleksnya. Masukkan kedua tanda ke rumus, kemudian faktorkan atau substitusikan untuk memastikan akar dan multiplisitasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: selesaikan z²−4z+13=0. Langkah 1: a=1, b=−4, c=13, sehingga Δ=16−52=−36 dan √Δ=±6i. Langkah 2: rumus kuadrat memberi z=(4±6i)/2. Hasil akhir: z=2+3i dan z=2−3i, masing-masing bermultiplisitas satu. Verifikasi: jumlah akar 4 dan hasil kalinya 13. Latihan: selesaikan z²−6z+10=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada persamaan derajat dua; pembahasan tidak mencakup metode umum untuk mencari akar polinomial berderajat lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Akar kuadrat pada rumus kuadrat mengacu pada Subbab 3C, sedangkan akar persatuan dan polinomial dibahas kembali pada Bab 7A dan Buku 11. Sumber: James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 1; Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §1.4.</p>

  </details>

  <details>
  <summary><h3>E. Konjugasi akar dan teorema dasar aljabar</h3></summary>

  <p><strong>Catatan:</strong> Akar berpasangan sebagai konjugat apabila koefisien polinomial real; sifat ini tidak berlaku bagi semua polinomial kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan koefisien real dan teorema dasar aljabar untuk menjelaskan faktorisasi polinomial atas ℂ.</p>

  <h4>Poin bahasan</h4>
  <p>Koefisien real memastikan nilai polinomial pada konjugat sama dengan konjugat nilai polinomialnya. Teorema dasar aljabar menyatakan jumlah akar kompleks suatu polinomial menurut multiplisitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p∈ℝ[z], maka p(z̄)=p(z)̄; setiap polinomial tak konstan berderajat n memiliki tepat n akar di ℂ menurut multiplisitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan p(z̄)=p(z)̄ untuk menunjukkan bahwa akar nonreal z disertai akar z̄. Setelah itu, nyatakan faktorisasi linear atas ℂ dengan memperhitungkan derajat dan multiplisitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: faktorkan p(z)=z³−3z²+4z−2. Langkah 1: substitusi z=1+i memberi (1+i)³−3(1+i)²+4(1+i)−2=(−2+2i)−6i+(4+4i)−2=0, sehingga 1+i adalah akar. Langkah 2: karena koefisien p real, 1−i juga akar; pembagian oleh (z−1−i)(z−1+i)=z²−2z+2 menyisakan faktor z−1. Hasil akhir: p(z)=(z−1)(z²−2z+2). Verifikasi: pengembangan (z−1)(z²−2z+2) menghasilkan z³−3z²+4z−2. Latihan: faktorkan z³−4z²+5z−2.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema dasar aljabar dinyatakan untuk polinomial tak konstan; pembuktian teorema dan metode numerik pencarian akar tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Faktorisasi ini menerapkan kesamaan komponen dari Subbab 3A dan mendukung pembahasan nilai eigen dalam Buku 11. Sumber: James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 1; Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §1.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Bentuk polar dan eksponensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan modulus dari argumen yang berulang setiap kelipatan 2π, serta menetapkan konvensi nilai utama secara terbuka. Bentuk polar memudahkan perkalian dan pembagian, tetapi argumen utama suatu produk belum tentu merupakan jumlah argumen utama faktor-faktornya.</p>

  <details>
  <summary><h3>A. Radius dan fase untuk bilangan tak nol</h3></summary>

  <p><strong>Catatan:</strong> Rasio y/x saja tidak membedakan kuadran yang berlawanan dan tidak terdefinisi ketika x=0. Karena itu, tentukan fase dengan memperhatikan tanda kedua koordinat, misalnya melalui fungsi atan2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bilangan kompleks tak nol dalam bentuk polar dengan fase di kuadran yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus menyatakan jarak titik kompleks dari titik asal, sedangkan fase menentukan arah titik tersebut. Tanda bagian real dan imajiner harus diperiksa sebelum memilih sudut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=x+iy≠0, r=|z|=√(x²+y²)&gt;0 dan z=r(cos θ+i sin θ), dengan θ salah satu argumen z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r dari koordinat, lalu tentukan kuadran berdasarkan tanda x dan y. Pilih θ yang sesuai, tulis bentuk polar, kemudian periksa kembali bahwa r cos θ=x dan r sin θ=y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: nyatakan z=−3−3i dalam bentuk polar dengan fase pada (−π,π]. Langkah 1: r=√(9+9)=3√2. Langkah 2: titik berada di kuadran III, sehingga fase utama yang sesuai ialah θ=−3π/4. Hasil akhir: z=3√2(cos(−3π/4)+i sin(−3π/4)). Verifikasi: komponen yang diperoleh ialah −3 dan −3. Latihan: tulis 2−2√3i dalam bentuk polar.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk polar di sini hanya untuk z≠0; bilangan nol tidak memiliki argumen, meskipun modulusnya terdefinisi.</p>

  <h4>Keterkaitan</h4>
  <p>Komponen fase menjadi dasar keluarga argumen pada subbab B dan operasi produk pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Argumen banyak nilai dan Arg utama</h3></summary>

  <p><strong>Catatan:</strong> Interval nilai utama mencakup satu ujung saja agar setiap bilangan kompleks tak nol memperoleh tepat satu wakil. Nilai utama sebagai pilihan sudut tidak dengan sendirinya menetapkan cabang holomorf pada suatu domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan seluruh argumen suatu bilangan kompleks dari nilai argumen utamanya.</p>

  <h4>Poin bahasan</h4>
  <p>Argumen suatu bilangan tak nol membentuk kelas sudut yang berbeda sebesar kelipatan 2π. Arg utama memilih satu wakil dari kelas itu pada interval yang ditetapkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z≠0, arg z={θ+2kπ:k∈ℤ}; Arg z ialah wakil tunggal dalam interval (−π,π].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan satu sudut θ yang memenuhi z=|z|e^(iθ), lalu bentuk keluarga θ+2kπ untuk k∈ℤ. Pilih dari keluarga itu satu-satunya sudut dalam (−π,π].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan arg dan Arg untuk z=−√3+i. Langkah 1: |z|=2 dan sudut acuannya π/6, sebab koordinat berada di kuadran II. Langkah 2: arg z={5π/6+2kπ:k∈ℤ}. Hasil akhir: Arg z=5π/6. Verifikasi: 2cos(5π/6)=−√3 dan 2sin(5π/6)=1. Latihan: tentukan arg dan Arg untuk z=−i.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan Arg sebagai fungsi bernilai utama belum membahas kontinuitas atau holomorfisitas cabang Log pada bidang bercelah.</p>

  <h4>Keterkaitan</h4>
  <p>Pilihan wakil ini menjelaskan perubahan fase pada produk di subbab E dan menjadi prasyarat pembahasan Log. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.6.</p>

  </details>

  <details>
  <summary><h3>C. Euler sebagai pengkodean trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Rumus Euler menghubungkan fase dengan titik pada lingkaran satuan. Identitas perkalian fase mengikuti rumus penjumlahan sudut; rumus ini tidak menyatakan e^z=cos z+i sin z untuk setiap z kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus Euler untuk menyatakan fase dan mengalikan bilangan kompleks berfase.</p>

  <h4>Poin bahasan</h4>
  <p>Eksponensial imajiner mengodekan pasangan kosinus dan sinus pada lingkaran satuan. Perkalian dua fase menggabungkan sudut, sesuai identitas penjumlahan trigonometri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ∈ℝ, e^(iθ)=cos θ+i sin θ; akibatnya |e^(iθ)|=1 dan e^(ia)e^(ib)=e^(i(a+b)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan tiap fase memakai rumus Euler, kemudian kalikan bentuk eksponensial. Jumlahkan sudut dan, bila diperlukan, gunakan periodisitas 2π untuk memperoleh wakil yang diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: sederhanakan e^(iπ/3)e^(iπ/6). Langkah 1: gunakan identitas e^(ia)e^(ib)=e^(i(a+b)). Langkah 2: jumlahkan sudut, π/3+π/6=π/2. Hasil akhir: e^(iπ/3)e^(iπ/6)=e^(iπ/2)=i. Verifikasi: bentuk Euler memberi (1/2+i√3/2)(√3/2+i/2)=i. Latihan: tulis e^(iπ) dalam bentuk a+ib.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai fase real dan identitas trigonometri, bukan definisi deret atau sifat umum eksponensial kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi eksponensial menjadi notasi ringkas untuk perkalian dan pembagian polar pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Perkalian dan pembagian polar</h3></summary>

  <p><strong>Catatan:</strong> Dalam bentuk polar, modulus produk menjadi hasil kali modulus dan fase bertambah; dalam pembagian, modulus dibagi dan fase dikurangkan. Penjumlahan bilangan kompleks umumnya tidak sesederhana operasi pada bentuk polar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung produk dan hasil bagi bilangan kompleks dengan mengoperasikan modulus serta fase secara tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk eksponensial memisahkan besar bilangan dari arah fasenya. Operasi pembagian hanya sah bila pembagi tak nol, sedangkan fase hasil boleh dinyatakan dengan wakil yang berbeda sebesar 2π.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika z₁=r₁e^(iθ₁) dan z₂=r₂e^(iθ₂)≠0, maka z₁z₂=r₁r₂e^(i(θ₁+θ₂)) dan z₁/z₂=(r₁/r₂)e^(i(θ₁−θ₂)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah faktor ke bentuk polar, lalu kalikan atau bagi modulusnya dan jumlahkan atau kurangkan fasenya. Nyatakan hasil dalam bentuk yang diminta dan sederhanakan sudut dengan kelipatan 2π bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung (2e^(iπ/3))/(√2e^(−iπ/4)). Langkah 1: bagi modulus, sehingga diperoleh 2/√2=√2. Langkah 2: kurangkan fase, π/3−(−π/4)=7π/12. Hasil akhir: √2e^(i7π/12). Verifikasi: modulus hasil ialah √2 dan fase hasil ialah selisih fase pembilang dengan penyebut. Latihan: hitung (3e^(iπ/6))(2e^(−iπ/3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus pembagian mensyaratkan z₂≠0; metode polar tidak menggantikan penjumlahan komponen dalam bentuk baku.</p>

  <h4>Keterkaitan</h4>
  <p>Penjumlahan fase menjadi dasar perhitungan pangkat dan akar pada bab berikutnya, sedangkan pilihan Arg dibahas pada subbab E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Arg utama produk yang tidak aditif</h3></summary>

  <p><strong>Catatan:</strong> Fase produk sama dengan jumlah fase faktor hanya hingga kelipatan 2π. Setelah jumlah itu dibawa kembali ke interval nilai utama, hasilnya dapat berbeda dari jumlah biasa Arg faktor-faktornya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kapan Arg produk berbeda dari jumlah Arg faktor karena pembungkusan sudut.</p>

  <h4>Poin bahasan</h4>
  <p>Arg setiap faktor dipilih dalam interval utama, tetapi jumlah dua wakil belum tentu berada dalam interval tersebut. Pengurangan atau penambahan 2π dapat diperlukan untuk memperoleh Arg produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z,w≠0, Arg(zw)≡Arg z+Arg w (mod 2π); kesebangunan modulo 2π tidak selalu berarti kesamaan di ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan Arg faktor, lalu sesuaikan hasil ke interval (−π,π] dengan kelipatan 2π. Periksa kesesuaian sudut akhir terhadap kuadran dan koordinat produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan Arg(zw) untuk z=e^(i5π/6) dan w=e^(iπ/2). Langkah 1: jumlahkan fase, 5π/6+π/2=4π/3. Langkah 2: kurangi 2π agar sudut masuk (−π,π]. Hasil akhir: Arg(zw)=−2π/3, bukan 4π/3. Verifikasi: zw=e^(i4π/3)=e^(−i2π/3). Latihan: bandingkan Arg(zw) dengan Arg z+Arg w untuk z=w=e^(i2π/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil berlaku bagi z,w tak nol dan tidak mengembangkan cabang logaritma atau perilaku pada batas domain.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan nilai utama ini penting saat menafsirkan Log produk, sedangkan aturan umum perkalian polar terdapat pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pangkat bulat dan de Moivre</h2></summary>

<p><strong>Catatan:</strong> Menggunakan bentuk polar untuk menghitung pangkat kompleks, menurunkan identitas trigonometri, serta menjaga syarat domain ketika eksponen nol atau negatif.</p>

  <details>
  <summary><h3>A. Pangkat bulat positif dalam polar</h3></summary>

  <p><strong>Catatan:</strong> Fase tidak perlu direduksi pada setiap langkah selama bentuk akhir tetap ekuivalen dan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pangkat bulat positif bilangan kompleks melalui modulus dan argumen.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk polar memisahkan pengaruh pangkat pada modulus dan argumen bilangan kompleks. Pembaca menggunakan pemisahan ini untuk memperoleh hasil pangkat tanpa mengembangkan perkalian berulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=re^(iθ) dengan r≥0 dan n bilangan bulat positif, berlaku z^n=r^n e^(inθ); θ adalah salah satu argumen z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan modulus r dan argumen θ dari z. Pangkatkan r menjadi r^n, kalikan θ dengan n, lalu susun kembali hasilnya dalam bentuk polar atau kartesius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung (√3+i)^5. Langkah 1: modulusnya 2 dan argumennya π/6, sehingga √3+i=2e^(iπ/6). Langkah 2: gunakan rumus pangkat untuk memperoleh 32e^(i5π/6). Hasil akhir: −16√3+16i. Verifikasi: cos(5π/6)=−√3/2 dan sin(5π/6)=1/2. Latihan: tuliskan (1−i)^7 dalam bentuk kartesius.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada pangkat bulat positif; kasus z=0 dihitung langsung tanpa menentukan argumen.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur ini menjadi dasar untuk mencari akar pada Bab 6. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3–§1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. De Moivre dan bukti induksi</h3></summary>

  <p><strong>Catatan:</strong> Bukti induksi memberikan alasan aljabar bagi identitas ini, selain penafsiran melalui bentuk eksponensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan rumus de Moivre untuk pangkat bulat positif.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus de Moivre menghubungkan pangkat bentuk trigonometri dengan sudut rangkap. Bukti induksi memakai perkalian kompleks dan rumus penjumlahan sinus serta kosinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ∈ℝ dan n bilangan bulat, (cos θ+i sin θ)^n=cos(nθ)+i sin(nθ); di sini i²=−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa identitas untuk n=1. Andaikan benar untuk n, kalikan kedua ruas dengan cos θ+i sin θ, lalu terapkan rumus penjumlahan sudut untuk memperoleh kasus n+1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung (cos(π/6)+i sin(π/6))^3. Langkah 1: gunakan de Moivre dengan θ=π/6 dan n=3. Langkah 2: sudut hasilnya 3π/6=π/2, sehingga nilainya cos(π/2)+i sin(π/2). Hasil akhir: i. Verifikasi: cos(π/2)=0 dan sin(π/2)=1. Latihan: nyatakan (cos(π/8)+i sin(π/8))^4 dalam bentuk kartesius.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti induksi di sini menggunakan n positif; pemilihan akar untuk eksponen pecahan bukan bagian dari pembahasan.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas ini mendukung penurunan rumus sudut rangkap pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>C. Pangkat nol dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Pangkat nol dan pangkat negatif melibatkan syarat domain; konvensi pangkat nol tidak diterapkan pada basis nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pangkat nol dan negatif dengan memeriksa keberadaan invers basis.</p>

  <h4>Poin bahasan</h4>
  <p>Pangkat nol bernilai satu untuk basis tak nol, sedangkan pangkat negatif didefinisikan melalui kebalikan pangkat positif. Bentuk polar memperlihatkan perubahan modulus dan tanda argumen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z∈ℂ, z≠0, dan n bilangan bulat positif, z^0=1 serta z^(−n)=1/z^n; akibatnya |z^(−n)|=|z|^(−n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dahulu bahwa z≠0. Untuk eksponen nol, tetapkan hasilnya satu; untuk eksponen negatif, hitung pangkat positif, ambil kebalikannya, lalu sederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung (−1+i)^−3. Langkah 1: tulis −1+i=√2e^(i3π/4), sehingga pangkat positif ketiganya ialah 2√2e^(i9π/4). Langkah 2: ambil kebalikannya, yaitu (1/(2√2))e^(−i9π/4). Hasil akhir: (1−i)/4. Verifikasi: modulus hasil 1/(2√2), sesuai |−1+i|^−3. Latihan: sederhanakan (1+i)^−4.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk basis tak nol; 0^0 tidak ditetapkan dan pangkat nonbulat tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat basis tak nol membedakan pangkat bulat dari pangkat bercabang pada Bab 10A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.3–§1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Ekspansi trig dari bagian real dan imajiner</h3></summary>

  <p><strong>Catatan:</strong> Pisahkan bagian real dan imajiner sesudah ekspansi agar tanda yang muncul dari i² tidak terabaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas sudut rangkap dengan membandingkan komponen real dan imajiner.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi binomial atas bentuk de Moivre menghasilkan polinomial dalam sinus dan kosinus. Kesamaan komponen membentuk identitas trigonometrik untuk sudut rangkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ∈ℝ, persamaan (cos θ+i sin θ)^3=cos(3θ)+i sin(3θ) memberi identitas bagi Re dan Im.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan pangkat kompleks dengan teorema binomial. Gunakan i²=−1 dan i³=−i, kelompokkan suku real serta imajiner, lalu samakan dengan ruas de Moivre.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: turunkan dan uji rumus cos(3θ)=4cos³θ−3cos θ pada θ=π/4. Langkah 1: bagian real ekspansi kubik adalah cos³θ−3cos θ sin²θ. Langkah 2: gunakan sin²θ=1−cos²θ untuk memperoleh rumus tersebut. Hasil akhir: kedua ruas bernilai −√2/2. Verifikasi: cos(3π/4)=−√2/2 dan cos(π/4)=√2/2. Latihan: turunkan rumus sin(3θ).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada identitas yang diturunkan dari pangkat kecil; teori umum trigonometri tidak diulang.</p>

  <h4>Keterkaitan</h4>
  <p>Penurunan ini menggunakan de Moivre pada subbab B dan operasi kompleks pada Bab 1D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Jumlah geometri kompleks berhingga</h3></summary>

  <p><strong>Catatan:</strong> Rumus jumlah berhingga tidak memerlukan syarat konvergensi yang digunakan untuk deret tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan memakai rumus jumlah geometri berhingga untuk rasio kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah berhingga ditentukan oleh rasio kompleks dan banyak suku, tanpa syarat pada modulus rasio. Kasus rasio satu harus dipisahkan karena penyebut rumus umum menjadi nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk q∈ℂ, q≠1, dan n≥1, berlaku Σ(k=0 hingga n−1)q^k=(1−q^n)/(1−q); jika q=1, jumlahnya n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan jumlah dengan 1−q, lalu kurangkan suku-suku yang berurutan hingga tersisa 1−q^n. Bagi dengan 1−q jika q≠1; tangani q=1 secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung Σ(k=0 hingga 5)i^k. Langkah 1: ambil q=i dan n=6; karena i≠1, gunakan rumus jumlah geometri. Langkah 2: i^6=−1, sehingga jumlahnya (1−(−1))/(1−i)=2/(1−i). Hasil akhir: 1+i. Verifikasi: pengelompokan suku memberi (1−1)+(i−i)+1+i=1+i. Latihan: hitung Σ(k=0 hingga 3)(−i)^k.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya jumlah berhingga yang dibahas; syarat |q|&lt;1 diperlukan untuk kajian deret geometri tak hingga, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini membantu membuktikan penyaringan akar persatuan pada Bab 7D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Seluruh akar kompleks dan pemeriksaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun cara sistematis untuk menghasilkan himpunan lengkap akar, membedakan akar yang sama, dan memeriksa hasil tanpa salah menentukan radius atau fase.</p>

  <details>
  <summary><h3>A. Rumus akar ke-n dari fase</h3></summary>

  <p><strong>Catatan:</strong> Membagi satu fase dengan n hanya memberi satu kandidat; semua fase yang berbeda sebesar kelipatan 2π harus diperhitungkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan semua akar ke-n dari bilangan kompleks tak nol dengan rumus polar.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus setiap akar diperoleh dengan mengambil akar ke-n dari modulus ruas kanan. Fase semua akar diperoleh dengan menambahkan kelipatan 2π sebelum membagi fase dengan n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika w=Re^{iφ}≠0, akar-akarnya ialah z_k=R^{1/n}e^{i(φ+2πk)/n}, dengan R=|w| dan k=0,…,n−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis w dalam bentuk polar dan catat modulus serta satu argumen φ. Ambil akar ke-n modulus, lalu hitung fase untuk setiap k=0,…,n−1 dan periksa dengan memangkatkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan akar-akar z⁴=−16. Langkah 1: tulis −16=16e^{iπ}, sehingga modulus akarnya 16^{1/4}=2. Langkah 2: fase akar ialah (π+2πk)/4, untuk k=0,1,2,3. Hasil akhir: z_k=2e^{i(π/4+kπ/2)}, yaitu √2(1+i), √2(−1+i), √2(−1−i), dan √2(1−i). Verifikasi: setiap nilai berpangkat empat menghasilkan −16. Latihan: tentukan seluruh akar z³=8i.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku untuk n bilangan bulat positif dan w≠0; kasus ruas kanan nol ditangani terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menggunakan bentuk polar yang dibahas pada Bab 4D dan persiapan akar pada Bab 5A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah akar berbeda dan kasus nol</h3></summary>

  <p><strong>Catatan:</strong> Klaim bahwa zⁿ=w mempunyai n akar berbeda berlaku untuk w≠0; ruas kanan nol merupakan kasus tersendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa daftar indeks menghasilkan semua akar berbeda dan menangani kasus w=0.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk w tak nol, indeks yang berbeda dalam rentang n nilai menghasilkan fase berbeda modulo 2π. Jika w=0, persamaan hanya memiliki akar berbeda z=0, meskipun akar itu berulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk w≠0, z_k=z_l tepat ketika k≡l (mod n); untuk zⁿ=0, akar berbeda hanya z=0 dengan multiplisitas n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi indeks pada 0,…,n−1 dan bandingkan fase untuk menguji kesamaan. Pastikan w tak nol sebelum memakai Arg; bila w=0, selesaikan persamaan langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan akar berbeda z⁴=16 dan bandingkan dengan z⁴=0. Langkah 1: 16=16e^{i0}, sehingga akar pertama memiliki modulus 2. Langkah 2: fase akar adalah kπ/2 untuk k=0,1,2,3. Hasil akhir: akar berbeda persamaan pertama ialah 2, 2i, −2, dan −2i; persamaan kedua hanya berakar 0. Verifikasi: keempat nilai pertama berpangkat empat menjadi 16, sedangkan 0⁴=0. Latihan: tentukan akar berbeda z⁵=0 beserta multiplisitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membedakan banyaknya nilai akar dari multiplisitas; tidak menggunakan argumen untuk bilangan kompleks nol.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ini melengkapi hitungan akar polinomial pada Bab 3E dan rumus akar pada subbab A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Akar kelima 1+i dan radius yang benar</h3></summary>

  <p><strong>Catatan:</strong> Pangkat pada modulus harus dihitung sebelum mengambil akar; menyederhanakannya secara keliru mengubah radius semua akar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius akar kelima 1+i sebelum menentukan seluruh fasenya.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus 1+i adalah √2, bukan 2. Karena itu radius setiap akar kelima ialah (√2)^{1/5}=2^{1/10}, sedangkan fase awalnya π/20.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z⁵=1+i, |1+i|=√2 dan Arg(1+i)=π/4; akar-akarnya memiliki radius 2^{1/10}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |1+i| dari bagian real dan imajiner, lalu ambil akar kelima modulus itu. Tentukan fase π/4, tambahkan 2πk, bagi dengan lima, dan periksa pangkatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan seluruh akar z⁵=1+i. Langkah 1: |1+i|=√(1²+1²)=√2=2^{1/2}, sehingga radius akar ialah (√2)^{1/5}=2^{1/10}. Langkah 2: Arg(1+i)=π/4, jadi fasenya π/20+2πk/5 untuk k=0,1,2,3,4. Hasil akhir: z_k=2^{1/10}e^{i(π/20+2πk/5)}. Verifikasi: z_k⁵=√2e^{i(π/4+2πk)}=1+i. Latihan: tuliskan lima akar z⁵=−i dalam bentuk polar.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini menentukan akar melalui bentuk polar; penyajian desimal dan pendekatan numerik tidak diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan radius menggunakan modulus pada Bab 2B dan rumus akar pada subbab A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.3–§1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Akar kubik real negatif</h3></summary>

  <p><strong>Catatan:</strong> Adanya satu akar real untuk bilangan real negatif tidak menghilangkan akar kompleks lain dalam persamaan kubik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan akar kubik bilangan real negatif dan mengenali pasangan konjugatnya.</p>

  <h4>Poin bahasan</h4>
  <p>Bilangan real negatif memiliki argumen π dalam bentuk polar. Tiga indeks menghasilkan satu akar real dan dua akar bukan real yang saling berkonjugat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r&gt;0, −r=r e^{iπ}; akar kubiknya berfase (π+2πk)/3, dengan k=0,1,2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bilangan negatif dalam bentuk polar dengan fase π dan ambil akar kubik modulusnya. Gunakan ketiga indeks, ubah hasil ke bentuk a+bi, lalu verifikasi kubiknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: selesaikan z³=−8. Langkah 1: −8=8e^{iπ}, sehingga modulus setiap akar ialah 2. Langkah 2: fase-fasenya (π+2πk)/3 untuk k=0,1,2, yaitu π/3, π, dan 5π/3. Hasil akhir: akar-akarnya 1+i√3, −2, dan 1−i√3. Verifikasi: (−2)³=−8 dan (1±i√3)³=−8. Latihan: tentukan ketiga akar z³=−27.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup akar kubik bilangan real negatif, bukan penyelesaian umum persamaan polinomial kubik.</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan konjugat menghubungkan hasil ini dengan Bab 3E, sedangkan indeks berkaitan dengan orde pada Bab 7B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Akar utama bukan operasi multiplikatif global</h3></summary>

  <p><strong>Catatan:</strong> Akar utama tidak selalu mempertahankan hasil kali; aturan akar real tidak dapat diterapkan pada semua bilangan kompleks tanpa syarat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membantah aturan √(zw)=√z√w untuk nilai utama dengan contoh kompleks yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Akar utama memilih satu nilai berdasarkan cabang argumen, sedangkan persamaan z²=w mempunyai dua akar jika w≠0. Perkalian dapat membawa argumen keluar dari rentang cabang utama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar utama √w memilih nilai dengan argumen utama; untuk w≠0, himpunan solusi z²=w tetap terdiri atas dua akar berlawanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih bilangan z dan w yang mudah dihitung, lalu hitung √(zw) serta √z√w menurut cabang utama. Bandingkan kedua nilai dan nyatakan bahwa aturan global itu gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji aturan akar untuk z=w=−1. Langkah 1: zw=1, sehingga nilai utama √(zw)=√1=1. Langkah 2: nilai utama √z=√w=i, maka √z√w=i²=−1. Hasil akhir: √(zw)=1, sedangkan √z√w=−1; keduanya tidak sama. Verifikasi: 1²=1 dan (−1)²=1, tetapi perkalian nilai utama memberi −1. Latihan: uji aturan yang sama untuk z=w=e^{3πi/4}.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini membahas kegagalan aturan untuk akar utama; pemilihan cabang analitik dan domainnya tidak dikaji.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan akar utama dan semua akar menyiapkan pembahasan cabang analitik pada Bab 10C. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Akar persatuan dan penyaring fase</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan sifat aljabar akar persatuan untuk faktorisasi, orde, dan identitas jumlah hingga. Pembahasan berpusat pada fase dan indeks, tanpa algoritme numerik atau teori transformasi yang lebih lanjut.</p>

  <details>
  <summary><h3>A. Daftar akar persatuan</h3></summary>

  <p><strong>Catatan:</strong> Gunakan indeks n pada ζ_n agar akar persatuan yang dimaksud jelas; daftar akar memuat n nilai berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar akar-akar ke-n dan menurunkan faktorisasi zⁿ−1 di ℂ.</p>

  <h4>Poin bahasan</h4>
  <p>Akar ke-n dari satu terletak pada lingkaran satuan dan tersusun dengan jarak sudut yang sama. Representasi eksponensial memudahkan penentuan semua akar serta pembuktian bahwa nilainya berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n bilangan bulat positif, ζ_n=e^(2πi/n); akar ke-n dari satu ialah ζ_n^k, dengan k=0,…,n−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis z=e^(iθ) dari zⁿ=1, lalu tentukan θ modulo 2π. Daftarkan nilai ζ_n^k dan gunakan n akar berbeda untuk memfaktorkan polinom monik zⁿ−1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: faktorkan z⁵−1 di ℂ. Langkah 1: tetapkan ζ₅=e^(2πi/5), sehingga seluruh akar ialah ζ₅^k untuk k=0,1,2,3,4. Langkah 2: akar-akarnya berbeda karena selisih sudutnya bukan kelipatan 2π. Hasil akhir: z⁵−1=∏(k=0,…,4)(z−ζ₅^k). Verifikasi: kedua sisi polinom monik berderajat lima dan memiliki lima akar yang sama. Latihan: tuliskan daftar akar pangkat enam dari satu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup n bilangan bulat positif dan faktorisasi di ℂ, bukan pendekatan numerik akar.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar akar ini menjadi dasar penentuan orde pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Orde dan akar primitif</h3></summary>

  <p><strong>Catatan:</strong> Akar ke-n dari satu belum tentu berorde n; nilai k menentukan panjang siklus pangkatnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde akar ke-n dan mengenali akar yang berorde tepat n.</p>

  <h4>Poin bahasan</h4>
  <p>Orde adalah pangkat positif terkecil yang menghasilkan satu. Hubungannya dengan FPB indeks dan n menentukan apakah suatu akar membangkitkan seluruh akar ke-n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ζ_n=e^(2πi/n), ord(ζ_n^k)=n/gcd(n,k); akar berorde n disebut akar primitif ke-n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Carilah r positif terkecil sehingga n membagi kr, karena (ζ_n^k)^r=1 tepat saat syarat itu berlaku. Sederhanakan dengan gcd(n,k) untuk memperoleh orde.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan orde ζ₁₂⁸. Langkah 1: hitung gcd(12,8)=4. Langkah 2: gunakan rumus ord(ζ₁₂⁸)=12/4. Hasil akhir: ord(ζ₁₂⁸)=3, sehingga pangkat positif terkecil yang menghasilkan satu ialah tiga. Verifikasi: (ζ₁₂⁸)³=ζ₁₂²⁴=1, sedangkan ζ₁₂⁸ dan (ζ₁₂⁸)² bukan satu. Latihan: tentukan orde ζ₁₀⁶ dan nyatakan apakah akar itu primitif.</p>

  <h4>Batas Cakupan</h4>
  <p>Orde ditentukan lewat divisibilitas indeks; pembahasan tidak mengembangkan teori grup hingga secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Orde menjelaskan siklus indeks yang dihitung pada subbab C. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Perkalian indeks modulo n</h3></summary>

  <p><strong>Catatan:</strong> Indeks yang berbeda sebesar kelipatan n menyatakan akar yang sama; reduksi indeks tidak mengubah nilai kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali dan invers akar persatuan melalui indeks modulo n.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian akar mengubah penjumlahan indeks, sedangkan invers mengubah tanda indeks. Reduksi modulo n membuat hasil perhitungan kembali ke daftar akar yang telah ditentukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ζ=ζ_n, maka ζ^aζ^b=ζ^(a+b), ζ^(a+n)=ζ^a, dan (ζ^a)⁻¹=ζ^(−a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah setiap akar ke bentuk ζ^a, jumlahkan atau kurangkan indeks sesuai operasi, lalu reduksi hasil modulo n. Cocokkan indeks akhir dengan wakil 0,…,n−1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ζ₇⁵/ζ₇³. Langkah 1: tulis hasil bagi sebagai ζ₇^(5−3). Langkah 2: reduksi indeks 2 modulo 7, yang sudah berada pada rentang 0 sampai 6. Hasil akhir: ζ₇⁵/ζ₇³=ζ₇². Verifikasi: ζ₇²ζ₇³=ζ₇⁵. Latihan: sederhanakan ζ₉⁴·ζ₉⁸ sebagai satu akar dengan indeks antara 0 dan 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan berlaku untuk akar pangkat n dari satu; indeks modulo n bukan bilangan kompleks yang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Operasi indeks ini membantu membentuk jumlah pada subbab D dan menggunakan hasil subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Filter jumlah fase</h3></summary>

  <p><strong>Catatan:</strong> Pisahkan kasus rasio satu sebelum memakai rumus jumlah geometri agar pembagian dengan nol tidak terjadi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan jumlah fase bernilai n atau nol berdasarkan keterbagian n atas m.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah pangkat berurutan akar persatuan merupakan deret geometri hingga. Nilainya ditentukan oleh apakah rasio sama dengan satu, yang setara dengan n membagi m.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m bulat dan ζ=ζ_n, Σ(k=0,…,n−1)ζ^(mk)=n jika n|m, dan 0 jika n∤m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan q=ζ^m dan periksa dahulu apakah q=1. Jika tidak, gunakan (1−qⁿ)/(1−q) serta qⁿ=1; jika ya, jumlahkan n suku yang masing-masing satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung Σ(k=0,…,4)ζ₅^(2k). Langkah 1: ambil q=ζ₅², yang bukan satu karena 5∤2. Langkah 2: q⁵=ζ₅¹⁰=1, sehingga jumlah geometri ialah (1−q⁵)/(1−q). Hasil akhir: jumlah tersebut 0. Verifikasi: pembilang nol dan penyebut tidak nol. Latihan: hitung Σ(k=0,…,5)ζ₆^(6k).</p>

  <h4>Batas Cakupan</h4>
  <p>m adalah bilangan bulat dan jumlahnya berhingga; konvergensi deret tak hingga tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Filter ini menjadi alat utama untuk identitas koefisien pada subbab E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Identitas koefisien melalui akar persatuan</h3></summary>

  <p><strong>Catatan:</strong> Filter memilih semua pangkat yang habis dibagi n, bukan hanya suku konstanta apabila derajat polinom cukup besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rata-rata nilai polinom pada akar persatuan untuk memilih koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi polinom mengubah rata-rata evaluasi menjadi jumlah berbobot dari filter fase. Hanya suku yang indeks pangkatnya kelipatan n yang bertahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p(z)=Σ(j=0,…,d)a_jz^j dan ζ=ζ_n, maka (1/n)Σ(k=0,…,n−1)p(ζ^k)=Σ(n|j)a_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ζ^k ke p, tukar urutan dua jumlah berhingga, lalu gunakan filter subbab D pada setiap pangkat. Bagi hasil dengan n untuk memperoleh koefisien terpilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: untuk p(z)=2+z+4z²+3z³+5z⁴+6z⁵, hitung rata-rata p pada akar pangkat tiga dari satu. Langkah 1: pilih suku berpangkat kelipatan 3, yaitu pangkat 0 dan 3. Langkah 2: jumlahkan koefisiennya, 2+3. Hasil akhir: rata-rata itu 5. Verifikasi: filter tiap pangkat memberi 1 hanya untuk 0 dan 3, serta 0 untuk pangkat lain. Latihan: terapkan identitas pada 1+2z²+7z⁶ dengan n=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas berlaku untuk polinom berderajat berhingga; koefisien yang terpilih dapat berasal dari beberapa pangkat.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas ini merangkum filter fase subbab D dan menerapkannya pada koefisien polinom. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Eksponensial dan fungsi elementer kompleks</h2></summary>

<p><strong>Catatan:</strong> Memperluas rumus real dengan definisi kompleks yang jelas sebelum memilih invers bercabang.</p>

  <details>
  <summary><h3>A. Definisi eksponensial umum</h3></summary>

  <p><strong>Catatan:</strong> Komponen real eksponen menentukan ukuran, bukan fase.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung eksponensial bilangan kompleks dan menafsirkan modulus serta argumennya.</p>

  <h4>Poin bahasan</h4>
  <p>Eksponensial kompleks menggabungkan faktor skala yang ditentukan bagian real dan faktor fase yang ditentukan bagian imajiner. Rumus Euler menghubungkan eksponensial dengan sinus dan cosinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=x+iy∈ℂ, dengan x,y∈ℝ, didefinisikan e^z=e^x(cos y+i sin y); akibatnya |e^z|=e^x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis z=x+iy dengan x,y real, lalu hitung e^x. Hitung cos y dan sin y, kalikan dengan e^x, kemudian baca modulus dan argumen dari hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung e^(ln 3+iπ/3). Langkah 1: ambil x=ln 3 dan y=π/3, sehingga e^x=3. Langkah 2: gunakan cos(π/3)=1/2 dan sin(π/3)=√3/2, maka e^z=3(1/2+i√3/2). Hasil akhir: e^(ln 3+iπ/3)=3/2+(3√3/2)i. Verifikasi: modulusnya 3 dan argumennya π/3. Latihan: hitung e^(ln 5−iπ/6) dalam bentuk a+bi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya definisi, perhitungan, modulus, dan argumen eksponensial; sifat analitik lanjut dibahas pada bab tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus Euler dari Bab 4C menjadi dasar untuk menentukan logaritma kompleks pada Bab 9A. Sumber: Zill dan Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.1; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Periodisitas dan ketidak-injektifan</h3></summary>

  <p><strong>Catatan:</strong> Invers eksponensial membutuhkan pemilihan domain karena prapeta tidak tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan persamaan e^z=w dan menyatakan seluruh solusi kompleksnya.</p>

  <h4>Poin bahasan</h4>
  <p>Eksponensial kompleks berperiode 2πi dan tidak pernah bernilai nol. Karena itu, setiap nilai bukan nol memiliki keluarga prapeta yang berbeda sebesar kelipatan periode.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z,w∈ℂ, e^z=e^w tepat ketika z−w=2πik untuk suatu k∈ℤ; selain itu e^z≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan w≠0, lalu tulis w=|w|e^(iθ). Samakan modulus untuk memperoleh bagian real dan samakan fase modulo 2π untuk memperoleh seluruh solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: selesaikan e^z=−2i. Langkah 1: tulis −2i=2e^(i(−π/2+2πk)) untuk k∈ℤ. Langkah 2: samakan modulus dan fase, sehingga Re z=ln 2 dan Im z=−π/2+2πk. Hasil akhir: z=ln 2+i(−π/2+2πk), k∈ℤ. Verifikasi: eksponensialnya bernilai 2e^(−iπ/2)e^(2πik)=−2i. Latihan: selesaikan e^z=3i.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan dibahas untuk nilai ruas kanan bukan nol; cabang utama logaritma dan domain inversnya dibahas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Keluarga solusi ini menjelaskan mengapa logaritma kompleks bernilai banyak pada Bab 9A. Sumber: Zill dan Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.1; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>C. Sinus dan cosinus dari eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Rentang fungsi real tidak boleh diwariskan ke input kompleks tanpa pemeriksaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung sinus dan cosinus kompleks dari definisi eksponensialnya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi melalui e^(iz) dan e^(−iz) memperluas sinus serta cosinus ke seluruh ℂ. Identitas trigonometri tetap berlaku, tetapi nilai fungsi tidak harus real atau bermodulus paling besar satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z∈ℂ, cos z=(e^(iz)+e^(−iz))/2 dan sin z=(e^(iz)−e^(−iz))/(2i); keduanya fungsi holomorf di ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan z ke definisi eksponensial, sederhanakan kedua eksponen, lalu gabungkan suku. Untuk identitas, gunakan definisi tersebut dan aljabar kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung sin(π/2+i ln 2). Langkah 1: gunakan sin(x+iy)=sin x cosh y+i cos x sinh y, yang diperoleh dari definisi eksponensial. Langkah 2: karena sin(π/2)=1, cos(π/2)=0, dan cosh(ln 2)=5/4, diperoleh sin z=5/4. Hasil akhir: sin(π/2+i ln 2)=5/4. Verifikasi: suku imajiner lenyap karena cos(π/2)=0. Latihan: hitung cos(i ln 3) dari definisi eksponensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi dan identitas dasar sinus serta cosinus; invers trigonometri kompleks tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini mendasari hubungan dengan fungsi hiperbolik pada Subbab E dan turunan fungsi elementer. Sumber: Zill dan Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.3; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Nol sinus dan fungsi rasional trig</h3></summary>

  <p><strong>Catatan:</strong> Menyebut domain terlebih dahulu menghindari memakai aturan hasil bagi tepat di singularitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan nol sinus dan cosinus serta domain tan dan cot di ℂ.</p>

  <h4>Poin bahasan</h4>
  <p>Nol sinus dan cosinus diperoleh dengan menyelesaikan persamaan eksponensial yang setara. Domain tangen dan kotangen kemudian ditentukan dengan mengeluarkan semua nol penyebutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k∈ℤ, sin z=0 tepat ketika z=kπ dan cos z=0 tepat ketika z=π/2+kπ; tan z=sin z/cos z dan cot z=cos z/sin z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sinus atau cosinus dengan eksponensial, samakan kedua suku untuk mencari nol, lalu gunakan hasilnya sebagai penyebut. Keluarkan nol penyebut dari domain rasio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan domain tan z dan nilai tan(π/4+i ln 2). Langkah 1: tan z=sin z/cos z, sehingga domainnya ℂ tanpa titik π/2+kπ (k∈ℤ). Langkah 2: gunakan tan(x+iy)=(sin 2x+i sinh 2y)/(cos 2x+cosh 2y); untuk x=π/4 dan y=ln 2, diperoleh (sin(π/2)+i sinh(2 ln 2))/(cos(π/2)+cosh(2 ln 2))=(1+15i/8)/(17/8). Hasil akhir: tan(π/4+i ln 2)=8/17+15i/17. Verifikasi: cos(2x)+cosh(2y)=0+17/8≠0. Latihan: tentukan domain cot z dan hitung cot(π/4+i ln 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan nol dan domain fungsi rasional trigonometri; klasifikasi orde pole dan perhitungan residu dibahas kemudian.</p>

  <h4>Keterkaitan</h4>
  <p>Domain rasio trigonometri membantu mengenali singularitas yang dikaji dalam bab residu. Sumber: Zill dan Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.3 dan §6.4; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 3 dan Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Hiperbolik dan hubungan ke input imajiner</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan pada y=0 saja tidak cukup mendeteksi tanda faktor i.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan fungsi hiperbolik dengan sinus dan cosinus pada argumen imajiner.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi hiperbolik didefinisikan memakai eksponensial dengan tanda yang sesuai. Substitusi argumen imajiner pada fungsi trigonometri menghasilkan hubungan yang memuat faktor i.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z∈ℂ, cosh z=(e^z+e^(−z))/2 dan sinh z=(e^z−e^(−z))/2; berlaku cos(iz)=cosh z dan sin(iz)=i sinh z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti z dengan iz dalam definisi sinus atau cosinus, sederhanakan i²=−1 pada eksponen, lalu cocokkan hasilnya dengan definisi hiperbolik dan periksa tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung cosh(ln 3). Langkah 1: gunakan definisi cosh u=(e^u+e^(−u))/2. Langkah 2: substitusikan u=ln 3, sehingga e^u=3 dan e^(−u)=1/3; maka cosh u=(3+1/3)/2=5/3. Hasil akhir: cosh(ln 3)=5/3. Verifikasi: cos(i ln 3)=(e^(−ln 3)+e^(ln 3))/2=5/3, sesuai cos(iz)=cosh z. Latihan: hitung sinh(ln 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi dan hubungan dasar fungsi hiperbolik; invers, pertumbuhan, dan aplikasi diferensialnya tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan ini menyederhanakan evaluasi fungsi elementer pada argumen imajiner dan melengkapi Subbab C. Sumber: Zill dan Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.3; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>F. Tiga spesifikasi fungsi kompleks</h3></summary>

  <p><strong>Catatan:</strong> Data fungsi tidak lengkap jika hanya rumus yang disajikan pada fungsi bercabang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan rumus, domain, dan pilihan nilai saat menyatakan fungsi kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus saja belum cukup untuk menentukan fungsi yang bergantung pada pilihan cabang. Domain dan aturan pemilihan nilai harus dinyatakan agar batas serta perilaku fungsi dapat ditafsirkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi fungsi kompleks mencakup rumus, domain D⊆ℂ, dan pilihan nilai; Arg utama biasanya diambil dalam (−π,π].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan rumus, tentukan domain tempat rumus terdefinisi, lalu nyatakan pilihan Arg atau akar jika diperlukan. Catat pula titik yang dikeluarkan dan batas potong cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: nyatakan cabang utama logaritma pada z=−4. Langkah 1: tetapkan domain D=ℂ tanpa bilangan real tak positif dan definisikan Log z=ln|z|+i Arg z dengan Arg z∈(−π,π). Langkah 2: untuk −4, batas atas sumbu real memberi Arg(−4)=π, sehingga nilai batasnya ln 4+iπ; titik −4 sendiri tidak termasuk D. Hasil akhir: Log tidak terdefinisi di −4 pada cabang ini. Verifikasi: −4 berada pada potong cabang. Latihan: nyatakan Log(2i).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memberi pemeriksaan spesifikasi fungsi; konstruksi rinci cabang logaritma dan akar dibahas pada bab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini menyiapkan pembahasan logaritma pada Bab 9 dan pemilihan cabang pada Bab 10. Sumber: Zill dan Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.1; Stein dan Shakarchi, <em>Complex Analysis</em>, §3.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Logaritma kompleks dan cabang</h2></summary>

<p><strong>Catatan:</strong> Menjaga perbedaan seluruh solusi eksponensial, nilai utama, dan fungsi holomorf pada domain terbuka.</p>

  <details>
  <summary><h3>A. Semua logaritma dari invers eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Himpunan nilai tidak disebut fungsi tunggal sebelum satu cabang dipilih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan seluruh nilai w yang memenuhi persamaan eksponensial e^w=z untuk z≠0.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus z menentukan bagian real w, sedangkan argumen z menentukan bagian imajinernya. Semua argumen z berbeda sebesar kelipatan bulat 2π.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z∈ℂ\{0}, log z={ln|z|+i(θ+2πk): k∈ℤ}, dengan θ salah satu argumen z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis z dalam bentuk polar, lalu samakan modulus dan argumen pada e^w=z. Masukkan seluruh kelipatan 2π pada fase dan nyatakan k∈ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: selesaikan e^w=−2√3+2i. Langkah 1: modulus |−2√3+2i|=4 dan argumen utamanya 5π/6. Langkah 2: seluruh nilai logaritma ialah ln 4+i(5π/6+2kπ) dengan k∈ℤ. Hasil akhir: w=ln 4+i(5π/6+2kπ), k∈ℤ. Verifikasi: e^(ln 4)·e^(i(5π/6+2kπ))=4(−√3/2+i/2)=−2√3+2i. Latihan: tentukan semua w jika e^w=−1+i√3.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk z≠0; logaritma kompleks di sini berarti himpunan nilai, bukan cabang tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Deskripsi semua nilai ini menjadi dasar pemilihan nilai utama pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Nilai utama dan diskontinuitas cut</h3></summary>

  <p><strong>Catatan:</strong> Penetapan nilai pada cut dan pemilihan domain terbuka adalah dua keputusan berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nilai utama logaritma kompleks dari cabang analitik pada domain terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Arg utama biasanya dipilih dalam interval (−π,π]. Pilihan ini memberi nilai pada sumbu negatif, tetapi fase melompat saat melewati sumbu tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z≠0, nilai utama Log z=ln|z|+i Arg z, dengan Arg z∈(−π,π]; Log belum tentu kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan z dalam koordinat polar dan pilih Arg pada interval yang ditetapkan. Untuk memeriksa kontinuitas, bandingkan limit fase dari dua sisi cut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: bandingkan nilai utama di dekat −2. Langkah 1: untuk z=−2+iε dengan ε&gt;0 kecil, argumen mendekati π. Langkah 2: untuk z=−2−iε, argumen mendekati −π, sedangkan nilai tepat pada −2 memakai Arg(−2)=π. Hasil akhir: limit Log dari atas ialah ln 2+iπ, sedangkan dari bawah ialah ln 2−iπ. Verifikasi: kedua nilai berbeda 2πi. Latihan: tentukan Arg utama dari −1−i.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai utama ditetapkan untuk z≠0, tetapi tidak mendefinisikan fungsi kontinu pada seluruh bidang berlubang.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan nilai dan kontinuitas ini menjelaskan pemilihan domain cabang pada subbab C. Sumber: Zill &amp; Shanahan, §4.1; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.6.</p>

  </details>

  <details>
  <summary><h3>C. Cabang analitik pada bidang terpotong</h3></summary>

  <p><strong>Catatan:</strong> Mengeluarkan cut dari domain bukan sekadar menyembunyikan titik yang sulit dihitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali domain tempat pilihan argumen menghasilkan cabang logaritma yang holomorf.</p>

  <h4>Poin bahasan</h4>
  <p>Pada bidang yang dipotong sepanjang sumbu real negatif, argumen dapat dipilih kontinu. Cabang logaritma yang dihasilkan memiliki turunan 1/z di seluruh domainnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada D=ℂ\{x∈ℝ:x≤0}, tetapkan Log z=ln|z|+i Arg z dengan −π&lt;Arg z&lt;π; fungsi ini holomorf.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan domain tanpa titik cut, lalu pilih argumen yang kontinu di sana. Gunakan turunan lokal atau persamaan Cauchy–Riemann untuk memperoleh Log′(z)=1/z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung cabang utama di z=−1+i. Langkah 1: |z|=√2 dan argumen z berada pada kuadran kedua, yakni 3π/4. Langkah 2: substitusikan nilai tersebut ke definisi cabang pada D. Hasil akhir: Log(−1+i)=ln√2+i3π/4. Verifikasi: e^{Log(−1+i)}=√2e^{i3π/4}=−1+i. Latihan: hitung Log(1−i) pada cabang yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Cabang ini tidak didefinisikan pada nol atau sumbu real negatif; domain lain dapat memerlukan pilihan argumen berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Turunan cabang ini berguna saat menghitung integral kompleks dan turunan fungsi berpangkat. Sumber: Zill &amp; Shanahan, §4.1; Brown &amp; Churchill, Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa log global pada bidang berlubang gagal</h3></summary>

  <p><strong>Catatan:</strong> Hambatan berasal dari melingkari nol, bukan karena formula ln modulus rusak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tidak ada cabang logaritma kontinu global pada ℂ\{0}.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan fase sepanjang satu putaran penuh menghalangi pemilihan argumen kontinu global. Nilai awal dan akhir titik pada lintasan sama, tetapi fase terangkat berbeda sebesar 2π.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika e^{it} menelusuri lingkaran satuan untuk 0≤t≤2π, fase kontinu yang terangkat berubah dari 0 menjadi 2π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan cabang log kontinu ada pada ℂ\{0}. Telusuri lingkaran satuan dan ikuti bagian imajinernya; perubahan sebesar 2π bertentangan dengan nilai tunggal di titik awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: telusuri γ(t)=2e^{it}, 0≤t≤2π. Langkah 1: modulus γ(t) tetap 2, sehingga bagian real logaritmanya ln 2. Langkah 2: fase kontinu sepanjang lintasan ialah t, dari 0 hingga 2π. Hasil akhir: nilai log yang dilanjutkan berubah dari ln 2 menjadi ln 2+2πi, meskipun γ(0)=γ(2π)=2. Verifikasi: selisihnya 2πi, bukan nol. Latihan: jelaskan perubahan fase pada satu putaran lingkaran berjari-jari 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen ini menolak cabang global pada ℂ\{0}, bukan keberadaan cabang pada setiap domain yang lebih kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Hambatan putaran ini juga terlihat melalui integral 1/z, yang dibahas pada bab integral kompleks. Sumber: Stein &amp; Shakarchi, §3.6; Zill &amp; Shanahan, §4.1.</p>

  </details>

  <details>
  <summary><h3>E. Identitas Log yang gagal secara global</h3></summary>

  <p><strong>Catatan:</strong> Contoh dipilih tanpa mengevaluasi Log analitik tepat di cut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji identitas logaritma dan mengenali pengaruh pemilihan cabang terhadap hasil.</p>

  <h4>Poin bahasan</h4>
  <p>Logaritma dari hasil kali tidak selalu sama dengan jumlah logaritma utama faktor-faktornya. Selisihnya dapat berupa kelipatan 2πi akibat pembatasan fase.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z,w≠0, log(zw) dan log z+log w sama modulo 2πi; kesamaan nilai utama tidak selalu berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan Arg utama setiap faktor dan hasil kalinya secara terpisah. Bandingkan jumlah fase dengan fase utama produk, lalu catat selisih kelipatan 2π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: ambil z=w=e^{3πi/4}. Langkah 1: karena 3π/4 berada dalam (−π,π], Log z=Log w=3πi/4, sehingga jumlahnya 3πi/2. Langkah 2: zw=e^{3πi/2}=−i dan Arg(−i)=−π/2. Hasil akhir: Log(zw)=−πi/2, bukan 3πi/2. Verifikasi: selisih kedua ruas ialah −2πi. Latihan: uji apakah Log(zw)=Log z+Log w untuk z=w=e^{πi/3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan nilai utama pada bilangan bukan nol; identitas dapat berlaku pada domain dan cabang tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan fase ini mencegah penerapan aturan pangkat tanpa syarat pada fungsi kompleks. Sumber: Zill &amp; Shanahan, §4.1–§4.2; Brown &amp; Churchill, Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pangkat nonbulat dan akar sebagai fungsi</h2></summary>

<p><strong>Catatan:</strong> Menentukan pilihan nilai dan aturan diferensiasi dengan cabang yang dipertahankan. Pangkat nonbulat pada bilangan kompleks bergantung pada pilihan cabang logaritma, sehingga aturan aljabar untuk pangkat tidak selalu berlaku tanpa pemeriksaan domain dan nilai argumen.</p>

  <details>
  <summary><h3>A. Definisi z^a melalui cabang Log</h3></summary>

  <p><strong>Catatan:</strong> Pangkat nonbulat adalah fungsi terpilih, bukan seluruh himpunan solusi persamaan pangkat. Pilihan cabang logaritma menentukan nilai fungsi secara konsisten pada domainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dan menghitung satu fungsi pangkat kompleks melalui cabang logaritma yang dinyatakan jelas.</p>

  <h4>Poin bahasan</h4>
  <p>Pangkat kompleks dibentuk dengan mengomposisikan eksponensial dan cabang Log pada domain yang tidak memuat nol. Pemilihan domain dan cabang menentukan nilai tunggal serta perilaku fungsi pangkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain D⊂ℂ\{0} dan cabang Log pada D, definisikan z^a=exp(a Log z), dengan a∈ℂ; nilainya bergantung pada cabang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan domain D yang menghindari nol dan potongan cabang. Tetapkan cabang Log pada D, lalu hitung a Log z dan terapkan fungsi eksponensial kompleks untuk memperoleh z^a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung i^(1/2) dengan cabang utama Log, dengan Arg z∈(−π,π). Langkah 1: karena Arg i=π/2, diperoleh Log i=iπ/2. Langkah 2: i^(1/2)=exp((1/2)(iπ/2))=exp(iπ/4)=(1+i)/√2. Hasil akhir: i^(1/2)=(1+i)/√2. Verifikasi: kuadratnya i. Latihan: hitung (−1+i)^(1/3) pada cabang utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi melalui Log berlaku untuk z≠0 pada domain bercabang yang dipilih; nilai di nol memerlukan definisi dan pemeriksaan tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar turunan pada subbab B dan membedakan fungsi pangkat dari himpunan akar pada subbab C. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Turunan pangkat pada domain cabang</h3></summary>

  <p><strong>Catatan:</strong> Menulis domain sebelum rumus mencegah pembagian akar nol. Rumus turunan berlaku ketika cabang Log tetap holomorfik pada lingkungan titik yang ditinjau.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi z^a pada domain cabang dan menyebutkan syarat berlakunya rumus turunan.</p>

  <h4>Poin bahasan</h4>
  <p>Turunan diperoleh dengan menerapkan aturan rantai pada exp(a Log z). Keberadaan cabang Log holomorfik memastikan bahwa turunannya dapat dihitung sebagai fungsi kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Log holomorfik pada D⊂ℂ\{0}, maka f(z)=exp(a Log z) holomorfik dan f′(z)=a exp(a Log z)/z=a z^(a−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan titik berada di dalam domain cabang. Diferensiasikan exp(a Log z) dengan aturan rantai, gunakan (Log z)′=1/z, lalu tulis hasilnya sebagai a z^(a−1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: turunkan f(z)=z^(2/3) pada cabang utama di sekitar z=−i. Langkah 1: cabang utama holomorfik di sekitar −i dan f(z)=exp((2/3)Log z). Langkah 2: f′(z)=(2/3)z^(−1/3); karena Log(−i)=−iπ/2, f′(−i)=(2/3)e^(iπ/6). Hasil akhir: f′(−i)=(√3+i)/3. Verifikasi: aturan rantai memberi (2/3)f(−i)/(−i). Latihan: nyatakan f′ untuk f(z)=z^(3/5) pada domain cabangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tidak diterapkan pada titik nol atau titik potong cabang; pembahasan ini mengandaikan teorema turunan fungsi holomorfik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan definisi subbab A dan memakai aturan rantai yang akan dibahas pada Bab 12. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §3.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Cabang akar kuadrat dan kuadran</h3></summary>

  <p><strong>Catatan:</strong> Pasangan ± menjawab persamaan, tetapi fungsi cabang memilih satu tanda konsisten. Letak akar utama dapat ditentukan dari modulus dan setengah argumen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan akar kuadrat utama, memeriksa kuadrannya, dan membedakannya dari seluruh solusi persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap bilangan kompleks tak nol memiliki dua akar kuadrat yang berlawanan tanda. Cabang utama memilih akar melalui setengah argumen utama dan memberi fungsi holomorfik di luar potongan cabangnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada D=ℂ\{x∈ℝ:x≤0}, akar utama ditulis √z=exp(Log z/2); kedua solusi persamaan w²=z ialah √z dan −√z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis z=ρe^(iθ), dengan ρ&gt;0 dan θ=Arg z∈(−π,π). Akar utama ialah √ρe^(iθ/2); periksa kuadrannya dan kuadratkan untuk memastikan hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan akar kuadrat utama z=−3−4i. Langkah 1: |z|=5, sehingga bagian real akar utama ialah √((5−3)/2)=1. Langkah 2: bagian imajiner negatif dan bermodulus √((5+3)/2)=2. Hasil akhir: √(−3−4i)=1−2i; akar lainnya −1+2i. Verifikasi: (1−2i)²=−3−4i. Latihan: tentukan akar utama 5+12i.</p>

  <h4>Batas Cakupan</h4>
  <p>Akar utama sebagai fungsi holomorfik didefinisikan di luar sumbu real tak positif; pada potongan, nilai batas perlu dibedakan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan cabang pangkat subbab A dan menyiapkan pemeriksaan perubahan nilai pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan cabang dan perubahan nilai pangkat</h3></summary>

  <p><strong>Catatan:</strong> Eksponen bulat menghilangkan ketergantungan cabang, bukan eksponen sembarang. Pergantian nilai Log mengubah pangkat dengan faktor yang dapat dihitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan nilai z^a ketika cabang Log diganti dan mengenali kondisi nilainya tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Cabang logaritma pada domain terhubung dapat berbeda sebesar kelipatan 2πi yang tetap. Faktor perubahan pangkat ditentukan oleh eksponen dan kelipatan tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Log₂z=Log₁z+2πik untuk k∈ℤ, maka exp(a Log₂z)=e^(2πika)exp(a Log₁z), dengan a∈ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan selisih kedua cabang sebagai 2πik. Substitusikan cabang baru ke exp(a Log z), pisahkan faktor e^(2πika), lalu uji apakah faktor itu sama dengan satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: bandingkan nilai z^(1/3) pada dua logaritma di z=2, dengan Log₁2=ln 2 dan Log₂2=ln 2+2πi. Langkah 1: nilai pertama ialah e^((ln 2)/3)=∛2. Langkah 2: nilai kedua ialah e^((ln 2+2πi)/3)=∛2 e^(2πi/3). Hasil akhir: keduanya berbeda dengan faktor e^(2πi/3). Verifikasi: faktor itu bukan 1. Latihan: tentukan faktor perubahan untuk a=3/2 dan k=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan mengandaikan dua cabang pada komponen domain terhubung; bilangan bulat k harus tetap pada komponen tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjelaskan ketergantungan pilihan pada subbab A dan membantu memeriksa komposisi pangkat pada subbab E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.1–§4.2; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.6.</p>

  </details>

  <details>
  <summary><h3>E. Pangkat bersarang bukan identitas universal</h3></summary>

  <p><strong>Catatan:</strong> Pangkat pertama dapat melewati pemilihan fase sebelum pangkat kedua diterapkan. Karena itu, identitas pangkat bersarang harus diperiksa pada cabang dan domain yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji identitas pangkat bersarang dengan nilai utama dan menunjukkan kegagalannya melalui contoh yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>Komposisi fungsi pangkat melibatkan reduksi argumen pada setiap tahap. Reduksi tersebut dapat mengubah nilai, sehingga aturan pangkat real tidak otomatis berlaku pada bilangan kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk cabang utama, z^a=exp(a Log z); identitas (z^a)^b=z^(ab) memerlukan argumen antara tetap sesuai cabang yang dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih z yang tidak berada pada potongan cabang. Hitung z^a dengan Log utama, tentukan kembali argumen utama hasilnya, lalu bandingkan pangkat bersarang dengan z^(ab).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji (z²)^(1/2)=z untuk z=−1+i pada cabang utama. Langkah 1: z=−1+i=√2e^(3πi/4) sehingga z²=2e^(3πi/2)=−2i dengan argumen utama Arg(z²)=−π/2. Langkah 2: akar utama memberi (z²)^(1/2)=√2e^(−πi/4)=1−i=−z. Hasil akhir: (z²)^(1/2)=1−i≠−1+i, membuktikan identitas gagal. Verifikasi: argumen 3π/2 keluar dari selang utama (−π,π] sehingga bergeser −2π. Latihan: uji (z^(1/2))²=z untuk z=−1+i pada cabang utama dan bandingkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dibatasi pada pangkat utama dan titik di luar potongan cabang; tidak menetapkan identitas untuk semua eksponen atau domain.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan perubahan cabang pada subbab D dan mengarahkan pembaca untuk menguji domain komposisi fungsi. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §4.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Limit, kontinuitas, dan domain kompleks</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun landasan analitik tentang lingkungan, domain, limit, dan kontinuitas tanpa mengulang seluruh kalkulus real. Penekanan diberikan pada pendekatan dari semua arah di bidang kompleks serta pembedaan antara kontinuitas dan keholomorfan.</p>

  <details>
  <summary><h3>A. Disk, lingkungan dan domain terbuka</h3></summary>

  <p><strong>Catatan:</strong> Keterhubungan diperlukan untuk sejumlah hasil tentang fungsi analitik, termasuk sifat nol yang terisolasi. Perhatikan apakah pusat termasuk dalam himpunan yang dibahas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan disk, disk berlubang, himpunan terbuka, dan domain dalam ℂ.</p>

  <h4>Poin bahasan</h4>
  <p>Lingkungan terbuka berjari-jari r berpusat di a terdiri atas titik yang berjarak kurang dari r dari a. Domain adalah himpunan terbuka dan terhubung, sedangkan disk berlubang tidak memuat pusatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D(a,r)={z∈ℂ:|z−a|&lt;r}; disk berlubang D*(a,r)=D(a,r)\{a}. Himpunan terbuka memuat suatu lingkungan setiap titiknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji keanggotaan, hitung |z−a| dan bandingkan dengan r. Periksa secara terpisah apakah pusat dikeluarkan, lalu uji keterbukaan dan keterhubungan sebelum menyebut himpunan domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: S={z∈ℂ:0&lt;|z−2i|&lt;3}. Langkah 1: pusatnya 2i dan jari-jarinya 3 karena syarat jarak memakai |z−2i|&lt;3. Langkah 2: syarat 0&lt;|z−2i| mengeluarkan titik 2i. Hasil akhir: S adalah disk berlubang D*(2i,3), bukan disk penuh. Verifikasi: z=2i tidak memenuhi syarat, sedangkan z=2i+1 memenuhi kedua pertidaksamaan. Latihan: nyatakan himpunan 1≤|z+1|&lt;4 sebagai gabungan atau selisih himpunan disk.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada disk, lingkungan, keterbukaan, dan keterhubungan; klasifikasi topologi bidang tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini menjadi dasar pembahasan limit pada subbab B dan singularitas pada Bab 17–18. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.5; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Limit harus bebas lintasan</h3></summary>

  <p><strong>Catatan:</strong> Nilai limit kompleks harus sama untuk setiap pendekatan yang diizinkan oleh domain. Dua lintasan dengan hasil berbeda cukup untuk membuktikan limit tidak ada, tetapi kecocokan pada dua lintasan saja belum membuktikan keberadaan limit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketidakadaan limit kompleks dengan membandingkan dua lintasan.</p>

  <h4>Poin bahasan</h4>
  <p>Limit kompleks menuntut satu nilai yang sama saat z mendekati a dari segala arah dalam domain. Perbandingan lintasan dapat menyangkal keberadaan limit, tetapi tidak cukup untuk membuktikannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>lim<sub>z→a</sub>f(z)=L berarti untuk setiap ε&gt;0 ada δ&gt;0 sehingga 0&lt;|z−a|&lt;δ mengakibatkan |f(z)−L|&lt;ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih lintasan berbeda yang menuju a dan substitusikan parameternya ke f. Hitung limit pada tiap lintasan; jika nilainya berbeda, simpulkan limit kompleks tidak ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji f(z)=z̄/z saat z→0, dengan z≠0. Langkah 1: pada lintasan z=t, t∈ℝ\{0}, diperoleh f(t)=t/t=1. Langkah 2: pada lintasan z=it, t∈ℝ\{0}, diperoleh z̄=−it sehingga f(it)=−it/(it)=−1. Hasil akhir: lim<sub>z→0</sub>z̄/z tidak ada. Verifikasi: kedua lintasan berada dalam domain dan menuju titik yang sama, tetapi menghasilkan nilai berbeda. Latihan: bandingkan lintasan y=0 dan y=x untuk f(x+iy)=xy/(x²+y²) saat (x,y)→(0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode lintasan di sini digunakan untuk menyangkal limit; bukti keberadaan memerlukan kendali atas semua arah.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi limit ini mendasari turunan kompleks pada Bab 12B dan estimasi pada subbab C. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §3.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Estimasi modulus untuk membuktikan limit</h3></summary>

  <p><strong>Catatan:</strong> Untuk membuktikan limit, estimasi harus berlaku seragam bagi semua titik yang cukup dekat dengan a, bukan hanya pada beberapa lintasan. Modulus memungkinkan persoalan dua dimensi dikendalikan dengan pertidaksamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan limit kompleks melalui estimasi modulus yang berlaku seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti limit mengikuti definisi ε–δ dan mengendalikan |f(z)−L| melalui |z−a|. Identitas |zw|=|z||w| dan pemilihan δ yang sesuai memberi kendali pada semua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>lim<sub>z→a</sub>f(z)=L jika untuk setiap ε&gt;0 tersedia δ&gt;0 sehingga 0&lt;|z−a|&lt;δ memberi |f(z)−L|&lt;ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulailah dengan menaksir |f(z)−L| menggunakan |z−a|. Tetapkan δ agar batas tersebut kurang dari ε, lalu nyatakan bahwa pilihan itu berlaku untuk setiap z dalam lingkungan berlubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: buktikan lim<sub>z→1+i</sub>(z−1−i)²=0. Langkah 1: tulis |(z−1−i)²|=|z−(1+i)|². Langkah 2: untuk ε&gt;0, pilih δ=√ε; jika 0&lt;|z−(1+i)|&lt;δ, maka |(z−1−i)²|&lt;δ²=ε. Hasil akhir: limitnya 0 menurut definisi ε–δ. Verifikasi: estimasi hanya bergantung pada jarak ke 1+i, sehingga berlaku pada semua arah. Latihan: buktikan lim<sub>z→−2</sub>(z+2)³=0 dengan pilihan δ yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi pada estimasi langsung untuk polinom sederhana; teknik batas seragam yang lebih rumit tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Estimasi ini melengkapi uji lintasan subbab B dan menjadi dasar kontinuitas pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §3.1; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §1.2.</p>

  </details>

  <details>
  <summary><h3>D. Kontinuitas operasi dan konjugasi</h3></summary>

  <p><strong>Catatan:</strong> Operasi aljabar mempertahankan kontinuitas selama pembagian dilakukan dengan penyebut yang tidak nol. Konjugasi juga kontinu, tetapi sifat tersebut tidak berarti konjugasi dapat diturunkan sebagai fungsi kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kontinuitas operasi fungsi dan membedakannya dari keholomorfan.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah, hasil kali, dan komposisi fungsi kontinu tetap kontinu pada domain yang sesuai. Fungsi konjugasi kontinu di ℂ, tetapi kontinuitas saja tidak menjamin turunan kompleks atau keholomorfan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu di a jika lim<sub>z→a</sub>f(z)=f(a). Konjugasi memenuhi |z̄−ā|=|z−a| untuk z,a∈ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kontinuitas fungsi penyusun, lalu gunakan aturan jumlah, hasil kali, atau hasil bagi. Untuk hasil bagi, pastikan penyebut tidak nol di titik yang diuji sebelum menyimpulkan kontinuitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan kontinuitas g(z)=(z̄+2)/(z−i) di z=2. Langkah 1: z̄ kontinu di ℂ karena |z̄−ā|=|z−a|, dan fungsi z−i kontinu. Langkah 2: penyebut di z=2 bernilai 2−i≠0, sehingga aturan hasil bagi berlaku. Hasil akhir: g kontinu di z=2 dan g(2)=(2+2)/(2−i)=(8+4i)/5. Verifikasi: (2−i)(2+i)=5, sehingga rasionalisasi tersebut benar. Latihan: tentukan apakah h(z)=(z̄−1)/(z+1) kontinu di z=−1.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan operasi dibahas pada titik tempat fungsi terdefinisi; syarat turunan kompleks dibahas pada bab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh konjugasi ini menyiapkan pembahasan turunan kompleks pada Bab 12B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §3.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Modulus kontinu tetapi tidak holomorf</h3></summary>

  <p><strong>Catatan:</strong> Fungsi modulus bernilai real dan kontinu pada seluruh bidang kompleks, tetapi tidak holomorf pada domain terbuka mana pun. Untuk klaim terakhir, kegagalan turunan di titik bukan nol sudah cukup, sebab setiap domain terbuka memuat titik bukan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kontinuitas modulus dan membedakannya dari keholomorfan.</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan segitiga terbalik mengendalikan perubahan modulus oleh jarak antartitik. Karena |z| bernilai real, turunannya sebagai fungsi kompleks gagal di setiap titik bukan nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(z)=|z| berlaku ||z|−|a||≤|z−a|. Holomorf berarti memiliki turunan kompleks di setiap titik suatu lingkungan terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketaksamaan segitiga terbalik untuk membuktikan kontinuitas di a. Untuk menolak keholomorfan, hitung hasil bagi beda pada kenaikan real dan imajiner di titik bukan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji f(z)=|z| di z₀=1. Langkah 1: untuk kenaikan h=t real, t→0, hasil bagi beda adalah (|1+t|−1)/t=1 bagi |t| cukup kecil. Langkah 2: untuk h=it, hasil bagi beda adalah (|1+it|−1)/(it)=(√(1+t²)−1)/(it), yang menuju 0. Hasil akhir: turunan kompleks di 1 tidak ada karena kedua limit berbeda. Verifikasi: f tetap kontinu sebab ||z|−|a||≤|z−a|. Latihan: uji keberadaan turunan f(z)=|z| di z₀=−i.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup kontinuitas modulus dan kegagalan turunan; syarat Cauchy–Riemann dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan antara kontinuitas dan keholomorfan ini menyiapkan syarat Cauchy–Riemann pada Bab 13D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §3.2–§3.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Turunan kompleks dan fungsi holomorf</h2></summary>

<p><strong>Catatan:</strong> Turunan kompleks ditentukan oleh limit yang harus sama dari setiap arah pendekatan. Bab ini membedakan keberadaan turunan di satu titik dari sifat holomorf pada suatu lingkungan, lalu menggunakan aturan diferensiasi dengan memperhatikan domain dan syarat berlakunya.</p>

  <details>
  <summary><h3>A. Definisi derivatif dan polinomial dasar</h3></summary>

  <p><strong>Catatan:</strong> Mengembangkan pembilang dan membatalkan suku yang sama memperlihatkan mengapa limit menghasilkan turunan. Karena h dapat mendekati nol dari setiap arah di ℂ, pembuktian harus mengendalikan seluruh sisa, bukan hanya arah real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan polinomial dari definisi limit kompleks dan menjelaskan keberadaan limitnya.</p>

  <h4>Poin bahasan</h4>
  <p>Turunan didefinisikan melalui limit saat h mendekati nol di ℂ dengan h≠0. Pada polinomial, pengembangan aljabar menyisakan suku utama dan suku yang lenyap bersama h.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f terdiferensial di a∈ℂ jika f′(a)=lim_{h→0}[f(a+h)−f(a)]/h ada dan bernilai hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan a+h ke dalam f, kurangkan f(a), lalu bagi dengan h yang tidak nol. Sederhanakan kuosien dan ambil limit ketika h mendekati nol dari segala arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan turunan f(z)=z³−2z di a=1+i. Langkah 1: kuosiennya adalah 3a²+3ah+h²−2 setelah pengembangan dan pembatalan. Langkah 2: saat h→0, suku 3ah+h² lenyap. Hasil akhir: f′(1+i)=3(1+i)²−2=−2+6i. Verifikasi: turunan polinomialnya 3z²−2. Latihan: hitung f′(−i).</p>

  <h4>Batas Cakupan</h4>
  <p>Kuosien hanya didefinisikan untuk h≠0; pembahasan ini membuktikan turunan polinomial, bukan teorema umum tentang fungsi holomorf.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar aturan diferensiasi pada subbab C dan pembahasan persamaan Cauchy–Riemann pada Bab 13. Sumber: Zill dan Shanahan, <em>Complex Analysis</em>, §3.2; Brown dan Churchill, <em>Complex Variables and Applications</em>, Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Konjugasi tidak terdiferensial kompleks</h3></summary>

  <p><strong>Catatan:</strong> Sebuah fungsi dapat bersifat kontinu dan tetap gagal memiliki turunan kompleks. Untuk konjugasi, kuosien turunan memberi nilai berbeda pada arah real dan arah imajiner di setiap titik, sehingga kegagalan itu bukan sekadar masalah di titik tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa fungsi konjugasi tidak terdiferensial kompleks di titik mana pun pada ℂ.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk f(z)=z̄, perubahan nilai fungsi terhadap h adalah h̄. Kuosiennya bergantung pada arah h, sehingga limit kompleks gagal meskipun f kontinu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konjugat z=x+iy adalah z̄=x−iy; kuosien turunan f(z)=z̄ di a ialah h̄/h untuk h≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan kuosien dengan h real bukan nol, lalu hitung kembali untuk h imajiner bukan nol. Bandingkan kedua hasil; jika berbeda, limit kompleks tidak ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji f(z)=z̄ di a=2−3i. Langkah 1: untuk h=t∈ℝ\{0}, kuosien [f(a+t)−f(a)]/t bernilai 1. Langkah 2: untuk h=it dengan t∈ℝ\{0}, kuosiennya bernilai −1. Hasil akhir: f′(a) tidak ada karena kedua arah memberi nilai berbeda. Verifikasi: perhitungan tidak bergantung pada a. Latihan: ulangi dengan a=−4+i.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan hanya menyangkut turunan kompleks; fungsi konjugasi tetap kontinu dan linear terhadap skalar real, tetapi tidak kompleks-linear.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memotivasi syarat Cauchy–Riemann pada Bab 13 tanpa menyamakan diferensiabilitas real dan kompleks. Sumber: Zill dan Shanahan, §3.2–§3.3; Brown dan Churchill, Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Aturan jumlah, produk, hasil bagi dan rantai</h3></summary>

  <p><strong>Catatan:</strong> Aturan turunan mempertahankan bentuk yang dikenal dari kalkulus real, tetapi penggunaannya tetap memerlukan keberadaan turunan pada titik yang tepat. Khusus hasil bagi, penyebut tidak boleh nol; untuk komposisi, syarat diferensiabilitas harus diperiksa pada kedua fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan jumlah, produk, hasil bagi, dan rantai dengan memeriksa syarat domainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan jumlah dan produk mengikuti sifat limit kuosien turunan. Aturan hasil bagi memerlukan penyebut tak nol, sedangkan aturan rantai menghubungkan turunan fungsi dalam dan fungsi luar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f dan g terdiferensial di a, maka (fg)′=f′g+fg′; bila g(a)≠0, (f/g)′=(f′g−fg′)/g².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik dan domain fungsi terlebih dahulu. Pilih aturan yang sesuai, periksa bahwa penyebut tidak nol atau komposisi terdefinisi, lalu substitusikan nilai dan sederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: turunkan q(z)=(z²+1)/(z−2) pada z=3+i. Langkah 1: aturan hasil bagi memberi q′(z)=[2z(z−2)−(z²+1)]/(z−2)²=(z²−4z−1)/(z−2)². Langkah 2: pada z=3+i, pembilangnya (3+i)²−4(3+i)−1=(8+6i)−12−4i−1=−5+2i dan penyebutnya (1+i)²=2i. Hasil akhir: q′(3+i)=(−5+2i)/(2i)=1+5i/2. Verifikasi: perkalian (1+5i/2)(2i)=−5+2i cocok dengan pembilang. Latihan: hitung q′(1+i).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan hasil bagi berlaku hanya saat g(a)≠0; aturan rantai memerlukan g terdiferensial di a dan f terdiferensial di g(a).</p>

  <h4>Keterkaitan</h4>
  <p>Aturan ini digunakan untuk menurunkan pemetaan pecahan pada Bab 20 dan fungsi elementer pada subbab D. Sumber: Zill dan Shanahan, §3.2; Brown dan Churchill, Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Turunan eksponensial, trig dan Log</h3></summary>

  <p><strong>Catatan:</strong> Fungsi elementer kompleks memiliki aturan turunan yang akrab, tetapi logaritma memerlukan perhatian khusus terhadap cabang. Notasi Log menyatakan cabang utama, sedangkan logaritma kompleks multivaluasi tidak memiliki satu nilai tunggal tanpa pilihan cabang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi eksponensial, trigonometri, dan Log pada domain yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Eksponensial dan fungsi trigonometri kompleks diturunkan seperti fungsi real. Turunan Log berlaku lokal pada cabang holomorf dan tidak berlaku pada titik di luar domain cabang tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>e^z adalah eksponensial kompleks, sin z dan cos z fungsi trigonometri kompleks, sedangkan Log z menyatakan cabang utama pada ℂ\(−∞,0].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan (e^z)′=e^z, (sin z)′=cos z, dan (cos z)′=−sin z. Untuk Log, pastikan z berada dalam domain cabang, lalu gunakan (Log z)′=1/z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: turunkan F(z)=Log(3z+2) di z=i. Langkah 1: syarat cabang ialah 3z+2∈ℂ\(−∞,0]; untuk z=i, argumennya 2+3i sehingga memenuhi syarat. Langkah 2: aturan rantai memberi F′(z)=3/(3z+2). Hasil akhir: F′(i)=3/(2+3i)=(6−9i)/13. Verifikasi: 3z+2 tidak nol di z=i. Latihan: hitung F′(1−i).</p>

  <h4>Batas Cakupan</h4>
  <p>Log utama tidak didefinisikan pada sumbu real negatif dan nol; pembahasan ini tidak mencakup semua pilihan cabang logaritma.</p>

  <h4>Keterkaitan</h4>
  <p>Turunan ini menjadi bekal untuk deret dan integrasi kompleks, sedangkan pilihan cabang dibahas lebih lanjut pada Bab 15. Sumber: Zill dan Shanahan, §4.1–§4.3; Brown dan Churchill, Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Holomorf, entire, dan diferensiabilitas satu titik</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan turunan di satu titik merupakan pernyataan lokal yang lebih lemah daripada holomorfisitas pada suatu himpunan terbuka. Perbedaan kuantor ini penting: fungsi dapat terdiferensial di satu titik, tetapi gagal terdiferensial di titik-titik lain yang berdekatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan diferensiabilitas di satu titik, sifat holomorf pada domain, dan sifat entire.</p>

  <h4>Poin bahasan</h4>
  <p>Holomorfisitas mensyaratkan diferensiabilitas kompleks di setiap titik suatu himpunan terbuka. Fungsi entire holomorf pada seluruh ℂ, sedangkan satu turunan di satu titik tidak menjamin sifat tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f holomorf pada domain terbuka D⊆ℂ jika terdiferensial kompleks di tiap titik D; f entire jika holomorf pada ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan domain terbuka yang sedang dibahas, lalu periksa keberadaan turunan pada setiap titiknya. Jangan menyimpulkan holomorfisitas lingkungan hanya dari limit di satu titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: ambil f(z)=|z|²=zz̄ dan uji di a=0. Langkah 1: untuk h≠0, kuosien [f(h)−f(0)]/h=|h|²/h=h̄. Langkah 2: ketika h→0, h̄→0. Hasil akhir: f′(0)=0, tetapi f tidak holomorf pada lingkungan 0. Verifikasi: di a≠0, kuosiennya ā+a(h̄/h)+h̄, sehingga suku a(h̄/h) membuat limit bergantung pada arah h dan tidak ada untuk a≠0. Latihan: tentukan titik tempat f terdiferensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini membedakan sifat satu titik dari sifat pada domain; kesetaraan holomorfisitas dan analitisitas dibahas pada bab deret.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ini menjadi prasyarat pembahasan deret Taylor pada Bab 17 dan syarat Cauchy–Riemann pada Bab 13. Sumber: Zill dan Shanahan, §3.1–§3.2; Stein dan Shakarchi, §1.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Cauchy–Riemann dan bentuk Jacobian</h2></summary>

<p><strong>Catatan:</strong> Bedakan syarat perlu pada satu titik dari kriteria cukup yang memerlukan diferensiabilitas real; persamaan Cauchy–Riemann saja tidak selalu menjamin holomorfi.</p>

  <details>
  <summary><h3>A. Menurunkan CR dari dua arah</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan dua arah menghasilkan kondisi perlu bagi turunan kompleks, bukan kontrol terhadap semua arah pendekatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan Cauchy–Riemann sebagai syarat perlu dari definisi turunan kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Limit hasil bagi selisih diuji saat pertambahan menuju nol melalui arah real dan imajiner. Kesamaan kedua limit memaksa hubungan antara turunan parsial komponen fungsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f=u+iv, dengan u,v bernilai real, turunan kompleks f′(a) ada hanya jika u_x=v_y dan u_y=−v_x di a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hasil bagi selisih, lalu ambil h real dan h imajiner secara terpisah. Samakan bagian real dan imajiner kedua limit untuk memperoleh persamaan Cauchy–Riemann.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: f(z)=z³, sehingga u=x³−3xy² dan v=3x²y−y³. Langkah 1: u_x=3x²−3y² dan v_y=3x²−3y². Langkah 2: u_y=−6xy dan v_x=6xy, jadi syarat kedua juga berlaku. Hasil akhir: CR terpenuhi dan f′(z)=3z². Verifikasi: pada z=1+i, turunan dari polinom ialah 3(1+i)²=6i. Latihan: turunkan CR untuk f(z)=z⁴ melalui dua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen ini membuktikan syarat perlu pada titik yang turunannya ada; tanpa hipotesis tambahan, CR tidak membuktikan keberadaan turunan.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar bagi kriteria cukup pada Subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §3.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria cukup dengan partial kontinu</h3></summary>

  <p><strong>Catatan:</strong> Kontinuitas turunan parsial memberi kendali atas perubahan fungsi di semua arah, yang tidak diperoleh dari persamaan parsial saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa CR dan turunan parsial kontinu menjamin diferensiabilitas kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Diferensiabilitas real memberi pendekatan linear dengan sisa yang lebih kecil daripada |h|. Persamaan Cauchy–Riemann menyederhanakan pendekatan itu menjadi perkalian oleh satu bilangan kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika u,v memiliki turunan parsial kontinu di sekitar a dan memenuhi CR, maka f=u+iv terdiferensialkan kompleks di a dengan f′(a)=u_x(a)+iv_x(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan diferensiabilitas real untuk mengembangkan f(a+h). Substitusikan CR agar bagian linear berbentuk f′(a)h, lalu bagi sisanya dengan |h| dan ambil limit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: f(z)=e^z=e^x cos y+i e^x sin y. Langkah 1: u_x=e^x cos y=v_y dan u_y=−e^x sin y=−v_x. Langkah 2: semua turunan parsial kontinu, sehingga kriteria cukup berlaku. Hasil akhir: f holomorf di ℂ dan f′(z)=e^z. Verifikasi: pada z=0, turunan kompleks bernilai 1, sama dengan e⁰. Latihan: terapkan kriteria ini pada f(z)=sin z dengan komponen real dan imajinernya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini berlaku secara lokal saat turunan parsial kontinu di lingkungan dan CR terpenuhi; ia bukan syarat perlu bagi setiap titik.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini melengkapi syarat perlu pada Subbab A dan mendukung turunan fungsi elementer. Sumber: Zill &amp; Shanahan, §3.2–§3.3; Brown &amp; Churchill, Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan CR untuk menolak holomorfi</h3></summary>

  <p><strong>Catatan:</strong> Kegagalan satu persamaan CR di suatu titik langsung menolak keberadaan turunan kompleks di titik tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kegagalan persamaan Cauchy–Riemann untuk menolak holomorfi pada domain.</p>

  <h4>Poin bahasan</h4>
  <p>Uraikan fungsi menjadi komponen real dan imajiner, lalu hitung empat turunan parsialnya. Periksa kesamaan CR pada titik yang diuji untuk menentukan letak kegagalan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f=u+iv holomorf di domain hanya jika u_x=v_y dan u_y=−v_x berlaku di setiap titik domain tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan u dan v sebagai fungsi x,y, kemudian hitung u_x, u_y, v_x, dan v_y. Bandingkan kedua pasangan CR dan simpulkan hanya pada titik yang diperiksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: f(z)=x+2iy pada z=x+iy, jadi u=x dan v=2y. Langkah 1: u_x=1, u_y=0, v_x=0, dan v_y=2. Langkah 2: persamaan u_x=v_y menuntut 1=2, yang mustahil. Hasil akhir: f tidak memiliki turunan kompleks di titik mana pun. Verifikasi: hasil bagi selisih untuk h real bernilai 1, sedangkan untuk h imajiner bernilai 2. Latihan: tentukan di mana CR berlaku bagi f(z)=x−iy.</p>

  <h4>Batas Cakupan</h4>
  <p>Kegagalan CR menolak turunan kompleks pada titik terkait; keberhasilan CR saja belum membuktikan turunan tanpa syarat regularitas.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini menerapkan syarat perlu dari Subbab A dan dapat dibandingkan dengan kriteria cukup pada Subbab B. Sumber: Zill &amp; Shanahan, §3.3; Stein &amp; Shakarchi, §1.2.</p>

  </details>

  <details>
  <summary><h3>D. CR pada satu titik tidak berarti holomorf</h3></summary>

  <p><strong>Catatan:</strong> Keberlakuan CR di satu titik tidak berarti fungsi holomorf di lingkungan titik itu, dan kedua kesimpulan tersebut harus dibedakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keberadaan turunan di satu titik dari holomorfi pada suatu lingkungan.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi |z|² memiliki turunan parsial kontinu dan memenuhi CR hanya di asal. Hasil bagi selisih menunjukkan turunan di sana, tetapi kegagalan CR di titik lain menolak holomorfi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Holomorfi di a berarti f memiliki turunan kompleks pada setiap titik suatu lingkungan terbuka yang memuat a, bukan hanya di a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial dan cari titik yang memenuhi CR. Di titik itu, hitung limit hasil bagi selisih, lalu periksa apakah CR berlaku di seluruh lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji f(z)=x³−iy³ pada a=0. Langkah 1: u_x=3x², u_y=0, v_x=0, v_y=−3y²; di (0,0) seluruh turunan parsial nol sehingga CR terpenuhi dan f′(0)=0. Langkah 2: di titik sekitar (1,0), u_x=3≠v_y=0 sehingga CR gagal pada setiap lingkungan buka dari 0. Hasil akhir: f terdiferensialkan di 0 tetapi tidak holomorf di 0. Verifikasi: CR gagal pada semua titik dengan x²≠−y² (yakni selain asal). Latihan: uji g(z)=x²−iy² pada a=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini membedakan turunan di satu titik dari holomorfi lokal; contoh ini tidak membantah kriteria cukup dengan turunan parsial kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menegaskan batas kesimpulan Subbab A dan perlunya memperhatikan hipotesis Subbab B. Sumber: Zill &amp; Shanahan, §3.1–§3.3; Brown &amp; Churchill, Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Jacobian sebagai perkalian satu kompleks</h3></summary>

  <p><strong>Catatan:</strong> Bentuk khusus Jacobian menjelaskan bahwa diferensial real fungsi holomorf bekerja sebagai satu skala dan rotasi lokal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali matriks Jacobian fungsi holomorf sebagai representasi perkalian kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan Cauchy–Riemann mengikat empat entri Jacobian menjadi dua parameter real. Matriks yang dihasilkan tepat merepresentasikan perkalian oleh bilangan kompleks f′(z).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J_f=[u_x,u_y;v_x,v_y]; jika CR berlaku, J_f=[a,−b;b,a], dengan a=u_x dan b=v_x, matriks perkalian oleh a+ib.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial untuk membentuk J_f, lalu gunakan CR guna menulisnya dengan a dan b. Tafsirkan tindakan matriks sebagai perkalian oleh a+ib.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: f(z)=z² pada z₀=1+i. Langkah 1: u=x²−y² dan v=2xy, sehingga a=u_x=2x=2 serta b=v_x=2y=2 di z₀. Langkah 2: J_f(z₀)=[2,−2;2,2]. Hasil akhir: diferensial mengalikan pertambahan dengan 2+2i. Verifikasi: f′(z₀)=2z₀=2+2i, dan matriks perkaliannya tepat J_f. Latihan: bentuk Jacobian f(z)=3z di z=−i.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi ini berlaku bagi diferensial real saat CR terpenuhi; pembahasan tidak mencakup nilai eigen atau diagonalisasi matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Struktur Jacobian ini menghubungkan CR dengan skala dan rotasi lokal serta menjadi bekal bagi pemetaan konformal. Sumber: Zill &amp; Shanahan, §3.3 dan §7.1; Brown &amp; Churchill, Bab 2 dan Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Integral sepanjang kurva kompleks</h2></summary>

<p><strong>Catatan:</strong> Integral kompleks sepanjang kurva ditentukan oleh lintasan, parameterisasi, dan orientasi. Bab ini membangun keterampilan menghitung integral parametrik, menggabungkan kontur, serta menggunakan estimasi panjang sebelum menerapkan teorema integral pada bab berikutnya.</p>

  <details>
  <summary><h3>A. Kurva piecewise mulus dan orientasi</h3></summary>

  <p><strong>Catatan:</strong> Nama lingkaran saja belum menetapkan arah maupun banyak putaran. Parameterisasi dan intervalnya juga perlu dinyatakan agar lintasan dapat digunakan dalam perhitungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan kontur piecewise mulus dengan parameterisasi, interval, titik ujung, dan orientasi yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>Kurva kompleks dinyatakan oleh fungsi parameter pada interval tertutup, dan orientasinya mengikuti pertambahan parameter. Kontur piecewise mulus tersusun atas sejumlah terbatas bagian mulus yang tersambung di titik ujung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva γ:[a,b]→ℂ berbentuk γ(t)=x(t)+iy(t); kurva piecewise C¹ memiliki turunan kontinu sepotong-sepotong, dan orientasinya ditentukan oleh urutan t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan interval, titik awal, dan titik akhir terlebih dahulu. Nyatakan γ(t), lalu hitung γ′(t) pada setiap bagian mulus. Pastikan lintasan dan titik-titiknya sesuai dengan orientasi serta menghindari singularitas integrand.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: γ(t)=2+3it, 0≤t≤1, menyatakan ruas dari 2 ke 2+3i. Langkah 1: substitusikan t=0 dan t=1 untuk memperoleh kedua ujung. Langkah 2: hitung γ′(t)=3i; kecepatannya |γ′(t)|=3. Hasil akhir: panjang ruas ialah ∫₀¹3dt=3 dan arahnya ke atas. Verifikasi: jarak kedua ujung |3i|=3. Latihan: parameterisasikan ruas dari −1+i ke 2+i dengan arah menuju kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Kurva dibatasi pada kasus piecewise C¹; pembahasan tidak mencakup geometri kurva umum atau klasifikasi topologis lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Parameterisasi dan orientasi menjadi data untuk definisi integral pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §5.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 4.</p>

  </details>

  <details>
  <summary><h3>B. Definisi integral parametrik</h3></summary>

  <p><strong>Catatan:</strong> Faktor γ′ wajib disertakan; integral sepanjang kurva bukan sekadar substitusi z=γ(t) pada f(z). Perubahan parameter juga harus mempertahankan lintasan dan arah yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah integral kompleks sepanjang kurva menjadi integral real melalui parameterisasi yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Integran dievaluasi pada titik γ(t), kemudian dikalikan dengan turunan parameterisasi. Bentuk dz=γ′(t)dt menghubungkan integral kompleks dengan integral komponen real dan imajiner.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk γ(t), a≤t≤b, berlaku ∫γ f(z)dz=∫ₐᵇ f(γ(t))γ′(t)dt, apabila f kontinu pada lintasan dan γ piecewise C¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih parameterisasi dengan arah yang benar, lalu substitusikan z=γ(t) dan dz=γ′(t)dt. Sederhanakan hasil kali, hitung integral pada tiap bagian, dan gabungkan komponen real serta imajiner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∫γ z²dz pada ruas γ(t)=(1+i)t, 0≤t≤1. Langkah 1: γ′(t)=1+i dan γ(t)²=2it². Langkah 2: integralkan 2i(1+i)t² dari 0 hingga 1, sehingga hasilnya 2i(1+i)/3. Hasil akhir: (−2+2i)/3. Verifikasi: antiturunan z³/3 memberi nilai ((1+i)³−0)/3=(−2+2i)/3. Latihan: hitung ∫γ z dz pada ruas dari 0 ke 2i.</p>

  <h4>Batas Cakupan</h4>
  <p>Integran harus kontinu pada lintasan dan integral real yang muncul dianggap dapat dihitung; singularitas pada kurva tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar pembalikan dan penyambungan kontur pada subbab C. Sumber: Stein &amp; Shakarchi, <em>Complex Analysis</em>, §1.3; Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §5.2.</p>

  </details>

  <details>
  <summary><h3>C. Pembalikan dan penyambungan kontur</h3></summary>

  <p><strong>Catatan:</strong> Orientasi menentukan tanda integral, sedangkan penyambungan memungkinkan integral dihitung bagian demi bagian. Pembatalan dua lintasan berlawanan arah kelak menjadi dasar argumen pada teorema integral.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tanda integral saat kontur dibalik dan menjumlahkan integral pada kontur tersambung.</p>

  <h4>Poin bahasan</h4>
  <p>Pembalikan lintasan mengubah arah, tetapi tidak mengubah titik-titik yang dilalui. Untuk kontur tersambung, integral total merupakan jumlah integral tiap bagian dengan ujung-ujung yang cocok.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika −γ menyatakan γ dengan orientasi terbalik, maka ∫₋γ f(z)dz=−∫γ f(z)dz; untuk γ=γ₁+γ₂, integralnya menjumlahkan kedua bagian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa titik awal dan akhir setiap bagian, lalu susun urutan sambungan. Untuk arah balik, gunakan parameterisasi γ(a+b−t) dan sertakan turunan barunya. Hitung tiap integral, kemudian jumlahkan dengan tanda orientasi yang benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∫γ z dz pada ruas γ dari 1 ke i, lalu pada arah balik. Langkah 1: gunakan antiturunan F(z)=z²/2, sehingga integral berarah maju ialah (i²−1)/2=−1. Langkah 2: pembalikan mengalikan nilai dengan −1. Hasil akhir: integral pada arah balik bernilai 1. Verifikasi: ujung bertukar, jadi (1²−i²)/2=1. Latihan: tentukan ∫ z dz pada ruas berarah dari 2 ke −i.</p>

  <h4>Batas Cakupan</h4>
  <p>Kontur yang disambung harus memiliki ujung berurutan yang sama; pembahasan tidak mencakup deformasi lintasan atau pembuktian teorema Cauchy.</p>

  <h4>Keterkaitan</h4>
  <p>Aturan orientasi membantu menafsirkan integral tertutup pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §5.2; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §1.3.</p>

  </details>

  <details>
  <summary><h3>D. Integral 1/z satu putaran</h3></summary>

  <p><strong>Catatan:</strong> Holomorf pada lintasan tidak menjamin integral pada kontur tertutup bernilai nol. Letak singularitas terhadap bagian dalam kontur penting, sebagaimana terlihat pada integral fungsi kebalikan jarak dari titik singular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral fungsi 1/(z−a) pada lingkaran yang mengelilingi a satu kali.</p>

  <h4>Poin bahasan</h4>
  <p>Parameterisasi lingkaran mengubah dz menjadi bentuk yang dapat disederhanakan dengan integran. Orientasi positif menghasilkan nilai yang bergantung pada jumlah putaran mengelilingi titik singular.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z=a+reⁱᵗ, 0≤t≤2π, berlaku dz=ireⁱᵗdt; akibatnya ∮γ dz/(z−a)=2πi bagi satu putaran positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parameterisasikan lingkaran dengan pusat di titik singular, lalu hitung dz dan z−a. Sederhanakan hasil baginya, integralkan terhadap t dari 0 sampai 2π, dan ubah tanda jika orientasi dibalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∮γ dz/(z−2) untuk γ(t)=2+3eⁱᵗ, 0≤t≤2π. Langkah 1: dz=3ieⁱᵗdt dan z−2=3eⁱᵗ. Langkah 2: hasil bagi menjadi i, sehingga integralnya ∫₀²π i dt. Hasil akhir: 2πi. Verifikasi: lingkaran berorientasi positif mengelilingi pole sederhana z=2 tepat satu kali. Latihan: tentukan integral yang sama untuk arah satu putaran negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil berlaku untuk lingkaran yang mengelilingi satu pole sederhana; pembahasan belum mencakup kontur umum atau teorema residu.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini mempersiapkan penggunaan teorema Cauchy dan residu pada bab berikutnya. Sumber: Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 4; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §2.3.</p>

  </details>

  <details>
  <summary><h3>E. Estimasi panjang kontur</h3></summary>

  <p><strong>Catatan:</strong> Estimasi memberi batas atas, bukan selalu nilai integral yang tepat. Ketaksamaan menjadi berguna ketika modulus integran dapat dibatasi dan panjang lintasan diketahui.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi modulus integral dengan menggabungkan batas integran dan panjang kontur.</p>

  <h4>Poin bahasan</h4>
  <p>Jika modulus integran tidak melebihi M pada kontur, modulus integral dibatasi oleh M dikalikan panjang kontur. Panjang dapat dihitung dari laju parameterisasi sepanjang lintasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk |f(z)|≤M pada γ, berlaku |∫γf(z)dz|≤ML; panjang L=∫ₐᵇ|γ′(t)|dt untuk γ piecewise C¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan batas atas M bagi |f| pada seluruh kontur, lalu hitung panjangnya melalui integral |γ′(t)|. Kalikan kedua besaran untuk memperoleh batas, dan jangan menyamakannya dengan nilai integral tanpa alasan tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: estimasikan ∮γ(z+1)dz pada lingkaran |z|=1. Langkah 1: ketaksamaan segitiga memberi |z+1|≤|z|+1=2, jadi M=2. Langkah 2: panjang lingkaran ialah L=2π. Hasil akhir: |∮γ(z+1)dz|≤4π. Verifikasi: antiturunan z²/2+z menunjukkan integral sebenarnya nol, yang memenuhi batas tersebut. Latihan: cari batas ML untuk |z|=3 dan f(z)=z−4.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi hanya memberikan batas atas bagi integral pada kontur piecewise C¹; penentuan nilai tepat memerlukan metode tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Estimasi ini digunakan untuk mengendalikan integral dalam penerapan teorema integral pada bab berikutnya. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §5.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Antiturunan dan teorema Cauchy bersyarat</h2></summary>

<p><strong>Catatan:</strong> Mengaitkan independensi lintasan dengan syarat domain yang tepat, bukan menganggap setiap kurva tertutup berintegral nol. Periksa holomorfi di seluruh daerah yang diperlukan sebelum menerapkan teorema Cauchy.</p>

  <details>
  <summary><h3>A. Antiturunan memberi independensi lintasan</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan satu antiturunan pada domain memberi informasi global tentang semua lintasan yang menghubungkan kedua titik ujung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral turunan fungsi holomorf dari nilai fungsi di kedua ujung lintasan.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan rantai mengubah integral sepanjang lintasan menjadi perubahan nilai antiturunan. Karena itu, hasil integral tidak bergantung pada bentuk lintasan, selama kedua ujungnya tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika F′=f pada domain yang memuat lintasan γ dari a ke b, maka ∫γ f(z) dz=F(γ(b))−F(γ(a)); F disebut antiturunan f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan f=F′ di sepanjang lintasan, lalu bagi lintasan menjadi bagian mulus. Terapkan aturan rantai pada F∘γ dan jumlahkan perubahan nilai F di titik-titik ujungnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∫γ 3z² dz pada lintasan dari 1−i ke 2+i, dengan F(z)=z³. Langkah 1: periksa F′(z)=3z². Langkah 2: hitung (2+i)³=2+11i dan (1−i)³=−2−2i. Hasil akhir: integral bernilai 4+13i. Verifikasi: selisih nilai F di ujung sama dengan hasil integral untuk setiap lintasan yang sesuai. Latihan: gunakan F(z)=z² untuk titik ujung 1 dan 2+i.</p>

  <h4>Batas Cakupan</h4>
  <p>Antiturunan harus terdefinisi pada lingkungan lintasan. Hasil ini tidak menyatakan bahwa setiap fungsi holomorf pada domain memiliki antiturunan global.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memakai definisi integral lintasan dan menjadi alat untuk teorema Cauchy pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §5.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 4.</p>

  </details>

  <details>
  <summary><h3>B. Cauchy untuk kurva dan interior bebas singularitas</h3></summary>

  <p><strong>Catatan:</strong> Teorema Cauchy memiliki hipotesis pada seluruh daerah yang dibatasi kurva, bukan hanya pada titik-titik kurvanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat teorema Cauchy sebelum menyimpulkan bahwa integral pada kurva tertutup bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk kurva tertutup sederhana, periksa holomorfi fungsi pada kurva dan seluruh interiornya. Singularitas di interior menggagalkan penerapan teorema meskipun fungsi terdefinisi pada kurva.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika γ kurva tertutup sederhana dan f holomorf pada lingkungan kurva serta interiornya, teorema Cauchy menyatakan ∮γ f(z) dz=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orientasi dan interior kurva, lalu periksa apakah f holomorf pada seluruh daerah tersebut. Jika semua syarat terpenuhi, simpulkan integralnya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∮γ (z²+1) dz, dengan γ lingkaran |z−2|=3 berorientasi positif. Langkah 1: fungsi z²+1 holomorf di seluruh ℂ. Langkah 2: γ sederhana dan seluruh interiornya bebas singularitas. Hasil akhir: integral bernilai 0 menurut teorema Cauchy. Verifikasi: antiturunan z³/3+z memberi nilai sama di titik awal dan akhir kurva. Latihan: tentukan integral ∮|z−1|=2 eᶻ dz.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan ini berlaku untuk kurva tertutup sederhana yang cukup mulus. Kurva dengan singularitas pada lintasannya memerlukan pemeriksaan definisi integral tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini mendasari formula integral Cauchy pada Bab 16A dan menuntut pemeriksaan domain sebelum digunakan. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §5.3; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §2.1.</p>

  </details>

  <details>
  <summary><h3>C. Domain simply connected sebagai jalur aman</h3></summary>

  <p><strong>Catatan:</strong> Syarat topologis pada domain memungkinkan penggunaan teorema Cauchy tanpa memeriksa satu per satu interior setiap kurva tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan domain simply connected dari domain berlubang dan menjelaskan akibatnya bagi integral kontur.</p>

  <h4>Poin bahasan</h4>
  <p>Domain simply connected tidak memiliki lubang dalam arti setiap loop dapat dikontraksikan di dalam domain. Pada domain demikian, fungsi holomorf memiliki integral nol di sepanjang setiap loop tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain D⊂ℂ disebut simply connected jika setiap loop di D dapat dikontraksikan di D; jika f holomorf di D, maka ∮γ f(z) dz=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi domain tempat f holomorf, lalu tentukan apakah domain memiliki lubang. Jika domain simply connected, terapkan teorema Cauchy pada loop tertutup di dalamnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: uji ∮_γ dz/(z²+1) pada domain tak terhubung sederhana ℂ\{i,−i} sepanjang lingkaran γ:|z−i|=1 berlawanan arah jarum jam. Langkah 1: tuliskan 1/(z²+1)=[1/(z+i)]/(z−i), dengan g(z)=1/(z+i) holomorf pada cakram |z−i|≤1. Langkah 2: formula integral Cauchy memberi ∮_γ g(z)/(z−i) dz = 2πi·g(i) = 2πi/(2i) = π. Hasil akhir: integral bernilai π≠0 meski f holomorf di sepanjang γ. Verifikasi: kutub z=i terkurung di dalam γ sehingga domain tidak simply connected terhadap kontur. Latihan: hitung ∮_{|z|=3} dz/(z²+1) dan bandingkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi yang diperlukan dibatasi pada konsep loop dan lubang. Pembuktian umum melalui homotopi dan konstruksi antiturunan tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat domain ini menjelaskan hambatan membentuk Log global pada domain berlubang yang dibahas di Bab 9D. Sumber: Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.5; Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §5.4.</p>

  </details>

  <details>
  <summary><h3>D. Kontur yang melingkari singularitas</h3></summary>

  <p><strong>Catatan:</strong> Nilai integral tak nol dapat muncul ketika kontur melingkari singularitas. Keadaan ini tidak bertentangan dengan teorema Cauchy karena syarat holomorfi pada interior tidak terpenuhi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali singularitas di interior sebagai alasan teorema Cauchy tidak dapat diterapkan pada suatu kontur.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi dapat holomorf pada lingkungan kontur, tetapi gagal holomorf di titik interior. Integral kontur kemudian tidak harus nol, sehingga hipotesis teorema perlu diperiksa pada seluruh interior.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik z₀ adalah singularitas f jika f tidak holomorf di z₀; 1/z memiliki singularitas di 0, meskipun holomorf pada ℂ\{0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan singularitas fungsi, lalu tentukan apakah kontur atau interiornya memuat titik itu. Jika singularitas berada di interior, jangan simpulkan integral nol dari teorema Cauchy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∮|z|=2 dz/z dengan orientasi positif. Langkah 1: parametrisasikan z=2eⁱᵗ untuk 0≤t≤2π, sehingga dz=2ieⁱᵗdt. Langkah 2: substitusi memberi dz/z=i dt. Hasil akhir: integral bernilai 2πi. Verifikasi: 1/z tidak holomorf pada interior karena singular di z=0. Latihan: tentukan apakah teorema Cauchy berlaku untuk ∮|z−1|=1 dz/(z−3).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengidentifikasi kegagalan hipotesis dan menghitung contoh dasar. Klasifikasi singularitas serta evaluasi umum dengan residu dibahas kemudian.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjadi motivasi bagi teorema residu dan penghitungan integral pada Bab 19E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §5.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Deformasi dan pemotongan kontur sederhana</h3></summary>

  <p><strong>Catatan:</strong> Pemotongan daerah berlubang menghubungkan integral kontur luar dengan integral pada batas lubang. Orientasi dan pembatalan sisi tambahan harus ditangani secara cermat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembatalan sisi potongan ketika fungsi holomorf di daerah antara kontur.</p>

  <h4>Poin bahasan</h4>
  <p>Potongan membuat daerah berlubang menjadi daerah dengan batas yang dapat diperiksa. Sisi potongan muncul dengan arah berlawanan, sehingga integralnya saling meniadakan saat batas dijumlahkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daerah di antara kontur luar Γ dan kontur dalam γ tanpa singularitas, orientasi positif memberi ∮Γ f(z) dz−∮γ f(z) dz=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan fungsi holomorf pada daerah di antara kontur. Potong daerah agar batasnya sederhana, terapkan teorema Cauchy, lalu batalkan integral pada sisi potongan yang berlawanan arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: bandingkan integral f(z)=1/(z−1) pada Γ: |z|=3 dan γ: |z−1|=1/2, keduanya positif. Langkah 1: singularitas z=1 berada di dalam γ, bukan di daerah di antara kedua kontur. Langkah 2: pemotongan memberi ∮Γf dz=∮γf dz. Hasil akhir: keduanya bernilai 2πi. Verifikasi: parametrik γ=1+(1/2)eⁱᵗ juga menghasilkan dz/(z−1)=i dt. Latihan: jelaskan syarat agar kesamaan itu tetap berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Daerah sela harus bebas singularitas dan kontur tidak boleh menyeberangi pole. Pembahasan dibatasi pada pemotongan sederhana, bukan deformasi umum pada permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip pembatalan batas ini menyiapkan pembuktian operasional teorema residu pada Bab 19E. Sumber: Stein &amp; Shakarchi, <em>Complex Analysis</em>, §2.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Formula integral Cauchy dan turunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memperoleh nilai fungsi holomorf dan turunannya dari integral pada batas. Periksa selalu letak titik terhadap kurva, orientasi lintasan, serta holomorfi fungsi yang menjadi pembilang. Formula tidak berlaku jika titik singular berada pada lintasan atau jika hipotesis holomorfi di daerah yang diperlukan tidak terpenuhi.</p>

  <details>
  <summary><h3>A. Formula Cauchy untuk nilai fungsi</h3></summary>

  <p><strong>Catatan:</strong> Holomorfi diperiksa pada pembilang f, bukan pada keseluruhan integrand yang sengaja singular di a. Kurva harus tertutup, sederhana, berorientasi positif, dan mengelilingi titik a satu kali.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral kontur dengan satu faktor z−a menggunakan nilai fungsi di a.</p>

  <h4>Poin bahasan</h4>
  <p>Formula Cauchy menghubungkan integral pada batas dengan nilai fungsi di titik interior. Syaratnya mencakup holomorfi pada dan di dalam kurva, serta orientasi positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f holomorf di dalam dan pada γ positif, dengan a di interior, maka ∮γ f(z)/(z−a) dz=2πi f(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa f holomorf pada daerah yang dibatasi γ dan a berada di interiornya. Pastikan a tidak terletak pada lintasan, lalu substitusikan f(a) ke dalam formula Cauchy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung ∮|z|=2 (z³+2z)/z dz dengan arah positif. Langkah 1: Ambil f(z)=z³+2z; polinomial ini holomorf di seluruh ℂ. Langkah 2: Titik a=0 berada di dalam lingkaran dan f(0)=0, sehingga integralnya 2πi·0. Hasil akhir: 0. Verifikasi: Penyederhanaan integran memberi z²+2, yang integralnya pada lingkaran tertutup bernilai nol. Latihan: Hitung ∮|z|=3 (z²+5)/z dz.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula ini dibahas untuk kurva tertutup sederhana berorientasi positif; titik a harus di interior dan tidak pada γ.</p>

  <h4>Keterkaitan</h4>
  <p>Formula ini menerapkan teorema integral Cauchy dari Bab 15 dan menjadi dasar formula turunan pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §5.5; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>B. Formula untuk derivatif orde tinggi</h3></summary>

  <p><strong>Catatan:</strong> Pangkat penyebut n+1 menghasilkan turunan ke-n; misalnya, penyebut berpangkat empat berpasangan dengan turunan ketiga. Faktor n! pada penyebut rumus wajib diperhitungkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral dengan penyebut (z−a) berpangkat n+1 melalui turunan fungsi.</p>

  <h4>Poin bahasan</h4>
  <p>Formula turunan Cauchy memuat turunan ke-n dan faktor n!. Pangkat penyebut menentukan orde turunan, sedangkan nilai turunan dievaluasi di titik interior a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n≥0 bulat dan f holomorf, ∮γ f(z)/(z−a)^(n+1) dz=2πi f⁽ⁿ⁾(a)/n!, jika a di interior.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan n dengan mengurangi satu dari pangkat penyebut. Hitung f⁽ⁿ⁾(a), bagi hasilnya dengan n!, lalu kalikan dengan 2πi; periksa kembali syarat holomorfi dan orientasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung ∮|z|=1 e^z/z⁵ dz dengan arah positif. Langkah 1: Pangkat lima berarti n+1=5, jadi n=4 dan a=0. Langkah 2: Karena f⁽⁴⁾(z)=e^z, diperoleh f⁽⁴⁾(0)=1; formula memberi 2πi/4!. Hasil akhir: πi/12. Verifikasi: Koefisien z⁴ dalam deret e^z ialah 1/24, sehingga integralnya 2πi kali koefisien tersebut. Latihan: Tentukan ∮|z|=2 cos z/z³ dz.</p>

  <h4>Batas Cakupan</h4>
  <p>Orde n berupa bilangan bulat tak negatif, dan f harus holomorf pada kurva serta seluruh interiornya.</p>

  <h4>Keterkaitan</h4>
  <p>Formula ini berkaitan dengan koefisien deret Taylor pada Bab 17 dan memperluas formula nilai fungsi pada subbab A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §5.5; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Titik luar dan perubahan orientasi</h3></summary>

  <p><strong>Catatan:</strong> Letak titik dan arah lintasan menentukan apakah integral nol atau berubah tanda. Titik yang berada tepat pada kurva tidak memenuhi hipotesis formula, sehingga kasus itu harus dianalisis terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pengaruh posisi titik dan orientasi kurva terhadap nilai integral.</p>

  <h4>Poin bahasan</h4>
  <p>Jika singularitas berada di luar daerah kurva, integran dapat holomorf pada seluruh interior sehingga integralnya nol. Pembalikan orientasi mengubah tanda setiap integral kontur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a di luar γ, z↦1/(z−a) holomorf pada interior; lintasan searah jarum jam bernilai negatif dari lintasan positif yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan posisi a terhadap kurva dan pastikan a tidak terletak pada lintasan. Terapkan teorema Cauchy jika integran holomorf di interior, lalu balik tanda jika orientasi kurva negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Evaluasi ∮|z|=2 dz/(z−3) dengan arah positif. Langkah 1: Titik 3 berada di luar lingkaran berjari-jari 2. Langkah 2: Fungsi 1/(z−3) holomorf pada dan di dalam lintasan, maka teorema Cauchy memberi integral nol. Hasil akhir: 0. Verifikasi: Tidak ada singularitas di daerah yang dibatasi kurva. Latihan: Hitung ∮|z|=1 z dz dengan arah searah jarum jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus yang dibahas hanya mencakup titik di luar kurva atau perubahan orientasi; titik pada lintasan dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan lokasi ini melengkapi formula pada subbab A dan berguna saat memilih kontur pada Bab 22. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §5.3–§5.5; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Holomorfi dan turunan semua orde</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan turunan semua orde merupakan akibat penting dari formula integral Cauchy, bukan syarat tambahan dalam definisi holomorfi. Bedakan kesimpulan teorema ini dari asumsi regularitas yang mungkin dipakai dalam pembuktian lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa fungsi holomorf memiliki turunan kompleks dari setiap orde.</p>

  <h4>Poin bahasan</h4>
  <p>Representasi integral Cauchy dapat diturunkan terhadap titik interior berulang kali. Hasilnya menjamin keberadaan turunan kompleks semua orde tanpa mengasumsikannya sejak awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f holomorf pada daerah, maka untuk setiap n≥0, f⁽ⁿ⁾ ada dan bernilai sesuai formula turunan Cauchy pada cakram yang tercakup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih cakram tertutup di dalam daerah holomorfi dan tulis representasi integral Cauchy. Turunkan terhadap titik interior n kali, lalu gunakan formula turunan untuk memperoleh f⁽ⁿ⁾.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan turunan keempat f(z)=cos z di z=π/3. Langkah 1: Turunan berturut-turut ialah −sin z, −cos z, sin z, lalu cos z. Langkah 2: Substitusi π/3 menghasilkan cos(π/3)=1/2. Hasil akhir: f⁽⁴⁾(π/3)=1/2. Verifikasi: Turunan keempat kembali sama dengan fungsi asal, yang holomorf di seluruh ℂ. Latihan: Tentukan turunan ketiga sin z di z=π/6.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku di daerah tempat f holomorf; pembuktian rinci regularitas dan deret Taylor dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Keberadaan turunan semua orde menjadi landasan deret Taylor pada Bab 17 dan mengikuti formula pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §5.5; Stein &amp; Shakarchi, <em>Complex Analysis</em> (2003), §2.4.</p>

  </details>

  <details>
  <summary><h3>E. Rumus benar dengan hipotesis salah</h3></summary>

  <p><strong>Catatan:</strong> Mencocokkan satu faktor penyebut dengan formula Cauchy tidak membuktikan bahwa pembilang yang tersisa holomorf. Singularitas lain di interior harus diperiksa sebelum formula diterapkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kegagalan hipotesis formula Cauchy akibat singularitas interior yang tersisa.</p>

  <h4>Poin bahasan</h4>
  <p>Pembilang hasil pemisahan faktor mungkin tetap memiliki singularitas di dalam kontur. Periksa seluruh titik singular sebelum memilih formula Cauchy atau metode integral yang lebih sesuai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 1/[z(z−b)], menganggap f(z)=1/(z−b) pada bentuk f(z)/z tidak sah bila b berada di interior, sebab f tidak holomorf di b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi faktor yang hendak dicocokkan dengan formula. Periksa holomorfi fungsi sisanya pada seluruh interior; jika ada singularitas tambahan, uraikan menjadi pecahan parsial atau gunakan teorema residu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Evaluasi ∮|z|=2 dz/[z(z−1)] dengan arah positif. Langkah 1: Titik 0 dan 1 sama-sama berada di dalam, sehingga fungsi 1/(z−1) bukan pembilang holomorf untuk formula Cauchy pada titik 0. Langkah 2: Uraikan integran menjadi −1/z+1/(z−1); kedua integral masing-masing −2πi dan 2πi. Hasil akhir: 0. Verifikasi: Kedua kontribusi saling meniadakan. Latihan: Periksa apakah formula Cauchy nilai fungsi dapat langsung diterapkan pada ∮|z|=3 dz/[z(z−2)].</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyoroti pemeriksaan hipotesis dan pemisahan sederhana; klasifikasi singularitas serta perhitungan residu dibahas kemudian.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini mencegah penerapan keliru subbab A dan mengantar pada metode residu di Bab 19. Sumber: Stein &amp; Shakarchi, <em>Complex Analysis</em> (2003), §3.2–§3.3; Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §6.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Taylor dan Laurent pada daerahnya</h2></summary>

<p><strong>Catatan:</strong> Menempatkan pusat dan daerah konvergensi sebagai bagian tak terpisahkan dari jawaban seri.</p>

  <details>
  <summary><h3>A. Taylor lokal fungsi holomorf</h3></summary>

  <p><strong>Catatan:</strong> Istilah analitik sebagai seri kini dihubungkan dengan holomorfi kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun deret Taylor suatu fungsi holomorf dan menyatakan disk konvergensi yang dijamin.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi holomorf pada lingkungan pusat a memiliki representasi Taylor yang koefisiennya ditentukan oleh turunan di a. Jarak ke singularitas terdekat membatasi radius konvergensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f holomorf pada disk sekitar a, maka f(z)=Σₙ₌₀∞ f⁽ⁿ⁾(a)(z−a)ⁿ/n! di dalam disk konvergensinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pusat dan disk holomorfi, lalu hitung turunan f di pusat untuk memperoleh koefisien. Nyatakan radius sedikitnya sejauh disk itu dijamin bebas singularitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: kembangkan f(z)=1/(2−z) di pusat a=0. Langkah 1: tulis f(z)=½·1/(1−z/2). Langkah 2: gunakan deret geometri, sehingga f(z)=Σₙ₌₀∞ zⁿ/2ⁿ⁺¹ untuk |z|&lt;2. Hasil akhir: koefisien z³ adalah 1/16 dan radius konvergensinya 2. Verifikasi: singularitas terdekat berada di z=2 dan 1/2⁴=1/16. Latihan: tentukan tiga koefisien awal bagi 1/(3−z).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini membahas representasi Taylor fungsi holomorf kompleks, bukan deret formal atau semua fungsi halus bernilai real.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memakai konsep holomorfi sebelumnya dan menyiapkan kajian nol terisolasi pada Bab 18A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, edisi ke-3, §6.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien dan radius pada fungsi rasional</h3></summary>

  <p><strong>Catatan:</strong> Pusat yang berbeda dapat mengubah radius meskipun fungsi sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien deret fungsi rasional dan radius yang dibatasi singularitas terdekat.</p>

  <h4>Poin bahasan</h4>
  <p>Pemfaktoran penyebut menunjukkan letak pole yang tidak terhapus oleh pembilang. Setelah pusat dipilih, jarak ke pole terdekat menentukan radius deret Taylor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi rasional f, radius Taylor di a mencapai jarak dari a ke singularitas tak terhapus terdekat dalam ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan pembilang dan penyebut serta sederhanakan faktor bersama. Tulis ulang faktor tersisa sebagai deret geometri, lalu tentukan ketaksamaan konvergensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: kembangkan f(z)=1/(z−1) di pusat a=3. Langkah 1: tetapkan w=z−3, sehingga z−1=2+w. Langkah 2: tulis f(z)=½·1/(1+w/2)=½Σₙ₌₀∞(−w/2)ⁿ untuk |w|&lt;2. Hasil akhir: f(z)=½−w/4+w²/8−w³/16+…. Verifikasi: pole z=1 berjarak 2 dari pusat. Latihan: tentukan radius Taylor bagi 1/(z+4) di a=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Radius ditentukan oleh singularitas sesungguhnya setelah pencoretan faktor; deret di batas lingkaran tidak dikaji secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan deret geometri dan menyiapkan pemilihan annulus untuk deret Laurent. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, edisi ke-3, §6.2 dan §6.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Laurent dan bagian principal</h3></summary>

  <p><strong>Catatan:</strong> Suku negatif tidak berarti seri tidak sah, melainkan pusat mungkin singular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret Laurent dan memisahkan bagian principal pada annulus yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Deret Laurent memuat pangkat positif maupun negatif terhadap z−a dan berlaku pada suatu annulus. Suku berpangkat negatif membentuk bagian principal yang menggambarkan perilaku dekat pusat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada annulus r&lt;|z−a|&lt;R, f(z)=Σₖ₌₋∞∞cₖ(z−a)ᵏ; bagian principal ialah Σₖ₌₋∞⁻¹cₖ(z−a)ᵏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan annulus tempat fungsi holomorf, lalu ubah tiap faktor menjadi deret geometri yang konvergen di sana. Kelompokkan suku menurut pangkat dan nyatakan batas annulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: cari deret Laurent bagi f(z)=1/[z(z+2)] pada 0&lt;|z|&lt;2. Langkah 1: tulis f(z)=1/(2z)·1/(1+z/2). Langkah 2: kembangkan faktor kedua, sehingga f(z)=Σₙ₌₀∞(−1)ⁿzⁿ⁻¹/2ⁿ⁺¹. Hasil akhir: f(z)=1/(2z)−1/4+z/8−z²/16+…. Verifikasi: deret geometri konvergen saat |z/2|&lt;1. Latihan: cari bagian principal fungsi 1/[z²(z−3)].</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini menggunakan teorema Laurent pada annulus; pembuktian teorema dan klasifikasi singularitas dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian principal menjadi dasar klasifikasi singularitas pada Bab 18B–D dan perhitungan residu. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, edisi ke-3, §6.3; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.3.</p>

  </details>

  <details>
  <summary><h3>D. Satu fungsi dengan dua ekspansi berbeda</h3></summary>

  <p><strong>Catatan:</strong> Daerah konvergensi mengandung informasi yang hilang bila hanya koefisien dicetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ekspansi Laurent berbeda untuk fungsi yang sama berdasarkan annulus konvergensinya.</p>

  <h4>Poin bahasan</h4>
  <p>Pengembangan faktor rasional bergantung pada apakah rasio yang dipakai bermodulus kurang dari satu. Karena itu, annulus yang dipilih menentukan bentuk pangkat dan daerah berlakunya seri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(z)=1/[z(z−1)], singularitas di 0 dan 1 membagi bidang menjadi annulus 0&lt;|z|&lt;1 dan |z|&gt;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan f menjadi pecahan sederhana. Pada annulus dalam kembangkan menurut z, sedangkan pada annulus luar faktorkan pangkat z dan kembangkan menurut 1/z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: kembangkan f(z)=1/[z(z−1)] di sekitar nol untuk |z|&gt;1. Langkah 1: tulis f(z)=z⁻²/(1−1/z). Langkah 2: karena |1/z|&lt;1, gunakan deret geometri. Hasil akhir: f(z)=z⁻²+z⁻³+z⁻⁴+…. Verifikasi: suku pertama berorde z⁻², sesuai f(z) saat |z| besar. Latihan: cari ekspansi fungsi yang sama pada 0&lt;|z|&lt;1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi berlaku hanya pada annulus yang dinyatakan; seri pada dua annulus tidak boleh dipertukarkan tanpa pemeriksaan konvergensi.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan annulus ini diperlukan ketika deret Laurent dipakai menghitung residu pada Bab 19A. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, edisi ke-3, §6.3 dan §6.5; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Manipulasi seri dan validitas bersama</h3></summary>

  <p><strong>Catatan:</strong> Untuk satu koefisien tidak perlu menuliskan semua suku, tetapi domain tetap wajib.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan deret dan menghitung koefisien dengan tetap menjaga wilayah konvergensi bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan dan perkalian deret pangkat sah di wilayah konvergensi yang sesuai, khususnya pada irisan domain faktor. Koefisien hasil kali diperoleh melalui konvolusi koefisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f=Σaₙzⁿ dan g=Σbₙzⁿ, koefisien zᵐ pada fg ialah Σₖ₌₀ᵐaₖbₘ₋ₖ di domain konvergensi bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan irisan domain konvergensi semua faktor. Tentukan orde yang diperlukan, kalikan koefisien melalui konvolusi, lalu tulis suku sisa dengan domainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan koefisien z³ pada eᶻ/(1−z). Langkah 1: untuk |z|&lt;1, gunakan eᶻ=1+z+z²/2+z³/6+… dan (1−z)⁻¹=1+z+z²+z³+…. Langkah 2: jumlahkan hasil kali koefisien dengan indeks berjumlah 3. Hasil akhir: koefisien z³ ialah 1+1+½+1/6=8/3. Verifikasi: seluruh faktor konvergen pada |z|&lt;1. Latihan: hitung koefisien z² pada eᶻ/(1+z).</p>

  <h4>Batas Cakupan</h4>
  <p>Perkalian dibenarkan pada domain konvergensi bersama; penaksiran galat dan perilaku tepat pada batas domain tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Konvolusi ini membantu memperoleh koefisien Laurent untuk perhitungan residu pada Bab 19D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, edisi ke-3, §6.1 dan §6.3; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Nol dan singularitas terisolasi</h2></summary>

<p><strong>Catatan:</strong> Mengklasifikasi perilaku lokal dengan syarat domain terhubung dan ekspansi pada disk berlubang.</p>

  <details>
  <summary><h3>A. Orde nol dan keterisolasian</h3></summary>

  <p><strong>Catatan:</strong> Orde nol ditentukan oleh suku Taylor pertama yang koefisiennya tidak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde nol fungsi holomorf dan menjelaskan keterisolasian nolnya.</p>

  <h4>Poin bahasan</h4>
  <p>Orde nol di a ditentukan oleh pangkat terkecil dengan koefisien Taylor tak nol. Pada domain terhubung, nol fungsi holomorf tak identik nol bersifat terisolasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nol a berorde m jika f(z)=(z-a)ᵐ g(z), dengan m≥1, g holomorf, dan g(a)≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan f dalam deret Taylor di a, lalu cari indeks pertama m dengan f⁽ᵐ⁾(a)≠0. Faktorkan (z-a)ᵐ dan gunakan kontinuitas g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan orde nol f(z)=(z-2)³(eᶻ+1) di z=2. Langkah 1: tulis f(z)=(z-2)³g(z), dengan g(z)=eᶻ+1. Langkah 2: hitung g(2)=e²+1≠0. Hasil akhir: z=2 adalah nol berorde 3. Verifikasi: faktor g tetap tak nol di lingkungan cukup kecil sekitar 2. Latihan: tentukan orde nol z²(z+4) di 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil keterisolasian berlaku untuk fungsi holomorf tak identik nol pada domain terhubung, bukan fungsi identik nol.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep orde nol menjadi dasar klasifikasi quotient pada subbab E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §6.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Singularitas removable dan perluasan</h3></summary>

  <p><strong>Catatan:</strong> Kemungkinan perluasan tidak berarti fungsi semula telah terdefinisi di pusat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali singularitas removable dan menetapkan nilai perluasan holomorf.</p>

  <h4>Poin bahasan</h4>
  <p>Singularitas removable terjadi bila fungsi pada disk berlubang memiliki limit berhingga di pusat. Nilai limit itu menghasilkan perluasan holomorf yang unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f holomorf pada 0&lt;|z-a|&lt;r dan lim<sub>z→a</sub>f(z)=L∈ℂ, singularitas a removable.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit di pusat atau periksa deret Laurent. Jika principal part kosong, tetapkan nilai fungsi di pusat sama dengan limit untuk memperoleh perluasan holomorf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: perluas f(z)=(eᶻ-1)/z di z=0. Langkah 1: untuk z≠0, gunakan eᶻ=1+z+z²/2+⋯. Langkah 2: bagi deret dengan z, sehingga f(z)=1+z/2+z²/6+⋯. Hasil akhir: definisikan f(0)=1. Verifikasi: deret yang diperoleh konvergen di sekitar 0 dan memberi fungsi holomorf. Latihan: cari nilai perluasan (cos z-1)/z² di 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas singularitas terisolasi dengan limit berhingga; klasifikasi pole dan singularitas esensial dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan removable melengkapi analisis orde nol dan mendahului perhitungan residu. Sumber: Zill &amp; Shanahan, §6.4; Brown &amp; Churchill, Bab 6.</p>

  </details>

  <details>
  <summary><h3>C. Pole berorde hingga</h3></summary>

  <p><strong>Catatan:</strong> Orde pole ditentukan setelah pembatalan semua faktor yang mungkin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde pole dari faktorisasi lokal atau suku utama deret Laurent.</p>

  <h4>Poin bahasan</h4>
  <p>Pole berorde hingga memiliki sejumlah terbatas pangkat negatif dalam deret Laurent. Orde pole adalah besar pangkat negatif paling besar dengan koefisien tak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a pole berorde m≥1 jika f(z)=(z-a)⁻ᵐg(z), dengan g holomorf dan g(a)≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan fungsi di sekitar a, batalkan faktor yang sama, lalu periksa faktor holomorf tersisa di pusat. Pangkat penyebut tersisa menentukan orde pole.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan pole f(z)=(z+1)/(z-i)³ di z=i. Langkah 1: tulis f(z)=(z-i)⁻³(z+1). Langkah 2: nilai faktor holomorf di pusat ialah i+1≠0. Hasil akhir: i pole berorde 3. Verifikasi: pembilang tidak mempunyai faktor z-i, sehingga tidak ada pembatalan yang menurunkan orde. Latihan: tentukan orde pole 1/(z+2)⁴ di -2.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pole berorde positif hingga yang dibahas; rumus residu untuk pole berorde tinggi tidak diturunkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Orde pole menentukan metode residu yang digunakan pada pembahasan integrasi kontur. Sumber: Zill &amp; Shanahan, §6.4; Brown &amp; Churchill, Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Singularitas esensial</h3></summary>

  <p><strong>Catatan:</strong> Singularitas esensial dibedakan dari pole melalui banyaknya suku negatif nonnol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi singularitas esensial melalui deret Laurent di pusat.</p>

  <h4>Poin bahasan</h4>
  <p>Singularitas esensial memiliki tak hingga banyak suku pangkat negatif tak nol pada deret Laurent. Karena itu, singularitas tersebut bukan removable maupun pole.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Singularitas terisolasi a esensial jika principal part deret Laurent f(z)=Σ<sub>n=-∞</sub><sup>∞</sup>cₙ(z-a)ⁿ tak berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan fungsi pada annulus berlubang di sekitar a. Periksa koefisien pangkat negatif; jika tak hingga banyak yang tak nol, klasifikasikan a sebagai singularitas esensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: klasifikasikan singularitas f(z)=e²⁄ᶻ di 0. Langkah 1: gunakan deret eksponensial untuk memperoleh e²⁄ᶻ=Σ<sub>n=0</sub><sup>∞</sup>2ⁿ z⁻ⁿ/n!. Langkah 2: setiap koefisien 2ⁿ/n! tak nol. Hasil akhir: 0 esensial. Verifikasi: deret memuat tak hingga pangkat negatif, bukan principal part berhingga. Latihan: klasifikasikan singularitas e¹⁄ᶻ² di 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya klasifikasi deret Laurent; teorema Picard dan perilaku nilai fungsi di sekitar singularitas tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Klasifikasi ini melengkapi removable dan pole serta membantu menafsirkan residu. Sumber: Zill &amp; Shanahan, §6.3–§6.4; Brown &amp; Churchill, Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Orde quotient dan branch point yang bukan pole</h3></summary>

  <p><strong>Catatan:</strong> Titik branch point tidak otomatis merupakan singularitas terisolasi jenis pole.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung orde quotient dan membedakan pole dari titik cabang logaritma.</p>

  <h4>Poin bahasan</h4>
  <p>Orde nol pembilang dan penyebut menentukan perilaku quotient setelah faktor bersama dibatalkan. Klasifikasi singularitas terisolasi mensyaratkan fungsi tunggal pada seluruh disk berlubang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f,g berorde m,n di a, maka f/g berorde m-n setelah faktor holomorf tak nol dipisahkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orde pembilang dan penyebut secara terpisah, lalu kurangi orde penyebut dari orde pembilang. Periksa bahwa quotient tunggal dan holomorf pada disk berlubang penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: klasifikasikan f(z)=(1-cos z)/z² di 0. Langkah 1: deret Taylor memberi 1-cos z=z²/2-z⁴/24+⋯. Langkah 2: bagi dengan z², sehingga f(z)=1/2-z²/24+⋯. Hasil akhir: singularitas removable dengan perluasan f(0)=1/2. Verifikasi: orde pembilang dan penyebut sama-sama 2. Latihan: tentukan perluasan z⁴/z² di 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Logaritma kompleks tidak holomorf tunggal pada disk berlubang penuh sekitar 0, sehingga titik cabangnya tidak diklasifikasikan sebagai pole terisolasi.</p>

  <h4>Keterkaitan</h4>
  <p>Orde quotient memakai hasil subbab A, sedangkan syarat ketunggalan berkaitan dengan cabang logaritma. Sumber: Zill &amp; Shanahan, §4.1 dan §6.4; Stein &amp; Shakarchi, §3.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Residu dan evaluasi kontur</h2></summary>

<p><strong>Catatan:</strong> Residu mengubah informasi deret lokal menjadi nilai integral kontur, dengan syarat analitik, singularitas, dan orientasi kurva diperiksa secara cermat.</p>

  <details>
  <summary><h3>A. Residu sebagai satu koefisien lokal</h3></summary>

  <p><strong>Catatan:</strong> Residu nol tidak membuktikan bahwa fungsi holomorf di pusat; singularitas esensial pun dapat memiliki residu nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan residu dari koefisien pangkat −1 pada deret Laurent di sekitar singularitas.</p>

  <h4>Poin bahasan</h4>
  <p>Deret Laurent berlaku pada suatu anulus berlubang di sekitar titik singular. Residu adalah satu koefisien khusus, bukan ukuran orde atau jenis singularitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f(z)=Σcₙ(z−a)ⁿ pada 0&lt;|z−a|&lt;r, maka Res(f,a)=c₋₁, dengan a singularitas terisolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan deret Laurent yang berlaku dekat a. Identifikasi suku berpangkat −1, lalu catat koefisiennya sebagai residu tanpa menyimpulkan jenis singularitas hanya dari nilainya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan Res(f,0) untuk f(z)=sin z/z². Langkah 1: gunakan deret sin z=z−z³/3!+z⁵/5!−⋯. Langkah 2: bagi dengan z² sehingga f(z)=1/z−z/3!+z³/5!−⋯. Hasil akhir: koefisien z⁻¹ adalah 1, jadi Res(f,0)=1. Verifikasi: integral pada lingkaran kecil berorientasi positif bernilai 2πi. Latihan: tentukan Res((cos z−1)/z³,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada singularitas terisolasi dan deret Laurent yang berlaku pada anulus sekitar pusat.</p>

  <h4>Keterkaitan</h4>
  <p>Residu merangkum bagian utama deret Laurent dari Bab 17D dan menjadi masukan teorema residu pada Subbab 19E. Sumber: Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §6.3 dan §6.5; James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Pole sederhana dan rumus quotient</h3></summary>

  <p><strong>Catatan:</strong> Rumus pole sederhana tidak berlaku jika penyebut memiliki akar berulang atau singularitasnya dapat dihilangkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung residu pole sederhana pada fungsi hasil bagi dengan memeriksa penyebutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus quotient menyederhanakan perhitungan residu pada akar sederhana penyebut. Pemeriksaan nilai pembilang dan turunan penyebut memastikan syarat penggunaannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f=p/q, jika p,q holomorf dekat a, q(a)=0 dan q′(a)≠0, maka Res(f,a)=p(a)/q′(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan q memiliki akar sederhana di a dan p(a)≠0. Hitung p(a) serta q′(a), lalu bagi kedua nilai untuk memperoleh residu pole sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan residu f(z)=(2z+1)/(z²−1) di a=1. Langkah 1: ambil p(z)=2z+1 dan q(z)=z²−1; q(1)=0 serta q′(1)=2. Langkah 2: hitung p(1)=3 dan gunakan rumus quotient. Hasil akhir: Res(f,1)=3/2. Verifikasi: setelah faktor z−1 dicoret dalam limit (z−1)f(z), nilainya juga 3/2. Latihan: tentukan residu f(z)=(z+4)/(z²−4) di a=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk pembilang dan penyebut holomorf di a, dengan akar sederhana penyebut dan pembilang tak nol di sana.</p>

  <h4>Keterkaitan</h4>
  <p>Jika akar penyebut berulang, gunakan regularisasi dan turunan pada subbab C. Sumber: Zill &amp; Shanahan, §6.4; Brown &amp; Churchill, Bab 6.</p>

  </details>

  <details>
  <summary><h3>C. Residu pole tinggi dari Taylor faktor regular</h3></summary>

  <p><strong>Catatan:</strong> Derivatif yang dipakai bergantung pada orde pole, sehingga orde harus ditentukan sebelum menerapkan rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung residu pole berorde m melalui turunan faktor yang telah dibuat holomorf.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor regular diperoleh dengan mengalikan fungsi oleh pangkat yang meniadakan pole. Koefisien Taylor yang sesuai lalu memberi residu secara langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f memiliki pole berorde m di a dan g(z)=(z−a)ᵐf(z) holomorf, maka Res(f,a)=g⁽ᵐ⁻¹⁾(a)/(m−1)!.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orde pole m dan bentuk g(z)=(z−a)ᵐf(z). Pastikan g holomorf di a, lalu hitung turunan ke-(m−1) dan bagi dengan (m−1)!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tentukan residu f(z)=e²ᶻ/(z−1)³ di a=1. Langkah 1: orde pole m=3 dan faktor regularnya g(z)=e²ᶻ. Langkah 2: g″(z)=4e²ᶻ, sehingga g″(1)/2!=4e²/2. Hasil akhir: Res(f,1)=2e². Verifikasi: koefisien (z−1)² pada deret Taylor e²ᶻ di sekitar 1 adalah 2e², tepat menjadi koefisien pangkat −1 setelah dibagi (z−1)³. Latihan: hitung Res(eᶻ/(z+2)⁴,−2).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus mensyaratkan orde pole m diketahui dengan benar dan faktor regular g holomorf di pusat a.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus turunan Cauchy membantu memahami koefisien Taylor yang digunakan dalam perhitungan ini. Sumber: Zill &amp; Shanahan, §6.4–§6.5; Brown &amp; Churchill, Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi contoh residu melalui dua rute</h3></summary>

  <p><strong>Catatan:</strong> Contoh yang dikutip tetap perlu dihitung ulang; kesalahan angka tidak membatalkan metode yang benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa residu dari koefisien deret dengan identitas dan perkalian seri.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas fungsi dapat mengubah perkalian menjadi satu eksponensial. Perkalian deret secara terpisah menjadi pemeriksaan mandiri atas koefisien yang dicari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Res(f,0) adalah koefisien z⁻¹; untuk f(z)=sinh z·eᶻ/z⁵, koefisien itu ialah koefisien z⁴ dari sinh z·eᶻ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan pembilang dengan identitas yang lebih sederhana, lalu ambil koefisien pangkat yang diperlukan. Ulangi dengan deret faktor untuk memeriksa hasil secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung Res(sinh z·eᶻ/z⁵,0). Langkah 1: gunakan sinh z·eᶻ=(e²ᶻ−1)/2; koefisien z⁴ pada pembilang adalah (2⁴/4!)/2=1/3. Langkah 2: dari hasil kali seri, koefisien itu berasal dari (z·z³/3!)+(z³/3!·z), yaitu 1/6+1/6. Hasil akhir: residu 1/3. Verifikasi: kedua cara memberi koefisien z⁴ yang sama. Latihan: tentukan Res((cosh z−1)eᶻ/z⁴,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dibatasi pada identitas dan deret pangkat yang konvergen di sekitar pusat; tidak membahas residu di tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan manipulasi deret sebelum penggunaan teorema residu pada subbab E. Sumber: Zill &amp; Shanahan, §6.2–§6.3; Brown &amp; Churchill, Bab 5–Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Teorema residu untuk kurva sederhana</h3></summary>

  <p><strong>Catatan:</strong> Kurva harus berorientasi positif dan tidak melewati singularitas; residu yang dijumlahkan hanya milik bagian dalamnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral kontur dengan menjumlahkan residu singularitas interior kurva.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema residu menghubungkan integral pada kurva tertutup dengan residu di bagian dalamnya. Orientasi positif dan lokasi setiap singularitas menentukan penggunaan rumus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk γ tertutup berorientasi positif, tanpa singularitas pada γ, berlaku ∮γ f(z) dz=2πi Σ Res(f,aⱼ) bagi singularitas interior terisolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan f holomorf di sekitar kurva kecuali singularitas terisolasi di dalamnya. Daftar residu interior, jumlahkan, lalu kalikan hasilnya dengan 2πi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∮|z|=1 dz/[z(z−2)] dengan orientasi positif. Langkah 1: singularitas z=0 berada di dalam lingkaran, sedangkan z=2 berada di luar. Langkah 2: Res(f,0)=lim z→0 z/[z(z−2)]=−1/2. Hasil akhir: integral=2πi(−1/2)=−πi. Verifikasi: pada lingkaran, 1/[z(z−2)]=−Σₙ₌₀∞zⁿ⁻¹/2ⁿ⁺¹; hanya suku z⁻¹ berintegral tak nol. Latihan: hitung ∮|z|=1 dz/[z(z−3)].</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema digunakan untuk kurva tertutup sederhana berorientasi positif yang tidak memuat singularitas pada lintasannya.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini menggabungkan residu lokal pada subbab A–D menjadi evaluasi integral kontur. Sumber: Zill &amp; Shanahan, §6.5; Stein &amp; Shakarchi, §3.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Transformasi Möbius sebagai pecahan linear</h2></summary>

<p><strong>Catatan:</strong> Menempatkan Möbius sebagai keluarga peta khusus Buku 10, bukan transformasi linear ruang vektor Buku 09.</p>

  <details>
  <summary><h3>A. Definisi Möbius dan determinan koefisien</h3></summary>

  <p><strong>Catatan:</strong> Kasus penyebut identik nol bahkan bukan fungsi pecahan finite yang sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji syarat determinan dan menentukan domain hingga suatu transformasi Möbius.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi Möbius ditentukan oleh empat koefisien kompleks dan penyebut yang tidak nol pada domainnya. Determinan koefisien membedakan peta Möbius yang sah dari bentuk pecahan yang degenerat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a,b,c,d∈ℂ, T(z)=(az+b)/(cz+d) adalah Möbius jika Δ=ad−bc≠0; domain hingga mengecualikan cz+d=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi a,b,c,d, lalu hitung Δ=ad−bc. Jika Δ≠0, cari akar cz+d=0 dan keluarkan titik itu dari domain hingga; jika c=0, penyebut konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(z)=(2z+3)/(z−1) dengan a=2, b=3, c=1, d=−1. Langkah 1: hitung Δ=2(−1)−3(1)=−5. Langkah 2: penyebut nol saat z=1, sehingga domain hingga ialah ℂ\{1}. Hasil akhir: T adalah Möbius pada domain tersebut. Verifikasi: Δ≠0 dan penyebut tidak nol untuk z≠1. Latihan: tentukan Δ dan domain (z+4)/(2z−3).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memeriksa bentuk, determinan, dan domain hingga; sifat citra serta perilaku di tak hingga dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat determinan menjadi dasar pembahasan pole dan bidang diperluas pada subbab B. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Pole, infinity dan bidang diperluas</h3></summary>

  <p><strong>Catatan:</strong> Titik yang hilang pada citra finite dipulihkan ketika domain diperluas dinyatakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai transformasi Möbius pada pole dan di titik tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Bidang kompleks diperluas ℂ∪{∞} menambahkan satu titik untuk melengkapi perilaku peta pada pole. Untuk c≠0, pole dan citra ∞ ditentukan langsung dari koefisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℂ∪{∞}, jika c≠0 maka T(−d/c)=∞ dan T(∞)=a/c; jika c=0, T(∞)=∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dahulu apakah c nol. Jika tidak, cari pole −d/c dan hitung limit T(z) saat z menuju ∞; jika c=0, nilai di ∞ adalah ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(z)=(z−2)/(3z+6). Langkah 1: 3z+6=0 memberi pole z=−2, sehingga T(−2)=∞ pada bidang diperluas. Langkah 2: bandingkan koefisien tertinggi untuk memperoleh lim T(z)=1/3 saat z→∞. Hasil akhir: T(−2)=∞ dan T(∞)=1/3. Verifikasi: substitusi z=−2 membuat penyebut nol, sedangkan rasio koefisien z ialah 1/3. Latihan: tentukan pole dan T(∞) untuk (4z+1)/(2z−5).</p>

  <h4>Batas Cakupan</h4>
  <p>Tak hingga diperlakukan sebagai titik bidang diperluas, bukan bilangan kompleks biasa yang dapat dipakai dalam operasi aritmetika sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai pada pole dan ∞ membantu menelaah citra garis dan lingkaran pada subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §7.2; James Ward Brown &amp; Ruel V. Churchill, <em>Complex Variables and Applications</em>, edisi ke-9 (2014), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Koefisien sampai faktor skalar</h3></summary>

  <p><strong>Catatan:</strong> Informasi peta tidak mengunci satu representasi koefisien numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa perkalian semua koefisien oleh skalar tak nol tidak mengubah peta.</p>

  <h4>Poin bahasan</h4>
  <p>Koefisien suatu peta Möbius bukan representasi numerik tunggal karena pembilang dan penyebut dapat dikalikan skalar sama. Matriks koefisien tetap harus memiliki determinan tak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks A=(a b; c d) mewakili T(z)=(az+b)/(cz+d); untuk r∈ℂ, r≠0, matriks rA mewakili peta yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan keempat koefisien dengan r≠0. Faktorkan r dari pembilang dan penyebut, lalu batalkan pada titik dengan penyebut tak nol dan bandingkan nilai di bidang diperluas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: A=(1 2; 3 4) memberi T(z)=(z+2)/(3z+4). Langkah 1: kalikan A dengan 5, sehingga 5A=(5 10; 15 20). Langkah 2: bentuk pecahannya (5z+10)/(15z+20), lalu bagi pembilang dan penyebut dengan 5. Hasil akhir: kedua matriks memberi T(z) yang sama. Verifikasi: det A=−2 dan det(5A)=−50, keduanya tak nol. Latihan: tunjukkan bahwa A dan (−2)A memberi peta sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan peta ini mensyaratkan skalar tak nol; pembahasan tidak menyamakan matriksnya secara literal ataupun mencakup matriks singular.</p>

  <h4>Keterkaitan</h4>
  <p>Kebebasan faktor skalar mendukung perhitungan invers dan komposisi pada Bab 21. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 9.</p>

  </details>

  <details>
  <summary><h3>D. Turunan Möbius dan konformal lokal</h3></summary>

  <p><strong>Catatan:</strong> Konformal memerlukan derivatif nonnol; z² di 0 menunjukkan mengapa syarat itu penting.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan Möbius dan menjelaskan mengapa peta konformal di titik reguler.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan hasil bagi memberikan rumus turunan yang melibatkan determinan koefisien. Karena determinan tidak nol, turunan tidak lenyap di titik hingga yang bukan pole.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T(z)=(az+b)/(cz+d), berlaku T′(z)=(ad−bc)/(cz+d)² pada titik hingga dengan cz+d≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan hasil bagi pada pembilang dan penyebut. Satukan suku pembilang hingga tersisa ad−bc, lalu gunakan Δ≠0 dan cz+d≠0 untuk menyimpulkan T′(z)≠0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(z)=(2z+1)/(z+3). Langkah 1: a=2, b=1, c=1, d=3, sehingga Δ=6−1=5. Langkah 2: T′(z)=5/(z+3)²; pada z=0 diperoleh T′(0)=5/9. Hasil akhir: turunan di 0 tidak nol. Verifikasi: penyebut di 0 ialah 3 dan substitusi ke rumus memberi 5/9. Latihan: hitung T′(1) untuk T(z)=(3z−2)/(2z+1).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku pada titik hingga bukan pole; analisis konformal di tak hingga memerlukan koordinat lokal bidang diperluas.</p>

  <h4>Keterkaitan</h4>
  <p>Turunan tak nol menjelaskan sifat sudut lokal dan menghubungkan peta ini dengan analisis kompleks. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §3.2 dan §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Pecahan linear bukan linearitas vektor</h3></summary>

  <p><strong>Catatan:</strong> Nama pecahan linear menunjuk bentuk numerator/denominator, bukan aksioma ruang vektor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bentuk pecahan linear Möbius dari peta linear pada ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Kata linear pada nama pecahan linear merujuk pada derajat pembilang dan penyebut, bukan pelestarian operasi vektor. Peta linear kompleks harus mempertahankan penjumlahan dan perkalian skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta L:ℂ→ℂ linear kompleks memenuhi L(z+w)=L(z)+L(w) dan L(αz)=αL(z); akibatnya L(0)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung T(0) untuk menguji syarat perlu L(0)=0. Jika nilainya bukan nol, T tidak linear; jika nol, uji pula penjumlahan dan perkalian skalar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(z)=(2z+3)/(z+4), dengan domain hingga ℂ\{−4}. Langkah 1: substitusikan z=0, sehingga T(0)=3/4. Langkah 2: bandingkan dengan syarat setiap peta linear L memenuhi L(0)=0. Hasil akhir: T bukan peta linear pada ℂ. Verifikasi: 3/4≠0, sehingga syarat perlu gagal tanpa perlu menguji penjumlahan. Latihan: gunakan uji yang sama untuk S(z)=(z−1)/(z+2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membedakan istilah dan menguji linearitas; klasifikasi lengkap semua peta Möbius yang kebetulan linear tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ini menghindari kekeliruan saat membandingkan Möbius dengan transformasi linear Buku 09. Sumber: Zill &amp; Shanahan, <em>Complex Analysis</em>, §1.1 dan §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Komposisi, tiga titik, dan citra domain Möbius</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan aljabar matriks untuk menyusun peta Möbius dan memeriksa citra domain serta batasnya. Semua perhitungan dilakukan pada bidang kompleks diperluas apabila peta melibatkan titik tak hingga.</p>

  <details>
  <summary><h3>A. Komposisi sesuai produk matriks</h3></summary>

  <p><strong>Catatan:</strong> Ukuran matriks selalu cocok, tetapi urutan perkalian harus mengikuti urutan peta yang diterapkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung komposisi dua peta Möbius dengan urutan matriks yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks koefisien mengodekan pembilang dan penyebut suatu peta Möbius. Perkalian matriks menentukan komposisi, dengan peta yang diterapkan lebih dahulu berada di sebelah kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A=[[a,b],[c,d]], T_A(z)=(az+b)/(cz+d); jika det A≠0, maka T_A∘T_B=T_AB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan matriks peta dalam urutan komposisi yang diminta. Kalikan matriks dari kanan ke kiri, lalu baca baris pertama dan kedua sebagai koefisien pembilang dan penyebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan T(z)=2z+1 dan S(z)=1/(z−3); tentukan T∘S. Langkah 1: A=[[2,1],[0,1]] dan B=[[0,1],[1,−3]]. Langkah 2: AB=[[1,−1],[1,−3]], sehingga (T∘S)(z)=(z−1)/(z−3). Hasil akhir: (z−1)/(z−3). Verifikasi: 2/(z−3)+1=(z−1)/(z−3). Latihan: tentukan matriks dan rumus S∘T.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas komposisi peta Möbius melalui matriks koefisien, bukan komposisi fungsi analitik umum.</p>

  <h4>Keterkaitan</h4>
  <p>Komposisi ini memakai aljabar matriks dan menyiapkan pencarian peta tiga titik pada Subbab C. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Invers Möbius dari matriks koefisien</h3></summary>

  <p><strong>Catatan:</strong> Invers peta diperoleh dengan membalik hubungan antara masukan dan keluaran, bukan dengan membalik setiap entri matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rumus invers peta Möbius dan mengenali titik khususnya.</p>

  <h4>Poin bahasan</h4>
  <p>Invers peta ditentukan oleh matriks invers hingga faktor skalar tak nol. Penyebut invers yang nol menandai titik yang dipetakan ke ∞ pada bidang kompleks diperluas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika T(z)=(az+b)/(cz+d) dan Δ=ad−bc≠0, maka T⁻¹(w)=(dw−b)/(a−cw).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan w=T(z), lalu selesaikan persamaan itu terhadap z. Sederhanakan hasilnya menjadi peta Möbius dan periksa komposisi T⁻¹∘T serta T∘T⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan invers T(z)=(3z+2)/(z+4). Langkah 1: Dari w=(3z+2)/(z+4), diperoleh wz+4w=3z+2. Langkah 2: Maka (w−3)z=2−4w, sehingga z=(4w−2)/(3−w). Hasil akhir: T⁻¹(w)=(4w−2)/(3−w). Verifikasi: substitusi rumus invers ke T menghasilkan w. Latihan: tentukan invers (z−5)/(2z+1).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk Δ≠0; pembahasan menafsirkan kutub dan nilai ∞, tanpa mengulas klasifikasi umum transformasi.</p>

  <h4>Keterkaitan</h4>
  <p>Invers ini digunakan untuk menyusun peta dari tiga pasangan titik pada Subbab C. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan peta dari tiga pasangan titik</h3></summary>

  <p><strong>Catatan:</strong> Setelah membangun peta, periksa ketiga pasangan yang diberikan; pencocokan dua pasangan saja tidak cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun peta Möbius yang mengirim tiga titik berbeda ke tiga titik tujuan.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga titik berbeda menentukan satu peta Möbius secara tunggal pada bidang kompleks diperluas. Normalisasi setiap tripel ke 0, 1, dan ∞ memudahkan penyusunan peta yang memenuhi pasangan bersesuaian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z₁,z₂,z₃ berbeda, N(z)=((z−z₁)(z₂−z₃))/((z−z₃)(z₂−z₁)) mengirim z₁,z₂,z₃ ke 0,1,∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun normalisasi N untuk tripel asal dan M untuk tripel tujuan. Karena keduanya mengirim titik bersesuaian ke 0, 1, ∞, peta yang dicari ialah M⁻¹∘N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: cari peta yang mengirim 0, 1, 2 berturut-turut ke 1, 0, ∞. Langkah 1: normalisasi asalnya ialah N(z)=z/(2−z) yang mengirim 0, 1, 2 ke 0, 1, ∞. Langkah 2: normalisasi tujuan ialah M(w)=1−w, sebab 1, 0, ∞ dikirim ke 0, 1, ∞ (dengan M⁻¹(u)=1−u). Hasil akhir: T=M⁻¹∘N=1−z/(2−z)=(2−2z)/(2−z). Verifikasi: T(0)=1, T(1)=0, dan T(2)=∞. Latihan: bangun peta yang mengirim −1, 0, 1 ke 0, 1, ∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketiga titik pada setiap tripel harus berbeda; kasus yang melibatkan ∞ ditangani dengan rumus limit atau bentuk homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan invers pada Subbab B dan menyediakan alat untuk menelaah citra domain. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 9.</p>

  </details>

  <details>
  <summary><h3>D. Garis dan lingkaran sebagai citra yang diperiksa</h3></summary>

  <p><strong>Catatan:</strong> Garis dapat berubah menjadi lingkaran dan lingkaran dapat berubah menjadi garis; keduanya dipahami sebagai lingkaran tergeneralisasi pada bidang diperluas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa persamaan citra garis atau lingkaran melalui substitusi invers.</p>

  <h4>Poin bahasan</h4>
  <p>Peta Möbius mengirim garis atau lingkaran ke garis atau lingkaran pada bidang kompleks diperluas. Persamaan citra diperoleh dengan memasukkan peta invers dan memeriksa kutub serta titik ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis atau lingkaran tergeneralisasi memiliki persamaan α|z|²+βz+β̄z̄+γ=0, dengan α,γ∈ℝ dan β∈ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan persamaan kurva asal dan rumus invers peta. Substitusikan invers ke persamaan tersebut, sederhanakan, lalu periksa kutub dan apakah ∞ termasuk citra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Petakan garis Re z=1 oleh w=1/z. Langkah 1: Gunakan z=1/w dan tulis Re(1/w)=1. Langkah 2: Untuk w=u+iv, Re(1/w)=u/(u²+v²), sehingga u=u²+v². Hasil akhir: (u−1/2)²+v²=1/4. Verifikasi: z=1 memberi w=1 pada lingkaran, sedangkan z=1+i memberi w=(1−i)/2. Latihan: tentukan citra Re z=−1 oleh w=1/z.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada substitusi persamaan dan pemeriksaan titik khusus, bukan pembuktian teorema pemetaan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan citra kurva mendukung analisis batas domain pada Subbab E. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Cayley dari setengah-bidang atas ke disk</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan satu titik hanya menunjukkan lokasi satu citra; pemetaan seluruh interior memerlukan pembuktian ketaksamaan dan penggunaan invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan citra setengah-bidang atas dan menjelaskan bagian batas yang tidak tercapai.</p>

  <h4>Poin bahasan</h4>
  <p>Peta Cayley mengirim setengah-bidang atas ke disk satuan terbuka. Perbandingan kuadrat modulus membuktikan inklusi, sedangkan invers membuktikan bahwa setiap titik disk tercapai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta Cayley C(z)=(z−i)/(z+i); untuk z=x+iy, |C(z)|²=(x²+(y−1)²)/(x²+(y+1)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis z=x+iy dengan y&gt;0 dan bandingkan kuadrat modulus pembilang serta penyebut. Gunakan invers C⁻¹(w)=i(1+w)/(1−w) untuk membuktikan bahwa seluruh disk tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan citra z=2i dan titik batas z=0. Langkah 1: C(2i)=(2i−i)/(2i+i)=1/3, yang berada di disk satuan. Langkah 2: C(0)=−1. Hasil akhir: 2i dipetakan ke 1/3, sedangkan 0 dipetakan ke −1 pada lingkaran batas. Verifikasi: |1/3|&lt;1 dan |−1|=1. Latihan: hitung C(1+i) dan periksa modulusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain ialah setengah-bidang atas terbuka; batas real tidak termasuk domain, dan kutub −i berada di luar domain tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Peta ini menerapkan invers pada Subbab B dan menghubungkan citra domain dengan pemeriksaan batas pada Subbab D. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Tugas integratif dan audit domain</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji hasil aljabar, pilihan cabang, syarat kontur, dan transformasi Möbius tanpa memperluas pembahasan ke aplikasi di luar cakupan.</p>

  <details>
  <summary><h3>A. Filter akar persatuan pada polinomial</h3></summary>

  <p><strong>Catatan:</strong> Hasil evaluasi polinomial harus cocok dengan penjumlahan koefisien yang lolos pada setiap kelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara eksak jumlah koefisien polinomial pada tiap kelas modulo tiga.</p>

  <h4>Poin bahasan</h4>
  <p>Filter akar persatuan mengisolasi koefisien menurut sisa pangkat modulo tiga. Hasilnya diperiksa dengan menjumlahkan semua kelas dan membandingkannya dengan nilai polinomial di satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ζ=e^(2πi/3) dan p(z)=Σaⱼzʲ, definisikan Sᵣ=Σⱼ≡ᵣ (mod 3) aⱼ, dengan r∈{0,1,2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Sᵣ=(1/3)Σₖ₌₀²ζ^(−rk)p(ζᵏ). Hitung nilai p pada tiga akar persatuan, terapkan faktor untuk setiap r, lalu verifikasi bahwa jumlah Sᵣ sama dengan p(1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: untuk p(z)=2+z+4z²+2z³+z⁴, tentukan jumlah koefisien menurut sisa pangkat modulo tiga. Langkah 1: pangkat 0 dan 3 memberi S₀=2+2=4. Langkah 2: pangkat 1 dan 4 memberi S₁=1+1=2, sedangkan pangkat 2 memberi S₂=4. Hasil akhir: (S₀,S₁,S₂)=(4,2,4). Verifikasi: jumlahnya 10=p(1). Latihan: tentukan ketiga jumlah untuk q(z)=3+2z²+5z⁵.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini dibatasi pada polinomial berhingga; kelas selain nol memerlukan faktor ζ^(−rk) dalam filter.</p>

  <h4>Keterkaitan</h4>
  <p>Filter ini menerapkan bentuk polar dan akar persatuan dari bab sebelumnya serta melengkapi pembahasan deret berhingga. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §1.4; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Audit akar dan log tanpa evaluasi di cut</h3></summary>

  <p><strong>Catatan:</strong> Penyangkal yang melanggar domain cabang yang dipilih tidak dapat diterima sebagai bukti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji identitas akar dan logaritma utama dengan menjaga semua argumen dalam domainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Cabang utama akar dan logaritma bergantung pada argumen utama. Pengujian identitas harus memastikan bilangan yang digunakan tidak berada pada cut cabang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z∈ℂ\(-∞,0], Log z=ln|z|+i Arg z dengan −π&lt;Arg z&lt;π; akar utama ialah exp((1/2)Log z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan domain cabang terlebih dahulu, lalu hitung modulus dan Arg setiap input. Evaluasi kedua ruas secara terpisah dan bandingkan hasilnya tanpa memakai titik pada cut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: audit klaim √(z²)=z pada cabang utama dengan mengambil z=e^(−3πi/4). Langkah 1: kuadratkan sehingga z²=e^(−3πi/2)=i, yang memiliki argumen utama π/2. Langkah 2: akar utama memberi √(z²)=e^(πi/4)=−e^(−3πi/4)=−z. Hasil akhir: √(z²)=−z≠z, membuktikan klaim salah. Verifikasi: −3π/4 berada dalam (−π,π], tetapi 2(−3π/4)=−3π/2 keluar dari selang utama. Latihan: audit Log(e^z)=z untuk z=1+2πi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya cabang utama pada bidang bercabang yang dinyatakan; nilai pada cut dan kelanjutan cabang tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini menghubungkan bentuk polar dengan fungsi logaritma dan eksponensial kompleks. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3, §4.1; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, edisi ke-9, Bab 3.</p>

  </details>

  <details>
  <summary><h3>C. Memilih metode kontur dari letak pole</h3></summary>

  <p><strong>Catatan:</strong> Perubahan radius dapat mengubah pole yang dilingkupi dan metode yang sah, bukan sekadar nilai akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah teorema Cauchy, teorema residu, atau tidak satu pun berlaku pada kontur.</p>

  <h4>Poin bahasan</h4>
  <p>Lokasi pole harus dibandingkan dengan interior dan batas kontur sebelum integral dihitung. Orientasi positif menentukan tanda dalam penerapan teorema residu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(z)=1/[z(z−1)], pole sederhana berada di 0 dan 1; ∮ menandai integral sepanjang kontur tertutup berorientasi positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jarak setiap pole dari pusat lingkaran, lalu tandai pole interior atau pada batas. Jika batas bebas pole, jumlahkan residu interior; jika tidak, integral biasa tidak berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: hitung ∮_|z|=R dz/[z(z−1)] untuk tiga radius, dengan orientasi positif. Langkah 1: pada R=1/2 hanya pole 0 di dalam, dengan Res(f,0)=−1. Langkah 2: pada R=2 kedua residu, −1 dan 1, saling meniadakan; pada R=1 pole 1 berada di lintasan. Hasil akhir: nilai berturut-turut −2πi dan 0, sedangkan kasus R=1 tidak sah sebagai integral biasa. Verifikasi: jumlah residu untuk R=2 adalah nol. Latihan: klasifikasikan R=3/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Kontur yang dibahas ialah lingkaran positif; pole pada lintasan tidak ditafsirkan sebagai nilai utama atau integral tak wajar.</p>

  <h4>Keterkaitan</h4>
  <p>Audit lokasi singularitas ini menyatukan integral kontur, residu, dan syarat teorema Cauchy. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §5.3 dan §6.5; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.2.</p>

  </details>

  <details>
  <summary><h3>D. Möbius dengan tiga titik dan verifikasi inverse</h3></summary>

  <p><strong>Catatan:</strong> Kesesuaian citra tiga titik tidak cukup tanpa fungsi yang terdefinisi dan pemeriksaan inversnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun transformasi Möbius dari data titik dan memeriksa invers serta citranya.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi ditentukan oleh koefisien yang memenuhi tiga syarat citra. Determinan tak nol menjamin pemetaan dapat dibalik pada bidang kompleks diperluas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(z)=(az+b)/(cz+d) dengan ad−bc≠0 ialah transformasi Möbius; pada ℂ̂, penyebut nol memberi citra ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan tiga titik untuk memperoleh koefisien, lalu hitung determinan matriksnya. Susun invers dengan menyelesaikan w=T(z), kemudian uji komposisi dan titik yang dikirim ke ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: bangun peta Möbius T yang mengirim −1, 0, 1 berturut-turut ke 0, i, ∞ beserta inversnya. Langkah 1: bentuk T(z)=k(z+1)/(z−1); syarat T(0)=−k=i memberi k=−i, sehingga T(z)=i(z+1)/(1−z). Langkah 2: dari w=i(z+1)/(1−z), diperoleh w−wz=iz+i, maka z=(w−i)/(w+i). Hasil akhir: T(z)=i(z+1)/(1−z) dan T⁻¹(w)=(w−i)/(w+i). Verifikasi: T(2)=−3i dan T⁻¹(−3i)=(−4i)/(−2i)=2. Latihan: tentukan T(i) dan periksa dengan T⁻¹(T(i)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai bidang kompleks diperluas untuk nilai tak hingga, tanpa mengkaji klasifikasi rinci citra lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini menerapkan transformasi pecahan linear dan memperkuat pemeriksaan domain serta citra. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §7.2; Brown &amp; Churchill, <em>Complex Variables and Applications</em>, Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Audit pernyataan analitik yang terlalu luas</h3></summary>

  <p><strong>Catatan:</strong> Koreksi atas klaim harus menyebutkan hipotesis yang hilang, bukan hanya menyatakan bahwa klaim itu salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim analitik universal dengan contoh tandingan dan merumuskan syarat yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Holomorfisitas tidak menjamin turunan tak nol atau integral tertutup bernilai nol di setiap domain. Pole, topologi domain, dan titik kritis membatasi kesimpulan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi holomorf memiliki turunan kompleks; Res(f,a) ialah koefisien (z−a)⁻¹ dalam deret Laurent di sekitar singularitas terisolasi a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi klaim universal, uji dengan fungsi sederhana, lalu tunjukkan hipotesis yang gagal. Rumuskan ulang dengan syarat domain, titik, atau kontur yang diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: audit klaim “setiap fungsi holomorf konformal dan integralnya pada loop selalu nol”. Langkah 1: f(z)=z² holomorf, tetapi f′(0)=0, sehingga tidak konformal di 0. Langkah 2: pada lingkaran satuan, ∮dz/z=2πi karena residunya di 0 adalah 1. Hasil akhir: kedua bagian klaim universal itu salah. Verifikasi: 1/z holomorf di ℂ\{0}, bukan di seluruh interior lingkaran. Latihan: periksa mengapa 1/z² memiliki pole di 0 tetapi residu nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan hanya membantah klaim universal; pembuktian teorema dengan hipotesis lengkap tidak diulang di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Audit ini merangkum syarat analitik, singularitas, dan residu yang dipakai pada subbab sebelumnya. Sumber: Zill &amp; Shanahan, <em>Complex Analysis: A First Course with Applications</em>, §3.2 dan §6.5; Stein &amp; Shakarchi, <em>Complex Analysis</em>, §3.1–§3.2.</p>

  </details>

  <details>
  <summary><h3>F. Prasyarat lintas buku dan batas aplikasi</h3></summary>

  <p><strong>Catatan:</strong> Rujukan lintas buku harus menjaga fungsi tiap pembahasan dan tidak menyalin materi yang menjadi cakupan cabang lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jalur prasyarat dan membedakan penggunaan bilangan kompleks dari teori lanjutan.</p>

  <h4>Poin bahasan</h4>
  <p>Aljabar kompleks menopang analisis kompleks, sedangkan matriks menghubungkan bilangan kompleks dengan aljabar linear. Teori spektral dan aplikasi khusus tetap berada pada pembahasan tersendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan kompleks a+bi dapat bertindak sebagai skalar; matriks real [0,−1;1,0] mewakili perkalian oleh i pada ℝ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai kebutuhan limit, turunan, atau deret sebelum memakai hasil analisis. Pisahkan representasi matriks dari pembahasan nilai eigen dan aplikasi yang memerlukan teori tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: tinjau M=[0,−1;1,0] sebagai transformasi pada ℝ². Langkah 1: untuk (x,y), M(x,y)=(−y,x), yang berkaitan dengan i(x+iy)=−y+ix. Langkah 2: polinom karakteristiknya det(λI−M)=λ²+1. Hasil akhir: nilai eigennya pada ℂ ialah ±i. Verifikasi: substitusi λ=i atau λ=−i menghasilkan nol. Latihan: hitung M² dan jelaskan maknanya sebagai transformasi bidang.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak membahas integral vektor real, persamaan diferensial parsial, FFT, SVD, atau geometri kompleks tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup buku dengan menegaskan batas materi analisis kompleks dan prasyaratnya menuju teori nilai eigen. Sumber: Dennis G. Zill &amp; Patrick D. Shanahan, <em>Complex Analysis: A First Course with Applications</em>, edisi ke-3 (2015), §1.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1.</p>

  </details>

</details>
