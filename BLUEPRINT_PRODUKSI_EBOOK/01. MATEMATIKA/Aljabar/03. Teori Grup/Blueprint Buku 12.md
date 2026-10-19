# Pengantar Teori Grup: Aksioma, Subgrup, dan Teorema Lagrange

## Daftar Bab Buku 12

<details>
<summary><strong>Bab 1: Operasi biner dan himpunan yang menyertainya</strong></summary>

**Catatan:** Objek dan domain operasi harus ditetapkan sebelum hukum aljabarnya diperiksa.

<details>
<summary><strong>A. Domain dan kodomain operasi</strong></summary>

**Catatan:** Ketertutupan bukan konsekuensi otomatis notasi operasi.

**Brief:**
- **Tujuan:** Pembaca mampu menolak penjumlahan sebagai operasi pada bilangan ganjil dengan menunjukkan pasangan yang hasilnya keluar domain.
- **Poin bahasan:** • Memilih himpunan masukan dan keluaran; • Membedakan operasi total dari aturan parsial; • Menemukan saksi kegagalan ketertutupan. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk himpunan G, operasi biner total ialah fungsi *:G×G→G: setiap pasangan (a,b)∈G×G mempunyai tepat satu hasil dalam G.
- **Rumus & prosedur:** Tuliskan domain, hitung hasil pasangan, cari hasil di luar G.
- **Contoh & latihan:** Bandingkan penjumlahan pada Z dan pada bilangan ganjil.
- **Batas & asumsi:** G ditetapkan lebih dahulu; belum mengasumsikan asosiativitas, identitas atau invers.
- **Keterkaitan:** Alat: fungsi total dan keanggotaan himpunan. Hasil dipakai B12-02A Rumus &amp; prosedur serta B12-05A untuk gerbang pertama verifikasi grup; teori semigrup tetap Buku 28.

</details>

<details>
<summary><strong>B. Operasi aditif dan multiplikatif</strong></summary>

**Catatan:** Satu himpunan dapat membawa operasi berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan identitas dan invers untuk operasi tambah serta kali tanpa menyamakan −a dengan a⁻¹.
- **Poin bahasan:** • Menerjemahkan lambang operasi; • Memilih unsur netral yang sesuai; • Membandingkan invers aditif dan multiplikatif. Rujukan: R03-S01.
- **Definisi & notasi:** Dalam notasi aditif a+b adalah hasil operasi dan 0 identitasnya bila ada; dalam notasi multiplikatif ab dan e dipakai. Invers ditentukan relatif operasi, untuk setiap a yang dapat dibalik.
- **Rumus & prosedur:** Susun kamus simbol identitas dan invers tanpa menukar operasi.
- **Contoh & latihan:** Pada Z, invers aditif 3 ialah −3; pada Q* invers perkaliannya 1/3.
- **Batas & asumsi:** Kamus notasi tidak membuktikan suatu domain grup; invers perkalian hanya untuk unsur yang mempunyai invers.
- **Keterkaitan:** Alat: B12-01A Definisi &amp; notasi tentang operasi yang dipilih. Menyiapkan B12-03C dan B12-04A; tidak mengulang aritmetika bilangan sebagai teori baru.

</details>

<details>
<summary><strong>C. Kesamaan operasi dan kesamaan objek</strong></summary>

**Catatan:** Nama domain saja belum menentukan struktur.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dua hambatan berbeda pada (Z,×) yang tidak muncul pada (Z,+), yakni invers dan unsur nol.
- **Poin bahasan:** • Memasangkan domain dengan aturan; • Menguji perubahan operasi pada domain tetap; • Menghubungkan hukum dengan pasangan struktur. Rujukan: R03-S01.
- **Definisi & notasi:** Struktur satu operasi ditulis (G,*), bukan G saja; untuk setiap a,b∈G hasil a*b ditentukan oleh operasi yang dinyatakan.
- **Rumus & prosedur:** Bandingkan hukum operasi pada himpunan yang sama.
- **Contoh & latihan:** Z dengan tambah dan Z dengan kali tidak mempunyai status grup sama.
- **Batas & asumsi:** Perbandingan memakai Z; belum mengklasifikasi semua operasi yang mungkin pada Z.
- **Keterkaitan:** Alat: B12-01A dan B12-01B Definisi &amp; notasi. Hasil dipakai B12-05A dan B12-05C ketika menilai aksioma; struktur dua operasi milik Buku 17.

</details>

<details>
<summary><strong>D. Operasi yang tidak total</strong></summary>

**Catatan:** Kegagalan domain mendahului pemeriksaan aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan kegagalan pembagian pada pasangan berpenyebut nol dari kegagalan menghasilkan integer.
- **Poin bahasan:** • Menguji penyebut nol; • Memeriksa hasil di domain; • Membedakan tak terdefinisi dari keluar himpunan. Rujukan: R03-S01.
- **Definisi & notasi:** Aturan pembagian a/b pada pasangan integer memerlukan b≠0; operasi total pada Z seharusnya terdefinisi dan bernilai dalam Z untuk semua a,b∈Z.
- **Rumus & prosedur:** Periksa pasangan dengan b=0 dan pasangan hasil noninteger.
- **Contoh & latihan:** Mengapa pembagian pada Z bukan operasi biner total?
- **Batas & asumsi:** Pembagian diuji sebagai kandidat, bukan diasumsikan operasi total; 1/2∉Z dan 1/0 tak terdefinisi merupakan dua hambatan terpisah.
- **Keterkaitan:** Alat: B12-01A Definisi &amp; notasi. Menyiapkan penolakan kandidat grup B12-05C; tidak mengembangkan teori fungsi parsial.

</details>

<details>
<summary><strong>E. Tabel operasi hingga</strong></summary>

**Catatan:** Ukuran hingga memungkinkan pemeriksaan menyeluruh.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa ketertutupan tambah modulo 3 dengan mencakup kesembilan pasangan masukan, bukan sampel.
- **Poin bahasan:** • Menghasilkan seluruh pasangan berurutan; • Mengelompokkan hasil sebagai residu; • Membuktikan daftar pemeriksaan lengkap. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk set finite G={g1,…,gn}, data operasi mencatat nilai gi*gj bagi semua 1≤i,j≤n; posisi masukan berurutan tidak boleh ditukar.
- **Rumus & prosedur:** Terjemahkan entri menjadi persamaan dan cek semua pasangan.
- **Contoh & latihan:** Tulis penjumlahan modulo 3 sebagai senarai pasangan, bukan tabel naskah.
- **Batas & asumsi:** Contoh memakai tiga kelas residu dan sembilan pasangan; enumerasi finite tidak menjadi bukti untuk domain infinite.
- **Keterkaitan:** Alat: B12-01A totalitas fungsi. Menyiapkan B12-02E pemeriksaan hukum pada set finite dan B12-09C; teori kongruensi tetap prasyarat Teori Bilangan.

</details>

</details>

<details>
<summary><strong>Bab 2: Asosiativitas dan urutan pengelompokan</strong></summary>

**Catatan:** Mengelompokkan ulang berbeda dari menukar faktor.

<details>
<summary><strong>A. Tiga unsur dalam hukum asosiatif</strong></summary>

**Catatan:** Satu triple gagal cukup menggugurkan hukum universal.

**Brief:**
- **Tujuan:** Pembaca mampu menggugurkan asosiativitas pengurangan pada Z melalui triple (5,2,1), dengan menghitung dua pengelompokan.
- **Poin bahasan:** • Menetapkan triple yang sama; • Menghitung kedua penempatan kurung; • Menarik penolakan hukum universal. Rujukan: R03-S01.
- **Definisi & notasi:** Operasi * pada G asosiatif iff untuk semua a,b,c∈G berlaku (a*b)*c=a*(b*c).
- **Rumus & prosedur:** Bandingkan kedua pengelompokan pada triple yang sama.
- **Contoh & latihan:** Pengurangan pada Z gagal untuk (5,2,1).
- **Batas & asumsi:** Operasi harus total pada G; satu triple yang gagal cukup untuk penolakan, tetapi satu triple berhasil tidak membuktikan hukum.
- **Keterkaitan:** Alat: B12-01A Definisi &amp; notasi. Hasil dipakai B12-02D dan B12-05A; pembuktian tidak boleh bertumpu pada contoh saja.

</details>

<details>
<summary><strong>B. Asosiatif tanpa komutatif</strong></summary>

**Catatan:** Kesamaan hasil pengelompokan tidak menukar urutan.

**Brief:**
- **Tujuan:** Pembaca mampu mempertahankan asosiativitas perkalian matriks sambil memperlihatkan AB≠BA pada dua matriks shear.
- **Poin bahasan:** • Mewarisi hukum perkalian matriks; • Membandingkan pertukaran faktor; • Mengisolasi dua sifat independen. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk semua matriks persegi A,B,C berukuran sama, (AB)C=A(BC); komutatif berarti AB=BA untuk semua pasangan, bukan untuk satu triple.
- **Rumus & prosedur:** Gunakan asosiativitas matriks lalu cari A,B dengan AB≠BA.
- **Contoh & latihan:** A=[1,1;0,1], B=[1,0;1,1].
- **Batas & asumsi:** Matriks atas Q berukuran tetap; asosiativitas matriks dirujuk Buku 08, bukan dibuktikan ulang dari algoritma entri.
- **Keterkaitan:** Alat: B12-02A kuantor triple dan Buku 08 perkalian matriks. Menyiapkan B12-11D sebagai saksi nonabelian; bukan representasi grup.

</details>

<details>
<summary><strong>C. Komutatif tanpa asosiatif</strong></summary>

**Catatan:** Hukum simetri pasangan tidak mengendalikan triple.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan rata-rata a*b=(a+b)/2 simetris tetapi gagal asosiatif pada (0,0,4).
- **Poin bahasan:** • Menguji pertukaran dua masukan; • Menghitung triple pembeda; • Menolak implikasi komutatif ke asosiatif. Rujukan: R03-S01.
- **Definisi & notasi:** Pada Q, a*b=(a+b)/2 untuk semua a,b; komutativitas menuntut a*b=b*a, sedangkan asosiativitas melibatkan semua triple.
- **Rumus & prosedur:** Hitung dua pengelompokan tiga bilangan berbeda.
- **Contoh & latihan:** Bandingkan (0*0)*4 dengan 0*(0*4).
- **Batas & asumsi:** Domain Q menjamin hasil tetap rasional; contoh ini bukan grup dan tidak dipakai untuk menyimpulkan aksioma lain.
- **Keterkaitan:** Alat: B12-01A dan B12-02A. Menyiapkan B12-05D pemisahan hukum abelian dari hukum grup; semigrup tidak dikembangkan.

</details>

<details>
<summary><strong>D. Produk panjang</strong></summary>

**Catatan:** Notasi ringkas membutuhkan alasan pengelompokan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa seluruh pengelompokan empat faktor memberi hasil sama tanpa menukar satu pun posisi faktor.
- **Poin bahasan:** • Memisahkan urutan dari kurung; • Menyusun langkah induksi; • Menormalisasi produk berhingga. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk operasi asosiatif pada G dan a1,…,an∈G dengan n≥1, produk a1…an mempunyai nilai bebas pengelompokan, dengan urutan indeks tetap.
- **Rumus & prosedur:** Gunakan induksi dari asosiativitas untuk menghubungkan pengelompokan.
- **Contoh & latihan:** Bandingkan lima pengelompokan empat faktor.
- **Batas & asumsi:** Hanya produk berhingga; belum memberi makna produk infinite atau menganggap faktor commute.
- **Keterkaitan:** Alat: B12-02A Rumus &amp; prosedur. Menyiapkan B12-04E dan B12-07A; bukan izin merotasi kata nonkomutatif.

</details>

<details>
<summary><strong>E. Asosiativitas pada domain terbatas</strong></summary>

**Catatan:** Pola konseptual lebih kuat daripada sampel acak.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan asosiativitas min pada {0,1,2} dengan mereduksi kedua sisi ke minimum tiga unsur.
- **Poin bahasan:** • Mengidentifikasi minimum bersama; • Menghindari kesimpulan dari sampel; • Membandingkan bukti struktural dan enumerasi. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk semua a,b,c dalam set berurut total, min(min(a,b),c)=min(a,min(b,c)), masing-masing minimum dari {a,b,c}.
- **Rumus & prosedur:** Reduksi kedua pengelompokan ke minimum tiga unsur.
- **Contoh & latihan:** Buktikan min asosiatif tanpa memeriksa hanya satu contoh.
- **Batas & asumsi:** Set {0,1,2} digunakan untuk contoh finite; tidak mengklaim operasi min mempunyai invers atau merupakan grup.
- **Keterkaitan:** Alat: B12-01E pemeriksaan finite dan B12-02A kuantor universal. Menyiapkan B12-05A; order theory umum tetap Buku 33.

</details>

</details>

<details>
<summary><strong>Bab 3: Identitas dan keberadaannya</strong></summary>

**Catatan:** Identitas mempunyai dua syarat sisi yang tidak boleh tertukar.

