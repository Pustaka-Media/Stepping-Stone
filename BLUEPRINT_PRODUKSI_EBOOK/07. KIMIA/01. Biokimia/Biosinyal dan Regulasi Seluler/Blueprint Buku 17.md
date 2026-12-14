<h1>Regulasi Gen: Faktor Transkripsi dan Epigenetik</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Regulasi gen (faktor transkripsi: zinc finger, helix-turn-helix, leucine zipper; coactivators/corepressors; epigenetik: metilasi DNA, asetilasi histon); aplikasi development dan penyakit. TIDAK membahas epigenetik detail (di bidang 06 BIOLOGI, rumpun Genomik dan Epigenetik)</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Nelson, D. L., &amp; Cox, M. M. (2021).</strong> <em>Lehninger Principles of Biochemistry</em> (Edisi ke-8). New York: W. H. Freeman and Company. ISBN: 978-1-319-22800-2.</li>
<li><strong>Alberts, B., Heald, R., Johnson, A., Morgan, D., Raff, M., Roberts, K., &amp; Walter, P. (2022).</strong> <em>Molecular Biology of the Cell</em> (Edisi ke-7). New York: W. W. Norton &amp; Company. ISBN: 978-0-393-88482-1.</li>
<li><strong>Berg, J. M., Tymoczko, J. L., Gatto, G. J., &amp; Stryer, L. (2019).</strong> <em>Biochemistry</em> (Edisi ke-9). New York: W. H. Freeman and Company. ISBN: 978-1-319-11467-1.</li>
<li><strong>Watson, J. D., Baker, T. A., Bell, S. P., Gann, A., Levine, M., &amp; Losick, R. (2014).</strong> <em>Molecular Biology of the Gene</em> (Edisi ke-7). Boston: Pearson. ISBN: 978-0-321-76243-6.</li>
<li><strong>Allis, C. D., Caparros, M.-L., Jenuwein, T., &amp; Reinberg, D. (2015).</strong> <em>Epigenetics</em> (Edisi ke-2). Cold Spring Harbor, NY: Cold Spring Harbor Laboratory Press. ISBN: 978-1-936113-59-0.</li>
<li><strong>Kennelly, P. J., Botham, K. M., McGuinness, O. P., Rodwell, V. W., &amp; Weil, P. A. (2023).</strong> <em>Harper's Illustrated Biochemistry</em> (Edisi ke-32). New York: McGraw Hill Education. ISBN: 978-1-260-46994-3.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Konseptual Regulasi Ekspresi Gen, Logika Kombinatorial, dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan kendali laju transkripsi, termodinamika pengikatan faktor transkripsi, arsitektur elemen cis-regulator, logika kombinatorial enhancer, serta batas cakupan Buku 17 terhadap Buku 13-16 dan Bidang 06 Biologi.</p>
<details>
<summary><h3>A. Arsitektur Laju Sintesis mRNA dan Keseimbangan Transkripsi-Degradasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa persamaan neraca mRNA sebagai fungsi laju transkripsi dan peluruhan orde pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung konsentrasi tunak mRNA serta waktu respons perubahan ekspresi gen akibat aktivasi transkripsi atau percepatan degradasi.</p>
<h4>Poin bahasan</h4><ul><li>Ekspresi gen dikendalikan oleh laju sintesis transkrip (k<sub>tx</sub>) dan konstanta laju degradasi (k<sub>deg</sub>).</li><li>Waktu paruh mRNA manusia berkisar dari ~15 menit (faktor transkripsi c-Fos) hingga &gt;10 jam (beta-globin).</li><li>Waktu untuk mencapai setengah dari nilai tunak baru ditentukan oleh k<sub>deg</sub>, bukan oleh k<sub>tx</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>[mRNA]<sub>ss</sub></strong> = konsentrasi tunak mRNA (molekul/sel atau nmol/L); <strong>k<sub>tx</sub></strong> = laju sintesis transkrip (molekul/menit); <strong>k<sub>deg</sub></strong> = konstanta laju degradasi (menit<sup>-1</sup>); <strong>t<sub>1/2</sub></strong> = ln(2)/k<sub>deg</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Neraca massa: d[mRNA]/dt = k<sub>tx</sub> - k<sub>deg</sub>·[mRNA].</li><li>Keadaan tunak: [mRNA]<sub>ss</sub> = k<sub>tx</sub> / k<sub>deg</sub>, dengan t<sub>1/2</sub> = 0,693 / k<sub>deg</sub>.</li><li>Relaksasi dari [mRNA]<sub>0</sub> menuju [mRNA]<sub>ss</sub>: [mRNA](t) = [mRNA]<sub>ss</sub> + ([mRNA]<sub>0</sub> - [mRNA]<sub>ss</sub>)·exp(-k<sub>deg</sub>·t).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah gen memiliki k<sub>tx</sub> basal = 2,0 molekul/menit dan t<sub>1/2</sub> mRNA = 23,1 menit. Saat faktor transkripsi aktif menaikkan k<sub>tx</sub> menjadi 10,0 molekul/menit, hitung [mRNA]<sub>ss</sub> awal, [mRNA]<sub>ss</sub> baru, dan [mRNA] pada t = 23,1 menit.<br><em>Penyelesaian:</em> k<sub>deg</sub> = 0,693 / 23,1 = 0,030 menit<sup>-1</sup>. [mRNA]<sub>ss,awal</sub> = 2,0 / 0,030 = <strong>66,7 molekul/sel</strong>. [mRNA]<sub>ss,baru</sub> = 10,0 / 0,030 = <strong>333,3 molekul/sel</strong>. Pada t = 1 waktu paruh (23,1 menit), [mRNA](23,1) = 333,3 + (66,7 - 333,3)·0,5 = <strong>200,0 molekul/sel</strong>.<br><em>Latihan:</em> Jika mRNA berumur panjang memiliki t<sub>1/2</sub> = 346,5 menit dan k<sub>tx</sub> = 0,80 molekul/menit, hitung [mRNA]<sub>ss</sub>.</p>
<h4>Batas Cakupan</h4><p>Hanya memodelkan kendali kelimpahan mRNA pada tahap transkripsi-degradasi; kinetika translasi ribosom dibahas di biokimia metabolisme protein.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi kuantitatif seluruh Buku 17 sebelum membahas kromatin (Bab 2) dan RNA Polimerase II (Bab 3). Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.1.</p>
</details>

<details>
<summary><h3>B. Termodinamika Pengikatan Faktor Transkripsi: Spesifisitas Sekuens vs Afinitas Nonspesifik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kompetisi antara situs target spesifik dan jutaan situs DNA genom nonspesifik dalam menentukan okupansi faktor transkripsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio spesifisitas pengikatan faktor transkripsi serta fraksi okupansi situs promotor dengan memperhitungkan DNA latar belakang.</p>
<h4>Poin bahasan</h4><ul><li>Faktor transkripsi mengikat situs konsensus spesifik dengan K<sub>d,sp</sub> ~10<sup>-11</sup> hingga 10<sup>-9</sup> M, sedangkan DNA nonspesifik dengan K<sub>d,ns</sub> ~10<sup>-5</sup> hingga 10<sup>-4</sup> M.</li><li>Meski K<sub>d,ns</sub> jauh lebih lemah, jumlah situs nonspesifik (N<sub>ns</sub> ~10<sup>6</sup>-10<sup>9</sup> bp) bertindak sebagai penyangga yang menyerap protein bebas.</li><li>Energi bebas pengikatan berasal dari ikatan hidrogen alur mayor dan interaksi elektrostatik dengan tulang punggung fosfat.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>K<sub>d,sp</sub></strong> = konstanta disosiasi situs spesifik (M); <strong>K<sub>d,ns</sub></strong> = konstanta disosiasi situs nonspesifik (M); <strong>S<sub>sp</sub></strong> = selektivitas = K<sub>d,ns</sub> / K<sub>d,sp</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Energi bebas pengikatan standar: &Delta;G&deg; = R·T·ln(K<sub>d</sub>), dengan R·T = 2,479 kJ/mol pada 298 K (25 &deg;C).</li><li>Rasio keterikatan spesifik terhadap total situs nonspesifik pada 1 situs target: R<sub>sp/ns</sub> = S<sub>sp</sub> / N<sub>ns</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah faktor transkripsi (TF) memiliki K<sub>d,sp</sub> = 2,0·10<sup>-10</sup> M pada satu situs promotor dan K<sub>d,ns</sub> = 4,0·10<sup>-5</sup> M pada N<sub>ns</sub> = 4,6·10<sup>6</sup> situs genom bakteri. Hitung &Delta;&Delta;G&deg; spesifisitas pada 298 K dan rasio okupansi spesifik dibanding total ikatan nonspesifik.<br><em>Penyelesaian:</em> S<sub>sp</sub> = 4,0·10<sup>-5</sup> / 2,0·10<sup>-10</sup> = <strong>2,0·10<sup>5</sup></strong>. &Delta;&Delta;G&deg; = -2,479·ln(2,0·10<sup>5</sup>) = -2,479·12,206 = <strong>-30,26 kJ/mol</strong>. Rasio R<sub>sp/ns</sub> = 2,0·10<sup>5</sup> / 4,6·10<sup>6</sup> = <strong>0,0435</strong> (~4,2% dari TF terikat berada di situs target, sisanya terserap DNA nonspesifik).<br><em>Latihan:</em> Berapa nilai K<sub>d,sp</sub> yang diperlukan agar R<sub>sp/ns</sub> = 1,0 jika K<sub>d,ns</sub> = 5,0·10<sup>-5</sup> M dan N<sub>ns</sub> = 5,0·10<sup>6</sup>?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kesetimbangan termodinamika dua-keadaan; kinetika pencarian 1D/3D (facilitated diffusion) diringkas pada konteks subbab.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A menuju arsitektur elemen DNA target pada Subbab 1C. Rujukan: Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 31 §31.1; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 18.</p>
</details>

