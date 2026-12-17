<h1>Permutasi Lingkaran dan Bersyarat</h1>

<h2>Daftar Bab Buku 04</h2>
<p><strong>Batas Cakupan:</strong> permutasi lingkaran (siklis), permutasi kalung (refleksi), serta permutasi bersyarat seperti blok berdampingan, posisi terlarang, urutan tetap, dan pemisahan jenis. Kombinasi, sarang merpati, dan inklusi-eksklusi lanjut berada pada Buku 05 sampai Buku 08.</p>
<ol>
<li>Bab 1: Gagasan permutasi lingkaran</li>
<li>Bab 2: Mengapa dibagi banyak posisi</li>
<li>Bab 3: Permutasi lingkaran dengan patokan</li>
<li>Bab 4: Permutasi lingkaran berpasangan</li>
<li>Bab 5: Permutasi dengan blok berdampingan</li>
<li>Bab 6: Permutasi dengan posisi terlarang</li>
<li>Bab 7: Permutasi dengan urutan tetap</li>
<li>Bab 8: Permutasi kalung</li>
<li>Bab 9: Permutasi bersyarat pada meja bundar</li>
<li>Bab 10: Permutasi dengan pemisahan jenis</li>
<li>Bab 11: Tabel kasus permutasi bersyarat</li>
<li>Bab 12: Kesalahan umum permutasi bersyarat</li>
<li>Bab 13: Latihan permutasi lingkaran</li>
<li>Bab 14: Latihan permutasi blok</li>
<li>Bab 15: Soal cerita susunan meja</li>
<li>Bab 16: Membandingkan lingkaran dan linear</li>
<li>Bab 17: Gabungan syarat ganda</li>
<li>Bab 18: Kajian kasus susunan rapat keluarga</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan permutasi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan konsep dasar permutasi melingkar saat susunan hasil rotasi dihitung satu.</p>
<details>
<summary><h3>A. Putaran dianggap sama</h3></summary>
<p><strong>Catatan:</strong> Telaah putaran dianggap sama melalui konteks panitia seminar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada putaran dianggap sama, pembaca sanggup merumuskan susunan peserta di panitia seminar tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik gagasan permutasi lingkaran, pengujian kasus peserta, dan verifikasi arah kursi.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada kursi panitia seminar.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Ardi, hitung faktorial unit sisa peserta, terapkan koreksi syarat putaran dianggap sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 3 peserta menempati kursi bundar pada panitia seminar; 3 rotasi serupa memberi (3-1)!=2. Latihan: Hitung susunan 4 peserta melingkar. Kunci: 3!=6.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada peserta objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Putaran dianggap sama).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Buku 03 serta membuka jalan bagi Bab 1 B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada panitia seminar, lupa membagi faktor rotasi kursi atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh tiga orang di meja</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh tiga orang di meja melalui konteks sidang pleno.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh tiga orang di meja, khalayak diharapkan bisa menguraikan susunan delegasi di sidang pleno berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik gagasan permutasi lingkaran, pengujian kasus delegasi, dan verifikasi arah kursi bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada kursi bundar sidang pleno.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Indra, hitung faktorial unit sisa delegasi, terapkan koreksi syarat contoh tiga orang di meja, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 delegasi menempati kursi bundar bundar pada sidang pleno; 4 rotasi serupa memberi (4-1)!=6. Latihan: Hitung susunan 5 delegasi melingkar. Kunci: 4!=24.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi delegasi konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Contoh tiga orang di meja).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 1 A untuk mendukung kajian Bab 1 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada sidang pleno, lupa membagi faktor rotasi kursi bundar atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>C. Menuliskan rumusnya</h3></summary>
<p><strong>Catatan:</strong> Telaah menuliskan rumusnya melalui konteks festival musik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menuliskan rumusnya, pembaca terampil memecahkan susunan musisi di festival musik mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik gagasan permutasi lingkaran, pengujian kasus musisi, dan verifikasi arah panggung bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada panggung bundar festival musik.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Rafi, hitung faktorial unit sisa musisi, terapkan koreksi syarat menuliskan rumusnya, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 5 musisi menempati panggung bundar bundar pada festival musik; 5 rotasi serupa memberi (5-1)!=24. Latihan: Hitung susunan 6 musisi melingkar. Kunci: 5!=120.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi musisi himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Menuliskan rumusnya).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 1 B serta membuka jalan bagi Bab 1 D. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada festival musik, lupa membagi faktor rotasi panggung bundar atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks gelang manik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, peserta belajar dapat memverifikasi susunan batu di gelang manik dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik gagasan permutasi lingkaran, pengujian kasus batu, dan verifikasi arah simpul.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada simpul gelang manik.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Bima, hitung faktorial unit sisa batu, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 6 batu menempati simpul bundar pada gelang manik; 6 rotasi serupa memberi (6-1)!=120. Latihan: Hitung susunan 7 batu melingkar. Kunci: 6!=720.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada batu objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 1 C untuk mendukung kajian Bab 1 E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada gelang manik, lupa membagi faktor rotasi simpul atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan menyusun melingkar melalui konteks bunga meja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada latihan menyusun melingkar, penelaah akan mahir menghitung susunan tangkai di bunga meja serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik gagasan permutasi lingkaran, pengujian kasus tangkai, dan verifikasi arah pot bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada pot bulat bunga meja.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Joko, hitung faktorial unit sisa tangkai, terapkan koreksi syarat latihan menyusun melingkar, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 3 tangkai menempati pot bulat bundar pada bunga meja; 3 rotasi serupa memberi (3-1)!=2. Latihan: Hitung susunan 4 tangkai melingkar. Kunci: 3!=6.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tangkai konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Latihan menyusun melingkar).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 1 D serta membuka jalan bagi Bab 1 F. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada bunga meja, lupa membagi faktor rotasi pot bulat atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks rapat dewan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, pelajar siap menerjemahkan susunan direktur di rapat dewan berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik gagasan permutasi lingkaran, pengujian kasus direktur, dan verifikasi arah tempat duduk.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada tempat duduk rapat dewan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Ardi, hitung faktorial unit sisa direktur, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 direktur menempati tempat duduk bundar pada rapat dewan; 4 rotasi serupa memberi (4-1)!=6. Latihan: Hitung susunan 5 direktur melingkar. Kunci: 4!=24.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi direktur himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (F. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 1 E untuk mendukung kajian awal Bab 2. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada rapat dewan, lupa membagi faktor rotasi tempat duduk atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Mengapa dibagi banyak posisi</h2></summary>
<p><strong>Catatan:</strong> Membuktikan secara intuitif dan aljabar alasan pembagian n menjadi (n-1)!.</p>
<details>
<summary><h3>A. Memutar susunan yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memutar susunan yang sama melalui konteks lokakarya seni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memutar susunan yang sama, penelaah akan mahir menetapkan susunan seniman di lokakarya seni berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik mengapa dibagi banyak posisi, pengujian kasus seniman, dan verifikasi arah alas.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada alas lokakarya seni.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Nisa, hitung faktorial unit sisa seniman, terapkan koreksi syarat memutar susunan yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 6 seniman berbaris menghasilkan 720, namun rotasi mengelompokkan tiap 6 baris sehingga tersisa 720/6=120. Latihan: Tentukan hasil bagi rotasi untuk 6 seniman. Kunci: 720/6=120.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada seniman objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Memutar susunan yang sama).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi penutup Bab 1 serta membuka jalan bagi Bab 2 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada lokakarya seni, lupa membagi faktor rotasi alas atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh empat orang</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh empat orang melalui konteks pertemuan alumni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh empat orang, pelajar siap menganalisis susunan lulusan di pertemuan alumni mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik mengapa dibagi banyak posisi, pengujian kasus lulusan, dan verifikasi arah bangku taman.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada bangku taman pertemuan alumni.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Eko, hitung faktorial unit sisa lulusan, terapkan koreksi syarat contoh empat orang, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 7 lulusan berbaris menghasilkan 5040, namun rotasi mengelompokkan tiap 7 baris sehingga tersisa 5040/7=720. Latihan: Tentukan hasil bagi rotasi untuk 7 lulusan. Kunci: 5040/7=720.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi lulusan konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Contoh empat orang).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 2 A untuk mendukung kajian Bab 2 C. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada pertemuan alumni, lupa membagi faktor rotasi bangku taman atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks gantungan kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pembelajar mampu membuktikan susunan kunci di gantungan kunci dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik mengapa dibagi banyak posisi, pengujian kasus kunci, dan verifikasi arah ring logam.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada ring logam gantungan kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Mita, hitung faktorial unit sisa kunci, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 8 kunci berbaris menghasilkan 40320, namun rotasi mengelompokkan tiap 8 baris sehingga tersisa 40320/8=5040. Latihan: Tentukan hasil bagi rotasi untuk 8 kunci. Kunci: 40320/8=5040.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi kunci himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 2 B serta membuka jalan bagi Bab 2 D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada gantungan kunci, lupa membagi faktor rotasi ring logam atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks pion papan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, mahasiswa bisa mengkonstruksi susunan pion di pion papan serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik mengapa dibagi banyak posisi, pengujian kasus pion, dan verifikasi arah petak melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada petak melingkar pion papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Vino, hitung faktorial unit sisa pion, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 pion berbaris menghasilkan 24, namun rotasi mengelompokkan tiap 4 baris sehingga tersisa 24/4=6. Latihan: Tentukan hasil bagi rotasi untuk 5 pion. Kunci: 120/5=24.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada pion objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 2 C untuk mendukung kajian Bab 2 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada pion papan, lupa membagi faktor rotasi petak melingkar atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks turnamen catur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, pembaca sanggup menentukan susunan pecatur di turnamen catur berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik mengapa dibagi banyak posisi, pengujian kasus pecatur, dan verifikasi arah bangku.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada bangku turnamen catur.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Fajar, hitung faktorial unit sisa pecatur, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 5 pecatur berbaris menghasilkan 120, namun rotasi mengelompokkan tiap 5 baris sehingga tersisa 120/5=24. Latihan: Tentukan hasil bagi rotasi untuk 6 pecatur. Kunci: 720/6=120.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi pecatur konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 2 D serta membuka jalan bagi awal Bab 3. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada turnamen catur, lupa membagi faktor rotasi bangku atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Permutasi lingkaran dengan patokan</h2></summary>
<p><strong>Catatan:</strong> Mengunci satu acuan tetap guna mengubah konfigurasi siklis menjadi linear.</p>
<details>
<summary><h3>A. Satu tempat dipatok</h3></summary>
<p><strong>Catatan:</strong> Telaah satu tempat dipatok melalui konteks upacara adat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada satu tempat dipatok, pembaca sanggup memecahkan susunan tetua di upacara adat mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik permutasi lingkaran dengan patokan, pengujian kasus tetua, dan verifikasi arah arena melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada arena melingkar upacara adat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Joko, hitung faktorial unit sisa tetua, terapkan koreksi syarat satu tempat dipatok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci Joko di satu arena melingkar upacara adat; sisa 7 tetua diatur dalam 5040 cara. Latihan: Jika Klara dipatok pada 5 tetua, berapa variasi sisanya? Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tetua objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Satu tempat dipatok).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal penutup Bab 2 serta membuka jalan bagi Bab 3 B. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada upacara adat, lupa membagi faktor rotasi arena melingkar atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh lima orang</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh lima orang melalui konteks lampu taman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh lima orang, khalayak diharapkan bisa memverifikasi susunan lampu di lampu taman dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik permutasi lingkaran dengan patokan, pengujian kasus lampu, dan verifikasi arah titik cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada titik cincin lampu taman.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Ardi, hitung faktorial unit sisa lampu, terapkan koreksi syarat contoh lima orang, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci Ardi di satu titik cincin lampu taman; sisa 3 lampu diatur dalam 6 cara. Latihan: Jika Bela dipatok pada 6 lampu, berapa variasi sisanya? Kunci: 120.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi lampu konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Contoh lima orang).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 3 A untuk mendukung kajian Bab 3 C. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada lampu taman, lupa membagi faktor rotasi titik cincin atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks panitia seminar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pembaca terampil menghitung susunan peserta di panitia seminar serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik permutasi lingkaran dengan patokan, pengujian kasus peserta, dan verifikasi arah kursi.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada kursi panitia seminar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Indra, hitung faktorial unit sisa peserta, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci Indra di satu kursi panitia seminar; sisa 4 peserta diatur dalam 24 cara. Latihan: Jika Jihan dipatok pada 7 peserta, berapa variasi sisanya? Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi peserta himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 3 B serta membuka jalan bagi Bab 3 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada panitia seminar, lupa membagi faktor rotasi kursi atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks sidang pleno.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, peserta belajar dapat menerjemahkan susunan delegasi di sidang pleno berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik permutasi lingkaran dengan patokan, pengujian kasus delegasi, dan verifikasi arah kursi bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada kursi bundar sidang pleno.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Rafi, hitung faktorial unit sisa delegasi, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci Rafi di satu kursi bundar sidang pleno; sisa 5 delegasi diatur dalam 120 cara. Latihan: Jika Sari dipatok pada 8 delegasi, berapa variasi sisanya? Kunci: 5040.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada delegasi objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 3 C untuk mendukung kajian Bab 3 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada sidang pleno, lupa membagi faktor rotasi kursi bundar atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil melalui konteks festival musik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mencatat hasil, penelaah akan mahir memvalidasi susunan musisi di festival musik melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik permutasi lingkaran dengan patokan, pengujian kasus musisi, dan verifikasi arah panggung bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada panggung bundar festival musik.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Bima, hitung faktorial unit sisa musisi, terapkan koreksi syarat mencatat hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci Bima di satu panggung bundar festival musik; sisa 6 musisi diatur dalam 720 cara. Latihan: Jika Citra dipatok pada 5 musisi, berapa variasi sisanya? Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi musisi konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Mencatat hasil).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 3 D serta membuka jalan bagi awal Bab 4. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada festival musik, lupa membagi faktor rotasi panggung bundar atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Permutasi lingkaran berpasangan</h2></summary>
<p><strong>Catatan:</strong> Menangani pasangan objek yang harus selalu berdampingan di sekeliling lingkaran.</p>
<details>
<summary><h3>A. Dua orang harus berdampingan</h3></summary>
<p><strong>Catatan:</strong> Telaah dua orang harus berdampingan melalui konteks kartu permainan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada dua orang harus berdampingan, penelaah akan mahir membuktikan susunan kartu di kartu permainan dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik permutasi lingkaran berpasangan, pengujian kasus kartu, dan verifikasi arah tumpukan bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada tumpukan bundar kartu permainan.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Fajar, hitung faktorial unit sisa kartu, terapkan koreksi syarat dua orang harus berdampingan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Fajar dan Gita diikat rapat di antara 5 kartu; ada (3)!x2=12 susunan. Latihan: Ulangi untuk 8 kartu bila sepasang rapat. Kunci: (6)!x2=1440.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada kartu objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Dua orang harus berdampingan).</p>
<h4>Keterkaitan</h4><p>Menyambung materi penutup Bab 3 serta membuka jalan bagi Bab 4 B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada kartu permainan, lupa membagi faktor rotasi tumpukan bundar atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>B. Blok dianggap satu</h3></summary>
<p><strong>Catatan:</strong> Telaah blok dianggap satu melalui konteks jamuan makan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada blok dianggap satu, pelajar siap mengkonstruksi susunan tamu di jamuan makan serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik permutasi lingkaran berpasangan, pengujian kasus tamu, dan verifikasi arah piring.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada piring jamuan makan.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Nisa, hitung faktorial unit sisa tamu, terapkan koreksi syarat blok dianggap satu, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Nisa dan Omar diikat rapat di antara 6 tamu; ada (4)!x2=48 susunan. Latihan: Ulangi untuk 5 tamu bila sepasang rapat. Kunci: (3)!x2=12.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tamu konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Blok dianggap satu).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 4 A untuk mendukung kajian Bab 4 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada jamuan makan, lupa membagi faktor rotasi piring atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>C. Contoh</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh melalui konteks lokakarya seni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh, pembelajar mampu menentukan susunan seniman di lokakarya seni berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik permutasi lingkaran berpasangan, pengujian kasus seniman, dan verifikasi arah alas.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada alas lokakarya seni.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Eko, hitung faktorial unit sisa seniman, terapkan koreksi syarat contoh, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Eko dan Fani diikat rapat di antara 7 seniman; ada (5)!x2=240 susunan. Latihan: Ulangi untuk 6 seniman bila sepasang rapat. Kunci: (4)!x2=48.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi seniman himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Contoh).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 4 B serta membuka jalan bagi Bab 4 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada lokakarya seni, lupa membagi faktor rotasi alas atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks pertemuan alumni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, mahasiswa bisa merumuskan susunan lulusan di pertemuan alumni melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik permutasi lingkaran berpasangan, pengujian kasus lulusan, dan verifikasi arah bangku taman.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada bangku taman pertemuan alumni.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Mita, hitung faktorial unit sisa lulusan, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mita dan Nando diikat rapat di antara 8 lulusan; ada (6)!x2=1440 susunan. Latihan: Ulangi untuk 7 lulusan bila sepasang rapat. Kunci: (5)!x2=240.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada lulusan objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 4 C untuk mendukung kajian Bab 4 E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada pertemuan alumni, lupa membagi faktor rotasi bangku taman atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan menyusun melingkar melalui konteks gantungan kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada latihan menyusun melingkar, pembaca sanggup menguraikan susunan kunci di gantungan kunci sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik permutasi lingkaran berpasangan, pengujian kasus kunci, dan verifikasi arah ring logam.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada ring logam gantungan kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Vino, hitung faktorial unit sisa kunci, terapkan koreksi syarat latihan menyusun melingkar, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Vino dan Wulan diikat rapat di antara 4 kunci; ada (2)!x2=4 susunan. Latihan: Ulangi untuk 8 kunci bila sepasang rapat. Kunci: (6)!x2=1440.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi kunci konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Latihan menyusun melingkar).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 4 D serta membuka jalan bagi Bab 4 F. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada gantungan kunci, lupa membagi faktor rotasi ring logam atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks pion papan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, khalayak diharapkan bisa memecahkan susunan pion di pion papan tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik permutasi lingkaran berpasangan, pengujian kasus pion, dan verifikasi arah petak melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada petak melingkar pion papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Fajar, hitung faktorial unit sisa pion, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Fajar dan Gita diikat rapat di antara 5 pion; ada (3)!x2=12 susunan. Latihan: Ulangi untuk 5 pion bila sepasang rapat. Kunci: (3)!x2=12.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi pion himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (F. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 4 E untuk mendukung kajian awal Bab 5. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada pion papan, lupa membagi faktor rotasi petak melingkar atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Permutasi dengan blok berdampingan</h2></summary>
<p><strong>Catatan:</strong> Mengemas kelompok k objek berdampingan sebagai satu blok berorientasi k!.</p>
<details>
<summary><h3>A. Menyatukan blok</h3></summary>
<p><strong>Catatan:</strong> Telaah menyatukan blok melalui konteks diskusi kelompok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyatukan blok, pembaca sanggup menghitung susunan mahasiswa di diskusi kelompok serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik permutasi dengan blok berdampingan, pengujian kasus mahasiswa, dan verifikasi arah posisi.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada posisi diskusi kelompok.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Bima, hitung faktorial unit sisa mahasiswa, terapkan koreksi syarat menyatukan blok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kelompok 2 mahasiswa disatukan dari 5 peserta diskusi kelompok: (3)!x2!=12. Latihan: Untuk 6 mahasiswa dengan blok 2, berapa hasilnya? Kunci: 48.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada mahasiswa objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Menyatukan blok).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep penutup Bab 4 serta membuka jalan bagi Bab 5 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada diskusi kelompok, lupa membagi faktor rotasi posisi atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>B. Menyusun blok</h3></summary>
<p><strong>Catatan:</strong> Telaah menyusun blok melalui konteks simposium sains.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyusun blok, khalayak diharapkan bisa menerjemahkan susunan peneliti di simposium sains berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik permutasi dengan blok berdampingan, pengujian kasus peneliti, dan verifikasi arah mimbar putar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada mimbar putar simposium sains.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Joko, hitung faktorial unit sisa peneliti, terapkan koreksi syarat menyusun blok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kelompok 3 peneliti disatukan dari 7 peserta simposium sains: (4)!x3!=144. Latihan: Untuk 8 peneliti dengan blok 3, berapa hasilnya? Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi peneliti konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Menyusun blok).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 5 A untuk mendukung kajian Bab 5 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada simposium sains, lupa membagi faktor rotasi mimbar putar atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>C. Contoh tiga blok</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh tiga blok melalui konteks upacara adat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh tiga blok, pembaca terampil memvalidasi susunan tetua di upacara adat melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik permutasi dengan blok berdampingan, pengujian kasus tetua, dan verifikasi arah arena melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada arena melingkar upacara adat.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Ardi, hitung faktorial unit sisa tetua, terapkan koreksi syarat contoh tiga blok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kelompok 4 tetua disatukan dari 7 peserta upacara adat: (3)!x4!=144. Latihan: Untuk 8 tetua dengan blok 4, berapa hasilnya? Kunci: 576.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi tetua himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Contoh tiga blok).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 5 B serta membuka jalan bagi Bab 5 D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada upacara adat, lupa membagi faktor rotasi arena melingkar atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks lampu taman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, peserta belajar dapat menetapkan susunan lampu di lampu taman sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik permutasi dengan blok berdampingan, pengujian kasus lampu, dan verifikasi arah titik cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada titik cincin lampu taman.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Indra, hitung faktorial unit sisa lampu, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kelompok 2 lampu disatukan dari 6 peserta lampu taman: (4)!x2!=48. Latihan: Untuk 7 lampu dengan blok 2, berapa hasilnya? Kunci: 240.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada lampu objek berbeda berhingga. Pengecualian mencakup konfigurasi berulang, distribusi probabilitas, serta koridor inklusi (D. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 5 C untuk mendukung kajian Bab 5 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada lampu taman, lupa membagi faktor rotasi titik cincin atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks panitia seminar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, penelaah akan mahir menganalisis susunan peserta di panitia seminar tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik permutasi dengan blok berdampingan, pengujian kasus peserta, dan verifikasi arah kursi.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada kursi panitia seminar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Rafi, hitung faktorial unit sisa peserta, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kelompok 3 peserta disatukan dari 6 peserta panitia seminar: (3)!x3!=36. Latihan: Untuk 7 peserta dengan blok 3, berapa hasilnya? Kunci: 144.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi peserta konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 5 D serta membuka jalan bagi awal Bab 6. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada panitia seminar, lupa membagi faktor rotasi kursi atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Permutasi dengan posisi terlarang</h2></summary>
<p><strong>Catatan:</strong> Menyaring posisi terlarang melalui komplemen dan pencacahan bertahap.</p>
<details>
<summary><h3>A. Dua orang tak bersebelahan</h3></summary>
<p><strong>Catatan:</strong> Telaah dua orang tak bersebelahan melalui konteks pelatihan guru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada dua orang tak bersebelahan, penelaah akan mahir menentukan susunan pendidik di pelatihan guru berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik permutasi dengan posisi terlarang, pengujian kasus pendidik, dan verifikasi arah meja bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada meja bundar pelatihan guru.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Vino, hitung faktorial unit sisa pendidik, terapkan koreksi syarat dua orang tak bersebelahan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Vino dan Wulan dilarang berdekatan dari 4 pendidik: 6-4=2. Latihan: Larang Vino,Wulan berdampingan pada 6 pendidik. Kunci: 120-48=72.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada pendidik objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Dua orang tak bersebelahan).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada penutup Bab 5 serta membuka jalan bagi Bab 6 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada pelatihan guru, lupa membagi faktor rotasi meja bundar atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>B. Menghitung lewat komplemen</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung lewat komplemen melalui konteks kalung mutiara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menghitung lewat komplemen, pelajar siap merumuskan susunan mutiara di kalung mutiara melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik permutasi dengan posisi terlarang, pengujian kasus mutiara, dan verifikasi arah mata rantai.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada mata rantai kalung mutiara.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Fajar, hitung faktorial unit sisa mutiara, terapkan koreksi syarat menghitung lewat komplemen, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Fajar dan Gita dilarang berdekatan dari 5 mutiara: 24-12=12. Latihan: Larang Fajar,Gita berdampingan pada 7 mutiara. Kunci: 720-240=480.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi mutiara konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Menghitung lewat komplemen).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 6 A untuk mendukung kajian Bab 6 C. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada kalung mutiara, lupa membagi faktor rotasi mata rantai atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks kartu permainan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pembelajar mampu menguraikan susunan kartu di kartu permainan sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik permutasi dengan posisi terlarang, pengujian kasus kartu, dan verifikasi arah tumpukan bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada tumpukan bundar kartu permainan.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Nisa, hitung faktorial unit sisa kartu, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Nisa dan Omar dilarang berdekatan dari 6 kartu: 120-48=72. Latihan: Larang Nisa,Omar berdampingan pada 8 kartu. Kunci: 5040-1440=3600.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi kartu himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 6 B serta membuka jalan bagi Bab 6 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada kartu permainan, lupa membagi faktor rotasi tumpukan bundar atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks jamuan makan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, mahasiswa bisa memecahkan susunan tamu di jamuan makan tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik permutasi dengan posisi terlarang, pengujian kasus tamu, dan verifikasi arah piring.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada piring jamuan makan.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Eko, hitung faktorial unit sisa tamu, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Eko dan Fani dilarang berdekatan dari 7 tamu: 720-240=480. Latihan: Larang Eko,Fani berdampingan pada 5 tamu. Kunci: 24-12=12.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tamu objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 6 C untuk mendukung kajian Bab 6 E. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada jamuan makan, lupa membagi faktor rotasi piring atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil melalui konteks lokakarya seni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mencatat hasil, pembaca sanggup memverifikasi susunan seniman di lokakarya seni berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik permutasi dengan posisi terlarang, pengujian kasus seniman, dan verifikasi arah alas.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada alas lokakarya seni.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Mita, hitung faktorial unit sisa seniman, terapkan koreksi syarat mencatat hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mita dan Nando dilarang berdekatan dari 8 seniman: 5040-1440=3600. Latihan: Larang Mita,Nando berdampingan pada 6 seniman. Kunci: 120-48=72.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi seniman konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Mencatat hasil).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 6 D serta membuka jalan bagi awal Bab 7. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada lokakarya seni, lupa membagi faktor rotasi alas atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Permutasi dengan urutan tetap</h2></summary>
<p><strong>Catatan:</strong> Mempertahankan urutan relatif sebagian anggota dengan membagi faktorialnya.</p>
<details>
<summary><h3>A. Dua orang berurutan tertentu</h3></summary>
<p><strong>Catatan:</strong> Telaah dua orang berurutan tertentu melalui konteks bendera hias.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada dua orang berurutan tertentu, pembaca sanggup memvalidasi susunan bendera di bendera hias melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik permutasi dengan urutan tetap, pengujian kasus bendera, dan verifikasi arah tiang bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada tiang bundar bendera hias.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Rafi, hitung faktorial unit sisa bendera, terapkan koreksi syarat dua orang berurutan tertentu, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Urutan searah 2 dari 6 bendera terkunci: 120/2=60. Latihan: Kunci urutan 2 dari 5 bendera pada bendera hias. Kunci: 12.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada bendera objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Dua orang berurutan tertentu).</p>
<h4>Keterkaitan</h4><p>Bersandar pada penutup Bab 6 serta membuka jalan bagi Bab 7 B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada bendera hias, lupa membagi faktor rotasi tiang bundar atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>B. Membagi faktorial</h3></summary>
<p><strong>Catatan:</strong> Telaah membagi faktorial melalui konteks stiker warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada membagi faktorial, khalayak diharapkan bisa menetapkan susunan stiker di stiker warna sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik permutasi dengan urutan tetap, pengujian kasus stiker, dan verifikasi arah lingkaran.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada lingkaran stiker warna.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Bima, hitung faktorial unit sisa stiker, terapkan koreksi syarat membagi faktorial, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Urutan searah 3 dari 7 stiker terkunci: 720/6=120. Latihan: Kunci urutan 3 dari 6 stiker pada stiker warna. Kunci: 20.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi stiker konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Membagi faktorial).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 7 A untuk mendukung kajian Bab 7 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada stiker warna, lupa membagi faktor rotasi lingkaran atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks diskusi kelompok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pembaca terampil menganalisis susunan mahasiswa di diskusi kelompok tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik permutasi dengan urutan tetap, pengujian kasus mahasiswa, dan verifikasi arah posisi.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada posisi diskusi kelompok.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Joko, hitung faktorial unit sisa mahasiswa, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Urutan searah 2 dari 8 mahasiswa terkunci: 5040/2=2520. Latihan: Kunci urutan 2 dari 7 mahasiswa pada diskusi kelompok. Kunci: 360.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi mahasiswa himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 7 B serta membuka jalan bagi Bab 7 D. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada diskusi kelompok, lupa membagi faktor rotasi posisi atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks simposium sains.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, peserta belajar dapat membuktikan susunan peneliti di simposium sains berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik permutasi dengan urutan tetap, pengujian kasus peneliti, dan verifikasi arah mimbar putar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada mimbar putar simposium sains.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Ardi, hitung faktorial unit sisa peneliti, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Urutan searah 3 dari 4 peneliti terkunci: 6/6=1. Latihan: Kunci urutan 3 dari 8 peneliti pada simposium sains. Kunci: 840.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada peneliti objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 7 C untuk mendukung kajian Bab 7 E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada simposium sains, lupa membagi faktor rotasi mimbar putar atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan menyusun melingkar melalui konteks upacara adat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada latihan menyusun melingkar, penelaah akan mahir mengkonstruksi susunan tetua di upacara adat mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik permutasi dengan urutan tetap, pengujian kasus tetua, dan verifikasi arah arena melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada arena melingkar upacara adat.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Indra, hitung faktorial unit sisa tetua, terapkan koreksi syarat latihan menyusun melingkar, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Urutan searah 2 dari 5 tetua terkunci: 24/2=12. Latihan: Kunci urutan 2 dari 5 tetua pada upacara adat. Kunci: 12.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tetua konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Latihan menyusun melingkar).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 7 D serta membuka jalan bagi Bab 7 F. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada upacara adat, lupa membagi faktor rotasi arena melingkar atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks lampu taman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, pelajar siap menentukan susunan lampu di lampu taman dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik permutasi dengan urutan tetap, pengujian kasus lampu, dan verifikasi arah titik cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada titik cincin lampu taman.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Rafi, hitung faktorial unit sisa lampu, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Urutan searah 3 dari 6 lampu terkunci: 120/6=20. Latihan: Kunci urutan 3 dari 6 lampu pada lampu taman. Kunci: 20.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi lampu himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (F. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 7 E untuk mendukung kajian awal Bab 8. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada lampu taman, lupa membagi faktor rotasi titik cincin atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Permutasi kalung</h2></summary>
<p><strong>Catatan:</strong> Membedakan gelang atau kalung yang simetris refleksi sehingga dibagi dua.</p>
<details>
<summary><h3>A. Putaran dan pantulan sama</h3></summary>
<p><strong>Catatan:</strong> Telaah putaran dan pantulan sama melalui konteks rapat dewan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada putaran dan pantulan sama, penelaah akan mahir menguraikan susunan direktur di rapat dewan sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik permutasi kalung, pengujian kasus direktur, dan verifikasi arah tempat duduk.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada tempat duduk rapat dewan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Mita, hitung faktorial unit sisa direktur, terapkan koreksi syarat putaran dan pantulan sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian 8 direktur bolak-balik (refleksi sah): (8-1)!/2=2520. Latihan: Variasi simetris cermin untuk 8 direktur adalah berapa? Kunci: 2520.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada direktur objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Putaran dan pantulan sama).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi penutup Bab 7 serta membuka jalan bagi Bab 8 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada rapat dewan, lupa membagi faktor rotasi tempat duduk atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>B. Rumus setengah</h3></summary>
<p><strong>Catatan:</strong> Telaah rumus setengah melalui konteks perayaan keluarga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada rumus setengah, pelajar siap memecahkan susunan kerabat di perayaan keluarga tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik permutasi kalung, pengujian kasus kerabat, dan verifikasi arah meja bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada meja bulat perayaan keluarga.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Vino, hitung faktorial unit sisa kerabat, terapkan koreksi syarat rumus setengah, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian 4 kerabat bolak-balik (refleksi sah): (4-1)!/2=3. Latihan: Variasi simetris cermin untuk 5 kerabat adalah berapa? Kunci: 12.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi kerabat konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Rumus setengah).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 8 A untuk mendukung kajian Bab 8 C. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada perayaan keluarga, lupa membagi faktor rotasi meja bulat atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>C. Contoh empat manik</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh empat manik melalui konteks pelatihan guru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh empat manik, pembelajar mampu memverifikasi susunan pendidik di pelatihan guru berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik permutasi kalung, pengujian kasus pendidik, dan verifikasi arah meja bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada meja bundar pelatihan guru.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Fajar, hitung faktorial unit sisa pendidik, terapkan koreksi syarat contoh empat manik, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian 5 pendidik bolak-balik (refleksi sah): (5-1)!/2=12. Latihan: Variasi simetris cermin untuk 6 pendidik adalah berapa? Kunci: 60.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi pendidik himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Contoh empat manik).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 8 B serta membuka jalan bagi Bab 8 D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada pelatihan guru, lupa membagi faktor rotasi meja bundar atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks kalung mutiara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, mahasiswa bisa menghitung susunan mutiara di kalung mutiara mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik permutasi kalung, pengujian kasus mutiara, dan verifikasi arah mata rantai.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada mata rantai kalung mutiara.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Nisa, hitung faktorial unit sisa mutiara, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian 6 mutiara bolak-balik (refleksi sah): (6-1)!/2=60. Latihan: Variasi simetris cermin untuk 7 mutiara adalah berapa? Kunci: 360.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada mutiara objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 8 C untuk mendukung kajian Bab 8 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada kalung mutiara, lupa membagi faktor rotasi mata rantai atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks kartu permainan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, pembaca sanggup menerjemahkan susunan kartu di kartu permainan dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik permutasi kalung, pengujian kasus kartu, dan verifikasi arah tumpukan bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada tumpukan bundar kartu permainan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Eko, hitung faktorial unit sisa kartu, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian 7 kartu bolak-balik (refleksi sah): (7-1)!/2=360. Latihan: Variasi simetris cermin untuk 8 kartu adalah berapa? Kunci: 2520.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi kartu konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 8 D serta membuka jalan bagi awal Bab 9. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada kartu permainan, lupa membagi faktor rotasi tumpukan bundar atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Permutasi bersyarat pada meja bundar</h2></summary>
<p><strong>Catatan:</strong> Memadukan syarat bersebelahan dan berhadapan pada meja bundar genap.</p>
<details>
<summary><h3>A. Syarat saling berhadapan</h3></summary>
<p><strong>Catatan:</strong> Telaah syarat saling berhadapan melalui konteks musyawarah warga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada syarat saling berhadapan, pembaca sanggup menganalisis susunan tokoh di musyawarah warga tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik permutasi bersyarat pada meja bundar, pengujian kasus tokoh, dan verifikasi arah tikar melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada tikar melingkar musyawarah warga.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Indra, hitung faktorial unit sisa tokoh, terapkan koreksi syarat syarat saling berhadapan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 6 tikar melingkar simetris, Indra berseberangan Jihan: sisa 4 tokoh mengisi 24 cara. Latihan: Hitung untuk 8 tikar melingkar berhadapan. Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tokoh objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Syarat saling berhadapan).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal penutup Bab 8 serta membuka jalan bagi Bab 9 B. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada musyawarah warga, lupa membagi faktor rotasi tikar melingkar atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh dua pasang</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh dua pasang melalui konteks kompetisi robot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh dua pasang, khalayak diharapkan bisa membuktikan susunan tim di kompetisi robot berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik permutasi bersyarat pada meja bundar, pengujian kasus tim, dan verifikasi arah lintasan cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada lintasan cincin kompetisi robot.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Rafi, hitung faktorial unit sisa tim, terapkan koreksi syarat contoh dua pasang, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 8 lintasan cincin simetris, Rafi berseberangan Sari: sisa 6 tim mengisi 720 cara. Latihan: Hitung untuk 6 lintasan cincin berhadapan. Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tim konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Contoh dua pasang).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 9 A untuk mendukung kajian Bab 9 C. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada kompetisi robot, lupa membagi faktor rotasi lintasan cincin atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks bendera hias.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pembaca terampil mengkonstruksi susunan bendera di bendera hias mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik permutasi bersyarat pada meja bundar, pengujian kasus bendera, dan verifikasi arah tiang bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada tiang bundar bendera hias.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Bima, hitung faktorial unit sisa bendera, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 6 tiang bundar simetris, Bima berseberangan Citra: sisa 4 bendera mengisi 24 cara. Latihan: Hitung untuk 8 tiang bundar berhadapan. Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi bendera himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 9 B serta membuka jalan bagi Bab 9 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada bendera hias, lupa membagi faktor rotasi tiang bundar atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks stiker warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, peserta belajar dapat menentukan susunan stiker di stiker warna dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik permutasi bersyarat pada meja bundar, pengujian kasus stiker, dan verifikasi arah lingkaran.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada lingkaran stiker warna.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Joko, hitung faktorial unit sisa stiker, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 8 lingkaran simetris, Joko berseberangan Klara: sisa 6 stiker mengisi 720 cara. Latihan: Hitung untuk 6 lingkaran berhadapan. Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada stiker objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 9 C untuk mendukung kajian Bab 9 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada stiker warna, lupa membagi faktor rotasi lingkaran atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil melalui konteks diskusi kelompok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mencatat hasil, penelaah akan mahir merumuskan susunan mahasiswa di diskusi kelompok serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik permutasi bersyarat pada meja bundar, pengujian kasus mahasiswa, dan verifikasi arah posisi.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada posisi diskusi kelompok.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Ardi, hitung faktorial unit sisa mahasiswa, terapkan koreksi syarat mencatat hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 6 posisi simetris, Ardi berseberangan Bela: sisa 4 mahasiswa mengisi 24 cara. Latihan: Hitung untuk 8 posisi berhadapan. Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi mahasiswa konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Mencatat hasil).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 9 D serta membuka jalan bagi awal Bab 10. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada diskusi kelompok, lupa membagi faktor rotasi posisi atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Permutasi dengan pemisahan jenis</h2></summary>
<p><strong>Catatan:</strong> Memisahkan dua kategori anggota menggunakan teknik pengisian celah.</p>
<details>
<summary><h3>A. Pria dan wanita berselang</h3></summary>
<p><strong>Catatan:</strong> Telaah pria dan wanita berselang melalui konteks gelang manik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada pria dan wanita berselang, penelaah akan mahir memverifikasi susunan batu di gelang manik berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik permutasi dengan pemisahan jenis, pengujian kasus batu, dan verifikasi arah simpul.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada simpul gelang manik.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Eko, hitung faktorial unit sisa batu, terapkan koreksi syarat pria dan wanita berselang, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 3 kelompok A dan 3 kelompok B selang-seling: (2)!x3!=12. Latihan: Ulangi untuk 4 pasang jenis di gelang manik. Kunci: 144.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada batu objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Pria dan wanita berselang).</p>
<h4>Keterkaitan</h4><p>Menyambung materi penutup Bab 9 serta membuka jalan bagi Bab 10 B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada gelang manik, lupa membagi faktor rotasi simpul atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks bunga meja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pelajar siap menghitung susunan tangkai di bunga meja mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik permutasi dengan pemisahan jenis, pengujian kasus tangkai, dan verifikasi arah pot bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada pot bulat bunga meja.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Mita, hitung faktorial unit sisa tangkai, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 kelompok A dan 4 kelompok B selang-seling: (3)!x4!=144. Latihan: Ulangi untuk 5 pasang jenis di bunga meja. Kunci: 2880.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tangkai konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 10 A untuk mendukung kajian Bab 10 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada bunga meja, lupa membagi faktor rotasi pot bulat atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks rapat dewan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, pembelajar mampu menerjemahkan susunan direktur di rapat dewan dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik permutasi dengan pemisahan jenis, pengujian kasus direktur, dan verifikasi arah tempat duduk.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada tempat duduk rapat dewan.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Vino, hitung faktorial unit sisa direktur, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 5 kelompok A dan 5 kelompok B selang-seling: (4)!x5!=2880. Latihan: Ulangi untuk 3 pasang jenis di rapat dewan. Kunci: 12.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi direktur himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 10 B serta membuka jalan bagi Bab 10 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada rapat dewan, lupa membagi faktor rotasi tempat duduk atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Telaah menuliskan rapi melalui konteks perayaan keluarga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menuliskan rapi, mahasiswa bisa memvalidasi susunan kerabat di perayaan keluarga serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik permutasi dengan pemisahan jenis, pengujian kasus kerabat, dan verifikasi arah meja bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada meja bulat perayaan keluarga.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Fajar, hitung faktorial unit sisa kerabat, terapkan koreksi syarat menuliskan rapi, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 3 kelompok A dan 3 kelompok B selang-seling: (2)!x3!=12. Latihan: Ulangi untuk 4 pasang jenis di perayaan keluarga. Kunci: 144.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada kerabat objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menuliskan rapi).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 10 C untuk mendukung kajian Bab 10 E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada perayaan keluarga, lupa membagi faktor rotasi meja bulat atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan menyusun melingkar melalui konteks pelatihan guru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada latihan menyusun melingkar, pembaca sanggup menetapkan susunan pendidik di pelatihan guru berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik permutasi dengan pemisahan jenis, pengujian kasus pendidik, dan verifikasi arah meja bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada meja bundar pelatihan guru.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Nisa, hitung faktorial unit sisa pendidik, terapkan koreksi syarat latihan menyusun melingkar, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 kelompok A dan 4 kelompok B selang-seling: (3)!x4!=144. Latihan: Ulangi untuk 5 pasang jenis di pelatihan guru. Kunci: 2880.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi pendidik konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Latihan menyusun melingkar).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 10 D serta membuka jalan bagi Bab 10 F. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada pelatihan guru, lupa membagi faktor rotasi meja bundar atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks kalung mutiara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, khalayak diharapkan bisa menganalisis susunan mutiara di kalung mutiara melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik permutasi dengan pemisahan jenis, pengujian kasus mutiara, dan verifikasi arah mata rantai.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada mata rantai kalung mutiara.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Eko, hitung faktorial unit sisa mutiara, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 5 kelompok A dan 5 kelompok B selang-seling: (4)!x5!=2880. Latihan: Ulangi untuk 3 pasang jenis di kalung mutiara. Kunci: 12.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi mutiara himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (F. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 10 E untuk mendukung kajian awal Bab 11. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada kalung mutiara, lupa membagi faktor rotasi mata rantai atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tabel kasus permutasi bersyarat</h2></summary>
<p><strong>Catatan:</strong> Mengelompokkan kasus permutasi bersyarat dalam tabel partisi saling lepas.</p>
<details>
<summary><h3>A. Kolom syarat</h3></summary>
<p><strong>Catatan:</strong> Telaah kolom syarat melalui konteks pion papan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada kolom syarat, pembaca sanggup mengkonstruksi susunan pion di pion papan mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik tabel kasus permutasi bersyarat, pengujian kasus pion, dan verifikasi arah petak melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada petak melingkar pion papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Ardi, hitung faktorial unit sisa pion, terapkan koreksi syarat kolom syarat, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partisi 4 pion bagi Ardi,Bela: dekat=4, pisah=2, cek=6=6. Latihan: Partisi 5 pion serupa. Kunci: dekat=12, pisah=12.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada pion objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Kolom syarat).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep penutup Bab 10 serta membuka jalan bagi Bab 11 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada pion papan, lupa membagi faktor rotasi petak melingkar atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>B. Baris rumus</h3></summary>
<p><strong>Catatan:</strong> Telaah baris rumus melalui konteks turnamen catur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada baris rumus, khalayak diharapkan bisa menentukan susunan pecatur di turnamen catur dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik tabel kasus permutasi bersyarat, pengujian kasus pecatur, dan verifikasi arah bangku.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada bangku turnamen catur.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Indra, hitung faktorial unit sisa pecatur, terapkan koreksi syarat baris rumus, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partisi 5 pecatur bagi Indra,Jihan: dekat=12, pisah=12, cek=24=24. Latihan: Partisi 6 pecatur serupa. Kunci: dekat=48, pisah=72.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi pecatur konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Baris rumus).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 11 A untuk mendukung kajian Bab 11 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada turnamen catur, lupa membagi faktor rotasi bangku atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh pengisian melalui konteks musyawarah warga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh pengisian, pembaca terampil merumuskan susunan tokoh di musyawarah warga serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik tabel kasus permutasi bersyarat, pengujian kasus tokoh, dan verifikasi arah tikar melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada tikar melingkar musyawarah warga.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Rafi, hitung faktorial unit sisa tokoh, terapkan koreksi syarat contoh pengisian, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partisi 6 tokoh bagi Rafi,Sari: dekat=48, pisah=72, cek=120=120. Latihan: Partisi 7 tokoh serupa. Kunci: dekat=240, pisah=480.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi tokoh himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Contoh pengisian).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 11 B serta membuka jalan bagi Bab 11 D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada musyawarah warga, lupa membagi faktor rotasi tikar melingkar atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks kompetisi robot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, peserta belajar dapat menguraikan susunan tim di kompetisi robot berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik tabel kasus permutasi bersyarat, pengujian kasus tim, dan verifikasi arah lintasan cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada lintasan cincin kompetisi robot.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Bima, hitung faktorial unit sisa tim, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partisi 7 tim bagi Bima,Citra: dekat=240, pisah=480, cek=720=720. Latihan: Partisi 8 tim serupa. Kunci: dekat=1440, pisah=3600.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tim objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 11 C untuk mendukung kajian Bab 11 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada kompetisi robot, lupa membagi faktor rotasi lintasan cincin atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks bendera hias.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, penelaah akan mahir memecahkan susunan bendera di bendera hias melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik tabel kasus permutasi bersyarat, pengujian kasus bendera, dan verifikasi arah tiang bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada tiang bundar bendera hias.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Joko, hitung faktorial unit sisa bendera, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partisi 8 bendera bagi Joko,Klara: dekat=1440, pisah=3600, cek=5040=5040. Latihan: Partisi 5 bendera serupa. Kunci: dekat=12, pisah=12.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi bendera konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 11 D serta membuka jalan bagi awal Bab 12. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada bendera hias, lupa membagi faktor rotasi tiang bundar atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum permutasi bersyarat</h2></summary>
<p><strong>Catatan:</strong> Mengurai kesalahan umum akibat lupa rotasi, refleksi ganda, atau blok terpecah.</p>
<details>
<summary><h3>A. Lupa membagi putaran</h3></summary>
<p><strong>Catatan:</strong> Telaah lupa membagi putaran melalui konteks sidang pleno.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada lupa membagi putaran, penelaah akan mahir menerjemahkan susunan delegasi di sidang pleno dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik kesalahan umum permutasi bersyarat, pengujian kasus delegasi, dan verifikasi arah kursi bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada kursi bundar sidang pleno.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Nisa, hitung faktorial unit sisa delegasi, terapkan koreksi syarat lupa membagi putaran, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengira 6 delegasi berjumlah 720 meleset 6x; nilai sah 120. Latihan: Koreksi klaim kalung 8 delegasi=40320. Kunci: (7)!/2=2520.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada delegasi objek berbeda berhingga. Tidak menyinggung pencacahan multihimpunan, distribusi peluang, maupun PIE lanjutan (A. Lupa membagi putaran).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada penutup Bab 11 serta membuka jalan bagi Bab 12 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada sidang pleno, lupa membagi faktor rotasi kursi bundar atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>B. Salah menyatukan blok</h3></summary>
<p><strong>Catatan:</strong> Telaah salah menyatukan blok melalui konteks festival musik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada salah menyatukan blok, pelajar siap memvalidasi susunan musisi di festival musik serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik kesalahan umum permutasi bersyarat, pengujian kasus musisi, dan verifikasi arah panggung bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada panggung bundar festival musik.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Eko, hitung faktorial unit sisa musisi, terapkan koreksi syarat salah menyatukan blok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengira 7 musisi berjumlah 5040 meleset 7x; nilai sah 720. Latihan: Koreksi klaim kalung 5 musisi=120. Kunci: (4)!/2=12.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi musisi konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Salah menyatukan blok).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 12 A untuk mendukung kajian Bab 12 C. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada festival musik, lupa membagi faktor rotasi panggung bundar atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>C. Mengabaikan larangan</h3></summary>
<p><strong>Catatan:</strong> Telaah mengabaikan larangan melalui konteks gelang manik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mengabaikan larangan, pembelajar mampu menetapkan susunan batu di gelang manik berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik kesalahan umum permutasi bersyarat, pengujian kasus batu, dan verifikasi arah simpul.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada simpul gelang manik.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Mita, hitung faktorial unit sisa batu, terapkan koreksi syarat mengabaikan larangan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengira 8 batu berjumlah 40320 meleset 8x; nilai sah 5040. Latihan: Koreksi klaim kalung 6 batu=720. Kunci: (5)!/2=60.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi batu himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Mengabaikan larangan).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 12 B serta membuka jalan bagi Bab 12 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada gelang manik, lupa membagi faktor rotasi simpul atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Telaah cara memperbaiki melalui konteks bunga meja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada cara memperbaiki, mahasiswa bisa menganalisis susunan tangkai di bunga meja melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik kesalahan umum permutasi bersyarat, pengujian kasus tangkai, dan verifikasi arah pot bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada pot bulat bunga meja.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Vino, hitung faktorial unit sisa tangkai, terapkan koreksi syarat cara memperbaiki, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengira 4 tangkai berjumlah 24 meleset 4x; nilai sah 6. Latihan: Koreksi klaim kalung 7 tangkai=5040. Kunci: (6)!/2=360.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tangkai objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Cara memperbaiki).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 12 C untuk mendukung kajian Bab 12 E. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada bunga meja, lupa membagi faktor rotasi pot bulat atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil melalui konteks rapat dewan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mencatat hasil, pembaca sanggup membuktikan susunan direktur di rapat dewan sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik kesalahan umum permutasi bersyarat, pengujian kasus direktur, dan verifikasi arah tempat duduk.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada tempat duduk rapat dewan.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Fajar, hitung faktorial unit sisa direktur, terapkan koreksi syarat mencatat hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengira 5 direktur berjumlah 120 meleset 5x; nilai sah 24. Latihan: Koreksi klaim kalung 8 direktur=40320. Kunci: (7)!/2=2520.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi direktur konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Mencatat hasil).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 12 D serta membuka jalan bagi awal Bab 13. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada rapat dewan, lupa membagi faktor rotasi tempat duduk atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan permutasi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Menyediakan paket latihan komputasi permutasi melingkar lintas ukuran n.</p>
<details>
<summary><h3>A. Soal empat orang</h3></summary>
<p><strong>Catatan:</strong> Telaah soal empat orang melalui konteks pertemuan alumni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada soal empat orang, pembaca sanggup merumuskan susunan lulusan di pertemuan alumni serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik latihan permutasi lingkaran, pengujian kasus lulusan, dan verifikasi arah bangku taman.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada bangku taman pertemuan alumni.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Joko, hitung faktorial unit sisa lulusan, terapkan koreksi syarat soal empat orang, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung langsung n=8: siklis=5040, kalung=2520. Latihan: Rasio linear terhadap kalung untuk n=7. Kunci: 2x7=14.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada lulusan objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Soal empat orang).</p>
<h4>Keterkaitan</h4><p>Bersandar pada penutup Bab 12 serta membuka jalan bagi Bab 13 B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada pertemuan alumni, lupa membagi faktor rotasi bangku taman atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>B. Soal enam orang</h3></summary>
<p><strong>Catatan:</strong> Telaah soal enam orang melalui konteks gantungan kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada soal enam orang, khalayak diharapkan bisa menguraikan susunan kunci di gantungan kunci berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik latihan permutasi lingkaran, pengujian kasus kunci, dan verifikasi arah ring logam.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada ring logam gantungan kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Ardi, hitung faktorial unit sisa kunci, terapkan koreksi syarat soal enam orang, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung langsung n=4: siklis=6, kalung=3. Latihan: Rasio linear terhadap kalung untuk n=8. Kunci: 2x8=16.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi kunci konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Soal enam orang).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 13 A untuk mendukung kajian Bab 13 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada gantungan kunci, lupa membagi faktor rotasi ring logam atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Telaah soal campuran melalui konteks pion papan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada soal campuran, pembaca terampil memecahkan susunan pion di pion papan melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik latihan permutasi lingkaran, pengujian kasus pion, dan verifikasi arah petak melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada petak melingkar pion papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Indra, hitung faktorial unit sisa pion, terapkan koreksi syarat soal campuran, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung langsung n=5: siklis=24, kalung=12. Latihan: Rasio linear terhadap kalung untuk n=5. Kunci: 2x5=10.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi pion himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Soal campuran).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 13 B serta membuka jalan bagi Bab 13 D. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada pion papan, lupa membagi faktor rotasi petak melingkar atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Telaah pembahasan melalui konteks turnamen catur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada pembahasan, peserta belajar dapat memverifikasi susunan pecatur di turnamen catur sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik latihan permutasi lingkaran, pengujian kasus pecatur, dan verifikasi arah bangku.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada bangku turnamen catur.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Rafi, hitung faktorial unit sisa pecatur, terapkan koreksi syarat pembahasan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung langsung n=6: siklis=120, kalung=60. Latihan: Rasio linear terhadap kalung untuk n=6. Kunci: 2x6=12.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada pecatur objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Pembahasan).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 13 C untuk mendukung kajian Bab 13 E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada turnamen catur, lupa membagi faktor rotasi bangku atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan menyusun melingkar melalui konteks musyawarah warga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada latihan menyusun melingkar, penelaah akan mahir menghitung susunan tokoh di musyawarah warga tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik latihan permutasi lingkaran, pengujian kasus tokoh, dan verifikasi arah tikar melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada tikar melingkar musyawarah warga.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Bima, hitung faktorial unit sisa tokoh, terapkan koreksi syarat latihan menyusun melingkar, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung langsung n=7: siklis=720, kalung=360. Latihan: Rasio linear terhadap kalung untuk n=7. Kunci: 2x7=14.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tokoh konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Latihan menyusun melingkar).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 13 D serta membuka jalan bagi Bab 13 F. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada musyawarah warga, lupa membagi faktor rotasi tikar melingkar atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks kompetisi robot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, pelajar siap menerjemahkan susunan tim di kompetisi robot berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik latihan permutasi lingkaran, pengujian kasus tim, dan verifikasi arah lintasan cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada lintasan cincin kompetisi robot.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Joko, hitung faktorial unit sisa tim, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung langsung n=8: siklis=5040, kalung=2520. Latihan: Rasio linear terhadap kalung untuk n=8. Kunci: 2x8=16.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi tim himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (F. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 13 E untuk mendukung kajian awal Bab 14. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada kompetisi robot, lupa membagi faktor rotasi lintasan cincin atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan permutasi blok</h2></summary>
<p><strong>Catatan:</strong> Menguji keterampilan pemodelan satu atau beberapa blok sekaligus.</p>
<details>
<summary><h3>A. Soal dua blok</h3></summary>
<p><strong>Catatan:</strong> Telaah soal dua blok melalui konteks lampu taman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada soal dua blok, penelaah akan mahir menetapkan susunan lampu di lampu taman berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik latihan permutasi blok, pengujian kasus lampu, dan verifikasi arah titik cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada titik cincin lampu taman.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Fajar, hitung faktorial unit sisa lampu, terapkan koreksi syarat soal dua blok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua blok berpasangan dari 6 lampu pada lampu taman: (3)!x4=24. Latihan: Ulangi untuk 7 lampu. Kunci: 96.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada lampu objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Soal dua blok).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi penutup Bab 13 serta membuka jalan bagi Bab 14 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada lampu taman, lupa membagi faktor rotasi titik cincin atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>B. Soal tiga blok</h3></summary>
<p><strong>Catatan:</strong> Telaah soal tiga blok melalui konteks panitia seminar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada soal tiga blok, pelajar siap menganalisis susunan peserta di panitia seminar melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik latihan permutasi blok, pengujian kasus peserta, dan verifikasi arah kursi.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada kursi panitia seminar.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Nisa, hitung faktorial unit sisa peserta, terapkan koreksi syarat soal tiga blok, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua blok berpasangan dari 7 peserta pada panitia seminar: (4)!x4=96. Latihan: Ulangi untuk 6 peserta. Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi peserta konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Soal tiga blok).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 14 A untuk mendukung kajian Bab 14 C. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada panitia seminar, lupa membagi faktor rotasi kursi atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Telaah soal campuran melalui konteks sidang pleno.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada soal campuran, pembelajar mampu membuktikan susunan delegasi di sidang pleno sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik latihan permutasi blok, pengujian kasus delegasi, dan verifikasi arah kursi bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada kursi bundar sidang pleno.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Eko, hitung faktorial unit sisa delegasi, terapkan koreksi syarat soal campuran, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua blok berpasangan dari 6 delegasi pada sidang pleno: (3)!x4=24. Latihan: Ulangi untuk 7 delegasi. Kunci: 96.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi delegasi himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Soal campuran).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 14 B serta membuka jalan bagi Bab 14 D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada sidang pleno, lupa membagi faktor rotasi kursi bundar atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Telaah pembahasan melalui konteks festival musik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada pembahasan, mahasiswa bisa mengkonstruksi susunan musisi di festival musik tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik latihan permutasi blok, pengujian kasus musisi, dan verifikasi arah panggung bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada panggung bundar festival musik.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Mita, hitung faktorial unit sisa musisi, terapkan koreksi syarat pembahasan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua blok berpasangan dari 7 musisi pada festival musik: (4)!x4=96. Latihan: Ulangi untuk 6 musisi. Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada musisi objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Pembahasan).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 14 C untuk mendukung kajian Bab 14 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada festival musik, lupa membagi faktor rotasi panggung bundar atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks gelang manik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, pembaca sanggup menentukan susunan batu di gelang manik berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik latihan permutasi blok, pengujian kasus batu, dan verifikasi arah simpul.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada simpul gelang manik.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Vino, hitung faktorial unit sisa batu, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua blok berpasangan dari 6 batu pada gelang manik: (3)!x4=24. Latihan: Ulangi untuk 7 batu. Kunci: 96.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi batu konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 14 D serta membuka jalan bagi awal Bab 15. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada gelang manik, lupa membagi faktor rotasi simpul atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita susunan meja</h2></summary>
<p><strong>Catatan:</strong> Menerapkan model siklis pada soal cerita meja makan, seminar, dan rapat.</p>
<details>
<summary><h3>A. Membaca syarat duduk</h3></summary>
<p><strong>Catatan:</strong> Telaah membaca syarat duduk melalui konteks jamuan makan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada membaca syarat duduk, pembaca sanggup memecahkan susunan tamu di jamuan makan melalui verifikasi kasus kecil.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik soal cerita susunan meja, pengujian kasus tamu, dan verifikasi arah piring.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada piring jamuan makan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Bima, hitung faktorial unit sisa tamu, terapkan koreksi syarat membaca syarat duduk, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Moderator plus 2 pasang (5 tamu) duduk bebas: 4!=24. Latihan: Tambah 1 pasang lagi (7 tamu). Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tamu objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Membaca syarat duduk).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal penutup Bab 14 serta membuka jalan bagi Bab 15 B. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada jamuan makan, lupa membagi faktor rotasi piring atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>B. Memilih rumus</h3></summary>
<p><strong>Catatan:</strong> Telaah memilih rumus melalui konteks lokakarya seni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memilih rumus, khalayak diharapkan bisa memverifikasi susunan seniman di lokakarya seni sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik soal cerita susunan meja, pengujian kasus seniman, dan verifikasi arah alas.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada alas lokakarya seni.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Joko, hitung faktorial unit sisa seniman, terapkan koreksi syarat memilih rumus, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Moderator plus 3 pasang (7 seniman) duduk bebas: 6!=720. Latihan: Tambah 1 pasang lagi (9 seniman). Kunci: 40320.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi seniman konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Memilih rumus).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 15 A untuk mendukung kajian Bab 15 C. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada lokakarya seni, lupa membagi faktor rotasi alas atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung melalui konteks pertemuan alumni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menghitung, pembaca terampil menghitung susunan lulusan di pertemuan alumni tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik soal cerita susunan meja, pengujian kasus lulusan, dan verifikasi arah bangku taman.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada bangku taman pertemuan alumni.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Ardi, hitung faktorial unit sisa lulusan, terapkan koreksi syarat menghitung, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Moderator plus 4 pasang (9 lulusan) duduk bebas: 8!=40320. Latihan: Tambah 1 pasang lagi (11 lulusan). Kunci: 3628800.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi lulusan himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Menghitung).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 15 B serta membuka jalan bagi Bab 15 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada pertemuan alumni, lupa membagi faktor rotasi bangku taman atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks gantungan kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, peserta belajar dapat menerjemahkan susunan kunci di gantungan kunci berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik soal cerita susunan meja, pengujian kasus kunci, dan verifikasi arah ring logam.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada ring logam gantungan kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Indra, hitung faktorial unit sisa kunci, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Moderator plus 2 pasang (5 kunci) duduk bebas: 4!=24. Latihan: Tambah 1 pasang lagi (7 kunci). Kunci: 720.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada kunci objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 15 C untuk mendukung kajian Bab 15 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada gantungan kunci, lupa membagi faktor rotasi ring logam atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil melalui konteks pion papan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mencatat hasil, penelaah akan mahir memvalidasi susunan pion di pion papan mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik soal cerita susunan meja, pengujian kasus pion, dan verifikasi arah petak melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada petak melingkar pion papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Rafi, hitung faktorial unit sisa pion, terapkan koreksi syarat mencatat hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Moderator plus 3 pasang (7 pion) duduk bebas: 6!=720. Latihan: Tambah 1 pasang lagi (9 pion). Kunci: 40320.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi pion konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Mencatat hasil).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 15 D serta membuka jalan bagi awal Bab 16. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada pion papan, lupa membagi faktor rotasi petak melingkar atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Membandingkan lingkaran dan linear</h2></summary>
<p><strong>Catatan:</strong> Menyandingkan perbedaan struktur linear, siklis, dan kalung secara kuantitatif.</p>
<details>
<summary><h3>A. Hasil lebih kecil</h3></summary>
<p><strong>Catatan:</strong> Telaah hasil lebih kecil melalui konteks simposium sains.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada hasil lebih kecil, penelaah akan mahir membuktikan susunan peneliti di simposium sains sampai hasil akhir teruji.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik membandingkan lingkaran dan linear, pengujian kasus peneliti, dan verifikasi arah mimbar putar.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada mimbar putar simposium sains.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Vino, hitung faktorial unit sisa peneliti, terapkan koreksi syarat hasil lebih kecil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan n=4: linear 24, siklis 6, kalung 3. Latihan: Sajikan triple untuk n=8. Kunci: 40320, 5040, 2520.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada peneliti objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Hasil lebih kecil).</p>
<h4>Keterkaitan</h4><p>Menyambung materi penutup Bab 15 serta membuka jalan bagi Bab 16 B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada simposium sains, lupa membagi faktor rotasi mimbar putar atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh pembanding melalui konteks upacara adat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada contoh pembanding, pelajar siap mengkonstruksi susunan tetua di upacara adat tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik membandingkan lingkaran dan linear, pengujian kasus tetua, dan verifikasi arah arena melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada arena melingkar upacara adat.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Fajar, hitung faktorial unit sisa tetua, terapkan koreksi syarat contoh pembanding, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan n=5: linear 120, siklis 24, kalung 12. Latihan: Sajikan triple untuk n=5. Kunci: 120, 24, 12.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi tetua konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Contoh pembanding).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 16 A untuk mendukung kajian Bab 16 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada upacara adat, lupa membagi faktor rotasi arena melingkar atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil melalui konteks lampu taman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa hasil, pembelajar mampu menentukan susunan lampu di lampu taman berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik membandingkan lingkaran dan linear, pengujian kasus lampu, dan verifikasi arah titik cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada titik cincin lampu taman.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Nisa, hitung faktorial unit sisa lampu, terapkan koreksi syarat memeriksa hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan n=6: linear 720, siklis 120, kalung 60. Latihan: Sajikan triple untuk n=6. Kunci: 720, 120, 60.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi lampu himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Memeriksa hasil).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 16 B serta membuka jalan bagi Bab 16 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada lampu taman, lupa membagi faktor rotasi titik cincin atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks panitia seminar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, mahasiswa bisa merumuskan susunan peserta di panitia seminar mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik membandingkan lingkaran dan linear, pengujian kasus peserta, dan verifikasi arah kursi.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada kursi panitia seminar.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Eko, hitung faktorial unit sisa peserta, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan n=7: linear 5040, siklis 720, kalung 360. Latihan: Sajikan triple untuk n=7. Kunci: 5040, 720, 360.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada peserta objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 16 C untuk mendukung kajian Bab 16 E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada panitia seminar, lupa membagi faktor rotasi kursi atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan menyusun melingkar melalui konteks sidang pleno.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada latihan menyusun melingkar, pembaca sanggup menguraikan susunan delegasi di sidang pleno dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik membandingkan lingkaran dan linear, pengujian kasus delegasi, dan verifikasi arah kursi bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Terminologi inti: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada kursi bundar sidang pleno.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Mita, hitung faktorial unit sisa delegasi, terapkan koreksi syarat latihan menyusun melingkar, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan n=8: linear 40320, siklis 5040, kalung 2520. Latihan: Sajikan triple untuk n=8. Kunci: 40320, 5040, 2520.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi delegasi konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Latihan menyusun melingkar).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 16 D serta membuka jalan bagi Bab 16 F. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Salah tafsir populer: Pada sidang pleno, lupa membagi faktor rotasi kursi bundar atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks festival musik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, khalayak diharapkan bisa memecahkan susunan musisi di festival musik serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik membandingkan lingkaran dan linear, pengujian kasus musisi, dan verifikasi arah panggung bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Definisi ringkas: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada panggung bundar festival musik.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Vino, hitung faktorial unit sisa musisi, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan n=4: linear 24, siklis 6, kalung 3. Latihan: Sajikan triple untuk n=5. Kunci: 120, 24, 12.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi musisi himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (F. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 16 E untuk mendukung kajian awal Bab 17. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf hitungan: Pada festival musik, lupa membagi faktor rotasi panggung bundar atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan syarat ganda</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan kombinasi syarat ganda memakai komplemen dan pembagian kasus.</p>
<details>
<summary><h3>A. Membaca dua syarat</h3></summary>
<p><strong>Catatan:</strong> Telaah membaca dua syarat melalui konteks kalung mutiara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada membaca dua syarat, pembaca sanggup menghitung susunan mutiara di kalung mutiara tanpa keliru membagi rotasi.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik gabungan syarat ganda, pengujian kasus mutiara, dan verifikasi arah mata rantai.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada mata rantai kalung mutiara.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Rafi, hitung faktorial unit sisa mutiara, terapkan koreksi syarat membaca dua syarat, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: (Rafi,Sari) rapat tapi pasangan lain terpisah dari 6 mutiara: 48-24=24. Latihan: Hitung bagi 7 mutiara. Kunci: 144.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada mutiara objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Membaca dua syarat).</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep penutup Bab 16 serta membuka jalan bagi Bab 17 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada kalung mutiara, lupa membagi faktor rotasi mata rantai atau membagi dua padahal arah Rafi dan Sari berbeda.</p>
</details>
<details>
<summary><h3>B. Memecah kasus</h3></summary>
<p><strong>Catatan:</strong> Telaah memecah kasus melalui konteks kartu permainan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memecah kasus, khalayak diharapkan bisa menerjemahkan susunan kartu di kartu permainan berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi pembagian faktorial pengulang pada topik gabungan syarat ganda, pengujian kasus kartu, dan verifikasi arah tumpukan bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada tumpukan bundar kartu permainan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: Tetapkan patokan Bima, hitung faktorial unit sisa kartu, terapkan koreksi syarat memecah kasus, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: (Bima,Citra) rapat tapi pasangan lain terpisah dari 7 kartu: 240-96=144. Latihan: Hitung bagi 6 kartu. Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi kartu konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Memecah kasus).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada Bab 17 A untuk mendukung kajian Bab 17 C. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada kartu permainan, lupa membagi faktor rotasi tumpukan bundar atau membagi dua padahal arah Bima dan Citra berbeda.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung melalui konteks jamuan makan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menghitung, pembaca terampil memvalidasi susunan tamu di jamuan makan mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas pengujian arah orientasi pada topik gabungan syarat ganda, pengujian kasus tamu, dan verifikasi arah piring.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada piring jamuan makan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tahapan penyelesaian: Tetapkan patokan Joko, hitung faktorial unit sisa tamu, terapkan koreksi syarat menghitung, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: (Joko,Klara) rapat tapi pasangan lain terpisah dari 6 tamu: 48-24=24. Latihan: Hitung bagi 7 tamu. Kunci: 144.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi tamu himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Menghitung).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 17 B serta membuka jalan bagi Bab 17 D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada jamuan makan, lupa membagi faktor rotasi piring atau membagi dua padahal arah Joko dan Klara berbeda.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa melalui konteks lokakarya seni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa, peserta belajar dapat menetapkan susunan seniman di lokakarya seni dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat penghitungan unit blok pada topik gabungan syarat ganda, pengujian kasus seniman, dan verifikasi arah alas.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada alas lokakarya seni.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata cara: Tetapkan patokan Ardi, hitung faktorial unit sisa seniman, terapkan koreksi syarat memeriksa, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: (Ardi,Bela) rapat tapi pasangan lain terpisah dari 7 seniman: 240-96=144. Latihan: Hitung bagi 6 seniman. Kunci: 24.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada seniman objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Memeriksa).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 17 C untuk mendukung kajian Bab 17 E. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada lokakarya seni, lupa membagi faktor rotasi alas atau membagi dua padahal arah Ardi dan Bela berbeda.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa putaran yang sama melalui konteks pertemuan alumni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada memeriksa putaran yang sama, penelaah akan mahir menganalisis susunan lulusan di pertemuan alumni serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup identifikasi putaran setara pada topik gabungan syarat ganda, pengujian kasus lulusan, dan verifikasi arah bangku taman.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang standar: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada bangku taman pertemuan alumni.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: Tetapkan patokan Indra, hitung faktorial unit sisa lulusan, terapkan koreksi syarat memeriksa putaran yang sama, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: (Indra,Jihan) rapat tapi pasangan lain terpisah dari 6 lulusan: 48-24=24. Latihan: Hitung bagi 7 lulusan. Kunci: 144.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi lulusan konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Memeriksa putaran yang sama).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 17 D serta membuka jalan bagi awal Bab 18. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Hambatan sering: Pada pertemuan alumni, lupa membagi faktor rotasi bangku taman atau membagi dua padahal arah Indra dan Jihan berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus susunan rapat keluarga</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh teknik buku dalam kajian penataan duduk rapat keluarga.</p>
<details>
<summary><h3>A. Membaca syarat</h3></summary>
<p><strong>Catatan:</strong> Telaah membaca syarat melalui konteks stiker warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada membaca syarat, penelaah akan mahir menentukan susunan stiker di stiker warna berbekal hitungan faktorial tepat.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik kajian kasus susunan rapat keluarga, pengujian kasus stiker, dan verifikasi arah lingkaran.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah simbol: P_s(6)=(6-1)! untuk siklus, P_k=(6-1)!/2 bagi refleksi, n!=6 faktorial, kontekstual pada lingkaran stiker warna.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Mita, hitung faktorial unit sisa stiker, terapkan koreksi syarat membaca syarat, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 8 anggota stiker warna, Mita dan Nando berdampingan menghasilkan (6)!x2=1440. Latihan: Jika keduanya dilarang dekat pada 6 stiker? Kunci: 72.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada stiker objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (A. Membaca syarat).</p>
<h4>Keterkaitan</h4><p>Mengacu langsung pada penutup Bab 17 serta membuka jalan bagi Bab 18 B. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.3.</p>
<h4>Kesalahan umum</h4><p>Celah rawan: Pada stiker warna, lupa membagi faktor rotasi lingkaran atau membagi dua padahal arah Mita dan Nando berbeda.</p>
</details>
<details>
<summary><h3>B. Menyusun</h3></summary>
<p><strong>Catatan:</strong> Telaah menyusun melalui konteks diskusi kelompok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyusun, pelajar siap merumuskan susunan mahasiswa di diskusi kelompok mengikuti kaidah pencacahan sah.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup pengujian arah orientasi pada topik kajian kasus susunan rapat keluarga, pengujian kasus mahasiswa, dan verifikasi arah posisi.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol kerja: P_s(7)=(7-1)! untuk siklus, P_k=(7-1)!/2 bagi refleksi, n!=7 faktorial, kontekstual pada posisi diskusi kelompok.</p>
<h4>Rumus &amp; prosedur</h4><p>Strategi terstruktur: Tetapkan patokan Vino, hitung faktorial unit sisa mahasiswa, terapkan koreksi syarat menyusun, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 anggota diskusi kelompok, Vino dan Wulan berdampingan menghasilkan (2)!x2=4. Latihan: Jika keduanya dilarang dekat pada 7 mahasiswa? Kunci: 480.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi mahasiswa konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (B. Menyusun).</p>
<h4>Keterkaitan</h4><p>Bersandar pada Bab 18 A untuk mendukung kajian Bab 18 C. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan klasik: Pada diskusi kelompok, lupa membagi faktor rotasi posisi atau membagi dua padahal arah Vino dan Wulan berbeda.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung melalui konteks simposium sains.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menghitung, pembelajar mampu menguraikan susunan peneliti di simposium sains dengan alasan simetri akurat.</p>
<h4>Poin bahasan</h4><p>Fokus utama meliputi penghitungan unit blok pada topik kajian kasus susunan rapat keluarga, pengujian kasus peneliti, dan verifikasi arah mimbar putar.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi utama: P_s(8)=(8-1)! untuk siklus, P_k=(8-1)!/2 bagi refleksi, n!=8 faktorial, kontekstual pada mimbar putar simposium sains.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: Tetapkan patokan Fajar, hitung faktorial unit sisa peneliti, terapkan koreksi syarat menghitung, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 5 anggota simposium sains, Fajar dan Gita berdampingan menghasilkan (3)!x2=12. Latihan: Jika keduanya dilarang dekat pada 8 peneliti? Kunci: 3600.</p>
<h4>Batas Cakupan</h4><p>Asumsi kerja meliputi peneliti himpunan hingga beridentitas jelas. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (C. Menghitung).</p>
<h4>Keterkaitan</h4><p>Meneruskan fondasi Bab 18 B serta membuka jalan bagi Bab 18 D. Sumber: Brualdi, R. A. (2010), Introductory Combinatorics (5th ed.), §2.2.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan lazim: Pada simposium sains, lupa membagi faktor rotasi mimbar putar atau membagi dua padahal arah Fajar dan Gita berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan melalui konteks upacara adat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada menyimpulkan, mahasiswa bisa memecahkan susunan tetua di upacara adat serta menjaga syarat batas.</p>
<h4>Poin bahasan</h4><p>Komponen kajian terdiri atas identifikasi putaran setara pada topik kajian kasus susunan rapat keluarga, pengujian kasus tetua, dan verifikasi arah arena melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penulisan: P_s(4)=(4-1)! untuk siklus, P_k=(4-1)!/2 bagi refleksi, n!=4 faktorial, kontekstual pada arena melingkar upacara adat.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan solusi: Tetapkan patokan Nisa, hitung faktorial unit sisa tetua, terapkan koreksi syarat menyimpulkan, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 6 anggota upacara adat, Nisa dan Omar berdampingan menghasilkan (4)!x2=48. Latihan: Jika keduanya dilarang dekat pada 5 tetua? Kunci: 12.</p>
<h4>Batas Cakupan</h4><p>Ruang lingkup terbatas pada tetua objek berbeda berhingga. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (D. Menyimpulkan).</p>
<h4>Keterkaitan</h4><p>Memerlukan bekal Bab 18 C untuk mendukung kajian Bab 18 E. Sumber: Levin, O. (2019), Discrete Mathematics: An Open Introduction, §1.3.</p>
<h4>Kesalahan umum</h4><p>Kesalahan tipikal: Pada upacara adat, lupa membagi faktor rotasi arena melingkar atau membagi dua padahal arah Nisa dan Omar berbeda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil melalui konteks lampu taman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pada mencatat hasil, pembaca sanggup memverifikasi susunan lampu di lampu taman berlandaskan argumen kelas ekuivalensi.</p>
<h4>Poin bahasan</h4><p>Rangkaian inti memuat pembagian faktorial pengulang pada topik kajian kasus susunan rapat keluarga, pengujian kasus lampu, dan verifikasi arah titik cincin.</p>
<h4>Definisi &amp; notasi</h4><p>Rumusan baku: P_s(5)=(5-1)! untuk siklus, P_k=(5-1)!/2 bagi refleksi, n!=5 faktorial, kontekstual pada titik cincin lampu taman.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema analisis: Tetapkan patokan Eko, hitung faktorial unit sisa lampu, terapkan koreksi syarat mencatat hasil, cek simetri cermin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 7 anggota lampu taman, Eko dan Fani berdampingan menghasilkan (5)!x2=240. Latihan: Jika keduanya dilarang dekat pada 6 lampu? Kunci: 72.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi bagi lampu konfigurasi simetri tunggal. Tidak memuat multiset, peluang, atau inklusi-eksklusi umum (E. Mencatat hasil).</p>
<h4>Keterkaitan</h4><p>Menyambung materi Bab 18 D serta membuka jalan bagi Buku 05. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications (8th ed.), §6.1.</p>
<h4>Kesalahan umum</h4><p>Perangkap umum: Pada lampu taman, lupa membagi faktor rotasi titik cincin atau membagi dua padahal arah Eko dan Fani berbeda.</p>
</details>
</details>

<details><summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan akademik kombinatorika dan matematika diskrit untuk Bab 1 hingga Bab 18.</p><ul>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed., Ch. 2 &amp; Ch. 6). Pearson Education.</li>
<li>Levin, O. (2019). <em>Discrete Mathematics: An Open Introduction</em> (§1.3 Combinations and Permutations). University of Northern Colorado. <a href="https://discrete.openmathbooks.org/dmoi2/">https://discrete.openmathbooks.org/dmoi2/</a></li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., Ch. 6 Counting). McGraw-Hill Education.</li>
</ul></details>