<details>
<summary><strong>A. Identitas kiri dan kanan</strong></summary>

**Catatan:** Identitas satu sisi belum identitas grup.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan bahwa operasi xy=x pada dua unsur mempunyai identitas kanan tetapi tidak mempunyai identitas dua sisi.
- **Poin bahasan:** • Menguji persamaan dari kiri; • Menguji persamaan dari kanan; • Menyusun kegagalan syarat ganda. Rujukan: R03-S01.
- **Definisi & notasi:** e∈G identitas kiri iff untuk semua a∈G, ea=a; identitas kanan iff untuk semua a∈G, ae=a. Identitas dua sisi memenuhi keduanya.
- **Rumus & prosedur:** Periksa kedua persamaan untuk setiap unsur.
- **Contoh & latihan:** Pada operasi xy=x di {a,b}, setiap unsur identitas kanan tetapi tidak kiri.
- **Batas & asumsi:** G mempunyai setidaknya dua unsur pada tandingan xy=x; tidak menganggap identitas satu sisi sudah identitas grup.
- **Keterkaitan:** Alat: B12-01A dan B12-02A tentang operasi/hukum. Menyiapkan B12-03B dan B12-05A; contoh bukan pembahasan semigrup lengkap.

</details>

<details>
<summary><strong>B. Identitas unik</strong></summary>

**Catatan:** Keunikan adalah akibat definisi, bukan asumsi tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua identitas dua sisi e,f harus sama hanya dengan mengevaluasi ef.
- **Poin bahasan:** • Memakai sifat kiri salah satu kandidat; • Memakai sifat kanan kandidat lain; • Menggabungkan dua evaluasi produk. Rujukan: R03-S01.
- **Definisi & notasi:** Bagi e,f∈G yang masing-masing identitas dua sisi untuk operasi yang sama, ef=f dan ef=e, sehingga e=f.
- **Rumus & prosedur:** Evaluasi ef memakai kedua sifat identitas.
- **Contoh & latihan:** Jelaskan mengapa tidak ada dua nol aditif berbeda.
- **Batas & asumsi:** Tidak menggunakan invers atau komutativitas; keberadaan dua kandidat diasumsikan hanya untuk membuktikan keunikan.
- **Keterkaitan:** Alat: B12-03A Definisi &amp; notasi. Hasil dipakai B12-04B dan B12-05E; identitas dari dua operasi berbeda tidak dibandingkan.

</details>

<details>
<summary><strong>C. Identitas dalam notasi aditif</strong></summary>

**Catatan:** Simbol identitas mengikuti operasi yang dipilih.

**Brief:**
- **Tujuan:** Pembaca mampu memilih kelas 0 sebagai identitas tambah modulo 5 dan membedakannya dari identitas kali.
- **Poin bahasan:** • Mengganti e dengan notasi aditif; • Menguji dua sisi penjumlahan; • Menolak pemilihan netral berdasar simbol saja. Rujukan: R03-S01.
- **Definisi & notasi:** Dalam operasi aditif pada G, 0∈G menyatakan unsur dengan 0+a=a+0=a untuk semua a∈G, bila unsur tersebut ada.
- **Rumus & prosedur:** Pisahkan simbol nol dari nilai representatif operasi.
- **Contoh & latihan:** Identitas tambah modulo 5 ialah kelas 0.
- **Batas & asumsi:** Contoh adalah penjumlahan kelas residu; 0 sebagai lambang tidak berarti setiap struktur mempunyai operasi bilangan biasa.
- **Keterkaitan:** Alat: B12-01B kamus notasi dan B12-03A. Menyiapkan B12-09C; tidak mengulang pembuktian kongruensi.

</details>

<details>
<summary><strong>D. Identitas dalam perkalian matriks</strong></summary>

**Catatan:** Ukuran matriks harus cocok di kedua sisi.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi I2A=AI2=A pada A=[2,1;0,3] serta menyatakan syarat ukuran yang diperlukan.
- **Poin bahasan:** • Menetapkan ukuran persegi; • Menghitung dua produk; • Menghubungkan identitas matriks dengan definisi umum. Rujukan: R03-S01.
- **Definisi & notasi:** I_n mempunyai entri 1 pada diagonal dan 0 di luarnya; bagi setiap A∈M_n(Q), I_nA=AI_n=A.
- **Rumus & prosedur:** Kalikan dengan matriks umum berukuran tetap.
- **Contoh & latihan:** Periksa I2 pada A=[2,1;0,3].
- **Batas & asumsi:** n positif dan ukuran kedua faktor cocok; matriks identitas persegi tidak dipakai sebagai netral untuk domain ukuran campuran.
- **Keterkaitan:** Alat: B12-03A dan Buku 08 operasi matriks. Menyiapkan B12-11B–C; tidak memperkenalkan teori representasi.

</details>

<details>
<summary><strong>E. Domain tanpa identitas</strong></summary>

**Catatan:** Identitas di himpunan lebih besar tidak otomatis tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu menolak adanya identitas tambah dalam bilangan positif karena kandidat nol tidak berada pada domain.
- **Poin bahasan:** • Menentukan kandidat dari persamaan; • Memeriksa keanggotaan kandidat; • Membandingkan positif dan nonnegatif. Rujukan: R03-S01.
- **Definisi & notasi:** Identitas tambah e pada S harus merupakan anggota S dan memenuhi e+a=a+e=a untuk semua a∈S; pada integer kandidatnya e=0.
- **Rumus & prosedur:** Cari kandidat lalu tunjukkan kandidat tidak berada di domain.
- **Contoh & latihan:** Bandingkan bilangan positif dan bilangan nonnegatif.
- **Batas & asumsi:** S=Z positif untuk penolakan, N0 untuk perbandingan; tidak memakai invers sebagai alasan kegagalan pertama.
- **Keterkaitan:** Alat: B12-01A keanggotaan domain dan B12-03A. Menyiapkan B12-05B tentang monoid yang belum grup; tidak mengembangkan teori monoid.

</details>

</details>

<details>
<summary><strong>Bab 4: Invers dan pembalikan urutan</strong></summary>

**Catatan:** Invers dua sisi memungkinkan operasi dibatalkan secara sah.

<details>
<summary><strong>A. Invers dua sisi</strong></summary>

**Catatan:** Invers harus menjadi unsur domain yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa dua persamaan invers serta memastikan kandidat invers tetap berada di domain.
- **Poin bahasan:** • Menguji hasil kali kiri; • Menguji hasil kali kanan; • Memeriksa keanggotaan kandidat. Rujukan: R03-S01.
- **Definisi & notasi:** Dengan identitas e pada G, b∈G adalah invers dua sisi a∈G iff ab=ba=e; bila unik ditulis a⁻¹.
- **Rumus & prosedur:** Periksa dua produk dan keanggotaan kandidat di G.
- **Contoh & latihan:** Untuk tambah Z, uji a+(−a)=0.
- **Batas & asumsi:** Operasi asosiatif dan identitas dua sisi tersedia; belum menyimpulkan semua unsur memiliki invers.
- **Keterkaitan:** Alat: B12-03A–B dan B12-02A. Menyiapkan B12-04B serta verifikasi grup B12-05A.

</details>

<details>
<summary><strong>B. Keunikan invers</strong></summary>

**Catatan:** Posisi faktor penting bahkan pada bukti pendek.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua invers b,c dari a harus sama melalui b=b(ac)=(ba)c=c.
- **Poin bahasan:** • Memilih dua kandidat untuk unsur sama; • Mengelompokkan ulang tiga faktor; • Memakai identitas tanpa commute. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk a,b,c∈G dengan ab=ba=ac=ca=e dan operasi asosiatif, b dan c adalah invers dari a dan harus sama.
- **Rumus & prosedur:** Ambil dua invers dan gunakan asosiativitas.
- **Contoh & latihan:** Tuliskan bukti tanpa menganggap grup komutatif.
- **Batas & asumsi:** Identitas dua sisi dan asosiativitas diperlukan; tidak menukar b dengan a atau c.
- **Keterkaitan:** Alat: B12-02A dan B12-03B. Menyiapkan B12-04C–D; pembuktian tidak menggunakan keunikan sebagai asumsi.

</details>

<details>
<summary><strong>C. Invers dari invers</strong></summary>

**Catatan:** Keunikan menghindari perhitungan tak perlu.

**Brief:**
- **Tujuan:** Pembaca mampu menyimpulkan (a⁻¹)⁻¹=a dengan membuktikan a memenuhi kedua persamaan kandidat invers.
- **Poin bahasan:** • Mengubah unsur acuan ke inversnya; • Memakai dua persamaan yang tersedia; • Menutup argumen dengan keunikan. Rujukan: R03-S01.
- **Definisi & notasi:** Dalam grup G, untuk semua a∈G terdapat invers a⁻¹; a adalah invers a⁻¹ karena a⁻¹a=aa⁻¹=e.
- **Rumus & prosedur:** Tunjukkan a memenuhi dua persamaan invers a⁻¹.
- **Contoh & latihan:** Terapkan pada 2 dalam Q*.
- **Batas & asumsi:** G grup; kesimpulan tidak otomatis berlaku untuk kandidat invers satu sisi.
- **Keterkaitan:** Alat: B12-04A dan B12-04B. Menyiapkan eksponen negatif B12-07B; tidak menghitung ulang invers rasional sebagai teori baru.

</details>

<details>
<summary><strong>D. Invers produk dua faktor</strong></summary>

**Catatan:** Perkalian invers dalam urutan lama umumnya salah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (ab)⁻¹=b⁻¹a⁻¹ dengan memeriksa kedua produk dan menolak urutan lama pada matriks shear.
- **Poin bahasan:** • Menyusun kandidat urutan balik; • Membatalkan faktor berdekatan; • Menyediakan tandingan urutan salah. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk semua a,b dalam grup G, invers ab adalah unsur b⁻¹a⁻¹; kuantor ini tidak mengasumsikan ab=ba.
- **Rumus & prosedur:** Kalikan ab dengan kandidat pada kedua sisi.
- **Contoh & latihan:** Gunakan matriks A,B dari Bab 2 untuk memeriksa urutan.
- **Batas & asumsi:** Asosiativitas dan invers dua sisi dipakai; urutan a⁻¹b⁻¹ hanya dapat dibenarkan dengan syarat tambahan.
- **Keterkaitan:** Alat: B12-04A–B dan B12-02B. Menyiapkan B12-04E serta persamaan dua sisi B12-06E.

</details>

<details>
<summary><strong>E. Invers produk panjang</strong></summary>

**Catatan:** Kebiasaan komutatif harus dihentikan sejak awal.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan invers abc sebagai c⁻¹b⁻¹a⁻¹ dan memperluasnya melalui induksi pada panjang kata.
- **Poin bahasan:** • Memperluas kasus dua faktor; • Menentukan langkah induksi; • Mempertahankan urutan nonkomutatif. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk n≥1 dan a1,…,an∈G grup, (a1…an)⁻¹=an⁻¹…a1⁻¹.
- **Rumus & prosedur:** Induksi atas jumlah faktor dan periksa produk identitas.
- **Contoh & latihan:** Cari invers abc tanpa menukar faktor.
- **Batas & asumsi:** Hanya kata berhingga; tidak menggunakan sifat abelian atau menyamakan pembalikan urutan dengan komutasi.
- **Keterkaitan:** Alat: B12-02D dan B12-04D. Menyiapkan B12-07E serta invers permutasi di Buku 13.

</details>

</details>

<details>
<summary><strong>Bab 5: Aksioma grup dan tandingan dekat</strong></summary>

**Catatan:** Aksioma adalah paket; masing-masing hambatan mempunyai saksi sendiri.

<details>
<summary><strong>A. Definisi grup lengkap</strong></summary>

**Catatan:** Contoh lengkap tidak cukup hanya menyebut sifat yang benar.

**Brief:**
- **Tujuan:** Pembaca mampu memberikan sertifikat (Z,+) sebagai grup dengan memeriksa operasi total, asosiativitas, identitas dan invers secara terpisah.
- **Poin bahasan:** • Menetapkan domain operasi; • Menguji ketiga aksioma grup; • Menuliskan alasan untuk setiap gerbang. Rujukan: R03-S01.
- **Definisi & notasi:** Grup ialah set nonempty G dengan operasi total asosiatif, e∈G sehingga ea=ae=a untuk semua a, dan untuk setiap a∈G ada b∈G dengan ab=ba=e.
- **Rumus & prosedur:** Periksa operasi total lalu tiga aksioma.
- **Contoh & latihan:** Buktikan (Z,+) grup dan sebutkan invers umum.
- **Batas & asumsi:** Keempat unsur verifikasi wajib; komutativitas belum disyaratkan dan contoh tidak menggantikan bukti universal.
- **Keterkaitan:** Alat: B12-01A, B12-02A, B12-03A dan B12-04A. Menyiapkan B12-06A; semigrup Buku 28 hanya menjadi pembanding batas.

</details>

<details>
<summary><strong>B. Monoid cancellative tanpa invers</strong></summary>