<details>
<summary><h3>C. Organisasi Elemen Cis-Regulator: Promotor Inti, Enhancer, Silencer, dan Insulator</h3></summary>
<p><strong>Catatan:</strong> Memeriksa klasifikasi fungsional sekuens DNA cis-regulator eukariotik dan perannya terhadap jarak serta orientasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan fungsi promotor inti, elemen proksimal, enhancer, silencer, dan insulator dalam arsitektur lokus gen eukariotik.</p>
<h4>Poin bahasan</h4><ul><li>Promotor inti (-40 hingga +40 bp terhadap TSS) menentukan posisi awal dan arah RNA Polimerase II.</li><li>Enhancer dapat terletak puluhan hingga ratusan kilobasa di hulu, hilir, atau intron dan bekerja independen terhadap orientasi.</li><li>Silencer merekrut korepresor atau kompleks Polycomb untuk menekan transkripsi; insulator (pengikat CTCF) membatasi aksi enhancer lintas domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TSS</strong> = Transcription Start Site (+1); <strong>Elemen cis</strong> = sekuens DNA pada kromosom yang sama dengan gen target; <strong>Faktor trans</strong> = protein pengatur yang berdifusi.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Panjang genom efektif per loop enhancer-promotor: probabilitas kontak polimer P(s) &prop; s<sup>-1,0</sup> (pada rentang TAD 10 kb - 1 Mb).</li><li>Pengujian cis vs trans: mutasi elemen cis hanya memengaruhi alel pada kromosom yang sama (efek cis-dominan).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah enhancer terletak 120 kb di hulu gen target. Dengan model penskalaan kontak polimer P(s) &prop; s<sup>-1,0</sup>, bandingkan frekuensi kontak relatif enhancer tersebut terhadap promotor jika jaraknya diperpendek menjadi 15 kb oleh delesi 105 kb, atau jika insulator CTCF menurunkan kontak sebesar 85%.<br><em>Penyelesaian:</em> Rasio kontak setelah delesi = 120 kb / 15 kb = <strong>8,0 kali lebih tinggi</strong>. Jika insulator utuh memblokir 85% kontak pada jarak 120 kb, kontak tersisa tinggal 15% (0,15 kali), sehingga delesi insulator+jarak meningkatkan kontak sebesar 8,0 / 0,15 = <strong>53,3 kali</strong>.<br><em>Latihan:</em> Hitung rasio penurunan kontak jika jarak enhancer digeser dari 20 kb ke 100 kb dengan hukum s<sup>-1,0</sup>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada organisasi fungsional elemen cis; struktur 3D TAD dan kohesin dibahas di Bab 2E.</p>
<h4>Keterkaitan</h4><p>Menghubungkan termodinamika pengikatan (Subbab 1B) dengan logika kombinatorial pada Subbab 1D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>D. Prinsip Kontrol Kombinatorial dan Integrasi Sinyal pada Modul Enhancer</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara beberapa faktor transkripsi membentuk gerbang logika molekuler (AND, OR, NOT) pada satu enhancer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan probabilitas aktivasi transkripsi pada enhancer kombinatorial dan membedakan aktivasi sinergis dari aditif.</p>
<h4>Poin bahasan</h4><ul><li>Satu gen eukariotik rata-rata memiliki 5-10 situs ikat TF berbeda pada enhancer-nya, memungkinkan kontrol spesifik jaringan dengan jumlah TF terbatas.</li><li>Sinergi kooperatif (gerbang AND) muncul ketika dua TF saling menstabilkan pengikatan ke DNA atau merekrut koaktivator bersama (Mediator/CBP).</li><li>Represor jarak pendek (quenching) menonaktifkan aktivator dalam jarak &lt;100 bp.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Faktor kooperasi (&omega;)</strong> = rasio konstanta pengikatan berpasangan terhadap hasil kali masing-masing; &omega; &gt; 1 menunjukkan kooperasi positif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Probabilitas status terikat dua faktor A dan B (model Shea-Ackers): P<sub>AB</sub> = (&omega;·[A]/K<sub>A</sub>·[B]/K<sub>B</sub>) / Z, dengan Z = 1 + [A]/K<sub>A</sub> + [B]/K<sub>B</sub> + &omega;·([A]/K<sub>A</sub>)·([B]/K<sub>B</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada gerbang AND enhancer, [A]/K<sub>A</sub> = 0,50 dan [B]/K<sub>B</sub> = 0,50. Bandingkan P<sub>AB</sub> jika tidak ada kooperasi (&omega; = 1) versus kooperasi positif kuat (&omega; = 20).<br><em>Penyelesaian:</em> Untuk &omega; = 1: Z = 1 + 0,50 + 0,50 + 1·(0,25) = 2,25 → P<sub>AB</sub> = 0,25 / 2,25 = <strong>0,111 (11,1%)</strong>. Untuk &omega; = 20: Z = 1 + 0,50 + 0,50 + 20·(0,25) = 7,00 → P<sub>AB</sub> = 5,00 / 7,00 = <strong>0,714 (71,4%)</strong> (naik 6,43 kali lipat).<br><em>Latihan:</em> Hitung P<sub>AB</sub> bila [A]/K<sub>A</sub> = 1,0, [B]/K<sub>B</sub> = 0,20, dan &omega; = 10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada logika termodinamika kombinatorial; arsitektur enhancer spesifik perkembangan dibahas di Bab 13A-B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 1C menuju pemetaan batas cakupan buku pada Subbab 1E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32 §32.2.</p>
</details>

<details>
<summary><h3>E. Peta Batas Cakupan Buku 17 terhadap Reseptor Nukleus (Buku 13) dan Bidang 06 Biologi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa posisi Buku 17 di ujung rumpun Biosinyal dan Regulasi Seluler agar tidak bertumpang tindih dengan buku lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan garis demarkasi antara mekanisme faktor transkripsi-epigenetik biokimiawi pada Buku 17 dengan reseptor steroid (Buku 13), jalur sinyal membran (Buku 14-16), dan genomik evolusioner (Bidang 06).</p>
<h4>Poin bahasan</h4><ul><li>Reseptor nukleus pengikat steroid/tiroid (GR, ER, TR, VDR) dibahas tuntas pada Buku 13; Buku 17 hanya memakai motif Cys<sub>4</sub> sebagai pembanding struktural.</li><li>Kaskade reseptor membran GPCR (Buku 14), RTK-MAPK (Buku 15), dan hormon metabolik (Buku 16) berperan sebagai hulu sinyal menuju faktor transkripsi nuklear pada Buku 17.</li><li>Epigenetik detail pada skala populasi, evolusi kromosom, dan genomik komparatif diserahkan ke Bidang 06 Biologi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Demarkasi rumpun</strong> = pembagian topik antar-buku untuk menjaga kemandirian tanpa duplikasi teks atau rujukan.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Alur informasi terpadu rumpun: Ligan ekstraseluler (Buku 14-16) → Kaskade kinase/fosfatase → Aktivasi TF &amp; modifikasi kromatin (Buku 17) → Perubahan laju k<sub>tx</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dalam sel yang dirangsang EGF (jalur RTK Buku 15), kadar faktor transkripsi c-Fos aktif naik 12 kali lipat, tetapi hanya menaikkan transkripsi gen target sebesar 3,0 kali lipat karena 75% promotornya masih tertutup nukleosom. Jika koaktivator HAT membuka kromatin sehingga proporsi terbuka naik dari 25% menjadi 80%, hitung faktor kenaikan transkripsi efektifnya.<br><em>Penyelesaian:</em> Rasio pembukaan kromatin = 0,80 / 0,25 = 3,2 kali lipat, sehingga faktor kenaikan transkripsi efektif = 3,0 · 3,2 = <strong>9,6 kali lipat</strong>.<br><em>Latihan:</em> Jika aksesibilitas promotor naik dari 10% menjadi 60% dengan faktor TF konstan menghasilkan laju awal 1,5 unit, hitung laju transkripsi akhirnya.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang mekanisme reseptor steroid (Buku 13), GPCR (Buku 14), RTK (Buku 15), atau insulin-glukagon-adrenalin (Buku 16).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengawali pembahasan struktur dasar kromatin pada Bab 2. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Organisasi Kromatin Dasar, Nukleosom, dan Aksesibilitas DNA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur oktamer histon, pembungkusan DNA 147 bp, termodinamika pergeseran nukleosom dan pembentukan NFR, kompleks remodeling ATP, varian histon H2A.Z/H3.3, serta topologi TAD dan loop CTCF.</p>
<details>
<summary><h3>A. Struktur Oktamer Histon (H2A, H2B, H3, H4) dan Pembungkus 147 Pasangan Basa DNA</h3></summary>
<p><strong>Catatan:</strong> Memeriksa stoikiometri oktamer histon, muatan basa ekor histon, dan rasio pemadatan DNA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jumlah nukleosom, muatan elektrostatik residu basa histon, serta panjang pemadatan DNA genomik pada serat kromatin.</p>
<h4>Poin bahasan</h4><ul><li>Inti nukleosom tersusun dari oktamer histon: satu tetramer (H3-H4)<sub>2</sub> dan dua dimer H2A-H2B.</li><li>DNA sepanjang 147 pasangan basa (bp) melilit oktamer sebanyak 1,65 putaran superheliks kidal.</li><li>Histon kaya akan residu bermuatan positif (lisin dan arginin, ~20-24% total asam amino) yang mengikat tulang punggung fosfat DNA, sementara linker DNA (~20-80 bp) distabilkan oleh histon H1.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>NRL (Nucleosome Repeat Length)</strong> = 147 bp inti + panjang DNA penghubung (bp); <strong>1 bp DNA-B</strong> = 0,34 nm.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah nukleosom pada panjang DNA L<sub>bp</sub>: N<sub>nuk</sub> = floor(L<sub>bp</sub> / NRL).</li><li>Panjang DNA terbentang: L<sub>nm</sub> = L<sub>bp</sub> · 0,34 nm.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah lokus gen sepanjang 20.000 bp memiliki NRL rata-rata = 200 bp (147 bp inti + 53 bp linker). Hitung jumlah nukleosom, panjang DNA linear terbentang (&mu;m), dan fraksi DNA yang terlilit erat pada inti oktamer.<br><em>Penyelesaian:</em> N<sub>nuk</sub> = 20.000 / 200 = <strong>100 nukleosom</strong>. Panjang DNA linear = 20.000 · 0,34 nm = 6.800 nm = <strong>6,80 &mu;m</strong>. Fraksi DNA inti oktamer = 147 / 200 = <strong>73,5%</strong> (14.700 bp).<br><em>Latihan:</em> Jika NRL berubah menjadi 180 bp untuk lokus 18.000 bp, hitung jumlah nukleosom dan fraksi DNA inti oktamer.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia struktur nukleosom inti; modifikasi kovalen ekor histon dibahas pada Bab 10 dan 12.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami pergeseran nukleosom pada Subbab 2B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 24 §24.2.</p>
</details>

<details>
<summary><h3>B. Termodinamika Pergeseran Nukleosom dan Pembentukan Daerah Bebas-Nukleosom (NFR)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyingkapan DNA (DNA breathing) spontan dan kompetisi antara histon dengan faktor transkripsi pada promotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung probabilitas penyingkapan ujung DNA nukleosom dan energi bebas pembentukan daerah bebas-nukleosom (NFR).</p>
<h4>Poin bahasan</h4><ul><li>DNA pada nukleosom mengalami pembukaan parsial spontan (DNA breathing) dari ujung masuk/keluar menuju dyad dalam skala milidetik.</li><li>Situs ikat TF dekat ujung nukleosom terbuka dengan probabilitas ~10<sup>-2</sup>, sedangkan di dekat pusat dyad turun hingga ~10<sup>-5</sup>.</li><li>Sekuens kaya poli(dA:dT) bersifat kaku sehingga tidak disukai nukleosom dan membantu membentuk NFR di hulu TSS.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>NFR (Nucleosome-Free Region)</strong> = segmen promotor (~150-200 bp) yang nyaris bebas nukleosom; <strong>K<sub>conf</sub></strong> = konstanta kesetimbangan penyingkapan situs DNA pada nukleosom.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Afinitas efektif TF pada situs terbungkus nukleosom: K<sub>d,eff</sub> = K<sub>d,bebas</sub> · (1 + 1/K<sub>conf</sub>).</li><li>Okupansi TF: f = [TF] / (K<sub>d,eff</sub> + [TF]).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah TF memiliki K<sub>d,bebas</sub> = 1,0 nmol/L dan [TF] = 50 nmol/L. Jika situs ikatnya terletak dekat tepi nukleosom (K<sub>conf</sub> = 0,040) dibandingkan di dekat pusat dyad (K<sub>conf</sub> = 1,0·10<sup>-4</sup>), hitung K<sub>d,eff</sub> dan okupansi f pada kedua posisi.<br><em>Penyelesaian:</em> Tepi nukleosom: K<sub>d,eff</sub> = 1,0 · (1 + 25) = <strong>26,0 nmol/L</strong> → f = 50 / (26,0 + 50) = <strong>0,658 (65,8%)</strong>. Dekat dyad: K<sub>d,eff</sub> = 1,0 · (1 + 10.000) = <strong>10.001 nmol/L</strong> → f = 50 / 10.051 = <strong>0,00497 (0,50%)</strong>.<br><em>Latihan:</em> Berapa [TF] yang dibutuhkan agar f = 50% pada situs dengan K<sub>d,bebas</sub> = 2,0 nmol/L dan K<sub>conf</sub> = 0,010?</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyingkapan pasif dan efek sekuens DNA; pergeseran aktif bergantung ATP dibahas pada Subbab 2C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 2A menuju mekanisme aktif kompleks remodeling pada Subbab 2C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 8.</p>
</details>

<details>
<summary><h3>C. Kompleks Remodeling Kromatin Bergantung ATP (SWI/SNF, ISWI, CHD, INO80)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme translokasi DNA berbasis hidrolisis ATP oleh empat keluarga remodeler kromatin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan fungsi katalitik empat keluarga remodeler kromatin dan menghitung kebutuhan energi ATP untuk menggeser atau mengusir nukleosom.</p>
<h4>Poin bahasan</h4><ul><li>Semua remodeler memiliki subunit ATPase famili Snf2 yang mentranslokasikan DNA ~1-2 bp per molekul ATP yang dihidrolisis.</li><li>Keluarga SWI/SNF (BAF/PBAF) menggeser dan mengusir oktamer untuk membuka promotor dan enhancer; ISWI dan CHD meratakan jarak antar-nukleosom.</li><li>Keluarga INO80/SWR1 menukar dimer H2A-H2B dengan varian H2A.Z-H2B.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;G<sub>ATP</sub></strong> = energi bebas hidrolisis ATP intraseluler (sekitar -50 kJ/mol); <strong>v<sub>rem</sub></strong> = laju translokasi (bp/detik).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kebutuhan ATP untuk pergeseran sejauh d bp: N<sub>ATP</sub> = d / langkah_per_ATP.</li><li>Energi total per nukleosom: E<sub>total</sub> = N<sub>ATP</sub> · |&Delta;G<sub>ATP</sub>|.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kompleks SWI/SNF menggeser sebuah nukleosom sejauh 60 bp dengan efisiensi 1,5 bp per ATP (&Delta;G<sub>ATP</sub> = -50 kJ/mol) dan laju 12 bp/detik. Hitung jumlah ATP yang dikonsumsi, waktu pergeseran, dan energi total per nukleosom.<br><em>Penyelesaian:</em> N<sub>ATP</sub> = 60 / 1,5 = <strong>40 ATP</strong>. Waktu pergeseran = 60 / 12 = <strong>5,0 detik</strong>. Energi total = 40 · 50 = <strong>2.000 kJ/mol nukleosom</strong>.<br><em>Latihan:</em> Jika pengusiran lengkap satu nukleosom membutuhkan hidrolisis 120 ATP dengan laju 20 ATP/detik, hitung waktu dan energi totalnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bioenergetika dan fungsi empat famili remodeler; mutasi SWI/SNF pada kanker dibahas di Bab 16C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 2B menuju pertukaran varian histon pada Subbab 2D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4.</p>
</details>

<details>
<summary><h3>D. Varian Histon (H2A.Z, H3.3) dan Stabilitas Nukleosom di Promotor Aktif</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan struktural dan jalur deposisi varian histon independen-replikasi terhadap histon kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju pergantian histon dan menjelaskan bagaimana kombinasi H2A.Z/H3.3 menurunkan penghalang transkripsi pada nukleosom +1.</p>
<h4>Poin bahasan</h4><ul><li>Histon kanonik (H3.1, H2A) disintesis pada fase S, sedangkan H3.3 dan H2A.Z disintesis sepanjang siklus sel.</li><li>H3.3 didepositkan oleh kompleks HIRA pada gen aktif atau DAXX-ATRX pada telomer.</li><li>Nukleosom ganda H2A.Z/H3.3 di posisi +1 dan -1 sekitar TSS bersifat labil secara termal sehingga lebih mudah dilewati RNA Polimerase II.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Nukleosom +1</strong> = nukleosom pertama di hilir TSS (~+40 hingga +180 bp); <strong>p<sub>tukar</sub></strong> = probabilitas pertukaran H2A.Z per lintasan Pol II.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Fraksi penggantian histon kanonik oleh varian dalam k siklus transkripsi: f<sub>var</sub>(k) = 1 - (1 - p<sub>tukar</sub>)<sup>k</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada promotor gen aktif, setiap lintasan RNA Pol II menukar dimer H2A-H2B dengan H2A.Z-H2B dengan probabilitas p<sub>tukar</sub> = 0,25. Hitung fraksi nukleosom +1 yang telah mengandung H2A.Z setelah 6 kali transkripsi.<br><em>Penyelesaian:</em> f<sub>var</sub>(6) = 1 - (1 - 0,25)<sup>6</sup> = 1 - 0,75<sup>6</sup> = 1 - 0,1780 = <strong>0,822 (82,2%)</strong>.<br><em>Latihan:</em> Berapa kali siklus transkripsi minimal yang diperlukan agar f<sub>var</sub> melampaui 90% bila p<sub>tukar</sub> = 0,25?</p>
<h4>Batas Cakupan</h4><p>Fokus pada varian H2A.Z dan H3.3 terkait regulasi transkripsi; varian sentromerik CENP-A diserahkan ke biologi pembelahan sel.</p>
<h4>Keterkaitan</h4><p>Melanjutkan peran SWR1/INO80 dari Subbab 2C menuju organisasi loop 3D pada Subbab 2E. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4.</p>
</details>

<details>
<summary><h3>E. Topologi Kromatin Tingkat Tinggi: TAD, CTCF, dan Loop Enhancer-Promotor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa model ekstrusi loop oleh kohesin dan orientasi motif konvergen CTCF dalam membatasi kontak enhancer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ukuran domain TAD, waktu ekstrusi loop oleh kompleks kohesin, dan probabilitas isolasi enhancer antar-domain.</p>
<h4>Poin bahasan</h4><ul><li>TAD (Topologically Associating Domain) berukuran ~200 kb hingga 1 Mb, dengan frekuensi kontak internal 3-10 kali lebih tinggi daripada antar-TAD.</li><li>Kompleks cincin kohesin mengekstrusi DNA hingga berhenti pada dua situs pengikatan CTCF yang berorientasi konvergen (&gt; ... &lt;).</li><li>Penghapusan atau inversi batas CTCF menyebabkan pembajakan enhancer (enhancer hijacking) ke promotor tetangga.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TAD</strong> = domain asosiasi topologi; <strong>CTCF</strong> = CCCTC-binding factor (11 jari seng); <strong>v<sub>ekstrusi</sub></strong> = laju ekstrusi DNA oleh kohesin (~0,5-2 kb/detik).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Waktu pembentukan loop sepanjang L<sub>loop</sub> (kb): t<sub>loop</sub> = L<sub>loop</sub> / v<sub>ekstrusi</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah TAD berukuran 480 kb dibentuk oleh kohesin yang mengekstrusi DNA dua arah dengan laju total 1,6 kb/detik. Hitung waktu pembentukan loop penuh dari titik muat di tengah hingga berhenti di batas CTCF konvergen.<br><em>Penyelesaian:</em> t<sub>loop</sub> = 480 kb / 1,6 kb/detik = <strong>300 detik (5,0 menit)</strong>.<br><em>Latihan:</em> Hitung waktu pembentukan loop TAD sepanjang 720 kb bila laju ekstrusi total = 1,2 kb/detik.</p>
<h4>Batas Cakupan</h4><p>Fokus pada topologi TAD dan kontrol enhancer-promotor; mekanika pembelahan kromosom mitotik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantarkan kromatin terbuka menuju perakitan mesin transkripsi pada Bab 3. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4 &amp; Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 8.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Kompleks Pra-Inisiasi RNA Polimerase II, Promotor Inti, dan Siklus Transkripsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci elemen promotor inti eukariotik, urutan perakitan kompleks pra-inisiasi (PIC), fosforilasi CTD oleh TFIIH dan P-TEFb, jeda promotor-proksimal oleh NELF/DSIF, serta kinetika laju produksi transkrip.</p>
<details>
<summary><h3>A. Elemen Promotor Inti: Kotak TATA, Inr, BRE, DPE, dan Pulau CpG</h3></summary>
<p><strong>Catatan:</strong> Memeriksa arsitektur sekuens promotor inti terfokus vs tersebar pada genom mamalia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi posisi relatif elemen promotor inti terhadap TSS dan memprediksi dampak mutasi posisi terhadap ketepatan inisiasi.</p>
<h4>Poin bahasan</h4><ul><li>Kotak TATA (5'-TATAAA-3') terletak sekitar -31 hingga -25 bp di hulu TSS dan hanya ditemukan pada ~10-20% promotor manusia.</li><li>Inisiator (Inr, YYANWYY) melingkupi +1 TSS; BRE mengapit TATA; DPE terletak di +28 hingga +32 bp.</li><li>Sekitar 70% promotor mamalia adalah promotor tersebar tanpa TATA yang berada di dalam pulau CpG.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TSS (+1)</strong> = nukleotida pertama yang ditranskripsi; <strong>DPE</strong> = Downstream Promoter Element; <strong>BRE</strong> = TFIIB Recognition Element.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jarak optimal TATA-ke-TSS: d = 25 hingga 31 bp; pergeseran sudut heliks akibat sisipan n bp = (n / 10,5) · 360&deg;.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada promotor gen fokus, pusat kotak TATA terletak pada posisi -28 dan DPE pada posisi +30. Hitung jarak antar-pusat TATA dan DPE, serta pergeseran sudut heliks DNA (10,5 bp/putaran) jika 5 bp disisipkan di antara +10 dan +15.<br><em>Penyelesaian:</em> Rentang basa dari posisi -28 hingga +30 (tanpa posisi 0) mencakup 28 + 30 = <strong>58 basa</strong> dengan jarak antar-pusat <strong>57 langkah bp</strong>. Sisipan 5 bp memutar DPE sebesar (5 / 10,5) · 360&deg; = <strong>171,4&deg;</strong> (berlawanan sisi heliks), sehingga menghambat pengikatan TFIID secara kooperatif.<br><em>Latihan:</em> Hitung rotasi sudut heliks bila sisipan sebesar 3 bp dilakukan di antara Inr (+1) dan DPE (+28).</p>
<h4>Batas Cakupan</h4><p>Fokus pada promotor RNA Polimerase II; promotor Pol I dan Pol III hanya disinggung sebagai pembanding singkat.</p>
<h4>Keterkaitan</h4><p>Menjadi titik labuh perakitan kompleks pra-inisiasi pada Subbab 3B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 6 &amp; Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 13.</p>
</details>

<details>
<summary><h3>B. Perakitan Bertahap Kompleks Pra-Inisiasi (TFIID/TBP, TFIIA, TFIIB, Pol II-TFIIF, TFIIE, TFIIH)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa urutan perakitan faktor transkripsi umum (GTF) dan energi pembukaan gelembung transkripsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurutkan langkah perakitan PIC, menjelaskan distorsi DNA oleh TBP, dan menghitung ukuran serta energi gelembung transkripsi oleh helikase XPB pada TFIIH.</p>
<h4>Poin bahasan</h4><ul><li>TFIID (berisi TBP dan ~13 TAF) mengikat kotak TATA/Inr-DPE; TBP membengkokkan DNA ~80&deg; di alur minor.</li><li>TFIIA menstabilkan TBP, lalu TFIIB mengikat BRE, diikuti Pol II-TFIIF, TFIIE, dan TFIIH (mengandung helikase XPB dan kinase CDK7).</li><li>Hidrolisis ATP oleh TFIIH melelehkan ~11-15 bp DNA membentuk kompleks terbuka.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PIC</strong> = Pre-Initiation Complex; <strong>TBP</strong> = TATA-binding protein; <strong>TAF</strong> = TBP-associated factors.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Urutan perakitan kanonik: TFIID (+TFIIA) → TFIIB → Pol II/TFIIF → TFIIE → TFIIH → Open Complex.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pembukaan 12 bp gelembung transkripsi memerlukan energi pelelehan rata-rata +6,5 kJ/mol per bp, sedangkan TFIIH menghidrolisis 4 mol ATP (&Delta;G<sub>ATP</sub> = -50 kJ/mol) per siklus. Hitung total energi pelelehan DNA dan efisiensi termodinamika proses tersebut.<br><em>Penyelesaian:</em> Energi pelelehan 12 bp = 12 · 6,5 = <strong>+78,0 kJ/mol</strong>. Energi input 4 ATP = <strong>200 kJ/mol</strong>. Efisiensi = (78,0 / 200) · 100% = <strong>39,0%</strong>.<br><em>Latihan:</em> Jika promotor kaya GC menaikkan energi pelelehan menjadi +8,5 kJ/mol per bp untuk 14 bp, hitung energi pelelehan total dan jumlah ATP minimum (50 kJ/mol per ATP) yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perakitan PIC eukariotik; inisiasi sigma-70 bakteri hanya dipakai sebagai kontras struktural singkat.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 3A menuju aktivasi pelepasan promotor lewat fosforilasi CTD pada Subbab 3C. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 26 §26.1; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 29 §29.2.</p>
</details>

<details>
<summary><h3>C. Fosforilasi Domain Terminal Karboksil (CTD) Ser5 dan Ser2 oleh TFIIH dan P-TEFb</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kode fosforilasi ulangan heptapeptida CTD (YSPTSPS) pada subunit terbesar Pol II (RPB1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jumlah situs fosforilasi CTD pada mamalia dan memetakan transisi dominasi Ser5-P ke Ser2-P sepanjang gen.</p>
<h4>Poin bahasan</h4><ul><li>CTD RPB1 manusia memiliki 52 ulangan heptapeptida Tyr1-Ser2-Pro3-Thr4-Ser5-Pro6-Ser7.</li><li>CDK7 (subunit TFIIH) memfosforilasi Ser5 saat inisiasi untuk merekrut enzim 5'-capping.</li><li>CDK9 (subunit P-TEFb) memfosforilasi Ser2 saat elongasi untuk merekrut faktor splicing dan pemotongan-poliadenilasi 3'.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>CTD</strong> = C-Terminal Domain RPB1; <strong>Ser5-P</strong> = penanda inisiasi &amp; capping; <strong>Ser2-P</strong> = penanda elongasi produktif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah situs Ser5 atau Ser2 potensial per molekul Pol II manusia = 52 residu masing-masing; muatan tambahan = -2 per fosfat pada pH 7,4.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jika pada fase inisiasi 65% dari 52 ulangan CTD terfosforilasi pada Ser5 dan 10% pada Ser2, lalu pada elongasi tengah gen 75% terfosforilasi pada Ser2 dan 15% pada Ser5, hitung jumlah gugus fosfat dan perubahan muatan bersih CTD.<br><em>Penyelesaian:</em> Inisiasi: 33,8 + 5,2 = <strong>39 fosfat (muatan -78)</strong>. Elongasi: 39 + 7,8 ≈ <strong>47 fosfat (muatan -94)</strong> (bertambah 8 fosfat / -16 muatan).<br><em>Latihan:</em> Hitung jumlah ATP yang dikonsumsi CDK7 untuk memfosforilasi 30 situs Ser5 dan 10 situs Ser7 pada satu molekul Pol II.</p>
<h4>Batas Cakupan</h4><p>Fokus pada regulasi transkripsi oleh kode fosforilasi CTD; biokimia detail spliceosome dibahas pada metabolisme RNA.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 3B menuju kontrol pelepasan jeda oleh P-TEFb pada Subbab 3D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 6 &amp; Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 13.</p>
</details>

<details>
<summary><h3>D. Jeda Promotor-Proksimal (Promoter-Proximal Pausing) oleh NELF/DSIF dan Pelepasan P-TEFb</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme penghentian sementara Pol II pada +20 hingga +60 bp serta pelepasan cepatnya oleh P-TEFb.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung indeks jeda (pausing index) dan waktu tunggu pelepasan transkripsi yang diatur oleh NELF, DSIF, dan P-TEFb.</p>
<h4>Poin bahasan</h4><ul><li>Pada ~50-70% gen metazoa yang terekspresi, Pol II berhenti di posisi +20 hingga +60 bp akibat pengikatan DSIF dan NELF.</li><li>P-TEFb (CDK9/CycT1) direkrut oleh aktivator (c-Myc, NF-κB, atau BRD4) untuk memfosforilasi NELF, DSIF, dan CTD Ser2.</li><li>Fosforilasi melepaskan NELF dan mengubah DSIF menjadi faktor pemacu elongasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Pausing Index (PI)</strong> = rasio kepadatan pembacaan Pol II pada zona promotor terhadap kepadatan pada badan gen.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>PI = &rho;<sub>promotor</sub> / &rho;<sub>badan_gen</sub>; PI &gt; 4 menunjukkan jeda promotor-proksimal yang kuat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Data PRO-seq gen <em>HSP70</em> sebelum kejutan panas menunjukkan kepadatan Pol II di promotor = 180 reads/kb dan di badan gen = 9 reads/kb. Setelah aktivasi P-TEFb, kepadatan promotor menjadi 120 reads/kb dan badan gen 60 reads/kb. Hitung Pausing Index sebelum dan sesudah aktivasi.<br><em>Penyelesaian:</em> PI<sub>sebelum</sub> = 180 / 9 = <strong>20,0</strong>. PI<sub>sesudah</sub> = 120 / 60 = <strong>2,0</strong> (jeda dilepaskan 10 kali lipat).<br><em>Latihan:</em> Jika promotor menampung rata-rata 0,80 molekul Pol II terjeda dengan k<sub>lepas</sub> = 0,050 menit<sup>-1</sup>, hitung laju produksi mRNA per jam.</p>
<h4>Batas Cakupan</h4><p>Fokus pada jeda promotor-proksimal sebagai titik kendali faktor transkripsi dan BRD4; elongasi lanjutan tidak dirinci.</p>
<h4>Keterkaitan</h4><p>Menghubungkan fosforilasi CTD (Subbab 3C) ke dinamika laju transkripsi (Subbab 3E) dan perekrutan BRD4 (Bab 10D). Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 5.</p>
</details>

<details>
<summary><h3>E. Dinamika Siklus Transkripsi: Inisiasi, Re-inisiasi, dan Pembatasan Laju mRNA</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan waktu antara perakitan PIC de novo dengan re-inisiasi berulang melalui perancah TFIID-Mediator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kapasitas laju produksi transkrip maksimum berdasarkan laju elongasi, panjang gen, dan jejak ruang Pol II pada DNA.</p>
<h4>Poin bahasan</h4><ul><li>Perakitan PIC pertama lambat (menit), tetapi TFIID dan Mediator tetap menempel sebagai perancah untuk mempercepat re-inisiasi (detik).</li><li>Satu molekul RNA Pol II menempati jejak fisik ~35-40 bp pada DNA dan bergerak dengan laju elongasi rata-rata ~2-4 kb/menit.</li><li>Transkripsi eukariotik berlangsung dalam ledakan stokastik (transcriptional bursting).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>v<sub>elong</sub></strong> = kecepatan elongasi Pol II (kb/menit); <strong>L<sub>gen</sub></strong> = panjang total gen (kb); <strong>k<sub>in</sub></strong> = laju inisiasi (transkrip/menit).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Waktu transit satu Pol II: t<sub>transit</sub> = L<sub>gen</sub> / v<sub>elong</sub>.</li><li>Jumlah rata-rata Pol II serentak di badan gen: N<sub>PolII</sub> = k<sub>in</sub> · t<sub>transit</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah gen manusia sepanjang 30 kb ditranskripsi oleh Pol II dengan v<sub>elong</sub> = 2,5 kb/menit dan laju inisiasi k<sub>in</sub> = 4,0 molekul/menit. Hitung waktu transit satu Pol II, jumlah rata-rata Pol II serentak di badan gen, dan jarak rata-rata antar-Pol II.<br><em>Penyelesaian:</em> t<sub>transit</sub> = 30 / 2,5 = <strong>12,0 menit</strong>. Jumlah Pol II serentak = 4,0 · 12,0 = <strong>48 molekul Pol II</strong>. Jarak rata-rata antar-Pol II = 30.000 / 48 = <strong>625 bp</strong>.<br><em>Latihan:</em> Hitung laju inisiasi maksimum teoritis (molekul/menit) jika jarak antar-Pol II dibatasi 100 bp pada v<sub>elong</sub> = 3,0 kb/menit.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kinetika aliran Pol II; pemodelan stokastik Master Equation tingkat lanjut diserahkan ke biologi sistem.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka kajian domain pengikat DNA spesifik dimulai dari Helix-Turn-Helix pada Bab 4. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Domain Pengikat DNA Motif Helix-Turn-Helix (HTH) dan Homeodomain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas geometri motif Helix-Turn-Helix prokariotik, kooperativitas sakelar bakteriofag Lambda, arsitektur homeodomain eukariotik, peran gen Hox dalam sumbu tubuh, serta motif winged-helix/forkhead.</p>
<details>
<summary><h3>A. Geometri Motif Helix-Turn-Helix Prokariotik: Represor Lambda dan Operator DNA</h3></summary>
<p><strong>Catatan:</strong> Memeriksa struktur dua heliks alfa yang dipisahkan putaran beta ketat pada protein pengatur prokariotik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan orientasi heliks pengenalan pada alur mayor DNA-B dan menghitung kesesuaian jarak antar-pusat heliks pengenalan terhadap 1 putaran heliks DNA.</p>
<h4>Poin bahasan</h4><ul><li>Motif HTH terdiri dari ~20 asam amino membentuk dua heliks alfa (&alpha;2 dan &alpha;3) bersudut ~120&deg; dengan putaran ketat 3-4 residu.</li><li>Heliks pengenalan (&alpha;3) berdiameter ~1,2 nm sehingga pas masuk ke alur mayor DNA-B (lebar ~1,2 nm).</li><li>Dimer HTH mengikat operator palindromik ~17-21 bp dengan dua heliks &alpha;3 berjarak ~3,4 nm.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>HTH</strong> = Helix-Turn-Helix; <strong>1 putaran DNA-B</strong> = 10,5 bp = 3,57 nm (0,34 nm/bp).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konversi jarak aksial: d<sub>bp</sub> = d<sub>nm</sub> / 0,34.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Represor Lambda mengikat operator <em>O<sub>R</sub>1</em> sepanjang 17 bp dengan jarak antar-pusat dua heliks pengenalan &alpha;3 sebesar 3,40 nm. Hitung jarak tersebut dalam pasangan basa DNA-B dan selisihnya terhadap 1 putaran heliks penuh (10,5 bp).<br><em>Penyelesaian:</em> Jarak dalam bp = 3,40 / 0,34 = <strong>10,0 bp</strong>. Selisih terhadap 10,5 bp hanyalah <strong>0,5 bp (~17&deg;)</strong>, yang mudah diakomodasi pelenturan lokal operator.<br><em>Latihan:</em> Jika mutasi menyisipkan 5 bp di tengah operator simetris (rotasi 171,4&deg;), jelaskan dampak geometrisnya terhadap pengikatan homodimer HTH.</p>
<h4>Batas Cakupan</h4><p>Fokus pada geometri struktural HTH prokariotik; regulasi operon laktosa/triptofan penuh tidak diulang seluruhnya.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemahaman sakelar kooperatif Lambda pada Subbab 4B. Rujukan: Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 31 §31.2; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 18.</p>
</details>

<details>
<summary><h3>B. Kooperativitas Dimerisasi dan Sakelar Genetik Lambda (CI vs Cro)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengikatan berurutan dan kooperatif dimer CI serta Cro pada tiga operator O_R1, O_R2, dan O_R3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung okupansi relatif ketiga operator pada variasi konsentrasi represor CI dan menjelaskan ketajaman sakelar bistabil lisogeni vs lisis.</p>
<h4>Poin bahasan</h4><ul><li>Represor Lambda (CI) mengikat dengan urutan afinitas: O<sub>R</sub>1 &gt; O<sub>R</sub>2 &approx; O<sub>R</sub>3, sedangkan Cro terbalik: O<sub>R</sub>3 &gt; O<sub>R</sub>2 &approx; O<sub>R</sub>1.</li><li>Kooperasi dimer CI di O<sub>R</sub>1 dan O<sub>R</sub>2 (&Delta;G<sub>koop</sub> &approx; -8 hingga -10 kJ/mol) membuat O<sub>R</sub>2 terisi hampir bersamaan dengan O<sub>R</sub>1.</li><li>CI di O<sub>R</sub>2 mengaktifkan promotor P<sub>RM</sub> secara langsung melalui kontak dengan subunit sigma RNA Polimerase.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&omega;<sub>12</sub></strong> = faktor kooperasi = exp(-&Delta;G<sub>koop</sub> / RT).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>K<sub>d,eff</sub>(O<sub>R</sub>2 | O<sub>R</sub>1 terisi) = K<sub>d,intrinsik</sub>(O<sub>R</sub>2) / &omega;<sub>12</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dimer CI memiliki K<sub>d</sub> intrinsik ke O<sub>R</sub>1 = 3,0 nmol/L dan ke O<sub>R</sub>2 = 60 nmol/L, dengan &omega;<sub>12</sub> = 25. Hitung K<sub>d,eff</sub> untuk O<sub>R</sub>2 ketika O<sub>R</sub>1 terisi dan rasio penurunan [CI<sub>2</sub>] untuk mencapai 50% okupansi O<sub>R</sub>2.<br><em>Penyelesaian:</em> K<sub>d,eff</sub>(O<sub>R</sub>2) = 60 / 25 = <strong>2,4 nmol/L</strong> (bergeser <strong>25 kali lebih sensitif</strong>, hampir berbarengan dengan O<sub>R</sub>1).<br><em>Latihan:</em> Bila &Delta;G<sub>koop</sub> melemah menjadi -4,2 kJ/mol pada 310 K (RT = 2,577 kJ/mol), hitung &omega;<sub>12</sub> dan K<sub>d,eff</sub>(O<sub>R</sub>2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada termodinamika sakelar bistabil Lambda; biologi infeksi virus secara umum tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 4A menuju variasi eukariotik berupa homeodomain pada Subbab 4C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 18.</p>
</details>

<details>
<summary><h3>C. Homeodomain Eukariotik: Tiga Heliks Alfa, Lengan N-Terminal, dan Pengenalan Alur Mayor-Minor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perluasan motif HTH pada eukariota menjadi domain ~60 asam amino yang mampu mengikat DNA sebagai monomer maupun heterodimer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan peran heliks 3 pada alur mayor dan lengan N-terminal pada alur minor DNA dalam pengikatan homeodomain.</p>
<h4>Poin bahasan</h4><ul><li>Homeodomain tersusun dari 60 asam amino (kotak homeo 180 bp) yang melipat menjadi tiga heliks alfa (&alpha;1, &alpha;2, &alpha;3).</li><li>Heliks &alpha;2 dan &alpha;3 membentuk HTH, dengan &alpha;3 (Asn51 lestari) membaca basa inti 5'-TAAT-3' di alur mayor.</li><li>Lengan fleksibel N-terminal menyusup ke alur minor membaca basa A/T dan meningkatkan afinitas 10-100 kali lipat.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Homeobox</strong> = sekuens DNA 180 bp; <strong>Homeodomain</strong> = domain protein 60 aa.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kontribusi energi bebas lengan N-terminal: &Delta;&Delta;G<sub>N-arm</sub> = -RT·ln(K<sub>d,tanpa_lengan</sub> / K<sub>d,utuh</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Homeodomain utuh mengikat 5'-TAATTA-3' dengan K<sub>d</sub> = 1,5 nmol/L pada 298 K (RT = 2,479 kJ/mol). Penghapusan lengan N-terminal menaikkan K<sub>d</sub> menjadi 75 nmol/L. Hitung faktor penurunan afinitas dan kontribusi energi bebas lengan N-terminal.<br><em>Penyelesaian:</em> Afinitas turun 75 / 1,5 = <strong>50 kali lipat</strong>. &Delta;&Delta;G<sub>N-arm</sub> = -2,479·ln(50) = <strong>-9,70 kJ/mol</strong>.<br><em>Latihan:</em> Jika mutasi Q50K mengubah preferensi situs dari 5'-TAATTG-3' (K<sub>d</sub> = 100 nmol/L) ke 5'-TAATCC-3' (K<sub>d</sub> = 1,0 nmol/L), hitung rasio selektivitas barunya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur biokimia homeodomain; fungsi biologis kompleks Hox dibahas pada Subbab 4D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 4B menuju aplikasi pola perkembangan oleh gen Hox pada Subbab 4D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32 §32.2.</p>
</details>

<details>
<summary><h3>D. Faktor Transkripsi Homeotik (Hox) dan Spesifikasi Sumbu Anterior-Posterior</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kolinearitas spasial-temporal klaster gen Hox serta kofaktor Pbx/Meis untuk meningkatkan spesifisitas pengikatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peningkatan spesifisitas pengikatan Hox oleh kofaktor TALE (Pbx/Meis) dan menjelaskan prinsip kolinearitas.</p>
<h4>Poin bahasan</h4><ul><li>Mamalia memiliki 39 gen Hox dalam 4 klaster (HoxA-HoxD) yang menunjukkan kolinearitas spasial-temporal 3' ke 5'.</li><li>Karena banyak protein Hox mengikat motif inti 5'-TAAT-3' yang sama, Hox bermitra dengan kofaktor TALE (Pbx/Exd dan Meis) untuk memperpanjang situs menjadi 8-10 bp.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Kolinearitas</strong> = kesesuaian urutan fisik 3'-5' gen dengan sumbu anterior-posterior; <strong>Motif YPWM</strong> = penghubung Hox ke Pbx.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ekspektasi situs acak panjang L bp pada genom G = 3,1·10<sup>9</sup> bp: N<sub>acak</sub> = G / 4<sup>L</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hitung perkiraan jumlah situs acak dalam genom manusia (3,1·10<sup>9</sup> bp) untuk motif monomer Hox 4 bp (TAAT) dibandingkan motif heterodimer Hox-Pbx 8 bp (ATGATTAT).<br><em>Penyelesaian:</em> Motif 4 bp: 3,1·10<sup>9</sup> / 256 = <strong>1,21·10<sup>7</sup> situs</strong>. Motif 8 bp: 3,1·10<sup>9</sup> / 65.536 = <strong>47.302 situs</strong> (penurunan kerumitan <strong>256 kali lipat</strong>).<br><em>Latihan:</em> Hitung jumlah situs acak dalam genom 3,1·10<sup>9</sup> bp untuk trimer Hox-Pbx-Meis yang mengenali 10 bp spesifik.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme pengikatan kofaktor Hox dan dasar kolinearitas; embriologi organogenesis spesifik tidak dirinci.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 4C ke kelas motif HTH bersayap pada Subbab 4E dan Bab 13B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 21; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19 &amp; 21.</p>
</details>

<details>
<summary><h3>E. Motif Winged Helix / Forkhead (FOXO, FOXP) dan Pengikatan DNA Monomerik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa varian struktural HTH bersayap (winged helix) pada famili faktor transkripsi Forkhead (FOX).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pengikatan monomerik FOXO/FOXP3 dengan HTH simetris dan menjelaskan dinamika translokasi nuklear FOXO.</p>
<h4>Poin bahasan</h4><ul><li>Domain Forkhead (~100 aa) terdiri dari tiga heliks alfa, tiga untai beta antiparalel, dan dua loop sayap (W1 dan W2).</li><li>Heliks &alpha;3 masuk ke alur mayor membaca 5'-RYAAAYA-3', sementara sayap W1/W2 mengapit tulang punggung fosfat.</li><li>Geometri kompaknya (mirip domain globular histon H1) memungkinkannya mengikat DNA nukleosom.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Motif Forkhead</strong> = domain winged-helix 100 aa; <strong>FOXO</strong> = subtipe Forkhead kelas O yang diekspor keluar nukleus oleh fosforilasi Akt + protein 14-3-3.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konsentrasi nuklear: [FOXO]<sub>nuk</sub> = (fraksi_nuklear · jumlah_mol_total) / V<sub>nukleus</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada sel hati (V<sub>total</sub> = 2.000 fL, V<sub>nukleus</sub> = 200 fL) dengan konsentrasi rata-rata seluler FOXO1 = 100 nmol/L, saat puasa 80% berada di nukleus, lalu pasca-insulin hanya 10% tersisa di nukleus. Hitung [FOXO1]<sub>nuk</sub> sebelum dan sesudah insulin.<br><em>Penyelesaian:</em> Mol total = 2,0·10<sup>-19</sup> mol. Saat puasa (80% di 200 fL): [FOXO1]<sub>nuk</sub> = <strong>800 nmol/L</strong>. Pasca-insulin (10%): [FOXO1]<sub>nuk</sub> = <strong>100 nmol/L</strong> (turun 8 kali lipat).<br><em>Latihan:</em> Jika K<sub>d</sub> FOXO1 = 50 nmol/L, hitung penurunan okupansi promotor dari 800 nmol/L ke 100 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur domain Forkhead dan dinamika nuklear; kaskade PI3K-Akt hulu tidak diulang dari Buku 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantarkan pembahasan motif jari seng pada Bab 5 serta faktor perintis FoxA1 pada Bab 7D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Domain Pengikat DNA Motif Jari Seng (Zinc Finger)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan koordinasi ion Zn2+ pada jari seng Cys2His2, kode pengenalan tiga basa per jari pada Zif268/Sp1, motif Cys4 (GATA) dan Zn2Cys6 (Gal4), rekayasa Zinc Finger Nuclease (ZFN), serta perbedaan struktural terhadap jari seng reseptor steroid pada Buku 13.</p>
<details>
<summary><h3>A. Struktur dan Koordinasi Tetrahedral Ion Zn²⁺ pada Motif Cys₂His₂ Klasik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa arsitektur lipatan beta-beta-alfa yang distabilkan koordinasi ion seng tanpa melibatkan ikatan disulfida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran ion Zn²⁺ sebagai penstabil struktural non-katalitik pada motif Cys₂His₂ dan menghitung stoikiometri seng pada susunan tandem.</p>
<h4>Poin bahasan</h4><ul><li>Satu unit Cys<sub>2</sub>His<sub>2</sub> (~28-30 aa) membentuk jepit rambut &beta; dan satu heliks &alpha; yang dijepit koordinasi tetrahedral satu ion Zn<sup>2+</sup>.</li><li>Ion Zn<sup>2+</sup> tidak mengalami perubahan bilangan oksidasi (+2), sehingga berfungsi murni sebagai pengunci lipatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Cys<sub>2</sub>His<sub>2</sub></strong> = jari seng tipe TFIIIA/Kruppel; <strong>Massa atom Zn</strong> = 65,38 g/mol.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Protein dengan N jari seng Cys<sub>2</sub>His<sub>2</sub> membutuhkan N ion Zn<sup>2+</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>TFIIIA katak memiliki 9 jari seng (apoprotein 38.500 Da), sedangkan Sp1 manusia memiliki 3 jari seng (80.700 Da). Hitung jumlah ion Zn<sup>2+</sup> dan persentase massa Zn<sup>2+</sup> pada kedua protein.<br><em>Penyelesaian:</em> TFIIIA: <strong>9 Zn<sup>2+</sup></strong> (588,4 Da) → 588,4 / 39.088,4 = <strong>1,505%</strong>. Sp1: <strong>3 Zn<sup>2+</sup></strong> (196,1 Da) → 196,1 / 80.896,1 = <strong>0,242%</strong>.<br><em>Latihan:</em> Hitung mikromol Zn<sup>2+</sup> yang dilepaskan jika 2,0 mg TFIIIA didenaturasi penuh dengan EDTA berlebih.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kimia koordinasi dan lipatan protein motif Cys<sub>2</sub>His<sub>2</sub>; toksikologi logam tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pembacaan kode basa DNA oleh jari seng pada Subbab 5B. Rujukan: Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32 §32.2; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3.</p>
</details>

<details>
<summary><h3>B. Aturan Pengenalan Tiga Basa per Jari Seng dan Susunan Tandem (Zif268/EGR1, Sp1)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kontak residu posisi -1, +2, +3, dan +6 pada heliks alfa pengenalan terhadap triplet basa DNA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan korespondensi posisi residu heliks alfa jari seng ke tiga pasangan basa berurutan di alur mayor dan menghitung panjang situs pengenalan array tandem.</p>
<h4>Poin bahasan</h4><ul><li>Dalam susunan tandem (Zif268 3 jari, CTCF 11 jari), heliks alfa setiap jari menyusup ke alur mayor.</li><li>Residu posisi <strong>-1</strong>, <strong>+3</strong>, dan <strong>+6</strong> pada heliks alfa membaca triplet 3 bp di untai utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Aturan 3-bp/jari</strong>: k jari seng tandem mengenali segmen DNA sepanjang 3k bp.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah situs acak dalam genom G = 3,1·10<sup>9</sup> bp: N<sub>acak</sub> = G / 4<sup>3k</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bandingkan jumlah situs acak dalam genom manusia (3,1·10<sup>9</sup> bp) antara Zif268 (3 jari, 9 bp) dengan protein jari seng 6 jari (18 bp).<br><em>Penyelesaian:</em> Zif268 (9 bp): 3,1·10<sup>9</sup> / 4<sup>9</sup> = <strong>11.826 situs</strong>. Protein 6 jari (18 bp): 3,1·10<sup>9</sup> / 4<sup>18</sup> = <strong>0,0451 situs</strong> (unik secara statistik di seluruh genom!).<br><em>Latihan:</em> Hitung jumlah kemunculan acak motif 7 bp (5'-GGGCGGG-3') Sp1 pada genom 3,1·10<sup>9</sup> bp.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip pengenalan basa dan susunan modular; rekayasa pemotongan genom ZFN dibahas pada Subbab 5D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 5A menuju kelas jari seng non-Cys2His2 pada Subbab 5C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>C. Motif Jari Seng Cys₄ (GATA) dan Binuklear Zn₂Cys₆ (Gal4 Ragi)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keragaman koordinasi seng pada faktor transkripsi Cys₄ tunggal/ganda (famili GATA) dan klaster binuklear Zn₂Cys₆ (Gal4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan stoikiometri ion seng dan mekanisme dimerisasi antara GATA (Cys₄) dan Gal4 (Zn₂Cys₆).</p>
<h4>Poin bahasan</h4><ul><li>Famili GATA memakai jari seng Cys<sub>4</sub> (4 sistein per Zn<sup>2+</sup>) yang mengenali 5'-(A/T)GATA(A/G)-3'.</li><li>Gal4 ragi memakai klaster binuklear Zn<sub>2</sub>Cys<sub>6</sub>: enam sistein (dua jembatan) mengkoordinasikan <strong>2 ion Zn<sup>2+</sup></strong>, lalu berhomodimerisasi mengikat palindrom 17 bp (5'-CGG-N<sub>11</sub>-CCG-3').</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Klaster binuklear Zn<sub>2</sub>Cys<sub>6</sub></strong> = dua ion Zn<sup>2+</sup> berbagi dua ligan sistein jembatan; <strong>UAS<sub>G</sub></strong> = situs target Gal4.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Rasio Zn : Cys pada Cys<sub>2</sub>His<sub>2</sub> = 1 : 2; Cys<sub>4</sub> = 1 : 4; Zn<sub>2</sub>Cys<sub>6</sub> = 2 : 6 = 1 : 3.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dimer Gal4 mengikat 17 bp UAS<sub>G</sub> (5'-CGG-N<sub>11</sub>-CCG-3'), dengan pusat triplet CGG di posisi 2 dan 16. Hitung jumlah ion Zn<sup>2+</sup> total per dimer Gal4 serta jarak antar-pusat triplet dalam nm dan putaran heliks.<br><em>Penyelesaian:</em> Total ion seng = 2 · 2 = <strong>4 ion Zn<sup>2+</sup></strong>. Jarak = 16 - 2 = <strong>14 bp</strong> = 14 · 0,34 = <strong>4,76 nm</strong> = 14 / 10,5 = <strong>1,33 putaran heliks</strong>.<br><em>Latihan:</em> Hitung rasio jumlah atom S (sistein) terhadap ion Zn<sup>2+</sup> dalam satu kompleks homodimer GATA-1 yang memiliki dua jari Cys<sub>4</sub> per monomer.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur GATA dan Gal4; sistem aktivasi biner Gal4/UAS sebagai alat genetika tidak dirinci.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 5B menuju rekayasa protein jari seng pada Subbab 5D. Rujukan: Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32 §32.2; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3.</p>
</details>

<details>
<summary><h3>D. Rekayasa Protein Jari Seng (ZFN) dan Kinetika Afinitas-Spesifisitas Buatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan array jari seng modular dengan domain nuklease FokI untuk penargetan lokus spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung panjang situs pengenalan komposit ZFN dan mengevaluasi pengurangan pemotongan di luar target akibat dimerisasi wajib FokI.</p>
<h4>Poin bahasan</h4><ul><li>ZFN menggabungkan 3-6 jari seng Cys<sub>2</sub>His<sub>2</sub> dengan domain pembelahan FokI.</li><li>FokI hanya aktif membelah DNA untai ganda sebagai dimer, sehingga dua monomer ZFN harus mengikat untai berlawanan dengan spacer 5-7 bp.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ZFN</strong> = Zinc Finger Nuclease; <strong>Spacer</strong> = jarak 5-7 bp tempat domain FokI berdimerisasi membelah DNA.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Panjang pengenalan efektif pasangan ZFN masing-masing k jari = 6k bp.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sepasang ZFN memakai masing-masing 4 jari seng (12 bp kiri + spacer 6 bp + 12 bp kanan = 24 bp basa spesifik). Hitung ekspektasi kemunculan situs acak eksak pada genom 3,1·10<sup>9</sup> bp.<br><em>Penyelesaian:</em> 4<sup>24</sup> = 2,815·10<sup>14</sup> → N<sub>acak</sub> = 3,1·10<sup>9</sup> / 2,815·10<sup>14</sup> = <strong>1,10·10<sup>-5</sup> situs/genom</strong> (praktis nol).<br><em>Latihan:</em> Hitung jumlah situs acak dalam genom 3,1·10<sup>9</sup> bp untuk sepasang ZFN yang hanya memakai 3 jari per lengan (total 18 bp spesifik).</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip desain domain pengikat DNA ZFN; perbandingan detail dengan CRISPR-Cas9 dibahas di bioteknologi molekuler.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 5C menuju demarkasi struktural dengan reseptor nukleus pada Subbab 5E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>E. Batas Struktural Motif Jari Seng dibandingkan Motif Reseptor Steroid (Rujukan ke Buku 13)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan struktural antara jari seng Cys2His2/Cys4 umum dengan domain pengikat DNA reseptor nukleus pada Buku 13.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan koordinasi dua jari Cys4 (P-box dan D-box) pada reseptor nukleus terhadap jari seng TF umum serta menandai batas cakupan ke Buku 13.</p>
<h4>Poin bahasan</h4><ul><li>Reseptor nukleus (Buku 13 Bab 3) memiliki dua modul Cys<sub>4</sub> dalam satu domain globular (P-box pengenal HRE dan D-box untuk dimerisasi).</li><li>Faktor transkripsi jari seng klasik seperti Sp1 dan CTCF aktif secara konstitutif atau melalui fosforilasi/ekspresi, tidak bergantung ligan hormon steroid.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>P-box</strong> = Proximal box pada DBD reseptor nukleus; <strong>D-box</strong> = Distal box untuk dimerisasi.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Total ligan pada DBD reseptor nukleus per dimer = 16 Cys mengikat 4 Zn<sup>2+</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bandingkan kebutuhan total ion Zn<sup>2+</sup> dan residu pengkoordinasi pada 1 monomer Sp1 (3 jari Cys<sub>2</sub>His<sub>2</sub>) versus 1 dimer Reseptor Glukokortikoid (GR, masing-masing 2 modul Cys<sub>4</sub>).<br><em>Penyelesaian:</em> Sp1 monomer: <strong>3 ion Zn<sup>2+</sup></strong> (6 Cys + 6 His = 12 ligan). GR dimer: <strong>4 ion Zn<sup>2+</sup></strong> (16 Cys, 0 His).<br><em>Latihan:</em> Jika CTCF memiliki 11 jari Cys<sub>2</sub>His<sub>2</sub>, hitung jumlah ion Zn<sup>2+</sup>, residu Cys, dan residu His pengikat seng per molekul CTCF.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang mekanisme aktivasi ligan hormon steroid, kompleks Hsp90, atau farmakologi SERM/SEGRAM (dibahas lengkap di Buku 13).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka kajian motif dimerisasi bZIP dan bHLH pada Bab 6. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Domain Dimerisasi dan Pengikat DNA Leucine Zipper (bZIP) serta bHLH</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan geometri coiled-coil heptad repeat pada Leucine Zipper (bZIP), dimerisasi kombinatorial GCN4/AP-1/CREB, motif Basic Helix-Loop-Helix (bHLH) pengenal E-box, sakelar Myc-Max vs Mad-Max dan MyoD, serta regulasi fosforilasi domain basa.</p>
<details>
<summary><h3>A. Struktur Coiled-Coil Heptad Repeat pada Leucine Zipper (bZIP)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengulangan tujuh residu (a-b-c-d-e-f-g) yang menopang pembentukan ritsleting leusin dan penjepitan DNA oleh domain basa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan posisi hidrofobik (a, d) dan elektrostatik (e, g) dalam roda heliks coiled-coil bZIP serta menghitung panjang segmen ritsletingnya.</p>
<h4>Poin bahasan</h4><ul><li>Domain bZIP memiliki daerah basa kaya Arg/Lys di N-terminal dan ritsleting leusin coiled-coil di C-terminal.</li><li>Coiled-coil mengikuti ulangan heptad (abcdefg)<sub>n</sub> (~3,5 residu/putaran): Leusin di posisi <strong>d</strong>, hidrofobik di <strong>a</strong>, serta muatan di <strong>e</strong> dan <strong>g</strong>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Heptad repeat (abcdefg)</strong> = motif ulangan 7 asam amino; <strong>Kenaikan aksial superkoil</strong> = 0,148 nm/residu.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Panjang ritsleting leusin: L<sub>zip</sub> = residu · 0,148 nm; jumlah putaran heliks alfa = residu / 3,5.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Domain Leucine Zipper GCN4 memiliki 32 residu (4,5 ulangan heptad, 5 leusin pada posisi d). Hitung panjang ritsleting coiled-coil dan jumlah putaran heliks alfa-nya.<br><em>Penyelesaian:</em> Panjang = 32 · 0,148 = <strong>4,74 nm</strong>. Putaran heliks = 32 / 3,5 = <strong>9,14 putaran</strong>.<br><em>Latihan:</em> Hitung panjang segmen ritsleting leusin dengan 6 ulangan heptad penuh (42 residu).</p>
<h4>Batas Cakupan</h4><p>Fokus pada arsitektur struktural bZIP; jalur transduksi hulu c-Jun atau PKA-CREB tidak diulang dari Buku 14 dan 15.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan untuk mekanisme selektivitas pasangan heterodimer pada Subbab 6B. Rujukan: Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32 §32.2; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>B. Dimerisasi Kombinatorial bZIP: Homodimer GCN4 vs Heterodimer Fos-Jun (AP-1) dan CREB</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peran muatan komplementer pada posisi e dan g dalam mengarahkan pembentukan heterodimer obligat Fos-Jun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio kesetimbangan homodimer vs heterodimer dan jumlah kombinasi dimer unik dari himpunan subunit bZIP.</p>
<h4>Poin bahasan</h4><ul><li>GCN4 dan CREB membentuk homodimer stabil; c-Fos saling tolak pada posisi e/g (kaya Glu) sehingga hanya stabil sebagai heterodimer AP-1 (Fos-Jun).</li><li>Heterodimer Fos-Jun mengikat elemen TRE (5'-TGACTCA-3'), sedangkan homodimer CREB mengikat CRE (5'-TGACGTCA-3').</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>K<sub>dim</sub></strong> = konstanta disosiasi kesetimbangan monomer ⇌ dimer; <strong>AP-1</strong> = Activator Protein-1.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah kombinasi dimer unik dari N subunit kompatibel = N·(N + 1) / 2.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari N = 8 subunit bZIP kompatibel, hitung jumlah total dimer unik yang tercipta. Pada konsentrasi monomer setara, jika K<sub>dim,Jun-Jun</sub> = 500 nmol/L dan K<sub>dim,Fos-Jun</sub> = 5,0 nmol/L, bandingkan kestabilan [Fos-Jun] terhadap [Jun-Jun].<br><em>Penyelesaian:</em> Jumlah kombinasi = 8·9 / 2 = <strong>36 dimer unik</strong>. Rasio kestabilan [Fos-Jun] / [Jun-Jun] = 500 / 5,0 = <strong>100 kali lipat</strong> lebih menyukai heterodimer Fos-Jun.<br><em>Latihan:</em> Hitung jumlah kombinasi dimer unik bila tersedia 12 subunit bZIP kompatibel.</p>
<h4>Batas Cakupan</h4><p>Fokus pada termodinamika dimerisasi kombinatorial; aktivasi CREB oleh PKA atau JNK pada Jun dirujuk ke Buku 14 &amp; 15.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A menuju keluarga bHLH pada Subbab 6C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>C. Motif Basic Helix-Loop-Helix (bHLH) dan Pengenalan Kotak E (5'-CANNTG-3')</h3></summary>
<p><strong>Catatan:</strong> Memeriksa struktur dua heliks amfipatik yang dipisahkan loop fleksibel pada faktor transkripsi bHLH.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan arsitektur bHLH terhadap bZIP dan menghitung selisih energi bebas pengikatan pada variasi sekuens kotak E (E-box).</p>
<h4>Poin bahasan</h4><ul><li>Domain bHLH memiliki segmen basa N-terminal, Heliks 1, Loop penghubung, dan Heliks 2 (sebagian memiliki Leucine Zipper tambahan, disebut bHLH-LZ seperti Myc/Max).</li><li>Dimer bHLH mengenali sekuens konsensus palindromik 6 bp kotak E (E-box): <strong>5'-CANNTG-3'</strong>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>bHLH</strong> = Basic Helix-Loop-Helix; <strong>E-box</strong> = Enhancer box (5'-CANNTG-3').</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Selisih energi bebas: &Delta;&Delta;G&deg; = -RT·ln(K<sub>d,lemah</sub> / K<sub>d,kuat</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah protein bHLH mengikat E-box 5'-CACGTG-3' dengan K<sub>d</sub> = 4,0 nmol/L dan varian 5'-CATATG-3' dengan K<sub>d</sub> = 40 nmol/L pada 298 K (RT = 2,479 kJ/mol). Hitung &Delta;&Delta;G&deg;.<br><em>Penyelesaian:</em> &Delta;&Delta;G&deg; = -2,479·ln(40 / 4,0) = -2,479·2,3026 = <strong>-5,71 kJ/mol</strong>.<br><em>Latihan:</em> Jika konsentrasi dimer bHLH nuklear adalah 20 nmol/L, hitung okupansi pada 5'-CACGTG-3' vs 5'-CATATG-3'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur domain bHLH dan pengenalan E-box; peran onkogenik MYC dibahas mendalam di Bab 15C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 6B menuju jaringan sakelar kompetitif Myc-Max-Mad dan MyoD pada Subbab 6D. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>D. Sakelar Proliferasi-Diferensiasi bHLH: Heterodimer Myc-Max vs Mad-Max dan MyoD</h3></summary>
<p><strong>Catatan:</strong> Memeriksa persaingan protein Max untuk berpasangan dengan Myc (aktivator) atau Mad/Mxd (represor) serta inhibitor Id terhadap MyoD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pergeseran keseimbangan kompleks Myc-Max vs Mad-Max dan menjelaskan mekanisme inhibisi dominan-negatif oleh protein Id.</p>
<h4>Poin bahasan</h4><ul><li><strong>Myc-Max</strong> merekrut HAT (TRRAP/GCN5) mengaktifkan gen proliferasi, sedangkan <strong>Mad-Max</strong> merekrut korepresor Sin3A-HDAC membungkam gen yang sama.</li><li>Dalam diferensiasi otot, <strong>MyoD</strong> berpasangan dengan E12/E47, sedangkan protein <strong>Id</strong> (HLH tanpa domain basa) menyekap E12/E47 menjadi heterodimer mati.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Dominan-negatif HLH</strong> = protein HLH tanpa daerah basa (Id) yang menyekap mitra dimerisasi aktif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Alokasi mitra Max: [Myc-Max]/[Mad-Max] &approx; [Myc]/[Mad] (pada afinitas setara).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Saat proliferasi, [Myc] = 80 nmol/L dan [Mad] = 10 nmol/L; saat diferensiasi, [Myc] = 5 nmol/L dan [Mad] = 95 nmol/L. Hitung rasio [Myc-Max] : [Mad-Max] pada kedua kondisi, dan sisa E12 bebas jika 60 nmol/L E12 total disekap 1:1 oleh [Id] = 45 nmol/L.<br><em>Penyelesaian:</em> Rasio Myc-Max : Mad-Max bergeser dari <strong>8,0 : 1</strong> menjadi <strong>1 : 19 (0,053 : 1)</strong> (berbalik 152 kali lipat). Sisa E12 untuk MyoD tinggal 60 - 45 = <strong>15 nmol/L</strong> (75% terblokir).<br><em>Latihan:</em> Berapa kadar minimum Id untuk menekan E12 bebas di bawah 10% dari total 60 nmol/L?</p>
<h4>Batas Cakupan</h4><p>Fokus pada keseimbangan stoikiometrik sakelar bHLH; aspek klinis amplifikasi MYC dibahas di Bab 15C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 6C menuju regulasi fosforilasi domain basa pada Subbab 6E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7 &amp; Bab 22; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>E. Regulasi Silang Fosforilasi pada Domain Basa bZIP dan bHLH</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dampak penempelan gugus fosfat bermuatan negatif pada atau dekat daerah basa pengikat DNA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan muatan bersih daerah basa akibat fosforilasi dan memodelkan penurunan afinitas elektrostatik terhadap DNA.</p>
<h4>Poin bahasan</h4><ul><li>Daerah basa bZIP/bHLH membawa +6 hingga +10 muatan positif bersih pada pH 7,4.</li><li>Fosforilasi residu Ser/Thr di daerah basa menambah muatan -2 per fosfat, memicu tolakan elektrostatik terhadap tulang punggung fosfat DNA.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Muatan bersih (Z<sub>eff</sub>)</strong> = muatan (Arg + Lys) dikurangi (Asp + Glu + 2·fosfo-Ser/Thr).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Setiap penambahan 1 fosfat (-2 muatan) di antarmuka DNA menaikkan K<sub>d</sub> tipikal ~5-20 kali lipat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Daerah basa bZIP memiliki 9 Arg/Lys (+9) dan 1 Glu (-1) (muatan awal +8). Jika 2 residu Ser di daerah basa difosforilasi (-2 per fosfat), hitung muatan bersih baru dan perkirakan K<sub>d</sub> baru bila K<sub>d</sub> awal = 2,0 nmol/L dan tiap fosfat menaikkan K<sub>d</sub> sebesar 8 kali lipat.<br><em>Penyelesaian:</em> Muatan baru = +8 + 2·(-2) = <strong>+4</strong>. Perkiraan K<sub>d</sub> baru = 2,0 · 8<sup>2</sup> = <strong>128 nmol/L</strong>.<br><em>Latihan:</em> Jika defosforilasi oleh PP2A memulihkan K<sub>d</sub> = 2,0 nmol/L pada [TF] = 20 nmol/L, hitung kenaikan okupansi DNA.</p>
<h4>Batas Cakupan</h4><p>Fokus pada efek biofisik fosforilasi domain basa; detail aktivasi kinase hulu mengacu ke Buku 14-16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengawali pembahasan p53, NF-κB, STAT, dan faktor perintis pada Bab 7. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Kelas Faktor Transkripsi Tambahan: p53, NF-κB, STAT, dan Faktor Perintis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur tetramer p53 dan respons kerusakan DNA, aktivasi NF-κB melalui degradasi IκB, dimerisasi cepat STAT via domain SH2, mekanisme faktor perintis FoxA1/Oct4/Sox2 pada kromatin tertutup, serta integrasi sinyal membran.</p>
<details>
<summary><h3>A. Tetramerisasi p53, Pengikatan Konsensus, dan Regulasi Kerusakan DNA melalui p21</h3></summary>
<p><strong>Catatan:</strong> Memeriksa struktur domain p53 (TAD, DBD berkoordinasi Zn2+, domain tetramerisasi) dan stabilisasinya saat stres genotoksik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peningkatan konsentrasi p53 akibat penghambatan MDM2 dan okupansi tetramer p53 pada promotor p21.</p>
<h4>Poin bahasan</h4><ul><li>p53 mengikat DNA sebagai homotetramer pada dua setengah situs 10 bp (5'-RRRCWWGYYY-3').</li><li>Pada sel normal, ligase E3 MDM2 menandai p53 untuk degradasi proteasomal (t<sub>1/2</sub> ~15-20 menit).</li><li>Kinase ATM/ATR/Chk2 memfosforilasi Ser15/Ser20 p53, memutus MDM2 dan mengaktifkan transkripsi inhibitor CDK <em>p21</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>DBD p53</strong> = domain inti residu 102-292 dengan 1 ion Zn<sup>2+</sup>; <strong>TD</strong> = domain tetramerisasi residu 326-356.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konsentrasi tunak: [p53]<sub>ss</sub> = k<sub>sintesis</sub> / k<sub>deg</sub>, dengan k<sub>deg</sub> = 0,693 / t<sub>1/2</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jika laju sintesis p53 konstan pada 4,0 nmol/(L·jam) dan waktu paruh p53 meningkat dari 20 menit (normal) menjadi 180 menit (kerusakan DNA), hitung [p53]<sub>ss</sub> sebelum dan sesudah kerusakan DNA.<br><em>Penyelesaian:</em> Normal: k<sub>deg</sub> = 0,693 / 0,333 jam = 2,08 jam<sup>-1</sup> → [p53]<sub>ss</sub> = 4,0 / 2,08 = <strong>1,92 nmol/L</strong>. Rusak DNA: k<sub>deg</sub> = 0,693 / 3,0 jam = 0,231 jam<sup>-1</sup> → [p53]<sub>ss</sub> = 4,0 / 0,231 = <strong>17,3 nmol/L</strong> (naik <strong>9,0 kali lipat</strong>).<br><em>Latihan:</em> Hitung [p53]<sub>ss</sub> bila t<sub>1/2</sub> turun kembali menjadi 30 menit pasca-perbaikan DNA.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia aktivasi p53 normal; mutasi onkogenik p53 dibahas pada Bab 15A.</p>
<h4>Keterkaitan</h4><p>Menjadi titik awal kajian faktor transkripsi respons stres sebelum NF-κB pada Subbab 7B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 17 &amp; Bab 20; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>B. Famili Rel/NF-κB: Sekuestrasi Sitoplasmik oleh IκB dan Translokasi Nuklear</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kontrol lokasi subseluler dimer RelA(p65)-p50 melalui penutupan NLS oleh IκBα.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lonjakan NF-κB bebas setelah fosforilasi IκBα oleh kompleks IKK serta umpan balik negatif IκBα.</p>
<h4>Poin bahasan</h4><ul><li>Subunit Rel/NF-κB berbagi Rel Homology Domain (RHD) untuk dimerisasi, pengikatan DNA (5'-GGGRNWYYCC-3'), dan NLS.</li><li>Kompleks IKK memfosforilasi Ser32/Ser36 IκBα, memicu ubikuitinasi K48 dan degradasi proteasomal sehingga NF-κB masuk ke nukleus.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>NLS</strong> = Nuclear Localization Signal; <strong>IKK</strong> = IκB Kinase.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Fraksi NF-κB bebas bertranslokasi: f<sub>bebas</sub> = 1 - ([IκBα·NF-κB] / [NF-κB]<sub>total</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sel istirahat memiliki [NF-κB]<sub>total</sub> = 120 nmol/L dengan 95% terikat IκBα. Setelah aktivasi IKK mendegradasi IκBα hingga hanya 15% NF-κB yang masih terikat, hitung kenaikan [NF-κB] bebas.<br><em>Penyelesaian:</em> Awal: 0,05 · 120 = <strong>6,0 nmol/L</strong>. Sesudah aktivasi: 0,85 · 120 = <strong>102,0 nmol/L</strong> (lonjakan <strong>17,0 kali lipat</strong>).<br><em>Latihan:</em> Jika sintesis ulang IκBα memulihkan ikatan hingga 75% setelah 60 menit, berapa [NF-κB] bebas yang tersisa?</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme sekuestrasi IκB dan dinamika nuklear; aktivasi konstitutif NF-κB pada limfoma dibahas di Bab 15C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 7A menuju STAT pada Subbab 7C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 15 &amp; Bab 7; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

<details>
<summary><h3>C. Faktor Transkripsi STAT: Fosforilasi Tirosin, Dimerisasi SH2, dan Aktivasi Cepat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme jalur pintas JAK-STAT dari reseptor sitokin ke promotor nukleus dalam satu langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dimerisasi timbal-balik domain SH2-fosfotirosin pada STAT1/STAT3 dan menghitung konsentrasi dimer aktif.</p>
<h4>Poin bahasan</h4><ul><li>Kinase JAK memfosforilasi tirosin konservatif STAT (Tyr701 pada STAT1, Tyr705 pada STAT3).</li><li>Dua monomer STAT-pY berdimerisasi timbal-balik via SH2-pTyr, masuk ke nukleus, dan mengikat elemen GAS (5'-TTCNNNGAA-3').</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>GAS</strong> = Gamma-Activated Sequence; <strong>SOCS</strong> = Suppressor of Cytokine Signaling.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kesetimbangan dimerisasi: [M]<sup>2</sup> / [D] = K<sub>dim</sub>, dengan C<sub>T</sub> = [M] + 2[D].</li></ul>
<h4>Contoh &amp; latihan</h4><p>Setelah stimulasi IFN-γ, total STAT1 terfosforilasi C<sub>T</sub> = 40 nmol/L dengan K<sub>dim</sub> = 8,0 nmol/L. Hitung konsentrasi dimer aktif [D].<br><em>Penyelesaian:</em> Dari (40 - 2[D])<sup>2</sup> = 8[D] diperoleh [D]<sup>2</sup> - 42[D] + 400 = 0 → [D] = (42 - &radic;164)/2 = <strong>14,60 nmol/L</strong> (sisa monomer [M] = 10,80 nmol/L).<br><em>Latihan:</em> Hitung [D] jika C<sub>T</sub> = 100 nmol/L dan K<sub>dim</sub> = 10 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur dan kinetika aktivasi STAT; peran onkogenik STAT3 dibahas pada Bab 15C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 7B menuju faktor perintis pada Subbab 7D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 15; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 12 &amp; Bab 28.</p>
</details>

<details>
<summary><h3>D. Faktor Perintis (Pioneer Factors: FoxA1, Oct4, Sox2) dalam Membuka Kromatin Tertutup</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kemampuan faktor perintis mengikat DNA nukleosom tanpa remodeler ATP lebih dulu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan faktor perintis dari TF konvensional dan menghitung okupansi sekunder setelah pembukaan enhancer.</p>
<h4>Poin bahasan</h4><ul><li>Faktor perintis (FoxA1, Oct4, Sox2, GATA4) mengenali motif parsial pada DNA yang masih melilit oktamer histon.</li><li>FoxA1 menyerupai domain globular histon H1 sehingga menggantikan H1 dan merekrut SWI/SNF serta HAT/MLL untuk TF sekunder.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Faktor perintis</strong> = TF pertama yang menduduki kromatin tertutup.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Okupansi efektif TF sekunder: f<sub>eff,B</sub> = f<sub>pioneer</sub> · f<sub>B|terbuka</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada enhancer hati, situs FoxA1 memiliki K<sub>d,nuk</sub> = 25 nmol/L dan situs HNF4α yang terblokir memiliki K<sub>d,terbuka</sub> = 5,0 nmol/L setelah FoxA1 membuka kromatin (sebelumnya K<sub>d,nuk</sub> = 2.500 nmol/L). Pada [FoxA1] = 100 nmol/L dan [HNF4α] = 20 nmol/L, hitung okupansi HNF4α sebelum vs sesudah aksi FoxA1.<br><em>Penyelesaian:</em> Sebelum: 20 / 2.520 = <strong>0,79%</strong>. Sesudah: f<sub>FoxA1</sub> = 100/125 = 0,80 dan f<sub>HNF4α|terbuka</sub> = 20/25 = 0,80 → f<sub>eff</sub> = 0,80 · 0,80 = <strong>64,0%</strong> (naik 81 kali lipat).<br><em>Latihan:</em> Hitung okupansi efektif HNF4α jika [FoxA1] hanya 25 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme biokimia faktor perintis; jaringan pluripotensi Oct4/Sox2/Nanog dibahas di Bab 13C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 7C menuju integrasi sinyal membran pada Subbab 7E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4.</p>
</details>

<details>
<summary><h3>E. Integrasi Jalur Sinyal Membran ke Faktor Transkripsi Nuklear</h3></summary>
<p><strong>Catatan:</strong> Memeriksa titik konvergensi sinyal ekstraseluler (Buku 14-16) pada modifikasi pasca-translasi TF di nukleus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecuraman respons transkripsi (koefisien Hill) akibat konvergensi fosforilasi multi-situs pada TF.</p>
<h4>Poin bahasan</h4><ul><li>Jalur GPCR-PKA (Buku 14) memfosforilasi CREB Ser133; RTK-ERK (Buku 15) memfosforilasi Elk-1/AP-1; PI3K-Akt (Buku 16) menonaktifkan FOXO.</li><li>Konvergensi beberapa jalur pada TF/enhancer menghasilkan respons ultra-sensitif (n<sub>H</sub> &gt; 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Koefisien Hill (n<sub>H</sub>)</strong> = ukuran kecuraman sakelar respons terhadap sinyal.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Rasio sinyal dari 10% ke 90% aktivasi: S<sub>90</sub> / S<sub>10</sub> = 81<sup>1 / n<sub>H</sub></sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Aktivasi promotor oleh fosforilasi kooperatif Elk-1 mengikuti kurva Hill dengan EC<sub>50</sub> = 20 nmol/L dan n<sub>H</sub> = 4. Hitung S<sub>10</sub>, S<sub>90</sub>, dan rasio S<sub>90</sub>/S<sub>10</sub>, lalu bandingkan dengan n<sub>H</sub> = 1.<br><em>Penyelesaian:</em> Untuk n<sub>H</sub> = 4: S<sub>90</sub>/S<sub>10</sub> = 81<sup>1/4</sup> = <strong>3,0 kali lipat</strong> (S<sub>10</sub> = <strong>11,55 nmol/L</strong>, S<sub>90</sub> = <strong>34,64 nmol/L</strong>). Pada n<sub>H</sub> = 1, rasio mencapai <strong>81 kali lipat</strong>.<br><em>Latihan:</em> Hitung rasio S<sub>90</sub>/S<sub>10</sub> jika fosforilasi multi-situs menghasilkan n<sub>H</sub> = 2.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang detail reseptor atau enzim hulu dari Buku 14-16; hanya membahas simpul konvergensi pada TF.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka kajian domain aktivasi dan Mediator pada Bab 8. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 15 &amp; Bab 7; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Domain Aktivasi Transkripsi (TAD), Koaktivator, dan Kompleks Mediator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan klasifikasi domain aktivasi (TAD), arsitektur modular kompleks Mediator, koaktivator CBP/p300 dan p160, sinergi aktivasi dan kondensat pemisahan fase, serta uji kuantitatif reporter luciferase dan ChIP-qPCR.</p>
<details>
<summary><h3>A. Klasifikasi Domain Aktivasi: Asidik, Kaya-Glutamin, dan Kaya-Prolin</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sifat intrinsik tak terlipat (IDR) pada domain aktivasi transkripsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengklasifikasikan tiga tipe utama TAD dan menghitung penalti entropi pelipatan terinduksi saat mengikat koaktivator.</p>
<h4>Poin bahasan</h4><ul><li>Tiga kelas TAD: <strong>Asidik</strong> (Gal4, VP16, p53), <strong>Kaya-Glutamin</strong> (Sp1), dan <strong>Kaya-Prolin</strong> (CTF/NF-1).</li><li>TAD bersifat IDR saat bebas dan membentuk heliks amfipatik saat mengikat koaktivator (coupled folding and binding).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TAD</strong> = Transactivation Domain; <strong>IDR</strong> = Intrinsically Disordered Region.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>&Delta;G&deg; = RT·ln(K<sub>d</sub>) = &Delta;H&deg; - T&Delta;S&deg;.</li></ul>
<h4>Contoh &amp; latihan</h4><p>TAD VP16 mengikat subunit MED25 Mediator dengan K<sub>d</sub> = 0,50 &mu;M pada 298 K (RT = 2,479 kJ/mol) dan &Delta;H&deg; = -48,0 kJ/mol. Hitung &Delta;G&deg; dan penalti entropi (-T&Delta;S&deg;).<br><em>Penyelesaian:</em> &Delta;G&deg; = 2,479·ln(5,0·10<sup>-7</sup>) = <strong>-35,97 kJ/mol</strong>. Penalti entropi -T&Delta;S&deg; = -35,97 - (-48,0) = <strong>+12,03 kJ/mol</strong>.<br><em>Latihan:</em> Hitung &Delta;G&deg; pengikatan jika mutasi melemahkan K<sub>d</sub> menjadi 25 &mu;M.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sifat biofisik dan klasifikasi TAD; struktur rinci kompleks Mediator dibahas pada Subbab 8B.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar untuk jembatan fisik TAD menuju Pol II melalui Mediator pada Subbab 8B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>B. Struktur Modular Kompleks Mediator (Head, Middle, Tail, Kinase Module) sebagai Jembatan Enhancer-Pol II</h3></summary>
<p><strong>Catatan:</strong> Memeriksa organisasi ~30 subunit kompleks Mediator (~1,2 MDa) dalam mentransmisikan sinyal dari enhancer ke PIC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan fungsi keempat modul Mediator dan menjelaskan sakelar modul kinase CDK8/CycC.</p>
<h4>Poin bahasan</h4><ul><li>Mediator tersusun atas modul <strong>Tail</strong> (penerima TAD), <strong>Middle</strong> (penghubung konformasional), <strong>Head</strong> (pengikat Pol II &amp; TFIIH), dan <strong>Kinase Module</strong> (CDK8/CycC/MED12/MED13).</li><li>Pelepasan modul kinase diperlukan sebelum Pol II menempel penuh dan mengawali fosforilasi Ser5 CTD.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Mediator</strong> = kompleks koaktivator multi-subunit esensial (~1,2 MDa).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Massa kompleks penuh PIC + Mediator = ~1,20 MDa (Mediator) + 0,55 MDa (Pol II) + ~1,5 MDa (GTF).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Satu Mediator inti (1,20 MDa) mengikat 1 Pol II (0,55 MDa) dan 1 TFIID (1,00 MDa). Hitung massa total sub-kompleks (MDa) dan perkiraan jumlah residu asam amino (asumsi 110 Da/residu).<br><em>Penyelesaian:</em> Massa total = <strong>2,75 MDa</strong> → jumlah residu = 2,75·10<sup>6</sup> / 110 = <strong>25.000 asam amino</strong>.<br><em>Latihan:</em> Bila pelepasan modul kinase (450 kDa) terjadi dari Mediator utuh (1,65 MDa), hitung persentase pengurangan massanya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada arsitektur dan fungsi Mediator dalam inisiasi; koaktivator pengubah kromatin dibahas pada Subbab 8C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A menuju koaktivator CBP/p300 pada Subbab 8C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3.</p>
</details>

<details>
<summary><h3>C. Koaktivator CBP/p300 dan Koaktivator Keluarga p160 dalam Perakitan Enhanseosom</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peran ganda CBP/p300 sebagai perancah perekrut TF sekaligus enzim HAT pada enhancer aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan perakitan enhanseosom kooperatif dan menghitung penguatan aviditas pengikatan ganda pada CBP/p300.</p>
<h4>Poin bahasan</h4><ul><li>CBP/p300 (~300 kDa) mendepositkan tanda <strong>H3K27ac</strong> pada enhancer aktif dan menyediakan banyak domain ikat TF (KIX, TAZ1/2).</li><li>Koaktivator keluarga p160 (SRC-1/2/3) memakai motif <strong>LXXLL</strong> untuk menjembatani TF ke CBP/p300 dan CARM1.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Enhanseosom</strong> = kompleks nukleoprotein kooperatif multi-TF di enhancer; <strong>H3K27ac</strong> = tanda enhancer aktif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Penguatan aviditas: K<sub>d,efektif</sub> = K<sub>d,tunggal</sub> / faktor_aviditas.</li></ul>
<h4>Contoh &amp; latihan</h4><p>CBP/p300 mengikat satu TAD dengan K<sub>d,tunggal</sub> = 1,0 &mu;M, namun ikatan ganda pada enhanseosom memberi penguatan aviditas 200 kali lipat. Hitung K<sub>d,efektif</sub> dan &Delta;&Delta;G&deg; pada 298 K (RT = 2,479 kJ/mol).<br><em>Penyelesaian:</em> K<sub>d,efektif</sub> = 1.000 / 200 = <strong>5,0 nmol/L</strong>. &Delta;&Delta;G&deg; = -2,479·ln(200) = <strong>-13,13 kJ/mol</strong>.<br><em>Latihan:</em> Jika faktor aviditas turun menjadi 20 kali lipat, hitung K<sub>d,efektif</sub> barunya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perakitan koaktivator perancah dan CBP/p300; kinetika asetilasi HAT dibahas di Bab 10A-B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 8B menuju kondensat fase pada Subbab 8D. Rujukan: Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 5.</p>
</details>

<details>
<summary><h3>D. Sinergi Aktivasi Multi-Situs dan Model Kondensat Fase-Terpisah (Phase Separation)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembentukan kondensat transkripsi (super-enhancer) melalui interaksi multivalen lemah antar-IDR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peningkatan konsentrasi lokal mesin transkripsi di dalam kondensat sferis dan jumlah molekul Pol II di dalamnya.</p>
<h4>Poin bahasan</h4><ul><li>Super-enhancer mengikat kepadatan tinggi Mediator (MED1), BRD4, dan TF kunci penentu identitas sel.</li><li>Interaksi multivalen IDR memicu pemisahan fase cair-cair (LLPS) untuk memekatkan Pol II dan P-TEFb secara lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>LLPS</strong> = Liquid-Liquid Phase Separation; <strong>K<sub>partisi</sub></strong> = [Pol II]<sub>kondensat</sub> / [Pol II]<sub>nukleoplasma</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah molekul dalam kondensat bola diameter d: N = [Pol II]<sub>kond</sub> · (4/3)&pi;(d/2)<sup>3</sup> · N<sub>A</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jika [Pol II]<sub>nukleoplasma</sub> = 0,40 &mu;mol/L dan kondensat super-enhancer berdiameter d = 0,40 &mu;m memiliki K<sub>partisi</sub> = 25, hitung [Pol II]<sub>kondensat</sub> dan jumlah molekul Pol II di dalamnya.<br><em>Penyelesaian:</em> [Pol II]<sub>kond</sub> = 25 · 0,40 = <strong>10,0 &mu;mol/L</strong>. V = 3,35·10<sup>-17</sup> L → jumlah molekul = 10,0·10<sup>-6</sup> · 3,35·10<sup>-17</sup> · 6,022·10<sup>23</sup> = <strong>202 molekul Pol II</strong>.<br><em>Latihan:</em> Hitung jumlah molekul Pol II bila K<sub>partisi</sub> = 15.</p>
<h4>Batas Cakupan</h4><p>Fokus pada model kuantitatif LLPS transkripsi; termodinamika polimer Flory-Huggins lengkap tidak diturunkan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 8C menuju pengukuran kekuatan aktivasi pada Subbab 8E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7 &amp; Bab 3; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>E. Pengukuran Kuantitatif Kekuatan Aktivasi Transkripsi (Uji Reporter Dual-Luciferase)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa desain eksperimen fungsional untuk mengukur kekuatan TAD dan enhancer melalui uji reporter Dual-Luciferase serta mutagenesis terarah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio aktivitas Dual-Luciferase ternormalisasi dan faktor aktivasi enhancer tipe liar dibanding varian mutan situs pengikatan.</p>
<h4>Poin bahasan</h4><ul><li>Uji Dual-Luciferase menormalkan pendaran <em>Firefly</em> (didorong promotor/enhancer uji) terhadap <em>Renilla</em> (kontrol transfeksi konstitutif).</li><li>Mutagenesis terarah pada motif enhancer (misalnya kotak E atau kotak GC) memvalidasi kontribusi spesifik faktor transkripsi terhadap perekrutan Mediator/p300.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>RLU<sub>norm</sub></strong> = RLU<sub>Firefly</sub> / RLU<sub>Renilla</sub>; <strong>Fold Aktivasi</strong> = RLU<sub>norm,uji</sub> / RLU<sub>norm,kosong</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Persentase penurunan akibat mutasi situs: % Penurunan = (1 - Fold<sub>mutan</sub> / Fold<sub>WT</sub>) · 100%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Vektor kosong memberi Firefly = 12.000 RLU dan Renilla = 30.000 RLU. Enhancer tipe liar memberi Firefly = 480.000 RLU dan Renilla = 25.000 RLU, sedangkan enhancer mutan delesi situs p300 memberi Firefly = 54.000 RLU dan Renilla = 30.000 RLU. Hitung Fold Aktivasi tipe liar, mutan, dan persentase penurunannya.<br><em>Penyelesaian:</em> RLU<sub>norm,kosong</sub> = 12.000/30.000 = 0,40. RLU<sub>norm,WT</sub> = 480.000/25.000 = 19,20 → Fold<sub>WT</sub> = 19,20/0,40 = <strong>48,0 kali lipat</strong>. RLU<sub>norm,mutan</sub> = 54.000/30.000 = 1,80 → Fold<sub>mutan</sub> = 1,80/0,40 = <strong>4,5 kali lipat</strong> (turun <strong>90,6%</strong>).<br><em>Latihan:</em> Hitung Fold Aktivasi bila mutasi ganda menurunkan Firefly menjadi 15.000 RLU dengan Renilla = 25.000 RLU.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kalkulasi reporter Dual-Luciferase dan mutagenesis enhancer; perhitungan ChIP-qPCR (% Input/Fold Enrichment) serta ChIP-seq/ATAC-seq dibahas di Bab 18B.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantarkan pembahasan represi dan korepresor pada Bab 9. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Mekanisme Represi Transkripsi dan Kompleks Korepresor</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci empat mekanisme represi langsung faktor transkripsi, kompleks korepresor NCoR/SMRT dan Sin3A, kompleks ganda NuRD, represi jarak jauh Groucho/TLE dan CtBP, serta dinamika pertukaran koaktivator-korepresor.</p>
<details>
<summary><h3>A. Empat Mekanisme Represi Langsung: Kompetisi Situs, Quenching, Interaksi Pol II, dan Sekuestrasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara represor menghentikan transkripsi tanpa harus mengubah modifikasi kovalen histon terlebih dahulu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan mekanisme represi kompetitif, quenching jarak pendek, hambatan PIC, dan sekuestrasi serta menghitung tingkat penekanan.</p>
<h4>Poin bahasan</h4><ul><li>Empat mekanisme langsung: (1) kompetisi situs DNA, (2) quenching jarak pendek (&lt;100 bp), (3) blokade langsung TFIID/TFIIB/Pol II, dan (4) sekuestrasi larutan (Id, IκB).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Represi kompetitif</strong>: P<sub>A</sub> = ([A]/K<sub>A</sub>) / (1 + [A]/K<sub>A</sub> + [R]/K<sub>R</sub>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Faktor represi: F<sub>rep</sub> = 1 + ([R]/K<sub>R</sub>) / (1 + [A]/K<sub>A</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah aktivator berada pada [A]/K<sub>A</sub> = 4,0. Hitung P<sub>A</sub> awal dan nilai [R]/K<sub>R</sub> represor kompetitif yang dibutuhkan untuk menekan P<sub>A</sub> menjadi separuhnya (0,40).<br><em>Penyelesaian:</em> Awal: P<sub>A</sub> = 4,0 / 5,0 = <strong>0,80 (80%)</strong>. Target 0,40: 4,0 / (5,0 + [R]/K<sub>R</sub>) = 0,40 → [R]/K<sub>R</sub> = <strong>5,0</strong>.<br><em>Latihan:</em> Hitung P<sub>A</sub> jika [A]/K<sub>A</sub> = 2,0 dan [R]/K<sub>R</sub> = 6,0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada empat mekanisme represi non-enzimatik; represi berbasis kromatin dibahas pada Subbab 9B-D dan Bab 10-12.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemahaman kompleks korepresor perekrut HDAC pada Subbab 9B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>B. Kompleks Korepresor NCoR/SMRT dan Sin3A sebagai Perancah Rekrutmen HDAC</h3></summary>
<p><strong>Catatan:</strong> Memeriksa organisasi kompleks korepresor NCoR1/SMRT dan Sin3A yang menghubungkan TF represif ke histon deasetilase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran CoRNR box dan domain aktivasi deasetilase (DAD) pada NCoR/SMRT serta Sin3A-HDAC1/2.</p>
<h4>Poin bahasan</h4><ul><li>NCoR/SMRT menggunakan motif <strong>CoRNR box</strong> untuk mengikat TF represor dan mengaktifkan <strong>HDAC3</strong> melalui domain <strong>DAD</strong>.</li><li>Kompleks Sin3A/Sin3B bertindak sebagai perancah yang merekrut <strong>HDAC1 dan HDAC2</strong> (misal via Mad-Max atau MeCP2).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>DAD</strong> = Deacetylase Activation Domain pada NCoR/SMRT; <strong>CoRNR box</strong> = motif heliks amfipatik korepresor.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Laju deasetilasi domain: t = N<sub>asetil</sub> / (N<sub>enzim</sub> · k<sub>cat</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jika HDAC3 bebas memiliki k<sub>cat</sub> = 0,040 detik<sup>-1</sup> dan HDAC3-DAD-NCoR memiliki k<sub>cat</sub> = 6,0 detik<sup>-1</sup>, bandingkan waktu mendeasetilasi 300 gugus asetil-lisin oleh 2 molekul HDAC3 terikat NCoR versus 2 molekul HDAC3 bebas.<br><em>Penyelesaian:</em> Terikat NCoR: 300 / (2·6,0) = <strong>25,0 detik</strong>. Bebas: 300 / (2·0,040) = <strong>3.750 detik (62,5 menit)</strong>.<br><em>Latihan:</em> Hitung jumlah asetil-lisin yang dideasetilasi oleh 1 kompleks Sin3A-HDAC1/2 (2 situs aktif, masing-masing k<sub>cat</sub> = 4,5 detik<sup>-1</sup>) dalam 30 detik.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perancah NCoR/SMRT dan Sin3A; mekanisme reseptor nukleus tak berligan hanya dirujuk singkat ke Buku 13.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 9A menuju kompleks ganda NuRD pada Subbab 9C. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 5; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>C. Korepresor NuRD (Nucleosome Remodeling and Deacetylase) dan Penutupan Kromatin Ganda</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kompleks ganda NuRD yang menggabungkan deasetilasi histon (HDAC1/2) dan remodeling nukleosom bergantung ATP (CHD4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kopling antara deasetilasi ekor histon dengan pergeseran nukleosom untuk menutup kembali daerah bebas-nukleosom (NFR).</p>
<h4>Poin bahasan</h4><ul><li>NuRD (~1 MDa) memadukan ATPase <strong>CHD4 (Mi-2&beta;)</strong>, deasetilase <strong>HDAC1/2</strong>, pembaca metil-DNA <strong>MBD2/3</strong>, serta MTA1/2/3.</li><li>Deasetilasi memulihkan muatan positif ekor histon agar menempel erat pada DNA, lalu CHD4 menggeser nukleosom menutupi TSS.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>NuRD</strong> = Nucleosome Remodeling and Deacetylase; <strong>CHD4</strong> = ATPase remodeler.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kebutuhan ATP penutupan: N<sub>ATP</sub> = jarak_total / efisiensi_bp_per_ATP.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Untuk menutup NFR 150 bp, NuRD menggeser 2 nukleosom masing-masing 50 bp (efisiensi 1,25 bp/ATP) dan mendeasetilasi 16 lisin per nukleosom. Hitung kebutuhan ATP dan total asetat yang dilepaskan.<br><em>Penyelesaian:</em> Jarak total = 100 bp → kebutuhan ATP = 100 / 1,25 = <strong>80 ATP</strong>. Total asetat dilepaskan = 2 · 16 = <strong>32 molekul asetat</strong>.<br><em>Latihan:</em> Bila mutasi CHD4 menurunkan efisiensi menjadi 0,5 bp/ATP, hitung kebutuhan ATP baru untuk pergeseran 100 bp.</p>
<h4>Batas Cakupan</h4><p>Fokus pada arsitektur ganda NuRD; pembaca metilasi MBD/MeCP2 dibahas lebih lanjut pada Bab 11D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 9B menuju represi jarak jauh oleh Groucho/TLE pada Subbab 9D. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4 &amp; Bab 5; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4.</p>
</details>

<details>
<summary><h3>D. Represi Jarak Jauh oleh Kompleks Groucho/TLE dan CtBP</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme penyebaran polimerisasi korepresor di sepanjang serat kromatin untuk membungkam domain multi-kilobasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan korepresor jarak jauh Groucho/TLE dari sensor redoks CtBP (NADH/NAD+) dalam pembungkaman gen.</p>
<h4>Poin bahasan</h4><ul><li><strong>Groucho/TLE</strong> direkrut oleh motif WRPW/eh1 dan berpolimerisasi di sepanjang histon terdeasetilasi hingga beberapa kilobasa.</li><li><strong>CtBP1/2</strong> mengikat motif PXDLS dan diaktifkan oleh rasio <strong>NADH/NAD<sup>+</sup></strong> tinggi (hipoksia/glikolisis tinggi).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Represi jarak jauh</strong> = mampu membungkam promotor dari jarak &gt;1 kb atau mematikan seluruh enhancer.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jangkauan domain terbungkam: L<sub>kb</sub> = N<sub>nuk</sub> · NRL / 1.000.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Polimerisasi TLE1 menyebar sejauh 15 nukleosom dengan NRL = 195 bp. Hitung panjang domain yang dibungkam. Jika CtBP memiliki K<sub>d,NADH</sub> = 100 nmol/L dan K<sub>d,NAD+</sub> = 100 &mu;mol/L, hitung selektivitasnya terhadap NADH.<br><em>Penyelesaian:</em> Panjang domain = 15 · 195 = <strong>2.925 bp (2,93 kb)</strong>. Selektivitas NADH vs NAD<sup>+</sup> = 100.000 / 100 = <strong>1.000 kali lebih kuat</strong>.<br><em>Latihan:</em> Hitung fraksi CtBP terikat NADH jika [NADH] bebas naik dari 50 nmol/L ke 400 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia Groucho/TLE dan CtBP; jalur pensinyalan Wnt/&beta;-katenin hulu tidak dirinci.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 9C menuju keseimbangan pertukaran koaktivator-korepresor pada Subbab 9E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>E. Keseimbangan Dinamis Pertukaran Koaktivator-Korepresor pada Promotor Target</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pergeseran cepat dari kondisi tertekan (korepresor-HDAC) ke kondisi aktif (koaktivator-HAT) melalui ubikuitinasi-proteasom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ambang rasio koaktivator terhadap korepresor yang membalik status transkripsi promotor target.</p>
<h4>Poin bahasan</h4><ul><li>Kompleks TBL1/TBLR1 di dalam NCoR bertindak sebagai adaptor ubikuitin E3 untuk membersihkan korepresor via proteasom 26S saat sinyal aktivasi tiba.</li><li>Setelah korepresor tersingkir, koaktivator CBP/p300 dan Mediator menempati situs ikat pada TF.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Sakelar pertukaran</strong> = pergantian kompleks korepresor (K<sub>R</sub>) dengan koaktivator (K<sub>A</sub>) pada TF yang sama.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Fraksi promotor aktif: f<sub>aktif</sub> = ([A]/K<sub>A</sub>) / (1 + [A]/K<sub>A</sub> + [R]/K<sub>R</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada promotor target, NCoR hadir pada [R]/K<sub>R</sub> = 8,0 dan CBP awal [A]/K<sub>A</sub> = 0,80. Setelah degradasi 75% NCoR ([R]/K<sub>R</sub> = 2,0) dan rekrutmen CBP ([A]/K<sub>A</sub> = 6,0), hitung f<sub>aktif</sub> sebelum dan sesudah pertukaran.<br><em>Penyelesaian:</em> Sebelum: 0,80 / 9,80 = <strong>8,2%</strong>. Sesudah: 6,0 / 9,0 = <strong>66,7%</strong> (naik 8,2 kali lipat).<br><em>Latihan:</em> Berapa nilai [A]/K<sub>A</sub> agar f<sub>aktif</sub> = 0,80 jika [R]/K<sub>R</sub> tersisa = 1,0?</p>
<h4>Batas Cakupan</h4><p>Fokus pada dinamika pertukaran kofaktor pada TF umum; pertukaran khusus heliks 12 reseptor steroid tidak diulang dari Buku 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengawali kajian enzim asetilasi dan deasetilasi histon pada Bab 10. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Biokimia Asetilasi Histon: Histon Asetiltransferase (HAT) dan Deasetilase (HDAC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kimia reaksi asetilasi lisin dengan Asetil-KoA, klasifikasi enzim HAT, klasifikasi HDAC kelas I-IV termasuk Sirtuin bergantung NAD+, pembaca bromodomain BRD4, serta integrasi metabolik Asetil-KoA dan NAD+/NADH.</p>
<details>
<summary><h3>A. Kimia Reaksi Asetilasi Lisin Ekor Histon: Netralisasi Muatan +1 dan Penggunaan Asetil-KoA</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme nukleofilik transfer gugus asetil ke gugus epsilon-amino residu lisin ekor histon N-terminal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan muatan elektrostatik oktamer histon akibat asetilasi multi-situs dan konsumsi Asetil-KoA.</p>
<h4>Poin bahasan</h4><ul><li>Pada pH 7,4, lisin ekor histon bermuatan +1 mengikat kuat fosfat DNA (-1).</li><li>HAT memindahkan gugus asetil dari <strong>Asetil-KoA</strong> ke &epsilon;-amino lisin membentuk amida netral (muatan 0) + KoA-SH, melonggarkan kromatin.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>KAT / HAT</strong> = Histone/Lysine Acetyltransferase; <strong>&Delta;Z</strong> = -1 per situs lisin terasetilasi.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Lisin-NH<sub>3</sub><sup>+</sup> + Asetil-KoA → Lisin-NH-COCH<sub>3</sub> + KoA-SH + H<sup>+</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Satu oktamer histon memiliki ~28 residu lisin ekor N-terminal (muatan ekor +28). Jika HAT mengasetilasi 12 residu lisin per nukleosom, hitung penurunan persentase muatan lisin ekor dan konsumsi Asetil-KoA untuk 50 nukleosom.<br><em>Penyelesaian:</em> Muatan lisin ekor turun dari +28 menjadi +16 (penurunan 12/28 = <strong>42,9%</strong>). Konsumsi Asetil-KoA = 50 · 12 = <strong>600 molekul</strong>.<br><em>Latihan:</em> Hitung perubahan muatan positif pada domain 20 nukleosom bila setiap nukleosom mengalami deasetilasi 8 situs lisin.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kimia reaksi dan efek elektrostatik asetilasi lisin; metilasi lisin dibahas pada Bab 12A.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pengelompokan enzim HAT pada Subbab 10B. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 24 &amp; Bab 28 §28.3; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3.</p>
</details>

<details>
<summary><h3>B. Klasifikasi HAT (GNAT/GCN5, MYST, p300/CBP) dan Kinetika Transfer Gugus Asetil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa tiga keluarga utama HAT nuklear beserta perbedaan mekanisme katalitik dan spesifisitas residunya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan mekanisme katalitik antar-keluarga HAT dan menghitung laju asetilasi terhadap fluktuasi Asetil-KoA.</p>
<h4>Poin bahasan</h4><ul><li><strong>GNAT</strong> (GCN5, PCAF): H3K9/H3K14 (mekanisme terner terurut); <strong>MYST</strong> (TIP60, MOF): ekor H4 (ping-pong atau terner); <strong>p300/CBP</strong>: H3K27ac/H3K18ac (Theorell-Chance).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>K<sub>M,AcCoA</sub></strong> = konstanta Michaelis HAT terhadap Asetil-KoA (~1-10 &mu;mol/L).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>v = V<sub>maks</sub> · [Asetil-KoA] / (K<sub>M,AcCoA</sub> + [Asetil-KoA]).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Enzim p300 memiliki K<sub>M,AcCoA</sub> = 5,0 &mu;mol/L dan V<sub>maks</sub> = 120 nmol/(menit·mg). Bandingkan laju asetilasi saat [Asetil-KoA]<sub>nuk</sub> = 20 &mu;mol/L versus 2,0 &mu;mol/L.<br><em>Penyelesaian:</em> Pada 20 &mu;mol/L: v = 120 · 20/25 = <strong>96,0 nmol/(menit·mg)</strong>. Pada 2,0 &mu;mol/L: v = 120 · 2/7 = <strong>34,3 nmol/(menit·mg)</strong> (turun 64,3%).<br><em>Latihan:</em> Hitung rasio [Asetil-KoA] untuk menaikkan laju dari 50% V<sub>maks</sub> menjadi 90% V<sub>maks</sub>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada HAT nuklear (Tipe A); HAT sitoplasmik (Tipe B seperti HAT1) disinggung singkat saja.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 10A menuju HDAC pada Subbab 10C. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32 §32.3.</p>
</details>

<details>
<summary><h3>C. Klasifikasi HDAC: Kelas I, II, IV (Bergantung Zn²⁺) vs Kelas III Sirtuin (Bergantung NAD⁺)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme hidrolisis asetil-lisin oleh dua kelompok besar enzim histon deasetilase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan produk dan stoikiometri HDAC bergantung Zn²⁺ dengan Sirtuin bergantung NAD⁺.</p>
<h4>Poin bahasan</h4><ul><li><strong>Kelas I, II, IV</strong> memakai ion <strong>Zn<sup>2+</sup></strong> untuk menghidrolisis asetil-lisin menjadi <strong>asetat</strong> bebas.</li><li><strong>Kelas III (Sirtuin: SIRT1-7)</strong> mengkonsumsi 1 <strong>NAD<sup>+</sup></strong> menghasilkan <strong>2'-O-asetil-ADP-ribosa</strong> + <strong>nikotinamida</strong>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>OAADPR</strong> = O-asetil-ADP-ribosa; <strong>NAM</strong> = nikotinamida (inhibitor umpan balik Sirtuin).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Sirtuin: Lisin-NH-COCH<sub>3</sub> + NAD<sup>+</sup> + H<sub>2</sub>O → Lisin-NH<sub>3</sub><sup>+</sup> + NAM + 2'-OAADPR.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada deasetilasi 500 residu asetil-lisin, bandingkan konsumsi NAD<sup>+</sup> oleh HDAC1 vs SIRT1, dan hitung kenaikan v/V<sub>maks</sub> SIRT1 (K<sub>M,NAD+</sub> = 150 &mu;M) bila [NAD<sup>+</sup>] naik dari 150 &mu;M ke 450 &mu;M.<br><em>Penyelesaian:</em> HDAC1 memakai <strong>0 NAD<sup>+</sup></strong>; SIRT1 mengonsumsi <strong>500 NAD<sup>+</sup></strong>. Kinetika SIRT1: v/V<sub>maks</sub> naik dari 150/300 = 0,50 menjadi 450/600 = 0,75 (kenaikan relatif <strong>50%</strong>).<br><em>Latihan:</em> Hitung rasio v/V<sub>maks</sub> SIRT1 jika [NAD<sup>+</sup>] = 300 &mu;mol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia dan stoikiometri HDAC; farmakologi inhibitor HDAC klinis dibahas di Bab 17B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 10B menuju bromodomain pada Subbab 10D. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3.</p>
</details>

<details>
<summary><h3>D. Pembaca Asetil-Lisin (Domain Bromodomain BRD4) dan Rekrutmen P-TEFb</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengenalan tanda asetil-lisin oleh domain bromodomain untuk mengaktifkan elongasi transkripsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kantong hidrofobik bromodomain serta penguatan aviditas tandem BD1-BD2 pada BRD4 dalam merekrut P-TEFb.</p>
<h4>Poin bahasan</h4><ul><li>Bromodomain (~110 aa) memakai residu <strong>Asn lestari</strong> untuk mengikat oksigen karbonil asetil-lisin.</li><li>Protein BET seperti <strong>BRD4</strong> memakai dua bromodomain tandem (BD1, BD2) untuk mengikat H4 hiperasetilasi dan merekrut P-TEFb.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Domain BET</strong> = Bromodomain and Extra-Terminal domain (BRD2/3/4/T).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Aviditas dwivalent: K<sub>d,tandem</sub> &approx; K<sub>d,1</sub> · K<sub>d,2</sub> / c<sub>eff</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Satu bromodomain BRD4 memiliki K<sub>d</sub> = 60 &mu;M. Jika BD1 dan BD2 mengikat bersamaan dengan c<sub>eff</sub> = 3,0 mM (3.000 &mu;M), perkirakan K<sub>d,tandem</sub> dan faktor penguatan afinitasnya.<br><em>Penyelesaian:</em> K<sub>d,tandem</sub> &approx; (60 · 60) / 3.000 = <strong>1,20 &mu;M</strong> (naik <strong>50 kali lipat</strong>).<br><em>Latihan:</em> Hitung K<sub>d,tandem</sub> jika K<sub>d,1</sub> = K<sub>d,2</sub> = 30 &mu;M dan c<sub>eff</sub> = 1,5 mM.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme pembacaan asetil-lisin oleh BRD4; inhibitor kompetitif JQ1 dibahas di Bab 17C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan asetilasi histon dengan pelepasan jeda Pol II (Bab 3D) dan metabolisme pada Subbab 10E. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3 &amp; Bab 5; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4.</p>
</details>

<details>
<summary><h3>E. Integrasi Metabolisme Seluler (Asetil-KoA dan Rasio NAD⁺/NADH) dengan Asetilasi Histon</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bagaimana ACLY dan ACSS2 di nukleus menghubungkan status nutrien sel dengan kesetimbangan HAT vs HDAC/Sirtuin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi asetilasi tunak kromatin dari laju fluks HAT dan HDAC pada kondisi kaya glukosa vs kelaparan.</p>
<h4>Poin bahasan</h4><ul><li><strong>ACLY</strong> memecah sitrat ekspor mitokondria menjadi Asetil-KoA nuklear; <strong>ACSS2</strong> mendaur ulang asetat bebas menjadi Asetil-KoA.</li><li>Kaya glukosa → Asetil-KoA naik → HAT unggul; puasa → NAD<sup>+</sup>/NADH naik → Sirtuin aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ACLY</strong> = ATP-Citrate Lyase; <strong>ACSS2</strong> = Acyl-CoA Synthetase Short-Chain 2.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Fraksi asetilasi tunak: f<sub>ac</sub> = k<sub>HAT</sub> / (k<sub>HAT</sub> + k<sub>HDAC</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Saat kaya glukosa, k<sub>HAT</sub> = 0,60 menit<sup>-1</sup> dan k<sub>HDAC</sub> = 0,20 menit<sup>-1</sup>; saat defisiensi glukosa, k<sub>HAT</sub> = 0,15 menit<sup>-1</sup> dan k<sub>HDAC,total</sub> = 0,45 menit<sup>-1</sup>. Hitung f<sub>ac</sub> pada kedua kondisi.<br><em>Penyelesaian:</em> Kaya glukosa: 0,60 / 0,80 = <strong>75%</strong>. Defisiensi glukosa: 0,15 / 0,60 = <strong>25%</strong> (turun 3 kali lipat).<br><em>Latihan:</em> Berapa nilai k<sub>HAT</sub> yang dibutuhkan agar f<sub>ac</sub> = 0,60 jika k<sub>HDAC,total</sub> = 0,30 menit<sup>-1</sup>?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kopling metabolisme-epigenom nuklear; siklus asam sitrat lengkap tidak diulang.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka kajian metilasi DNA pada Bab 11. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 18.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Biokimia Metilasi DNA: DNMT, Pulau CpG, dan Demetilasi Aktif TET</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci kimia metilasi sitosin-C5 oleh DNMT dengan donor SAM, perbedaan pemeliharaan DNMT1 vs de novo DNMT3A/3B, paradoks pulau CpG promotor, pembaca metil-CpG MeCP2/MBD, serta jalur demetilasi aktif TET-TDG.</p>
<details>
<summary><h3>A. Reaksi Transfer Metil oleh DNMT Menggunakan SAM (S-Adenosilmetionin) pada Sitosin-C5</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme katalitik base flipping dan transfer metil dari SAM ke karbon C5 sitosin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pembentukan 5-metilsitosin (5mC) dan menghitung inhibisi kompetitif DNMT oleh SAH.</p>
<h4>Poin bahasan</h4><ul><li>DNMT membalikkan sitosin keluar heliks (<em>base flipping</em>), menyerang C6 via sistein katalitik, lalu memindahkan metil dari <strong>SAM</strong> ke C5 membentuk <strong>5mC</strong> dan <strong>SAH</strong>.</li><li>Rasio <strong>SAM/SAH</strong> mengendalikan potensi metilasi karena SAH menghambat kompetitif DNMT.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>5mC</strong> = 5-metilsitosin; <strong>SAM</strong> = S-adenosilmetionin; <strong>SAH</strong> = S-adenosilhomosistein.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>v / V<sub>maks</sub> = [SAM] / ([SAM] + K<sub>M</sub>·(1 + [SAH]/K<sub>i</sub>)).</li></ul>
<h4>Contoh &amp; latihan</h4><p>DNMT3A memiliki K<sub>M,SAM</sub> = 2,0 &mu;M dan K<sub>i,SAH</sub> = 0,50 &mu;M. Bandingkan v/V<sub>maks</sub> pada sel sehat ([SAM] = 40 &mu;M, [SAH] = 2,0 &mu;M) versus stres ([SAM] = 10 &mu;M, [SAH] = 10 &mu;M).<br><em>Penyelesaian:</em> Sehat: K<sub>M,app</sub> = 2,0·5 = 10 &mu;M → v/V<sub>maks</sub> = 40/50 = <strong>80,0%</strong>. Stres: K<sub>M,app</sub> = 2,0·21 = 42 &mu;M → v/V<sub>maks</sub> = 10/52 = <strong>19,2%</strong> (turun 4,16 kali lipat).<br><em>Latihan:</em> Hitung v/V<sub>maks</sub> jika [SAM] = 20 &mu;M dan [SAH] = 1,0 &mu;M.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kimia enzim DNMT dan sensitivitas SAM/SAH; jalur folat-metionin lengkap tidak dirinci.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pewarisan pola metilasi saat replikasi pada Subbab 11B. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 6.</p>
</details>

<details>
<summary><h3>B. Metilasi Pemeliharaan (DNMT1/UHRF1) pada DNA Hemimetilasi vs Metilasi De Novo (DNMT3A/3B)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembagian kerja antara penyalinan pola metilasi pasca-replikasi (DNMT1) dengan penulisan pola baru (DNMT3A/3B).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung retensi metilasi CpG lintas generasi sel berdasarkan efisiensi pemeliharaan DNMT1/UHRF1.</p>
<h4>Poin bahasan</h4><ul><li>Pasca-replikasi menghasilkan CpG <strong>hemimetilasi</strong>; <strong>UHRF1</strong> mengenalinya dan merekrut <strong>DNMT1</strong> untuk menyalin metilasi ke untai baru.</li><li><strong>DNMT3A/3B</strong> (dengan kofaktor DNMT3L) menulis pola metilasi baru (<em>de novo</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>E<sub>m</sub></strong> = efisiensi pemeliharaan DNMT1 per pembelahan sel (~0,95-0,99).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Retensi metilasi setelah g pembelahan sel: M(g) = M<sub>0</sub> · (E<sub>m</sub>)<sup>g</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Lokus dengan M<sub>0</sub> = 90% dan E<sub>m</sub> = 0,98 mengalami 10 kali pembelahan sel. Hitung retensi metilasi tersisa dan bandingkan jika UHRF1 hilang (E<sub>m</sub> = 0,50).<br><em>Penyelesaian:</em> E<sub>m</sub> = 0,98: 90% · 0,98<sup>10</sup> = <strong>73,5%</strong>. E<sub>m</sub> = 0,50: 90% / 1.024 = <strong>0,088%</strong>.<br><em>Latihan:</em> Hitung M(5) jika E<sub>m</sub> = 0,96 dan M<sub>0</sub> = 80%.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme molekuler DNMT1/UHRF1 dan DNMT3A/3B; aplikasi kanker dibahas di Bab 16A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 11A menuju distribusi pulau CpG pada Subbab 11C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 6.</p>
</details>

<details>
<summary><h3>C. Pulau CpG pada Promotor Rumah Tangga vs Hipermetilasi Pembungkaman Gen</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perlindungan pulau CpG promotor terhadap metilasi di tengah genom mamalia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung konten GC dan rasio CpG Obs/Exp untuk mengklasifikasikan pulau CpG menurut kriteria Gardiner-Frommer.</p>
<h4>Poin bahasan</h4><ul><li>Sekitar 60-70% promotor manusia berada di <strong>Pulau CpG</strong> yang dijaga bebas metilasi oleh H3K4me3 dan CFP1.</li><li>Hipermetilasi pulau CpG promotor memicu pembungkaman gen jangka panjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Rasio CpG Obs/Exp</strong> = (Jumlah_CpG · Panjang_bp) / (Jumlah_C · Jumlah_G).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat Pulau CpG: panjang &ge; 200 bp, GC &ge; 50%, dan Obs/Exp CpG &ge; 0,60.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Segmen promotor sepanjang 500 bp mengandung 150 C, 160 G, dan 58 CpG. Hitung GC% dan rasio Obs/Exp-nya.<br><em>Penyelesaian:</em> GC% = 310 / 500 = <strong>62,0%</strong>. Ekspektasi CpG = (150·160)/500 = 48,0. Obs/Exp = 58 / 48,0 = <strong>1,208</strong> (memenuhi syarat Pulau CpG).<br><em>Latihan:</em> Hitung GC% dan Obs/Exp untuk segmen 400 bp dengan 80 C, 80 G, dan 4 CpG.</p>
<h4>Batas Cakupan</h4><p>Fokus pada definisi biokimia dan perlindungan pulau CpG; aplikasi hipermetilasi kanker dibahas di Bab 16A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 11B menuju pembacaan 5mC pada Subbab 11D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7 &amp; Bab 4; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 6.</p>
</details>

<details>
<summary><h3>D. Pembaca Metil-CpG (MeCP2, MBD) dan Represi Sinergis dengan HDAC</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bagaimana protein berdomain MBD menerjemahkan metilasi DNA menjadi pemadatan kromatin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung selektivitas pengikatan MeCP2 terhadap mCpG vs CpG dan perannya merekrut Sin3A-HDAC.</p>
<h4>Poin bahasan</h4><ul><li><strong>MeCP2</strong> mengenali mCpG simetris lewat MBD dan merekrut kompleks Sin3A-HDAC1/2 serta NCoR/SMRT lewat domain TRD.</li><li>Metilasi juga menghalangi langsung pengikatan TF sensitif-metilasi seperti CTCF dan Myc.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>MBD</strong> = Methyl-CpG-Binding Domain; <strong>TRD</strong> = Transcriptional Repression Domain.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Okupansi = [MeCP2] / (K<sub>d</sub> + [MeCP2]).</li></ul>
<h4>Contoh &amp; latihan</h4><p>MBD MeCP2 mengikat mCpG dengan K<sub>d,mCpG</sub> = 15 nmol/L dan CpG polos dengan K<sub>d,CpG</sub> = 750 nmol/L pada 298 K (RT = 2,479 kJ/mol). Hitung &Delta;&Delta;G&deg; dan okupansi pada [MeCP2] = 30 nmol/L.<br><em>Penyelesaian:</em> Selektivitas = 50 kali → &Delta;&Delta;G&deg; = -2,479·ln(50) = <strong>-9,70 kJ/mol</strong>. Okupansi mCpG = 30/45 = <strong>66,7%</strong> vs CpG polos = 30/780 = <strong>3,85%</strong>.<br><em>Latihan:</em> Hitung okupansi mCpG jika mutasi menaikkan K<sub>d,mCpG</sub> menjadi 300 nmol/L pada [MeCP2] = 30 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia pembaca MeCP2/MBD; patologi Sindrom Rett dibahas di Bab 16D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 11C menuju penghapusan metilasi DNA pada Subbab 11E. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 6; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>E. Demetilasi Pasif vs Demetilasi Aktif Berbasis Oksigenase TET (5mC → 5hmC → 5fC → 5caC + TDG)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kaskade oksidasi bertahap 5-metilsitosin oleh enzim TET dan pemotongan basa oleh TDG-BER.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung stoikiometri kofaktor oksidasi TET (O₂, α-KG) hingga pemulihan sitosin polos melalui jalur BER.</p>
<h4>Poin bahasan</h4><ul><li><strong>TET1/2/3</strong> (bergantung Fe<sup>2+</sup>, &alpha;-ketoglutarat, O<sub>2</sub>) mengoksidasi 5mC bertahap menjadi <strong>5hmC → 5fC → 5caC</strong>.</li><li>Glikosilase <strong>TDG</strong> memotong 5fC/5caC dan jalur <strong>BER</strong> memulihkan sitosin tak termetilasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TET</strong> = Ten-Eleven Translocation dioxygenase; <strong>TDG</strong> = Thymine DNA Glycosylase.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Demetilasi aktif penuh per 5mC = 3 siklus oksidasi TET (3 O<sub>2</sub> + 3 &alpha;-KG) + 1 pemotongan TDG-BER.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Untuk menghapus secara aktif 40 gugus 5mC melalui jalur penuh 5mC → 5caC + TDG-BER, hitung jumlah molekul O<sub>2</sub>, &alpha;-ketoglutarat, dan CO<sub>2</sub> yang terlibat.<br><em>Penyelesaian:</em> 40 situs · 3 siklus oksidasi = <strong>120 molekul O<sub>2</sub></strong> dan <strong>120 molekul &alpha;-ketoglutarat</strong>, melepaskan <strong>120 molekul suksinat</strong> dan <strong>120 molekul CO<sub>2</sub></strong>.<br><em>Latihan:</em> Hitung kebutuhan O<sub>2</sub> bila oksidasi berhenti pada tahap 5hmC untuk 100 situs 5mC.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia jalur TET-TDG; inhibisi TET oleh onkometabolit 2-HG dibahas di Bab 16B.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka pembahasan metilasi histon pada Bab 12. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 6; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Metilasi Histon, Kode Histon, dan Memori Epigenetik Polycomb-Trithorax</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan biokimia metilasi lisin dan arginin histon, dua kelas demetilase histon (LSD1 dan JmjC), pembaca kode histon (chromodomain/PHD), memori seluler Polycomb-Trithorax, serta batas ringkas domain bivalen menuju Bidang 06 Biologi.</p>
<details>
<summary><h3>A. Biokimia Metilasi Lisin (KMT/SET) dan Arginin (PRMT): Status Mono-, Di-, dan Trimetilasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa transfer gugus metil dari SAM ke lisin (me1/me2/me3) dan arginin (MMA/ADMA/SDMA) tanpa mengubah muatan +1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan SAM untuk mencapai status me1/me2/me3 pada domain nukleosom dan menjelaskan perbedaan efeknya dengan asetilasi.</p>
<h4>Poin bahasan</h4><ul><li>Metilasi mempertahankan muatan +1 lisin/arginin, namun mengubah ukuran sterik dan hidrofobisitas untuk dikenali pembaca spesifik.</li><li>KMT berdomain SET (serta DOT1L) memetilasi lisin; PRMT memetilasi arginin menjadi MMA, ADMA, atau SDMA.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>KMT</strong> = Lysine Methyltransferase; <strong>PRMT</strong> = Protein Arginine Methyltransferase.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konsumsi SAM: me1 = 1 SAM, me2 = 2 SAM, me3 = 3 SAM per residu.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kompleks MLL1 memetilasi 20 nukleosom (40 ekor H3) dari H3K4me0 menjadi H3K4me3 penuh. Hitung total molekul SAM yang dikonsumsi dan SAH yang dihasilkan.<br><em>Penyelesaian:</em> 40 ekor H3 · 3 metil = <strong>120 molekul SAM</strong> dikonsumsi dan menghasilkan <strong>120 molekul SAH</strong>.<br><em>Latihan:</em> Hitung jumlah SAM untuk mengubah 30 ekor H3 dari H3K27me1 menjadi H3K27me3 oleh PRC2.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kimia KMT dan PRMT; regulasi spesifik H3K4me3 vs H3K27me3 dibahas pada Subbab 12C-D.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami demetilase histon pada Subbab 12B. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4.</p>
</details>

<details>
<summary><h3>B. Demetilase Histon: LSD1 (Bergantung FAD) vs Keluarga Jumonji C (Bergantung Fe²⁺/α-Ketoglutarat)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme oksidatif dua keluarga demetilase lisin (KDM) dan alasan kimia mengapa LSD1 tidak dapat memotong status trimetil (me3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kebutuhan kofaktor serta produk sampingan antara LSD1 (FAD) dan domain JmjC (Fe²⁺/α-KG).</p>
<h4>Poin bahasan</h4><ul><li><strong>LSD1 (KDM1A)</strong> memakai <strong>FAD</strong> membentuk perantara iminium (memerlukan pasangan elektron bebas N → hanya bisa me2/me1, tidak bisa me3).</li><li><strong>Keluarga JmjC</strong> memakai <strong>Fe<sup>2+</sup>, &alpha;-KG, dan O<sub>2</sub></strong> sehingga mampu menghapus me3, me2, maupun me1.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>KDM</strong> = Lysine Demethylase; kedua kelas melepaskan formaldehida (CH<sub>2</sub>O) sebagai produk sampingan.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Demetilasi me3 → me0 murni JmjC = 3 O<sub>2</sub> + 3 &alpha;-KG; hibrida JmjC (me3→me2) + LSD1 (me2→me0) = 3 O<sub>2</sub> + 1 &alpha;-KG.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Untuk menghapus 10 ekor H3K4me3 menjadi H3K4me0, bandingkan kebutuhan O<sub>2</sub> dan &alpha;-KG antara jalur penuh KDM5 (JmjC) dengan jalur hibrida KDM5 (me3→me2) + LSD1 (me2→me0).<br><em>Penyelesaian:</em> Total CH<sub>2</sub>O = <strong>30 molekul</strong>. KDM5 penuh: <strong>30 O<sub>2</sub> dan 30 &alpha;-KG</strong>. Hibrida: <strong>30 O<sub>2</sub> dan hanya 10 &alpha;-KG</strong>.<br><em>Latihan:</em> Jelaskan mengapa LSD1 gagal bereaksi pada peptida H3K9me3 murni.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kimia KDM; penghambatan JmjC oleh 2-hidroksiglutarat dibahas di Bab 16B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 12A menuju pembaca kode histon pada Subbab 12C. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28 §28.3.</p>
</details>

<details>
<summary><h3>C. Tanda Aktivasi (H3K4me3, H3K36me3) vs Tanda Represi (H3K9me3, H3K27me3) dan Pembaca Chromodomain/PHD</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peta fungsional tanda metilasi lisin utama serta sangkar aromatik pembaca (kation-π) pada domain Chromo dan PHD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan empat tanda metilasi histon kanonik dengan pembacanya dan menghitung selisih energi bebas pengenalan metilasi.</p>
<h4>Poin bahasan</h4><ul><li><strong>H3K4me3</strong> dikenali jari <strong>PHD</strong> (TAF3, BPTF); <strong>H3K36me3</strong> merekrut HDAC di badan gen aktif.</li><li><strong>H3K9me3</strong> dikenali <strong>Chromodomain HP1</strong> (heterokromatin konstitutif); <strong>H3K27me3</strong> dikenali <strong>Chromodomain CBX</strong> (PRC1).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Interaksi kation-&pi;</strong> = daya tarik antara -N<sup>+</sup>(CH<sub>3</sub>)<sub>3</sub> dengan cincin aromatik Trp/Tyr/Phe.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>&Delta;&Delta;G&deg; = -RT·ln(K<sub>d,me0</sub> / K<sub>d,me3</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jari PHD BPTF mengikat H3K4me3 dengan K<sub>d</sub> = 2,5 &mu;M dan H3K4me0 dengan K<sub>d</sub> = 250 &mu;M pada 298 K (RT = 2,479 kJ/mol). Hitung selektivitas dan &Delta;&Delta;G&deg;.<br><em>Penyelesaian:</em> Selektivitas = <strong>100 kali lipat</strong>; &Delta;&Delta;G&deg; = -2,479·ln(100) = <strong>-11,42 kJ/mol</strong>.<br><em>Latihan:</em> Hitung okupansi HP1 (K<sub>d</sub> = 4,0 &mu;M untuk H3K9me3) bila konsentrasi lokal H3K9me3 adalah 20 &mu;M.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembacaan empat tanda metilasi utama; penyebaran heterokromatin posisi lintas generasi dibahas lebih luas di Bidang 06.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 12B menuju memori seluler Polycomb-Trithorax pada Subbab 12D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 3.</p>
</details>

<details>
<summary><h3>D. Kompleks Polycomb (PRC2 dan PRC1) serta Antagonisme Trithorax dalam Memori Seluler</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme umpan balik positif read-write PRC2-PRC1 untuk mewariskan status gen mati di sepanjang diferensiasi sel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan langkah penandaan H3K27me3 oleh PRC2 dan H2AK119ub1 oleh PRC1 serta menghitung waktu pemulihan tanda pasca-replikasi.</p>
<h4>Poin bahasan</h4><ul><li><strong>PRC2</strong> (EZH2 + EED + SUZ12) mendepositkan <strong>H3K27me3</strong>; EED membaca H3K27me3 untuk merangsang EZH2 (<em>read-write</em>).</li><li><strong>PRC1</strong> (CBX + RING1A/B) mendepositkan <strong>H2AK119ub1</strong>; kelompok <strong>Trithorax (MLL/COMPASS)</strong> mengantagonisinya lewat H3K4me3 dan H3K27ac.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Mekanisme read-write</strong> = modul pembaca dan penulis berada dalam satu kompleks untuk memulihkan tanda pasca-replikasi.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Waktu pemulihan pasca-replikasi: t<sub>pulih</sub> = N<sub>ekor_baru</sub> / (N<sub>kompleks</sub> · laju_konversi).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada lokus 10 nukleosom (20 ekor H3), 10 ekor baru pasca-replikasi masih H3K27me0. Jika 2 kompleks PRC2 aktif mengonversi masing-masing 1,5 ekor/jam menjadi H3K27me3, hitung waktu pemulihan penuh.<br><em>Penyelesaian:</em> Laju total = 3,0 ekor/jam → t<sub>pulih</sub> = 10 / 3,0 = <strong>3,33 jam</strong> (aman di dalam siklus sel 24 jam).<br><em>Latihan:</em> Hitung waktu pemulihan jika mutasi EED menurunkan laju menjadi 0,25 ekor/jam per kompleks dengan 1 kompleks aktif.</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia PRC2/PRC1 dan antagonisme Trithorax; mutasi EZH2 dan tazemetostat dibahas di Bab 16C dan 17C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 12C menuju domain bivalen pada Subbab 12E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4 &amp; Bab 7; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 9.</p>
</details>

<details>
<summary><h3>E. Domain Bivalen (H3K4me3 + H3K27me3) pada Sel Punca Embrionik (Batas Ringkas menuju Bidang 06)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa promotor gen perkembangan yang menyandang H3K4me3 dan H3K27me3 secara bersamaan pada sel punca embrionik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pemilahan biner promotor bivalen saat diferensiasi serta menandai batas cakupan menuju Bidang 06.</p>
<h4>Poin bahasan</h4><ul><li>Promotor bivalen menjaga gen perkembangan dalam status <em>poised</em> agar cepat diaktifkan (UTX menghapus H3K27me3) atau dibungkam permanen (KDM5 menghapus H3K4me3).</li><li>Kajian skala genomik evolusi epigenetik dan pewarisan transgenerasional diserahkan ke Bidang 06 Biologi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Promotor bivalen</strong> = koeksistensi H3K4me3 + H3K27me3 dalam satu lokus promotor.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pemilahan biner: N<sub>total</sub> = N<sub>aktif</sub> + N<sub>bungkam</sub> (+ N<sub>sisa_bivalen</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sel punca memiliki 2.400 promotor bivalen. Saat berdiferensiasi menjadi sel saraf, 35% diaktifkan (monovalen H3K4me3) dan 65% dibungkam (monovalen H3K27me3). Hitung jumlah promotor pada masing-masing nasib dan rasionya.<br><em>Penyelesaian:</em> Diaktifkan = 0,35 · 2.400 = <strong>840 promotor</strong>; dibungkam = 0,65 · 2.400 = <strong>1.560 promotor</strong> (rasio <strong>1,86 : 1</strong>).<br><em>Latihan:</em> Jika 10% tetap bivalen, berapa banyak yang menjadi monovalen aktif (30%) dan represif (60%)?</p>
<h4>Batas Cakupan</h4><p>Hanya membahas mekanisme biokimiawi domain bivalen; pemetaan epigenom evolusioner dan pewarisan lintas generasi dibahas di Bidang 06 Biologi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengawali aplikasi perkembangan embrio pada Bab 13. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 14; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 22.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Regulasi Gen dalam Perkembangan Embrio dan Diferensiasi Sel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji penentuan nasib sel melalui gradien morfogen, kaskade gen segmentasi embrio, jaringan transkripsi inti pluripotensi, imprinting genomik dan inaktivasi kromosom X, serta pemrograman ulang sel somatik oleh faktor Yamanaka.</p>
<details>
<summary><h3>A. Gradien Morfogen Konsentrasi-Bergantung: Bicoid dan Sonic Hedgehog (Shh)</h3></summary>
<p><strong>Catatan:</strong> Mengulas cara faktor transkripsi atau sinyal morfogen membentuk batas ekspresi gen yang tajam pada sumbu embrio.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung posisi batas ekspresi gen target sesuai profil peluruhan eksponensial gradien morfogen dan konstanta disosiasi K<sub>d</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Morfogen seperti Bicoid pada <em>Drosophila</em> berdifusi dari kutub anterior membentuk gradien eksponensial sepanjang sumbu anteroposterior.</li><li>Gen target berafinitas rendah (K<sub>d</sub> besar) hanya aktif di zona konsentrasi tinggi, sedangkan gen berafinitas tinggi (K<sub>d</sub> kecil) aktif hingga zona lebih jauh.</li><li>Pengikatan kooperatif multi-situs (koefisien Hill n &gt; 1) mengubah gradien halus menjadi batas ekspresi gen yang tajam.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>[M](x)</strong> = konsentrasi morfogen pada posisi x; <strong>&lambda;</strong> = panjang peluruhan karakteristik (&mu;m); <strong>K<sub>d</sub></strong> = konstanta disosiasi pengikatan enhancer; <strong>&theta;</strong> = okupansi fraksional.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Profil gradien: [M](x) = [M]<sub>0</sub>·exp(-x / &lambda;).</li><li>Posisi ambang batas (saat [M](x<sub>c</sub>) = K<sub>d</sub>): x<sub>c</sub> = &lambda;·ln([M]<sub>0</sub> / K<sub>d</sub>).</li><li>Okupansi kooperatif Hill: &theta;(x) = [M](x)<sup>n</sup> / (K<sub>d</sub><sup>n</sup> + [M](x)<sup>n</sup>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Konsentrasi awal Bicoid di kutub anterior adalah [M]<sub>0</sub> = 120 nmol/L dengan panjang peluruhan &lambda; = 100 &mu;m. Gen <em>hunchback</em> memiliki enhancer dengan K<sub>d</sub> = 15 nmol/L. Hitung posisi batas ekspresi x<sub>c</sub>.<br><em>Jawab:</em> Rasio [M]<sub>0</sub> / K<sub>d</sub> = 120 / 15 = 8,0. Dengan ln(8,0) = 2,079, diperoleh x<sub>c</sub> = 100 &times; 2,079 = <strong>207,9 &mu;m</strong> dari kutub anterior.<br><em>Latihan:</em> Jika mutasi menurunkan [M]<sub>0</sub> menjadi 60 nmol/L, hitung pergeseran batas ekspresi x<sub>c</sub>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi transkripsional gradien morfogen pada elemen <em>cis</em>-regulator; morfogenesis jaringan seluler dibahas dalam biologi perkembangan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan prinsip afinitas pengikatan (Bab 1) ke sistem multiseluler sebelum kaskade segmentasi pada Subbab 13B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 21; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>B. Kaskade Segmentasi Embrio dan Arsitektur Jaringan Regulator Gen (GRN)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hierarki berurutan gen maternal, gen <em>gap</em>, gen <em>pair-rule</em>, dan gen homeotik Hox serta motif sirkuit logika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis waktu tunda aktivasi berjenjang dalam kaskade transkripsi dan membedakan motif <em>feed-forward loop</em> (FFL) koheren vs inkoheren.</p>
<h4>Poin bahasan</h4><ul><li>Kaskade segmentasi <em>Drosophila</em> mengubah gradien tunggal menjadi pita berulang melalui represor silang antar-faktor <em>gap</em> (Hunchback, Kruppel, Knirps).</li><li>Gen <em>pair-rule</em> seperti <em>even-skipped</em> (<em>eve</em>) memiliki enhancer modular terpisah untuk masing-masing tujuh pita ekspresinya.</li><li>Kompleks gen Hox menggunakan domain homeodomain (HTH) untuk menetapkan identitas segmen sepanjang sumbu tubuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>GRN</strong> = jaringan regulator gen; <strong>FFL</strong> = <em>feed-forward loop</em>; <strong>&tau;</strong> = waktu tunda transkripsi-translasi tiap tingkat kaskade (menit).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Waktu tunda kaskade n tingkat: t<sub>total</sub> = &Sigma;<sub>i=1..n</sub> &tau;<sub>i</sub>.</li><li>Gerbang AND pada promoter modular pita-2 <em>eve</em>: Aktif jika ([Bicoid] &gt; K<sub>1</sub>) AND ([Hunchback] &gt; K<sub>2</sub>) AND ([Giant] &lt; K<sub>3</sub>) AND ([Kruppel] &lt; K<sub>4</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Suatu kaskade 3-tingkat (Maternal &rarr; Gap &rarr; Pair-rule &rarr; Hox) memiliki waktu tunda rata-rata &tau; = 18 menit per langkah sintesis-translasi. Berapa waktu minimum setelah aktivasi faktor maternal hingga ekspresi puncak gen Hox terdeteksi?<br><em>Jawab:</em> Terdapat 3 transisi aktivasi berurutan (1 &rarr; 2 &rarr; 3 &rarr; 4), sehingga t<sub>total</sub> = 3 &times; 18 = <strong>54 menit</strong>.<br><em>Latihan:</em> Jika suhu inkubasi diturunkan sehingga &tau; menjadi 25 menit per langkah, hitung t<sub>total</sub>.</p>
<h4>Batas Cakupan</h4><p>Membatasi kajian pada logika sirkuit transkripsi dan arsitektur enhancer modular; anatomi embriogenesis lanjutan berada di Bidang 06 Biologi.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pembahasan morfogen (13A) menuju penentuan identitas sel induk pada Subbab 13C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 21; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>C. Jaringan Pluripotensi Inti Oct4, Sox2, dan Nanog pada Sel Punca Embrio</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sirkuit umpan balik positif otomatis yang mempertahankan keadaan pluripoten dan ko-okupansi super-enhancer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ambang bistabilitas sakelar umpan balik positif dan menganalisis ko-okupansi heterodimer Oct4-Sox2.</p>
<h4>Poin bahasan</h4><ul><li>Oct4 (domain POU-HTH), Sox2 (domain HMG), dan Nanog membentuk loop autoregulatori positif yang saling mengaktifkan transkripsinya sendiri.</li><li>Heterodimer Oct4-Sox2 berikatan secara kooperatif pada motif gabungan <em>Oct-Sox</em> dengan jarak antar-motif yang presisi.</li><li>Super-enhancer gen pluripotensi mengumpulkan Mediator dan Brd4 dalam kepadatan tinggi sehingga sangat sensitif terhadap penurunan konsentrasi faktor transkripsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>k<sub>auto</sub></strong> = laju sintesis maksimal umpan balik positif; <strong>K</strong> = konstanta aktivasi setengah maksimal; <strong>&gamma;</strong> = laju degradasi protein.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Dinamika autoregulasi: d[X]/dt = k<sub>auto</sub>·[X]<sup>n</sup>/(K<sup>n</sup> + [X]<sup>n</sup>) - &gamma;·[X].</li><li>Syarat sakelar bistabel: koefisien Hill n &gt; 1 dan rasio kapasitas sintesis k<sub>auto</sub> / (&gamma;·K) &ge; 2 untuk n = 2.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah sirkuit autoregulasi Oct4 dimodelkan dengan n = 2, K = 50 nmol/L, dan &gamma; = 0,20 jam<sup>-1</sup>. Tentukan nilai minimum k<sub>auto</sub> agar sistem mampu mempertahankan keadaan tunak pluripoten tinggi (bistabel).<br><em>Jawab:</em> Syarat minimum k<sub>auto</sub> = 2·&gamma;·K = 2 &times; 0,20 jam<sup>-1</sup> &times; 50 nmol/L = <strong>20,0 nmol/(L·jam)</strong>. Pada nilai di bawah 20,0, sel hanya memiliki satu titik stabil nol (diferensiasi).<br><em>Latihan:</em> Jika degradasi meningkat menjadi &gamma; = 0,30 jam<sup>-1</sup> saat sinyal diferensiasi masuk, hitung k<sub>auto</sub> minimum baru.</p>
<h4>Batas Cakupan</h4><p>Menelaah dinamika sirkuit faktor transkripsi pluripotensi; aplikasi kultur sel punca klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kooperasi enhancer (Bab 1D) dan domain POU-HTH (Bab 4C) dengan pemrograman ulang sel somatik pada Subbab 13E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 22; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 22.</p>
</details>

<details>
<summary><h3>D. Imprinting Genomik (Igf2/H19) dan Inaktivasi Kromosom X oleh lncRNA Xist</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme epigenetik spesifik-alel melalui metilasi daerah kontrol imprinting (ICR) dan pemadaman satu kromosom X pada mamalia betina.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran insulator CTCF sensitif-metilasi pada lokus <em>Igf2/H19</em> dan menghitung keseimbangan dosis ekspresi kromosom X.</p>
<h4>Poin bahasan</h4><ul><li>Pada alel maternal yang tidak termetilasi, CTCF mengikat ICR di antara <em>Igf2</em> dan <em>H19</em>, memblokir enhancer mengakses promotor <em>Igf2</em> sehingga <em>H19</em> terekspresi.</li><li>Pada alel paternal, ICR termetilasi penuh oleh DNMT3A/3L sehingga CTCF tidak dapat mengikat dan enhancer mengaktifkan transkripsi <em>Igf2</em>.</li><li>Inaktivasi kromosom X dipicu oleh lncRNA <em>Xist</em> yang melapisi kromosom X inaktif (Xi) secara <em>cis</em> dan merekrut PRC2 (H3K27me3) serta PRC1 (H2AK119ub).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ICR</strong> = <em>imprinting control region</em>; <strong>Xi</strong> = kromosom X inaktif (badan Barr); <strong>Xa</strong> = kromosom X aktif; <strong>D<sub>X</sub></strong> = rasio dosis ekspresi gen terpaut X terhadap autosom.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Keseimbangan dosis kromosom X: Satu Xa aktif per set diploid autosom (2A), sehingga jumlah Xi = N<sub>X</sub> - 1 pada sel diploid normal.</li><li>Blokade insulator: Afinitas CTCF turun &gt;100 kali lipat bila residu CpG pada motif pengikatan mengalami 5-metilsitosin.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada individu dengan kariotipe sindrom Klinefelter (47,XXY) dan sindrom Turner (45,X), tentukan jumlah kromosom X aktif (Xa) dan badan Barr (Xi) per sel somatik diploid, serta prediksi ekspresi <em>Igf2</em> bila terjadi hipermetilasi bialelik pada ICR <em>H19/Igf2</em>.<br><em>Jawab:</em> Karena jumlah Xa dipertahankan = 1 per sel diploid (2A): pada 47,XXY terdapat <strong>1 Xa dan 1 Xi (1 badan Barr)</strong>; pada 45,X terdapat <strong>1 Xa dan 0 Xi (0 badan Barr)</strong>. Hipermetilasi bialelik ICR mencegah pengikatan CTCF pada kedua alel, menyebabkan <strong>ekspresi berlebih <em>Igf2</em> bialelik</strong> (terkait sindrom Beckwith-Wiedemann).<br><em>Latihan:</em> Hitung jumlah badan Barr pada sel somatik dengan kariotipe 47,XXX.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme biokimia CTCF, metilasi ICR, dan rekrutmen PRC2 oleh <em>Xist</em>; patologi klinis dibahas ringkas sebagai ilustrasi mekanistik.</p>
<h4>Keterkaitan</h4><p>Memperdalam penerapan metilasi DNA (Bab 11) dan kompleks Polycomb (Bab 12). Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 16 &amp; Bab 17; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4 &amp; Bab 7.</p>
</details>

<details>
<summary><h3>E. Pemrograman Ulang Epigenetik oleh Faktor Yamanaka (OSKM) dan Hambatan Kromatin</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme Oct4, Sox2, Klf4, dan c-Myc (OSKM) dalam mereset lanskap epigenetik fibroblas menjadi sel punca pluripoten terinduksi (iPSC).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efisiensi pemrograman ulang sesuai laju pembelahan sel dan menganalisis peran hambatan H3K9me3 serta metilasi DNA.</p>
<h4>Poin bahasan</h4><ul><li>Oct4, Sox2, dan Klf4 bertindak sebagai faktor perintis yang membuka kromatin enhancer gen pluripotensi, sementara c-Myc memperkuat elongasi transkripsi dan proliferasi.</li><li>Domain heterokromatin kaya H3K9me3 dan DNA hipermetilasi bertindak sebagai penghalang epigenetik terhadap pengikatan OSK.</li><li>Penghapusan metilasi DNA melalui jalur pasif saat replikasi maupun jalur aktif TET1/TET2 diperlukan untuk mengaktifkan promotor <em>Oct4</em> dan <em>Nanog</em> endogen.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>OSKM</strong> = Oct4, Sox2, Klf4, c-Myc; <strong>p<sub>reprog</sub></strong> = probabilitas konversi per siklus pembelahan; <strong>N<sub>div</sub></strong> = jumlah siklus pembelahan sel.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Efisiensi kumulatif stokastik setelah N<sub>div</sub> pembelahan: E = 1 - (1 - p<sub>reprog</sub>)<sup>N<sub>div</sub></sup> &approx; N<sub>div</sub>·p<sub>reprog</sub> untuk p<sub>reprog</sub> &lt;&lt; 1.</li><li>Penghilangan inhibitor H3K9me3 (misalnya KDM4/JMJD2) meningkatkan p<sub>reprog</sub> secara eksponensial.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jika probabilitas pemrograman ulang fibroblas standar adalah p<sub>reprog</sub> = 0,0005 per siklus pembelahan dan sel mengalami 12 siklus pembelahan selama 14 hari, hitung efisiensi konversi kumulatif. Jika penambahan demetilase H3K9me3 meningkatkan p<sub>reprog</sub> sebesar 8 kali lipat, berapa efisiensi barunya?<br><em>Jawab:</em> Kondisi dasar: E = 1 - (1 - 0,0005)<sup>12</sup> &approx; 12 &times; 0,0005 = <strong>0,0060 (0,60%)</strong>. Dengan demetilase (p = 0,0040): E = 1 - (0,9960)<sup>12</sup> = 1 - 0,9530 = <strong>0,0470 (4,70%)</strong>.<br><em>Latihan:</em> Hitung jumlah siklus pembelahan yang dibutuhkan agar efisiensi mencapai 2,0% pada p<sub>reprog</sub> = 0,0020.</p>
<h4>Batas Cakupan</h4><p>Membahas mekanika molekuler faktor perintis dan penghapusan marka represif selama pemrograman ulang; protokol kultur klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup kajian perkembangan embrio dan membuka transisi menuju dinamika waktu nyata pada Bab 14. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 22; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 22.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Regulasi Transkripsi dan Epigenetik dalam Siklus Sel, Stres, serta Ritme Sirkadian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kendali transisi G1 ke S oleh sakelar Rb-E2F, respons hipoksia HIF-1alfa, jalur antioksidan Keap1-Nrf2, osilator sirkadian CLOCK-BMAL1, dan kopling metabolik NAD+-SIRT1.</p>
<details>
<summary><h3>A. Sakelar Transkripsi E2F-Rb dan Perekrutan HDAC/HAT pada Transisi G1 ke S</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme penekanan gen fase S oleh protein Retinoblastoma (Rb) hipofosforilasi dan pembukaannya oleh kompleks Siklin D-CDK4/6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi E2F bebas sebagai fungsi fosforilasi Rb dan mengaitkan perekrutan HDAC1 terhadap asetilasi histon di promotor gen fase S.</p>
<h4>Poin bahasan</h4><ul><li>Pada fase G1 awal, Rb hipofosforilasi mengikat domain transaktivasi E2F dan merekrut HDAC1 serta metiltransferase H3K9me3 (SUV39H1) untuk memadatkan kromatin.</li><li>Fosforilasi progresif Rb oleh Siklin D-CDK4/6 dan Siklin E-CDK2 memicu perubahan konformasi yang melepaskan E2F dan HDAC.</li><li>E2F bebas merekrut koaktivator HAT (p300/CBP) untuk mengaktifkan gen replikasi DNA (<em>CCNE1</em>, <em>PCNA</em>, <em>DHFR</em>) melalui umpan balik positif.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>[E2F]<sub>tot</sub></strong> = konsentrasi total E2F; <strong>[Rb]<sub>aktif</sub></strong> = konsentrasi Rb hipofosforilasi; <strong>K<sub>d</sub></strong> = konstanta disosiasi kompleks Rb-E2F.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Fraksi E2F bebas (pendekatan kesetimbangan): f<sub>bebas</sub> = K<sub>d</sub> / (K<sub>d</sub> + [Rb]<sub>aktif</sub>) untuk [Rb]<sub>aktif</sub> &gt;&gt; [E2F]<sub>tot</sub>.</li><li>Keseimbangan laju transkripsi promotor E2F: v<sub>tx</sub> = v<sub>maks</sub>·f<sub>bebas</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Di sel G1 awal, [Rb]<sub>aktif</sub> = 240 nmol/L dan K<sub>d</sub> kompleks Rb-E2F adalah 12 nmol/L. Setelah aktivasi Siklin D-CDK4/6, [Rb]<sub>aktif</sub> turun 90% menjadi 24 nmol/L. Hitung fraksi E2F bebas pada kedua kondisi tersebut.<br><em>Jawab:</em> G1 awal: f<sub>bebas</sub> = 12 / (12 + 240) = 12 / 252 = <strong>0,0476 (4,8%)</strong>. Pasca-fosforilasi Rb: f<sub>bebas</sub> = 12 / (12 + 24) = 12 / 36 = <strong>0,333 (33,3%)</strong> (naik <strong>7,0 kali lipat</strong>).<br><em>Latihan:</em> Hitung konsentrasi [Rb]<sub>aktif</sub> yang diperlukan agar f<sub>bebas</sub> mencapai 50%.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada regulasi transkripsi dan kromatin pada titik restriksi G1/S; mekanisme replikasi DNA dan pemisahan kromosom mitosis berada di biologi sel.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep korepresor dan HDAC (Bab 9 dan Bab 10) pada kendali siklus sel sebelum respons stres hipoksia di Subbab 14B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 17; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>B. Respons Hipoksia: Hidroksilasi HIF-1alfa, Pengenalan VHL, dan Koaktivator p300</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sensor oksigen molekuler oleh enzim prolil hidroksilase (PHD) dan asparaginil hidroksilase (FIH-1) dalam mengendalikan stabilitas HIF-1alfa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi aktivitas enzim PHD sesuai tekanan parsial oksigen (pO<sub>2</sub>) dan K<sub>m</sub> oksigen, serta memprediksi akumulasi HIF-1alfa.</p>
<h4>Poin bahasan</h4><ul><li>Pada kondisi normoksia, PHD1-3 menggunakan O<sub>2</sub>, alfa-ketoglutarat, dan Fe<sup>2+</sup> untuk menghidroksilasi Pro402 dan Pro564 pada domain ODD HIF-1alfa.</li><li>Prolin terhidroksilasi dikenali oleh kompleks ligase E3 pVHL (von Hippel-Lindau) sehingga HIF-1alfa mengalami poliubiquitinasi dan degradasi proteasomal.</li><li>Selain itu, FIH-1 menghidroksilasi Asn803 pada TAD C-terminal HIF-1alfa untuk mencegah pengikatan koaktivator HAT p300/CBP.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PHD</strong> = prolil hidroksilase domain; <strong>pVHL</strong> = protein von Hippel-Lindau; <strong>K<sub>m,O2</sub></strong> = konstanta Michaelis PHD terhadap oksigen (~230 &mu;mol/L terlarut).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Laju relatif hidroksilasi PHD: v / V<sub>maks</sub> = [O<sub>2</sub>] / (K<sub>m,O2</sub> + [O<sub>2</sub>]).</li><li>Konsentrasi tunak HIF-1alfa berbanding terbalik dengan laju hidroksilasi-degradasi: [HIF-1alfa]<sub>ss</sub> = k<sub>sin</sub> / (k<sub>basal</sub> + k<sub>VHL</sub>·(v/V<sub>maks</sub>)).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Enzim PHD2 memiliki K<sub>m,O2</sub> = 230 &mu;mol/L. Pada jaringan normoksia ([O<sub>2</sub>] = 100 &mu;mol/L) vs jaringan hipoksia tumor ([O<sub>2</sub>] = 10 &mu;mol/L), hitung persentase kejenuhan aktivitas PHD2 (v/V<sub>maks</sub>).<br><em>Jawab:</em> Normoksia: v/V<sub>maks</sub> = 100 / (230 + 100) = 100 / 330 = <strong>0,303 (30,3%)</strong>. Hipoksia: v/V<sub>maks</sub> = 10 / (230 + 10) = 10 / 240 = <strong>0,0417 (4,2%)</strong>, sehingga laju degradasi bergantung-VHL turun lebih dari <strong>7,2 kali lipat</strong> dan HIF-1alfa berakumulasi.<br><em>Latihan:</em> Hitung v/V<sub>maks</sub> pada kondisi anoksia parsial dengan [O<sub>2</sub>] = 2,0 &mu;mol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sensor oksigen metabolik dan perekrutan p300 oleh heterodimer HIF-1alfa/HIF-1beta pada elemen HRE; fisiologi angiogenesis dibahas ringkas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan koaktivator CBP/p300 (Bab 8C), HAT (Bab 10), dan kofaktor alfa-ketoglutarat (Bab 16B) dengan jalur stres oksidatif pada Subbab 14C. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 14 &amp; Bab 28; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

<details>
<summary><h3>C. Respons Stres Oksidatif dan Elektrofil melalui Jalur Keap1-Nrf2-ARE</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme pelepasan faktor transkripsi bZIP Nrf2 (kompleks dengan sMaf) dari sensor sistein Keap1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio induksi gen target elemen ARE akibat modifikasi residu sistein sensorik Keap1 (Cys151, Cys273, Cys288).</p>
<h4>Poin bahasan</h4><ul><li>Dalam kondisi basal, dimer Keap1 (adaptor Cul3-Rbx1 E3 ligase) mengikat motif DLG dan ETGE pada Nrf2 untuk mempercepat degradasi proteasomalnya.</li><li>Spesies oksigen reaktif (ROS) dan elektrofil (misalnya sulforafan) memodifikasi gugus tiol sistein pada Keap1, mengunci konformasi sehingga Nrf2 tidak terubiquitinasi.</li><li>Nrf2 yang baru disintesis bertranslokasi ke nukleus, membentuk heterodimer bZIP dengan sMaf, dan mengikat elemen ARE untuk memicu gen antioksidan (<em>NQO1</em>, <em>HO-1</em>, <em>GCLC</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Nrf2</strong> = faktor transkripsi bZIP <em>nuclear factor erythroid 2-related factor 2</em>; <strong>Keap1</strong> = protein adaptor kaya sistein; <strong>ARE</strong> = <em>antioxidant response element</em> (5'-TGACnnnGC-3').</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kinetika konversi sakelar Keap1-Nrf2: f<sub>aktif</sub> = [Elektrofil] / (EC<sub>50</sub> + [Elektrofil]).</li><li>Induksi transkripsi relatif: Fold = 1 + (Fold<sub>maks</sub> - 1)·f<sub>aktif</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jika senyawa elektrofilik sulforafan mengaktifkan jalur Nrf2 dengan EC<sub>50</sub> = 1,5 &mu;mol/L dan induksi maksimal promotor <em>NQO1</em> (ARE) adalah 9,0 kali lipat, hitung rasio induksi pada konsentrasi sulforafan 3,0 &mu;mol/L.<br><em>Jawab:</em> f<sub>aktif</sub> = 3,0 / (1,5 + 3,0) = 3,0 / 4,5 = 0,667. Rasio induksi Fold = 1 + (9,0 - 1) &times; 0,667 = 1 + 5,33 = <strong>6,33 kali lipat</strong>.<br><em>Latihan:</em> Hitung konsentrasi sulforafan yang dibutuhkan untuk mencapai induksi 5,0 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interaksi bZIP Nrf2-sMaf dan mekanisme sensor tiol Keap1; toksikologi organ spesifik di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menerapkan motif bZIP (Bab 6) ke respons stres seluler sebelum osilator sirkadian bHLH-PAS pada Subbab 14D. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 32.</p>
</details>

<details>
<summary><h3>D. Osilator Sirkadian Inti: Loop Umpan Balik Negatif CLOCK-BMAL1 dan PER/CRY</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme jam biologis 24 jam berbasis loop umpan balik transkripsi-translasi (TTFL) pada promotor kotak E (<em>E-box</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pergeseran fase periode osilasi sirkadian akibat perubahan stabilitas protein represor PER/CRY.</p>
<h4>Poin bahasan</h4><ul><li>Heterodimer bHLH-PAS CLOCK-BMAL1 mengikat kotak E (5'-CACGTG-3') pada siang hari untuk mengaktifkan transkripsi gen <em>Per1/2</em> dan <em>Cry1/2</em> serta merekrut HAT.</li><li>Protein PER dan CRY terakumulasi di sitoplasma, membentuk kompleks, mengalami fosforilasi oleh CK1&delta;/&epsilon;, lalu masuk ke nukleus untuk menghambat CLOCK-BMAL1.</li><li>Degradasi bertahap PER/CRY oleh kompleks E3 ligase (SCF<sup>&beta;-TrCP</sup> dan SCF<sup>FBXL3</sup>) melepaskan hambatan sehingga siklus dimulai ulang tiap ~24 jam.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TTFL</strong> = <em>transcription-translation feedback loop</em>; <strong>E-box</strong> = sekuens konsensus 5'-CACGTG-3'; <strong>&tau;<sub>osilasi</sub></strong> = periode osilasi sirkadian (jam).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pendekatan periode total: &tau;<sub>osilasi</sub> &approx; T<sub>aktivasi</sub> + T<sub>akumulasi</sub> + T<sub>degradasi</sub>.</li><li>Perubahan waktu paruh PER/CRY (&Delta;t<sub>1/2</sub>) menggeser durasi fase represi secara proporsional (&Delta;&tau; &approx; &Delta;T<sub>rep</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada osilator sirkadian normal dengan periode 24,0 jam, durasi fase represi oleh kompleks PER-CRY adalah 10,0 jam (dengan t<sub>1/2</sub> PER2 = 2,5 jam). Suatu mutasi pada situs fosforilasi CK1&epsilon; (sindrom fase tidur maju familial) mempercepat degradasi PER2 sehingga durasi fase represi memendek menjadi 6,5 jam. Hitung periode sirkadian baru.<br><em>Jawab:</em> Selisih durasi fase represi &Delta;T<sub>rep</sub> = 6,5 - 10,0 = -3,5 jam. Periode baru &tau;<sub>osilasi</sub> = 24,0 - 3,5 = <strong>20,5 jam</strong> (ritme dipercepat/maju fase).<br><em>Latihan:</em> Jika mutasi pada FBXL3 menstabilkan CRY1 sehingga fase represi memanjang 2,8 jam, hitung periode sirkadian yang teramati.</p>
<h4>Batas Cakupan</h4><p>Membahas mekanisme molekuler loop transkripsi inti CLOCK-BMAL1 dan PER/CRY; neurobiologi nukleus suprakiasmatik dibahas di fisiologi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan motif bHLH (Bab 6) dengan osilasi asetilasi histon yang dikendalikan NAD<sup>+</sup> pada Subbab 14E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 18.</p>
</details>

<details>
<summary><h3>E. Kopling Jam Sirkadian dengan Metabolisme Sel melalui Aksis NAD+-SIRT1</h3></summary>
<p><strong>Catatan:</strong> Mengulas cara ritme sirkadian mengendalikan biosintesis NAD<sup>+</sup> (via NAMPT) dan bagaimana deasetilase kelas III SIRT1 mengatur ulang aktivitas CLOCK-BMAL1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju relatif deasetilasi SIRT1 terhadap BMAL1 dan histon H3K9ac/H3K14ac sesuai osilasi rasio [NAD<sup>+</sup>]/[NADH] serta kadar NAMPT.</p>
<h4>Poin bahasan</h4><ul><li>CLOCK-BMAL1 mengaktifkan transkripsi gen enzim pembatas laju jalur penyelamatan NAD<sup>+</sup>, yaitu nikotinamid fosforibosiltransferase (NAMPT).</li><li>Osilasi kadar NAD<sup>+</sup> memicu aktivasi ritmik deasetilase SIRT1, yang mendeasetilasi Lys537 pada BMAL1 dan histon H3 pada promotor gen target sirkadian.</li><li>Deasetilasi SIRT1 melemahkan aktivitas transkripsi CLOCK-BMAL1 dan memfasilitasi degradasi PER2, menutup loop umpan balik metabolik-epigenetik.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>NAMPT</strong> = nikotinamid fosforibosiltransferase; <strong>SIRT1</strong> = sirtuin deasetilase bergantung-NAD<sup>+</sup>; <strong>K<sub>m,NAD</sub></strong> = konstanta Michaelis SIRT1 untuk NAD<sup>+</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kejenuhan aktivitas SIRT1: v / V<sub>maks</sub> = [NAD<sup>+</sup>] / (K<sub>m,NAD</sub> + [NAD<sup>+</sup>]) dengan koreksi inhibisi kompetitif nikotinamid (NAM): K<sub>m,app</sub> = K<sub>m,NAD</sub>·(1 + [NAM]/K<sub>i</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Enzim SIRT1 memiliki K<sub>m,NAD</sub> = 180 &mu;mol/L dan K<sub>i,NAM</sub> = 45 &mu;mol/L. Pada palung ekspresi NAMPT sirkadian (ZT0), [NAD<sup>+</sup>] nuklear = 120 &mu;mol/L dan [NAM] = 60 &mu;mol/L; pada puncak NAMPT (ZT12), [NAD<sup>+</sup>] naik menjadi 360 &mu;mol/L dan [NAM] turun menjadi 15 &mu;mol/L. Hitung rasio aktivitas deasetilasi BMAL1 oleh SIRT1 (v/V<sub>maks</sub>) pada ZT0 vs ZT12 serta rasio peningkatannya.<br><em>Jawab:</em> ZT0: K<sub>m,app</sub> = 180 &times; (1 + 60/45) = 420 &mu;mol/L &rarr; v/V<sub>maks</sub> = 120 / (420 + 120) = <strong>0,222 (22,2%)</strong>. ZT12: K<sub>m,app</sub> = 180 &times; (1 + 15/45) = 240 &mu;mol/L &rarr; v/V<sub>maks</sub> = 360 / (240 + 360) = <strong>0,600 (60,0%)</strong> (naik <strong>2,70 kali lipat</strong> saat puncak sirkadian).<br><em>Latihan:</em> Hitung v/V<sub>maks</sub> saat [NAD<sup>+</sup>] = 270 &mu;mol/L dan [NAM] = 45 &mu;mol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme biokimia NAD<sup>+</sup>-SIRT1 terhadap asetilasi BMAL1 dan histon; jalur metabolisme energi umum dibahas di buku biokimia metabolisme.</p>
<h4>Keterkaitan</h4><p>Menghubungkan deasetilasi sirtuin (Bab 10) dengan ritme sirkadian (14D) sebelum memasuki patologi disregulasi faktor transkripsi di Bab 15. Rujukan: Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 18.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Disregulasi Faktor Transkripsi pada Penyakit Manusia dan Kanker</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mutasi missense p53 pada kanker, fusi PML-RARalfa pada APL, aktivasi konstitutif MYC/NF-kB/STAT3, haploinsufisiensi faktor transkripsi pada diabetes MODY, dan kuantifikasi ekspresi gen dengan RT-qPCR Delta-Delta Ct.</p>
<details>
<summary><h3>A. Mutasi Missense p53 pada Domain Pengikat DNA dan Efek Dominan-Negatif Tetramer</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hilangnya fungsi pengikatan DNA oleh mutasi titik residu kontak DNA (R248W, R273H) dan efek dominan-negatif pada sel heterozigot TP53.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung probabilitas terbentuknya homotetramer p53 tipe liar fungsional pada sel heterozigot menggunakan distribusi binomial.</p>
<h4>Poin bahasan</h4><ul><li>Sebagian besar mutasi <em>TP53</em> pada kanker manusia adalah mutasi <em>missense</em> di domain DBD (seperti R175H, R248Q, R273H), bukan delesi total.</li><li>Karena p53 berfungsi sebagai homotetramer, subunit mutan yang masih memiliki domain tetramerisasi utuh ikut merakit bersama subunit tipe liar.</li><li>Kehadiran satu saja subunit mutan dalam tetramer dapat melumpuhkan konformasi pengikatan DNA seluruh kompleks (efek dominan-negatif).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>f<sub>WT</sub></strong> = fraksi monomer p53 tipe liar dalam sel heterozigot; <strong>P(4 WT)</strong> = probabilitas tetramer murni tipe liar; <strong>DBD</strong> = <em>DNA-binding domain</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Distribusi binomial homotetramer (asumsi perakitan acak): P(4 WT) = (f<sub>WT</sub>)<sup>4</sup>.</li><li>Jika subunit mutan lebih stabil (waktu paruh lebih panjang) sehingga f<sub>WT</sub> &lt; 0,5, penurunan P(4 WT) terjadi secara kuartik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada sel tumor heterozigot <em>TP53<sup>+/mut</sup></em>, alel tipe liar dan mutan diekspresikan sama banyak (f<sub>WT</sub> = 0,50) dan merakit acak menjadi tetramer. Jika tetramer hanya aktif bila keempat subunitnya tipe liar, hitung persentase kompleks tetramer p53 yang masih fungsional. Bagaimana jika protein mutan terakumulasi 3 kali lebih banyak daripada tipe liar (rasio 1 WT : 3 mutan)?<br><em>Jawab:</em> Rasio 1:1 (f<sub>WT</sub> = 0,50): P(4 WT) = (0,50)<sup>4</sup> = <strong>0,0625 (6,25%)</strong>. Rasio 1:3 (f<sub>WT</sub> = 0,25): P(4 WT) = (0,25)<sup>4</sup> = <strong>0,0039 (0,39%)</strong>.<br><em>Latihan:</em> Hitung persentase tetramer fungsional bila mutasi bersifat <em>gain-of-stability</em> sehingga f<sub>WT</sub> = 0,20.</p>
<h4>Batas Cakupan</h4><p>Menelaah efek biokimia mutasi DBD dan tetramerisasi p53; skrining genetik klinis pasien di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pembahasan p53 normal (Bab 7A) menuju patologi fusi faktor transkripsi pada Subbab 15B. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 20; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>B. Onkoprotein Fusi PML-RARalfa pada Leukemia Promielositik Akut (APL)</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme blokade diferensiasi mieloid oleh translokasi t(15;17) yang menggabungkan domain oligomerisasi PML dengan domain pengikat DNA/ligan RARalfa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan afinitas perekrutan korepresor NCoR/SMRT-HDAC antara heterodimer RARalfa-RXR normal dan homodimer PML-RARalfa pada konsentrasi ATRA fisiologis.</p>
<h4>Poin bahasan</h4><ul><li>Translokasi kromosom t(15;17)(q24;q21) menghasilkan protein fusi PML-RARalfa yang membentuk homodimer atau oligomer stabil melalui domain <em>coiled-coil</em> PML.</li><li>Homodimer PML-RARalfa mengikat elemen RARE dengan dua permukaan pengikatan korepresor sehingga merekrut NCoR/SMRT, HDAC, dan DNMT secara jauh lebih kuat.</li><li>Akibatnya, konsentrasi asam retinoat all-trans (ATRA) fisiologis (~1-10 nmol/L) tidak cukup untuk melepaskan kompleks korepresor sehingga gen diferensiasi mieloid tetap terbungkam.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PML-RARalfa</strong> = onkoprotein fusi t(15;17); <strong>RARE</strong> = <em>retinoic acid response element</em>; <strong>K<sub>d,ATRA</sub></strong> = konstanta disosiasi pengikatan ATRA pada domain LBD.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ambang pelepasan korepresor bergantung pada okupansi ligan ganda: &theta;<sub>ganda</sub> = ([ATRA] / (K<sub>d,eff</sub> + [ATRA]))<sup>2</sup>.</li><li>Peningkatan K<sub>d,eff</sub> korepresor oleh homodimer membutuhkan kenaikan [ATRA] farmakologis (100-1000 nmol/L) untuk memicu pelepasan NCoR/HDAC.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada RARalfa normal, 50% pelepasan korepresor tercapai pada [ATRA] = 5,0 nmol/L. Pada homodimer PML-RARalfa, afinitas korepresor NCoR meningkat sehingga memerlukan okupansi ganda dengan K<sub>d,eff</sub> = 120 nmol/L per situs. Hitung fraksi kompleks PML-RARalfa yang melepaskan korepresor pada kadar fisiologis [ATRA] = 5,0 nmol/L dibanding kadar terapi [ATRA] = 1.000 nmol/L.<br><em>Jawab:</em> Fisiologis (5,0 nmol/L): &theta;<sub>ganda</sub> = (5 / (120 + 5))<sup>2</sup> = (0,040)<sup>2</sup> = <strong>0,0016 (0,16%)</strong>. Terapi (1.000 nmol/L): &theta;<sub>ganda</sub> = (1000 / (120 + 1000))<sup>2</sup> = (0,893)<sup>2</sup> = <strong>0,797 (79,7%)</strong>.<br><em>Latihan:</em> Hitung [ATRA] yang diperlukan agar &theta;<sub>ganda</sub> mencapai 50% (0,50).</p>
<h4>Batas Cakupan</h4><p>Fokus pada biokimia pertukaran korepresor-koaktivator PML-RARalfa; protokol kemoterapi klinis dibahas di Bab 17D.</p>
<h4>Keterkaitan</h4><p>Menghubungkan reseptor inti (Buku 13) dan pertukaran korepresor (Bab 9B dan 9E) dengan terapi diferensiasi ATRA pada Bab 17D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 20; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21.</p>
</details>

<details>
<summary><h3>C. Aktivasi Konstitutif MYC, NF-kB, dan STAT3 dalam Amplifikasi Transkripsi Tumor</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme amplifikasi gen global oleh MYC (amplifikasi jeda pelepasan Pol II) dan aktivasi persisten NF-kB serta STAT3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan efek amplifikasi transkripsi non-linier MYC terhadap peningkatan kadar mRNA total dan gen target berafinitas rendah.</p>
<h4>Poin bahasan</h4><ul><li>Translokasi t(8;14) pada limfoma Burkitt menempatkan gen <em>MYC</em> di bawah kendali enhancer rantai berat imunoglobulin (<em>IGH</em>) yang sangat aktif.</li><li>Heterodimer bHLH-LZ MYC-MAX berikatan pada kotak E promotor aktif dan merekrut P-TEFb (CDK9/Siklin T1) untuk memicu pelepasan jeda RNA Polimerase II.</li><li>Pada konsentrasi tinggi, MYC menyerang elemen kotak E berafinitas rendah (<em>enhancer invasion</em>), melipatgandakan transkripsi seluruh program proliferasi sel.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>MYC-MAX</strong> = heterodimer bHLH-LZ; <strong>P-TEFb</strong> = faktor elongasi transkripsi positif (fosforilasi Ser2 CTD); <strong>k<sub>rel</sub></strong> = laju pelepasan jeda Pol II.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Peningkatan okupansi promotor afinitas rendah: &theta;<sub>rendah</sub> = [MYC] / (K<sub>d,rendah</sub> + [MYC]).</li><li>Produksi transkrip total meningkat sebanding dengan peningkatan laju pelepasan jeda k<sub>rel</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Promotor gen target MYC afinitas tinggi memiliki K<sub>d,tinggi</sub> = 5 nmol/L, sedangkan enhancer proliferasi afinitas rendah memiliki K<sub>d,rendah</sub> = 150 nmol/L. Saat sel normal ([MYC] = 15 nmol/L) berubah menjadi sel limfoma dengan amplifikasi MYC ([MYC] = 300 nmol/L), hitung okupansi kedua kelas situs tersebut.<br><em>Jawab:</em> Sel normal: &theta;<sub>tinggi</sub> = 15/(5+15) = <strong>75,0%</strong>; &theta;<sub>rendah</sub> = 15/(150+15) = <strong>9,1%</strong>. Sel tumor: &theta;<sub>tinggi</sub> = 300/(5+300) = <strong>98,4%</strong>; &theta;<sub>rendah</sub> = 300/(150+300) = <strong>66,7%</strong> (melonjak <strong>7,3 kali lipat</strong> pada situs afinitas rendah).<br><em>Latihan:</em> Hitung rasio okupansi situs afinitas rendah jika [MYC] = 100 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada elongasi Pol II oleh MYC dan aktivasi NF-kB/STAT3; patofisiologi organ di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan pelepasan jeda Pol II (Bab 3D) dan motif bHLH-LZ (Bab 6) dalam onkogenesis. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 20; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 19.</p>
</details>

<details>
<summary><h3>D. Mutasi Faktor Transkripsi pada Penyakit Monogenik: MODY (HNF), PAX6, dan SOX9</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme haploinsufisiensi pada mutasi heterozigot faktor transkripsi jaringan-spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ambang konsentrasi protein fungsional pada haploinsufisiensi (50% dosis gen) untuk promotor bergantung-kooperativitas.</p>
<h4>Poin bahasan</h4><ul><li>Diabetes tipe MODY (<em>Maturity-Onset Diabetes of the Young</em>) disebabkan mutasi heterozigot pada gen faktor transkripsi pankreas seperti <em>HNF4A</em> (MODY1), <em>HNF1A</em> (MODY3), dan <em>PDX1</em> (MODY4).</li><li>Mutasi heterozigot pada domain <em>paired</em>/homeodomain <em>PAX6</em> menyebabkan aniridia akibat dosis protein turun di bawah ambang aktivasi gen lensa mata.</li><li>Haploinsufisiensi <em>SOX9</em> (domain HMG) mengganggu diferensiasi kondrosit dan memicu displasia kampomelik serta pembalikan jenis kelamin XY.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Haploinsufisiensi</strong> = kondisi ketika satu alel tipe liar (50% dosis gen) tidak mencukupi untuk mempertahankan fenotipe normal; <strong>n<sub>H</sub></strong> = koefisien Hill promotor target.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Sensitivitas terhadap penurunan dosis 50% pada kurva Hill: &theta;(0,5·[TF]<sub>WT</sub>) = (0,5·[TF]<sub>WT</sub>)<sup>n</sup> / (K<sub>d</sub><sup>n</sup> + (0,5·[TF]<sub>WT</sub>)<sup>n</sup>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Faktor transkripsi HNF1alfa mengaktifkan promotor gen target di sel beta pankreas dengan K<sub>d</sub> = 40 nmol/L dan koefisien Hill n = 3 (kooperativitas tinggi). Pada sel normal ([HNF1alfa] = 50 nmol/L) vs sel mutan heterozigot MODY3 ([HNF1alfa] = 25 nmol/L), hitung aktivitas transkripsi relatif (&theta;).<br><em>Jawab:</em> Normal: &theta;<sub>WT</sub> = 50<sup>3</sup> / (40<sup>3</sup> + 50<sup>3</sup>) = 125.000 / 189.000 = <strong>0,661 (66,1%)</strong>. Heterozigot: &theta;<sub>het</sub> = 25<sup>3</sup> / (40<sup>3</sup> + 25<sup>3</sup>) = 15.625 / 79.625 = <strong>0,196 (19,6%)</strong>. Penurunan dosis 50% menjatuhkan ekspresi gen target sebesar <strong>70,3%</strong>.<br><em>Latihan:</em> Hitung &theta;<sub>het</sub> jika promotor memiliki n = 1 (non-kooperatif) pada [HNF1alfa] = 25 nmol/L dan K<sub>d</sub> = 40 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada haploinsufisiensi dan spesifisitas HNF/PAX6/SOX9; tata laksana klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menunjukkan mengapa regulasi kooperatif (Bab 1) rentan terhadap mutasi heterozigot. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

<details>
<summary><h3>E. Analisis Kuantitatif Ekspresi Gen Disregulasi menggunakan RT-qPCR Metode Delta-Delta Ct</h3></summary>
<p><strong>Catatan:</strong> Mengulas prinsip kuantifikasi perubahan ekspresi mRNA gen target (<em>MYC</em>, <em>p21</em>, <em>HNF1A</em>) terhadap gen referensi (<em>GAPDH</em>/<em>ACTB</em>) via RT-qPCR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung nilai &Delta;Ct, &Delta;&Delta;Ct, dan rasio ekspresi relatif (<em>fold change</em> = 2<sup>-&Delta;&Delta;Ct</sup>) beserta koreksi efisiensi amplifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Nilai siklus ambang (Ct) berbanding terbalik dengan logaritma basis 2 konsentrasi awal cDNA target.</li><li>Normalisasi internal (&Delta;Ct) menghilangkan variasi jumlah RNA input atau efisiensi transkripsi balik menggunakan gen pemelihara (<em>housekeeping gene</em>).</li><li>Rumus 2<sup>-&Delta;&Delta;Ct</sup> mengasumsikan efisiensi amplifikasi PCR tepat 100% (faktor penggandaan E = 2,0 per siklus).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Ct</strong> = <em>cycle threshold</em>; <strong>&Delta;Ct</strong> = Ct<sub>target</sub> - Ct<sub>referensi</sub>; <strong>&Delta;&Delta;Ct</strong> = &Delta;Ct<sub>perlakuan</sub> - &Delta;Ct<sub>kontrol</sub>; <strong>FC</strong> = <em>fold change</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Metode standar (efisiensi 100%): &Delta;Ct = Ct<sub>target</sub> - Ct<sub>ref</sub>; &Delta;&Delta;Ct = &Delta;Ct<sub>sampel</sub> - &Delta;Ct<sub>kontrol</sub>; FC = 2<sup>-&Delta;&Delta;Ct</sup>.</li><li>Koreksi Pfaffl (dengan faktor amplifikasi E<sub>t</sub>, E<sub>r</sub> &isin; (1, 2]): FC = (E<sub>t</sub>)<sup>(Ct<sub>target,kontrol</sub> - Ct<sub>target,sampel</sub>)</sup> / (E<sub>r</sub>)<sup>(Ct<sub>ref,kontrol</sub> - Ct<sub>ref,sampel</sub>)</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dalam uji RT-qPCR ekspresi gen <em>p21</em> pasca-induksi kerusakan DNA: pada sel kontrol diperoleh Ct<sub>p21</sub> = 26,4 dan Ct<sub>GAPDH</sub> = 18,2; pada sel perlakuan diperoleh Ct<sub>p21</sub> = 22,9 dan Ct<sub>GAPDH</sub> = 18,5. Hitung &Delta;Ct kontrol, &Delta;Ct perlakuan, &Delta;&Delta;Ct, dan rasio peningkatan ekspresi (<em>fold change</em>) <em>p21</em>.<br><em>Jawab:</em> &Delta;Ct<sub>kontrol</sub> = 26,4 - 18,2 = <strong>8,2</strong>. &Delta;Ct<sub>perlakuan</sub> = 22,9 - 18,5 = <strong>4,4</strong>. &Delta;&Delta;Ct = 4,4 - 8,2 = <strong>-3,8</strong>. Fold change = 2<sup>-(-3,8)</sup> = 2<sup>3,8</sup> = <strong>13,93 kali lipat</strong>.<br><em>Latihan:</em> Hitung <em>fold change</em> jika pada sampel lain diperoleh &Delta;&Delta;Ct = +2,5.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kalkulasi RT-qPCR; protokol ekstraksi RNA dibahas di Bab 18.</p>
<h4>Keterkaitan</h4><p>Memvalidasi disregulasi transkripsi Bab 15 sebelum patologi epigenetik di Bab 16. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Disregulasi Epigenetik pada Kanker, Penyakit Neurologis, dan Penuaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas paradoks metilasi DNA pada kanker, penghambatan enzim demetilase TET dan JmjC oleh onkometabolit 2-HG akibat mutasi IDH1/2, mutasi kompleks remodelasi SWI/SNF dan EZH2, gangguan pembaca metilasi MeCP2 dan perluasan ulangan CGG pada sindrom neurologis, serta jam epigenetik penuaan.</p>
<details>
<summary><h3>A. Paradoks Kanker: Hipermetilasi Pulau CpG Gen Supresor Tumor vs Hipometilasi Global</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembungkaman epigenetik promotor gen <em>MLH1</em>, <em>CDKN2A (p16)</em>, dan <em>BRCA1</em> yang berlangsung bersamaan dengan hipometilasi elemen berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan tingkat metilasi rata-rata (&beta;-value) dan menganalisis dampak ketidakstabilan kromosom akibat hipometilasi elemen LINE-1/Alu.</p>
<h4>Poin bahasan</h4><ul><li>Sel kanker secara bersamaan mengalami hipometilasi DNA global (terutama pada sekuens berulang LINE-1, Alu, dan sentromer) serta hipermetilasi fokal pada pulau CpG promotor gen supresor tumor.</li><li>Hipermetilasi promotor <em>MLH1</em> melumpuhkan perbaikan ketidakcocokan DNA (<em>mismatch repair</em>), memicu ketidakstabilan mikrosatelit tanpa mutasi sekuens pengode <em>MLH1</em>.</li><li>Hipometilasi global memicu reaktivasi transposon dan rekombinasi kromosom menyimpang (instabilitas genom).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&beta;-value</strong> = M / (M + U + &alpha;), proporsi alel termetilasi (0 hingga 1); <strong>LINE-1</strong> = elemen berulang retrotransposon; <strong>TSG</strong> = gen supresor tumor.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Perhitungan &beta;-value array metilasi: &beta; = I<sub>metil</sub> / (I<sub>metil</sub> + I<sub>unmetil</sub> + 100).</li><li>Perubahan metilasi diferensial: &Delta;&beta; = &beta;<sub>tumor</sub> - &beta;<sub>normal</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada pulau CpG promotor <em>CDKN2A (p16)</em>, intensitas sinyal probe termetilasi (M) pada jaringan normal adalah 400 dan tidak termetilasi (U) adalah 4.500; pada jaringan tumor diperoleh M = 3.800 dan U = 900. Hitung &beta;-value normal, &beta;-value tumor, dan &Delta;&beta;.<br><em>Jawab:</em> Normal: &beta;<sub>normal</sub> = 400 / (400 + 4.500 + 100) = 400 / 5.000 = <strong>0,080 (8,0%)</strong>. Tumor: &beta;<sub>tumor</sub> = 3.800 / (3.800 + 900 + 100) = 3.800 / 4.800 = <strong>0,792 (79,2%)</strong>. Selisih &Delta;&beta; = 0,792 - 0,080 = <strong>+0,712 (+71,2%)</strong>.<br><em>Latihan:</em> Hitung &beta;-value sebuah lokus LINE-1 jika pada tumor diperoleh M = 1.400 dan U = 3.500.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola metilasi CpG dan konsekuensi pembungkaman TSG; klasifikasi histopatologi tumor di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan metilasi DNA dan pulau CpG (Bab 11C) dengan mekanisme inhibisi demetilase metabolik pada Subbab 16B. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28.</p>
</details>

<details>
<summary><h3>B. Onkometabolit 2-Hidroksiglutarat (2-HG) dari Mutasi IDH1/2 Menghambat Enzim TET dan JmjC</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mutasi neomorfik IDH1 R132H dan IDH2 R140Q/R172K yang mengubah alfa-ketoglutarat (&alpha;-KG) menjadi D-2-hidroksiglutarat (D-2-HG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung derajat inhibisi kompetitif terhadap dioksigenase bergantung-&alpha;-KG (TET2 dan KDM4) akibat akumulasi D-2-HG.</p>
<h4>Poin bahasan</h4><ul><li>Mutasi heterozigot IDH1 (R132H) menciptakan aktivitas enzim baru yang mereduksi &alpha;-KG menjadi onkometabolit D-2-HG hingga konsentrasi milimolar.</li><li>Secara struktural mirip &alpha;-KG, D-2-HG bertindak sebagai inhibitor kompetitif bagi enzim dioksigenase bergantung-Fe<sup>2+</sup>/&alpha;-KG, termasuk TET1/2 (demetilase DNA) dan domain Jumonji-C (demetilase histon).</li><li>Penghambatan TET2 dan JmjC menyebabkan fenotipe hipermetilator pulau CpG (G-CIMP) serta akumulasi H3K9me3/H3K27me3 yang memblokir diferensiasi sel.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&alpha;-KG</strong> = alfa-ketoglutarat; <strong>D-2-HG</strong> = D-2-hidroksiglutarat; <strong>K<sub>i</sub></strong> = konstanta inhibisi kompetitif D-2-HG terhadap TET2.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kinetika inhibisi kompetitif: v / V<sub>maks</sub> = [&alpha;-KG] / (K<sub>m</sub>·(1 + [2-HG]/K<sub>i</sub>) + [&alpha;-KG]).</li><li>Fraksi inhibisi relatif: I = 1 - (v<sub>inhibisi</sub> / v<sub>normal</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Enzim TET2 memiliki K<sub>m</sub> terhadap &alpha;-KG sebesar 50 &mu;mol/L dan K<sub>i</sub> terhadap D-2-HG sebesar 100 &mu;mol/L. Jika konsentrasi intraseluler [&alpha;-KG] = 200 &mu;mol/L, bandingkan aktivitas TET2 pada sel normal ([2-HG] = 10 &mu;mol/L) dengan sel glioma mutan IDH1 ([2-HG] = 5.000 &mu;mol/L).<br><em>Jawab:</em> Normal: K<sub>m,app</sub> = 50 &times; (1 + 10/100) = 55 &mu;mol/L &rarr; v/V<sub>maks</sub> = 200 / (55 + 200) = <strong>0,784 (78,4%)</strong>. Mutan IDH1: K<sub>m,app</sub> = 50 &times; (1 + 5000/100) = 2.550 &mu;mol/L &rarr; v/V<sub>maks</sub> = 200 / (2550 + 200) = <strong>0,0727 (7,3%)</strong>. Aktivitas TET2 terhambat sebesar <strong>90,7%</strong>.<br><em>Latihan:</em> Hitung aktivitas TET2 jika terapi inhibitor IDH1 menurunkan [2-HG] menjadi 200 &mu;mol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kaitan metabolit siklus sitrat dan enzim TET/JmjC; desain obat inhibitor IDH di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengaitkan demetilasi aktif TET (Bab 11E) dan enzim JmjC (Bab 12B) dengan metabolisme kanker. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 16 &amp; Bab 28.</p>
</details>

<details>
<summary><h3>C. Mutasi Kompleks Remodelasi SWI/SNF (ARID1A/SMARCB1) dan Aktivasi EZH2 Y641</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hilangnya fungsi subunit kompleks remodelasi kromatin BAF/SWI/SNF dan mutasi <em>gain-of-function</em> metiltransferase PRC2 (EZH2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis ketidakseimbangan antagonisme SWI/SNF vs PRC2 dalam memelihara marka H3K27me3 pada promotor gen diferensiasi.</p>
<h4>Poin bahasan</h4><ul><li>Subunit kompleks SWI/SNF (terutama <em>ARID1A</em>, <em>SMARCA4</em>, dan <em>SMARCB1</em>) bermutasi pada lebih dari 20% seluruh kanker manusia.</li><li>Dalam sel sehat, SWI/SNF mengusir kompleks Polycomb (PRC2) dari enhancer aktif; hilangnya SMARCB1 menyebabkan PRC2 mendominasi dan membungkam gen supresor tumor.</li><li>Mutasi heterozigot <em>EZH2</em> Y641 pada limfoma sel B bekerja sinergis dengan EZH2 tipe liar untuk mempercepat konversi H3K27me2 menjadi H3K27me3 secara masif.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>SWI/SNF (BAF)</strong> = kompleks remodelasi kromatin bergantung-ATP; <strong>EZH2</strong> = subunit katalitik metiltransferase H3K27 kompleks PRC2.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Sinergi tipe liar dan mutan Y641: EZH2 WT efisien mengkatalisis H3K27me0 &rarr; me1 &rarr; me2 (k<sub>cat</sub> tinggi untuk me0/me1), sedangkan EZH2 Y641F sangat efisien mengkatalisis H3K27me2 &rarr; me3.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Suatu sel limfoma heterozigot memiliki EZH2 WT dengan laju k<sub>1</sub> (me0&rarr;me2) = 12 menit<sup>-1</sup> dan laju k<sub>2</sub> (me2&rarr;me3) = 0,5 menit<sup>-1</sup>, sedangkan alel mutan EZH2 Y641F memiliki k<sub>1</sub> = 0,2 menit<sup>-1</sup> dan k<sub>2</sub> = 18 menit<sup>-1</sup>. Hitung laju total konversi me2&rarr;me3 pada sel heterozigot (50% WT + 50% mutan) dibanding sel homozigot WT (100% WT).<br><em>Jawab:</em> Sel normal (100% WT): k<sub>eff,me2&rarr;me3</sub> = <strong>0,50 menit<sup>-1</sup></strong>. Sel heterozigot (50% WT + 50% Y641F): k<sub>eff,me2&rarr;me3</sub> = 0,5&times;0,5 + 0,5&times;18 = 0,25 + 9,0 = <strong>9,25 menit<sup>-1</sup></strong> (meningkat <strong>18,5 kali lipat</strong>).<br><em>Latihan:</em> Hitung persentase kontribusi alel mutan Y641F terhadap total laju H3K27me2&rarr;me3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada remodelasi nukleosom dan kinetika H3K27; histologi tumor di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menerapkan mekanisme SWI/SNF (Bab 2C) dan PRC2 (Bab 12D) pada onkogenesis sebelum membahas target obat tazemetostat di Bab 17C. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4.</p>
</details>

<details>
<summary><h3>D. Gangguan Epigenetik Neurologis: Sindrom Rett (MeCP2) dan Sindrom Fragile X (FMR1)</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme mutasi pembaca metilasi DNA MeCP2 pada neuron dan pembungkaman promotor gen <em>FMR1</em> akibat ekspansi triplet CGG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ambang jumlah ulangan CGG yang memicu hipermetilasi de novo promotor <em>FMR1</em> dan menganalisis konsekuensi hilangnya korepresor NCoR/SMRT oleh mutan MeCP2.</p>
<h4>Poin bahasan</h4><ul><li>Protein MeCP2 mengikat DNA termetilasi (mCG dan mCA yang kaya di neuron) melalui domain MBD dan merekrut kompleks korepresor NCoR/SMRT-HDAC3 melalui domain TRD/NID.</li><li>Mutasi pada domain MBD atau NID MeCP2 menyebabkan Sindrom Rett akibat kegagalan regulasi transkripsi gen sinaptik neuron.</li><li>Pada Sindrom Fragile X, ekspansi ulangan CGG di daerah 5'-UTR gen <em>FMR1</em> (&gt;200 ulangan) memicu pembentukan struktur DNA sekunder, perekrutan DNMT3A/B, hipermetilasi CpG, dan pembungkaman transkripsi FMRP.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>MeCP2</strong> = <em>methyl-CpG-binding protein 2</em>; <strong>NID</strong> = <em>NCoR interaction domain</em>; <strong>FMR1</strong> = gen <em>fragile X mental retardation 1</em>; <strong>CGG<sub>n</sub></strong> = jumlah ulangan trinukleotida CGG.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Klasifikasi alel <em>FMR1</em> sesuai jumlah ulangan CGG: Normal (5-44 ulangan), Zona abu-abu (45-54), Premutasi (55-200, mRNA naik namun tak termetilasi), Mutasi penuh (&gt;200, hipermetilasi promotor dan pembungkaman total).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analisis Southern blot/PCR pada sebuah keluarga menunjukkan alel <em>FMR1</em> dengan panjang daerah ulangan CGG bertambah dari normal (30 ulangan = 90 bp) menjadi alel sepanjang 810 bp pada bagian ulangannya saja. Hitung jumlah ulangan CGG alel tersebut, tentukan status metilasi promotornya, dan prediksi arah ekspresi mRNA <em>FMR1</em>.<br><em>Jawab:</em> Jumlah ulangan = 810 bp / 3 bp per triplet = <strong>270 ulangan CGG</strong>. Karena 270 &gt; 200 ulangan (kategori mutasi penuh), daerah promotor dan ulangan CGG mengalami <strong>hipermetilasi CpG masif serta kondensasi H3K9me3</strong>, mengakibatkan <strong>hilangnya transkripsi mRNA FMR1 (ekspresi &approx; 0)</strong>.<br><em>Latihan:</em> Tentukan kategori dan status metilasi untuk alel dengan panjang bagian ulangan 360 bp.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interaksi MeCP2-NCoR dan pembungkaman <em>FMR1</em>; rehabilitasi klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengaitkan pembaca metilasi MBD/MeCP2 (Bab 11D) dan pembungkaman heterokromatin (Bab 12C) pada fungsi neuron. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 19; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>E. Pergeseran Lanskap Epigenetik pada Penuaan dan Model Jam Epigenetik (Epigenetic Clock)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hilangnya integritas heterokromatin (penurunan H3K9me3), pergeseran asetilasi histon, serta model regresi terregulasi jam metilasi DNA Horvath/Hannum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung usia epigenetik (<em>DNAmAge</em>) dari vektor nilai metilasi &beta; menggunakan model linear tertimbang dan menentukan percepatan penuaan (&Delta;Age).</p>
<h4>Poin bahasan</h4><ul><li>Selama penuaan seluler, terjadi erosi heterokromatin konstitutif (berkurangnya H3K9me3 dan HP1), kehilangan histon inti, serta pergeseran metilasi DNA (<em>epigenetic drift</em>).</li><li>Jam epigenetik mengukur metilasi pada ratusan situs CpG terpilih yang berubah secara konsisten terhadap usia kronologis.</li><li>Selisih positif antara usia epigenetik dan usia kronologis berkorelasi dengan stres oksidatif kronis dan penurunan efisiensi perbaikan DNA.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>DNAmAge</strong> = usia epigenetik terprediksi (tahun); <strong>w<sub>i</sub></strong> = bobot regresi situs CpG ke-i; <strong>&beta;<sub>i</sub></strong> = tingkat metilasi situs ke-i; <strong>&Delta;Age</strong> = DNAmAge - Usia Kronologis.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Model jam epigenetik linear sederhana: DNAmAge = &beta;<sub>0</sub> + &Sigma;<sub>i=1..k</sub> w<sub>i</sub>·&beta;<sub>i</sub> (dengan transformasi kalibrasi untuk usia dewasa).</li><li>Percepatan usia epigenetik: &Delta;Age = DNAmAge - Usia<sub>kronologis</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah model jam epigenetik mini 3-lokus memiliki intersep &beta;<sub>0</sub> = 12,0 tahun dengan bobot w<sub>1</sub> = +45,0 (CpG1, ELOVL2), w<sub>2</sub> = +30,0 (CpG2, FHL2), dan w<sub>3</sub> = -20,0 (CpG3, KLF14). Pada sampel seorang individu berusia kronologis 45,0 tahun, terukur &beta;<sub>1</sub> = 0,68, &beta;<sub>2</sub> = 0,42, dan &beta;<sub>3</sub> = 0,25. Hitung DNAmAge dan &Delta;Age.<br><em>Jawab:</em> DNAmAge = 12,0 + (45,0&times;0,68) + (30,0&times;0,42) + (-20,0&times;0,25) = 12,0 + 30,6 + 12,6 - 5,0 = <strong>50,2 tahun</strong>. Percepatan usia &Delta;Age = 50,2 - 45,0 = <strong>+5,2 tahun</strong>.<br><em>Latihan:</em> Hitung DNAmAge bila intervensi gaya hidup menurunkan &beta;<sub>1</sub> menjadi 0,60 dan menaikkan &beta;<sub>3</sub> menjadi 0,30.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pergeseran metilasi DNA dan model jam epigenetik; klaim komersial di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup analisis patologi epigenetik sebelum beralih ke intervensi farmakologi epigenetik di Bab 17. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 20; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 4.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Farmakologi Epigenetik dan Terapi Target Faktor Transkripsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mekanisme inhibitor DNMT (azasitidin/desitabin), inhibitor HDAC (vorinostat/romidepsin), inhibitor BET (JQ1) dan EZH2 (tazemetostat), terapi diferensiasi ATRA/ATO pada PML-RARalfa, serta PROTAC dan pengeditan epigenom dCas9.</p>
<details>
<summary><h3>A. Inhibitor DNMT Generasi Pertama: Mekanisme Kovalen Azasitidin dan Desitabin</h3></summary>
<p><strong>Catatan:</strong> Memeriksa inkorporasi analog nukleosida 5-azasitidin dan 5-aza-2'-deoksisitidin (desitabin) ke dalam DNA serta penjebakan kovalen DNMT1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan distribusi inkorporasi RNA vs DNA antara azasitidin dan desitabin serta menghitung laju penipisan DNMT1 pasca-replikasi.</p>
<h4>Poin bahasan</h4><ul><li>Desitabin (5-aza-dC) dikonversi menjadi dNTP dan hanya masuk ke dalam DNA saat fase S, sedangkan azasitidin (5-aza-CR) masuk terutama ke RNA (~80-90%) dan sebagian ke DNA (~10-20%) setelah reduksi oleh ribonukleotida reduktase.</li><li>Atom nitrogen pada posisi 5 cincin pirimidin analog mencegah pelepasan enzim DNMT1 setelah pembentukan intermediet kovalen dengan residu sistein katalitik.</li><li>Kompleks DNA-DNMT1 yang terjebak secara kovalen mengalami degradasi proteasomal sehingga menyebabkan demetilasi pasif dan reaktivasi gen supresor tumor.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>5-aza-dC</strong> = desitabin; <strong>5-aza-CR</strong> = azasitidin; <strong>DNMT1<sub>bebas</sub></strong> = enzim pemeliharaan metilasi yang tersedia.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Penurunan metilasi pasif per siklus replikasi dengan blokade DNMT1 sempurna (efisiensi inhibisi &eta;): M<sub>n</sub> = M<sub>0</sub>·(1 - 0,5·&eta;)<sup>n</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebuah lokus gen supresor tumor memiliki tingkat metilasi awal M<sub>0</sub> = 0,88 (88%). Sel tumor diobati dengan desitabin yang menghambat aktivitas DNMT1 dengan efisiensi &eta; = 0,90 selama 3 siklus pembelahan sel. Hitung tingkat metilasi tersisa M<sub>3</sub>.<br><em>Jawab:</em> Faktor retensi per siklus = 1 - 0,5 &times; 0,90 = 0,55. Setelah 3 siklus: M<sub>3</sub> = 0,88 &times; (0,55)<sup>3</sup> = 0,88 &times; 0,1664 = <strong>0,146 (14,6%)</strong>.<br><em>Latihan:</em> Berapa siklus pembelahan sel yang dibutuhkan agar M<sub>n</sub> turun di bawah 10% (0,10) bila &eta; = 0,80 dan M<sub>0</sub> = 0,80?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kimia kovalen 5-azapirimidin dan demetilasi pasif; dosis klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menerapkan mekanisme katalitik dan pemeliharaan DNMT1 (Bab 11A dan 11B) ke farmakologi epigenetik sebelum membahas inhibitor HDAC pada Subbab 17B. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 28.</p>
</details>

<details>
<summary><h3>B. Inhibitor HDAC (HDACi): Khelasi Ion Seng oleh Vorinostat (SAHA) dan Romidepsin</h3></summary>
<p><strong>Catatan:</strong> Memeriksa arsitektur farmakofor inhibitor HDAC (gugus pengikat seng, penghubung alifatik, dan tudung permukaan) pada kantong katalitik HDAC kelas I/II.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio hiperasetilasi histon dan penghambatan enzim sesuai nilai IC<sub>50</sub> serta perbedaan mekanisme prodrug disulfida romidepsin.</p>
<h4>Poin bahasan</h4><ul><li>Vorinostat (SAHA) menggunakan gugus asam hidroksamat (-CONHOH) untuk mengkhelat ion Zn<sup>2+</sup> di dasar saluran katalitik HDAC kelas I, II, dan IV.</li><li>Romidepsin adalah peptida siklik alami dengan ikatan disulfida yang direduksi oleh glutation intraseluler menjadi gugus tiol aktif, sangat selektif mengkhelat Zn<sup>2+</sup> pada HDAC kelas I.</li><li>Penghambatan HDAC menggeser kesetimbangan HAT/HDAC menuju hiperasetilasi histon H3/H4, membuka kromatin, dan mengaktifkan gen penghenti siklus sel seperti <em>CDKN1A (p21)</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ZBG</strong> = <em>zinc-binding group</em>; <strong>IC<sub>50</sub></strong> = konsentrasi inhibitor yang menghambat 50% aktivitas HDAC; <strong>K<sub>d,asetil</sub></strong> = peningkatan asetilasi relatif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Aktivitas tersisa HDAC (pendekatan Hill n=1): f<sub>HDAC</sub> = IC<sub>50</sub> / (IC<sub>50</sub> + [HDACi]).</li><li>Kadar asetilasi tunak: [Ac-H]<sub>ss</sub> = k<sub>HAT</sub> / (k<sub>HDAC,maks</sub>·f<sub>HDAC</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Vorinostat menghambat HDAC1 dengan IC<sub>50</sub> = 0,10 &mu;mol/L. Pada kondisi tanpa obat, kesetimbangan menghasilkan tingkat asetilasi histon basal sebesar 10% pada promotor <em>p21</em>. Jika konsentrasi intraseluler vorinostat mencapai 0,40 &mu;mol/L (asumsi laju HAT konstan dan kejenuhan belum tercapai), hitung sisa aktivitas HDAC1 dan faktor kenaikan laju asetilasi bersih.<br><em>Jawab:</em> Sisa aktivitas f<sub>HDAC</sub> = 0,10 / (0,10 + 0,40) = <strong>0,20 (20%)</strong>. Karena laju deasetilasi turun menjadi 1/5 dari semula, rasio [Ac-H]<sub>ss</sub> meningkat <strong>5,0 kali lipat</strong> (sehingga asetilasi naik menuju ~50%).<br><em>Latihan:</em> Hitung konsentrasi vorinostat yang diperlukan untuk menurunkan aktivitas HDAC1 menjadi 10%.</p>
<h4>Batas Cakupan</h4><p>Fokus pada koordinasi Zn<sup>2+</sup> di situs aktif HDAC; efek samping klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan mekanisme katalitik HDAC bergantung-Zn<sup>2+</sup> (Bab 10) dengan terapi target pembaca asetilasi pada Subbab 17C. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21; Kennelly et al. (2023) <em>Harper's</em> Ed. 32 Bab 38.</p>
</details>

<details>
<summary><h3>C. Inhibitor Pembaca Bromodomain BET (JQ1) dan Metiltransferase EZH2 (Tazemetostat)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa blokade kompetitif kantong pengenalan asetil-lisin pada protein BRD4 oleh JQ1 dan inhibisi kompetitif SAM pada EZH2 oleh tazemetostat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung okupansi pengikatan BRD4 pada super-enhancer <em>MYC</em> di bawah kompetisi JQ1 dan memprediksi penurunan H3K27me3 oleh tazemetostat.</p>
<h4>Poin bahasan</h4><ul><li>Protein keluarga BET (seperti BRD4) menggunakan dua bromodomain (BD1 dan BD2) untuk mengikat histon terasetilasi di super-enhancer dan merekrut P-TEFb.</li><li>Molekul kecil JQ1 meniru gugus asetil-lisin dan bersaing secara kompetitif mengikat kantong hidrofobik bromodomain BRD4, mengusir BRD4 dari super-enhancer onkogen <em>MYC</em>.</li><li>Tazemetostat menghambat aktivitas metiltransferase EZH2 secara kompetitif terhadap kofaktor S-adenosilmetionin (SAM), mengembalikan ekspresi gen diferensiasi yang terbungkam H3K27me3.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>BET</strong> = <em>bromodomain and extra-terminal domain</em>; <strong>K<sub>d,AcK</sub></strong> = afinitas BRD4 terhadap histon terasetilasi; <strong>K<sub>i,JQ1</sub></strong> = konstanta inhibisi JQ1.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Penurunan okupansi BRD4 oleh JQ1: &theta;<sub>BRD4-kromatin</sub> = [AcK] / (K<sub>d,AcK</sub>·(1 + [JQ1]/K<sub>i,JQ1</sub>) + [AcK]).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bromodomain BD1 BRD4 berikatan pada histon terasetilasi dengan K<sub>d,AcK</sub> = 5,0 &mu;mol/L (konsentrasi lokal [AcK] = 20 &mu;mol/L pada super-enhancer <em>MYC</em>). Inhibitor JQ1 memiliki K<sub>i,JQ1</sub> = 50 nmol/L (0,050 &mu;mol/L). Hitung fraksi BRD4 yang terikat kromatin sebelum dan sesudah pemberian [JQ1] = 0,50 &mu;mol/L.<br><em>Jawab:</em> Tanpa JQ1: &theta; = 20 / (5,0 + 20) = <strong>0,80 (80,0%)</strong>. Dengan JQ1 (0,50 &mu;mol/L): K<sub>d,app</sub> = 5,0 &times; (1 + 0,50/0,050) = 55 &mu;mol/L &rarr; &theta; = 20 / (55 + 20) = <strong>0,267 (26,7%)</strong> (pengusiran 2/3 BRD4 dari super-enhancer).<br><em>Latihan:</em> Hitung konsentrasi JQ1 yang dibutuhkan untuk menekan okupansi BRD4 di bawah 10%.</p>
<h4>Batas Cakupan</h4><p>Fokus pada blokade pembaca bromodomain dan penulis EZH2; uji klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pembaca bromodomain BRD4 (Bab 10D) dan mutasi EZH2 (Bab 16C) dengan terapi target faktor transkripsi pada Subbab 17D. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21; Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 20.</p>
</details>

<details>
<summary><h3>D. Terapi Diferensiasi ATRA dan Arsenik Trioksida (ATO) untuk Onkoprotein PML-RARalfa</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme sinergis ATRA (melepas korepresor dan memicu transkripsi) dan arsenik trioksida (menginduksi SUMOilasi dan degradasi PML-RARalfa).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju klirens protein fusi PML-RARalfa akibat degradasi terarah oleh jalur SUMO-RNF4-proteasom.</p>
<h4>Poin bahasan</h4><ul><li>Pada konsentrasi farmakologis, ATRA mengikat domain LBD dari PML-RARalfa, melepas kompleks NCoR-HDAC, merekrut koaktivator HAT, dan memulihkan transkripsi diferensiasi granulosit.</li><li>Arsenik trioksida (As<sub>2</sub>O<sub>3</sub>) berikatan langsung dengan residu sistein pada domain jari seng (RING/B-box) bagian PML, menginduksi oligomerisasi dan modifikasi SUMO-2/3.</li><li>Ligase E3 ubiquitin bergantung-SUMO (RNF4) mengenali PML-RARalfa tersumoilasi dan menandainya dengan poliubiquitin Lys48 untuk dihancurkan oleh proteasom 26S.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ATRA</strong> = asam retinoat all-trans; <strong>ATO</strong> = arsenik trioksida (As<sub>2</sub>O<sub>3</sub>); <strong>RNF4</strong> = <em>SUMO-targeted ubiquitin ligase</em> (STUbL).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Peluruhan protein fusi oleh kombinasi ATRA + ATO: [PML-RARalfa](t) = [PML-RARalfa]<sub>0</sub>·exp(-k<sub>deg,terapi</sub>·t).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sebelum terapi, protein PML-RARalfa sangat stabil dengan waktu paruh t<sub>1/2</sub> = 18 jam. Pemberian kombinasi ATRA dan arsenik trioksida memicu degradasi RNF4-proteasomal sehingga waktu paruh memendek menjadi t<sub>1/2</sub> = 1,5 jam. Berapa jam yang dibutuhkan untuk menurunkan kadar PML-RARalfa sebesar 93,75% (tersisa 6,25%)?<br><em>Jawab:</em> Sisa 6,25% = 1/16 = (1/2)<sup>4</sup>, yang setara dengan tepat <strong>4 waktu paruh</strong>. Dengan t<sub>1/2</sub> = 1,5 jam, waktu yang dibutuhkan t = 4 &times; 1,5 = <strong>6,0 jam</strong> (dibanding 72 jam tanpa ATO).<br><em>Latihan:</em> Hitung persentase protein PML-RARalfa yang tersisa setelah 9,0 jam terapi kombinasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pertukaran kompleks transkripsi dan degradasi SUMO; protokol klinis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup kasus PML-RARalfa (Bab 15B) sebagai paradigma keberhasilan penargetan langsung faktor transkripsi sebelum teknologi PROTAC dan dCas9 di Subbab 17E. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 20; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21.</p>
</details>

<details>
<summary><h3>E. Degradasi Faktor Transkripsi via PROTAC dan Pengeditan Epigenom Berbasis dCas9</h3></summary>
<p><strong>Catatan:</strong> Memeriksa strategi mutakhir mengatasi faktor transkripsi 'tak tertarget' menggunakan molekul bifungsional PROTAC/perekat molekuler serta fusi dCas9-p300/DNMT3A/KRAB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis fenomena <em>hook effect</em> pada pembentukan kompleks terner PROTAC dan menghitung efisiensi penyuntingan epigenetik terarah.</p>
<h4>Poin bahasan</h4><ul><li>PROTAC menghubungkan ligan pengikat faktor transkripsi (atau koaktivator BRD4) dengan ligan ligase E3 (CRBN atau VHL) untuk memicu degradasi proteasomal.</li><li>Obat kelas perekat molekuler seperti lenalidomida menginduksi interaksi CRBN dengan faktor transkripsi Ikaros (IKZF1/IKZF3) untuk degradasi selektif pada mieloma multipel.</li><li>Sistem CRISPR terinaktivasi katalitik (dCas9) yang difusikan dengan domain efektor (p300 untuk aktivasi H3K27ac, KRAB untuk represi H3K9me3, atau DNMT3A/TET1) mengubah epigenom pada lokus spesifik tanpa memotong DNA.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PROTAC</strong> = <em>proteolysis-targeting chimera</em>; <strong>dCas9</strong> = Cas9 mati secara katalitik (D10A/H840A); <strong>KRAB</strong> = domain represor perekrut KAP1-SETDB1.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konsentrasi kompleks terner maksimum (efek kait / <em>hook effect</em>) terjadi pada konsentrasi optimal sekitar [PROTAC]<sub>opt</sub> &approx; &radic;(K<sub>d,POI</sub>·K<sub>d,E3</sub>).</li><li>Kelebihan PROTAC jauh di atas [PROTAC]<sub>opt</sub> membentuk dimer biner tak produktif sehingga degradasi justru menurun.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Suatu molekul PROTAC penarget faktor transkripsi memiliki afinitas K<sub>d,POI</sub> = 40 nmol/L terhadap protein target dan K<sub>d,E3</sub> = 90 nmol/L terhadap ligase E3 VHL. Hitung konsentrasi perkiraan [PROTAC]<sub>opt</sub> yang menghasilkan pembentukan kompleks terner maksimal.<br><em>Jawab:</em> [PROTAC]<sub>opt</sub> = &radic;(40 &times; 90) = &radic;3.600 = <strong>60,0 nmol/L</strong>. Pemberian dosis terlalu tinggi (misalnya 5.000 nmol/L) akan memicu <em>hook effect</em> dan menurunkan efisiensi degradasi.<br><em>Latihan:</em> Hitung [PROTAC]<sub>opt</sub> jika modifikasi kimia memperbaiki K<sub>d,POI</sub> menjadi 10 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip kimia-biologi kompleks terner PROTAC dan arsitektur efektor dCas9; metode penghantaran virus in vivo di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teknologi intervensi genetik-epigenetik modern dengan metode pemetaan eksperimental di Bab 18. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8 &amp; Bab 20; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 21.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Metode Eksperimental Karakterisasi Interaksi Protein-DNA dan Lanskap Epigenetik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mengkaji prinsip dan analisis kuantitatif metode eksperimental untuk mengukur afinitas pengikatan faktor transkripsi (EMSA), memetakan okupansi genomik (ChIP-qPCR, ChIP-seq, CUT&RUN), mengidentifikasi kromatin terbuka (ATAC-seq, DNase-seq), mendeteksi metilasi DNA (bisulfite sequencing), serta sintesis terpadu Rumpun Biosinyal dan Regulasi Seluler.</p>
<details>
<summary><h3>A. Electrophoretic Mobility Shift Assay (EMSA) dan Pengukuran Kd Protein-DNA</h3></summary>
<p><strong>Catatan:</strong> Mengulas prinsip pemisahan elektroforesis gel poliakrilamid natif terhadap kompleks protein-DNA dan uji kompetisi spesifisitas sekuens.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan konstanta disosiasi K<sub>d</sub> dari data fraksi DNA terikat pada kurva titrasi EMSA.</p>
<h4>Poin bahasan</h4><ul><li>Kompleks protein-DNA bermigrasi lebih lambat daripada fragmen DNA bebas berlabel radioaktif atau fluoresen dalam gel poliakrilamid non-denaturasi.</li><li>Uji kompetisi dengan DNA tak berlabel (kompetitor spesifik vs non-spesifik) dan uji <em>supershift</em> dengan antibodi memastikan identitas faktor transkripsi yang terikat.</li><li>Pada kondisi [DNA]<sub>total</sub> &lt;&lt; K<sub>d</sub>, konsentrasi protein yang menggeser tepat 50% pita DNA sama dengan nilai K<sub>d</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>EMSA</strong> = <em>electrophoretic mobility shift assay</em>; <strong>f<sub>terikat</sub></strong> = I<sub>kompleks</sub> / (I<sub>kompleks</sub> + I<sub>bebas</sub>); <strong>K<sub>d</sub></strong> = konstanta disosiasi kompleks protein-DNA.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Penentuan fraksi terikat dari densitometri pita gel: f<sub>terikat</sub> = I<sub>tergeser</sub> / (I<sub>tergeser</sub> + I<sub>bebas</sub>).</li><li>Penentuan K<sub>d</sub> (untuk [DNA] &lt;&lt; [P]): K<sub>d</sub> = [P]·(1 - f<sub>terikat</sub>) / f<sub>terikat</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dalam uji EMSA dengan [DNA] = 0,05 nmol/L, penambahan faktor transkripsi sebesar [P] = 12,0 nmol/L menghasilkan intensitas pita kompleks I<sub>tergeser</sub> = 3.000 unit dan pita bebas I<sub>bebas</sub> = 1.000 unit. Hitung f<sub>terikat</sub> dan konstanta disosiasi K<sub>d</sub>.<br><em>Jawab:</em> f<sub>terikat</sub> = 3.000 / (3.000 + 1.000) = <strong>0,75 (75%)</strong>. Dengan asumsi [DNA] &lt;&lt; [P]: K<sub>d</sub> = 12,0 &times; (1 - 0,75) / 0,75 = 12,0 &times; (0,25 / 0,75) = <strong>4,0 nmol/L</strong>.<br><em>Latihan:</em> Hitung fraksi DNA tergeser bila konsentrasi protein diturunkan menjadi 2,0 nmol/L pada nilai K<sub>d</sub> yang sama.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kuantifikasi densitometri dan termodinamika EMSA; protokol pencetakan gel poliakrilamid laboratorium di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan antara uji biokimia in vitro dan pemetaan skala genomik pada Subbab 18B. Rujukan: Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 7; Berg et al. (2019) <em>Biochemistry</em> Ed. 9 Bab 31.</p>
</details>

<details>
<summary><h3>B. Pemetaan Okupansi Genomik: ChIP-qPCR, ChIP-seq, dan CUT&RUN</h3></summary>
<p><strong>Catatan:</strong> Memeriksa imunopresipitasi kromatin berikatan silang (ChIP) dibandingkan metode pemotongan nuklease terarah in situ (CUT&RUN).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung nilai pengayaan (% Input dan <em>fold enrichment</em>) pada data ChIP-qPCR serta mengevaluasi rasio sinyal-terhadap-derau.</p>
<h4>Poin bahasan</h4><ul><li>ChIP menggunakan formaldehida untuk menaut-silangkan protein ke DNA, sonikasi untuk memotong kromatin (200-500 bp), dan antibodi spesifik untuk mengendapkan kompleks protein-DNA target.</li><li>Normalisasi % Input mengoreksi efisiensi penarikan dengan membandingkan Ct sampel IP terhadap fraksi input (misalnya 1% atau 10% total kromatin awal).</li><li>CUT&RUN menggunakan fusi protein A-MNase yang dipandu antibodi untuk memotong DNA tepat di sekitar situs pengikatan faktor transkripsi atau histon di nukleus utuh dengan latar belakang jauh lebih rendah.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ChIP</strong> = <em>chromatin immunoprecipitation</em>; <strong>% Input</strong> = persentase kromatin awal yang berhasil diendapkan; <strong>FE</strong> = <em>fold enrichment</em> terhadap kontrol IgG.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Koreksi input untuk 1% input (faktor pengenceran 100 = log<sub>2</sub>(100) = 6,644 siklus): Ct<sub>Input,terkoreksi</sub> = Ct<sub>1%Input</sub> - 6,644.</li><li>Persentase Input: % Input = 100 &times; 2<sup>(Ct<sub>Input,terkoreksi</sub> - Ct<sub>IP</sub>)</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada uji ChIP-qPCR faktor transkripsi NF-kB di promotor <em>IL6</em>, diperoleh Ct<sub>1%Input</sub> = 24,644, Ct<sub>IP_NFkB</sub> = 21,000, dan Ct<sub>IP_IgG</sub> = 27,000. Hitung % Input untuk IP NF-kB, % Input untuk kontrol IgG, dan <em>fold enrichment</em> spesifiknya.<br><em>Jawab:</em> Ct<sub>Input,terkoreksi</sub> = 24,644 - 6,644 = 18,000. Untuk NF-kB: % Input = 100 &times; 2<sup>(18,000 - 21,000)</sup> = 100 &times; 2<sup>-3</sup> = <strong>12,5%</strong>. Untuk IgG: % Input = 100 &times; 2<sup>(18,000 - 27,000)</sup> = 100 &times; 2<sup>-9</sup> = <strong>0,195%</strong>. Fold enrichment = 12,5 / 0,195 = <strong>64,0 kali lipat</strong>.<br><em>Latihan:</em> Hitung % Input jika Ct<sub>IP</sub> sampel lain adalah 22,000 dengan Ct<sub>1%Input</sub> yang sama.</p>
<h4>Batas Cakupan</h4><p>Membahas desain kontrol, normalisasi qPCR, dan perbandingan resolusi ChIP-seq vs CUT&RUN; alur bioinformatika pemanggilan puncak lanjutan dibahas ringkas.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemetaan pengikatan protein dengan pemetaan aksesibilitas kromatin pada Subbab 18C. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4.</p>
</details>

<details>
<summary><h3>C. Pemetaan Aksesibilitas Kromatin: ATAC-seq dan DNase-seq</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme penyisipan adaptor oleh transposase Tn5 hiperaktif (ATAC-seq) dan pemotongan endonuklease DNase I pada daerah bebas nukleosom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis profil distribusi ukuran fragmen ATAC-seq (bebas nukleosom vs mononukleosom/dinukleosom) serta skor pengayaan TSS.</p>
<h4>Poin bahasan</h4><ul><li>Transposase Tn5 hiperaktif memotong DNA terbuka secara bersamaan menyisipkan adaptor sekuensing (<em>tagmentation</em>) dari hanya 500-50.000 sel.</li><li>Plot ukuran sisipan (<em>insert size</em>) ATAC-seq yang berkualitas menunjukkan puncak berkala: daerah bebas nukleosom (&lt;100 bp), mononukleosom (~200 bp), dan dinukleosom (~400 bp).</li><li>DNase-seq menggunakan endonuklease DNase I untuk mengidentifikasi situs hipersensitif DNase I (DHS) dan jejak kaki (<em>footprinting</em>) faktor transkripsi pada resolusi pasangan basa.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ATAC-seq</strong> = <em>Assay for Transposase-Accessible Chromatin using sequencing</em>; <strong>NFR</strong> = <em>nucleosome-free region</em>; <strong>TSS</strong> = <em>transcription start site</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Skor pengayaan TSS: Ratio = (Kepadatan bacaan rata-rata di &plusmn;50 bp sekitar TSS) / (Kepadatan bacaan latar belakang di &plusmn;1950-2000 bp dari TSS).</li><li>Periodisitas nukleosom: &Delta;L<sub>nukleosom</sub> &approx; 147 bp (inti) + ~35-55 bp (DNA penghubung) &approx; 180-200 bp.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari 10 juta pasang bacaan ATAC-seq yang lolos filter kualitas, terpetakan 4,2 juta fragmen berukuran &lt;100 bp (NFR), 3,6 juta fragmen berukuran 180-240 bp (mononukleosom), 1,2 juta fragmen dinukleosom (360-440 bp), dan sisanya fragmen panjang. Jika kepadatan bacaan pada pusat TSS adalah 480 RPKM dan kepadatan tepi latar (&plusmn;2 kb) adalah 30 RPKM, hitung proporsi fragmen NFR dan skor pengayaan TSS.<br><em>Jawab:</em> Proporsi NFR = 4,2 / 10,0 = <strong>42,0%</strong>. Skor pengayaan TSS = 480 / 30 = <strong>16,0</strong> (memenuhi standar kualitas tinggi &gt; 6-10).<br><em>Latihan:</em> Hitung rasio jumlah fragmen NFR terhadap fragmen mononukleosom pada data tersebut.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip enzimatik Tn5/DNase I dan metrik QC biofisika fragmen; skrip pemrosesan FASTQ/BAM di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengaitkan struktur nukleosom (Bab 2) dengan metode deteksi metilasi DNA pada Subbab 18D. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4.</p>
</details>

<details>
<summary><h3>D. Analisis Metilasi DNA: Bisulfite Sequencing dan Restriksi Sensitif-Metilasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kimia konversi sitosin tidak termetilasi menjadi urasil oleh natrium bisulfit (serta perbedaannya terhadap 5mC dan 5hmC) dan metode enzim HpaII/MspI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persentase metilasi pada setiap posisi CpG dari data pembacaan <em>bisulfite sequencing</em> dan menginterpretasikan pola pita restriksi isoskizomer.</p>
<h4>Poin bahasan</h4><ul><li>Perlakuan natrium bisulfit mendeaminasi sitosin tak termetilasi (C) menjadi urasil (U, terbaca sebagai T saat PCR), sedangkan 5-metilsitosin (5mC) dan 5-hidroksimetilsitosin (5hmC) terlindungi dan tetap terbaca sebagai C.</li><li>Karena bisulfit standar tidak membedakan 5mC dan 5hmC, metode oksidatif bisulfit (oxBS-seq) atau TAB-seq digunakan untuk memisahkan sinyal demetilasi aktif TET.</li><li>Pasangan isoskizomer HpaII dan MspI sama-sama mengenali 5'-CCGG-3', namun HpaII terblokir oleh metilasi CpG internal sedangkan MspI tetap memotong.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>BS-seq</strong> = <em>bisulfite sequencing</em>; <strong>Isoskizomer</strong> = pasangan enzim restriksi dengan situs pengenalan identik tetapi sensitivitas metilasi berbeda; <strong>%mCpG</strong> = C / (C + T) &times; 100%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Persentase metilasi CpG spesifik-lokus: %mCpG = [N<sub>C</sub> / (N<sub>C</sub> + N<sub>T</sub>)] &times; 100%.</li><li>Efisiensi konversi bisulfit (diukur pada sitosin non-CpG / CHH): E<sub>konv</sub> = [N<sub>T,non-CpG</sub> / N<sub>total,non-CpG</sub>] &times; 100%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sekuensing bisulfit pada sekuens referensi 5'-GCAT<strong>CG</strong>ATTC<strong>CG</strong>CT-3' menghasilkan 40 pembacaan. Pada situs CpG pertama terbaca 34 sitosin (C) dan 6 timin (T); pada situs CpG kedua terbaca 8 C dan 32 T; sedangkan pada sitosin non-CpG kontrol (posisi 2 dan 10) dari 80 kejadian terbaca 79 T dan 1 C. Hitung % metilasi kedua situs CpG dan efisiensi konversi bisulfit.<br><em>Jawab:</em> CpG-1: %mCpG<sub>1</sub> = 34 / (34 + 6) = <strong>85,0%</strong>. CpG-2: %mCpG<sub>2</sub> = 8 / (8 + 32) = <strong>20,0%</strong>. Efisiensi konversi bisulfit E<sub>konv</sub> = 79 / 80 = <strong>98,75%</strong> (lolos ambang standar &gt; 98%).<br><em>Latihan:</em> Prediksi apakah fragmen DNA mengandung 5'-CmCGG-3' akan terpotong oleh HpaII dan oleh MspI.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip kimia deaminasi bisulfit dan sensitivitas enzim restriksi; alur perakitan genomik metilom utuh di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi perangkat analisis epigenetik eksperimental sebelum sintesis akhir Rumpun Biosinyal pada Subbab 18E. Rujukan: Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4; Watson et al. (2014) <em>MBOG</em> Ed. 7 Bab 7.</p>
</details>

<details>
<summary><h3>E. Sintesis Terpadu Rumpun Biosinyal dan Regulasi Seluler (Buku 13 sampai Buku 17)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa integrasi menyeluruh antara sinyal reseptor inti (Buku 13), kaskade GPCR dan cAMP-PKA-CREB (Buku 14), jalur RTK-MAPK-PI3K (Buku 15), regulasi metabolik hormon (Buku 16), serta eksekusi transkripsi dan pemodelan epigenetik (Buku 17).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang alur sinyal-ke-kromatin terpadu dan memverifikasi kontribusi kuantitatif setiap lapis regulasi pada respons ekspresi gen.</p>
<h4>Poin bahasan</h4><ul><li>Sinyal ekstraseluler dari GPCR (cAMP &rarr; PKA &rarr; p-CREB-CBP) dan RTK (Ras-ERK &rarr; p-Elk1/Fos) berkonvergensi langsung pada koaktivator HAT dan mediator di enhancer.</li><li>Hormon steroid dan tiroid (Buku 13) bertindak langsung sebagai ligan bagi faktor transkripsi reseptor inti yang menukar korepresor HDAC dengan koaktivator HAT.</li><li>Integrasi profil ChIP-seq (faktor transkripsi), ATAC-seq (aksesibilitas), BS-seq (metilasi), dan RT-qPCR (keluaran mRNA) menutup siklus analisis biosinyal hingga ekspresi gen.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Sumbu Sinyal-Kromatin</strong> = jalur berurutan ligan ekstraseluler &rarr; reseptor (GPCR/RTK/NR) &rarr; kinase/fosfatase &rarr; faktor transkripsi &rarr; koaktivator/kromatin &rarr; laju sintesis k<sub>tx</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Model sintesis laju akhir: k<sub>tx,efektif</sub> = k<sub>basal</sub> + &Delta;k<sub>maks</sub>·&theta;<sub>TF</sub>·&theta;<sub>kromatin terbuka</sub>·(1 - &theta;<sub>metilasi represif</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Suatu gen target respons hormon dan faktor pertumbuhan memiliki k<sub>basal</sub> = 0,5 molekul/menit dan &Delta;k<sub>maks</sub> = 20,0 molekul/menit. Pada sel dengan sinyal aktif (&theta;<sub>TF</sub> = 0,80), kromatin terbuka pasca-asetilasi (&theta;<sub>kromatin</sub> = 0,75), dan metilasi promotor rendah (&theta;<sub>metilasi</sub> = 0,10), hitung k<sub>tx,efektif</sub>. Bandingkan jika promotor gen mengalami hipermetilasi menjadi &theta;<sub>metilasi</sub> = 0,90.<br><em>Jawab:</em> Kondisi promotor aktif: k<sub>tx</sub> = 0,5 + 20,0 &times; 0,80 &times; 0,75 &times; (1 - 0,10) = 0,5 + 10,8 = <strong>11,3 molekul/menit</strong>. Jika promotor terhipermetilasi: k<sub>tx</sub> = 0,5 + 20,0 &times; 0,80 &times; 0,75 &times; (1 - 0,90) = 0,5 + 1,2 = <strong>1,7 molekul/menit</strong> (penekanan transkripsi hampir 7 kali lipat meskipun sinyal reseptor tetap aktif).<br><em>Latihan:</em> Hitung [mRNA]<sub>ss</sub> pada kedua kondisi bila k<sub>deg</sub> = 0,050 menit<sup>-1</sup>.</p>
<h4>Batas Cakupan</h4><p>Merangkum integrasi konseptual dan kuantitatif Buku 13-17 sebagai penutup Rumpun Biosinyal dan Regulasi Seluler.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh Rumpun Biosinyal dan Regulasi Seluler dan menyiapkan transisi ke Rumpun Kimia Medisinal dan Desain Obat (Buku 28). Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 7 &amp; Bab 15; Nelson &amp; Cox (2021) <em>Lehninger</em> Ed. 8 Bab 12 &amp; Bab 28.</p>
</details>

<details>
<summary><h3>F. Integrasi Multi-Omik: Korelasi ChIP-seq, ATAC-seq, dan RNA-seq pada Lokus Target</h3></summary>
<p><strong>Catatan:</strong> Mengulas cara menggabungkan peta okupansi faktor transkripsi, aksesibilitas kromatin, dan keluaran transkriptom secara kuantitatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung koefisien korelasi dan metrik tumpang-tindih puncak regulasi aktif dari tiga lapisan data omik.</p>
<h4>Poin bahasan</h4><ul><li>Puncak ChIP-seq yang tumpang-tindih dengan puncak ATAC-seq dan sinyal H3K27ac menandai enhancer aktif yang benar-benar fungsional.</li><li>Integrasi data dengan RNA-seq membedakan pengikatan faktor transkripsi yang produktif secara transkripsional dari pengikatan pasif.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>FPKM/TPM</strong> = satuan kelimpahan transkrip RNA-seq ternormalisasi; <strong>Jaccard</strong> = indeks tumpang-tindih antar-set puncak genomik.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Indeks Jaccard puncak: J(A,B) = |A &cap; B| / |A &cup; B|.</li><li>Rasio produktivitas enhancer: R<sub>prod</sub> = N<sub>puncak aktif + DE gen</sub> / N<sub>total puncak TF</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari 4.000 puncak ChIP-seq suatu faktor transkripsi, 2.400 puncak tumpang-tindih dengan puncak ATAC-seq terbuka (total puncak ATAC-seq = 12.000). Jika 600 dari puncak tumpang-tindih tersebut berada di sekitar gen yang mengalami perubahan ekspresi signifikan pada RNA-seq, hitung indeks Jaccard antara ChIP-seq dan ATAC-seq serta rasio produktivitas enhancer.<br><em>Jawab:</em> Gabungan |A &cup; B| = 4.000 + 12.000 - 2.400 = 13.600. Indeks Jaccard J = 2.400 / 13.600 = <strong>0,176 (17,6%)</strong>. Rasio produktivitas R<sub>prod</sub> = 600 / 4.000 = <strong>0,150 (15,0%)</strong>.<br><em>Latihan:</em> Hitung rasio produktivitas jika jumlah gen berubah ekspresi meningkat menjadi 1.000.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada logika integrasi kuantitatif antar-dataset regulasi; pemrograman R/Python lanjutan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 18B-18E sebagai penutup metodologis Rumpun Biosinyal. Rujukan: Alberts et al. (2022) <em>MBOC</em> Ed. 7 Bab 8; Allis et al. (2015) <em>Epigenetics</em> Ed. 2 Bab 4.</p>
</details>

</details>
