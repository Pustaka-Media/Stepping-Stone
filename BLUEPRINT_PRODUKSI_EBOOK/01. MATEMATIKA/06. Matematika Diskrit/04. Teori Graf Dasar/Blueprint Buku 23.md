<h1>Pewarnaan Graf</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> pewarnaan simpul sejati, nomor kromatik $\chi(G)$, graf bipartit, batas bawah ($\omega(G)$, $|V(G)|/\alpha(G)$, konstruksi Mycielski), batas atas ($\Delta(G)+1$, Teorema Brooks), algoritme rakus, Welsh-Powell, DSATUR, <em>smallest-last</em>, pewarnaan peta dan graf dual, Teorema Lima Warna serta pengantar status Teorema Empat Warna, polinom kromatik $P(G,k)$, pengantar kompleksitas $k$-pewarnaan, dan pemodelan graf konflik sederhana—beserta peringatan utama bahwa pewarnaan sah dengan $k$ warna <strong>tidak</strong> otomatis berarti $\chi(G)=k$. Teori graf planar, formula Euler, dan teorema Kuratowski menjadi milik Buku 22; pencocokan (<em>matching</em>) serta pewarnaan sisi menjadi milik Buku 30; dan optimasi penjadwalan terapan penuh menjadi milik cabang Matematika Terapan.</p>