**Catatan:** Pembatalan lebih lemah daripada keberadaan invers.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan pembatalan tambah di N0 tetap tidak menyediakan solusi 1+x=0 dalam domain.
- **Poin bahasan:** • Memeriksa identitas yang tersedia; • Menemukan unsur tanpa invers; • Menolak pembatalan sebagai syarat cukup. Rujukan: R03-S01.
- **Definisi & notasi:** N0={0,1,2,…}; untuk semua a,b,c∈N0, a+b=a+c mengimplikasikan b=c, tetapi invers aditif a harus memenuhi a+x=0 dengan x∈N0.
- **Rumus & prosedur:** Cari solusi 1+x=0 di domain.
- **Contoh & latihan:** Jelaskan mengapa pembatalan pada N0 tidak membuatnya grup.
- **Batas & asumsi:** N0 dengan tambah saja; monoid cancellative disebut sebagai tandingan, bukan diklasifikasi.
- **Keterkaitan:** Alat: B12-03E dan B12-05A. Menyiapkan B12-06A–B dengan membedakan akibat grup dari kriteria cukup; teori monoid milik Buku 28.

</details>

<details>
<summary><strong>C. Unsur nol dalam perkalian</strong></summary>

**Catatan:** Menghapus unsur bermasalah dapat mengubah status struktur.

**Brief:**
- **Tujuan:** Pembaca mampu menolak 0 sebagai unsur yang dapat dibalik dalam perkalian R dan menjelaskan alasan beralih ke R*.
- **Poin bahasan:** • Memakai sifat penyerap nol; • Menguji persamaan invers nol; • Mengubah domain secara eksplisit. Rujukan: R03-S01.
- **Definisi & notasi:** R*=R\{0}; untuk setiap x∈R berlaku 0x=0, sehingga tidak ada x dengan 0x=1.
- **Rumus & prosedur:** Bandingkan R dan R* dengan perkalian.
- **Contoh & latihan:** Mengapa 0 tidak memiliki invers multiplikatif?
- **Batas & asumsi:** Operasi perkalian real dengan identitas 1; menghapus 0 belum merupakan bukti semua aksioma tanpa pemeriksaan lainnya.
- **Keterkaitan:** Alat: B12-01D dan B12-04A. Menyiapkan B12-10A unit; teori gelanggang tetap Buku 17.

</details>

<details>
<summary><strong>D. Grup abelian</strong></summary>

**Catatan:** Abelian bukan bagian definisi grup umum.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan kewajiban aksioma grup dari tambahan ab=ba dengan membandingkan (Z,+) dan GL2(Q).
- **Poin bahasan:** • Menguji grup terlebih dahulu; • Menambahkan kuantor semua pasangan; • Menemukan saksi nonabelian. Rujukan: R03-S01.
- **Definisi & notasi:** Grup G abelian iff untuk semua a,b∈G berlaku ab=ba; kata nonabelian berarti terdapat pasangan yang tidak commute.
- **Rumus & prosedur:** Pisahkan pembuktian grup dari pemeriksaan abelian.
- **Contoh & latihan:** Bandingkan (Z,+) dengan GL2(Q).
- **Batas & asumsi:** Aksioma grup telah terpenuhi sebelum istilah abelian dipakai; satu pasangan cukup hanya untuk penolakan.
- **Keterkaitan:** Alat: B12-02B dan B12-05A. Menyiapkan B12-11D; klasifikasi grup abelian dimiliki Buku 16.

</details>

<details>
<summary><strong>E. Grup trivial</strong></summary>

**Catatan:** Kasus satu unsur tidak boleh dihapus diam-diam.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi semua aksioma pada grup satu unsur dan menjelaskan mengapa orde identitas adalah satu.
- **Poin bahasan:** • Memeriksa paket aksioma minimal; • Menentukan invers identitas; • Menangani kasus ukuran satu. Rujukan: R03-S01.
- **Definisi & notasi:** Grup trivial G={e} mempunyai satu hasil operasi ee=e; e invers dirinya sendiri, dan card(G)=1.
- **Rumus & prosedur:** Verifikasi aksioma dan catat kardinalitas.
- **Contoh & latihan:** Apakah grup trivial abelian dan mempunyai invers?
- **Batas & asumsi:** Set singleton, bukan set kosong; definisi simple group nontrivial baru menjadi topik Buku 16.
- **Keterkaitan:** Alat: B12-03B dan B12-04B. Menyiapkan B12-08E dan B12-12A; tidak menghapus kasus trivial dari teorema subgrup.

</details>

<details>
<summary><strong>F. Grup hingga dan tak hingga</strong></summary>

**Catatan:** Bukti lewat semua pasangan hanya praktis pada domain hingga.

**Brief:**
- **Tujuan:** Pembaca mampu memilih enumerasi untuk Z3 dan argumen berkuantor untuk Z sehingga tidak menyamakan sampel dengan bukti infinite.
- **Poin bahasan:** • Membedakan ukuran domain; • Menilai kelengkapan enumerasi; • Memilih bentuk pembuktian. Rujukan: R03-S01.
- **Definisi & notasi:** G finite iff terdapat n∈N0 dengan tepat n anggota; G infinite bila tidak ada n demikian. Grup selalu nonempty.
- **Rumus & prosedur:** Bandingkan enumerasi seluruh unsur dengan bukti simbolik.
- **Contoh & latihan:** Z3 hingga, Z tak hingga.
- **Batas & asumsi:** Perbandingan hanya bentuk verifikasi; tidak memakai pembagian kardinal infinite dalam rumus indeks.
- **Keterkaitan:** Alat: B12-01E dan B12-05A. Menyiapkan uji hingga B12-12D dan batas Lagrange B12-17A.

</details>

</details>

<details>
<summary><strong>Bab 6: Pembatalan dan persamaan linear grup</strong></summary>

**Catatan:** Perkalian pada sisi yang tepat menggantikan aturan pindah ruas.

<details>
<summary><strong>A. Pembatalan kiri</strong></summary>

**Catatan:** Pembatalan bukan pembagian skalar tersembunyi.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan b=c dari ab=ac dengan perkalian a⁻¹ dari kiri dan tanpa memindahkan faktor.
- **Poin bahasan:** • Memilih sisi pembatalan; • Mengelompokkan ulang; • Menggunakan identitas. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk semua a,b,c∈G grup, ab=ac mengimplikasikan b=c karena a⁻¹(ab)=a⁻¹(ac).
- **Rumus & prosedur:** Kalikan a⁻¹ dari kiri lalu gunakan asosiativitas.
- **Contoh & latihan:** Uraikan alasan setiap kesamaan.
- **Batas & asumsi:** G grup dan persamaan awal terdefinisi; tidak menggunakan pembagian skalar atau komutativitas.
- **Keterkaitan:** Alat: B12-04A dan B12-02A. Menyiapkan B12-06C serta bukti koset B12-15B.

</details>

<details>
<summary><strong>B. Pembatalan kanan</strong></summary>

**Catatan:** Arah operasi mengikuti posisi faktor yang dibatalkan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan b=c dari ba=ca dengan perkalian kanan oleh a⁻¹ serta menjelaskan perbedaannya dari pembatalan kiri.
- **Poin bahasan:** • Mengidentifikasi posisi faktor sama; • Mengalikan dari kanan; • Membuktikan keunikan hasil pembatalan. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk semua a,b,c∈G grup, ba=ca ⇒ (ba)a⁻¹=(ca)a⁻¹ ⇒ b=c.
- **Rumus & prosedur:** Kalikan a⁻¹ dari kanan.
- **Contoh & latihan:** Bandingkan dengan pembatalan kiri pada matriks.
- **Batas & asumsi:** Pembatalan kanan tidak memberi izin mengalikan a⁻¹ dari sisi sembarang.
- **Keterkaitan:** Alat: B12-04A dan B12-06A. Menyiapkan B12-06D; penggunaan pada matriks merujuk Buku 08.

</details>

<details>
<summary><strong>C. Persamaan ax=b</strong></summary>

**Catatan:** Menulis ba⁻¹ tanpa alasan komutatif mengubah solusi.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh x=a⁻¹b sebagai satu-satunya solusi ax=b dan memverifikasinya melalui substitusi.
- **Poin bahasan:** • Menurunkan kandidat dari sisi kiri; • Memeriksa eksistensi; • Memakai pembatalan untuk keunikan. Rujukan: R03-S01.
- **Definisi & notasi:** Bagi setiap a,b∈G grup, persamaan ax=b mempunyai tepat satu x∈G, yaitu a⁻¹b.
- **Rumus & prosedur:** Turunkan kandidat lalu substitusikan untuk eksistensi dan keunikan.
- **Contoh & latihan:** Selesaikan ax=b untuk a=3,b=8 dalam Q*.
- **Batas & asumsi:** G tidak harus abelian; membalik urutan solusi memerlukan syarat lain.
- **Keterkaitan:** Alat: B12-06A dan B12-04A. Menyiapkan B12-06E serta serat peta pada Buku 14.

</details>

<details>
<summary><strong>D. Persamaan xa=b</strong></summary>

**Catatan:** Dua bentuk persamaan perlu dua aturan sisi.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh x=ba⁻¹ untuk xa=b dan menguji formula itu dalam XA=B pada matriks shear.
- **Poin bahasan:** • Membatalkan dari kanan; • Mensubstitusikan solusi; • Membandingkan dua sisi persamaan. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk setiap a,b dalam grup G, xa=b mempunyai tepat satu solusi x=ba⁻¹.
- **Rumus & prosedur:** Perkalian kanan diikuti pemeriksaan langsung.
- **Contoh & latihan:** Gunakan A=[1,1;0,1], B=[1,0;1,1] dalam XA=B.
- **Batas & asumsi:** Pada contoh matriks, A invertibel dan semua matriks persegi berukuran sama.
- **Keterkaitan:** Alat: B12-06B dan B12-02B. Menyiapkan B12-06E; tidak mengulang metode invers matriks Buku 08.

</details>

<details>
<summary><strong>E. Persamaan axb=c</strong></summary>

**Catatan:** Faktor tengah tidak boleh melompati tetangganya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan dan memeriksa x=a⁻¹cb⁻¹ sebagai satu-satunya solusi axb=c.
- **Poin bahasan:** • Menghapus faktor kiri; • Menghapus faktor kanan; • Memeriksa urutan hasil. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk setiap a,b,c∈G grup, axb=c iff x=a⁻¹cb⁻¹.
- **Rumus & prosedur:** Batalkan a dari kiri dan b dari kanan.
- **Contoh & latihan:** Turunkan rumus umum sebelum menghitung contoh matriks.
- **Batas & asumsi:** Tidak mengasumsikan commute; a dan b dapat sama tetapi pembatalan tetap mengikuti sisi.
- **Keterkaitan:** Alat: B12-06C–D dan B12-04D. Menyiapkan diagnosis invers salah B12-18A; bukan manipulasi persamaan komutatif.

</details>

</details>

<details>
<summary><strong>Bab 7: Pangkat unsur dan hukum yang sah</strong></summary>

**Catatan:** Pangkat adalah pengulangan satu unsur, bukan izin mengomutasi dua unsur.

<details>
<summary><strong>A. Pangkat nonnegatif</strong></summary>

**Catatan:** Kasus pangkat nol membutuhkan identitas.

**Brief:**
- **Tujuan:** Pembaca mampu membangun a^n secara rekursif serta menyatakan mengapa identitas dibutuhkan pada n=0.
- **Poin bahasan:** • Menentukan kasus awal; • Mengiterasi satu unsur; • Menghubungkan rekursi dan produk. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk a∈G grup, a⁰=e dan a^(n+1)=a^n a bagi setiap n∈N0.
- **Rumus & prosedur:** Bangun rekursi dan gunakan asosiativitas.
- **Contoh & latihan:** Tuliskan a³a² sebagai lima faktor.
- **Batas & asumsi:** Eksponen awal nonnegatif dan unsur a tetap; bukan pangkat dua unsur bergantian.
- **Keterkaitan:** Alat: B12-02D dan B12-03A. Menyiapkan B12-07B–C serta definisi orde B12-08A.

</details>

<details>
<summary><strong>B. Pangkat negatif</strong></summary>

**Catatan:** Notasi aditif perlu diterjemahkan, bukan disalin.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan a^(−n) sebagai pangkat invers dan menerjemahkannya menjadi kelipatan negatif pada grup aditif.
- **Poin bahasan:** • Menggunakan invers unsur; • Memisahkan tanda eksponen dari tanda bilangan; • Mengganti notasi secara konsisten. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk a∈G grup dan n&gt;0, a^(−n)=(a⁻¹)^n; dalam notasi aditif n a berarti jumlah berulang, bukan eksponensiasi bilangan.
- **Rumus & prosedur:** Hubungkan negatif dengan invers yang sudah unik.
- **Contoh & latihan:** Pada Z aditif, n·a berbeda dari a^n multiplikatif.
- **Batas & asumsi:** Invers harus tersedia; notasi aditif dan multiplikatif tidak dicampur dalam satu persamaan tanpa penjelasan.
- **Keterkaitan:** Alat: B12-04C dan B12-07A. Menyiapkan B12-07C–D serta eksponen integer Buku 13.

