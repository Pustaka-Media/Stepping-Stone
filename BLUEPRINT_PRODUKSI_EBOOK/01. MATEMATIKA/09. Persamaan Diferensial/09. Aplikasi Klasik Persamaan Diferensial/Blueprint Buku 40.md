<h1>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 09. Persamaan Diferensial / 09. Aplikasi Klasik Persamaan Diferensial / Buku 40</p>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Buku 40 memodelkan proses termal dan kimiawi menggunakan persamaan diferensial biasa orde satu dan sistem linier sederhana: hukum pendinginan Newton, variasi suhu lingkungan, tangki campuran volume tetap dan berubah, kinetika reaksi orde nol/satu/dua, reaksi seri-paralel, serta ketergantungan suhu Arrhenius. Sirkuit RLC dibahas pada Buku 39, sedangkan gerak partikel berhambatan pada Buku 41.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (12th ed.). Wiley (Ch. 2.1–2.3, Ch. 7.1, Ch. 8).</li>
  <li><strong>[S2]</strong> Edwards, C. H., &amp; Penney, D. E. (2014). <em>Differential Equations and Boundary Value Problems: Computing and Modeling</em> (5th ed.). Pearson (Ch. 1.5–1.6).</li>
  <li><strong>[S3]</strong> Atkins, P., &amp; de Paula, J. (2018). <em>Atkins' Physical Chemistry</em> (11th ed.). Oxford University Press (Ch. 17, Chemical Kinetics).</li>
  <li><strong>[S4]</strong> Incropera, F. P., DeWitt, D. P., Bergman, T. L., &amp; Lavine, A. S. (2017). <em>Fundamentals of Heat and Mass Transfer</em> (8th ed.). Wiley (Ch. 1.2, Radiation).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Pemodelan Termal</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan prinsip keseimbangan panas dan laju suhu menuju kesetimbangan lingkungan.</p>

  <details>
  <summary><h3>A. Suhu menuju keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 1.A — Suhu menuju keseimbangan pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan tanda laju $dT/dt$ terhadap selisih $T - T_a$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Suhu menuju keseimbangan: Arah aliran panas selalu dari benda panas ke benda lebih dingin. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih suhu positif $(T \gt T_a)$ menghasilkan pendinginan $(dT/dt \lt 0)$, dan sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{dT}{dt} = -k(T - T_a), \qquad k \gt 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat kopi bersuhu $T_0=90^\circ$C ditaruh di ruang $T_a=25^\circ$C, selisih awal $65^\circ$C memicu laju turun paling cepat tepat di $t=0$. Latihan: Apa tanda $dT/dt$ bagi minuman dingin $5^\circ$C di ruang $25^\circ$C?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi suhu benda seragam di seluruh volume (<em>lumped capacitance</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh tanda positif $+k(T-T_a)$ sehingga suhu meledak menjauhi ruang.</p>
  </details>

  <details>
  <summary><h3>B. Konstanta laju perpindahan panas $k$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 1.B — Konstanta laju perpindahan panas $k$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k$ dari data dua pengukuran suhu $(t_0, T_0)$ dan $(t_1, T_1)$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Konstanta laju perpindahan panas $k$: Faktor fisik $k = hA/(mc)$ yang mengatur kecepatan pendinginan. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin besar luas permukaan $A$ atau makin kecil kapasitas panas $mc$, makin cepat benda menyesuaikan suhu ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $k = -\frac{1}{t_1} \ln\left(\frac{T_1 - T_a}{T_0 - T_a}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $T(0)=90^\circ$C, $T_a=25^\circ$C, dan $T(10)=60^\circ$C diperoleh $k = -\frac{1}{10}\ln(35/65) \approx 0,0619$ /menit. Latihan: Hitung $k$ bila pada $t=10$ suhu turun menjadi $50^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Satuan $k$ selalu kebalikan satuan waktu ($\text{menit}^{-1}$ atau $\text{s}^{-1}$).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan berulang di seluruh contoh Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $T_a$ sebelum mengambil logaritma natural.</p>
  </details>

  <details>
  <summary><h3>C. Kapasitas termal dan sifat bahan</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 1.C — Kapasitas termal dan sifat bahan pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan laju kalor $q = mc\,dT/dt$ dengan konveksi Newton.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kapasitas termal dan sifat bahan: Pengaruh massa $m$ dan kalor jenis $c$ pada laju perubahan suhu. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Air berkalor jenis tinggi ($4.186$ J/kg·K) mendingin jauh lebih lambat dibanding logam berkalor jenis rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $mc \frac{dT}{dt} = -hA(T - T_a)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua benda bergeometri sama namun berkalor jenis $c_2 = 2 c_1$ memiliki konstanta laju $k_2 = k_1 / 2$ (waktu pendinginan dua kali lebih lama). Latihan: Bandingkan $k$ aluminium vs air untuk massa sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gradien suhu internal (bilangan Biot $\lt 0,1$).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan PD matematika dengan fisika termodinamika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan laju perubahan suhu dengan laju aliran kalor.</p>
  </details>

  <details>
  <summary><h3>D. Titik kesetimbangan dan stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 1.D — Titik kesetimbangan dan stabilitas pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa $T = T_a$ adalah titik tetap stabil asimtotik.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Titik kesetimbangan dan stabilitas: Analisis kualitatif garis fase untuk $T^* = T_a$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua lintasan suhu awal di atas maupun di bawah $T_a$ akan memusat menuju $T_a$ saat $t \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\lim_{t \to \infty} T(t) = T_a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baik sup panas $90^\circ$C maupun es teh $4^\circ$C akhirnya menuju $25^\circ$C di ruangan yang sama. Latihan: Gambar sketsa garis fase $dT/dt$ vs $T$ untuk $T_a=25^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $T_a$ konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas ke $T_a(t)$ periodik pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi memotong garis $T=T_a$ dalam waktu berhingga.</p>
  </details>

  <details>
  <summary><h3>E. Asumsi dan batas hukum Newton</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 1.E — Asumsi dan batas hukum Newton pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kondisi validitas perpindahan panas konveksi sedang.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Asumsi dan batas hukum Newton: Kapan model linier Newton gagal (radiasi suhu tinggi, perubahan fase). Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada suhu sangat tinggi, radiasi Stefan–Boltzmann ($\propto T^4 - T_a^4$) mendominasi sehingga PD menjadi non-linier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{dT}{dt} = -k_r(T^4 - T_a^4) \text{ (radiasi dominan)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada penguapan atau pembekuan air ($0^\circ$C atau $100^\circ$C), suhu tetap konstan karena kalor laten meski panas terus berpindah. Latihan: Sebutkan satu proses dapur yang melanggar model Newton.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas cakupan menuju Bab 16 (model non-linier).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi penerapan model di industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum pendinginan Newton pada pembakaran tungku $1.000^\circ$C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Hukum Pendinginan Newton</h2></summary>
<p><strong>Catatan:</strong> Solusi eksponensial lengkap, waktu paruh termal, dan prediksi waktu pendinginan.</p>

  <details>
  <summary><h3>A. Solusi analitik eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 2.A — Solusi analitik eksponensial pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai rumus $T(t) = T_a + (T_0 - T_a)e^{-kt}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Solusi analitik eksponensial: Penurunan dengan pemisahan variabel dari PD orde satu. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih suhu terhadap lingkungan meluruh secara eksponensial terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T(t) = T_a + (T_0 - T_a) e^{-kt}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $T_0=90, T_a=25, k=0,0619$, pada $t=20$ menit diperoleh $T(20) = 25 + 65e^{-20k} \approx 43,85^\circ$C. Latihan: Hitung suhu pada $t=30$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan $T_a$ tetap dan $k \gt 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Rumus inti bagi Bab 3 dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $T_0 e^{-kt}$ tanpa menyertakan $T_a$.</p>
  </details>

  <details>
  <summary><h3>B. Waktu paruh selisih suhu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 2.B — Waktu paruh selisih suhu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{1/2} = \ln 2 / k$ yang bebas dari nilai $T_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu paruh selisih suhu: Durasi untuk memangkas selisih $(T - T_a)$ tepat menjadi separuhnya. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat khas peluruhan eksponensial: waktu paruh konstan kapan pun pengukuran dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{1/2} = \frac{\ln 2}{k}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus kopi ($k=0,0619$ /menit), waktu paruh selisih suhu adalah $t_{1/2} = 0,6931/0,0619 \approx 11,20$ menit. Latihan: Cek suhu tepat setelah $2t_{1/2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dihitung terhadap <em>selisih</em> $T - T_a$, bukan suhu $T$ mentah.</p>
  <h4>Keterkaitan</h4>
  <p>Identik strukturnya dengan waktu paruh kimia Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $t_{1/2}$ memotong $90^\circ$C langsung ke $45^\circ$C pada $T_a=25^\circ$C.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan waktu mencapai target suhu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 2.C — Menentukan waktu mencapai target suhu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan $t = -\frac{1}{k}\ln\left(\frac{T_{\text{target}} - T_a}{T_0 - T_a}\right)$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Menentukan waktu mencapai target suhu: Membalik rumus eksponensial untuk mencari $t$ ketika $T(t) = T_{\text{target}}$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target suhu harus selalu berada di antara $T_0$ dan $T_a$ agar argumen logaritma positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t = -\frac{1}{k} \ln\left(\frac{T_{\text{target}} - T_a}{T_0 - T_a}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kopi mencapai $T=40^\circ$C pada $t = -\ln(15/65)/0,0619 \approx 23,69$ menit. Latihan: Hitung waktu mencapai $30^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi eksak tidak ada jika $T_{\text{target}} = T_a$.</p>
  <h4>Keterkaitan</h4>
  <p>Praktis untuk penjadwalan proses pemanasan/pendinginan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $T_{\text{target}} \lt T_a$ yang menghasilkan $\ln$ bilangan negatif.</p>
  </details>

  <details>
  <summary><h3>D. Konstanta waktu termal $\tau_T = 1/k$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 2.D — Konstanta waktu termal $\tau_T = 1/k$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan $\tau_T$ termal dengan $\tau=RC$ pada Buku 39.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Konstanta waktu termal $\tau_T = 1/k$: Menafsirkan penurunan 63,2% selisih awal pada satu $\tau_T$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah $5\tau_T$, benda telah menyelesaikan 99,3% perjalanan suhunya menuju lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\tau_T = \frac{1}{k} = \frac{mc}{hA}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai $\tau_T = 1/0,0619 \approx 16,15$ menit; kondisi tunak praktis ($5\tau_T$) tercapai sekitar 80,8 menit. Latihan: Bandingkan $\tau_T$ dan $t_{1/2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan kesatuan analogi RC dan termal.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Buku 39 Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus $\tau_T = 1/k$ dengan $t_{1/2} = 0,693/k$.</p>
  </details>

  <details>
  <summary><h3>E. Pemanasan benda dingin</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 2.E — Pemanasan benda dingin pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tanda selisih $(T_0 - T_a) \lt 0$ tetap valid.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Pemanasan benda dingin: Menerapkan rumus yang sama saat $T_0 \lt T_a$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak perlu rumus baru untuk pemanasan: $(T_0 - T_a)$ otomatis negatif sehingga suhu naik eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T(t) = T_a - (T_a - T_0) e^{-kt}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kaleng $5^\circ$C ditaruh di ruang $25^\circ$C dengan $k=0,05$/menit, pada $t=10$ menit suhunya $25 - 20e^{-0,5} \approx 12,87^\circ$C. Latihan: Hitung suhu pada $t=20$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku simetris untuk pendinginan dan pemanasan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi model orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah tanda eksponen menjadi $+kt$ saat memanaskan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Estimasi Parameter dan Forensik Termal</h2></summary>
<p><strong>Catatan:</strong> Menaksir waktu kejadian ($t_0$) dari dua pembacaan suhu berurutan.</p>

  <details>
  <summary><h3>A. Metode dua pembacaan suhu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 3.A — Metode dua pembacaan suhu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk rasio dua selang waktu untuk mengeliminasi $k$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Metode dua pembacaan suhu: Menentukan waktu mundur ke suhu normal $T_N$ tanpa mengetahui $k$ di awal. Rujukan bab: [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pengukuran $(t_1, T_1)$ dan $(t_2, T_2)$ cukup untuk menyelesaikan baik $k$ maupun waktu awal $t_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{T_2 - T_a}{T_1 - T_a} = e^{-k(t_2 - t_1)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal ruang $20^\circ$C, pada 10.00 terbaca $32^\circ$C dan pada 11.00 terbaca $28^\circ$C: $k = -\ln(8/12) \approx 0,4055$/jam. Mundur ke $37^\circ$C: $\Delta t = \ln(17/12)/0,4055 \approx 0,86$ jam (52 menit sebelum 10.00). Latihan: Cek ulang bila $T_a=22^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Model klasik pedagogis dengan asumsi $T_a$ konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan logaritma dan pembalikan rumus.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $k$ terlalu kasar (mis. $0,4$) sebelum menghitung waktu mundur.</p>
  </details>

  <details>
  <summary><h3>B. Linearisasi semilog untuk banyak data</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 3.B — Linearisasi semilog untuk banyak data pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kemiringan garis lurus $-k$ lewat regresi linier sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Linearisasi semilog untuk banyak data: Plot $\ln|T - T_a|$ terhadap $t$ guna menguji kecocokan model Newton. Rujukan bab: [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika data benar-benar mengikuti hukum Newton, grafik $\ln(T - T_a)$ vs $t$ akan berupa garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\ln(T - T_a) = \ln(T_0 - T_a) - kt$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika titik $(0, \ln 65)$ dan $(10, \ln 35)$ sejajar di garis lurus, kemiringannya persis $(3,555-4,174)/10 = -0,0619$/menit. Latihan: Apa artinya bila grafik melengkung ke atas di waktu lama?</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari overfitting pada satu titik ukur yang berderau.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk verifikasi eksperimen Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan regresi pada $\ln T$ tanpa mengurangkan $T_a$ lebih dulu.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas terhadap salah ukur $T_a$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 3.C — Sensitivitas terhadap salah ukur $T_a$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan waktu mundur pada dua nilai $T_a$ berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Sensitivitas terhadap salah ukur $T_a$: Mengukur besarnya galat estimasi $t$ ketika suhu ruang meleset $2^\circ$C. Rujukan bab: [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $T$ makin dekat ke $T_a$, galat kecil pada $T_a$ menyebabkan galat sangat besar pada estimasi waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\Delta t \text{ membesar tajam saat } T \to T_a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $T_1=28, T_a=25$, salah ukur $T_a$ sebesar $1^\circ$C menggeser selisih $(T_1-T_a)$ sebesar 33%! Latihan: Hitung selisih waktu jika $T_a$ bergeser dari $20^\circ$C ke $22^\circ$C pada contoh 3.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Alasan praktis mengapa pengukuran awal harus segera dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan sensitivitas parameter.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan estimasi waktu hingga ketelitian detik tanpa rentang galat.</p>
  </details>

  <details>
  <summary><h3>D. Pendinginan dua tahap berbeda ruang</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 3.D — Pendinginan dua tahap berbeda ruang pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $T(t_1^-)$ sebagai kondisi awal baru pada persamaan ruang kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Pendinginan dua tahap berbeda ruang: Memindahkan benda dari ruang bersuhu $T_{a1}$ ke ruang $T_{a2}$. Rujukan bab: [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontinuitas suhu menggabungkan kedua segmen eksponensial dengan bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T_2(t_1^+) = T_1(t_1^-)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kopi dingin 10 menit di ruang $25^\circ$C mencapai $60^\circ$C lalu dipindah ke kulkas $5^\circ$C ($k=0,1$/menit): setelah 10 menit di kulkas, suhunya $5 + 55e^{-1} \approx 25,23^\circ$C. Latihan: Hitung suhu setelah 20 menit di kulkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal untuk rantai dingin logistik.</p>
  <h4>Keterkaitan</h4>
  <p>Identik dengan sakelar dua tahap pada Buku 39 Bab 3.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $T_0=90^\circ$C lagi alih-alih $60^\circ$C saat pindah ruang.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan uji validitas data</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 3.E — Ringkasan uji validitas data pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu cek konstan $T_a$, linearitas semilog, dan ketiadaan sumber panas internal.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Ringkasan uji validitas data: Tiga cek cepat sebelum memercayai hasil prediksi pendinginan. Rujukan bab: [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi tiga cek ini memastikan estimasi termal tidak bias sistematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $R^2_{\text{semilog}} \approx 1 \implies \text{model Newton cocok}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila lampu pijar menyala atau reaksi eksoterm terjadi di dalam bejana, kurva semilog melengkung dan model sumber-nol tidak lagi sah. Latihan: Bagaimana memodifikasi PD bila ada pemanas internal konstan?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan pendinginan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemodelan sumber panas dan $T_a(t)$ di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan energi internal yang dibangkitkan selama pengukuran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Suhu Lingkungan Berubah dan Sumber Panas</h2></summary>
<p><strong>Catatan:</strong> Menggunakan faktor pengintegrasi saat $T_a(t)$ berubah terhadap waktu.</p>

  <details>
  <summary><h3>A. PD linier tak homogen dengan $T_a(t)$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 4.A — PD linier tak homogen dengan $T_a(t)$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan menggunakan faktor pengintegrasi $\mu(t) = e^{kt}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama PD linier tak homogen dengan $T_a(t)$: Bentuk $T' + kT = kT_a(t) + q(t)$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika suhu ruang berubah harian atau ada pemanas internal, solusi mengandung integral konvolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T(t) = e^{-kt}\left(T_0 + \int_0^t e^{ks} [k T_a(s) + q(s)]\,ds\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan pemanas internal konstan $q=1,2^\circ$C/menit dan $k=0,06$/menit di ruang $25^\circ$C, suhu tunak naik menjadi $25 + 1,2/0,06 = 45^\circ$C! Latihan: Tentukan suhu tunak jika $q=0,6^\circ$C/menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memerlukan metode faktor pengintegrasi orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitkan langsung ke cabang PD orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $k$ di depan $T_a(s)$ saat mengintegralkan.</p>
  </details>

  <details>
  <summary><h3>B. Suhu lingkungan sinusoidal (siang-malam)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 4.B — Suhu lingkungan sinusoidal (siang-malam) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan solusi tunak periodik dan keterlambatan fasa (<em>phase lag</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Suhu lingkungan sinusoidal (siang-malam): Model $T_a(t) = T_m + A\cos(\omega t)$ untuk bangunan atau kolam. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu dalam ruangan ikut berosilasi pada frekuensi sama tetapi amplitudonya mengecil dan fasanya tertinggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T_{\text{tunak}}(t) = T_m + \frac{kA}{\sqrt{k^2 + \omega^2}} \cos(\omega t - \phi), \quad \phi = \arctan(\omega/k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $k=\omega$, amplitudo dalam ruangan turun ke $A/\sqrt{2} \approx 0,707A$ dan puncak suhu tertinggal tepat $45^\circ$ (3 jam untuk siklus 24 jam). Latihan: Hitung peredaman bila dinding tebal membuat $k=0,2\omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi matematis identik dengan filter <em>low-pass</em> RC (Buku 39 Bab 13.A).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kesatuan lintas disiplin fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak suhu dalam ruangan selalu serentak dengan puncak terik matahari.</p>
  </details>

  <details>
  <summary><h3>C. Pemanasan bertahap dengan termostat</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 4.C — Pemanasan bertahap dengan termostat pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan terpisah saat pemanas aktif ($q \gt 0$) dan mati ($q = 0$).</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Pemanasan bertahap dengan termostat: Model <em>on-off</em> sederhana sebagai pembanding kontrol suhu. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Termostat menjaga suhu dalam pita $[T_{\min}, T_{\max}]$ lewat peralihan dua solusi eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T' = -k(T - T_a) + q \cdot \mathbf{1}_{\text{ON}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruangan dingin $15^\circ$C memanas menuju $25^\circ$C; saat menyentuh $22^\circ$C pemanas mati lalu turun ke $20^\circ$C sebelum menyala kembali. Latihan: Jelaskan mengapa celah <em>hysteresis</em> $2^\circ$C mencegah sakelar cepat rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar kontrol bangunan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi <em>piecewise</em> ke otomasi sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira termostat ideal mematikan/menyalakan tanpa jeda pita mati.</p>
  </details>

  <details>
  <summary><h3>D. Perpindahan panas dua benda bersentuhan</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 4.D — Perpindahan panas dua benda bersentuhan pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan suhu kesetimbangan akhir rata-rata berbobot kapasitas panas.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Perpindahan panas dua benda bersentuhan: Sistem kopel $T_1' = -k_1(T_1-T_2)$ dan $T_2' = k_2(T_1-T_2)$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa rugi ke luar, energi total $C_1 T_1 + C_2 T_2$ kekal sehingga $T_{\infty} = (C_1 T_{1,0}+C_2 T_{2,0})/(C_1+C_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T_{\infty} = \frac{C_1 T_{1,0} + C_2 T_{2,0}}{C_1 + C_2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Air panas 1 kg ($90^\circ$C) dicampur air dingin 1 kg ($20^\circ$C) berujung di $55^\circ$C; jika air dingin 3 kg, $T_{\infty} = (90+60)/4 = 37,5^\circ$C. Latihan: Hitung $T_{\infty}$ bila $C_1=2C_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi halus menuju sistem PD linier orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitkan dengan sistem tangki seri Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetik $(T_1+T_2)/2$ tanpa menimbang kapasitas panas.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan model termal</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 4.E — Ringkasan perbandingan model termal pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel keputusan antara Newton murni, $T_a(t)$, dua benda, dan radiasi.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Ringkasan perbandingan model termal: Memilih model tepat sesuai kondisi lingkungan dan sumber panas. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih model paling sederhana yang masih memenuhi galat target rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Pemilihan model} = f(\text{variasi } T_a, \text{sumber internal}, \text{rentang } T)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk suhu ruangan $15$–$95^\circ$C tanpa pemanas internal, Newton murni sudah memadai; untuk oven industri $800^\circ$C, sertakan suku $T^4$. Latihan: Tentukan model terbaik untuk suhu kopi di termos.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok termal sebelum berpindah ke model campuran tangki.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model kompleks saat data parameter saja tidak tersedia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Model Tangki Campuran Volume Tetap</h2></summary>
<p><strong>Catatan:</strong> Keseimbangan massa zat terlarut saat laju masuk sama dengan laju keluar ($r_{\text{in}} = r_{\text{out}}$).</p>

  <details>
  <summary><h3>A. Persamaan neraca massa</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 5.A — Persamaan neraca massa pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun $dQ/dt = r_{\text{in}} c_{\text{in}} - r_{\text{out}} (Q/V)$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Persamaan neraca massa: Laju perubahan jumlah zat $dQ/dt = \text{laju masuk} - \text{laju keluar}$. Rujukan bab: [S1] Ch. 2.3, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi pencampuran sempurna (<em>well-mixed</em>) memastikan konsentrasi keluar tepat sama dengan $Q(t)/V$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{dQ}{dt} = r_{\text{in}} c_{\text{in}} - r_{\text{out}} \frac{Q}{V}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $V=100$ L, $r=5$ L/menit, $c_{\text{in}}=0,5$ kg/L: PD menjadi $Q' + 0,05Q = 2,5$ kg/menit. Latihan: Tentukan laju keluar saat $Q=20$ kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi zat terlarut seragam seketika di seluruh tangki.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi seluruh Bab 5–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis konsentrasi keluar sebagai konstanta padahal berubah terhadap $t$.</p>
  </details>

  <details>
  <summary><h3>B. Solusi eksponensial volume konstan</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 5.B — Solusi eksponensial volume konstan pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah zat terlarut $Q(t)$ dan konsentrasi $c(t)=Q(t)/V$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Solusi eksponensial volume konstan: Menyelesaikan $Q(t) = V c_{\text{in}} + (Q_0 - V c_{\text{in}})e^{-t/\tau}$. Rujukan bab: [S1] Ch. 2.3, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu tangki adalah waktu tinggal hidraulik $\tau = V/r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q(t) = V c_{\text{in}} + (Q_0 - V c_{\text{in}}) e^{-(r/V)t}, \qquad \tau = \frac{V}{r}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $Q_0=10$ kg menuju setimbang $Q_{\text{eq}}=50$ kg ($\tau=20$ menit), pada $t=20$ menit diperoleh $Q(20) \approx 35,28$ kg. Latihan: Hitung konsentrasi $c(20)$ dalam kg/L.</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi matematis identik dengan pengisian RC dan pendinginan Newton.</p>
  <h4>Keterkaitan</h4>
  <p>Dapat langsung diuji silang dengan rumus Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $Q$ dengan volume $V$ saat diminta konsentrasi.</p>
  </details>

  <details>
  <summary><h3>C. Waktu mencapai konsentrasi target</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 5.C — Waktu mencapai konsentrasi target pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung durasi pembilasan atau pengayaan tangki.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu mencapai konsentrasi target: Membalik rumus untuk mencari $t$ saat $Q(t) = Q_{\text{target}}$. Rujukan bab: [S1] Ch. 2.3, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $Q_{\text{eq}} = V c_{\text{in}}$ menentukan batas asimtotik yang tidak dapat dilewati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t = -\frac{V}{r} \ln\left(\frac{Q_{\text{target}} - Q_{\text{eq}}}{Q_0 - Q_{\text{eq}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki mencapai 40 kg garam ($c=0,4$ kg/L) pada $t = -20\ln(10/40) \approx 27,73$ menit. Latihan: Hitung waktu pembilasan dari 50 kg menjadi 10 kg dengan air murni ($c_{\text{in}}=0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penting pada operasi pembersihan tangki (CIP).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran praktis $\tau = V/r$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap waktu pengisian linear $Q_0 + (r c_{\text{in}})t$.</p>
  </details>

  <details>
  <summary><h3>D. Waktu tinggal hidraulik (HRT)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 5.D — Waktu tinggal hidraulik (HRT) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasi $5\tau$ sebagai waktu penggantian 99,3% isi tangki.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu tinggal hidraulik (HRT): Makna fisis $\tau = V/r$ dalam teknik kimia dan pengolahan air. Rujukan bab: [S1] Ch. 2.3, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan debit $r$ separuh langsung menggandakan waktu pencapaian kesetimbangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{HRT} = \frac{V}{r}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki 100 L berdebit 5 L/menit punya HRT = 20 menit; butuh sekitar $5\times 20 = 100$ menit untuk mencapai 99,3% kondisi baru. Latihan: Berapa debit agar HRT turun ke 10 menit?</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep fundamental reaktor CSTR (Continuous Stirred-Tank Reactor).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada reaksi kimia kontinu Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rasio menjadi $r/V$ sebagai satuan waktu.</p>
  </details>

  <details>
  <summary><h3>E. Konsentrasi masuk berubah-ubah $c_{\text{in}}(t)$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 5.E — Konsentrasi masuk berubah-ubah $c_{\text{in}}(t)$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor pengintegrasi $e^{(r/V)t}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Konsentrasi masuk berubah-ubah $c_{\text{in}}(t)$: Menangani aliran masuk berpulsa atau sinusoidal. Rujukan bab: [S1] Ch. 2.3, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki berfungsi sebagai peredam (<em>buffer</em>) alami terhadap fluktuasi konsentrasi masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q' + \frac{r}{V} Q = r c_{\text{in}}(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fluktuasi cepat di saluran masuk teredam oleh tangki bervolume besar $\tau = V/r$ besar. Latihan: Tulis bentuk solusi jika $c_{\text{in}}$ berupa fungsi langkah di $t=10$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan pengolahan limbah ke teori filter sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Analogi langsung dengan Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketergantungan waktu di ruas kanan saat mengintegralkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Model Tangki Volume Berubah</h2></summary>
<p><strong>Catatan:</strong> Saat debit masuk tidak sama dengan debit keluar ($V(t) = V_0 + (r_{\text{in}} - r_{\text{out}})t$).</p>

  <details>
  <summary><h3>A. Persamaan volume terhadap waktu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 6.A — Persamaan volume terhadap waktu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari saat tangki penuh ($V=V_{\max}$) atau kosong ($V=0$).</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Persamaan volume terhadap waktu: Menentukan domain waktu fisik $0 \le t \le t_{\max}$. Rujukan bab: [S1] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume berubah linier terhadap waktu sehingga koefisien $r_{\text{out}}/V(t)$ menjadi fungsi waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $V(t) = V_0 + (r_{\text{in}} - r_{\text{out}}) t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $V_0=100$ L, $r_{\text{in}}=6$ L/menit, dan $r_{\text{out}}=4$ L/menit, maka $V(t)=100+2t$ L; tangki 200 L akan penuh di $t=50$ menit. Latihan: Kapan tangki kosong jika $r_{\text{in}}=4$ dan $r_{\text{out}}=6$?</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi PD hanya bermakna fisik selama $0 \lt V(t) \le V_{\max}$.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dicek sebelum menghitung faktor pengintegrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai solusi tangki hingga meluap atau bernilai volume negatif.</p>
  </details>

  <details>
  <summary><h3>B. Faktor pengintegrasi untuk $V(t)$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 6.B — Faktor pengintegrasi untuk $V(t)$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan PD linier berkoefisien tak konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Faktor pengintegrasi untuk $V(t)$: Menurunkan $\mu(t) = [V_0 + \Delta r\,t]^{r_{\text{out}}/\Delta r}$. Rujukan bab: [S1] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat faktor pengintegrasi adalah rasio $r_{\text{out}}/(r_{\text{in}}-r_{\text{out}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{dQ}{dt} + \frac{r_{\text{out}}}{V_0 + \Delta r\,t} Q = r_{\text{in}} c_{\text{in}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $r_{\text{in}}=6, r_{\text{out}}=4$ ($\Delta r=2$), pangkat faktor pengintegrasi tepat $4/2 = 2$, sehingga $\mu(t) = (100+2t)^2$. Latihan: Tentukan $\mu(t)$ bila $r_{\text{in}}=4, r_{\text{out}}=6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus istimewa $\Delta r=0$ kembali ke eksponensial Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Uji keterampilan faktor pengintegrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan eksponensial $e^{(r_{\text{out}}/V_0)t}$ saat volume berubah.</p>
  </details>

  <details>
  <summary><h3>C. Contoh tangki mengisi sampai penuh</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 6.C — Contoh tangki mengisi sampai penuh pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $Q(t_{\text{penuh}})$ dan konsentrasi akhirnya.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Contoh tangki mengisi sampai penuh: Menghitung jumlah garam tepat saat air mencapai bibir atas. Rujukan bab: [S1] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi langsung dari $\frac{d}{dt}[\mu Q] = \mu r_{\text{in}} c_{\text{in}}$ memberi solusi aljabar bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q(t) = c_{\text{in}} V(t) + \left(Q_0 - c_{\text{in}} V_0\right)\left(\frac{V_0}{V(t)}\right)^{r_{\text{out}}/\Delta r}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $V_0=100, Q_0=10, c_{\text{in}}=0,5, r_{\text{in}}=6, r_{\text{out}}=4$: saat penuh $V=200$ L diperoleh $Q = 100 + (10-50)(1/2)^2 = 90$ kg ($c=0,45$ kg/L). Latihan: Cek hasil saat $t=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ringkas berlaku selama $c_{\text{in}}$ konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Mudah diverifikasi dengan substitusi $t=0$.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik rasio $V_0/V(t)$ menjadi $V(t)/V_0$.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku konsentrasi saat tangki hampir kosong</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 6.D — Perilaku konsentrasi saat tangki hampir kosong pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan apakah konsentrasi mendekati $c_{\text{in}}$ atau meledak.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Perilaku konsentrasi saat tangki hampir kosong: Menganalisis limit $Q(t)/V(t)$ ketika $V(t) \to 0^+$. Rujukan bab: [S1] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $\Delta r \lt 0$, rasio $-r_{\text{out}}/\Delta r \gt 1$ sehingga suku transien lenyap cepat mendekati $c_{\text{in}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\lim_{V \to 0^+} \frac{Q(t)}{V(t)} = c_{\text{in}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski volume menyusut menuju nol, konsentrasi larutan tetap terbatas pada $c_{\text{in}}$ (tidak menjadi tak hingga). Latihan: Cek nilai eksak $Q(t)$ di $V=10$ L bila $r_{\text{in}}=4, r_{\text{out}}=6, c_{\text{in}}=0,5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus kondisi aliran masuk tidak nol.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir limit $0/0$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konsentrasi meledak karena penyebut $V \to 0$.</p>
  </details>

  <details>
  <summary><h3>E. Validasi dengan neraca massa numerik</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 6.E — Validasi dengan neraca massa numerik pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan estimasi awal terhadap rumus analitik Bab 6.C.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Validasi dengan neraca massa numerik: Uji satu langkah kecil Euler $\Delta Q \approx (r_{\text{in}} c_{\text{in}} - r_{\text{out}} Q/V)\Delta t$. Rujukan bab: [S1] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Euler 1–2 langkah memverifikasi cepat apakah tanda dan skala rumus analitik sudah masuk akal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q_{n+1} = Q_n + \Delta t\left(r_{\text{in}} c_{\text{in}} - r_{\text{out}} \frac{Q_n}{V_n}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $t=0$ ($Q_0=10, V_0=100$), laju awal $= 6(0,5) - 4(0,1) = 2,6$ kg/menit; dalam $\Delta t=1$ menit, $Q(1) \approx 12,6$ kg. Latihan: Bandingkan dengan rumus analitik pada $t=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jaring pengaman cepat dari kesalahan aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembaruan $V_{n+1}$ tiap langkah Euler.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Tangki Campuran Berseri</h2></summary>
<p><strong>Catatan:</strong> Dua tangki terhubung berurutan menghasilkan sistem PD linier segitiga.</p>

  <details>
  <summary><h3>A. Keluaran tangki 1 menjadi masukan tangki 2</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 7.A — Keluaran tangki 1 menjadi masukan tangki 2 pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan secara berurutan tanpa harus mendiagonalisasi matriks.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Keluaran tangki 1 menjadi masukan tangki 2: Menulis $Q_1' = -k_1 Q_1$ dan $Q_2' = k_1 Q_1 - k_2 Q_2$. Rujukan bab: [S1] Ch. 7.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena aliran hanya satu arah, $Q_1(t)$ diselesaikan dulu lalu disubstitusikan ke PD $Q_2(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q_1' = -k_1 Q_1, \qquad Q_2' + k_2 Q_2 = k_1 Q_1(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua tangki 100 L berseri berdebit 5 L/menit ($k_1=k_2=0,05$/menit): zat awal 50 kg di tangki 1 menghasilkan $Q_1(t)=50e^{-0,05t}$ kg. Latihan: Tulis PD bagi $Q_2(t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aliran balik (<em>recycle</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Struktur identik dengan reaksi seri $A \to B \to C$ di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laju masuk tangki 2 sebagai $k_2 Q_1$ alih-alih $k_1 Q_1$.</p>
  </details>

  <details>
  <summary><h3>B. Solusi kasus laju sama ($k_1 = k_2 = k$)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 7.B — Solusi kasus laju sama ($k_1 = k_2 = k$) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan waktu puncak zat di tangki kedua ($t_{\text{puncak}} = 1/k$).</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Solusi kasus laju sama ($k_1 = k_2 = k$): Munculnya faktor $t$ pada $Q_2(t) = Q_{1,0} k t\,e^{-kt}$. Rujukan bab: [S1] Ch. 7.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika kedua tangki identik, jumlah zat di tangki kedua naik lalu turun mengikuti bentuk gamma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q_2(t) = Q_{1,0} k t\, e^{-kt}, \qquad t_{\max} = \frac{1}{k}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $Q_{1,0}=50$ kg dan $k=0,05$/menit, puncak zat di tangki 2 tercapai di $t=20$ menit sebesar $50 e^{-1} \approx 18,39$ kg! Latihan: Cek jumlah $Q_1+Q_2$ di $t=20$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi matematis identik dengan <em>critically damped</em> Buku 39 Bab 5.B.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pembagian nol $k_2-k_1$.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $1/(k_2-k_1)$ saat $k_1=k_2$.</p>
  </details>

  <details>
  <summary><h3>C. Solusi kasus laju berbeda ($k_1 \neq k_2$)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 7.C — Solusi kasus laju berbeda ($k_1 \neq k_2$) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Q_2(t)$ dan titik puncaknya $t_{\max} = \frac{\ln(k_1/k_2)}{k_1-k_2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Solusi kasus laju berbeda ($k_1 \neq k_2$): Selisih dua eksponensial yang selalu positif. Rujukan bab: [S1] Ch. 7.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan tangki besar-kecil maupun kecil-besar memberi puncak berbeda meski total waktu tinggal sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q_2(t) = \frac{k_1 Q_{1,0}}{k_2 - k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k_1=0,1, k_2=0,05, Q_{1,0}=1,0$: puncak tercapai di $t_{\max} = 13,86$ menit sebesar $Q_{2,\max} = 0,500$. Latihan: Verifikasi tanda positif pembilang dan penyebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sama persis untuk reaksi kimia seri Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi rumus antar-aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda sehingga menghasilkan konsentrasi negatif.</p>
  </details>

  <details>
  <summary><h3>D. Tangki berumpan balik (<em>recycle</em>)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 7.D — Tangki berumpan balik (<em>recycle</em>) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati munculnya matriks sistem $2\times 2$ penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Tangki berumpan balik (<em>recycle</em>): Pengantar sistem kopel penuh saat sebagian keluaran tangki 2 kembali ke tangki 1. Rujukan bab: [S1] Ch. 7.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus balik menghubungkan kedua PD secara dua arah sehingga memerlukan nilai eigen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{d\mathbf{Q}}{dt} = A \mathbf{Q}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua tangki 100 L tertutup dengan laju transfer timbal balik 5 L/mnt ($k=0,05$), nilai eigen matriks adalah $\lambda_1=0$ dan $\lambda_2=-0,10$/mnt. Latihan: Mengapa $\det(A)=0$ saat sistem tertutup?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual menuju sistem PD linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 40 ke cabang Sistem PD Linier.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menyelesaikan satu per satu saat ada umpan balik.</p>
  </details>

  <details>
  <summary><h3>E. Efek perataan konsentrasi seri</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 7.E — Efek perataan konsentrasi seri pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan distribusi waktu tinggal (RTD).</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Efek perataan konsentrasi seri: Mengapa dua tangki 50 L berseri lebih stabil terhadap lonjakan daripada satu tangki 100 L. Rujukan bab: [S1] Ch. 7.1, [S2] Ch. 1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki berseri mempersempit puncak penyebaran zat dibandingkan satu tangki tunggal bervolume sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Variansi waktu tinggal turun oleh faktor } \frac{1}{N}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $N=4$ tangki seri kecil, variansi waktu tinggal hanya $1/4$ dari satu tangki besar bervolume total sama. Latihan: Jelaskan dampaknya terhadap mutu produk kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip penting perancangan instalasi pengolahan air.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok tangki campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira volume total sama selalu menghasilkan respons transien sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengantar Kinetika Reaksi Kimia</h2></summary>
<p><strong>Catatan:</strong> Hukum laju reaksi, koefisien stoikiometri, dan orde reaksi dasar.</p>

  <details>
  <summary><h3>A. Definisi laju reaksi dan stoikiometri</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 8.A — Definisi laju reaksi dan stoikiometri pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan laju konsisten terhadap koefisien reaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Definisi laju reaksi dan stoikiometri: Menghubungkan $r = -\frac{1}{a}\frac{d[A]}{dt} = \frac{1}{b}\frac{d[B]}{dt}$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda negatif diberikan untuk reaktan (berkurang) dan tanda positif untuk produk (bertambah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $aA \to bB \implies -\frac{1}{a}\frac{d[A]}{dt} = \frac{1}{b}\frac{d[B]}{dt}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaksi $2A \to B$, jika $[A]$ turun $0,4$ M/menit, maka $[B]$ terbentuk sebesar $0,2$ M/menit. Latihan: Tulis hubungan laju untuk $N_2 + 3H_2 \to 2NH_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus reaktor batch bervolume tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi seluruh Bab 9–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagian koefisien stoikiometri saat menghitung laju produk.</p>
  </details>

  <details>
  <summary><h3>B. Hukum laju pangkat ($r = k[A]^n$)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 8.B — Hukum laju pangkat ($r = k[A]^n$) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan satuan konstanta laju $k$ sesuai orde $n$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Hukum laju pangkat ($r = k[A]^n$): Membedakan orde reaksi $n=0, 1, 2$ dari koefisien stoikiometri. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde reaksi $n$ ditentukan dari eksperimen, tidak selalu sama dengan koefisien stoikiometri persamaan setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[k] = \text{M}^{1-n}\,\text{s}^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Orde 0 bersatuan $\text{M/s}$; orde 1 bersatuan $\text{s}^{-1}$; orde 2 bersatuan $\text{M}^{-1}\text{s}^{-1}$. Latihan: Tentukan satuan $k$ untuk reaksi orde 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji dimensi sangat cepat menangkap kesalahan rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di seluruh contoh Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua konstanta laju $k$ bersatuan sama.</p>
  </details>

  <details>
  <summary><h3>C. Konversi reaksi $X$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 8.C — Konversi reaksi $X$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan target produksi 90% menjadi nilai $X=0,9$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Konversi reaksi $X$: Menyatakan $[A] = [A]_0(1 - X)$ dalam fraksi konversi $0 \le X \le 1$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi konversi menstandarkan perbandingan kemajuan reaksi di berbagai konsentrasi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $X = \frac{[A]_0 - [A]}{[A]_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat $[A]$ turun dari $2,0$ M menjadi $0,5$ M, fraksi konversinya adalah $X = (2-0,5)/2 = 0,75$ (75%). Latihan: Hitung $[A]$ bila $X=0,95$ dan $[A]_0=2,0$ M.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk standar pada buku teknik reaksi kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan perbandingan orde 0, 1, dan 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konversi $X$ boleh melebihi angka 1.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan orde dari grafik linier</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 8.D — Menentukan orde dari grafik linier pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde terbaik berdasarkan kelinieran data.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Menentukan orde dari grafik linier: Uji garis lurus: $[A]$ vs $t$ (orde 0), $\ln[A]$ vs $t$ (orde 1), $1/[A]$ vs $t$ (orde 2). Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap orde reaksi memiliki satu transformasi sumbu vertikal yang mengubah kurva menjadi garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $n=0: [A]; \quad n=1: \ln[A]; \quad n=2: \frac{1}{[A]}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tabel data memberi $1/[A]$ naik persis $0,5, 1,0, 1,5$ tiap 10 menit, reaksi dipastikan berorde dua! Latihan: Apa transformasi untuk memeriksa reaksi orde satu?</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik diagnostik tercepat pada analisis kinetika.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai penuh di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak orde hanya dari satu pengamatan sesaat.</p>
  </details>

  <details>
  <summary><h3>E. Reaksi elementer vs bertahap</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 8.E — Reaksi elementer vs bertahap pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran tahap penentu laju (<em>rate-determining step</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Reaksi elementer vs bertahap: Kapan orde reaksi boleh langsung dibaca dari stoikiometri. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya reaksi elementer satu tahap yang hukum lajunya sesuai langsung dengan koefisien stoikiometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Tahap paling lambat} \implies \text{mengendalikan laju total}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila tahap pertama cepat dan tahap kedua sangat lambat, konstanta laju keseluruhan ditentukan oleh hambatan tahap kedua. Latihan: Mengapa banyak reaksi nyata memiliki orde pecahan?</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep penting agar tidak salah memodelkan reaksi kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pengantar kinetika.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyamakan orde dengan angka koefisien reaksi total.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Reaksi Orde Nol</h2></summary>
<p><strong>Catatan:</strong> Laju reaksi konstan yang tidak bergantung pada konsentrasi reaktan ($d[A]/dt = -k_0$).</p>

  <details>
  <summary><h3>A. PD dan solusi linier</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 9.A — PD dan solusi linier pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $[A](t) = [A]_0 - k_0 t$ beserta waktu habis total.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama PD dan solusi linier: Integrasi langsung menghasilkan garis lurus menurun hingga habis. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada reaksi orde nol, reaktan dapat benar-benar habis 100% dalam waktu berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[A](t) = [A]_0 - k_0 t, \qquad t_{\text{habis}} = \frac{[A]_0}{k_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $[A]_0=2,0$ M dan $k_0=0,1$ M/menit, reaksi habis tuntas di $t=20,0$ menit! Latihan: Hitung konsentrasi pada $t=12$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi hanya sah secara fisik untuk $0 \le t \le [A]_0/k_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Berbeda tajam dengan orde 1 yang hanya mendekati nol asimtotik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan rumus menghasilkan konsentrasi negatif setelah $t_{\text{habis}}$.</p>
  </details>

  <details>
  <summary><h3>B. Waktu paruh orde nol</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 9.B — Waktu paruh orde nol pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa tiap paruh berikutnya berlangsung makin cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu paruh orde nol: Rumus $t_{1/2} = [A]_0 / (2k_0)$ yang sebanding dengan $[A]_0$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan orde satu, waktu paruh reaksi orde nol menyusut separuh setiap kali konsentrasi berkurang separuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{1/2} = \frac{[A]_0}{2k_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $2,0$ M ke $1,0$ M butuh 10,0 menit, tetapi dari $1,0$ M ke $0,5$ M hanya butuh 5,0 menit! Latihan: Hitung waktu dari $0,5$ M ke $0,25$ M.</p>
  <h4>Batas Cakupan</h4>
  <p>Ciri khas penting untuk membedakan orde 0 vs orde 1.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua waktu paruh bebas dari konsentrasi awal.</p>
  </details>

  <details>
  <summary><h3>C. Contoh katalisis permukaan jenuh</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 9.C — Contoh katalisis permukaan jenuh pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan batas jenuh situs aktif dengan laju maksimum konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Contoh katalisis permukaan jenuh: Mengapa enzim atau katalis padat memicu kinetika orde nol pada konsentrasi tinggi. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika seluruh situs katalis penuh, menambah reaktan tidak lagi mempercepat laju reaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $r = \frac{V_{\max} [S]}{K_m + [S]} \xrightarrow{[S] \gg K_m} V_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada metabolisme obat tertentu (mis. etanol) ketika enzim jenuh, konsentrasi turun linier dengan laju konstan per jam. Latihan: Apa yang terjadi saat $[S] \ll K_m$?</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan menuju kinetika Michaelis–Menten di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena nyata orde nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira laju konstan berlaku hingga nol tanpa transisi ke orde satu.</p>
  </details>

  <details>
  <summary><h3>D. Pembentukan produk orde nol</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 9.D — Pembentukan produk orde nol pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan kurva naik linier produk dan batas datarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Pembentukan produk orde nol: Menghitung $[B](t) = [B]_0 + k_0 t$ selama reaktan masih tersedia. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Begitu reaktan $A$ habis pada $t_{\text{habis}}$, konsentrasi produk $B$ langsung mendatar konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[B](t) = [B]_0 + \min(k_0 t,\; [A]_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $[B]_0=0, [A]_0=2,0, k_0=0,1$, produk mencapai 2,0 M tepat di menit ke-20 lalu mendatar seterusnya. Latihan: Tulis grafik sketsa $[A](t)$ dan $[B](t)$ berpasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kekekalan massa $[A]+[B]=[A]_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Format sama dipakai pada Bab 10–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar $[B]$ terus naik setelah menit ke-20.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tanda uji orde nol</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 9.E — Ringkasan tanda uji orde nol pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi ciri data reaksi orde nol lewat kemiringan konstan, hubungan $t_{1/2} \propto [A]_0$, dan waktu habis berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Ringkasan tanda uji orde nol: Tiga identitas utama untuk mengenali data orde nol. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek rasio dua waktu paruh berurutan langsung membedakan orde 0, 1, dan 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{1/2}^{(2)} = \frac{1}{2} t_{1/2}^{(1)} \implies \text{orde nol}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika penurunan 100% ke 50% butuh 10 menit dan 50% ke 25% butuh 5 menit, rasionya tepat $1/2$ (orde nol). Latihan: Bandingkan rasio tersebut untuk orde 1 dan 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Alat diagnostik cepat tanpa regresi rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan orde nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa perubahan waktu paruh pada data beruntun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Reaksi Orde Satu</h2></summary>
<p><strong>Catatan:</strong> Model eksponensial universal untuk peluruhan radioaktif, kimia, dan farmakokinetika.</p>

  <details>
  <summary><h3>A. PD dan solusi eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 10.A — PD dan solusi eksponensial pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sisa konsentrasi pada waktu $t$ sembarang.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama PD dan solusi eksponensial: Menyelesaikan $d[A]/dt = -k_1[A]$ menjadi $[A](t) = [A]_0 e^{-k_1 t}$. Rujukan bab: [S1] Ch. 2.1, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju reaksi sebanding langsung dengan jumlah reaktan yang masih tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[A](t) = [A]_0 e^{-k_1 t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $[A]_0=2,0$ M dan $k_1=0,05$/menit: pada $t=20$ menit tersisa $0,7358$ M, pada $t=40$ menit tersisa $0,2707$ M. Latihan: Hitung konversi $X$ di $t=20$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur identik dengan peluruhan RC dan pendinginan Newton.</p>
  <h4>Keterkaitan</h4>
  <p>Dapat diterapkan pula pada peluruhan radioaktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rumus orde satu menjadi linier.</p>
  </details>

  <details>
  <summary><h3>B. Waktu paruh konstan $t_{1/2} = \ln 2 / k_1$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 10.B — Waktu paruh konstan $t_{1/2} = \ln 2 / k_1$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah waktu paruh yang dibutuhkan untuk mencapai konversi target.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu paruh konstan $t_{1/2} = \ln 2 / k_1$: Membuktikan ketidaktergantungan $t_{1/2}$ terhadap $[A]_0$. Rujukan bab: [S1] Ch. 2.1, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya reaksi orde satu yang memiliki waktu paruh konstan sepanjang proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{1/2} = \frac{\ln 2}{k_1} \approx \frac{0,6931}{k_1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k_1=0,05$/menit, $t_{1/2} \approx 13,86$ menit baik saat mulai dari $2,0$ M maupun dari $0,2$ M! Latihan: Berapa menit untuk mencapai konversi 93,75% (4 kali waktu paruh)?</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna pada perhitungan dosis obat dan karbon-14.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konsentrasi awal dua kali lipat menggandakan waktu paruh.</p>
  </details>

  <details>
  <summary><h3>C. Waktu mencapai konversi 90% dan 99%</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 10.C — Waktu mencapai konversi 90% dan 99% pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa $t_{99} = 2 t_{90}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu mencapai konversi 90% dan 99%: Menghitung $t_{90} = \ln(10)/k_1$ dan $t_{99} = \ln(100)/k_1$. Rujukan bab: [S1] Ch. 2.1, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan 9% terakhir (90% ke 99%) butuh waktu tepat sama dengan menghilangkan 90% pertama!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{90\%} = \frac{\ln 10}{k_1} \approx \frac{2,303}{k_1}, \qquad t_{99\%} = 2\,t_{90\%}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $k_1=0,05$/menit, konversi 90% tercapai di $46,1$ menit dan 99% di $92,1$ menit. Latihan: Hitung waktu mencapai konversi 99,9%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelajaran praktis dalam pemurnian dan pembersihan limbah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengungkap mahalnya mengejar konversi mendekati 100%.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka sisa 10% selesai dalam 1/9 waktu.</p>
  </details>

  <details>
  <summary><h3>D. Pembentukan produk orde satu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 10.D — Pembentukan produk orde satu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kekekalan $[A](t) + [B](t) = [A]_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Pembentukan produk orde satu: Menghitung $[B](t) = [A]_0(1 - e^{-k_1 t})$. Rujukan bab: [S1] Ch. 2.1, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk tumbuh cepat di awal lalu melandai asimtotik mendekati $[A]_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[B](t) = [A]_0(1 - e^{-k_1 t})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=20$ menit dengan $[A]_0=2,0, k_1=0,05$: $[A]=0,7358$ M dan $[B]=1,2642$ M (jumlah tepat $2,0000$ M). Latihan: Kapan $[A](t) = [B](t)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi reaksi satu arah tak bolak-balik ($A \to B$).</p>
  <h4>Keterkaitan</h4>
  <p>Reaksi reversibel dibahas pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva produk naik lurus tanpa melandai.</p>
  </details>

  <details>
  <summary><h3>E. Contoh peluruhan obat (farmakokinetika)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 10.E — Contoh peluruhan obat (farmakokinetika) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $[C](t) = C_0 e^{-k_e t}$ untuk obat intravena tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Contoh peluruhan obat (farmakokinetika): Menentukan selang pemberian dosis dari waktu paruh eliminasi. Rujukan bab: [S1] Ch. 2.1, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tubuh mengeliminasi banyak obat mengikuti kinetika orde satu dengan $t_{1/2}$ karakteristik tiap senyawa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $k_e = \frac{\ln 2}{t_{1/2}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Obat dengan $t_{1/2}=6$ jam ($k_e \approx 0,1155$/jam) menyisakan 25% dosis awal setelah 12 jam. Latihan: Berapa sisa persen setelah 18 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi lintas disiplin biomedis.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keuniversalan PD orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh obat hilang total tepat pada $t=t_{1/2}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Reaksi Orde Dua</h2></summary>
<p><strong>Catatan:</strong> Persamaan non-linier terpisahkan $d[A]/dt = -k_2[A]^2$ dan perlambatan ekor panjang.</p>

  <details>
  <summary><h3>A. Solusi terintegrasi $1/[A] = 1/[A]_0 + k_2 t$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 11.A — Solusi terintegrasi $1/[A] = 1/[A]_0 + k_2 t$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $[A](t) = [A]_0 / (1 + k_2 [A]_0 t)$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Solusi terintegrasi $1/[A] = 1/[A]_0 + k_2 t$: Pemisahan variabel menghasilkan hubungan linier untuk kebalikan konsentrasi. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $1/[A]$ terhadap $t$ membentuk garis lurus bergradien positif $k_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{1}{[A](t)} = \frac{1}{[A]_0} + k_2 t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $[A]_0=2,0$ M dan $k_2=0,05\text{ M}^{-1}\text{menit}^{-1}$: pada $t=20$ menit diperoleh $[A] = 2/(1+2) = 0,6667$ M. Latihan: Hitung $[A]$ di $t=50$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus tipe $2A \to P$ atau $A+B \to P$ dengan $[A]_0=[B]_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan perilaku non-linier pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa pangkat dua sehingga memakai eksponensial.</p>
  </details>

  <details>
  <summary><h3>B. Waktu paruh orde dua</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 11.B — Waktu paruh orde dua pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan setiap paruh berikutnya memakan waktu dua kali lebih lama.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu paruh orde dua: Rumus $t_{1/2} = 1/(k_2 [A]_0)$ berbanding terbalik dengan $[A]_0$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi awal tinggi membuat reaksi orde dua melesat cepat di awal namun sangat lamban di ekor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{1/2} = \frac{1}{k_2 [A]_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $[A]_0=2,0, k_2=0,05$: dari $2,0$ ke $1,0$ M butuh 10,0 menit, lalu dari $1,0$ ke $0,5$ M butuh 20,0 menit! Latihan: Berapa menit dari $0,5$ ke $0,25$ M?</p>
  <h4>Batas Cakupan</h4>
  <p>Kebalikan langsung sifat orde nol.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci diagnostik tiga orde di subbab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira waktu paruh kedua sama dengan waktu paruh pertama.</p>
  </details>

  <details>
  <summary><h3>C. Reaksi bimolekular $[A]_0 \neq [B]_0$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 11.C — Reaksi bimolekular $[A]_0 \neq [B]_0$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan dalam konversi $x$ dan mengenali rasio konsentrasi.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Reaksi bimolekular $[A]_0 \neq [B]_0$: Integrasi pecahan parsial untuk $A+B \to P$ tak ekimolar. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila salah satu reaktan jauh berlebih ($[B]_0 \gg [A]_0$), reaksi menyusut menjadi <em>pseudo-first-order</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{1}{[B]_0 - [A]_0}\ln\frac{[A]_0 [B](t)}{[B]_0 [A](t)} = k_2 t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $[B]_0=10$ M sedangkan $[A]_0=0,1$ M, selama reaksi $[B]$ hampir konstan di 10 M sehingga $k_{\text{eff}} \approx 10k_2$ (orde satu semu). Latihan: Sebutkan syarat kapan $[B]$ boleh dianggap tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik penyederhanaan populer di laboratorium kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari pecahan parsial panjang saat eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $1/[A]$ saat $[A]_0 \neq [B]_0$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan grafik orde 0, 1, dan 2</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 11.D — Perbandingan grafik orde 0, 1, dan 2 pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kecepatan habis: orde 0 tercepat, orde 1 sedang, orde 2 paling lambat di ekor.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Perbandingan grafik orde 0, 1, dan 2: Menjajarkan kurva $[A](t)$ mulai dari titik $[A]_0$ dan laju awal sama. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $t$ besar, reaksi orde dua memiliki ekor sisa paling panjang dibanding orde 1 dan orde 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{1/2}^{(2)} / t_{1/2}^{(1)}: \; \text{orde 0 } (0,5), \; \text{orde 1 } (1,0), \; \text{orde 2 } (2,0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $[A]_0=2,0$ dan laju paruh pertama sama (10 menit): paruh kedua adalah 5 menit (orde 0), 10 menit (orde 1), dan 20 menit (orde 2). Latihan: Bandingkan sisa pada $t=20$ menit untuk ketiga orde.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan paling mudah diingat dalam kinetika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan tiga orde tunggal.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar rasio waktu paruh antara orde 0 dan orde 2.</p>
  </details>

  <details>
  <summary><h3>E. Contoh aplikasi pengolahan limbah orde dua</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 11.E — Contoh aplikasi pengolahan limbah orde dua pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu ekstra yang dibutuhkan saat konsentrasi mendekati baku mutu.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Contoh aplikasi pengolahan limbah orde dua: Reaksi koagulasi atau fotokatalisis tertentu dengan ekor konsentrasi rendah. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena peluruhan melambat drastis di konsentrasi rendah, waktu reaktor membesar tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{90\%} = \frac{9}{k_2 [A]_0}, \qquad t_{99\%} = \frac{99}{k_2 [A]_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversi 90% butuh 90 menit ($9/0,1$), namun menembus 99% butuh <strong>990 menit</strong> (11× lebih lama!). Latihan: Bandingkan rasio $t_{99}/t_{90}$ terhadap orde 1 (2×).</p>
  <h4>Batas Cakupan</h4>
  <p>Wawasan biaya besar untuk pemurnian limbah sangat encer.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak matematis pangkat dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan konversi 90% ke 99% hanya butuh dua kali lipat waktu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Reaksi Seri $A \to B \to C$</h2></summary>
<p><strong>Catatan:</strong> Menganalisis profil konsentrasi zat antara (<em>intermediate</em>) $B$ untuk memaksimalkan hasil.</p>

  <details>
  <summary><h3>A. Sistem persamaan reaksi berantai</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 12.A — Sistem persamaan reaksi berantai pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kekekalan total $[A]+[B]+[C]=[A]_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Sistem persamaan reaksi berantai: Tiga PD terkopel: $A'=-k_A A$, $B'=k_A A - k_B B$, $C'=k_B B$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zat antara $B$ dibentuk dari $A$ sekaligus dikonsumsi menjadi $C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[A] + [B] + [C] = [A]_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat $A$ habis ($[A] \to 0$) dan $B$ terkonversi penuh, seluruh massa awal berpindah ke produk akhir $C$. Latihan: Verifikasi jumlah ketiga ruas kanan PD sama dengan 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Identik secara matematis dengan tangki seri Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kembali rumus analitik yang sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa suku negatif $-k_B[B]$ pada persamaan $[B]'$.</p>
  </details>

  <details>
  <summary><h3>B. Waktu puncak zat antara $t_{\max}$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 12.B — Waktu puncak zat antara $t_{\max}$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{\max} = \frac{\ln(k_A/k_B)}{k_A - k_B}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Waktu puncak zat antara $t_{\max}$: Mencari waktu optimal menghentikan reaksi untuk memanen $B$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $t_{\max}$ bergantung hanya pada $k_A$ dan $k_B$, tidak bergantung pada $[A]_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{\max} = \frac{\ln(k_A / k_B)}{k_A - k_B}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k_A=0,1$ dan $k_B=0,05$/menit, puncak $B$ terjadi tepat di $t_{\max} = 13,86$ menit. Latihan: Tentukan $t_{\max}$ jika nilai $k_A$ dan $k_B$ ditukar ($0,05$ dan $0,1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dihentikan tepat waktu jika $B$ adalah produk utama.</p>
  <h4>Keterkaitan</h4>
  <p>Mirip Bab 7.C namun berorientasi optimasi panen.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $k_A-k_B$ yang menyebabkan galat besar pada $\ln$.</p>
  </details>

  <details>
  <summary><h3>C. Konsentrasi puncak $[B]_{\max}$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 12.C — Konsentrasi puncak $[B]_{\max}$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan rendemen saat $k_A \gg k_B$ vs $k_A \ll k_B$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Konsentrasi puncak $[B]_{\max}$: Evaluasi rendemen maksimum produk antara $B$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin besar rasio $k_A / k_B$, semakin tinggi puncak panen $B$ sebelum terkikis menjadi $C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[B]_{\max} = [A]_0 \left(\frac{k_B}{k_A}\right)^{k_B / (k_A - k_B)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k_A=0,1, k_B=0,05, [A]_0=1,0$: $[B]_{\max} = 0,5^1 = 0,500$ M (rendemen 50%!). Latihan: Hitung $[B]_{\max}$ jika $k_A=1,0, k_B=0,1$ ($\approx 77\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelajaran dasar optimasi selektivitas di industri kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitkan dengan katalis selektif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan suhu yang mempercepat keduanya otomatis menaikkan panen $B$.</p>
  </details>

  <details>
  <summary><h3>D. Aproksimasi keadaan tunak semu (SSA)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 12.D — Aproksimasi keadaan tunak semu (SSA) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan $[B] \approx (k_A/k_B)[A]$ sehingga $d[C]/dt \approx k_A[A]$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Aproksimasi keadaan tunak semu (SSA): Saat $k_B \gg k_A$, $[B]$ sangat kecil dan hampir konstan ($d[B]/dt \approx 0$). Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat tahap kedua jauh lebih cepat dari pertama, reaksi total dikendalikan sepenuhnya oleh $k_A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{d[B]}{dt} \approx 0 \implies [B] \approx \frac{k_A}{k_B}[A]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $k_A=0,01$ dan $k_B=1,0$, puncak $B$ tidak pernah melebihi 1% dari $[A]_0$ dan produk $C$ tumbuh seperti reaksi orde satu $k_A$. Latihan: Kapan SSA tidak sah dipakai?</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik penyederhanaan kunci pada kimia fisik dan biokimia.</p>
  <h4>Keterkaitan</h4>
  <p>Jangan digunakan tepat di sekitar $t=0$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan SSA saat $k_A$ dan $k_B$ hampir setara.</p>
  </details>

  <details>
  <summary><h3>E. Kasus batas $k_A = k_B$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 12.E — Kasus batas $k_A = k_B$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan $[B](t) = [A]_0 k t\,e^{-kt}$ dan $[B]_{\max} = [A]_0/e \approx 0,368[A]_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kasus batas $k_A = k_B$: Menangani titik singgung tanpa pembagian nol. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua laju sama persis, rendemen maksimum produk antara tepat $1/e \approx 36,8\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[B]_{\max} = \frac{[A]_0}{e} \approx 0,368\,[A]_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $k_A=k_B=0,1$/menit dan $[A]_0=2,0$ M, puncak terjadi di $t=10$ menit sebesar $0,736$ M. Latihan: Cek kesamaan dengan Bab 7.B.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kasus reaksi seri secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk reaksi reversibel Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung $\ln(1)/0$ dengan rumus umum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Reaksi Reversibel dan Paralel</h2></summary>
<p><strong>Catatan:</strong> Kesetimbangan dinamis $A \rightleftharpoons B$ serta persaingan jalur $A \to B$ vs $A \to C$.</p>

  <details>
  <summary><h3>A. Reaksi reversibel orde satu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 13.A — Reaksi reversibel orde satu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan konstanta laju relaksasi efektif $k_{\text{eff}} = k_f + k_r$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Reaksi reversibel orde satu: Sistem $A' = -k_f A + k_r B$ dengan kekekalan $A+B=A_0$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reaksi bolak-balik mendekati kesetimbangan lebih cepat karena kedua laju $k_f$ dan $k_r$ bekerja bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $[A](t) = [A]_{\text{eq}} + ([A]_0 - [A]_{\text{eq}})e^{-(k_f + k_r)t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $k_f=0,06, k_r=0,04$/menit dan $[A]_0=1,0$ M: $k_{\text{eff}}=0,10$/menit dan $[A]_{\text{eq}} = 0,4$ M ($K=k_f/k_r=1,5$). Latihan: Hitung $[B]_{\text{eq}}$ dan waktu mencapai 0,5 M.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar termodinamika kesetimbangan kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Struktur kembali identik dengan pendinginan Newton.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laju pendekatan adalah $k_f - k_r$ alih-alih $k_f + k_r$.</p>
  </details>

  <details>
  <summary><h3>B. Konstanta kesetimbangan $K = k_f / k_r$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 13.B — Konstanta kesetimbangan $K = k_f / k_r$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $K = [B]_{\text{eq}} / [A]_{\text{eq}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Konstanta kesetimbangan $K = k_f / k_r$: Menghubungkan kinetika (laju) dengan termodinamika (posisi akhir). Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat kesetimbangan tercapai, laju maju tepat sama dengan laju mundur ($k_f[A]_{\text{eq}} = k_r[B]_{\text{eq}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $K = \frac{k_f}{k_r} = \frac{[B]_{\text{eq}}}{[A]_{\text{eq}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 13.A, $[B]_{\text{eq}}=0,6$ M dan $[A]_{\text{eq}}=0,4$ M sehingga $K=1,5$. Latihan: Apa dampak katalis terhadap nilai $K$ vs $k_{\text{eff}}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Katalis mempercepat $k_f$ dan $k_r$ sama rata tanpa menggeser $K$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani PD dengan termodinamika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira katalis dapat menaikkan konversi kesetimbangan.</p>
  </details>

  <details>
  <summary><h3>C. Reaksi paralel (kompetitif)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 13.C — Reaksi paralel (kompetitif) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio produk $[B]/[C] = k_1/k_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Reaksi paralel (kompetitif): Sistem $A' = -(k_1 + k_2)A$, $B' = k_1 A$, $C' = k_2 A$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh masa lalu konsentrasi tidak memengaruhi rasio hasil bila kedua jalur berorde sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{[B](t)}{[C](t)} = \frac{k_1}{k_2} \quad (\text{bila } [B]_0=[C]_0=0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $k_1=0,08$ (produk diinginkan) dan $k_2=0,02$ (sampingan), selektivitas ke $B$ selalu tetap 80% sepanjang waktu. Latihan: Hitung waktu paruh berkurangnya $A$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar optimasi katalis selektif.</p>
  <h4>Keterkaitan</h4>
  <p>Dapat langsung dibandingkan dengan reaksi seri Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio hanya setelah $t$ tak hingga.</p>
  </details>

  <details>
  <summary><h3>D. Selektivitas pada orde berbeda</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 13.D — Selektivitas pada orde berbeda pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan strategi menjaga konsentrasi $[A]$ tetap rendah agar selektivitas tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Selektivitas pada orde berbeda: Ketika produk diinginkan berorde 1 ($k_1 A$) dan sampingan berorde 2 ($k_2 A^2$). Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio laju $r_1/r_2 = k_1/(k_2[A])$ membesar saat $[A]$ dijaga rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{r_1}{r_2} = \frac{k_1}{k_2 [A]}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan $[A]$ dari 1,0 M ke 0,1 M langsung menaikkan rasio laju pembentukan produk diinginkan sebesar <strong>10 kali lipat</strong>! Latihan: Mengapa reaktor CSTR lebih unggul untuk kasus ini?</p>
  <h4>Batas Cakupan</h4>
  <p>Pelajaran penting rekayasa proses industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinetika ke pilihan jenis reaktor.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memulai reaksi dengan konsentrasi reaktan setinggi mungkin.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pola kinetika gabungan</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 13.E — Ringkasan pola kinetika gabungan pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan skema reaksi seri, reversibel, dan paralel terhadap profil perilaku $[A], [B], [C]$ saat $t \to \infty$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Ringkasan pola kinetika gabungan: Membedakan ciri kurva seri, reversibel, dan paralel. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada seri, $B$ punya puncak; pada reversibel, $A$ berhenti di atas nol; pada paralel, $B/C$ konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Seri: } B_{\max}; \; \text{Reversibel: } A_{\text{eq}} \gt 0; \; \text{Paralel: } B/C = k_1/k_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan sekali melihat data $A$ berhenti mendatar di 0,4 M tanpa habis, analis langsung menduga reaksi reversibel. Latihan: Bagaimana membedakan paralel dari seri lewat kurva $[B](t)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok jaringan reaksi orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 14 (Arrhenius &amp; CSTR).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan reaksi macet padahal sudah mencapai kesetimbangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Persamaan Arrhenius dan Reaktor Kontinu</h2></summary>
<p><strong>Catatan:</strong> Pengaruh suhu terhadap $k(T)$ dan penggabungan neraca massa dengan kinetika.</p>

  <details>
  <summary><h3>A. Persamaan Arrhenius $k(T) = A e^{-E_a/(RT)}$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 14.A — Persamaan Arrhenius $k(T) = A e^{-E_a/(RT)}$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio $k(T_2)/k(T_1)$ dari energi aktivasi $E_a$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Persamaan Arrhenius $k(T) = A e^{-E_a/(RT)}$: Menghitung lonjakan laju reaksi akibat kenaikan suhu. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi aktivasi $E_a$ menentukan seberapa peka laju reaksi terhadap kenaikan suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\ln\left(\frac{k_2}{k_1}\right) = -\frac{E_a}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $E_a=50$ kJ/mol ($R=8,314$ J/mol·K), menaikkan suhu dari $298$ K ($25^\circ$C) ke $308$ K ($35^\circ$C) menggandakan $k$ sekitar $1,93\times$! Latihan: Cek mengapa suhu wajib dalam Kelvin.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan praktis: naik $10^\circ$C sering menggandakan laju reaksi sekitar 2×.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1–4 (termal) dengan Bab 8–13 (kimia).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu Celsius langsung ke persamaan Arrhenius.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan $E_a$ dari plot Arrhenius</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 14.B — Menentukan $E_a$ dari plot Arrhenius pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak energi aktivasi dari minimal dua percobaan berbeda suhu.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Menentukan $E_a$ dari plot Arrhenius: Kemiringan grafik $\ln k$ terhadap $1/T$ adalah $-E_a/R$. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Plot $\ln k$ vs $1/T$ melinearkan persamaan Arrhenius eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\ln k = \ln A - \frac{E_a}{R} \cdot \frac{1}{T}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kemiringan terukur $-6.000$ K, maka $E_a = 6.000 \times 8,314 \approx 49,9$ kJ/mol. Latihan: Hitung $E_a$ bila kemiringan $-8.500$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Memastikan satuan $E_a$ selaras (kJ/mol vs J/mol).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke teknik linearisasi Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar $\ln k$ terhadap $T$ bukan $1/T$.</p>
  </details>

  <details>
  <summary><h3>C. Reaktor CSTR orde satu</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 14.C — Reaktor CSTR orde satu pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan konversi tunak $X = \frac{k\tau}{1 + k\tau}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Reaktor CSTR orde satu: Menggabungkan tangki campuran (Bab 5) dengan reaksi orde satu (Bab 10). Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada reaktor kontinu bervolume tetap, aliran dan reaksi berlangsung serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $V\frac{d[A]}{dt} = r([A]_{\text{in}} - [A]) - k V [A]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\tau=20$ menit dan $k=0,05$/menit ($k\tau=1$), konversi tunak CSTR adalah $X = 1/(1+1) = 50\%$ (bandingkan <em>batch</em> di 20 menit: $63,2\%$). Latihan: Hitung $\tau$ agar konversi CSTR mencapai 90% ($k\tau=9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis langsung Bab 5 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi industri proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan konversi CSTR sama dengan reaktor batch pada waktu tinggal sama.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa suhu bisa memicu <em>thermal runaway</em></h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 14.D — Mengapa suhu bisa memicu <em>thermal runaway</em> pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami secara kualitatif bahwa panas reaksi menaikkan $T$, menaikkan $k$, lalu menaikkan panas makin cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Mengapa suhu bisa memicu <em>thermal runaway</em>: Umpan balik positif antara reaksi eksotermik dan hukum Arrhenius. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kapasitas pendinginan Newton $hA(T-T_a)$ kalah dari pembangkitan panas eksponensial, suhu melonjak liar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $Q_{\text{panas}}(T) = (-\Delta H) k(T) V [A] \;\text{vs}\; Q_{\text{dingin}}(T) = hA(T - T_a)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kurva S pembangkitan panas memotong garis lurus pendinginan di 1 atau 3 titik; titik tengah bersifat tak stabil! Latihan: Apa dua cara rekayasa mencegah <em>runaway</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar keselamatan proses kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh tema Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan suhu kecil selalu teredam aman oleh pendingin.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kopel termal–kimia</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 14.E — Ringkasan kopel termal–kimia pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan pemodelan lengkap: neraca massa $\to$ laju Arrhenius $\to$ neraca energi.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Ringkasan kopel termal–kimia: Peta hubungan antara suhu, laju, dan aliran massa. Rujukan bab: [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga persamaan kopel inilah fondasi simulasi reaktor kimia industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Neraca massa} + \text{Arrhenius} + \text{Neraca panas}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam desain reaktor nyata, menaikkan suhu reaktor $10^\circ$C memangkas volume CSTR hampir separuh namun menaikkan risiko reaksi samping. Latihan: Tentukan data minimum untuk menyusun model kopel sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pengembangan analitik utama.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke metode numerik Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan reaksi eksoterm tetap isotermal tanpa pendingin memadai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Metode Numerik untuk Model Termal dan Kimia</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan model non-linier (orde 2, radiasi $T^4$, Arrhenius) secara numerik.</p>

  <details>
  <summary><h3>A. Metode Euler pada pendinginan Newton</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 15.A — Metode Euler pada pendinginan Newton pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung 2 langkah awal dan syarat kestabilan $k\Delta t \lt 2$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Metode Euler pada pendinginan Newton: Menulis $T_{n+1} = T_n - k\Delta t(T_n - T_a)$ dan menguji galat langkah. Rujukan bab: [S1] Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah terlalu besar membuat suhu berosilasi melewati $T_a$ secara tidak fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T_{n+1} = T_n - k\Delta t(T_n - T_a), \qquad \text{stabil bila } k\Delta t \lt 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $T_0=90, T_a=25, k=0,0619$ dan $\Delta t=1$ menit, langkah 1 memberi $T_1 = 90 - 0,0619(65) \approx 85,98^\circ$C (eksak $86,10^\circ$C). Latihan: Apa terjadi jika $\Delta t=35$ menit ($k\Delta t \gt 2$)?</p>
  <h4>Batas Cakupan</h4>
  <p>Cocok untuk validasi cepat dengan kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Untuk akurasi tinggi pakai RK4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan langkah melebihi batas kestabilan $1/k$.</p>
  </details>

  <details>
  <summary><h3>B. RK4 untuk reaksi seri dan radiasi $T^4$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 15.B — RK4 untuk reaksi seri dan radiasi $T^4$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan algoritma RK4 pada $T' = -k_r(T^4 - T_a^4)$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama RK4 untuk reaksi seri dan radiasi $T^4$: Menjaga akurasi tinggi pada sistem non-linier tanpa solusi tertutup. Rujukan bab: [S1] Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RK4 menyelesaikan hampir semua model kimia dan termal rumit dalam hitungan milidetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T_{n+1} = T_n + \frac{\Delta t}{6}(k_1 + 2k_2 + 2k_3 + k_4)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pendinginan suhu tinggi ($1.000$ K ke $300$ K), RK4 dengan $\Delta t=1$ s menghasilkan galat di bawah $0,01$ K. Latihan: Mengapa solusi eksak radiasi $T^4$ sulit dibalik ke $T(t)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Standar komputasi ilmiah praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Buku 39 Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menggunakan faktor pengintegrasi pada suku $T^4$.</p>
  </details>

  <details>
  <summary><h3>C. Menangani kekakuan (<em>stiffness</em>) reaksi kimia</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 15.C — Menangani kekakuan (<em>stiffness</em>) reaksi kimia pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode implisit (<code>BDF</code>/<code>Radau</code>) untuk sistem reaksi cepat–lambat.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Menangani kekakuan (<em>stiffness</em>) reaksi kimia: Saat $k_B \gg k_A$ ($k_B/k_A = 10^4$), solver eksplisit melambat drastis. Rujukan bab: [S1] Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan skala waktu ribuan kali membuat metode eksplisit membuang langkah sangat kecil meski reaksi total berlangsung lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Rasio kaku} = \frac{k_{\text{cepat}}}{k_{\text{lambat}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $k_A=0,01$ dan $k_B=100$, rasio kekakuan $10^4$; solver <code>Radau</code> selesai dalam 20 langkah sementara Euler butuh ratusan ribu langkah! Latihan: Hitung rasio kekakuan pada contoh SSA Bab 12.D.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat penting pada simulasi pembakaran dan atmosfer.</p>
  <h4>Keterkaitan</h4>
  <p>Dikenalkan di SciPy <code>solve_ivp(..., method='Radau')</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <code>RK45</code> selalu pilihan terbaik untuk semua reaksi.</p>
  </details>

  <details>
  <summary><h3>D. Cek kekekalan massa dan positifitas numerik</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 15.D — Cek kekekalan massa dan positifitas numerik pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil solver di akhir simulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Cek kekekalan massa dan positifitas numerik: Memastikan $[A]+[B]+[C]=[A]_0$ dan tidak ada konsentrasi negatif. Rujukan bab: [S1] Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan kekekalan massa menjamin persamaan diferensial yang dikodekan bebas salah tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\max_n |[A]_n + [B]_n + [C]_n - [A]_0| \lt 10^{-6}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila hasil simulasi memberi jumlah $1,05$ M padahal $[A]_0=1,0$ M, berarti ada salah tanda atau faktor koefisien pada kode PD. Latihan: Sebutkan batas positifitas untuk metode Euler.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaman wajib setiap kode simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan laporan teknik.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan grafik konsentrasi negatif sebagai 'galat kecil'.</p>
  </details>

  <details>
  <summary><h3>E. Validasi dengan solusi analitik</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 15.E — Validasi dengan solusi analitik pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat relatif di beberapa titik waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Validasi dengan solusi analitik: Menguji solver terhadap kasus eksak Newton dan reaksi orde satu. Rujukan bab: [S1] Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode numerik dianggap sah hanya setelah lolos uji banding terhadap minimal satu kasus analitik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Galat relatif} = \frac{|y_{\text{num}} - y_{\text{eksak}}|}{y_{\text{eksak}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji kode terhadap $T(20)=43,85^\circ$C (Newton); bila selisih $\lt 0,001^\circ$C, kode aman dipakai ke model radiasi $T^4$. Latihan: Tulis satu kasus uji analitik untuk reaksi orde dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok komputasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin riset terapan baku.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memercayai hasil simulasi non-linier tanpa uji awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Perluasan Non-Linier Ringkas</h2></summary>
<p><strong>Catatan:</strong> Sekilas mengenai radiasi Stefan–Boltzmann dan kinetika enzim Michaelis–Menten.</p>

  <details>
  <summary><h3>A. Radiasi Stefan–Boltzmann</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 16.A — Radiasi Stefan–Boltzmann pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melinearkan $T^4 - T_a^4 \approx 4T_a^3(T-T_a)$ untuk selisih suhu kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Radiasi Stefan–Boltzmann: Laju pendinginan $dT/dt = -\frac{\varepsilon\sigma A}{mc}(T^4 - T_a^4)$. Rujukan bab: [S4] Ch. 1.2 (radiasi), [S2] Ch. 1.6 (logistik), [S3] Ch. 17 (enzim).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $|T - T_a| \ll T_a$, hukum radiasi menyusut kembali ke hukum pendinginan Newton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $T^4 - T_a^4 \approx 4 T_a^3 (T - T_a) \quad (|T-T_a| \ll T_a)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $T_a=300$ K dan $T=310$ K: nilai eksak $310^4 - 300^4 = 1,135\times 10^9$, sedangkan aproksimasi linear $4(300^3)(10)=1,08\times 10^9$ (galat hanya 4,9%!). Latihan: Cek galat bila $T=600$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara matematis mengapa Newton akurat di suhu ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke teori transfer panas lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Melinearkan radiasi pada benda membara $1.200$ K.</p>
  </details>

  <details>
  <summary><h3>B. Kinetika enzim Michaelis–Menten</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 16.B — Kinetika enzim Michaelis–Menten pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju $v = V_{\max}[S]/(K_m + [S])$ di tiga titik acuan.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kinetika enzim Michaelis–Menten: Transisi halus dari orde satu (rendah) ke orde nol (jenuh). Rujukan bab: [S4] Ch. 1.2 (radiasi), [S2] Ch. 1.6 (logistik), [S3] Ch. 17 (enzim).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tepat ketika $[S]=K_m$, laju reaksi bernilai separuh laju maksimum ($v = V_{\max}/2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $v = \frac{V_{\max} [S]}{K_m + [S]}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $V_{\max}=10\,\mu$M/s dan $K_m=2\,\mu$M: pada $[S]=0,2$ laju $0,91$ (orde 1); pada $[S]=2$ laju $5,0$; pada $[S]=20$ laju $9,09$ (orde 0). Latihan: Hitung laju di $[S]=100\,\mu$M.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi biokimia paling ikonik dari PD orde satu non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $K_m$ bersatuan waktu alih-alih konsentrasi.</p>
  </details>

  <details>
  <summary><h3>C. Plot Lineweaver–Burk</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 16.C — Plot Lineweaver–Burk pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca $V_{\max}$ dari titik potong sumbu-$y$ dan $K_m$ dari sumbu-$x$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Plot Lineweaver–Burk: Linearisasi $1/v = (K_m/V_{\max})(1/[S]) + 1/V_{\max}$. Rujukan bab: [S4] Ch. 1.2 (radiasi), [S2] Ch. 1.6 (logistik), [S3] Ch. 17 (enzim).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi kebalikan ganda mengubah kurva hiperbolik menjadi garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{1}{v} = \frac{K_m}{V_{\max}}\frac{1}{[S]} + \frac{1}{V_{\max}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perpotongan $y$ bernilai $0,1$ ($V_{\max}=10$) dan perpotongan $x$ bernilai $-0,5$ ($K_m=2$), kedua parameter langsung teridentifikasi. Latihan: Sebutkan kelemahan regresi pada data $[S]$ sangat kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Bias galat meningkat di $[S]$ kecil; regresi non-linier modern lebih akurat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik linearisasi buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif saat membaca $-1/K_m$ di sumbu-$x$.</p>
  </details>

  <details>
  <summary><h3>D. Bandingkan pertumbuhan logistik dan autokatalitik</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 16.D — Bandingkan pertumbuhan logistik dan autokatalitik pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bentuk kurva-S dengan konsentrasi produk yang mempercepat reaksinya sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Bandingkan pertumbuhan logistik dan autokatalitik: Persamaan $y' = ky(1 - y/M)$ muncul pada reaksi autokatalitik. Rujukan bab: [S4] Ch. 1.2 (radiasi), [S2] Ch. 1.6 (logistik), [S3] Ch. 17 (enzim).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada reaksi autokatalitik, laju memuncak tepat saat $y = M/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\frac{dy}{dt} = k y\left(1 - \frac{y}{M}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $M=4,0$ M dan $k=0,2$/mnt, laju reaksi memuncak di $y=2,0$ M sebesar $y'=0,2(2)(0,5)=0,20$ M/mnt. Latihan: Tunjukkan kesamaan bentuknya dengan model populasi logistik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual lintas disiplin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok non-linier ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laju maksimum reaksi autokatalitik terjadi di $t=0$.</p>
  </details>

  <details>
  <summary><h3>E. Kapan memakai solusi numerik langsung</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 16.E — Kapan memakai solusi numerik langsung pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih RK4/BDF ketika variabel tak dapat dipisahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kapan memakai solusi numerik langsung: Kriteria praktis meninggalkan manipulasi aljabar analitik. Rujukan bab: [S4] Ch. 1.2 (radiasi), [S2] Ch. 1.6 (logistik), [S3] Ch. 17 (enzim).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Usaha aljabar rumit tidak sepadan ketika solver numerik tervalidasi memberi hasil akurat dalam sekejap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Gunakan numerik bila PD non-linier tak terpisah atau berdimensi } \ge 3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan langkah RK4 $\Delta t=0,1$ mnt pada 100 mnt simulasi (1.000 langkah), solusi sistem 3 persamaan selesai di bawah 10 ms di Python. Latihan: Sebutkan satu alasan tetap mempelajari kasus analitik sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga keseimbangan intuisi analitik dan komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju validasi eksperimen Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji dimensi pada persamaan non-linier.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kalibrasi dan Validasi Data Eksperimen</h2></summary>
<p><strong>Catatan:</strong> Memastikan model termal dan kimia sesuai dengan pengukuran laboratorium nyata.</p>

  <details>
  <summary><h3>A. Mengukur kurva pendinginan di laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 17.A — Mengukur kurva pendinginan di laboratorium pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengolah tabel data menjadi grafik semilog untuk mendapatkan $k$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Mengukur kurva pendinginan di laboratorium: Mencatat suhu tiap 1–2 menit serta suhu ruang konstan. Rujukan bab: [S1] Ch. 2, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data eksperimen selalu memuat derau kecil sehingga beberapa titik lebih baik dari dua titik saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $k = -\text{slope}\big(\ln(T - T_a) \text{ vs } t\big)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 6 titik pengukuran selama 10 menit, kemiringan rata-rata memberikan $k$ jauh lebih stabil dibanding hanya memakai titik awal dan akhir. Latihan: Sebutkan cara mencegah penguapan berlebih saat percobaan air panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Termasuk identifikasi penyimpangan penguapan di suhu tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaduk tidak merata sehingga suhu sensor tidak mewakili rata-rata cairan.</p>
  </details>

  <details>
  <summary><h3>B. Menguji residual model ($e_i = y_i - \hat{y}_i$)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 17.B — Menguji residual model ($e_i = y_i - \hat{y}_i$) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan derau acak dari bias model yang salah orde.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Menguji residual model ($e_i = y_i - \hat{y}_i$): Mengecek apakah selisih tersebar acak di sekitar nol. Rujukan bab: [S1] Ch. 2, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola melengkung sistematis pada residual menandakan asumsi model (mis. orde 1) perlu direvisi ke orde 2 atau radiasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $e_i = y_{i,\text{ukur}} - y_{i,\text{model}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila residual berurutan $[+0,3, -0,2, +0,1, -0,1]$, model cocok; bila $[+2, +1, -1, -2, -1, +2]$, model salah bentuk kurva. Latihan: Nilai apakah nilai $R^2=0,98$ cukup tanpa memeriksa residual?</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik statistik dasar dalam validasi model.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan rigor ilmiah laporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melirik angka $R^2$ tanpa mengecek grafik sisa.</p>
  </details>

  <details>
  <summary><h3>C. Uji galat persentase (<em>MAPE</em> / <em>RMSE</em>)</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 17.C — Uji galat persentase (<em>MAPE</em> / <em>RMSE</em>) pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $RMSE = \sqrt{\frac{1}{n}\sum (y_i - \hat{y}_i)^2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Uji galat persentase (<em>MAPE</em> / <em>RMSE</em>): Merangkum ketepatan model dalam satu angka terstandar. Rujukan bab: [S1] Ch. 2, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RMSE mempertahankan satuan asli data ($^\circ$C atau M) sehingga mudah ditafsirkan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_i)^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk prediksi suhu dengan galat $[+0,5, -0,5, +0,2, -0,2]^\circ$C, $\text{RMSE} = \sqrt{0,58/4} \approx 0,38^\circ$C — sangat akurat! Latihan: Hitung RMSE bila satu titik meleset $2,0^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan kepekaan RMSE terhadap pencilan (<em>outlier</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Standar laporan validasi rekayasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus pencilan secara diam-diam tanpa penjelasan fisik.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir parameter kinetika dari data</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 17.D — Menaksir parameter kinetika dari data pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model dengan RMSE terkecil dan residual paling acak.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Menaksir parameter kinetika dari data: Menguji kecocokan orde 0, 1, dan 2 pada satu dataset reaksi yang sama. Rujukan bab: [S1] Ch. 2, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip parsimoni: pilih orde paling sederhana yang sudah menjelaskan seluruh data dalam batas derau ukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Pilih orde} = \arg\min_{n \in \{0,1,2\}} \text{RMSE}_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila orde 1 memberi $R^2=0,998$ dan RMSE $=0,01$ M sedangkan orde 2 memberi $R^2=0,965$, orde 1 langsung menang telak. Latihan: Mengapa data terbatas hingga konversi 30% sulit membedakan ketiga orde?</p>
  <h4>Batas Cakupan</h4>
  <p>Wawasan eksperimen penting agar pengukuran mencapai konversi minimal 70%.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah bias eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan orde dari data terlalu pendek.</p>
  </details>

  <details>
  <summary><h3>E. Format tabel pelaporan validasi</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 17.E — Format tabel pelaporan validasi pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil analisis termal/kimia agar siap diaudit ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Format tabel pelaporan validasi: Merangkum parameter, satuan, $R^2$, RMSE, dan batas berlaku model. Rujukan bab: [S1] Ch. 2, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas berlaku wajib dicantumkan agar model tidak dipakai di luar rentang suhu atau konsentrasi ujinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Laporan valid} = (\text{parameter}, \text{satuan}, \text{RMSE}, \text{domain uji})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan: *$k=0,0619\text{ menit}^{-1}$, RMSE $=0,38^\circ$C, sah untuk $25$–$90^\circ$C*. Latihan: Susun baris yang sama untuk percobaan reaksi orde satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok validasi eksperimen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk studi kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan parameter hasil fit tanpa rentang suhu pengujian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Termal, Campuran, dan Kinetika</h2></summary>
<p><strong>Catatan:</strong> Empat perhitungan lengkap terverifikasi Python dalam satu bab sintesis akhir.</p>

  <details>
  <summary><h3>A. Kasus 1: Pendinginan Newton terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 18.A — Kasus 1: Pendinginan Newton terverifikasi pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k, t_{1/2}, T(20),$ dan waktu mencapai $40^\circ$C.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kasus 1: Pendinginan Newton terverifikasi: Merekap $T_0=90^\circ$C, $T_a=25^\circ$C, $T(10)=60^\circ$C. Rujukan bab: [S1] Ch. 2, [S2] Ch. 1.5, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu dataset sederhana memvalidasi seluruh rumus Bab 1–3 secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $k=0,0619\text{ /menit}, \quad t_{1/2}=11,20\text{ mnt}, \quad T(20)=43,85^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi Python: waktu mencapai $40^\circ$C tepat $23,69$ menit. Latihan: Verifikasi substitusi balik $T(23,69) = 40,0^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka disinkronkan dari keluaran skrip Python.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kesatuan model orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $k$ terlalu dini sebelum substitusi akhir.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Tangki campuran 100 L</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 18.B — Kasus 2: Tangki campuran 100 L pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\tau, Q_{\text{eq}}, Q(20),$ dan waktu mencapai 40 kg.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kasus 2: Tangki campuran 100 L: Merekap $V=100$ L, $r=5$ L/menit, $c_{\text{in}}=0,5$ kg/L, $Q_0=10$ kg. Rujukan bab: [S1] Ch. 2, [S2] Ch. 1.5, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola eksponensial yang sama persis muncul di masalah neraca massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\tau=20\text{ mnt}, \quad Q_{\text{eq}}=50\text{ kg}, \quad Q(20)=35,28\text{ kg}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki mencapai 40 kg garam tepat pada $t=27,73$ menit. Latihan: Hitung konsentrasi akhir saat $t=60$ menit ($3\tau$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat dibandingkan langsung dengan kasus 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan analogi lintas bidang.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai $Q_0$ sebagai $Q_{\text{eq}}$.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Perbandingan orde 0, 1, dan 2</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 18.C — Kasus 3: Perbandingan orde 0, 1, dan 2 pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan waktu paruh pertama dan sisa di $t=20$ menit.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kasus 3: Perbandingan orde 0, 1, dan 2: Menjajarkan ketiga orde mulai dari $[A]_0=2,0$ M. Rujukan bab: [S1] Ch. 2, [S2] Ch. 1.5, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan berdampingan memperjelas perbedaan bentuk ekor tiap orde reaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t=20\text{ mnt}: \; [A]_0=0,00\text{ M}; \; [A]_1=0,736\text{ M}; \; [A]_2=0,667\text{ M}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu paruh pertama: orde 0 (10,0 mnt), orde 1 (13,86 mnt), orde 2 (10,0 mnt). Latihan: Hitung konversi $X$ masing-masing di $t=20$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua nilai diverifikasi langsung oleh Python.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis penuh Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan satuan $k_0, k_1, k_2$.</p>
  </details>

  <details>
  <summary><h3>D. Kasus 4: Reaksi seri $A \to B \to C$</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 18.D — Kasus 4: Reaksi seri $A \to B \to C$ pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{\max}$ dan $[B]_{\max}$ untuk mengoptimalkan panen.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Kasus 4: Reaksi seri $A \to B \to C$: Merekap $k_A=0,1, k_B=0,05$/menit dengan $[A]_0=1,0$ M. Rujukan bab: [S1] Ch. 2, [S2] Ch. 1.5, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghentikan reaksi di waktu tepat memaksimalkan perolehan produk antara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $t_{\max} = 13,86\text{ mnt}, \qquad [B]_{\max} = 0,500\text{ M}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t_{\max}$, sisa $[A]=0,250$ M dan $[C]=0,250$ M (total tepat 1,000 M!). Latihan: Cek jumlah massa di $t=30$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyatuan sempurna dengan tangki seri Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung optimasi proses kimia.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan reaksi berjalan terlalu lama hingga $B$ habis.</p>
  </details>

  <details>
  <summary><h3>E. Analogi terpadu lintas ketiga kasus</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 18.E — Analogi terpadu lintas ketiga kasus pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel pemetaan simbol $(y, k, b, y_{\text{eq}})$.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Analogi terpadu lintas ketiga kasus: Menunjukkan satu persamaan $y' + ky = b$ menaungi termal, campuran, dan orde 1. Rujukan bab: [S1] Ch. 2, [S2] Ch. 1.5, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai satu pola matematis tunggal membuka solusi bagi puluhan aplikasi sains dan teknik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $y(t) = y_{\text{eq}} + (y_0 - y_{\text{eq}}) e^{-kt}, \qquad y_{\text{eq}} = \frac{b}{k}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada termal: $(T, k, kT_a, T_a)$; pada tangki: $(Q, r/V, rc_{\text{in}}, Vc_{\text{in}})$; pada reaksi reversibel: $(A, k_f+k_r, k_r A_0, A_{\text{eq}})$. Latihan: Tambahkan baris untuk rangkaian RC Buku 39!</p>
  <h4>Batas Cakupan</h4>
  <p>Puncak wawasan penyatuan konsep buku.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Buku 41 (gerak berhambatan linier).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal empat rumus terpisah tanpa menyadari kesamaannya.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa akhir Buku 40</h3></summary>
  <p><strong>Catatan:</strong> Konteks Bab 18.F — Daftar periksa akhir Buku 40 pada <em>Model Transfer Termal dan Reaksi Kimia: Pendinginan, Campuran, dan Kinetika</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu verifikasi tanda laju, satuan, kekekalan massa/energi, dan domain fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek utama Daftar periksa akhir Buku 40: Menutup Buku 40 dan mempersiapkan transisi ke Buku 41. Rujukan bab: [S1] Ch. 2, [S2] Ch. 1.5, [S3] Ch. 17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir menjaga ketelitian setiap model termal maupun kimiawi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kunci: $\text{Buku 40 tuntas} \implies \text{lanjut ke Buku 41 (Gerak dengan Hambatan)}.$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 4 studi kasus telah diverifikasi otomatis Python tanpa selisih. Latihan: Simpan lembar analogi terpadu $y'+ky=b$ sebagai acuan cepat lintas mata kuliah.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup tuntas kajian termal, campuran, dan kinetika.</p>
  <h4>Keterkaitan</h4>
  <p>Siap melanjutkan ke Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan uji batas waktu fisik ($V \gt 0$ atau $[A] \ge 0$).</p>
  </details>

</details>