<ul>
  <li>Bab 1: Gagasan Pewarnaan Simpul Sejati dan Kelas Warna (5 subbab)</li>
  <li>Bab 2: Nomor Kromatik chi(G) dan Pembuktian Dua Arah (6 subbab)</li>
  <li>Bab 3: Pewarnaan Graf Dasar: Kosong, Lengkap, Lintasan, dan Siklus (5 subbab)</li>
  <li>Bab 4: Pewarnaan Graf Bipartit dan Ciri Siklus Ganjil (6 subbab)</li>
  <li>Bab 5: Batas Bawah Nomor Kromatik: Klik dan Himpunan Bebas (5 subbab)</li>
  <li>Bab 6: Graf Bebas Segitiga dan Konstruksi Mycielski (5 subbab)</li>
  <li>Bab 7: Algoritme Rakus (Greedy Coloring) dan Pengaruh Urutan Simpul (6 subbab)</li>
  <li>Bab 8: Batas Atas Derajat Maksimum dan Teorema Brooks (6 subbab)</li>
  <li>Bab 9: Algoritme Welsh-Powell dan Evaluasi Batas Atasnya (5 subbab)</li>
  <li>Bab 10: Heuristik Lanjutan: DSATUR dan Urutan Terkecil-Terakhir (6 subbab)</li>
  <li>Bab 11: Pewarnaan Peta, Graf Dual, dan Pengantar Wilayah (5 subbab)</li>
  <li>Bab 12: Teorema Lima Warna dan Teknik Rantai Kempe (5 subbab)</li>
  <li>Bab 13: Teorema Empat Warna: Sejarah, Gagasan, dan Status Pembuktian (5 subbab)</li>
  <li>Bab 14: Polinom Kromatik P(G,k) dan Prinsip Hapus-Kontraksi (6 subbab)</li>
  <li>Bab 15: Operasi Graf, Pewarnaan Gabungan, dan Batas Produk (5 subbab)</li>
  <li>Bab 16: Pengantar Kompleksitas Pewarnaan dan Keputusan k-Warna (5 subbab)</li>
  <li>Bab 17: Pemodelan Graf Konflik: Jadwal Ujian, Frekuensi, dan Register (6 subbab)</li>
  <li>Bab 18: Kesalahan Umum dan Audit Argumen Pewarnaan (5 subbab)</li>
  <li>Bab 19: Studi Kasus Sintesis dan Proyek Perbandingan Algoritme (6 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Pewarnaan Simpul Sejati dan Kelas Warna</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun intuisi pewarnaan simpul sejati pada graf sederhana tanpa gelung maupun sisi ganda, membedakannya dari pewarnaan sisi dan pewarnaan wilayah, serta merumuskan konsep kelas warna sebagai partisi himpunan simpul ke dalam himpunan bebas (Diestel, 2017; West, 2001).</p>

  <details>
  <summary><h3>A. Motivasi Konflik Berpasangan dan Pemodelan Simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah situasi larangan berpasangan menjadi graf sederhana dengan simpul sebagai objek dan sisi sebagai pasangan yang tidak boleh berbagi label warna. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi objek diskrit; pasangan tak serasi; alasan membatasi pada graf sederhana; pengecualian gelung yang membatalkan pewarnaan sejati.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf sederhana $G=(V,E)$; himpunan warna $C=\{1,2,\dots,k\}$; fungsi pewarnaan $c:V\to C$; relasi ketetanggaan $uv\in E$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: daftar seluruh entitas ke $V$, hubungkan pasangan yang saling bentrok dengan sisi $uv\in E$, abaikan arah dan duplikasi sisi, lalu periksa keberadaan gelung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat komite (A, B, C, D) memiliki bentrok AB, AC, dan CD. Pewarnaan $c(A)=1, c(B)=2, c(C)=2, c(D)=1$ valid; latihan: tambahkan bentrok BD dan periksa apakah dua warna masih cukup.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pewarnaan simpul pada graf sederhana tak berarah; representasi matriks dan daftar ketetanggaan mengikuti Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung konsep dasar simpul dan sisi dari Buku 17 ke fungsi pelabelan warna di Bab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Sering menganggap dua objek tanpa konflik harus dihubungkan sisi atau memasukkan gelung sebagai konflik normal tanpa menyadari gelung membuat graf mustahil diwarnai sejati.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Formal Pewarnaan Simpul Sejati (k-Coloring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat matematis pewarnaan sejati $k$-warna sebagai pemetaan $c:V\to\{1,\dots,k\}$ yang memisahkan setiap ujung sisi. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Syarat $c(u)\neq c(v)$ untuk setiap $uv\in E$; makna kata sejati (proper); perbedaan antara menggunakan paling banyak $k$ warna dan tepat $k$ warna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pewarnaan-$k$ sejati: $c:V\to[k]$ dengan $\forall uv\in E,\ c(u)\neq c(v)$; predikat $G$ bersifat $k$-terwarnai ($k$-colorable).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji validitas pewarnaan: iterasi seluruh sisi $e=uv\in E$; bila ditemukan satu sisi dengan $c(u)=c(v)$, tolak pewarnaan dan catat sisi pelanggar sebagai saksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga $u-v-w-u$ dengan $c(u)=1, c(v)=2, c(w)=1$, sisi $uw$ melanggar syarat karena kedua ujung berwarna $1$. Latihan: periksa apakah pewarnaan $4$-warna pada graf $3$ simpul tetap sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi pewarnaan simpul berhingga; graf tak berhingga dibahas sekilas hanya sebagai catatan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kebenaran bagi seluruh algoritme pewarnaan pada Bab 7 sampai Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $k$-terwarnai menuntut semua $k$ warna wajib terpakai, padahal definisi standar hanya membatasi jumlah warna tersedia paling banyak $k$.</p>

  </details>

  <details>
  <summary><h3>C. Kelas Warna dan Partisi ke dalam Himpunan Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan antara pewarnaan-$k$ sejati dan partisi $V(G)$ menjadi paling banyak $k$ himpunan bebas (independent sets). Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian himpunan bebas; prabayangan warna $V_i=c^{-1}(i)$; ketidakbergantungan pasangan simpul dalam satu kelas warna; warna kosong jika fungsi tidak surjektif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas warna $V_i=\{v\in V:c(v)=i\}$; syarat bebas: $u,v\in V_i\implies uv\notin E$; partisi $V=V_1\sqcup\dots\sqcup V_k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi pewarnaan ke partisi: kelompokkan simpul berdasarkan nilai $c(v)$, lalu verifikasi setiap subgraf terinduksi $G[V_i]$ tidak memuat sisi sama sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lintasan $P_4: v_1-v_2-v_3-v_4$ dipartisi menjadi $V_1=\{v_1,v_3\}$ dan $V_2=\{v_2,v_4\}$; keduanya bebas. Latihan: tuliskan semua partisi $2$-warna untuk $P_5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas partisi untuk pewarnaan sejati biasa; pewarnaan daftar (list coloring) dan partisi berbobot berada di luar cakupan inti buku.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk membuktikan batas bawah $\chi(G)\ge n/\alpha(G)$ pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa mempartisi simpul tanpa memeriksa seluruh sisi silang dalam blok yang sama dapat menyembunyikan sisi terlarang.</p>

  </details>

  <details>
  <summary><h3>D. Membedakan Pewarnaan Simpul, Sisi, dan Wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan tiga ragam pewarnaan graf yang sering tertukar oleh pembaca baru sekaligus menetapkan batas wilayah kajian buku ini. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pewarnaan simpul sejati (dua simpul bertetangga beda warna); pewarnaan sisi sejati (dua sisi bersisian beda warna); pewarnaan wilayah peta (dua muka bersebelahan sisi beda warna).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kromatik $\chi'(G)$ hanya disebut sebagai pembanding notasi terhadap nomor kromatik simpul $\chi(G)$ dan pewarnaan muka $G^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel keputusan identifikasi masalah: periksa apakah objek yang diberi label berupa simpul (titik/entitas), sisi (hubungan/kabel), atau wilayah (muka bidang planar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembagian warna pada lampu lalu lintas persimpangan memodelkan simpul; penugasan jam jaga pasangan tim pada turnamen memodelkan sisi. Latihan: klasifikasikan tiga skenario dunia nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Pewarnaan sisi dan pencocokan (matching) merupakan cakupan Buku 30, sedangkan teori graf planar menjadi milik Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas cakupan buku dan menjembatani motivasi pewarnaan peta di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan dua sisi bertetangga dengan dua simpul bertetangga sehingga menghasilkan batas warna yang salah sasaran.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan Mandiri Hasil Pewarnaan dan Saksi Kesalahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca memverifikasi pewarnaan pada gambar maupun daftar sisi secara sistematis sebelum menilai keoptimalan jumlah warna. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Format daftar tabel warna; prosedur verifikasi sisi demi sisi; perbedaan antara pewarnaan sah dan pewarnaan minimum; pencatatan saksi pelanggaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan sisi konflik $E_{\text{konflik}}=\{uv\in E:c(u)=c(v)\}$; syarat sah setara $E_{\text{konflik}}=\emptyset$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan daftar sisi menurut indeks simpul terkecil, cocokkan pasangan $(c(u),c(v))$ satu per satu, beri tanda silang jika kembar, lalu hitung banyak warna berbeda yang terpakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah lima simpul $a-b-c-d-a$ dengan tambahan segitiga $cde$, uji pewarnaan $(a,b,c,d,e)=(1,2,1,2,3)$ dan pastikan $E_{\text{konflik}}=\emptyset$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada uji keabsahan pewarnaan; pembuktian ketiadaan pewarnaan lebih sedikit dimulai di Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan verifikasi wajib di seluruh bab latihan dan studi kasus Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa simpul berderajat besar secara visual lalu melewatkan sisi diagonal atau sisi lintasan yang warnanya kebetulan sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Nomor Kromatik chi(G) dan Pembuktian Dua Arah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan nomor kromatik sebagai nilai minimum warna yang cukup untuk mewarnai graf secara sejati, serta membiasakan pola pembuktian dua arah (konstruksi batas atas dan argumen ketidakmungkinan batas bawah) (Diestel, 2017; Jensen & Toft, 1995).</p>

  <details>
  <summary><h3>A. Definisi Nomor Kromatik sebagai Nilai Minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan $\chi(G)$ sebagai bilangan bulat positif terkecil $k$ sehingga $G$ memiliki pewarnaan-$k$ sejati, beserta sifat keberadaannya pada graf berhingga. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Sifat keterurutan baik bilangan bulat positif; jaminan $\chi(G)\le |V(G)|$ dengan warna unik; makna $\chi(G)=k$ sebagai dua pernyataan terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(G)=\min\{k\in\mathbb{N}:G\text{ memiliki pewarnaan-}k\text{ sejati}\}$; untuk graf kosong tanpa simpul konvensi $\chi(\emptyset)=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan eksistensi terlebih dahulu (paling tidak tiap simpul mendapat warna unik), lalu turunkan nilai $k$ sampai ditemukan batas minimum yang tidak dapat diperkecil lagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila suatu graf $5$ simpul memiliki pewarnaan sejati $4$-warna, yang pasti benar hanyalah $\chi(G)\le 4$, bukan $\chi(G)=4$. Latihan: tafsirkan klaim $\chi(H)\le 3$ terhadap $\chi(H)=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf sederhana berhingga; bilangan kromatik graf tak berhingga (masalah Hadwiger-Nelson) hanya disinggung sebagai bacaan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi pewarnaan-$k$ di Bab 1B menuju struktur bukti formal di Bab 2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\chi(G)=k$ hanya karena berhasil menemukan satu pewarnaan valid dengan $k$ warna.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Bukti Dua Arah: Batas Atas dan Batas Bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan kerangka baku membuktikan $\chi(G)=k$ melalui ketidaksamaan ganda $\chi(G)\le k$ dan $\chi(G)\ge k$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Bukti $\chi(G)\le k$ cukup berupa satu contoh pewarnaan sah; bukti $\chi(G)\ge k$ menuntut argumen bahwa setiap pewarnaan $(k-1)$-warna pasti gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekivalensi $\chi(G)=k \iff (\chi(G)\le k)\land(\chi(G)\ge k)$; metode kontradiksi untuk $(k-1)$-warna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua paragraf terpisah: (1) konstruksi eksplisit pemetaan $c$ memakai $k$ warna beserta pemeriksaan sisi; (2) pengandaian adanya pewarnaan dengan $k-1$ warna hingga muncul dua simpul bertetangga sewarna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga $K_3$: konstruksi $(1,2,3)$ membuktikan $\chi(K_3)\le 3$; pengandaian $2$ warna memaksa dua dari tiga simpul sewarna (prinsip sarang merpati) sehingga $\chi(K_3)\ge 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan teorema struktural berat seperti Brooks; fokus pada disiplin logika bukti dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penilaian semua pembuktian nilai $\chi(G)$ pada Bab 3 sampai Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan kegagalan satu contoh urutan algoritme rakus sebagai bukti batas bawah, padahal kegagalan heuristik tidak membuktikan ketidakmungkinan.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Monoton terhadap Subgraf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika $H$ adalah subgraf dari $G$, maka $\chi(H)\le \chi(G)$, sehingga setiap penghapusan simpul atau sisi tidak pernah menaikkan nomor kromatik. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Pembatasan fungsi pewarnaan $c|_H$; perbedaan penghapusan sisi vs kontraksi sisi; akibat bagi subgraf terinduksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$H\subseteq G \implies \chi(H)\le \chi(G)$; jika $c$ pewarnaan sejati $G$, maka $c|_{V(H)}$ sah pada $H$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan batas bawah $G$, cari subgraf $H\subseteq G$ yang sudah diketahui nomor kromatiknya, lalu terapkan $\chi(G)\ge \chi(H)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf roda $W_5$ memuat segitiga sebagai subgraf sehingga langsung berlaku $\chi(W_5)\ge 3$ tanpa memeriksa seluruh sisinya. Latihan: cari nilai $\chi(G-e)$ paling kecil bila satu sisi dihapus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subgraf minor secara penuh karena konjektur Hadwiger melampaui tingkat buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan klik $K_m$ sebagai batas bawah di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menduga bahwa kontraksi sisi juga tidak pernah menaikkan nomor kromatik, padahal mengontraksikan sisi dapat menciptakan segitiga baru.</p>

  </details>

  <details>
  <summary><h3>D. Komponen Terhubung dan Nilai Maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa nomor kromatik graf tak terhubung sama dengan nilai maksimum nomor kromatik komponen-komponen terhubungnya. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Ketiadaan sisi antarkomponen; penggunaan ulang himpunan warna $\{1,\dots,k\}$ pada setiap komponen; kasus graf terisolasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G=G_1\sqcup G_2\sqcup\dots\sqcup G_r$, maka $\chi(G)=\max_{1\le i\le r}\chi(G_i)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan graf ke komponen terhubung $G_i$, warnai tiap komponen secara mandiri mulai dari warna $1$, lalu ambil nilai terbesar sebagai $\chi(G)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf dengan dua komponen $K_3$ dan $P_5$ memiliki $\chi(G)=\max(3,2)=3$, bukan $3+2=5$. Latihan: hitung $\chi$ untuk gabungan $C_4$, $C_5$, dan tiga simpul terisolasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyentuh keterhubungan hanya sebagai alat dekomposisi; kriteria keterhubungan dan isomorfisme dibahas penuh di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah analisis kasus pada Bab 3 dan sifat perkalian polinom kromatik di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nomor kromatik komponen-komponen terpisah seolah-olah warna tidak boleh dipakai ulang di komponen berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Graf Kritis-k (k-Critical Graphs) Pengenalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan graf kritis-$k$ sebagai graf minimal yang memerlukan tepat $k$ warna dan akan turun nomor kromatiknya jika satu elemen dihapus. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi kritis-simpul dan kritis-sisi; sifat derajat minimum $\delta(G)\ge k-1$ pada graf kritis-$k$; contoh $K_k$ dan siklus ganjil $C_{2m+1}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf $G$ kritis-$k$ jika $\chi(G)=k$ dan $\chi(H)$ kurang dari $k$ untuk setiap subgraf sejati $H\subsetneq G$; teorema dasar $\delta(G)\ge k-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $\delta(G)\ge k-1$, andaikan ada simpul $v$ berderajat paling banyak $k-2$, warnai $G-v$ dengan $k-1$ warna, lalu beri $v$ warna sisa yang tidak dipakai tetangganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Siklus $C_5$ kritis-$3$ karena menghapus satu simpul atau satu sisi menyisakan lintasan yang cukup $2$-warna. Latihan: uji apakah $K_4-e$ kritis-$3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat derajat minimum dan contoh dasar; klasifikasi lengkap graf kritis-$4$ menjadi topik riset lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali saat merancang argumen eliminasi pada Teorema Brooks (Bab 8) dan Teorema Lima Warna (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap graf dengan $\chi(G)=k$ pasti kritis-$k$, padahal penambahan daun atau sisi tak terkait dapat menjaga $\chi=k$ sambil merusak kekritisan.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Menafsirkan Klaim Batas dan Keoptimalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengasah ketepatan bahasa saat membaca atau menulis klaim numerik tentang $\chi(G)$ dan pewarnaan valid. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan pernyataan eksistensial vs universal; mengubah klaim informal menjadi ketidaksamaan formal; menyusun contoh penyangkal klaim palsu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klaim tepat: $c$ valid $k$-warna $\implies \chi(G)\le k$; kebalikannya salah secara umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca setiap kalimat klaim, tentukan apakah ia menuntut batas atas, batas bawah, atau kesamaan tepat, lalu cocokkan dengan bukti yang tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji klaim: 'Karena algoritme menghasilkan 4 warna, maka graf tidak 3-terwarnai.' Klaim salah; contoh penyangkalnya $C_6$ yang diwarnai rakus buruk. Latihan: audit empat pernyataan serupa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis runtime algoritme karena fokusnya adalah ketepatan logika klaim kromatik.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca menghadapi bab pembuktian graf khusus (Bab 3–4) dan bab audit kesalahan (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar arah implikasi antara 'memiliki pewarnaan-$k$' dan 'bernomor kromatik $k$'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pewarnaan Graf Dasar: Kosong, Lengkap, Lintasan, dan Siklus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan nilai eksak nomor kromatik untuk keluarga graf paling mendasar—graf kosong, graf lengkap, lintasan, siklus, dan roda—sebagai tolok ukur cepat bagi analisis graf yang lebih rumit (West, 2001; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Graf Kosong dan Graf Tanpa Sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa graf dengan himpunan sisi kosong membutuhkan tepat satu warna selama memiliki minimal satu simpul. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Graf kosong $E_n=\overline{K_n}$; ketiadaan larangan ketetanggaan; kasus degenerasi $n=0$ versus $n\ge 1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(\overline{K_n})=1$ untuk semua $n\ge 1$; $|E(\overline{K_n})|=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $c(v)=1$ untuk setiap $v\in V$; karena tidak ada sisi, syarat $c(u)\neq c(v)$ benar secara hampa sehingga $\chi\le 1$, dan karena $V\neq\emptyset$, setidaknya $1$ warna dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Enam komputer terisolasi tanpa koneksi jaringan cukup diberi satu label kanal frekuensi yang sama. Latihan: tentukan $\chi(G)$ jika graf memiliki $10$ simpul dan $0$ sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya graf sederhana berhingga; graf berlabel berbobot tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus dasar induksi dan pengujian formula pada Bab 14 (polinom kromatik).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\chi(\overline{K_n})=0$ hanya karena tidak ada sisi, padahal setiap simpul yang ada tetap memerlukan satu label warna.</p>

  </details>

  <details>
  <summary><h3>B. Graf Lengkap K_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara tegas bahwa $\chi(K_n)=n$ karena setiap pasangan simpul berbeda saling bertetangga. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian graf lengkap $K_n$; jumlah sisi $\binom{n}{2}$; argumen fungsi injektif dari $V$ ke $C$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(K_n)=n$ untuk setiap $n\ge 1$; untuk setiap $u\neq v$, $uv\in E(K_n)\implies c(u)\neq c(v)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi: nomori simpul $v_1,\dots,v_n$ lalu tetapkan $c(v_i)=i$ sehingga $\chi(K_n)\le n$. Batas bawah: setiap warna hanya memuat paling banyak $1$ simpul, jadi perlu minimal $n$ warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>$K_5$ tidak mungkin diwarnai $4$ warna karena lima simpulnya menuntut lima warna berbeda. Latihan: tentukan $\chi(K_6 - e)$ saat tepat satu sisi dihapus.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada graf lengkap sederhana; sifat planaritas $K_4$ dan non-planaritas $K_5$ milik Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi batas bawah bilangan klik $\omega(G)$ di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak $\chi(K_n - e)=n$ meski sudah ada satu pasangan simpul tidak bertetangga yang dapat berbagi warna.</p>

  </details>

  <details>
  <summary><h3>C. Graf Lintasan P_n dan Pohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa setiap lintasan dengan minimal satu sisi dan setiap pohon berorde minimal dua memiliki nomor kromatik tepat dua. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Pewarnaan selang-seling pada $P_n$; pewarnaan berbasis jarak (BFS) dari akar pada pohon $T$; kasus tunggal $P_1$ dengan $\chi(P_1)=1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(P_1)=1$; $\chi(P_n)=2$ untuk $n\ge 2$; setiap pohon $T$ dengan $|V(T)|\ge 2$ memenuhi $\chi(T)=2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih akar $r$ sembarang pada pohon $T$, hitung jarak $d(r,v)$, lalu tetapkan $c(v)=(d(r,v)\bmod 2)+1$. Setiap sisi menghubungkan aras paritas berbeda sehingga pasti beda warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pohon biner penuh tinggi $2$ dengan $7$ simpul cukup diwarnai $2$ warna menurut kedalaman genap dan ganjil. Latihan: warnai $P_7$ dan hitung banyak pewarnaan $2$-warna berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penelusuran pohon berbobot atau algoritme pohon rentang minimum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar karakterisasi graf bipartit di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pohon bercabang banyak memiliki derajat maksimum besar sehingga harus memerlukan lebih dari dua warna.</p>

  </details>

  <details>
  <summary><h3>D. Graf Siklus C_n Genap versus Ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus cabang $\chi(C_n)=2$ untuk $n$ genap dan $\chi(C_n)=3$ untuk $n$ ganjil ($n\ge 3$). Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Penelusuran selang-seling sepanjang keliling siklus; bentrok penutup pada simpul $v_n$ dan $v_1$ ketika $n$ ganjil; bukti bahwa $C_{2m+1}$ tak mungkin $2$-warna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(C_n)=2$ jika $n$ genap ($n\ge 4$); $\chi(C_n)=3$ jika $n$ ganjil ($n\ge 3$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri $c(v_i)=(i\bmod 2)+1$ untuk $i=1,\dots,n-1$. Jika $n$ genap, $c(v_n)=2\neq c(v_1)=1$. Jika $n$ ganjil, tetapkan $c(v_n)=3$ dan buktikan $2$ warna memaksa $c(v_n)=c(v_1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>$C_6$ bernomor kromatik $2$, sedangkan $C_7$ bernomor kromatik $3$. Latihan: buktikan tidak ada siklus ganjil yang dapat diberi pewarnaan $2$-warna valid.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas siklus sederhana tak berarah; sirkuit Euler dan siklus Hamilton dibahas di Buku 20 dan 21.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat siklus ganjil menjadi syarat perlu dan cukup pada teorema karakterisasi graf bipartit di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat $C_5$ seolah cukup $2$ warna dengan menghentikan penelusuran di $v_5$ tanpa memeriksa sisi penutup $v_5v_1$.</p>

  </details>

  <details>
  <summary><h3>E. Graf Roda W_n dan Bintang K_{1,m}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nomor kromatik graf roda $W_n$ (siklus $C_n$ ditambah satu simpul pusat yang terhubung ke seluruh simpul siklus) serta graf bintang. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Konstruksi $W_n=C_n+K_1$; efek penambahan simpul pusat universal; paritas keliling luar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(K_{1,m})=2$ untuk $m\ge 1$; $\chi(W_n)=3$ jika $n$ genap ($n\ge 4$), $\chi(W_n)=4$ jika $n$ ganjil ($n\ge 3$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpul pusat $x$ wajib memakai warna berbeda dari seluruh simpul siklus luar $C_n$. Karena itu $\chi(W_n)=1+\chi(C_n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Roda $W_4$ (siklus $4$ ditambah pusat) memiliki $\chi(W_4)=3$, sedangkan $W_5$ memiliki $\chi(W_5)=4$. Latihan: buktikan $\chi(G+K_1)=\chi(G)+1$ secara umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi $W_n$ didefinisikan eksplisit sebagai $n$ simpul keliling plus $1$ pusat (total $n+1$ simpul) guna mencegah ambiguitas literatur.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan gagasan operasi join graf $G+H$ pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Terkecoh konvensi penulis berbeda mengenai $W_n$ ($n$ simpul total versus $n+1$ simpul total) sehingga salah menentukan paritas siklus luar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pewarnaan Graf Bipartit dan Ciri Siklus Ganjil</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji graf $2$-terwarnai secara menyeluruh, membuktikan karakterisasi klasik bahwa graf bersifat bipartit jika dan hanya jika bebas siklus ganjil, serta memperkenalkan algoritme uji bipartit berbasis pencarian melebar (BFS) (Diestel, 2017; Bondy & Murty, 2008).</p>

  <details>
  <summary><h3>A. Kesetaraan antara Bipartit dan 2-Terwarnai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa definisi partisi bipartit $V=X\sqcup Y$ tanpa sisi di dalam $X$ maupun $Y$ identik dengan keberadaan pewarnaan-$2$ sejati. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf bipartit vs graf bipartit lengkap $K_{m,n}$; kasus graf kosong tanpa sisi ($\chi=1$) tetap termasuk $2$-terwarnai; kelas warna sebagai belahan bipartit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$G$ bipartit $\iff \chi(G)\le 2$; untuk $K_{m,n}$ dengan $m,n\ge 1$, $\chi(K_{m,n})=2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi belahan $X$ dengan warna $1$ dan belahan $Y$ dengan warna $2$; setiap sisi berujung satu di $X$ dan satu di $Y$, sehingga otomatis beda warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>$K_{3,4}$ mempunyai $12$ sisi namun hanya butuh $2$ warna. Latihan: beri alasan mengapa setiap subgraf dari $K_{m,n}$ selalu $2$-terwarnai.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bipartit tak berarah; pencocokan maksimum (matching) pada graf bipartit dipelajari di Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur graf dasar Bab 3 menuju teorema karakterisasi siklus ganjil Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim bahwa graf bipartit selalu memiliki $\chi(G)=2$, padahal graf tanpa sisi dengan $|V|\ge 1$ adalah bipartit bernomor kromatik $1$.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Karakterisasi Bebas Siklus Ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema pokok: sebuah graf $G$ bersifat $2$-terwarnai (bipartit) jika dan hanya jika $G$ tidak memuat siklus berpanjang ganjil. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Arah maju (pewarnaan-$2$ melarang siklus ganjil); arah balik (pewarnaan paritas jarak BFS pada tiap komponen terhubung).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$G$ bipartit $\iff G$ tidak memuat subgraf isomorfik $C_{2m+1}$ ($m\ge 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terdapat sisi $uv$ dengan $d(r,u)$ dan $d(r,v)$ berparitas sama dalam pohon BFS, gabungkan lintasan $r\leadsto u$, sisi $uv$, dan $v\leadsto r$ dari simpul leluhur bersama terdekat untuk membentuk siklus ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ada dua lintasan terpendek dari akar $r$ ke $u$ dan $v$ yang bertemu di leluhur $w$, maka $d(w,u)+d(w,v)+1$ selalu ganjil ketika $d(r,u)\equiv d(r,v)\pmod 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti langsung untuk graf terhubung lalu diperluas ke tiap komponen; karakterisasi graf 3-terwarnai tidak memiliki ciri terlarang sesederhana ini.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengaudit jadwal dua shift dan mendeteksi hambatan non-bipartit di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan seluruh lintasan dari akar $r$ ke $u$ dan $v$ tanpa membuang ruas awalan bersama, sehingga menghasilkan walk tertutup alih-alih siklus sederhana.</p>

  </details>

  <details>
  <summary><h3>C. Algoritme BFS Dua Warna dan Pelaporan Saksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang prosedur sistematis untuk memutuskan apakah suatu graf $2$-terwarnai dalam waktu linear $O(|V|+|E|)$, sekaligus menghasilkan pewarnaan atau siklus ganjil sebagai saksi. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Antrean FIFO; pemberian warna bergantian pada tetangga baru; deteksi konflik tepi silang; konstruksi saksi siklus ganjil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas waktu $O(n+m)$ dengan $n=|V|, m=|E|$; status warna $\in\{0(\text{belum}), 1, 2\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari simpul tak berwarna $r$, beri warna $1$, masukkan ke antrean. Untuk tiap tetangga $v$ dari $u$: jika belum berwarna, beri $3-c(u)$ dan antrekan; jika $c(v)=c(u)$, hentikan dan laporkan gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalankan BFS pada graf $1-2, 2-3, 3-4, 4-5, 5-1$: $c(1)=1, c(2)=2, c(5)=2, c(3)=1, c(4)=1$; sisi $3-4$ memicu bentrok warna $1$ sehingga terdeteksi siklus ganjil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengoptimalkan pemrograman rendah tingkat; penekanan pada ketepatan alur dan sertifikat hasil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding algoritme polinomial terhadap sifat sulitnya masalah $3$-warna di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengulang loop BFS untuk komponen terhubung yang belum dikunjungi sehingga graf tak terhubung salah dikira bipartit.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Banyak Pewarnaan-2 pada Graf Bipartit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis berapa banyak pemetaan $2$-warna berbeda yang sah pada graf bipartit terhubung versus tak terhubung. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Ketunggalan partisi bipartit pada graf terhubung; pertukaran label warna global; rumus $2^r$ untuk $r$ komponen terhubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ bipartit dengan $r$ komponen terhubung, banyak pewarnaan-$2$ sejati (memakai paling banyak $2$ warna) tepat $2^r$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tiap komponen, tentukan warna satu simpul patokan (dua pilihan); warna semua simpul lain dalam komponen tersebut langsung terkunci oleh lintasan penghubung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gabungan lepas $C_4\sqcup P_3$ memiliki $2$ komponen bipartit sehingga tersedia $2^2=4$ pewarnaan-$2$ sejati. Latihan: berapa banyak yang benar-benar memakai kedua warna?</p>

  <h4>Batas Cakupan</h4>
  <p>Hitung hanya memakai dua warna tetap; penghitungan umum $P(G,k)$ dipelajari di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju evaluasi polinom kromatik di $k=2$ pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $2^r-2$ tanpa membedakan apakah pertanyaan memperbolehkan pewarnaan monokromatik pada graf kosong.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Non-Bipartit Tersembunyi pada Graf Berpola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca mengenali siklus ganjil tersembunyi di tengah graf yang tampak simetris atau tergambar tanpa segitiga. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Segitiga sebagai siklus ganjil terpendek ($C_3$); graf bebas segitiga yang tetap memuat $C_5$ atau $C_7$; teknik pewarnaan coba-coba paksa (forcing).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan subgraf $C_5$ atau $C_7$ sudah cukup menjamin $\chi(G)\ge 3$ meski graf tidak memiliki segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih simpul berderajat tinggi, paksa warnanya menjadi $1$, rambatkan warna $2$ ke tetangganya dan $1$ ke jarak $2$, lalu catat kontradiksi bila dua simpul bertetangga terpaksa bernilai sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf Petersen ($10$ simpul, $15$ sisi) bebas segitiga namun memiliki siklus $5$, sehingga bukan bipartit dan $\chi\ge 3$. Latihan: buktikan $\chi(\text{Petersen})=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap ketiadaan segitiga dengan $\chi=4$ ditunda ke Bab 6 (Mycielski).</p>

  <h4>Keterkaitan</h4>
  <p>Membangun kepekaan terhadap jebakan menduga bebas segitiga pasti bipartit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan segitiga otomatis menjadikan graf bipartit karena lupa memeriksa siklus panjang $5, 7, 9$.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Pembuktian dan Sertifikasi Bipartit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kumpulan soal terstruktur untuk membuktikan graf bipartit melalui partisi eksplisit atau menyangkalnya melalui saksi siklus ganjil. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Daftar latihan bertingkat; pembuktian kubus hiper $Q_d$ bersifat bipartit; penentuan nilai minimum penghapusan sisi agar graf menjadi bipartit (pengantar max-cut sederhana).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kubus hiper $Q_d$: himpunan simpul string biner panjang $d$; sisi jika jarak Hamming tepat $1$; partisi menurut paritas bobot Hamming.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $Q_d$, pisahkan string dengan jumlah angka $1$ genap ke $X$ dan ganjil ke $Y$. Setiap perubahan satu bit membalik paritas sehingga tidak ada sisi dalam $X$ maupun $Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan $Q_3$ ($8$ simpul, $12$ sisi) bernomor kromatik $2$ tanpa menggambarnya. Latihan: berapa sisi minimum yang harus dihapus agar $K_4$ menjadi bipartit?</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah optimasi max-cut umum tidak dibahas karena fokus pada struktur bipartit dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian graf $2$-warna sebelum masuk batas bawah nomor kromatik umum di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang siklus dengan menghitung jumlah simpul plus satu (menulis $C_4$ sebagai ganjil) alih-alih jumlah sisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Batas Bawah Nomor Kromatik: Klik dan Himpunan Bebas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan dua batas bawah paling mendasar bagi $\chi(G)$—bilangan klik $\omega(G)$ dan rasio $|V(G)|/\alpha(G)$—serta cara menggabungkannya untuk membuktikan ketidaksamaan tajam (Diestel, 2017; West, 2001).</p>

  <details>
  <summary><h3>A. Bilangan Klik omega(G) sebagai Batas Bawah Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan klik dan bilangan klik $\omega(G)$ lalu membuktikan ketidaksamaan fundamental $\chi(G)\ge \omega(G)$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian klik (subgraf lengkap); bilangan klik $\omega(G)$; perbedaan klik maksimal (tidak bisa diperluas) vs klik maksimum (paling besar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\omega(G)=\max\{|S|:S\subseteq V,\ G[S]\cong K_{|S|}\}$; batas bawah $\chi(G)\ge \omega(G)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan subgraf lengkap terbesar $H\cong K_t$ di dalam $G$; karena setiap dua simpul di $H$ bertetangga, $H$ wajib menerima $t$ warna berbeda sehingga $\chi(G)\ge t$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf rumah ($C_4$ + segitiga) memiliki $\omega=3$, langsung menjamin $\chi\ge 3$. Latihan: beri contoh graf dengan klik maksimal berukuran $2$ sekaligus klik maksimum berukuran $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencarian $\omega(G)$ pada graf besar bersifat sulit; fokus di sini adalah identifikasi lokal pada graf kecil dan menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas sifat monoton subgraf Bab 2C ke indikator praktis paling populer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu klik maksimal berukuran $t$ yang ditemukan pertama sudah pasti bernilai $\omega(G)$.</p>

  </details>

  <details>
  <summary><h3>B. Bilangan Kebebasan alpha(G) dan Batas Bawah Global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan batas bawah $\chi(G)\ge \lceil |V(G)|/\alpha(G)\rceil$ berdasarkan kapasitas maksimum setiap kelas warna. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian himpunan bebas; bilangan kebebasan $\alpha(G)$; keterbatasan ukuran setiap kelas warna $|V_i|\le \alpha(G)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha(G)=\max\{|I|:I\subseteq V,\ E(G[I])=\emptyset\}$; karena $\sum_{i=1}^k |V_i|=|V|\le k\alpha(G)$, berlaku $\chi(G)\ge \lceil |V|/\alpha(G)\rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde $n=|V(G)|$, tentukan atau batasi atas nilai $\alpha(G)$, hitung hasil bagi $n/\alpha(G)$, lalu bulatkan ke atas (ceiling).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_5$, $n=5$ dan $\alpha(C_5)=2$, sehingga $\chi(C_5)\ge \lceil 5/2\rceil = 3$, jauh lebih tajam daripada $\omega(C_5)=2$. Latihan: evaluasi batas ini pada $C_7$ dan graf Petersen.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyentuh pembulatan ke atas bilangan bulat tanpa masuk ke pewarnaan fraksional $\chi_f(G)$.</p>

  <h4>Keterkaitan</h4>
  <p>Mampu memberi batas bawah tajam pada graf bebas segitiga seperti $C_5$ dan $M_4$ (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan ke atas ketika $|V|/\alpha(G)$ berupa pecahan (menulis $\chi\ge 2{,}5$ saja tanpa menegaskan $\chi\ge 3$).</p>

  </details>

  <details>
  <summary><h3>C. Hubungan antara Komplemen Graf, Klik, dan Himpunan Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dualitas struktural antara klik di $G$ dan himpunan bebas di komplemen $\overline{G}$, serta akibat Nordhaus-Gaddum pengenalan. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi graf komplemen $\overline{G}$; kesamaan $\omega(G)=\alpha(\overline{G})$; intuisi keseimbangan warna antara $G$ dan $\overline{G}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\omega(G)=\alpha(\overline{G})$ dan $\alpha(G)=\omega(\overline{G})$; akibat langsung $\chi(G)\chi(\overline{G})\ge |V(G)|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $\chi(G)\chi(\overline{G})\ge n$, gunakan $\chi(G)\ge n/\alpha(G)$ dan $\chi(\overline{G})\ge \omega(\overline{G})=\alpha(G)$, lalu kalikan kedua ketidaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_5\cong \overline{C_5}$, $\chi(C_5)\chi(\overline{C_5})=3\cdot 3=9\ge 5$. Latihan: buktikan pula $\chi(G)+\chi(\overline{G})\ge 2\sqrt{n}$ dengan AM-GM.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas atas Nordhaus-Gaddum ($\chi(G)+\chi(\overline{G})\le n+1$) hanya disebut sebagai proyek pengayaan opsional.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis Bab 5A dan 5B menjadi satu kerangka dualitas yang ringkas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar $\alpha(G)$ dengan $\chi(\overline{G})$ secara langsung tanpa ketidaksamaan.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan Ketajaman omega(G) versus ceil(n/alpha(G))</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan kapan batas klik lebih kuat, kapan batas himpunan bebas lebih kuat, dan mengapa keduanya bisa jauh di bawah $\chi(G)$. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Kasus graf lengkap (keduanya sama); kasus siklus ganjil ($n/\alpha$ menang); kasus graf dengan tambahan simpul terisolasi ($\omega$ bertahan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih celah (gap) $\chi(G)-\omega(G)$ dan $\chi(G)-\lceil n/\alpha(G)\rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel tiga baris berisi $n, \omega(G), \alpha(G)$, kedua batas bawah, lalu ambil $\max(\omega(G), \lceil n/\alpha(G)\rceil)$ sebagai batas terbaik dari keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $K_4\sqcup \overline{K_5}$: $n=9$, $\omega=4$, $\alpha=6$, sehingga $\lceil 9/6\rceil=2$ kalah jauh dari $\omega=4$. Latihan: bandingkan kedua batas pada graf Petersen ($n=10,\omega=2,\alpha=4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan dua batas klasik; metode spektral (batas Hoffman) tidak masuk ruang lingkup buku dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi contoh ekstrem Bab 6 di mana $\omega(G)=2$ tetapi $\chi(G)$ dapat dibuat sebesar mungkin.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hanya satu rumus batas bawah lalu menyimpulkan bahwa batas bawah sudah tidak bisa ditingkatkan lagi.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Evaluasi Batas Bawah dan Pembuktian Eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Serangkaian soal latihan untuk menentukan $\chi(G)$ dengan memadukan $\max(\omega, \lceil n/\alpha\rceil)$ dan konstruksi warna. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf roda; graf Petersen; gabungan siklus ganjil dan klik; soal pembuktian tanpa gambar menggunakan daftar ketetanggaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat ganda: subgraf $K_t$ atau batas atas $\alpha(G)$ untuk sisi bawah, dan tabel $c:V\to[k]$ untuk sisi atas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan berurutan: (1) cari $\omega(G)$ lokal, (2) estimasi $\alpha(G)$ global, (3) cari pewarnaan eksplisit sekecil mungkin, (4) cek apakah batas bawah dan atas sudah bertemu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf Petersen ($10$ simpul, bebas segitiga, $\alpha=4$), batas $\lceil 10/4\rceil=3$ langsung mengunci $\chi\ge 3$; satu pewarnaan $3$-warna menutup bukti $\chi=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh contoh berorde kecil agar dapat diperiksa manual tanpa bantuan perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup fondasi batas bawah sebelum kejutan teori Mycielski pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim batas atas $\alpha(G)$ dari satu himpunan bebas contoh saja tanpa membuktikan tidak ada himpunan bebas yang lebih besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Graf Bebas Segitiga dan Konstruksi Mycielski</h2></summary>

<p><strong>Catatan:</strong> Bab ini mematahkan intuisi keliru bahwa nomor kromatik besar selalu berasal dari klik besar, melalui konstruksi eksplisit Mycielski (1955) yang membangun graf bebas segitiga bernomor kromatik setinggi apa pun.</p>

  <details>
  <summary><h3>A. Mitos Klik Besar dan Graf Grötzsch (M_4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan graf Grötzsch ($11$ simpul, $20$ sisi) sebagai graf bebas segitiga terkecil yang membutuhkan tepat $4$ warna. Rujukan: Mycielski (1955).</p>

  <h4>Poin bahasan</h4>
  <p>Orde $11$ dan ukuran $20$; deret derajat lima buah $3$, lima buah $4$, satu buah $5$; bebas segitiga ($\omega=2$); bukti ringkas $\chi=4$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$M_4$: $V=\{v_0,\dots,v_4,u_0,\dots,u_4,w\}$; $v_iv_{i+1}\in E$, $u_iv_{i\pm 1}\in E$ (indeks mod $5$), $wu_i\in E$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan $M_4$ $3$-terwarnai. Tunjukkan bahwa siklus $C_5$ luar memakai ketiga warna, salah satu warna hanya muncul sekali, lalu warna itu memaksa simpul bayangan $u_i$ terkait menggunakan tiga warna sehingga $w$ kehabisan warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi jumlah sisi $M_4$: $5$ sisi di $C_5$, $10$ sisi antara $u_i$ dan $v_{i\pm 1}$, serta $5$ sisi dari $w$ ke $u_i$; total $5+10+5=20$. Latihan: susun pewarnaan $4$-warna eksplisit untuk $M_4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketunggalan minimalitas Grötzsch secara penuh; fokus pada verifikasi sifat $\omega=2,\chi=4$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan menuju induksi konstruksi umum Mycielski pada Bab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $M_4$ memiliki segitiga di sekitar simpul puncak $w$, padahal seluruh tetangga $w$ adalah himpunan bebas $\{u_0,\dots,u_4\}$.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Umum Mycielski M(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan langkah konstruksi graf Mycielski $M(G)$ dari sebarang graf sederhana $G$ berorde $n$ menjadi graf berorde $2n+1$. Rujukan: Mycielski (1955).</p>

  <h4>Poin bahasan</h4>
  <p>Penambahan simpul bayangan $u_i$ untuk tiap $v_i$; penyalinan ketetanggaan ke $v_i$ asal (tanpa sisi antar-$u_i$); simpul puncak $w$ terhubung ke semua $u_i$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$|V(M(G))|=2n+1$; $|E(M(G))|=3|E(G)|+n$; $N_{M(G)}(u_i)=N_G(v_i)\cup\{w\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin $G$, buat himpunan bayangan $U=\{u_1,\dots,u_n\}$, hubungkan $u_i$ ke setiap $v_j$ yang bertetangga dengan $v_i$ di $G$, lalu tambahkan simpul $w$ yang bertetangga ke seluruh $U$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mulai dari $M_2=K_2$ ($2$ simpul, $1$ sisi), dihasilkan $M_3=C_5$ ($5$ simpul, $5$ sisi), lalu $M_4$ Grötzsch ($11$ simpul, $20$ sisi). Latihan: hitung $|V(M_5)|$ dan $|E(M_5)|$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi berfokus pada pelestarian sifat bebas segitiga, bukan meminimalkan jumlah simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan keluarga graf uji yang mematahkan dugaan batas bawah berbasis klik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan simpul bayangan $u_i$ ke $u_j$ satu sama lain sehingga secara tidak sengaja membentuk segitiga baru.</p>

  </details>

  <details>
  <summary><h3>C. Bukti Pelestarian Sifat Bebas Segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika $G$ bebas segitiga ($\omega(G)\le 2$), maka $M(G)$ juga pasti bebas segitiga. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Analisis kasus segitiga berdasarkan jumlah simpul yang berasal dari $V(G)$, $U$, dan $\{w\}$; ketiadaan sisi di dalam $U$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\omega(G)=2 \implies \omega(M(G))=2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila ada segitiga di $M(G)$: tidak mungkin memuat $w$ karena tetangga $w$ semuanya di $U$ yang bebas; tidak mungkin memuat dua simpul di $U$ karena $U$ bebas; jika memuat satu $u_i$ dan dua $v_j,v_k$, ganti $u_i$ dengan $v_i$ untuk memperoleh segitiga di $G$ (kontradiksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $M_3=C_5$ yang dibuat dari $K_2$, tidak ada satu pun segitiga; cek seluruh $5$ simpul secara langsung. Latihan: uji apa yang terjadi pada $\omega(M(K_3))$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan bebas segitiga ($K_3$); bebas siklus lebih panjang seperti $C_4$ atau $C_5$ bukan tujuan Mycielski.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampingan dengan Bab 6D untuk melengkapi teorema Mycielski.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $M(G)$ juga selalu bebas $C_4$, padahal keberadaan $C_4$ sangat mungkin muncul melalui simpul bayangan dan puncak $w$.</p>

  </details>

  <details>
  <summary><h3>D. Bukti Kenaikan Nomor Kromatik chi(M(G)) = chi(G) + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kedua arah bahwa konstruksi Mycielski menaikkan nomor kromatik tepat sebesar satu. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Arah atas: salin warna $v_i$ ke $u_i$ lalu beri $w$ warna baru $k+1$. Arah bawah: argumen pewarnaan ulang $v_i$ memakai warna $u_i$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(M(G))=\chi(G)+1$ untuk setiap graf sederhana $G$ berorde $n\ge 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah bawah, andaikan $M(G)$ memiliki pewarnaan $k$-warna dengan $c(w)=k$. Maka seluruh $u_i$ memakai warna dalam $\{1,\dots,k-1\}$. Setiap $v_i$ yang berwarna $k$ diwarnai ulang menjadi $c(u_i)$; periksa bahwa tidak ada sisi $v_iv_j$ menjadi sewarna, sehingga $G$ cukup $(k-1)$-warna (kontradiksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $G=C_5$ ($\chi=3$), pewarnaan $3$-warna pada $M_4$ gagal persis karena penggantian warna $3$ pada simpul $C_5$ dengan warna bayangan memaksa $C_5$ menjadi $2$-terwarnai.</p>

  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan logika pembuktian induktif; varian Zykov tidak dibahas detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab tuntas bahwa selisih $\chi(G)-\omega(G)$ tidak terbatas.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan bahwa $v_i$ dan $v_j$ bertetangga tidak mungkin keduanya berwarna $k$ sebelum mewarnai ulang ke $c(u_i)$ dan $c(u_j)$.</p>

  </details>

  <details>
  <summary><h3>E. Implikasi bagi Pemodelan dan Strategi Pembuktian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan makna praktis teorema Mycielski saat menganalisis graf konflik dunia nyata yang tampak jarang segitiga. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Pertumbuhan ukuran graf Mycielski ($2, 5, 11, 23, 47, \dots$); akibat terhadap heuristik lokal; perlunya pandangan global dalam pewarnaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Orde $n_k = 2n_{k-1}+1 = 3\cdot 2^{k-2}-1$ untuk $M_k$ ($k\ge 2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus rekursi orde $n_2=2, n_3=5, n_4=11, n_5=23$ untuk melihat seberapa cepat graf bebas segitiga membesar ketika $\chi$ naik satu tingkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf $M_5$ bebas segitiga memiliki $23$ simpul dan membutuhkan $5$ warna. Latihan: hitung $n_6$ dan jumlah sisi $M_5$ serta $M_6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim $M_k$ sebagai graf terkecil untuk $k\ge 5$; masalah ukuran minimum graf bebas segitiga bernomor kromatik $k$ tetap terbuka luas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan batas bawah dan membuka transisi menuju algoritme pewarnaan praktis di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa graf bebas segitiga dengan $15$ simpul pasti bisa $4$-warna atau $3$-warna tanpa memeriksa struktur globalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Algoritme Rakus (Greedy Coloring) dan Pengaruh Urutan Simpul</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan algoritme pewarnaan paling sederhana—algoritme rakus berurutan—membuktikan batas atas $\chi(G)\le \Delta(G)+1$, sekaligus menunjukkan betapa drastisnya pengaruh urutan simpul terhadap jumlah warna yang dihasilkan (West, 2001; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Mekanisme Algoritme Rakus Berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan langkah kerja algoritme rakus (first-fit greedy coloring) yang memproses simpul satu per satu dan memberi warna bulat terkecil yang masih sah. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Urutan masukan $\sigma=(v_1,\dots,v_n)$; himpunan warna tetangga yang sudah diwarnai; pemilihan indeks terkecil yang belum dipakai; jaminan pewarnaan sejati.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$c(v_i)=\min\{k\in\mathbb{N}:k\notin\{c(v_j):j\text{ kurang dari }i,\ v_iv_j\in E\}\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $i=1$ hingga $n$: kumpulkan warna dari seluruh tetangga $v_i$ yang indeksnya lebih kecil dari $i$, lalu tetapkan bilangan asli terkecil yang tidak ada dalam kumpulan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalankan pada $P_4: v_1-v_2-v_3-v_4$ dengan urutan $(v_1,v_4,v_2,v_3)$: $c(v_1)=1, c(v_4)=1, c(v_2)=2, c(v_3)=3$ (memakai $3$ warna walau $\chi(P_4)=2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pewarnaan sekuensial daring (online/first-fit) tanpa pengurutan awal khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin dasar yang disempurnakan oleh Welsh-Powell (Bab 9) dan DSATUR (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa warna tetangga yang belum diproses atau lupa selalu memulai pencarian warna dari angka $1$ (bukan melanjutkan angka terakhir).</p>

  </details>

  <details>
  <summary><h3>B. Batas Atas Derajat Maksimum Delta(G) + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan batas atas klasik $\chi(G)\le \Delta(G)+1$ langsung dari cara kerja algoritme rakus pada urutan simpul sembarang. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi derajat maksimum $\Delta(G)$; paling banyak $\Delta(G)$ tetangga terlarang saat mewarnai satu simpul; keberadaan setidaknya satu warna tersisa di $\{1,\dots,\Delta(G)+1\}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(G)\le \Delta(G)+1$ untuk setiap graf sederhana berhingga $G$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada langkah ke-$i$, simpul $v_i$ memiliki paling banyak $d(v_i)\le \Delta(G)$ tetangga berwarna. Dengan demikian, dari daftar warna $\{1,\dots,\Delta(G)+1\}$, minimal satu warna pasti belum terpakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf dengan $\Delta(G)=4$ pasti bisa diwarnai paling banyak $5$ warna oleh urutan apa pun. Latihan: beri contoh graf dengan $\Delta=4$ yang mencapai $\chi=5$ dan yang hanya $\chi=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbaikan tajam menjadi $\Delta(G)$ untuk hampir semua graf terhubung dibahas khusus di Bab 8 (Teorema Brooks).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas atas universal termudah untuk seluruh bab pewarnaan algoritmik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\Delta(G)+1$ adalah nilai eksak $\chi(G)$ untuk graf berderajat maksimum tinggi seperti bintang $K_{1,100}$.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan Ekstrem pada Urutan: Graf Mahkota</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan bagaimana urutan simpul buruk dapat menggagalkan algoritme rakus pada graf bipartit sederhana ($\chi=2$) hingga menghasilkan warna sebanyak mungkin. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf mahkota $K_{r,r}-M$ (khususnya $r=3$ yang isomorfik $C_6$); perbandingan urutan baik versus buruk; bukti bahwa algoritme rakus bisa memakai $r$ warna padahal $\chi=2$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $K_{r,r}-M$ ($\{a_1,\dots,a_r\}$ dan $\{b_1,\dots,b_r\}$, sisi $a_ib_j$ untuk $i\neq j$): urutan $(a_1,b_1,\dots,a_r,b_r)$ menghasilkan $r$ warna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah $1$: $a_1,b_1$ tak bertetangga sehingga keduanya berwarna $1$. Langkah $i$: $a_i$ bertetangga dengan $b_1,\dots,b_{i-1}$ (warna $1..i-1$) sehingga terpaksa berwarna $i$, begitu pula $b_i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terverifikasi untuk $r=3$ ($C_6$): urutan $(a_1,b_1,a_2,b_2,a_3,b_3)$ memberi $(1,1,2,2,3,3)$ ($3$ warna), sedangkan $(a_1,a_2,a_3,b_1,b_2,b_3)$ memberi $2$ warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat batas rasio kompetitif yang buruk untuk algoritme daring tanpa tinjauan masa depan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 9 untuk menunjukkan keterbatasan bahkan ketika derajat semua simpul seragam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena urutan buruk memakai $3$ warna, maka $\chi(C_6)$ harus $3$.</p>

  </details>

  <details>
  <summary><h3>D. Keberadaan Urutan Optimal bagi Setiap Graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap graf $G$ selalu terdapat paling tidak satu urutan simpul $\sigma^*$ yang membuat algoritme rakus memakai tepat $\chi(G)$ warna. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Mengurutkan simpul berdasarkan kelas warna dari pewarnaan optimal; sifat monokromatik setiap blok; mengapa menemukannya sulit secara komputasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $V_1,\dots,V_{\chi(G)}$ adalah partisi optimal, susun semua simpul $V_1$ lebih dulu, disusul $V_2$, dst.; rakus memakai paling banyak $\chi(G)$ warna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena semua simpul di $V_1$ tidak bertetangga, rakus memberi mereka warna $1$. Simpul di $V_2$ tidak bertetangga satu sama lain sehingga paling tinggi mendapat warna $2$, dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_6$, urutan $(a_1,a_2,a_3,b_1,b_2,b_3)$ mengelompokkan kelas warna sehingga tepat $2$ warna keluar. Latihan: tuliskan satu urutan optimal untuk graf rumah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fakta eksistensi ini bersifat non-konstruktif karena memerlukan pewarnaan optimal lebih dulu.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alasan mengapa riset heuristik (Bab 9–10) berfokus pada perancangan urutan simpul cerdas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira eksistensi urutan optimal berarti mencoba semua urutan selalu praktis pada graf besar (padahal ada $n!$ urutan).</p>

  </details>

  <details>
  <summary><h3>E. Urutan Berbasis BFS/DFS dan Degenerasi Pengenalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep degenerasi $d(G)$ sebagai ukuran kerapatan lokal yang menajamkan batas atas rakus jauh melampaui $\Delta(G)+1$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi graf $d$-degenerasi (tiap subgraf tak kosong punya simpul berderajat $\le d$); urutan penghapusan derajat terkecil terbalik; batas $\chi(G)\le d(G)+1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan pewarnaan (coloring number) $\text{col}(G)=d(G)+1$; selalu berlaku $\chi(G)\le d(G)+1\le \Delta(G)+1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus berulang kali simpul berderajat terkecil di graf tersisa dan dorong ke tumpukan; balikkan urutan tumpukan saat menjalankan algoritme rakus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap pohon $T$ bersifat $1$-degenerasi meski $\Delta(T)$ bisa sangat besar; maka urutan terbalik menjamin rakus memakai tepat $2$ warna. Latihan: cari degenerasi graf rumah.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail penuh smallest-last ordering dibahas bersama DSATUR di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara teoretis mengapa graf jarang (sparse) dapat diwarnai jauh lebih sedikit warna daripada batas derajat maksimum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung degenerasi dari derajat minimum graf awal saja tanpa memperbarui derajat setelah simpul dihapus.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Penelusuran Tabel Rakus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca menjalankan penelusuran langkah demi langkah algoritme rakus pada beberapa urutan berbeda dalam format tabel audit. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Kolom tabel: langkah, simpul, tetangga berwarna, warna terlarang, warna terpilih; analisis perubahan hasil antarurutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran berupa vektor warna lengkap dan jumlah warna $k_{\text{rakus}}(\sigma)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu isi kolom tetangga berwarna hanya dengan simpul dari baris-baris sebelumnya, hindari melirik baris berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua urutan berbeda pada siklus $C_5$ dan satu pohon $6$ simpul: tunjukkan urutan mana yang menembus batas optimal dan mana yang memboroskan satu warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh soal dapat dieksekusi manual dalam beberapa menit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar format pelaporan penelusuran untuk Welsh-Powell (Bab 9) dan DSATUR (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah angka warna simpul sebelumnya di tengah proses (backtracking), yang melanggar definisi algoritme rakus murni.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas Atas Derajat Maksimum dan Teorema Brooks</h2></summary>

<p><strong>Catatan:</strong> Bab ini meningkatkan batas atas $\Delta(G)+1$ menjadi $\Delta(G)$ bagi hampir semua graf terhubung melalui Teorema Brooks (1941), termasuk analisis lengkap kasus pengecualian serta alur pembuktian terstruktur.</p>

  <details>
  <summary><h3>A. Kasus Tak Reguler: Perbaikan Mudah dari Delta + 1 ke Delta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan lebih dulu kasus paling mudah dari Teorema Brooks: jika graf terhubung $G$ tidak reguler, maka $\chi(G)\le \Delta(G)$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Keberadaan simpul $x$ dengan $d(x)$ kurang dari $\Delta(G)$; pembangunan pohon rentang BFS berakar di $x$; urutan terbalik dari jarak terjauh ke $x$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ terhubung dan $\delta(G)$ kurang dari $\Delta(G)$, maka $\chi(G)\le \Delta(G)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun simpul menurut jarak menurun dari $x$ (diakhiri $x$ terakhir). Setiap simpul $v\neq x$ mempunyai minimal satu tetangga lebih dekat ke $x$ yang belum berwarna, jadi tetangga berwarnanya paling banyak $\Delta-1$. Terakhir $x$ memiliki $d(x)\le \Delta-1$ tetangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf rumah ($\Delta=3, \delta=2$) langsung terjamin $\chi\le 3$ dengan mengurutkan mulai dari jarak terjauh terhadap $e$. Latihan: susun urutan BFS terbalik pada $P_4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus graf terhubung tak reguler; graf reguler memerlukan argumen keterhubungan-2 dan pasangan cherry di Bab 8B–8D.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa kasus sulit Teorema Brooks hanya tinggal graf reguler $\Delta\ge 3$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan urutan DFS atau BFS maju (akar di awal) alih-alih urutan terbalik (akar di akhir), sehingga sifat tetangga belum berwarna hilang.</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan Resmi Teorema Brooks dan Dua Pengecualian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan Teorema Brooks (1941) secara persis beserta verifikasi mengapa graf lengkap dan siklus ganjil menjadi satu-satunya pengecualian terhubung. Rujukan: Brooks (1941).</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan resmi Brooks; pengecualian $K_n$ ($\chi=n, \Delta=n-1$); pengecualian $C_{2m+1}$ ($\chi=3, \Delta=2$); syarat graf terhubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ graf sederhana terhubung dan bukan graf lengkap maupun siklus ganjil, maka $\chi(G)\le \Delta(G)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek secara berurutan: (1) apakah $G$ terhubung? (2) apakah $G\cong K_n$? (3) apakah $G\cong C_{2m+1}$? Bila ketiga cek lolos (terhubung dan bukan dua pengecualian), klaim $\chi(G)\le \Delta(G)$ berlaku pasti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf Petersen ($3$-reguler, bukan $K_4$, bukan siklus ganjil) langsung terjamin $\chi(\text{Petersen})\le 3$. Latihan: periksa apakah $K_{3,3}$ dan $Q_3$ memenuhi syarat Brooks.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada graf sederhana tanpa gelung atau sisi ganda; versi graf majemuk berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan batas bawah Bab 5 ($\omega=2, n/\alpha=3$) dan batas atas $\Delta=3$ untuk memastikan $\chi(\text{Petersen})=3$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Brooks pada graf tak terhubung tanpa memeriksa tiap komponen terhubung (komponen $K_4$ di tengah graf berderajat $3$ tetap melanggar jika tidak dipisah).</p>

  </details>

  <details>
  <summary><h3>C. Graf Ber-Delta 2: Pembuktian Mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan kasus kecil $\Delta(G)\le 2$ secara tuntas karena semua graf terhubung berderajat maksimum paling banyak $2$ hanyalah lintasan atau siklus. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Kasus $\Delta=0$ ($K_1$); kasus $\Delta=1$ ($K_2$); kasus $\Delta=2$ (lintasan $P_n$ atau siklus $C_n$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\Delta(G)=2$: $\chi(G)=2$ kecuali bila $G$ memuat komponen siklus ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa setiap komponen terhubung dengan derajat maksimum $2$ pasti berupa lintasan atau siklus, lalu terapkan hasil eksak dari Bab 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah graf terhubung $10$ simpul dengan semua simpul berderajat $2$ adalah $C_{10}$ sehingga $\chi=2\le \Delta$. Latihan: verifikasi semua kasus kecil $\Delta\le 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyentuh kasus tak terhingga; semua graf diasumsikan berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyisakan hanya kasus graf $\Delta$-reguler dengan $\Delta\ge 3$ untuk pembuktian utama Bab 8D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $K_1$ ($\Delta=0, \chi=1$) dan $K_2$ ($\Delta=1, \chi=2$) sudah tercakup dalam pengecualian graf lengkap $K_n$.</p>

  </details>

  <details>
  <summary><h3>D. Alur Bukti Kasus Reguler (Delta >= 3) dengan Pasangan Cherry</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan gagasan bukti Lovász yang ringkas untuk graf $\Delta$-reguler terhubung ($\Delta\ge 3$) menggunakan tiga simpul $x, y, z$ dengan $xy, xz\in E$ namun $yz\notin E$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian kasus memiliki simpul potong (cut-vertex) vs $2$-terhubung; pemanfaatan pasangan $(y,z)$ yang bertetangga ke $x$ tanpa saling bertetangga; pewarnaan $c(y)=c(z)=1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ bukan klik dan terhubung, selalu terdapat $x,y,z$ dengan $xy,xz\in E$ dan $yz\notin E$ (cherry).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun urutan simpul dengan $y$ dan $z$ di posisi $1$ dan $2$, sisanya diurutkan mundur dari jarak BFS ke $x$ (diakhiri $x$ terakhir). Saat mewarnai $x$, dua tetangganya ($y,z$) memakai warna $1$, menyisakan paling banyak $\Delta-1$ warna terlarang sehingga warna ke-$\Delta$ masih bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf $Q_3$ ($3$-reguler), pilih $x=000, y=100, z=010$ ($yz\notin E$). Warnai $y=1, z=1$, selesaikan urutan ke arah $x$, sehingga $x$ selalu mendapat warna dari $\{2,3\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus halus memilih $(x,y,z)$ agar $G-\{y,z\}$ tetap terhubung (kasus $2$-terhubung vs $3$-terhubung) diringkas tanpa mengorbankan logika utama.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan teknik memilih urutan khusus untuk algoritme rakus.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan bahwa menghapus sebarang pasangan $(y,z)$ selalu meninggalkan $G-\{y,z\}$ tetap terhubung.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Penerapan Cepat Teorema Brooks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penentuan batas atas kromatik secara cepat pada graf reguler terkenal seperti prisma, Petersen, dan hiperkubus. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Tabel pemeriksaan $\Delta(G)$, apakah $K_n$, apakah $C_{2m+1}$, dan batas Brooks; penggabungan dengan batas bawah $\omega(G)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf prisma $C_n\square K_2$: graf $3$-reguler berorde $2n$, bukan $K_4$ ($n\ge 3$), sehingga $\chi\le 3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi derajat tiap simpul terlebih dahulu; bila graf $d$-reguler dengan $d\ge 3$ dan bukan $K_{d+1}$, segera tulis $\chi(G)\le d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf dodekahedron ($20$ simpul, $3$-reguler) langsung terjamin $\chi\le 3$ tanpa harus menggambar pewarnaannya. Latihan: tentukan batas Brooks untuk graf $K_{4,4}-M$ (graf kubus-mahkota).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghasilkan batas atas $\chi\le \Delta$; menentukan apakah nilainya tepat $\Delta$ atau lebih kecil tetap memerlukan bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tolok ukur ketika mengevaluasi keluaran Welsh-Powell di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\chi(G)=\Delta(G)$ langsung dari Teorema Brooks padahal Brooks hanya menyatakan ketidaksamaan $\le$.</p>

  </details>

  <details>
  <summary><h3>F. Batas Kemungkinan Perbaikan di Bawah Delta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membahas secara sekilas kapan $\chi(G)$ bisa jauh lebih kecil dari $\Delta(G)$ (seperti graf bipartit dan graf planar berderajat tinggi). Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Selisih $\Delta(G)-\chi(G)$ bisa sebesar apa pun (contoh $K_{1,m}$); pengantar hubungan batas atas dengan struktur klik lokal (pengantar konjektur Reed secara deskriptif).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: $K_{1,m}$ mempunyai $\Delta=m$ dan $\chi=2$; selisih $\Delta-\chi=m-2\to\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mempercayai batas Brooks sebagai nilai optimum, selalu uji apakah graf bebas siklus ganjil atau memiliki dekomposisi kelas warna sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf bipartit lengkap $K_{5,5}$ memiliki $\Delta=5$ dan Brooks memberi $\chi\le 5$, tetapi nilai sebenarnya hanya $\chi=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Reed ($\omega$-$\Delta$) hanya disebut sekilas sebagai wawasan lanjutan di luar target buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani batas atas teoretis (Bab 8) ke algoritme heuristik praktis (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap graf berderajat maksimum $10$ yang bukan bipartit pasti mempunyai nomor kromatik mendekati $10$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Algoritme Welsh-Powell dan Evaluasi Batas Atasnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara mendalam algoritme Welsh-Powell (1967)—metode pewarnaan berurutan derajat menurun per kelas warna—beserta rumus batas atasnya, peringatan bahwa hasil $k$ warna tidak berarti $\chi(G)=k$, dan kasus ketika Welsh-Powell tidak optimal.</p>

  <details>
  <summary><h3>A. Langkah Kerja Algoritme Welsh-Powell per Kelas Warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan prosedur asli Welsh-Powell (1967): mengurutkan simpul berdasarkan derajat tak naik, lalu mengisi setiap kelas warna $1, 2, \dots$ hingga maksimal sebelum berpindah warna. Rujukan: Welsh & Powell (1967).</p>

  <h4>Poin bahasan</h4>
  <p>Pengurutan derajat $d(v_1)\ge d(v_2)\ge\dots\ge d(v_n)$; pengisian rakus per warna; perbedaan cara isi terhadap rakus sekuensial biasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Warna $k$ diberikan ke setiap simpul belum berwarna (mengikuti urutan derajat) yang tidak bertetangga dengan simpul mana pun yang sudah berwarna $k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh simpul beserta derajatnya dan urutkan menurun. 2) Ambil simpul tak berwarna pertama, beri warna $1$, lalu pindai daftar ke bawah dan beri warna $1$ ke semua simpul yang tidak bertetangga dengan kelompok warna $1$. 3) Ulangi dengan warna $2, 3, \dots$ sampai habis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah ($c:3, d:3, a:2, b:2, e:2$), urutan $(c,d,a,b,e)$: kelas $1=\{c,a\}$, kelas $2=\{d,b\}$, kelas $3=\{e\}$ (total $3$ warna, optimal karena $\omega=3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan seri (tie-breaking) derajat sama harus ditulis eksplisit agar penelusuran dapat direproduksi.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan inti praktis yang disebutkan langsung pada Batas Cakupan Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemindaian warna $1$ begitu menemukan satu simpul yang bertetangga, alih-alih terus memindai simpul lain yang lebih bawah.</p>

  </details>

  <details>
  <summary><h3>B. Batas Atas Klasik Welsh-Powell dari Deret Derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan batas atas nomor kromatik $\chi(G)\le 1+\max_i \min\{d(v_i), i-1\}$ yang diturunkan langsung oleh Welsh dan Powell. Rujukan: Welsh & Powell (1967).</p>

  <h4>Poin bahasan</h4>
  <p>Indeks $i$ pada urutan derajat tak naik; paling banyak $\min(d(v_i), i-1)$ tetangga sebelumnya; kesesuaian dengan batas Brooks pada kasus khusus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $d(v_1)\ge d(v_2)\ge\dots\ge d(v_n)$, maka $\chi(G)\le \max_{1\le i\le n}\min\{d(v_i)+1, i\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis baris nilai $i$, baris $d(v_i)+1$, baris $\min(d(v_i)+1, i)$, lalu ambil nilai maksimum seluruh kolom sebagai batas atas Welsh-Powell.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada deret derajat $(4,4,3,3,2,1)$: nilai $\min(d+1,i)$ berturut-turut $(1,2,3,4,3,2)$, maksimumnya $4$ (lebih tajam dari $\Delta+1=5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku pada nilai awal algoritme dan tidak memerlukan pembuktian ulang untuk tiap contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan mengurutkan derajat menurun sebelum mewarnai dibanding urutan acak.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $+1$ pada $d(v_i)$ atau memulai indeks $i$ dari $0$ sehingga batas atas turun satu secara keliru.</p>

  </details>

  <details>
  <summary><h3>C. Peringatan Utama: k Warna dari Welsh-Powell bukan chi(G) = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan peringatan kunci buku bahwa keberhasilan Welsh-Powell mewarnai graf dengan $k$ warna hanya membuktikan $\chi(G)\le k$, bukan $\chi(G)=k$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh nyata kegagalan Welsh-Powell pada graf mahkota $C_6$ (semua simpul berderajat $2$) dan graf bipartit tak seragam; keharusan sertifikat batas bawah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran $k_{\text{WP}}(G)$ selalu memenuhi $\chi(G)\le k_{\text{WP}}(G)$, dan selisihnya bisa positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $C_6$ (derajat seragam $2$), urutan seri $(a_1,b_1,a_2,b_2,a_3,b_3)$ membuat kelas $1=\{a_1,b_1\}$, kelas $2=\{a_2,b_2\}$, kelas $3=\{a_3,b_3\}$ ($3$ warna padahal $\chi=2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan kedua hasil pada $C_6$ secara berdampingan: urutan seri buruk ($3$ warna) versus urutan seri baik ($2$ warna). Latihan: uji aturan pemecahan seri pada graf bipartit $8$ simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim Welsh-Powell buruk pada semua graf; pada banyak graf kecil ia sering langsung optimal.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan aturan wajib yang kembali diuji pada Bab 18 (Kesalahan Umum) dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan berdasarkan Welsh-Powell bahwa nomor kromatik graf adalah 3 tanpa menyertakan bukti bahwa $2$ warna mustahil.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Aturan Pemecahan Seri (Tie-Breaking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana perbedaan pemilihan di antara simpul berderajat sama mengubah jalannya pengelompokan kelas warna Welsh-Powell. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pemecahan seri alfabetis; pemecahan seri berdasarkan ketetanggaan dengan kelas aktif; reproduksibilitas hasil untuk audit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan deterministik: bila $d(u)=d(v)$, urutkan berdasarkan label terkecil secara leksikografis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cantumkan urutan hasil pengurutan lengkap sebelum memulai pewarnaan warna $1$ agar pembaca dan penguji dapat memverifikasi setiap keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf konflik ujian $6$ mata kuliah $3$-reguler ($B,E,F,K,M,S$), urutan alfabetis memberi kelas $1=\{B,F\}, 2=\{E,M\}, 3=\{K,S\}$ ($3$ warna). Latihan: ubah urutan seri menjadi $(M,F,K,B,S,E)$ dan catat hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemecahan seri acak terkomputasi; penekanan pada keterlacakan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan adil terhadap algoritme DSATUR di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah aturan pemecahan seri di tengah jalan tanpa mencatatnya sehingga orang lain tidak dapat mengulang langkah yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Penelusuran Welsh-Powell dan Bukti Optimalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan menyeluruh menjalankan Welsh-Powell diikuti pengujian apakah keluaran $k_{\text{WP}}$ sudah sama dengan batas bawah $\chi(G)$. Rujukan: Welsh & Powell (1967).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga graf uji ($5$ sampai $8$ simpul); pencatatan tabel derajat, kelas warna, batas $\max\min(d+1,i)$, dan bukti batas bawah terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status akhir tiap soal: Terbukti optimal (jika $k_{\text{WP}}$ sama dengan batas bawah) atau Belum terbukti optimal (perlu uji lanjut).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali selesai memperoleh $k_{\text{WP}}$ warna, cari subgraf $K_k$, siklus ganjil (untuk $k=3$), atau batas $\lceil n/\alpha\rceil$ untuk menentukan apakah Anda benar-benar sudah menemukan $\chi(G)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah, Welsh-Powell memberi $3$ warna dan segitiga $cde$ memberi $\chi\ge 3$, jadi status Terbukti optimal. Latihan: kerjakan dua graf tambahan berorde $7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua latihan tetap dibatasi pada pewarnaan simpul graf sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab inti Welsh-Powell sebelum beralih ke heuristik adaptif DSATUR di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada keluaran tabel Welsh-Powell tanpa menambahkan satu kalimat pun yang memeriksa optimalitasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Heuristik Lanjutan: DSATUR dan Urutan Terkecil-Terakhir</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan algoritme dinamis DSATUR karya Brélaz (1979) serta urutan smallest-last (Matula-Beck) yang secara praktis sering mengungguli Welsh-Powell pada graf sulit dan graf bipartit.</p>

  <details>
  <summary><h3>A. Konsep Derajat Saturasi (Saturation Degree)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan derajat saturasi sebuah simpul belum berwarna sebagai banyak warna berbeda yang saat ini dipakai oleh tetangga-tetangganya. Rujukan: Brélaz (1979).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan derajat biasa $d(v)$ vs derajat saturasi $\text{dsat}(v)$; dua tetangga berwarna sama hanya dihitung satu; pembaruan dinamis tiap langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{dsat}(v)=|\{c(u):u\in N(v),\ u\text{ sudah berwarna}\}|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah satu simpul diberi warna baru, kunjungi setiap tetangga belum berwarna $v$ dan hitung ulang banyak warna unik di antara tetangga berwarnanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika simpul $v$ punya tiga tetangga berwarna $(1, 1, 2)$, maka derajat biasa yang berwarna $3$, tetapi $\text{dsat}(v)=2$ (bukan $3$). Latihan: hitung $\text{dsat}$ seluruh simpul setelah langkah kedua pada graf rumah.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pewarnaan simpul biasa; bobot saturasi untuk pewarnaan daftar tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metrik pemilihan simpul utama dalam algoritme DSATUR di Bab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah tetangga berwarna (bisa menghitung warna yang sama berulang kali) alih-alih jumlah warna berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Langkah Kerja Algoritme DSATUR (Brélaz, 1979)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merinci prosedur pemilihan simpul dinamis DSATUR: pilih $\text{dsat}$ terbesar, pecah seri dengan derajat biasa terbesar (atau derajat sisa), lalu beri warna terkecil yang sah. Rujukan: Brélaz (1979).</p>

  <h4>Poin bahasan</h4>
  <p>Inisialisasi dari simpul berderajat maksimum; perulangan dinamis; aturan pemecahan seri leksikografis; sifat berhenti tepat waktu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas pilihan: $\arg\max_{v\notin S}(\text{dsat}(v), d(v))$ dengan pemecahan seri label terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Warnai simpul berderajat terbesar dengan warna $1$. 2) Selama masih ada simpul tak berwarna: pilih yang memiliki $\text{dsat}$ tertinggi (seri: derajat terbesar, lalu alfabet), beri warna terkecil yang sah, lalu perbarui $\text{dsat}$ tetangganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah: $c(d=3)\to 1$, lalu $d$ ($\text{dsat}=1, d=3$)$\to 2$, lalu $e$ ($\text{dsat}=2$)$\to 3$, lalu $a\to 1$, $b\to 2$ (total $3$ warna).</p>

  <h4>Batas Cakupan</h4>
  <p>Di sini ditampilkan varian klasik Brélaz (1979) memakai derajat penuh untuk pemecahan seri; catatan menyebutkan variasi derajat tak berwarna.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan heuristik statis Welsh-Powell (Bab 9) menuju pendekatan adaptif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan daftar saturasi hanya sekali di awal tanpa memperbarui setelah setiap simpul diwarnai.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa DSATUR Optimal pada Semua Graf Bipartit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema penting Brélaz bahwa algoritme DSATUR selalu menghasilkan pewarnaan optimal $2$-warna pada setiap graf bipartit terhubung (termasuk $C_6$). Rujukan: Brélaz (1979).</p>

  <h4>Poin bahasan</h4>
  <p>Pada graf bipartit, setiap simpul terhubung ke simpul berwarna hanya akan menerima $\text{dsat}=1$; keterbatasan warna ke $\{1,2\}$ selama komponen terhubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ bipartit, maka $k_{\text{DSATUR}}(G)=\chi(G)\le 2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Begitu simpul pertama diwarnai $1$, setiap tetangganya mendapat $\text{dsat}=1$ dan menerima warna $2$ (karena tak ada sisi sesama warna $2$ di graf bipartit). Secara induktif, tidak ada simpul yang pernah mencapai $\text{dsat}=2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dari rakus buruk dan Welsh-Powell buruk pada $C_6$, DSATUR langsung menghasilkan a1=1, b2=2, a3=1, b1=2, a2=1, b3=2 ($2$ warna optimal).</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan berlaku pula pada siklus genap dan pohon; untuk graf $3$-warna DSATUR tidak selalu optimal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi perbandingan langsung keunggulan DSATUR terhadap Welsh-Powell pada kasus graf bipartit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena DSATUR selalu optimal pada graf bipartit, maka DSATUR juga selalu optimal pada semua graf $3$-warna (tidak benar).</p>

  </details>

  <details>
  <summary><h3>D. Urutan Terkecil-Terakhir (Smallest-Last Ordering)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan heuristik penghapusan simpul berderajat terkecil secara berulang lalu mewarnai secara rakus dalam urutan terbalik. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Konstruksi tumpukan; kaitan langsung dengan bilangan degenerasi $d(G)$ dari Bab 7E; jaminan jumlah warna $\le d(G)+1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada langkah penghapusan, pilih $v\in H$ dengan $d_H(v)=\delta(H)$ dan letakkan di depan urutan pewarnaan terbalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin graf $H\leftarrow G$. Ulangi selama $H$ tak kosong: hapus simpul berderajat minimum dari $H$ dan dorong ke tumpukan. Setelah habis, keluarkan satu per satu dan beri warna rakus terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada setiap graf planar, selalu ada simpul berderajat paling banyak $5$ (akibat formula Euler di Buku 22), sehingga smallest-last langsung menjamin paling banyak $6$ warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyentuh sifat graf planar hanya sebagai rujukan cepat ke Buku 22 sebelum dibahas khusus di Bab 11–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ide degenerasi Bab 7E dengan algoritme pewarnaan praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mewarnai simpul dalam urutan penghapusan (bukan urutan terbalik), sehingga kehilangan jaminan batas derajat sisa.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Langsung Welsh-Powell, DSATUR, dan Smallest-Last</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kelebihan, kompleksitas, dan contoh pemenang masing-masing dari ketiga heuristik pada kelas graf representatif. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan: sifat urutan (statis vs dinamis), kompleksitas dasar, optimalitas pada pohon/bipartit, hasil pada $C_6$ dan graf rumah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Welsh-Powell: $O(n\log n + m)$; DSATUR dasar: $O(n^2)$ atau $O((n+m)\log n)$ dengan antrean prioritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga algoritme pada dua graf uji yang sama dengan mencatat urutan pemilihan simpul, jumlah warna, dan apakah terbukti optimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf konflik ujian $6$ mata kuliah, Welsh-Powell dan DSATUR sama-sama mencapai $3$ warna, sedangkan pada $C_6$ DSATUR menang $2$ vs $3$ warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim satu heuristik mendominasi secara mutlak pada seluruh graf acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bekal proyek perbandingan algoritme menyeluruh pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas heuristik hanya dari satu graf kecil tanpa mencatat batas bawah $\chi(G)$.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Penelusuran DSATUR Berdampingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan latihan penelusuran DSATUR menggunakan tabel pelacakan $\text{dsat}$ yang diperbarui setiap langkah. Rujukan: Brélaz (1979).</p>

  <h4>Poin bahasan</h4>
  <p>Format tabel: iterasi, simpul terpilih, nilai $(\text{dsat},d)$, warna terlarang, warna diberikan, pembaruan $\text{dsat}$ tetangga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran berupa vektor warna lengkap beserta verifikasi tidak adanya sisi sewarna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda bintang untuk menandai simpul yang sudah berwarna agar tidak terpilih dua kali saat mencari nilai $\text{dsat}$ terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri DSATUR pada graf Mycielski $M_4$ (Grötzsch) atau graf roda $W_5$ dan periksa bahwa keluaran DSATUR mencapai tepat $4$ warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk penelusuran manual, pilih graf berorde $\le 11$ agar bebas salah hitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian algoritme pewarnaan sebelum memasuki topik pewarnaan peta dan graf planar di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui $\text{dsat}$ seluruh tetangga segera setelah simpul baru diwarnai sehingga memilih simpul urutan yang salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pewarnaan Peta, Graf Dual, dan Pengantar Wilayah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan masalah klasik pewarnaan wilayah peta dengan pewarnaan simpul graf dualnya, sembari menjaga batas tegas bahwa teori planaritas, formula Euler, dan teorema Kuratowski menjadi milik Buku 22 (West, 2001; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Aturan Pewarnaan Peta dan Perbedaan Berbatas Sisi vs Titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan bahwa dua wilayah pada peta harus berbeda warna hanya bila berbagi segmen batas sepanjang kurva (bukan sekadar satu titik sudut). Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Wilayah bertetangga berbatas sisi; pengecualian titik sudut seperti papan catur atau pertemuan empat negara bagian; wilayah tak terhubung (eksklave).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta dianggap baik bila setiap wilayah berupa daerah terhubung tanpa eksklave dan pasangan wilayah bersebelahan berbagi busur batas berpanjang positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap perbatasan antarwilayah; abaikan pertemuan di satu titik seperti sudut kotak $2\times 2$ agar peta kotak $2\times 2$ tetap cukup $2$ warna seperti papan catur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta berupa potongan kue menjadi empat juring yang bertemu di pusat cukup diwarnai $2$ warna bergantian karena juring berseberangan hanya bertemu di satu titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian formula Euler atau syarat Kuratowski yang telah dibahas lengkap di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan terjemahan peta ke graf dual pada Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi warna berbeda pada dua juring yang hanya bersentuhan di satu sudut pusat sehingga melambungkan jumlah warna secara keliru.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Graf Dual Peta G*</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan persoalan pewarnaan wilayah peta menjadi persoalan pewarnaan simpul pada graf dual $G^*$ yang planar. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Menempatkan satu simpul di dalam setiap wilayah; menarik sisi melintasi tiap segmen perbatasan bersama; membuang sisi ganda dan gelung untuk keperluan pewarnaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pewarnaan sejati wilayah peta $M$ $\iff$ pewarnaan simpul sejati pada graf sederhana yang diperoleh dari $G^*$ setelah penyederhanaan sisi ganda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan titik ibu kota di tengah setiap negara, hubungkan dua ibu kota dengan sebuah jembatan melintasi perbatasan bersama, lalu lupakan garis peta lama dan warnai simpulnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta tiga negara berbentuk irisan segitiga di dalam lingkaran besar menghasilkan graf dual $K_4$ (termasuk wilayah luar) bila negara-negara tersebut juga berbatasan dengan laut luar.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat topologis graf dual secara penuh merupakan materi pengayaan graf planar di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan seluruh alat pewarnaan simpul (Bab 2–10) langsung berlaku pada peta geografis.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghapus sisi ganda antara dua wilayah yang berbagi dua segmen perbatasan terpisah, atau memasukkan gelung saat wilayah mengelilingi dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>C. Keterlibatan Wilayah Luar (Lautan) pada Pewarnaan Peta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan wilayah luar tak terbatas ikut dimasukkan sebagai simpul dalam graf dual dan kapan cukup diabaikan. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan peta bertema pulau (laut diberi warna tersendiri) versus peta pembagian administratif tanpa mewarnai wilayah luar; efek menurunkan atau menaikkan $\chi$ sebesar $1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghapus simpul wilayah luar $f_\infty$ dari $G^*$ menghasilkan graf dual terbatas $G^*-f_\infty$ dengan $\chi(G^*-f_\infty)\le \chi(G^*)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika soal meminta laut atau ruang kosong diberi warna sama seperti satu warna negara atau tanpa batas khusus, hapus simpul $f_\infty$; jika laut wajib berbeda warna dari seluruh negara pesisir, pertahankan $f_\infty$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta tiga wilayah berputar membentuk cincin memiliki $\chi(G^*-f_\infty)=3$ ($K_3$), tetapi jika lautan luar ikut wajib beda warna dengan ketiga wilayah, grafnya menjadi $K_4$ sehingga perlu $4$ warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemodelan dual untuk pewarnaan wilayah sederhana tanpa eksklave.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir antara versi peta bebas dan versi peta berkonteks geografis nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mewarnai lautan dengan warna kelima di luar empat warna peta padahal lautan sendiri dapat menjadi salah satu dari empat warna.</p>

  </details>

  <details>
  <summary><h3>D. Batas Enam Warna Instan bagi Graf Planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan Teorema Enam Warna dalam beberapa baris menggunakan fakta dari Buku 22 bahwa setiap graf planar sederhana mempunyai simpul berderajat paling banyak $5$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Pemakaian hasil Buku 22 ($|E|\le 3|V|-6 \implies \delta(G)\le 5$); induksi matematis pada jumlah simpul $|V|$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap graf planar sederhana $G$, berlaku $\chi(G)\le 6$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Basis $|V|\le 6$ jelas dengan warna berbeda. Langkah induksi: pilih $v$ dengan $d(v)\le 5$, hapus $v$, warnai $G-v$ dengan paling banyak $6$ warna (hipotesis induksi), lalu beri $v$ minimal satu warna tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Argumen yang persis sama menunjukkan mengapa urutan smallest-last (Bab 10D) selalu menghasilkan paling banyak $6$ warna pada setiap graf planar.</p>

  <h4>Batas Cakupan</h4>
  <p>Menerima fakta $\delta(G)\le 5$ dari Buku 22 tanpa mengulang penurunan formula Euler di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pemanasan langsung sebelum bukti Teorema Lima Warna di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena $\delta(G)\le 5$ berlaku di $G$, maka seluruh simpul $G$ berderajat paling banyak $5$ (salah; hanya dijamin minimal ada satu simpul).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Mengubah Peta Sederhana ke Graf Dual dan Mewarnai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan mengubah peta buatan (diagram blok kamar, peta provinsi skematis) menjadi graf dual, membuang sisi ganda, lalu menentukan nomor kromatiknya. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Konversi peta ke daftar ketetanggaan; penentuan $\omega$ untuk batas bawah; pewarnaan valid untuk batas atas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran berupa daftar sisi dual, pewarnaan simpul, dan terjemahan kembali menjadi label warna wilayah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri kode huruf tiap wilayah di peta, gambar simpul di area bebas, catat seluruh pasangan berbatasan sepanjang garis, lalu jalankan Welsh-Powell atau DSATUR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada peta lima wilayah di mana wilayah tengah berbatasan dengan empat wilayah luar yang saling membentuk siklus $C_4$, graf dualnya $W_4$ sehingga $\chi=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh peta dijamin bebas eksklave dan berbatas segmen tegas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar peta sebelum memasuki teknik pewarnaan ulang rantai Kempe di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu garis perbatasan pendek saat menyusun daftar sisi dual sehingga nomor kromatik yang didapat terlalu rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teorema Lima Warna dan Teknik Rantai Kempe</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan bukti lengkap, mandiri, dan elegan dari Teorema Lima Warna (Heawood, 1890) dengan memperkenalkan teknik pewarnaan ulang rantai Kempe yang menjadi salah satu gagasan paling berpengaruh dalam teori graf.</p>

  <details>
  <summary><h3>A. Kendala Bukti Naif saat Mencoba Menurunkan dari 6 ke 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan persis di mana induksi sederhana Bab 11D macet ketika jumlah warna dibatasi menjadi $5$. Rujukan: Heawood (1890); West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Kasus aman ($d(v)\le 4$ atau ada warna berulang di tetangga $v$); kasus macet tunggal ($d(v)=5$ dan kelima tetangganya memakai lima warna berbeda).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan tetangga siklik $v$ searah jarum jam adalah $v_1,v_2,v_3,v_4,v_5$ dengan warna berturut-turut $(1,2,3,4,5)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coba jalankan langkah induksi $5$-warna pada $G-v$: semua kasus langsung selesai kecuali ketika $d(v)=5$ dan seluruh warna $\{1,2,3,4,5\}$ terpakai tepat satu kali di sekeliling $v$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila dua tetangga dari simpul berderajat $5$ sama-sama berwarna $1$, kita masih memiliki warna $5$ gratis untuk diberikan kepada $v$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian formula Euler; kita langsung memakai keberadaan simpul $v$ berderajat $\le 5$.</p>

  <h4>Keterkaitan</h4>
  <p>Menciptakan motivasi langsung bagi definisi rantai Kempe pada Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan urutan siklik tetangga di sekitar $v$ ketika nanti memeriksa pemisahan kurva di bidang planar.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Rantai Kempe (a,b)-Alternating Subgraph</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan subgraf terinduksi oleh simpul berwarna $a$ atau $b$ dan menunjukkan mengapa menukar warna di satu komponen terhubung selalu menjaga keabsahan pewarnaan. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Subgraf $H_{a,b}=G[V_a\cup V_b]$; komponen terhubung (rantai Kempe); sifat bebas konflik dengan warna lain di luar $\{a,b\}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang komponen $K$ dari $H_{a,b}$, definisikan $c'(u)=b$ jika $c(u)=a$, $c'(u)=a$ jika $c(u)=b$ pada $u\in K$, dan $c'(u)=c(u)$ di luar $K$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua warna tetap $a$ dan $b$, sorot seluruh simpul berwarna $a$ atau $b$ beserta sisi di antara mereka, pilih satu komponen terhubung $K$, lalu tukar label $a\leftrightarrow b$ hanya di dalam $K$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $v_1$ berwarna $1$ dan $v_3$ berwarna $3$ berada di komponen berbeda dalam $H_{1,3}$, menukar $1\leftrightarrow 3$ di komponen milik $v_1$ mengubah warna $v_1$ menjadi $3$ tanpa mengubah $v_3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik rantai Kempe berlaku umum untuk graf apa pun; hanya argumen perpotongan kurva di Bab 12C yang memakai sifat planaritas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk membebaskan satu warna pada Bab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar warna hanya pada simpul $v_1$ tanpa ikut menukar seluruh komponen terhubungnya di $H_{1,3}$, sehingga merusak syarat pewarnaan sejati.</p>

  </details>

  <details>
  <summary><h3>C. Bukti Lengkap Teorema Lima Warna (Heawood, 1890)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan bukti Teorema Lima Warna dengan menggabungkan rantai Kempe $H_{1,3}$ dan $H_{2,4}$ serta sifat tak-berpotongan di bidang planar. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Dua kasus: $v_1$ dan $v_3$ terpisah di $H_{1,3}$ vs terhubung oleh lintasan di $H_{1,3}$; siklus pemisah $v-v_1\leadsto v_3-v$ (teorema kurva Jordan) memisahkan $v_2$ dan $v_4$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $v_1,v_3$ satu komponen di $H_{1,3}$, maka $v_2,v_4$ pasti berada pada komponen berbeda di $H_{2,4}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kasus 1: bila $v_1$ dan $v_3$ beda komponen di $H_{1,3}$, tukar $1\leftrightarrow 3$ di komponen $v_1$ lalu beri $v$ warna $1$. Kasus 2: bila terhubung, lintasan $v_1\leadsto v_3$ bersama $v$ menutup wilayah yang memisahkan $v_2$ dari $v_4$; tukar $2\leftrightarrow 4$ di komponen $v_2$ lalu beri $v$ warna $2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi mengapa lintasan $(2,4)$ tidak mungkin melintasi lintasan $(1,3)$ pada graf planar: karena kedua himpunan warna saling lepas sehingga tidak boleh berbagi simpul, dan sisi graf planar tidak boleh berpotongan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan intuisi kurva Jordan untuk graf planar tertanam tanpa membahas analisis topologi riil secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana celah halus pada bukti 4-warna Kempe dapat dihindari sepenuhnya bila tersedia warna kelima.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pewarnaan ulang di $H_{1,3}$ harus mengosongkan warna $1$ atau $3$ pada tetangga $v$; menukar pasangan warna yang bersebelahan seperti $(1,2)$ justru tidak menjamin pemisahan.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa Celah Muncul di Bukti Kempe untuk Empat Warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara konseptual kesalahan terkenal Alfred Kempe (1879) yang ditemukan Percy Heawood (1890) sebelas tahun kemudian. Rujukan: Heawood (1890); West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf Heawood-Kempe (contoh penyangkal bukti Kempe, bukan peta yang butuh 5 warna); risiko dua pertukaran rantai saling mengganggu secara bersamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus $4$ warna dengan $d(v)=5$, satu warna pasti muncul dua kali di tetangga $v$, tetapi dua rantai Kempe terpisah tidak selalu bebas satu sama lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa mencoba melakukan dua penukaran warna berbeda sekaligus dapat memotong salah satu lintasan penghubung karena kedua pasangan warna berbagi satu warna bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meski argumen Kempe (1879) keliru sebagai bukti Teorema Empat Warna, gagasannya cukup kuat bagi Heawood (1890) untuk membuktikan Teorema Lima Warna secara sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan konstruksi graf penyangkal Errera secara mendetail karena terlalu rumit bagi pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan sejarah langsung ke Bab 13 (Teorema Empat Warna).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penemuan celah Heawood membuktikan Teorema Empat Warna salah (padahal hanya membuktikan *bukti* Kempe yang cacat).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Pertukaran Rantai Kempe pada Graf Kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan praktis mengidentifikasi komponen $H_{a,b}$, melakukan pertukaran warna, dan memverifikasi tidak adanya konflik baru. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Sorotan dua warna; daftar simpul dalam komponen; tabel warna sebelum dan sesudah pertukaran; pemeriksaan seluruh sisi graf.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran berupa pewarnaan baru yang tetap sejati dan berhasil membebaskan satu warna bagi simpul target $v$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Warnai ulang hanya simpul dalam satu komponen terhubung $H_{a,b}$, periksa setiap sisi yang menempel pada komponen tersebut untuk memastikan tidak ada konflik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu graf planar $8$ simpul yang sudah diwarnai $5$ warna, lakukan pertukaran $H_{1,3}$ untuk mengubah warna salah satu tetangga $v$ tanpa mengubah warna tetangga lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dibatasi pada graf tertanam kecil agar jalur rantai terlihat jelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bukti konstruktif planar sebelum membahas status modern Teorema Empat Warna di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung dua simpul berwarna $1$ dan $3$ sebagai satu rantai walau keduanya hanya terhubung lewat simpul berwarna $2$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teorema Empat Warna: Sejarah, Gagasan, dan Status Pembuktian</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum perjalanan sejarah Teorema Empat Warna dari dugaan Francis Guthrie (1852), bukti berbantuan komputer Appel dan Haken (1977), hingga penyederhanaan Robertson, Sanders, Seymour, dan Thomas (1997) beserta sifat unik pembuktiannya.</p>

  <details>
  <summary><h3>A. Asal Usul Masalah dan Formulasi dalam Graf Planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menceritakan kelahiran dugaan empat warna oleh Francis Guthrie (1852) dan terjemahan modernnya ke dalam bahasa nomor kromatik graf planar. Rujukan: Appel & Haken (1977).</p>

  <h4>Poin bahasan</h4>
  <p>Konteks peta kabupaten Inggris; hubungan dengan graf dual Bab 11; pernyataan resmi $\chi(G)\le 4$ bagi setiap graf planar sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Empat Warna: setiap graf planar sederhana $G$ memenuhi $\chi(G)\le 4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa batas $4$ bersifat tajam karena $K_4$ adalah graf planar dengan $\chi(K_4)=4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dugaan semula bertanya cukupkah empat warna untuk peta mana pun; setelah diterjemahkan ke graf dual tanpa gelung, pertanyaan itu sama dengan apakah $\chi(G)\le 4$ untuk semua graf planar.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal non-planaritas $K_5$ dan $K_{3,3}$ tetap menjadi wilayah Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian batas graf planar dari $6$ (Bab 11D) ke $5$ (Bab 12C) hingga $4$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan Teorema Empat Warna berlaku bagi peta yang mengizinkan wilayah terputus (eksklave) tanpa batas tambahan.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Himpunan Tak Terhindarkan dan Konfigurasi Tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua pilar logika yang menopang seluruh bukti modern Teorema Empat Warna tanpa tenggelam dalam rincian ribuan kasus. Rujukan: Appel & Haken (1977).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian kontracontoh minimal; himpunan tak terhindarkan (unavoidable set); konfigurasi tereduksi (reducible configuration); analogi metode pengisian muatan (discharging).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti kontradiksi: jika setiap graf planar memuat minimal satu konfigurasi dari himpunan tak terhindarkan, dan tak satu pun konfigurasi itu bisa muncul di kontracontoh minimal, maka kontracontoh tak pernah ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan ada graf planar terkecil yang gagal $4$-warna. 2) Buktikan lewat distribusi muatan (berdasar formula Euler) bahwa graf itu wajib memuat salah satu pola lokal tertentu. 3) Buktikan setiap pola tersebut dapat direduksi ke graf lebih kecil yang sudah $4$-warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Teorema Lima Warna, himpunan tak terhindarkannya sangat sederhana: simpul berderajat $\le 5$; dan masing-masing bersifat tereduksi melalui rantai Kempe.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tabel ribuan konfigurasi atau kode verifikasi komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesinambungan gagasan dari Bab 12 ke bukti modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira metode pewarnaan komputer bekerja dengan menguji *semua* peta di dunia (mustahil karena jumlahnya tak terhingga).</p>

  </details>

  <details>
  <summary><h3>C. Bukti Appel-Haken (1977) dan Perdebatan Filosofis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membahas terobosan Kenneth Appel dan Wolfgang Haken (1977) sebagai teorema besar pertama yang pembuktiannya mengandalkan verifikasi komputer skala luas. Rujukan: Appel & Haken (1977).</p>

  <h4>Poin bahasan</h4>
  <p>Dua bagian makalah: discharging dan reducibility; sekitar 1.936 konfigurasi awal; perdebatan filosofis mengenai bukti yang tak dapat dicek manual oleh satu manusia.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Appel dan Haken (1977) membagi pembuktian dalam dua makalah besar yang saling melengkapi di Illinois Journal of Mathematics.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca struktur pembuktian secara konseptual: manusia merancang aturan discharging dan teori reduksi, lalu komputer memverifikasi apakah ratusan/ribuan kasus pewarnaan ulang berhasil tanpa celah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 1977, komunitas matematika mulai menerima bukti berbantuan komputer secara bertahap dengan syarat kode dan logika dapat diperiksa ulang secara independen.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan sejarah dan status keilmuan secara netral berbasis rujukan primer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani perkembangan penyederhanaan bukti di Bab 13D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa bukti Appel-Haken telah dibatalkan karena penemuan kesalahan kecil pada beberapa konfigurasi (kesalahan awal diperbaiki dalam edisi koreksi dan diverifikasi ulang oleh tim lain).</p>

  </details>

  <details>
  <summary><h3>D. Penyederhanaan RSST (1997) dan Verifikasi Formal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan bukti lebih bersih oleh Robertson, Sanders, Seymour, dan Thomas (1997) dengan 633 konfigurasi serta verifikasi formal berbasis Coq oleh Gonthier (2005). Rujukan: Robertson et al. (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Penurunan jumlah konfigurasi dari ribuan menjadi 633; aturan discharging yang jauh lebih pendek; keuntungan bukti yang terverifikasi mesin (formal proof assistant).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Robertson, Sanders, Seymour, & Thomas (1997) merancang algoritme $O(n^2)$ untuk mewarnai setiap graf planar dengan paling banyak $4$ warna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kemajuan dari 1977 ke 1997 dan 2005: fokus bergeser dari sekadar meyakinkan lewat kode ad-hoc menjadi bukti yang terverifikasi secara logika formal komputer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meski batas 4 warna sudah terbukti, menentukan apakah sebuah graf planar tertentu cukup $3$-warna (*planar 3-colorability*) tetap merupakan masalah NP-lengkap (Bab 16).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan sintaks Coq maupun implementasi algoritme $O(n^2)$ penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbarui pengetahuan buku agar sejalan dengan literatur modern teori graf.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Teorema Empat Warna membuat penentuan $\chi(G)$ eksak bagi setiap graf planar menjadi mudah dalam waktu linear.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Praktis: Batas 3, 4, 5, 6 untuk Graf Planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh hasil pewarnaan graf planar dalam satu tabel keputusan ringkas agar pembaca tidak salah menerapkan teorema. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Graf planar bipartit ($\chi\le 2$); graf planar bebas segitiga (Teorema Grötzsch $\chi\le 3$, hanya disebut sebagai fakta); graf planar umum ($\chi\le 4$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki: $\chi(G)\le 4$ (RSST), $\chi(G)\le 5$ (Heawood), $\chi(G)\le 6$ (Euler+induksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menentukan nomor kromatik graf planar: cek dulu apakah tanpa sisi ($1$), apakah bipartit ($2$), apakah ada $K_4$ ($4$), atau coba warnai $3$-warna; jangan lupa bahwa paling banyak pasti $4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf ikosahedron planar ($12$ simpul, $\omega=3$) memiliki $\chi=4$; graf oktahedron ($6$ simpul, $\omega=3$) memiliki $\chi=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Grötzsch planar bebas segitiga ($\chi\le 3$) cukup disebut sebagai rujukan bacaan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup gugus bab planar dan mengalihkan fokus ke metode aljabar (polinom kromatik) di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menduga semua graf planar bebas segitiga memerlukan hingga $4$ warna karena tertukar dengan graf Grötzsch non-planar $M_4$ di Bab 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Polinom Kromatik P(G,k) dan Prinsip Hapus-Kontraksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi pencacahan pewarnaan $P(G,k)$ yang dirintis Birkhoff (1912), menunjukkan mengapa nilainya selalu berupa polinom dalam $k$, serta melatih penghitungan lewat teorema hapus-kontraksi (West, 2001; Diestel, 2017).</p>

  <details>
  <summary><h3>A. Definisi Polinom Kromatik dan Nilai pada Graf Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan $P(G,k)$ sebagai banyak pewarnaan-$k$ sejati yang berbeda pada graf berlabel $G$ dengan $k$ warna tersedia. Rujukan: Birkhoff (1912).</p>

  <h4>Poin bahasan</h4>
  <p>Makna $P(G,k)=0$ bila $k$ kurang dari $\chi(G)$; perbedaan pewarnaan berbeda (simpul berlabel); contoh langsung untuk $\overline{K_n}, K_n, P_n$, dan pohon $T_n$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$P(\overline{K_n},k)=k^n$; $P(K_n,k)=k(k-1)\cdots(k-n+1)$; $P(T_n,k)=k(k-1)^{n-1}$ untuk sebarang pohon berorde $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pohon $T_n$, pilih akar (ada $k$ pilihan warna), lalu warnai tiap simpul lain menurut urutan BFS (masing-masing ada $k-1$ pilihan karena hanya punya $1$ tetangga sebelumnya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P_4$: $P(P_4,k)=k(k-1)^3$. Dengan $k=3$ warna tersedia, ada $3\cdot 2^3=24$ pewarnaan sejati. Latihan: hitung banyak pewarnaan-$4$ pada $K_4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi semua simpul berlabel dan warna berlabel; tidak membahas pewarnaan hingga isomorfisme.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penghitungan $2$-warna Bab 4D ke sebarang bilangan bulat positif $k$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pewarnaan untuk $k=3$ pada $P_4$ tanpa membedakan antara 'menggunakan paling banyak $3$ warna' dan 'menggunakan tepat $3$ warna'.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Langsung Polinom Kromatik dengan Nomor Kromatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan hubungan fundamental $\chi(G)=\min\{k\in\mathbb{N}:P(G,k)\text{ lebih dari }0\}$ dan akar-akar bulat non-negatifnya. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Jika $k$ kurang dari $\chi(G)$, maka $P(G,k)=0$; nilai akar $0,1,\dots,\chi(G)-1$; informasi tambahan yang disimpan koefisien $P(G,k)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(G)=\min\{k\ge 0: P(G,k)\text{ lebih dari }0\}$; untuk graf dengan $|E|\ge 1$, $P(G,0)=P(G,1)=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh bentuk polinom $P(G,k)$, substitusikan $k=1,2,3,\dots$ secara berurutan hingga menemukan bilangan bulat positif pertama yang memberi hasil positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_4$: $P(C_4,k)=(k-1)^4+(k-1)$. Cek: $k=1\to 0$, $k=2\to 2$ (positif!), maka $\chi(C_4)=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi pada bilangan kompleks atau akar negatif ($P(G,-1)$ terkait orientasi asiklik) hanya disebut sebagai wawasan pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan alat aljabar ini kembali ke tujuan utama buku menentukan $\chi(G)$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua graf berbeda yang kebetulan memiliki polinom kromatik sama pasti isomorfik (salah: semua pohon berorde $n$ berbagi polinom sama!).</p>

  </details>

  <details>
  <summary><h3>C. Teorema Hapus-Kontraksi (Deletion-Contraction)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rekurensi klasik $P(G,k)=P(G-e,k)-P(G/e,k)$ yang memisahkan pewarnaan $G-e$ berdasarkan apakah dua ujung sisi $e$ berbeda warna atau sewarna. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi hapus sisi $G-e$; definisi kontraksi sisi $G/e$ (gabungkan $u,v$ menjadi satu simpul, hapus sisi ganda dan gelung yang terbentuk); pembagian kasus $c(u)\neq c(v)$ vs $c(u)=c(v)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$P(G,k)=P(G-e,k)-P(G/e,k)$ untuk setiap sisi $e\in E(G)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus satu sisi $e=uv$: semua pewarnaan sah $G-e$ terbagi atas dua kelompok saling lepas: (1) $c(u)\neq c(v)$ (yang tepat adalah pewarnaan sah $G$), dan (2) $c(u)=c(v)$ (yang berkorespondensi $1$-ke-$1$ dengan pewarnaan sah $G/e$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada $C_4$: $P(C_4,k)=P(P_4,k)-P(C_3,k)=k(k-1)^3 - k(k-1)(k-2) = k(k-1)(k^2-3k+3) = (k-1)^4+(k-1)$. Verifikasi: $k=3\to 18, k=4\to 84$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kontraksi selalu menyederhanakan sisi ganda menjadi sisi tunggal karena dua sisi sejajar memberi larangan ketetanggaan yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk membuktikan sifat polinom dan menghitung $P(C_n,k)$ pada Bab 14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda menjadi tambah ($+$) alih-alih kurang ($-$), atau membiarkan gelung pada $G/e$ yang memaksa hasil nol keliru.</p>

  </details>

  <details>
  <summary><h3>D. Rumus Tertutup untuk Siklus C_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup $P(C_n,k)=(k-1)^n+(-1)^n(k-1)$ melalui induksi menggunakan rekurensi hapus-kontraksi. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Basis $C_3$ ($K_3$); langkah induksi dari $C_{n-1}$ ke $C_n$; pemeriksaan paritas untuk $k=2$ ($2$ jika $n$ genap, $0$ jika $n$ ganjil).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$P(C_n,k)=(k-1)^n+(-1)^n(k-1)$ untuk semua $n\ge 3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $P(C_n,k)=P(P_n,k)-P(C_{n-1},k)=k(k-1)^{n-1}-[(k-1)^{n-1}+(-1)^{n-1}(k-1)]=(k-1)^{n-1}(k-1)+(-1)^n(k-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $C_5$ ($n=5$ ganjil): $P(C_5,k)=(k-1)^5-(k-1)$. Cek $k=2\to 1-1=0$; cek $k=3\to 32-2=30$. Latihan: hitung $P(C_6,2)$ dan $P(C_6,3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan induktif yang bersih; metode spektral matriks tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi kembali rumus cabang $\chi(C_n)$ dari Bab 3D melalui kacamata aljabar.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor tanda $(-1)^n$ sehingga mendapatkan nilai positif untuk $P(C_5,2)$.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Dasar Koefisien Polinom Kromatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ciri aljabar penting dari $P(G,k)$ sebagai alat uji cepat mendeteksi kesalahan hitung aljabar. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Derajat sama dengan $|V(G)|$; koefisien pangkat tertinggi $1$ (monik); koefisien suku $k^{n-1}$ sama dengan $-|E(G)|$; tanda koefisien selalu bergantian; suku konstan $0$ bila $n\ge 1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$P(G,k)=k^n - |E(G)|k^{n-1} + a_{n-2}k^{n-2} - \dots + (-1)^{n-c}a_ck^c$, dengan $c$ banyak komponen terhubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menjabarkan $P(G,k)$ secara aljabar, selalu jalankan lima uji cepat: cek derajat $=n$, koefisien awal $=1$, koefisien kedua $=-m$, tanda selang-seling, dan $P(G,0)=0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_4$: $P(C_4,k)=k^4-4k^3+6k^2-3k$. Derajat $4=|V|$, koefisien $k^3$ adalah $-4=-|E|$, tanda $+,-,+,-$, dan suku konstan $0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap pergantian tanda koefisien menggunakan induksi hapus-kontraksi disampaikan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan sebagai checklist audit aljabar pada Bab 14F dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil ekspansi polinom yang mempunyai suku konstan tak nol atau dua koefisien berurutan bertanda sama tanpa mengulang hitungan.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Menghitung P(G,k) dengan Penggabungan Komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan menghitung polinom kromatik graf gabungan lepas ($P(G\sqcup H)=P(G)P(H)$) dan graf yang menempel pada satu simpul atau satu klik (clique-sum). Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan kali untuk komponen lepas; aturan tempel pada satu simpul $P(G\cup_v H)=P(G)P(H)/k$; tempel pada satu sisi $P(G)P(H)/(k(k-1))$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G_1$ dan $G_2$ beririsan tepat pada sebuah klik $K_r$, maka $P(G_1\cup G_2,k)=\frac{P(G_1,k)P(G_2,k)}{P(K_r,k)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah graf rumit pada simpul potong atau jembatan/sisi pemisah, hitung polinom tiap potongan kecil secara mandiri, lalu kalikan dan bagi dengan polinom irisan kliknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf rumah ($C_4$ menempel $K_3$ di satu sisi): $P(\text{rumah},k)=\frac{P(C_4,k)P(K_3,k)}{k(k-1)}=\big((k-1)^4+(k-1)\big)(k-2)$. Cek $k=2\to 0$, $k=3\to 18\cdot 1=18$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk irisan klik ($K_1, K_2, K_3$); irisan non-klik tidak boleh langsung dibagi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi menuju operasi graf umum di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $P(G_1\cap G_2,k)$ ketika irisan bukan klik (misal dua simpul tidak bertetangga).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Operasi Graf, Pewarnaan Gabungan, dan Batas Produk</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana nomor kromatik berubah ketika dua graf digabungkan melalui operasi gabungan lepas, join (sambungan lengkap), produk Kartesius, dan penyatuan sepanjang satu sisi atau simpul.</p>

  <details>
  <summary><h3>A. Gabungan Lepas dan Penyatuan pada Satu Simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa menggabungkan dua graf secara lepas maupun menempelkannya pada tepat satu simpul potong selalu menghasilkan $\chi=\max(\chi(G),\chi(H))$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Pemakaian ulang warna dengan permutasi label warna; ketiadaan konflik baru saat kedua graf hanya bertemu di satu simpul $v$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(G\sqcup H)=\max(\chi(G),\chi(H))$ dan $\chi(G\cup_v H)=\max(\chi(G),\chi(H))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Warnai $G$ dan $H$ secara mandiri dengan paling banyak $k=\max(\chi(G),\chi(H))$ warna; lalu tukar nama warna di $H$ sehingga label warna simpul tempel $v$ sama dengan di $G$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempelkan segitiga $K_3$ dan siklus $C_5$ di satu titik bersama tetap hanya membutuhkan $\max(3,3)=3$ warna. Latihan: buktikan aturan yang sama berlaku bila ditempel di satu sisi $K_2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penempelan graf pada banyak simpul tidak bertetangga (dapat menaikkan $\chi$).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas sifat komponen terhubung Bab 2D ke struktur blok (biconnected components).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nomor kromatik ketika dua graf berbagi satu simpul potong.</p>

  </details>

  <details>
  <summary><h3>B. Operasi Join (G + H): Penjumlahan Tepat Nomor Kromatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika setiap simpul di $G$ dihubungkan ke setiap simpul di $H$, maka nomor kromatiknya tepat $\chi(G)+\chi(H)$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi join $G+H$; saling lepasnya himpunan warna $G$ dan $H$; pengulangan pola $W_n=C_n+K_1$ dan $K_{m,n}=\overline{K_m}+\overline{K_n}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(G+H)=\chi(G)+\chi(H)$ untuk setiap pasangan graf $G,H$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena tidak ada simpul di $G$ yang boleh berbagi warna dengan simpul mana pun di $H$, kedua graf wajib menggunakan himpunan warna yang sepenuhnya saling lepas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>$K_3+C_5$ mempunyai $\chi=3+3=6$, sementara $\overline{K_3}+\overline{K_4}=K_{3,4}$ mempunyai $\chi=1+1=2$. Latihan: tentukan $\chi(C_4+P_3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari gabungan himpunan sisi $G\cup H$ biasa; notasi join didefinisikan eksplisit untuk mencegah kebingungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara umum rumus graf roda Bab 3E.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara notasi gabungan lepas ($\sqcup$) dan join ($+$) sehingga salah antara $\max$ dan jumlah.</p>

  </details>

  <details>
  <summary><h3>C. Produk Kartesius Graf G square H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rumus bersih $\chi(G\square H)=\max(\chi(G),\chi(H))$ memakai penjumlahan warna secara modular. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi $G\square H$ (sisi jika sama di satu koordinat dan bertetangga di koordinat lain); konstruksi warna $c(u,v)=(c_G(u)+c_H(v))\bmod k$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\chi(G\square H)=\max(\chi(G),\chi(H))$ untuk setiap graf tak kosong $G,H$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil $k=\max(\chi(G),\chi(H))$, warnai $G$ dan $H$ dengan warna $\{0,\dots,k-1\}$, lalu definisikan $c(u,v)=(c_G(u)+c_H(v))\bmod k$. Jika $u$ berubah ke tetangga $u'$, $c_G(u')\neq c_G(u)$ sehingga jumlah mod $k$ pasti berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf kisi $P_4\square P_5$ memiliki $\chi=\max(2,2)=2$, dan graf prisma $C_5\square K_2$ memiliki $\chi=\max(3,2)=3$. Latihan: buktikan $Q_d$ memiliki $\chi=2$ dengan induksi produk $Q_{d-1}\square K_2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konjektur Hedetniemi yang menyangkut produk tensor ($\times$), hanya produk Kartesius ($\square$).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi cara cepat mewarnai kisi, kubus hiper, dan graf prisma.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perkalian $\chi(G)\chi(H)$ sebagai rumus produk Kartesius.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan Sisi (Subgraf Penjumlahan) dan Batas Atas Perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan batas atas klasik $\chi(G_1\cup G_2)\le \chi(G_1)\chi(G_2)$ untuk dua graf pada himpunan simpul $V$ yang sama. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Teknik pewarnaan pasangan terurut $c(v)=(c_1(v),c_2(v))$; kapan ketidaksamaan menjadi tajam atau jauh longgar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G_1=(V,E_1)$ dan $G_2=(V,E_2)$, maka $\chi(V, E_1\cup E_2)\le \chi(G_1)\chi(G_2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap simpul $v\in V$, beri label pasangan warna $(c_1(v),c_2(v))$. Setiap sisi $uv\in E_1$ membedakan koordinat pertama, dan setiap $uv\in E_2$ membedakan koordinat kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu graf dapat dipecah menjadi $t$ subgraf bipartit, maka $\chi(G)\le 2^t$. Latihan: nyatakan $K_4$ sebagai gabungan dua graf bipartit ($P_4$ atau $C_4$) dan cek batas $2^2=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dekomposisi menjadi subgraf bipartit hanya dibahas sebagai penerapan langsung batas atas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan cara kreatif membangun batas atas baru dengan menguraikan sisi graf menjadi beberapa lapis konflik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\chi(G_1\cup G_2)\le \chi(G_1)+\chi(G_2)$, yang salah (contoh: gabungkan dua graf bipartit menjadi $K_4$).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Analisis Nomor Kromatik Graf Gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan mengidentifikasi struktur operasi ($\sqcup, \cup_v, +, \square$) pada graf komposit untuk menemukan $\chi(G)$ tanpa penelusuran manual yang panjang. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Soal dekomposisi graf; perbandingan batas perkalian terhadap nilai eksak; catatan batas buku terhadap pewarnaan sisi Buku 30.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua rumus dinyatakan jelas bersama prasyaratnya (irisan kosong, satu simpul, satu sisi, atau join penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menjalankan algoritme apa pun, amati apakah graf dapat ditulis sebagai gabungan lepas, join, prisma/kisi Kartesius, atau tempelan pada satu simpul/sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $\chi\big((C_5\square K_2)+K_2\big)=\max(3,2)+2=5$ dalam satu baris. Latihan: cari $\chi\big((P_4\square C_4)\sqcup W_5\big)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi graf garis (*line graph*, yang menghubungkan pewarnaan simpul dan pewarnaan sisi) hanya disinggung sebagai tautan ke Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori struktural pewarnaan graf sebelum memasuki kompleksitas komputasi di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus join ke graf yang hanya terhubung sebagian antarbagiannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Kompleksitas Pewarnaan dan Keputusan k-Warna</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa menentukan $\chi(G)$ menjadi sangat sulit pada graf besar meski $2$-pewarnaan begitu mudah, merujuk pada hasil klasik Karp (1972) tentang NP-kelengkapan masalah $k$-pewarnaan.</p>

  <details>
  <summary><h3>A. Masalah Keputusan k-Colorability vs Pencarian chi(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan versi keputusan (apakah $G$ memiliki pewarnaan-$k$?), versi pencarian (temukan pewarnaannya), dan versi optimasi (tentukan $\chi(G)$ minimum). Rujukan: Karp (1972).</p>

  <h4>Poin bahasan</h4>
  <p>Masukan $(G,k)$; jawaban Ya/Tidak; sertifikat Ya berupa tabel warna $c:V\to[k]$ yang dapat diperiksa dalam waktu polinomial $O(|V|+|E|)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$k$-COL $\in \text{NP}$ karena pemeriksaan syarat $c(u)\neq c(v)$ untuk seluruh sisi $uv\in E$ berjalan dalam waktu linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menunjukkan $k$-COL berada di kelas NP, nyatakan pewarnaan $c$ sebagai sertifikat dan tunjukkan bahwa loop pemeriksaan sisi selesai dalam $O(n+m)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seseorang memberi kita pewarnaan $3$-warna pada graf $1000$ simpul, kita dapat memverifikasinya dengan cepat tanpa harus mencari pewarnaan itu sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan definisi mesin Turing nondeterministik formal; penekanan pada verifikasi polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembedaan $k=2$ versus $k\ge 3$ di Bab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan NP berarti 'non-polinomial' (keliru; NP berarti *nondeterministic polynomial-time* atau mudah diverifikasi).</p>

  </details>

  <details>
  <summary><h3>B. Jurang Besar antara 2-Warna (P) dan 3-Warna (NP-Lengkap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti lonjakan kompleksitas drastis dari $k=2$ yang selesai dalam waktu linear $O(n+m)$ menuju $k\ge 3$ yang termasuk NP-lengkap. Rujukan: Karp (1972).</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan BFS 2-warna Bab 4C; klaim NP-kelengkapan $3$-COL dan $k$-COL umum (Karp, 1972); mengapa belum diketahui algoritme cepat untuk $3$-COL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k=1,2$: $k$-COL $\in P$. Untuk setiap $k\ge 3$ tetap: $k$-COL bersifat NP-lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghadapi soal pewarnaan besar, segera cek apakah $k\le 2$ (gunakan BFS eksak). Jika $k\ge 3$, sadari tidak ada jaminan algoritme polinomial umum sehingga perlu heuristik atau metode eksak bercabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bahkan ketika dibatasi pada graf planar berderajat maksimum $4$, masalah $3$-COL tetap NP-lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi praktis; rincian penuh seluruh kelas kompleksitas berada pada cabang Ilmu Komputer Teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alasan teoretis mengapa Welsh-Powell dan DSATUR (Bab 9–10) sangat dihargai dalam praktik.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan bahwa menambah sedikit langkah dari uji bipartit BFS akan otomatis menyelesaikan uji $3$-warna.</p>

  </details>

  <details>
  <summary><h3>C. Gagasan Reduksi 3-SAT ke 3-Pewarnaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan intuisi gadget segitiga (palet warna Benar, Salah, Netral) dalam reduksi standar dari masalah logika 3-SAT ke 3-pewarnaan graf. Rujukan: Karp (1972).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga simpul dasar $(T,F,B)$ saling membentuk segitiga; pasangan literal $(x_i,\neg x_i)$ terhubung ke $B$; gadget klausa OR yang memaksa minimal satu literal berwarna $T$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Palet segitiga $T-F-B-T$ mengunci tiga warna unik; setiap variabel $x_i$ dihubungkan ke $\neg x_i$ dan keduanya ke $B$ sehingga salah satu harus berwarna $T$ dan satunya $F$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa formula Boolean terpenuhi jika dan hanya jika graf hasil konstruksi memiliki pewarnaan-$3$ sejati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebuah klausa $(x_1\lor x_2\lor x_3)$, apabila ketiganya berwarna $F$, maka simpul keluaran gadget OR terpaksa kehilangan warna yang sah sehingga pewarnaan gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti kebenaran penuh seluruh gadget disampaikan ringkas sebagai gambaran cara ilmuwan membuktikan kesulitan komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan topik Matematika Diskrit ini dengan logika proposisional pada cabang Logika Matematika.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gadget reduksi bertujuan mencari pewarnaan praktis, padahal tujuannya membuktikan kesetaraan kesulitan masalah.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Eksak Sederhana: Backtracking dan Pemangkasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan algoritme pencarian mundur (*backtracking*) untuk graf berukuran kecil hingga menengah ketika jawaban eksak wajib diperoleh. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Pencarian pohon keputusan; uji warna satu per satu; pemangkasan cabang ketika warna terpakai mencapai batas terbaik saat ini; pemilihan simpul awal berderajat tinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus terburuk tanpa pemangkasan, pencarian menyeluruh memerlukan waktu eksponensial $O(k^n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan batas atas awal dengan DSATUR. 2) Coba warnai simpul secara rekursif memakai paling banyak $k_{\text{terbaik}}-1$ warna. 3) Bila bentrok, mundur dan coba warna berikutnya; bila seluruh simpul terwarnai, perbarui solusi terbaik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memastikan $\chi(G)=3$ pada graf $10$ simpul, jalankan backtracking dengan batas $k=2$ (gagal cepat bila ada siklus ganjil) lalu simpan satu solusi valid $3$-warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode *integer linear programming* atau solver SAT industri secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan alat pembaca antara heuristik cepat dan verifikasi eksak skala kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan backtracking polos pada graf $100$ simpul padat tanpa pemangkasan atau batas atas awal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Praktis Menghadapi Graf Besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan panduan keputusan ringkas memilih metode pewarnaan sesuai ukuran graf dan kebutuhan ketepatan. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf sangat kecil ($n\le 15$): eksak; graf bipartit/planar/spesial: teorema struktural; graf besar umum: heuristik DSATUR/Welsh-Powell disertai batas bawah $\omega$ atau $n/\alpha$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu laporkan interval kepastian $\text{batas bawah}\le \chi(G)\le k_{\text{heuristik}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika heuristik memberi $k$ warna dan batas bawah adalah $b$, laporkan bahwa solusi terbaik berada di selang $[b,k]$; jika $b=k$, sertifikat optimalitas telah lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf $200$ simpul di mana ditemukan $K_5$ dan DSATUR memakai $5$ warna, meski masalah umumnya NP-sulit, instans ini sudah terbukti optimal $\chi=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan berorientasi pemahaman praktis tanpa menuntut implementasi pustaka pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori kompleksitas ke pemodelan konflik nyata pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira NP-lengkap berarti *setiap* instans graf berukuran besar pasti gagal diselesaikan secara optimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pemodelan Graf Konflik: Jadwal Ujian, Frekuensi, dan Register</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan bagaimana pewarnaan simpul memodelkan tiga persoalan klasik—penjadwalan ujian tanpa bentrok, alokasi frekuensi pemancar radio, dan pewarnaan register kompilator—seraya menegaskan bahwa optimasi penjadwalan terapan penuh menjadi milik cabang Matematika Terapan.</p>

  <details>
  <summary><h3>A. Pemodelan Jadwal Ujian Universitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan daftar peserta ujian yang mengambil lebih dari satu mata kuliah menjadi graf konflik dan menafsirkan setiap kelas warna sebagai satu slot waktu. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Simpul = mata kuliah; sisi = ada minimal satu mahasiswa mengambil keduanya; warna = slot waktu ujian; jumlah slot minimum = $\chi(G)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua mata kuliah $u,v$ bertetangga jika $S(u)\cap S(v)\neq\emptyset$ dengan $S(u)$ himpunan peserta ujian $u$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar mata kuliah. 2) Untuk tiap mahasiswa, hubungkan seluruh pasangan mata kuliah yang diambilnya. 3) Jalankan Welsh-Powell atau DSATUR. 4) Petakan tiap kelas warna ke sesi waktu ujian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh terverifikasi $6$ mata kuliah ($B,E,F,K,M,S$) yang $3$-reguler, kelas warna $\{B,F\}, \{E,M\}, \{K,S\}$ menjadwalkan seluruh ujian dalam $3$ slot tanpa bentrok.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan batas kapasitas ruang, jadwal dosen, atau jeda istirahat mahasiswa yang menjadi kajian Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penggunaan langsung Welsh-Powell (Bab 9) dan DSATUR (Bab 10) pada soal cerita klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa adanya segitiga konflik ($3$ mata kuliah diambil satu mahasiswa) atau menganggap hasil heuristik tanpa batas bawah sudah pasti minimum.</p>

  </details>

  <details>
  <summary><h3>B. Menafsirkan Kendala Tambahan sebagai Sisi atau Pra-pewarnaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana kendala sederhana seperti 'mata kuliah A tidak boleh di slot 1' dapat dimodelkan lewat simpul fiktif atau pra-pewarnaan terbatas. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Simpul semu penanda slot tetap; larangan dua sesi berurutan; efek terhadap kenaikan batas bawah $\chi(G)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua mata kuliah wajib beda slot dan sudah ada slot tetap $t_1,t_2$, tambahkan klik pembatas slot dan hubungkan tiap mata kuliah ke slot yang terlarang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai warna tetap terlebih dahulu pada simpul terkendala (pra-pewarnaan), perbarui $\text{dsat}$ seluruh tetangganya, lalu lanjutkan DSATUR pada sisa simpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ujian $M$ wajib dilaksanakan pada slot $1$ dan bertetangga dengan $F,K,B$, maka ketiga mata kuliah tersebut dilarang memakai slot $1$ sejak awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendala lunak (preferensi bobot kenyamanan) berada di luar model pewarnaan sejati dan dirujuk ke Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kegunaan dasar model pewarnaan simpul pada soal cerita realistis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan simpul fiktif lalu ikut menghitung simpul fiktif tersebut sebagai mata kuliah baru pada laporan akhir.</p>

  </details>

  <details>
  <summary><h3>C. Pembagian Kanal Frekuensi Pemancar Radio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan masalah alokasi kanal bebas interferensi di antara menara pemancar sebagai pewarnaan simpul berbasis jarak ambang. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Simpul = pemancar; sisi = jarak antar-pemancar kurang dari ambang gangguan $D$; warna = kanal frekuensi; tujuan = meminimalkan jumlah kanal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$uv\in E \iff \text{jarak}(u,v)\text{ kurang dari }D$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak Euclidean antarpemancar, bentuk sisi untuk semua pasangan yang berada di dalam radius interferensi $D$, lalu cari pewarnaan simpul minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat pemancar berada di titik sudut persegi bersisi $6$ km dengan radius interferensi $9$ km: sisi persegi ($6$ km) dan diagonal ($6\sqrt{2}\approx 8{,}49$ km) semuanya di bawah $9$ km, sehingga grafnya $K_4$ dan perlu $4$ kanal.</p>

  <h4>Batas Cakupan</h4>
  <p>Versi berbobot jarak (*T-coloring* atau *L(2,1)-labeling*) hanya disinggung singkat sebagai perluasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan model geometri diskrit untuk kajian kasus frekuensi radio di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung panjang diagonal persegi saat menyusun daftar sisi interferensi.</p>

  </details>

  <details>
  <summary><h3>D. Pewarnaan Register pada Kompilator (Pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas gagasan Chaitin tentang penggunaan pewarnaan graf interferensi untuk mengalokasikan variabel program ke register CPU yang terbatas. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Simpul = variabel aktif sementara; sisi = dua variabel hidup bersamaan (*live simultaneously*); warna = register fisik; *spilling* ke memori bila $\chi(G)$ melebihi jumlah register.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf interferensi $G$: $uv\in E$ jika rentang hidup variabel $u$ dan $v$ saling beririsan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan selang waktu hidup tiap variabel, hubungkan variabel yang hidup bersamaan, lalu jalankan pewarnaan heuristik (*simplify-select* mirip *smallest-last*) untuk menetapkan register.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga variabel `x`, `y`, `z` yang seluruhnya hidup bersamaan pada baris penjumlahan membentuk $K_3$ sehingga membutuhkan $3$ register berbeda; jika CPU hanya memiliki $2$ register, satu variabel wajib disimpan ke RAM (*spill*).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi SSA (*Static Single Assignment*) maupun detail arsitektur perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan relevansi teori degenerasi dan *smallest-last* (Bab 10D) dalam teknik informatika.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dua variabel yang saling tidak bertumpang tindih waktu hidupnya seolah-olah selalu bentrok.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Masalah Terapan Bukan Pewarnaan Simpul?</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kepekaan membedakan soal cerita yang cocok dimodelkan sebagai pewarnaan simpul versus yang sebenarnya merupakan pewarnaan sisi (Buku 30) atau penugasan/optimasi lain. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Uji objek yang diberi label: jika objek adalah *pasangan* entitas yang bertanding/terhubung, itu pewarnaan sisi; jika kendala berupa aliran atau biaya, itu Matematika Terapan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pembeda: penjadwalan babak turnamen *round-robin* (melabeli pertandingan = sisi) vs penjadwalan ujian mata kuliah (melabeli mata kuliah = simpul).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jawab dua pertanyaan sebelum membuat graf: (1) Apa yang menerima label warna/slot? (2) Kapan dua pemegang label dilarang sama? Jika pemegang label adalah hubungan antar-dua entitas, alihkan ke Buku 30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempatkan bahan kimia yang saling bereaksi ke lemari penyimpanan merupakan pewarnaan simpul (bahan = simpul, reaksi = sisi). Menjadwalkan pertandingan antar-tim merupakan pewarnaan sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Memegang batas tegas terhadap Buku 30 (pencocokan dan pewarnaan sisi) serta cabang Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan pembaca tidak memaksakan satu alat ke semua masalah diskrit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah penjadwalan pertandingan menjadi graf tim lalu mewarnai tim (salah objek label).</p>

  </details>

  <details>
  <summary><h3>F. Latihan Pemodelan Lengkap dari Teks ke Solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan menyeluruh mengubah tiga narasi konflik (ujian, penyimpanan bahan kimia, dan menara sinyal) menjadi graf sederhana, mewarnainya, dan menuliskan kesimpulan disertai status optimalitas. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Translasi narasi ke tabel sisi; eksekusi Welsh-Powell dan DSATUR; sertifikasi batas bawah; penulisan rekomendasi slot/kanal dalam bahasa awam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan memuat graf, daftar derajat, tabel pewarnaan, bukti batas bawah, dan peta terjemahan warna ke satuan nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tutup jawaban soal cerita dengan kalimat penerjemahan yang menyebut nama slot/kanal dan daftar objek pada masing-masing kelompok, bukan berhenti pada angka $c(v)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus $5$ bahan kimia dengan konflik membentuk siklus $C_5$, laporkan kebutuhan minimum $3$ lemari penyimpanan beserta alasan tidak ada pembagian $2$ lemari yang aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh kendala bersifat biner (bentrok atau tidak bentrok).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan audit akhir di Bab 18 dan proyek terpadu Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan 'Diperlukan 4 slot' hanya karena algoritme berhenti di $4$, tanpa membuktikan apakah $3$ slot memang tidak mungkin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum dan Audit Argumen Pewarnaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun seluruh kekeliruan konseptual, kesalahan prosedur algoritme, dan jebakan pembuktian yang paling sering terjadi pada pewarnaan graf, lengkap dengan pasangan pengerjaan keliru versus perbaikan untuk diaudit pembaca.</p>

  <details>
  <summary><h3>A. Salah Klaim: Pewarnaan k Warna Berarti chi(G) = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dan mematahkan kesalahan paling fatal dalam pewarnaan graf: menyimpulkan nilai eksak $\chi(G)=k$ dari satu pewarnaan valid tanpa bukti batas bawah. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan antara $\chi(G)\le k$ dan $\chi(G)=k$; contoh nyata dari rakus buruk dan Welsh-Powell buruk pada graf bipartit $C_6$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan benar: ada pewarnaan-$k$ sejati $\implies \chi(G)\le k$; perlu tambahan bukti $\chi(G)\ge k$ untuk menyimpulkan kesamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit setiap paragraf bukti pewarnaan: cari apakah penulis menyertakan alasan ketidakmungkinan $(k-1)$-warna. Jika tidak ada, ubah tanda '$=$' menjadi '$\le$'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengerjaan keliru: 'Welsh-Powell pada $C_6$ menghasilkan 3 warna, jadi $\chi(C_6)=3$.' Perbaikan: 'Didapat $\chi(C_6)\le 3$; karena $C_6$ bebas siklus ganjil, sebenarnya $\chi(C_6)=2$.'</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan klaim logika dasar sepanjang buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali peringatan inti pada Batas Cakupan Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penggunaan kata 'algoritme derajat tertinggi' otomatis membebaskan penulis dari kewajiban membuktikan batas bawah.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Mekanis dalam Pelaksanaan Algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit empat salah langkah teknis ketika menjalankan rakus, Welsh-Powell, dan DSATUR secara manual. Rujukan: Brélaz (1979).</p>

  <h4>Poin bahasan</h4>
  <p>Tidak memperbarui saturasi $\text{dsat}$; menghitung tetangga berwarna bukan warna berbeda; berhenti memindai kelas warna terlalu dini; mengurutkan terbalik saat *smallest-last*.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek silang wajib setelah pewarnaan: verifikasi setiap sisi $uv\in E$ memiliki $c(u)\neq c(v)$ dan hitung ulang indeks warna terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit baris demi baris terhadap tabel penelusuran seseorang; tandai baris pertama yang memilih simpul salah atau menetapkan warna bukan terkecil yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebuah tabel DSATUR pada graf rumah, penulis salah memberi warna $2$ ke simpul $e$ (padahal tetangga $e$ adalah $c=1, d=2$, sehingga warna sah terkecilnya $3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan bug kode perangkat lunak spesifik bahasa pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketelitian eksekusi sebelum proyek perbandingan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerima keluaran akhir algoritme tanpa memeriksa kembali apakah setiap simpul benar-benar mendapat warna terkecil yang tersedia.</p>

  </details>

  <details>
  <summary><h3>C. Jebakan Klik, Siklus Ganjil, dan Graf Planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan tiga kekeliruan struktural populer: menduga $\chi(G)=\omega(G)$, menduga bebas segitiga pasti bipartit, dan menyalahgunakan Teorema Brooks. Rujukan: Mycielski (1955).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh penyangkal $C_5$ ($\omega=2,\chi=3$) dan Grötzsch $M_4$ ($\omega=2,\chi=4$); syarat pengecualian Brooks ($K_n$ dan $C_{2m+1}$); komponen tak terhubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saksi penyangkal tunggal cukup untuk meruntuhkan klaim universal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemukan klaim umum tentang $\chi(G)$, uji terhadap empat graf uji wajib: $K_n$, $C_5$, $K_{3,3}-M$ ($C_6$), dan Grötzsch $M_4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji klaim: 'Graf tanpa segitiga selalu bisa $3$-warna.' Penyangkal: graf Grötzsch $M_4$ (bebas segitiga, $11$ simpul, $\chi=4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Graf penyangkal dijaga berorde sekecil mungkin agar mudah diverifikasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh pelajaran batas bawah dan batas atas dari Bab 5, 6, dan 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupa memasukkan $C_5$ dan $M_4$ sebagai penguji cepat ketika membaca klaim struktural baru.</p>

  </details>

  <details>
  <summary><h3>D. Kekeliruan Aljabar pada Polinom Kromatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan daftar audit cepat bagi pengerjaan polinom kromatik agar salah tanda hapus-kontraksi dan gelung tidak lolos. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Tanda $+$ menggantikan $-$; membiarkan gelung di $G/e$; membagi dengan irisan non-klik; gagal melakukan uji substitusi $k=1,2,3$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 5 uji: derajat $=n$, koefisien awal $=1$, koefisien $k^{n-1}=-m$, tanda bergantian, dan cocok dengan hitung manual di $k=2$ atau $k=3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung ulang nilai $P(G,k)$ dari formula akhir pada $k=\chi(G)$ dan $k=\chi(G)-1$ untuk menangkap kesalahan aritmetika segera.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim keliru $P(C_4,k)=k^4-4k^3+6k^2-4k+1$ gagal uji $P(C_4,0)=0$ (hasilnya $+1$) karena lupa menghilangkan suku konstan saat mengurangkan $P(C_3,k)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kesalahan aljabar dasar polinom kromatik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan bagi latihan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada bentuk faktorisasi rumit tanpa mengujinya pada satu nilai kecil $k$ yang mudah dihitung dengan tangan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Audit Dokumen Pewarnaan Lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan dua lembar pengerjaan siswa simulasi yang mengandung tiga sampai empat kesalahan halus untuk ditemukan, diklasifikasikan, dan diperbaiki pembaca. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Audit klaim nomor kromatik; audit tabel Welsh-Powell; audit pemodelan peta/soal cerita; penyusunan ulang bukti yang sah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format laporan audit: lokasi baris salah, jenis kekeliruan, bukti penyangkal/koreksi, dan pernyataan akhir yang tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa secara berurutan: (1) keabsahan model graf, (2) keabsahan pewarnaan sisi demi sisi, (3) kebenaran prosedur algoritme, (4) keabsahan klaim batas bawah dan kesimpulan '$=$' vs '$\le$'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lembar simulasi pemodelan jadwal ujian, temukan satu pasangan mata kuliah yang terlewat sisinya sehingga mengubah $\chi$ dari $2$ menjadi $3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dikemas mandiri agar cocok untuk evaluasi kelas atau belajar mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang persiapan akhir menuju proyek sintesis di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memperbaiki angka jawaban akhir tanpa menjelaskan alasan mengapa langkah sebelumnya keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Sintesis dan Proyek Perbandingan Algoritme</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh konsep Buku 23 melalui kajian kasus menyeluruh—pembagian frekuensi radio, pemetaan wilayah, perbandingan kinerja algoritme, dan proyek evaluasi mandiri—sebagai bekal transisi menuju buku-buku lanjutan di Matematika Diskrit.</p>

  <details>
  <summary><h3>A. Kajian Kasus Utama: Pembagian Frekuensi Radio Regional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengolah skenario jaringan pemancar radio regional ($8$ menara dengan koordinat dan radius interferensi tertentu) dari data mentah hingga alokasi kanal frekuensi optimal yang terverifikasi. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Konstruksi matriks jarak dan graf interferensi; identifikasi klik terbesar; eksekusi Welsh-Powell dan DSATUR; pembuktian $\chi(G)$ dan penafsiran jumlah kanal minimum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf interferensi $G=(V,E)$ dengan ambang jarak $D$; laporan kanal $c:V\to[k]$ disertai saksi konflik minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk graf konflik dari tabel jarak, cari klik maksimum $\omega(G)$ dan derajat maksimum $\Delta(G)$, terapkan Teorema Brooks bila relevan, lalu bandingkan keluaran Welsh-Powell dan DSATUR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tiga menara saling berada dalam radius interferensi ($K_3$) dan sebuah pewarnaan $3$-kanal berhasil disusun untuk seluruh $8$ menara tanpa konflik, maka $\chi(G)=3$ terbukti eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan daya pancar seragam dan tanpa efek halangan geografis; optimasi spektrum dinamis masuk cabang Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Memenuhi langsung kajian kasus penutup frekuensi radio dari rancangan asli Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan batas interferensi dengan rumus jarak yang salah satuan (meter versus kilometer).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Eksperimental Tiga Algoritme pada Graf Uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan keluaran algoritme rakus berurutan, Welsh-Powell, dan DSATUR pada empat keluarga graf uji ($C_6$, graf rumah, graf Petersen, dan Grötzsch $M_4$). Rujukan: Brélaz (1979).</p>

  <h4>Poin bahasan</h4>
  <p>Metrik pembanding: jumlah warna keluar, selisih terhadap $\chi(G)$ sejati (*gap*), sensitivitas pemecahan seri, dan kemudahan penelusuran manual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan memuat kolom graf, $\chi(G)$, batas bawah terbaik, rakus buruk, Welsh-Powell, DSATUR, dan status optimalitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan setiap algoritme dengan aturan pemecahan seri yang terdokumentasi jelas, periksa tidak adanya konflik sisi, lalu hitung selisih $k_{\text{alg}}-\chi(G)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_6$ ($\chi=2$), rakus buruk dan Welsh-Powell seri buruk memberi $3$ warna (selisih $+1$), sedangkan DSATUR mencapai $2$ warna (selisih $0$). Pada $M_4$ ($\chi=4$), DSATUR tepat mencapai $4$ warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian berfokus pada graf kecil agar seluruh langkah dapat diaudit tanpa perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh pembelajaran Bab 7, 9, dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyandingkan dua algoritme dengan aturan graf atau label yang berbeda sehingga perbandingan menjadi tidak adil.</p>

  </details>

  <details>
  <summary><h3>C. Uji Silang Pewarnaan Peta dan Polinom Kromatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kembali metode visual (graf dual peta), metode algoritmik (DSATUR), dan metode aljabar (polinom kromatik) pada satu graf planar yang sama. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Konversi peta $5$ wilayah ke graf dual; perhitungan $P(G,k)$ dengan hapus-kontraksi; pengecekan $\chi(G)$ dari nilai positif pertama $P(G,k)$ vs DSATUR.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi tiga jalur: $\chi_{\text{dual}}=\chi_{\text{DSATUR}}=\min\{k:P(G,k)\text{ lebih dari }0\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan satu graf planar kecil ($5$ atau $6$ simpul) menggunakan tiga jalur berbeda, lalu verifikasi apakah ketiganya menghasilkan batas bawah dan $\chi(G)$ yang identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk graf rumah ($5$ simpul, $6$ sisi): DSATUR memberi $3$ warna, segitiga $cde$ memberi $\chi\ge 3$, dan $P(\text{rumah},k)=((k-1)^4+(k-1))(k-2)$ bernilai $0$ di $k=2$ dan $18$ di $k=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dilakukan pada graf planar kecil agar penghitungan $P(G,k)$ tetap ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 11, 12, 13, dan 14 menjadi satu kesimpulan terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Berpuas diri ketika satu metode keluar angka $3$ tanpa melakukan uji silang sederhana dengan metode kedua.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun Laporan Analisis Pewarnaan yang Terstandar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi templat penulisan laporan solusi pewarnaan graf yang rapi, mudah diaudit, dan bebas klaim berlebihan. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Lima bagian wajib: definisi model & daftar sisi, batas bawah $\chi(G)$, batas atas/algoritme, pemeriksaan konflik, serta kesimpulan status optimalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Templat status akhir: '$\chi(G)=k$ (terbukti optimal)' bila batas bawah = batas atas, atau '$b\le \chi(G)\le k$ (belum tertutup)' bila masih ada selisih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti kelima bagian secara berurutan tanpa melompati bagian pemeriksaan konflik dan jangan pernah menulis '$=$' sebelum celah antara batas bawah dan batas atas bernilai nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan analisis graf $6$ mata kuliah: batas bawah $3$ (karena ada segitiga atau $\lceil 6/2\rceil=3$), Welsh-Powell memberi $3$ slot, konflik $0$, maka status: $\chi=3$ terbukti optimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Format difokuskan pada laporan akademik dan pembelajaran Matematika Diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman penyajian untuk proyek mandiri di Bab 19E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan daftar sisi atau aturan pemecahan seri sehingga pembaca laporan tidak dapat memeriksa ulang kebenaran hasil.</p>

  </details>

  <details>
  <summary><h3>E. Proyek Mandiri: Merancang Graf Uji Jebakan Sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menantang pembaca membangun sendiri satu graf uji berorde $6$–$10$ yang mampu menipu algoritme rakus atau Welsh-Powell namun dapat dipecahkan optimal oleh DSATUR atau analisis struktur. Rujukan: Jensen & Toft (1995).</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria proyek: minimal $6$ simpul, cantumkan bukti $\chi(G)$ sejati, buktikan urutan buruk menjebak rakus/Welsh-Powell, dan lampirkan verifikasi sisi demi sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen proyek mencakup daftar simpul/sisi, bukti $\chi(G)=k$, tabel rakus gagal ($\ge k+1$), serta solusi optimal ($k$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari graf bipartit sederhana (atau graf $3$-warna yang simetris), susun dua simpul tak bertetangga dari belahan berbeda pada urutan awal agar rakus terkunci membuang warna baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh proyek sukses: konstruksi graf mahkota $K_{4,4}-M$ ($8$ simpul, $12$ sisi, $3$-reguler, bipartit $\chi=2$) di mana urutan buruk rakus menghasilkan $4$ warna sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyek tetap dalam lingkup graf sederhana tanpa gelung atau sisi ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman mendalam sekaligus kreativitas pembuktian pembaca sebelum menutup buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang graf jebakan yang terlalu besar tanpa memverifikasi sendiri seluruh sisinya sehingga bukti batas bawah justru bocor.</p>

  </details>

  <details>
  <summary><h3>F. Peta Jalan Kelanjutan: Menuju Graf Lanjutan dan Terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan capaian utama Buku 23 dan mengarahkan pembaca dengan jernih ke buku-buku lanjutan tanpa mengaburkan batas cakupan. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan benang merah Buku 23 (pewarnaan simpul, $\chi$, Brooks, Welsh-Powell, DSATUR, 4/5 warna, polinom kromatik, kompleksitas); jembatan ke Buku 30 (pencocokan & pewarnaan sisi) dan Matematika Terapan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengingat notasi pembanding: $\chi(G)$ (simpul, Buku 23) vs $\chi'(G)$ (sisi, Buku 30) vs $\chi_l(G)$ (pewarnaan daftar, pengayaan lanjut).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun peta keterkaitan materi yang pernah dipelajari (Buku 17–22) menuju topik lanjutan (Buku 30 dan cabang Matematika Terapan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembaca tertarik menentukan jumlah warna minimum kabel jaringan pada satu switch (pewarnaan sisi) atau pencocokan pekerja-tugas (matching), arahkan langsung ke Buku 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga disiplin batas cakupan sehingga buku ini tetap tuntas pada pewarnaan simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 23 dalam rumpun 04. Teori Graf Dasar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penguasaan $\chi(G)$ sudah cukup menyelesaikan masalah pewarnaan sisi $\chi'(G)$ atau optimasi penjadwalan industri penuh.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Appel, K., &amp; Haken, W. (1977). Every planar map is four colorable. Part I: Discharging; Part II: Reducibility. <em>Illinois Journal of Mathematics</em>, 21(3), 429–567.</li>
  <li>Birkhoff, G. D. (1912). A determinant formula for the number of ways of colouring a map. <em>Annals of Mathematics</em>, 14(1/4), 42–46.</li>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em> (GTM 244). Springer. ISBN 978-1-84628-969-9. DOI: 10.1007/978-1-84628-970-5.</li>
  <li>Brélaz, D. (1979). New methods to color the vertices of a graph. <em>Communications of the ACM</em>, 22(4), 251–256.</li>
  <li>Brooks, R. L. (1941). On colouring the nodes of a network. <em>Mathematical Proceedings of the Cambridge Philosophical Society</em>, 37(2), 194–197.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed.). Springer Berlin Heidelberg. ISBN 978-3-662-53621-6. DOI: 10.1007/978-3-662-53622-3.</li>
  <li>Heawood, P. J. (1890). Map-colour theorem. <em>Quarterly Journal of Pure and Applied Mathematics</em>, 24, 332–338.</li>
  <li>Jensen, T. R., &amp; Toft, B. (1995). <em>Graph Coloring Problems</em>. John Wiley &amp; Sons. ISBN 0-471-02865-7.</li>
  <li>Karp, R. M. (1972). Reducibility among combinatorial problems. Dalam R. E. Miller &amp; J. W. Thatcher (Ed.), <em>Complexity of Computer Computations</em> (hlm. 85–103). Plenum Press. DOI: 10.1007/978-1-4684-2001-2_9.</li>
  <li>Mycielski, J. (1955). Sur le coloriage des graphes. <em>Colloquium Mathematicum</em>, 3(2), 161–162. DOI: 10.4064/cm-3-2-161-162.</li>
  <li>Robertson, N., Sanders, D., Seymour, P., &amp; Thomas, R. (1997). The four-colour theorem. <em>Journal of Combinatorial Theory, Series B</em>, 70(1), 2–44.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education (Bagian 10.8 Graph Coloring).</li>
  <li>Welsh, D. J. A., &amp; Powell, M. B. (1967). An upper bound for the chromatic number of a graph and its application to timetabling problems. <em>The Computer Journal</em>, 10(1), 85–86.</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (2nd ed.). Prentice Hall.</li>
</ul>