</details>

<details>
<summary><strong>C. Penjumlahan eksponen</strong></summary>

**Catatan:** Semua faktor berasal dari unsur yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan a^r a^s=a^(r+s) untuk eksponen integer dengan membedakan kasus tanda dan pembatalan.
- **Poin bahasan:** • Menggabungkan pengulangan positif; • Menangani eksponen negatif; • Menguji hasil pada a^(−3)a⁵. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Bagi setiap a∈G grup dan r,s∈Z berlaku a^r a^s=a^(r+s), karena seluruh faktor berasal dari a dan inversnya.
- **Rumus & prosedur:** Tangani tanda eksponen dengan pembatalan.
- **Contoh & latihan:** Tunjukkan a^(−3)a⁵=a².
- **Batas & asumsi:** Tidak berlaku dengan mengganti salah satu basis oleh unsur b sembarang; kesamaan basis esensial.
- **Keterkaitan:** Alat: B12-07A–B dan B12-06A. Menyiapkan B12-07D dan bukti periode B12-08C.

</details>

<details>
<summary><strong>D. Pangkat dari pangkat</strong></summary>

**Catatan:** Induksi harus menyatakan kasus negatif terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (a^r)^s=a^(rs) untuk r,s∈Z melalui induksi dan kasus invers.
- **Poin bahasan:** • Mengiterasi pangkat positif; • Menggunakan inverse untuk tanda negatif; • Membandingkan dua bentuk penghitungan. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk semua a∈G grup dan r,s∈Z, (a^r)^s=a^(rs). Pangkat luar berarti pengulangan unsur a^r.
- **Rumus & prosedur:** Buktikan untuk s positif lalu gunakan invers.
- **Contoh & latihan:** Hitung (a²)^3 dan (a³)⁻².
- **Batas & asumsi:** Basis tunggal tetap; tidak menurunkan formula pangkat produk ab dari hasil ini.
- **Keterkaitan:** Alat: B12-07B–C dan B12-04C. Menyiapkan B12-08C serta rumus gcd orde pada Buku 13.

</details>

<details>
<summary><strong>E. Pangkat produk dua unsur</strong></summary>

**Catatan:** Hukum skalar tidak otomatis berlaku pada grup umum.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan langkah pertukaran yang diperlukan untuk mengubah abab menjadi a²b² serta menggugurkannya dengan matriks noncommute.
- **Poin bahasan:** • Memperluas kuadrat produk; • Mengidentifikasi pertukaran tersembunyi; • Menguji tandingan konkret. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk setiap a,b∈G, (ab)²=abab; syarat ab=ba menjamin abab=aabb=a²b².
- **Rumus & prosedur:** Bandingkan dengan a²b² dan identifikasi pertukaran yang dibutuhkan.
- **Contoh & latihan:** Cari kegagalan memakai matriks A,B.
- **Batas & asumsi:** Tanpa komutativitas tidak ada hukum umum (ab)^n=a^n b^n; contoh hanya menolak generalisasi tersebut.
- **Keterkaitan:** Alat: B12-02B, B12-04D dan B12-07C. Menyiapkan B12-18A; teori grup abelian tidak diklasifikasi di sini.

</details>

</details>

<details>
<summary><strong>Bab 8: Orde unsur sebagai waktu kembali ke identitas</strong></summary>

**Catatan:** Orde unsur berbeda dari kardinalitas grup yang memuatnya.

<details>
<summary><strong>A. Orde hingga</strong></summary>

**Catatan:** Menemukan suatu pangkat identitas belum menentukan minimum.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan orde 2 dalam Z6 aditif dengan menemukan periode positif minimum, bukan hanya suatu pangkat identitas.
- **Poin bahasan:** • Mencatat waktu kembali; • Membuktikan minimalitas; • Membedakan ukuran grup dan orde unsur. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk a∈G grup, ord(a)=min{n∈Z:n&gt;0,a^n=e} bila set itu nonempty.
- **Rumus & prosedur:** Susun pangkat hingga identitas pertama.
- **Contoh & latihan:** Pada Z6 aditif, tentukan orde 2.
- **Batas & asumsi:** Definisi ini hanya menghasilkan integer ketika ada periode positif; orde infinite ditangani terpisah.
- **Keterkaitan:** Alat: B12-07A dan B12-05F. Menyiapkan B12-08C dan konsekuensi Lagrange B12-17B.

</details>

<details>
<summary><strong>B. Orde tak hingga</strong></summary>

**Catatan:** Tidak semua grup mempunyai tabel pangkat periodik.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan unsur 1 pada Z aditif mempunyai orde infinite dengan menolak seluruh kelipatan positif yang nol.
- **Poin bahasan:** • Menguji kemungkinan periode positif; • Menggunakan sifat integer; • Menolak kesimpulan dari pengulangan sampel. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** a∈G berorde infinite iff untuk semua n&gt;0 berlaku a^n≠e; simbol ∞ tidak diperlakukan sebagai integer periode.
- **Rumus & prosedur:** Tunjukkan tidak ada n positif yang memenuhi.
- **Contoh & latihan:** Unsur 1 pada Z aditif mempunyai orde tak hingga.
- **Batas & asumsi:** Grup induk boleh infinite dan memiliki unsur berorde finite; contoh tidak menyamakan kedua sifat itu.
- **Keterkaitan:** Alat: B12-07B dan B12-08A. Menyiapkan pemisahan siklik finite/infinite Buku 13 dan indeks infinite B12-16D.

</details>

<details>
<summary><strong>C. Pembagian eksponen</strong></summary>

**Catatan:** Minimalitas menjembatani periodisitas dengan pembagian.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan a^m=e iff n membagi m untuk ord(a)=n dengan memaksa sisa pembagian nol.
- **Poin bahasan:** • Membagi eksponen dengan n; • Memakai minimalitas orde; • Membuktikan kedua arah implikasi. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk a∈G dengan ord(a)=n&lt;∞ dan m∈Z, a^m=e ekuivalen n membagi m.
- **Rumus & prosedur:** Bagi m oleh n dan gunakan minimalitas sisa.
- **Contoh & latihan:** Jika ord(a)=6, uji m=18 dan m=20.
- **Batas & asumsi:** n positif; tidak mengaplikasikan pembagian oleh orde ∞ atau mengira m harus positif untuk arah ekuivalensi.
- **Keterkaitan:** Alat: B12-07C–D dan B12-08A. Menyiapkan B12-17C serta formula ord(a^k) Buku 13.

</details>

<details>
<summary><strong>D. Pangkat berbeda sebelum periode</strong></summary>

**Catatan:** Penghitungan memerlukan bukti tidak ada pengulangan awal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan e,a,…,a^(n−1) berbeda dengan mengubah kesamaan dua pangkat menjadi periode yang terlalu kecil.
- **Poin bahasan:** • Memilih dua indeks berbeda; • Membatalkan pangkat; • Memakai minimalitas n. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Jika ord(a)=n&lt;∞, maka untuk setiap 0≤r&lt;s&lt;n berlaku a^r≠a^s.
- **Rumus & prosedur:** Asumsikan dua pangkat sama lalu batalkan.
- **Contoh & latihan:** Mengapa orde 5 menjamin lima pangkat berbeda?
- **Batas & asumsi:** n adalah orde terkecil yang sudah ditentukan; sekadar a^n=e belum cukup untuk mengklaim n unsur berbeda.
- **Keterkaitan:** Alat: B12-06A dan B12-08C. Menyiapkan ukuran subgrup pangkat B12-17B; generator lengkap dikembangkan Buku 13.

</details>

<details>
<summary><strong>E. Unsur berorde dua</strong></summary>

**Catatan:** Persamaan a²=e tidak sendirian berarti orde dua.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan identitas dari involusi ketika keduanya memenuhi a²=e dengan memakai syarat a≠e.
- **Poin bahasan:** • Menghitung orde identitas; • Menguji invers diri sendiri; • Memilih unsur nonidentitas. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Involusi ialah a∈G dengan ord(a)=2, ekuivalen a²=e dan a≠e; identitas mempunyai orde1.
- **Rumus & prosedur:** Bedakan identitas dari unsur yang inversnya dirinya sendiri.
- **Contoh & latihan:** Pada Q*, −1 berorde dua dan 1 berorde satu.
- **Batas & asumsi:** Grup umum; pada Q* contoh −1 adalah involusi sedangkan 1 bukan.
- **Keterkaitan:** Alat: B12-04C, B12-05E dan B12-08A. Menyiapkan pembeda kelompok orde8 di Buku 16; tidak mengklasifikasi semua involusi.

</details>

</details>

<details>
<summary><strong>Bab 9: Grup residu aditif</strong></summary>

**Catatan:** Residu memberi model hingga yang mudah diperiksa tanpa mengulang teori bilangan.

<details>
<summary><strong>A. Kelas residu</strong></summary>

**Catatan:** Wakil berbeda dapat menyatakan unsur yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan −1 dan4 menyatakan kelas sama modulo5 dengan memeriksa kelipatan modulus pada selisihnya.
- **Poin bahasan:** • Memilih modulus; • Membedakan wakil dan kelas; • Memeriksa kesamaan kelas. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Untuk n&gt;0 dan a,b∈Z, [a]_n=[b]_n iff n membagi a−b; Z_n adalah set semua kelas residu tersebut.
- **Rumus & prosedur:** Bandingkan wakil berbeda dalam modulus tetap.
- **Contoh & latihan:** [−1]_5=[4]_5.
- **Batas & asumsi:** Teori kongruensi dipakai sebagai prasyarat; modulus tidak nol dan tidak berubah selama perbandingan.
- **Keterkaitan:** Alat: B12-01C tentang objek dan representasi. Menyiapkan B12-09B serta uji wakil kelas di Buku 14; dasar kongruensi milik Teori Bilangan.

</details>

<details>
<summary><strong>B. Tambah bebas wakil</strong></summary>

**Catatan:** Kesamaan kelas harus dihormati operasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan penjumlahan kelas bebas wakil dengan menunjukkan selisih dua jumlah tetap kelipatan n.
- **Poin bahasan:** • Mengganti kedua wakil; • Menghitung selisih hasil; • Menutup definisi operasi pada kelas. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Bagi semua a,a′,b,b′∈Z dengan n membagi a−a′ dan b−b′, n membagi (a+b)−(a′+b′); maka [a]+[b]=[a+b] terdefinisi.
- **Rumus & prosedur:** Ganti a,b dengan wakil kongruen dan periksa selisih jumlah.
- **Contoh & latihan:** Gunakan wakil 2 dan 7 modulo 5.
- **Batas & asumsi:** n&gt;0 tetap; bebas wakil dibuktikan sebelum aksioma operasi pada Z_n.
- **Keterkaitan:** Alat: B12-09A dan B12-01A. Menyiapkan B12-09C dan gerbang well-defined peta pada Buku 14.

</details>

<details>
<summary><strong>C. Identitas dan invers modular</strong></summary>

**Catatan:** Hasil kali modulo n bukan operasi yang sedang dipakai.

**Brief:**
- **Tujuan:** Pembaca mampu memberi identitas, invers setiap kelas dan bukti asosiativitas untuk Z_n aditif.
- **Poin bahasan:** • Mewarisi asosiativitas integer; • Menetapkan kelas identitas; • Memverifikasi inverse modular. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Untuk n&gt;0, identitas Z_n aditif ialah [0]_n dan invers [a]_n ialah [−a]_n untuk semua a∈Z.
- **Rumus & prosedur:** Turunkan sifat dari tambah integer dan bebas wakil.
- **Contoh & latihan:** Tuliskan invers setiap kelas modulo 4.
- **Batas & asumsi:** Operasi adalah tambah, bukan kali; Z_1 grup trivial tetap termasuk.
- **Keterkaitan:** Alat: B12-05A dan B12-09B. Menyiapkan B12-09D serta contoh koset B12-14A; tidak membangun grup unit di bagian ini.

</details>

<details>
<summary><strong>D. Subhimpunan residu</strong></summary>

**Catatan:** Saksi kegagalan lebih kuat daripada daftar tebakan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan {0,4,8} tertutup terhadap tambah dan invers modulo12 serta memberi saksi gagalnya {0,1,2}.
- **Poin bahasan:** • Memeriksa semua bentuk anggota; • Menguji invers aditif; • Membandingkan kandidat yang gagal. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** H={ [4k]_12:k∈Z }={0,4,8}; operasi yang dibatasi berasal dari Z12 aditif dan invers kelas x adalah −x modulo12.
- **Rumus & prosedur:** Hitung penjumlahan dan invers di H.
- **Contoh & latihan:** Bandingkan dengan K={0,1,2}.
- **Batas & asumsi:** Modulus12 tetap dan H nonempty; kriteria subgrup umum baru dibuktikan B12-12B.
- **Keterkaitan:** Alat: B12-09C dan B12-04A. Menyiapkan B12-12B serta partisi koset B12-15E; klasifikasi siklik di Buku 13.

