<h1>Induktansi dan Transformator: Energi dalam Medan Magnet</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 03. FISIKA</li>
<li><strong>Cabang:</strong> 02. Elektromagnetisme</li>
<li><strong>Rumpun:</strong> Magnetostatika dan Induksi</li>
<li><strong>Nomor Buku:</strong> Blueprint Buku 45</li>
<li><strong>Level Pembaca:</strong> Mahasiswa fisika/rekayasa tingkat dasar-menengah dan pembaca mandiri yang telah menguasai kalkulus diferensial-integral dasar serta hukum Faraday</li>
<li><strong>Prasyarat:</strong> Potensial vektor magnetik dan dipol (Buku 43) serta induksi Faraday dan hukum Lenz (Buku 44)</li>
<li><strong>Batas Cakupan:</strong> Buku ini membahas induktansi diri dan induktansi bersama, satuan henry (SI), energi tersimpan dalam induktor dan rapat energi medan magnet, transien RL, inti feromagnetik dan saturasi, prinsip transformator ideal dan non-ideal, efisiensi dan kerugian inti/tembaga (histeresis, arus eddy, Steinmetz), pencocokan impedansi, isolasi galvanik dan aplikasi catu daya pengantar, serta osilasi LC dan RLC teredam pengantar. Buku ini TIDAK membahas perancangan transformator daya industri penuh (Bidang 04 KELISTRIKAN), TIDAK membahas analisis rangkaian arus bolak-balik fasor RL/RC/RLC terpaksa secara menyeluruh (cakupan Buku 46), dan TIDAK membahas perancangan motor listrik DC penuh (cakupan Buku 47).</li>
</ul>

