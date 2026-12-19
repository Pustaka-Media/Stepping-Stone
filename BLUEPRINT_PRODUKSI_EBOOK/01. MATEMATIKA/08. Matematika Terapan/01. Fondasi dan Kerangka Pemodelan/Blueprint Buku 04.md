<h1>Analisis Dimensi, Skala, dan Peubah Tanpa-Dimensi</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 01. Fondasi dan Kerangka Pemodelan | <strong>Berkas:</strong> Blueprint Buku 04.md</p>

<p><strong>Batas Cakupan:</strong> Buku 04 membahas analisis dimensi ($M, L, T, \Theta, I$), konsistensi satuan, metode faktor rantai, metode Rayleigh, Teorema Buckingham $\Pi$, penskalaan, serta kesamaan dinamik model-prototipe; rasio dan kesamaan bentuk geometris murni menjadi milik Buku 03, pemodelan eksperimen dan interpolasi menjadi milik Buku 05, dan laju pertumbuhan serta peluruhan menjadi milik Buku 09 [S1][S2].</p>

<details>
<summary><h2>Bab 1: Gagasan Dimensi Besaran</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan konsep dimensi pokok $M, L, T$ beserta aturan aljabar dimensi sebelum menguji konsistensi persamaan fisik [S2].</p>
  <details>
  <summary><h3>A. Besaran pokok dan dimensi $[M], [L], [T]$</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sifat fisik besaran dari satuan ukurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dimensi massa, panjang, dan waktu dalam notasi kurung siku [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi dasar massa $M$, panjang $L$, waktu $T$</li>
    <li>Perbedaan dimensi vs satuan</li>
    <li>Besaran tambahan suhu $\Theta$ dan arus $I$</li>
    <li>Notasi $[Q]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi besaran $Q$ ditulis $[Q] = M^a L^b T^c$ untuk menyatakan ketergantungannya pada besaran pokok mekanika [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap faktor fisik dengan huruf dimensi pokoknya lalu jumlahkan eksponennya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kecepatan memiliki dimensi $[v] = L T^{-1}$, percepatan $[a] = L T^{-2}$, dan gaya $[F] = M L T^{-2}$. Latihan: tentukan dimensi energi $[E] = [F\cdot L]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem satuan astronomi atau Planck [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi seluruh bab analisis dimensi Buku 04 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $[\text{meter}]$ sebagai dimensi alih-alih $[L]$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Dimensi besaran turunan mekanika dan fluida</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dimensi luas, volume, massa jenis, tekanan, dan debit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rumus dimensi besaran turunan tanpa menghafal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas $L^2$ dan volume $L^3$</li>
    <li>Massa jenis $M L^{-3}$</li>
    <li>Tekanan $M L^{-1} T^{-2}$</li>
    <li>Debit volumetrik $L^3 T^{-1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi besaran turunan adalah hasil kali pangkat dimensi besaran penyusunnya menurut definisi fisika [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari definisi dasar (misal $p = F/A$), ganti tiap suku dengan dimensinya, lalu sederhanakan pangkat [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tekanan $p = F/A$ memiliki $[p] = (MLT^{-2}) / L^2 = M L^{-1} T^{-2}$; debit $Q = A v$ memiliki $[Q] = L^2 (LT^{-1}) = L^3 T^{-1}$. Latihan: tentukan dimensi viskositas dinamik $\mu$ dari $\tau = \mu (dv/dy)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Besaran elektromagnetik lanjutan dibahas di Bidang Kelistrikan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Bahan tabel rujukan Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa percepatan gravitasi $g$ berdimensi $LT^{-2}$, bukan $LT^{-1}$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Besaran berdimensi satu (tanpa dimensi)</h3></summary>
  <p><strong>Catatan:</strong> Memahami sudut radian, regangan, dan rasio sejenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali besaran dengan $[Q] = 1$ dan perannya di fungsi transenden [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut $\theta = s/r$ ($L/L = 1$)</li>
    <li>Regangan $\varepsilon = \Delta L/L$</li>
    <li>Fungsi $\sin, \exp, \ln$ wajib menerima argumen tanpa dimensi</li>
    <li>Pengali murni numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran tanpa dimensi memiliki eksponen nol pada seluruh dimensi pokok: $[\Pi] = M^0 L^0 T^0 = 1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi dimensi pembilang dan penyebut; bila semua pangkat saling menghapus menjadi $0$, besaran bersifat tanpa dimensi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada peluruhan $N(t) = N_0 e^{-kt}$, karena argumen $-kt$ wajib tanpa dimensi maka $[k] = T^{-1}$. Latihan: tentukan dimensi $\omega$ pada $\sin(\omega t)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis laju peluruhan eksponensial penuh ada di Buku 09 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung bagi peubah $\Pi$ Bab 6 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan besaran bersatuan meter langsung ke dalam $\ln(x)$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Aljabar perkalian, pembagian, dan perpangkatan dimensi</h3></summary>
  <p><strong>Catatan:</strong> Aturan eksponen saat besaran digabungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi dimensi kompleks memakai hukum eksponen [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$[AB] = [A][B]$</li>
    <li>$[A/B] = [A][B]^{-1}$</li>
    <li>$[A^p] = [A]^p$</li>
    <li>Konstanta numerik $[c] = 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang konstanta bilangan murni $c$, berlaku $[c A^p B^q] = [A]^p [B]^q$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan pangkat $M$, $L$, dan $T$ secara terpisah lalu jumlahkan eksponennya [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Energi kinetik $\frac{1}{2} m v^2$ berdimensi $M (LT^{-1})^2 = M L^2 T^{-2}$; faktor $\frac{1}{2}$ tidak menyumbang dimensi. Latihan: cek dimensi $\frac{1}{2}\rho v^2$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Penjumlahan dua besaran berbeda dimensi tidak terdefinisi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di setiap langkah Bab 4 (menebak rumus) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikutsertakan angka $2$ atau $\pi$ dalam pemeriksaan dimensi [S2].</p>
  </details>
  <details>
  <summary><h3>E. Prinsip dimensi konstanta fisika (misal $G, R$)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dimensi konstanta proporsionalitas dari hukum fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dimensi $G$ dari hukum gravitasi Newton [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum $F = G m_1 m_2 / r^2$</li>
    <li>Isolasi $[G] = [F][r^2]/[m^2]$</li>
    <li>Perbedaan konstanta murni vs konstanta berdimensi</li>
    <li>Dampak pergantian satuan pada nilai numerik konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta berdimensi memiliki dimensi unik agar kedua ruas hukum fisika homogen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan seluruh variabel selain konstanta ke satu ruas lalu evaluasi dimensinya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $F = G m_1 m_2 / r^2$: $[G] = (MLT^{-2})(L^2)/M^2 = M^{-1} L^3 T^{-2}$. Latihan: turunkan dimensi konstanta pegas $k$ pada $F = kx$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan nilai eksperimental $G$ dibahas pada Fisika [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung ke Bab 2 (konsistensi satuan) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh konstanta dalam rumus fisika tidak memiliki satuan [S2].</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan rasio geometri Buku 03 dan analisis dimensi Buku 04</h3></summary>
  <p><strong>Catatan:</strong> Penegasan batas cakupan dalam Rumpun 01.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan cukup memakai kesebangunan $k, k^2, k^3$ dan kapan wajib analisis dimensi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 03: bentuk sebangun dan skala geometri</li>
    <li>Buku 04: dimensi $M,L,T$ dan peubah $\Pi$</li>
    <li>Contoh transisi maket jembatan ke terowongan angin</li>
    <li>Pemisahan tegas topik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 03 membandingkan objek sejenis secara geometris, sedangkan Buku 04 membangun kesebandingan fisik lintas besaran berbeda [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah soal hanya melibatkan panjang/luas/volume (Buku 03) atau melibatkan gaya, massa, dan viskositas (Buku 04) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung luas atap maket $1:50$ cukup memakai $50^2$ (Buku 03); memprediksi gaya angkat sayap pesawat membutuhkan bilangan Reynolds dan Mach (Buku 04). Latihan: klasifikasikan tiga soal fisika terapan [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pertumbuhan/peluruhan masuk ke Buku 09 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketertiban batas cakupan Rumpun 01 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus skala geometris murni untuk fenomena yang melibatkan viskositas fluida [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konsistensi Satuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci prinsip homogenitas dimensional untuk menguji kebenaran setiap suku persamaan [S2].</p>
  <details>
  <summary><h3>A. Prinsip homogenitas dimensional</h3></summary>
  <p><strong>Catatan:</strong> Setiap suku yang dijumlahkan atau disamakan wajib berdimensi identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji sah tidaknya suatu persamaan dengan memeriksa semua sukunya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $[A] = [B]$ pada $A + B$</li>
    <li>Syarat kedua ruas sama</li>
    <li>Deteksi cepat rumus salah ketik</li>
    <li>Keterbatasan: lolos dimensi belum tentu angka benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan $E_1 + E_2 = E_3$ homogen secara dimensional bila $[E_1] = [E_2] = [E_3]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti tiap suku terpisah menjadi $M^a L^b T^c$ dan bandingkan pangkat ketiga huruf dasar tersebut [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $s = v_0 t + \frac{1}{2} a t^2$: $[s]=L$, $[v_0 t]=(LT^{-1})T=L$, $[at^2]=(LT^{-2})T^2=L$ (sah homogen). Latihan: uji $v^2 = v_0^2 + 2as$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat mendeteksi kesalahan koefisien numerik seperti $1/2$ tertukar dengan $1/3$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi uji utama Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus pasti benar 100% hanya karena lulus uji dimensi [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menemukan dimensi suku yang tidak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Mencari dimensi koefisien empiris $a, b$ dari persamaan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi setiap parameter pada persamaan polinomial fisik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $y(t) = a + bt + ct^2$</li>
    <li>Setiap suku wajib menyamai dimensi $y$</li>
    <li>Penulisan satuan parameter $a, b, c$</li>
    <li>Contoh jarak dan posisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y = a + bt + ct^2$, maka $[a]=[y]$, $[b]=[y]T^{-1}$, dan $[c]=[y]T^{-2}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan dimensi masing-masing suku secara terpisah dengan dimensi ruas kiri [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika posisi $x$ (m) dinyatakan $x = A + Bt^2$, maka $[A]=L$ (m) dan $[B]=LT^{-2}$ ($\text{m/s}^2$). Latihan: cari dimensi $b$ pada persamaan van der Waals $(p+a/V^2)(V-b)=RT$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi nilai numerik $A, B$ dari data dibahas di Buku 05–06 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam kalibrasi alat eksperimen [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien $B$ tidak bersatuan karena ditulis di depan variabel $t^2$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Uji dimensi argumen fungsi eksponensial, logaritma, dan trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Setiap argumen fungsi transenden wajib tak berdimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa persamaan gelombang dan peluruhan agar argumennya murni skalar [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $[x]=1$ pada $e^x, \ln(x), \sin(x)$</li>
    <li>Penentuan satuan konstanta redaman</li>
    <li>Dimensi fase $\omega t + \phi$</li>
    <li>Kasus skala waktu karakteristik $\tau$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $f \in \{\exp, \ln, \sin, \cos\}$, argumen $u$ dalam $f(u)$ wajib memenuhi $[u] = 1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak seluruh isi tanda kurung fungsi transenden lalu samakan dimensinya dengan $M^0 L^0 T^0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada getaran teredam $x(t) = A e^{-\gamma t} \cos(\omega t)$, wajib $[\gamma]=T^{-1}$, $[\omega]=T^{-1}$, dan $[A]=L$. Latihan: cek dimensi $k$ pada $T(x)=T_0 e^{-kx}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi persamaan diferensial getaran berada di cabang Persamaan Diferensial [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan penskalaan Bab 5 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $e^{-t}$ dengan $t$ bersatuan detik tanpa konstanta pembagi $1/\tau$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menjaga konsistensi awalan SI (kilo, mili, mikro)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah orde $10^3$ atau $10^6$ ketika memakai rumus baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi seluruh besaran ke satuan dasar SI (kg, m, s) sebelum substitusi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Awalan $k=10^3, m=10^{-3}, \mu=10^{-6}$</li>
    <li>Kesalahan mencampur cm dengan m</li>
    <li>Satuan massa gram vs kilogram pada Newton</li>
    <li>Verifikasi hasil akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan baku mekanika SI memakai kombinasi koheren $\text{kg}, \text{m}, \text{s}$ sehingga $1\,\text{N} = 1\,\text{kg}\cdot\text{m/s}^2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh input ke kg, m, dan s sebelum memasukkan ke rumus gaya, energi, atau daya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Massa $500$ g ($0{,}5$ kg) pada kecepatan $72$ km/jam ($20$ m/s) memiliki energi kinetik $\frac{1}{2}(0{,}5)(20)^2 = 100$ J. Latihan: hitung daya bila dilakukan selama $400$ ms [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi satuan imperial rinci dilanjutkan di Bab 3 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan massa $500$ g langsung ke rumus Newton sehingga hasil meleset $1.000\times$ [S3].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa homogenitas sebelum simulasi numerik</h3></summary>
  <p><strong>Catatan:</strong> Langkah cepat menyaring kesalahan persamaan sebelum diprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu halaman rumus fisika dalam dua menit [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tandai semua tanda $+$ dan $-$</li>
    <li>Bandingkan dimensi kiri-kanan</li>
    <li>Cek semua argumen $\exp/\ln/\sin$</li>
    <li>Uji satuan keluaran akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formula siap dihitung bila lulus uji homogenitas suku, argumen transenden, dan satuan output [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tabel dimensi untuk setiap variabel di atas kertas sebelum mengetik persamaan ke kalkulator/kode [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $p + \frac{1}{2}\rho v^2 + \rho g h = C$: semua suku berdimensi $ML^{-1}T^{-2}$ (Pa), sehingga sah. Latihan: audit $Q = v^2 A / g$ untuk debit aliran [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian konvergensi algoritma numerik di luar Buku 04 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 menuju konversi gabungan Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung angka dengan rumus yang belum pernah diuji dimensinya [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konversi Satuan Gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih metode faktor rantai (<em>factor-label</em>) untuk mengonversi laju, massa jenis, tekanan, dan daya [S3].</p>
  <details>
  <summary><h3>A. Metode faktor rantai (pencoretan satuan)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pecahan konversi bernilai satu untuk menghindari salah kali/bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan majemuk dua atau tiga dimensi secara bebas salah [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas pecahan bernilai 1 (misal $1\,\text{m}/100\,\text{cm}$)</li>
    <li>Penempatan satuan pencoret diagonal</li>
    <li>Konversi km/jam ke m/s ($\div 3{,}6$)</li>
    <li>Cek satuan sisa akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor konversi sah bernilai kuantitatif $1$, misalnya $\frac{1000\,\text{m}}{1\,\text{km}} = 1$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rantai perkalian pecahan sehingga seluruh satuan lama tercoret diagonal dan tersisa satuan target [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversi $90$ km/jam: $90 \frac{\text{km}}{\text{jam}} \times \frac{1000\,\text{m}}{1\,\text{km}} \times \frac{1\,\text{jam}}{3600\,\text{s}} = 25$ m/s. Latihan: ubah $15$ m/s ke km/jam [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Satuan lokal kuno yang tidak baku di luar bahasan ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 2D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $3{,}6$ ketika seharusnya mengalikan (dari m/s ke km/jam) [S3].</p>
  </details>
  <details>
  <summary><h3>B. Konversi satuan berpangkat dua dan tiga</h3></summary>
  <p><strong>Catatan:</strong> Memangkatkan faktor konversi panjang untuk luas dan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi $\text{cm}^2 \to \text{m}^2$ dan $\text{g/cm}^3 \to \text{kg/m}^3$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$(1\,\text{m}/100\,\text{cm})^2 = 10^{-4}$</li>
    <li>$(1\,\text{m}/100\,\text{cm})^3 = 10^{-6}$</li>
    <li>Konversi massa jenis air $1\,\text{g/cm}^3 = 1.000\,\text{kg/m}^3$</li>
    <li>Konversi debit $\text{L/s} \to \text{m}^3/\text{s}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor konversi linear $c$ menjadi $c^2$ untuk luas dan $c^3$ untuk volume [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bungkus seluruh faktor linear di dalam tanda kurung lalu pangkatkan sesuai pangkat satuannya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Massa jenis $2{,}7\,\text{g/cm}^3$: $2{,}7 \frac{\text{g}}{\text{cm}^3} \times \frac{1\,\text{kg}}{1000\,\text{g}} \times \left(\frac{100\,\text{cm}}{1\,\text{m}}\right)^3 = 2.700\,\text{kg/m}^3$. Latihan: ubah $0{,}85\,\text{g/cm}^3$ ke $\text{kg/m}^3$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi kerapatan akibat suhu tidak dihitung di sini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4B Buku 03 dengan metode pencoretan formal [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $100\,\text{cm}/1\,\text{m}$ tanpa pangkat tiga saat mengonversi $\text{cm}^3$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Konversi satuan tekanan, energi, dan daya</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan satuan praktis (bar, kWh, hp) ke satuan SI (Pa, J, W).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu berpindah antar-satuan teknik dengan faktor rantai akurat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$1\,\text{bar} = 10^5\,\text{Pa}$</li>
    <li>$1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$</li>
    <li>$1\,\text{kPa} = 1.000\,\text{N/m}^2$</li>
    <li>Pengubahan laju energi W = J/s</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan turunan dinyatakan sebagai kombinasi SI: $1\,\text{Pa} = 1\,\text{N/m}^2$, $1\,\text{W} = 1\,\text{J/s}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah satuan komersial ke padanan SI dasarnya lalu kalikan dengan waktu/luas terkait [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lampu $100$ W menyala $10$ jam memakai $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$. Tekanan $2{,}5$ bar sama dengan $250.000$ Pa. Latihan: ubah $1{,}8$ MJ ke kWh [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tarif listrik progresif PLN berada di luar bahasan fisika satuan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam kasus energi dan pompa [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kW (daya) dengan kWh (energi) [S3].</p>
  </details>
  <details>
  <summary><h3>D. Konversi debit, fluks, dan konsentrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi $\text{L/menit}$ ke $\text{m}^3/\text{s}$ serta $\text{mg/L}$ ke $\text{kg/m}^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan data lingkungan dan hidraulika dalam satuan SI penuh [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$1\,\text{m}^3 = 1.000\,\text{L}$</li>
    <li>Konversi $60\,\text{L/mnt} = 10^{-3}\,\text{m}^3/\text{s}$</li>
    <li>Kesetaraan $1\,\text{mg/L} = 10^{-3}\,\text{kg/m}^3$</li>
    <li>Fluks massa $\dot{m} = Q \cdot C$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks massa terlarut dihitung sebagai $\dot{m} = Q \cdot C$ dengan satuan akhir $\text{kg/s}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi $Q$ ke $\text{m}^3/\text{s}$ dan $C$ ke $\text{kg/m}^3$ sebelum mengalikan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Debit $120\,\text{L/mnt} = 0{,}002\,\text{m}^3/\text{s}$ dengan konsentrasi $50\,\text{mg/L} = 0{,}05\,\text{kg/m}^3$ memberi laju massa $0{,}0001\,\text{kg/s}$ ($0{,}36$ kg/jam). Latihan: ubah ke gram/hari [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia reaksi pelarut berada di Bidang Kimia [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menopang Bab 13 (debit saluran) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan L/menit dengan mg/L lalu memberi label kg/s [S1].</p>
  </details>
  <details>
  <summary><h3>E. Audit faktor konversi dalam rumus empiris</h3></summary>
  <p><strong>Catatan:</strong> Mewaspadai rumus teknik lama yang koefisiennya terikat pada satu set satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai apakah suatu konstanta empiris akan berubah jika satuan diubah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda rumus koheren SI vs rumus empiris</li>
    <li>Cara mengubah konstanta empiris ke satuan baru</li>
    <li>Contoh rumus debit Manning koefisien $1$ (SI) vs $1{,}486$ (imperial)</li>
    <li>Pencatatan satuan wajib di samping rumus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta berdimensi berubah ketika satuan input diganti sesuai faktor konversi tiap variabel [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan satuan baru yang dinyatakan dalam satuan lama ke dalam rumus lalu gabungkan semua angka konversi ke konstanta baru [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada rumus empiris kecepatan pipa Hazen-Williams $v = k_{\text{HW}} C R_h^{0{,}63} S^{0{,}54}$, nilai $k_{\text{HW}} = 0{,}849$ (satuan SI: m, s) berubah menjadi $1{,}318$ (satuan imperial: ft, s) karena faktor $3{,}28084^{1-0{,}63} \approx 1{,}552$. Latihan: periksa dimensi tersirat $k_{\text{HW}}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian sejarah satuan imperial tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju penebakan rumus Bab 4 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta rumus SI sambil memasukkan tinggi dalam cm atau kaki [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analisis Dimensi Menebak Bentuk Rumus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode Rayleigh untuk menurunkan bentuk hukum fisika hingga konstanta tak berdimensi [S2].</p>
  <details>
  <summary><h3>A. Metode Rayleigh: $Q = C\, x_1^a x_2^b x_3^c$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sistem persamaan linear dari kesamaan eksponen $M, L, T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk fungsional besaran dari daftar variabel pengaruhnya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan daftar variabel fisik relevan</li>
    <li>Penulisan $Q = C x_1^a x_2^b x_3^c$</li>
    <li>Penyamaan pangkat $M, L, T$ menjadi SPL $3\times 3$</li>
    <li>Makna konstanta murni $C$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyamakan eksponen $M, L, T$ di kedua ruas $Q = C \prod x_i^{\alpha_i}$, diperoleh sistem linear bagi $\alpha_i$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dimensi setiap besaran, kumpulkan eksponen $M, L, T$ di ruas kanan, lalu pecahkan SPL terhadap eksponen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periode bandul $T = C m^a \ell^b g^c$: $T = M^a L^{b+c} T^{-2c}$ memberi $a=0, c=-1/2, b=1/2$, sehingga $T = C\sqrt{\ell/g}$. Latihan: turunkan kecepatan gelombang $v = C\sqrt{T/\mu}$ pada dawai [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta murni $C$ (misal $2\pi$) tidak dapat ditemukan dari analisis dimensi saja [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Landasan bagi Teorema Buckingham $\Pi$ Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan variabel yang tidak relevan atau melupakan variabel penting (misal $g$) [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menaksir gaya hambat fluida pada benda bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $F_D \propto \rho A v^2$ pada aliran kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun SPL untuk gaya hambat dan mengidentifikasi hubungan kuadratik $v^2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel $\rho, A, v$ (mengabaikan viskositas pada $Re$ tinggi)</li>
    <li>Dimensi $[F_D]=MLT^{-2}$, $[\rho]=ML^{-3}$, $[A]=L^2$, $[v]=LT^{-1}$</li>
    <li>Solusi $a=1, b=1, c=2$</li>
    <li>Bentuk $F_D = C_D \frac{1}{2}\rho A v^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $F_D = C \rho^a A^b v^c$, penyamaan dimensi menghasilkan $a=1, b=1, c=2$, yaitu $F_D \propto \rho A v^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga persamaan $M, L, T$, selesaikan $a$ dari $M$, $c$ dari $T$, lalu $b$ dari $L$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan mobil naik $2\times$ ($v \to 2v$), gaya hambat udara naik $4\times$ dan daya hambat ($F_D v$) naik $8\times$. Latihan: cek dampak kenaikan luas penampang $30\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Koefisien hambat $C_D(Re)$ dibahas pada Mekanika Fluida/Bab 8 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi uji model pesawat Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gaya hambat udara hanya sebanding dengan kecepatan $v$ pada jalan tol [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menaksir kecepatan jatuh tetes hujan atau kecepatan gelombang</h3></summary>
  <p><strong>Catatan:</strong> Penerapan tambahan metode Rayleigh pada dua fenomena klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus gelombang laut dalam $v \propto \sqrt{g\lambda}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang gravitasi: variabel $g, \lambda, \rho$</li>
    <li>Bukti massa jenis $\rho$ lenyap ($a=0$)</li>
    <li>Hasil $v = C\sqrt{g\lambda}$</li>
    <li>Pengecekan satuan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $v = C g^a \lambda^b \rho^c$, hanya eksponen $c=0, a=1/2, b=1/2$ yang memenuhi homogenitas [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dimensi ketiga variabel, selesaikan $c$ terlebih dahulu dari $M$, lalu $a$ dan $b$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang sepanjang $\lambda=10$ m dan $g=9{,}8\,\text{m/s}^2$ memiliki skala kecepatan $\sqrt{98}\approx 9{,}9$ m/s. Latihan: turunkan kecepatan suara di gas dari $p$ dan $\rho$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Gelombang permukaan dangkal ($h \ll \lambda$) memerlukan variabel kedalaman $h$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melatih pengenalan variabel gugur (<em>zero exponent</em>) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $\rho$ ke hasil akhir meski eksponennya terbukti nol [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menghadapi kasus lebih dari tiga variabel (munculnya grup $\Pi$)</h3></summary>
  <p><strong>Catatan:</strong> Apa yang terjadi bila jumlah variabel $n > k+1$ sehingga SPL punya variabel bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hasil Rayleigh dalam bentuk fungsi tak berdimensi $f(\Pi)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gaya hambat dengan viskositas $\mu$</li>
    <li>Empat variabel $(\rho, v, L, \mu)$ dalam $M,L,T$</li>
    <li>Satu parameter bebas menghasilkan $\rho v L / \mu$</li>
    <li>Jembatan langsung menuju Bab 6–7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat lebih dari 3 variabel independen dalam sistem $M,L,T$, eksponen tersisa dikelompokkan menjadi peubah tanpa dimensi $\Pi_j$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecahkan SPL dalam salah satu eksponen bebas (misal $d$ milik $\mu$), lalu kumpulkan suku berpangkat $d$ menjadi satu rasio [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasukkan $\mu$ pada gaya hambat memberi $F_D = \rho L^2 v^2 \cdot \Phi\left(\frac{\mu}{\rho v L}\right)$, memperkenalkan bilangan Reynolds. Latihan: uji kasus $d=1$ (aliran Stokes $F_D \propto \mu L v$) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk eksplisit fungsi $\Phi$ wajib ditentukan lewat eksperimen atau teori fluida [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan mulus ke Bab 6 dan Teorema Buckingham $\Pi$ Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerah saat SPL punya 4 variabel dan 3 persamaan alih-alih menulis parameter bebasnya [S2].</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan analisis dimensi dalam menemukan konstanta dan bentuk jumlah</h3></summary>
  <p><strong>Catatan:</strong> Kapan analisis dimensi gagal membedakan dua rumus berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua kelemahan mendasar metode Rayleigh [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak menemukan faktor numerik ($2\pi, \frac{1}{2}$)</li>
    <li>Tidak membedakan suku berdimensi sama ($v_0 t$ vs $at^2$)</li>
    <li>Tergantung penuh pada pemilihan variabel awal</li>
    <li>Wajib validasi eksperimen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi hanya menentukan <em>struktur</em> perkalian pangkat yang mungkin, bukan konstanta numerik maupun kombinasi penjumlahan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Padukan hasil analisis dimensi dengan satu atau dua titik eksperimen untuk menentukan nilai $C$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada energi kinetik, dimensi hanya memberi $C m v^2$ tanpa bisa mengetahui $C = 1/2$. Pada gerak lurus, dimensi tidak dapat memastikan apakah $v_0 t + \frac{1}{2}at^2$ atau $v_0 t + at^2$. Latihan: beri satu contoh lain [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan $C$ dari data dibahas di Buku 05–06 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum penskalaan Bab 5 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rumus hasil analisis dimensi sudah selesai tanpa diuji eksperimen [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gagasan Penskalaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan teknik <em>scaling</em> dan <em>nondimensionalization</em> persamaan matematis sederhana [S2].</p>
  <details>
  <summary><h3>A. Memilih skala karakteristik $L_c, T_c, U_c$</h3></summary>
  <p><strong>Catatan:</strong> Menormalisasi variabel fisik agar bernilai sekitar orde $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skala alami dari kondisi awal atau batas masalah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala panjang $L_c$ dan waktu $T_c$</li>
    <li>Variabel terukur $x^* = x/L_c, t^* = t/T_c$</li>
    <li>Rentang nilai ideal $O(1)$</li>
    <li>Pengurangan masalah skala angka ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel tak berdimensi didefinisikan sebagai $x^* = x/L_c$ dan $t^* = t/T_c$ dengan $L_c, T_c > 0$ dipilih sesuai ukuran fisik masalah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil parameter awal/geometri utama (misal panjang batang $L$ atau tinggi awal $h_0$) sebagai pembagi [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jatuhnya benda dari tinggi $h_0=20$ m ($g=10$), pilih $y^*=y/h_0$ dan $T_c=\sqrt{h_0/g}=\sqrt{2}$ s sehingga persamaan gerak menjadi $d^2 y^*/dt^{*2} = -1$. Latihan: pilih skala untuk peluruhan $dN/dt = -kN$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perturbasi asimptotik penuh berada di cabang Persamaan Diferensial lanjut [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi penyederhanaan Bab 5B–E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih skala karakteristik sembarang yang tidak ada kaitannya dengan data masalah [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menghapus dimensi dari persamaan aljabar dan diferensial</h3></summary>
  <p><strong>Catatan:</strong> Substitusi $y = Y_c y^*$ dan $t = T_c t^*$ lalu membagi koefisien terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ulang persamaan fisika dalam bentuk tak berdimensi murni [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai $dy/dt = (Y_c/T_c)(dy^*/dt^*)$</li>
    <li>Pengelompokan konstanta menjadi angka tanpa dimensi</li>
    <li>Pengurangan jumlah parameter bebas</li>
    <li>Pencegahan salah koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah $y=Y_c y^*, t=T_c t^*$ mengubah $m\ddot{y} + c\dot{y} + ky = 0$ menjadi $\ddot{y}^* + 2\zeta \dot{y}^* + y^* = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan variabel bertanda bintang, bagi seluruh persamaan dengan koefisien suku utama, dan beri nama pada rasio konstanta yang tersisa [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pertumbuhan logistik $dP/dt = rP(1-P/K)$, gunakan $u=P/K$ dan $\tau=rt$ sehingga menjadi $du/d\tau = u(1-u)$ tanpa parameter tersisa. Latihan: tak-dimensikan pendinginan Newton $dT/dt = -k(T-T_a)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian eksplisit PDB dibahas di cabang Persamaan Diferensial [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan utama model pertumbuhan Buku 09 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menerapkan aturan rantai pada turunan kedua ($1/T_c^2$) [S2].</p>
  </details>
  <details>
  <summary><h3>C. Mengenali suku dominan dan suku yang dapat diabaikan</h3></summary>
  <p><strong>Catatan:</strong> Membaca besaran parameter kecil $\varepsilon \ll 1$ hasil penskalaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan suatu efek fisik dapat disederhanakan pada orde pertama [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan parameter $\varepsilon = 0{,}01$ vs $1$</li>
    <li>Penyederhanaan model tahap awal</li>
    <li>Kewaspadaan bila suku koefisien $\varepsilon$ berupa turunan tertinggi</li>
    <li>Verifikasi kembali setelah diabaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh variabel bertanda bintang berorde $O(1)$ dan suatu koefisien bernilai $\varepsilon \ll 1$, suku tersebut menyumbang efek kecil (kecuali masalah perturbasi singular) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi angka numerik semua koefisien tanpa dimensi sesudah penskalaan untuk melihat mana yang dominan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bandul dengan redaman $\varepsilon = 0{,}02$, gerak 1–2 ayunan pertama mendekati harmonik sederhana $\ddot{\theta}+\theta=0$. Latihan: evaluasi $\varepsilon$ jika $c$ dinaikkan $20\times$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori lapisan batas (<em>boundary layer</em>) dibahas pada mata kuliah lanjut [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Alasan praktis mengapa ilmuwan melakukan <em>nondimensionalization</em> [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku kecil sebelum memastikan variabelnya benar-benar berorde $O(1)$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan numerik penskalaan saat berhitung</h3></summary>
  <p><strong>Catatan:</strong> Menghindari overflow/underflow antara ukuran nano dan mega.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat skala $O(1)$ dalam pemodelan komputer [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah angka $10^{-15}$ bercampur $10^{12}$</li>
    <li>Stabilisasi grafik dan tabel</li>
    <li>Rasio sensitivitas lebih transparan</li>
    <li>Kemudahan perbandingan lintas eksperimen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan menjaga bilangan dalam rentang numerik sehat sehingga galat pembulatan komputasi berkurang [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rentang besaran asli terhadap rentang variabel $O(1)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah tegangan $10^7$ Pa menjadi $p^* = p/p_{\text{ref}} \in [0, 1]$ memudahkan perbandingan hasil dua mesin berbeda ukuran. Latihan: skalakan data $[0{,}002; 0{,}008]$ detik [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Standar IEEE-754 tidak dibahas detail [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke pemodelan data Buku 05 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memplot besaran $10^{-6}$ dan $10^3$ di satu sumbu tanpa penskalaan [S3].</p>
  </details>
  <details>
  <summary><h3>E. Mengembalikan hasil tak berdimensi ke satuan fisik asli</h3></summary>
  <p><strong>Catatan:</strong> Langkah penutup wajib agar angka dapat dibaca pengguna lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan kembali output $y^*$ dengan skala karakteristik $Y_c$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik $y = Y_c y^*$ dan $t = T_c t^*$</li>
    <li>Uji satuan akhir</li>
    <li>Pengecekan batas waktu dan nilai awal</li>
    <li>Pelaporan angka berdimensi jelas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi balik adalah $y(t) = Y_c \cdot y^*(t/T_c)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh hasil variabel bertanda bintang dengan skala karakteristik asalnya dan periksa satuan akhirnya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $T_c = \sqrt{2}$ s dan $h_0 = 20$ m pada Bab 5A, waktu jatuh $t^* = \sqrt{2}$ kembali menjadi $t = \sqrt{2}\times\sqrt{2} = 2$ s. Latihan: kembalikan $u(\tau)=0{,}8$ untuk $K=5000$ dan $r=0{,}2$/thn [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konversi grafik CAD [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju peubah $\Pi$ Bab 6 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka $t^* = 1{,}414$ sebagai $1{,}414$ detik tanpa dikali $T_c$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peubah Tanpa-Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bilangan-bilangan tanpa dimensi terkenal beserta interpretasi fisik rasio gaya/laju di dalamnya [S2].</p>
  <details>
  <summary><h3>A. Bilangan Reynolds ($Re = \rho v L / \mu$)</h3></summary>
  <p><strong>Catatan:</strong> Rasio gaya inersia terhadap gaya viskos pada aliran fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Re$ dan menentukan rezim laminar vs turbulen di pipa [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Re = \rho v L / \mu = v L / \nu$</li>
    <li>Bukti tanpa dimensi</li>
    <li>Batas pipa: $Re < 2.300$ laminar, $> 4.000$ turbulen</li>
    <li>Peran panjang karakteristik $L$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds didefinisikan $Re = \frac{\rho v L}{\mu}$ dengan dimensi $(ML^{-3})(LT^{-1})(L)/(ML^{-1}T^{-1}) = 1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh besaran ke SI, kalikan $\rho v L$, lalu bagi viskositas dinamik $\mu$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Air ($\rho=1.000$, $\mu=10^{-3}$) mengalir $v=0{,}5$ m/s dalam pipa $D=0{,}04$ m memberi $Re = 20.000$ (turbulen). Latihan: hitung $Re$ untuk minyak ($\mu=0{,}05$ Pa·s) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan profil kecepatan turbulen penuh berada di Mekanika Fluida [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Inti kesebandingan dinamis Bab 8 dan Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jari-jari pipa alih-alih diameter saat membandingkan dengan ambang $2.300$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Froude ($Fr = v / \sqrt{gL}$)</h3></summary>
  <p><strong>Catatan:</strong> Rasio gaya inersia terhadap gaya gravitasi pada aliran permukaan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Fr$ untuk menentukan aliran subkritis vs superkritis [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Fr = v / \sqrt{gL}$</li>
    <li>Uji dimensi $1$</li>
    <li>Arti $Fr < 1$ (subkritis) vs $Fr > 1$ (superkritis)</li>
    <li>Relevansi pada model bendung dan kapal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Froude didefinisikan $Fr = \frac{v}{\sqrt{g L}}$ dengan $L$ kedalaman air atau panjang kapal [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\sqrt{gL}$ dalam satuan m/s lalu bagi kecepatan $v$ dengannya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saluran sedalam $h=1$ m dengan $v=2$ m/s ($g=9{,}81$) memberi $Fr = 2/\sqrt{9{,}81} \approx 0{,}639$ (subkritis). Latihan: cari $v$ kritis saat $Fr=1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Loncatan air hidrolik penuh dibahas di Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Kunci utama Bab 17 (model bendung kecil) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa akar pada $gL$ sehingga besaran yang dihasilkan masih berdimensi [S2].</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Mach ($Ma = v / c$)</h3></summary>
  <p><strong>Catatan:</strong> Rasio kecepatan benda terhadap kecepatan bunyi di medium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Ma$ dan menggolongkan aliran subsonik, transonik, supersonik [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Ma = v / c$</li>
    <li>Perubahan $c$ terhadap suhu udara</li>
    <li>Ambang $Ma < 0{,}3$ tak termampatkan</li>
    <li>Aplikasi uji pesawat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Mach adalah $Ma = v / c$ dengan $c$ kecepatan rambat bunyi lokal [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan $v$ dan $c$ sama sebelum membagi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesawat melaju $204$ m/s di udara ($c=340$ m/s) memiliki $Ma = 0{,}60$ (subsonik termampatkan). Latihan: hitung kecepatan $Ma = 0{,}85$ pada $c=300$ m/s [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Gelombang kejut supersonik tidak dibahas di Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap Bab 18 (model pesawat) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi kecepatan dalam km/jam dengan kecepatan bunyi dalam m/s [S1].</p>
  </details>
  <details>
  <summary><h3>D. Bilangan rasio geometri dan bentuk (<em>aspect ratio</em>, $L/D$)</h3></summary>
  <p><strong>Catatan:</strong> Peubah tanpa dimensi paling sederhana dari perbandingan dua panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum rasio geometri agar kesamaan bentuk terjaga [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio panjang/diameter $L/D$</li>
    <li>Kekasaran relatif $\varepsilon/D$</li>
    <li>Rasio lebar sayap (<em>aspect ratio</em>)</li>
    <li>Syarat kesamaan geometris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio dua besaran sejenis $\Pi_g = L_1 / L_2$ wajib sama pada model dan prototipe untuk kesamaan geometris [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi seluruh dimensi sekunder oleh satu panjang karakteristik utama $L_c$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa sepanjang $12$ m berdiameter $0{,}2$ m memiliki $L/D = 60$; model berdiameter $0{,}05$ m wajib sepanjang $3$ m agar $L/D$ tetap $60$. Latihan: hitung kekasaran relatif jika $\varepsilon = 0{,}2$ mm dan $D = 200$ mm [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi permukaan mikro dibahas di Teknik Mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 03 ke Teorema $\Pi$ Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjaga $Re$ sama tetapi mengabaikan rasio $L/D$ yang berubah drastis [S1].</p>
  </details>
  <details>
  <summary><h3>E. Cara membaca makna fisik satu bilangan tanpa dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan apakah angka besar berarti gaya pembilang atau penyebut dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti fisis rasio besar ($\gg 1$) dan kecil ($\ll 1$) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi rasio gaya/laju</li>
    <li>Arti $\Pi \gg 1$ vs $\Pi \ll 1$</li>
    <li>Penyederhanaan model saat $\Pi$ ekstrem</li>
    <li>Tabel rangkuman $Re, Fr, Ma$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bilangan $\Pi$ berbentuk rasio dua mekanisme fisik bersaing; $\Pi \gg 1$ menandakan pembilang dominan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan kembali pembilang dan penyebut ke nama gaya/skala waktu aslinya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $Re = 10^5$, gaya inersia mendominasi viskositas; pada $Re = 0{,}01$, viskositas mendominasi sehingga aliran merayap laminar. Latihan: tafsirkan makna $Fr = 0{,}1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas puluhan bilangan termal lain seperti Nusselt/Prandtl secara rinci [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum Teorema Buckingham $\Pi$ Bab 7 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung angka bilangan $\Pi$ tanpa memahami makna fisiknya [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Teorema Kesebandingan Sederhana (Buckingham Pi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur terstruktur Teorema Buckingham $\Pi$ untuk menurunkan himpunan lengkap grup tanpa dimensi [S2].</p>
  <details>
  <summary><h3>A. Pernyataan Teorema Buckingham $\Pi$</h3></summary>
  <p><strong>Catatan:</strong> Hubungan $n - r$ antara jumlah variabel, dimensi dasar, dan jumlah grup $\Pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung berapa banyak grup $\Pi$ independen yang akan terbentuk [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$n$ variabel total termasuk keluaran</li>
    <li>$r$ dimensi independen (rank matriks dimensi)</li>
    <li>Jumlah grup $p = n - r$</li>
    <li>Bentuk fungsi $\Pi_1 = \Phi(\Pi_2,\dots,\Pi_p)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu fenomena fisik melibatkan $n$ variabel dan $r$ dimensi independen, persamaan dapat direduksi menjadi $p = n - r$ peubah tanpa dimensi independen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh variabel, susun matriks dimensi ($r \times n$), tentukan rank $r$, lalu hitung $p = n - r$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada gaya hambat $(F_D, \rho, v, D, \mu)$: $n=5$ variabel, $r=3$ dimensi $(M,L,T)$, maka terbentuk $p = 5-3 = 2$ grup ($\Pi_1 = F_D/(\rho v^2 D^2)$ dan $\Pi_2 = Re$). Latihan: hitung $p$ untuk bandul $(T, m, \ell, g)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal aljabar linear ruang nul (rank-nullity) dirujuk ke buku sumber [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi formal metode Rayleigh Bab 4 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $r$ selalu 3 tanpa memeriksa apakah matriks dimensi penuh rank [S2].</p>
  </details>
  <details>
  <summary><h3>B. Memilih variabel berulang (<em>repeating variables</em>)</h3></summary>
  <p><strong>Catatan:</strong> Syarat tiga variabel basis untuk membentuk seluruh grup $\Pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih variabel berulang bebas yang mencakup seluruh dimensi dasar [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah variabel berulang = $r$</li>
    <li>Mencakup semua dimensi $M,L,T$</li>
    <li>Bebas secara dimensional (determinan $\ne 0$)</li>
    <li>Hindari memilih variabel keluaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $r$ variabel berulang sah bila tidak dapat membentuk grup tanpa dimensi di antara sesamanya sendiri [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu variabel geometri ($L/D$), satu kinematika ($v$), dan satu sifat fluida ($\rho$) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(F_D, \rho, v, D, \mu)$, pilih $(\rho, v, D)$ karena mencakup $M, L, T$ dan tidak saling bergantung secara dimensional. Latihan: cek mengapa $(\rho, A, D)$ gagal menjadi variabel berulang [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma dekomposisi QR matriks dimensi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Langkah kunci sebelum Bab 7C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua variabel berdimensi sejenis (misal $D$ dan $L$) sebagai variabel berulang [S2].</p>
  </details>
  <details>
  <summary><h3>C. Langkah sistematis membentuk grup $\Pi_1, \Pi_2, \dots$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan setiap variabel sisa dengan variabel berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung eksponen setiap grup $\Pi_j$ secara berurutan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $\Pi_j = q_j \cdot x_1^a x_2^b x_3^c$</li>
    <li>Penyelesaian eksponen $a, b, c$ dari $M^0 L^0 T^0$</li>
    <li>Uji cek dimensi tiap $\Pi_j$ harus $1$</li>
    <li>Penulisan hubungan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap grup $\Pi_j$ dibentuk dengan mengalikan satu variabel sisa $q_j$ terhadap pangkat variabel berulang agar seluruh eksponen dimensi menjadi nol [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan satu variabel sisa pada satu waktu, selesaikan 3 persamaan linear, lalu verifikasi dimensinya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $(\rho, v, D)$ berulang dan $q_1=F_D$: $F_D \rho^a v^b D^c$ memberi $a=-1, b=-2, c=-2$, jadi $\Pi_1 = F_D/(\rho v^2 D^2)$. Untuk $q_2=\mu$: $\Pi_2 = \mu/(\rho v D) = 1/Re$. Latihan: cek $\Pi_1$ pada periode bandul [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengubahan bentuk $\Pi$ lewat kombinasi perkalian pangkat dijelaskan di Bab 7D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4A secara berulang [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji ulang dimensi grup $\Pi$ yang baru ditemukan [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menata ulang dan menggabungkan grup $\Pi$ agar bermakna standar</h3></summary>
  <p><strong>Catatan:</strong> Kebebasan membalik atau mengalikan grup $\Pi$ menjadi bilangan terkenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah $1/Re$ menjadi $Re$ tanpa melanggar Teorema $\Pi$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebalikan $\Pi_j^{-1}$ tetap sah</li>
    <li>Perkalian/pangkat $\Pi_i^a \Pi_j^b$ tetap sah</li>
    <li>Pencocokan terhadap standar $Re, Fr, Ma$</li>
    <li>Penyederhanaan interpretasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi satu-ke-satu dari grup $\Pi$ independen menghasilkan himpunan grup tanpa dimensi baru yang setara [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Balik atau pangkatkan grup hasil aljabar agar sesuai dengan konvensi literatur teknik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah $\Pi_2 = \mu/(\rho v D)$ menjadi $\Pi_2' = \Pi_2^{-1} = \rho v D/\mu = Re$ agar sesuai standar buku fluida. Latihan: ubah $gL/v^2$ menjadi bilangan Froude $Fr$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghilangkan variabel fisik asli sebelum hubungan dikonfirmasi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kesamaan dinamis Bab 8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil $\mu/(\rho v D)$ bertentangan dengan buku yang menulis $Re$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Contoh utuh Teorema $\Pi$ pada penurunan tekanan pipa</h3></summary>
  <p><strong>Catatan:</strong> Dari enam variabel $(\Delta p, \rho, v, D, L, \mu)$ menjadi tiga grup $\Pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan studi kasus $n=6, r=3 \implies p=3$ grup lengkap [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar 6 variabel fluida</li>
    <li>Matriks dimensi dan $p=3$</li>
    <li>Tiga grup: Euler, $Re$, dan $L/D$</li>
    <li>Ringkasan reduksi percobaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $(\rho, v, D)$ berulang, diperoleh $\frac{\Delta p}{\rho v^2} = \Phi\left(Re,\, \frac{L}{D}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan ketiga variabel sisa ($\Delta p, \mu, L$) satu per satu lalu rangkai fungsi $\Phi$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reduksi dari 6 variabel ke 3 grup memangkas biaya eksperimen drastis karena cukup memvariasikan $Re$ dan $L/D$. Latihan: tambahkan kekasaran pipa $\varepsilon$ sehingga muncul grup ke-4 $\varepsilon/D$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan Darcy-Weisbach lengkap dibahas di Teknik Mesin/Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju eksperimen skala Bab 8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis dua variabel berbeda pada satu grup $\Pi$ yang sama secara keliru [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Skala pada Percobaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kesamaan geometris, kinematik, dan dinamik pada uji model laboratorium [S2].</p>
  <details>
  <summary><h3>A. Tiga tingkat kesamaan: geometris, kinematik, dinamik</h3></summary>
  <p><strong>Catatan:</strong> Hierarki syarat agar hasil uji model sah diterapkan ke prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ketiga syarat kesamaan beserta konsekuensinya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan geometris: rasio panjang identik</li>
    <li>Kesamaan kinematik: rasio kecepatan/waktu identik</li>
    <li>Kesamaan dinamik: rasio gaya ($Re, Fr, Ma$) identik</li>
    <li>Urutan pemenuhan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan penuh tercapai bila seluruh rasio geometri dan seluruh peubah tanpa dimensi $\Pi_j$ sama antara model ($m$) dan prototipe ($p$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan model sebangun geometris terlebih dulu, lalu samakan $\Pi_j$ yang dominan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model kapal skala $1:25$ wajib sebangun bentuk (geometris), punya rasio kecepatan sesuai (kinematik), dan menyamakan $Fr_m = Fr_p$ (dinamik). Latihan: sebutkan syarat dinamik utama pipa tertutup [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian getaran aeroelastis lanjutan berada di Teknik Dirgantara [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan bentuk saja (geometris) lalu langsung menyalin gaya hambat [S2].</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian kecepatan uji agar $Re_m = Re_p$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan terowongan angin untuk model skala kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $v_m = v_p (L_p/L_m)(\nu_m/\nu_p)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $\rho_m v_m L_m / \mu_m = \rho_p v_p L_p / \mu_p$</li>
    <li>Kecepatan model naik saat $L_m$ kecil</li>
    <li>Solusi memakai fluida berbeda (air vs udara)</li>
    <li>Batas kompresibilitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fluida sama ($\nu_m = \nu_p$), kesamaan $Re$ menuntut $v_m = v_p (L_p / L_m)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio panjang $L_p/L_m$ lalu kalikan kecepatan prototipe untuk memperoleh $v_m$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model mobil skala $1:5$ diuji di udara sama; agar $Re$ sama dengan mobil asli $v_p = 20$ m/s, perlu $v_m = 20 \times 5 = 100$ m/s. Latihan: hitung jika diuji memakai udara bertekanan $2\times$ rapat [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Terowongan angin kriogenik hanya disinggung sebagai solusi teknik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Inti Bab 18 (uji model pesawat) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji model skala $1:5$ pada kecepatan yang sama persis dengan prototipe [S2].</p>
  </details>
  <details>
  <summary><h3>C. Penyesuaian kecepatan uji agar $Fr_m = Fr_p$</h3></summary>
  <p><strong>Catatan:</strong> Syarat skala Froude untuk bendung, saluran terbuka, dan kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $v_m = v_p \sqrt{L_m/L_p}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $v_m/\sqrt{gL_m} = v_p/\sqrt{gL_p}$</li>
    <li>Kecepatan model lebih kecil dari asli</li>
    <li>Skala waktu $t_m/t_p = \sqrt{L_m/L_p}$</li>
    <li>Skala debit $Q_m/Q_p = (L_m/L_p)^{5/2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan gravitasi $g$ sama, kesamaan Froude menghasilkan $v_m / v_p = (L_m/L_p)^{1/2}$ dan $Q_m/Q_p = (L_m/L_p)^{5/2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor skala panjang $\lambda = L_m/L_p$, lalu terapkan $\lambda^{1/2}$ untuk kecepatan dan $\lambda^{5/2}$ untuk debit [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model bendung skala $1:16$ ($\lambda = 1/16$): rasio kecepatan $\sqrt{1/16} = 1/4$ dan rasio debit $(1/16)^{5/2} = 1/1.024$. Latihan: jika $Q_m = 0{,}05\,\text{m}^3/\text{s}$, hitung $Q_p$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Efek tegangan permukaan (bilangan Weber) diabaikan pada model cukup besar [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai Bab 17 (model bendung kecil) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $\lambda^3$ bukan $\lambda^{5/2}$ untuk rasio debit [S2].</p>
  </details>
  <details>
  <summary><h3>D. Konflik simultan kesamaan $Re$ dan $Fr$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mustahil menyamakan $Re$ dan $Fr$ pada fluida sama dengan gravitasi sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan syarat viskositas $\nu_m/\nu_p = (L_m/L_p)^{3/2}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $v_m/v_p = \lambda^{-1}$ (Re) vs $\lambda^{1/2}$ (Fr)</li>
    <li>Konflik untuk $\lambda < 1$</li>
    <li>Pilihan fluida rendah viskositas</li>
    <li>Strategi menyamakan bilangan dominan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan simultan $Re$ dan $Fr$ pada $g$ tetap menuntut rasio viskositas kinematik $\nu_m/\nu_p = (L_m/L_p)^{3/2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan syarat $v_m$ dari Froude ke persamaan Reynolds lalu periksa apakah fluida dengan $\nu_m$ tersebut tersedia [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model skala $1:100$ ($\lambda=0{,}01$), perlu $\nu_m/\nu_p = 0{,}01^{3/2} = 0{,}001$ (tak ada fluida murah 1.000 kali lebih encer dari air). Latihan: uji untuk skala $1:4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode koreksi empiris Froude untuk kapal nyata dibahas di Teknik Perkapalan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kompromi desain di Bab 17–18 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu uji model air selalu otomatis memenuhi $Re$ dan $Fr$ bersamaan [S2].</p>
  </details>
  <details>
  <summary><h3>E. Ekstrapolasi hasil gaya dari model ke prototipe</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kesamaan $\Pi_1$ untuk memprediksi gaya asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $F_p = F_m (\rho_p/\rho_m)(v_p/v_m)^2(L_p/L_m)^2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan koefisien gaya $C_{F,p} = C_{F,m}$</li>
    <li>Perkalian rasio massa jenis, kecepatan kuadrat, panjang kuadrat</li>
    <li>Uji satuan akhir Newton</li>
    <li>Pelaporan ketidakpastian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kesamaan dinamik terpenuhi, maka $F_p = F_m \frac{\rho_p v_p^2 L_p^2}{\rho_m v_m^2 L_m^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur gaya di model $F_m$, lalu kalikan ketiga rasio $(\rho_p/\rho_m)(v_p/v_m)^2(L_p/L_m)^2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model pesawat skala $1:10$ diuji pada udara sama dan kecepatan $v_m = v_p$ (koefisien tetap) menghasilkan gaya $F_m = 40$ N; gaya asli sekitar $40 \times 10^2 = 4.000$ N. Latihan: hitung ulang jika $v_m = 2 v_p$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis getaran struktural [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju tabel referensi Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan gaya model dengan rasio volume $L^3$ saat hukumnya memakai $\rho v^2 L^2$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tabel Dimensi Besaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tabel rujukan cepat dimensi pokok, mekanika, fluida, termal, dan listrik [S2].</p>
  <details>
  <summary><h3>A. Tabel dimensi besaran kinematika dan dinamika</h3></summary>
  <p><strong>Catatan:</strong> Rujukan standar posisi sampai daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan memverifikasi pangkat $M,L,T$ sepuluh besaran gerak [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi, kecepatan, percepatan</li>
    <li>Gaya, impuls, momentum</li>
    <li>Usaha, energi, torsi</li>
    <li>Daya $ML^2T^{-3}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap entri mencantumkan simbol, satuan SI, dan dimensi $M^a L^b T^c$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan definisi turunan untuk memeriksa ulang bila lupa satu pangkat [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa usaha ($F\cdot d$) dan torsi ($F\times r$) sama-sama berdimensi $ML^2T^{-2}$ meski berbeda sifat vektor/skalar. Latihan: cek dimensi daya dari $F\cdot v$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Satuan elektromagnetik terpisah di subbab D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan harian Bab 1–18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan satuan momentum ($MLT^{-1}$) dengan gaya ($MLT^{-2}$) [S2].</p>
  </details>
  <details>
  <summary><h3>B. Tabel dimensi besaran fluida dan aliran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan massa jenis, tekanan, debit, viskositas dinamik, dan kinematik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dimensi $\mu$ dan $\nu$ dengan cepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\rho$: $ML^{-3}$</li>
    <li>$p$ dan tegangan $\tau$: $ML^{-1}T^{-2}$</li>
    <li>$\mu$: $ML^{-1}T^{-1}$</li>
    <li>$\nu = \mu/\rho$: $L^2T^{-1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas kinematik $\nu = \mu/\rho$ selalu berdimensi difusivitas $L^2 T^{-1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini saat menurunkan grup $Re$, $Fr$, atau Euler [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek cepat $vD/\nu$: $(LT^{-1})(L)/(L^2T^{-1}) = 1$. Latihan: cek dimensi tegangan permukaan $\sigma = F/L$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat fluida non-Newtonian di luar bab ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penuh Bab 6–8 dan Bab 13 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar satuan $\mu$ ($\text{Pa}\cdot\text{s}$) dengan $\nu$ ($\text{m}^2/\text{s}$) [S2].</p>
  </details>
  <details>
  <summary><h3>C. Tabel dimensi besaran termal dengan suhu $\Theta$</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan dimensi pokok keempat $\Theta$ untuk perpindahan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dimensi kapasitas panas dan konduktivitas termal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu $\Theta$</li>
    <li>Kapasitas kalor jenis $c_p$: $L^2T^{-2}\Theta^{-1}$</li>
    <li>Konduktivitas termal $k$: $MLT^{-3}\Theta^{-1}$</li>
    <li>Koefisien konveksi $h$: $MT^{-3}\Theta^{-1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem termomekanika $(M, L, T, \Theta)$, energi panas tetap berdimensi $ML^2T^{-2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan dimensi dari hukum Fourier $q'' = -k\,dT/dx$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $q''$ (daya/luas $= MT^{-3}$) dibagi $dT/dx$ ($\Theta L^{-1}$), didapat $[k] = MLT^{-3}\Theta^{-1}$. Latihan: cek dimensi bilangan Nusselt $hL/k$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi termodinamika lanjut berada di Bidang Fisika/Teknik Mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas sistem $(M,L,T)$ [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suhu $T$ sama hurufnya dengan dimensi waktu $T$ sehingga keduanya tercampur [S2].</p>
  </details>
  <details>
  <summary><h3>D. Tabel ringkas besaran listrik dasar (muatan/arus $I$)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan dimensi arus listrik $I$ untuk kasus terpadu sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dimensi tegangan dan hambatan listrik [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus listrik $I$</li>
    <li>Muatan $q = It$: $IT$</li>
    <li>Tegangan $V = P/I$: $ML^2T^{-3}I^{-1}$</li>
    <li>Hambatan $R = V/I$: $ML^2T^{-3}I^{-2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan dimensi pokok $(M, L, T, I)$, setiap satuan listrik dapat diuraikan ke besaran dasar [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daya $P=VI$ dan hukum Ohm $V=IR$ sebagai jembatan cepat [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $P=I^2R$, diperoleh $[R] = (ML^2T^{-3})/I^2 = ML^2T^{-3}I^{-2}$. Latihan: cek dimensi konstanta waktu $RC$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian AC/magnetik berada di Bidang Kelistrikan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap rujukan lintas bidang [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa 1 Ampere adalah dimensi pokok dalam SI, bukan Coulomb [S2].</p>
  </details>
  <details>
  <summary><h3>E. Cara memelihara dan memperluas tabel dimensi mandiri</h3></summary>
  <p><strong>Catatan:</strong> Prosedur menambah besaran baru tanpa menghafal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi setiap baris baru lewat satu hukum definisi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat definisi simbolis</li>
    <li>Ubah ke $M,L,T$</li>
    <li>Cek ke satuan SI ekuivalen</li>
    <li>Uji satu contoh bilangan $\Pi$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas baris tabel baru terjamin bila turunan dimensi dan satuan SI cocok seratus persen [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sisipkan satu kolom 'Hukum Asal' di sebelah dimensi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk modulus elastisitas $E = \sigma/\varepsilon$: karena $\varepsilon$ tanpa dimensi, $[E] = [\sigma] = ML^{-1}T^{-2}$ (Pa). Latihan: tambahkan baris frekuensi sudut dan energi potensial [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup besaran skalar fisika dasar [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju daftar kesalahan Bab 10 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin entri tabel tanpa mencocokkan satuan SI-nya [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Umum Analisis Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci lima kekeliruan klasik analisis dimensi beserta perbaikannya [S2].</p>
  <details>
  <summary><h3>A. Mencampur besaran sejenis yang berbeda makna (energi vs torsi)</h3></summary>
  <p><strong>Catatan:</strong> Dua besaran dapat berdimensi sama tetapi tidak boleh dijumlahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas uji dimensi pada torsi dan energi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$[E] = [\tau] = ML^2T^{-2}$</li>
    <li>Energi skalar (J) vs torsi vektor (N·m)</li>
    <li>Beda perkalian titik vs silang</li>
    <li>Pengecekan konteks fisik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan dimensi adalah syarat <em>perlu</em>, bukan syarat <em>cukup</em>, untuk kesetaraan fisis dua besaran [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sifat skalar/vektor dan definisi fisis sebelum menjumlahkan dua suku berdimensi sama [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Anda tidak boleh menulis 'energi $10$ J + torsi $5$ N·m = $15$ J'. Latihan: sebutkan pasangan lain (misal tekanan vs modulus elastisitas) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tensor [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2A dan Bab 9A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua besaran berdimensi $ML^2T^{-2}$ boleh dijumlahkan [S2].</p>
  </details>
  <details>
  <summary><h3>B. Melupakan konstanta berdimensi pada rumus empiris</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan memperlakukan konstanta seperti $g$ atau $R$ sebagai tanpa dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai konstanta tersembunyi pada rumus populer [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh $s = 4{,}9 t^2$ menyembunyikan $\frac{1}{2}g$</li>
    <li>Bahaya mengira $4{,}9$ tanpa satuan</li>
    <li>Cek konsistensi saat satuan diubah</li>
    <li>Transparansi simbol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan tampak tidak homogen hampir selalu menyembunyikan konstanta berdimensi bernilai numerik khusus [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah angka tetap menjadi simbol (misal $g/2$) sebelum melakukan uji dimensi atau konversi satuan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $s = 4{,}9t^2$, angka $4{,}9$ sebenarnya bersatuan $\text{m/s}^2$; jika diuji dalam kaki, nilainya menjadi $16{,}1\,\text{ft/s}^2$. Latihan: bongkar konstanta pada $v = 3{,}6\,v_{\text{m/s}}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah konversi unit regional [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Peringatan langsung dari Bab 3E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan rumus $s = 4{,}9t^2$ salah dimensi karena lupa satuan di balik $4{,}9$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menganggap angka tak berdimensi bebas konstanta</h3></summary>
  <p><strong>Catatan:</strong> Salah kira bahwa analisis dimensi menentukan nilai $2\pi$ atau $\frac{1}{2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bagian yang dijawab dimensi vs eksperimen [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$T = C\sqrt{\ell/g}$ tak menemukan $C=2\pi$</li>
    <li>$E_k = Cmv^2$ tak menemukan $C=1/2$</li>
    <li>Pentingnya eksperimen kalibrasi</li>
    <li>Pelaporan tegas konstanta tak diketahui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rumus dari analisis dimensi memuat faktor tak berdimensi $C$ atau fungsi $\Phi(\Pi)$ yang wajib ditentukan di luar dimensi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis konstanta $C$ eksplisit hingga ada bukti teori/data yang menguncinya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $T \propto \sqrt{\ell/g}$, hanya eksperimen atau PDB yang memastikan $C = 2\pi \approx 6{,}283$. Latihan: jelaskan mengapa analisis dimensi tak bisa membedakan luas lingkaran $\pi r^2$ dari persegi $r^2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode eksperimen dibahas pada Buku 05 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali Bab 4E [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus $C$ lalu menganggap $T = \sqrt{\ell/g}$ tepat untuk semua bandul [S1].</p>
  </details>
  <details>
  <summary><h3>D. Kekurangan atau kelebihan variabel dalam Teorema $\Pi$</h3></summary>
  <p><strong>Catatan:</strong> Mengabaikan gaya penting (misal viskositas) atau memasukkan variabel tak relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kelengkapan daftar variabel dari sifat fisis masalah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel penting hilang memberi model meleset</li>
    <li>Variabel tak relevan memunculkan $\Pi$ berlebih</li>
    <li>Uji kepekaan eksperimen</li>
    <li>Konsultasi hukum dasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan variabel masukan harus <em>minimum dan cukup</em> untuk menjelaskan mekanisme fisik dominan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah tiap gaya utama (inersia, gravitasi, viskositas, tekanan) sudah diwakili dalam daftar variabel [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjatuhkan benda di udara tanpa memasukkan massa jenis udara $\rho$ akan gagal memprediksi kecepatan terminal. Latihan: identifikasi variabel berlebih pada bandul sederhana [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Seleksi variabel statistik berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan Bab 7A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh variabel yang teringat hingga muncul 5 grup $\Pi$ sulit diuji [S2].</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan perbedaan panjang karakteristik $L$</h3></summary>
  <p><strong>Catatan:</strong> Memakai diameter di model tetapi panjang di prototipe saat menghitung $Re$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga definisi $L_c$ identik pada model dan prototipe [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi definisi $L_c$</li>
    <li>Pipa memakai $D$, pelat memakai $L$</li>
    <li>Benda simetri bebas asal konsisten</li>
    <li>Pencatatan eksplisit di laporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan $\Pi_m = \Pi_p$ batal bila definisi geometris $L_m$ dan $L_p$ berbeda [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keterangan eksplisit (misal '$L$ = diameter luar pipa') tepat di samping rumus bilangan $\Pi$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memakai jari-jari $r_m$ pada model dan diameter $D_p$ pada prototipe menggeser bilangan $Re$ sebesar $2\times$. Latihan: cek efek serupa pada bilangan $Fr$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Diameter hidraulik saluran tak bulat disinggung pada Bab 13 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju latihan Bab 11–12 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti definisi $L$ di tengah eksperimen tanpa menyesuaikan data awal [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Latihan Konsistensi Satuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan lima paket latihan uji homogenitas dan konversi satuan SI [S3].</p>
  <details>
  <summary><h3>A. Latihan uji homogenitas rumus mekanika</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa lima rumus gerak dan energi terhadap $M,L,T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai rumus salah cetak secara cepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $v = v_0 + at$</li>
    <li>Uji $E = mgh + \frac{1}{2}mv^2$</li>
    <li>Deteksi rumus cacat $x = v_0 t^2 + at$</li>
    <li>Koreksi pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua suku wajib sama dimensinya agar rumus sah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dimensi tiap suku di bawahnya secara sejajar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rumus $x = v_0 t^2 + at$ tidak homogen karena $[v_0 t^2]=LT$ dan $[at]=LT^{-1}$ sementara $[x]=L$. Latihan: uji $P = F v / t$ dan perbaiki [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Koefisien numerik tidak diuji [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan salah satu suku saat memeriksa persamaan tiga suku [S2].</p>
  </details>
  <details>
  <summary><h3>B. Latihan penentuan dimensi konstanta empiris</h3></summary>
  <p><strong>Catatan:</strong> Mencari satuan koefisien $a, b, c$ pada empat model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan satuan SI parameter kalibrasi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model $v = a + bt + ct^3$</li>
    <li>Model gaya hambat $F = av + bv^2$</li>
    <li>Model peluruhan $y = y_0 e^{-kt}$</li>
    <li>Ringkasan satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiap konstanta mewarisi dimensi agar sukunya homogen terhadap ruas kiri [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi dimensi ruas kiri dengan dimensi peubah yang menempel di koefisien [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $F = av + bv^2$: $[a] = MT^{-1}$ (kg/s) dan $[b] = ML^{-1}$ (kg/m). Latihan: cari dimensi $a, b$ pada $P = aT + bT^4$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi angka konstanta ada di Buku 06 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2B–C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $a$ dan $b$ sama-sama bersatuan Newton [S3].</p>
  </details>
  <details>
  <summary><h3>C. Latihan konversi rantai satuan majemuk</h3></summary>
  <p><strong>Catatan:</strong> Lima kasus kecepatan, massa jenis, tekanan, dan debit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan konversi tiga langkah tanpa galat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\text{km/jam} \leftrightarrow \text{m/s}$</li>
    <li>$\text{g/cm}^3 \leftrightarrow \text{kg/m}^3$</li>
    <li>$\text{L/mnt} \leftrightarrow \text{m}^3/\text{s}$</li>
    <li>$\text{bar} \leftrightarrow \text{kPa}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan rantai pecahan bernilai satu hingga satuan target tersisa [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret satuan berpasangan sebelum mengalikan angka numeriknya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversi $3{,}6$ g/cm³ ke kg/m³ $= 3.600$ kg/m³; $180$ L/mnt $= 0{,}003$ m³/s. Latihan: ubah $54$ km/jam ke cm/s [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai kalkulator konversi otomatis [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 3A–D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pangkat dua/tiga di kurung konversi [S3].</p>
  </details>
  <details>
  <summary><h3>D. Latihan menormalkan konstanta rumus ke satuan baru</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rumus lama ke satuan input alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan koefisien numerik rumus empiris [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi satuan lama dalam baru</li>
    <li>Penggabungan konstanta</li>
    <li>Uji satu titik nilai</li>
    <li>Label satuan baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai fisik yang dihasilkan rumus lama dan baru wajib identik untuk titik uji sama [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu masukan (misal $t=1$ s) di kedua versi rumus untuk memastikan output setara [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rumus periode bandul $T = 2{,}006\sqrt{\ell}$ ($\ell$ meter, $T$ detik) berubah menjadi $T = 0{,}2006\sqrt{\ell_{\text{cm}}}$ saat panjang diubah ke sentimeter; uji $\ell = 1$ m $= 100$ cm memberi $T = 2{,}006$ s pada kedua versi. Latihan: ubah ke $\ell$ dalam milimeter [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembulatan signifikan instrumen [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 3E [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah arah mengalikan atau membagi faktor konversi [S2].</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit halaman rumus pendek</h3></summary>
  <p><strong>Catatan:</strong> Menemukan tiga kesalahan dimensi sengaja pada satu contoh laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan checklist Bab 2E secara mandiri [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari suku tak homogen</li>
    <li>Cari argumen transenden bersatuan</li>
    <li>Cari satuan output keliru</li>
    <li>Tulis versi perbaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesalahan ditandai beserta dimensi bentrokan yang muncul [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji baris demi baris dari persamaan awal sampai akhir [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laporan menulis $E = mgh + \frac{1}{2}mv$ dan $N = N_0 e^{-2t}$, segera tandai kurang kuadrat di $v$ dan kurang satuan $\text{s}^{-1}$ di $2$. Latihan: audit tiga rumus hidraulika [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup verifikasi bukti matematis panjang [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju latihan $\Pi$ Bab 12 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperbaiki angka tanpa memeriksa satuan output akhir [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Menyusun Peubah Tanpa-Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan penuh metode Rayleigh dan Teorema Buckingham $\Pi$ pada lima sistem fisik [S2].</p>
  <details>
  <summary><h3>A. Latihan bandul sederhana dan pegas-massa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan periode osilasi dua sistem paling klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh $T = C\sqrt{\ell/g}$ dan $T = C\sqrt{m/k}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandul $(T, m, \ell, g)$</li>
    <li>Pegas $(T, m, k)$</li>
    <li>Bukti massa gugur di bandul</li>
    <li>Uji $k$ pegas ($MT^{-2}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua sistem menghasilkan tepat satu grup tanpa dimensi karena $n=4, r=3$ atau $n=3, r=2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dimensi tiap variabel, pecahkan SPL eksponen, lalu cek ulang dimensi hasil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pegas-massa, $T = C m^a k^b$ memberi $a=1/2, b=-1/2$, yaitu $T = C\sqrt{m/k}$. Latihan: hitung perbandingan periode saat massa menjadi $4\times$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas redaman nonlinear [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 4A [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan dimensi konstanta pegas $k$ sebagai $MLT^{-2}$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Latihan kecepatan gelombang dan getaran dawai</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju rambat pada tali dan cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan $v = C\sqrt{F/\mu_{\text{lin}}}$ dan $v = C\sqrt{g\lambda}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dawai $(v, F, \mu_{\text{lin}})$</li>
    <li>Dimensi rapat massa linear $ML^{-1}$</li>
    <li>Air dalam $(v, g, \lambda, \rho)$</li>
    <li>Uji dimensi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dawai, dimensi gaya $MLT^{-2}$ dibagi rapat linear $ML^{-1}$ memberi $L^2T^{-2} = [v]^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan $\mu_{\text{lin}}$ adalah kg/m bukan kg/m³ sebelum menghitung eksponen [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dawai bertegangan $F=100$ N dan $\mu_{\text{lin}}=0{,}01$ kg/m memiliki skala kecepatan $\sqrt{10.000} = 100$ m/s. Latihan: cek dampak menaikkan tegangan $4\times$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Harmonik tingkat tinggi dibahas di Fisika Gelombang [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 4C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dimensi massa jenis volume $ML^{-3}$ untuk rapat massa tali [S2].</p>
  </details>
  <details>
  <summary><h3>C. Latihan daya pompa sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan grup $\Pi$ untuk $(P, \rho, \omega, D, Q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan koefisien daya dan koefisien aliran [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$n=5, r=3 \implies p=2$ grup</li>
    <li>Variabel berulang $(\rho, \omega, D)$</li>
    <li>Grup $\Pi_1 = P/(\rho \omega^3 D^5)$</li>
    <li>Grup $\Pi_2 = Q/(\omega D^3)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum afinitas pompa berasal langsung dari $\frac{P}{\rho \omega^3 D^5} = \Phi\left(\frac{Q}{\omega D^3}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat dimensi kecepatan sudut $[\omega] = T^{-1}$, lalu selesaikan SPL untuk $P$ dan $Q$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika putaran pompa $\omega$ dinaikkan $2\times$ pada ukuran sama, debit naik $2\times$ sedangkan daya melonjak $2^3 = 8\times$. Latihan: cek efek menaikkan diameter $10\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kavitasi pompa dibahas di Teknik Mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan penuh Bab 7A–D [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira daya pompa hanya naik $2\times$ saat RPM digandakan [S2].</p>
  </details>
  <details>
  <summary><h3>D. Latihan perpindahan kalor sederhana (grup termal)</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan dimensi suhu $\Theta$ untuk memperoleh bilangan Nusselt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\Pi = hL/k$ dari $(h, L, k, \rho, v, \mu, c_p)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$n=7, r=4 \implies p=3$ grup</li>
    <li>Nusselt $Nu = hL/k$</li>
    <li>Reynolds $Re = \rho v L/\mu$</li>
    <li>Prandtl $Pr = \mu c_p / k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada konveksi paksa berlaku $Nu = \Phi(Re, Pr)$ dengan ketiga grup berdimensi $1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi tiap bilangan memakai tabel Bab 9C untuk memastikan semua eksponen nol [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek cepat $Pr = \mu c_p / k = (ML^{-1}T^{-1})(L^2T^{-2}\Theta^{-1})/(MLT^{-3}\Theta^{-1}) = 1$. Latihan: verifikasi dimensi $Nu = hL/k$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Korelasi empiris Dittus-Boelter penuh ada di Teknik Mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 9C dan Bab 7 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan dimensi $\Theta$ sehingga $k$ dan $h$ gagal disamakan [S2].</p>
  </details>
  <details>
  <summary><h3>E. Latihan verifikasi independensi himpunan grup $\Pi$</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada grup yang merupakan hasil kali grup lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan independensi aljabar dari himpunan $\Pi$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tes apakah $\Pi_3 = \Pi_1^a \Pi_2^b$</li>
    <li>Cek jumlah $p = n - r$</li>
    <li>Deteksi duplikasi grup</li>
    <li>Koreksi pilihan variabel sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $\{\Pi_1, \dots, \Pi_p\}$ independen bila tidak ada grup yang dapat dinyatakan sebagai hasil kali pangkat grup lainnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap variabel sisa $q_j$ hanya muncul pada tepat satu grup $\Pi_j$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan $\{Re, Fr, Re/Fr\}$ tidak independen karena grup ketiga adalah rasio dua grup pertama. Latihan: uji $\{Re, L/D, \varepsilon/D\}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar rank matriks lanjutan di cabang Aljabar Linear [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju studi kasus Bab 13–14 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim memiliki 3 grup independen padahal salah satunya turunan langsung dari dua lainnya [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Soal Cerita Debit Saluran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan analisis dimensi dan kesebandingan Froude pada perhitungan debit saluran terbuka [S2].</p>
  <details>
  <summary><h3>A. Menurunkan hubungan debit $Q$ dengan tinggi muka air $h$</h3></summary>
  <p><strong>Catatan:</strong> Analisis dimensi untuk peluap ambang tajam ($Q, b, h, g$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $Q = C b g^{1/2} h^{3/2}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel $Q, b, h, g$</li>
    <li>Pangkat $h^{3/2}$</li>
    <li>Grup rasio lebar $b/h$</li>
    <li>Rumus peluap segiempat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peluap segiempat lebar $b$ dan tinggi air $h$, analisis dimensi memberi $Q = C_d b \sqrt{g}\, h^{3/2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $(h, g)$ sebagai variabel berulang sehingga muncul $Q/(g^{1/2} h^{5/2}) = \Phi(b/h)$ lalu ambil proporsional lebar $b/h$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tinggi air di atas ambang naik $4\times$ ($h \to 4h$), maka debit melonjak $4^{3/2} = 8\times$. Latihan: hitung kenaikan debit saat $h$ naik dari $0{,}2$ m ke $0{,}3$ m [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Koefisien debit $C_d$ penuh tergantung geometri tepi peluap (Teknik Sipil) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 7 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira debit peluap hanya berbanding lurus dengan $h$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Konsep jari-jari hidraulik $R_h = A/P$ dan dimensi panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyetarakan penampang saluran tak bulat ke satu panjang karakteristik $R_h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_h$ untuk saluran persegi dan trapesium [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $R_h = A / P$ ($L^2/L = L$)</li>
    <li>Keliling basah $P$ tanpa permukaan atas</li>
    <li>Perbandingan $R_h$ vs diameter pipa ($D/4$)</li>
    <li>Satuan SI meter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari hidraulik didefinisikan $R_h = A/P$ dengan $A$ luas penampang basah dan $P$ keliling basah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A$ dan $P$ (hanya sisi dinding+dasar yang tersentuh air), lalu bagi $A/P$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saluran persegi lebar $2$ m dengan kedalaman air $1$ m memiliki $A=2\,\text{m}^2$, $P=1+2+1=4$ m, sehingga $R_h=0{,}5$ m. Latihan: cek $R_h$ pipa penuh berdiameter $D$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi penampang ekonomis dibahas pada Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10E (panjang karakteristik) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut memasukkan lebar permukaan air atas ke dalam keliling basah $P$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Uji dimensi rumus Manning $Q = \frac{1}{n} A R_h^{2/3} S^{1/2}$</h3></summary>
  <p><strong>Catatan:</strong> Membongkar dimensi tersembunyi di balik koefisien kekasaran $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa faktor $1$ (SI) berubah menjadi $1{,}486$ (imperial) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi $A R_h^{2/3} S^{1/2} = L^{8/3}$</li>
    <li>Dimensi $Q = L^3 T^{-1}$</li>
    <li>Dimensi tersirat $1/n$ adalah $L^{1/3} T^{-1}$</li>
    <li>Perbandingan SI vs imperial ($3{,}281^{1/3} = 1{,}486$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar rumus Manning homogen, koefisien konversi satuan $k_u/n$ wajib berdimensi $L^{1/3} T^{-1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan $1\,\text{m}^{1/3}/\text{s}$ menjadi kaki$^{1/3}$/s untuk membuktikan munculnya angka $1{,}486$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek cepat: $3{,}28084^{1/3} \approx 1{,}4859$, tepat menjelaskan faktor imperial pada rumus Manning. Latihan: hitung $Q$ untuk $n=0{,}015, A=2, R_h=0{,}5, S=0{,}001$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel lengkap nilai $n$ Manning berada pada Hidraulika/Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Contoh nyata paling terkenal dari Bab 3E dan Bab 10B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka $1{,}486$ pada perhitungan bersatuan meter atau lupa satuan $n$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menaksir debit sungai asli dari saluran uji laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skala debit Froude $(L_p/L_m)^{5/2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi hasil ukur debit model ke debit lapangan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio skala $L_p/L_m$</li>
    <li>Pangkat $5/2$ dari $A v \propto L^2 L^{1/2}$</li>
    <li>Contoh skala $1:25$</li>
    <li>Uji kewajaran angka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah kesamaan Froude, $Q_p = Q_m (L_p / L_m)^{5/2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $(L_p/L_m)^{5/2}$ lalu kalikan debit terukur model dalam $\text{m}^3/\text{s}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model skala $1:25$ memiliki debit terukur $Q_m = 0{,}02\,\text{m}^3/\text{s}$; debit lapangan $Q_p = 0{,}02 \times 25^{5/2} = 0{,}02 \times 3.125 = 62{,}5\,\text{m}^3/\text{s}$. Latihan: hitung untuk skala $1:16$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Angkutan sedimen dasar tidak berskala sederhana dengan Froude [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 8C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $25^3$ (volume) alih-alih $25^{5/2}$ (debit) [S2].</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi konsistensi satuan dan rentang debit</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir seluruh besaran dalam kasus saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil debit memakai $v = Q/A$ dan bilangan $Fr$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $v = Q/A$</li>
    <li>Cek $Fr = v/\sqrt{gh}$ pada model dan asli</li>
    <li>Pastikan $Fr_m = Fr_p$</li>
    <li>Pencatatan asumsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kesebandingan berhasil bila $Fr_m$ dan $Fr_p$ sama persis setelah ekstrapolasi debit [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $v_p = Q_p/A_p$ dan $Fr_p$; bandingkan dengan $Fr_m$ di laboratorium [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika model kedalaman $0{,}2$ m dan $v_m=0{,}5$ m/s memberi $Fr_m=0{,}357$, maka di skala $1:25$ ($h_p=5$ m, $v_p=2{,}5$ m/s) wajib $Fr_p = 2{,}5/\sqrt{9{,}81\times 5} = 0{,}357$. Latihan: cek untuk skala $1:16$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan banjir rencana statistik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju taksiran prototipe Bab 14 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa kembali apakah $Fr_p$ tetap sama dengan $Fr_m$ [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Menaksir Hasil Prototipe</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih alur cepat menerjemahkan angka pengukuran model menjadi prediksi prototipe lengkap dengan satuan [S1].</p>
  <details>
  <summary><h3>A. Tabel faktor skala turunan untuk Reynolds dan Froude</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pangkat panjang $\lambda = L_p/L_m$ untuk $v, t, Q, F, P$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyalin faktor konversi yang tepat untuk tiap besaran [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Froude: $v\propto\lambda^{1/2}, t\propto\lambda^{1/2}, Q\propto\lambda^{5/2}, F\propto\lambda^3$</li>
    <li>Reynolds (fluida sama): $v\propto\lambda^{-1}, t\propto\lambda^2, F\propto 1$</li>
    <li>Perbandingan mencolok kedua hukum</li>
    <li>Pentingnya pilih hukum benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua hukum skala berbeda, eksponen $\lambda = L_p/L_m$ berubah drastis pada kecepatan, waktu, gaya, dan daya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan hukum dominan terlebih dulu, lalu gunakan kolom faktor yang sesuai [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\lambda=10$: rasio waktu skala Froude ialah $\sqrt{10}\approx 3{,}16$, sedangkan gaya ialah $1.000\times$ (bila $\rho$ sama). Latihan: hitung rasio daya $P = Fv$ pada skala Froude [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup skala elastisitas Cauchy [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman Bab 8B–E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat gaya Froude ($\lambda^3$) untuk eksperimen yang dikuasai bilangan Reynolds [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menghitung skala waktu peristiwa pada model</h3></summary>
  <p><strong>Catatan:</strong> Berapa lama satu siklus gelombang atau banjir di laboratorium dibanding lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi durasi kejadian lapangan ke waktu uji lab [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Froude: $t_m = t_p / \sqrt{L_p/L_m}$</li>
    <li>Percepatan waktu uji laboratorium</li>
    <li>Contoh simulasi pasang surut 12 jam</li>
    <li>Kesesuaian alat rekam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala waktu Froude memenuhi $t_m / t_p = (L_m / L_p)^{1/2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi durasi lapangan dengan akar rasio panjang $L_p/L_m$ untuk mengetahui durasi perekaman lab [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model skala $1:100$ ($\sqrt{100}=10$), banjir berdurasi $5$ jam di lapangan selesai hanya dalam $30$ menit di laboratorium. Latihan: hitung untuk skala $1:25$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Laju respons sensor perekam dibahas di instrumentasi [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di Bab 17 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi durasi dengan $100$ alih-alih $\sqrt{100}=10$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menaksir daya mesin prototipe dari uji model</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $P_p = P_m (\rho_p/\rho_m)(v_p/v_m)^3(L_p/L_m)^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi daya propulsi atau daya hambat ke skala penuh [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya $P = F \cdot v$</li>
    <li>Eksponen $v^3 L^2$</li>
    <li>Konversi ke kW atau MW</li>
    <li>Uji skala Froude ($P \propto \lambda^{7/2}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah kesamaan Froude pada fluida sama, rasio daya memenuhi $P_p/P_m = (L_p/L_m)^{7/2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan daya model dengan rasio gaya dan rasio kecepatan sekaligus [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model kapal skala $1:16$ butuh daya $0{,}2$ kW; kapal penuh butuh $0{,}2 \times 16^{7/2} = 0{,}2 \times 16.384 = 3.276{,}8$ kW. Latihan: cek dari perkalian $F_p/F_m = 16^3$ dan $v_p/v_m = 16^{1/2}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi mesin bakar dan baling-baling tidak termasuk [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan rasio kecepatan $v_p/v_m$ saat naik dari gaya ke daya [S2].</p>
  </details>
  <details>
  <summary><h3>D. Perkiraan efek skala akibat perbedaan kecil $Re$</h3></summary>
  <p><strong>Catatan:</strong> Menyadari mengapa hasil model belum tentu identik 100% di prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat sumber penyimpangan (<em>scale effect</em>) secara transparan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>scale effect</em></li>
    <li>Selisih $Re$ saat memakai Froude</li>
    <li>Kebutuhan faktor koreksi empiris</li>
    <li>Rentang ketidakpastian laporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyimpangan ekstrapolasi (<em>scale effect</em>) muncul ketika salah satu bilangan $\Pi$ sekunder tidak dapat disamakan penuh [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan baik nilai $\Pi$ utama maupun selisih orde $\Pi$ sekunder pada tabel perbandingan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model kapal yang menyamakan $Fr$ sering memiliki $Re$ $100\times$ lebih kecil dari kapal asli sehingga gesekan kulit sedikit berbeda. Latihan: sebutkan dampak serupa pada model bendung [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus koreksi ITTC-1957 penuh berada di Teknik Perkapalan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Kejujuran ilmiah Bab 8D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka ekstrapolasi prototipe tanpa mencantumkan selisih $Re$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Validasi hasil prototipe dengan perbandingan orde besaran</h3></summary>
  <p><strong>Catatan:</strong> Uji kewajaran akhir memakai patokan fisik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan daya, debit, dan gaya prototipe berada dalam rentang masuk akal [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan hasil dengan sistem eksisting</li>
    <li>Uji daya per ton</li>
    <li>Cek kecepatan terhadap $c$ (Mach)</li>
    <li>Deteksi salah pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji patokan memverifikasi output prototipe terhadap nilai tipikal industri sejenis [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika daya kapal keluar ribuan MW atau debit sungai keluar $0{,}1\,\text{m}^3/\text{s}$, periksa kembali pangkat $\lambda$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil $3{,}28$ MW pada Bab 14C sesuai untuk kapal niaga sedang; bila tertulis $328$ MW, segera cek eksponen $16^{7/2}$. Latihan: cek kewajaran debit Bab 13D [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kelayakan ekonomi proyek berada di luar Buku 04 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 menuju analisis dimensi biaya Bab 15 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim angka hasil ekstrapolasi tanpa pengecekan orde fisik [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Dimensi pada Biaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsistensi satuan uang-waktu-unit dalam pemodelan biaya sederhana [S3].</p>
  <details>
  <summary><h3>A. Dimensi moneter (Rp), laju biaya (Rp/jam), dan biaya satuan (Rp/unit)</h3></summary>
  <p><strong>Catatan:</strong> Memperlakukan mata uang sebagai dimensi pokok independen $C$ dalam model ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji homogenitas persamaan biaya dan pendapatan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi mata uang $C$</li>
    <li>Biaya tetap ($C$) vs biaya variabel ($C/N$)</li>
    <li>Laju biaya ($C/T$)</li>
    <li>Laba = Pendapatan $-$ Biaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan dimensi mata uang $C$, kuantitas $N$, dan waktu $T$, persamaan biaya $TC = F + v\cdot N$ homogen bila $[F]=C$ dan $[v]=C N^{-1}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perlakukan <code>Rp</code> persis seperti <code>m</code> atau <code>kg</code>: jangan pernah menjumlahkan <code>Rp/jam</code> dengan <code>Rp</code> tanpa mengalikan durasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total biaya $TC = 5.000.000 + 25.000\,N$ ($5$ jt Rp + $25$ rb Rp/unit $\times$ unit). Menjumlahkan $5\,\text{jt} + 25\,\text{rb}$ tanpa mengalikan $N$ melanggar homogenitas. Latihan: uji dimensi titik impas $N^* = F/(p-v)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai waktu uang dan bunga dibahas di Matematika Keuangan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 2A ke domain biaya operasional [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan tarif listrik (Rp/kWh) dengan biaya abodemen (Rp/bulan) secara langsung [S3].</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan dimensi titik impas dan laju pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi satuan pada rumus break-even dan payback period.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek kebenaran rumus biaya sederhana via dimensi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$N^* = F/(p-v)$ berdimensi unit</li>
    <li>$T_{\text{balik}} = I / (R - E)$ berdimensi waktu</li>
    <li>Rasio laba margin tanpa dimensi</li>
    <li>Penggunaan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas memenuhi $[N^*] = C / (C N^{-1}) = N$ (unit) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dimensi pembilang dan penyebut tiap rasio keuangan operasional [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi $I=120$ jt Rp dengan kas bersih $R-E = 15$ jt Rp/bulan memberi $T_{\text{balik}} = 8$ bulan. Latihan: cek dimensi margin $(p-v)/p$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan NPV/IRR terdiskonto dibahas di Matematika Keuangan Buku 19 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi cepat Bab 1C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi investasi (Rp) dengan keuntungan tahunan (Rp/tahun) lalu menyebutnya bulan [S1].</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan biaya dengan hukum skala luas dan volume</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan biaya tangki ($C_{\text{dinding}} \propto V^{2/3}$) plus biaya isi ($\propto V$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis fungsi biaya total terhadap kapasitas $V$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya bahan dinding $\propto k^2 \propto V^{2/3}$</li>
    <li>Biaya isi/pondasi $\propto V$</li>
    <li>Biaya per satuan isi turun saat $V$ naik (<em>economies of scale</em>)</li>
    <li>Cek dimensi tiap suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya tangki memenuhi $TC(V) = c_0 + c_1 V^{2/3} + c_2 V$ dengan $[c_1] = C L^{-2}$ dan $[c_2] = C L^{-3}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan biaya bahan dalam kapasitas $V$ memakai hubungan geometri Buku 03 lalu periksa rasio biaya per liter $TC(V)/V$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tangki diperbesar $V \to 8V$, biaya dinding naik $8^{2/3} = 4\times$ sehingga biaya dinding per liter turun menjadi setengahnya ($4/8 = 0{,}5$). Latihan: hitung untuk $V \to 27V$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi biaya minimum memakai turunan ada di Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 03 Bab 7D dengan dimensi biaya [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tangki $8\times$ lebih besar selalu berbiaya pelat baja $8\times$ lebih mahal [S2].</p>
  </details>
  <details>
  <summary><h3>D. Konversi tarif lintas mata uang dan satuan waktu</h3></summary>
  <p><strong>Catatan:</strong> Metode faktor rantai untuk biaya sewa internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi tarif USD/hari/m² menjadi Rp/jam/m² [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor kurs Rp/USD</li>
    <li>Faktor waktu 24 jam/hari</li>
    <li>Konsistensi luas</li>
    <li>Pencoretan satuan lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi tarif memakai rantai identitas seperti $\frac{\text{Rp}}{\text{USD}} \times \frac{1\,\text{hari}}{24\,\text{jam}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis seluruh label mata uang, waktu, dan luas lalu coret secara diagonal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tarif $24$ USD/hari pada kurs Rp16.000/USD setara $24 \times 16.000 / 24 = Rp16.000$/jam. Latihan: ubah $12$ USD/m²/bulan (30 hari) ke Rp/m²/hari [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Fluktuasi risiko kurs tidak dimodelkan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 3A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membagi dengan $24$ menjadi mengalikan $24$ [S3].</p>
  </details>
  <details>
  <summary><h3>E. Rasio biaya tanpa dimensi (indeks efisiensi)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun indikator efisiensi bebas satuan mata uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio biaya/pendapatan atau efisiensi energi tanpa dimensi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio biaya operasional ($TC/R$)</li>
    <li>Rasio biaya energi per unit output</li>
    <li>Perbandingan lintas negara atau tahun</li>
    <li>Interpretasi nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks efisiensi tanpa dimensi seperti $C_{\text{opr}} / R$ bebas dari perubahan skala mata uang [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembilang dan penyebut dinyatakan dalam mata uang dan rentang waktu identik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya energi Rp2.400.000/bulan dan nilai produksi Rp12.000.000/bulan, rasio biaya energi $= 0{,}20$ ($20\%$). Latihan: bandingkan dua cabang berbeda kapasitas [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio laporan keuangan pasar modal dibahas di Manajemen Keuangan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju gabungan Bab 16 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan biaya harian terhadap pendapatan bulanan tanpa penyetaraan waktu [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Gabungan Dimensi dan Skala</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kombinasi analisis dimensi, <em>scaling</em>, dan perancangan uji model secara terpadu [S2].</p>
  <details>
  <summary><h3>A. Alur lengkap dari masalah fisik hingga rencana uji model</h3></summary>
  <p><strong>Catatan:</strong> Lima langkah sistematis sebelum masuk ke laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kerangka kerja skala dari nol [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar variabel relevan</li>
    <li>Susun matriks dimensi &amp; hitung $p=n-r$</li>
    <li>Bentuk grup $\Pi$ standar</li>
    <li>Pilih skala model dan fluida uji</li>
    <li>Siapkan rumus ekstrapolasi prototipe</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur lengkap memetakan variabel fisik $\to$ grup $\Pi$ $\to$ syarat model $\to$ prediksi prototipe [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti lima tahap berurutan tanpa melompati pemeriksaan independensi grup $\Pi$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pompa sentrifugal: identifikasi $(P,\rho,\omega,D,Q)$ $\to$ bentuk $(P/\rho\omega^3D^5, Q/\omega D^3)$ $\to$ pilih skala $1:2$ $\to$ uji dan ekstrapolasi $P_p$. Latihan: susun 5 langkah untuk layang-layang [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Desain mekanis alat uji berada di Teknik Mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 4–8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuat model di laboratorium sebelum menentukan grup $\Pi$ dominan [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan model dengan dua peubah tanpa dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai prototipe ketika terdapat $Re$ dan $L/D$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga dua syarat skala dengan memilih geometri tepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyetaraan $L/D$ pada bentuk</li>
    <li>Penyetaraan $Re$ pada kecepatan/fluida</li>
    <li>Pembacaan tabel fungsi $\Phi$</li>
    <li>Verifikasi kedua $\Pi$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan penuh dua parameter menuntut $\Pi_{2,m}=\Pi_{2,p}$ dan $\Pi_{3,m}=\Pi_{3,p}$ secara serempak [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci rasio geometri terlebih dulu lewat desain fisik model, lalu sesuaikan kecepatan atau fluida untuk $\Pi$ dinamik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa $L_p=20$ m, $D_p=0{,}4$ m ($L/D=50$): model $D_m=0{,}08$ m wajib dibuat sepanjang $4$ m agar $L/D=50$, baru kecepatan $v_m$ disesuaikan. Latihan: hitung $v_m$ agar $Re$ sama [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Permukaan kasar mikro memerlukan kesamaan $\varepsilon/D$ tambahan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7E dan Bab 8A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah diameter tanpa menyesuaikan panjang pipa model [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan analisis dimensi dengan penskalaan persamaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan grup $\Pi$ dari Teorema Buckingham cocok dengan koefisien hasil <em>nondimensionalization</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan dua jalur berbeda hingga memperoleh bilangan sama [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur A: Teorema Buckingham $\Pi$</li>
    <li>Jalur B: <em>scaling</em> PDB</li>
    <li>Identitas kedua himpunan parameter</li>
    <li>Pemilihan jalur tercepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua jalur independen selalu menghasilkan grup tanpa dimensi ekuivalen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan salah satu jalur untuk menurunkan dan jalur lainnya sebagai verifikasi silang [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada gerak jatuh dengan hambat kuadratik, kedua jalur menghasilkan parameter skala waktu $\sqrt{m/(c g)}$ yang identik. Latihan: cocokkan untuk bandul teredam [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis bifurkasi PDB [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penyatuan Bab 5 dan Bab 7 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menemukan parameter berbeda karena lupa mengikutsertakan satu gaya pada salah satu jalur [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menaksir pengaruh ketidakpastian fluida pada skala prototipe</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana salah ukur massa jenis atau viskositas menggeser prediksi $Re$ dan $F_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan analisis kepekaan relatif $\varepsilon_F \approx \varepsilon_\rho + 2\varepsilon_v + 2\varepsilon_L$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perambatan galat relatif pada perkalian pangkat</li>
    <li>Sensitivitas $\rho$ (suhu udara)</li>
    <li>Sensitivitas $v$ (pangkat 2)</li>
    <li>Rentang batas atas-bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $F = C \rho v^2 L^2$, galat relatif kecil memenuhi $\varepsilon_F \approx |\varepsilon_\rho| + 2|\varepsilon_v| + 2|\varepsilon_L|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan galat persen tiap variabel dengan nilai mutlak pangkatnya lalu jumlahkan sebagai batas atas konservatif [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\rho$ meleset $1\%$, $v$ meleset $2\%$, dan $L$ meleset $0{,}5\%$, batas atas galat gaya ialah $1 + 4 + 1 = 6\%$. Latihan: hitung untuk daya $P \propto \rho v^3 L^2$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Galat kuadratik acak (RSS) dibahas pada cabang Statistika/Fisika [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 15B–C Buku 03 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pangkat $2$ atau $3$ pada kecepatan saat menaksir galat gaya dan daya [S3].</p>
  </details>
  <details>
  <summary><h3>E. Format laporan analisis kesebandingan teknis</h3></summary>
  <p><strong>Catatan:</strong> Struktur ringkas empat blok agar mudah diperiksa insinyur lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dokumentasi dimensi dan skala yang siap diaudit [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar variabel &amp; dimensi SI</li>
    <li>Matriks &amp; grup $\Pi$</li>
    <li>Tabel perbandingan model vs prototipe</li>
    <li>Catatan keterbatasan/<em>scale effect</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan lengkap wajib mencantumkan nilai numerik setiap $\Pi_j$ di kedua kolom (Model dan Prototipe) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan uji balik satuan pada tiap rumus ekstrapolasi yang dipakai [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu tabel menampilkan $(L, v, \rho, Fr, Re, Q)$ untuk kolom Model dan Prototipe berdampingan sehingga pembaca langsung melihat kesamaan $Fr$. Latihan: susun kerangka tabel untuk Bab 17 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Format dokumen standar ISO eksternal di luar Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dua studi kasus penutup Bab 17–18 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan akhir tanpa menyertakan tabel nilai $\Pi$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Model Bendung Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kesamaan Froude pada uji model laboratorium bendung irigasi skala $1:16$ [S2].</p>
  <details>
  <summary><h3>A. Pemilihan hukum kesebandingan utama (Froude)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gravitasi mendominasi viskositas pada pelimpah bendung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membenarkan pemilihan $Fr_m = Fr_p$ dibanding $Re$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran permukaan bebas</li>
    <li>Peran gravitasi $g$</li>
    <li>Nilai $Re$ tinggi sehingga turbulen penuh</li>
    <li>Pemilihan skala $\lambda = 1:16$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pelimpah terbuka berdebit besar, gaya gravitasi dominan sehingga kesamaan Froude ($Fr_m = Fr_p$) wajib dipenuhi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $Re$ model masih cukup besar (turbulen) agar efek viskositas tetap kecil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model bendung skala $1:16$ memiliki $\lambda = L_p/L_m = 16$, sehingga lebar puncak asli $16$ m dibuat $1$ m di laboratorium. Latihan: tentukan tinggi model jika bendung asli $4{,}8$ m [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri kolam olak rinci berada di Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8A dan Bab 8C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyamakan $Re$ pada bendung terbuka menggunakan air biasa [S2].</p>
  </details>
  <details>
  <summary><h3>B. Konversi kecepatan, waktu, dan debit model ke lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $v_p, t_p, Q_p$ menggunakan pangkat $\lambda = 16$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi tiga besaran utama secara konsisten [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kecepatan $\sqrt{16} = 4$</li>
    <li>Rasio waktu $\sqrt{16} = 4$</li>
    <li>Rasio debit $16^{5/2} = 1.024$</li>
    <li>Cek konsistensi $Q = A v$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\lambda=16$: $v_p = 4 v_m$, $t_p = 4 t_m$, dan $Q_p = 1.024 Q_m$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $v_p$ dan $Q_p$ lalu uji ulang rasio $Q_p / (A_p v_p)$ untuk memastikan sama dengan model [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika model melimpahkan $Q_m = 0{,}04\,\text{m}^3/\text{s}$ dengan $v_m = 0{,}8$ m/s, maka lapangan melimpahkan $Q_p = 40{,}96\,\text{m}^3/\text{s}$ dengan $v_p = 3{,}2$ m/s. Latihan: konversi tinggi muka air model $0{,}15$ m [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan erosi dasar sungai di luar bab ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 13D dan Bab 14B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio debit adalah $16^2 = 256$ atau $16^3 = 4.096$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Konversi gaya tekan air pada mercu dan kolam olak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya lapangan $F_p = F_m \lambda^3$ pada fluida sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi gaya hidrostatik dan hidrodinamik prototipe [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio gaya $\rho_p/\rho_m \times \lambda^3$</li>
    <li>Untuk air sama: $16^3 = 4.096$</li>
    <li>Uji satuan Newton ke kN/MN</li>
    <li>Penerapan pada pintu air</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kesamaan Froude dan fluida identik, rasio gaya ialah $F_p/F_m = (L_p/L_m)^3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan gaya terukur di model ($F_m$) dengan $16^3 = 4.096$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gaya $F_m = 25$ N pada model pintu air setara $25 \times 4.096 = 102.400$ N ($102{,}4$ kN) di bendung asli. Latihan: hitung gaya untuk skala $1:20$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tegangan beton bertulang berada di Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan gaya air dengan $16^2$ saja (melupakan kenaikan kecepatan kuadrat $v^2 \propto 16$) [S2].</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi batas <em>scale effect</em> akibat tegangan permukaan dan $Re$</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah tinggi muka air di model cukup tebal agar efek kapiler kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah tinggi air model terlalu dangkal ($< 3$ cm) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas minimum tinggi air model ($\ge 3$–$5$ cm)</li>
    <li>Bilangan Weber dan tegangan permukaan</li>
    <li>Pemeriksaan $Re$ model</li>
    <li>Saran bila skala terlalu kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran pelimpah model bebas distorsi kapiler signifikan bila kedalaman air di atas ambang cukup besar ($h_m \ge 0{,}05$ m) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek $h_m = h_p / \lambda$; bila terlalu tipis, perbesar ukuran model (misal dari $1:16$ ke $1:10$) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila aliran normal asli $h_p = 0{,}4$ m, pada $1:16$ menjadi $h_m = 0{,}025$ m ($2{,}5$ cm, rawan efek kapiler). Pada $1:10$, $h_m = 0{,}04$ m lebih aman. Latihan: hitung $h_m$ saat banjir $h_p = 2{,}4$ m [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan numerik CFD 3D tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 14D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala $1:100$ sehingga air di atas model hanya beberapa milimeter dan menempel oleh tegangan permukaan [S2].</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan audit model bendung kecil</h3></summary>
  <p><strong>Catatan:</strong> Satu tabel terpadu hasil konversi dan verifikasi $Fr_m = Fr_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan lembar akhir yang lengkap dan konsisten secara dimensi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel $(L, h, v, Q, F, Fr)$ Model vs Asli</li>
    <li>Cek $Fr_m = Fr_p$</li>
    <li>Catatan <em>scale effect</em></li>
    <li>Kesiapan dasar desain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan dinyatakan tuntas bila setiap baris rasio cocok dengan eksponen Froude dan $Fr_m = Fr_p$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kembali seluruh satuan dan nilai $Fr$ sebelum menandatangani ringkasan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kolom verifikasi pada Bab 17B: $h_m=0{,}15$ m ($v_m=0{,}8$) memberi $Fr_m = 0{,}6595$; $h_p=2{,}4$ m ($v_p=3{,}2$) memberi $Fr_p = 0{,}6595$ (identik). Latihan: tambahkan baris daya $P = Fv$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan transisi ke Bab 18 (model pesawat) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan format Bab 16E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji kesamaan numerik $Fr_m$ dan $Fr_p$ di baris bawah tabel [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Uji Model Pesawat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan analisis dimensi dan kesamaan Reynolds-Mach pada pengujian terowongan angin pesawat skala $1:10$ [S2].</p>
  <details>
  <summary><h3>A. Penentuan grup tanpa dimensi gaya angkat dan hambat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun $C_L, C_D = \Phi(Re, Ma, \alpha)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum lima variabel ke grup gaya aerodinamika baku [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel $F_D, F_L, \rho, v, c, L, \mu, \alpha$</li>
    <li>Koefisien hambat $C_D = F_D/(\frac{1}{2}\rho v^2 A)$</li>
    <li>Koefisien angkat $C_L = F_L/(\frac{1}{2}\rho v^2 A)$</li>
    <li>Parameter sudut serang $\alpha$ (radian)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya aerodinamika memenuhi $C_D = \Phi_D(Re, Ma, \alpha)$ dan $C_L = \Phi_L(Re, Ma, \alpha)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan sudut serang $\alpha$ dan rasio bentuk sayap identik antara model dan pesawat asli [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pesawat jelajah rendah ($Ma < 0{,}3$), efek kompresibilitas diabaikan sehingga $C_D$ terutama bergantung pada $Re$ dan $\alpha$. Latihan: cek dimensi $C_D$ dan $C_L$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori aerodinamika sayap penuh berada di Teknik Dirgantara [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6A, 6C, dan Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gaya angkat tetap sebanding $v^2$ tanpa menjaga sudut serang $\alpha$ sama [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menghitung syarat kecepatan uji untuk $Re$ dan $Ma$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konflik kecepatan pada terowongan angin udara biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $v_m$ dari syarat $Re$ dan membandingkannya dengan batas $Ma$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$v_m = 10 v_p$ untuk skala $1:10$ udara sama</li>
    <li>Kemunculan $Ma > 1$ bila $v_p = 60$ m/s</li>
    <li>Solusi udara bertekanan ($\rho_m$ tinggi)</li>
    <li>Alasan pemakaian terowongan khusus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyamakan $Re$ pada udara identik ($\lambda=10$) menuntut $v_m = 10 v_p$, yang segera melampaui kecepatan bunyi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $v_m$ lalu bagi dengan $c = 340$ m/s untuk menguji apakah $Ma_m$ melanggar batas aliran [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesawat $v_p = 60$ m/s ($Ma = 0{,}176$) jika dimodelkan $1:10$ di udara biasa menuntut $v_m = 600$ m/s ($Ma = 1{,}765$, berubah menjadi supersonik!). Latihan: berapa tekanan/kerapatan udara $\rho_m/\rho_p$ agar $v_m = v_p$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Desain teknis terowongan angin bertekanan tinggi di luar Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 8B dan Bab 6C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji model pada $v_m = 600$ m/s sambil memakai asumsi aliran tak termampatkan [S2].</p>
  </details>
  <details>
  <summary><h3>C. Konversi gaya angkat dan hambat dari data uji ke pesawat asli</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $C_L$ dan $C_D$ konstan untuk menghitung gaya nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi gaya dalam kN pada kondisi terbang jelajah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $F_p = F_m (\rho_p/\rho_m)(v_p/v_m)^2(L_p/L_m)^2$</li>
    <li>Contoh terowongan bertekanan $10\,\rho_0$</li>
    <li>Konversi Newton ke kN</li>
    <li>Uji perbandingan terhadap berat pesawat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $Re_m=Re_p$ dan $Ma_m=Ma_p$ tercapai (misal $\rho_m=10\rho_p, v_m=v_p$), maka $F_p = 10 F_m$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan rasio $(\rho_p/\rho_m)=1/10$, $(v_p/v_m)=1$, dan $(L_p/L_m)^2=100$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada terowongan $\rho_m = 10\rho_p$ dan $v_m = v_p$, gaya angkat model $F_{L,m} = 3.500$ N memberi gaya angkat pesawat asli $F_{L,p} = 3.500 \times (1/10) \times 1 \times 100 = 35.000$ N ($35$ kN). Latihan: hitung gaya hambat asli bila $F_{D,m} = 280$ N [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kestabilan penerbangan 6-DOF tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor $\rho_p/\rho_m = 1/10$ sehingga hasil meleset $10\times$ menjadi $350$ kN [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menghitung daya dorong minimum dari gaya hambat</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan $F_{D,p}$ dengan kecepatan terbang jelajah $v_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya dalam MW/kW beserta estimasi batas galatnya [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya $P_p = F_{D,p} \cdot v_p$</li>
    <li>Perambatan galat $\varepsilon_P = \varepsilon_F + \varepsilon_v$</li>
    <li>Konversi satuan W ke kW</li>
    <li>Pengecekan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya hambat prototipe ialah $P_p = F_{D,p} \cdot v_p$ dengan satuan Watt [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan gaya hambat asli (N) dengan kecepatan jelajah (m/s), bagi $1.000$ untuk kW, lalu hitung batas atas galatnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $F_{D,p} = 2.800$ N dan $v_p = 60$ m/s, daya minimum $= 168.000$ W ($168$ kW). Jika galat $F_D$ adalah $4\%$ dan $v_p$ adalah $1\%$, batas galat daya $5\%$. Latihan: hitung bila $v_p$ naik menjadi $75$ m/s [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi propeler dan konsumsi bahan bakar jet dibahas di Teknik Dirgantara [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 14C dan Bab 16D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan persen galat daya tanpa memperhatikan pangkat kecepatan [S3].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir analisis dimensi dan kesebandingan</h3></summary>
  <p><strong>Catatan:</strong> Tujuh uji mutu penutup Buku 04 sebelum beralih ke pemodelan data Buku 05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh alur analisis dimensi, $\Pi$, dan uji skala secara mandiri [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1–2: satuan SI seragam dan homogenitas suku</li>
    <li>Cek 3–4: argumen transenden &amp; jumlah grup $p=n-r$</li>
    <li>Cek 5–6: independensi grup $\Pi$ &amp; hukum skala dominan</li>
    <li>Cek 7: laporan <em>scale effect</em> &amp; uji orde nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis lulus audit apabila seluruh suku homogen, grup $\Pi$ berdimensi $1$ dan independen, serta keterbatasan skala ditulis transparan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang ketujuh cek sebelum menyerahkan hasil eksperimen atau desain [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus pesawat Bab 18 memenuhi: (1) SI penuh; (2) $C_D, C_L$ tak berdimensi; (3) $Re$ dan $Ma$ lengkap; (4) $\rho_m=10\rho_p$ menyelesaikan konflik $Ma$; (5) rasio $F_p/F_m=10$; (6) daya $168$ kW wajar; (7) galat $5\%$ dicatat. Latihan: audit Bab 17 dengan 7 cek ini [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 04; tahap berikutnya adalah pemodelan eksperimen dan interpolasi pada Buku 05 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh Bab 1–18 Buku 04 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil uji model pesawat tanpa menuliskan bilangan $Re$ dan $Ma$ saat pengujian [S3].</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>

<ul>
  <li><strong>[S1]</strong> Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (ed. ke-5). Brooks/Cole, Cengage Learning. ISBN: 978-1-285-05090-4. (Konsep dasar analisis dimensi, kesamaan model, dan validasi hasil.)</li>
  <li><strong>[S2]</strong> Logan, J. D. (2013). <em>Applied Mathematics</em> (ed. ke-4). John Wiley &amp; Sons. ISBN: 978-1-118-47580-5. (Bab 1: analisis dimensi, Teorema Buckingham Pi, bilangan tanpa-dimensi, dan penskalaan persamaan.)</li>
  <li><strong>[S3]</strong> Meerschaert, M. M. (2013). <em>Mathematical Modeling</em> (ed. ke-4). Academic Press. ISBN: 978-0-12-386912-8. (Prosedur perumusan satuan, analisis kepekaan relatif, dan konsistensi model terapan.)</li>
</ul>