</details>

<details>
<summary><strong>E. Representatif dan reduksi</strong></summary>

**Catatan:** Bentuk wakil baku bukan definisi unsur abstrak.

**Brief:**
- **Tujuan:** Pembaca mampu mereduksi 9+8 modulo12 menjadi wakil5 dan membedakan prosedur memilih wakil dari definisi kelas.
- **Poin bahasan:** • Memilih sisa baku; • Menghitung setelah operasi kelas sah; • Memeriksa congruence hasil. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Untuk n&gt;0 dan setiap a∈Z, terdapat q,r∈Z unik dengan a=qn+r dan 0≤r&lt;n; r dipilih sebagai wakil [a]_n.
- **Rumus & prosedur:** Pilih wakil baku setelah menghitung, bukan sebelum mendefinisikan kelas.
- **Contoh & latihan:** [9]+[8] di Z12 sama dengan [5].
- **Batas & asumsi:** Reduksi wakil dilakukan dalam modulus tetap; integer r tidak menggantikan definisi kelas abstrak.
- **Keterkaitan:** Alat: B12-09A–B dan B12-07C aturan operasi. Menyiapkan enumerasi koset B12-15E; algoritma division integer tetap prasyarat.

</details>

</details>

<details>
<summary><strong>Bab 10: Grup unit dan operasi perkalian</strong></summary>

**Catatan:** Tidak semua residu nonzero dapat dibalik bila modulus komposit.

<details>
<summary><strong>A. Unit modulo n</strong></summary>

**Catatan:** Nonzero dan invertibel berbeda pada modulus komposit.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan unit modulo8 sebagai {1,3,5,7} dan menolak kriteria sekadar nonzero.
- **Poin bahasan:** • Menggunakan gcd dengan modulus; • Mencari sertifikat invers; • Membedakan nonzero dan unit. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk n&gt;1, U(n)={ [a]_n:gcd(a,n)=1 }; suatu unit mempunyai b dengan ab≡1 mod n.
- **Rumus & prosedur:** Gunakan Bézout untuk memperoleh kandidat invers.
- **Contoh & latihan:** Daftar U(8)={1,3,5,7}.
- **Batas & asumsi:** Perkalian kelas menjadi operasi yang dipakai; Bézout adalah prasyarat, bukan bukti baru Teori Bilangan.
- **Keterkaitan:** Alat: B12-04A dan B12-09B bebas wakil. Menyiapkan B12-10B dan B12-10D; tidak mengembangkan gelanggang residu lengkap.

</details>

<details>
<summary><strong>B. Produk unit</strong></summary>

**Catatan:** Argumen grup menggunakan unsur yang memang memiliki invers.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan produk dua unit tetap unit melalui kandidat invers urutan balik.
- **Poin bahasan:** • Memilih dua invers tersedia; • Mengalikan untuk identitas; • Memeriksa domain produk. Rujukan: R03-S01.
- **Definisi & notasi:** Jika u,v∈U(n), maka ada u⁻¹,v⁻¹∈U(n) dan (uv)(v⁻¹u⁻¹)=1; ini berlaku bagi semua unit pada modulus n yang sama.
- **Rumus & prosedur:** Periksa bahwa produk dan invers tetap kelas unit.
- **Contoh & latihan:** Pada U(10), 3·7=1.
- **Batas & asumsi:** n&gt;1; asosiativitas perkalian kelas sudah diketahui dan invers tidak diasumsikan untuk kelas nonunit.
- **Keterkaitan:** Alat: B12-04D dan B12-10A. Menyiapkan verifikasi contoh unit B12-10E; struktur gelanggang milik Buku 17.

</details>

<details>
<summary><strong>C. Invers unit melalui sertifikat</strong></summary>

**Catatan:** Kandidat invers harus diuji terhadap modulus yang benar.

**Brief:**
- **Tujuan:** Pembaca mampu membaca invers3 modulo7 dari 3·5−7·2=1 serta memverifikasinya dengan reduksi produk.
- **Poin bahasan:** • Membaca koefisien Bézout; • Mereduksi identitas; • Memastikan modulus yang benar. Rujukan: R03-S01.
- **Definisi & notasi:** Jika a,n,u,v∈Z, n&gt;1 dan au+nv=1, maka [u]_n invers [a]_n sebab au≡1 mod n.
- **Rumus & prosedur:** Reduksi identitas Bézout modulo n.
- **Contoh & latihan:** 3·5−7·2=1 memberi invers 3 modulo 7.
- **Batas & asumsi:** Identitas Bézout diberikan atau diperoleh dari prasyarat; tidak menganggap sembarang solusi linear menghasilkan inverse pada modulus berbeda.
- **Keterkaitan:** Alat: B12-09A dan B12-10A. Menyiapkan perhitungan unit B12-10E; algoritma Euclid milik Teori Bilangan.

</details>

<details>
<summary><strong>D. Residu pembagi nol</strong></summary>

**Catatan:** Keberadaan pembagi nol memberi saksi langsung kegagalan.

**Brief:**
- **Tujuan:** Pembaca mampu menggugurkan perkalian kelas nonzero modulo6 dengan saksi 2·3=0.
- **Poin bahasan:** • Menguji hasil produk nonzero; • Menemukan hasil di luar domain; • Menolak kandidat sebelum membahas invers. Rujukan: R03-S01.
- **Definisi & notasi:** Di Z6, [2][3]=[0] dengan [2],[3]≠[0]; domain semua kelas nonzero tidak tertutup terhadap perkalian.
- **Rumus & prosedur:** Bandingkan dengan sifat invers dalam grup.
- **Contoh & latihan:** {1,2,3,4,5} modulo 6 tidak tertutup terhadap perkalian.
- **Batas & asumsi:** Contoh modulus komposit6; tidak menyimpulkan semua modulus mempunyai pembagi nol nonzero.
- **Keterkaitan:** Alat: B12-01A, B12-05C dan B12-10A. Menyiapkan batas contoh U(n); teori domain integral dimiliki Buku 19.

</details>

<details>
<summary><strong>E. Verifikasi grup unit kecil</strong></summary>

**Catatan:** Kardinalitas sama tidak memaksa pola pangkat sama.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan pola orde unsur U(5) dan U(8) meski keduanya memiliki empat anggota.
- **Poin bahasan:** • Menyusun daftar unit; • Menghitung pangkat tiap kandidat; • Membandingkan pola periode. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk a∈U(n), ord(a) ialah periode perkalian modulo n; identitasnya [1], bukan [0].
- **Rumus & prosedur:** Hitung pangkat unsur tanpa memakai klasifikasi.
- **Contoh & latihan:** Pada U(8), semua unsur nonidentitas berorde dua.
- **Batas & asumsi:** Contoh n=5 dan8; tidak menganggap grup unit cyclic untuk setiap modulus.
- **Keterkaitan:** Alat: B12-08A dan B12-10B–C. Menyiapkan generator siklik Buku 13 serta pembeda isomorfisme Buku 14.

</details>

</details>

<details>
<summary><strong>Bab 11: Grup matriks sebagai model nonkomutatif</strong></summary>

**Catatan:** Determinan dipakai sebagai alat yang sudah dikenal dari Buku 08.

<details>
<summary><strong>A. Matriks invertibel</strong></summary>

**Catatan:** Domain harus mengecualikan matriks singular.

**Brief:**
- **Tujuan:** Pembaca mampu memilih anggota GL2(Q) dengan determinan nonzero dan menolak matriks singular yang diberikan.
- **Poin bahasan:** • Menetapkan domain persegi; • Menghitung determinan; • Menguji criterion invertibel. Rujukan: R03-S01.
- **Definisi & notasi:** GL2(Q)={A∈M2(Q):det A≠0}; untuk setiap A dalam domain tersebut tersedia invers matriks atas Q.
- **Rumus & prosedur:** Gunakan determinan untuk menolak atau menerima kandidat.
- **Contoh & latihan:** Bandingkan [1,2;2,4] dan [1,1;0,1].
- **Batas & asumsi:** Ukuran2×2 dan koefisien Q tetap; criterion determinan dipakai dari Buku 08.
- **Keterkaitan:** Alat: B12-04A dan Buku 08 determinan. Menyiapkan B12-11B–C; bukan representasi grup.

</details>

<details>
<summary><strong>B. Ketertutupan GL2</strong></summary>

**Catatan:** Hasil matriks tetap harus berukuran sama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan produk dua matriks GL2(Q) tetap invertibel memakai determinan atau invers produk.
- **Poin bahasan:** • Memakai multiplicativity determinan; • Menolak kemungkinan hasil singular; • Menyusun invers sebagai pemeriksaan kedua. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk A,B∈GL2(Q), det(AB)=det A det B≠0 dan (AB)⁻¹=B⁻¹A⁻¹.
- **Rumus & prosedur:** Gabungkan determinan nonzero dan invers produk.
- **Contoh & latihan:** Tuliskan invers AB dengan urutan benar.
- **Batas & asumsi:** Matriks persegi sama ukuran atas field Q; tidak berlaku dengan mengizinkan faktor singular.
- **Keterkaitan:** Alat: B12-04D dan B12-11A. Menyiapkan paket grup matriks B12-11C; sifat determinan tidak dibuktikan ulang.

</details>

<details>
<summary><strong>C. Identitas dan invers eksplisit</strong></summary>

**Catatan:** Formula invers bukan alasan mengabaikan determinan nol.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa dua hasil kali invers [2,1;1,1] dan menjelaskan syarat determinan formula 2×2.
- **Poin bahasan:** • Menghitung kandidat invers; • Menguji dua produk identitas; • Memisahkan formula dan syaratnya. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk A=[a,b;c,d] atas Q dengan ad−bc≠0, A⁻¹=(ad−bc)⁻¹[d,−b;−c,a]; identitasnya I2.
- **Rumus & prosedur:** Hitung dua produk identitas pada contoh.
- **Contoh & latihan:** A=[2,1;1,1] mempunyai invers [1,−1;−1,2].
- **Batas & asumsi:** Determinannya harus nonzero; semua unsur hasil berada di Q dan berukuran2×2.
- **Keterkaitan:** Alat: B12-03D, B12-04A dan B12-11A. Menyiapkan contoh persamaan matriks B12-18A; metode matriks rinci milik Buku 08.

</details>

<details>
<summary><strong>D. Pasangan tidak komutatif</strong></summary>

**Catatan:** Nonabelian cukup dibuktikan oleh satu pasangan.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan GL2(Q) nonabelian setelah memperoleh dua produk berbeda dari matriks shear A dan B.
- **Poin bahasan:** • Memilih anggota yang sah; • Menghitung dua urutan; • Menggunakan satu saksi untuk penolakan universal. Rujukan: R03-S01.
- **Definisi & notasi:** Grup G nonabelian iff ada a,b∈G dengan ab≠ba; untuk matriks, ketidaksamaan satu entri cukup membedakan hasil.
- **Rumus & prosedur:** Kalikan A=[1,1;0,1], B=[1,0;1,1] dalam dua urutan.
- **Contoh & latihan:** Bandingkan entri diagonal hasil kedua produk.
- **Batas & asumsi:** Kedua matriks harus invertibel; tidak memakai satu pasangan commute untuk menyimpulkan abelian.
- **Keterkaitan:** Alat: B12-02B, B12-05D dan B12-11A. Menyiapkan diagnosis pertukaran faktor B12-18A; tidak mengklasifikasi GL2.

</details>

<details>
<summary><strong>E. Subkeluarga determinan satu</strong></summary>

**Catatan:** Kernel sebagai konsep formal baru muncul di Buku 14.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan matriks determinan satu membentuk subkeluarga tertutup yang memuat identitas dan invers.
- **Poin bahasan:** • Menguji determinan produk; • Menghitung determinan inverse; • Menjaga ukuran domain. Rujukan: R03-S01.
- **Definisi & notasi:** SL2(Q)={A∈GL2(Q):det A=1}; bagi semua A,B di dalamnya, det(AB)=1 dan det(A⁻¹)=1.
- **Rumus & prosedur:** Gunakan determinan produk dan invers tanpa peta homomorfisme.
- **Contoh & latihan:** A=[1,1;0,1] berada dalam SL2(Q).
- **Batas & asumsi:** Pada tahap ini bukti langsung; istilah kernel dan homomorfisme determinan ditunda Buku 14.
- **Keterkaitan:** Alat: B12-11B–C dan B12-05A. Menyiapkan B12-12A sebagai contoh subgroup; bukan teori linear representation.

</details>

</details>

<details>
<summary><strong>Bab 12: Uji subgrup dan syarat tak kosong</strong></summary>

**Catatan:** Struktur diwarisi dari grup induk, tetapi keanggotaan tetap harus dibuktikan.

<details>
<summary><strong>A. Definisi subgrup</strong></summary>

**Catatan:** Asosiativitas tidak perlu dibuktikan ulang dari nol.

