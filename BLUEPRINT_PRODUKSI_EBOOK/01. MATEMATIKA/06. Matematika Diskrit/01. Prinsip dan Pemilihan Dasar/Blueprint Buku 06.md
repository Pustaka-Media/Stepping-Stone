<h1>Prinsip Sarang Merpati</h1>

<h2>Daftar Bab Buku 06</h2>
<p><strong>Batas Cakupan:</strong> prinsip sarang merpati dasar, generalisasi ceil(N/k), strategi pemilihan wadah, serta pembuktian eksistensi pada bilangan, tanggal, graf, dan barisan. Perhitungan banyak susunan berada di Buku 03-05.</p>
<ol>
<li>Bab 1: Gagasan sarang merpati</li>
<li>Bab 2: Bentuk dasar</li>
<li>Bab 3: Generalisasi sarang merpati</li>
<li>Bab 4: Memilih sarang yang tepat</li>
<li>Bab 5: Sarang merpati pada bilangan</li>
<li>Bab 6: Sarang merpati pada tanggal</li>
<li>Bab 7: Sarang merpati pada graf</li>
<li>Bab 8: Sarang merpati pada barisan</li>
<li>Bab 9: Sarang merpati dengan dua syarat</li>
<li>Bab 10: Kebalikan sarang merpati</li>
<li>Bab 11: Kesalahan umum sarang merpati</li>
<li>Bab 12: Latihan bentuk dasar</li>
<li>Bab 13: Latihan generalisasi</li>
<li>Bab 14: Soal cerita kepastian</li>
<li>Bab 15: Sarang merpati dan pembuktian</li>
<li>Bab 16: Menaksir jumlah minimal</li>
<li>Bab 17: Gabungan sarang dan hitung</li>
<li>Bab 18: Kajian kasus lemari arsip</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan intuisi kepastian saat objek melebihi kapasitas wadah.</p>
<details>
<summary><h3>A. Objek lebih banyak dari sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis objek lebih banyak dari sarang pada laci kaus kaki.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai objek lebih banyak dari sarang untuk kaus kaki/warna di laci kaus kaki (M1).</p>
<h4>Poin bahasan</h4><p>Fokus M1: definisi warna, kuantitas kaus kaki, eksistensi minimal (gagasan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M1: ceil(N/k), wadah k=3 (warna), objek N=7 (kaus kaki di laci kaus kaki).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M1: tetapkan warna k=3, petakan kaus kaki, hitung ceil(7/3)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di laci kaus kaki, 3 warna menampung 4 kaus kaki: pasti ada &gt;=2 kaus kaki sama. Uji 7 warna: minimum objek = 8.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan sarang m|laci kaus|M0]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di laci kaus kaki.</p>
<h4>Keterkaitan</h4><p>Buku 05 -&gt; Bab 1B (M1). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M1: memakai floor bukannya ceil atau menukar kaus kaki dengan warna (laci kaus kaki).</p>
</details>
<details>
<summary><h3>B. Contoh dua sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh dua sarang pada barisan koin.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh dua sarang untuk koin/sisi di barisan koin (M2).</p>
<h4>Poin bahasan</h4><p>Fokus M2: definisi sisi, kuantitas koin, eksistensi minimal (gagasan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M2: ceil(N/k), wadah k=4 (sisi), objek N=14 (koin di barisan koin).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M2: tetapkan sisi k=4, petakan koin, hitung ceil(14/4)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di barisan koin, 4 sisi menampung 5 koin: pasti ada &gt;=2 koin sama. Uji 8 sisi: minimum objek = 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan sarang m|barisan k|M1]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di barisan koin.</p>
<h4>Keterkaitan</h4><p>Bab 1A -&gt; Bab 1C (M2). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M2: memakai floor bukannya ceil atau menukar koin dengan sisi (barisan koin).</p>
</details>
<details>
<summary><h3>C. Kesimpulan yang pasti</h3></summary>
<p><strong>Catatan:</strong> Analisis kesimpulan yang pasti pada bioskop.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai kesimpulan yang pasti untuk penonton/studio di bioskop (M3).</p>
<h4>Poin bahasan</h4><p>Fokus M3: definisi studio, kuantitas penonton, eksistensi minimal (gagasan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M3: ceil(N/k), wadah k=5 (studio), objek N=23 (penonton di bioskop).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M3: tetapkan studio k=5, petakan penonton, hitung ceil(23/5)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di bioskop, 5 studio menampung 6 penonton: pasti ada &gt;=2 penonton sama. Uji 9 studio: minimum objek = 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan sarang m|bioskop|M2]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di bioskop.</p>
<h4>Keterkaitan</h4><p>Bab 1B -&gt; Bab 1D (M3). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M3: memakai floor bukannya ceil atau menukar penonton dengan studio (bioskop).</p>
</details>
<details>
<summary><h3>D. Menilai kegunaan</h3></summary>
<p><strong>Catatan:</strong> Analisis menilai kegunaan pada pabrik kaca.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menilai kegunaan untuk gelas/palet di pabrik kaca (M4).</p>
<h4>Poin bahasan</h4><p>Fokus M4: definisi palet, kuantitas gelas, eksistensi minimal (gagasan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M4: ceil(N/k), wadah k=6 (palet), objek N=31 (gelas di pabrik kaca).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M4: tetapkan palet k=6, petakan gelas, hitung ceil(31/6)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di pabrik kaca, 6 palet menampung 7 gelas: pasti ada &gt;=2 gelas sama. Uji 10 palet: minimum objek = 11.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan sarang m|pabrik ka|M3]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di pabrik kaca.</p>
<h4>Keterkaitan</h4><p>Bab 1C -&gt; Bab 1E (M4). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M4: memakai floor bukannya ceil atau menukar gelas dengan palet (pabrik kaca).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis latihan menentukan sarang pada gudang kain.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai latihan menentukan sarang untuk gulung/motif di gudang kain (M5).</p>
<h4>Poin bahasan</h4><p>Fokus M5: definisi motif, kuantitas gulung, eksistensi minimal (gagasan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M5: ceil(N/k), wadah k=7 (motif), objek N=16 (gulung di gudang kain).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M5: tetapkan motif k=7, petakan gulung, hitung ceil(16/7)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di gudang kain, 7 motif menampung 8 gulung: pasti ada &gt;=2 gulung sama. Uji 11 motif: minimum objek = 12.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan sarang m|gudang ka|M4]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di gudang kain.</p>
<h4>Keterkaitan</h4><p>Bab 1D -&gt; Bab 1F (M5). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M5: memakai floor bukannya ceil atau menukar gulung dengan motif (gudang kain).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada jaringan server.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai memeriksa jumlah objek untuk paket/node di jaringan server (M6).</p>
<h4>Poin bahasan</h4><p>Fokus M6: definisi node, kuantitas paket, eksistensi minimal (gagasan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M6: ceil(N/k), wadah k=8 (node), objek N=27 (paket di jaringan server).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M6: tetapkan node k=8, petakan paket, hitung ceil(27/8)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di jaringan server, 8 node menampung 9 paket: pasti ada &gt;=2 paket sama. Uji 12 node: minimum objek = 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan sarang m|jaringan |M5]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di jaringan server.</p>
<h4>Keterkaitan</h4><p>Bab 1E -&gt; Bab 2 (M6). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M6: memakai floor bukannya ceil atau menukar paket dengan node (jaringan server).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Bentuk dasar</h2></summary>
<p><strong>Catatan:</strong> Merumuskan bentuk dasar prinsip sarang merpati: n+1 objek dalam n wadah.</p>
<details>
<summary><h3>A. N tambah satu objek</h3></summary>
<p><strong>Catatan:</strong> Analisis n tambah satu objek pada gudang paket.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai n tambah satu objek untuk kardus/zona di gudang paket (M7).</p>
<h4>Poin bahasan</h4><p>Inti M7: definisi zona, kuantitas kardus, eksistensi minimal (bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M7: ceil(N/k), wadah k=3 (zona), objek N=16 (kardus di gudang paket).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M7: tetapkan zona k=3, petakan kardus, hitung ceil(16/3)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di gudang paket, 3 zona menampung 4 kardus: pasti ada &gt;=2 kardus sama. Uji 7 zona: minimum objek = 8.</p>
<h4>Batas Cakupan</h4><p>Batas [Bentuk dasar|gudang pa|M6]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di gudang paket.</p>
<h4>Keterkaitan</h4><p>Bab 1 -&gt; Bab 2B (M7). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M7: memakai floor bukannya ceil atau menukar kardus dengan zona (gudang paket).</p>
</details>
<details>
<summary><h3>B. Contoh pasangan kaus kaki</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh pasangan kaus kaki pada rak majalah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh pasangan kaus kaki untuk edisi/tahun di rak majalah (M8).</p>
<h4>Poin bahasan</h4><p>Inti M8: definisi tahun, kuantitas edisi, eksistensi minimal (bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M8: ceil(N/k), wadah k=4 (tahun), objek N=10 (edisi di rak majalah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M8: tetapkan tahun k=4, petakan edisi, hitung ceil(10/4)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di rak majalah, 4 tahun menampung 5 edisi: pasti ada &gt;=2 edisi sama. Uji 8 tahun: minimum objek = 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Bentuk dasar|rak majal|M7]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak majalah.</p>
<h4>Keterkaitan</h4><p>Bab 2A -&gt; Bab 2C (M8). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M8: memakai floor bukannya ceil atau menukar edisi dengan tahun (rak majalah).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada jadwal kuliah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk kelas/slot di jadwal kuliah (M9).</p>
<h4>Poin bahasan</h4><p>Inti M9: definisi slot, kuantitas kelas, eksistensi minimal (bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M9: ceil(N/k), wadah k=5 (slot), objek N=18 (kelas di jadwal kuliah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M9: tetapkan slot k=5, petakan kelas, hitung ceil(18/5)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di jadwal kuliah, 5 slot menampung 6 kelas: pasti ada &gt;=2 kelas sama. Uji 9 slot: minimum objek = 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Bentuk dasar|jadwal ku|M8]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di jadwal kuliah.</p>
<h4>Keterkaitan</h4><p>Bab 2B -&gt; Bab 2D (M9). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M9: memakai floor bukannya ceil atau menukar kelas dengan slot (jadwal kuliah).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada ruang ujian.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk peserta/baris di ruang ujian (M10).</p>
<h4>Poin bahasan</h4><p>Inti M10: definisi baris, kuantitas peserta, eksistensi minimal (bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M10: ceil(N/k), wadah k=6 (baris), objek N=25 (peserta di ruang ujian).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M10: tetapkan baris k=6, petakan peserta, hitung ceil(25/6)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di ruang ujian, 6 baris menampung 7 peserta: pasti ada &gt;=2 peserta sama. Uji 10 baris: minimum objek = 11.</p>
<h4>Batas Cakupan</h4><p>Batas [Bentuk dasar|ruang uji|M9]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di ruang ujian.</p>
<h4>Keterkaitan</h4><p>Bab 2C -&gt; Bab 2E (M10). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M10: memakai floor bukannya ceil atau menukar peserta dengan baris (ruang ujian).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada kotak surat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai memeriksa jumlah objek untuk surat/alamat di kotak surat (M11).</p>
<h4>Poin bahasan</h4><p>Inti M11: definisi alamat, kuantitas surat, eksistensi minimal (bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M11: ceil(N/k), wadah k=7 (alamat), objek N=37 (surat di kotak surat).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M11: tetapkan alamat k=7, petakan surat, hitung ceil(37/7)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di kotak surat, 7 alamat menampung 8 surat: pasti ada &gt;=2 surat sama. Uji 11 alamat: minimum objek = 12.</p>
<h4>Batas Cakupan</h4><p>Batas [Bentuk dasar|kotak sur|M10]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kotak surat.</p>
<h4>Keterkaitan</h4><p>Bab 2D -&gt; Bab 3 (M11). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M11: memakai floor bukannya ceil atau menukar surat dengan alamat (kotak surat).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Generalisasi sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Menaikkan argumen menjadi bentuk umum dengan fungsi langit-langit ceil(N/k).</p>
<details>
<summary><h3>A. Batas atas tiap sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis batas atas tiap sarang pada kolam ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai batas atas tiap sarang untuk ikan/keramba di kolam ikan (M13).</p>
<h4>Poin bahasan</h4><p>Sorotan M13: definisi keramba, kuantitas ikan, eksistensi minimal (generalisasi sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M13: ceil(N/k), wadah k=3 (keramba), objek N=13 (ikan di kolam ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M13: tetapkan keramba k=3, petakan ikan, hitung ceil(13/3)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi kolam ikan: 13 ikan pada 3 keramba menjamin ceil(13/3)=5. Soal r=4, k=3: N_min=3(3)+1=10.</p>
<h4>Batas Cakupan</h4><p>Batas [Generalisasi sar|kolam ika|M12]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kolam ikan.</p>
<h4>Keterkaitan</h4><p>Bab 2 -&gt; Bab 3B (M13). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M13: memakai floor bukannya ceil atau menukar ikan dengan keramba (kolam ikan).</p>
</details>
<details>
<summary><h3>B. Contoh k objek per sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh k objek per sarang pada laci kaus kaki.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh k objek per sarang untuk kaus kaki/warna di laci kaus kaki (M14).</p>
<h4>Poin bahasan</h4><p>Sorotan M14: definisi warna, kuantitas kaus kaki, eksistensi minimal (generalisasi sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M14: ceil(N/k), wadah k=4 (warna), objek N=22 (kaus kaki di laci kaus kaki).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M14: tetapkan warna k=4, petakan kaus kaki, hitung ceil(22/4)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi laci kaus kaki: 22 kaus kaki pada 4 warna menjamin ceil(22/4)=6. Soal r=5, k=4: N_min=4(4)+1=17.</p>
<h4>Batas Cakupan</h4><p>Batas [Generalisasi sar|laci kaus|M13]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di laci kaus kaki.</p>
<h4>Keterkaitan</h4><p>Bab 3A -&gt; Bab 3C (M14). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M14: memakai floor bukannya ceil atau menukar kaus kaki dengan warna (laci kaus kaki).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada barisan koin.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk koin/sisi di barisan koin (M15).</p>
<h4>Poin bahasan</h4><p>Sorotan M15: definisi sisi, kuantitas koin, eksistensi minimal (generalisasi sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M15: ceil(N/k), wadah k=5 (sisi), objek N=13 (koin di barisan koin).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M15: tetapkan sisi k=5, petakan koin, hitung ceil(13/5)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi barisan koin: 13 koin pada 5 sisi menjamin ceil(13/5)=3. Soal r=2, k=5: N_min=5(1)+1=6.</p>
<h4>Batas Cakupan</h4><p>Batas [Generalisasi sar|barisan k|M14]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di barisan koin.</p>
<h4>Keterkaitan</h4><p>Bab 3B -&gt; Bab 3D (M15). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M15: memakai floor bukannya ceil atau menukar koin dengan sisi (barisan koin).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada bioskop.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk penonton/studio di bioskop (M16).</p>
<h4>Poin bahasan</h4><p>Sorotan M16: definisi studio, kuantitas penonton, eksistensi minimal (generalisasi sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M16: ceil(N/k), wadah k=6 (studio), objek N=19 (penonton di bioskop).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M16: tetapkan studio k=6, petakan penonton, hitung ceil(19/6)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi bioskop: 19 penonton pada 6 studio menjamin ceil(19/6)=4. Soal r=3, k=6: N_min=6(2)+1=13.</p>
<h4>Batas Cakupan</h4><p>Batas [Generalisasi sar|bioskop|M15]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di bioskop.</p>
<h4>Keterkaitan</h4><p>Bab 3C -&gt; Bab 3E (M16). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M16: memakai floor bukannya ceil atau menukar penonton dengan studio (bioskop).</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan simpulan pada pabrik kaca.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai menuliskan simpulan untuk gelas/palet di pabrik kaca (M17).</p>
<h4>Poin bahasan</h4><p>Sorotan M17: definisi palet, kuantitas gelas, eksistensi minimal (generalisasi sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M17: ceil(N/k), wadah k=7 (palet), objek N=30 (gelas di pabrik kaca).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M17: tetapkan palet k=7, petakan gelas, hitung ceil(30/7)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi pabrik kaca: 30 gelas pada 7 palet menjamin ceil(30/7)=5. Soal r=4, k=7: N_min=7(3)+1=22.</p>
<h4>Batas Cakupan</h4><p>Batas [Generalisasi sar|pabrik ka|M16]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di pabrik kaca.</p>
<h4>Keterkaitan</h4><p>Bab 3D -&gt; Bab 4 (M17). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M17: memakai floor bukannya ceil atau menukar gelas dengan palet (pabrik kaca).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Memilih sarang yang tepat</h2></summary>
<p><strong>Catatan:</strong> Melatih ketepatan memilih objek dan sarang agar argumen langsung bekerja.</p>
<details>
<summary><h3>A. Menentukan pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Analisis menentukan pengelompokan pada kebun apel.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai menentukan pengelompokan untuk apel/peti di kebun apel (M19).</p>
<h4>Poin bahasan</h4><p>Materi M19: definisi peti, kuantitas apel, eksistensi minimal (memilih sarang yang tepat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M19: ceil(N/k), wadah k=3 (peti), objek N=10 (apel di kebun apel).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M19: tetapkan peti k=3, petakan apel, hitung ceil(10/3)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kebun apel: N=10, k=3 peti -&gt; ceil=4. Tentukan batas minimal bagi 3 apel/sarang: kunci 7.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih sarang y|kebun ape|M18]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kebun apel.</p>
<h4>Keterkaitan</h4><p>Bab 3 -&gt; Bab 4B (M19). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M19: memakai floor bukannya ceil atau menukar apel dengan peti (kebun apel).</p>
</details>
<details>
<summary><h3>B. Contoh bulan lahir</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh bulan lahir pada gudang paket.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh bulan lahir untuk kardus/zona di gudang paket (M20).</p>
<h4>Poin bahasan</h4><p>Materi M20: definisi zona, kuantitas kardus, eksistensi minimal (memilih sarang yang tepat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M20: ceil(N/k), wadah k=4 (zona), objek N=18 (kardus di gudang paket).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M20: tetapkan zona k=4, petakan kardus, hitung ceil(18/4)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus gudang paket: N=18, k=4 zona -&gt; ceil=5. Tentukan batas minimal bagi 4 kardus/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih sarang y|gudang pa|M19]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di gudang paket.</p>
<h4>Keterkaitan</h4><p>Bab 4A -&gt; Bab 4C (M20). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M20: memakai floor bukannya ceil atau menukar kardus dengan zona (gudang paket).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada rak majalah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk edisi/tahun di rak majalah (M21).</p>
<h4>Poin bahasan</h4><p>Materi M21: definisi tahun, kuantitas edisi, eksistensi minimal (memilih sarang yang tepat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M21: ceil(N/k), wadah k=5 (tahun), objek N=28 (edisi di rak majalah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M21: tetapkan tahun k=5, petakan edisi, hitung ceil(28/5)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus rak majalah: N=28, k=5 tahun -&gt; ceil=6. Tentukan batas minimal bagi 5 edisi/sarang: kunci 21.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih sarang y|rak majal|M20]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak majalah.</p>
<h4>Keterkaitan</h4><p>Bab 4B -&gt; Bab 4D (M21). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M21: memakai floor bukannya ceil atau menukar edisi dengan tahun (rak majalah).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada jadwal kuliah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk kelas/slot di jadwal kuliah (M22).</p>
<h4>Poin bahasan</h4><p>Materi M22: definisi slot, kuantitas kelas, eksistensi minimal (memilih sarang yang tepat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M22: ceil(N/k), wadah k=6 (slot), objek N=13 (kelas di jadwal kuliah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M22: tetapkan slot k=6, petakan kelas, hitung ceil(13/6)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus jadwal kuliah: N=13, k=6 slot -&gt; ceil=3. Tentukan batas minimal bagi 2 kelas/sarang: kunci 7.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih sarang y|jadwal ku|M21]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di jadwal kuliah.</p>
<h4>Keterkaitan</h4><p>Bab 4C -&gt; Bab 4E (M22). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M22: memakai floor bukannya ceil atau menukar kelas dengan slot (jadwal kuliah).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis latihan menentukan sarang pada ruang ujian.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai latihan menentukan sarang untuk peserta/baris di ruang ujian (M23).</p>
<h4>Poin bahasan</h4><p>Materi M23: definisi baris, kuantitas peserta, eksistensi minimal (memilih sarang yang tepat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M23: ceil(N/k), wadah k=7 (baris), objek N=23 (peserta di ruang ujian).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M23: tetapkan baris k=7, petakan peserta, hitung ceil(23/7)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus ruang ujian: N=23, k=7 baris -&gt; ceil=4. Tentukan batas minimal bagi 3 peserta/sarang: kunci 15.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih sarang y|ruang uji|M22]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di ruang ujian.</p>
<h4>Keterkaitan</h4><p>Bab 4D -&gt; Bab 4F (M23). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M23: memakai floor bukannya ceil atau menukar peserta dengan baris (ruang ujian).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada kotak surat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai memeriksa jumlah objek untuk surat/alamat di kotak surat (M24).</p>
<h4>Poin bahasan</h4><p>Materi M24: definisi alamat, kuantitas surat, eksistensi minimal (memilih sarang yang tepat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M24: ceil(N/k), wadah k=8 (alamat), objek N=35 (surat di kotak surat).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M24: tetapkan alamat k=8, petakan surat, hitung ceil(35/8)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kotak surat: N=35, k=8 alamat -&gt; ceil=5. Tentukan batas minimal bagi 4 surat/sarang: kunci 25.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih sarang y|kotak sur|M23]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kotak surat.</p>
<h4>Keterkaitan</h4><p>Bab 4E -&gt; Bab 5 (M24). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M24: memakai floor bukannya ceil atau menukar surat dengan alamat (kotak surat).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Sarang merpati pada bilangan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan modulo dan kelas residu bilangan bulat sebagai sarang.</p>
<details>
<summary><h3>A. Membagi menurut sisa</h3></summary>
<p><strong>Catatan:</strong> Analisis membagi menurut sisa pada kalender lahir.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai membagi menurut sisa untuk orang/bulan di kalender lahir (M25).</p>
<h4>Poin bahasan</h4><p>Uraian M25: definisi bulan, kuantitas orang, eksistensi minimal (sarang merpati pada bilangan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M25: ceil(N/k), wadah k=3 (bulan), objek N=7 (orang di kalender lahir).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M25: tetapkan bulan k=3, petakan orang, hitung ceil(7/3)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo 3 di kalender lahir: ambil 4 orang, pasti dua punya sisa sama (selisih kelipatan 3). Uji mod 5: kunci 6.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|kalender |M24]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kalender lahir.</p>
<h4>Keterkaitan</h4><p>Bab 4 -&gt; Bab 5B (M25). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M25: memakai floor bukannya ceil atau menukar orang dengan bulan (kalender lahir).</p>
</details>
<details>
<summary><h3>B. Contoh bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh bilangan bulat pada kolam ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh bilangan bulat untuk ikan/keramba di kolam ikan (M26).</p>
<h4>Poin bahasan</h4><p>Uraian M26: definisi keramba, kuantitas ikan, eksistensi minimal (sarang merpati pada bilangan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M26: ceil(N/k), wadah k=4 (keramba), objek N=14 (ikan di kolam ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M26: tetapkan keramba k=4, petakan ikan, hitung ceil(14/4)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo 4 di kolam ikan: ambil 5 ikan, pasti dua punya sisa sama (selisih kelipatan 4). Uji mod 6: kunci 7.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|kolam ika|M25]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kolam ikan.</p>
<h4>Keterkaitan</h4><p>Bab 5A -&gt; Bab 5C (M26). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M26: memakai floor bukannya ceil atau menukar ikan dengan keramba (kolam ikan).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada laci kaus kaki.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk kaus kaki/warna di laci kaus kaki (M27).</p>
<h4>Poin bahasan</h4><p>Uraian M27: definisi warna, kuantitas kaus kaki, eksistensi minimal (sarang merpati pada bilangan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M27: ceil(N/k), wadah k=5 (warna), objek N=23 (kaus kaki di laci kaus kaki).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M27: tetapkan warna k=5, petakan kaus kaki, hitung ceil(23/5)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo 5 di laci kaus kaki: ambil 6 kaus kaki, pasti dua punya sisa sama (selisih kelipatan 5). Uji mod 7: kunci 8.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|laci kaus|M26]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di laci kaus kaki.</p>
<h4>Keterkaitan</h4><p>Bab 5B -&gt; Bab 5D (M27). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M27: memakai floor bukannya ceil atau menukar kaus kaki dengan warna (laci kaus kaki).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada barisan koin.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk koin/sisi di barisan koin (M28).</p>
<h4>Poin bahasan</h4><p>Uraian M28: definisi sisi, kuantitas koin, eksistensi minimal (sarang merpati pada bilangan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M28: ceil(N/k), wadah k=6 (sisi), objek N=31 (koin di barisan koin).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M28: tetapkan sisi k=6, petakan koin, hitung ceil(31/6)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo 6 di barisan koin: ambil 7 koin, pasti dua punya sisa sama (selisih kelipatan 6). Uji mod 8: kunci 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|barisan k|M27]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di barisan koin.</p>
<h4>Keterkaitan</h4><p>Bab 5C -&gt; Bab 5E (M28). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M28: memakai floor bukannya ceil atau menukar koin dengan sisi (barisan koin).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada bioskop.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai memeriksa jumlah objek untuk penonton/studio di bioskop (M29).</p>
<h4>Poin bahasan</h4><p>Uraian M29: definisi studio, kuantitas penonton, eksistensi minimal (sarang merpati pada bilangan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M29: ceil(N/k), wadah k=7 (studio), objek N=16 (penonton di bioskop).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M29: tetapkan studio k=7, petakan penonton, hitung ceil(16/7)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo 7 di bioskop: ambil 8 penonton, pasti dua punya sisa sama (selisih kelipatan 7). Uji mod 9: kunci 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|bioskop|M28]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di bioskop.</p>
<h4>Keterkaitan</h4><p>Bab 5D -&gt; Bab 6 (M29). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M29: memakai floor bukannya ceil atau menukar penonton dengan studio (bioskop).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Sarang merpati pada tanggal</h2></summary>
<p><strong>Catatan:</strong> Menggunakan bulan, hari dalam pekan, dan tanggal sebagai wadah waktu.</p>
<details>
<summary><h3>A. Contoh hari dalam satu tahun</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh hari dalam satu tahun pada lift gedung.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai contoh hari dalam satu tahun untuk pegawai/lantai di lift gedung (M31).</p>
<h4>Poin bahasan</h4><p>Fokus M31: definisi lantai, kuantitas pegawai, eksistensi minimal (sarang merpati pada tanggal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M31: ceil(N/k), wadah k=3 (lantai), objek N=16 (pegawai di lift gedung).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M31: tetapkan lantai k=3, petakan pegawai, hitung ceil(16/3)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Wadah waktu lift gedung: 13 pegawai dalam 12 bulan menjamin &gt;=2 sebulan. Uji 5 pegawai sebulan: min 12(4)+1=49.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|lift gedu|M30]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lift gedung.</p>
<h4>Keterkaitan</h4><p>Bab 5 -&gt; Bab 6B (M31). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M31: memakai floor bukannya ceil atau menukar pegawai dengan lantai (lift gedung).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada kebun apel.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai memeriksa hasil untuk apel/peti di kebun apel (M32).</p>
<h4>Poin bahasan</h4><p>Fokus M32: definisi peti, kuantitas apel, eksistensi minimal (sarang merpati pada tanggal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M32: ceil(N/k), wadah k=4 (peti), objek N=10 (apel di kebun apel).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M32: tetapkan peti k=4, petakan apel, hitung ceil(10/4)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Wadah waktu kebun apel: 13 apel dalam 12 bulan menjamin &gt;=2 sebulan. Uji 2 apel sebulan: min 12(1)+1=13.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|kebun ape|M31]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kebun apel.</p>
<h4>Keterkaitan</h4><p>Bab 6A -&gt; Bab 6C (M32). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M32: memakai floor bukannya ceil atau menukar apel dengan peti (kebun apel).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada gudang paket.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai menyimpulkan untuk kardus/zona di gudang paket (M33).</p>
<h4>Poin bahasan</h4><p>Fokus M33: definisi zona, kuantitas kardus, eksistensi minimal (sarang merpati pada tanggal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M33: ceil(N/k), wadah k=5 (zona), objek N=18 (kardus di gudang paket).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M33: tetapkan zona k=5, petakan kardus, hitung ceil(18/5)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Wadah waktu gudang paket: 13 kardus dalam 12 bulan menjamin &gt;=2 sebulan. Uji 3 kardus sebulan: min 12(2)+1=25.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|gudang pa|M32]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di gudang paket.</p>
<h4>Keterkaitan</h4><p>Bab 6B -&gt; Bab 6D (M33). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M33: memakai floor bukannya ceil atau menukar kardus dengan zona (gudang paket).</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan rapi pada rak majalah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menuliskan rapi untuk edisi/tahun di rak majalah (M34).</p>
<h4>Poin bahasan</h4><p>Fokus M34: definisi tahun, kuantitas edisi, eksistensi minimal (sarang merpati pada tanggal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M34: ceil(N/k), wadah k=6 (tahun), objek N=25 (edisi di rak majalah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M34: tetapkan tahun k=6, petakan edisi, hitung ceil(25/6)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Wadah waktu rak majalah: 13 edisi dalam 12 bulan menjamin &gt;=2 sebulan. Uji 4 edisi sebulan: min 12(3)+1=37.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|rak majal|M33]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak majalah.</p>
<h4>Keterkaitan</h4><p>Bab 6C -&gt; Bab 6E (M34). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M34: memakai floor bukannya ceil atau menukar edisi dengan tahun (rak majalah).</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan simpulan pada jadwal kuliah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai menuliskan simpulan untuk kelas/slot di jadwal kuliah (M35).</p>
<h4>Poin bahasan</h4><p>Fokus M35: definisi slot, kuantitas kelas, eksistensi minimal (sarang merpati pada tanggal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M35: ceil(N/k), wadah k=7 (slot), objek N=37 (kelas di jadwal kuliah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M35: tetapkan slot k=7, petakan kelas, hitung ceil(37/7)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Wadah waktu jadwal kuliah: 13 kelas dalam 12 bulan menjamin &gt;=2 sebulan. Uji 5 kelas sebulan: min 12(4)+1=49.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|jadwal ku|M34]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di jadwal kuliah.</p>
<h4>Keterkaitan</h4><p>Bab 6D -&gt; Bab 7 (M35). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M35: memakai floor bukannya ceil atau menukar kelas dengan slot (jadwal kuliah).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Sarang merpati pada graf</h2></summary>
<p><strong>Catatan:</strong> Membuktikan adanya simpul berderajat sama dalam graf sederhana.</p>
<details>
<summary><h3>A. Derajat simpul sebagai sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis derajat simpul sebagai sarang pada meja kafe.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai derajat simpul sebagai sarang untuk gelas/nampan di meja kafe (M37).</p>
<h4>Poin bahasan</h4><p>Inti M37: definisi nampan, kuantitas gelas, eksistensi minimal (sarang merpati pada graf).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M37: ceil(N/k), wadah k=3 (nampan), objek N=13 (gelas di meja kafe).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M37: tetapkan nampan k=3, petakan gelas, hitung ceil(13/3)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 5 simpul (meja kafe): derajat 0..4 tak bisa memuat 0 dan 4 bareng, jadi ada &gt;=2 simpul berderajat sama.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|meja kafe|M36]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di meja kafe.</p>
<h4>Keterkaitan</h4><p>Bab 6 -&gt; Bab 7B (M37). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M37: memakai floor bukannya ceil atau menukar gelas dengan nampan (meja kafe).</p>
</details>
<details>
<summary><h3>B. Contoh graf kecil</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh graf kecil pada kalender lahir.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh graf kecil untuk orang/bulan di kalender lahir (M38).</p>
<h4>Poin bahasan</h4><p>Inti M38: definisi bulan, kuantitas orang, eksistensi minimal (sarang merpati pada graf).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M38: ceil(N/k), wadah k=4 (bulan), objek N=22 (orang di kalender lahir).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M38: tetapkan bulan k=4, petakan orang, hitung ceil(22/4)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 6 simpul (kalender lahir): derajat 0..5 tak bisa memuat 0 dan 5 bareng, jadi ada &gt;=2 simpul berderajat sama.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|kalender |M37]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kalender lahir.</p>
<h4>Keterkaitan</h4><p>Bab 7A -&gt; Bab 7C (M38). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M38: memakai floor bukannya ceil atau menukar orang dengan bulan (kalender lahir).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada kolam ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk ikan/keramba di kolam ikan (M39).</p>
<h4>Poin bahasan</h4><p>Inti M39: definisi keramba, kuantitas ikan, eksistensi minimal (sarang merpati pada graf).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M39: ceil(N/k), wadah k=5 (keramba), objek N=13 (ikan di kolam ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M39: tetapkan keramba k=5, petakan ikan, hitung ceil(13/5)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 7 simpul (kolam ikan): derajat 0..6 tak bisa memuat 0 dan 6 bareng, jadi ada &gt;=2 simpul berderajat sama.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|kolam ika|M38]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kolam ikan.</p>
<h4>Keterkaitan</h4><p>Bab 7B -&gt; Bab 7D (M39). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M39: memakai floor bukannya ceil atau menukar ikan dengan keramba (kolam ikan).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada laci kaus kaki.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk kaus kaki/warna di laci kaus kaki (M40).</p>
<h4>Poin bahasan</h4><p>Inti M40: definisi warna, kuantitas kaus kaki, eksistensi minimal (sarang merpati pada graf).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M40: ceil(N/k), wadah k=6 (warna), objek N=19 (kaus kaki di laci kaus kaki).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M40: tetapkan warna k=6, petakan kaus kaki, hitung ceil(19/6)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 8 simpul (laci kaus kaki): derajat 0..7 tak bisa memuat 0 dan 7 bareng, jadi ada &gt;=2 simpul berderajat sama.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|laci kaus|M39]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di laci kaus kaki.</p>
<h4>Keterkaitan</h4><p>Bab 7C -&gt; Bab 7E (M40). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M40: memakai floor bukannya ceil atau menukar kaus kaki dengan warna (laci kaus kaki).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis latihan menentukan sarang pada barisan koin.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai latihan menentukan sarang untuk koin/sisi di barisan koin (M41).</p>
<h4>Poin bahasan</h4><p>Inti M41: definisi sisi, kuantitas koin, eksistensi minimal (sarang merpati pada graf).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M41: ceil(N/k), wadah k=7 (sisi), objek N=30 (koin di barisan koin).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M41: tetapkan sisi k=7, petakan koin, hitung ceil(30/7)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul (barisan koin): derajat 0..3 tak bisa memuat 0 dan 3 bareng, jadi ada &gt;=2 simpul berderajat sama.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|barisan k|M40]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di barisan koin.</p>
<h4>Keterkaitan</h4><p>Bab 7D -&gt; Bab 7F (M41). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M41: memakai floor bukannya ceil atau menukar koin dengan sisi (barisan koin).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada bioskop.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai memeriksa jumlah objek untuk penonton/studio di bioskop (M42).</p>
<h4>Poin bahasan</h4><p>Inti M42: definisi studio, kuantitas penonton, eksistensi minimal (sarang merpati pada graf).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M42: ceil(N/k), wadah k=8 (studio), objek N=43 (penonton di bioskop).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M42: tetapkan studio k=8, petakan penonton, hitung ceil(43/8)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 5 simpul (bioskop): derajat 0..4 tak bisa memuat 0 dan 4 bareng, jadi ada &gt;=2 simpul berderajat sama.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|bioskop|M41]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di bioskop.</p>
<h4>Keterkaitan</h4><p>Bab 7E -&gt; Bab 8 (M42). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M42: memakai floor bukannya ceil atau menukar penonton dengan studio (bioskop).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Sarang merpati pada barisan</h2></summary>
<p><strong>Catatan:</strong> Menemukan sifat keteraturan dalam barisan bilangan dan subbarisan.</p>
<details>
<summary><h3>A. Dua suku berbagi sifat</h3></summary>
<p><strong>Catatan:</strong> Analisis dua suku berbagi sifat pada apotek.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai dua suku berbagi sifat untuk resep/loket di apotek (M43).</p>
<h4>Poin bahasan</h4><p>Sorotan M43: definisi loket, kuantitas resep, eksistensi minimal (sarang merpati pada barisan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M43: ceil(N/k), wadah k=3 (loket), objek N=10 (resep di apotek).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M43: tetapkan loket k=3, petakan resep, hitung ceil(10/3)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus apotek: N=10, k=3 loket -&gt; ceil=4. Tentukan batas minimal bagi 3 resep/sarang: kunci 7.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|apotek|M42]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di apotek.</p>
<h4>Keterkaitan</h4><p>Bab 7 -&gt; Bab 8B (M43). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M43: memakai floor bukannya ceil atau menukar resep dengan loket (apotek).</p>
</details>
<details>
<summary><h3>B. Contoh barisan</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh barisan pada lift gedung.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh barisan untuk pegawai/lantai di lift gedung (M44).</p>
<h4>Poin bahasan</h4><p>Sorotan M44: definisi lantai, kuantitas pegawai, eksistensi minimal (sarang merpati pada barisan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M44: ceil(N/k), wadah k=4 (lantai), objek N=18 (pegawai di lift gedung).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M44: tetapkan lantai k=4, petakan pegawai, hitung ceil(18/4)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus lift gedung: N=18, k=4 lantai -&gt; ceil=5. Tentukan batas minimal bagi 4 pegawai/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|lift gedu|M43]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lift gedung.</p>
<h4>Keterkaitan</h4><p>Bab 8A -&gt; Bab 8C (M44). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M44: memakai floor bukannya ceil atau menukar pegawai dengan lantai (lift gedung).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada kebun apel.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk apel/peti di kebun apel (M45).</p>
<h4>Poin bahasan</h4><p>Sorotan M45: definisi peti, kuantitas apel, eksistensi minimal (sarang merpati pada barisan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M45: ceil(N/k), wadah k=5 (peti), objek N=28 (apel di kebun apel).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M45: tetapkan peti k=5, petakan apel, hitung ceil(28/5)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kebun apel: N=28, k=5 peti -&gt; ceil=6. Tentukan batas minimal bagi 5 apel/sarang: kunci 21.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|kebun ape|M44]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kebun apel.</p>
<h4>Keterkaitan</h4><p>Bab 8B -&gt; Bab 8D (M45). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M45: memakai floor bukannya ceil atau menukar apel dengan peti (kebun apel).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada gudang paket.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk kardus/zona di gudang paket (M46).</p>
<h4>Poin bahasan</h4><p>Sorotan M46: definisi zona, kuantitas kardus, eksistensi minimal (sarang merpati pada barisan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M46: ceil(N/k), wadah k=6 (zona), objek N=13 (kardus di gudang paket).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M46: tetapkan zona k=6, petakan kardus, hitung ceil(13/6)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus gudang paket: N=13, k=6 zona -&gt; ceil=3. Tentukan batas minimal bagi 2 kardus/sarang: kunci 7.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|gudang pa|M45]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di gudang paket.</p>
<h4>Keterkaitan</h4><p>Bab 8C -&gt; Bab 8E (M46). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M46: memakai floor bukannya ceil atau menukar kardus dengan zona (gudang paket).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada rak majalah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai memeriksa jumlah objek untuk edisi/tahun di rak majalah (M47).</p>
<h4>Poin bahasan</h4><p>Sorotan M47: definisi tahun, kuantitas edisi, eksistensi minimal (sarang merpati pada barisan).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M47: ceil(N/k), wadah k=7 (tahun), objek N=23 (edisi di rak majalah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M47: tetapkan tahun k=7, petakan edisi, hitung ceil(23/7)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus rak majalah: N=23, k=7 tahun -&gt; ceil=4. Tentukan batas minimal bagi 3 edisi/sarang: kunci 15.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati p|rak majal|M46]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak majalah.</p>
<h4>Keterkaitan</h4><p>Bab 8D -&gt; Bab 9 (M47). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M47: memakai floor bukannya ceil atau menukar edisi dengan tahun (rak majalah).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Sarang merpati dengan dua syarat</h2></summary>
<p><strong>Catatan:</strong> Memadukan dua atribut sekaligus dengan hasil kali wadah sebagai sarang.</p>
<details>
<summary><h3>A. Gabungan dua pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Analisis gabungan dua pengelompokan pada papan catur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai gabungan dua pengelompokan untuk bidak/petak di papan catur (M49).</p>
<h4>Poin bahasan</h4><p>Materi M49: definisi petak, kuantitas bidak, eksistensi minimal (sarang merpati dengan dua syarat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M49: ceil(N/k), wadah k=3 (petak), objek N=7 (bidak di papan catur).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M49: tetapkan petak k=3, petakan bidak, hitung ceil(7/3)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus papan catur: N=7, k=3 petak -&gt; ceil=3. Tentukan batas minimal bagi 2 bidak/sarang: kunci 4.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|papan cat|M48]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di papan catur.</p>
<h4>Keterkaitan</h4><p>Bab 8 -&gt; Bab 9B (M49). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M49: memakai floor bukannya ceil atau menukar bidak dengan petak (papan catur).</p>
</details>
<details>
<summary><h3>B. Contoh dua sifat</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh dua sifat pada meja kafe.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh dua sifat untuk gelas/nampan di meja kafe (M50).</p>
<h4>Poin bahasan</h4><p>Materi M50: definisi nampan, kuantitas gelas, eksistensi minimal (sarang merpati dengan dua syarat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M50: ceil(N/k), wadah k=4 (nampan), objek N=14 (gelas di meja kafe).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M50: tetapkan nampan k=4, petakan gelas, hitung ceil(14/4)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus meja kafe: N=14, k=4 nampan -&gt; ceil=4. Tentukan batas minimal bagi 3 gelas/sarang: kunci 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|meja kafe|M49]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di meja kafe.</p>
<h4>Keterkaitan</h4><p>Bab 9A -&gt; Bab 9C (M50). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M50: memakai floor bukannya ceil atau menukar gelas dengan nampan (meja kafe).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada kalender lahir.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk orang/bulan di kalender lahir (M51).</p>
<h4>Poin bahasan</h4><p>Materi M51: definisi bulan, kuantitas orang, eksistensi minimal (sarang merpati dengan dua syarat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M51: ceil(N/k), wadah k=5 (bulan), objek N=23 (orang di kalender lahir).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M51: tetapkan bulan k=5, petakan orang, hitung ceil(23/5)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kalender lahir: N=23, k=5 bulan -&gt; ceil=5. Tentukan batas minimal bagi 4 orang/sarang: kunci 16.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|kalender |M50]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kalender lahir.</p>
<h4>Keterkaitan</h4><p>Bab 9B -&gt; Bab 9D (M51). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M51: memakai floor bukannya ceil atau menukar orang dengan bulan (kalender lahir).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada kolam ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk ikan/keramba di kolam ikan (M52).</p>
<h4>Poin bahasan</h4><p>Materi M52: definisi keramba, kuantitas ikan, eksistensi minimal (sarang merpati dengan dua syarat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M52: ceil(N/k), wadah k=6 (keramba), objek N=31 (ikan di kolam ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M52: tetapkan keramba k=6, petakan ikan, hitung ceil(31/6)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kolam ikan: N=31, k=6 keramba -&gt; ceil=6. Tentukan batas minimal bagi 5 ikan/sarang: kunci 25.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|kolam ika|M51]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kolam ikan.</p>
<h4>Keterkaitan</h4><p>Bab 9C -&gt; Bab 9E (M52). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M52: memakai floor bukannya ceil atau menukar ikan dengan keramba (kolam ikan).</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan simpulan pada laci kaus kaki.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai menuliskan simpulan untuk kaus kaki/warna di laci kaus kaki (M53).</p>
<h4>Poin bahasan</h4><p>Materi M53: definisi warna, kuantitas kaus kaki, eksistensi minimal (sarang merpati dengan dua syarat).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M53: ceil(N/k), wadah k=7 (warna), objek N=16 (kaus kaki di laci kaus kaki).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M53: tetapkan warna k=7, petakan kaus kaki, hitung ceil(16/7)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus laci kaus kaki: N=16, k=7 warna -&gt; ceil=3. Tentukan batas minimal bagi 2 kaus kaki/sarang: kunci 8.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|laci kaus|M52]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di laci kaus kaki.</p>
<h4>Keterkaitan</h4><p>Bab 9D -&gt; Bab 10 (M53). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M53: memakai floor bukannya ceil atau menukar kaus kaki dengan warna (laci kaus kaki).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Kebalikan sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kasus batas dan kebalikan untuk membuktikan jumlah minimal.</p>
<details>
<summary><h3>A. Menjamin ada sarang kosong</h3></summary>
<p><strong>Catatan:</strong> Analisis menjamin ada sarang kosong pada peta kota.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai menjamin ada sarang kosong untuk titik/wilayah di peta kota (M55).</p>
<h4>Poin bahasan</h4><p>Uraian M55: definisi wilayah, kuantitas titik, eksistensi minimal (kebalikan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M55: ceil(N/k), wadah k=3 (wilayah), objek N=16 (titik di peta kota).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M55: tetapkan wilayah k=3, petakan titik, hitung ceil(16/3)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus peta kota: N=16, k=3 wilayah -&gt; ceil=6. Tentukan batas minimal bagi 5 titik/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Kebalikan sarang|peta kota|M54]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di peta kota.</p>
<h4>Keterkaitan</h4><p>Bab 9 -&gt; Bab 10B (M55). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M55: memakai floor bukannya ceil atau menukar titik dengan wilayah (peta kota).</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh pembanding pada apotek.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh pembanding untuk resep/loket di apotek (M56).</p>
<h4>Poin bahasan</h4><p>Uraian M56: definisi loket, kuantitas resep, eksistensi minimal (kebalikan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M56: ceil(N/k), wadah k=4 (loket), objek N=10 (resep di apotek).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M56: tetapkan loket k=4, petakan resep, hitung ceil(10/4)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus apotek: N=10, k=4 loket -&gt; ceil=3. Tentukan batas minimal bagi 2 resep/sarang: kunci 5.</p>
<h4>Batas Cakupan</h4><p>Batas [Kebalikan sarang|apotek|M55]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di apotek.</p>
<h4>Keterkaitan</h4><p>Bab 10A -&gt; Bab 10C (M56). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M56: memakai floor bukannya ceil atau menukar resep dengan loket (apotek).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada lift gedung.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk pegawai/lantai di lift gedung (M57).</p>
<h4>Poin bahasan</h4><p>Uraian M57: definisi lantai, kuantitas pegawai, eksistensi minimal (kebalikan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M57: ceil(N/k), wadah k=5 (lantai), objek N=18 (pegawai di lift gedung).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M57: tetapkan lantai k=5, petakan pegawai, hitung ceil(18/5)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus lift gedung: N=18, k=5 lantai -&gt; ceil=4. Tentukan batas minimal bagi 3 pegawai/sarang: kunci 11.</p>
<h4>Batas Cakupan</h4><p>Batas [Kebalikan sarang|lift gedu|M56]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lift gedung.</p>
<h4>Keterkaitan</h4><p>Bab 10B -&gt; Bab 10D (M57). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M57: memakai floor bukannya ceil atau menukar pegawai dengan lantai (lift gedung).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada kebun apel.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk apel/peti di kebun apel (M58).</p>
<h4>Poin bahasan</h4><p>Uraian M58: definisi peti, kuantitas apel, eksistensi minimal (kebalikan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M58: ceil(N/k), wadah k=6 (peti), objek N=25 (apel di kebun apel).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M58: tetapkan peti k=6, petakan apel, hitung ceil(25/6)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kebun apel: N=25, k=6 peti -&gt; ceil=5. Tentukan batas minimal bagi 4 apel/sarang: kunci 19.</p>
<h4>Batas Cakupan</h4><p>Batas [Kebalikan sarang|kebun ape|M57]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kebun apel.</p>
<h4>Keterkaitan</h4><p>Bab 10C -&gt; Bab 10E (M58). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M58: memakai floor bukannya ceil atau menukar apel dengan peti (kebun apel).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis latihan menentukan sarang pada gudang paket.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai latihan menentukan sarang untuk kardus/zona di gudang paket (M59).</p>
<h4>Poin bahasan</h4><p>Uraian M59: definisi zona, kuantitas kardus, eksistensi minimal (kebalikan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M59: ceil(N/k), wadah k=7 (zona), objek N=37 (kardus di gudang paket).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M59: tetapkan zona k=7, petakan kardus, hitung ceil(37/7)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus gudang paket: N=37, k=7 zona -&gt; ceil=6. Tentukan batas minimal bagi 5 kardus/sarang: kunci 29.</p>
<h4>Batas Cakupan</h4><p>Batas [Kebalikan sarang|gudang pa|M58]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di gudang paket.</p>
<h4>Keterkaitan</h4><p>Bab 10D -&gt; Bab 10F (M59). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M59: memakai floor bukannya ceil atau menukar kardus dengan zona (gudang paket).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada rak majalah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai memeriksa jumlah objek untuk edisi/tahun di rak majalah (M60).</p>
<h4>Poin bahasan</h4><p>Uraian M60: definisi tahun, kuantitas edisi, eksistensi minimal (kebalikan sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M60: ceil(N/k), wadah k=8 (tahun), objek N=19 (edisi di rak majalah).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M60: tetapkan tahun k=8, petakan edisi, hitung ceil(19/8)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus rak majalah: N=19, k=8 tahun -&gt; ceil=3. Tentukan batas minimal bagi 2 edisi/sarang: kunci 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Kebalikan sarang|rak majal|M59]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak majalah.</p>
<h4>Keterkaitan</h4><p>Bab 10E -&gt; Bab 11 (M60). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M60: memakai floor bukannya ceil atau menukar edisi dengan tahun (rak majalah).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Mengenali kesalahan salah tukar objek-sarang atau salah pembulatan.</p>
<details>
<summary><h3>A. Salah menghitung objek</h3></summary>
<p><strong>Catatan:</strong> Analisis salah menghitung objek pada studio musik.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai salah menghitung objek untuk gitar/rak di studio musik (M61).</p>
<h4>Poin bahasan</h4><p>Fokus M61: definisi rak, kuantitas gitar, eksistensi minimal (kesalahan umum sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M61: ceil(N/k), wadah k=3 (rak), objek N=13 (gitar di studio musik).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M61: tetapkan rak k=3, petakan gitar, hitung ceil(13/3)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus studio musik: N=13, k=3 rak -&gt; ceil=5. Tentukan batas minimal bagi 4 gitar/sarang: kunci 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Kesalahan umum s|studio mu|M60]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di studio musik.</p>
<h4>Keterkaitan</h4><p>Bab 10 -&gt; Bab 11B (M61). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M61: memakai floor bukannya ceil atau menukar gitar dengan rak (studio musik).</p>
</details>
<details>
<summary><h3>B. Salah menghitung sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis salah menghitung sarang pada papan catur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai salah menghitung sarang untuk bidak/petak di papan catur (M62).</p>
<h4>Poin bahasan</h4><p>Fokus M62: definisi petak, kuantitas bidak, eksistensi minimal (kesalahan umum sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M62: ceil(N/k), wadah k=4 (petak), objek N=22 (bidak di papan catur).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M62: tetapkan petak k=4, petakan bidak, hitung ceil(22/4)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus papan catur: N=22, k=4 petak -&gt; ceil=6. Tentukan batas minimal bagi 5 bidak/sarang: kunci 17.</p>
<h4>Batas Cakupan</h4><p>Batas [Kesalahan umum s|papan cat|M61]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di papan catur.</p>
<h4>Keterkaitan</h4><p>Bab 11A -&gt; Bab 11C (M62). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M62: memakai floor bukannya ceil atau menukar bidak dengan petak (papan catur).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan melebihi batas</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan melebihi batas pada meja kafe.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai menyimpulkan melebihi batas untuk gelas/nampan di meja kafe (M63).</p>
<h4>Poin bahasan</h4><p>Fokus M63: definisi nampan, kuantitas gelas, eksistensi minimal (kesalahan umum sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M63: ceil(N/k), wadah k=5 (nampan), objek N=13 (gelas di meja kafe).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M63: tetapkan nampan k=5, petakan gelas, hitung ceil(13/5)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus meja kafe: N=13, k=5 nampan -&gt; ceil=3. Tentukan batas minimal bagi 2 gelas/sarang: kunci 6.</p>
<h4>Batas Cakupan</h4><p>Batas [Kesalahan umum s|meja kafe|M62]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di meja kafe.</p>
<h4>Keterkaitan</h4><p>Bab 11B -&gt; Bab 11D (M63). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M63: memakai floor bukannya ceil atau menukar gelas dengan nampan (meja kafe).</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Analisis cara memperbaiki pada kalender lahir.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai cara memperbaiki untuk orang/bulan di kalender lahir (M64).</p>
<h4>Poin bahasan</h4><p>Fokus M64: definisi bulan, kuantitas orang, eksistensi minimal (kesalahan umum sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M64: ceil(N/k), wadah k=6 (bulan), objek N=19 (orang di kalender lahir).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M64: tetapkan bulan k=6, petakan orang, hitung ceil(19/6)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kalender lahir: N=19, k=6 bulan -&gt; ceil=4. Tentukan batas minimal bagi 3 orang/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Kesalahan umum s|kalender |M63]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kalender lahir.</p>
<h4>Keterkaitan</h4><p>Bab 11C -&gt; Bab 11E (M64). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M64: memakai floor bukannya ceil atau menukar orang dengan bulan (kalender lahir).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada kolam ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai memeriksa jumlah objek untuk ikan/keramba di kolam ikan (M65).</p>
<h4>Poin bahasan</h4><p>Fokus M65: definisi keramba, kuantitas ikan, eksistensi minimal (kesalahan umum sarang merpati).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M65: ceil(N/k), wadah k=7 (keramba), objek N=30 (ikan di kolam ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M65: tetapkan keramba k=7, petakan ikan, hitung ceil(30/7)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus kolam ikan: N=30, k=7 keramba -&gt; ceil=5. Tentukan batas minimal bagi 4 ikan/sarang: kunci 22.</p>
<h4>Batas Cakupan</h4><p>Batas [Kesalahan umum s|kolam ika|M64]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kolam ikan.</p>
<h4>Keterkaitan</h4><p>Bab 11D -&gt; Bab 12 (M65). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M65: memakai floor bukannya ceil atau menukar ikan dengan keramba (kolam ikan).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Latihan bentuk dasar</h2></summary>
<p><strong>Catatan:</strong> Menyediakan latihan bentuk dasar n+1 ke n pada berbagai skenario.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Analisis soal sederhana pada rak sepatu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai soal sederhana untuk sepatu/ukuran di rak sepatu (M67).</p>
<h4>Poin bahasan</h4><p>Inti M67: definisi ukuran, kuantitas sepatu, eksistensi minimal (latihan bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M67: ceil(N/k), wadah k=3 (ukuran), objek N=10 (sepatu di rak sepatu).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M67: tetapkan ukuran k=3, petakan sepatu, hitung ceil(10/3)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di rak sepatu, 3 ukuran menampung 4 sepatu: pasti ada &gt;=2 sepatu sama. Uji 7 ukuran: minimum objek = 8.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan bentuk d|rak sepat|M66]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak sepatu.</p>
<h4>Keterkaitan</h4><p>Bab 11 -&gt; Bab 12B (M67). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M67: memakai floor bukannya ceil atau menukar sepatu dengan ukuran (rak sepatu).</p>
</details>
<details>
<summary><h3>B. Soal dua syarat</h3></summary>
<p><strong>Catatan:</strong> Analisis soal dua syarat pada peta kota.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai soal dua syarat untuk titik/wilayah di peta kota (M68).</p>
<h4>Poin bahasan</h4><p>Inti M68: definisi wilayah, kuantitas titik, eksistensi minimal (latihan bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M68: ceil(N/k), wadah k=4 (wilayah), objek N=18 (titik di peta kota).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M68: tetapkan wilayah k=4, petakan titik, hitung ceil(18/4)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di peta kota, 4 wilayah menampung 5 titik: pasti ada &gt;=2 titik sama. Uji 8 wilayah: minimum objek = 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan bentuk d|peta kota|M67]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di peta kota.</p>
<h4>Keterkaitan</h4><p>Bab 12A -&gt; Bab 12C (M68). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M68: memakai floor bukannya ceil atau menukar titik dengan wilayah (peta kota).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Analisis soal campuran pada apotek.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai soal campuran untuk resep/loket di apotek (M69).</p>
<h4>Poin bahasan</h4><p>Inti M69: definisi loket, kuantitas resep, eksistensi minimal (latihan bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M69: ceil(N/k), wadah k=5 (loket), objek N=28 (resep di apotek).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M69: tetapkan loket k=5, petakan resep, hitung ceil(28/5)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di apotek, 5 loket menampung 6 resep: pasti ada &gt;=2 resep sama. Uji 9 loket: minimum objek = 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan bentuk d|apotek|M68]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di apotek.</p>
<h4>Keterkaitan</h4><p>Bab 12B -&gt; Bab 12D (M69). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M69: memakai floor bukannya ceil atau menukar resep dengan loket (apotek).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Analisis pembahasan pada lift gedung.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai pembahasan untuk pegawai/lantai di lift gedung (M70).</p>
<h4>Poin bahasan</h4><p>Inti M70: definisi lantai, kuantitas pegawai, eksistensi minimal (latihan bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M70: ceil(N/k), wadah k=6 (lantai), objek N=13 (pegawai di lift gedung).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M70: tetapkan lantai k=6, petakan pegawai, hitung ceil(13/6)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di lift gedung, 6 lantai menampung 7 pegawai: pasti ada &gt;=2 pegawai sama. Uji 10 lantai: minimum objek = 11.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan bentuk d|lift gedu|M69]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lift gedung.</p>
<h4>Keterkaitan</h4><p>Bab 12C -&gt; Bab 12E (M70). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M70: memakai floor bukannya ceil atau menukar pegawai dengan lantai (lift gedung).</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan simpulan pada kebun apel.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai menuliskan simpulan untuk apel/peti di kebun apel (M71).</p>
<h4>Poin bahasan</h4><p>Inti M71: definisi peti, kuantitas apel, eksistensi minimal (latihan bentuk dasar).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M71: ceil(N/k), wadah k=7 (peti), objek N=23 (apel di kebun apel).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M71: tetapkan peti k=7, petakan apel, hitung ceil(23/7)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Di kebun apel, 7 peti menampung 8 apel: pasti ada &gt;=2 apel sama. Uji 11 peti: minimum objek = 12.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan bentuk d|kebun ape|M70]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kebun apel.</p>
<h4>Keterkaitan</h4><p>Bab 12D -&gt; Bab 13 (M71). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M71: memakai floor bukannya ceil atau menukar apel dengan peti (kebun apel).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan generalisasi</h2></summary>
<p><strong>Catatan:</strong> Melatih generalisasi ceil(N/k) serta penentuan N minimum = k(r-1)+1.</p>
<details>
<summary><h3>A. Soal batas k per sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis soal batas k per sarang pada stasiun bus.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai soal batas k per sarang untuk bus/peron di stasiun bus (M73).</p>
<h4>Poin bahasan</h4><p>Sorotan M73: definisi peron, kuantitas bus, eksistensi minimal (latihan generalisasi).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M73: ceil(N/k), wadah k=3 (peron), objek N=7 (bus di stasiun bus).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M73: tetapkan peron k=3, petakan bus, hitung ceil(7/3)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi stasiun bus: 7 bus pada 3 peron menjamin ceil(7/3)=3. Soal r=2, k=3: N_min=3(1)+1=4.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan generali|stasiun b|M72]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di stasiun bus.</p>
<h4>Keterkaitan</h4><p>Bab 12 -&gt; Bab 13B (M73). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M73: memakai floor bukannya ceil atau menukar bus dengan peron (stasiun bus).</p>
</details>
<details>
<summary><h3>B. Soal pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Analisis soal pengelompokan pada studio musik.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai soal pengelompokan untuk gitar/rak di studio musik (M74).</p>
<h4>Poin bahasan</h4><p>Sorotan M74: definisi rak, kuantitas gitar, eksistensi minimal (latihan generalisasi).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M74: ceil(N/k), wadah k=4 (rak), objek N=14 (gitar di studio musik).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M74: tetapkan rak k=4, petakan gitar, hitung ceil(14/4)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi studio musik: 14 gitar pada 4 rak menjamin ceil(14/4)=4. Soal r=3, k=4: N_min=4(2)+1=9.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan generali|studio mu|M73]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di studio musik.</p>
<h4>Keterkaitan</h4><p>Bab 13A -&gt; Bab 13C (M74). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M74: memakai floor bukannya ceil atau menukar gitar dengan rak (studio musik).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Analisis soal campuran pada papan catur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai soal campuran untuk bidak/petak di papan catur (M75).</p>
<h4>Poin bahasan</h4><p>Sorotan M75: definisi petak, kuantitas bidak, eksistensi minimal (latihan generalisasi).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M75: ceil(N/k), wadah k=5 (petak), objek N=23 (bidak di papan catur).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M75: tetapkan petak k=5, petakan bidak, hitung ceil(23/5)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi papan catur: 23 bidak pada 5 petak menjamin ceil(23/5)=5. Soal r=4, k=5: N_min=5(3)+1=16.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan generali|papan cat|M74]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di papan catur.</p>
<h4>Keterkaitan</h4><p>Bab 13B -&gt; Bab 13D (M75). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M75: memakai floor bukannya ceil atau menukar bidak dengan petak (papan catur).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Analisis pembahasan pada meja kafe.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai pembahasan untuk gelas/nampan di meja kafe (M76).</p>
<h4>Poin bahasan</h4><p>Sorotan M76: definisi nampan, kuantitas gelas, eksistensi minimal (latihan generalisasi).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M76: ceil(N/k), wadah k=6 (nampan), objek N=31 (gelas di meja kafe).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M76: tetapkan nampan k=6, petakan gelas, hitung ceil(31/6)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi meja kafe: 31 gelas pada 6 nampan menjamin ceil(31/6)=6. Soal r=5, k=6: N_min=6(4)+1=25.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan generali|meja kafe|M75]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di meja kafe.</p>
<h4>Keterkaitan</h4><p>Bab 13C -&gt; Bab 13E (M76). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M76: memakai floor bukannya ceil atau menukar gelas dengan nampan (meja kafe).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis latihan menentukan sarang pada kalender lahir.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai latihan menentukan sarang untuk orang/bulan di kalender lahir (M77).</p>
<h4>Poin bahasan</h4><p>Sorotan M77: definisi bulan, kuantitas orang, eksistensi minimal (latihan generalisasi).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M77: ceil(N/k), wadah k=7 (bulan), objek N=16 (orang di kalender lahir).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M77: tetapkan bulan k=7, petakan orang, hitung ceil(16/7)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi kalender lahir: 16 orang pada 7 bulan menjamin ceil(16/7)=3. Soal r=2, k=7: N_min=7(1)+1=8.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan generali|kalender |M76]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kalender lahir.</p>
<h4>Keterkaitan</h4><p>Bab 13D -&gt; Bab 13F (M77). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M77: memakai floor bukannya ceil atau menukar orang dengan bulan (kalender lahir).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada kolam ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai memeriksa jumlah objek untuk ikan/keramba di kolam ikan (M78).</p>
<h4>Poin bahasan</h4><p>Sorotan M78: definisi keramba, kuantitas ikan, eksistensi minimal (latihan generalisasi).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M78: ceil(N/k), wadah k=8 (keramba), objek N=27 (ikan di kolam ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M78: tetapkan keramba k=8, petakan ikan, hitung ceil(27/8)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi kolam ikan: 27 ikan pada 8 keramba menjamin ceil(27/8)=4. Soal r=3, k=8: N_min=8(2)+1=17.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan generali|kolam ika|M77]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di kolam ikan.</p>
<h4>Keterkaitan</h4><p>Bab 13E -&gt; Bab 14 (M78). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M78: memakai floor bukannya ceil atau menukar ikan dengan keramba (kolam ikan).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita kepastian</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan soal cerita kepastian ke kerangka sarang merpati.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Analisis membaca data pada tas dokumen.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai membaca data untuk map/warna di tas dokumen (M79).</p>
<h4>Poin bahasan</h4><p>Materi M79: definisi warna, kuantitas map, eksistensi minimal (soal cerita kepastian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M79: ceil(N/k), wadah k=3 (warna), objek N=16 (map di tas dokumen).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M79: tetapkan warna k=3, petakan map, hitung ceil(16/3)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus tas dokumen: N=16, k=3 warna -&gt; ceil=6. Tentukan batas minimal bagi 5 map/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Soal cerita kepa|tas dokum|M78]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di tas dokumen.</p>
<h4>Keterkaitan</h4><p>Bab 13 -&gt; Bab 14B (M79). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M79: memakai floor bukannya ceil atau menukar map dengan warna (tas dokumen).</p>
</details>
<details>
<summary><h3>B. Memilih sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis memilih sarang pada rak sepatu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai memilih sarang untuk sepatu/ukuran di rak sepatu (M80).</p>
<h4>Poin bahasan</h4><p>Materi M80: definisi ukuran, kuantitas sepatu, eksistensi minimal (soal cerita kepastian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M80: ceil(N/k), wadah k=4 (ukuran), objek N=10 (sepatu di rak sepatu).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M80: tetapkan ukuran k=4, petakan sepatu, hitung ceil(10/4)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus rak sepatu: N=10, k=4 ukuran -&gt; ceil=3. Tentukan batas minimal bagi 2 sepatu/sarang: kunci 5.</p>
<h4>Batas Cakupan</h4><p>Batas [Soal cerita kepa|rak sepat|M79]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak sepatu.</p>
<h4>Keterkaitan</h4><p>Bab 14A -&gt; Bab 14C (M80). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M80: memakai floor bukannya ceil atau menukar sepatu dengan ukuran (rak sepatu).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada peta kota.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai menyimpulkan untuk titik/wilayah di peta kota (M81).</p>
<h4>Poin bahasan</h4><p>Materi M81: definisi wilayah, kuantitas titik, eksistensi minimal (soal cerita kepastian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M81: ceil(N/k), wadah k=5 (wilayah), objek N=18 (titik di peta kota).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M81: tetapkan wilayah k=5, petakan titik, hitung ceil(18/5)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus peta kota: N=18, k=5 wilayah -&gt; ceil=4. Tentukan batas minimal bagi 3 titik/sarang: kunci 11.</p>
<h4>Batas Cakupan</h4><p>Batas [Soal cerita kepa|peta kota|M80]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di peta kota.</p>
<h4>Keterkaitan</h4><p>Bab 14B -&gt; Bab 14D (M81). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M81: memakai floor bukannya ceil atau menukar titik dengan wilayah (peta kota).</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa pada apotek.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai memeriksa untuk resep/loket di apotek (M82).</p>
<h4>Poin bahasan</h4><p>Materi M82: definisi loket, kuantitas resep, eksistensi minimal (soal cerita kepastian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M82: ceil(N/k), wadah k=6 (loket), objek N=25 (resep di apotek).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M82: tetapkan loket k=6, petakan resep, hitung ceil(25/6)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus apotek: N=25, k=6 loket -&gt; ceil=5. Tentukan batas minimal bagi 4 resep/sarang: kunci 19.</p>
<h4>Batas Cakupan</h4><p>Batas [Soal cerita kepa|apotek|M81]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di apotek.</p>
<h4>Keterkaitan</h4><p>Bab 14C -&gt; Bab 14E (M82). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M82: memakai floor bukannya ceil atau menukar resep dengan loket (apotek).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada lift gedung.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai memeriksa jumlah objek untuk pegawai/lantai di lift gedung (M83).</p>
<h4>Poin bahasan</h4><p>Materi M83: definisi lantai, kuantitas pegawai, eksistensi minimal (soal cerita kepastian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M83: ceil(N/k), wadah k=7 (lantai), objek N=37 (pegawai di lift gedung).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M83: tetapkan lantai k=7, petakan pegawai, hitung ceil(37/7)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus lift gedung: N=37, k=7 lantai -&gt; ceil=6. Tentukan batas minimal bagi 5 pegawai/sarang: kunci 29.</p>
<h4>Batas Cakupan</h4><p>Batas [Soal cerita kepa|lift gedu|M82]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lift gedung.</p>
<h4>Keterkaitan</h4><p>Bab 14D -&gt; Bab 15 (M83). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M83: memakai floor bukannya ceil atau menukar pegawai dengan lantai (lift gedung).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Sarang merpati dan pembuktian</h2></summary>
<p><strong>Catatan:</strong> Menyusun bukti matematis eksistensi yang rapi dengan merpati.</p>
<details>
<summary><h3>A. Menuliskan argumen</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan argumen pada dermaga.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai menuliskan argumen untuk perahu/tambat di dermaga (M85).</p>
<h4>Poin bahasan</h4><p>Uraian M85: definisi tambat, kuantitas perahu, eksistensi minimal (sarang merpati dan pembuktian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M85: ceil(N/k), wadah k=3 (tambat), objek N=13 (perahu di dermaga).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M85: tetapkan tambat k=3, petakan perahu, hitung ceil(13/3)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus dermaga: N=13, k=3 tambat -&gt; ceil=5. Tentukan batas minimal bagi 4 perahu/sarang: kunci 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|dermaga|M84]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di dermaga.</p>
<h4>Keterkaitan</h4><p>Bab 14 -&gt; Bab 15B (M85). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M85: memakai floor bukannya ceil atau menukar perahu dengan tambat (dermaga).</p>
</details>
<details>
<summary><h3>B. Contoh tertulis</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh tertulis pada stasiun bus.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh tertulis untuk bus/peron di stasiun bus (M86).</p>
<h4>Poin bahasan</h4><p>Uraian M86: definisi peron, kuantitas bus, eksistensi minimal (sarang merpati dan pembuktian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M86: ceil(N/k), wadah k=4 (peron), objek N=22 (bus di stasiun bus).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M86: tetapkan peron k=4, petakan bus, hitung ceil(22/4)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus stasiun bus: N=22, k=4 peron -&gt; ceil=6. Tentukan batas minimal bagi 5 bus/sarang: kunci 17.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|stasiun b|M85]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di stasiun bus.</p>
<h4>Keterkaitan</h4><p>Bab 15A -&gt; Bab 15C (M86). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M86: memakai floor bukannya ceil atau menukar bus dengan peron (stasiun bus).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada studio musik.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk gitar/rak di studio musik (M87).</p>
<h4>Poin bahasan</h4><p>Uraian M87: definisi rak, kuantitas gitar, eksistensi minimal (sarang merpati dan pembuktian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M87: ceil(N/k), wadah k=5 (rak), objek N=13 (gitar di studio musik).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M87: tetapkan rak k=5, petakan gitar, hitung ceil(13/5)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus studio musik: N=13, k=5 rak -&gt; ceil=3. Tentukan batas minimal bagi 2 gitar/sarang: kunci 6.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|studio mu|M86]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di studio musik.</p>
<h4>Keterkaitan</h4><p>Bab 15B -&gt; Bab 15D (M87). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M87: memakai floor bukannya ceil atau menukar gitar dengan rak (studio musik).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada papan catur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk bidak/petak di papan catur (M88).</p>
<h4>Poin bahasan</h4><p>Uraian M88: definisi petak, kuantitas bidak, eksistensi minimal (sarang merpati dan pembuktian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M88: ceil(N/k), wadah k=6 (petak), objek N=19 (bidak di papan catur).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M88: tetapkan petak k=6, petakan bidak, hitung ceil(19/6)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus papan catur: N=19, k=6 petak -&gt; ceil=4. Tentukan batas minimal bagi 3 bidak/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|papan cat|M87]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di papan catur.</p>
<h4>Keterkaitan</h4><p>Bab 15C -&gt; Bab 15E (M88). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M88: memakai floor bukannya ceil atau menukar bidak dengan petak (papan catur).</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan simpulan pada meja kafe.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai menuliskan simpulan untuk gelas/nampan di meja kafe (M89).</p>
<h4>Poin bahasan</h4><p>Uraian M89: definisi nampan, kuantitas gelas, eksistensi minimal (sarang merpati dan pembuktian).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M89: ceil(N/k), wadah k=7 (nampan), objek N=30 (gelas di meja kafe).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M89: tetapkan nampan k=7, petakan gelas, hitung ceil(30/7)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus meja kafe: N=30, k=7 nampan -&gt; ceil=5. Tentukan batas minimal bagi 4 gelas/sarang: kunci 22.</p>
<h4>Batas Cakupan</h4><p>Batas [Sarang merpati d|meja kafe|M88]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di meja kafe.</p>
<h4>Keterkaitan</h4><p>Bab 15D -&gt; Bab 16 (M89). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M89: memakai floor bukannya ceil atau menukar gelas dengan nampan (meja kafe).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah minimal</h2></summary>
<p><strong>Catatan:</strong> Menaksir jumlah minimum sampel agar target keterulangan terjamin.</p>
<details>
<summary><h3>A. Menghitung rata-rata</h3></summary>
<p><strong>Catatan:</strong> Analisis menghitung rata-rata pada lemari arsip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai menghitung rata-rata untuk berkas/map di lemari arsip (M91).</p>
<h4>Poin bahasan</h4><p>Fokus M91: definisi map, kuantitas berkas, eksistensi minimal (menaksir jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M91: ceil(N/k), wadah k=3 (map), objek N=10 (berkas di lemari arsip).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M91: tetapkan map k=3, petakan berkas, hitung ceil(10/3)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi lemari arsip: 10 berkas pada 3 map menjamin ceil(10/3)=4. Soal r=3, k=3: N_min=3(2)+1=7.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir jumlah |lemari ar|M90]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lemari arsip.</p>
<h4>Keterkaitan</h4><p>Bab 15 -&gt; Bab 16B (M91). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M91: memakai floor bukannya ceil atau menukar berkas dengan map (lemari arsip).</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Analisis contoh pembanding pada tas dokumen.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai contoh pembanding untuk map/warna di tas dokumen (M92).</p>
<h4>Poin bahasan</h4><p>Fokus M92: definisi warna, kuantitas map, eksistensi minimal (menaksir jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M92: ceil(N/k), wadah k=4 (warna), objek N=18 (map di tas dokumen).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M92: tetapkan warna k=4, petakan map, hitung ceil(18/4)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi tas dokumen: 18 map pada 4 warna menjamin ceil(18/4)=5. Soal r=4, k=4: N_min=4(3)+1=13.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir jumlah |tas dokum|M91]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di tas dokumen.</p>
<h4>Keterkaitan</h4><p>Bab 16A -&gt; Bab 16C (M92). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M92: memakai floor bukannya ceil atau menukar map dengan warna (tas dokumen).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa hasil pada rak sepatu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memeriksa hasil untuk sepatu/ukuran di rak sepatu (M93).</p>
<h4>Poin bahasan</h4><p>Fokus M93: definisi ukuran, kuantitas sepatu, eksistensi minimal (menaksir jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M93: ceil(N/k), wadah k=5 (ukuran), objek N=28 (sepatu di rak sepatu).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M93: tetapkan ukuran k=5, petakan sepatu, hitung ceil(28/5)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi rak sepatu: 28 sepatu pada 5 ukuran menjamin ceil(28/5)=6. Soal r=5, k=5: N_min=5(4)+1=21.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir jumlah |rak sepat|M92]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak sepatu.</p>
<h4>Keterkaitan</h4><p>Bab 16B -&gt; Bab 16D (M93). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M93: memakai floor bukannya ceil atau menukar sepatu dengan ukuran (rak sepatu).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada peta kota.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk titik/wilayah di peta kota (M94).</p>
<h4>Poin bahasan</h4><p>Fokus M94: definisi wilayah, kuantitas titik, eksistensi minimal (menaksir jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M94: ceil(N/k), wadah k=6 (wilayah), objek N=13 (titik di peta kota).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M94: tetapkan wilayah k=6, petakan titik, hitung ceil(13/6)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi peta kota: 13 titik pada 6 wilayah menjamin ceil(13/6)=3. Soal r=2, k=6: N_min=6(1)+1=7.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir jumlah |peta kota|M93]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di peta kota.</p>
<h4>Keterkaitan</h4><p>Bab 16C -&gt; Bab 16E (M94). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M94: memakai floor bukannya ceil atau menukar titik dengan wilayah (peta kota).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Analisis latihan menentukan sarang pada apotek.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai latihan menentukan sarang untuk resep/loket di apotek (M95).</p>
<h4>Poin bahasan</h4><p>Fokus M95: definisi loket, kuantitas resep, eksistensi minimal (menaksir jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M95: ceil(N/k), wadah k=7 (loket), objek N=23 (resep di apotek).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M95: tetapkan loket k=7, petakan resep, hitung ceil(23/7)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi apotek: 23 resep pada 7 loket menjamin ceil(23/7)=4. Soal r=3, k=7: N_min=7(2)+1=15.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir jumlah |apotek|M94]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di apotek.</p>
<h4>Keterkaitan</h4><p>Bab 16D -&gt; Bab 16F (M95). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M95: memakai floor bukannya ceil atau menukar resep dengan loket (apotek).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada lift gedung.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai memeriksa jumlah objek untuk pegawai/lantai di lift gedung (M96).</p>
<h4>Poin bahasan</h4><p>Fokus M96: definisi lantai, kuantitas pegawai, eksistensi minimal (menaksir jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M96: ceil(N/k), wadah k=8 (lantai), objek N=35 (pegawai di lift gedung).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M96: tetapkan lantai k=8, petakan pegawai, hitung ceil(35/8)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Generalisasi lift gedung: 35 pegawai pada 8 lantai menjamin ceil(35/8)=5. Soal r=4, k=8: N_min=8(3)+1=25.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir jumlah |lift gedu|M95]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lift gedung.</p>
<h4>Keterkaitan</h4><p>Bab 16E -&gt; Bab 17 (M96). Sumber: Rosen (2019) §6.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M96: memakai floor bukannya ceil atau menukar pegawai dengan lantai (lift gedung).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan sarang dan hitung</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan pencacahan kombinasi dengan batas kapasitas sarang.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Analisis membaca soal pada graf sosial.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai membaca soal untuk simpul/derajat di graf sosial (M97).</p>
<h4>Poin bahasan</h4><p>Inti M97: definisi derajat, kuantitas simpul, eksistensi minimal (gabungan sarang dan hitung).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M97: ceil(N/k), wadah k=3 (derajat), objek N=7 (simpul di graf sosial).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M97: tetapkan derajat k=3, petakan simpul, hitung ceil(7/3)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus graf sosial: N=7, k=3 derajat -&gt; ceil=3. Tentukan batas minimal bagi 2 simpul/sarang: kunci 4.</p>
<h4>Batas Cakupan</h4><p>Batas [Gabungan sarang |graf sosi|M96]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di graf sosial.</p>
<h4>Keterkaitan</h4><p>Bab 16 -&gt; Bab 17B (M97). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M97: memakai floor bukannya ceil atau menukar simpul dengan derajat (graf sosial).</p>
</details>
<details>
<summary><h3>B. Menghitung dulu</h3></summary>
<p><strong>Catatan:</strong> Analisis menghitung dulu pada dermaga.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai menghitung dulu untuk perahu/tambat di dermaga (M98).</p>
<h4>Poin bahasan</h4><p>Inti M98: definisi tambat, kuantitas perahu, eksistensi minimal (gabungan sarang dan hitung).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M98: ceil(N/k), wadah k=4 (tambat), objek N=14 (perahu di dermaga).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M98: tetapkan tambat k=4, petakan perahu, hitung ceil(14/4)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus dermaga: N=14, k=4 tambat -&gt; ceil=4. Tentukan batas minimal bagi 3 perahu/sarang: kunci 9.</p>
<h4>Batas Cakupan</h4><p>Batas [Gabungan sarang |dermaga|M97]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di dermaga.</p>
<h4>Keterkaitan</h4><p>Bab 17A -&gt; Bab 17C (M98). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M98: memakai floor bukannya ceil atau menukar perahu dengan tambat (dermaga).</p>
</details>
<details>
<summary><h3>C. Memakai prinsip</h3></summary>
<p><strong>Catatan:</strong> Analisis memakai prinsip pada stasiun bus.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai memakai prinsip untuk bus/peron di stasiun bus (M99).</p>
<h4>Poin bahasan</h4><p>Inti M99: definisi peron, kuantitas bus, eksistensi minimal (gabungan sarang dan hitung).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M99: ceil(N/k), wadah k=5 (peron), objek N=23 (bus di stasiun bus).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M99: tetapkan peron k=5, petakan bus, hitung ceil(23/5)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus stasiun bus: N=23, k=5 peron -&gt; ceil=5. Tentukan batas minimal bagi 4 bus/sarang: kunci 16.</p>
<h4>Batas Cakupan</h4><p>Batas [Gabungan sarang |stasiun b|M98]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di stasiun bus.</p>
<h4>Keterkaitan</h4><p>Bab 17B -&gt; Bab 17D (M99). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M99: memakai floor bukannya ceil atau menukar bus dengan peron (stasiun bus).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada studio musik.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyimpulkan untuk gitar/rak di studio musik (M100).</p>
<h4>Poin bahasan</h4><p>Inti M100: definisi rak, kuantitas gitar, eksistensi minimal (gabungan sarang dan hitung).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M100: ceil(N/k), wadah k=6 (rak), objek N=31 (gitar di studio musik).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M100: tetapkan rak k=6, petakan gitar, hitung ceil(31/6)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus studio musik: N=31, k=6 rak -&gt; ceil=6. Tentukan batas minimal bagi 5 gitar/sarang: kunci 25.</p>
<h4>Batas Cakupan</h4><p>Batas [Gabungan sarang |studio mu|M99]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di studio musik.</p>
<h4>Keterkaitan</h4><p>Bab 17C -&gt; Bab 17E (M100). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M100: memakai floor bukannya ceil atau menukar gitar dengan rak (studio musik).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Analisis memeriksa jumlah objek pada papan catur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai memeriksa jumlah objek untuk bidak/petak di papan catur (M101).</p>
<h4>Poin bahasan</h4><p>Inti M101: definisi petak, kuantitas bidak, eksistensi minimal (gabungan sarang dan hitung).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M101: ceil(N/k), wadah k=7 (petak), objek N=16 (bidak di papan catur).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M101: tetapkan petak k=7, petakan bidak, hitung ceil(16/7)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus papan catur: N=16, k=7 petak -&gt; ceil=3. Tentukan batas minimal bagi 2 bidak/sarang: kunci 8.</p>
<h4>Batas Cakupan</h4><p>Batas [Gabungan sarang |papan cat|M100]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di papan catur.</p>
<h4>Keterkaitan</h4><p>Bab 17D -&gt; Bab 18 (M101). Sumber: Brualdi (2010) §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Ralat M101: memakai floor bukannya ceil atau menukar bidak dengan petak (papan catur).</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus lemari arsip</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh teknik pada kajian kasus penataan lemari arsip.</p>
<details>
<summary><h3>A. Membaca data berkas</h3></summary>
<p><strong>Catatan:</strong> Analisis membaca data berkas pada loket bank.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai membaca data berkas untuk antrean/teller di loket bank (M103).</p>
<h4>Poin bahasan</h4><p>Sorotan M103: definisi teller, kuantitas antrean, eksistensi minimal (kajian kasus lemari arsip).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M103: ceil(N/k), wadah k=3 (teller), objek N=16 (antrean di loket bank).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M103: tetapkan teller k=3, petakan antrean, hitung ceil(16/3)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus loket bank: N=16, k=3 teller -&gt; ceil=6. Tentukan batas minimal bagi 5 antrean/sarang: kunci 13.</p>
<h4>Batas Cakupan</h4><p>Batas [Kajian kasus lem|loket ban|M102]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di loket bank.</p>
<h4>Keterkaitan</h4><p>Bab 17 -&gt; Bab 18B (M103). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M103: memakai floor bukannya ceil atau menukar antrean dengan teller (loket bank).</p>
</details>
<details>
<summary><h3>B. Mengelompokkan</h3></summary>
<p><strong>Catatan:</strong> Analisis mengelompokkan pada lemari arsip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar menguasai mengelompokkan untuk berkas/map di lemari arsip (M104).</p>
<h4>Poin bahasan</h4><p>Sorotan M104: definisi map, kuantitas berkas, eksistensi minimal (kajian kasus lemari arsip).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M104: ceil(N/k), wadah k=4 (map), objek N=10 (berkas di lemari arsip).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M104: tetapkan map k=4, petakan berkas, hitung ceil(10/4)=3 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus lemari arsip: N=10, k=4 map -&gt; ceil=3. Tentukan batas minimal bagi 2 berkas/sarang: kunci 5.</p>
<h4>Batas Cakupan</h4><p>Batas [Kajian kasus lem|lemari ar|M103]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di lemari arsip.</p>
<h4>Keterkaitan</h4><p>Bab 18A -&gt; Bab 18C (M104). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M104: memakai floor bukannya ceil atau menukar berkas dengan map (lemari arsip).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyimpulkan pada tas dokumen.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa menguasai menyimpulkan untuk map/warna di tas dokumen (M105).</p>
<h4>Poin bahasan</h4><p>Sorotan M105: definisi warna, kuantitas map, eksistensi minimal (kajian kasus lemari arsip).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M105: ceil(N/k), wadah k=5 (warna), objek N=18 (map di tas dokumen).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M105: tetapkan warna k=5, petakan map, hitung ceil(18/5)=4 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus tas dokumen: N=18, k=5 warna -&gt; ceil=4. Tentukan batas minimal bagi 3 map/sarang: kunci 11.</p>
<h4>Batas Cakupan</h4><p>Batas [Kajian kasus lem|tas dokum|M104]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di tas dokumen.</p>
<h4>Keterkaitan</h4><p>Bab 18B -&gt; Bab 18D (M105). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M105: memakai floor bukannya ceil atau menukar map dengan warna (tas dokumen).</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Analisis menyusun laporan pada rak sepatu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah menguasai menyusun laporan untuk sepatu/ukuran di rak sepatu (M106).</p>
<h4>Poin bahasan</h4><p>Sorotan M106: definisi ukuran, kuantitas sepatu, eksistensi minimal (kajian kasus lemari arsip).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M106: ceil(N/k), wadah k=6 (ukuran), objek N=25 (sepatu di rak sepatu).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M106: tetapkan ukuran k=6, petakan sepatu, hitung ceil(25/6)=5 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus rak sepatu: N=25, k=6 ukuran -&gt; ceil=5. Tentukan batas minimal bagi 4 sepatu/sarang: kunci 19.</p>
<h4>Batas Cakupan</h4><p>Batas [Kajian kasus lem|rak sepat|M105]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di rak sepatu.</p>
<h4>Keterkaitan</h4><p>Bab 18C -&gt; Bab 18E (M106). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M106: memakai floor bukannya ceil atau menukar sepatu dengan ukuran (rak sepatu).</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Analisis menuliskan simpulan pada peta kota.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta menguasai menuliskan simpulan untuk titik/wilayah di peta kota (M107).</p>
<h4>Poin bahasan</h4><p>Sorotan M107: definisi wilayah, kuantitas titik, eksistensi minimal (kajian kasus lemari arsip).</p>
<h4>Definisi &amp; notasi</h4><p>PHP M107: ceil(N/k), wadah k=7 (wilayah), objek N=37 (titik di peta kota).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema M107: tetapkan wilayah k=7, petakan titik, hitung ceil(37/7)=6 atau k(r-1)+1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus peta kota: N=37, k=7 wilayah -&gt; ceil=6. Tentukan batas minimal bagi 5 titik/sarang: kunci 29.</p>
<h4>Batas Cakupan</h4><p>Batas [Kajian kasus lem|peta kota|M106]: jaminan eksistensi, tidak merinci siapa atau berapa permutasi di peta kota.</p>
<h4>Keterkaitan</h4><p>Bab 18D -&gt; Buku 07 (M107). Sumber: Rosen (2019) §6.1.</p>
<h4>Kesalahan umum</h4><p>Ralat M107: memakai floor bukannya ceil atau menukar titik dengan wilayah (peta kota).</p>
</details>
</details>

<details><summary><h2>Daftar Pustaka Utama</h2></summary><p><strong>Catatan:</strong> Rujukan resmi prinsip sarang merpati untuk Bab 1 hingga Bab 18 Buku 06.</p><ul>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed., Ch. 3 The Pigeonhole Principle). Pearson Education.</li>
<li>Levin, O. (2019). <em>Discrete Mathematics: An Open Introduction</em> (§1.1 Additive and Multiplicative Principles). University of Northern Colorado. <a href="https://discrete.openmathbooks.org/dmoi2/">https://discrete.openmathbooks.org/dmoi2/</a></li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., §6.2 The Pigeonhole Principle). McGraw-Hill Education.</li></ul></details>
