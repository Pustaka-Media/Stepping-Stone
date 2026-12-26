<h1>Keterbagian dan Sisa</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Buku <em>Keterbagian dan Sisa</em> membahas secara khusus relasi habis dibagi ($a \mid b$), Algoritma Pembagian bilangan bulat ($a = bq + r$ dengan $0 \le r &lt; b$), aturan uji keterbagian untuk pembagi $2$ hingga $15$ serta pangkat $2$ dan $5$, pengenalan aritmetika sisa (kekongruenan modulo $m$), siklus sisa pangkat, serta penerapannya pada waktu, kalender, pengemasan, dan digit periksa. Pembahasan kelipatan persekutuan terkecil (KPK) dan penjadwalan berkala diserahkan ke Buku 11 (<em>Kelipatan dan KPK dalam Jadwal</em>), sedangkan faktorisasi prima, FPB, dan sifat bilangan prima dibahas tuntas pada Buku 12 (<em>Faktor dan Faktorisasi Prima</em>).</p>

<details>
<summary><h2>Bab 1: Pengertian Keterbagian Bilangan Bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun fondasi formal mengenai arti satu bilangan bulat membagi bilangan bulat lain tanpa sisa, lengkap dengan notasi standar dan sifat-sifat dasarnya.</p>

  <details>
  <summary><h3>A. Definisi habis dibagi dan notasi a | b</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada makna formal relasi keterbagian dan pembacaan notasi $a \mid b$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi tepat $a \mid b$ dan membedakan peran pembagi dengan bilangan yang dibagi.</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian bilangan bulat $b$ habis dibagi oleh $a \ne 0$; bentuk ekuivalen $b = ak$ untuk suatu bilangan bulat $k$; empat cara membaca $a \mid b$ ($a$ membagi $b$, $a$ pembagi $b$, $b$ kelipatan $a$, $b$ habis dibagi $a$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $a \mid b$ berarti $a$ membagi $b$ ($a, b \in \mathbb{Z}, a \ne 0$). Garis tegak $\mid$ adalah pernyataan relasi (benar atau salah), bukan tanda operasi pembagian $b / a$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterbagian dilakukan dengan mencari bilangan bulat $k$ sehingga $b = ak$. Syarat mutlak: $a \ne 0$ karena pembagian dengan nol tidak terdefinisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $7 \mid 84$ bernilai benar karena $84 = 7 \times 12$ dan $12 \in \mathbb{Z}$. Sebaliknya, $0 \mid 5$ tidak terdefinisi, sedangkan $5 \mid 0$ benar karena $0 = 5 \times 0$. Latihan: Nyatakan benar atau salah beserta nilai $k$: (1) $9 \mid 108$, (2) $13 \mid 0$, (3) $-6 \mid 42$. Kunci: (1) Benar, $k=12$; (2) Benar, $k=0$; (3) Benar, $k=-7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada definisi dasar relasi keterbagian pada himpunan bilangan bulat $\mathbb{Z}$; belum membahas hasil bagi bersisa maupun pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi Subbab 1.B tentang kasus tak habis dibagi dan dirujuk dalam Burton, *Elementary Number Theory* (2011), Bab 2 (§2.1).</p>

  </details>

  <details>
  <summary><h3>B. Pembagian tak habis dibagi dan notasi garis miring</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kasus ketika tidak ada bilangan bulat $k$ yang memenuhi $b = ak$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan pernyataan bahwa suatu bilangan bulat tidak membagi bilangan bulat lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan notasi $a \nmid b$; pembuktian bahwa $b$ terletak di antara dua kelipatan berurutan $ak$ dan $a(k+1)$; perbedaan antara hasil desimal dan pernyataan tak habis dibagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $a \nmid b$ dibaca '$a$ tidak membagi $b$'. Secara formal, tidak ada $k \in \mathbb{Z}$ sedemikian sehingga $b = ak$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $a \nmid b$ (dengan $a > 0$), temukan bilangan bulat $k$ sehingga $ak < b < a(k+1)$. Karena tidak ada bilangan bulat di antara $k$ dan $k+1$, maka $a \nmid b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $8 \nmid 50$ karena $8 \times 6 = 48 < 50 < 56 = 8 \times 7$. Latihan: Tunjukkan bahwa $11 \nmid 95$ dan $4 \nmid (-15)$ dengan mengapit kedua bilangan di antara dua kelipatan berurutan. Kunci: $11 \times 8 = 88 < 95 < 99 = 11 \times 9$; $4 \times (-4) = -16 < -15 < -12 = 4 \times (-3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan ketidakterbagian tanpa menghitung nilai sisa eksak; perhitungan sisa dibahas pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.A dan menjadi jembatan menuju Bab 2 tentang Algoritma Pembagian serta Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>C. Sifat refleksif, transitif, dan pembagi satu serta nol</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sifat struktural relasi keterbagian pada himpunan bilangan bulat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat refleksif, transitif, serta perilaku khusus bilangan $1$, $-1$, dan $0$ dalam relasi keterbagian.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti $a \mid a$ untuk $a \ne 0$; sifat transitif (jika $a \mid b$ dan $b \mid c$, maka $a \mid c$); identitas $\pm 1 \mid b$ untuk semua $b$; kasus batas $a \mid b$ dan $b \mid a$ yang berimplikasi $a = \pm b$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Refleksif: $a \mid a$ ($a \ne 0$). Transitif: $(a \mid b \land b \mid c) \implies a \mid c$. Sifat besar: jika $a \mid b$ dan $b \ne 0$, maka $|a| \le |b|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian transitivitas: tulis $b = ak_1$ dan $c = bk_2$, lalu substitusi menjadi $c = (ak_1)k_2 = a(k_1k_2)$. Karena $k_1k_2 \in \mathbb{Z}$, maka $a \mid c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui $3 \mid 15$ ($15 = 3 \times 5$) dan $15 \mid 90$ ($90 = 15 \times 6$), maka $3 \mid 90$ dengan $k = 5 \times 6 = 30$. Latihan: Buktikan bahwa jika $a \mid b$ dan $b \ne 0$, maka $|a| \le |b|$. Kunci: $b = ak$ dengan $k \ne 0$ berarti $|k| \ge 1$, sehingga $|b| = |a|\cdot|k| \ge |a|$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sifat keterbagian satu-jalur dan rantai pembagi tanpa memasuki pohon faktorisasi prima (yang menjadi cakupan Buku 12).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 1.A dan mempersiapkan penurunan aturan uji keterbagian komposit pada Bab 8; sejalan dengan Burton (2011), Teorema 2.1.</p>

  </details>

  <details>
  <summary><h3>D. Sifat kombinasi linear keterbagian</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada keterbagian jumlah, selisih, dan kelipatan bilangan bulat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat kombinasi linear untuk menyimpulkan keterbagian tanpa melakukan pembagian langsung.</p>

  <h4>Poin bahasan</h4>
  <p>Jika $a \mid b$ dan $a \mid c$, maka $a \mid (b + c)$ dan $a \mid (b - c)$; bentuk umum kombinasi linear $a \mid (bx + cy)$ untuk sembarang $x, y \in \mathbb{Z}$; pemecahan bilangan menjadi dua bagian untuk menguji keterbagian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi linear: $(a \mid b \land a \mid c) \implies a \mid (bx + cy)$ untuk setiap $x, y \in \mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $b = ak_1$ dan $c = ak_2$. Maka $bx + cy = ak_1x + ak_2y = a(k_1x + k_2y)$. Jika $a \mid (b+c)$ dan $a \mid b$, otomatis $a \mid c$ karena $c = (b+c) - b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa membagi $7.028$ secara penuh, pecah $7.028 = 7.000 + 28$. Karena $7 \mid 7.000$ dan $7 \mid 28$, maka $7 \mid 7.028$. Latihan: Diketahui $17 \mid 1.734$ tidak? Pecah $1.734 = 1.700 + 34$ dan simpulkan. Kunci: $17 \mid 1.700$ ($17 \times 100$) dan $17 \mid 34$ ($17 \times 2$), jadi $17 \mid 1.734$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji keterbagian melalui dekomposisi penjumlahan/pengurangan yang jelas; belum membahas metode pemotongan digit sistematis (Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting untuk pembuktian aturan keterbagian pada Bab 3 hingga Bab 7 serta dirujuk dalam Sukirman (2010), Sifat Keterbagian.</p>

  </details>

  <details>
  <summary><h3>E. Pernyataan keterbagian pada bilangan positif dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada konsistensi tanda positif dan negatif dalam relasi $a \mid b$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kebenaran pernyataan keterbagian yang melibatkan bilangan bulat negatif pada pembagi maupun yang dibagi.</p>

  <h4>Poin bahasan</h4>
  <p>Kesetaraan empat pernyataan: $a \mid b \iff (-a) \mid b \iff a \mid (-b) \iff (-a) \mid (-b)$; makna himpunan pembagi bulat versus pembagi positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $b = ak$, maka $-b = a(-k) = (-a)k$ dan $b = (-a)(-k)$, dengan $-k \in \mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji $a \mid b$ ketika ada tanda negatif, uji terlebih dahulu $|a| \mid |b|$. Jika benar, maka keempat variasi tandanya juga bernilai benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena $6 \mid 42$ ($42 = 6 \times 7$), maka $-6 \mid 42$ ($k=-7$), $6 \mid -42$ ($k=-7$), dan $-6 \mid -42$ ($k=7$) semuanya benar. Latihan: Tentukan apakah $-12 \mid -96$ dan $9 \mid -115$ benar atau salah. Kunci: $-12 \mid -96$ benar ($k=8$); $9 \mid -115$ salah karena $9 \nmid 115$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada relasi habis dibagi ($r = 0$). Penentuan sisa untuk bilangan negatif dibahas secara khusus pada Subbab 2.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan memperluas wawasan dari bilangan cacah ke seluruh $\mathbb{Z}$, sesuai Kemendikbudristek, *Matematika SMP/MTs Kelas VII* (2022), Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Algoritma Pembagian dan Makna Sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan Teorema Algoritma Pembagian sebagai landasan formal pembagian bersisa dan pengelompokan bilangan bulat berdasarkan sisanya.</p>

  <details>
  <summary><h3>A. Teorema Algoritma Pembagian a = bq + r</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pernyataan teorema dan syarat mutlak rentang sisa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan komponen teorema Algoritma Pembagian serta syarat batas sisa $0 \le r < b$.</p>

  <h4>Poin bahasan</h4>
  <p>Bunyi Teorema Algoritma Pembagian untuk $a \in \mathbb{Z}$ dan $b \in \mathbb{Z}^+$; peran dividen ($a$), pembagi ($b$), hasil bagi ($q$), dan sisa ($r$); alasan syarat $0 \le r < b$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$a = bq + r$ dengan $q, r \in \mathbb{Z}$ dan $0 \le r < b$ (untuk $b > 0$). Jika $r = 0$, maka $b \mid a$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembagi $b > 0$. Cari kelipatan terbesar dari $b$ yang tidak melebihi $a$, nyatakan sebagai $bq$, lalu hitung sisa $r = a - bq$ dan cek apakah $0 \le r < b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $a = 89$ dan $b = 12$, kelipatan terbesar $12$ yang $\le 89$ adalah $12 \times 7 = 84$, sehingga $89 = 12(7) + 5$, dengan $q = 7$ dan $r = 5$ ($0 \le 5 < 12$). Latihan: Nyatakan $a = 157$ dengan $b = 15$ dalam bentuk $bq + r$. Kunci: $157 = 15(10) + 7$, $q = 10, r = 7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembagi $b$ pada bilangan bulat positif ($b > 0$); kasus $b < 0$ disederhanakan ke bentuk $|b|$ sesuai konvensi standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi celah pembagian tak habis pada Subbab 1.B dan merujuk langsung pada Burton (2011), Teorema 2.1 (*The Division Algorithm*).</p>

  </details>

  <details>
  <summary><h3>B. Penentuan hasil bagi q dan sisa r secara prosedural</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada teknik menghitung $q$ dan $r$ menggunakan pembagian bersusun maupun fungsi lantai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pasangan $(q, r)$ secara akurat baik dengan pembagian bersusun maupun pendekatan pembulatan ke bawah.</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan $q = \lfloor a / b \rfloor$ untuk $b > 0$; prosedur pembagian bersusun (porogapit) hingga langkah berhenti pada sisa; interpretasi hasil kalkulator desimal untuk mencari sisa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$q = \lfloor a / b \rfloor$ dan $r = a - b \lfloor a / b \rfloor$. Pada kalkulator, jika $a / b = q,\text{desimal}$, maka $r = a - b \cdot q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dari kalkulator: (1) bagi $a$ dengan $b$, ambil bagian bulat $q$ (untuk $a \ge 0$); (2) kalikan $b \times q$; (3) kurangkan dari $a$ untuk memperoleh $r$. Jangan mengalikan pecahan desimal yang sudah terpotong secara sembarangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung $q$ dan $r$ untuk $1.000 \div 23$. Pembagian menghasilkan $43{,}478\dots$, maka $q = 43$, $23 \times 43 = 989$, dan $r = 1.000 - 989 = 11$. Latihan: Cari $q$ dan $r$ dari $2.549 \div 37$. Kunci: $37 \times 68 = 2.516$, jadi $q = 68$ dan $r = 33$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembulatan desimal atau hasil bagi pecahan; fokus murni pada $(q, r)$ bilangan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 2.A dan selaras dengan Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5 (*Divide Whole Numbers*).</p>

  </details>

  <details>
  <summary><h3>C. Pembagian bilangan bulat negatif oleh pembagi positif</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan baku sisa non-negatif ketika dividen $a < 0$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan $(q, r)$ untuk dividen negatif tanpa melanggar syarat $0 \le r < b$.</p>

  <h4>Poin bahasan</h4>
  <p>Kesalahan umum membual sisa negatif ($-17 = 5(-3) - 2$); penyesuaian $q$ menjadi $\lfloor a/b \rfloor$ yang lebih kecil secara aljabar agar $r \ge 0$; rumus balik $r_{\text{positif}} = b - |r_{\text{negatif}}|$ saat $r_{\text{negatif}} < 0$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a < 0$ dan $b > 0$, tetap berlaku $a = bq + r$ dengan $0 \le r < b$. Contoh: $\lfloor -17 / 5 \rfloor = -4$, bukan $-3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) temukan kelipatan $b$ yang tepat berada di sebelah kiri $a$ pada garis bilangan; (2) pilih kelipatan itu sebagai $bq$; (3) hitung $r = a - bq$ yang pasti berada di $[0, b-1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $a = -37$ dan $b = 6$, kelipatan $6$ di bawah $-37$ adalah $-42 = 6(-7)$, sehingga $-37 = 6(-7) + 5$ ($q = -7, r = 5$). Latihan: Tentukan $(q, r)$ untuk $a = -50, b = 8$ dan $a = -24, b = 6$. Kunci: $-50 = 8(-7) + 6$ ($q=-7, r=6$); $-24 = 6(-4) + 0$ ($q=-4, r=0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembagi $b > 0$; tidak membahas konvensi sisa negatif pada bahasa pemrograman tertentu secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mengatasi kerancuan pembagian negatif dari Subbab 1.E dan menjadi syarat mutlak sebelum Bab 9 (Aritmetika Sisa). Rujukan utama: Burton, *Elementary Number Theory* (2011), §2.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Keunikan pasangan (q, r) dan pengelompokan kelas sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sifat tunggalnya hasil bagi dan sisa serta implikasinya mempartisi $\mathbb{Z}$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keunikan $(q, r)$ dan mengelompokkan seluruh bilangan bulat berdasarkan sisanya terhadap pembagi $b$.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti keunikan: jika $a = bq_1 + r_1 = bq_2 + r_2$, maka $q_1 = q_2$ dan $r_1 = r_2$; partisi $\mathbb{Z}$ menjadi tepat $b$ kelas sisa; bentuk parametrik $2k, 2k+1$ atau $3k, 3k+1, 3k+2$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap $a \in \mathbb{Z}$ hanya masuk ke tepat satu bentuk $bq + r$ untuk $r \in \{0, 1, \dots, b-1\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan sifat seluruh bilangan bulat (misal bilangan kuadrat), nyatakan $n = bq + r$ sesuai $b$ yang dipilih, lalu uji masing-masing dari $b$ kasus sisa secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap bilangan bulat berbentuk $3k$, $3k+1$, atau $3k+2$. Jika dikuadratkan, $(3k)^2 = 9k^2$ (sisa 0 bagi 3), $(3k+1)^2 = 3(3k^2+2k)+1$ (sisa 1), $(3k+2)^2 = 3(3k^2+4k+1)+1$ (sisa 1). Jadi bilangan kuadrat tidak pernah bersisa 2 jika dibagi 3. Latihan: Tunjukkan bahwa $n(n+1)$ selalu habis dibagi 2 dengan menguji kasus $n=2k$ dan $n=2k+1$. Kunci: Jika $n=2k$, $2k(2k+1)$ kelipatan 2; jika $n=2k+1$, $(2k+1)(2k+2) = 2(2k+1)(k+1)$ kelipatan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan kelas sisa masih berbentuk partisi himpunan; aljabar penuh kekongruenan dibahas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.A dan menjadi landasan pembuktian paritas serta sisa kuadrat, merujuk Burton (2011), §2.1.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil pembagian bersisa dengan rumus balik</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada verifikasi mandiri agar tidak ada kesalahan hitung pada $(q, r)$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kebenaran hasil pembagian bersisa melalui dua syarat uji sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Dua syarat mutlak kebenaran: (1) $bq + r = a$ secara eksak; (2) $0 \le r < b$; identifikasi jenis kesalahan dari pelanggaran syarat pertama (salah kali/kurang) atau syarat kedua (hasil bagi $q$ kekecilan/kebesaran).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Validitas $(q, r) \iff (a = bq + r) \land (0 \le r < b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji dua tahap setelah membagi: cek apakah $r < b$. Jika $r \ge b$, tambah $q$ dengan $\lfloor r/b \rfloor$. Lalu kalikan $bq + r$ dan cocokkan dengan $a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang siswa menulis $145 \div 11$ memberi $q = 12, r = 13$. Cek syarat (1): $11(12) + 13 = 145$ (cocok), tetapi cek syarat (2): $13 \not< 11$ (gagal!). Perbaikan: $13 = 11(1) + 2$, sehingga $q = 13, r = 2$. Latihan: Periksa dan perbaiki hasil $213 \div 14 \rightarrow q = 16, r = -11$. Kunci: $r < 0$ melanggar syarat kedua; perbaikan $q = 15, r = 3$ ($14 \times 15 + 3 = 213$).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada verifikasi aritmetika dasar $a = bq + r$; kesalahan konseptual lanjutan dikumpulkan pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan kendali mutu perhitungan sebelum masuk ke aturan uji keterbagian cepat pada Bab 3. Rujukan utama: Burton, *Elementary Number Theory* (2011), §2.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterbagian oleh 2, 5, dan 10</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tiga uji keterbagian paling mendasar yang hanya bergantung pada digit satuan dalam sistem desimal.</p>

  <details>
  <summary><h3>A. Uji digit satuan untuk pembagi 2 (paritas genap-ganjil)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada syarat digit satuan untuk keterbagian oleh 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara instan apakah sebarang bilangan bulat habis dibagi 2 dan mengklasifikasikan paritasnya.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan digit satuan bilangan genap $\{0, 2, 4, 6, 8\}$ dan ganjil $\{1, 3, 5, 7, 9\}$; paritas bilangan negatif (misal $-14$ tetap genap); ketidakbergantungan pada digit di sebelah kiri satuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$2 \mid n \iff d_0 \in \{0, 2, 4, 6, 8\}$, dengan $d_0$ adalah digit satuan dari $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Abaikan seluruh digit kecuali digit paling kanan ($d_0$). Periksa apakah $d_0$ habis dibagi 2. Untuk bilangan negatif, uji nilai mutlaknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bilangan $9.876.542$, digit satuannya $2$, sehingga $2 \mid 9.876.542$. Pada $-3.005$, satuannya $5$, sehingga $2 \nmid -3.005$. Latihan: Tentukan mana yang habis dibagi 2: $418$, $1.999$, $-200$, $77.774$. Kunci: $418, -200, 77.774$ habis dibagi 2; $1.999$ tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji pembagi 2 pada representasi basis 10; uji paritas pada basis lain (seperti biner) dibahas di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep Bab 1 dan selaras dengan Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 (*Divisibility Tests*).</p>

  </details>

  <details>
  <summary><h3>B. Uji digit satuan untuk pembagi 5</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada syarat digit satuan $0$ atau $5$ untuk keterbagian oleh 5.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian bilangan bulat oleh 5 dalam satu kali lihat pada digit terakhir.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat $d_0 \in \{0, 5\}$; alasan mengapa kelipatan 5 selalu berakhiran 0 atau 5; hubungan himpunan kelipatan 10 sebagai himpunan bagian dari kelipatan 5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$5 \mid n \iff d_0 = 0 \text{ atau } d_0 = 5$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa digit paling kanan ($d_0$). Jika bernilai $0$ atau $5$, bilangan habis dibagi 5; jika bernilai lain, bilangan tidak habis dibagi 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $64.235$ berakhiran $5$, maka $5 \mid 64.235$. Bilangan $55.552$ meski banyak angka 5 di depan, berakhiran $2$, sehingga $5 \nmid 55.552$. Latihan: Berapakah digit satuan agar $8.43\square$ habis dibagi 5? Kunci: $0$ atau $5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi 5; pembagi $25$ dan $125$ yang membutuhkan lebih dari satu digit dibahas pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 3.A dan mempersiapkan kombinasi syarat $2$ dan $5$ pada Subbab 3.C. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>C. Uji akhiran nol untuk pembagi 10</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada syarat keterbagian oleh 10 sebagai irisan uji 2 dan 5.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keterbagian oleh 10 dan memahami hubungannya dengan uji 2 dan uji 5.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat $d_0 = 0$; bukti bahwa $10 \mid n \iff (2 \mid n \land 5 \mid n)$; perluasan pola akhiran nol pada kelipatan 100 dan 1.000.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$10 \mid n \iff d_0 = 0$. Lebih umum, $10^k \mid n \iff$ $k$ digit terakhir dari $n$ semuanya $0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah digit satuan tepat $0$. Jika ya, bilangan otomatis habis dibagi 2, 5, dan 10 sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $4.320$ berakhiran $0$, sehingga habis dibagi $10$, $5$, dan $2$. Sebaliknya $4.325$ habis dibagi $5$ tetapi tidak habis dibagi $10$. Latihan: Sebutkan semua bilangan di antara $192$ dan $225$ yang habis dibagi $10$. Kunci: $200, 210, 220$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada basis 10; penghitungan jumlah nol di akhir hasil faktorial ($n!$) tidak dibahas di sini (ranah Buku 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 3.A dan 3.B serta merujuk pada OpenStax *Prealgebra 2e* (2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>D. Pembuktian aljabar berbasis penguraian 10k + d0</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada alasan matematis di balik aturan digit satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa uji 2, 5, dan 10 cukup memeriksa digit satuan saja.</p>

  <h4>Poin bahasan</h4>
  <p>Representasi sebarang bilangan bulat non-negatif $n = 10k + d_0$ dengan $0 \le d_0 \le 9$; penerapan sifat kombinasi linear (Subbab 1.D) karena $2 \mid 10$, $5 \mid 10$, dan $10 \mid 10$; alasan mengapa aturan digit satuan gagal untuk pembagi 3 atau 7.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$n = 10k + d_0$. Untuk $p \in \{2, 5, 10\}$, karena $p \mid 10k$, maka $p \mid n \iff p \mid d_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bilangan $n$ dengan memisahkan digit satuan: $n = 10 \times (\text{digit sisa}) + d_0$. Gunakan fakta bahwa $10$ kelipatan $2$, $5$, dan $10$ untuk menyimpulkan keterbagian hanya ditentukan oleh $d_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $4.738 = 10(473) + 8$. Karena $2 \mid 10(473)$, maka keterbagian $4.738$ oleh 2 bergantung penuh pada $8$. Namun untuk pembagi 3, $3 \nmid 10$, sehingga $3 \mid 10(473) + 8$ tidak dapat diputuskan dari $8$ saja. Latihan: Tunjukkan dengan bentuk $10k + d_0$ bahwa jika $5 \mid n$, maka $d_0 \in \{0, 5\}$. Kunci: $5 \mid (10k + d_0)$ dan $5 \mid 10k$ memaksa $5 \mid d_0$; satu-satunya digit $0 \le d_0 \le 9$ yang habis dibagi 5 ialah $0$ dan $5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian dikhususkan untuk $10^1$; generalisasi ke $10^2$ dan $10^3$ dilanjutkan pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 1.D dengan Bab 3 dan menjadi model pembuktian bagi seluruh uji keterbagian pada Bab 4–6. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>E. Sisa pembagian langsung dari digit terakhir untuk 2, 5, dan 10</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada membaca nilai sisa $r$ secara instan tanpa membagi seluruh bilangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sisa pembagian bilangan bulat positif terhadap $2$, $5$, dan $10$ langsung dari digit satuannya.</p>

  <h4>Poin bahasan</h4>
  <p>Sisa bagi 2: $0$ untuk genap, $1$ untuk ganjil; sisa bagi 5: $d_0$ jika $d_0 < 5$, dan $d_0 - 5$ jika $d_0 \ge 5$; sisa bagi 10: tepat sama dengan $d_0$; kewaspadaan untuk bilangan negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge 0$: $n \bmod 10 = d_0$; $n \bmod 5 = d_0 \bmod 5$; $n \bmod 2 = d_0 \bmod 2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil $d_0$. Untuk pembagi 10, $r = d_0$. Untuk pembagi 5, jika $d_0 \ge 5$ kurangi $5$. Untuk bilangan negatif $-n$, hitung sisa positifnya terlebih dahulu ($r_+$), lalu jika $r_+ > 0$ gunakan $b - r_+$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan $84.217$ memiliki $d_0 = 7$. Sisa dibagi 10 adalah $7$; sisa dibagi 5 adalah $7 - 5 = 2$; sisa dibagi 2 adalah $1$. Untuk $-84.217$ dibagi 5: sisa positifnya $2$, maka sisa resminya $5 - 2 = 3$ (cek: $-84.217 = 5(-16.844) + 3$). Latihan: Tentukan sisa pembagian $99.348$ oleh $2$, $5$, dan $10$. Kunci: oleh 2 sisa $0$, oleh 5 sisa $3$, oleh 10 sisa $8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan notasi kekongruenan formal $\equiv$ (diperkenalkan pada Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan memperluas hasil ya/tidak menjadi nilai sisa eksak, meneruskan Subbab 2.C dan 3.D. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterbagian oleh Pangkat Dua (4, 8, 16) dan Pangkat Lima (25, 125)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas prinsip pembuktian $10^k$ menjadi uji blok $k$ digit terakhir untuk pembagi berbentuk $2^k$ dan $5^k$.</p>

  <details>
  <summary><h3>A. Uji dua digit terakhir untuk pembagi 4 (100 = 4 x 25)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan dua digit terakhir untuk pembagi 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian bilangan besar oleh 4 cukup dengan memeriksa bilangan dua digit paling kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Penguraian $n = 100k + (10d_1 + d_0)$; fakta $4 \mid 100$ karena $100 = 4 \times 25$; kasus khusus bilangan berakhiran `00`; cara cepat menguji dua digit terakhir (genapkan puluhan atau bagi dua dua kali).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$4 \mid n \iff 4 \mid (10d_1 + d_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan dua digit paling kanan. Jika dua digit itu `00` atau habis dibagi 4, maka seluruh bilangan habis dibagi 4. Tip cepat: bagi dua digit itu dengan 2; jika hasilnya masih genap, maka habis dibagi 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $915.736$. Dua digit terakhirnya $36$; karena $36 \div 2 = 18$ (genap), maka $4 \mid 36$, sehingga $4 \mid 915.736$. Uji $42.514$: $14 \div 2 = 7$ (ganjil), maka $4 \nmid 42.514$. Latihan: Isilah $\square$ dengan semua digit yang mungkin agar $7.3\square 2$ habis dibagi 4. Kunci: dua digit akhir $\square 2$ habis dibagi 4 untuk $\square \in \{1, 3, 5, 7, 9\}$ ($12, 32, 52, 72, 92$).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi 4; kombinasi 4 dengan 3 untuk uji 12 dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penguraian desimal dari Subbab 3.D dan selaras dengan OpenStax *Prealgebra 2e* (2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>B. Uji tiga digit terakhir untuk pembagi 8 (1.000 = 8 x 125)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan tiga digit terakhir untuk pembagi 8 dan trik pengujiannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keterbagian oleh 8 menggunakan tiga digit terakhir secara akurat dan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Penguraian $n = 1.000k + (100d_2 + 10d_1 + d_0)$ dengan $8 \mid 1.000$; kasus khusus `000`; trik pengurangan 200 atau uji paritas ratusan ($d_2$ genap $\implies 8 \mid 10d_1+d_0$; $d_2$ ganjil $\implies 8 \mid 10d_1+d_0+4$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$8 \mid n \iff 8 \mid (100d_2 + 10d_1 + d_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil tiga digit terakhir $XYZ$. Jika $X$ genap (karena $200$ habis dibagi 8), cukup uji apakah $8 \mid YZ$. Jika $X$ ganjil (karena $100 \equiv 4 \pmod 8$), uji apakah $8 \mid (YZ + 4)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $5.847.312$. Tiga digit terakhir $312$. Ratusannya $3$ (ganjil), lalu $12 + 4 = 16$, yang habis dibagi $8$. Jadi $8 \mid 5.847.312$ (cek: $312 = 8 \times 39$). Latihan: Uji apakah $99.648$ dan $12.536$ habis dibagi 8. Kunci: $648$ ($6$ genap, $8 \mid 48$) $\rightarrow$ ya; $536$ ($5$ ganjil, $36+4=40$, $8 \mid 40$) $\rightarrow$ ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji $8$ dengan pembagian berulang jika cara langsung sudah lebih cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 4.A dan merujuk pada Burton (2011), §4.3 (*Special Divisibility Tests*).</p>

  </details>

  <details>
  <summary><h3>C. Perluasan ke pembagi 16 (empat digit terakhir)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pola umum uji pangkat dua $2^k$ dalam sistem desimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan dan menerapkan uji keterbagian untuk pembagi $16$ ($2^4$) serta memahami pola umumnya hingga $2^k$.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta $2^k \mid 10^k$ karena $10^k = 2^k \cdot 5^k$; mengapa $16 \nmid 1.000$ ($1.000 = 16 \times 62 + 8$) tetapi $16 \mid 10.000$ ($10.000 = 16 \times 625$); uji empat digit terakhir untuk $16$ dan aturan paritas ribuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$2^k \mid n \iff 2^k \mid (n \bmod 10^k)$. Untuk $k=4$: $16 \mid n \iff 16 \mid (1000d_3 + 100d_2 + 10d_1 + d_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembagi 16, ambil empat digit terakhir. Jika digit ribuan ($d_3$) genap, uji 3 digit sisanya terhadap 16; jika $d_3$ ganjil, uji (3 digit sisa $+ 8$) terhadap 16 (karena $1.000 \equiv 8 \pmod{16}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $384.528$ terhadap 16. Empat digit akhir $4.528$. Karena $4$ genap, uji $528$: $528 = 480 + 48 = 16 \times 33$, habis! Jadi $16 \mid 384.528$. Latihan: Tentukan apakah $91.320$ habis dibagi 16. Kunci: empat digit akhir $1.320$; $1$ ganjil, $320 + 8 = 328$; $328 = 16 \times 20 + 8$, tidak habis dibagi 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi penerapan praktis hingga $k=4$ ($16$); untuk $k \ge 5$ uji blok digit menjadi sepanjang pembagian biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan hierarki $2, 4, 8, 16$ dari Subbab 3.A, 4.A, dan 4.B. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>D. Uji dua dan tiga digit terakhir untuk pembagi 25 dan 125</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada simetri pangkat lima ($5^k$) terhadap pangkat dua ($2^k$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian oleh $25$ dan $125$ secara cepat menggunakan blok dua dan tiga digit terakhir.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta $25 \mid 100$ dan $125 \mid 1.000$; daftar kelipatan dua digit dari $25$ (`00, 25, 50, 75`); daftar kelipatan tiga digit dari $125$ (`000, 125, 250, 375, 500, 625, 750, 875`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$25 \mid n \iff$ dua digit akhir $\in \{00, 25, 50, 75\}$. $125 \mid n \iff$ tiga digit akhir kelipatan $125$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembagi 25, cukup cocokkan dua digit terakhir dengan empat pola baku. Untuk pembagi 125, cocokkan tiga digit terakhir dengan delapan pola kelipatan 125.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $74.875$ berakhiran $75$ (habis dibagi 25) dan $875 = 125 \times 7$ (habis dibagi 125). Sebaliknya $9.350$ habis dibagi $25$ karena berakhiran $50$, tetapi tidak habis dibagi $125$ karena $350$ bukan anggota daftar kelipatan 125. Latihan: Tentukan digit terkecil agar $4.6\square 5$ habis dibagi $125$. Kunci: dari daftar $125, 375, 625, 875$, hanya $625$ yang cocok dengan pola $6\square 5$, jadi $\square = 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan hingga $5^3 = 125$; tidak membahas konversi desimal ke pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan simetri langsung $5^k$ dengan $2^k$ pada Subbab 4.A–4.C. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Perolehan sisa pembagian terhadap 4, 8, dan 25 dari blok digit akhir</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada menghitung sisa eksak $n \bmod 4$, $n \bmod 8$, dan $n \bmod 25$ tanpa membagi bilangan penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian bilangan bulat positif terhadap $4$, $8$, dan $25$ hanya dari blok digit akhirnya.</p>

  <h4>Poin bahasan</h4>
  <p>Kesetaraan sisa $n$ dengan sisa blok digit akhir; penghitungan sisa bagi 25 dari selisih terhadap `00, 25, 50, 75`; penghitungan sisa bagi 8 menggunakan $100 \equiv 4 \pmod 8$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge 0$: $n \bmod 4 = (10d_1+d_0) \bmod 4$; $n \bmod 25 = (10d_1+d_0) \bmod 25$; $n \bmod 8 = (100d_2+10d_1+d_0) \bmod 8$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil 2 digit akhir untuk pembagi 4 atau 25 (3 digit akhir untuk 8), lalu bagi blok kecil itu untuk memperoleh sisa asli seluruh bilangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $987.654.371$ dibagi $25$ dan dibagi $4$. Dua digit akhir adalah $71$. Dibagi $25$: $71 = 50 + 21$, sisa $21$. Dibagi $4$: $71 = 4(17) + 3$, sisa $3$. Latihan: Tentukan sisa $55.319$ dibagi $8$ hanya dari 3 digit terakhir. Kunci: $319$: $3$ ganjil $\rightarrow$ setara dengan $19 + 4 = 23 \pmod 8$, dan $23 = 8(2) + 7$, jadi sisanya $7$ (cek: $319 = 8 \times 39 + 7$).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bilangan non-negatif; penyesuaian tanda negatif mengikuti prosedur Subbab 2.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebagai pasangan lanjutan dari Subbab 3.E sebelum beralih ke aturan jumlah digit pada Bab 5. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>F. Keterbagian oleh 32 dan pangkat dua lebih tinggi: batas kepraktisan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada batas kapan uji blok digit terakhir tidak lagi lebih cepat daripada pembagian biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keterbagian oleh $32$ ($2^5$) serta mengevaluasi batas kepraktisan aturan $2^k$.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan lima digit terakhir untuk $32$ ($10^5 = 32 	imes 3.125$); perbandingan panjang bilangan antara mengambil 5 digit akhir dengan membagi langsung atau mereduksi bertahap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$32 \mid n \iff 32 \mid (n mod 10^5)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika bilangan memiliki $\ge 6$ digit, ambil lima digit terakhir lalu uji dengan $32$ (misal menguji apakah $16$ membagi separuh dari 5 digit itu setelah dibagi 2). Jika bilangan hanya $4$–$5$ digit, langsung bagi dengan $32$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $7.100.032$ terhadap $32$. Lima digit terakhir adalah $00032 = 32$, yang langsung habis dibagi $32$. Sebaliknya untuk $84.512$, seluruhnya 5 digit sehingga langsung dibagi $32$: $84.512 = 32 	imes 2.641$. Latihan: Berapa digit terakhir yang harus diperiksa untuk menguji keterbagian oleh $64$? Kunci: $6$ digit terakhir ($2^6 = 64 \mid 10^6$).</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pangkat dua hingga $32$ dan $64$ sebagai penutup spektrum $2^k$.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 setelah Subbab 4.E dan merujuk pada Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterbagian oleh 3 dan 9</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aturan jumlah digit untuk pembagi 3 dan 9 beserta pembuktian aljabarnya dan teknik percepatan buang sembilan.</p>

  <details>
  <summary><h3>A. Uji jumlah digit untuk pembagi 3</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan menjumlahkan seluruh digit untuk menguji keterbagian oleh 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah sebarang bilangan bulat habis dibagi 3 dengan menjumlahkan digit-digitnya secara berulang.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan jumlah digit $S(n) = \sum d_i$; penerapan berulang jika $S(n)$ masih lebih dari satu digit; alasan urutan digit tidak memengaruhi keterbagian oleh 3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$3 \mid n \iff 3 \mid (d_k + d_{k-1} + \dots + d_1 + d_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan semua digit bilangan. Jika hasilnya masih besar, jumlahkan lagi digit-digitnya hingga tersisa 1 digit (akar digital). Jika hasil akhir adalah $3, 6,$ atau $9$ (atau $0$ untuk $n=0$), maka $3 \mid n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $574.812$. Jumlah digit: $5+7+4+8+1+2 = 27 \rightarrow 2+7 = 9$. Karena $3 \mid 9$, maka $3 \mid 574.812$. Permutasi angkanya seperti $124.578$ juga otomatis habis dibagi 3. Latihan: Tentukan semua nilai digit $x$ agar $4x72$ habis dibagi 3. Kunci: $4+7+2 = 13$; agar $13+x$ kelipatan 3, maka $x \in \{2, 5, 8\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi 3; tidak membahas penentuan apakah bilangan merupakan kuadrat atau kubik.</p>

  <h4>Keterkaitan</h4>
  <p>Beralih dari pendekatan digit akhir (Bab 3–4) ke pendekatan global seluruh digit, merujuk OpenStax *Prealgebra 2e* (2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>B. Uji jumlah digit untuk pembagi 9</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan jumlah digit untuk pembagi 9 dan perbedaannya dengan pembagi 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan syarat keterbagian oleh 9 dari syarat keterbagian oleh 3 serta menguji bilangan besar dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat $9 \mid S(n)$; implikasi satu arah: setiap kelipatan 9 pasti kelipatan 3, tetapi kelipatan 3 belum tentu kelipatan 9; pengujian akar digital bernilai 9.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$9 \mid n \iff 9 \mid (d_k + d_{k-1} + \dots + d_1 + d_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah semua digit. Jika jumlahnya habis dibagi 9, maka bilangan asli habis dibagi 9. Jika jumlahnya hanya kelipatan 3 seperti $6, 12, 15$, bilangan hanya habis dibagi 3 tetapi tidak habis dibagi 9.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $78.345$, jumlah digit $7+8+3+4+5 = 27$; karena $9 \mid 27$, maka $9 \mid 78.345$. Pada $78.342$, jumlah digit $24$, jadi habis dibagi 3 tetapi tidak habis dibagi 9. Latihan: Cari digit $y$ agar $93.y54$ habis dibagi 9. Kunci: $9+3+5+4 = 21$, kelipatan 9 terdekat di atasnya adalah $27$, sehingga $y = 6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas teknik pencoretan angka 9 (Subbab 5.D) maupun uji gabungan dengan pembagi genap (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 5.A dan selaras dengan Burton (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>C. Pembuktian berbasis identitas pangkat sepuluh kurang satu</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian aljabar mengapa aturan jumlah digit hanya berlaku bagi 3 dan 9 dalam basis 10.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kebenaran uji 3 dan 9 menggunakan penguraian nilai tempat $10^k = (10^k - 1) + 1$.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta $10^k - 1 = 99\dots 9$ ($k$ buah angka 9) selalu habis dibagi 9 dan 3; pemecahan $n = \sum d_i 10^i = \sum d_i (10^i - 1) + \sum d_i$; alasan mengapa aturan jumlah digit salah jika diterapkan untuk pembagi 6 atau 7.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$n = \sum_{i=0}^{m} d_i(10^i - 1) + \sum_{i=0}^{m} d_i$. Karena $9 \mid (10^i - 1)$ dan $3 \mid (10^i - 1)$, bagian pertama selalu habis dibagi 9 dan 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis contoh 3 digit $\overline{abc} = 100a + 10b + c = (99a + 9b) + (a + b + c)$. Karena $9 \mid (99a + 9b)$ (dan $3$ juga membagi bagian itu), keterbagian $\overline{abc}$ oleh 9 atau 3 identik dengan keterbagian $(a + b + c)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $459 = 4(99+1) + 5(9+1) + 9 = (4\times 99 + 5\times 9) + (4+5+9)$. Bagian depan kelipatan 9, bagian belakang $18$ juga kelipatan 9, maka $9 \mid 459$. Latihan: Jelaskan menggunakan bentuk $10a + b = 9a + (a+b)$ mengapa jumlah digit yang habis dibagi 6 tidak menjamin bilangan habis dibagi 6. Kunci: $6 \nmid 9a$ untuk $a=1$, contoh $15$ ($1+5=6$) tidak habis dibagi 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian dibatasi pada basis 10; analogi pada basis $b$ (aturan $b-1$) dibahas ringkas di Buku 09 dan tidak diulang panjang lebar di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat kombinasi linear dari Subbab 1.D dan membuktikan Subbab 5.A–5.B secara tuntas. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>D. Teknik buang sembilan (casting out nines) untuk percepatan uji</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada teknik mencoret digit atau pasangan digit berjumlah 9 agar penjumlahan sangat ringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teknik buang sembilan untuk menguji keterbagian oleh 9 dan 3 pada bilangan sangat panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip bahwa membuang angka $9$ atau kelompok digit berjumlah $9$ tidak mengubah sisa pembagian terhadap 9 maupun 3; penerapan pada bilangan belasan digit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $d_i + d_j = 9$ (atau $d_k = 9$), membuang pasangan tersebut menggeser jumlah digit sebesar $-9$, sehingga sisa terhadap $9$ dan $3$ tetap invarian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai digit dari kiri ke kanan: coret setiap angka $9$, angka $0$, serta pasangan atau tiga angka yang jumlahnya tepat $9$ (seperti $1+8$, $2+7$, $3+6$, $4+5$, $2+3+4$). Jumlahkan hanya digit yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $9.817.263.458$ terhadap 9. Coret `9`; coret `8+1`; coret `7+2`; coret `6+3`; coret `4+5`. Hanya tersisa `8`! Jadi bilangan tidak habis dibagi 9 (dan juga tidak habis dibagi 3 karena $3 \nmid 8$). Latihan: Gunakan buang sembilan untuk menguji $395.462.718$ terhadap 3 dan 9. Kunci: coret `9`, `3+6`, `5+4`, `2+7`, `1+8`, sisa $0$ $\rightarrow$ habis dibagi 9 dan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik coret terbatas pada uji 3 dan 9; penerapan buang sembilan untuk mengecek hasil perkalian dibahas pada Subbab 13.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perhitungan Subbab 5.A–5.B dan mempersiapkan perhitungan sisa pada Subbab 5.E. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan sisa pembagian terhadap 3 dan 9 dari jumlah digit</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada menghitung sisa eksak $n \bmod 3$ dan $n \bmod 9$ menggunakan jumlah digit dan buang sembilan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sisa pembagian bilangan bulat positif terhadap 3 dan 9 tanpa melakukan pembagian bersusun.</p>

  <h4>Poin bahasan</h4>
  <p>Invariansi sisa: $n$ dan $S(n)$ memiliki sisa yang persis sama saat dibagi 3 maupun 9; kasus bilangan sangat besar atau bilangan berpangkat digit; konsekuensi bahwa selisih bilangan dan jumlah digitnya selalu kelipatan 9.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge 0$: $n \bmod 9 = S(n) \bmod 9$ dan $n \bmod 3 = S(n) \bmod 3$. Di samping itu, $9 \mid (n - S(n))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teknik buang sembilan hingga tersisa jumlah kecil $s < 9$. Untuk pembagi 9, sisa adalah $s$ (atau $0$ jika tersisa 9). Untuk pembagi 3, ambil $s \bmod 3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $8.917.243$ dibagi $9$ dan $3$. Buang sembilan: coret `9`, `8+1`, `7+2`, tersisa $4+3 = 7$. Maka dibagi 9 sisanya $7$, dan dibagi 3 sisanya $7 \bmod 3 = 1$. Latihan: Bilangan $A$ terdiri dari angka $5$ yang ditulis berurutan sebanyak $100$ kali ($555\dots 5$). Tentukan sisanya jika dibagi $9$ dan $3$. Kunci: $S(A) = 100 \times 5 = 500$; $S(500) = 5+0+0 = 5$. Sisa bagi 9 adalah $5$, sisa bagi 3 adalah $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi 3 dan 9; penghitungan sisa pangkat umum dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan menghubungkan bukti Subbab 5.C dan teknik Subbab 5.D untuk mencari sisa eksak. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterbagian oleh 11</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aturan selisih selang-seling untuk pembagi 11, penanganan selisih negatif, pembuktiannya, serta metode blok dua digit.</p>

  <details>
  <summary><h3>A. Uji selisih jumlah digit posisi ganjil dan genap</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada prosedur dasar penjumlahan digit posisi ganjil dan genap secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah suatu bilangan bulat habis dibagi 11 menggunakan selisih jumlah digit selang-seling.</p>

  <h4>Poin bahasan</h4>
  <p>Pengelompokan digit dari kanan: posisi ganjil ($d_0, d_2, d_4, \dots$) dan posisi genap ($d_1, d_3, d_5, \dots$); perhitungan jumlah masing-masing kelompok ($G_1$ dan $G_2$) dan selisihnya $|G_1 - G_2|$; syarat selisih habis dibagi 11 (termasuk $0$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$11 \mid n \iff 11 \mid (d_0 - d_1 + d_2 - d_3 + \dots)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai digit dari paling kanan sebagai posisi 1, 2, 3, dst. Jumlahkan digit di posisi ganjil ($G_{\text{ganjil}}$) dan posisi genap ($G_{\text{genap}}$). Hitung $G_{\text{ganjil}} - G_{\text{genap}}$. Jika hasilnya $0$ atau kelipatan 11 (seperti $\pm 11, \pm 22$), maka $11 \mid n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $918.082$. Dari kanan: posisi ganjil $2 + 0 + 1 = 3$; posisi genap $8 + 8 + 9 = 25$. Selisih: $3 - 25 = -22$. Karena $11 \mid -22$, maka $11 \mid 918.082$ ($918.082 = 11 \times 83.462$). Latihan: Tentukan nilai digit $a$ agar $74a.529$ habis dibagi 11. Kunci: dari kanan, posisi ganjil $9+5+4 = 18$, posisi genap $2+a+7 = 9+a$. Selisih $18 - (9+a) = 9 - a$. Agar kelipatan 11, $9 - a = 0 \implies a = 9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aturan selisih selang-seling; kasus selisih yang digunakan untuk menentukan sisa non-nol dirinci pada Subbab 6.B dan 6.E.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan deret uji keterbagian setelah Bab 5 dan merujuk pada Burton (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan selisih negatif atau nol pada uji 11</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kejelasan arah pengurangan dan arti selisih $0$ maupun negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan tanda saat menentukan keterbagian oleh 11 ketika jumlah posisi genap lebih besar daripada posisi ganjil.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa nol selalu habis dibagi 11 ($0 = 11 \times 0$); kapan arah pengurangan boleh dibalik (hanya untuk uji ya/tidak) dan kapan tidak boleh dibalik (saat mencari sisa asli).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk uji habis dibagi ($r=0$), $11 \mid (G_{\text{ganjil}} - G_{\text{genap}}) \iff 11 \mid |G_{\text{ganjil}} - G_{\text{genap}}|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hanya ingin menjawab ya/tidak habis dibagi 11, kurangkan jumlah yang lebih kecil dari yang lebih besar, lalu cek apakah $0, 11, 22, \dots$. Namun jika ingin mencari sisa pembagian, wajib mempertahankan urutan $G_{\text{ganjil}} - G_{\text{genap}}$ (dari kanan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $2.838$, dari kanan $G_{\text{ganjil}} = 8 + 8 = 16$ dan $G_{\text{genap}} = 3 + 2 = 5$, selisih $11$ (habis). Pada $3.828$, $G_{\text{ganjil}} = 8 + 8 = 16$ dan $G_{\text{genap}} = 2 + 3 = 5$, selisih $11$. Pada $1.320$, $G_{\text{ganjil}} = 0 + 3 = 3$ dan $G_{\text{genap}} = 2 + 1 = 3$, selisih $0$, sehingga $11 \mid 1.320$. Latihan: Periksa $49.379$: berapa selisihnya dan apakah habis dibagi 11? Kunci: dari kanan $(9+3+4) - (7+9) = 16 - 16 = 0$, habis dibagi 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan sisa non-nol yang bernilai negatif pada selisih dituntaskan pada Subbab 6.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan sumber kesalahan paling sering dari Subbab 6.A. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>C. Pembuktian berbasis identitas pangkat sepuluh selang-seling</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada bukti aljabar tanda positif-negatif bergantian pada pembagi 11.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan aturan uji 11 menggunakan pola $10^k - (-1)^k$ yang selalu habis dibagi 11.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas $10^1 + 1 = 11$, $10^2 - 1 = 99 = 11 \times 9$, $10^3 + 1 = 1.001 = 11 \times 91$, $10^4 - 1 = 9.999 = 11 \times 909$; penguraian $n = \sum d_i (10^i - (-1)^i) + \sum (-1)^i d_i$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$10^i \equiv (-1)^i \pmod{11}$, sehingga $11 \mid (10^i - (-1)^i)$ untuk setiap $i \ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bilangan 4 digit $\overline{abcd}$, tulis $1000a + 100b + 10c + d = (1001a + 99b + 11c) + (d - c + b - a)$. Karena $11$ membagi $1001$, $99$, dan $11$, keterbagian $\overline{abcd}$ oleh 11 sama persis dengan keterbagian $(d - c + b - a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $5.291 = 5(1.001 - 1) + 2(99 + 1) + 9(11 - 1) + 1 = (5\times 1001 + 2\times 99 + 9\times 11) + (1 - 9 + 2 - 5)$. Suku depan kelipatan 11; suku belakang $-11$ kelipatan 11, jadi $11 \mid 5.291$. Latihan: Buktikan mengapa pola $d - c + b - a$ menghasilkan tanda minus pada digit puluhan ($c$) dan ribuan ($a$). Kunci: karena $10 = 11 - 1$ dan $1.000 = 1.001 - 1$, keduanya menyisakan koefisien $-1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Masih memakai notasi penguraian aljabar biasa sebelum notasi modulo formal didalami di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan aljabar bagi Subbab 5.C dan menjelaskan mengapa arah penandaan posisi dimulai dari kanan ($d_0$ bertanda $+$). Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>D. Metode pemotongan dua digit dari kanan (blok 100 = 99 + 1)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada alternatif cepat uji 11 dengan memotong dan menjumlahkan dua digit sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian oleh 11 pada bilangan panjang dengan memecahnya menjadi blok-blok dua digit dari kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta $100 = 99 + 1 = 11(9) + 1$, sehingga setiap pergeseran $100$ mempertahankan sisa terhadap 11; pengelompokan bilangan menjadi pasangan dua digit dari kanan lalu dijumlahkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$n = \sum_{j=0}^{m} B_j \cdot 100^j$, di mana $11 \mid (100^j - 1)$, sehingga $n \equiv \sum_{j=0}^{m} B_j \pmod{11}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi bilangan menjadi blok dua digit dari kanan ke kiri (blok paling kiri boleh 1 atau 2 digit). Jumlahkan seluruh blok itu. Jika hasilnya kelipatan 11, bilangan asli habis dibagi 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $31.427.858$. Blok dari kanan: $58 + 78 + 42 + 31 = 209$. Ulangi pada $209$: blok $09 + 2 = 11$. Karena $11 \mid 11$, maka $11 \mid 31.427.858$. Latihan: Uji $6.483.719$ menggunakan metode blok dua digit. Kunci: $19 + 37 + 48 + 6 = 110$, lalu $10 + 1 = 11$, jadi habis dibagi 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi 11 dan 99 (dibahas di Subbab 13.D); pembagi 7 dan 13 memakai blok tiga digit (Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alat cek silang bagi Subbab 6.A dan menjadi jembatan ke metode blok tiga digit pada Subbab 7.C. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan sisa pembagian terhadap 11 secara tepat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan tanda agar sisa pembagian terhadap 11 tidak terbalik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian eksak ($0 \le r < 11$) untuk sebarang bilangan bulat positif terhadap pembagi 11.</p>

  <h4>Poin bahasan</h4>
  <p>Kewajiban memulai penjumlahan positif dari digit satuan ($d_0$); rumus $S_{\text{alt}} = (d_0 + d_2 + \dots) - (d_1 + d_3 + \dots)$; konversi jika $S_{\text{alt}} < 0$ atau $S_{\text{alt}} \ge 11$ melalui Algoritma Pembagian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$n \bmod 11 = (G_{\text{ganjil dari kanan}} - G_{\text{genap dari kanan}}) \bmod 11$ dengan $0 \le r < 11$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $S_{\text{alt}} = G_{\text{ganjil}} - G_{\text{genap}}$ (wajib posisi satuan bertanda $+$). Atau lebih aman lagi, gunakan penjumlahan blok dua digit dari kanan (Subbab 6.D) yang semuanya bertanda positif, lalu bagi hasil akhirnya dengan 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $5.432$ dibagi $11$. Cara 1 (selang-seling dari kanan): $(2 + 4) - (3 + 5) = 6 - 8 = -2$. Sesuaikan ke rentang $[0, 10]$: $-2 + 11 = 9$. Cara 2 (blok dua digit): $32 + 54 = 86$, dan $86 = 11(7) + 9$, sisa $9$! Keduanya konsisten. Latihan: Tentukan sisa $91.825$ dibagi $11$. Kunci: blok dua digit $25 + 18 + 9 = 52$; $52 = 11(4) + 8$, jadi sisanya $8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bilangan non-negatif; untuk bilangan negatif ikuti langkah Subbab 2.C setelah mendapat sisa bagian positifnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan prosedur antibalik tanda yang sangat berguna pada uji digit periksa ISBN-10 di Subbab 12.C. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

</details>
<details>
<summary><h2>Bab 7: Keterbagian oleh 7, 13, dan Uji Blok Ribuan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas metode pemotongan digit satuan serta pemanfaatan sifat istimewa $1.001 = 7 \times 11 \times 13$ untuk menguji pembagi 7 dan 13.</p>

  <details>
  <summary><h3>A. Metode pemotongan digit satuan untuk pembagi 7 (a - 2b)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada algoritma pemangkasan berulang dengan pengurangan dua kali digit satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian bilangan oleh 7 melalui pemotongan bertahap digit paling kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan $n = 10a + b$; pembuktian bahwa $7 \mid (10a + b) \iff 7 \mid (a - 2b)$ karena $10a + b = 10(a - 2b) + 21b$; pengulangan langkah hingga tersisa satu atau dua digit; penanganan nilai negatif seperti $-7$ atau $-14$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$7 \mid (10a + b) \iff 7 \mid (a - 2b)$, dengan $b = d_0$ (digit satuan) dan $a$ adalah bilangan dari digit tersisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan digit satuan $b$, kalikan $2b$, lalu kurangkan dari sisa digit depan ($a - 2b$). Ulangi hingga mudah dikenali sebagai kelipatan 7 (termasuk $0, -7, -14$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $3.458$ terhadap 7. Langkah 1: $345 - 2(8) = 329$. Langkah 2: $32 - 2(9) = 14$. Karena $7 \mid 14$, maka $7 \mid 3.458$ ($3.458 = 7 \times 494$). Latihan: Gunakan metode $a - 2b$ untuk menguji $2.583$ dan $1.094$. Kunci: $258 - 6 = 252 \rightarrow 25 - 4 = 21$ (habis dibagi 7); $109 - 8 = 101 \rightarrow 10 - 2 = 8$ (tidak habis).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji status habis dibagi 7; nilai akhir $a - 2b$ bukan sisa pembagian asli terhadap 7 (dijelaskan pada Subbab 7.E).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan uji 7 bagi Bab 6 dan merujuk pada Burton, *Elementary Number Theory* (2011), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Metode pemotongan digit satuan untuk pembagi 13 (a + 4b)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada algoritma pemangkasan berulang dengan penjumlahan empat kali digit satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian bilangan bulat oleh 13 dengan metode $a + 4b$ dan memahami bukti aljabarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan $n = 10a + b$; pembuktian bahwa $13 \mid (10a + b) \iff 13 \mid (a + 4b)$ dari $4(10a + b) = 39a + (a + 4b)$; alternatif pengurangan $a - 9b$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$13 \mid (10a + b) \iff 13 \mid (a + 4b)$, karena $13 \mid 39a$ dan $\gcd(4, 13) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Potong digit satuan $b$, kalikan $4b$, lalu jumlahkan dengan sisa digit di depannya ($a + 4b$). Ulangi hingga mendapat bilangan kecil seperti $13, 26, 39, 52$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $2.847$ terhadap 13. Langkah 1: $284 + 4(7) = 312$. Langkah 2: $31 + 4(2) = 39$. Karena $13 \mid 39$, maka $13 \mid 2.847$ ($2.847 = 13 \times 219$). Latihan: Uji $4.953$ dan $1.825$ dengan aturan $a + 4b$. Kunci: $495 + 12 = 507 \rightarrow 50 + 28 = 78 = 13 \times 6$ (habis); $182 + 20 = 202 \rightarrow 20 + 8 = 28$ (tidak habis).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengujian ya/tidak untuk pembagi 13; tidak digunakan langsung untuk mencari sisa tanpa transformasi balik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 7.A dengan pola koefisien pemotongan yang simetris. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>C. Metode selisih blok tiga digit untuk 7, 11, dan 13</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemanfaatan identitas $1.001 = 7 \times 11 \times 13$ pada bilangan besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan uji keterbagian oleh 7, 11, dan 13 sekaligus pada bilangan ratusan ribu hingga miliaran.</p>

  <h4>Poin bahasan</h4>
  <p>Pengelompokan blok 3 digit dari kanan: $n = B_0 + B_1 \cdot 10^3 + B_2 \cdot 10^6 + \dots$; fakta $1.000 \equiv -1 \pmod{1.001}$; penjumlahan selang-seling blok 3 digit ($B_0 - B_1 + B_2 - \dots$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$n \equiv B_0 - B_1 + B_2 - B_3 + \dots \pmod{1.001}$, dan karena $1.001 = 7 \times 11 \times 13$, sisa terhadap 7, 11, dan 13 ikut terpelihara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah bilangan menjadi kelompok 3 digit dari kanan. Hitung $(B_0 + B_2 + \dots) - (B_1 + B_3 + \dots)$. Uji hasil selisih kecil tersebut terhadap 7, 11, dan 13.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $24.681.307$. Blok dari kanan: $307$, $681$, $24$. Selisih selang-seling: $(307 + 24) - 681 = 331 - 681 = -350$. Karena $7 \mid (-350)$ ($-350 = 7 \times -50$), $11 \nmid (-350)$, dan $13 \nmid (-350)$, maka $24.681.307$ habis dibagi 7 tetapi tidak habis dibagi 11 maupun 13. Latihan: Gunakan blok 3 digit untuk menguji $8.008.013$ terhadap 7, 11, dan 13. Kunci: $(013 + 8) - 008 = 13$, jadi hanya habis dibagi 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Efektif untuk bilangan dengan $\ge 4$ digit; untuk bilangan 3 digit langsung dibagi atau diuji dengan Subbab 7.A–7.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan gagasan blok dari Subbab 6.D dengan kebutuhan uji 7 dan 13 sekaligus. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan strategi uji 7 dan 13 sesuai panjang bilangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada efisiensi memilih algoritma antara pemotongan satuan, blok tiga digit, atau pembagian langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode uji keterbagian paling ringkas dan minim risiko salah hitung berdasarkan panjang digit bilangan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan jumlah langkah: bilangan $\le 3$ digit (pembagian langsung atau $a-2b$ satu kali), $4$–$5$ digit (pemotongan $a-2b$ atau blok 3 digit), $\ge 6$ digit (blok 3 digit $1.001$ jauh lebih cepat); pengurangan kelipatan jelas terlebih dahulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi langkah: untuk $d$ digit, metode $a-2b$ butuh $d-2$ langkah; metode blok 3 digit langsung mereduksi $d$ digit menjadi $\le 3$ digit dalam satu penjumlahan selang-seling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika bilangan memiliki 6 digit atau lebih, selalu dahulukan blok 3 digit (Subbab 7.C) hingga tersisa maksimal 3 digit, baru gunakan $a-2b$ atau $a+4b$ atau bagi langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji $100.000.007$ terhadap 7. Dengan $a-2b$ butuh 8 langkah berulang; dengan blok 3 digit: $007 - 000 + 100 = 107$. Lalu $10 - 2(7) = -4$, langsung tahu tidak habis dibagi 7 (hanya 2 langkah!). Latihan: Pilih metode tercepat untuk menguji $49.147.028$ terhadap 7. Kunci: blok 3 digit $(028 + 49) - 147 = 77 - 147 = -70$, langsung terlihat habis dibagi 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembagi 7 dan 13; strategi gabungan seluruh pembagi dibahas lengkap pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Subbab 7.A, 7.B, dan 7.C sebelum membahas jebakan sisa pada Subbab 7.E. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>E. Kehati-hatian menentukan sisa saat memakai metode pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada alasan mengapa metode $a-2b$ dan $a+4b$ tidak mempertahankan nilai sisa asli.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kekeliruan membaca sisa dari metode pemotongan satuan dan mengetahui cara aman mencari sisa bagi 7 atau 13.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor pengali tersembunyi ($10 \equiv -2^{-1} \pmod 7$ dan $4 \times 10 \equiv 1 \pmod{13}$) yang mengubah sisa non-nol; kontras dengan metode blok $1.001$ yang benar-benar mempertahankan sisa terhadap 7, 11, dan 13.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n = 10a + b$, maka $a - 2b \equiv (-2)(10a + b) \pmod 7$, sehingga $n \bmod 7 \ne (a - 2b) \bmod 7$ saat sisa $\ne 0$. Sebaliknya, $(B_0 - B_1 + B_2 - \dots) \bmod 7 = n \bmod 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah memakai $a - 2b$ atau $a + 4b$ untuk mencari sisa non-nol! Gunakan metode blok 3 digit (Subbab 7.C) untuk mereduksi ke bilangan kecil $S$, lalu bagi $S$ dengan 7 atau 13 (dengan memperhatikan tanda jika $S < 0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $23$: $2 - 2(3) = -4$, padahal $23 = 7(3) + 2$ (sisa asli $2$, bukan $-4 \equiv 3$). Jika memakai blok 3 digit untuk $14.023$ dibagi 7: $023 - 014 = 9$, dan $9 = 7(1) + 2$, sisa asli tepat $2$! Latihan: Tentukan sisa $5.018$ dibagi 13 menggunakan blok 3 digit. Kunci: $018 - 005 = 13 \rightarrow$ sisa $0$; untuk $5.020$: $020 - 005 = 15 \rightarrow$ sisa $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada perbandingan pelestarian sisa metode pemotongan vs blok 3 digit; invers modulo formal dibahas di buku teori bilangan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi rujukan utama bagi kesalahan lazim pada Subbab 14.E. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Keterbagian oleh Bilangan Komposit Saling Prima (6, 12, 15, 18, 36, 45)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan dua uji keterbagian dasar untuk menguji pembagi komposit yang faktornya saling prima (koprima).</p>

  <details>
  <summary><h3>A. Prinsip syarat ganda pada pembagi komposit koprima</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada syarat $\gcd(p, q) = 1$ agar uji gabungan sahih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan dua syarat keterbagian boleh digabung untuk menguji keterbagian oleh hasil kalinya.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema keterbagian bersama: jika $p \mid n$, $q \mid n$, dan $\gcd(p, q) = 1$, maka $(pq) \mid n$; konsep dua bilangan tidak punya pembagi persekutuan selain 1 (saling prima / koprima).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\gcd(p, q) = 1$, maka $(pq) \mid n \iff (p \mid n \land q \mid n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah pembagi komposit $m$ menjadi dua faktor $p \times q$ yang tidak memiliki faktor persekutuan lebih dari 1 dan masing-masing sudah memiliki aturan uji cepat (dari Bab 3–7). Uji kedua syarat secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menguji pembagi $30$, pecah menjadi $30 = 3 \times 10$ (keduanya koprima, $\gcd(3, 10) = 1$). Jadi $30 \mid n$ cukup diuji dengan: digit terakhir $0$ dan jumlah digit kelipatan 3. Latihan: Pilih pasangan faktor koprima terbaik untuk menguji pembagi $72$ dan $55$. Kunci: $72 = 8 \times 9$ ($\gcd(8,9)=1$); $55 = 5 \times 11$ ($\gcd(5,11)=1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan koprima hanya dipakai sebagai syarat sahnya uji pembagi gabungan; algoritma Euklides untuk FPB dibahas penuh di Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh subbab dalam Bab 8 dan merujuk Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>B. Uji keterbagian oleh 6 (syarat 2 dan 3) dan 12 (syarat 3 dan 4)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada dua pembagi komposit yang paling sering dijumpai: 6 dan 12.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian bilangan oleh 6 dan 12 dengan memeriksa dua syarat sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Uji 6: genap ($2 \mid n$) dan jumlah digit kelipatan 3 ($3 \mid n$); uji 12: jumlah digit kelipatan 3 ($3 \mid n$) dan dua digit terakhir kelipatan 4 ($4 \mid n$); alasan memilih $(3,4)$ bukan $(2,6)$ untuk pembagi 12.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$6 \mid n \iff (2 \mid n \land 3 \mid n)$; $12 \mid n \iff (3 \mid n \land 4 \mid n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk uji 6, cek digit satuan genap dulu baru jumlahkan digit. Untuk uji 12, cek dua digit terakhir habis dibagi 4 dulu baru cek jumlah digit habis dibagi 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $4.356$ terhadap 6 dan 12. Dua digit akhir $56$ habis dibagi 4 (dan genap); jumlah digit $4+3+5+6 = 18$ habis dibagi 3. Karena memenuhi syarat 3 dan 4, maka $4.356$ habis dibagi 12 sekaligus habis dibagi 6. Bandingkan dengan $4.350$: habis dibagi 6 ($0$ genap, jumlah $12$), tetapi tidak habis dibagi 12 ($4 \nmid 50$). Latihan: Uji apakah $71.436$ habis dibagi 12. Kunci: $4 \mid 36$ dan $3 \mid (7+1+4+3+6=21)$, jadi ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi 6 dan 12; kombinasi dengan pembagi 5 atau 9 dibahas pada Subbab 8.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 3.A, 4.A, dan 5.A secara terpadu, selaras dengan OpenStax *Prealgebra 2e* (2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>C. Uji keterbagian oleh 15, 18, 36, dan 45</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perluasan uji syarat ganda ke pembagi 15, 18, 36, dan 45.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pasangan faktor koprima yang tepat dan menguji keterbagian oleh 15, 18, 36, dan 45.</p>

  <h4>Poin bahasan</h4>
  <p>Pasangan koprima: $15 = 3 \times 5$; $18 = 2 \times 9$; $36 = 4 \times 9$; $45 = 5 \times 9$; penekanan bahwa pada uji 18, 36, dan 45 syarat jumlah digit harus habis dibagi 9 (bukan sekadar 3).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$15 \mid n \iff 3\mid n \land 5\mid n$; $18 \mid n \iff 2\mid n \land 9\mid n$; $36 \mid n \iff 4\mid n \land 9\mid n$; $45 \mid n \iff 5\mid n \land 9\mid n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji syarat digit akhir/blok akhir terlebih dahulu (pembagi $2, 4,$ atau $5$) karena membatasi kandidat secara langsung, lalu lanjutkan dengan syarat jumlah digit ($3$ atau $9$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $83.160$ terhadap 36 dan 45. Dua digit akhir $60$: $4 \mid 60$ dan $5 \mid 60$. Jumlah digit $8+3+1+6+0 = 18$: $9 \mid 18$. Jadi $83.160$ habis dibagi 36 maupun 45! Latihan: Manakah dari $24.135$ dan $24.165$ yang habis dibagi 45? Kunci: keduanya berakhiran 5; jumlah digit $24.135 = 15$ (gagal bagi 9), jumlah digit $24.165 = 18$ (habis dibagi 9) $\rightarrow$ hanya $24.165$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penentuan habis dibagi; mencari sisa pembagian terhadap bilangan komposit seperti 36 tidak bisa langsung dari sisa komponennya tanpa Teorema Sisa Tiongkok.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 8.B dan menjadi modal utama untuk soal digit hilang pada Subbab 8.E. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya memecah pembagi menjadi faktor tidak saling prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada contoh tandingan mengapa pasangan faktor non-koprima menghasilkan kesimpulan salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari jebakan memecah pembagi komposit menjadi dua faktor yang masih berbagi faktor persekutuan.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh tandingan $12$ dipecah $2 \times 6$ (bilangan $18$ habis dibagi 2 dan 6 tetapi tidak habis dibagi 12); contoh $24$ dipecah $4 \times 6$ (bilangan $36$ habis dibagi 4 dan 6 tetapi tidak habis dibagi 24) vs pasangan sahih $3 \times 8$; akar masalah pada kelipatan persekutuan terkecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\gcd(p, q) = d > 1$, maka $(p \mid n \land q \mid n)$ hanya menjamin $\operatorname{KPK}(p, q) \mid n$, di mana $\operatorname{KPK}(p, q) = pq/d < pq$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memecah pembagi $m = p \times q$, selalu periksa apakah $p$ dan $q$ masih bisa dibagi bilangan yang sama selain 1. Jika ya (seperti 4 dan 6 sama-sama genap), tolak pasangan itu dan cari pasangan yang saling prima (seperti 3 dan 8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji $24 \mid 108$. Jika keliru memakai $4$ dan $6$: $4 \mid 108$ ($108 = 4 \times 27$) dan $6 \mid 108$ ($108 = 6 \times 18$), padahal $24 \nmid 108$ ($108 = 24 \times 4 + 12$)! Uji yang sahih memakai $3$ dan $8$: $8 \nmid 108$, langsung ketahuan gagal. Latihan: Jelaskan mengapa uji $18$ tidak boleh dipecah menjadi $3$ dan $6$, dan berikan bilangan contoh tandingan. Kunci: $\gcd(3, 6) = 3 > 1$; bilangan $12$ habis dibagi 3 dan 6 tetapi tidak habis dibagi 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas KPK hanya sebatas contoh tandingan untuk mencegah kekeliruan pemecahan faktor; studi KPK lengkap dibahas di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan syarat $\gcd(p, q) = 1$ dari Subbab 8.A dan menjadi rujukan langsung bagi Subbab 14.D. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan digit hilang (missing digit) menggunakan syarat ganda</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada strategi sistematis mencari satu atau dua digit yang belum diketahui.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan semua nilai digit hilang pada bilangan bercelah agar memenuhi syarat keterbagian komposit.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan penyempitan kandidat: kunci digit posisi satuan/puluhan terlebih dahulu (dari syarat 2, 4, 5, 8, atau 10), baru hitung digit lainnya dengan syarat jumlah digit (3 atau 9) atau selang-seling (11).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan $\overline{a73b}$ habis dibagi $m = p \times q$, tentukan himpunan kandidat $b$ dari pembagi lokal ($2, 4, 5$), lalu substitusi ke pembagi global ($3, 9, 11$) untuk mencari $a$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Terapkan uji digit akhir untuk membatasi digit paling kanan ke 1–5 kemungkinan saja. Langkah 2: Uji setiap kemungkinan ke dalam rumus jumlah digit atau uji 11 untuk menemukan pasangan digit yang tersisa (ingat $0 \le d \le 9$, dan digit terdepan $\ne 0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan semua pasangan $(a, b)$ agar bilangan 5 digit $\overline{a574b}$ habis dibagi $36$ ($4 \times 9$). Langkah 1: syarat $4 \mid \overline{4b}$ memaksa $b \in \{0, 4, 8\}$. Langkah 2: syarat $9 \mid (a + 5 + 7 + 4 + b) = a + 16 + b$ dengan $1 \le a \le 9$: jika $b=0 \implies a=2$; jika $b=4 \implies a+20 \implies a=7$; jika $b=8 \implies a+24 \implies a=3$. Jadi ada 3 solusi: $25.740, 75.744, 35.748$. Latihan: Cari $(x, y)$ agar $\overline{6x45y}$ habis dibagi $45$. Kunci: $5 \mid y \implies y \in \{0, 5\}$; untuk $y=0$, $6+x+4+5+0 = 15+x \implies x=3$; untuk $y=5$, $20+x \implies x=7$. Solusi: $(3,0)$ dan $(7,5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi jumlah digit hilang maksimal 2 digit; sistem persamaan modular multivariabel dibahas di aljabar bilangan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebagai aplikasi langsung kombinasi uji lokal dan global dari Bab 3–6. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4.</p>

  </details>

  <details>
  <summary><h3>F. Uji keterbagian oleh 24, 30, dan 72 sebagai kombinasi koprima</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembagi komposit yang lebih besar ($24, 30, 72$) dengan memilih faktor koprima yang optimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip syarat ganda pada pembagi $24 = 3	imes 8$, $30 = 3	imes 10$, dan $72 = 8	imes 9$.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan faktor $(3, 8)$ untuk $24$, $(3, 10)$ untuk $30$, dan $(8, 9)$ untuk $72$; urutan uji dari syarat digit/blok akhir ke jumlah digit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$24 \mid n \iff (3 \mid n \land 8 \mid n)$; $30 \mid n \iff (3 \mid n \land 10 \mid n)$; $72 \mid n \iff (8 \mid n \land 9 \mid n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk uji 24 dan 72, periksa 3 digit terakhir terhadap 8 terlebih dahulu; untuk uji 30, cek digit satuan $0$ terlebih dahulu. Baru lanjutkan dengan uji jumlah digit (3 atau 9).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $51.480$ terhadap $24, 30,$ dan $72$. Akhir `0` dan jumlah digit $5+1+4+8+0=18$ ($3\mid 18$ dan $9\mid 18$) $	o$ lolos $30$. Tiga digit akhir `480` ($8\mid 480$ karena $480=8	imes 60$) $	o$ lolos $24$ dan $72$ juga! Latihan: Uji apakah $14.328$ habis dibagi $72$. Kunci: akhir `328` ($3$ ganjil, $28+4=32$, $8\mid 32$) dan $1+4+3+2+8=18$ ($9\mid 18$) $	o$ ya, habis dibagi $72$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi komposit dua faktor koprima hingga $72$.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan perluasan praktis dari Subbab 8.C–8.E, selaras dengan Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aritmetika Sisa dan Kekongruenan Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bahasa kekongruenan modulo $m$ untuk menyederhanakan perhitungan sisa pada operasi penjumlahan, pengurangan, perkalian, dan perpangkatan.</p>

  <details>
  <summary><h3>A. Pengertian sisa yang sama dan notasi a kongruen b mod m</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada definisi formal kekongruenan dua bilangan bulat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami arti $a \equiv b \pmod m$ baik melalui kesamaan sisa maupun melalui selisih yang habis dibagi $m$.</p>

  <h4>Poin bahasan</h4>
  <p>Dua definisi ekuivalen: (1) $a$ dan $b$ memiliki sisa sama saat dibagi $m > 0$; (2) $m \mid (a - b)$; pembacaan tanda $\equiv$ dan arti modulus $m$; sifat refleksif, simetris, dan transitif kekongruenan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$a \equiv b \pmod m \iff m \mid (a - b)$, dengan $m \in \mathbb{Z}^+$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa $a \equiv b \pmod m$, hitung selisih $a - b$ dan uji apakah $m \mid (a - b)$. Jika ya, keduanya kongruen modulo $m$; jika tidak, tulis $a \not\equiv b \pmod m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $47 \equiv 12 \pmod 7$ bernilai benar karena $47 - 12 = 35$ dan $7 \mid 35$ (keduanya bersisa $5$ jika dibagi 7). Demikian pula $-3 \equiv 11 \pmod 7$ benar karena $-3 - 11 = -14$ habis dibagi 7. Latihan: Tentukan nilai $m > 1$ yang membuat $53 \equiv 17 \pmod m$ benar. Kunci: $53 - 17 = 36$, maka semua pembagi positif dari $36$ yang $> 1$ ($2, 3, 4, 6, 9, 12, 18, 36$) memenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada definisi dan verifikasi kekongruenan; tidak membahas persamaan kongruensi linear $ax \equiv b \pmod m$ dan invers modulo.</p>

  <h4>Keterkaitan</h4>
  <p>Menformalkan gagasan kelas sisa dari Subbab 2.D dan merujuk langsung pada Burton (2011), Bab 4 (§4.1–§4.2).</p>

  </details>

  <details>
  <summary><h3>B. Himpunan residu terkecil {0, 1, ..., m - 1}</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sistem perwakilan tunggal sisa non-negatif untuk setiap bilangan bulat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi sebarang bilangan bulat (positif atau negatif) ke residu non-negatif terkecilnya modulo $m$.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi himpunan residu terkecil $\{0, 1, 2, \dots, m-1\}$; setiap bilangan bulat kongruen dengan tepat satu anggota himpunan ini; pergeseran berulang $+m$ atau $-m$ pada garis bilangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $a \in \mathbb{Z}$, terdapat tepat satu $r \in \{0, 1, \dots, m-1\}$ sehingga $a \equiv r \pmod m$, yakni sisa $r$ dari Algoritma Pembagian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bilangan positif besar, kurangi kelipatan $m$ terdekat di bawahnya. Untuk bilangan negatif kecil, tambahkan kelipatan $m$ secukupnya hingga masuk ke rentang $0 \le r < m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam modulo $9$, residu terkecil dari $50$ adalah $5$ ($50 = 9(5) + 5$), sedangkan residu terkecil dari $-20$ adalah $7$ (karena $-20 + 3(9) = 7$). Latihan: Tentukan residu terkecil dari $100$, $-1$, dan $-45$ dalam modulo $11$. Kunci: $100 \equiv 1$; $-1 \equiv 10$; $-45 + 55 = 10 \implies -45 \equiv 10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas himpunan residu tereduksi ($\phi(m)$) atau residu simetris secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 2.C (sisa bilangan negatif) dengan bahasa modulo dari Subbab 9.A. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.2.</p>

  </details>

  <details>
  <summary><h3>C. Sifat penjumlahan dan pengurangan pada aritmetika sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kekekalan kekongruenan terhadap operasi tambah dan kurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa hasil penjumlahan dan pengurangan bilangan besar tanpa menjumlahkan atau mengurangkan bilangan aslinya.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema: jika $a \equiv b \pmod m$ dan $c \equiv d \pmod m$, maka $a + c \equiv b + d \pmod m$ dan $a - c \equiv b - d \pmod m$; bukti singkat menggunakan sifat kombinasi linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$(a \pm c) \bmod m = ((a \bmod m) \pm (c \bmod m)) \bmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap suku dengan residu terkecilnya (atau residu negatif yang dekat dengan nol agar lebih ringan), lakukan penjumlahan atau pengurangan pada angka kecil itu, lalu reduksi kembali ke rentang $[0, m-1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $(9.004 + 6.005 - 3.007)$ dibagi $9$. Residu masing-masing modulo $9$: $4 + 5 - 7 = 2$. Jadi sisa seluruhnya tepat $2$. Latihan: Tentukan residu terkecil dari $(1.235 - 879 + 412) \bmod 5$. Kunci: gunakan digit satuan $\rightarrow (0 - 4 + 2) = -2 \equiv 3 \pmod 5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya melibatkan penjumlahan dan pengurangan terhingga; deret tak hingga tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 9.A–9.B dan mempersiapkan sifat perkalian pada Subbab 9.D. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.2.</p>

  </details>

  <details>
  <summary><h3>D. Sifat perkalian pada aritmetika sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kekekalan kekongruenan terhadap perkalian dan perpangkatan bilangan bulat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa hasil perkalian dan pangkat kecil bilangan besar menggunakan sifat perkalian kekongruenan.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema: jika $a \equiv b \pmod m$ dan $c \equiv d \pmod m$, maka $ac \equiv bd \pmod m$; akibat langsung untuk pangkat: $a^k \equiv b^k \pmod m$ ($k \in \mathbb{Z}^+$); peringatan bahwa pembagian kedua ruas tidak selalu sah ($ac \equiv bc \not\implies a \equiv b$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$(a \cdot c) \bmod m = ((a \bmod m) \cdot (c \bmod m)) \bmod m$, dan $a^k \equiv (a \bmod m)^k \pmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi setiap faktor ke residu terkecil (atau residu negatif kecil seperti $-1, -2$) terlebih dahulu sebelum dikalikan. Jangan pernah mencoret faktor bersama kedua ruas tanpa memeriksa $\gcd$ dengan $m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $73 \times 88$ dibagi $9$. $73 \equiv 1 \pmod 9$ dan $88 \equiv 7 \equiv -2 \pmod 9$. Maka $73 \times 88 \equiv 1 \times 7 = 7 \pmod 9$ (cek: $73 \times 88 = 6.424$, $6+4+2+4=16 \equiv 7$). Contoh peringatan pencoretan: $2 \times 3 \equiv 2 \times 6 \pmod 6$ (keduanya $0$), tetapi $3 \not\equiv 6 \pmod 6$. Latihan: Cari sisa $1.003 \times 2.006$ dibagi $5$. Kunci: $3 \times 1 = 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan pencoretan umum dengan faktor $\gcd(c, m)$ diuraikan di teori bilangan lanjutan; di sini cukup penekanan bahwa pencoretan umum tidak aman.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 9.C dan merujuk pada Burton (2011), Teorema 4.2.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi bilangan besar sebelum dikalikan atau dipangkatkan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada strategi praktis memilih residu terkecil atau residu negatif ($-1, -2$) agar hitungan sangat ringan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan perhitungan sisa dari perkalian berantai dan pangkat menengah secara cepat dan akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan memakai residu negatif (misal $m-1 \equiv -1 \pmod m$); pemecahan pangkat menggunakan sifat eksponen $(a^k)^q \cdot a^r$; reduksi bertahap pada hasil antara.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $a \equiv -1 \pmod m$, maka $a^n \equiv (-1)^n \pmod m$ ($1$ jika $n$ genap, $m-1$ jika $n$ ganjil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Reduksi basis ke angka terkecil yang dekat dengan $0$ (boleh $-1$ atau $-2$). Langkah 2: Cari pangkat kecil dari basis yang menghasilkan $1$ atau $-1$ modulo $m$. Langkah 3: Pecah eksponen besar memakai Algoritma Pembagian terhadap pangkat penolong tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan sisa $99^{2025}$ dibagi $10$ dan dibagi $5$. Karena $99 \equiv -1 \pmod{10}$, maka $99^{2025} \equiv (-1)^{2025} = -1 \equiv 9 \pmod{10}$. Dibagi $5$: $99 \equiv -1 \pmod 5 \implies (-1)^{2025} = -1 \equiv 4 \pmod 5$. Contoh lain: $2^{10} \bmod 7$: karena $2^3 = 8 \equiv 1 \pmod 7$, maka $2^{10} = (2^3)^3 \cdot 2^1 \equiv 1^3 \cdot 2 = 2 \pmod 7$. Latihan: Hitung $31^{40} \bmod 8$ dan $15^{25} \bmod 7$. Kunci: $31 \equiv -1 \pmod 8 \implies (-1)^{40} = 1$; $15 \equiv 1 \pmod 7 \implies 1^{25} = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas Teorema Kecil Fermat atau Teorema Euler secara formal; teknik siklus periodik dibahas penuh pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan jembatan langsung menuju siklus sisa pangkat pada Bab 10. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Siklus Sisa Berulang dan Digit Satuan Pangkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji pola berulang (periodik) dari sisa pembagian barisan pangkat $a^n$ serta aplikasinya pada penentuan digit satuan bilangan berpangkat besar.</p>

  <details>
  <summary><h3>A. Menemukan periode siklus sisa pangkat a^n mod m</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pengamatan pola berulang saat $n = 1, 2, 3, \dots$ direduksi modulo $m$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi panjang periode siklus sisa dari $a^n \bmod m$ dan menggunakannya untuk eksponen besar.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar nilai $a^1, a^2, a^3, \dots \pmod m$ hingga muncul pengulangan pertama; panjang periode $T$; penggunaan sisa pembagian eksponen $n \bmod T$ untuk menunjuk posisi dalam siklus; kasus siklus yang memiliki pra-periode sebelum berulang (jika $\gcd(a,m)>1$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika siklus berulang penuh sejak $n=1$ dengan periode $T$, maka $a^n \equiv a^r \pmod m$ di mana $r = n \bmod T$ (dengan $r=0$ dipetakan ke suku ke-$T$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $a^1, a^2, a^3, \dots \pmod m$ (cukup kalikan sisa sebelumnya dengan $a$ lalu mod $m$) sampai sisa kembali ke nilai awal. Catat panjang periode $T$, bagi eksponen $n$ dengan $T$, dan cocokkan sisanya ke tabel siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari $3^{100} \bmod 5$. Daftar sisa $3^n \bmod 5$: $n=1 \to 3$; $n=2 \to 9 \equiv 4$; $n=3 \to 4\times 3 = 12 \equiv 2$; $n=4 \to 2\times 3 = 6 \equiv 1$; $n=5 \to 1\times 3 = 3$ (kembali ke awal!). Periode $T = 4$. Karena $100 = 4(25) + 0$, ambil suku ke-4 dalam siklus, yaitu $1$. Jadi $3^{100} \equiv 1 \pmod 5$. Latihan: Tentukan periode dan nilai $2^{50} \bmod 5$. Kunci: siklus $2, 4, 3, 1$ ($T=4$); $50 \equiv 2 \pmod 4 \implies$ suku ke-2 = $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan panjang periode melalui fungsi $\phi(m)$ atau orde grup formal; fokus pada penemuan empiris siklus yang langsung teruji.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 9.E dan menjadi inti teknik dari seluruh Bab 10. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.2 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Pola digit satuan pangkat bilangan bulat (modulo 10)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan digit terakhir bilangan berpangkat besar dengan modulo 10.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan digit satuan dari $a^n$ untuk sembarang basis bulat positif dan eksponen besar.</p>

  <h4>Poin bahasan</h4>
  <p>Ketergantungan digit satuan $a^n$ hanya pada digit satuan $a$ (Subbab 3.E & 9.D); panjang periode tiap digit satuan $0..9$: periode 1 ($0, 1, 5, 6$), periode 2 ($4, 9$), periode 4 ($2, 3, 7, 8$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Digit satuan $a^n$ sama dengan $(d_0)^n \bmod 10$. Untuk digit $2, 3, 7, 8$, siklus berulang setiap $T = 4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil hanya digit satuan basis $d_0$. Jika $d_0 \in \{0, 1, 5, 6\}$, digit satuan tetap $d_0$ untuk $n \ge 1$. Jika $d_0 \in \{4, 9\}$, cek ganjil/genap $n$. Jika $d_0 \in \{2, 3, 7, 8\}$, bagi $n$ dengan 4 dan petakan sisa $1, 2, 3, 0$ ke pangkat $1, 2, 3, 4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan digit satuan dari $2.027^{2026} + 1.994^{99}$. Suku 1: digit satuan $7$, eksponen $2026 = 4(506) + 2 \implies 7^2 = 49 \to 9$. Suku 2: digit satuan $4$, eksponen $99$ (ganjil) $\implies 4^1 = 4$. Jumlah digit satuan: $9 + 4 = 13 \to 3$. Latihan: Tentukan digit satuan dari $18^{75}$. Kunci: $8^1\to 8, 8^2\to 4, 8^3\to 2, 8^4\to 6$; $75 = 4(18) + 3 \implies$ digit satuan $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu digit terakhir (modulo 10); dua digit terakhir (modulo 100) tidak dibahas mendetail agar cakupan tetap terfokus.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 10.A pada kasus khusus $m = 10$ dan merujuk pada Kemendikbudristek (2022) serta pengayaan olimpiade dasar.</p>

  </details>

  <details>
  <summary><h3>C. Sisa pembagian pangkat besar terhadap 3, 4, 7, dan 9</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pola siklus sisa terhadap pembagi prima dan komposit kecil lainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sisa pembagian $a^n$ terhadap $3$, $4$, $7$, dan $9$ dengan analisis siklus dan reduksi basis.</p>

  <h4>Poin bahasan</h4>
  <p>Kasus pembagi 3 dan 4 (periode maksimal 2); kasus pembagi 7 (periode maksimal 6, sering 2 atau 3); kasus pembagi 9 (hati-hati jika $3 \mid a$ karena untuk $n \ge 2$, $a^n \equiv 0 \pmod 9$!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $3 \mid a$ dan $n \ge 2$, maka $9 \mid a^n$ (sisa $0$), meski $a^1 \not\equiv 0 \pmod 9$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Reduksi basis $a$ modulo $m$ terlebih dahulu. Langkah 2: Jika basis baru dan $m$ berbagi faktor (misal $a \equiv 3 \pmod 9$), hitung langsung $n=1, 2$ hingga menjadi $0$. Jika tidak, cari periode siklus $T$ hingga sisa kembali ke $1$ (atau berulang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $5^{2025}$ dibagi $7$. Basis $5 \bmod 7$: $5^1 \equiv 5$, $5^2 = 25 \equiv 4$, $5^3 \equiv 20 \equiv 6 \equiv -1$, maka $5^6 \equiv 1$ ($T=6$). Bagi eksponen: $2025 = 6(337) + 3$, sehingga $5^{2025} \equiv 5^3 \equiv 6 \pmod 7$. Latihan: Cari sisa $12^{50}$ dibagi $9$ dan $7^{101}$ dibagi $4$. Kunci: $12 = 3 \times 4 \implies 12^{50}$ mengandung $3^{50}$ yang habis dibagi $9$, sisa $0$; $7 \equiv -1 \pmod 4 \implies (-1)^{101} = -1 \equiv 3 \pmod 4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan Teorema Kecil Fermat secara eksplisit sebagai rumus hafalan tanpa memeriksa siklus terlebih dahulu.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 10.A–10.B ke modulus yang paling sering keluar dalam soal kompetisi dan pengujian logika. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.2 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Siklus sisa pada barisan kelipatan dan deret aritmetika</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pola sisa yang muncul pada barisan linier $a, 2a, 3a, \dots$ dan penjumlahannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan siklus sisa pada barisan aritmetika dan memanfaatkannya untuk menghitung sisa jumlah banyak suku.</p>

  <h4>Poin bahasan</h4>
  <p>Siklus sisa barisan kelipatan $ka \bmod m$; sifat simetri bahwa jumlah satu siklus penuh sering kali kelipatan $m$ (atau mudah dihitung); penghitungan sisa jumlah $N$ suku pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika barisan $u_1, u_2, \dots$ memiliki sisa periodik dengan periode $T$ modulo $m$, maka $\sum_{i=1}^{N} u_i \equiv \lfloor N/T \rfloor \cdot S_{\text{siklus}} + S_{\text{sisa}} \pmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sisa tiap suku hingga mulai berulang setelah $T$ suku. Jumlahkan sisa dalam satu periode ($S_{\text{siklus}}$), kalikan dengan banyaknya periode penuh $\lfloor N/T \rfloor$, lalu tambahkan sisa suku-suku terakhir dan reduksi modulo $m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa penjumlahan $1^2 + 2^2 + 3^2 + \dots + 100^2$ jika dibagi $4$. Sisa $k^2 \bmod 4$ membentuk siklus panjang $T=4$: $(1, 0, 1, 0)$, jumlah satu siklus = $2$. Dari $1$ sampai $100$ terdapat $25$ siklus penuh, sehingga total sisa $\equiv 25 \times 2 = 50 \equiv 2 \pmod 4$. Latihan: Cari sisa jumlah $1^3 + 2^3 + \dots + 40^3$ dibagi $4$. Kunci: siklus $k^3 \bmod 4$ adalah $(1, 0, 3, 0)$ dengan jumlah $4 \equiv 0 \pmod 4$; ada 10 siklus penuh, jadi sisa total $0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada barisan berperiode kecil yang dapat didaftar manual; deret polinomial tingkat tinggi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 9.C dan 10.A dalam konteks penjumlahan berulang. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.2 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Menghindari jebakan indeks awal pada penghitungan siklus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada dua kesalahan fatal: keliru memetakan sisa pembagian $0$ dan mengabaikan pra-periode siklus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pemetaan indeks eksponen atau urutan suku ke dalam tabel siklus selalu tepat tanpa geser satu langkah.</p>

  <h4>Poin bahasan</h4>
  <p>Dua jebakan klasik: (1) saat $n \bmod T = 0$, memetakan ke indeks ke-0 (yang tidak ada) atau ke-1, padahal harus ke suku ke-$T$; (2) siklus yang baru mulai berulang pada suku ke-2 (misal $2^n \bmod 12$: $2, 4, 8, 4, 8, \dots$, pra-periode panjang 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika siklus berulang mulai indeks $s$ dengan periode $T$, untuk $n \ge s$ gunakan indeks $s + ((n - s) \bmod T)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji rumus pemetaanmu pada nilai kecil yang bisa dihitung manual (misal $n=4$ atau $n=5$) sebelum menerapkannya pada $n = 2025$. Jika ada pra-periode (suku pertama tidak muncul lagi), pisahkan suku pra-periode lalu hitung $(n - s) \bmod T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung $2^{10} \bmod 12$. Daftar: $n=1\to 2$; $n=2\to 4$; $n=3\to 8$; $n=4\to 4$; $n=5\to 8$. Angka $2$ tidak pernah muncul lagi! Siklus $\{4, 8\}$ ($T=2$) baru mulai di $n=2$. Untuk $n=10$ (genap $\ge 2$), $2^{10} \equiv 4 \pmod{12}$ (cek: $1.024 = 12 \times 85 + 4$). Jika keliru memakai siklus sejak $n=1$, akan mendapat hasil salah $8$. Latihan: Tentukan sisa $6^{15} \bmod 12$. Kunci: $n=1 \to 6$, $n=2 \to 36 \equiv 0$, $n \ge 2 \to 0$ (pra-periode panjang 1), jadi $6^{15} \equiv 0 \pmod{12}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan indeks siklus diskret; bukti umum pra-periode pada semigrup modulo tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sekaligus menyiapkan ketelitian indeks untuk perhitungan waktu dan kalender di Bab 11. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.2 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sisa Pembagian dalam Siklus Waktu dan Kalender</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan aritmetika modulo $7$, $12$, dan $24$ pada perhitungan jam, hari dalam seminggu, bulan, dan tahun kabisat.</p>

  <details>
  <summary><h3>A. Aritmetika jam 12-an dan 24-an (modulo 12 dan 24)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada permodelan putaran jarum jam dengan sisa pembagian 12 dan 24.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jam pada masa depan maupun masa lalu secara tepat dalam sistem 12 jam dan 24 jam.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan bilangan $0$ ke pukul $12.00$ pada jam 12-an (atau $00.00$ pada sistem 24 jam); penjumlahan dan pengurangan selisih jam $t$ menggunakan $t \bmod 12$ dan $t \bmod 24$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jam 24-an: $J_{\text{baru}} = (J_{\text{awal}} + \Delta t) \bmod 24$. Jam 12-an: jika hasil modulo $12$ bernilai $0$, tampilkan sebagai pukul $12$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi selisih jam $\Delta t$ dengan $24$ (atau $12$) untuk membuang putaran hari/setengah-hari penuh. Tambahkan sisanya ke jam awal (untuk masa depan) atau kurangkan (untuk masa lalu). Pada sistem 12 jam, perhatikan pergantian pagi/malam (AM/PM) jika ditanyakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sekarang pukul $15.00$ (format 24 jam). Pukul berapakah $100$ jam lagi? Karena $100 = 24(4) + 4$, cukup tambah $4$ jam: $15 + 4 = 19.00$ (4 hari 4 jam lagi). Pada jam dinding 12-an, $100$ jam setelah pukul $3$: $100 = 12(8) + 4 \implies 3 + 4 = 7$. Latihan: Jika sekarang pukul $09.00$, pukul berapakah $75$ jam yang lalu dalam format 24 jam? Kunci: $75 = 24(3) + 3$; $9 - 3 = 6$, jadi pukul $06.00$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada satuan jam bulat; konversi zona waktu internasional tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi paling akrab dari Bab 9 sebelum beralih ke kalender mingguan pada Subbab 11.B. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan hari dalam seminggu (modulo 7)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemodelan tujuh nama hari dengan himpunan residu modulo 7.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nama hari setelah atau sebelum sejumlah hari tertentu menggunakan sisa pembagian terhadap 7.</p>

  <h4>Poin bahasan</h4>
  <p>Pengkodean hari (misal Minggu $=0$, Senin $=1$, ..., Sabtu $=6$, atau hari acuan $= 0$); alasan $7$ hari kembali ke hari yang sama; penentuan hari untuk selisih puluhan hingga ratusan hari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$	ext{Hari}_{\text{baru}} = (\text{Hari}_{\text{awal}} + \Delta d) \bmod 7$, di mana $\Delta d > 0$ untuk masa depan dan $\Delta d < 0$ untuk masa lalu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan hari awal sebagai $0$ (atau gunakan kode $0$–$6$). Hitung sisa $\Delta d \bmod 7$. Geser maju sebanyak $r$ hari jika ke depan, atau mundur sebanyak $r$ hari jika ke belakang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hari ini adalah Selasa. Hari apakah $100$ hari lagi? Karena $100 = 7(14) + 2$, kita geser maju $2$ hari dari Selasa: Rabu ($+1$), Kamis ($+2$). Jadi $100$ hari lagi adalah hari Kamis. Latihan: Jika 17 Agustus jatuh pada hari Jumat, hari apakah $50$ hari setelahnya? Kunci: $50 = 7(7) + 1$, geser $+1$ hari dari Jumat $\rightarrow$ Sabtu.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum melibatkan perubahan panjang bulan atau tahun kabisat; fokus pada selisih hari langsung $\Delta d$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 11.A dan sejalan dengan Marecek dkk. serta konteks kalender dalam OpenStax. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Pergeseran hari antarbulan dan tahun kabisat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sisa pembagian jumlah hari tiap bulan ($28, 29, 30, 31$) dan tahun ($365, 366$) terhadap 7.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran hari dari satu tanggal ke tanggal yang sama pada bulan atau tahun berikutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel pergeseran modulo 7 per bulan: 28 hari ($+0$), 29 hari ($+1$), 30 hari ($+2$), 31 hari ($+3$); aturan tahun kabisat (habis dibagi 4, kecuali kelipatan 100 yang tidak habis dibagi 400); pergeseran 1 tahun biasa ($365 \equiv 1 \pmod 7$) dan 1 tahun kabisat ($366 \equiv 2 \pmod 7$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran tahun biasa $= +1$ hari; pergeseran melintasi 29 Februari tahun kabisat $= +2$ hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk melompat antarbulan pada tanggal sama, tambahkan $+2$ (untuk bulan 30 hari) atau $+3$ (untuk bulan 31 hari). Untuk melompat antartahun pada tanggal sama, tambahkan $+1$ setiap tahun biasa dan $+2$ jika intervalnya melewati tanggal 29 Februari pada tahun kabisat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 1 Maret 2025 hari Sabtu, hari apakah 1 Juni 2025? Maret (31 hari $\to +3$), April (30 hari $\to +2$), Mei (31 hari $\to +3$). Total pergeseran: $3 + 2 + 3 = 8 \equiv 1 \pmod 7$. Jadi 1 Juni 2025 adalah hari Minggu. Contoh kabisat: 1 Maret 2024 adalah Jumat; karena 2025 bukan kabisat, 1 Maret 2025 bergeser $+1 \to$ Sabtu. Latihan: Periksa apakah tahun 2100 dan 2400 merupakan tahun kabisat memakai aturan keterbagian Bab 4. Kunci: $2100$ habis dibagi 100 tetapi $400 \nmid 2100$ (bukan kabisat); $400 \mid 2400$ (kabisat).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kalender Gregorian modern; konversi kalender Julian atau Hijriah tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan keterbagian 4, 100, dan 400 (Bab 3–4) dengan aritmetika modulo 7. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Penentuan hari pada tanggal berjarak ratusan hingga ribuan hari</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penggabungan pergeseran bulan dan tahun untuk rentang waktu panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan hari pada tanggal tertentu yang berjarak beberapa tahun dari tanggal acuan secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <p>Penghitungan jumlah tahun biasa dan jumlah kejadian 29 Februari dalam selang; penjumlahan pergeseran hari antartahun dan antarbulan sebelum direduksi modulo 7; pengecekan batas kabisat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta_{\text{total}} \equiv (\text{jumlah tahun} + \text{jumlah 29 Feb yang terlewati} + \Delta_{\text{bulan-tanggal}}) \pmod 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Hitung pergeseran dari tahun awal ke tanggal dan bulan yang sama di tahun tujuan dengan rumus $(\Delta\text{tahun} + \text{jumlah kabisat terlewati})$. Langkah 2: Hitung selisih hari antarbulan/tanggal pada tahun tujuan. Langkah 3: Jumlahkan dan ambil modulo 7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui 10 November 2024 adalah hari Minggu. Hari apakah 10 November 2030? Selisih $6$ tahun ($2025..2030$); tahun kabisat yang terlewati hanya $2028$ (1 kali 29 Feb). Jadi total pergeseran $= 6 + 1 = 7 \equiv 0 \pmod 7$. Hari 10 November 2030 tetap Minggu! Latihan: Jika 1 Januari 2024 hari Senin, hari apakah 1 Januari 2029? Kunci: 5 tahun ($2024..2028$) melewati dua 29 Feb ($2024$ dan $2028$), jadi geser $5 + 2 = 7 \equiv 0 \pmod 7 \to$ tetap Senin.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Zeller lengkap dari nol; menggunakan metode pergeseran relatif dari tanggal acuan yang diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Subbab 11.B dan 11.C menjadi prosedur yang dapat diandalkan untuk rentang tahunan. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi mundur (backward modulo) untuk tanggal lampau</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perhitungan mundur ke masa lalu tanpa terbalik arah geseran hari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan hari pada masa lampau dan memverifikasi hasilnya dengan menghitung maju kembali.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurangan modulo 7: mundur $r$ hari identik dengan maju $(7 - r)$ hari; kehati-hatian saat melewati 29 Februari dalam arah mundur (29 Feb dihitung hanya jika interval tanggal benar-benar melintasinya).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mundur $\Delta d$ hari ($r = \Delta d \bmod 7$) $\iff$ menggeser indeks hari sebesar $-r \equiv +(7 - r) \pmod 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sisa $r = \Delta d \bmod 7$. Geser mundur $r$ langkah (atau maju $7 - r$ langkah). Setelah mendapat hari lampau, lakukan uji balik dengan maju $\Delta d$ hari untuk memastikan kembali ke hari awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 15 Agustus 2025 adalah Jumat, hari apakah $200$ hari sebelumnya? $200 = 7(28) + 4$, sisa $r = 4$. Mundur 4 hari dari Jumat (atau maju $7 - 4 = 3$ hari): Sabtu, Minggu, Senin. Jadi $200$ hari sebelumnya adalah hari Senin. Uji balik: Senin $+ 4$ hari = Jumat (cocok!). Latihan: Jika 1 Maret 2024 adalah Jumat, hari apakah 1 Maret 2020? Kunci: mundur 4 tahun melewati satu 29 Feb (yaitu 29 Feb 2024, sedangkan 29 Feb 2020 sebelum 1 Maret 2020 tidak terlewati); geser mundur $4 + 1 = 5$ hari dari Jumat (setara maju 2 hari) $\rightarrow$ Minggu.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada arah mundur dalam kalender Gregorian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan kendali verifikasi dua arah sebelum beralih ke aplikasi logistik dan kode periksa di Bab 12. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sisa Pembagian dalam Pengemasan, Distribusi, dan Kode Periksa</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan persoalan nyata terkait pengemasan wadah, pembagian logistik, antrean berkala, serta deteksi kesalahan angka lewat digit periksa.</p>

  <details>
  <summary><h3>A. Masalah pengemasan penuh versus wadah tambahan (ceiling vs sisa)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada membedakan kapan sisa $r$ dibuang (wadah penuh) dan kapan sisa $r > 0$ memaksa penambahan 1 wadah ekstra.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan hasil bagi $q$ dan sisa $r$ secara tepat dalam konteks kapasitas wadah atau kotak.</p>

  <h4>Poin bahasan</h4>
  <p>Kasus wadah penuh: jawabannya adalah $q = \lfloor a/b \rfloor$ dan $r$ unit tersisa di luar wadah; kasus mengangkut semua barang: jawabannya $q$ jika $r = 0$, dan $q + 1$ jika $r > 0$ (fungsi atap $\lceil a/b \rceil$); makna $b - r$ sebagai kekurangan barang untuk memenuhi wadah terakhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total barang $a = bq + r$ ($0 \le r < b$). Wadah penuh $= q$. Wadah agar semua termuat $= q + [r > 0]$. Kekurangan wadah terakhir (jika $r > 0$) $= b - r$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $(q, r)$ dari $a \div b$. Baca pertanyaan soal dengan teliti: apakah menanyakan banyak kotak yang terisi penuh ($q$), minimal kotak untuk memuat seluruh barang ($q+1$ bila $r > 0$), atau tambahan barang agar kotak terakhir penuh ($b - r$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah toko memiliki $148$ botol madu untuk dikemas dalam dus berisi $12$ botol. Karena $148 = 12(12) + 4$: (a) ada $12$ dus penuh; (b) butuh $13$ dus agar semua botol masuk; (c) butuh $12 - 4 = 8$ botol lagi agar dus ke-13 penuh. Latihan: Sebanyak $230$ siswa naik bus berkapasitas $45$ orang. Berapa minimal bus yang harus disewa dan berapa kursi kosong di bus terakhir? Kunci: $230 = 45(5) + 5$; minimal $6$ bus, bus ke-6 terisi $5$ orang sehingga ada $45 - 5 = 40$ kursi kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pada satu jenis ukuran wadah seragam; optimasi kombinasi banyak ukuran wadah tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontekstualisasikan Teorema Algoritma Pembagian (Bab 2) ke soal cerita pengemasan. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>B. Pembagian adil dan alokasi sisa distribusi logistik</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada cara mendistribusikan sisa $r$ secara merata kepada $r$ penerima pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang skema pembagian barang yang paling mendekati merata ketika $b \nmid a$.</p>

  <h4>Poin bahasan</h4>
  <p>Skema alokasi rata plus satu: dari $b$ kelompok, tepat $r$ kelompok menerima $q + 1$ unit dan $(b - r)$ kelompok menerima $q$ unit; verifikasi total $r(q+1) + (b-r)q = bq + r = a$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$a = r(q + 1) + (b - r)q$, dengan $q = \lfloor a/b \rfloor$ dan $r = a \bmod b$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $a$ dengan $b$ untuk memperoleh $q$ dan $r$. Berikan $q + 1$ unit kepada $r$ penerima, dan berikan $q$ unit kepada $(b - r)$ penerima sisanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi $100$ buku catatan kepada $7$ kelas seadil mungkin. $100 = 7(14) + 2$, jadi $q = 14$ dan $r = 2$. Maka $2$ kelas mendapat $15$ buku dan $5$ kelas mendapat $14$ buku (cek: $2\times 15 + 5\times 14 = 30 + 70 = 100$). Latihan: Sebanyak $53$ petugas dibagi ke $6$ pos jaga. Berapa pos yang berisi 9 orang dan berapa yang berisi 8 orang? Kunci: $53 = 6(8) + 5$, jadi $5$ pos berisi $9$ orang dan $1$ pos berisi $8$ orang.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pada pembagian objek diskret identik tanpa bobot prioritas berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 12.A dengan fokus pemerataan sisa di antara penerima. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Digit periksa (check digit) sederhana berbasis modulo 10 dan modulo 11</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada mekanisme penjumlahan berbobot dan modulo 10 atau 11 untuk memvalidasi nomor identifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa keabsahan nomor identifikasi (seperti ISBN-10 atau kode produk sederhana) serta menghitung digit periksanya.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep digit periksa (*check digit*); aturan ISBN-10 berbobot $(10, 9, \dots, 1)$ modulo 11 (dengan simbol `X` mewakili nilai $10$); aturan kode produk sederhana berbasis modulo 10 (seperti EAN/UPC dasar dengan bobot $1$ dan $3$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Validitas ISBN-10 ($d_1 d_2 \dots d_{10}$): $\sum_{i=1}^{10} (11 - i)d_i \equiv 0 \pmod{11}$, atau setara $\sum_{i=1}^{10} i \cdot d_i \equiv 0 \pmod{11}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap digit dengan bobot posisinya, jumlahkan seluruh hasil kali, lalu uji apakah jumlah total habis dibagi $11$ (untuk ISBN-10) atau $10$ (untuk kode EAN/UPC). Untuk mencari digit periksa yang hilang, hitung sisa jumlah 9 digit awal lalu tentukan nilai penggenapnya agar total kelipatan modulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji ISBN-10 `0-306-40615-2`. Jumlah $\sum i \cdot d_i = 1(0)+2(3)+3(0)+4(6)+5(4)+6(0)+7(6)+8(1)+9(5)+10(2) = 0+6+0+24+20+0+42+8+45+20 = 165$. Karena $165 = 11 \times 15$, sisanya $0$, sehingga ISBN tersebut sah! Latihan: Tentukan digit periksa $x$ pada kode 4 digit berbobot $(1, 3, 1, 1)$ modulo 10 untuk `4-2-7-x`. Kunci: $1(4)+3(2)+1(7)+1(x) = 17 + x \equiv 0 \pmod{10} \implies x = 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas skema check digit aritmetika modular linear; algoritma non-linear seperti Verhoeff tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 (keterbagian 11) dan Bab 9 (aritmetika sisa) pada sistem validasi data nyata. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi kesalahan ketik satu digit melalui sisa pembagian</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada analisis matematis mengapa satu kesalahan ketik hampir selalu mengubah sisa pembagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa skema digit periksa modulo 10 atau 11 pasti mendeteksi kesalahan perubahan satu digit.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan satu digit $d_k \to d_k'$ menggeser jumlah berbobot sebesar $w_k (d_k' - d_k)$; syarat deteksi mutlak yaitu $m \nmid w_k(d_k' - d_k)$ untuk $1 \le |d_k' - d_k| \le 9$; alasan modulo 11 unggul dalam mendeteksi salah ketik dan tertukarnya dua digit bersebelahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $w_k$ koprima dengan $m$ dan $0 < |\Delta d| < m$, maka $w_k \Delta d \not\equiv 0 \pmod m$, sehingga kesalahan pasti terdeteksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah skema mendeteksi salah ketik di posisi $k$, periksa apakah bobot $w_k$ saling prima dengan $m$ dan selisih digit $|\Delta d|$ selalu kurang dari $m$. Untuk penukaran dua digit bersebelahan ($d_k$ dan $d_{k+1}$), periksa selisih bobot $(w_k - w_{k+1})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ISBN-10 (modulo 11), jika digit ke-4 (`6`) salah ketik menjadi `9`, jumlah $\sum i \cdot d_i$ bergeser sebesar $4(9 - 6) = +12 \equiv 1 \not\equiv 0 \pmod{11}$, pasti gagal uji! Sebaliknya, pada kode modulo 10 berbobot $w_k = 2$, perubahan digit sebesar $\Delta d = 5$ menghasilkan geseran $2 \times 5 = 10 \equiv 0 \pmod{10}$ (lolos tak terdeteksi!). Latihan: Pada kode berbobot $(1, 3, 1, 3)$ mod 10, apakah tertukarnya digit ke-1 dan ke-2 ($5$ dan $0$) terdeteksi? Kunci: geseran $(3-1)(5-0) = 10 \equiv 0 \pmod{10}$, tidak terdeteksi karena $|\Delta w| = 2$ dan $\Delta d = 5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada analisis kesalahan satu digit dan transposisi bersebelahan; koreksi kesalahan otomatis (ECC) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 12.C dengan analisis keandalan matematis berbasis keterbagian. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Pemodelan antrean berputar dan giliran berkala dengan sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada siklus giliran tetap ($N$ anggota) untuk menentukan pemegang giliran ke-$K$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan posisi atau pemegang giliran pada urutan ke-$K$ dalam sistem berputar tanpa menghitung satu per satu.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan urutan ke-$K$ ke indeks $1..N$ menggunakan $((K - 1) \bmod N) + 1$; pembedaan indeks berbasis 1 dan indeks berbasis 0; penentuan berapa kali seseorang mendapat giliran hingga urutan ke-$K$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemegang giliran ke-$K$ dalam siklus $N$ pihak bernomor $1..N$ adalah pihak nomor $((K - 1) \bmod N) + 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus $((K - 1) \bmod N) + 1$ untuk menghindari hasil $0$ pada kelipatan $N$. Untuk menghitung banyaknya giliran pihak ke-$i$ dalam $K$ putaran, bagi $K = Nq + r$; tiap pihak mendapat $q$ kali, dan $r$ pihak pertama mendapat tambahan 1 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima petugas (1: Andi, 2: Budi, 3: Citra, 4: Dodi, 5: Eka) berjaga bergiliran. Siapakah petugas piket ke-78? Hitung $((78 - 1) \bmod 5) + 1 = (77 \bmod 5) + 1 = 2 + 1 = 3$ (Citra). Di samping itu, dari 78 giliran ($78 = 5(15) + 3$), Andi, Budi, dan Citra bertugas $16$ kali, sedangkan Dodi dan Eka $15$ kali. Latihan: Dalam permainan lingkaran beranggotakan 8 orang bernomor $1..8$, siapakah yang mendapat kartu ke-100? Kunci: $((100 - 1) \bmod 8) + 1 = (99 \bmod 8) + 1 = 3 + 1 = 4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu siklus putaran tunggal; sinkronisasi dua siklus berbeda periode merupakan bahasan KPK pada Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menegaskan batas cakupan dengan Buku 11 (*Kelipatan dan KPK dalam Jadwal*). Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5.</p>

  </details>

</details>
<details>
<summary><h2>Bab 13: Strategi Kombinasi Uji Keterbagian untuk Bilangan Besar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun alur kerja terstruktur untuk menguji keterbagian dan memeriksa hasil hitung bilangan puluhan digit tanpa kalkulator.</p>

  <details>
  <summary><h3>A. Urutan pemangkasan cepat dari digit akhir ke blok ribuan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada menyusun hierarki uji dari yang berbiaya hitung terendah ke tertinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih urutan pengujian yang paling efisien saat harus memeriksa satu bilangan besar terhadap banyak pembagi sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Tahap 1: uji digit terakhir ($2, 5, 10$); Tahap 2: uji blok 2–3 digit terakhir ($4, 8, 25, 125$); Tahap 3: uji buang sembilan ($3, 9$); Tahap 4: uji blok 2 digit ($11$); Tahap 5: uji blok 3 digit selang-seling ($7, 11, 13$); Tahap 6: kombinasi komposit ($6, 12, 15, 18, 36, 45$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya uji meningkat dari $O(1)$ digit ($2, 5, 10$) $\rightarrow$ $O(1)$ blok ($4, 8, 25$) $\rightarrow$ $O(\text{digit})$ penjumlahan ($3, 9, 11$) $\rightarrow$ $O(\text{blok})$ selang-seling ($7, 13$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji pembagi yang paling cepat menggugurkan kandidat terlebih dahulu. Misalnya, jika sebuah bilangan ganjil, langsung coret seluruh kelipatan genap ($2, 4, 6, 8, 12, 18, 36$) tanpa perlu menghitung jumlah digit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $7.438.215$ terhadap himpunan $\{2, 3, 4, 5, 6, 8, 9, 10, 11, 12\}$. Digit akhir `5` langsung menggugurkan semua pembagi genap dan $10$, sekaligus meloloskan $5$. Buang sembilan: `7+2`, `4+5`, tersisa `3+8+1 = 12` $\implies$ lolos $3$, gugur $9$. Blok 2 digit dari kanan untuk $11$: $15 + 82 + 43 + 7 = 147 	o 47 + 1 = 48$ (gugur $11$). Kesimpulan dalam 15 detik: hanya habis dibagi $3$ dan $5$ (serta $15$). Latihan: Gunakan urutan cepat untuk menentukan pembagi dari $\{2..12\}$ yang membagi $12.345.672$. Kunci: akhir `72` $\to$ lolos $2, 4$; tiga digit akhir `672` ($6$ genap, $8\mid 72$) $\to$ lolos $8$; buang sembilan `1+8` tidak ada, `2+7`, `3+6`, `4+5`, sisa `1+2 = 3` $\to$ lolos $3$ (dan $6, 12$), gugur $9$; blok 3 digit untuk 7 & 11: $(672+12)-345 = 339$ (gugur $7, 11$). Jadi pembaginya: $2, 3, 4, 6, 8, 12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagi $2$ hingga $15$ dan pangkat $2, 5$; uji pembagi prima besar seperti $17$ atau $19$ tidak dibahas rutin.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh aturan Bab 3–8 menjadi alur kerja tunggal. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>B. Uji keterbagian bilangan puluhan digit tanpa kalkulator</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada reduksi berjenjang untuk bilangan yang melampaui kapasitas layar kalkulator standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian bilangan berdigit sangat panjang ($12$–$30$ digit) secara bertahap dan bebas salah tulis.</p>

  <h4>Poin bahasan</h4>
  <p>Teknik reduksi dua tahap: gunakan buang sembilan berpasangan untuk $3, 9$; gunakan blok 3 digit berpasangan untuk $7, 11, 13$; pemanfaatan pola angka berulang (repdigit seperti $777\dots 7$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap blok 6 digit kembar (misal $ABCABC = ABC \times 1.001$) otomatis habis dibagi $7, 11,$ dan $13$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bilangan puluhan digit, kelompokkan dari kanan menjadi blok 3 digit, pasang-pasangkan blok yang berdekatan untuk mengurangkan terlebih dahulu jika nilainya mirip, lalu jumlahkan sisanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $123.123.456.456.000.014$ terhadap 7 dan 11. Pasangan $123.123$ saling meniadakan ($123 - 123 = 0$), pasangan $456.456$ saling meniadakan ($456 - 456 = 0$), tersisa $014 - 000 = 14$. Langsung terlihat habis dibagi 7 dan tidak habis dibagi 11! Latihan: Tentukan apakah bilangan 18 digit `888.888.888.888.888.888` habis dibagi $7, 9, 11, 13$. Kunci: ada 6 blok `888` yang berpasangan genap $\to$ selisih blok 3 digit = $0$, habis dibagi $7, 11, 13$; jumlah digit $18 \times 8 = 144$, $9 \mid 144$, jadi habis dibagi $9$ juga.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bilangan yang dapat diuraikan secara manual; penggunaan skrip Python/BigInt berada di ranah Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 13.A ke skala bilangan sangat besar dan merujuk pada sifat $1.001$ di Subbab 7.C. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>C. Pemecahan bilangan menjadi kelipatan pembagi ditambah sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada strategi dekomposisi mental $N = A + B$ ketika aturan baku tidak hafal atau kurang praktis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah bilangan secara fleksibel menjadi komponen kelipatan pembagi yang mudah dikenali.</p>

  <h4>Poin bahasan</h4>
  <p>Penerapan ulang sifat kombinasi linear (Subbab 1.D) dalam bentuk taktik hitung cepat; pengurangan kelipatan puluhan/ratusan terdekat (misal memecah untuk pembagi $17, 19, 23$); reduksi berulang terhadap sisa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$N = M + S$ dengan $m \mid M \implies N \equiv S \pmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari kelipatan jelas dari pembagi $m$ yang mendekati bagian depan $N$ (seperti $100m, 10m$, atau $20m$), kurangkan dari $N$, lalu uji atau pecah lagi sisa $S$ hingga berada di bawah $m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji apakah $17 \mid 5.287$. Pecah: $5.287 = 5.100 + 187$ (karena $17 \times 3 = 51$). Lalu $187 = 170 + 17$. Semua komponen habis dibagi $17$, maka $17 \mid 5.287$ ($5.287 = 17 \times 311$). Latihan: Pecah $7.619$ untuk mencari sisanya jika dibagi $19$. Kunci: $7.619 = 7.600 + 19$ ($19 \times 4 = 76$), sehingga habis dibagi $19$ (sisa $0$, hasil bagi $401$).</p>

  <h4>Batas Cakupan</h4>
  <p>Bergantung pada kejelian memilih kelipatan awal; cocok sebagai cadangan ketika aturan khusus tidak tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Subbab 1.D dengan aritmetika sisa Bab 9. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>D. Penentuan sisa gabungan untuk pembagi pangkat sepuluh, 99, dan 999</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perluasan aturan jumlah digit dan blok untuk pembagi $99$ ($10^2 - 1$) dan $999$ ($10^3 - 1$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbagian dan menghitung sisa pembagian terhadap $99$ dan $999$ dengan penjumlahan blok 2 atau 3 digit.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta $100 \equiv 1 \pmod{99}$ dan $1.000 \equiv 1 \pmod{999}$; penjumlahan seluruh blok 2 digit dari kanan untuk $99$ dan seluruh blok 3 digit dari kanan untuk $999$; kontras dengan uji 11/101 yang memakai tanda selang-seling.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$n \equiv \sum_{j} B_{2,j} \pmod{99}$ dan $n \equiv \sum_{j} B_{3,j} \pmod{999}$, di mana seluruh blok dijumlahkan bertanda positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembagi $99$: potong bilangan menjadi blok 2 digit dari kanan, jumlahkan semuanya. Jika hasil $\ge 99$, ulangi pemotongan 2 digit atau kurangi $99$. Untuk $999$, lakukan hal sama dengan blok 3 digit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari sisa $12.345.678$ dibagi $99$. Blok 2 digit dari kanan: $78 + 56 + 34 + 12 = 180$. Ulangi pada $180$: blok $80 + 1 = 81$. Jadi sisa pembagian $12.345.678$ oleh $99$ adalah $81$! Uji $999$ pada $12.345.678$: blok 3 digit $678 + 345 + 012 = 1.035$; ulangi $035 + 1 = 36$, sisa $36$. Latihan: Apakah $45.549.900$ habis dibagi $99$? Kunci: $00 + 99 + 54 + 45 = 198 = 2 \times 99$, jadi habis dibagi $99$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk $10^k - 1$; bentuk $10^k + 1$ seperti $101$ hanya disinggung perbedaannya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas metode blok 2 digit pada Subbab 6.D dan metode blok 3 digit pada Subbab 7.C. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>E. Pengecekan silang hasil perkalian besar dengan modulo 9 dan modulo 11</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aplikasi klasik buang sembilan (*casting out nines*) dan buang sebelas untuk memverifikasi hasil hitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan perhitungan pada perkalian atau penjumlahan bilangan besar menggunakan cek silang modulo 9 dan modulo 11.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip bahwa jika $A \times B = C$, maka $(A \bmod 9)(B \bmod 9) \equiv C \bmod 9$ dan $(A \bmod 11)(B \bmod 11) \equiv C \bmod 11$; mengapa modulo 9 saja tidak menangkap kesalahan transposisi digit ($47 \to 74$) sedangkan modulo 11 menangkapnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Validitas hasil $C = A \times B$ mensyaratkan $C \equiv (A \bmod m)(B \bmod m) \pmod m$ untuk $m = 9$ dan $m = 11$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung residu $A, B,$ dan $C$ dalam modulo $9$ menggunakan buang sembilan. Jika $(A \bmod 9)(B \bmod 9) \not\equiv C \bmod 9$, hasil $C$ pasti salah. Untuk verifikasi lebih kuat terhadap tertukarnya angka, lakukan cek kedua dengan modulo $11$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang menghitung $487 \times 632 = 307.884$. Cek mod 9: $487 \to 4+8+7=19 \to 1$; $632 \to 6+3+2=11 \to 2$. Hasil kali mod 9 seharusnya $1 \times 2 = 2$. Cek $307.884$: $3+0+7+8+8+4 = 30 \to 3 \ne 2$! Pasti salah (hasil benar ialah $307.784$, jumlah digit $29 \to 2$). Latihan: Cek apakah $234 \times 567 = 132.678$ lolos uji mod 9 dan mod 11. Kunci: mod 9: $0 \times 0 = 0$ dan $1+3+2+6+7+8=27 \equiv 0$ (lolos); mod 11: $234 \equiv 3$, $567 \equiv 6$, $3\times 6=18\equiv 7$, dan $132.678 \to (8+6+3)-(7+2+1) = 7$ (lolos kedua uji, hasil benar).</p>

  <h4>Batas Cakupan</h4>
  <p>Lolos uji mod 9 dan mod 11 hanya bukti perlu, bukan bukti mutlak 100% jika terjadi dua kesalahan yang kebetulan saling meniadakan kelipatan 99.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan menggabungkan Subbab 5.D, 6.E, dan 9.D sebagai alat verifikasi hitung praktis. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.3 & Sukirman, *Teori Bilangan* (UT, 2010), Modul 1.</p>

  </details>

  <details>
  <summary><h3>F. Cek silang penjumlahan dan pengurangan besar dengan buang sembilan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerapan buang sembilan dan modulo 11 untuk memvalidasi operasi tambah-kurang panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kebenaran hasil penjumlahan dan pengurangan banyak bilangan besar secara cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat $(A \pm B) mod 9 = ((A mod 9) \pm (B mod 9)) mod 9$; deteksi kesalahan penjumlahan kolom atau peminjaman (*borrowing*) pada pengurangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S = A_1 + A_2 + \dots + A_k$, wajib berlaku $\sum (A_i mod 9) \equiv S mod 9$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung residu mod 9 tiap suku penjumlahan memakai buang sembilan, jumlahkan residu-residu kecil itu, dan bandingkan mod 9-nya dengan mod 9 hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek apakah $4.582 + 3.917 + 2.645 = 11.144$. Mod 9 tiap suku: $4.582 	o 1$; $3.917 	o 2$; $2.645 	o 8$. Jumlah residu: $1 + 2 + 8 = 11 \equiv 2 \pmod 9$. Cek hasil $11.144$: $1+1+1+4+4 = 11 \equiv 2 \pmod 9$ (konsisten!). Latihan: Cek apakah $9.432 - 5.876 = 3.656$ benar dengan mod 9. Kunci: $9.432 \equiv 0$, $5.876 \equiv 8$; $0 - 8 \equiv 1 \pmod 9$, sedangkan $3.656 	o 3+6+5+6 = 20 \equiv 2 
e 1$, pasti salah (hasil benar $3.556$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai pemeriksa cepat, bukan pengganti perhitungan ulang jika ditemukan ketidakcocokan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebagai pasangan penjumlahan dari Subbab 13.E dan merujuk Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §1.5 & §2.4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Lazim dalam Keterbagian dan Penentuan Sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan lima miskonsepsi paling sering terjadi saat mengerjakan soal keterbagian dan pembagian bersisa lengkap dengan contoh tandingannya.</p>

  <details>
  <summary><h3>A. Salah paham arah notasi a | b versus b | a</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kekeliruan membaca garis tegak $a \mid b$ seolah-olah pecahan $a / b$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan kebiasaan tertukar antara pembagi dan bilangan yang dibagi saat membaca dan menulis notasi keterbagian.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan mendasar antara relasi $a \mid b$ ($a$ di kiri membagi $b$ di kanan) dengan operasi pembagian $a / b$ atau $a \div b$; kalimat bahasa Indonesia 'membagi' vs 'habis dibagi'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$3 \mid 12$ berarti '$3$ membagi $12$' atau '$12$ habis dibagi $3$' (BENAR), sedangkan $12 \mid 3$ berarti '$12$ membagi $3$' (SALAH).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap melihat tanda $x \mid y$, ucapkan dalam hati '$x$ adalah pembagi dari $y$' atau cek apakah $y / x$ menghasilkan bilangan bulat. Jangan pernah menyamakan $x \mid y$ dengan $x \div y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak pelajar menulis $24 \mid 6 = 4$ karena mengira tanda $\mid$ berarti bagi. Penulisan yang benar adalah $6 \mid 24$ (tanpa tanda `= 4`), sedangkan operasi pembagiannya ditulis $24 \div 6 = 4$. Latihan: Koreksi pernyataan berikut agar benar secara notasi: (1) $45 \mid 9 = 5$, (2) '$4$ habis dibagi $20$'. Kunci: (1) $9 \mid 45$ (atau $45 \div 9 = 5$); (2) seharusnya '$4$ membagi $20$' atau '$20$ habis dibagi $4$'.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada notasi dan tata bahasa matematis; tidak membahas notasi himpunan atau logika predikat.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali Subbab 1.A setelah seluruh materi inti dipelajari. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Keliru memakai uji jumlah digit selain untuk 3 dan 9</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada generalisasi keliru bahwa aturan jumlah digit berlaku bagi pembagi lain seperti 6, 7, atau 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi alasan dan contoh tandingan mengapa uji jumlah digit gagal total selain untuk 3 dan 9.</p>

  <h4>Poin bahasan</h4>
  <p>Penyebab miskonsepsi: siswa mengira $k \mid n \iff k \mid S(n)$ berlaku universal; contoh tandingan untuk $k = 2, 4, 6, 7, 11$; kaitan kembali dengan syarat $k \mid (10^i - 1)$ yang hanya dipenuhi $k \in \{1, 3, 9\}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembagi $m > 1$, $m \mid (10 - 1) = 9$ hanya dipenuhi oleh $m = 3$ dan $m = 9$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ragu apakah suatu pembagi memakai jumlah digit, uji dengan angka kecil $10$ dan $1$: apakah $10$ dan $1$ bersisa sama saat dibagi $m$? Jika tidak (misal $10 \bmod 6 = 4 \ne 1$), aturan jumlah digit pasti salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji $6 \mid 24$ dengan jumlah digit $2+4 = 6$ kebetulan tampak benar, tetapi pada $15$ ($1+5 = 6$) gagal karena $6 \nmid 15$, dan pada $42$ ($4+2=6$) berhasil, sedangkan pada $48$ ($4+8=12$) berhasil tetapi pada $39$ ($3+9=12$) gagal! Jadi jumlah digit tidak valid untuk $6$. Latihan: Berikan satu bilangan tandingan yang menunjukkan aturan jumlah digit gagal untuk pembagi $4$ dan pembagi $7$. Kunci: untuk $4$, bilangan $13$ ($1+3=4$, tetapi $4 \nmid 13$); untuk $7$, bilangan $16$ ($1+6=7$, tetapi $7 \nmid 16$).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada basis 10; untuk basis $b$ syaratnya adalah $m \mid (b-1)$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan bukti Subbab 5.C sebagai penangkal miskonsepsi umum. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Menyamakan sisa pembagian negatif dengan nilai positif tanpa penyesuaian</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kesalahan menulis $-23 \div 5$ bersisa $-3$ atau menganggap sisanya langsung $3$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan penentuan sisa pembagian untuk bilangan bulat negatif.</p>

  <h4>Poin bahasan</h4>
  <p>Kesalahan ganda yang sering terjadi: (1) membiarkan sisa negatif ($-3$) dalam format Algoritma Pembagian; (2) langsung membuang tanda minus ($-23 \bmod 5 = 3$) padahal $5(-4) + 3 = -17 \ne -23$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n = bq + r$ dengan $0 < r < b$, maka $-n = b(-q - 1) + (b - r)$, sehingga $(-n) \bmod b = b - r \ne r$ (kecuali $b = 2$ atau $r = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah langsung membuang tanda minus atau menyalin sisa positifnya! Hitung sisa positif $r_+ = |n| \bmod b$. Jika $r_+ = 0$, sisanya $0$. Jika $r_+ > 0$, sisa untuk $-n$ adalah $b - r_+$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena $23 = 5(4) + 3$ ($r_+ = 3$), maka untuk $-23$ dibagi $5$, sisanya bukan $3$ dan bukan $-3$, melainkan $5 - 3 = 2$ (cek: $-23 = 5(-5) + 2$, $0 \le 2 < 5$). Latihan: Tentukan sisa pembagian $-100$ oleh $7$ dan $-42$ oleh $7$. Kunci: $100 = 7(14) + 2$, maka $-100$ bersisa $7 - 2 = 5$; $-42$ habis dibagi $7$, sisanya $0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti standar tunggal Teorema Algoritma Pembagian $0 \le r < b$; tidak membahas konvensi operator `%` pada C/Java yang mempertahankan tanda dividen.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali prosedur Subbab 2.C dan 9.B dalam bentuk diagnosis kesalahan. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Memecah pembagi komposit menjadi faktor yang tidak saling prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kegagalan uji komposit ketika dua syarat faktor berbagi pembagi bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki pemecahan pembagi komposit yang tidak sahih dalam soal uji keterbagian.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar pasangan jebakan yang sering dipakai pemula: $12 \to (2, 6)$, $18 \to (3, 6)$, $24 \to (4, 6)$, $36 \to (6, 6)$, $40 \to (4, 10)$; pengganti yang sahih untuk masing-masingnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(p, q)$ hanya sahih untuk menguji $pq$ jika $\gcd(p, q) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali memecah pembagi komposit $m = p \times q$, cek cepat $\gcd(p, q)$. Jika keduanya sama-sama genap atau sama-sama kelipatan 3 atau 5, pasangan itu gugur dan harus diganti dengan faktor berpangkat prima yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang menguji $40 \mid 140$ dengan memecah $40 = 4 \times 10$: $4 \mid 140$ dan $10 \mid 140$, lalu menyimpulkan $40 \mid 140$ — padahal $140 = 40(3) + 20$ (SALAH!). Pemecahan yang sahih adalah $40 = 5 \times 8$ ($\gcd(5,8)=1$); $8 \nmid 140$, sehingga langsung ketahuan tidak habis dibagi 40. Latihan: Temukan kesalahan pada uji $36 = 6 \times 6$ dan berikan pengganti yang sahih. Kunci: $\gcd(6,6) = 6 > 1$, contoh tandingan $42$ tidak habis dibagi 36 (bahkan $6$ saja hanya menjamin kelipatan 6, bukan 36); pengganti sahih adalah $4 \times 9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas faktor koprima hanya untuk dua faktor; perluasan ke tiga faktor koprima berpasangan (misal $30 = 2\times 3\times 5$) mengikuti prinsip sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pendalaman kasus nyata dari Subbab 8.D. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Menganggap hasil uji pemotongan 7 atau 13 sebagai sisa asli</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kesalahan membaca nilai akhir $a - 2b$ atau $a + 4b$ sebagai sisa pembagian terhadap 7 atau 13.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari penafsiran nilai residu pemotongan sebagai sisa pembagian asli saat bilangan tidak habis dibagi.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan sifat antara metode yang mempertahankan sisa ($S(n) \bmod 9$, blok 2 digit $\bmod 11$, blok 3 digit $\bmod 7, 11, 13$) dengan metode pemotongan yang hanya mempertahankan kondisi $= 0$ ($a - 2b$ untuk 7, $a + 4b$ untuk 13).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $7 \nmid n$, umumnya $(a - 2b) \bmod 7 \ne n \bmod 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan tegas: metode $a - 2b$ dan $a + 4b$ HANYA untuk menjawab pertanyaan 'habis dibagi atau tidak?'. Untuk mencari sisa pembagian non-nol oleh 7 atau 13, selalu gunakan reduksi blok 3 digit (Subbab 7.C) atau pembagian langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji $100$ terhadap 7 dengan $a - 2b$: $10 - 2(0) = 10 \equiv 3 \pmod 7$, lalu seorang siswa mengklaim sisa $100 \div 7$ adalah $3$ — padahal $100 = 7(14) + 2$ (sisa asli $2$!). Latihan: Tunjukkan nilai $a + 4b$ untuk $30$ terhadap 13 dan bandingkan dengan sisa asli $30 \div 13$. Kunci: $a + 4b = 3 + 4(0) = 3$, padahal $30 = 13(2) + 4$, sisa aslinya $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada perbandingan metode pemotongan satuan vs metode pelestari sisa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan mempertegas peringatan pada Subbab 7.E. Rujukan utama: Sukirman, *Teori Bilangan* (UT, 2010), Modul 1 & Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Keterbagian dan Pembagian Bersisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerjemahan soal narasi ke dalam model $N = mq + r$, kendala digit bertingkat, serta eliminasi kandidat secara sistematis.</p>

  <details>
  <summary><h3>A. Menerjemahkan kalimat kendala sisa ke persamaan N = mq + r</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada mengubah kalimat sehari-hari menjadi model matematika yang tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan atau kekongruenan dari narasi soal cerita pembagian bersisa secara akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Padanan istilah narasi: 'bersisa $r$' ($N = mq + r$), 'kurang $k$ agar pas' ($N = mq - k \equiv m - k \pmod m$), 'habis dibagikan' ($r = 0$), serta kendala batas rentang nilai $N$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>'Dibagi $m$ kurang $k$' $\iff N \equiv -k \equiv m - k \pmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca setiap syarat satu per satu, tulis menjadi daftar persamaan $N \equiv r_i \pmod{m_i}$, perhatikan batas rentang (misal 'antara 100 dan 150'), lalu pilih syarat dengan modulus terbesar untuk mulai mendaftar kandidat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sebuah kotak berisi kelereng di antara 60 dan 90 butir. Jika dibagi kepada 7 anak kurang 2 butir agar setiap anak mendapat jumlah sama, dan jika dibagi kepada 5 anak bersisa 3.' Terjemahan: $60 < N < 90$; $N \equiv -2 \equiv 5 \pmod 7$; $N \equiv 3 \pmod 5$. Daftar kelipatan $7$ tambah $5$ di rentang $(60, 90)$: $68, 75, 82, 89$. Yang bersisa 3 dibagi 5 (berakhiran 3 atau 8) adalah $68$! Latihan: Terjemahkan dan selesaikan: bilangan dua digit yang jika dibagi 9 bersisa 4 dan jika dibagi 5 bersisa 1. Kunci: $N \equiv 4 \pmod 9$ dan $N \equiv 1 \pmod 5$; daftar sisa 4 bagi 9 berakhir 1 atau 6: $31$ dan $76$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 2 hingga 3 kendala sederhana yang dapat diselesaikan lewat pencacahan kandidat terpandu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2 dan Bab 9 ke pemodelan kalimat verbal. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.2.</p>

  </details>

  <details>
  <summary><h3>B. Soal tebak bilangan dari syarat keterbagian bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada soal teka-teki penentuan bilangan multi-digit dengan beberapa syarat keterbagian sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal tebak bilangan dengan menggabungkan uji digit akhir, jumlah digit, dan posisi angka.</p>

  <h4>Poin bahasan</h4>
  <p>Pemanfaatan sifat digit berbeda, syarat terkecil/terbesar, serta pemangkasan ruang pencarian menggunakan syarat paling ketat terlebih dahulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk optimasi (bilangan terbesar/terkecil), tetapkan digit paling kiri sebesar/sekecil mungkin sebelum menyesuaikan digit kanan untuk memenuhi sisa syarat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun slot digit (misal `_ _ _ _`). Kunci terlebih dahulu digit dengan syarat paling sempit (seperti $10, 5, 4, 8$). Kemudian atur digit tersisa dari kiri ke kanan sesuai apakah soal meminta nilai terbesar atau terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari bilangan 4 digit **terbesar** dengan semua digit berbeda yang habis dibagi $36$ ($4 \times 9$). Mulai dari kiri dengan digit terbesar: `9 8 _ _`. Syarat $9$: $9 + 8 + c + d = 17 + c + d$ harus kelipatan 9 ($18, 27,$ atau $36$). Syarat $4$: $\overline{cd}$ habis dibagi 4 dan tidak memakai 9 atau 8. Untuk $c+d = 10$ (agar total $27$), kandidat terbesar $\overline{cd}$ kelipatan 4 adalah `73` (gagal), `64` ($6+4=10, 4\mid 64$, tidak pakai 9/8!). Bagaimana jika $c+d = 19$? Maksimal $7+6=13 < 19$. Jadi jawabannya $9.864$! Latihan: Cari bilangan 4 digit **terkecil** dengan semua digit berbeda yang habis dibagi $15$. Kunci: mulai kiri `1 0 _ _`; agar kelipatan 5, akhir `0` (sudah dipakai!) jadi harus `5` $\to$ `1 0 c 5`; jumlah digit $6+c$ kelipatan 3 terkecil dengan $c \notin \{0, 1, 5\}$ adalah $c=3$ $\to 1.035$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pada 3–5 digit tanpa melibatkan permutasi kombinatorik rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas teknik Subbab 8.E dengan kendala tambahan seperti digit unik dan optimasi nilai. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.2.</p>

  </details>

  <details>
  <summary><h3>C. Masalah pengelompokan barang dengan sisa tetap</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada soal di mana barang dikelompokkan dalam beberapa ukuran berbeda namun selalu meninggalkan sisa yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan banyak barang yang memenuhi dua atau tiga cara pengelompokan bersisa sama.</p>

  <h4>Poin bahasan</h4>
  <p>Pengamatan bahwa jika $N$ bersisa sama $r$ saat dibagi $a$ maupun $b$, maka $N - r$ habis dibagi oleh $a$ dan $b$ sekaligus; pencarian $N - r$ melalui kelipatan persekutuan sederhana pada rentang terbatas, lalu menambahkan $r$ kembali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$N \equiv r \pmod a \land N \equiv r \pmod b \iff a \mid (N - r) \land b \mid (N - r)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi $r$ dari $N$ secara simbolis ($M = N - r$). Cari bilangan $M$ di dalam rentang yang habis dibagi oleh semua ukuran kelompok (cukup daftar kelipatan pembagi terbesar dan cek yang lain), lalu tambahkan $r$ kembali untuk memperoleh $N = M + r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sejumlah buah jeruk (antara $100$ dan $150$ buah) jika dimasukkan ke kantong isi 4 selalu bersisa 3, dan jika dimasukkan ke kantong isi 6 juga selalu bersisa 3. Berapa banyak jeruk yang mungkin? Misalkan $M = N - 3$ ($97 < M < 147$). Maka $4 \mid M$ dan $6 \mid M$. Kelipatan 6 di rentang tersebut yang habis dibagi 4 adalah kelipatan 12: $108, 120, 132, 144$. Tambahkan $3$: $N \in \{111, 123, 135, 147\}$. Latihan: Bilangan di bawah 100 yang bersisa 1 jika dibagi 5 dan bersisa 1 jika dibagi 9 adalah... Kunci: $N - 1$ habis dibagi 5 dan 9 ($45$ atau $90$), maka $N = 46$ atau $N = 91$ (atau $1$ jika $M=0$ diperbolehkan).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan daftar kelipatan sederhana di rentang terbatas; teori KPK penuh dan rumus umum berada di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sifat kombinasi linear selisih $N - r$ dari Bab 1 dan 9 tanpa mengambil alih materi KPK di Buku 11. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Soal perbandingan dua skema pembagian berbeda</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada situasi dua jenis pembagi dengan sisa yang berbeda (termasuk satu bersisa $r_1$ dan satu bersisa $r_2$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan bilangan yang memenuhi dua syarat sisa berbeda melalui pencarian terstruktur.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk $N = m_1 q_1 + r_1 = m_2 q_2 + r_2$; teknik mencari dari modulus terbesar $m_1$ lalu menguji sisa terhadap $m_2$; kasus khusus selisih tetap $m_1 - r_1 = m_2 - r_2 = k$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $N = m_1 q_1 + r_1$, uji nilai $q_1 = 0, 1, 2, \dots$ hingga $m_1 q_1 + r_1 \equiv r_2 \pmod{m_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu mulai dari pembagi terbesar ($m_1$) agar daftar kandidat paling sedikit. Hitung $r_1, m_1 + r_1, 2m_1 + r_1, \dots$ dan cek satu per satu sisanya ketika dibagi $m_2$ sampai ketemu sisa $r_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari bilangan positif terkecil yang jika dibagi 8 bersisa 5, dan jika dibagi 5 bersisa 2. Mulai dari pembagi terbesar ($8$): daftar bersisa 5 adalah $5, 13, 21, 29, 37, \dots$. Uji bagi 5: $5$ (sisa 0), $13$ (sisa 3), $21$ (sisa 1), $29$ (sisa 4), $37$ (sisa 2 — cocok!). Cara jeli lain: perhatikan $8 - 5 = 3$ dan $5 - 2 = 3$, jadi $N + 3$ habis dibagi 8 dan 5 ($N + 3 = 40 \implies N = 37$). Latihan: Cari bilangan positif terkecil yang bersisa 3 jika dibagi 7 dan bersisa 1 jika dibagi 4. Kunci: daftar sisa 3 bagi 7: $3, 10, 17$; $17 \bmod 4 = 1$ $\rightarrow$ jawabannya $17$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pencarian sistematis untuk modulus kecil; Teorema Sisa Tiongkok (*Chinese Remainder Theorem*) aljabar penuh tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 15.C untuk kasus sisa tak sama. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.2.</p>

  </details>

  <details>
  <summary><h3>E. Strategi uji kandidat dan eliminasi sistematis</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada disiplin menyelesaikan soal pilihan ganda maupun isian dengan membuang kandidat yang melanggar satu syarat saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeliminasi opsi atau kandidat secara cepat menggunakan aturan keterbagian sebelum menghitung panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip 'satu gagal = gugur'; urutan tes eliminasi dari yang termurah ($2, 5, 10 \to 4, 25 \to 3, 9 \to 11 \to 7$); pengecekan ulang jawaban akhir terhadap seluruh syarat awal soal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k$ syarat $S_1, S_2, \dots, S_k$, sebuah kandidat sah hanya jika $\bigwedge_{i=1}^{k} S_i = \text{benar}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada soal dengan kandidat terbatas, jangan uji satu kandidat sampai selesai semua syarat; uji satu syarat termudah untuk seluruh kandidat sekaligus guna mencoret mayoritas kandidat dalam satu sapuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari bilangan $4.158$, $4.284$, $4.365$, dan $4.536$, manakah yang habis dibagi $7, 8,$ dan $9$? Sapuan 1 (syarat 8, genap): $4.365$ ganjil (gugur), $4.158$ (akhir 158, 1 ganjil $\to 58+4=62$, $8\nmid 62$, gugur), $4.284$ (2 genap, $8\nmid 84$, gugur!). Hanya tersisa $4.536$ ($5$ ganjil, $36+4=40$, $8\mid 40$). Cek cepat syarat 9 ($4+5+3+6=18$) dan syarat 7 ($453-12=441 \to 44-2=42$), semuanya lulus! Latihan: Eliminasi kandidat berikut untuk syarat habis dibagi $12$ dan $11$: $1.584$, $2.376$, $3.168$, $4.224$. Kunci: uji $4$ dan $3$ dulu (semuanya lolos!), lalu uji $11$: $1584$ ($9-9=0$), $2376$ ($9-9=0$), $3168$ ($9-9=0$), $4224$ ($6-6=0$) $\to$ keempatnya memang kelipatan $132 = 12 \times 11$!</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan ketelitian verifikasi akhir agar tidak terhenti sebelum semua syarat diperiksa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan menggabungkan alur Subbab 13.A ke dalam konteks pemecahan soal. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Proyek Eksplorasi Pola Keterbagian dan Tabel Sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi lima kegiatan proyek terstruktur untuk mengeksplorasi pola keterbagian, palindrom, tabel modulo, dan rancangan kode periksa.</p>

  <details>
  <summary><h3>A. Menyusun peta uji keterbagian 2 hingga 15 pada satu lembar kerja</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada merangkum aturan, contoh uji, dan cara mencari sisa untuk pembagi $2$ sampai $15$ dalam format referensi ringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel referensi mandiri yang membedakan aturan ya/tidak dengan aturan pelestari sisa untuk pembagi $2$ hingga $15$.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom wajib peta uji: pembagi ($2..15$), jenis aturan (digit akhir, blok akhir, jumlah digit, selang-seling, pemotongan, atau komposit koprima), syarat lulus, serta status 'apakah langsung memberi sisa?'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi biner: Pelestari Sisa ($2, 3, 4, 5, 8, 9, 10, 11_{\text{blok}}, \text{blok-}1001$) vs Non-Pelestari Sisa Langsung ($7_{a-2b}, 13_{a+4b}$, komposit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 14 baris untuk pembagi $2$ s.d. $15$ (kecuali $14 = 2\times 7$). Isi setiap baris dengan rumus singkat dan satu contoh angka terhitung beserta verifikasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh isian baris pembagi 11: Aturan = selisih digit ganjil-genap dari kanan atau jumlah blok 2 digit; Contoh = $3.828$ ($16-5=11$, habis); Pelestari sisa = Ya (jika arah kanan ke kiri dijaga atau memakai blok 2 digit). Latihan proyek: Lengkapi baris untuk pembagi $14$ dan $15$ pada lembar kerja. Kunci: $14 = 2\times 7$ (genap dan lulus uji 7); $15 = 3\times 5$ (akhir 0 atau 5 dan jumlah digit kelipatan 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Proyek berbentuk tabel terstruktur tanpa memerlukan perangkat lunak khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3–8 dalam satu produk referensi untuk mendukung evaluasi Bab 17–18. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>B. Investigasi bilangan palindrom dan keterbagiannya oleh 11</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada membuktikan sifat menakjubkan bilangan palindrom berdigit genap terhadap pembagi 11.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelidiki dan membuktikan mengapa setiap bilangan palindrom dengan banyak digit genap pasti habis dibagi 11.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi bilangan palindrom ($1221, 456654$); pembuktian pada palindrom 4 digit $\overline{abba}$ dan 6 digit $\overline{abccba}$ bahwa setiap digit muncul tepat sekali di posisi ganjil dan sekali di posisi genap sehingga selisihnya selalu $0$; kasus palindrom berdigit ganjil (misal $121$ vs $131$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk palindrom $2k$ digit ($d_1 d_2 \dots d_k d_k \dots d_2 d_1$), $G_{\text{ganjil}} = G_{\text{genap}} = \sum_{i=1}^{k} d_i$, sehingga $G_{\text{ganjil}} - G_{\text{genap}} = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil 5 contoh palindrom 4 digit dan 6 digit, hitung selisih posisi ganjil-genapnya, lalu bandingkan dengan 5 contoh palindrom 3 digit dan 5 digit untuk melihat mana yang habis dibagi 11 dan mana yang tidak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Palindrom 4 digit $4.774$: $(4+7) - (7+4) = 0 \implies 11 \mid 4.774$ ($4.774 = 11 \times 434$). Palindrom 3 digit $373$: $(3+3) - 7 = -1 \implies 11 \nmid 373$. Namun $363$: $(3+3)-6 = 0 \implies 11 \mid 363$. Latihan investigasi: Tentukan syarat agar palindrom 3 digit $\overline{aba}$ habis dibagi 11. Kunci: $2a - b \equiv 0 \pmod{11}$, contoh $121, 242, 363, 484, 616, 737, 858, 979$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi eksplorasi pada palindrom desimal dan pembagi 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman bukti Subbab 6.A–6.C melalui objek matematika yang menarik. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>C. Eksplorasi tabel perkalian modulo m (penjumlahan & perkalian sisa)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada menyusun matriks operasi pada himpunan residu $\{0, 1, \dots, m-1\}$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati pola keteraturan, simetri, dan kemunculan angka $0$ pada tabel penjumlahan dan perkalian modulo $m$.</p>

  <h4>Poin bahasan</h4>
  <p>Penyusunan tabel penjumlahan modulo 5 dan perkalian modulo 5 serta modulo 6; pengamatan baris tanpa angka $0$ (pada $m = 5$) dibandingkan baris yang menghasilkan $0$ dari dua faktor bukan nol (misal $2 \times 3 \equiv 0 \pmod 6$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Entri baris $i$ kolom $j$ pada tabel perkalian modulo $m$ adalah $(i \cdot j) \bmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kisi berukuran $m \times m$ untuk $m = 5$ dan $m = 6$. Isi setiap sel dengan sisa perkalian $(i \cdot j) \bmod m$. Tandai sel bernilai $0$ dan sel bernilai $1$ untuk membandingkan perilaku modulus prima vs komposit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (tabel mod 6, baris 2): $2\times 1=2, 2\times 2=4, 2\times 3=0, 2\times 4=2, 2\times 5=4$. Terlihat angka $0$ muncul saat $2\times 3$, dan angka $1$ tidak pernah muncul di baris 2! Pada mod 5, setiap baris $1..4$ memuat semua angka $1, 2, 3, 4$ tepat satu kali. Latihan proyek: Susun tabel perkalian modulo $4$ untuk $\{1, 2, 3\}$ dan temukan pasangan bukan nol yang hasil kalinya $0$. Kunci: $2 \times 2 \equiv 0 \pmod 4$; hanya baris $1$ dan $3$ yang memuat angka $1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksplorasi bersifat visual-aritmetis pada $m \le 8$; struktur aljabar gelanggang $\mathbb{Z}/m\mathbb{Z}$ tidak diperkenalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi sifat perkalian dan peringatan pencoretan dari Subbab 9.D. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>D. Uji keandalan kode periksa pada nomor identifikasi buatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada merancang dan menguji nomor kartu siswa/anggota 6 digit yang dilindungi oleh 1 digit periksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang skema bobot sederhana modulo 10 atau 11 serta menguji ketahanannya terhadap kesalahan ketik.</p>

  <h4>Poin bahasan</h4>
  <p>Penetapan 5 digit data + 1 digit periksa ($d_6$); pemilihan vektor bobot $(w_1, \dots, w_6)$; simulasi dua jenis kesalahan (ubah 1 digit dan tukar 2 digit bersebelahan) untuk mengecek tingkat deteksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode sahih memenuhi $\sum_{i=1}^{6} w_i d_i \equiv 0 \pmod m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih modulus $m = 11$ (atau $10$) dan bobot berbeda $(1, 2, 3, 4, 5, 1)$. Hitung $d_6$ dari 5 digit tanggal lahir atau nomor acak. Uji dengan mengubah satu digit sembarang dan menukar posisi dua digit berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nomor data `2 4 1 0 5` dengan bobot $(1, 2, 3, 4, 5, 1)$ mod 11: $1(2)+2(4)+3(1)+4(0)+5(5) = 2+8+3+0+25 = 38 \equiv 5 \pmod{11}$. Agar total $\equiv 0 \pmod{11}$, pilih $d_6 = 11 - 5 = 6$, sehingga kode lengkap `241056`. Jika diketik salah menjadi `241506` (tukar posisi 4 dan 5), jumlah baru menjadi $2+8+3+20+0+6 = 39 \equiv 6 \not\equiv 0 \pmod{11}$ (terdeteksi!). Latihan proyek: Hitung $d_6$ untuk data `1 3 2 1 4` dengan skema bobot $(1, 2, 3, 4, 5, 1)$ mod 11. Kunci: $1+6+6+4+20 = 37 \equiv 4 \pmod{11} \implies d_6 = 7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema buatan dibatasi 6 digit; bila sisa menghasilkan $d_6 = 10$ pada mod 11, gunakan huruf `X` atau ubah satu digit awal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 12.C–12.D dalam bentuk eksperimen mandiri. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>E. Rubrik pemeriksaan mandiri akurasi langkah dan verifikasi sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada daftar periksa standar mutu sebelum menyerahkan jawaban proyek maupun ujian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan pembuktian, kebenaran rentang sisa, serta kesesuaian rumus balik pada seluruh pekerjaan.</p>

  <h4>Poin bahasan</h4>
  <p>Lima butir kendali mutu: (1) syarat $0 \le r < b$ terpenuhi; (2) uji balik $bq + r = a$ cocok; (3) arah notasi $a \mid b$ tepat; (4) pasangan faktor komposit benar-benar koprima; (5) metode pemotongan 7/13 tidak dipakai sebagai sisa non-nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist validasi 5 poin dengan ambang batas nol kesalahan hitung sebelum pekerjaan dinyatakan tuntas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan kelima pemeriksaan pada hasil Subbab 16.A–16.D sebelum melanjutkan ke latihan bertingkat di Bab 17.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit mandiri: Saat memeriksa jawaban proyek $N = -43$ dibagi $6$, cek butir (1) $r = 5 \in [0, 5]$ (lulus) dan cek butir (2) $6(-8) + 5 = -48 + 5 = -43$ (lulus). Latihan: Gunakan rubrik 5 poin untuk mengoreksi klaim '$12$ membagi $30$ bersisa $6$ karena $30 = 12(2) + 6$'. Kunci: butir (1) dan (2) benar ($0 \le 6 < 12$, $24+6=30$), tetapi kata 'membagi' pada butir (3) salah — seharusnya '$30$ dibagi $12$ bersisa $6$'.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai alat kendali mutu internal buku, bukan teori bilangan baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian proyek Bab 16 dan menyiapkan standar ketelitian untuk Bab 17–18. Rujukan utama: Burton, *Elementary Number Theory* (2011), §4.1–§4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Bertingkat Keterbagian dan Aritmetika Sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan soal latihan bertingkat dari level dasar hingga penalaran untuk memantapkan penguasaan seluruh materi Buku 10.</p>

  <details>
  <summary><h3>A. Latihan dasar: identifikasi habis dibagi, q, dan r</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada soal dasar notasi $a \mid b$ dan Algoritma Pembagian pada bilangan positif maupun negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketepatan membaca relasi keterbagian serta menghitung pasangan $(q, r)$ tanpa keliru tanda.</p>

  <h4>Poin bahasan</h4>
  <p>Soal penentuan nilai kebenaran $a \mid b$ dan $a \nmid b$; soal penulisan $a = bq + r$ untuk $a > 0$ dan $a < 0$; soal verifikasi kesalahan hasil bagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji penerapan langsung $a = bq + r$ dengan $0 \le r < b$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan seluruh butir secara tertulis dengan menuliskan nilai $k$ (untuk habis dibagi) atau pasangan $(q, r)$ lengkap beserta cek balik $bq + r = a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & Latihan (Paket Dasar): (1) Tentukan benar/salah: $8 \mid 0$, $0 \mid 8$, $-9 \mid 117$. (2) Cari $(q, r)$ dari $349 \div 14$ dan $-65 \div 9$. (3) Tunjukkan dengan sifat kombinasi linear bahwa jika $13 \mid 2.600$ dan $13 \mid 65$, maka $13 \mid 2.665$. Kunci tersedia di Subbab 17.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Tingkat kesulitan dasar (Bab 1–2); belum menggabungkan aturan uji cepat atau pangkat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1 dan Bab 2 secara menyeluruh. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §2.1, §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>B. Latihan menengah: uji 2 sampai 13 dan digit hilang</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerapan cepat aturan keterbagian untuk bilangan besar dan soal digit hilang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan dan ketelitian penggunaan uji keterbagian $2$–$13$, $25$, $125$, serta pembagi komposit koprima.</p>

  <h4>Poin bahasan</h4>
  <p>Soal uji multi-pembagi pada bilangan 6–9 digit; soal mencari satu atau dua digit hilang agar habis dibagi $12, 18, 36, 45,$ atau $11$; soal sisa langsung dari digit atau blok akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan aturan lokal ($2, 4, 5, 8, 25$) dengan aturan global ($3, 9, 11$) dan blok $1.001$ ($7, 13$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan langkah uji dari syarat digit akhir ke syarat jumlah digit atau blok 3 digit. Untuk soal digit hilang, tulis seluruh solusi yang memenuhi $0 \le d \le 9$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & Latihan (Paket Menengah): (1) Uji $84.726.135$ terhadap $3, 5, 9, 11$. (2) Tentukan semua pasangan $(a, b)$ agar bilangan 5 digit $\overline{7a42b}$ habis dibagi $36$. (3) Gunakan blok 3 digit untuk menguji $15.029.014$ terhadap $7, 11,$ dan $13$. Kunci tersedia di Subbab 17.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada uji keterbagian dan digit hilang tanpa soal narasi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 3–8 dan Subbab 13.A. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §2.1, §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>C. Latihan terapan: kalender, jam, dan pengemasan bersisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada soal kontekstual waktu, kalender, pengemasan, pembagian adil, dan digit periksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan menerjemahkan masalah dunia nyata ke dalam model sisa pembagian yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Soal jam 12/24; soal pergeseran hari dan tahun kabisat; soal kotak penuh vs kotak tambahan; soal pembagian adil dan pengecekan ISBN-10.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan modulo $7, 10, 11, 12, 24$ sesuai konteks masalah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan modulus konteks terlebih dahulu, catat apakah soal meminta sisa $r$, hasil bagi $q$, atau $q + 1$, lalu verifikasi hasil dengan kondisi awal soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & Latihan (Paket Terapan): (1) Jika 20 Mei 2026 hari Rabu, hari apakah 20 Mei 2029? (2) Sebuah gudang menyimpan $1.000$ kue untuk dimasukkan ke kotak isi $24$. Berapa kotak penuh, berapa sisa kue, dan berapa kotak minimal agar semua kue termuat? (3) Tentukan apakah ISBN-10 `0-13-110362-8` sahih. Kunci tersedia di Subbab 17.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Soal cerita berfokus pada satu hingga dua tahap model modulo.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 11, Bab 12, dan Bab 15. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §2.1, §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>D. Latihan penalaran: sisa pangkat besar dan kekongruenan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada soal penalaran aritmetika sisa, siklus pangkat, dan pembuktian sifat keterbagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemecahan masalah tingkat penalaran menggunakan reduksi modulo dan pola siklus sisa.</p>

  <h4>Poin bahasan</h4>
  <p>Soal penentuan digit satuan dan sisa pangkat besar; soal jumlah deret berpangkat modulo $m$; soal pembuktian paritas/kelas sisa ($n^2 \bmod 4$, $n^3 \bmod 9$); soal syarat sisa kembar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan sifat perkalian kekongruenan, residu negatif ($-1$), dan identifikasi periode siklus $T$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi basis terlebih dahulu, temukan periode siklus dengan mendaftar $3$–$6$ suku awal, dan cek kemungkinan pra-periode sebelum menghitung eksponen besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & Latihan (Paket Penalaran): (1) Tentukan digit satuan dari $3^{2025} + 7^{2026}$. (2) Hitung sisa pembagian $2^{100}$ oleh $7$ dan $9^{99}$ oleh $10$. (3) Cari bilangan bulat positif terkecil $N$ yang bersisa 2 jika dibagi 3, bersisa 3 jika dibagi 4, dan bersisa 4 jika dibagi 5. Kunci tersedia di Subbab 17.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan Teorema Euler atau CRT umum yang belum diajarkan di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 9, Bab 10, dan Subbab 15.C–15.D. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §2.1, §4.1–§4.3.</p>

  </details>

  <details>
  <summary><h3>E. Kunci jawaban ringkas dengan verifikasi langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyediaan kunci jawaban lengkap untuk seluruh paket latihan di Subbab 17.A–17.D.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memungkinkan pembaca melakukan koreksi mandiri tidak hanya pada hasil akhir, tetapi juga pada langkah antara.</p>

  <h4>Poin bahasan</h4>
  <p>Kunci jawaban terverifikasi untuk seluruh 12 butir latihan dari paket dasar, menengah, terapan, dan penalaran beserta langkah singkatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kunci memuat perhitungan inti dan pengecekan syarat batas $0 \le r < b$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jawabanmu dengan kunci di bawah ini. Jika ada angka yang berbeda, telusuri langkah antara untuk mengetahui apakah kesalahan terjadi pada aturan uji, pengurangan negatif, atau pemetaan indeks siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci 17.A: (1) $8\mid 0$ Benar ($k=0$), $0\mid 8$ Salah (tak terdefinisi), $-9\mid 117$ Benar ($k=-13$); (2) $349=14(24)+13$, $-65=9(-8)+7$; (3) $2.665=2.600+65=13(200+5)$. Kunci 17.B: (1) habis dibagi $3$ dan $5$, tidak habis dibagi $9$ ($S=36$? cek: $8+4+7+2+6+1+3+5 = 36$, ternyata habis dibagi $9$ dan $3$!), blok $11$: $35+61+72+84=252 \to 52+2=54$ (tidak habis dibagi $11$); (2) $b\in\{0,4,8\} \to (5,0), (1,4), (6,8)$; (3) $(014+15)-029 = 0$ (habis dibagi $7, 11,$ dan $13$). Kunci 17.C: (1) 3 tahun melewati 29 Feb 2028 $\to +4$ hari dari Rabu = Minggu; (2) $1.000=24(41)+16 \to 41$ penuh, sisa $16$, butuh $42$ kotak; (3) $\sum i d_i = 1(0)+2(1)+3(3)+4(1)+5(1)+6(0)+7(3)+8(6)+9(2)+10(8) = 0+2+9+4+5+0+21+48+18+80 = 187 = 11\times 17$ (sahih!). Kunci 17.D: (1) $3^1+7^2 \to 3+9=12 \to 2$; (2) $2^{100}=(2^3)^{33}\cdot 2 \equiv 2 \pmod 7$, $9^{99}\equiv (-1)^{99}\equiv 9 \pmod{10}$; (3) $N+1$ kelipatan $3, 4, 5 \to N+1=60 \implies N=59$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci mencakup seluruh soal pada Subbab 17.A–17.D; soal evaluasi akhir Bab 18 memiliki panduan diagnostik terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan umpan balik langsung bagi pembelajar mandiri. Rujukan utama: Marecek dkk., *Prealgebra 2e* (OpenStax, 2020), §2.4 & Burton (2011), §2.1, §4.1–§4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Evaluasi Akhir Keterbagian dan Sisa</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini berisi ujian komprehensif empat bagian untuk menilai kesiapan pembaca sebelum melangkah ke Buku 11 tentang kelipatan dan KPK.</p>

  <details>
  <summary><h3>A. Uji pemahaman konseptual dan sifat keterbagian</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada asesmen pemahaman definisi, sifat transitif/linear, dan pencegahan miskonsepsi notasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur ketepatan konseptual pembaca mengenai arti $a \mid b$, keunikan sisa, dan batas aturan jumlah digit.</p>

  <h4>Poin bahasan</h4>
  <p>Butir evaluasi konseptual: membedakan $a \mid b$ vs $a / b$; membuktikan atau menyangkal pernyataan keterbagian umum; menguji pemahaman syarat koprima pada pembagi komposit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penilaian berbasis alasan matematis dan contoh tandingan yang tepat, bukan sekadar tebakan benar/salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan soal evaluasi bagian A tanpa melihat catatan: (1) Jika $a \mid b$ dan $a \mid c$, apakah $a^2 \mid bc$? (2) Mengapa $6 \mid n$ tidak dapat diuji hanya dengan menjumlahkan digit? (3) Berikan contoh tandingan untuk 'jika $4 \mid n$ dan $6 \mid n$, maka $24 \mid n$'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & kunci evaluasi: (1) Ya, $b=ak_1, c=ak_2 \implies bc = a^2(k_1k_2)$. (2) Karena $6 \nmid 9$, sehingga $10a+b = 9a + (a+b)$ tidak menjamin $6 \mid 9a$ (contoh $15$). (3) $n = 12$ atau $n = 36$: habis dibagi $4$ dan $6$, tetapi $24 \nmid 36$. Latihan tambahan: Nyatakan mengapa $n^2$ tidak pernah bersisa 2 atau 3 jika dibagi 4. Kunci: $(2k)^2 = 4k^2 \equiv 0$, $(2k+1)^2 = 4(k^2+k)+1 \equiv 1 \pmod 4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menguji konsep inti Bab 1, Bab 2, Bab 8, dan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian pertama dari empat komponen evaluasi akhir Buku 10. Rujukan utama: Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1 & Burton (2011), Bab 2 & Bab 4.</p>

  </details>

  <details>
  <summary><h3>B. Uji kecepatan dan ketepatan aturan keterbagian 2 hingga 15</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada asesmen keterampilan menguji bilangan besar terhadap berbagai pembagi dalam waktu singkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kelancaran penerapan seluruh uji keterbagian $2$ hingga $15$ serta penentuan sisa langsung dari blok digit.</p>

  <h4>Poin bahasan</h4>
  <p>Paket soal uji cepat pada bilangan 6–10 digit; penentuan sisa bagi $4, 8, 9, 11, 25$ tanpa membagi penuh; eliminasi pembagi yang tidak memenuhi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akurasi 100% dengan strategi urutan pemangkasan Subbab 13.A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan soal uji kecepatan berikut dalam batas waktu mandiri 5 menit: (1) Uji $96.408$ terhadap $2, 3, 4, 6, 8, 9, 12, 18, 36$. (2) Tentukan sisa $517.429$ dibagi $4$, $9$, dan $25$. (3) Tentukan apakah $21.021.035$ habis dibagi $7$ dan $13$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & kunci evaluasi: (1) $96.408$: akhir `408` ($4$ genap, $8\mid 08$) $\to$ lolos $2, 4, 8$; jumlah digit $9+6+4+0+8 = 27$ $\to$ lolos $3, 9$; jadi lolos SEMUA ($2, 3, 4, 6, 8, 9, 12, 18, 36$)! (2) Bagi 4: `29` $\to$ sisa 1; bagi 9: buang sembilan `5+4`, `7+2`, tersisa `1+9` $\to$ sisa 1; bagi 25: `29` $\to$ sisa 4. (3) Blok 3 digit: $(035+21)-021 = 35$, habis dibagi 7 tetapi tidak habis dibagi 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Menguji keterampilan operasional Bab 3–8 dan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian kedua evaluasi akhir untuk memastikan kelancaran prosedur. Rujukan utama: Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1 & Burton (2011), Bab 2 & Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Uji pembagian bersisa dan aritmetika sisa</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada asesmen perhitungan sisa bilangan negatif, operasi modulo, dan siklus sisa pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur ketepatan menghitung sisa melalui kekongruenan modulo $m$ dan pola periodik pangkat besar.</p>

  <h4>Poin bahasan</h4>
  <p>Penentuan $(q, r)$ bilangan negatif; reduksi penjumlahan dan perkalian modulo $m$; penentuan digit satuan dan sisa pangkat besar; verifikasi perkalian dengan cek silang mod 9 dan mod 11.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh hasil akhir harus dinyatakan sebagai residu terkecil $0 \le r < m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan paket berikut: (1) Hitung $(q, r)$ untuk $-130 \div 11$. (2) Cari residu terkecil $(79 \times 83 - 45) \bmod 8$. (3) Tentukan sisa $4^{2025}$ dibagi $7$ dan digit satuan $13^{98}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & kunci evaluasi: (1) $-130 = 11(-12) + 2$, jadi $q=-12, r=2$. (2) $79\equiv -1$, $83\equiv 3$, $45\equiv 5 \pmod 8 \implies (-1)(3) - 5 = -8 \equiv 0 \pmod 8$. (3) $4^1\equiv 4, 4^2\equiv 2, 4^3\equiv 1 \pmod 7$ ($T=3$); $2025 = 3(675) + 0 \implies 4^{2025} \equiv 1 \pmod 7$. Untuk $13^{98}$ mod 10: siklus $3, 9, 7, 1$ ($T=4$); $98 = 4(24) + 2 \implies$ digit satuan $9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menguji penguasaan Bab 2, Bab 9, Bab 10, dan Subbab 13.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian ketiga evaluasi akhir yang menguji ketangguhan aritmetika modular dasar. Rujukan utama: Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1 & Burton (2011), Bab 2 & Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Uji pemecahan masalah terapan dan digit hilang</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada asesmen soal cerita multi-syarat, kalender, pengemasan, dan penentuan digit hilang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kemampuan mengintegrasikan berbagai aturan keterbagian dan sisa ke dalam pemecahan masalah kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Soal digit hilang dengan syarat gabungan; soal tanggal dan tahun kabisat; soal pengemasan dan pembagian bersisa sama; soal pengecekan digit periksa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian wajib mencantumkan seluruh kandidat yang memenuhi syarat batas soal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan tiga soal terapan berikut secara lengkap: (1) Tentukan semua digit $(x, y)$ agar $\overline{5x38y}$ habis dibagi $45$. (2) Jika 1 Januari 2028 hari Sabtu, hari apakah 1 Maret 2028? (3) Cari bilangan bulat positif terkecil $> 50$ yang bersisa 3 jika dibagi 4 maupun jika dibagi 9.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & kunci evaluasi: (1) $5\mid y \implies y\in\{0,5\}$. Jika $y=0$: $5+x+3+8+0 = 16+x \implies x=2$ ($52.380$). Jika $y=5$: $21+x \implies x=6$ ($56.385$). (2) Januari (31 hari $\to +3$), Februari 2028 (kabisat, 29 hari $\to +1$). Total $+4$ hari dari Sabtu $\to$ Rabu! (3) $N - 3$ habis dibagi 4 dan 9 (kelipatan 36). Nilai $> 50$: $36\times 2 + 3 = 75$ (cek: $75=4(18)+3$ dan $75=9(8)+3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Menguji penguasaan Bab 11, Bab 12, dan Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian keempat sekaligus penutup asesmen substantif Buku 10. Rujukan utama: Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1 & Burton (2011), Bab 2 & Bab 4.</p>

  </details>

  <details>
  <summary><h3>E. Panduan diagnostik hasil evaluasi dan jembatan ke Buku 11</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemetaan kelemahan berdasarkan skor per bagian serta pengarahan transisi ke buku berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mendiagnosis bab yang perlu diulang dan memahami kesiapannya memasuki Buku 11.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan skor tiap bagian (A–D) ke bab rujukan untuk pengulangan tertarget; ringkasan kompetensi prasyarat yang telah dikuasai (kelipatan sebagai dasar KPK, pembagian bersisa, dan uji keterbagian); jembatan konseptual menuju Buku 11 (*Kelipatan dan KPK dalam Jadwal*) dan Buku 12 (*Faktor dan Faktorisasi Prima*).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kesiapan lanjut: minimal 80% benar pada setiap bagian A–D sebelum melangkah ke Buku 11.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan setiap kekeliruan pada Subbab 18.A–18.D dengan peta berikut: salah di bagian A $\to$ ulangi Bab 1, 8, 14; salah di bagian B $\to$ ulangi Bab 3–7; salah di bagian C $\to$ ulangi Bab 2, 9, 10; salah di bagian D $\to$ ulangi Bab 11, 12, 15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tindak lanjut diagnostik: Jika pembaca masih keliru menghitung pergeseran hari melewati 29 Februari pada soal 18.D(2), pembaca dianjurkan mengulang Subbab 11.C–11.D terlebih dahulu sebelum mempelajari sinkronisasi jadwal multi-siklus pada Buku 11. Sebaliknya, jika seluruh bagian A–D tuntas di atas 80%, pembaca siap mempelajari kelipatan persekutuan terkecil (KPK) pada Buku 11 (*Kelipatan dan KPK dalam Jadwal*).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai penutup evaluatif Buku 10; materi KPK dan faktorisasi prima tidak dimulai di sini melainkan diserahkan sepenuhnya kepada Buku 11 dan Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 10 (*Keterbagian dan Sisa*) dan menjadi jembatan resmi menuju Buku 11. Rujukan utama: Dicky Susanto dkk., *Matematika SMP/MTs Kelas VII* (Kemendikbudristek, 2022), Bab 1 & Burton (2011), Bab 2 & Bab 4.</p>

  </details>

</details>