**Brief:**
- **Tujuan:** Pembaca mampu menguji H sebagai grup dengan operasi yang diwarisi dari G serta memisahkan sifat yang perlu diperiksa ulang.
- **Poin bahasan:** • Membatasi operasi induk; • Mengidentifikasi sifat warisan; • Memastikan identitas dan inverse di H. Rujukan: R03-S01.
- **Definisi & notasi:** H≤G berarti H⊆G dan H sendiri grup dengan operasi G yang dibatasi; G sudah grup dan H nonempty.
- **Rumus & prosedur:** Tentukan operasi terbatas, identitas dan invers di H.
- **Contoh & latihan:** 2Z di Z dengan tambah.
- **Batas & asumsi:** Asosiativitas diwarisi, tetapi ketertutupan dan inverse dalam H masih harus dibuktikan.
- **Keterkaitan:** Alat: B12-05A dan B12-09D. Menyiapkan B12-12B; normalitas dimiliki Buku 14.

</details>

<details>
<summary><strong>B. Uji dua unsur</strong></summary>

**Catatan:** Tak kosong mencegah kebenaran vakum.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan H≤G iff H nonempty dan xy⁻¹∈H untuk semua x,y∈H, termasuk langkah memperoleh identitas.
- **Poin bahasan:** • Memperoleh e dari x=y; • Memperoleh inverse dari e dan y; • Memperoleh produk melalui inverse. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk G grup dan H⊆G, uji dua unsur ialah H≠∅ serta untuk semua x,y∈H, xy⁻¹∈H; dalam notasi aditif dipakai x−y.
- **Rumus & prosedur:** Ambil x=y untuk identitas, lalu invers dan produk.
- **Contoh & latihan:** Uji {0,4,8} dalam Z12 memakai selisih.
- **Batas & asumsi:** Tidak menghapus nonempty dan tidak mengganti uji dengan produk saja pada domain infinite.
- **Keterkaitan:** Alat: B12-04A dan B12-12A. Menyiapkan irisan B12-13A serta kernel di Buku 14.

</details>

<details>
<summary><strong>C. Kegagalan himpunan kosong</strong></summary>

**Catatan:** Pernyataan untuk semua unsur belum menjamin ada unsur.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan kondisi universal pada pasangan unsur kosong benar secara vakum tetapi gagal menyediakan identitas.
- **Poin bahasan:** • Membedakan universal dan eksistensi; • Menguji keanggotaan identitas; • Menolak uji tanpa nonempty. Rujukan: R03-S01.
- **Definisi & notasi:** Untuk H=∅ tidak ada pasangan x,y∈H, sehingga pernyataan universal tentang xy⁻¹ benar secara vakum; namun e∉H untuk identitas G.
- **Rumus & prosedur:** Tunjukkan kondisi universal bisa benar tanpa identitas.
- **Contoh & latihan:** Apakah setiap pasangan unsur ∅ memenuhi uji?
- **Batas & asumsi:** G grup nonempty; ∅ tidak diperlakukan grup trivial.
- **Keterkaitan:** Alat: B12-05E dan B12-12B. Menyiapkan penggunaan uji irisan B12-13B; logika kuantor hanya prasyarat, bukan kursus baru.

</details>

<details>
<summary><strong>D. Subgrup hingga tertutup produk</strong></summary>

**Catatan:** Kehinggaan esensial bagi argumen pengulangan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan keberadaan identitas dan invers dari kehinggaan H nonempty yang tertutup produk.
- **Poin bahasan:** • Mengulang pangkat unsur; • Menemukan dua pangkat sama; • Mendapatkan inverse melalui periode. Rujukan: R03-S01.
- **Definisi & notasi:** Jika H⊆G grup, H finite nonempty dan untuk semua x,y∈H, xy∈H, maka setiap h∈H mempunyai periode positif dan inverse di H.
- **Rumus & prosedur:** Gunakan pengulangan pangkat untuk mendapatkan identitas dan invers.
- **Contoh & latihan:** Periksa {1,3} dalam U(8).
- **Batas & asumsi:** Kehinggaan esensial; subgroup tidak disimpulkan dari closure produk saja pada set infinite.
- **Keterkaitan:** Alat: B12-05F, B12-08C dan B12-12A. Menyiapkan tandingan B12-12E; tidak memperluas criterion ke monoid arbitrary.

</details>

<details>
<summary><strong>E. Tertutup produk pada himpunan tak hingga</strong></summary>

**Catatan:** Jangan memakai uji hingga pada himpunan tak hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menolak bilangan positif sebagai subgroup Z dengan menunjukkan invers atau identitas yang hilang meski tambah tertutup.
- **Poin bahasan:** • Memilih domain infinite; • Memeriksa closure produk aditif; • Menunjukkan aksioma yang tidak mengikuti. Rujukan: R03-S01.
- **Definisi & notasi:** Z positif tertutup terhadap tambah: untuk semua x,y&gt;0 berlaku x+y&gt;0; tetapi 0 dan −x bukan anggota.
- **Rumus & prosedur:** Periksa tambah tertutup tetapi invers tidak tersedia.
- **Contoh & latihan:** Mengapa bilangan positif bukan subgrup Z?
- **Batas & asumsi:** Induk (Z,+) grup; kehinggaan pada B12-12D tidak dipenuhi.
- **Keterkaitan:** Alat: B12-03E, B12-05B dan B12-12D. Menyiapkan kewaspadaan asumsi pada B12-17A; teori monoid tetap Buku 28.

</details>

</details>

<details>
<summary><strong>Bab 13: Irisan dan subgrup yang dibangkitkan</strong></summary>

**Catatan:** Pembangkitan menjelaskan subgrup terkecil, bukan sekadar daftar unsur.

<details>
<summary><strong>A. Irisan dua subgrup</strong></summary>

**Catatan:** Irisan selalu mengandung identitas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan H∩K subgroup melalui uji dua unsur dan menjelaskan mengapa intersection nonempty.
- **Poin bahasan:** • Memakai identitas bersama; • Membatasi uji ke dua set; • Membuktikan membership hasil di keduanya. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk H,K≤G, H∩K={g∈G:g∈H dan g∈K}; e berada dalamnya dan xy⁻¹ berada dalamnya bagi semua x,y di intersection.
- **Rumus & prosedur:** Gunakan identitas bersama dan closure selisih/produk invers.
- **Contoh & latihan:** 2Z∩3Z=6Z.
- **Batas & asumsi:** Kedua subgroup berasal dari grup induk yang sama; tidak perlu normal.
- **Keterkaitan:** Alat: B12-12B dan B12-03B. Menyiapkan B12-13B serta intersection kernel pada Buku 14.

</details>

<details>
<summary><strong>B. Irisan keluarga subgrup</strong></summary>

**Catatan:** Indeks keluarga berbeda dari unsur grup.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas bukti intersection ke keluarga nonempty subgroup dengan memakai identitas induk yang sama.
- **Poin bahasan:** • Menetapkan indeks keluarga; • Menguji membership universal; • Memisahkan unsur dan indeks. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk keluarga nonempty (H_i)_(i∈I) dengan semua H_i≤G, intersection terdiri atas g yang memenuhi g∈H_i untuk semua i∈I.
- **Rumus & prosedur:** Tetapkan keluarga nonempty dan pakai uji subgrup.
- **Contoh & latihan:** Irisan subgrup yang semuanya memuat a juga memuat a.
- **Batas & asumsi:** Keluarga diindeks dapat infinite; setiap H_i subgroup dari G yang sama dan e menjamin intersection nonempty.
- **Keterkaitan:** Alat: B12-12B dan B12-13A. Menyiapkan definisi pembangkitan B12-13D; tidak mengembangkan teori kisi umum.

</details>

<details>
<summary><strong>C. Gabungan dapat gagal</strong></summary>

**Catatan:** Gabungan bukan pengganti pembangkitan.

**Brief:**
- **Tujuan:** Pembaca mampu menggugurkan closure 2Z∪3Z dengan pasangan2 dan3 yang jumlahnya5.
- **Poin bahasan:** • Memilih unsur dari dua bagian; • Menghitung operasi silang; • Menolak union sebagai subgroup umum. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Untuk H,K≤G, union H∪K memuat unsur yang berada minimal satu set, tetapi closure membutuhkan xy⁻¹∈H∪K untuk setiap pasangan dalam union.
- **Rumus & prosedur:** Pilih satu unsur dari masing-masing subgrup.
- **Contoh & latihan:** 2Z∪3Z tidak memuat 2+3.
- **Batas & asumsi:** Contoh di Z aditif; intersection dan union tidak dipertukarkan.
- **Keterkaitan:** Alat: B12-12B dan B12-13A. Menyiapkan B12-13D dan criterion union bersyarat B12-18D.

</details>

<details>
<summary><strong>D. Subgrup dibangkitkan himpunan</strong></summary>

**Catatan:** Kata terkecil berarti terhadap inklusi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan intersection semua subgroup pemuat S memberi subgroup terkecil yang memuat S.
- **Poin bahasan:** • Membuktikan keluarga pemuat tersedia; • Memeriksa containment S; • Menunjukkan sifat minimal. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Bagi S⊆G grup, ⟨S⟩=intersection semua H≤G dengan S⊆H; keluarga itu memuat G sehingga nonempty.
- **Rumus & prosedur:** Buktikan mengandung S dan terkandung dalam setiap subgrup pemuat S.
- **Contoh & latihan:** Pada Z, ⟨2,3⟩=Z melalui 3−2=1.
- **Batas & asumsi:** Terkecil terhadap inklusi, bukan terhadap nilai unsur; S sendiri boleh kosong.
- **Keterkaitan:** Alat: B12-13B dan B12-12A. Menyiapkan B12-13E; klasifikasi subgroup cyclic milik Buku 13.

</details>

<details>
<summary><strong>E. Kata dalam generator dan invers</strong></summary>

**Catatan:** Generator tidak berarti hanya produk pangkat positif.

**Brief:**
- **Tujuan:** Pembaca mampu menyamakan definisi intersection dengan seluruh kata berhingga pada anggota S beserta inversnya.
- **Poin bahasan:** • Membangun kata yang tertutup produk; • Memasukkan inverse dan kata kosong; • Membuktikan dua containment. Rujukan: R03-S01, R03-S03.
- **Definisi & notasi:** Kata pada S berbentuk s1^ε1…sr^εr, r≥0, s_i∈S dan ε_i∈{1,−1}; r=0 menyatakan e.
- **Rumus & prosedur:** Hubungkan kata berhingga dengan definisi irisan.
- **Contoh & latihan:** Dalam grup, ⟨a,b⟩ harus mengandung aba⁻¹.
- **Batas & asumsi:** G grup; kata berhingga dan urutan faktor tetap, tidak menganggap commute.
- **Keterkaitan:** Alat: B12-02D, B12-04E dan B12-13D. Menyiapkan penggunaan ⟨a⟩ pada B12-17B serta Buku 13.

</details>

</details>

<details>
<summary><strong>Bab 14: Koset kiri dan koset kanan</strong></summary>

**Catatan:** Koset adalah translasi subgrup dan belum diberi operasi grup.

<details>
<summary><strong>A. Definisi koset kiri</strong></summary>

**Catatan:** Notasi aditif tidak menghilangkan konsep translasi.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung gH dengan mengalikan g dari kiri pada setiap anggota H serta membedakannya dari subgroup baru.
- **Poin bahasan:** • Memilih sisi translasi; • Menyusun anggota koset; • Memeriksa bentuk wakil. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G dan g∈G, gH={gh:h∈H}; dalam notasi aditif ditulis g+H.
- **Rumus & prosedur:** Kalikan semua anggota H oleh g pada sisi kiri.
- **Contoh & latihan:** Di Z12, 1+{0,4,8}={1,5,9}.
- **Batas & asumsi:** H subgroup dan g di induk; normalitas belum diperlukan dan belum ada operasi atas set koset.
- **Keterkaitan:** Alat: B12-12A dan B12-09D. Menyiapkan partisi B12-15A–B; quotient group dimiliki Buku 14.

</details>

<details>
<summary><strong>B. Definisi koset kanan</strong></summary>

**Catatan:** Grup umum tidak mengizinkan pertukaran sisi.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan Hg dari gH melalui sisi faktor dan tidak menyimpulkan kesamaan tanpa syarat.
- **Poin bahasan:** • Menulis produk di sisi kanan; • Menjaga urutan nonkomutatif; • Membandingkan dua translasi. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk semua g∈G dan H≤G, Hg={hg:h∈H}; kesamaan Hg=gH adalah kondisi tambahan, bukan definisi koset.
- **Rumus & prosedur:** Pertahankan urutan faktor pada tiap hasil.
- **Contoh & latihan:** Tuliskan Hg dan gH secara simbolik tanpa menganggap sama.
- **Batas & asumsi:** G tidak diasumsikan abelian; koset kanan tetap sah tanpa H normal.
- **Keterkaitan:** Alat: B12-02B, B12-12A dan B12-14A. Menyiapkan bijeksi sisi B12-16B; normalitas Buku 14.

</details>

<details>
<summary><strong>C. Kapan koset sama dengan subgrup</strong></summary>