<h2>Daftar Bab Buku 45</h2>
<details>
<summary><h2>Bab 1: Dasar Induktansi Magnetik dan Fluks Tergandeng</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani hukum induksi Faraday dan hukum Lenz dari Buku 44 menuju konsep induktansi sebagai sifat geometris dan material penghantar. Pembahasan berfokus pada fluks tergandeng dan asal-usul GGL induksi diri serta bersama.</p>
  <details>
  <summary><h3>A. Transisi dari Hukum Faraday ke Konsep Induktansi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju perubahan fluks magnetik terhadap arus listrik sebagai besaran proporsionalitas induktansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan hubungan proporsional antara laju perubahan arus $dI/dt$ dan gaya gerak listrik (GGL) induksi pada suatu rangkaian tertutup.</p>
  <h4>Poin bahasan</h4><p>Pengingat ringkas hukum Faraday $\varepsilon = -d\Phi_B/dt$ dan tanda negatif Lenz; ketergantungan linier medan magnetik $B$ terhadap arus $I$ dalam medium linier; definisi operasional fluks tergandeng $\Lambda = N\Phi_B$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks magnetik $\Phi_B$ (weber, Wb); jumlah lilitan $N$ (tak berdimensi); fluks tergandeng (flux linkage) $\Lambda = N\Phi_B$ (Wb atau Wb-lilitan); GGL induksi $\varepsilon$ (volt, V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk medium dengan permeabilitas konstan, $\Phi_B \propto I$ sehingga $\Lambda = kI$. Dengan menerapkan hukum Faraday: $\varepsilon = -d\Lambda/dt = -k\,dI/dt$, dengan konstanta $k$ disebut induktansi [S-1], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kumparan 200 lilitan mengalami perubahan fluks $1{,}5\times 10^{-4}\text{ Wb}$ ketika arus berubah $0{,}5\text{ A}$ dalam $10\text{ ms}$; hitung $\Delta \Lambda = 0{,}03\text{ Wb}$ dan GGL rata-rata $|\varepsilon| = 3{,}0\text{ V}$. Latihan: Hitung ulang untuk kumparan 500 lilitan dengan $\Delta t = 25\text{ ms}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kembali eksperimen historis Faraday atau aturan tangan kanan induksi yang sudah dibahas tuntas pada Buku 44.</p>
  <h4>Keterkaitan</h4><p>Mengambil prasyarat langsung dari Buku 44 (Induksi Faraday dan Hukum Lenz) dan menjadi landasan bagi Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap induktansi bergantung pada besarnya arus $I$ di dalam medium linier, padahal induktansi hanya bergantung pada geometri dan permeabilitas medium.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Tergandeng pada Kumparan Lilitan Tunggal dan Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fluks per lilitan dari fluks total tergandeng untuk konfigurasi lilitan rapat maupun renggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung fluks tergandeng total ketika fluks magnetik menembus setiap lilitan secara seragam maupun tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Geometri penampang kumparan; perbedaan $\Phi_B$ dan $N\Phi_B$; koreksi untuk kumparan dengan fluks berbeda tiap lilitan $\Lambda = \sum_{i=1}^{N} \Phi_{B,i}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor luas penampang $\mathbf{A}$ (m$^2$); medan magnetik $\mathbf{B}$ (tesla, T); fluks parsial lilitan ke-$i$ yaitu $\Phi_{B,i} = \int_{S_i} \mathbf{B}\cdot d\mathbf{A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $N$ lilitan identik dengan fluks seragam, $\Lambda = N\Phi_B$. Untuk lilitan tak seragam (misalnya solenoida pendek), $\Lambda = \sum_{i=1}^N \Phi_{B,i}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kumparan 4 lilitan memiliki fluks berturut-turut $2{,}0; 2{,}4; 2{,}4; 2{,}0\text{ mWb}$, sehingga $\Lambda = 8{,}8\text{ mWb}$. Latihan: Jika sebuah kumparan panjang memiliki penurunan fluks 15% pada 20% lilitan ujungnya, nyatakan $\Lambda$ sebagai fungsi $N$ dan $\Phi_0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas definisi kinematis-geometris fluks pada konfigurasi statis; tidak mencakup deformasi mekanis luas kumparan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam subbab 1A dan dipakai langsung pada analisis ujung solenoida di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $N$ saat menghitung GGL dari fluks total satu lilitan.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Linearitas Medium dan Peran Permeabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rentang berlakunya proporsionalitas linier antara rapat fluks magnetik dan intensitas medan magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan medium linier (vakum, udara, paramagnetik, diamagnetik) dari medium non-linier (feromagnetik).</p>
  <h4>Poin bahasan</h4><p>Konstanta permeabilitas vakum $\mu_0$; permeabilitas relatif $\mu_r$; hubungan $\mathbf{B} = \mu_0 \mu_r \mathbf{H}$ dan batas kevalidan definisi induktansi konstan [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Permeabilitas vakum $\mu_0 = 4\pi\times 10^{-7}\text{ H/m}$ (atau $\text{T}\cdot\text{m/A}$); permeabilitas relatif $\mu_r$ (tak berdimensi); intensitas medan magnetik $\mathbf{H}$ (A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk medium linier isotropik, $B = \mu H$ dengan $\mu = \mu_0\mu_r$ konstan. Jika $\mu = \mu(H)$, digunakan induktansi diferensial $L_d = d\Lambda/dI$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan fluks pada ruang udara ($\mu_r \approx 1$) versus inti besi lunak ($\mu_r \approx 1000$) untuk arus $I$ dan geometri sama. Latihan: Tunjukkan bahwa $L_d$ dan $L = \Lambda/I$ bernilai sama apabila kurva $\Lambda-I$ berbentuk garis lurus melalui titik asal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam tentang kurva histeresis dan saturasi feromagnetik ditunda hingga Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan asumsi dasar untuk Bab 2 sampai Bab 8 yang seluruhnya bekerja pada rezim linier.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $\mu_r$ konstan untuk inti besi saat arus mendekati daerah saturasi.</p>
  </details>
  <details>
  <summary><h3>D. Arah GGL Induksi dan Konvensi Tanda Rangkaian</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan konvensi tanda positif/negatif pada analisis tegangan jepit induktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan konvensi tanda pasif pada induktor tanpa tertukar dengan tanda negatif pada hukum Lenz.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara GGL induksi $\varepsilon_L = -L\,dI/dt$ dan beda potensial jatuh pada terminal induktor $v_L = +L\,dI/dt$; analogi inersia mekanis [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus $I(t)$ mengalir dari terminal positif ke negatif induktor pada konvensi pasif; tegangan terminal $v_L(t)$ (V); GGL balik $\varepsilon_L(t)$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam hukum tegangan Kirchhoff (KVL) searah arus: $V_s - IR - L\,dI/dt = 0$, ekuivalen dengan $V_s + \varepsilon_L - IR = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus $I(t) = 2t^2\text{ A}$ melalui induktor $L = 0{,}5\text{ H}$; hitung $v_L(2) = 0{,}5(8) = +4\text{ V}$ dan $\varepsilon_L(2) = -4\text{ V}$. Latihan: Tentukan tanda $v_L$ saat arus bernilai positif namun sedang menurun dengan laju $3\text{ A/s}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis fasor arus bolak-balik $v_L = j\omega L I$ tidak dibahas di sini karena menjadi cakupan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi penurunan persamaan diferensial rangkaian RL di Bab 8 dan LC di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis $V_s - IR + L\,dI/dt = 0$ karena mencampur konvensi GGL sumber dengan jatuh tegangan pasif.</p>
  </details>
  <details>
  <summary><h3>E. Analogi Mekanis: Induktansi sebagai Inersia Arus</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi fisis bahwa induktor menolak perubahan mendadak pada arus listrik sebagaimana massa menolak perubahan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memetakan besaran listrik ($q, I, L, \varepsilon$) ke besaran mekanis ($x, v, m, F$) secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Analogi gaya-tegangan dan massa-induktansi; implikasi kontinuitas arus $I(0^+) = I(0^-)$ sesaat setelah sakelar ditutup [S-2], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan $q$ (C) $\leftrightarrow$ posisi $x$ (m); arus $I = dq/dt$ (A) $\leftrightarrow$ kecepatan $v = dx/dt$ (m/s); induktansi $L$ (H) $\leftrightarrow$ massa $m$ (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan hukum gerak: $F = m\,dv/dt$ analog dengan $v_L = L\,dI/dt$; energi kinetik $\frac{1}{2}mv^2$ analog dengan energi magnetik $\frac{1}{2}LI^2$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jelaskan mengapa arus pada induktor $2\text{ H}$ tidak dapat meloncat dari $0$ ke $5\text{ A}$ dalam waktu nol (memerlukan tegangan tak berhingga). Latihan: Susun tabel padanan lengkap untuk pegas-massa-peredam dan rangkaian RLC.</p>
  <h4>Batas Cakupan</h4><p>Analogi hanya bersifat matematis-struktural; tidak berarti elektron di dalam kawat memiliki inersia mekanis yang setara dengan $L$.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali saat menganalisis osilasi harmonik LC di Bab 17 dan osilasi teredam RLC di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyangka energi induktor tersimpan sebagai energi kinetik mekanis elektron, padahal energi sesungguhnya tersimpan di dalam medan magnetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Induktansi Bersama (Mutual Inductance) dan Hukum Timbal Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kopling magnetik antara dua rangkaian terpisah yang saling berdekatan. Fokus diletakkan pada definisi induktansi bersama $M_{21}$ dan $M_{12}$, rumus Neumann, serta koefisien kopling $k$.</p>
  <details>
  <summary><h3>A. Definisi Induktansi Bersama antara Dua Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan bagaimana perubahan arus pada kumparan primer menginduksi GGL pada kumparan sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendefinisikan dan menghitung induktansi bersama $M_{21}$ dari fluks yang menembus kumparan kedua akibat arus di kumparan pertama.</p>
  <h4>Poin bahasan</h4><p>Pasangan dua loop arus terisolasi secara elektrik; fluks bersama $\Phi_{21}$; definisi $M_{21} = N_2\Phi_{21}/I_1$ dan GGL terinduksi $\varepsilon_2 = -M_{21}\,dI_1/dt$ [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi bersama $M_{21}$ (henry, H); jumlah lilitan sekunder $N_2$; fluks magnetik rata-rata per lilitan pada kumparan 2 akibat arus $I_1$ yaitu $\Phi_{21}$ (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$M_{21} = \frac{N_2 \Phi_{21}}{I_1}, \qquad \varepsilon_2 = -M_{21}\frac{dI_1}{dt}$$ dengan asumsi geometri kedua kumparan tetap (stasioner) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus $I_1 = 3{,}0\text{ A}$ pada kumparan 1 menghasilkan fluks $\Phi_{21} = 4{,}0\times 10^{-5}\text{ Wb}$ pada setiap lilitan kumparan 2 yang memiliki $N_2 = 150$ lilitan; hitung $M_{21} = 2{,}0\text{ mH}$. Latihan: Tentukan $|\varepsilon_2|$ bila $I_1$ turun linier dari $3{,}0\text{ A}$ ke $0$ dalam $15\text{ ms}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan geometri relatif kedua kumparan (misalnya kumparan berputar yang dibahas dalam Buku 44 dan Buku 47).</p>
  <h4>Keterkaitan</h4><p>Dasar fisik bagi prinsip kerja transformator pada Bab 10 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $N_1$ alih-alih $N_2$ dalam rumus $M_{21} = N_2\Phi_{21}/I_1$.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Neumann dan Bukti Kesetaraan $M_{12} = M_{21}$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat simetri (timbal balik) induktansi bersama dengan memanfaatkan potensial vektor magnetik dari Buku 43.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa $M_{12} = M_{21} = M$ untuk sembarang pasangan loop filamen kaku di medium linier.</p>
  <h4>Poin bahasan</h4><p>Penerapan teorema Stokes pada $\Phi_{21} = \oint_{C_2} \mathbf{A}_1 \cdot d\mathbf{l}_2$; substitusi integral Biot-Savart untuk potensial vektor $\mathbf{A}_1$; simetri integral ganda Neumann [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen panjang kurva $d\mathbf{l}_1, d\mathbf{l}_2$ (m); jarak antara elemen $|\mathbf{r}_1 - \mathbf{r}_2|$ (m); potensial vektor $\mathbf{A}_1$ (T$\cdot$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$M_{21} = \frac{\mu_0}{4\pi} \oint_{C_1} \oint_{C_2} \frac{d\mathbf{l}_1 \cdot d\mathbf{l}_2}{|\mathbf{r}_1 - \mathbf{r}_2|} = M_{12}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tunjukkan secara simbolik bahwa menukar indeks 1 dan 2 tidak mengubah nilai perkalian titik $d\mathbf{l}_1\cdot d\mathbf{l}_2$ maupun jarak skalar di penyebut. Latihan: Jelaskan mengapa sifat timbal balik mempermudah perhitungan $M$ antara dua loop konsentris berbeda ukuran.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap penurunan $\mathbf{A}$ dari hukum Biot-Savart merujuk pada Buku 43; di sini hanya digunakan hasilnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 43 (Potensial Vektor Magnetik) dengan teori kopling magnetik di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menghitung $\Phi_{21}$ secara langsung pada geometri rumit ketika menghitung $\Phi_{12}$ jauh lebih mudah.</p>
  </details>
  <details>
  <summary><h3>C. Induktansi Bersama Dua Solenoida Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus $M$ pada pasangan solenoida panjang dan kumparan pencari (pickup coil) koaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung induktansi bersama antara solenoida panjang berarus dan kumparan sekunder yang melilitnya atau berada di dalamnya.</p>
  <h4>Poin bahasan</h4><p>Medan seragam di dalam solenoida panjang $B_1 = \mu_0 (N_1/l_1) I_1$; kasus kumparan sekunder melilit di luar solenoida; kasus kumparan sekunder lebih kecil di dalam solenoida [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang solenoida primer $l_1$ (m); luas penampang solenoida $A_1$ dan kumparan sekunder $A_2$ (m$^2$); jumlah lilitan $N_1, N_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $A_2 \ge A_1$, seluruh fluks primer menembus sekunder sehingga $M = \mu_0 N_1 N_2 A_1 / l_1$. Bila $A_2 < A_1$, maka $M = \mu_0 N_1 N_2 A_2 / l_1$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida ($l_1 = 0{,}5\text{ m}$, $N_1 = 1000$, $r_1 = 2\text{ cm}$) dililit kumparan sekunder 50 lilitan di bagian tengah; hitung $M \approx 0{,}158\text{ mH}$. Latihan: Hitung $M$ jika kumparan sekunder berjari-jari $1{,}0\text{ cm}$ diletakkan di dalam solenoida.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek tepi (fringing field) di kedua ujung solenoida.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan induktansi diri solenoida pada Bab 4 dan kopling transformator pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai luas kumparan luar ketika fluks primer hanya terkurung di dalam penampang solenoida yang lebih kecil.</p>
  </details>
  <details>
  <summary><h3>D. Induktansi Bersama Loop Lingkaran Koplanar dan Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus geometri non-solenoidal menggunakan pendekatan dipol magnetik untuk jarak besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan induktansi bersama antara dua loop lingkaran kecil yang terpisah jauh di sumbu yang sama.</p>
  <h4>Poin bahasan</h4><p>Medan magnetik sumbu dari loop berjari-jari $R$ pada jarak $z \gg R$; aproksimasi fluks melalui loop sekunder kecil berjari-jari $r$; ketergantungan $M \propto z^{-3}$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari loop primer $R$ dan sekunder $r$ (m); jarak pemisah aksial $z$ (m); momen dipol magnetik $m_1 = I_1 \pi R^2$ (A$\cdot$m$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $z \gg R$ dan $r \ll z$: $B_1(z) \approx \frac{\mu_0 R^2 I_1}{2 z^3}$, sehingga $M \approx \frac{\mu_0 \pi R^2 r^2}{2 z^3}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua loop dengan $R = 5\text{ cm}$, $r = 1\text{ cm}$ terpisah $z = 50\text{ cm}$; hitung $M \approx 3{,}95\times 10^{-10}\text{ H}$ ($0{,}395\text{ nH}$). Latihan: Hitung faktor penurunan $M$ ketika jarak $z$ digandakan menjadi $1{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi dipol tidak berlaku jika jarak $z$ sebanding atau lebih kecil dari jari-jari $R$ (memerlukan integral eliptik).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan materi dipol magnetik Buku 43 ke fenomena pengisian daya nirkabel jarak pendek.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $z^{-3}$ saat kedua loop menempel rapat ($z \to 0$), yang menghasilkan divergensi tak fisis.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien Kopling Magnetik dan Batas Atas Induktansi Bersama</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi seberapa sempurna fluks magnetik tergandeng antara dua kumparan menggunakan parameter tak berdimensi $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan rentang nilai koefisien kopling $k$ dan menghitung batas maksimum $M$ dari $L_1$ dan $L_2$.</p>
  <h4>Poin bahasan</h4><p>Pengertian fraksi fluks bocor versus fluks bersama; penurunan ketidaksamaan energi $M \le \sqrt{L_1 L_2}$; definisi $k = M/\sqrt{L_1 L_2}$ [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien kopling $k$ ($0 \le k \le 1$, tak berdimensi); induktansi diri masing-masing kumparan $L_1, L_2$ (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$M = k\sqrt{L_1 L_2}, \qquad 0 \le k \le 1$$ dengan $k = 1$ menyatakan kopling sempurna (tanpa fluks bocor) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kumparan memiliki $L_1 = 4\text{ mH}$ dan $L_2 = 9\text{ mH}$; batas atas $M_{\max} = 6\text{ mH}$. Jika $M = 4{,}8\text{ mH}$, maka $k = 0{,}8$. Latihan: Tentukan nilai $M$ bila $k = 0{,}95$ untuk transformator inti ferit.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketidaksamaan dari syarat energi magnetik non-negatif akan diverifikasi kembali pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada rangkaian induktor tergandeng di Bab 6 dan pemodelan fluks bocor transformator di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim $M$ dapat melebihi $\sqrt{L_1 L_2}$, yang melanggar hukum kekekalan energi.</p>
  </details>
  <details>
  <summary><h3>F. Konvensi Titik (Dot Convention) dan Polaritas Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan aturan praktis untuk menentukan apakah GGL induksi bersama bersifat menguatkan atau melemahkan GGL induksi diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan persamaan tegangan dua kumparan tergandeng dengan tanda $+M$ atau $-M$ yang tepat berdasarkan konvensi titik.</p>
  <h4>Poin bahasan</h4><p>Arti fisik tanda titik pada terminal kumparan; arah lilitan relatif; aturan arus masuk kedua titik (tanda sama) vs satu masuk satu keluar (tanda berlawanan) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Terminal bertitik menunjukkan pasangan terminal yang polaritas tegangan induksi sesaatnya selalu sefasa akibat fluks bersama yang searah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus $I_1, I_2$ keduanya masuk ke terminal bertitik: $v_1 = L_1 \frac{dI_1}{dt} + M\frac{dI_2}{dt}$ dan $v_2 = L_2\frac{dI_2}{dt} + M\frac{dI_1}{dt}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sistem kopling memiliki $L_1 = 10\text{ mH}$, $L_2 = 20\text{ mH}$, $M = 8\text{ mH}$. Jika $I_1$ masuk titik dan $I_2$ keluar titik dengan $dI_2/dt = 50\text{ A/s}$, hitung komponen tegangan bersama pada kumparan 1 sebesar $-0{,}4\text{ V}$. Latihan: Tuliskan persamaan KVL untuk kedua loop saat dibalik arah lilitannya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pasangan dua kumparan; sistem tiga fasa dengan enam terminal tidak dibahas (cakupan Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung untuk menurunkan rumus induktor seri tergandeng pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konvensi titik hanya berlaku pada arus searah atau hanya pada satu arah aliran daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Induktansi Diri (Self-Inductance) dan Geometri Kumparan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan analisis pada interaksi magnetik sebuah rangkaian dengan medan magnetiknya sendiri. Berbagai geometri penghantar dasar diperkenalkan sebelum solenoida dan kabel koaksial dianalisis mendalam di Bab 4.</p>
  <details>
  <summary><h3>A. Definisi Induktansi Diri dan GGL Balik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan besaran skalar $L$ sebagai ukuran keengganan suatu kumparan terhadap perubahan arusnya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendefinisikan induktansi diri $L$ dan menuliskan GGL induksi diri pada berbagai profil arus $I(t)$.</p>
  <h4>Poin bahasan</h4><p>Definisi $L = N\Phi_B/I$; GGL induksi diri $\varepsilon_L = -L\,dI/dt$; sifat intrinsik geometri dan medium; perbandingan $L$ dengan kapasitansi $C$ [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi diri $L$ (henry, H); arus $I$ (A); fluks magnetik mandiri $\Phi_B$ (Wb); laju perubahan arus $dI/dt$ (A/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L = \frac{N\Phi_B}{I}, \qquad \varepsilon_L = -L\frac{dI}{dt}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kumparan 400 lilitan menghasilkan fluks $0{,}25\text{ mWb}$ ketika dialiri arus $2{,}0\text{ A}$; diperoleh $L = 0{,}05\text{ H} = 50\text{ mH}$. Latihan: Hitung besar GGL balik bila arus berubah secara sinusoidal $I(t) = 2{,}0\sin(100\pi t)\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kapasitansi parasit antar-lilitan (self-capacitance) yang hanya relevan pada frekuensi radio tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi versi khusus dari Bab 2 saat kumparan 1 dan kumparan 2 adalah rangkaian yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $L = 0$ ketika arus $I = 0$ sesaat; $L$ tetap bernilai positif sesuai geometri kumparan.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Lima Langkah Menghitung Induktansi Diri</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur algoritmik baku untuk menurunkan rumus $L$ dari hukum Biot-Savart atau hukum Ampere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan prosedur sistematis 5 langkah untuk menurunkan induktansi diri dari suatu geometri simetris.</p>
  <h4>Poin bahasan</h4><p>Asumsi arus $I$; penentuan medan $\mathbf{B}$; perhitungan fluks $\Phi_B$; perkalian dengan jumlah lilitan $N$ untuk memperoleh $\Lambda$; pembagian $\Lambda/I$ [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur standar penentuan $L$: $I \to \mathbf{B}(\mathbf{r}) \to \Phi_B = \int \mathbf{B}\cdot d\mathbf{A} \to \Lambda = N\Phi_B \to L = \Lambda/I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sama dengan definisi integral fluks dengan pengecekan wajib bahwa variabel arus $I$ saling meniadakan pada langkah terakhir [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terapkan 5 langkah pada solenoida panjang berinti udara dengan $N = 500$, $A = 4{,}0\times 10^{-4}\text{ m}^2$, dan $l = 0{,}25\text{ m}$: $B = \mu_0 N I/l$, $\Phi_B = B A$, $\Lambda = N\Phi_B$, sehingga $L = \Lambda/I = \mu_0 N^2 A/l = (4\pi\times 10^{-7})(500)^2(4{,}0\times 10^{-4})/0{,}25 \approx 0{,}503\text{ mH}$ (verifikasi dimensi $\text{H} = \text{T}\cdot\text{m}^2/\text{A}$). Latihan: Ulangi perhitungan untuk $N = 400$ dengan $A$ dan $l$ yang sama ($L \approx 0{,}322\text{ mH}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan ekspresi analitik eksak jika distribusi arus dan simetri medan magnetik diketahui.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang kali pada Bab 3C-3E dan seluruh Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memastikan apakah $I$ tercoret sempurna, yang menandakan kesalahan perhitungan fluks atau non-linearitas medium.</p>
  </details>
  <details>
  <summary><h3>C. Induktansi Internal dan Eksternal pada Kawat Lurus Silindris</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan adanya kontribusi fluks di dalam volume penghantar itu sendiri terhadap induktansi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung induktansi internal per satuan panjang untuk kawat silindris padat berarus seragam.</p>
  <h4>Poin bahasan</h4><p>Medan magnetik di dalam kawat $B(r) = \mu_0 I r/(2\pi R^2)$; pembobotan fraksi arus tercakup $r^2/R^2$ pada perhitungan fluks internal [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kawat $R$ (m); rapat arus seragam $J = I/(\pi R^2)$ (A/m$^2$); induktansi internal per satuan panjang $L_{\text{int}}/l$ (H/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{L_{\text{int}}}{l} = \frac{\mu_0}{8\pi} \approx 5\times 10^{-8}\text{ H/m} = 50\text{ nH/m}$$ (independen terhadap jari-jari $R$ pada arus searah/frekuensi rendah) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat tembaga sepanjang $2{,}0\text{ m}$ dengan arus seragam memiliki induktansi internal $0{,}10\,\mu\text{H}$. Latihan: Jelaskan secara kualitatif mengapa induktansi internal menurun saat terjadi efek kulit (skin effect) pada frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Induktansi eksternal kawat lurus tunggal terisolasi bernilai divergen pada batas $r\to\infty$ sehingga harus dianalisis sebagai bagian dari loop tertutup.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen penting dalam perhitungan induktansi total kabel koaksial di Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan medan magnetik internal $B(r)$ dengan seluruh arus $I$ tanpa faktor fraksi arus tercakup $r^2/R^2$.</p>
  </details>
  <details>
  <summary><h3>D. Induktansi Saluran Kawat Sejajar (Twin-Lead)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung induktansi per satuan panjang untuk dua kawat silindris sejajar berarus berlawanan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung induktansi per satuan panjang saluran dua kawat sejajar dengan radius $a$ dan jarak antar-sumbu $d$.</p>
  <h4>Poin bahasan</h4><p>Superposisi medan magnetik dari kedua kawat di ruang $a \le x \le d - a$; kontribusi eksternal logaritmik dan internal $\mu_0/(4\pi)$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kawat $a$ (m); jarak antar-pusat kawat $d$ (m) dengan syarat $d > 2a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $d \gg a$: $\frac{L_{\text{eks}}}{l} = \frac{\mu_0}{\pi}\ln\left(\frac{d}{a}\right)$, dan total (termasuk internal kedua kawat): $\frac{L}{l} = \frac{\mu_0}{\pi}\left[\ln\left(\frac{d}{a}\right) + \frac{1}{4}\right]$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kawat berjari-jari $a = 1\text{ mm}$ terpisah $d = 10\text{ mm}$; hitung $L_{\text{eks}}/l \approx 0{,}921\,\mu\text{H/m}$ dan $L/l \approx 1{,}02\,\mu\text{H/m}$. Latihan: Tentukan efek penggandaan jarak $d$ terhadap nilai $L_{\text{eks}}/l$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas impedansi karakteristik saluran transmisi AC dan propagasi gelombang (cakupan lanjutan elektromagnetisme).</p>
  <h4>Keterkaitan</h4><p>Menyandingkan geometri kawat sejajar dengan kabel koaksial di Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor 2 dari kontribusi dua kawat berarus berlawanan saat menghitung medan di antara keduanya.</p>
  </details>
  <details>
  <summary><h3>E. Kumparan Pipih (Loop Tunggal) dan Koreksi Jari-Jari Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa model kawat filamen tak berketebalan mengalami divergensi logaritmik pada induktansi diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memahami ketergantungan induktansi diri satu loop lingkaran pada rasio jari-jari loop $R$ terhadap jari-jari kawat $a$.</p>
  <h4>Poin bahasan</h4><p>Penyebab divergensi integral Neumann saat $|\mathbf{r}_1 - \mathbf{r}_2| \to 0$; bentuk aproksimasi Kirchhoff untuk loop lingkaran berdiameter kawat tipis [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari rata-rata loop $R$ (m); jari-jari penampang kawat $a$ (m) dengan $a \ll R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk loop lingkaran kawat tipis berarus seragam: $L \approx \mu_0 R \left[\ln\left(\frac{8R}{a}\right) - \frac{7}{4}\right]$ (dengan konstanta $-2$ untuk arus permukaan saja) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop tunggal $R = 5\text{ cm}$ dari kawat $a = 1\text{ mm}$ menghasilkan $L \approx 0{,}266\,\mu\text{H}$. Latihan: Bandingkan nilai $L$ ketika kawat diganti dengan kawat lebih tebal $a = 2\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Bukan penurunan integral eliptik lengkap; hanya menyajikan formula operasional standar beserta syarat berlakunya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman induktansi diri sebelum beralih ke kumparan panjang di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung induktansi diri loop kawat menggunakan medan di titik pusat $B = \mu_0 I/(2R)$ dikalikan $\pi R^2$, karena medan jauh lebih kuat di dekat kawat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Induktansi Solenoida Panjang, Toroida, dan Kabel Koaksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan penurunan analitik eksak untuk tiga geometri induktor paling penting dalam fisika dasar dan instrumentasi laboratorium.</p>
  <details>
  <summary><h3>A. Induktansi Diri Solenoida Panjang Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan formula klasik $L = \mu_0 N^2 A / l$ beserta analisis penskalaan kuadratik terhadap jumlah lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan induktansi diri solenoida panjang ideal menggunakan hukum Ampere dan menganalisis ketergantungannya pada parameter fisik.</p>
  <h4>Poin bahasan</h4><p>Medan magnetik internal seragam $B = \mu_0 n I$ dengan $n = N/l$; fluks $\Phi_B = BA$; fluks tergandeng $N\Phi_B$; ketergantungan pada $N^2$ dan volume $V = Al$ [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang solenoida $l$ (m); luas penampang $A$ (m$^2$); rapat lilitan $n = N/l$ (m$^{-1}$); volume inti $V = Al$ (m$^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L = \frac{\mu_0 N^2 A}{l} = \mu_0 n^2 V$$ (untuk inti udara/vakum; dikalikan $\mu_r$ untuk inti linier homogen) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida sepanjang $l = 0{,}40\text{ m}$, $N = 800$ lilitan, $A = 5{,}0\times 10^{-4}\text{ m}^2$ memiliki $L = 1{,}01\text{ mH}$. Latihan: Tentukan berapa kali lipat $L$ berubah jika panjang solenoida dan jumlah lilitan keduanya digandakan dengan $A$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $l \gg \sqrt{A}$ sehingga efek tepi dapat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan rapat energi medan magnet di Bab 7 dan perbandingan dengan toroida di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan $N$, padahal satu faktor $N$ berasal dari medan magnetik $B$ dan satu lagi dari fluks tergandeng $\Lambda$.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Efek Tepi dan Faktor Nagaoka pada Solenoida Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan formula ideal agar tetap akurat pada kumparan praktis dengan rasio panjang-terhadap-diameter terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan kesalahan formula solenoida panjang dan menerapkan konsep faktor koreksi geometri (faktor Nagaoka).</p>
  <h4>Poin bahasan</h4><p>Penurunan medan magnetik di ujung solenoida menjadi setengah medan di pusat; pengenalan faktor koreksi Nagaoka $K_N$ ($0 < K_N < 1$) sebagai fungsi $2R/l$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi Nagaoka $K_N$ (tak berdimensi); diameter solenoida $D = 2R$ (m); rasio aspek $D/l$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L = K_N \frac{\mu_0 N^2 A}{l}$$ dengan pendekatan empiris Wheeler untuk kumparan lapis tunggal: $L(\mu\text{H}) \approx \frac{r^2 N^2}{9r + 10l}$ (satuan inci) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah solenoida pendek dengan $l = D$ memiliki $K_N \approx 0{,}688$, sehingga rumus ideal akan melebih-lebihkan induktansi sekitar 45%. Latihan: Bandingkan nilai $K_N$ kualitatif untuk kumparan berasio $l/D = 10$ vs $l/D = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel numerik integral eliptik lengkap Nagaoka; hanya menekankan signifikansi fisis batas aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani rumus ideal Bab 4A dengan hasil pengukuran nyata pada Bab 5 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $L = \mu_0 N^2 A/l$ tanpa koreksi pada kumparan berbentuk koin tipis ($l \ll D$).</p>
  </details>
  <details>
  <summary><h3>C. Induktansi Diri Toroida Penampang Persegi Panjang dan Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan induktansi diri solenoida tertutup berbentuk cincin yang memiliki kebocoran fluks minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan induktansi diri toroida berpenampang persegi panjang menggunakan hukum Ampere dan integral fluks radial.</p>
  <h4>Poin bahasan</h4><p>Distribusi medan tidak seragam $B(r) = \mu_0 NI/(2\pi r)$ di dalam cincin; integral logaritmik untuk penampang persegi panjang; pendekatan cincin tipis $R \gg a$ [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari dalam $r_1$ (m); jari-jari luar $r_2$ (m); tinggi penampang $h$ (m); jumlah lilitan total $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L = \frac{\mu_0 N^2 h}{2\pi}\ln\left(\frac{r_2}{r_1}\right)$$ Untuk cincin tipis dengan keliling rata-rata $2\pi R$, formula menyederhana ke $\mu_0 N^2 A/(2\pi R)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Toroida dengan $N = 500$, $h = 2{,}0\text{ cm}$, $r_1 = 4{,}0\text{ cm}$, $r_2 = 6{,}0\text{ cm}$ menghasilkan $L \approx 0{,}405\text{ mH}$. Latihan: Hitung kesalahan relatif jika digunakan pendekatan keliling rata-rata $R = 5{,}0\text{ cm}$ dan $A = h(r_2 - r_1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan satu lilitan heliks netto di sekeliling sumbu utama toroida.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan desain transformator toroidal modern pada Bab 12 dan Bab 16 karena kebocoran fluksnya kecil.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan magnetik $B$ konstan di sepanjang penampang radial toroida yang lebar.</p>
  </details>
  <details>
  <summary><h3>D. Induktansi Diri Kabel Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis geometri perisai silindris konsentris yang membatasi medan magnetik hanya di ruang antara dua konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung induktansi eksternal dan total per satuan panjang sebuah kabel koaksial.</p>
  <h4>Poin bahasan</h4><p>Medan $B(r) = \mu_0 I/(2\pi r)$ di ruang $a < r < b$; peniadaan medan di luar perisai $r > b$; penjumlahan komponen internal inti padat dan komponen eksternal dielektrik [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari konduktor dalam $a$ (m); jari-jari dalam selubung luar $b$ (m); panjang kabel $l$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{L_{\text{eks}}}{l} = \frac{\mu_0}{2\pi}\ln\left(\frac{b}{a}\right), \qquad \frac{L_{\text{tot}}}{l} = \frac{\mu_0}{2\pi}\left[\ln\left(\frac{b}{a}\right) + \frac{1}{4}\right]$$ (untuk arus seragam pada inti padat dan selubung tipis) [S-1], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel koaksial dengan $a = 0{,}5\text{ mm}$ dan $b = 2{,}0\text{ mm}$ memiliki $L_{\text{eks}}/l = 0{,}277\,\mu\text{H/m}$. Latihan: Hitung induktansi total kabel koaksial sepanjang $5{,}0\text{ m}$ dengan memasukkan komponen internal inti padat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan impedansi karakteristik $Z_0 = \sqrt{L/C}$ dan peredaman gelombang RF berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh uji energi medan magnetik dengan integrasi silindris di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung fluks magnetik di daerah $r > b$, padahal arus total tercakup bernilai nol sehingga $B = 0$.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Inti Silindris Linier terhadap Induktansi Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penguatan induktansi ketika ruang udara diganti oleh material magnetik linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung perubahan induktansi akibat penyisipan inti magnetik homogen dengan permeabilitas relatif $\mu_r$.</p>
  <h4>Poin bahasan</h4><p>Penggantian $\mu_0 \to \mu_0\mu_r$ pada geometri terkurung (toroida, solenoida tertutup); efek faktor demagnetisasi pada batang inti terbuka pendek [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Permeabilitas relatif material $\mu_r$; permeabilitas efektif $\mu_{\text{eff}} < \mu_r$ akibat celah udara atau geometri batang terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk toroida penuh tanpa celah: $L = \mu_r L_0$. Untuk inti terbuka dengan faktor demagnetisasi $N_d$: $\mu_{\text{eff}} = \frac{\mu_r}{1 + N_d(\mu_r - 1)}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida udara $L_0 = 0{,}5\text{ mH}$ diisi inti ferit linier tertutup $\mu_r = 400$ menghasilkan $L = 200\text{ mH}$. Latihan: Jika $N_d = 0{,}01$ pada batang inti pendek, hitung mengapa $\mu_{\text{eff}}$ turun drastis menjadi sekitar $80{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Perilaku non-linier saat inti mengalami saturasi akan diulas terpisah pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju desain inti transformator pada Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung induktansi solenoida pendek dengan nilai $\mu_r$ katalog tanpa memperhitungkan demagnetisasi.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Komparatif Solenoida, Toroida, dan Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis pemilihan geometri induktor berdasarkan kebocoran medan, rasio $L$/volume, dan kemudahan lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan kelebihan, keterbatasan, dan kesesuaian fisis ketiga geometri induktor standar.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ekspresi analitik, pola fluks bocor, kemudahan fabrikasi, dan potensi interferensi elektromagnetik (EMI) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Interferensi elektromagnetik (EMI) sebagai gangguan akibat medan bocor eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan rasio $L/N^2$ untuk dimensi setara antara solenoida ($\mu_0 A/l$) dan toroida ($\frac{\mu_0 h}{2\pi}\ln(r_2/r_1)$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencapai $L = 1{,}0\text{ mH}$ berinti udara, bandingkan solenoida ($A = 4{,}0\times 10^{-4}\text{ m}^2$, $l = 0{,}20\text{ m}$, rasio $L/N^2 = 2{,}51\times 10^{-9}\text{ H}$) yang memerlukan $N \approx 631$ lilitan terhadap toroida ($h = 0{,}020\text{ m}$, $r_1 = 0{,}020\text{ m}$, $r_2 = 0{,}040\text{ m}$, rasio $L/N^2 = 2{,}77\times 10^{-9}\text{ H}$) yang memerlukan $N \approx 601$ lilitan sekaligus jauh lebih rendah medan bocornya. Latihan: Tentukan geometri terbaik untuk kabel instrumen peka EMI versus kumparan kalibrasi medan seragam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek manufaktur mesin lilitan otomatis atau biaya produksi industri.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 4 sebelum masuk ke satuan, standar, dan metrologi induktansi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih solenoida udara terbuka untuk sistem yang padat komponen peka tanpa mempertimbangkan kopling magnetik parasit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Satuan Henry, Analisis Dimensi, dan Pengukuran Induktansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan ketelitian metrologis satuan SI untuk induktansi beserta metode pengukuran dasar di laboratorium fisika.</p>
  <details>
  <summary><h3>A. Definisi SI Satuan Henry dan Analisis Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan satuan henry (H) dalam tujuh satuan dasar SI dan berbagai padanan satuan turunan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyatakan satuan henry dalam satuan dasar SI serta memverifikasi konsistensi dimensional persamaan induktansi.</p>
  <h4>Poin bahasan</h4><p>Definisi resmi NIST SP 811 tentang satuan turunan bernama khusus henry (H) dinamai dari Joseph Henry; kesetaraan dengan Wb/A, V$\cdot$s/A, $\Omega\cdot$s, dan J/A$^2$ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ H} = 1\text{ kg}\cdot\text{m}^2\cdot\text{s}^{-2}\cdot\text{A}^{-2} = 1\text{ Wb/A} = 1\text{ V}\cdot\text{s/A} = 1\text{ }\Omega\cdot\text{s} = 1\text{ J/A}^2$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dimensi induktansi: $[L] = M L^2 T^{-2} I^{-2}$. Bukti untuk konstanta waktu $\tau = L/R$: $[\tau] = (\Omega\cdot\text{s})/\Omega = \text{s}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi dimensi rumus $\omega = 1/\sqrt{LC}$ menghasilkan $\text{s}^{-1}$ menggunakan $1\text{ F} = 1\text{ s}/\Omega$. Latihan: Nyatakan satuan permeabilitas vakum $\mu_0$ dalam H/m dan cocokkan dengan satuan dasar SI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas redefinisi historis ampere 2019 secara rinci di luar penggunaan satuan SI mutakhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi dimensi wajib untuk seluruh rumus di Bab 6 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menulis simbol satuan dengan huruf kapital penuh (HENRY) atau menambahkan tanda jamak pada simbol (Hs).</p>
  </details>
  <details>
  <summary><h3>B. Skala Orde Besaran dan Awalan SI dalam Praktik</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan rentang praktis nilai induktansi dari nH pada jalur PCB hingga satuan H pada kumparan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi dan menginterpretasikan skala orde induktansi dari pikohenry hingga henry.</p>
  <h4>Poin bahasan</h4><p>Awalan SI (pH, nH, $\mu$H, mH, H) menurut standar NIST; contoh fisik nyata untuk setiap orde besaran [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ pH} = 10^{-12}\text{ H}$; $1\text{ nH} = 10^{-9}\text{ H}$; $1\text{ }\mu\text{H} = 10^{-6}\text{ H}$; $1\text{ mH} = 10^{-3}\text{ H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi skala desimal eksak pangkat 10 serta estimasi induktansi parasit jejak kawat sekitar $\sim 1\text{ nH/mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Urutkan dari kecil ke besar: induktansi kaki resistor ($5\text{ nH}$), choke filter RF ($10\,\mu\text{H}$), induktor audio ($10\text{ mH}$), belitan sekunder trafo daya kecil ($2\text{ H}$). Latihan: Konversi $4{,}7\times 10^{-5}\text{ H}$ ke $\mu\text{H}$ dan mH.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi acuan skala praktis; pemilihan komponen komersial spesifik tidak menjadi fokus.</p>
  <h4>Keterkaitan</h4><p>Membantu pemeriksaan kewajaran hasil numerik pada contoh soal di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Tertukar faktor $10^3$ saat mengonversi mikrohenry ke milihenry pada perhitungan frekuensi resonansi LC.</p>
  </details>
  <details>
  <summary><h3>C. Metode Pengukuran Induktansi Dasar di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengukur induktansi dengan jembatan arus atau pengukuran waktu naik transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan prinsip kerja jembatan Maxwell dan metode transien RL untuk mengukur $L$ dan resistansi kawat $R_L$.</p>
  <h4>Poin bahasan</h4><p>Prinsip kesetimbangan jembatan Maxwell (membandingkan $L$ tak diketahui dengan kapasitor standar $C$); pengukuran langsung via LCR meter; penentuan $L$ dari $\tau = L/R$ pada osiloskop [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi seri ekuivalen kumparan $R_L$ ($\Omega$); frekuensi uji $f$ (Hz); standar kapasitansi referensi $C_s$ (F).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi setimbang jembatan Maxwell: $L_x = R_2 R_3 C_s$ dan $R_x = R_2 R_3 / R_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jembatan setimbang dengan $R_2 = 1\text{ k}\Omega$, $R_3 = 2\text{ k}\Omega$, $C_s = 10\text{ nF}$ menghasilkan $L_x = 20\text{ mH}$. Latihan: Jelaskan mengapa resistansi kawat $R_L$ harus diukur terlebih dahulu menggunakan ohmmeter DC sebelum analisis transien.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam tentang jembatan AC berbasis fasor kompleks diserahkan ke Buku 46.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam studi kasus eksperimental di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap induktor nyata tidak memiliki resistansi DC sehingga mengukur tegangan puncak secara keliru.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian Pengukuran dan Pengaruh Frekuensi Uji</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber galat sistematis dan acak ketika mengukur induktansi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi faktor yang membuat nilai $L$ terukur menyimpang dari perhitungan teoritis.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu pada resistansi tembaga; perubahan permeabilitas inti terhadap frekuensi dan amplitudo arus uji; perambatan ketidakpastian pada $\tau = L/R$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian relatif $\delta L / L$; suhu operasi $T$ ($^\circ\text{C}$ atau K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $L = \tau R$, perambatan ketidakpastian acak independen: $\frac{\delta L}{L} = \sqrt{\left(\frac{\delta \tau}{\tau}\right)^2 + \left(\frac{\delta R}{R}\right)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\tau = 2{,}0 \pm 0{,}1\text{ ms}$ dan $R = 100 \pm 2\,\Omega$, hitung $L = 0{,}20\text{ H}$ dengan ketidakpastian $\pm 0{,}011\text{ H}$ ($5{,}4\%$). Latihan: Identifikasi sumber galat terbesar pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas panduan lengkap GUM (ISO/IEC Guide 98-3) di luar perambatan galat kuadratur dasar.</p>
  <h4>Keterkaitan</h4><p>Menjamin integritas data eksperimen saat karakterisasi induktor pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka induktansi laboratorium dengan 6 angka penting padahal ketidakpastian alat ukur hanya 2%.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Induktansi Bersama melalui Metode Seri Bantu dan Seri Lawan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan trik sederhana untuk menentukan $M$ dan koefisien kopling $k$ hanya dengan dua kali pengukuran induktansi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan $M$ dari selisih pengukuran $L_{\text{bantu}}$ dan $L_{\text{lawan}}$ di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi dua kumparan disambung seri sefasa (bantu) dan berlawanan fasa (lawan); eliminasi $L_1 + L_2$ melalui pengurangan [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi seri bantu $L_{\text{bantu}}$ (H); induktansi seri lawan $L_{\text{lawan}}$ (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$M = \frac{L_{\text{bantu}} - L_{\text{lawan}}}{4}, \qquad k = \frac{M}{\sqrt{L_1 L_2}}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran memberi $L_1 = 12\text{ mH}$, $L_2 = 18\text{ mH}$, $L_{\text{bantu}} = 50\text{ mH}$, dan $L_{\text{lawan}} = 10\text{ mH}$; maka $M = 10\text{ mH}$ dan $k \approx 0{,}680$. Latihan: Tentukan batas ketepatan bila $L_{\text{bantu}}$ hampir sama dengan $L_{\text{lawan}}$ (kopling lemah).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kedua kumparan dapat diakses keempat terminalnya secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Langsung menerapkan aturan yang akan diturunkan secara formal pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi selisih $L_{\text{bantu}} - L_{\text{lawan}}$ dengan 4 (salah mengira faktornya 2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Induktansi Rangkaian Seri, Paralel, dan Kopling Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun aturan reduksi induktor ekivalen, dimulai dari kasus terisolasi tanpa kopling hingga kasus umum dengan induktansi bersama $M$.</p>
  <details>
  <summary><h3>A. Induktor Seri Tanpa Kopling Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan penjumlahan induktansi untuk kumparan yang berjauhan atau berperisai penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan dan menghitung induktansi ekivalen $L_{\text{eq}}$ dari $n$ induktor seri tanpa fluks bersama.</p>
  <h4>Poin bahasan</h4><p>Kesamaan arus $I$ pada setiap elemen; penjumlahan jatuh tegangan $v_{\text{tot}} = \sum v_i$; kondisi fisik $M_{ij} = 0$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi ekivalen seri $L_{\text{eq}}$ (H); elemen induktor $L_1, L_2, \ldots, L_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$v_{\text{tot}} = \sum_{i=1}^n L_i\frac{dI}{dt} \implies L_{\text{eq}} = \sum_{i=1}^n L_i$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga induktor terisolasi $10\text{ mH}$, $22\text{ mH}$, dan $47\text{ mH}$ dirangkai seri menghasilkan $L_{\text{eq}} = 79\text{ mH}$. Latihan: Tentukan nilai induktor ke-3 yang diperlukan agar total seri mencapai $100\text{ mH}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku apabila kumparan diletakkan berdekatan dengan sumbu sejajar tanpa pelindung magnetik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembanding bagi kasus seri tergandeng pada Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan induktor seri dengan rumus kebalikan seperti kapasitor seri.</p>
  </details>
  <details>
  <summary><h3>B. Induktor Paralel Tanpa Kopling Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan kebalikan induktansi untuk cabang paralel yang bebas kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung induktansi ekivalen dua atau lebih induktor paralel tak tergandeng.</p>
  <h4>Poin bahasan</h4><p>Kesamaan tegangan $v$ di setiap cabang; penjumlahan arus $I = \sum I_i$; penurunan $1/L_{\text{eq}} = \sum 1/L_i$; pembagian arus induktif [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju perubahan arus cabang $dI_i/dt = v/L_i$ (A/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{1}{L_{\text{eq}}} = \sum_{i=1}^n \frac{1}{L_i}, \qquad L_{\text{eq}} = \frac{L_1 L_2}{L_1 + L_2}\text{ (untuk 2 elemen)}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua induktor $30\text{ mH}$ dan $60\text{ mH}$ diparalelkan menghasilkan $L_{\text{eq}} = 20\text{ mH}$. Latihan: Tiga induktor identik $15\text{ mH}$ paralel menghasilkan berapa mH?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan resistansi kawat masing-masing cabang yang dalam arus searah mantap (DC steady-state) menentukan pembagian arus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan reduksi rangkaian untuk analisis transien RL multi-cabang di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $L_{\text{eq}}$ selalu lebih besar dari induktor terbesar, padahal pada paralel nilainya selalu lebih kecil dari induktor terkecil.</p>
  </details>
  <details>
  <summary><h3>C. Induktor Seri dengan Kopling Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan induktansi diri dan bersama menggunakan konvensi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $L_{\text{eq}}$ untuk rangkaian seri bantu (aiding) dan seri lawan (opposing).</p>
  <h4>Poin bahasan</h4><p>Penulisan tegangan total dua kumparan tergandeng dengan arus sama $I_1 = I_2 = I$; kemunculan suku $+2M$ atau $-2M$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Seri bantu: arus melewati kedua titik dengan arah sama; seri lawan: arah berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L_{\text{eq}} = L_1 + L_2 \pm 2M$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kumparan $L_1 = 8\text{ mH}$, $L_2 = 12\text{ mH}$ dengan $k = 0{,}5$ ($M \approx 4{,}90\text{ mH}$). Seri bantu memberi $29{,}8\text{ mH}$, seri lawan memberi $10{,}2\text{ mH}$. Latihan: Buktikan bahwa untuk $L_1 = L_2 = L$ dan $k = 1$, seri bantu memberi $4L$ dan seri lawan memberi $0$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada pasangan dua induktor tergandeng.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi metode pengukuran seri bantu/lawan pada Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 di depan $M$, karena masing-masing kumparan menerima induksi bersama dari pasangannya.</p>
  </details>
  <details>
  <summary><h3>D. Induktor Paralel dengan Kopling Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi umum induktansi ekivalen paralel untuk dua kumparan yang saling berinteraksi magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan dan menghitung $L_{\text{eq}}$ dari dua induktor paralel yang terkopling.</p>
  <h4>Poin bahasan</h4><p>Eliminasi aljabar $dI_1/dt$ dan $dI_2/dt$ dari sistem dua persamaan tegangan $v = L_1 I_1' \pm M I_2'$ dan $v = L_2 I_2' \pm M I_1'$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan matriks induktansi $\Delta = L_1 L_2 - M^2 > 0$ untuk $k < 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$$ (tanda minus di penyebut untuk paralel bantu, plus untuk paralel lawan) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua induktor identik $L_1 = L_2 = 10\text{ mH}$ dengan $M = 5\text{ mH}$ diparalelkan bantu: $L_{\text{eq}} = (100 - 25)/(20 - 10) = 7{,}5\text{ mH}$. Latihan: Hitung $L_{\text{eq}}$ saat disambung paralel lawan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus singular $L_1 = L_2$ dan $k = 1$ secara numerik karena melibatkan penyebut nol dalam model ideal tanpa resistansi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel reduksi rangkaian sebelum membahas energi total dua kumparan tergandeng di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda $\mp 2M$ di penyebut sehingga memperoleh $L_{\text{eq}}$ yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Induktansi dan Model-T Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Merepresentasikan pasangan kumparan tergandeng sebagai jaringan tiga induktor tak tergandeng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengubah pasangan kumparan tergandeng ke dalam jaringan-T ekivalen untuk analisis rangkaian yang lebih sederhana.</p>
  <h4>Poin bahasan</h4><p>Representasi matriks simetris $\mathbf{L}$; dekomposisi tiga cabang $L_1 - M$, $L_2 - M$, dan cabang shunt $M$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi bocor ekuivalen $L_1 - M$ dan $L_2 - M$; induktansi magnetisasi bersama $M$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\begin{pmatrix} v_1 \\ v_2 \end{pmatrix} = \begin{pmatrix} L_1 & M \\ M & L_2 \end{pmatrix} \begin{pmatrix} dI_1/dt \\ dI_2/dt \end{pmatrix}$$ menghasilkan cabang T: $L_a = L_1 - M$, $L_b = L_2 - M$, $L_c = M$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L_1 = 15\text{ mH}$, $L_2 = 25\text{ mH}$, $M = 10\text{ mH}$, cabang T terdiri dari $5\text{ mH}$, $15\text{ mH}$, dan shunt $10\text{ mH}$. Latihan: Tunjukkan bahwa apabila $M > L_1$, cabang $L_a$ bernilai negatif (tetap sah secara matematis dalam model rangkaian ekivalen).</p>
  <h4>Batas Cakupan</h4><p>Model-T adalah ekivalen terminal elektrik; tidak menyediakan isolasi galvanik yang dimiliki transformator fisik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju model transformator non-ideal di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai negatif $L_1 - M$ pada model-T berarti ada pelanggaran hukum fisika.</p>
  </details>
  <details>
  <summary><h3>F. Pemasangan Kumparan Ortogonal untuk Meminimalkan Kopling Parasit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan strategi tata letak fisik di laboratorium untuk memaksa $M \approx 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan orientasi geometris saling tegak lurus untuk menekan induktansi bersama antar-induktor yang berdekatan.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan fluks pada $\cos\theta$ antara normal bidang kedua kumparan; kondisi ortogonal $\theta = 90^\circ$; penggunaan toroida atau perisai magnetik [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut antara sumbu magnetik kedua kumparan $\theta$ (derajat atau radian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kopling dipol sederhana: $M(\theta) \propto \cos\theta$, mencapai nilai minimum mendekati nol pada $\theta = \pi/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua solenoida udara memiliki induktansi bersama maksimum $M_0 = 2{,}0\text{ mH}$ saat sumbunya sejajar ($\theta = 0^\circ$). Bila pemasangan ortogonal meleset $5^\circ$ ($\theta = 85^\circ$), sisa kopling parasit adalah $M = M_0\cos 85^\circ \approx 0{,}174\text{ mH}$, dibandingkan kondisi ideal $\theta = 90^\circ$ ($M = 0$). Latihan: Hitung sudut toleransi maksimum jika sisa kopling harus di bawah $0{,}05\text{ mH}$ ($\theta \ge 88{,}6^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi geometri dasar; tidak membahas simulasi medan elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori $M$ di Bab 2 dengan praktik eksperimen dan mitigasi interferensi pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelindung aluminium tipis mampu memblokir medan magnetik frekuensi rendah (50 Hz) sama efektifnya seperti baja permeabilitas tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Energi Tersimpan dalam Induktor dan Rapat Energi Medan Magnet</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan ekspresi energi magnetik baik secara rangkaian ($U = \frac{1}{2}LI^2$) maupun secara teori medan ($u_B = B^2/(2\mu_0)$), termasuk energi sistem tergandeng.</p>
  <details>
  <summary><h3>A. Penurunan Energi Tersimpan pada Induktor Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung usaha total yang dilakukan sumber tegangan untuk membangun arus dari nol hingga nilai $I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus energi magnetik $U_L = \frac{1}{2}LI^2$ melalui integrasi daya sesaat.</p>
  <h4>Poin bahasan</h4><p>Daya masuk ke induktor $P = v_L I = LI\,dI/dt$; integrasi terhadap waktu dari $I = 0$ hingga $I$; sifat konservatif penyimpanan energi (berbeda dari disipasi Joule) [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tersimpan $U_L$ (joule, J); daya sesaat $P$ (watt, W).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$U_L = \int_0^t LI\frac{dI}{dt'}\,dt' = \int_0^I LI'\,dI' = \frac{1}{2}LI^2$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor $L = 0{,}40\text{ H}$ dialiri arus mantap $I = 3{,}0\text{ A}$ menyimpan energi $U_L = 1{,}8\text{ J}$. Latihan: Berapa kali arus harus ditingkatkan agar energi tersimpan menjadi empat kali lipat?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan induktor linier ($L$ konstan terhadap $I$) dan tanpa disipasi resistansi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konservasi energi pada rangkaian RL (Bab 8) dan osilasi LC (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $U = LI^2$ tanpa faktor $\frac{1}{2}$, yang hanya benar jika arus konstan sepanjang proses pengisian.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Energi Medan Magnetik di Ruang Vakum dan Medium Linier</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan pandangan dari komponen rangkaian ke energi yang benar-benar menghuni ruang medan magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rapat energi magnetik $u_B$ per satuan volume dari geometri solenoida panjang.</p>
  <h4>Poin bahasan</h4><p>Substitusi $L = \mu_0 n^2 Al$ dan $I = B/(\mu_0 n)$ ke dalam $U_L$; pembagian oleh volume $V = Al$; generalisasi ke medium linier $\mu = \mu_0\mu_r$ [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat energi magnetik $u_B$ (J/m$^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$u_B = \frac{B^2}{2\mu_0}\text{ (vakum)}, \qquad u_B = \frac{B^2}{2\mu} = \frac{1}{2}\mathbf{B}\cdot\mathbf{H}\text{ (medium linier)}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Medan magnetik $B = 1{,}0\text{ T}$ di udara menyimpan rapat energi $u_B \approx 3{,}98\times 10^5\text{ J/m}^3$. Latihan: Bandingkan $u_B$ tersebut dengan rapat energi medan listrik $u_E = \frac{1}{2}\varepsilon_0 E^2$ pada kuat medan tembus udara $E = 3\times 10^6\text{ V/m}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk medium feromagnetik berhisteresis, energi total harus dihitung melalui integral $\int \mathbf{H}\cdot d\mathbf{B}$ (dibahas di Bab 9 dan Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan lokasi penyimpanan energi di dalam celah udara transformator dan induktor pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyangka energi tetap terkumpul di dalam kawat tembaga, bukan di ruang tempat medan magnetik berada.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Ulang Induktansi via Integral Energi Medan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode alternatif yang sering lebih ringkas untuk menghitung $L$ kabel koaksial dan geometri lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan induktansi suatu konfigurasi dengan menyamakan $\frac{1}{2}LI^2 = \int u_B\,dV$.</p>
  <h4>Poin bahasan</h4><p>Aplikasi metode energi pada kabel koaksial (eksternal dan internal) dan toroida; keunggulan metode energi karena menghindari kebutuhan menentukan orientasi kontur fluks yang rumit [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen volume silindris $dV = 2\pi r l\,dr$ (m$^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L = \frac{2}{I^2}\int_V \frac{B^2}{2\mu_0}\,dV = \frac{1}{\mu_0 I^2}\int_V B^2\,dV$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Integrasikan $B(r) = \mu_0 I r/(2\pi R^2)$ dari $0$ ke $R$ untuk memperoleh kembali $L_{\text{int}}/l = \mu_0/(8\pi)$. Latihan: Lakukan integrasi yang sama untuk kabel koaksial $a \le r \le b$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan distribusi medan magnetik $\mathbf{B}(\mathbf{r})$ diketahui terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi konsistensi hasil metode fluks pada Bab 3C dan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $\frac{1}{2}$ pada persamaan $\frac{1}{2}LI^2$ sehingga memperoleh nilai $L$ setengah kali nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Energi Sistem Dua Kumparan Tergandeng dan Bukti $M \le \sqrt{L_1 L_2}$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi bentuk kuadratik energi magnetik untuk dua arus yang dapat berubah secara bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung energi magnetik sistem dua kumparan tergandeng dan membuktikan batas atas $M$ dari sifat positif definit.</p>
  <h4>Poin bahasan</h4><p>Urutan pengisian arus $I_1$ lalu $I_2$; kemunculan suku interaksi $\pm M I_1 I_2$; pelengkapan kuadrat untuk membuktikan $M^2 \le L_1 L_2$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi sistem dua kumparan $U(I_1, I_2)$ (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$U = \frac{1}{2}L_1 I_1^2 + \frac{1}{2}L_2 I_2^2 \pm M I_1 I_2$$ Pelengkapan kuadrat: $U = \frac{1}{2}\left(\sqrt{L_1}I_1 \pm \frac{M}{\sqrt{L_1}}I_2\right)^2 + \frac{1}{2}\left(L_2 - \frac{M^2}{L_1}\right)I_2^2 \ge 0$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L_1 = 4\text{ mH}$, $L_2 = 9\text{ mH}$, $M = 5\text{ mH}$, $I_1 = 2\text{ A}$, $I_2 = 1\text{ A}$ (bantu), hitung $U = 8 + 4{,}5 + 10 = 22{,}5\text{ mJ}$. Latihan: Hitung energi jika arah $I_2$ dibalik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem tiga kumparan atau lebih (yang memerlukan matriks positif semidefinit).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan bukti ketidaksamaan kopling $0 \le k \le 1$ yang diperkenalkan di Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi sistem tergandeng hanyalah penjumlahan $\frac{1}{2}L_1 I_1^2 + \frac{1}{2}L_2 I_2^2$ tanpa suku silang $\pm M I_1 I_2$.</p>
  </details>
  <details>
  <summary><h3>E. Gaya Magnetik dari Gradien Energi pada Sistem Berarus Tetap</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana energi magnetik menghasilkan gaya tarik pada celah udara inti magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan besar gaya magnetik pada celah udara atau inti yang dapat bergerak menggunakan prinsip kerja virtual.</p>
  <h4>Poin bahasan</h4><p>Hubungan gaya pada arus konstan $F_x = +(\partial U/\partial x)_I$ versus fluks konstan $F_x = -(\partial U/\partial x)_\Lambda$; aplikasi pada elektromagnet dan celah udara [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tarik magnetik $F$ (N); lebar celah udara $x$ (m); luas penampang kutub $A$ (m$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan magnetik pada permukaan kutub celah udara: $p_B = \frac{B^2}{2\mu_0}$, sehingga $F = \frac{B^2 A}{2\mu_0}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Celah udara kecil dengan luas $A = 10\text{ cm}^2$ dan $B = 0{,}8\text{ T}$ menghasilkan gaya tarik sekitar $255\text{ N}$. Latihan: Hitung kembali gaya apabila kerapatan fluks dinaikkan menjadi $1{,}2\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang aktuator elektromagnetik atau motor listrik penuh (cakupan Buku 47).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal getaran dengung 100/120 Hz (magnetostriksi dan gaya celah) pada laminasi transformator di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda negatif pada $\partial U/\partial x$ ketika arus dijaga konstan oleh sumber tegangan luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Transien Arus pada Rangkaian RL (Konstanta Waktu L/R)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji evolusi waktu arus dan tegangan pada rangkaian resistor-induktor ketika sakelar ditutup atau dibuka.</p>
  <details>
  <summary><h3>A. Persamaan Diferensial dan Tanggapan Naik Arus Rangkaian RL</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pertumbuhan arus dari nol menuju arus mantap $I_0 = \varepsilon/R$ saat dihubungkan ke sumber DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan solusi eksponensial $I(t)$ saat induktor dihubungkan seri dengan resistor dan sumber tegangan DC.</p>
  <h4>Poin bahasan</h4><p>Penerapan KVL: $\varepsilon - IR - L\,dI/dt = 0$; pemisahan variabel dengan kondisi awal $I(0) = 0$; perilaku asimtotik $t \to \infty$ [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu induktif $\tau_L = L/R$ (s); arus mantap $I_0 = \varepsilon/R$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I(t) = \frac{\varepsilon}{R}\left(1 - e^{-t/\tau_L}\right), \qquad v_L(t) = \varepsilon e^{-t/\tau_L}, \qquad \tau_L = \frac{L}{R}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\varepsilon = 12\text{ V}$, $R = 6\,\Omega$, $L = 3\text{ H}$, diperoleh $\tau_L = 0{,}5\text{ s}$ dan $I_0 = 2{,}0\text{ A}$; pada $t = 0{,}5\text{ s}$, $I \approx 1{,}26\text{ A}$ ($63{,}2\%$). Latihan: Hitung waktu yang diperlukan agar arus mencapai 99% dari $I_0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis sumber tegangan tangga DC ideal; tanggapan sinusoidal AC dibahas di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar eksperimen pengukuran $L$ via osiloskop pada Bab 5C dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap induktor mencapai arus mantap tepat pada $t = \tau_L$, padahal saat itu arus baru mencapai $63{,}2\%$.</p>
  </details>
  <details>
  <summary><h3>B. Tanggapan Peluruhan Arus Saat Sumber Dilepas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pelepasan energi magnetik induktor melalui resistor pembuang (discharge loop).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan profil arus $I(t)$ dan waktu peluruhan energi saat sumber dilepas dari loop RL tertutup.</p>
  <h4>Poin bahasan</h4><p>KVL tanpa sumber: $IR + L\,dI/dt = 0$; kondisi awal $I(0) = I_0$; penurunan energi $U(t) = U_0 e^{-2t/\tau_L}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus awal $I_0$ (A); konstanta waktu peluruhan energi $\tau_L/2$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I(t) = I_0 e^{-t/\tau_L}, \qquad v_L(t) = -I_0 R e^{-t/\tau_L}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor $L = 2\text{ H}$ berarus $I_0 = 5\text{ A}$ dilepaskan melalui $R = 10\,\Omega$ ($\tau_L = 0{,}2\text{ s}$); pada $t = 0{,}2\text{ s}$, arus turun ke $1{,}84\text{ A}$ ($36{,}8\%$). Latihan: Hitung fraksi energi tersisa pada $t = \tau_L$ (sekitar $13{,}5\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengandaikan sakelar ideal yang langsung mengalihkan jalur arus tanpa jeda rangkaian terbuka.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kenaikan arus pada Bab 8A dan menjadi dasar neraca daya pada Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konstanta waktu peluruhan energi ($L/2R$) dengan konstanta waktu arus ($L/R$).</p>
  </details>
  <details>
  <summary><h3>C. Lonjakan Tegangan (Inductive Kickback) dan Dioda Flyback</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya fisik saat arus induktor diputus mendadak serta cara mitigasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mekanisme munculnya tegangan balik sangat tinggi ketika sakelar membuka rangkaian RL secara cepat.</p>
  <h4>Poin bahasan</h4><p>Peningkatan resistansi efektif udara celah sakelar ($R_{\text{buka}} \gg R$); laju $|dI/dt|$ ekstrem; pembentukan busur api; prinsip pengalihan arus oleh dioda flyback/snubber [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lonjakan balik $v_{\text{kick}} = -L\,dI/dt$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika arus $I_0$ diputus dari $R$ ke $R_{\text{buka}}$, tegangan seketika pada induktor melompat menjadi $|v_L(0^+)| \approx I_0 R_{\text{buka}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kumparan $0{,}5\text{ H}$ berarus $2\text{ A}$ diputus dalam $0{,}1\text{ ms}$ memicu tegangan puncak sekitar $10\text{ kV}$. Latihan: Jelaskan bagaimana dioda paralel terbalik menjaga agar tegangan tidak melampaui $\sim 0{,}7\text{ V}$ selama peluruhan.</p>
  <h4>Batas Cakupan</h4><p>Perancangan sirkuit snubber RC/TVS daya tinggi secara rinci diserahkan ke disiplin elektronika daya (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke praktik keselamatan kerja laboratorium transformator dan catu daya pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memutus arus primer transformator atau kumparan solenoida besar tanpa jalur disipasi energi.</p>
  </details>
  <details>
  <summary><h3>D. Neraca Energi dan Daya pada Proses Transien RL</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis bahwa seluruh energi yang dikeluarkan sumber terbagi tepat menjadi energi magnetik dan panas Joule.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung energi total sumber, energi tersimpan di induktor, dan energi terdisipasi pada resistor selama proses pengisian.</p>
  <h4>Poin bahasan</h4><p>Integrasi daya sumber $\int_0^\infty \varepsilon I(t)\,dt$; integrasi panas Joule $\int_0^\infty I^2 R\,dt$; perbandingan terhadap $U_L = \frac{1}{2}LI_0^2$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi sumber $W_s$ (J); energi panas Joule $W_R$ (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{d}{dt}\left(\frac{1}{2}LI^2\right) = \varepsilon I - I^2 R$$ Selama peluruhan ($\varepsilon = 0$), $\int_0^\infty I^2 R\,dt = \frac{1}{2}LI_0^2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada peluruhan Bab 8B ($L = 2\text{ H}, I_0 = 5\text{ A}$), total energi yang berubah menjadi panas di resistor $10\,\Omega$ tepat $25\text{ J}$. Latihan: Buktikan melalui integrasi langsung bahwa $\int_0^\infty I_0^2 R e^{-2t/\tau_L}\,dt = \frac{1}{2}LI_0^2$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan radiasi elektromagnetik yang sangat kecil pada frekuensi transien rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh konkret penerapan Bab 7A pada dinamika waktu.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya 50% energi yang terdisipasi pada selang waktu pengisian hingga $t \to \infty$ (pada RL, $W_R$ terus meningkat selama arus mengalir mantap).</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian RL Multi-Resistor dan Reduksi Thevenin</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis transien RL ke jaringan DC dengan lebih dari satu resistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan konstanta waktu $\tau_L = L/R_{\text{Th}}$ untuk rangkaian orde satu yang memiliki satu induktor dan banyak resistor.</p>
  <h4>Poin bahasan</h4><p>Mencari resistansi ekivalen Thevenin $R_{\text{Th}}$ dilihat dari terminal induktor; menentukan arus mantap $I(\infty)$ dan kondisi awal $I(0^-)$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi Thevenin $R_{\text{Th}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk solusi umum orde satu: $I(t) = I(\infty) + [I(0) - I(\infty)]e^{-t/\tau_L}$ dengan $\tau_L = L/R_{\text{Th}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor $100\text{ mH}$ melihat dua resistor $20\,\Omega$ dan $30\,\Omega$ paralel ($R_{\text{Th}} = 12\,\Omega$), sehingga $\tau_L = 8{,}33\text{ ms}$. Latihan: Tentukan nilai $I(\infty)$ jika induktor dianggap hubung singkat (short circuit) pada kondisi DC mantap.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rangkaian orde satu dengan satu induktor ekivalen.</p>
  <h4>Keterkaitan</h4><p>Melatih teknik analisis rangkaian sebelum memasuki sistem orde dua LC dan RLC di Bab 17-18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan salah satu nilai resistor cabang alih-alih $R_{\text{Th}}$ yang dilihat langsung dari kedua kaki induktor.</p>
  </details>
  <details>
  <summary><h3>F. Interpretasi Skala Waktu dan Kondisi Mantap DC</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria praktis kapan sebuah induktor dianggap sebagai hubung singkat pada rangkaian arus searah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan aturan praktis $5\tau_L$ untuk menilai berakhirnya fase transien RL.</p>
  <h4>Poin bahasan</h4><p>Nilai $1 - e^{-n}$ untuk $n = 1, 2, 3, 4, 5$; sifat induktor sebagai rangkaian terbuka sesaat ($t = 0^+$ dari nol) dan hubung singkat mantap ($t \ge 5\tau_L$) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu penetapan (settling time) praktis $t_s \approx 5\tau_L$ (mencapai $99{,}3\%$ nilai akhir).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $t = 5\tau_L$, $e^{-5} \approx 0{,}00674$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gulungan primer trafo kecil dengan $L = 1{,}5\text{ H}$ dan $R = 30\,\Omega$ memiliki $\tau_L = 50\text{ ms}$, sehingga arus DC mencapai mantap setelah $\approx 0{,}25\text{ s}$. Latihan: Hitung waktu untuk mencapai 95% nilai akhir ($\approx 3\tau_L$).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila inti mengalami saturasi sehingga $L$ berubah tajam selama kenaikan arus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi dari pembahasan induktor berinti udara ke inti feromagnetik pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa arus DC mantap tinggi pada primer trafo dapat membakar lilitan karena tidak ada GGL induksi balik yang membatasinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Inti Feromagnetik, Kurva B-H, dan Saturasi Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perilaku fisik material magnetik lunak yang memungkinkan transformator kompak memiliki kopling tinggi sekaligus memicu non-linearitas.</p>
  <details>
  <summary><h3>A. Domain Magnetik dan Magnetisasi Material Feromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal-usul mikroskopis permeabilitas relatif tinggi pada besi, baja silikon, dan ferit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguraikan konsep domain magnetik dan pergeseran dinding domain saat medan luar $\mathbf{H}$ diberikan.</p>
  <h4>Poin bahasan</h4><p>Momen dipol atomik teratur; domain magnetik acak saat demagnetisasi; pertumbuhan domain searah medan luar dan rotasi momen magnetik; suhu Curie [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Magnetisasi $\mathbf{M}$ (A/m); hubungan $\mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M})$; suseptibilitas magnetik $\chi_m = \mathbf{M}/\mathbf{H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada daerah linier: $\mu_r = 1 + \chi_m$, dengan $\mu_r$ dapat mencapai $10^3 - 10^5$ untuk baja silikon dan paduan lunak [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan $\mu_r$ besi cor ($\sim 100 - 600$), baja silikon berorientasi butir ($\sim 2000 - 10000$), dan ferit MnZn ($\sim 1000 - 5000$). Latihan: Jelaskan mengapa baja silikon yang dipanaskan melampaui suhu Curie ($\sim 740^\circ\text{C}$) kehilangan sifat feromagnetiknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanisme interaksi pertukaran kuantum (exchange interaction) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisik untuk memahami kerugian histeresis pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap permeabilitas relatif adalah konstanta universal bahan yang bebas dari suhu dan riwayat magnetisasi.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Magnetisasi Awal dan Saturasi Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kerapatan fluks $B$ melandai pada nilai maksimum $B_{\text{sat}}$ meskipun $H$ terus dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membaca kurva $B-H$ dan mengidentifikasi daerah linier, lutut kurva (knee), dan saturasi.</p>
  <h4>Poin bahasan</h4><p>Bentuk sigmoid kurva magnetisasi awal; makna fisis saturasi (seluruh domain sejajar); konsekuensi turunnya $L_d$ secara drastis saat saturasi [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan fluks saturasi $B_{\text{sat}}$ (T), umumnya $1{,}5 - 2{,}0\text{ T}$ untuk baja silikon dan $0{,}3 - 0{,}5\text{ T}$ untuk ferit [S-7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di atas saturasi, $\partial M/\partial H \to 0$ sehingga kemiringan diferensial $\mu_d = dB/dH \to \mu_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jelaskan mengapa arus eksitasi transformator melonjak tajam dan menjadi tidak sinusoidal jika tegangan primer memaksa fluks melewati $B_{\text{sat}}$. Latihan: Bandingkan pilihan bahan antara baja silikon dan ferit untuk batas $B_{\max}$ pada 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan lembar data pabrik spesifik merek baja tertentu.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas fluks operasi transformator pada Bab 10 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tegangan dan ukuran inti transformator dapat diperkecil tanpa batas dengan hanya menaikkan rapat fluks $B$.</p>
  </details>
  <details>
  <summary><h3>C. Lingkaran Histeresis, Remanensi, dan Koersivitas</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter utama dari siklus magnetisasi bolak-balik pada material magnetik lunak versus keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan material magnetik lunak (untuk inti transformator) dan keras (untuk magnet permanen) dari luas lingkaran histeresisnya.</p>
  <h4>Poin bahasan</h4><p>Sifat memori magnetisasi; remanensi $B_r$; gaya koersif $H_c$; perbedaan bentuk loop sempit (lunak) vs lebar (keras) [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks remanen $B_r$ (nilai $B$ saat $H = 0$); koersivitas $H_c$ (besar $H$ balik agar $B = 0$, satuan A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi hilang per satuan volume per siklus magnetisasi penuh: $w_h = \oint \mathbf{H}\cdot d\mathbf{B}$ (sama dengan luas interior loop $B-H$, satuan J/m$^3$) [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah inti memiliki luas loop $B-H$ sebesar $250\text{ J/m}^3$ per siklus pada $f = 50\text{ Hz}$ dan volume $V = 10^{-3}\text{ m}^3$; rugi daya histeresis adalah $P_h = 250\times 50\times 10^{-3} = 12{,}5\text{ W}$. Latihan: Jelaskan mengapa $H_c$ rendah sangat diinginkan pada inti transformator.</p>
  <h4>Batas Cakupan</h4><p>Analisis empiris koefisien Steinmetz dibahas lebih rinci pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fenomena arus kejut awal (inrush current) saat transformator dinyalakan akibat remanensi inti.</p>
  <h4>Kesalahan umum</h4><p>Memilih material berkoersivitas tinggi untuk inti transformator karena mengira magnet kuat berarti induktansi bagus.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Rangkaian Magnetik dan Reluktansi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan analogi hukum Ohm untuk menganalisis fluks di dalam inti besi tertutup maupun bercelah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung fluks magnetik $\Phi_B$ pada inti feromagnetik sederhana menggunakan analogi reluktansi.</p>
  <h4>Poin bahasan</h4><p>Gaya gerak magnetik (MMF) $\mathcal{F} = NI$; reluktansi $\mathcal{R} = l/(\mu A)$; hukum Hopkinson $\mathcal{F} = \Phi_B \mathcal{R}$; efek celah udara pendek [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>MMF $\mathcal{F}$ (ampere-lilitan, A$\cdot$t); reluktansi $\mathcal{R}$ (A/Wb atau H$^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\Phi_B = \frac{NI}{\mathcal{R}_{\text{inti}} + \mathcal{R}_{\text{celah}}}, \qquad L = \frac{N^2}{\mathcal{R}_{\text{total}}}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inti besi $l_c = 0{,}4\text{ m}$, $\mu_r = 2000$ memiliki celah udara $l_g = 1\text{ mm}$; rasio reluktansi $\mathcal{R}_g/\mathcal{R}_c = (l_g \mu_r)/l_c = 5$, sehingga celah 1 mm mendominasi 83% reluktansi total. Latihan: Hitung pengaruhnya terhadap penurunan $L$.</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan sebagai pengantar fisika dasar; perancangan jaringan reluktansi transformator tiga kaki penuh adalah cakupan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Membantu memahami mengapa celah udara sengaja ditambahkan pada induktor DC agar tidak mudah saturasi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan reluktansi celah udara tipis karena ukurannya yang terlihat sangat kecil dibanding panjang inti.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Bahan Inti Berdasarkan Rentang Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat resistivitas listrik dan permeabilitas bahan dengan aplikasi frekuensi daya hingga frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih kelas bahan inti (baja silikon laminasi, amorf, atau ferit) sesuai rentang frekuensi operasi.</p>
  <h4>Poin bahasan</h4><p>Trade-off antara $B_{\text{sat}}$ dan resistivitas listrik $\rho$; keunggulan baja silikon di 50/60 Hz; dominasi ferit di atas puluhan hingga ratusan kHz [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistivitas listrik $\rho$ ($\Omega\cdot$m) yang menentukan besarnya hambatan terhadap arus eddy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin tinggi frekuensi $f$, kebutuhan resistivitas tinggi $\rho$ mendominasi demi menekan rugi arus eddy ($P_e \propto f^2 / \rho$) [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan baja silikon ($B_{\text{sat}} \approx 2{,}0\text{ T}$, $\rho \sim 5\times 10^{-7}\,\Omega\cdot\text{m}$) untuk trafo distribusi 50 Hz versus ferit MnZn ($B_{\text{sat}} \approx 0{,}4\text{ T}$, $\rho \sim 1\,\Omega\cdot\text{m}$) untuk SMPS 100 kHz. Latihan: Tentukan alasan tidak digunakannya besi padat untuk inti transformator 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses metalurgi sintering serbuk ferit secara detail.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks teknis bagi pembahasan rugi inti pada Bab 13 dan catu daya switching pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan inti baja silikon tebal 50 Hz pada rangkaian konverter berfrekuensi 50 kHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Prinsip Transformator Ideal dan Rasio Lilitan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model transformator ideal sebagai dua kumparan yang terkopling sempurna pada inti tanpa kerugian.</p>
  <details>
  <summary><h3>A. Konstruksi Fisik Dasar dan Asumsi Transformator Ideal</h3></summary>
  <p><strong>Catatan:</strong> Mendaftar empat asumsi idealisasi agar perilaku dasar transformator dapat diturunkan secara jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyebutkan empat asumsi model transformator ideal dan implikasi fisiknya masing-masing.</p>
  <h4>Poin bahasan</h4><p>Asumsi: (1) kopling sempurna ($k = 1$, tanpa fluks bocor), (2) resistansi lilitan nol ($R_p = R_s = 0$), (3) permeabilitas inti tak berhingga (arus magnetisasi nol), dan (4) tanpa kerugian inti (histeresis dan eddy nol) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Lilitan primer $N_p$, lilitan sekunder $N_s$; fluks bersama tunggal $\Phi_B(t)$ di dalam inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum Faraday pada masing-masing sisi: $v_p(t) = N_p\frac{d\Phi_B}{dt}$ dan $v_s(t) = N_s\frac{d\Phi_B}{dt}$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Identifikasi asumsi mana yang paling banyak dilanggar oleh transformator audio kecil berdaya 1 W dibanding trafo daya besar. Latihan: Jelaskan mengapa transformator tetap dapat memindahkan energi meskipun primer dan sekunder tidak terhubung kawat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain mekanis tangki, minyak isolasi, atau bushing transformator tegangan tinggi (cakupan Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik tolak sebelum relaksasi asumsi menjadi transformator non-ideal di Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi berpindah melalui aliran elektron menembus inti besi, bukan lewat medan magnetik bolak-balik.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rasio Tegangan dan Klasifikasi Step-Up / Step-Down</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan langsung antara perbandingan tegangan primer-sekunder dengan perbandingan jumlah lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung tegangan sekunder dan menentukan jenis transformator berdasarkan rasio lilitannya.</p>
  <h4>Poin bahasan</h4><p>Pembagian kedua persamaan hukum Faraday dengan $d\Phi_B/dt$ identik; definisi rasio lilitan $a = N_p/N_s$ atau $n = N_s/N_p$; klasifikasi step-up, step-down, dan 1:1 (isolasi) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan primer $V_p$ dan sekunder $V_s$ (V); rasio transformasi $a = N_p/N_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{V_s}{V_p} = \frac{N_s}{N_p}$$ Step-up jika $N_s > N_p$; step-down jika $N_s < N_p$; isolasi jika $N_s = N_p$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo step-down dengan $N_p = 1000$ dan $N_s = 50$ terhubung ke $V_p = 220\text{ V}_{\text{rms}}$ menghasilkan $V_s = 11\text{ V}_{\text{rms}}$. Latihan: Hitung $N_s$ yang dibutuhkan untuk menaikkan tegangan dari $12\text{ V}$ menjadi $240\text{ V}$ bila $N_p = 100$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada tegangan berubah-ubah terhadap waktu (AC), bukan tegangan DC mantap.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan rasio arus di Bab 11 dan pencocokan impedansi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur definisi $a = N_p/N_s$ dengan $n = N_s/N_p$ dalam satu perhitungan tanpa menuliskannya secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Transformator Tidak Bekerja pada Arus Searah (DC)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan konsekuensi fisik hukum Faraday ketika fluks magnetik bernilai konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan alasan fisis tidak munculnya tegangan sekunder pada kondisi arus primer DC mantap dan bahaya arus lebih pada primer.</p>
  <h4>Poin bahasan</h4><p>Pada DC mantap, $dI_p/dt = 0 \implies d\Phi_B/dt = 0 \implies V_s = 0$; hilangnya GGL balik membuat arus primer hanya dibatasi resistansi DC tembaga yang kecil [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>GGL balik primer $\varepsilon_p = -N_p\,d\Phi_B/dt$; resistansi DC belitan primer $R_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi mantap DC: $I_{p,\text{DC}} = V_{\text{DC}}/R_p$, berpotensi jauh melampaui arus nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Primer trafo 220 V AC dengan $R_p = 5\,\Omega$ jika dihubungkan ke aki 12 V DC akan menarik arus mantap $2{,}4\text{ A}$ tanpa menghasilkan keluaran DC di sekunder. Latihan: Jelaskan mengapa pulsa tegangan sesaat tetap muncul tepat ketika aki disambung dan dilepas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konverter DC-DC switching yang mencacah DC menjadi gelombang kotak AC terlebih dahulu (hanya disinggung di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8F (kondisi mantap DC induktor) dengan batas operasi transformator.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformator step-up bisa menaikkan tegangan baterai 1,5 V secara kontinu menjadi 12 V tanpa rangkaian osilator.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan Gaya Gerak Magnetik (MMF) dan Rasio Arus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana beban di sisi sekunder secara otomatis menarik arus yang sesuai di sisi primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rasio arus ideal $I_p/I_s = N_s/N_p$ baik dari keseimbangan MMF maupun kekekalan daya.</p>
  <h4>Poin bahasan</h4><p>Hukum Ampere pada inti $\mu \to \infty$ menuntut $N_p I_p - N_s I_s = 0$; hubungan berlawanan arah antara arus dan lilitan; verifikasi $V_p I_p = V_s I_s$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus primer $I_p$ (A); arus beban sekunder $I_s$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$N_p I_p = N_s I_s \implies \frac{I_s}{I_p} = \frac{N_p}{N_s} = \frac{V_p}{V_s}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada trafo 220 V / 11 V (rasio 20:1), beban sekunder menarik $I_s = 4{,}0\text{ A}$ sehingga arus primer adalah $I_p = 0{,}20\text{ A}$. Latihan: Buktikan bahwa jika sekunder terbuka ($I_s = 0$), arus primer ideal juga nol.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan arus magnetisasi kecil yang tetap diperlukan pada inti nyata ber-$\mu$ terhingga.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menurunkan transformasi impedansi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyangka transformator ideal mampu menaikkan tegangan sekaligus menaikkan arus.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan GGL RMS untuk Gelombang Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kerapatan fluks puncak di dalam inti dengan tegangan RMS, frekuensi, luas inti, dan jumlah lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung nilai kerapatan fluks maksimum $B_{\max}$ pada inti transformator yang bekerja dengan tegangan sinusoidal.</p>
  <h4>Poin bahasan</h4><p>Asumsi fluks $\Phi(t) = \Phi_{\max}\sin(\omega t)$; penurunan $v(t) = N\omega\Phi_{\max}\cos(\omega t)$; pembagian dengan $\sqrt{2}$ untuk nilai RMS; kemunculan faktor konstanta $4{,}44 = 2\pi/\sqrt{2}$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan efektif $V_{\text{rms}}$ (V); frekuensi $f$ (Hz); luas penampang efektif inti $A_c$ (m$^2$); fluks puncak $B_{\max}$ (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$V_{\text{rms}} = \frac{2\pi}{\sqrt{2}} f N B_{\max} A_c \approx 4{,}44\, f N B_{\max} A_c$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Primer 220 V, 50 Hz dengan $N_p = 800$ dan $A_c = 12\text{ cm}^2$ beroperasi pada $B_{\max} \approx 1{,}03\text{ T}$. Latihan: Apa yang terjadi pada $B_{\max}$ jika trafo 60 Hz tersebut dijalankan pada jaringan 50 Hz dengan tegangan sama?</p>
  <h4>Batas Cakupan</h4><p>Faktor $4{,}44$ hanya berlaku untuk gelombang sinus murni; gelombang kotak menggunakan faktor $4{,}0$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas saturasi Bab 9B dengan syarat tegangan dan frekuensi operasi transformator.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan puncak alih-alih $V_{\text{rms}}$ pada rumus $4{,}44\,f N B_{\max} A_c$.</p>
  </details>
  <details>
  <summary><h3>F. Polaritas Belitan, Center-Tap, dan Sekunder Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Memperluas skema transformator sederhana ke konfigurasi ber-sadapan tengah yang umum pada catu daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan tegangan keluaran pada transformator center-tap dan sekunder ganda yang dihubungkan seri atau paralel.</p>
  <h4>Poin bahasan</h4><p>Pembagian lilitan sekunder simetris; hubungan polaritas titik; prinsip tegangan diferensial terhadap tap tengah; kehati-hatian saat memparalelkan dua belitan sekunder [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Transformator center-tap (CT) memiliki satu terminal tengah yang membagi belitan sekunder menjadi dua bagian identik $N_s/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk trafo CT berlabel $12\text{ V} - 0 - 12\text{ V}$, tegangan antara kedua ujung luar adalah $24\text{ V}_{\text{rms}}$ dengan beda fasa $180^\circ$ relatif terhadap CT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung tegangan puncak pada masing-masing setengah belitan $12\text{ V}_{\text{rms}}$ (sekitar $17{,}0\text{ V}$). Latihan: Jelaskan bahaya hubung singkat bila dua belitan sekunder terpisah diparalelkan dengan polaritas titik terbalik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyearah dioda penuh atau filter kapasitor secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penerapan trafo pada catu daya linear di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran CT 12-0-12 V hanya berkapasitas tegangan maksimum 12 V antara dua terminal terluar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Transformator Ideal: Transformasi Daya dan Pengantar Arus Bolak-Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aliran daya, tegangan/arus efektif (RMS), dan perannya dalam transmisi energi jarak jauh tanpa memasuki analisis fasor AC penuh (milik Buku 46).</p>
  <details>
  <summary><h3>A. Kekekalan Daya Sesaat dan Daya Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesamaan daya listrik masukan dan keluaran pada transformator ideal setiap saat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan $P_{\text{in}}(t) = P_{\text{out}}(t)$ dan menjelaskan bahwa transformator tidak menciptakan energi baru.</p>
  <h4>Poin bahasan</h4><p>Perkalian $v_p(t)i_p(t)$ dan substitusi rasio lilitan; nilai rata-rata daya pada beban resistif $P = V_{\text{rms}} I_{\text{rms}}$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya aktif $P$ (W); daya semu $S = V_{\text{rms}} I_{\text{rms}}$ (volt-ampere, VA).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_p(t) = v_p(t)i_p(t) = \left(\frac{N_p}{N_s}v_s\right)\left(\frac{N_s}{N_p}i_s\right) = v_s(t)i_s(t) = P_s(t)$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban $10\,\Omega$ pada sisi sekunder $20\text{ V}_{\text{rms}}$ menyerap $40\text{ W}$. Jika $V_p = 200\text{ V}_{\text{rms}}$, maka $I_p = 0{,}20\text{ A}_{\text{rms}}$ dan $P_p = 40\text{ W}$. Latihan: Hitung resistansi ekivalen yang dilihat sumber primer ($1000\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas segitiga daya ($P, Q, S$) dan koreksi faktor daya yang merupakan materi AC lanjut (Buku 46 & Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10 ke efisiensi transformator di Bab 14 dan refleksi beban di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyebut transformator step-up sebagai 'penguat daya' (power amplifier); alat ini hanya mengubah rasio $V$ dan $I$.</p>
  </details>
  <details>
  <summary><h3>B. Transmisi Daya Jarak Jauh dan Reduksi Rugi Joule $I^2R$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis aplikasi ikonik transformator dalam menekan kerugian panas pada saluran transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung penghematan daya rugi transmisi ketika tegangan dinaikkan sebelum dikirim melalui kabel beresistansi $R_{\text{kabel}}$.</p>
  <h4>Poin bahasan</h4><p>Daya kirim tetap $P = VI$; rugi kabel $P_{\text{rugi}} = I^2 R_{\text{kabel}} = (P/V)^2 R_{\text{kabel}}$; penskalaan $1/V^2$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi total saluran pulang-pergi $R_{\text{kabel}}$ ($\Omega$); fraksi rugi transmisi $P_{\text{rugi}}/P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{\text{rugi}} = \left(\frac{P}{V}\right)^2 R_{\text{kabel}}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daya $100\text{ kW}$ dikirim lewat kabel $2\,\Omega$. Pada $V = 1\text{ kV}$, $I = 100\text{ A}$ sehingga rugi $20\text{ kW}$ (20%). Pada $V = 10\text{ kV}$, $I = 10\text{ A}$ sehingga rugi turun 100 kali menjadi hanya $200\text{ W}$ (0,2%). Latihan: Hitung tegangan minimum agar rugi di bawah 1%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rugi korona, isolasi menara SUTET, atau sistem transmisi tiga fasa (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menggambarkan alasan historis dominasi sistem AC bertransformator dalam jaringan kelistrikan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $V^2/R_{\text{kabel}}$ untuk rugi kabel dengan memasukkan tegangan sumber penuh, bukan jatuh tegangan di sepanjang kabel.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Beban Resistif dan Nilai RMS pada Transformator</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi penggunaan nilai efektif (RMS) dan nilai puncak pada persamaan daya AC sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi antara amplitudo puncak ($V_m, I_m$) dan nilai efektif ($V_{\text{rms}}, I_{\text{rms}}$) saat menghitung daya transformator.</p>
  <h4>Poin bahasan</h4><p>Definisi nilai RMS untuk gelombang sinus; hubungan $V_{\text{rms}} = V_m/\sqrt{2}$; pembacaan label tegangan transformator (mis. 220 V / 12 V selalu RMS) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan puncak $V_m$ (V); tegangan puncak-ke-puncak $V_{\text{pp}} = 2V_m$ (V); tegangan RMS $V_{\text{rms}}$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$V_{\text{rms}} = \frac{V_m}{\sqrt{2}}, \qquad P_{\text{rata}} = \frac{1}{2}V_m I_m = V_{\text{rms}} I_{\text{rms}}$$ (untuk beban resistif murni).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transformator berlabel sekunder $12\text{ V}$ memiliki tegangan puncak sekitar $17{,}0\text{ V}$ dan $V_{\text{pp}} \approx 33{,}9\text{ V}$. Latihan: Tentukan rating isolasi minimum kapasitor jika tegangan puncak tersebut disearahkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis fasor, reaktansi induktif $X_L = \omega L$, atau beda fasa beban RL/RC (seluruhnya milik Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 45 dengan pembahasan rangkaian AC penuh di Buku 46.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $V_{\text{rms}}$ dan $I_m$ bersama-sama ke dalam rumus daya atau menggandakan angka RMS dengan $\frac{1}{2}$.</p>
  </details>
  <details>
  <summary><h3>D. Rating Volt-Ampere (VA) versus Watt</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan pabrikan menilai kapasitas transformator dalam satuan VA alih-alih Watt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan batas arus/tegangan transformator (VA) dari daya aktif yang diserap beban reaktif (W).</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga bergantung pada $I^2$, rugi inti bergantung pada $V$ (fluks); sehingga pemanasan trafo dibatasi oleh produk $V_{\text{rms}} I_{\text{rms}}$ (VA) tanpa bergantung sudut fasa beban [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas semu $S_{\text{nom}} = V_{\text{nom}} I_{\text{nom}}$ (VA); faktor daya beban $\cos\phi$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{\text{maks}} = S_{\text{nom}} \cos\phi$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transformator 100 VA, sekunder 20 V mampu mengalirkan arus maksimum $5{,}0\text{ A}$. Jika terhubung ke beban dengan $\cos\phi = 0{,}8$, daya aktif maksimumnya adalah $80\text{ W}$. Latihan: Hitung arus sekunder jika beban hanya menarik $40\text{ W}$ dengan $\cos\phi = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan komprehensif faktor daya dan impedansi kompleks berada di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Membantu memahami batasan termal dalam perhitungan efisiensi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan beban 100 W berfaktor daya rendah ke transformator 100 VA sehingga memicu kelebihan arus.</p>
  </details>
  <details>
  <summary><h3>E. Transformator dengan Kopling Kurang Sempurna Sebagai Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana model ideal beralih ke model dua induktor tergandeng Bab 2 dan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghubungkan parameter fisik $L_p, L_s, M$ dengan rasio lilitan transformator.</p>
  <h4>Poin bahasan</h4><p>Hubungan $L_p \propto N_p^2$ dan $L_s \propto N_s^2$; sehingga $\sqrt{L_s/L_p} = N_s/N_p$; kondisi menuju transformator ideal ($L_p, L_s \to \infty$ dan $k \to 1$) [S-5], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi primer $L_p$, sekunder $L_s$, dan bersama $M = k\sqrt{L_p L_s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k = 1$: $\frac{V_s}{V_p} = \frac{M}{L_p} = \sqrt{\frac{L_s}{L_p}} = \frac{N_s}{N_p}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kumparan pada inti bersama memiliki $L_p = 4\text{ H}$ dan $L_s = 0{,}04\text{ H}$ dengan $k = 1$; rasio tegangan adalah $10:1$ (step-down). Latihan: Tunjukkan bahwa apabila $k = 0{,}95$, tegangan sekunder tanpa beban turun menjadi $0{,}95(N_s/N_p)V_p$.</p>
  <h4>Batas Cakupan</h4><p>Detail penuh rangkaian ekivalen transformator nyata dibahas langsung di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan teori induktansi bersama Bab 2 langsung ke model transformator nyata Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio tegangan sama dengan rasio $L_s/L_p$ alih-alih akar kuadratnya $\sqrt{L_s/L_p}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kerugian Tembaga, Fluks Bocor, dan Model Transformator Non-Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengendurkan asumsi ideal satu per satu untuk memodelkan fenomena fisik nyata di dalam belitan dan celah inti transformator.</p>
  <details>
  <summary><h3>A. Kerugian Tembaga ($I^2R$) pada Belitan Primer dan Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi disipasi panas ohmik akibat resistansi kawat tembaga finite.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rugi tembaga total pada primer dan sekunder sebagai fungsi arus beban.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan resistansi kawat pada panjang, luas penampang, dan suhu; rumus $P_{\text{Cu}} = I_p^2 R_p + I_s^2 R_s$; penskalaan kuadratik terhadap beban [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi belitan primer $R_p$ dan sekunder $R_s$ ($\Omega$); rugi tembaga total $P_{\text{Cu}}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{\text{Cu}} = I_p^2 R_p + I_s^2 R_s = I_s^2 \left(R_s + \left(\frac{N_s}{N_p}\right)^2 R_p\right) = I_s^2 R_{\text{eq},s}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah trafo 10:1 memiliki $R_p = 10\,\Omega$ dan $R_s = 0{,}15\,\Omega$. Saat $I_s = 2\text{ A}$ ($I_p = 0{,}2\text{ A}$), $P_{\text{Cu}} = 0{,}4 + 0{,}6 = 1{,}0\text{ W}$. Latihan: Hitung $P_{\text{Cu}}$ jika arus beban naik dua kali lipat menjadi $4\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peningkatan resistansi akibat efek kulit (skin effect) dan efek kedekatan pada frekuensi MHz.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu dari dua komponen utama kerugian dalam perhitungan efisiensi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi tembaga bernilai konstan walaupun arus beban sedang kecil atau tanpa beban.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Bocor (Leakage Flux) dan Induktansi Bocor</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagian fluks magnetik yang menutup jalurnya lewat udara alih-alih menembus lilitan pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan fluks bersama (mutual flux) dari fluks bocor dan memodelkan efeknya sebagai induktansi seri.</p>
  <h4>Poin bahasan</h4><p>Geometri jalur fluks bocor primer $\Phi_{\ell p}$ dan sekunder $\Phi_{\ell s}$; definisi induktansi bocor $L_{\ell p} = (1 - k)L_p$; penurunan tegangan saat berbeban [S-5], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks bocor $\Phi_{\ell}$ (Wb); induktansi bocor primer $L_{\ell p}$ dan sekunder $L_{\ell s}$ (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pasangan dengan $k$ mendekati 1: $L_{\ell p} = L_p - (N_p/N_s)M$ dan $L_{\ell s} = L_s - (N_s/N_p)M$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kumparan primer $L_p = 2\text{ H}$ dengan $k = 0{,}98$ memiliki induktansi bocor sekitar $L_{\ell p} \approx 40\text{ mH}$. Latihan: Jelaskan mengapa lilitan primer dan sekunder sering dililit berselang-seling (interleaved) untuk menekan fluks bocor.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran induktansi bocor penuh memakai metode rangkaian ekivalen AC tingkat lanjut diserahkan ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Memperjelas penyebab regulasi tegangan transformator memburuk pada beban arus tinggi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira inti besi yang memiliki $\mu_r$ tinggi sepenuhnya menghilangkan fluks bocor hingga persis nol.</p>
  </details>
  <details>
  <summary><h3>C. Arus Magnetisasi ($I_m$) dan Cabang Inti ($R_c, L_m$)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kebutuhan arus kecil pada primer meskipun sekunder dalam keadaan terbuka (tanpa beban).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan kedua komponen arus tanpa beban ($I_0$): arus magnetisasi $I_m$ dan arus rugi inti $I_c$.</p>
  <h4>Poin bahasan</h4><p>Batas permeabilitas inti terhingga; arus $I_m$ pembangun fluks bersama; arus $I_c$ penyuplai panas histeresis dan eddy; pemodelan cabang paralel $R_c \parallel L_m$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus tanpa beban $I_0$ (A); induktansi magnetisasi $L_m$ (H); resistansi ekuivalen rugi inti $R_c$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model paralel primer pada keadaan tanpa beban: $P_0 \approx V_p^2 / R_c$ dan besar arus $I_0 = \sqrt{I_c^2 + I_m^2}$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 220 V tanpa beban menyerap daya $P_0 = 2{,}2\text{ W}$ dengan $I_0 = 0{,}05\text{ A}$; diperoleh $R_c = 22\text{ k}\Omega$, $I_c = 0{,}01\text{ A}$, dan $I_m \approx 0{,}049\text{ A}$. Latihan: Hitung perkiraan nilai $L_m$ pada 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan harmonisa ke-3 akibat non-linearitas kurva $B-H$ pada arus magnetisasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan model ekivalen lengkap sebelum diuji lewat uji hubung buka dan hubung singkat di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira trafo tanpa beban sama sekali tidak mengonsumsi daya listrik dari jala-jala.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Ekivalen Steinmetz (T-Model) dan Penyederhanaan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan resistansi belitan, induktansi bocor, cabang inti, dan inti ideal dalam satu diagram model fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggambar rangkaian ekivalen transformator nyata dan mereferensikan parameter sekunder ke sisi primer.</p>
  <h4>Poin bahasan</h4><p>Letak $R_p, L_{\ell p}$ di primer, cabang shunt $R_c \parallel L_m$ di tengah, trafo ideal $N_p:N_s$, serta $R_s, L_{\ell s}$ di sekunder; aproksimasi pemindahan cabang shunt ke depan (kantilever) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter sekunder tereferensi ke primer: $R_s' = (N_p/N_s)^2 R_s$ dan $L_{\ell s}' = (N_p/N_s)^2 L_{\ell s}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$R_{\text{eq},p} = R_p + \left(\frac{N_p}{N_s}\right)^2 R_s, \qquad L_{\text{eq},p} = L_{\ell p} + \left(\frac{N_p}{N_s}\right)^2 L_{\ell s}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 20:1 ($a = 20$) dengan $R_p = 8\,\Omega$ dan $R_s = 0{,}02\,\Omega$ memiliki $R_s' = 400(0{,}02) = 8\,\Omega$, sehingga $R_{\text{eq},p} = 16\,\Omega$. Latihan: Hitung $R_{\text{eq},s}$ tereferensi ke sisi sekunder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kapasitansi parasit antar-belitan untuk respon frekuensi RF.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan model-T induktor tergandeng Bab 6E untuk kasus transformator daya nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $R_s$ dengan $N_p/N_s$ saja, bukan kuadratnya $(N_p/N_s)^2$.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Termal dan Batas Kenaikan Suhu Belitan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana seluruh rugi daya akhirnya keluar sebagai panas yang dibatasi kelas isolasi email kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghubungkan total rugi daya dengan kenaikan suhu mantap transformator melalui konsep resistansi termal.</p>
  <h4>Poin bahasan</h4><p>Konversi rugi $P_{\text{Cu}} + P_{\text{inti}}$ menjadi panas; peningkatan resistansi tembaga $\alpha_{\text{Cu}} \approx 0{,}00393\text{ K}^{-1}$; kelas isolasi termal (A, B, F, H) sebagai batas suhu [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi termal $R_{\theta}$ (K/W); koefisien suhu resistansi tembaga $\alpha_{\text{Cu}}$ ($^\circ\text{C}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$R(T) = R(T_0)[1 + \alpha_{\text{Cu}}(T - T_0)], \qquad \Delta T = P_{\text{rugi}} R_{\theta}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika resistansi kawat $10\,\Omega$ pada $20^\circ\text{C}$ memanas menjadi $80^\circ\text{C}$ ($\Delta T = 60^\circ\text{C}$), resistansi naik menjadi $12{,}36\,\Omega$ (kenaikan rugi tembaga +23,6%). Latihan: Hitung suhu operasi akhir bila $P_{\text{rugi}} = 5\text{ W}$, $R_\theta = 8\text{ K/W}$, dan $T_{\text{ruang}} = 25^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis termal nol-dimensi sederhana; tidak mencakup desain sirip radiator atau pendinginan minyak (Bidang 02/04).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aspek keselamatan panas dan pengamanan sekring termal di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi tembaga pada beban penuh hanya menggunakan resistansi kawat suhu kamar tanpa memperhitungkan pemanasan.</p>
  </details>
  <details>
  <summary><h3>F. Umpan Balik Positif antara Panas dan Rugi Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kestabilan termal versus risiko kerusakan isolasi akibat kenaikan resistansi seiring suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi kondisi titik kerja termal aman pada transformator berbeban kontinu.</p>
  <h4>Poin bahasan</h4><p>Peningkatan $I^2R$ menaikkan $T$, menaikkan $R$, dan kembali menaikkan $I^2R$ pada arus konstan; kebutuhan pendinginan konveksi yang memadai [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pembuangan kalor pendinginan $P_{\text{dingin}} = (T - T_a)/R_\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi setimbang tercapai saat $P_{\text{rugi}}(T) = P_{\text{dingin}}(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diskusikan mengapa transformator yang ditempatkan di dalam kotak tertutup rapat tanpa ventilasi mengalami kenaikan $R_\theta$ drastis sehingga dapat merusak lapisan email. Latihan: Rancang perkiraan kenaikan daya disipasi maksimum jika $R_\theta$ diturunkan dari $10$ ke $6\text{ K/W}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika fluida komputasional (CFD).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar kehati-hatian termal saat eksperimen Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menguji beban penuh kontinu di luar kotak lalu berasumsi suhu dalam wadah tertutup akan sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kerugian Inti: Histeresis, Arus Eddy, dan Model Steinmetz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik hilangnya energi di dalam inti feromagnetik serta metode mitigasi rekayasa dasarnya seperti laminasi dan pemilihan ferit.</p>
  <details>
  <summary><h3>A. Mekanisme Rugi Histeresis dan Hukum Empiris Steinmetz</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pergeseran dinding domain magnetik terhadap rugi daya yang sebanding dengan frekuensi $f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung dan memprediksi perubahan rugi histeresis menggunakan persamaan Steinmetz.</p>
  <h4>Poin bahasan</h4><p>Energi per siklus sebanding luas loop $B-H$; hukum empiris Charles Proteus Steinmetz (1892); rentang eksponen Steinmetz $n \approx 1{,}6 - 2{,}0$ (bergantung bahan) [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi daya histeresis $P_h$ (W); konstanta bahan $k_h$; volume inti $V$ (m$^3$); frekuensi $f$ (Hz); kerapatan fluks puncak $B_{\max}$ (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_h = k_h V f B_{\max}^{\,n}$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $P_h = 8\text{ W}$ pada $50\text{ Hz}$ dan $B_{\max} = 1{,}0\text{ T}$, hitung nilai barunya bila $f$ dinaikkan menjadi $60\text{ Hz}$ ($9{,}6\text{ W}$) atau $B_{\max}$ dinaikkan menjadi $1{,}2\text{ T}$ dengan $n = 1{,}6$ ($10{,}7\text{ W}$). Latihan: Bandingkan dampak relatif menaikkan $f$ vs $B_{\max}$ sebesar 20%.</p>
  <h4>Batas Cakupan</h4><p>Rumus klasik Steinmetz hanya akurat untuk eksitasi fluks sinusoidal murni [S-7].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti definisi loop histeresis pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi histeresis bergantung pada arus beban sekunder, padahal $B_{\max}$ ditentukan terutama oleh tegangan dan frekuensi primer.</p>
  </details>
  <details>
  <summary><h3>B. Arus Eddy (Arus Pusar) dan Ketergantungan Kuadratik terhadap Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya arus listrik sirkulasi di dalam inti logam konduktif akibat hukum Faraday.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan ketergantungan rugi arus eddy $P_e \propto t^2 f^2 B_{\max}^2 / \rho$ pada pelat inti tipis.</p>
  <h4>Poin bahasan</h4><p>GGL terinduksi di dalam penampang inti logam; arus melingkar tegak lurus arah fluks; disipasi Joule lokal; peran ketebalan laminasi $t$ dan resistivitas $\rho$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan lembaran laminasi $t$ (m); resistivitas bahan inti $\rho$ ($\Omega\cdot$m); rugi arus eddy $P_e$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lembaran tipis dengan ketebalan $t$ jauh di bawah kedalaman kulit: $$P_e = \frac{\pi^2}{6\rho} V t^2 f^2 B_{\max}^2$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ketebalan pelat inti dipotong menjadi setengahnya ($t/2$), rugi arus eddy turun menjadi seperempat ($25\%$) dari nilai semula. Latihan: Hitung faktor kenaikan $P_e$ saat frekuensi digandakan dari $50\text{ Hz}$ ke $100\text{ Hz}$ dengan $B_{\max}$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Persamaan klasik tidak berlaku ketika $t$ melebihi kedalaman penetrasi kulit (skin depth) pada frekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi langsung dari hukum Faraday (Buku 44) di dalam material konduktif masif.</p>
  <h4>Kesalahan umum</h4><p>Mengira memotong inti secara sejajar jalur fluks sama efeknya dengan memotong tegak lurus jalur arus eddy.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Laminasi, Faktor Tumpukan (Stacking Factor), dan Ferit</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi pemutusan jalur arus eddy pada frekuensi rendah (50/60 Hz) dan frekuensi tinggi (kHz-MHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan fungsi lapisan isolasi antar-lembaran laminasi serta menghitung luas penampang efektif inti.</p>
  <h4>Poin bahasan</h4><p>Lapisan pernis/oksida tipis antar-pelat baja silikon (tebal umumnya $0{,}35 - 0{,}5\text{ mm}$ di 50 Hz); faktor tumpukan $k_{\text{stack}} \approx 0{,}90 - 0{,}97$; penggunaan ferit keramik beresistivitas tinggi di atas 100 kHz [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor tumpukan $k_{\text{stack}} = A_{\text{eff}}/A_{\text{geometris}}$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$A_{\text{eff}} = k_{\text{stack}} \cdot A_{\text{geometris}}$$ (digunakan pada persamaan $4{,}44\,f N B_{\max} A_{\text{eff}}$ di Bab 10E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inti berlaminasi berukuran fisik $3\text{ cm}\times 4\text{ cm}$ ($12\text{ cm}^2$) dengan $k_{\text{stack}} = 0{,}92$ hanya memiliki luas besi efektif $11{,}04\text{ cm}^2$. Latihan: Jelaskan bahaya mengikir atau mengelas sisi tumpukan laminasi hingga lapisan isolasi terhubung singkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi baja amorf atau nanokristalin secara mendalam di luar konsep dasar penekanan rugi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel perbandingan bahan inti di Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Memakai luas dimensi luar tumpukan tanpa koreksi $k_{\text{stack}}$ sehingga meremehkan kerapatan fluks puncak aktual.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Ekstra (Excess Loss) dan Pemisahan Rugi Eksperimental</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan komponen rugi ketiga serta metode dua frekuensi untuk memisahkan $P_h$ dari $P_e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memisahkan rugi histeresis dan rugi arus eddy dari data uji tanpa beban pada dua frekuensi berbeda.</p>
  <h4>Poin bahasan</h4><p>Penulisan total rugi inti per siklus $P_{\text{inti}}/f = A + Bf$ (dengan $A$ komponen histeresis, $B$ komponen eddy); keberadaan rugi ekstra (anomalous loss) akibat gerak dinding domain cepat [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi inti total $P_{\text{inti}} = P_h + P_e + P_{\text{exc}}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi klasik dua komponen: $\frac{P_{\text{inti}}}{f} = c_h + c_e f$, membentuk garis lurus bila $P_{\text{inti}}/f$ diplot terhadap $f$ pada $B_{\max}$ konstan [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $B_{\max}$ konstan, uji pada $50\text{ Hz}$ memberi $P_{\text{inti}} = 10\text{ W}$ ($0{,}20\text{ W/Hz}$) dan pada $100\text{ Hz}$ memberi $28\text{ W}$ ($0{,}28\text{ W/Hz}$). Dari kemiringan diperoleh $c_e = 0{,}0016$, sehingga di $50\text{ Hz}$: $P_h = 6\text{ W}$ dan $P_e = 4\text{ W}$. Latihan: Hitung rugi total prediksi pada $60\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Bertotti untuk rugi ekstra ($\propto f^{1{,}5}$).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke prosedur uji tanpa beban di Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan frekuensi uji tanpa menyesuaikan tegangan agar $B_{\max}$ (rasio $V/f$) tetap konstan.</p>
  </details>
  <details>
  <summary><h3>E. Dengung Transformator (Magnetostriksi) dan Efek Mekanis Inti</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena bunyi dengung 100 Hz (pada jala-jala 50 Hz) dari sudut pandang fisika inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan alasan frekuensi bunyi dengung transformator bernilai dua kali frekuensi listrik masukan ($2f$).</p>
  <h4>Poin bahasan</h4><p>Perubahan kecil panjang domain feromagnetik (magnetostriksi) yang bergantung pada $B^2$; dalam satu siklus sinus arus, $|B|$ mencapai puncak dua kali sehingga frekuensi getaran adalah $2f$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan magnetostriksi $\Delta l/l$ (biasanya orde $10^{-6} - 10^{-5}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi getaran dasar: $f_{\text{dengung}} = 2f$ (100 Hz untuk listrik 50 Hz; 120 Hz untuk listrik 60 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jelaskan mengapa bunyi dengung mengeras bila baut penjepit laminasi kendur (gaya tarik celah Bab 7E ikut berosilasi pada $2f$). Latihan: Hitung frekuensi dengung pada jaringan pesawat terbang $400\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa akustik ruang gardu induk.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya magnetik celah udara (Bab 7E) dengan fenomena nyata di sekitar transformator.</p>
  <h4>Kesalahan umum</h4><p>Menyangka frekuensi dengung utama trafo berdaya 50 Hz adalah 50 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Efisiensi Transformator, Regulasi Tegangan, dan Pengujian Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kinerja transformator nyata melalui perhitungan efisiensi, syarat efisiensi maksimum, regulasi tegangan, serta dua pengujian standar.</p>
  <details>
  <summary><h3>A. Definisi Efisiensi dan Ketergantungannya pada Beban</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan efisiensi $\eta$ sebagai rasio daya keluaran aktif terhadap daya masukan aktif total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung efisiensi transformator dari daya keluaran, rugi inti tetap, dan rugi tembaga variabel.</p>
  <h4>Poin bahasan</h4><p>Penggunaan definisi $\eta = P_{\text{out}}/P_{\text{in}} = P_{\text{out}}/(P_{\text{out}} + P_{\text{inti}} + P_{\text{Cu}})$; variasi efisiensi terhadap fraksi beban $x$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi $\eta$ (persen atau fraksi 0-1); fraksi beban $x = S_{\text{beban}}/S_{\text{nom}}$; rugi tembaga beban penuh $P_{\text{Cu,fl}}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\eta(x) = \frac{x S_{\text{nom}} \cos\phi}{x S_{\text{nom}} \cos\phi + P_{\text{inti}} + x^2 P_{\text{Cu,fl}}}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transformator $10\text{ kVA}$ dengan $P_{\text{inti}} = 80\text{ W}$ dan $P_{\text{Cu,fl}} = 120\text{ W}$ pada beban penuh ($x = 1, \cos\phi = 1$) memiliki $\eta = 10000/10200 \approx 98{,}04\%$. Latihan: Hitung efisiensi pada setengah beban ($x = 0{,}5$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar efisiensi distribusi energi nasional tertentu (seperti IEC/SPLN).</p>
  <h4>Keterkaitan</h4><p>Menyatukan rugi tembaga (Bab 12A) dan rugi inti (Bab 13) menjadi satu metrik kinerja.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\eta = (P_{\text{in}} - P_{\text{rugi}})/P_{\text{out}}$ dengan membagi oleh $P_{\text{out}}$, bukan $P_{\text{in}}$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Efisiensi Maksimum pada Transformator</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kalkulus bahwa efisiensi memuncak tepat saat rugi tetap sama dengan rugi variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan kondisi beban $x_{\text{opt}}$ agar transformator beroperasi pada efisiensi tertingginya.</p>
  <h4>Poin bahasan</h4><p>Turunan pertama $d\eta/dx = 0$; pembuktian bahwa $P_{\text{inti}} = x^2 P_{\text{Cu,fl}}$; implikasi perancangan trafo distribusi (sering dioptimalkan di beban 50-75%) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi beban optimum $x_{\text{opt}} = \sqrt{P_{\text{inti}}/P_{\text{Cu,fl}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{d\eta}{dx} = 0 \implies P_{\text{inti}} = P_{\text{Cu}}(x_{\text{opt}}) \implies x_{\text{opt}} = \sqrt{\frac{P_{\text{inti}}}{P_{\text{Cu,fl}}}}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada transformator Bab 14A ($P_{\text{inti}} = 80\text{ W}$, $P_{\text{Cu,fl}} = 120\text{ W}$), efisiensi maksimum tercapai pada $x_{\text{opt}} = \sqrt{80/120} \approx 0{,}816$ (81,6% beban penuh), dengan $\eta_{\max} \approx 98{,}08\%$. Latihan: Tentukan nilai $P_{\text{inti}}$ agar puncak efisiensi terjadi tepat pada 50% beban penuh.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan efisiensi sepanjang hari (all-day efficiency) untuk pola beban harian diserahkan ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh penerapan optimasi kalkulus dasar dalam evaluasi kinerja fisika terapan.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi maksimum selalu terjadi pada beban 100% penuh.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Tanpa Beban (Open-Circuit Test)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan prosedur laboratorium untuk mengukur rugi inti dan parameter cabang magnetisasi secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang skema uji tanpa beban serta mengekstraksi nilai $P_{\text{inti}}, R_c$, dan $L_m$.</p>
  <h4>Poin bahasan</h4><p>Sisi tegangan tinggi dibuka, tegangan nominal dipasang di sisi tegangan rendah (untuk keamanan); arus $I_0$ kecil sehingga $I_0^2 R$ sangat kecil dan $P_{\text{ukur}} \approx P_{\text{inti}}$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan uji $V_0$, arus tanpa beban $I_0$, daya aktif masukan $P_0$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$R_c = \frac{V_0^2}{P_0}, \qquad I_c = \frac{P_0}{V_0}, \qquad I_m = \sqrt{I_0^2 - I_c^2}, \qquad X_m = \frac{V_0}{I_m}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji sisi 12 V memberi $V_0 = 12\text{ V}$, $I_0 = 0{,}25\text{ A}$, $P_0 = 1{,}2\text{ W}$. Diperoleh $R_c = 120\,\Omega$, $I_c = 0{,}10\text{ A}$, $I_m \approx 0{,}229\text{ A}$. Latihan: Jelaskan mengapa sisi tegangan tinggi dibiarkan terbuka (dan harus diisolasi aman selama uji).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pengujian tegangan rendah pendidikan/laboratorium; protokol uji tegangan tinggi industri mengikuti IEEE/IEC (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekstraksi parameter model Bab 12C dan pemisahan rugi inti Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan wattmeter tanpa memperhatikan rentang arus kecil sehingga kesalahan pembacaan menjadi besar.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Hubung Singkat (Short-Circuit Test)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara mengukur rugi tembaga beban penuh dan impedansi ekivalen seri tanpa beban daya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan prosedur uji hubung singkat bertegangan rendah untuk menentukan $P_{\text{Cu,fl}}$ dan $R_{\text{eq}}$.</p>
  <h4>Poin bahasan</h4><p>Sisi tegangan rendah dihubung singkat dengan penghantar tebal; tegangan sangat kecil (biasanya 3-10% nominal) dinaikkan di sisi tegangan tinggi hingga arus mencapai $I_{\text{nom}}$; rugi inti dapat diabaikan karena $V_{\text{sc}}$ kecil [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan hubung singkat $V_{\text{sc}}$ (V); arus $I_{\text{sc}} = I_{\text{nom}}$ (A); daya terukur $P_{\text{sc}}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$R_{\text{eq},p} = \frac{P_{\text{sc}}}{I_{\text{sc}}^2}, \qquad Z_{\text{eq},p} = \frac{V_{\text{sc}}}{I_{\text{sc}}}, \qquad X_{\text{eq},p} = \sqrt{Z_{\text{eq},p}^2 - R_{\text{eq},p}^2}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji sisi primer trafo $I_{p,\text{nom}} = 2\text{ A}$ menghasilkan $V_{\text{sc}} = 12\text{ V}$ dan $P_{\text{sc}} = 16\text{ W}$; diperoleh $R_{\text{eq},p} = 4\,\Omega$, $Z_{\text{eq},p} = 6\,\Omega$, dan $X_{\text{eq},p} \approx 4{,}47\,\Omega$. Latihan: Hitung persentase tegangan impedansi bila $V_{p,\text{nom}} = 220\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh memberikan tegangan nominal penuh saat sekunder dihubung singkat.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data eksperimental langsung untuk Bab 14A dan studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang tegangan 220 V ke primer ketika sekunder dihubung singkat, yang mengakibatkan arus hubung singkat merusak kumparan.</p>
  </details>
  <details>
  <summary><h3>E. Regulasi Tegangan (Voltage Regulation)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa stabil tegangan keluaran sekunder antara keadaan tanpa beban dan beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung persentase regulasi tegangan pada beban resistif sederhana.</p>
  <h4>Poin bahasan</h4><p>Penurunan tegangan akibat $R_{\text{eq}}$ dan $X_{\text{eq}}$; definisi persentase regulasi tegangan $VR$; nilai ideal $VR = 0\%$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sekunder tanpa beban $V_{s,\text{nl}}$ (V); tegangan sekunder beban penuh $V_{s,\text{fl}}$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$VR = \frac{V_{s,\text{nl}} - V_{s,\text{fl}}}{V_{s,\text{fl}}} \times 100\%$$ (sejumlah referensi menormalisasi terhadap $V_{s,\text{nl}}$, sehingga penyebut harus dinyatakan jelas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo berlabel 12 V memiliki $V_{s,\text{nl}} = 13{,}2\text{ V}$ dan saat dibebani penuh turun menjadi $V_{s,\text{fl}} = 12{,}0\text{ V}$; diperoleh $VR = 10\%$. Latihan: Jelaskan mengapa trafo kecil (mis. 5 VA) memiliki $VR$ jauh lebih besar daripada trafo distribusi besar.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh beban kapasitif (regulasi negatif) dijelaskan mendalam melalui diagram fasor di Buku 46 / Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi pemilihan tegangan sekunder trafo catu daya linear di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka $VR$ antar-sumber tanpa memeriksa apakah penyebutnya $V_{s,\text{fl}}$ atau $V_{s,\text{nl}}$.</p>
  </details>
  <details>
  <summary><h3>F. Skala Ukuran, Daya, dan Hukum Penskalaan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dari sudut pandang fisika mengapa transformator raksasa dapat mencapai efisiensi di atas 99% sementara trafo mini hanya 70-85%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan argumen dimensi geometris terkait kenaikan efisiensi terhadap ukuran transformator.</p>
  <h4>Poin bahasan</h4><p>Jika dimensi linier diperbesar faktor $s$: luas penampang $A \propto s^2$, volume $V \propto s^3$, daya $S \propto V_I \propto s^4$, sedangkan rugi inti $\propto s^3$ dan rugi tembaga $\propto s^3$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor penskalaan dimensi linier $s > 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio rugi terhadap kapasitas daya: $\frac{P_{\text{rugi}}}{S} \propto \frac{s^3}{s^4} = s^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbesar skala transformator dua kali lipat secara geometris dapat melipatgandakan kapasitas daya hingga sekitar 16 kali sementara rasio rugi daya menurun separuhnya. Latihan: Jelaskan batas pendinginan karena luas permukaan pembuangan kalor hanya tumbuh sebagai $s^2$.</p>
  <h4>Batas Cakupan</h4><p>Analisis dimensional orde pertama dengan $B_{\max}$ dan rapat arus $J$ tetap.</p>
  <h4>Keterkaitan</h4><p>Menyajikan penutup teoretis menarik untuk analisis kinerja fisik transformator.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformator kecil dan besar memiliki angka efisiensi identik karena memakai prinsip fisika yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pencocokan Impedansi (Impedance Matching) Berbasis Transformator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kemampuan unik transformator ideal untuk mengubah nilai resistansi/impedansi beban agar sumber dapat mentransfer daya maksimum.</p>
  <details>
  <summary><h3>A. Teorema Transfer Daya Maksimum dan Kebutuhan Pencocokan</h3></summary>
  <p><strong>Catatan:</strong> Mengulas singkat syarat $R_L = R_s$ untuk memaksimalkan daya ke beban dari sumber beresistansi dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan kondisi $R_L = R_s$ dan menghitung efisiensi transfer daya pada kondisi tersebut.</p>
  <h4>Poin bahasan</h4><p>Daya beban $P_L = V_s^2 R_L / (R_s + R_L)^2$; turunan $dP_L/dR_L = 0$; trade-off efisiensi 50% vs daya maksimum [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi internal sumber $R_s$ ($\Omega$); resistansi beban aktual $R_L$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{L,\max} = \frac{V_s^2}{4 R_s}\text{ tercapai saat } R_L = R_s$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat audio memiliki $R_s = 800\,\Omega$ dan dihubungkan langsung ke speaker $R_L = 8\,\Omega$ dengan $V_s = 20\text{ V}$; daya ke speaker hanya $4{,}9\text{ mW}$. Latihan: Hitung daya maksimum teoritis apabila beban idealnya bernilai $800\,\Omega$ ($125\text{ mW}$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada kasus beban resistif; beban reaktif kompleks menggunakan konjugat kompleks di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi kuat mengapa transformator pencocok impedansi dibutuhkan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pencocokan daya maksimum pada jaringan distribusi PLN (di mana tujuan utamanya adalah efisiensi tinggi, bukan daya maksimum 50%).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Impedansi Tercermin (Reflected Load)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana beban di sisi sekunder tampak diperbesar atau diperkecil oleh kuadrat rasio lilitan di sisi primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung resistansi/impedansi tercemin $Z_p$ dari beban $Z_s$ di sisi sekunder.</p>
  <h4>Poin bahasan</h4><p>Substitusi $V_p = (N_p/N_s)V_s$ dan $I_p = (N_s/N_p)I_s$ ke dalam definisi $Z_p = V_p/I_p$; munculnya faktor $(N_p/N_s)^2$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi primer terpantul $Z_p$ ($\Omega$); impedansi beban sekunder $Z_s$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Z_p = \frac{V_p}{I_p} = \left(\frac{N_p}{N_s}\right)^2 \frac{V_s}{I_s} = \left(\frac{N_p}{N_s}\right)^2 Z_s$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lanjutan contoh 15A, speaker $8\,\Omega$ dipasang melalui trafo $N_p:N_s = 10:1$ sehingga tampak oleh penguat sebagai $Z_p = 10^2 \times 8 = 800\,\Omega$ dan daya melonjak dari $4{,}9\text{ mW}$ menjadi $125\text{ mW}$. Latihan: Tentukan rasio lilitan agar beban $4\,\Omega$ terlihat sebagai $64\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Model ideal tidak membatasi lebar pita frekuensi (bandwidth) pencocokan.</p>
  <h4>Keterkaitan</h4><p>Mempergunakan kembali formula refleksi resistansi yang dipakai pada Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio lilitan linier $N_p/N_s$ tanpa dikuadratkan saat memantulkan impedansi.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Pencocokan pada Sistem Audio Tabung dan Mikrofon</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan pemakaian historis dan praktis transformator output audio serta trafo jalur 70 V / 100 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang rasio lilitan transformator pencocok untuk pasangan penguat-pengeras suara atau mikrofon-mixer.</p>
  <h4>Poin bahasan</h4><p>Penguat tabung berimpedansi tinggi (kiloohm) ke speaker $4-8\,\Omega$; sistem audio distribusi publik jarak jauh (70 V / 100 V line) untuk menekan rugi kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi sumber audio $Z_{\text{amp}}$ dan beban speaker $Z_{\text{spk}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{N_p}{N_s} = \sqrt{\frac{Z_{\text{amp}}}{Z_{\text{spk}}}}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat tabung memerlukan beban optimal $3200\,\Omega$ dan akan dihubungkan ke speaker $8\,\Omega$; rasio lilitannya adalah $\sqrt{3200/8} = 20:1$. Latihan: Tentukan rasio lilitan jika speaker yang digunakan memiliki impedansi $16\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan inti tanpa saturasi DC untuk penguat single-ended Kelas A.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pencocokan impedansi Bab 15B dalam skenario nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu transformator audio cocok bekerja sama baiknya dari 5 Hz hingga 5 MHz tanpa batas respon frekuensi.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Pencocokan Impedansi Frekuensi Radio (RF)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran transformator broadband inti ferit/toroida dalam menyesuaikan saluran $50\,\Omega$ ke antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rasio lilitan dasar untuk transformator balun/unun 4:1 dan 9:1 pada sistem komunikasi radio.</p>
  <h4>Poin bahasan</h4><p>Kabel koaksial standar $50\,\Omega$; dipol terlipat ($\sim 200-300\,\Omega$); penamaan balun berdasarkan rasio impedansi (mis. 4:1 berarti rasio lilitan 2:1) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Balun (balanced-to-unbalanced); unun (unbalanced-to-unbalanced).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio impedansi $r_Z = (N_p/N_s)^2$, sehingga balun 4:1 memiliki rasio lilitan 2:1 dan 9:1 memiliki rasio lilitan 3:1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antena dipol terlipat $200\,\Omega$ dihubungkan ke kabel koaksial $50\,\Omega$ melalui balun impedansi 4:1 (rasio lilitan 2:1). Latihan: Antena end-fed berimpedansi $2450\,\Omega$ membutuhkan unun berapa banding berapa untuk menyesuaikan ke $50\,\Omega$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter S ($S_{11}$), VSWR mendalam, atau desain saluran transmisi HF (cakupan teknik telekomunikasi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri toroida ferit (Bab 4C & Bab 9E) dengan pencocokan impedansi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan label balun 4:1 (rasio impedansi) sebagai rasio jumlah lilitan 4:1.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kerugian dan Induktansi Bocor pada Efisiensi Pencocokan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa transformator pencocok nyata selalu sedikit menurunkan daya transfer dibanding nilai ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperhitungkan rugi resistansi belitan $R_p, R_s$ pada perhitungan beban tercemin nyata.</p>
  <h4>Poin bahasan</h4><p>Penambahan $R_{\text{eq},p}$ pada seri beban tercemin; penurunan daya yang benar-benar diterima beban $R_L$; batas frekuensi bawah ($L_m$) dan atas ($L_{\ell}$) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya efisiensi pencocokan $\eta_m = R_L'/(R_L' + R_{\text{eq},p})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sisi primer, impedansi total menjadi $Z_p = R_p + (N_p/N_s)^2(R_s + R_L)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $R_L' = 800\,\Omega$ dan total resistansi belitan tercemin $R_{\text{eq},p} = 40\,\Omega$, maka $95{,}2\%$ daya yang memasuki primer benar-benar mencapai beban. Latihan: Tentukan efek negatif bila $R_p$ dan $R_s'$ bernilai terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva Bode respon frekuensi lengkap transformator.</p>
  <h4>Keterkaitan</h4><p>Menautkan model transformator non-ideal Bab 12 dengan aplikasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan daya pada transformator pencocok ketika menilai efisiensi total sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Isolasi Galvanik, Keamanan Listrik, dan Aplikasi Catu Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan transformator untuk melindungi pengguna dan peralatan sensitif serta perannya sebagai fondasi catu daya linear dan pengenalan konverter modern.</p>
  <details>
  <summary><h3>A. Konsep Isolasi Galvanik dan Transformator 1:1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana memutus jalur konduksi langsung ke titik netral/bumi (ground) menekan risiko sengatan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mekanisme perlindungan keselamatan oleh transformator isolasi 1:1 saat melakukan pengujian rangkaian.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan hubungan elektrik antara primer dan sekunder; pemutusan loop ke tanah (earth ground); mengapa menyentuh satu titik sekunder tidak membentuk jalur arus pulang ke bumi [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi galvanik: transfer energi hanya melalui medan magnetik tanpa koneksi konduktif langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio $N_p : N_s = 1 : 1$, sehingga $V_s = V_p$ (rms) secara mengambang (floating).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi memperbaiki rangkaian sumber listrik melalui trafo isolasi 1:1 agar ujung jepit ground osiloskop tidak menyebabkan hubung singkat ke fasa jala-jala. Latihan: Jelaskan mengapa menyentuh KEDUA terminal sekunder trafo isolasi secara bersamaan tetap sangat berbahaya.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan keselamatan instalasi listrik bersertifikat (standar K3 listrik resmi berada di Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat keamanan unik transformator dibanding autotransformator yang tidak terisolasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformator isolasi membuat tegangan keluaran menjadi kebal terhadap bahaya jika kedua tangan menyentuh dua terminal sekunder sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Autotransformator vs Transformator Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi tembaga autotransformator terhadap risiko tidak adanya isolasi galvanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung penghematan tembaga/arus pada autotransformator dan menilai kapan penggunaannya tidak aman.</p>
  <h4>Poin bahasan</h4><p>Satu lilitan tunggal dengan tap geser (Variac); aliran daya sebagian secara konduktif dan sebagian induktif; keunggulan bobot/efisiensi pada rasio dekat 1:1; ketiadaan isolasi [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tegangan autotransformator $a = V_1/V_2$ dengan bagian lilitan bersama $N_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya tertransformasi secara induktif $P_{\text{ind}} = \left(1 - \frac{V_{\text{rendah}}}{V_{\text{tinggi}}}\right) P_{\text{total}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Autotransformator 220 V ke 110 V memiliki porsi induktif 50%, sedangkan 220 V ke 200 V hanya 9,1% sehingga sangat kompak dan efisien. Latihan: Jelaskan mengapa autotransformator dilarang dipakai untuk catu daya tegangan aman ekstra rendah (mis. 220 V ke 12 V) bagi peralatan medis atau rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanik sikat karbon Variac.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbandingan langsung dengan transformator isolasi pada Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan autotransformator geser (Variac) sebagai pengganti trafo isolasi untuk mengamankan pengujian osiloskop.</p>
  </details>
  <details>
  <summary><h3>C. Peran Transformator dalam Catu Daya Linear</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan transformator step-down di tahap paling depan catu daya penyearah AC-ke-DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merinci blok fungsional catu daya linear (trafo step-down, penyearah, filter, regulator) beserta spesifikasi tegangan transformator yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Pemilihan $V_{s,\text{rms}}$ dengan memperhitungkan jatuh tegangan dioda ($\sim 1{,}4\text{ V}$ jembatan) dan dropout regulator linear; penentuan rating arus dan VA [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan DC puncak setelah penyearah jembatan: $V_{\text{dc,peak}} \approx \sqrt{2}\,V_{s,\text{rms}} - 2V_D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pendekatan kapasitas arus AC sekunder untuk beban DC kapasitor: $I_{s,\text{rms}} \approx 1{,}5\text{ hingga }1{,}8\,I_{\text{DC}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghasilkan 12 V DC teregulasi melalui regulator 7812 (butuh masukan minimal 14,5 V), trafo sekunder $12\text{ V}_{\text{rms}}$ menghasilkan $V_{\text{peak}} \approx 17{,}0 - 1{,}4 = 15{,}6\text{ V}$. Latihan: Periksa apakah tegangan tersebut mencukupi jika terjadi penurunan tegangan jala-jala 10%.</p>
  <h4>Batas Cakupan</h4><p>Perancangan rinci riak kapasitor, penyearah aktif, dan PCB regulator linear adalah cakupan elektronika (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus RMS (Bab 11C) dan regulasi tegangan (Bab 14E).</p>
  <h4>Kesalahan umum</h4><p>Membeli trafo $12\text{ V}_{\text{rms}}$ berarus 1 A untuk menyuplai beban DC kontinu 1 A lewat penyearah jembatan-kapasitor tanpa faktor derating arus puncak.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Transformator Frekuensi Tinggi pada Catu Daya Switching (SMPS)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara fisika mengapa pengisi daya ponsel modern berukuran sangat kecil dibandingkan adaptor besi lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan hubungan terbalik antara frekuensi kerja $f$ dan ukuran/berat inti transformator.</p>
  <h4>Poin bahasan</h4><p>Tinjauan ulang persamaan $V_{\text{rms}} = 4{,}44 f N B_{\max} A_c$; menaikkan $f$ dari 50 Hz ke 100 kHz (faktor 2000) memungkinkan pengurangan drastis $N$ dan $A_c$ memakai inti ferit [S-6], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Catu daya mode sakelar (Switched-Mode Power Supply, SMPS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $V$ dan $B_{\max}$ tetap: $N \cdot A_c \propto \frac{1}{f}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan massa adaptor 15 W berbasis baja silikon 50 Hz ($\sim 400-500\text{ g}$) dengan charger modern 20 W berbasis ferit ~100 kHz ($\sim 50\text{ g}$). Latihan: Sebutkan mengapa bahan inti wajib diganti dari baja silikon ke ferit saat $f$ dinaikkan ke 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Topologi switching (flyback, forward, half-bridge) dan umpan balik PWM tidak dibahas mendalam di buku fisika ini.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 9E, Bab 10E, dan Bab 13C dalam konteks teknologi sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran kecil charger ponsel melanggar hukum fisika atau tidak lagi menggunakan transformator.</p>
  </details>
  <details>
  <summary><h3>E. Transformator Pengukur Arus (CT) dan Tegangan (PT) Secara Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemakaian rasio presisi transformator untuk menurunkan arus/tegangan besar ke rentang alat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan prinsip kerja transformator arus (CT) dan bahaya fatal membiarkan sekunder CT terbuka.</p>
  <h4>Poin bahasan</h4><p>CT sebagai trafo step-up tegangan/step-down arus (lilitan primer 1 atau sedikit lilitan); alasan sekunder CT tidak boleh terbuka saat primer berarus (tegangan puncak berbahaya dan saturasi inti) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Current Transformer (CT) berlabel rasio seperti 100/5 A; Potential Transformer (PT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio arus: $I_s = (N_p/N_s) I_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel berarus 80 A melewati jendela CT 100/5 A (rasio 20:1) menghasilkan arus sekunder terukur $4{,}0\text{ A}$. Latihan: Jelaskan mengapa tang ampere (clamp meter) menggunakan inti CT yang dapat dibuka-tutup.</p>
  <h4>Batas Cakupan</h4><p>Kelas akurasi dan beban burden standar IEC 61869 diserahkan ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sisi lain penerapan rasio arus ideal Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Melepas beban amperemeter dari terminal sekunder CT saat kabel primer tetap mengalirkan arus besar.</p>
  </details>
  <details>
  <summary><h3>F. Proteksi Dasar, Perisai Elektrostatis, dan Keamanan Pengujian</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perlindungan termal/arus lebih serta pengurangan kapasitansi bocor antar-belitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyebutkan fungsi sekring primer, layar Faraday (electrostatic shield), dan jarak isolasi dasar.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sekring lambat (slow-blow) untuk menahan arus kejut inrush; layar foil tembaga tak tertutup (agar tidak menjadi lilitan terhubung singkat!) di antara primer dan sekunder untuk menekan derau common-mode [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus inrush (lonjakan sesaat akibat remanensi saat sakelar ditutup); perisai elektrostatis (Faraday shield).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan batas arus sekring primer terhadap rating $I_{p,\text{nom}} = S_{\text{nom}}/V_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengapa lapisan foil tembaga perisai di dalam transformator tidak boleh saling tumpang tindih hingga membentuk cincin tertutup yang terhubung singkat? Latihan: Hitung rating sekring wajar untuk trafo 220 V, 110 VA ($I_{p,\text{nom}} = 0{,}5\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan standar pengujian tegangan tembus dielektrik (hi-pot) resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan keselamatan wajib sebelum memulai eksperimen di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kedua ujung foil perisai elektrostatis sehingga berubah menjadi lilitan sekunder 1-lilitan yang terhubung singkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Resonansi LC dan Konservasi Energi Elektromagnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan osilasi harmonik alami antara medan listrik kapasitor dan medan magnetik induktor tanpa memasuki analisis sumber AC eksternal (milik Buku 46).</p>
  <details>
  <summary><h3>A. Pertukaran Energi Osilasi pada Rangkaian LC Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus empat kuartal perpindahan energi antara $U_E = q^2/(2C)$ dan $U_L = \frac{1}{2}LI^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu melacak fase muatan, arus, energi listrik, dan energi magnetik pada setiap seperempat periode osilasi LC.</p>
  <h4>Poin bahasan</h4><p>Kondisi awal kapasitor bermuatan penuh $q_0$ ($I = 0$); pelepasan muatan menuju arus puncak ($t = T/4$); pembalikan polaritas ($t = T/2$); kembali ke awal ($t = T$) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi total $U = U_E + U_L = \frac{q^2}{2C} + \frac{1}{2}LI^2$ (konstan karena $R = 0$) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{1}{2}\frac{q_0^2}{C} = \frac{1}{2}LI_0^2 \implies I_0 = \frac{q_0}{\sqrt{LC}} = \omega_0 q_0$$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor $C = 8{,}0\,\mu\text{F}$ bermuatan $q_0 = 1{,}2\times 10^{-5}\text{ C}$ dihubungkan ke $L = 20\text{ mH}$; energi total $U = 9{,}0\,\mu\text{J}$ dan arus puncak $I_0 = 30\text{ mA}$ [S-2]. Latihan: Hitung energi $U_E$ dan $U_L$ saat $q = q_0/2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian RLC yang dipacu sumber tegangan AC sinusoidal (cakupan Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan energi medan magnet (Bab 7A) dengan kapasitansi dari materi elektrostatika.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus berhenti tepat saat muatan kapasitor mencapai nol, padahal saat itu arus justru bernilai maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Diferensial dan Frekuensi Sudut Alami $\omega_0$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan gerak harmonik sederhana (SHM) untuk muatan $q(t)$ dan arus $I(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan persamaan diferensial osilator LC dan menghitung frekuensi alami $\omega_0$ serta periode $T$.</p>
  <h4>Poin bahasan</h4><p>Penerapan KVL: $-L\,dI/dt - q/C = 0$; substitusi $I = dq/dt$; solusi harmonik $q(t) = q_0\cos(\omega_0 t + \phi)$; verifikasi dimensi $\omega_0$ [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami $\omega_0$ (rad/s); frekuensi resonansi $f_0 = \omega_0/(2\pi)$ (Hz); periode $T = 1/f_0$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{d^2 q}{dt^2} + \frac{1}{LC}q = 0, \qquad \omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh 17A ($L = 20\text{ mH}$, $C = 8{,}0\,\mu\text{F}$), diperoleh $\omega_0 = 2{,}5\times 10^3\text{ rad/s}$, $f_0 \approx 398\text{ Hz}$, dan $T \approx 2{,}51\text{ ms}$ [S-2]. Latihan: Tentukan nilai $L$ yang diperlukan bersama $C = 100\text{ pF}$ untuk menghasilkan frekuensi radio FM $100\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan induktansi atau kapasitansi parasit kawat penghubung.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengantar sebelum peredaman resistansi diperkenalkan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2\pi$ saat mengonversi frekuensi sudut $\omega_0$ (rad/s) menjadi frekuensi siklik $f_0$ (Hz).</p>
  </details>
  <details>
  <summary><h3>C. Analogi Eksak dengan Sistem Massa-Pegas</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan intuisi mekanis dari Bab 1E untuk memetakan perilaku osilator elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyelesaikan masalah rangkaian LC dengan memetakannya langsung ke persamaan osilator pegas-massa tanpa gesekan.</p>
  <h4>Poin bahasan</h4><p>Pemetaan $L \leftrightarrow m$, $1/C \leftrightarrow k$, $q \leftrightarrow x$, $I \leftrightarrow v$; perbandingan energi kinetik/potensial terhadap energi magnetik/listrik [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta pegas mekanis $k$ (N/m) analog dengan kebalikan kapasitansi $1/C$ (F$^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\omega_{\text{mek}} = \sqrt{\frac{k}{m}} \quad \longleftrightarrow \quad \omega_{\text{LC}} = \sqrt{\frac{1/C}{L}} = \frac{1}{\sqrt{LC}}$$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung waktu yang dibutuhkan untuk beralih dari $q = q_0$ ke $q = 0$ (sama dengan $T/4$, layaknya pegas dilepas dari simpangan terjauh menuju titik setimbang). Latihan: Bandingkan bentuk grafik $q(t), I(t), U_E(t), U_L(t)$ selama satu periode.</p>
  <h4>Batas Cakupan</h4><p>Analogi hanya mencakup perilaku dinamis matematis, tidak meniadakan fakta radiasi gelombang elektromagnetik nyata.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan tabel analogi yang mulai dibangun pada Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Memetakan kapasitansi $C$ secara langsung ke konstanta pegas $k$ (terbalik dari $1/C$).</p>
  </details>
  <details>
  <summary><h3>D. Beda Fasa $90^\circ$ antara Muatan, Tegangan, dan Arus</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hubungan turunan sinus-kosinus untuk memahami evolusi waktu besaran listrik di rangkaian LC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan $I(t)$ dan $v_C(t)$ dari $q(t) = q_0\cos(\omega_0 t + \phi)$ beserta beda fasanya.</p>
  <h4>Poin bahasan</h4><p>Turunan $I(t) = -\omega_0 q_0\sin(\omega_0 t + \phi)$; tegangan kapasitor $v_C(t) = q(t)/C$; tegangan induktor $v_L(t) = -v_C(t)$; kuadratur fasa $\pi/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fasa awal $\phi$ (rad) yang ditentukan oleh kondisi awal $q(0)$ dan $I(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $q(0) = q_0$ dan $I(0) = 0$: $q(t) = q_0\cos(\omega_0 t)$ dan $I(t) = -I_0\sin(\omega_0 t)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buktikan bahwa $\cos^2(\omega_0 t) + \sin^2(\omega_0 t) = 1$ menjamin $U_E(t) + U_L(t)$ tetap konstan sepanjang waktu. Latihan: Tentukan nilai $\phi$ bila pada $t = 0$, kapasitor kosong namun arus sedang maksimum positif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram fasor untuk rangkaian AC berpenggerak luar (cakupan Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fasa sebelum studi rangkaian RL/RC/RLC bolak-balik di Buku 46.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada $I(t) = dq/dt$ saat kapasitor sedang mengosongkan muatan.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Pengantar Rangkaian Tangki LC dan Kopling Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pemanfaatan alami osilasi LC dalam penalaan frekuensi dan transfer energi nirkabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung frekuensi penalaan sirkuit LC sederhana dan memahami konsep dasar kopling magnetik antar-dua sirkuit resonan.</p>
  <h4>Poin bahasan</h4><p>Pengubahan nilai $C$ (kapasitor variabel) untuk menala stasiun radio; pengisian daya induktif resonan; pengaruh nilai rasio $L/C$ terhadap arus sirkulasi [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik sirkuit tangki $Z_0 = \sqrt{L/C}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada resonansi, $I_0 = V_0 / Z_0 = V_0\sqrt{C/L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua rangkaian tangki identik $L = 10\,\mu\text{H}$, $C = 100\text{ pF}$ beresonansi di $f_0 \approx 5{,}03\text{ MHz}$ dengan $Z_0 \approx 316\,\Omega$. Latihan: Apa keuntungan memilih $L$ lebih besar dan $C$ lebih kecil untuk frekuensi resonansi sama?</p>
  <h4>Batas Cakupan</h4><p>Analisis respon selektivitas pita lebar (bandwidth) dan pencocokan kopling kritis penuh berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep induktansi bersama (Bab 2) dengan resonansi LC (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $L$ dan $C$ yang berbeda dengan hasil kali $LC$ sama selalu menghasilkan perilaku arus dan tegangan yang identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Osilasi Teredam pada Rangkaian RLC Pengantar dan Faktor Kualitas Q</h2></summary>
<p><strong>Catatan:</strong> Bab ini menambahkan resistansi nyata $R$ ke dalam loop LC untuk menganalisis peluruhan amplitudo dan ketajaman osilasi alami.</p>
  <details>
  <summary><h3>A. Persamaan Diferensial Rangkaian RLC Seri Tanpa Sumber</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan gerak teredam orde dua beserta parameter redaman $\gamma$ (atau $\alpha$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan persamaan diferensial RLC seri dan mengidentifikasi konstanta peluruhan serta frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Penerapan KVL: $L\,d^2q/dt^2 + R\,dq/dt + q/C = 0$; analogi pegas dengan gaya gesek sebanding kecepatan [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien redaman $\alpha = R/(2L)$ (s$^{-1}$); frekuensi alami tak teredam $\omega_0 = 1/\sqrt{LC}$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{d^2 q}{dt^2} + 2\alpha\frac{dq}{dt} + \omega_0^2 q = 0$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah loop RLC memiliki $L = 0{,}1\text{ H}$, $R = 4\,\Omega$, $C = 10\,\mu\text{F}$; diperoleh $\alpha = 20\text{ s}^{-1}$ dan $\omega_0 = 1000\text{ rad/s}$. Latihan: Tentukan nilai $R$ agar $\alpha = \omega_0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tanggapan bebas (tanpa sumber tegangan AC); respon frekuensi terpaksa menjadi materi Buku 46.</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan LC Bab 17 dengan memasukkan resistansi kawat nyata.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\alpha = R/L$ (konstanta waktu RL) alih-alih $R/(2L)$.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Rezim Redaman: Underdamped, Critically Damped, Overdamped</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jenis perilaku transien berdasarkan tanda diskriminan akar persamaan karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan ketiga rezim redaman RLC dari nilai resistansi kritis $R_{\text{crit}} = 2\sqrt{L/C}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik $s^2 + 2\alpha s + \omega_0^2 = 0$; kondisi $\alpha < \omega_0$ (kurang teredam), $\alpha = \omega_0$ (kritis), dan $\alpha > \omega_0$ (berlebih) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi kritis $R_{\text{crit}} = 2\sqrt{L/C}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Akar karakteristik: $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Bab 18A ($L = 0{,}1\text{ H}, C = 10\,\mu\text{F}$), $R_{\text{crit}} = 2\sqrt{10^4} = 200\,\Omega$. Karena $R = 4\,\Omega < 200\,\Omega$, sistem berada pada rezim kurang teredam. Latihan: Tentukan rezim apabila $R$ diganti menjadi $250\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam grafik tanggapan impuls untuk ketiga kasus berada di mata kuliah sistem linier.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 18A ke solusi eksplisit kurang teredam pada Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $R$ terbesar selalu membuat sistem kembali ke nol paling cepat (sistem kritis justru yang tercepat tanpa osilasi).</p>
  </details>
  <details>
  <summary><h3>C. Solusi Osilasi Teredam Lemah (Underdamped) dan Pergeseran Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi amplop eksponensial peluruhan beserta frekuensi sudut teredam $\omega_d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung amplitudo muatan dan frekuensi osilasi aktual saat terdapat resistansi kecil.</p>
  <h4>Poin bahasan</h4><p>Amplop peluruhan $q_0 e^{-Rt/(2L)}$; penurunan frekuensi teredam $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$; pendekatan $\omega_d \approx \omega_0$ untuk $R \ll R_{\text{crit}}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut teredam $\omega_d$ (rad/s); selubung eksponensial $e^{-t/\tau_E}$ dengan $\tau_E = 2L/R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$q(t) = q_0 e^{-Rt/(2L)}\cos(\omega_d t + \phi), \qquad \omega_d = \sqrt{\frac{1}{LC} - \left(\frac{R}{2L}\right)^2}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Bab 18A, $\omega_d = \sqrt{10^6 - 400} \approx 999{,}8\text{ rad/s}$ (hanya bergeser 0,02%). Waktu bagi amplitudo turun menjadi $1/e$ adalah $2L/R = 50\text{ ms}$. Latihan: Hitung setelah berapa periode amplitudo turun menjadi $36{,}8\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kondisi kurang teredam ($R < 2\sqrt{L/C}$).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan peluruhan energi di Bab 18D dan faktor kualitas $Q$ di Bab 18E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $e^{-Rt/L}$ sebagai selubung amplitudo muatan (itu adalah selubung energi, bukan amplitudo muatan!).</p>
  </details>
  <details>
  <summary><h3>D. Laju Peluruhan Energi dan Daya Disipasi Resistor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan peluruhan amplitudo kuadratik terhadap panas Joule pada resistor seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan $dU/dt = -I^2 R$ dan menentukan konstanta waktu peluruhan energi total.</p>
  <h4>Poin bahasan</h4><p>Turunan energi total $U = \frac{q^2}{2C} + \frac{1}{2}LI^2$; pembuktian bahwa amplitudo turun sebagai $e^{-Rt/(2L)}$ sedangkan energi turun dua kali lebih cepat sebagai $e^{-Rt/L}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu peluruhan energi $\tau_U = L/R$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{dU}{dt} = -I^2 R, \qquad U(t) \approx U_0 e^{-Rt/L}\text{ (untuk redaman lemah)}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Bab 18A ($L = 0{,}1\text{ H}, R = 4\,\Omega$), waktu bagi energi turun ke $1/e$ adalah $L/R = 25\text{ ms}$ (separuh waktu amplop muatan $50\text{ ms}$). Latihan: Hitung fraksi energi hilang selama satu periode pertama.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi eksponensial murni berlaku jika $\alpha \ll \omega_0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung neraca energi Bab 8D ke kasus osilasi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju penurunan energi terhadap laju penurunan amplitudo tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Faktor Kualitas ($Q$) Induktor dan Rangkaian Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan angka mutu tak berdimensi $Q$ untuk mengukur efisiensi penyimpanan energi terhadap disipasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung faktor kualitas $Q$ dari parameter fisik $L, C, R$ maupun dari definisi energi.</p>
  <h4>Poin bahasan</h4><p>Definisi universal $Q = 2\pi \times (\text{energi tersimpan} / \text{energi hilang per siklus})$; rumus $Q = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}}$; interpretasi jumlah osilasi sebelum meluruh [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas $Q$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Q = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{\omega_0}{2\alpha}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian Bab 18A memiliki $Q = (1000\times 0{,}1)/4 = 25$. Energi turun ke $e^{-2\pi} \approx 0{,}2\%$ dalam sekitar 25 osilasi. Latihan: Hitung nilai $Q$ jika resistansi kawat berkurang menjadi $2\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi tinggi, $R$ harus memasukkan rugi kulit dan rugi inti (bukan sekadar resistansi DC).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter standar karakterisasi kualitas induktor nyata pada Bab 5 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $Q$ tinggi berarti resistansi DC seri bernilai besar.</p>
  </details>
  <details>
  <summary><h3>F. Mengukur Induktansi dan Faktor Q Menggunakan Metode Ring-Down</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan eksperimen praktis meluruhkan pulsa ke dalam rangkaian LC untuk menentukan $L$ dan $R_{\text{eff}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengekstraksi nilai $f_d$, $\alpha$, dan $Q$ dari tangkapan osiloskop sinyal sinus meluruh.</p>
  <h4>Poin bahasan</h4><p>Pengukuran periode antar-puncak untuk $f_d$; penggunaan dekrement logaritmik $\delta = \ln(V_n / V_{n+1})$ untuk menghitung $\alpha$ dan $Q = \pi / \delta$ (untuk $Q \gg 1$) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dekrement logaritmik $\delta = \ln(V_n / V_{n+1})$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Q \approx \frac{\pi}{\ln(V_n / V_{n+1})} = \frac{\pi m}{\ln(V_n / V_{n+m})}$$ (untuk $m$ siklus penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Puncak gelombang terukur turun dari $5{,}0\text{ V}$ menjadi $2{,}5\text{ V}$ setelah $m = 10$ siklus; diperoleh $\delta_{\text{total}} = \ln 2 \approx 0{,}693$ dan $Q \approx 45{,}3$. Latihan: Tentukan nilai $L$ jika frekuensi ring-down $f_d = 10\text{ kHz}$ dan kapasitor referensi $C = 10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat bila probe osiloskop berimpedansi tinggi sehingga tidak menambah beban redaman signifikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode pengukuran laboratorium pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membaca tegangan puncak dari garis tengah yang meleset (DC offset) saat menghitung rasio $V_n/V_{n+m}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terintegrasi: Karakterisasi Induktor dan Transformator Daya Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh konsep dari Bab 1 hingga Bab 18 dalam satu skenario karakterisasi laboratorium yang utuh, terukur, dan aman.</p>
  <details>
  <summary><h3>A. Perancangan Eksperimen Induktor Solenoida Berinti Udara</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan prediksi teoritis rumus solenoida dengan data ukur aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung desain solenoida target (mis. $1\text{ mH}$), memperkirakan efek tepi, dan menyusun daftar alat ukur.</p>
  <h4>Poin bahasan</h4><p>Pemilihan diameter, panjang, jumlah lilitan, dan ukuran kawat (AWG); estimasi resistansi DC kawat; koreksi faktor Nagaoka terhadap rumus ideal [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Target induktansi $L_{\text{target}}$ (H); resistansi kawat total $R_{\text{DC}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penggabungan rumus $L = K_N \mu_0 N^2 A/l$ dengan $R_{\text{DC}} = \rho_{\text{Cu}} \cdot l_{\text{kawat}}/A_{\text{kawat}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pipa PVC berdiameter $D = 4{,}0\text{ cm}$ ($A = \pi(0{,}020)^2 \approx 1{,}257\times 10^{-3}\text{ m}^2$), panjang $l = 0{,}20\text{ m}$ (rasio $D/l = 0{,}20$, faktor Nagaoka $K_N \approx 0{,}92$), target $L = 0{,}50\text{ mH}$ menghasilkan $N = \sqrt{L l / (K_N \mu_0 A)} \approx 262$ lilitan. Latihan: Hitung ulang jumlah lilitan jika target dinaikkan menjadi $1{,}0\text{ mH}$ ($N \approx 371$ lilitan).</p>
  <h4>Batas Cakupan</h4><p>Hanya skala meja laboratorium berdaya rendah; bukan panduan lilitan motor tegangan jala-jala.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4A, 4B, 5A, dan 5D.</p>
  <h4>Kesalahan umum</h4><p>Tidak memperhitungkan tebal lapisan email isolasi kawat sehingga lilitan melampaui panjang pipa yang tersedia.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Karakterisasi Transien RL dan Ekstraksi $L$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan generator fungsi gelombang kotak dan osiloskop untuk menentukan $\tau_L$ secara eksperimental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu melakukan pengukuran waktu naik arus, melakukan regresi linier logaritmik, dan melaporkan $L \pm \delta L$.</p>
  <h4>Poin bahasan</h4><p>Pemasangan resistor shunt presisi; pembacaan tegangan jatuh shunt; pengecekan syarat frekuensi gelombang kotak agar $T/2 > 5\tau_L$; analisis galat [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor shunt $R_s$ ($\Omega$); resistansi total loop $R_{\text{tot}} = R_s + R_L + R_{\text{gen}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Linearisasi: $\ln\left(1 - \frac{I(t)}{I_0}\right) = -\frac{t}{\tau_L}$, kemiringan garis $= -1/\tau_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Plot data memberi kemiringan $-400\text{ s}^{-1}$ ($\tau_L = 2{,}5\text{ ms}$) pada $R_{\text{tot}} = 50\,\Omega$; diperoleh $L = 0{,}125\text{ H}$. Latihan: Sebutkan koreksi apabila resistansi dalam generator fungsi $50\,\Omega$ lupa dimasukkan.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan arus di bawah batas linearitas jika induktor menggunakan inti besi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5C, Bab 5D, dan Bab 8A dalam satu alur kerja laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Melupakan resistansi keluaran $50\,\Omega$ generator fungsi dalam perhitungan $R_{\text{tot}}$.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Transformator Mini: Rasio, Uji Tanpa Beban, dan Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menguji transformator step-down daya rendah (mis. 220 V / 12 V, 10 VA atau uji aman 12 V / 6 V) untuk membangun model ekivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengumpulkan data uji tanpa beban dan hubung singkat untuk mengekstraksi parameter $a, P_{\text{inti}}, R_{\text{eq}}, X_{\text{eq}}$.</p>
  <h4>Poin bahasan</h4><p>Urutan pengujian aman (tegangan rendah dulu, sekring terpasang); pembacaan rasio tegangan tanpa beban; tabulasi data arus dan daya aktif [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Data uji standar $(V_0, I_0, P_0)$ dan $(V_{\text{sc}}, I_{\text{sc}}, P_{\text{sc}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstraksi langsung memakai rumus Bab 14C dan Bab 14D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Contoh lengkap satu tabel data trafo 12 VA dengan $P_0 = 0{,}45\text{ W}$ dan $P_{\text{sc}} = 1{,}1\text{ W}$ pada beban penuh; prediksi efisiensi puncak terjadi pada $x_{\text{opt}} \approx 0{,}64$. Latihan: Susun prediksi regulasi tegangan pada beban resistif 1 A.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan penggunaan pembatas arus/sumber AC tegangan rendah untuk keselamatan praktikan pemula.</p>
  <h4>Keterkaitan</h4><p>Menguji validitas teoretis Bab 10, Bab 12, Bab 13, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menguji hubung singkat sebelum memasang variac/sumber pembatas arus rendah.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Pencocokan Impedansi dan Pengamatan Resonansi LC</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua pengujian akhir untuk melihat langsung efek refleksi beban dan kurva osilasi teredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi hubungan kuadrat rasio lilitan pada refleksi resistansi serta mengukur faktor $Q$ induktor dengan metode ring-down.</p>
  <h4>Poin bahasan</h4><p>Pengukuran $R_{\text{in}}$ primer dengan beban $R_L$ bervariasi di sekunder; perbandingan terhadap $(N_p/N_s)^2 R_L$; pengujian pulsa LC dan pembacaan dekrement logaritmik [S-2], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif antara nilai model ideal dan pengukuran aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih: $\%\text{galat} = \frac{|Z_{\text{ukur}} - Z_{\text{teori}}|}{Z_{\text{teori}}}\times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran beban $10\,\Omega$ di sisi sekunder trafo 2:1 seharusnya terbaca $40\,\Omega$ di primer, namun terbaca $44\,\Omega$ akibat rugi $R_{\text{eq},p} \approx 4\,\Omega$. Latihan: Jelaskan sumber penyimpangan antara $f_0$ teoretis dan $f_d$ eksperimental pada pengujian ring-down.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada domain sinyal rendah non-destruktif.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran seluruh materi Bab 15, Bab 17, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ohmmeter DC untuk mengukur resistansi terpantul $Z_p$ melalui transformator.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Akhir, Audit Laporan, dan Jembatan ke Buku 46-47</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan format pelaporan ilmiah yang konsisten dan mengarahkan pembaca ke kelanjutan kajian seri Elektromagnetisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun laporan karakterisasi lengkap berisi neraca daya, ketidakpastian, evaluasi batas model, serta memetakan kelanjutan belajar ke Buku 46 dan Buku 47.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa validasi model fisika; pelaporan angka penting dan satuan SI; pemetaan prasyarat ke Buku 46 (Rangkaian AC: RL, RC, dan Resonansi) serta Buku 47 (Studi Kasus Motor Listrik Sederhana).</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi lintas-bab dari fluks tergandeng hingga transformator nyata dan osilasi LC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan silang neraca energi total $P_{\text{in}} = P_{\text{out}} + P_{\text{inti}} + P_{\text{Cu}}$ dalam rentang ketidakpastian eksperimen dan pelaporan satuan SI baku [S-1], [S-4], [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit laporan contoh yang menyatakan efisiensi $101{,}2\%$ dan identifikasi kesalahan sistematik pembacaan daya. Latihan: Susun ringkasan peta konsep satu halaman yang menghubungkan $L, M, U_B, \tau_L, a, \eta$, dan $\omega_0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ulang analisis rangkaian AC fasor (Buku 46), desain transformator industri (Bidang 04), maupun torsi motor DC (Buku 47).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh cakupan Buku 45 dan membuka transisi mulus menuju Buku 46 (Rangkaian Arus Bolak-Balik).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketidakcocokan kecil (2-5%) antara eksperimen dan model ideal sebagai kegagalan teori tanpa mengevaluasi rugi inti, resistansi, dan fluks bocor.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<ol>
<li><strong>[S-1] Ling, S. J., Moebs, W., & Sanny, J. (2016; edisi web 2026).</strong> University Physics Volume 2, Chapter 14: Inductance. Houston, TX: OpenStax, Rice University. ISBN 978-1-947172-21-0. Tautan: <a href="https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax)/14%3A_Inductance">https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax)/14%3A_Inductance</a></li>
<li><strong>[S-2] Ling, S. J., Moebs, W., & Sanny, J. (2016; edisi web 2026).</strong> University Physics Volume 2, Section 14.5: Oscillations in an LC Circuit. Houston, TX: OpenStax, Rice University. Tautan: <a href="https://openstax.org/books/university-physics-volume-2/pages/14-5-oscillations-in-an-lc-circuit">https://openstax.org/books/university-physics-volume-2/pages/14-5-oscillations-in-an-lc-circuit</a></li>
<li><strong>[S-3] OpenStax / LibreTexts (2020, diakses 2026).</strong> University Physics II, Section 14.8: Inductance (Summary) dan Key Terms. Tautan: <a href="https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax)/14%3A_Inductance/14.08%3A_Inductance_(Summary)">https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax)/14%3A_Inductance/14.08%3A_Inductance_(Summary)</a></li>
<li><strong>[S-4] NIST (2016, diakses 2026).</strong> NIST Guide to the SI, Chapter 4: The Two Classes of SI Units and the SI Prefixes (Special Publication 811). Gaithersburg, MD: National Institute of Standards and Technology. Tautan: <a href="https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes">https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes</a></li>
<li><strong>[S-5] MIT OpenCourseWare 8.02 ESG (diakses 2026).</strong> Electricity and Magnetism: Unit 12 - Inductance. Cambridge, MA: Massachusetts Institute of Technology. Tautan: <a href="https://web.mit.edu/8.02-esg/8.02IS/units/unit12.pdf">https://web.mit.edu/8.02-esg/8.02IS/units/unit12.pdf</a></li>
<li><strong>[S-6] Nave, R. / Georgia State University (diakses 2026).</strong> HyperPhysics: Transformer (Ideal Transformer, Reflected Load, and Primary Losses). Atlanta, GA: Department of Physics and Astronomy, Georgia State University. Tautan: <a href="http://hyperphysics.phy-astr.gsu.edu/hbase/magnetic/transf.html">http://hyperphysics.phy-astr.gsu.edu/hbase/magnetic/transf.html</a></li>
<li><strong>[S-7] IEEE Technology Navigator (diakses 2026).</strong> Magnetic Losses and Core Loss (Hysteresis, Eddy Currents, Steinmetz Equation, and Lamination). Institute of Electrical and Electronics Engineers. Tautan: <a href="https://technav.ieee.org/topic/magnetic-losses/">https://technav.ieee.org/topic/magnetic-losses/</a></li>
</ol>
</details>