**Catatan:** Hanya koset identitas yang merupakan H sendiri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan gH=H iff g∈H dengan menangani dua arah containment.
- **Poin bahasan:** • Menggunakan g=ge; • Memakai closure H; • Memakai inverse g ketika g anggota H. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G dan g∈G, gH=H ekuivalen g∈H; jika g∈H maka seluruh translasi tetap di H.
- **Rumus & prosedur:** Gunakan g=ge dan closure H.
- **Contoh & latihan:** Untuk H={0,4,8}, 4+H=H.
- **Batas & asumsi:** Tidak menganggap seluruh koset mengandung e; subgroup dan coset dibedakan.
- **Keterkaitan:** Alat: B12-03A, B12-12B dan B12-14A. Menyiapkan B12-14D serta kernel proyeksi Buku 14.

</details>

<details>
<summary><strong>D. Koset bukan subgrup pada umumnya</strong></summary>

**Catatan:** Kelas partisi tidak otomatis struktur baru.

**Brief:**
- **Tujuan:** Pembaca mampu menolak 1+2Z sebagai subgroup Z karena tidak mengandung0 dan membuktikan criterion umum e∈gH.
- **Poin bahasan:** • Menguji identitas pada koset; • Mengubah e=gh menjadi inverse; • Menyimpulkan kapan koset dapat menjadi subgroup. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G dan g∈G, e∈gH iff g∈H; koset yang merupakan subgroup harus sama H.
- **Rumus & prosedur:** Jika e tidak berada di koset, hentikan uji subgrup.
- **Contoh & latihan:** 1+2Z tidak subgrup Z karena tidak memuat 0.
- **Batas & asumsi:** Keanggotaan identitas adalah syarat perlu subgroup; contoh odd integers bukan subgroup meskipun merupakan kelas partisi.
- **Keterkaitan:** Alat: B12-12A dan B12-14C. Menyiapkan B12-15C serta batas quotient di Buku 14.

</details>

<details>
<summary><strong>E. Kesamaan koset lewat selisih</strong></summary>

**Catatan:** Keanggotaan selisih menggantikan enumerasi penuh.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan gH=kH iff g⁻¹k∈H dan memakai criterion itu pada 1+H=5+H modulo12.
- **Poin bahasan:** • Menurunkan criterion dari wakil; • Membuktikan arah balik; • Mengganti enumerasi dengan uji membership. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk semua g,k∈G dan H≤G, gH=kH iff g⁻¹k∈H; criterion aditif memakai k−g∈H.
- **Rumus & prosedur:** Buktikan kedua arah dengan representasi anggota H.
- **Contoh & latihan:** Di Z12/H, 1+H=5+H.
- **Batas & asumsi:** Urutan inverse harus konsisten; tidak mengasumsikan g⁻¹k=kg⁻¹.
- **Keterkaitan:** Alat: B12-06C dan B12-14C. Menyiapkan equivalence B12-15C dan fiber homomorfisme Buku 14.

</details>

</details>

<details>
<summary><strong>Bab 15: Partisi koset dan bijeksi ukuran</strong></summary>

**Catatan:** Lagrange memerlukan dua bahan berbeda: partisi dan kesamaan ukuran.

<details>
<summary><strong>A. Setiap unsur masuk koset</strong></summary>

**Catatan:** Tidak boleh ada unsur induk yang luput dari partisi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan union koset kiri mencakup G dengan memakai g=ge untuk setiap anggota.
- **Poin bahasan:** • Memilih koset bagi unsur arbitrary; • Menggunakan identitas H; • Membuktikan containment dua arah. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G, setiap g∈G berada dalam gH dan setiap anggota gH berada dalam G.
- **Rumus & prosedur:** Gunakan identitas H untuk menemukan kelas tiap unsur.
- **Contoh & latihan:** Tentukan koset pemuat 10 pada Z12 dengan H={0,4,8}.
- **Batas & asumsi:** Belum kehinggaan dan belum normalitas; cakupan union saja belum membuktikan partisi disjoint.
- **Keterkaitan:** Alat: B12-03A dan B12-14A. Menyiapkan B12-15B serta bukti Lagrange B12-17A.

</details>

<details>
<summary><strong>B. Koset beririsan berarti sama</strong></summary>

**Catatan:** Satu anggota bersama menentukan seluruh kelas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua koset yang beririsan harus identik dengan menuliskan satu anggota bersama.
- **Poin bahasan:** • Menyamakan dua wakil produk; • Menggunakan invers di H; • Membuktikan semua anggota saling termuat. Rujukan: R03-S02.
- **Definisi & notasi:** Bagi H≤G dan g,k∈G, jika ada x∈gH∩kH maka gH=kH; jika tidak ada maka intersection kosong.
- **Rumus & prosedur:** Tulis x=gh1=kh2 dan eliminasi faktor H.
- **Contoh & latihan:** Mengapa dua koset tidak bisa berbagi tepat satu anggota saja?
- **Batas & asumsi:** Tidak perlu H normal; satu saksi intersection cukup untuk equality seluruh koset.
- **Keterkaitan:** Alat: B12-04D, B12-14E dan B12-15A. Menyiapkan daftar partisi B12-15E dan Lagrange B12-17A.

</details>

<details>
<summary><strong>C. Relasi ekuivalensi koset</strong></summary>

**Catatan:** Relasi membuat partisi terdefinisi secara struktural.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi refleksif, simetris dan transitif untuk g∼k iff g⁻¹k∈H tanpa memakai komutativitas.
- **Poin bahasan:** • Memakai identitas untuk refleksif; • Membalik inverse untuk simetris; • Mengalikan dua hasil membership untuk transitif. Rujukan: R03-S02.
- **Definisi & notasi:** Pada G dengan H≤G, g∼k didefinisikan oleh g⁻¹k∈H untuk semua g,k∈G; kelas equivalence-nya adalah koset kiri.
- **Rumus & prosedur:** Gunakan identitas, invers dan produk H.
- **Contoh & latihan:** Buktikan transitivitas tanpa asumsi komutatif.
- **Batas & asumsi:** H subgroup diperlukan untuk tiga sifat; relation tidak otomatis kompatibel dengan produk quotient.
- **Keterkaitan:** Alat: B12-12B dan B12-14E. Menyiapkan indeks B12-16A; kompatibilitas quotient Buku 14.

</details>

<details>
<summary><strong>D. Bijeksi H ke gH</strong></summary>

**Catatan:** Ukuran sama bukan akibat bentuk gambar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan h↦gh adalah bijeksi H→gH dengan memberikan inverse x↦g⁻¹x.
- **Poin bahasan:** • Menyatakan domain dan codomain; • Membuktikan dua komposisi identitas; • Memisahkan bijeksi dari homomorfisme. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk g∈G,H≤G, L_g:H→gH didefinisikan L_g(h)=gh dan L_g⁻¹(x)=g⁻¹x bagi semua x∈gH.
- **Rumus & prosedur:** Tulis invers map x↦g⁻¹x dan buktikan dua komposisi.
- **Contoh & latihan:** Jelaskan mengapa tiap koset H di Z12 berisi tiga unsur.
- **Batas & asumsi:** Bijection berlaku tanpa finite atau normal; bukan klaim map ini homomorfisme antargrup.
- **Keterkaitan:** Alat: B12-06A dan B12-14A. Menyiapkan cardinality koset pada B12-17A; homomorfisme dimiliki Buku 14.

</details>

<details>
<summary><strong>E. Daftar partisi hingga</strong></summary>

**Catatan:** Daftar lengkap harus memeriksa tidak ada penghitungan ganda.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun empat koset H={0,4,8} di Z12 dan membuktikan tidak ada anggota terlewat atau terhitung dua kali.
- **Poin bahasan:** • Memilih wakil belum terpakai; • Memeriksa ukuran tiap kelas; • Mencocokkan union dengan seluruh induk. Rujukan: R03-S02.
- **Definisi & notasi:** G=Z12 aditif,H={0,4,8}; koset r+H untuk r∈{0,1,2,3} merupakan seluruh kelas berbeda.
- **Rumus & prosedur:** Pilih wakil terkecil yang belum terpakai.
- **Contoh & latihan:** Empat koset dengan wakil 0,1,2,3 mencakup dua belas unsur.
- **Batas & asumsi:** Enumeration finite pada modulus12; banyak wakil bukan banyak kelas dan operasi kelas belum diperkenalkan.
- **Keterkaitan:** Alat: B12-09D, B12-15B dan B12-15D. Menyiapkan B12-16A serta contoh theorem pertama Buku 14.

</details>

</details>

<details>
<summary><strong>Bab 16: Indeks dan rantai subgrup</strong></summary>

**Catatan:** Jumlah koset adalah invariant pasangan induk-subgrup.

<details>
<summary><strong>A. Indeks subgrup</strong></summary>

**Catatan:** Satu koset mempunyai banyak wakil.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh indeks4 dari empat kelas Z12/H dan menjelaskan mengapa mengganti wakil tidak mengubah indeks.
- **Poin bahasan:** • Mencacah kelas berbeda; • Menghapus duplikasi wakil; • Membedakan ukuran subgroup dan indeks. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G, [G:H] adalah cardinality set koset kiri {gH:g∈G}; ia bisa finite atau infinite.
- **Rumus & prosedur:** Baca jumlah kelas, bukan jumlah wakil yang mungkin.
- **Contoh & latihan:** [Z12:{0,4,8}]=4.
- **Batas & asumsi:** Bentuk rasio integer belum dipakai sebelum kehinggaan dibuktikan; G/H dibaca set koset, bukan grup.
- **Keterkaitan:** Alat: B12-15C–E. Menyiapkan B12-17A dan orbit–stabilizer Buku 15.

</details>

<details>
<summary><strong>B. Koset kiri dan kanan sama banyak</strong></summary>

**Catatan:** Kesamaan banyaknya tidak berarti koset bersesuaian identik.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan koset kiri dan kanan sama banyak melalui gH↦Hg⁻¹ serta memeriksa bebas wakil.
- **Poin bahasan:** • Mengambil inverse seluruh koset; • Memverifikasi perubahan wakil; • Menulis inverse map. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G, inversion memberi bijeksi set koset kiri ke kanan karena (gH)⁻¹=Hg⁻¹ untuk setiap g∈G.
- **Rumus & prosedur:** Periksa bebas wakil dan map invers.
- **Contoh & latihan:** Jelaskan mengapa jumlah kedua jenis koset sama meski himpunannya berbeda.
- **Batas & asumsi:** Tidak mengklaim pasangan koset yang bersesuaian identik sebagai subset; H tidak perlu normal.
- **Keterkaitan:** Alat: B12-04D dan B12-14E. Menyiapkan pemakaian indeks tanpa pilihan sisi; quotient group tetap Buku 14.

</details>

<details>
<summary><strong>C. Rantai finite K≤H≤G</strong></summary>

**Catatan:** Rumus memerlukan arah rantai yang benar.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan [G:K]=[G:H][H:K] pada rantai finite dan menghitung indeks4,3,12 pada contoh Z24.
- **Poin bahasan:** • Mempartisi coset H lebih lanjut; • Mengalikan banyak kelas; • Memeriksa arah rantai. Rujukan: R03-S02.
- **Definisi & notasi:** Jika K≤H≤G dan indeks yang dipakai finite, setiap koset H terurai menjadi [H:K] koset K; akibatnya indeks berlipat.
- **Rumus & prosedur:** Partisi tiap koset H menjadi translasi koset K.
- **Contoh & latihan:** G=Z24,H=⟨4⟩,K=⟨12⟩ memberi indeks 4,3,12.
- **Batas & asumsi:** Rantai containment wajib; contoh G finite Z24,H=⟨4⟩,K=⟨12⟩.
- **Keterkaitan:** Alat: B12-15B–D dan B12-16A. Menyiapkan perbandingan ukuran B12-16E dan quotient bertingkat Buku 14.

</details>

<details>
<summary><strong>D. Indeks tak hingga</strong></summary>

**Catatan:** Jangan membagi simbol tak hingga secara informal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan [Z:{0}] infinite melalui koset singleton sambil membedakannya dari [Z:2Z]=2.
- **Poin bahasan:** • Menyusun kelas singleton; • Membuktikan banyak kelas tak terbatas; • Menolak rasio infinity informal. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk subgroup {0} dalam Z aditif, g+{0}={g} bagi semua g∈Z; untuk 2Z hanya ada kelas genap dan ganjil.
- **Rumus & prosedur:** Daftar kelas singleton untuk menunjukkan ketakhinggaan.
- **Contoh & latihan:** Bandingkan [Z:2Z]=2 dan [Z:{0}].
- **Batas & asumsi:** Z infinite; simbol ∞ tidak dibagi atau dibatalkan seperti integer pada rumus Lagrange.
- **Keterkaitan:** Alat: B12-05F, B12-14A dan B12-16A. Menyiapkan batas finite B12-17A; bukan teori kardinal infinite.

</details>

<details>
<summary><strong>E. Rekonstruksi ukuran dari indeks</strong></summary>

**Catatan:** Data ukuran baru sah jika subgrup memang ada.

**Brief:**
- **Tujuan:** Pembaca mampu menyimpulkan card(G)=30 dari subgroup finite berukuran6 dan lima koset, dengan menyebut dua alasan penghitungan.
- **Poin bahasan:** • Memastikan kelas disjoint; • Memakai bijeksi ukuran; • Mengalikan banyak kelas dengan ukuran kelas. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk H≤G dengan H finite dan [G:H] finite, card(G)=[G:H]card(H).
- **Rumus & prosedur:** Tetapkan finiteness lalu hitung besaran yang hilang.
- **Contoh & latihan:** Jika card(H)=6 dan indeks 5, card(G)=30.
- **Batas & asumsi:** Keberadaan H dan data indeks diasumsikan sah; tidak membangun grup hanya dari dua angka.
- **Keterkaitan:** Alat: B12-15B–D dan B12-16A. Menyiapkan theorem B12-17A; klasifikasi grup orde30 Buku 16.

</details>

</details>

<details>
<summary><strong>Bab 17: Teorema Lagrange dan akibat langsung</strong></summary>

**Catatan:** Teorema menghitung partisi, bukan menjamin semua ukuran subgrup tersedia.

<details>
<summary><strong>A. Bukti Lagrange</strong></summary>

**Catatan:** Kesimpulan pembagian bergantung kedua lemma koset.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Lagrange dengan menyatukan partisi koset dan bijeksi ukuran, sehingga card(H) membagi card(G).
- **Poin bahasan:** • Menggunakan union disjoint; • Membuktikan ukuran kelas seragam; • Menurunkan divisibility integer. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk G grup finite dan H≤G, card(G)=[G:H]card(H); karena indeks integer positif, card(H) membagi card(G).
- **Rumus & prosedur:** Gabungkan koset disjoint dan bijeksi ukuran dari bab terdahulu.
- **Contoh & latihan:** Tulis alasan card(H) membagi card(G) tanpa menghitung tiap unsur.
- **Batas & asumsi:** G finite dan H nonempty subgroup; normalitas tidak diperlukan.
- **Keterkaitan:** Alat: B12-15A–D dan B12-16A. Menyiapkan B12-17B–D; converse umum tidak termasuk theorem dan diuji B12-17E.

</details>

<details>
<summary><strong>B. Orde unsur membagi orde grup</strong></summary>

**Catatan:** Arah implikasi pembagian tidak boleh dibalik.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan Lagrange pada ⟨a⟩ dan menolak kemungkinan unsur orde4 dalam grup orde15.
- **Poin bahasan:** • Memverifikasi subgroup pangkat; • Menghitung ukurannya dari periode; • Memakai divisibility. Rujukan: R03-S02.
- **Definisi & notasi:** Jika G finite dan a∈G, maka ord(a)=card(⟨a⟩) dan ord(a) membagi card(G); ⟨a⟩={a^k:k∈Z}.
- **Rumus & prosedur:** Buktikan pangkat membentuk subgrup lalu hitung kardinalitasnya.
- **Contoh & latihan:** Grup orde 15 tidak mempunyai unsur orde 4.
- **Batas & asumsi:** Harus memakai periode minimum; tidak mengasumsikan setiap pembagi ukuran G terwujud sebagai orde unsur.
- **Keterkaitan:** Alat: B12-08C–D, B12-13E dan B12-17A. Menyiapkan B12-17C serta rumus gcd pada Buku 13.

</details>

<details>
<summary><strong>C. Pangkat universal grup hingga</strong></summary>

**Catatan:** Pangkat ini tidak selalu orde terkecil.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan a^card(G)=e bagi setiap a dalam grup finite tanpa menganggap card(G) sebagai orde minimum.
- **Poin bahasan:** • Memilih orde d unsur; • Memakai card(G)=kd; • Menyederhanakan pangkat bertingkat. Rujukan: R03-S02.
- **Definisi & notasi:** Untuk G finite dan semua a∈G, a^card(G)=e karena ord(a) membagi card(G).
- **Rumus & prosedur:** Gunakan ord(a) membagi card(G).
- **Contoh & latihan:** Pada grup orde 8, setiap a memenuhi a⁸=e.
- **Batas & asumsi:** Tidak berlaku sebagai pernyataan eksponen integer ketika G infinite; pangkat tersebut dapat jauh lebih besar daripada ord(a).
- **Keterkaitan:** Alat: B12-07D, B12-08C dan B12-17B. Menyiapkan batas eksponen pada Buku 16; tidak membuktikan theorem aritmetika Fermat di sini.

</details>

<details>
<summary><strong>D. Grup berorde prima</strong></summary>

**Catatan:** Argumen tidak mengklasifikasi grup orde komposit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap unsur nonidentitas pada grup orde prima p membangkitkan seluruh grup.
- **Poin bahasan:** • Membatasi orde oleh pembagi p; • Menolak orde1; • Mencocokkan ukuran subgroup dan induk. Rujukan: R03-S02.
- **Definisi & notasi:** Jika card(G)=p prima dan a∈G\{e}, maka ord(a)=p dan ⟨a⟩=G.
- **Rumus & prosedur:** Lagrange membatasi orde a menjadi 1 atau p.
- **Contoh & latihan:** Jelaskan mengapa grup orde 7 dibangkitkan unsur nonidentitas mana pun.
- **Batas & asumsi:** p prime dan G finite; hasil tidak diperluas ke orde composite atau dipakai sebagai converse Lagrange umum.
- **Keterkaitan:** Alat: B12-05E, B12-08A dan B12-17B. Menyiapkan cyclic groups Buku 13; klasifikasi simple abelian Buku 16.

</details>

<details>
<summary><strong>E. Syarat perlu bukan cukup</strong></summary>

**Catatan:** Tidak mengganti celah logis dengan contoh grup siklik.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan kesimpulan divisibility dari klaim existence subgroup dan mengenali A4 sebagai kandidat penguji converse.
- **Poin bahasan:** • Menuliskan arah theorem; • Merumuskan converse yang tidak dijamin; • Menetapkan tugas lanjutan pada A4. Rujukan: R03-S02.
- **Definisi & notasi:** Lagrange memberi implikasi H≤G finite ⇒ card(H) membagi card(G); converse akan menuntut subgroup untuk setiap pembagi.
- **Rumus & prosedur:** Pisahkan pernyataan, kebalikan dan data yang belum cukup.
- **Contoh & latihan:** Orde6 membagi12, tetapi pada A4 tidak ada subgroup orde6; pembuktiannya ditempatkan B16-16A setelah normalitas dan peta quotient tersedia.
- **Batas & asumsi:** Belum menggunakan permutasi/normalitas yang belum dipelajari; proof A4 tanpa subgroup orde6 ditempatkan B16-16A.
- **Keterkaitan:** Alat: B12-17A Rumus &amp; prosedur. Menyiapkan Cauchy B16-10A sebagai hasil existence berbeda, bukan pembuktian ulang batas Lagrange.

</details>

</details>

<details>
<summary><strong>Bab 18: Penyelesaian masalah struktur dasar</strong></summary>

**Catatan:** Evaluasi akhir meminta sertifikat alasan, bukan hanya jawaban numerik.

<details>
<summary><strong>A. Mendeteksi invers yang salah urutan</strong></summary>

**Catatan:** Menemukan baris salah lebih informatif daripada menyatakan salah.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan baris pertukaran faktor tidak sah pada invers a⁻¹b⁻¹ dan memverifikasi perbaikan b⁻¹a⁻¹.
- **Poin bahasan:** • Mengalikan kandidat salah; • Menandai pertukaran tersembunyi; • Menguji kandidat urutan balik. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Untuk grup umum dan semua a,b∈G, kandidat invers harus memenuhi dua produk identitas; rumus sah ialah (ab)⁻¹=b⁻¹a⁻¹.
- **Rumus & prosedur:** Kalikan kandidat a⁻¹b⁻¹ dengan ab dan tunjukkan langkah tidak sah.
- **Contoh & latihan:** Bandingkan dengan kandidat b⁻¹a⁻¹ pada matriks shear.
- **Batas & asumsi:** Gunakan pasangan noncommute agar tandingan bermakna; jangan memilih hanya angka rasional perkalian yang commute.
- **Keterkaitan:** Alat: B12-02B, B12-04D dan B12-11D. Menyiapkan kecermatan urutan komposisi Buku 13; bukan pengulangan bukti inverse sebagai tujuan baru.

</details>

<details>
<summary><strong>B. Menyaring data subgrup</strong></summary>

**Catatan:** Tidak mungkin berbeda dari belum terbukti ada.

**Brief:**
- **Tujuan:** Pembaca mampu menolak data subgroup orde4 pada grup orde18 sebelum mencoba mencari generator.
- **Poin bahasan:** • Memastikan data subgroup dan finite; • Menguji pembagian integer; • Memisahkan mustahil dari belum ditemukan. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Jika G finite dan H≤G, card(H) harus pembagi card(G); 4 tidak membagi18.
- **Rumus & prosedur:** Gunakan Lagrange sebelum mencari generator.
- **Contoh & latihan:** Jika card(G)=18, klaim card(H)=4 mustahil.
- **Batas & asumsi:** Kriteria ini perlu, bukan cukup; subgroup ukuran pembagi tidak otomatis ada.
- **Keterkaitan:** Alat: B12-17A dan B12-17E. Menyiapkan penyaringan Sylow Buku 16 tanpa memakainya lebih awal.

</details>

<details>
<summary><strong>C. Sertifikat subgrup dari selisih</strong></summary>

**Catatan:** Satu unsur hilang dapat merusak closure.

**Brief:**
- **Tujuan:** Pembaca mampu memberikan sertifikat lengkap {0,3,6,9}≤Z12 dan saksi gagalnya {0,3,6}.
- **Poin bahasan:** • Menyatakan nonempty; • Menguji semua bentuk selisih; • Menemukan satu hasil yang hilang. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Untuk H={3k mod12:k∈Z}, x−y tetap kelipatan3 modulo12 bagi semua x,y∈H.
- **Rumus & prosedur:** Nyatakan tak kosong dan seluruh selisih kembali ke H.
- **Contoh & latihan:** Bandingkan dengan {0,3,6} yang gagal untuk 0−3.
- **Batas & asumsi:** Induk Z12 aditif; saksi0−3=9 menggugurkan kandidat yang tidak memuat9.
- **Keterkaitan:** Alat: B12-09C dan B12-12B. Menyiapkan pemeriksaan kernel Buku 14; bukan klasifikasi seluruh subgroup Z12.

</details>

<details>
<summary><strong>D. Gabungan subgrup bersyarat</strong></summary>

**Catatan:** Argumen kontradiksi menjelaskan kegagalan gabungan umum.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan H∪K subgroup iff salah satu terkandung pada yang lain dengan kontradiksi memakai unsur silang.
- **Poin bahasan:** • Memilih h∈H\K dan k∈K\H; • Menguji produk hk; • Membuktikan dua arah criterion. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Untuk H,K≤G, H∪K≤G ekuivalen H⊆K atau K⊆H; jika hk ada dalam H atau K maka salah satu pilihan unsur dipatahkan.
- **Rumus & prosedur:** Ambil h di luar K dan k di luar H; uji hk.
- **Contoh & latihan:** Terapkan pada 2Z dan 3Z.
- **Batas & asumsi:** Induk sama dan kedua set sudah subgroup; tidak menyimpulkan aturan untuk union arbitrary sets.
- **Keterkaitan:** Alat: B12-12B dan B12-13C. Menyiapkan pemisahan union dari pembangkitan Buku 13 dan lattice subgroups Buku 33.

</details>

<details>
<summary><strong>E. Rangkai aksioma sampai indeks</strong></summary>

**Catatan:** Urutan pembuktian mencegah penggunaan kesimpulan sebagai asumsi.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan rangkaian alasan operasi→subgroup→koset→indeks pada H={0,4,8} tanpa memakai kesimpulan sebagai asumsi.
- **Poin bahasan:** • Memeriksa gerbang struktur; • Menuliskan bijeksi dan partisi; • Menilai konsistensi hasil indeks. Rujukan: R03-S01, R03-S02.
- **Definisi & notasi:** Pada G=Z12 aditif dan H={0,4,8}, indeks4 diperoleh dari empat kelas masing-masing berukuran3, bukan dari tebakan generator.
- **Rumus & prosedur:** Periksa tiap gerbang sebelum memakai rumus ukuran.
- **Contoh & latihan:** Susun bukti H={0,4,8}≤Z12 dan indeksnya 4 dari operasi awal.
- **Batas & asumsi:** Seluruh alasan memakai fondasi yang sudah dibuktikan; tidak menggunakan normalitas, homomorfisme, aksi atau Sylow sebagai jalan pintas.
- **Keterkaitan:** Alat: B12-12B, B12-15B–D dan B12-17A. Menyiapkan pemakaian siklik Buku 13; prosedur ini evaluasi sertifikat, bukan theorem baru.

</details>

</details>
