# Bilangan Kompleks: Bentuk Polar, De Moivre, dan Akar Persatuan

## Daftar Bab Buku 10

<details>
<summary><strong>Bab 1: Struktur dan aritmetika kompleks</strong></summary>

**Catatan:** Mengawali dari pasangan real dan operasi, bukan menganggap simbol i sebagai aturan tanpa objek.

<details>
<summary><strong>A. Pasangan real dan satuan imajiner</strong></summary>

**Catatan:** Dua komponen harus dibandingkan serentak saat menyamakan bilangan.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan kompleks melalui dua komponen real.
- **Poin bahasan:** pasangan; kesamaan; i².
- **Definisi & notasi:** (a,b)(c,d)=(ac−bd,ad+bc), i=(0,1).
- **Rumus & prosedur:** turunkan i² dan identitas perkalian dari pasangan.
- **Contoh & latihan:** (0,1)²=(−1,0).
- **Batas & asumsi:** Tidak membangun konstruksi medan umum.
- **Keterkaitan:** Menyiapkan bagian real/imajiner dan konjugasi Bab 2.

</details>

<details>
<summary><strong>B. Bagian real dan imajiner</strong></summary>

**Catatan:** Istilah imajiner tidak berarti koefisiennya bukan real.

**Brief:**
- **Tujuan:** Pembaca mampu membaca koefisien tanpa menyertakan i dalam Im.
- **Poin bahasan:** Re; Im; kesamaan.
- **Definisi & notasi:** Re(a+bi)=a, Im(a+bi)=b.
- **Rumus & prosedur:** uraikan bentuk baku → cocokkan komponen.
- **Contoh & latihan:** Im(3−4i)=−4, bukan −4i.
- **Batas & asumsi:** a,b real.
- **Keterkaitan:** Dipakai memisahkan persamaan pada Bab 3A.

</details>

<details>
<summary><strong>C. Penjumlahan dan pengurangan</strong></summary>

**Catatan:** Pemeriksaan lewat pengurangan mendeteksi salah tanda sebelum operasi lebih panjang.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung operasi aditif per komponen.
- **Poin bahasan:** lawan; nol; bentuk baku.
- **Definisi & notasi:** (a+bi)+(c+di)=(a+c)+(b+d)i.
- **Rumus & prosedur:** kelompokkan bagian real dan imajiner → periksa operasi balik.
- **Contoh & latihan:** (3+4i)+(7−i)=10+3i.
- **Batas & asumsi:** Operasi standar pada ℂ.
- **Keterkaitan:** Distributivitas dipakai dalam perkalian Bab 1D.

</details>

<details>
<summary><strong>D. Perkalian dan siklus pangkat i</strong></summary>

**Catatan:** Siklus pangkat berlaku pada i, bukan pola sembarang bilangan kompleks.

**Brief:**
- **Tujuan:** Pembaca mampu mereduksi ekspresi dengan i²=−1.
- **Poin bahasan:** distributif; siklus empat; sisa pangkat.
- **Definisi & notasi:** i^(4k+r)=i^r untuk pangkat nonnegatif.
- **Rumus & prosedur:** kembangkan → ganti i² → gabungkan → cek sisa modulo empat.
- **Contoh & latihan:** (2+i)(3−2i)=8−i; i^23=−i.
- **Batas & asumsi:** Pangkat negatif baru setelah invers didefinisikan.
- **Keterkaitan:** Menjadi bekal de Moivre Bab 5.

</details>

<details>
<summary><strong>E. Pembagian melalui pasangan konjugat</strong></summary>

**Catatan:** Penyebut nol tidak menjadi sah hanya karena pembilang juga nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung hasil bagi dan memeriksa perkalian balik.
- **Poin bahasan:** penyebut; conjugate; bentuk rasional.
- **Definisi & notasi:** z/w=z conj(w)/|w|².
- **Rumus & prosedur:** kalikan konjugat penyebut → sederhanakan → kalikan kembali.
- **Contoh & latihan:** (3+4i)/(1+2i)=11/5−2i/5.
- **Batas & asumsi:** w≠0; modulus kuadrat dibuktikan Bab 2.
- **Keterkaitan:** Identitas z conj(z) dibangun pada Bab 2B.

</details>

</details>

<details>
<summary><strong>Bab 2: Konjugasi, modulus, dan estimasi</strong></summary>

**Catatan:** Menyatukan identitas aljabar dengan batas ukuran yang akan diperlukan dalam limit kompleks.

<details>
<summary><strong>A. Hukum konjugasi</strong></summary>

**Catatan:** Mengonjugasi tidak membalik urutan perkalian skalar kompleks.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan konjugasi memelihara tambah dan kali.
- **Poin bahasan:** involusi; tanda i; real.
- **Definisi & notasi:** conj(z+w)=conj(z)+conj(w), conj(zw)=conj(z)conj(w).
- **Rumus & prosedur:** perluas komponen → cocokkan dua sisi → gunakan involusi.
- **Contoh & latihan:** conj((2+i)(3−2i))=8+i.
- **Batas & asumsi:** Konjugasi real-linear tetapi bukan kompleks-linear.
- **Keterkaitan:** Hubungkan pembedaan medan Buku 09 dengan eigen real Buku 11.

</details>

<details>
<summary><strong>B. Modulus dan kuadrat modulus</strong></summary>

**Catatan:** Salah akar pada modulus mengubah semua radius akar kompleks berikutnya.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan panjang dari jumlah kuadrat.
- **Poin bahasan:** nonnegatif; nol; konjugat.
- **Definisi & notasi:** |x+iy|=√(x²+y²), z conj(z)=|z|².
- **Rumus & prosedur:** hitung kuadrat → ambil akar nonnegatif → cek nol.
- **Contoh & latihan:** |3+4i|=5 dan |0|=0.
- **Batas & asumsi:** Modulus selalu nonnegatif, positif hanya untuk z≠0.
- **Keterkaitan:** Radius polar Bab 4A memakai nilai ini.

</details>

<details>
<summary><strong>C. Modulus hasil kali dan invers</strong></summary>

**Catatan:** Argumen melalui kuadrat menghindari dugaan berdasarkan satu gambar.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan aturan ukuran perkalian.
- **Poin bahasan:** kuadrat modulus; pembagian; invers.
- **Definisi & notasi:** |zw|=|z||w|; |1/z|=1/|z|.
- **Rumus & prosedur:** gunakan konjugasi produk → ambil akar nonnegatif.
- **Contoh & latihan:** |(1+i)(1−i)|=2=√2·√2.
- **Batas & asumsi:** Rumus invers memerlukan z≠0.
- **Keterkaitan:** Menguji modulus hasil akar Bab 6B.

</details>

<details>
<summary><strong>D. Ketaksamaan segitiga kompleks</strong></summary>

**Catatan:** Tanda sama dengan tidak hanya muncul pada bilangan positif real.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan batas |z+w|≤|z|+|w|.
- **Poin bahasan:** Re; batas komponen; kesamaan.
- **Definisi & notasi:** |z+w|²=|z|²+2Re(z conj(w))+|w|².
- **Rumus & prosedur:** batasi Re(z conj(w))≤|z||w| → bandingkan kuadrat.
- **Contoh & latihan:** |1+i|≤|1|+|i|, yaitu √2≤2.
- **Batas & asumsi:** Kesamaan jika salah satu nol atau dua bilangan searah dengan faktor real nonnegatif.
- **Keterkaitan:** Dipakai dalam estimasi limit Bab 11C.

</details>

<details>
<summary><strong>E. Ketaksamaan segitiga terbalik</strong></summary>

**Catatan:** Hasil ini memberi kontinuitas modulus tanpa menganggap modulus holomorf.

**Brief:**
- **Tujuan:** Pembaca mampu menaksir perubahan modulus.
- **Poin bahasan:** dua penerapan segitiga; selisih ukuran.
- **Definisi & notasi:** ||z|−|w||≤|z−w|.
- **Rumus & prosedur:** tulis z=(z−w)+w → tukar z,w → gabungkan.
- **Contoh & latihan:** ||3+4i|−|3||=2≤4.
- **Batas & asumsi:** Kedua ruas real nonnegatif.
- **Keterkaitan:** Pembedaan kontinu dan holomorf muncul pada Bab 12E.

</details>

<details>
<summary><strong>F. Matriks perkalian oleh kompleks</strong></summary>

**Catatan:** Bentuk khusus matriks penting lagi ketika Jacobian memenuhi CR.

**Brief:**
- **Tujuan:** Pembaca mampu membangun representasi aljabar melalui matriks real.
- **Poin bahasan:** kolom; rotasi-skala; determinan.
- **Definisi & notasi:** a+bi ↦ [a,−b;b,a].
- **Rumus & prosedur:** cocokkan produk dua matriks dengan produk kompleks.
- **Contoh & latihan:** 2+i ↦ [2,−1;1,2], determinan 5.
- **Batas & asumsi:** Representasi ini real 2×2; bukan diagonalisasi kompleks.
- **Keterkaitan:** Hubungkan Buku 08 dan Bab 13E; eigen struktur ditunda ke Buku 11.

</details>

</details>

<details>
<summary><strong>Bab 3: Persamaan dan polinomial atas kompleks</strong></summary>

**Catatan:** Menyelesaikan kendala koefisien dengan tetap membedakan operasi kompleks dan real-linear.

<details>
<summary><strong>A. Kesamaan kompleks sebagai dua persamaan</strong></summary>

**Catatan:** Menyamakan modulus saja menghilangkan informasi fase.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan variabel real dengan mencocokkan komponen.
- **Poin bahasan:** koefisien; dua kendala; substitusi.
- **Definisi & notasi:** a+bi=c+di iff a=c,b=d.
- **Rumus & prosedur:** uraikan → cocokkan → selesaikan sistem real.
- **Contoh & latihan:** (x+iy)+(2−i)=5+3i memberi x=3,y=4.
- **Batas & asumsi:** x,y diasumsikan real.
- **Keterkaitan:** Menyiapkan persamaan dengan konjugat Bab 3B.

</details>

<details>
<summary><strong>B. Persamaan yang melibatkan konjugat</strong></summary>

**Catatan:** Jawaban boleh berupa keluarga, bukan selalu satu bilangan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan solusi atau ketidakcukupan kendala real-linear.
- **Poin bahasan:** z=x+iy; conj(z); konsistensi.
- **Definisi & notasi:** z+conj(z)=2x.
- **Rumus & prosedur:** substitusi komponen → pisahkan syarat → tulis seluruh keluarga.
- **Contoh & latihan:** z+conj(z)=4 memberi z=2+it,t∈ℝ.
- **Batas & asumsi:** Peta melibatkan konjugat tidak diasumsikan ℂ-linear.
- **Keterkaitan:** Kontinuitas konjugasi dibahas Bab 11D dan kegagalan turunannya Bab 12B.

</details>

<details>
<summary><strong>C. Akar kuadrat melalui komponen</strong></summary>

**Catatan:** Dua tanda komponen tidak boleh dipilih independen karena hasil kali uv terikat.

**Brief:**
- **Tujuan:** Pembaca mampu mencari dua akar tanpa menyalahgunakan akar real.
- **Poin bahasan:** u²−v²; 2uv; pemeriksaan.
- **Definisi & notasi:** (u+iv)²=(u²−v²)+2uvi.
- **Rumus & prosedur:** cocokkan komponen → tentukan tanda → substitusikan.
- **Contoh & latihan:** akar 3+4i adalah ±(2+i).
- **Batas & asumsi:** Nilai utama akar berbeda dari himpunan semua akar.
- **Keterkaitan:** Cara polar seluruh akar ada pada Bab 6A.

</details>

<details>
<summary><strong>D. Persamaan kuadrat dan multiplisitas</strong></summary>

**Catatan:** Banyak akar berbeda tidak identik dengan jumlah menurut multiplisitas.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan rumus kuadrat dengan diskriminan kompleks.
- **Poin bahasan:** akar; faktorisasi; pengulangan.
- **Definisi & notasi:** az²+bz+c=0, a≠0.
- **Rumus & prosedur:** hitung diskriminan → dua akar kuadrat → faktorkan kembali.
- **Contoh & latihan:** z²+z+1 memiliki akar (−1±i√3)/2.
- **Batas & asumsi:** Derajat dua menghitung dua akar dengan multiplisitas; akar kembar hanya satu nilai berbeda.
- **Keterkaitan:** Dipakai untuk akar persatuan Bab 7A dan karakteristik Buku 11.

</details>

<details>
<summary><strong>E. Konjugasi akar dan teorema dasar aljabar</strong></summary>

**Catatan:** Pasangan konjugat bergantung pada koefisien real, bukan semua polinomial kompleks.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan faktorisasi kompleks dengan hipotesis yang tepat.
- **Poin bahasan:** koefisien real; pasangan konjugat; derajat.
- **Definisi & notasi:** p real memberi p(conj(z))=conj(p(z)); polinomial derajat n≥1 memiliki n akar di ℂ dengan multiplisitas.
- **Rumus & prosedur:** buktikan pasangan konjugat → gunakan pernyataan teorema untuk faktorisasi.
- **Contoh & latihan:** z²+1=(z−i)(z+i).
- **Batas & asumsi:** Teorema dasar aljabar dinyatakan, bukan dibuktikan hanya dari contoh; bukti analitik bukan kewajiban bab ini.
- **Keterkaitan:** Landasan perbedaan medan eigen di Buku 11.

</details>

</details>

<details>
<summary><strong>Bab 4: Bentuk polar dan eksponensial</strong></summary>

**Catatan:** Memisahkan modulus tunggal dari argumen berulang serta memilih konvensi nilai utama secara terbuka.

<details>
<summary><strong>A. Radius dan fase untuk bilangan tak nol</strong></summary>

**Catatan:** Rasio y/x tidak membedakan dua kuadran berlawanan.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah bentuk baku ke polar dengan kuadran benar.
- **Poin bahasan:** r; θ; atan2; z=0.
- **Definisi & notasi:** z=r(cos θ+i sin θ), r&gt;0.
- **Rumus & prosedur:** hitung r → tentukan kuadran → verifikasi x,y.
- **Contoh & latihan:** −1+i=√2(cos 3π/4+i sin 3π/4).
- **Batas & asumsi:** Argumen nol tidak didefinisikan; bukan menetapkannya nol.
- **Keterkaitan:** Penjumlahan fase dipakai Bab 4D.

</details>

<details>
<summary><strong>B. Argumen banyak nilai dan Arg utama</strong></summary>

**Catatan:** Interval termasuk satu ujung saja agar tidak memberi dua nilai utama.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan arg z dari pilihan satu wakil.
- **Poin bahasan:** kelas modulo 2π; interval setengah terbuka.
- **Definisi & notasi:** arg z={θ+2πk:k∈ℤ}; Arg z∈(−π,π].
- **Rumus & prosedur:** temukan satu fase → daftar keluarga → pilih wakil interval.
- **Contoh & latihan:** Arg(−1)=π, tetapi −π juga argumen −1.
- **Batas & asumsi:** Pilihan nilai utama ini belum cabang holomorf Log pada cut.
- **Keterkaitan:** Diskontinuitas pada cut dibahas Bab 9B.

</details>

<details>
<summary><strong>C. Euler sebagai pengkodean trigonometri</strong></summary>

**Catatan:** Pembuktian melalui tambah sudut cukup pada jalur aljabar tanpa deret tak hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan exp(iθ)=cos θ+i sin θ secara konsisten.
- **Poin bahasan:** unit circle; tambah sudut; modulus.
- **Definisi & notasi:** e^(ia)e^(ib)=e^(i(a+b)).
- **Rumus & prosedur:** ambil Euler sebagai definisi fase → buktikan produk dari identitas trig.
- **Contoh & latihan:** e^(iπ/2)=i dan e^(iπ)=−1.
- **Batas & asumsi:** Tidak menyamakan e^z dengan cos z+i sin z; yang benar e^(iz).
- **Keterkaitan:** Perluasan e^z pada Bab 8A memakai bentuk ini.

</details>

<details>
<summary><strong>D. Perkalian dan pembagian polar</strong></summary>

**Catatan:** Bentuk polar memudahkan produk, bukan otomatis penjumlahan kompleks.

**Brief:**
- **Tujuan:** Pembaca mampu memilih bentuk yang menyederhanakan produk fase.
- **Poin bahasan:** modulus multiply; fase add/subtract.
- **Definisi & notasi:** (r₁e^(iθ₁))(r₂e^(iθ₂))=r₁r₂e^(i(θ₁+θ₂)).
- **Rumus & prosedur:** ubah ke polar → operasikan → reduksi fase bila perlu.
- **Contoh & latihan:** (1+i)(1−i)=2e^0=2.
- **Batas & asumsi:** Pembagian memerlukan pembagi tak nol.
- **Keterkaitan:** Menjadi prosedur pangkat Bab 5A.

</details>

<details>
<summary><strong>E. Arg utama produk yang tidak aditif</strong></summary>

**Catatan:** Menulis kesetaraan modulo berbeda dari menyatakan kesetaraan bilangan real biasa.

**Brief:**
- **Tujuan:** Pembaca mampu memberi penyangkal terhadap penjumlahan Arg tanpa reduksi.
- **Poin bahasan:** wrap; interval utama; 2π.
- **Definisi & notasi:** Arg(zw) kongruen Arg z+Arg w modulo 2π.
- **Rumus & prosedur:** jumlah fase → sesuaikan interval → cek bentuk baku.
- **Contoh & latihan:** z=w=e^(3πi/4): Arg(zw)=−π/2, bukan 3π/2.
- **Batas & asumsi:** z,w≠0.
- **Keterkaitan:** Jebakan identitas Log dijelaskan pada Bab 9E.

</details>

</details>

<details>
<summary><strong>Bab 5: Pangkat bulat dan de Moivre</strong></summary>

**Catatan:** Menggunakan fase untuk pangkat sekaligus menjaga domain ketika eksponen menjadi negatif.

<details>
<summary><strong>A. Pangkat bulat positif dalam polar</strong></summary>

**Catatan:** Fase tidak perlu direduksi di setiap langkah asal hasil akhir konsisten.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung z^n tanpa perluasan binomial panjang.
- **Poin bahasan:** radius pangkat; fase kelipatan; n positif.
- **Definisi & notasi:** (re^(iθ))^n=r^n e^(inθ).
- **Rumus & prosedur:** naikkan radius → kalikan fase → rekonstruksi.
- **Contoh & latihan:** (1+i)^6=−8i.
- **Batas & asumsi:** n bulat positif; z=0 dapat ditangani langsung.
- **Keterkaitan:** Formula seluruh akar pada Bab 6 membalik prosedur ini.

</details>

<details>
<summary><strong>B. De Moivre dan bukti induksi</strong></summary>

**Catatan:** Jalur induksi memberi bukti alternatif yang tidak bergantung definisi eksponensial.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan identitas trig untuk pangkat bulat.
- **Poin bahasan:** cos; sin; tambah sudut.
- **Definisi & notasi:** (cos θ+i sin θ)^n=cos nθ+i sin nθ.
- **Rumus & prosedur:** buktikan n=1 → kalikan satu faktor → gunakan tambah sudut.
- **Contoh & latihan:** (cos π/3+i sin π/3)^3=−1.
- **Batas & asumsi:** Bukan aturan memilih satu akar untuk eksponen pecahan.
- **Keterkaitan:** Dipakai pada filter fase Bab 7D.

</details>

<details>
<summary><strong>C. Pangkat nol dan negatif</strong></summary>

**Catatan:** Konvensi pangkat nol tidak boleh diam-diam dipakai pada basis nol.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas pangkat dengan invers yang sah.
- **Poin bahasan:** identitas; inverse; modulus reciprocal.
- **Definisi & notasi:** z^0=1, z^(−n)=1/z^n.
- **Rumus & prosedur:** pisahkan nol → ambil invers → gunakan fase negatif.
- **Contoh & latihan:** (2i)^−2=−1/4.
- **Batas & asumsi:** z≠0; 0^0 tidak ditetapkan dalam pembahasan ini.
- **Keterkaitan:** Aturan cabang pangkat nonbulat dibedakan Bab 10A.

</details>

<details>
<summary><strong>D. Ekspansi trig dari bagian real dan imajiner</strong></summary>

**Catatan:** Memisahkan dua komponen sesudah ekspansi mengurangi risiko kehilangan tanda i².

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan rumus sudut rangkap dari pangkat.
- **Poin bahasan:** binomial; cocok komponen; real θ.
- **Definisi & notasi:** cos 3θ=4cos³θ−3cos θ.
- **Rumus & prosedur:** perluas (cos θ+i sin θ)³ → cocokkan Re/Im → sederhanakan.
- **Contoh & latihan:** θ=π/3 memberi cos π=−1.
- **Batas & asumsi:** Identitas trig adalah aplikasi aljabar, bukan pembangunan ulang cabang Trigonometri.
- **Keterkaitan:** Memakai operasi Bab 1D dan de Moivre Bab 5B.

</details>

<details>
<summary><strong>E. Jumlah geometri kompleks berhingga</strong></summary>

**Catatan:** Kondisi konvergensi baru muncul pada seri tak hingga, bukan pada rumus ini.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan identitas jumlah tanpa asumsi konvergensi.
- **Poin bahasan:** rasio q; pembatalan; q=1.
- **Definisi & notasi:** Σ(k=0..n−1)q^k=(1−q^n)/(1−q) bila q≠1.
- **Rumus & prosedur:** kalikan oleh 1−q → teleskop → pisahkan q=1.
- **Contoh & latihan:** 1+i+i²+i³=0.
- **Batas & asumsi:** n positif; |q|&lt;1 tidak diperlukan untuk jumlah berhingga.
- **Keterkaitan:** Menjadi bukti filter akar persatuan Bab 7D.

</details>

</details>

<details>
<summary><strong>Bab 6: Seluruh akar kompleks dan pemeriksaan</strong></summary>

**Catatan:** Menghasilkan himpunan lengkap akar, menghindari duplikat indeks dan salah radius.

<details>
<summary><strong>A. Rumus akar ke-n dari fase</strong></summary>

**Catatan:** Membagi fase tanpa menambahkan 2πk hanya memberi satu kandidat.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan semua solusi z^n=w≠0.
- **Poin bahasan:** radius; kelipatan 2π; indeks.
- **Definisi & notasi:** z_k=R^(1/n)e^(i(φ+2πk)/n).
- **Rumus & prosedur:** cocokkan modulus dan fase → ambil k=0,…,n−1 → cek pangkat.
- **Contoh & latihan:** z⁴=−16 memberi 2e^(i(π/4+kπ/2)).
- **Batas & asumsi:** n bulat positif dan w≠0.
- **Keterkaitan:** Memakai Bab 4D dan Bab 5A.

</details>

<details>
<summary><strong>B. Jumlah akar berbeda dan kasus nol</strong></summary>

**Catatan:** Klaim n akar berbeda harus selalu memisahkan ruas kanan nol.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kelengkapan serta keunikan daftar indeks.
- **Poin bahasan:** kongruensi; n akar; multiplisitas.
- **Definisi & notasi:** z_k=z_l iff k≡l modulo n untuk w≠0.
- **Rumus & prosedur:** bandingkan fase → batasi indeks → tangani w=0 langsung.
- **Contoh & latihan:** z³=0 hanya mempunyai akar berbeda 0 dengan multiplisitas 3.
- **Batas & asumsi:** Tidak memakai argumen untuk nol.
- **Keterkaitan:** Meluruskan hitungan akar polinomial pada Bab 3E.

</details>

<details>
<summary><strong>C. Akar kelima 1+i dan radius yang benar</strong></summary>

**Catatan:** Pangkat pada modulus dan akar luar tidak boleh dilebur tanpa menghitung eksponennya.

**Brief:**
- **Tujuan:** Pembaca mampu menjaga urutan akar modulus sebelum fase.
- **Poin bahasan:** modulus √2; akar kelima; fase π/4.
- **Definisi & notasi:** z_k=2^(1/10)e^(i(π/20+2πk/5)).
- **Rumus & prosedur:** ambil (√2)^(1/5) → bagi fase → substitusi.
- **Contoh & latihan:** kelima akar memenuhi |z_k|^5=√2.
- **Batas & asumsi:** Radius akar adalah (√2)^(1/5)=2^(1/10); jangan memakai 2^(1/5).
- **Keterkaitan:** Memakai modulus Bab 2B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), bab bilangan kompleks dan akar kesatuan; klaim |z_k|^5=√2 diverifikasi pada label Contoh & latihan.

</details>

<details>
<summary><strong>D. Akar kubik real negatif</strong></summary>

**Catatan:** Satu akar real tidak menghilangkan dua akar kompleks lainnya.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan akar real dan pasangan konjugatnya.
- **Poin bahasan:** fase π; tiga indeks; bentuk baku.
- **Definisi & notasi:** z³=−1.
- **Rumus & prosedur:** gunakan φ=π → k=0,1,2 → tulis tiga nilai → faktorkan.
- **Contoh & latihan:** akar −1, (1+i√3)/2, (1−i√3)/2.
- **Batas & asumsi:** Persamaannya kubik, bukan z²=−1 yang muncul salah pada ekstraksi.
- **Keterkaitan:** Hubungkan pasangan konjugat Bab 3E dan orde Bab 7B.

</details>

<details>
<summary><strong>E. Akar utama bukan operasi multiplikatif global</strong></summary>

**Catatan:** Penyangkal sederhana lebih aman daripada mengimpor aturan akar real tanpa domain.

**Brief:**
- **Tujuan:** Pembaca mampu menolak √(zw)=√z√w tanpa syarat cabang.
- **Poin bahasan:** nilai utama; dua solusi; branch.
- **Definisi & notasi:** nilai utama √−1=i, √1=1.
- **Rumus & prosedur:** pilih z=w=−1 → bandingkan dua ruas → sebut syarat yang hilang.
- **Contoh & latihan:** √((-1)(-1))=1 tetapi i·i=−1.
- **Batas & asumsi:** Nilai utama dibedakan dari himpunan seluruh akar.
- **Keterkaitan:** Cabang analitik akar dibahas Bab 10C.

</details>

</details>

<details>
<summary><strong>Bab 7: Akar persatuan dan penyaring fase</strong></summary>

**Catatan:** Mengembangkan keunikan aljabar akar persatuan untuk identitas jumlah dan orde tanpa mengambil algoritme numerik.

<details>
<summary><strong>A. Daftar akar persatuan</strong></summary>

**Catatan:** Simbol ζ_n harus menyertakan n agar orde tidak ambigu.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan z^n−1 terfaktor melalui fase.
- **Poin bahasan:** ζ_n; indeks; akar berbeda.
- **Definisi & notasi:** ζ_n=e^(2πi/n), akar ζ_n^k.
- **Rumus & prosedur:** gunakan rumus akar → buktikan distinct → faktorkan polinomial monik.
- **Contoh & latihan:** z⁴−1=(z−1)(z−i)(z+1)(z+i).
- **Batas & asumsi:** n positif; faktorisasi dalam ℂ.
- **Keterkaitan:** Memakai seluruh akar Bab 6A–B.

</details>

<details>
<summary><strong>B. Orde dan akar primitif</strong></summary>

**Catatan:** Tidak semua akar ke-n memiliki orde tepat n.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kapan ζ_n^k membangkitkan semua akar.
- **Poin bahasan:** gcd; orde; pembagi.
- **Definisi & notasi:** ord(ζ_n^k)=n/gcd(n,k).
- **Rumus & prosedur:** cari r terkecil dengan n membagi kr → turunkan rumus.
- **Contoh & latihan:** ζ_6² berorde 3, sedangkan ζ_6 berorde 6.
- **Batas & asumsi:** Rumus diturunkan lokal dari divisibilitas; bukan teori grup lengkap.
- **Keterkaitan:** Dipakai membedakan siklus fase pada Bab 7C.

</details>

<details>
<summary><strong>C. Perkalian indeks modulo n</strong></summary>

**Catatan:** Siklus hingga dapat dipelajari tanpa memperkenalkan algoritme FFT.

**Brief:**
- **Tujuan:** Pembaca mampu mengoperasikan akar persatuan melalui indeks.
- **Poin bahasan:** penjumlahan indeks; inverse; siklus.
- **Definisi & notasi:** ζ^aζ^b=ζ^(a+b), ζ^−a=ζ^(n−a).
- **Rumus & prosedur:** reduksi indeks modulo n → cocokkan dengan bentuk eksponensial.
- **Contoh & latihan:** untuk n=4, i³i³=i²=−1.
- **Batas & asumsi:** Indeks mewakili bilangan yang sama modulo n, bukan bilangan kompleks yang berbeda.
- **Keterkaitan:** Menghubungkan siklus i Bab 1D dan orde Bab 7B.

</details>

<details>
<summary><strong>D. Filter jumlah fase</strong></summary>

**Catatan:** Kasus rasio satu tidak boleh dibagi oleh 1−q.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Σζ^(mk) bernilai nol atau n.
- **Poin bahasan:** geometri hingga; n membagi m; rasio satu.
- **Definisi & notasi:** Σ(k=0..n−1)ζ^(mk)=n jika n|m, selain itu 0.
- **Rumus & prosedur:** set q=ζ^m → pisahkan q=1 → gunakan q^n=1.
- **Contoh & latihan:** n=4: m=1 memberi 0; m=4 memberi 4.
- **Batas & asumsi:** m bulat; tidak ada konvergensi deret tak hingga.
- **Keterkaitan:** Memakai jumlah geometri Bab 5E.

</details>

<details>
<summary><strong>E. Identitas koefisien melalui akar persatuan</strong></summary>

**Catatan:** Kelas eksponen yang lolos mencakup semua kelipatan n.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan filter untuk memilih kelas pangkat.
- **Poin bahasan:** polinomial; koefisien; penjumlahan evaluasi.
- **Definisi & notasi:** (1/n)Σ(k=0..n−1)p(ζ^k)=Σ(n|j)a_j untuk p(z)=Σa_jz^j.
- **Rumus & prosedur:** tukar dua jumlah berhingga → terapkan filter → tafsirkan.
- **Contoh & latihan:** p(z)=1+2z+3z²+4z³+5z⁴, n=4 memberi rata-rata 6.
- **Batas & asumsi:** Bukan klaim mengambil hanya konstanta bila derajat p≥n.
- **Keterkaitan:** Tugas sintesis aljabar kembali pada Bab 22A.

</details>

</details>

<details>
<summary><strong>Bab 8: Eksponensial dan fungsi elementer kompleks</strong></summary>

**Catatan:** Memperluas rumus real dengan definisi kompleks yang jelas sebelum memilih invers bercabang.

<details>
<summary><strong>A. Definisi eksponensial umum</strong></summary>

**Catatan:** Komponen real eksponen menentukan ukuran, bukan fase.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung e^(x+iy) dari dua bagian.
- **Poin bahasan:** skala e^x; fase y; modulus.
- **Definisi & notasi:** e^(x+iy)=e^x(cos y+i sin y).
- **Rumus & prosedur:** pisahkan x,y → terapkan Euler → baca modulus dan argumen.
- **Contoh & latihan:** e^(ln 2+iπ/2)=2i.
- **Batas & asumsi:** Bekal fungsi eksponensial real dari Calculus, tidak dibangun ulang.
- **Keterkaitan:** Memakai Euler Bab 4C dan menuju log Bab 9A.

</details>

<details>
<summary><strong>B. Periodisitas dan ketidak-injektifan</strong></summary>

**Catatan:** Invers eksponensial membutuhkan pemilihan domain karena prapeta tidak tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan e^z=w dengan seluruh indeks.
- **Poin bahasan:** periode 2πi; tidak ada nol; preimage.
- **Definisi & notasi:** e^z=e^w iff z−w∈2πiℤ.
- **Rumus & prosedur:** samakan modulus → bandingkan fase → tulis keluarga.
- **Contoh & latihan:** e^z=1 memberi z=2πik.
- **Batas & asumsi:** Kesetaraan iff untuk z,w kompleks.
- **Keterkaitan:** Menjelaskan banyak nilai log pada Bab 9A.

</details>

<details>
<summary><strong>C. Sinus dan cosinus dari eksponensial</strong></summary>

**Catatan:** Rentang fungsi real tidak boleh diwariskan ke input kompleks tanpa pemeriksaan.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan fungsi trig kompleks tanpa membatasi nilainya ke rentang real.
- **Poin bahasan:** e^(iz); e^(−iz); identitas.
- **Definisi & notasi:** cos z=(e^(iz)+e^(−iz))/2, sin z=(e^(iz)−e^(−iz))/(2i).
- **Rumus & prosedur:** cocokkan pada z real → turunkan identitas jumlah kuadrat.
- **Contoh & latihan:** cos(i)=(e+e⁻¹)/2 (nama cosh(1) baru diperkenalkan pada Bab 8E); latihan: hitung cos(0) dan sin(0) dari definisi eksponensial dan cocokkan dengan nilai realnya.
- **Batas & asumsi:** Fungsi trig kompleks umumnya tidak dibatasi modulus satu.
- **Keterkaitan:** Derivatif fungsi ini dipakai Bab 12D.

</details>

<details>
<summary><strong>D. Nol sinus dan fungsi rasional trig</strong></summary>

**Catatan:** Menyebut domain terlebih dahulu menghindari memakai aturan hasil bagi tepat di singularitas.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi domain tan dan cot.
- **Poin bahasan:** persamaan eksponensial; penyebut; pole.
- **Definisi & notasi:** sin z=0 iff z=kπ; cos z=0 iff z=π/2+kπ.
- **Rumus & prosedur:** gunakan bentuk eksponensial → selesaikan → keluarkan nol penyebut.
- **Contoh & latihan:** cot z=cos z/sin z tidak terdefinisi di kπ.
- **Batas & asumsi:** k∈ℤ; pole/residu formal dibahas kemudian.
- **Keterkaitan:** Residu sederhana cot menjadi latihan Bab 19B.

</details>

<details>
<summary><strong>E. Hiperbolik dan hubungan ke input imajiner</strong></summary>

**Catatan:** Pemeriksaan pada y=0 saja tidak cukup mendeteksi tanda faktor i.

**Brief:**
- **Tujuan:** Pembaca mampu menjembatani fungsi real dan kompleks lewat definisi.
- **Poin bahasan:** sinh; cosh; i.
- **Definisi & notasi:** cosh z=(e^z+e^−z)/2, sinh z=(e^z−e^−z)/2.
- **Rumus & prosedur:** substitusi iz → cocokkan sin/cos → periksa tanda.
- **Contoh & latihan:** sin(iy)=i sinh y, cos(iy)=cosh y.
- **Batas & asumsi:** Tidak menganggap sinh z=sin z.
- **Keterkaitan:** Dipakai dalam contoh residu yang dikoreksi pada Bab 19D.

</details>

<details>
<summary><strong>F. Tiga spesifikasi fungsi kompleks</strong></summary>

**Catatan:** Data fungsi tidak lengkap jika hanya rumus yang disajikan pada fungsi bercabang.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan rumus, domain dan pilihan nilai secara terpisah.
- **Poin bahasan:** formula; domain; branch; singularity.
- **Definisi & notasi:** satu ekspresi log z tidak menentukan cabang.
- **Rumus & prosedur:** daftar domain → tulis pilihan Arg → identifikasi batas/cut.
- **Contoh & latihan:** 1/z pada ℂ tanpa 0 berbeda spesifikasi dari Log pada bidang terpotong.
- **Batas & asumsi:** Tidak semua fungsi memerlukan cabang; polinomial dan e^z tunggal.
- **Keterkaitan:** Menjadi daftar pemeriksaan Bab 9–10 dan tugas Bab 22E.

</details>

</details>

<details>
<summary><strong>Bab 9: Logaritma kompleks dan cabang</strong></summary>

**Catatan:** Menjaga perbedaan seluruh solusi eksponensial, nilai utama, dan fungsi holomorf pada domain terbuka.

<details>
<summary><strong>A. Semua logaritma dari invers eksponensial</strong></summary>

**Catatan:** Himpunan nilai tidak disebut fungsi tunggal sebelum satu cabang dipilih.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan e^w=z≠0 secara lengkap.
- **Poin bahasan:** ln modulus; fase; indeks.
- **Definisi & notasi:** w=ln|z|+i(θ+2πk).
- **Rumus & prosedur:** cocokkan besar dan fase e^w → tulis k∈ℤ.
- **Contoh & latihan:** log 1={2πik:k∈ℤ}.
- **Batas & asumsi:** log 0 tidak terdefinisi karena e^w tidak pernah nol.
- **Keterkaitan:** Memakai prapeta eksponensial Bab 8B.

</details>

<details>
<summary><strong>B. Nilai utama dan diskontinuitas cut</strong></summary>

**Catatan:** Penetapan nilai pada cut dan pemilihan domain terbuka adalah dua keputusan berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan konvensi Arg utama dari cabang analitik.
- **Poin bahasan:** Arg∈(−π,π]; lompatan; sumbu negatif.
- **Definisi & notasi:** Log_utama z=ln|z|+iArg z sebagai nilai pada ℂ\{0}.
- **Rumus & prosedur:** dekati −1 dari atas/bawah → bandingkan fase.
- **Contoh & latihan:** limit fase di −1 adalah π dan −π.
- **Batas & asumsi:** Nilai utama pada sumbu negatif tidak menjadikan Log kontinu di sana.
- **Keterkaitan:** Pembatasan cabang holomorf ditulis Bab 9C.

</details>

<details>
<summary><strong>C. Cabang analitik pada bidang terpotong</strong></summary>

**Catatan:** Mengeluarkan cut dari domain bukan sekadar menyembunyikan titik yang sulit dihitung.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan domain tempat Log menjadi holomorf.
- **Poin bahasan:** D=ℂ\(−∞,0]; −π&lt;Arg&lt;π.
- **Definisi & notasi:** Log z=ln|z|+iArg z pada D.
- **Rumus & prosedur:** pilih Arg kontinu → verifikasi CR atau diferensial lokal → turunkan 1/z.
- **Contoh & latihan:** Log(1)=0 dan Log(i)=iπ/2 pada D.
- **Batas & asumsi:** D tidak memuat −1 maupun 0.
- **Keterkaitan:** Derivatif cabang dipakai Bab 10B dan Bab 12D.

</details>

<details>
<summary><strong>D. Mengapa log global pada bidang berlubang gagal</strong></summary>

**Catatan:** Hambatan berasal dari melingkari nol, bukan karena formula ln modulus rusak.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan hambatan putaran tanpa teori topologi berat.
- **Poin bahasan:** perubahan fase; satu putaran; kontinuitas.
- **Definisi & notasi:** arg(e^(it)) bertambah 2π sepanjang satu putaran.
- **Rumus & prosedur:** andaikan arg kontinu global → ikuti lingkaran → titik awal/akhir sama tetapi fase berubah → kontradiksi.
- **Contoh & latihan:** e^(it), t=0 sampai 2π mengelilingi nol.
- **Batas & asumsi:** Tidak menyatakan setiap domain memerlukan garis cut yang sama.
- **Keterkaitan:** Integral 1/z Bab 14D memberikan sudut pandang lain.

</details>

<details>
<summary><strong>E. Identitas Log yang gagal secara global</strong></summary>

**Catatan:** Contoh dipilih tanpa mengevaluasi Log analitik tepat di cut.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi aturan produk dan pangkat.
- **Poin bahasan:** kelipatan 2πi; nilai utama; cabang.
- **Definisi & notasi:** log produk bersifat modulo 2πi sebelum pilihan cabang.
- **Rumus & prosedur:** pilih dua faktor → hitung nilai utama kedua ruas → selisih.
- **Contoh & latihan:** z=w=e^(3πi/4) memberi Log(zw)=−iπ/2 dan Log z+Log w=3πi/2.
- **Batas & asumsi:** Semua titik contoh berada di domain cabang utama analitik.
- **Keterkaitan:** Menggunakan wrap fase Bab 4E dan mencegah salah aturan pangkat Bab 10E.

</details>

</details>

<details>
<summary><strong>Bab 10: Pangkat nonbulat dan akar sebagai fungsi</strong></summary>

**Catatan:** Menentukan pilihan nilai dan aturan diferensiasi dengan cabang yang dipertahankan.

<details>
<summary><strong>A. Definisi z^a melalui cabang Log</strong></summary>

**Catatan:** Pangkat nonbulat adalah fungsi terpilih, bukan seluruh himpunan solusi persamaan pangkat.

**Brief:**
- **Tujuan:** Pembaca mampu membangun satu fungsi pangkat dari pilihan log.
- **Poin bahasan:** a kompleks; domain cut; exp.
- **Definisi & notasi:** z^a=exp(a Log z).
- **Rumus & prosedur:** pilih D dan Log → komposisikan → evaluasi.
- **Contoh & latihan:** dengan cabang utama, i^(1/2)=e^(iπ/4).
- **Batas & asumsi:** z≠0 untuk definisi melalui Log; perluasan di nol tidak otomatis.
- **Keterkaitan:** Memisahkan operasi ini dari Bab 6A.

</details>

<details>
<summary><strong>B. Turunan pangkat pada domain cabang</strong></summary>

**Catatan:** Menulis domain sebelum rumus mencegah pembagian akar nol.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan az^(a−1) dengan aturan rantai.
- **Poin bahasan:** Log′; exp′; cabang tetap.
- **Definisi & notasi:** (z^a)′=az^(a−1) pada D.
- **Rumus & prosedur:** diferensiasikan exp(a Log z) → gunakan Log′=1/z → cocokkan.
- **Contoh & latihan:** (√z)′=1/(2√z) pada D utama.
- **Batas & asumsi:** Bekal derivatif kompleks diverifikasi Bab 12; tidak di cut atau nol.
- **Keterkaitan:** Memakai Bab 9C dan aturan rantai Bab 12C.

</details>

<details>
<summary><strong>C. Cabang akar kuadrat dan kuadran</strong></summary>

**Catatan:** Pasangan ± menjawab persamaan, tetapi fungsi cabang memilih satu tanda konsisten.

**Brief:**
- **Tujuan:** Pembaca mampu menguji nilai akar utama serta kegagalan multiplikatifnya.
- **Poin bahasan:** setengah fase; dua akar; domain.
- **Definisi & notasi:** √z=exp(Log z/2) pada D.
- **Rumus & prosedur:** bagi fase cabang → baca Re akar → cek kuadrat.
- **Contoh & latihan:** √i=e^(iπ/4); √(−i)=e^(−iπ/4).
- **Batas & asumsi:** Akar analitik utama pada D berbeda dari konvensi nilai utama di cut.
- **Keterkaitan:** Menghubungkan Bab 3C dengan Bab 6E.

</details>

<details>
<summary><strong>D. Perubahan cabang dan perubahan nilai pangkat</strong></summary>

**Catatan:** Eksponen bulat menghilangkan ketergantungan cabang, bukan eksponen sembarang.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dampak Log→Log+2πik.
- **Poin bahasan:** faktor e^(2πika); integer exponent.
- **Definisi & notasi:** exp(a(Log z+2πik))=e^(2πika)z^a.
- **Rumus & prosedur:** bandingkan dua cabang → hitung faktor → tentukan kapan sama.
- **Contoh & latihan:** untuk a=1/2, perubahan k=1 membalik tanda.
- **Batas & asumsi:** Perbandingan pada komponen domain yang sama; k konstan untuk dua cabang kontinu di domain terhubung.
- **Keterkaitan:** Menjelaskan konsistensi pangkat Bab 5 dengan Bab 10A.

</details>

<details>
<summary><strong>E. Pangkat bersarang bukan identitas universal</strong></summary>

**Catatan:** Pangkat pertama dapat melewati pemilihan fase sebelum pangkat kedua diterapkan.

**Brief:**
- **Tujuan:** Pembaca mampu memberi penyangkal (z^a)^b=z^(ab) pada nilai utama.
- **Poin bahasan:** reduksi Arg; cabang komposisi; domain.
- **Definisi & notasi:** bandingkan √(z²) dan z.
- **Rumus & prosedur:** pilih z dengan fase di luar interval setengah → hitung dua ruas.
- **Contoh & latihan:** z=e^(3πi/4): √(z²)=e^(−πi/4)≠z.
- **Batas & asumsi:** Semua evaluasi contoh memakai domain utama dan menghindari cut.
- **Keterkaitan:** Menjadi kasus audit cabang Bab 22B.

</details>

</details>

<details>
<summary><strong>Bab 11: Limit, kontinuitas, dan domain kompleks</strong></summary>

**Catatan:** Memberi bekal analitik yang diperlukan tanpa mengulang seluruh Calculus real.

<details>
<summary><strong>A. Disk, lingkungan dan domain terbuka</strong></summary>

**Catatan:** Keterhubungan akan diperlukan untuk klaim nol terisolasi.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan lokasi fungsi analitik secara tepat.
- **Poin bahasan:** D(a,r); punctured disk; domain terhubung.
- **Definisi & notasi:** D(a,r)={z:|z−a|&lt;r}.
- **Rumus & prosedur:** bedakan pusat termasuk/dikeluarkan → uji keanggotaan.
- **Contoh & latihan:** 0&lt;|z|&lt;1 adalah disk berlubang, bukan disk yang memuat 0.
- **Batas & asumsi:** Istilah domain berarti terbuka terhubung dalam jalur analitik ini.
- **Keterkaitan:** Digunakan pada seri dan singularitas Bab 17–18.

</details>

<details>
<summary><strong>B. Limit harus bebas lintasan</strong></summary>

**Catatan:** Uji lintasan adalah penyangkal, bukan prosedur pembuktian umum.

**Brief:**
- **Tujuan:** Pembaca mampu menolak limit dengan dua jalur yang berbeda.
- **Poin bahasan:** dua arah; kuosien konjugat; semua pendekatan.
- **Definisi & notasi:** lim(z→a)f(z) tunggal untuk semua pendekatan dalam domain.
- **Rumus & prosedur:** hitung sepanjang dua lintasan → bandingkan → simpulkan tidak ada bila berbeda.
- **Contoh & latihan:** z/conj(z) di 0 memberi 1 pada sumbu real, −1 pada sumbu imajiner.
- **Batas & asumsi:** Dua lintasan sama bukan bukti limit ada.
- **Keterkaitan:** Dipakai pada definisi derivatif Bab 12B.

</details>

<details>
<summary><strong>C. Estimasi modulus untuk membuktikan limit</strong></summary>

**Catatan:** Batas seragam pada semua arah adalah isi bukti yang tidak diberikan uji dua sumbu.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan batas ukuran alih-alih memeriksa lintasan satu per satu.
- **Poin bahasan:** δ; modulus; kuadrat.
- **Definisi & notasi:** |z²|=|z|².
- **Rumus & prosedur:** untuk ε pilih δ=√ε → implikasi semua z → simpulkan.
- **Contoh & latihan:** lim(z→0)z²=0.
- **Batas & asumsi:** δ positif; dapat memakai δ=min(1,ε/C) dalam batas lokal lain.
- **Keterkaitan:** Memakai ketaksamaan Bab 2D–E.

</details>

<details>
<summary><strong>D. Kontinuitas operasi dan konjugasi</strong></summary>

**Catatan:** Kontinuitas konjugasi tidak menyelamatkan kegagalan linearitas kompleksnya.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan fungsi kontinu belum tentu holomorf.
- **Poin bahasan:** jumlah; produk; pembagian; konjugat.
- **Definisi & notasi:** |conj(z)−conj(a)|=|z−a|.
- **Rumus & prosedur:** gunakan estimasi → simpulkan kontinu → bandingkan turunan kemudian.
- **Contoh & latihan:** conj(z) kontinu pada seluruh ℂ.
- **Batas & asumsi:** Hasil bagi kontinu hanya di penyebut tak nol.
- **Keterkaitan:** Penyangkal turunannya ada pada Bab 12B.

</details>

<details>
<summary><strong>E. Modulus kontinu tetapi tidak holomorf</strong></summary>

**Catatan:** Pernyataan global harus dibenarkan di luar satu titik pengujian.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan ukuran real-valued dari fungsi analitik.
- **Poin bahasan:** ketaksamaan terbalik; range real; arah.
- **Definisi & notasi:** ||z|−|a||≤|z−a|.
- **Rumus & prosedur:** buktikan kontinuitas → uji turunan di nol → gunakan CR untuk titik tak nol.
- **Contoh & latihan:** |h|/h memberi 1 dan −1 pada h real positif/negatif.
- **Batas & asumsi:** |z| tidak holomorf pada domain terbuka mana pun; bukan berarti diskontinu.
- **Keterkaitan:** Memperjelas peta konsep pada Bab 13D.

</details>

</details>

<details>
<summary><strong>Bab 12: Turunan kompleks dan fungsi holomorf</strong></summary>

**Catatan:** Membuktikan aturan turunan sekaligus menjaga perbedaan sifat pada titik dan lingkungan.

<details>
<summary><strong>A. Definisi derivatif dan polinomial dasar</strong></summary>

**Catatan:** Pembatalan aljabar yang menyisakan h memberi bukti semua arah sekaligus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan melalui limit kompleks.
- **Poin bahasan:** h kompleks; pembatalan; error term.
- **Definisi & notasi:** f′(a)=lim(h→0)(f(a+h)−f(a))/h.
- **Rumus & prosedur:** kembangkan kuosien → kendalikan residu h → simpulkan.
- **Contoh & latihan:** untuk f(z)=z², kuosien 2a+h memberi f′(a)=2a.
- **Batas & asumsi:** h≠0 saat kuosien; limit dari segala arah.
- **Keterkaitan:** Menjadi model pembuktian aturan Bab 12C.

</details>

<details>
<summary><strong>B. Konjugasi tidak terdiferensial kompleks</strong></summary>

**Catatan:** Sifat kuosien yang tidak bergantung a memberi penolakan global.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kegagalan turunan di setiap titik.
- **Poin bahasan:** conj(h)/h; dua jalur; real-linear.
- **Definisi & notasi:** kuosien derivatif conj(z) sama dengan conj(h)/h.
- **Rumus & prosedur:** set h real dan h imajiner → hasil berbeda → tolak.
- **Contoh & latihan:** 1≠−1 untuk dua arah di setiap a.
- **Batas & asumsi:** Bukan sekadar gagal di nol.
- **Keterkaitan:** Memperluas contoh medan Buku 09 tanpa mengulang aksioma linearitas.

</details>

<details>
<summary><strong>C. Aturan jumlah, produk, hasil bagi dan rantai</strong></summary>

**Catatan:** Aturan formal yang benar dapat menghasilkan klaim salah bila penyebut nol diabaikan.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan derivatif kompleks dengan syarat lokal.
- **Poin bahasan:** diferensial; penyebut; komposisi.
- **Definisi & notasi:** (fg)′=f′g+fg′, (f/g)′=(f′g−fg′)/g².
- **Rumus & prosedur:** gunakan limit dan kontinuitas → periksa domain → hitung.
- **Contoh & latihan:** ((z²+1)/(z−2))′=(z²−4z−1)/(z−2)².
- **Batas & asumsi:** g(a)≠0; aturan rantai perlu g terdiferensial di a dan f di g(a).
- **Keterkaitan:** Dipakai menghitung Möbius′ Bab 20D.

</details>

<details>
<summary><strong>D. Turunan eksponensial, trig dan Log</strong></summary>

**Catatan:** Notasi tanpa kurung bisa mengaburkan fungsi yang sedang diturunkan.

**Brief:**
- **Tujuan:** Pembaca mampu menggabungkan definisi dengan CR atau aturan rantai.
- **Poin bahasan:** e^z; sin; cos; cabang.
- **Definisi & notasi:** (e^z)′=e^z, (sin z)′=cos z, Log′=1/z.
- **Rumus & prosedur:** verifikasi e^z dengan CR Bab 13 → turunkan sin/cos dari eksponensial → batasi Log.
- **Contoh & latihan:** tetapkan D=ℂ\(−∞,0]; untuk F(z)=Log(z²), domainnya {z: z²∈D}=ℂ\iℝ dan F′(z)=2/z pada domain itu. Latihan: hitung F′(1+i)=1−i; jelaskan mengapa z=i tidak boleh dipakai (i²=−1 berada pada potongan cabang).
- **Batas & asumsi:** Bekal aturan kompleks; jangan menerapkan Log pada cut.
- **Keterkaitan:** Menyediakan koefisien Cauchy/Taylor Bab 16–17.

</details>

<details>
<summary><strong>E. Holomorf, entire, dan diferensiabilitas satu titik</strong></summary>

**Catatan:** Contoh ini mencegah kesimpulan lingkungan hanya dari satu titik yang baik.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi sifat lokal dengan kuantor yang benar.
- **Poin bahasan:** terbuka; setiap titik; seluruh bidang.
- **Definisi & notasi:** holomorf pada D berarti terdiferensial kompleks di tiap titik D; entire berarti D=ℂ.
- **Rumus & prosedur:** nyatakan domain → cek setiap titik → bandingkan kasus titik tunggal.
- **Contoh & latihan:** f(z)=|z|² memiliki turunan 0 di 0, tetapi tidak holomorf di lingkungan 0.
- **Batas & asumsi:** Gunakan holomorf bukan hanya memiliki satu derivatif di satu titik; analitik via seri akan dihubungkan Bab 17.
- **Keterkaitan:** Bukti memakai CR Bab 13D atau kuosien langsung.

</details>

</details>

<details>
<summary><strong>Bab 13: Cauchy–Riemann dan bentuk Jacobian</strong></summary>

**Catatan:** Membedakan syarat perlu pada titik dari kriteria cukup dengan diferensiabilitas real.

<details>
<summary><strong>A. Menurunkan CR dari dua arah</strong></summary>

**Catatan:** Dua arah memberi kondisi perlu, bukan kontrol semua arah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan u_x=v_y dan u_y=−v_x sebagai syarat perlu.
- **Poin bahasan:** h real/imajiner; koefisien; f′.
- **Definisi & notasi:** f′=u_x+iv_x=v_y−iu_y.
- **Rumus & prosedur:** hitung dua arah → samakan Re/Im → simpulkan.
- **Contoh & latihan:** z² memberi u=x²−y²,v=2xy yang memenuhi CR.
- **Batas & asumsi:** Keberadaan turunan kompleks mendahului kesamaan kedua arah; tidak membalik implikasi tanpa syarat.
- **Keterkaitan:** Dipasangkan dengan kriteria cukup Bab 13B.

</details>

<details>
<summary><strong>B. Kriteria cukup dengan partial kontinu</strong></summary>

**Catatan:** Syarat regularitas menyediakan kontrol arah yang tidak didapat dari persamaan parsial saja.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan holomorfi dari CR dan regularitas real.
- **Poin bahasan:** C1; diferensial real; o(|h|).
- **Definisi & notasi:** f(a+h)−f(a)=(u_x+iv_x)h+o(|h|) jika CR berlaku.
- **Rumus & prosedur:** gunakan ekspansi diferensiabilitas real → substitusi CR → bagi h → limit.
- **Contoh & latihan:** e^(x+iy)=e^x cos y+i e^x sin y memenuhi C1 dan CR.
- **Batas & asumsi:** u,v C1 pada lingkungan dan CR pada domain untuk holomorfi; bukti lokal disusun dari bekal Calculus.
- **Keterkaitan:** Menutup pembuktian turunan eksponensial Bab 12D.

</details>

<details>
<summary><strong>C. Menggunakan CR untuk menolak holomorfi</strong></summary>

**Catatan:** Pemeriksaan ini lebih singkat daripada mengulang dua lintasan pada setiap titik.

**Brief:**
- **Tujuan:** Pembaca mampu menguji fungsi dengan komponen yang gagal syarat perlu.
- **Poin bahasan:** parsial; titik; domain.
- **Definisi & notasi:** conj(z)=x−iy memberi u_x=1,v_y=−1.
- **Rumus & prosedur:** hitung empat partial → bandingkan → tentukan himpunan kegagalan.
- **Contoh & latihan:** f(z)=conj(z) gagal CR di semua titik.
- **Batas & asumsi:** Gagal CR cukup menolak turunan di titik; memenuhi belum selalu cukup.
- **Keterkaitan:** Mengonfirmasi Bab 12B dengan metode kedua.

</details>

<details>
<summary><strong>D. CR pada satu titik tidak berarti holomorf</strong></summary>

**Catatan:** Bedakan gagal holomorf di lingkungan dari gagal turunan tepat di titik.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi kesimpulan pada f(z)=|z|².
- **Poin bahasan:** u=x²+y²; v=0; asal.
- **Definisi & notasi:** CR memaksa x=y=0.
- **Rumus & prosedur:** hitung parsial → tentukan titik CR → hitung derivatif di titik itu → tolak lingkungan.
- **Contoh & latihan:** |z|²/h pada z=h memberi conj(h)→0 di 0.
- **Batas & asumsi:** Contoh ini C1 dan terdiferensial di 0, bukan penyangkal kecukupan C1 pada titik.
- **Keterkaitan:** Melengkapi definisi Bab 12E.

</details>

<details>
<summary><strong>E. Jacobian sebagai perkalian satu kompleks</strong></summary>

**Catatan:** Bentuk khusus menjelaskan mengapa skala dan rotasi lokal memiliki satu faktor kompleks.

**Brief:**
- **Tujuan:** Pembaca mampu membaca struktur turunan real saat CR terpenuhi.
- **Poin bahasan:** a; b; matriks khusus.
- **Definisi & notasi:** J=[u_x,u_y;v_x,v_y]=[a,−b;b,a].
- **Rumus & prosedur:** tetapkan a=u_x,b=v_x → pakai CR → cocokkan matriks perkalian.
- **Contoh & latihan:** pada z=1+i untuk z², J=[2,−2;2,2].
- **Batas & asumsi:** Ini representasi real dari diferensial lokal, bukan eigen/diagonalisasi matriks.
- **Keterkaitan:** Memakai Bab 2F dan bekal konformal Bab 20D.

</details>

</details>

<details>
<summary><strong>Bab 14: Integral sepanjang kurva kompleks</strong></summary>

**Catatan:** Memulai kontur dengan parameterisasi dan orientasi sebelum memakai teorema global.

<details>
<summary><strong>A. Kurva piecewise mulus dan orientasi</strong></summary>

**Catatan:** Nama lingkaran saja belum menetapkan arah maupun banyak putaran.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan kontur dengan interval dan arah.
- **Poin bahasan:** γ:[a,b]→ℂ; γ′; segmen.
- **Definisi & notasi:** γ(t)=x(t)+iy(t).
- **Rumus & prosedur:** tentukan ujung/arah → hitung γ′ → cek titik singular tidak pada kurva.
- **Contoh & latihan:** lingkaran γ(t)=e^(it),0≤t≤2π berarah positif.
- **Batas & asumsi:** Piecewise C1 cukup; tidak membangun teori kurva Geometri mendalam.
- **Keterkaitan:** Definisi integral menggunakan data ini pada Bab 14B.

</details>

<details>
<summary><strong>B. Definisi integral parametrik</strong></summary>

**Catatan:** Faktor γ′ wajib, bukan sekadar mengganti z dalam f.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung integral kompleks melalui integral real.
- **Poin bahasan:** komposisi; γ′; dx+i dy.
- **Definisi & notasi:** ∫γ f dz=∫a^b f(γ(t))γ′(t)dt.
- **Rumus & prosedur:** substitusi γ → kalikan γ′ → integrasikan Re/Im.
- **Contoh & latihan:** ∫0→1+i z dz dengan γ(t)=(1+i)t menghasilkan i.
- **Batas & asumsi:** Bekal integral real dari Calculus; γ menghindari singularitas integrand.
- **Keterkaitan:** Hasil diperiksa via antiturunan Bab 15A.

</details>

<details>
<summary><strong>C. Pembalikan dan penyambungan kontur</strong></summary>

**Catatan:** Pembatalan dua sisi kontur akan menjadi dasar bukti residu.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan linearitas serta orientasi.
- **Poin bahasan:** −γ; γ₁+γ₂; konsistensi ujung.
- **Definisi & notasi:** ∫−γ f dz=−∫γ f dz.
- **Rumus & prosedur:** reparameterisasikan arah balik → gunakan substitusi real → gabungkan segmen.
- **Contoh & latihan:** integral z dari 1+i ke 0 adalah −i.
- **Batas & asumsi:** Ujung segmen yang disambung harus cocok.
- **Keterkaitan:** Hubungkan pemotongan kurva Bab 19E.

</details>

<details>
<summary><strong>D. Integral 1/z satu putaran</strong></summary>

**Catatan:** Holomorf di lintasan bukan cukup untuk integral tertutup nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung integral yang mengungkap lubang domain.
- **Poin bahasan:** unit circle; dz; putaran.
- **Definisi & notasi:** z=e^(it), dz=ie^(it)dt.
- **Rumus & prosedur:** substitusi → integral konstanta i → nilai 2πi.
- **Contoh & latihan:** putaran dua kali positif memberi 4πi, arah balik satu kali −2πi.
- **Batas & asumsi:** Integrand tidak didefinisikan di interior nol; tidak ada antiturunan global pada ℂ\{0}.
- **Keterkaitan:** Menyangkal penerapan Cauchy yang salah pada Bab 15D.

</details>

<details>
<summary><strong>E. Estimasi panjang kontur</strong></summary>

**Catatan:** Estimasi dapat benar tetapi longgar, sehingga tidak dipakai menyatakan hasil sama dengan batas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan batas integral dari modulus integrand.
- **Poin bahasan:** M; panjang L; integral mutlak.
- **Definisi & notasi:** |∫γ f dz|≤M L bila |f|≤M pada γ.
- **Rumus & prosedur:** terapkan ketaksamaan integral komponen/kompleks → batas f → gunakan L=∫|γ′|.
- **Contoh & latihan:** pada |z|=2, |1/z²|=1/4,L=4π memberi batas π.
- **Batas & asumsi:** Batas bukan nilai pasti integral; regularitas piecewise C1.
- **Keterkaitan:** Bekal pengendalian kontur dalam Bab 15–16.

</details>

</details>

<details>
<summary><strong>Bab 15: Antiturunan dan teorema Cauchy bersyarat</strong></summary>

**Catatan:** Mengaitkan path independence dengan domain yang benar, bukan menganggap setiap kurva tertutup berintegral nol.

<details>
<summary><strong>A. Antiturunan memberi independensi lintasan</strong></summary>

**Catatan:** Keberadaan satu primitive yang sama di domain adalah informasi global.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan integral F′ hanya selisih nilai ujung.
- **Poin bahasan:** chain rule; endpoint; primitive.
- **Definisi & notasi:** ∫γ F′dz=F(γ(b))−F(γ(a)).
- **Rumus & prosedur:** terapkan rantai pada F∘γ → integral real → jumlah segmen.
- **Contoh & latihan:** ∫γ 2z dz dari 0 ke 1+i=(1+i)²=2i.
- **Batas & asumsi:** F holomorf pada lingkungan kurva; berlaku juga piecewise mulus.
- **Keterkaitan:** Memakai Bab 12C dan definisi Bab 14B.

</details>

<details>
<summary><strong>B. Cauchy untuk kurva dan interior bebas singularitas</strong></summary>

**Catatan:** Pernyataan teorema holomorf umum tidak disamakan dengan bukti Green yang menambah C1.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan teorema dengan daerah yang sungguh tercakup.
- **Poin bahasan:** holomorf; simple closed; interior.
- **Definisi & notasi:** ∮γ f dz=0 jika f holomorf pada lingkungan γ dan seluruh interior.
- **Rumus & prosedur:** identifikasi interior → cek f → terapkan; bekal pembuktian melalui C1 dan Green atau teorema Cauchy dinyatakan.
- **Contoh & latihan:** ∮|z|=1 z² dz=0.
- **Batas & asumsi:** Kurva sederhana piecewise C1; jika bukti Green digunakan nyatakan partial kontinu.
- **Keterkaitan:** Persiapan formula Cauchy Bab 16A.

</details>

<details>
<summary><strong>C. Domain simply connected sebagai jalur aman</strong></summary>

**Catatan:** Syarat domain yang lebih kuat memudahkan penggunaan tanpa menggambar setiap interior.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan domain tanpa lubang dari wilayah yang hanya memuat kontur.
- **Poin bahasan:** kontraksi loop; primitive; domain.
- **Definisi & notasi:** f holomorf pada domain simply connected memberi integral loop nol.
- **Rumus & prosedur:** nyatakan syarat global → bandingkan bidang dengan bidang berlubang.
- **Contoh & latihan:** ℂ simply connected; ℂ\{0} tidak, dibuktikan secara ilustratif lewat 1/z.
- **Batas & asumsi:** Penjelasan topologis dibatasi prasyarat; tidak membangun teori homotopi.
- **Keterkaitan:** Menghubungkan hambatan Log Bab 9D.

</details>

<details>
<summary><strong>D. Kontur yang melingkari singularitas</strong></summary>

**Catatan:** Sebelum menghitung, pembaca harus menyebut hipotesis mana yang gagal.

**Brief:**
- **Tujuan:** Pembaca mampu menolak aplikasi Cauchy dari data pada kurva saja.
- **Poin bahasan:** pole interior; holomorfi lokal; pelanggaran hipotesis.
- **Definisi & notasi:** 1/z holomorf dekat |z|=1 tetapi tidak di interior penuh.
- **Rumus & prosedur:** tunjukkan titik gagal → hitung parametrik → bandingkan klaim nol.
- **Contoh & latihan:** ∮|z|=1 dz/z=2πi≠0.
- **Batas & asumsi:** Singularitas pada kurva lebih buruk: integral biasa belum tentu terdefinisi.
- **Keterkaitan:** Digeneralisasi oleh residu Bab 19E.

</details>

<details>
<summary><strong>E. Deformasi dan pemotongan kontur sederhana</strong></summary>

**Catatan:** Argumen pemotongan menyiapkan residu tanpa memerlukan paket topologi penuh.

**Brief:**
- **Tujuan:** Pembaca mampu membenarkan pembatalan sisi tambahan saat tidak ada singularitas di daerah sela.
- **Poin bahasan:** batas daerah; arah; lubang terisolasi.
- **Definisi & notasi:** integral kontur luar sama jumlah kontur kecil positif di sekitar singularitas.
- **Rumus & prosedur:** buat potongan dua arah → terapkan Cauchy pada daerah bebas singularitas → batalkan sisi.
- **Contoh & latihan:** dua lingkaran positif sepusat untuk 1/z memiliki integral sama.
- **Batas & asumsi:** Daerah di antara kontur harus bebas singularitas; tidak memindahkan kontur menembus pole.
- **Keterkaitan:** Menjadi bukti operasional Bab 19E.

</details>

</details>

<details>
<summary><strong>Bab 16: Formula integral Cauchy dan turunan</strong></summary>

**Catatan:** Mengambil informasi interior dari nilai batas dengan titik, orientasi dan regularitas dinyatakan eksplisit.

<details>
<summary><strong>A. Formula Cauchy untuk nilai fungsi</strong></summary>

**Catatan:** Holomorfi diperiksa pada numerator f, bukan pada keseluruhan integrand yang sengaja singular di a.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung integral dengan satu faktor (z−a).
- **Poin bahasan:** f holomorf; a interior; faktor 2πi.
- **Definisi & notasi:** ∮γ f(z)/(z−a) dz=2πif(a).
- **Rumus & prosedur:** cek f holomorf pada lingkungan kurva/interior → cek a di dalam → substitusi.
- **Contoh & latihan:** ∮|z|=2 (z²+1)/z dz=2πi.
- **Batas & asumsi:** γ sederhana positif; a tidak pada kurva.
- **Keterkaitan:** Menggunakan Cauchy Bab 15 dan menuju residu Bab 19.

</details>

<details>
<summary><strong>B. Formula untuk derivatif orde tinggi</strong></summary>

**Catatan:** Pangkat empat berarti derivatif ketiga, bukan keempat.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung integral dengan pole pangkat n+1.
- **Poin bahasan:** n!; f^(n); interior.
- **Definisi & notasi:** ∮γ f(z)/(z−a)^(n+1) dz=2πif^(n)(a)/n!.
- **Rumus & prosedur:** tentukan n dari pangkat penyebut → diferensiasikan numerator → evaluasi.
- **Contoh & latihan:** ∮|z|=1 e^(2z)/z⁴ dz=8πi/3.
- **Batas & asumsi:** n≥0 bulat; syarat f dan γ sama dengan Bab 16A.
- **Keterkaitan:** Koefisien Taylor Bab 17B memakai faktor yang sama.

</details>

<details>
<summary><strong>C. Titik luar dan perubahan orientasi</strong></summary>

**Catatan:** Aturan letak dan arah adalah bagian jawaban, bukan keterangan gambar tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu memilih nol atau formula dengan tanda yang benar.
- **Poin bahasan:** a luar; clockwise; tidak pada kurva.
- **Definisi & notasi:** jika a di luar dan f/(z−a) holomorf pada interior maka integral nol.
- **Rumus & prosedur:** petakan lokasi → pilih teorema → sesuaikan arah.
- **Contoh & latihan:** ∮|z|=1 dz/(z−2)=0; ∮ clockwise |z|=1 dz/z=−2πi.
- **Batas & asumsi:** Jangan memakai formula tepat di a pada lintasan.
- **Keterkaitan:** Dipakai dalam tugas kontur Bab 22C.

</details>

<details>
<summary><strong>D. Holomorfi dan turunan semua orde</strong></summary>

**Catatan:** Menghindari pembuktian melingkar ketika turunan tinggi digunakan sebelum teorema tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan konsekuensi formula Cauchy tanpa asumsi parsial tak terbatas sejak awal.
- **Poin bahasan:** derivatif berulang; representasi integral; regularitas.
- **Definisi & notasi:** formula turunan menjamin f holomorf memiliki semua derivatif kompleks.
- **Rumus & prosedur:** nyatakan teorema → bedakan dari pembuktian awal CR dengan C1 → gunakan pada contoh.
- **Contoh & latihan:** e^z memiliki derivatif orde n tetap e^z.
- **Batas & asumsi:** Tidak menuntut C∞ sebagai definisi holomorf; regularitas adalah akibat.
- **Keterkaitan:** Landasan ekspansi Taylor Bab 17A.

</details>

<details>
<summary><strong>E. Rumus benar dengan hipotesis salah</strong></summary>

**Catatan:** Satu faktor penyebut yang dicocokkan tidak otomatis membuat numerator baru holomorf.

**Brief:**
- **Tujuan:** Pembaca mampu mengaudit integrand dengan lebih dari satu singularitas interior.
- **Poin bahasan:** kandidat f; pole tersisa; split.
- **Definisi & notasi:** f(z)=1/(z−b) tidak holomorf di b.
- **Rumus & prosedur:** coba bentuk formula → cari pole tersisa → pisah kontur atau gunakan residu.
- **Contoh & latihan:** 1/[z(z−1)] pada |z|=2 tidak ditangani sebagai f(z)/z dengan f holomorf seluruh interior.
- **Batas & asumsi:** Titik b di luar interior boleh; lokasinya menentukan metode.
- **Keterkaitan:** Metode pengganti ada pada Bab 19E.

</details>

</details>

<details>
<summary><strong>Bab 17: Taylor dan Laurent pada daerahnya</strong></summary>

**Catatan:** Menempatkan pusat dan daerah konvergensi sebagai bagian tak terpisahkan dari jawaban seri.

<details>
<summary><strong>A. Taylor lokal fungsi holomorf</strong></summary>

**Catatan:** Istilah analitik sebagai seri kini dihubungkan dengan holomorfi kompleks.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan representasi seri pada disk yang sesuai.
- **Poin bahasan:** pusat a; disk; holomorf.
- **Definisi & notasi:** f(z)=Σ(n≥0) f^(n)(a)(z−a)^n/n!.
- **Rumus & prosedur:** tetapkan disk holomorfi → hitung koefisien → sebut radius yang dijamin.
- **Contoh & latihan:** e^z=Σz^n/n! pada seluruh ℂ.
- **Batas & asumsi:** Bekal deret real/konvergensi dari Calculus; teorema analitik dari Cauchy, bukan semua fungsi halus real.
- **Keterkaitan:** Memakai Bab 16D dan menuju nol terisolasi Bab 18A.

</details>

<details>
<summary><strong>B. Koefisien dan radius pada fungsi rasional</strong></summary>

**Catatan:** Pusat yang berbeda dapat mengubah radius meskipun fungsi sama.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan ekspansi serta singularitas pembatas.
- **Poin bahasan:** geometri; pusat; jarak pole.
- **Definisi & notasi:** 1/(1−z)=Σz^n untuk |z|&lt;1.
- **Rumus & prosedur:** identifikasi pole → ubah menjadi rasio geometri → nyatakan konvergensi.
- **Contoh & latihan:** di pusat 5, 1/(1−z)=−(1/4)Σ(−(z−5)/4)^n, radius 4.
- **Batas & asumsi:** Pole yang benar-benar tersisa setelah pembatalan menentukan hambatan, bukan setiap nol penyebut tertulis.
- **Keterkaitan:** Menggunakan geometri berhingga Bab 5E sebagai motivasi, bukan bukti konvergensi tak hingga.

</details>

<details>
<summary><strong>C. Laurent dan bagian principal</strong></summary>

**Catatan:** Suku negatif tidak berarti seri tidak sah, melainkan pusat mungkin singular.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali pangkat negatif pada annulus holomorfi.
- **Poin bahasan:** regular part; principal part; dua radius.
- **Definisi & notasi:** f(z)=Σ(k∈ℤ)c_k(z−a)^k pada r&lt;|z−a|&lt;R.
- **Rumus & prosedur:** tentukan annulus → kembangkan rasio yang konvergen → kelompokkan pangkat.
- **Contoh & latihan:** (1+z)/z=1+1/z pada 0&lt;|z|&lt;∞.
- **Batas & asumsi:** Pernyataan umum Laurent digunakan sebagai teorema; tidak mengklaim seluruh bukti PDF telah dibaca.
- **Keterkaitan:** Principal part menentukan klasifikasi Bab 18B–D.

</details>

<details>
<summary><strong>D. Satu fungsi dengan dua ekspansi berbeda</strong></summary>

**Catatan:** Daerah konvergensi mengandung informasi yang hilang bila hanya koefisien dicetak.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung seri sesuai annulus, bukan hanya pusat.
- **Poin bahasan:** rasio z atau 1/z; domain.
- **Definisi & notasi:** f=1/[z(z−1)].
- **Rumus & prosedur:** untuk |z|&lt;1 gunakan 1/(1−z); untuk |z|&gt;1 gunakan 1/(1−1/z).
- **Contoh & latihan:** f=−1/z−1−z−… pada 0&lt;|z|&lt;1; f=1/z²+1/z³+… pada |z|&gt;1.
- **Batas & asumsi:** Kedua seri bukan dua residu lokal berbeda di nol.
- **Keterkaitan:** Dipakai memilih seri residu Bab 19A.

</details>

<details>
<summary><strong>E. Manipulasi seri dan validitas bersama</strong></summary>

**Catatan:** Untuk satu koefisien tidak perlu menuliskan semua suku, tetapi domain tetap wajib.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung koefisien lewat produk pada domain irisan.
- **Poin bahasan:** absolute convergence; produk; derajat target.
- **Definisi & notasi:** e^z/(1−z) memiliki koefisien z² sebesar 1+1+1/2=5/2.
- **Rumus & prosedur:** nyatakan |z|&lt;1 → kalikan sampai orde yang diperlukan → beri sisa orde.
- **Contoh & latihan:** e^z/(1−z)=1+2z+(5/2)z²+….
- **Batas & asumsi:** Tidak mengalikan seri pada wilayah yang salah satu faktornya divergen.
- **Keterkaitan:** Teknik ini dipakai pada koreksi residu Bab 19D.

</details>

</details>

<details>
<summary><strong>Bab 18: Nol dan singularitas terisolasi</strong></summary>

**Catatan:** Mengklasifikasi perilaku lokal dengan syarat domain terhubung dan ekspansi pada disk berlubang.

<details>
<summary><strong>A. Orde nol dan keterisolasian</strong></summary>

**Catatan:** Orde nol harus berasal dari suku pertama yang benar-benar tidak nol.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan orde dari suku Taylor pertama yang tidak nol.
- **Poin bahasan:** (z−a)^m g(z); g(a)≠0.
- **Definisi & notasi:** holomorf tak identik nol pada domain terhubung memiliki nol terisolasi.
- **Rumus & prosedur:** faktorkan suku pertama → gunakan kontinuitas g → pilih lingkungan tanpa nol lain.
- **Contoh & latihan:** sin z memiliki nol sederhana di 0 karena sin z=z−z³/6+….
- **Batas & asumsi:** Fungsi identik nol tidak memiliki nol terisolasi; keterhubungan mencegah komponen identik nol tersembunyi.
- **Keterkaitan:** Dipakai pada quotient fungsi Bab 18E.

</details>

<details>
<summary><strong>B. Singularitas removable dan perluasan</strong></summary>

**Catatan:** Kata dapat diperluas berbeda dari mengatakan rumus asli terdefinisi di pusat.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan fungsi asli dari perpanjangan holomorf.
- **Poin bahasan:** principal part kosong; limit; nilai baru.
- **Definisi & notasi:** sin z/z=1−z²/6+… untuk z≠0.
- **Rumus & prosedur:** cari limit/seri → tetapkan nilai di pusat → sebut fungsi diperluas.
- **Contoh & latihan:** definisikan f(0)=1 untuk memperluas sin z/z.
- **Batas & asumsi:** Fungsi asli belum otomatis didefinisikan di 0 hanya karena limit ada.
- **Keterkaitan:** Residu perluasan nol dibahas Bab 19A.

</details>

<details>
<summary><strong>C. Pole berorde hingga</strong></summary>

**Catatan:** Banyak pangkat negatif tercetak tidak berarti semuanya nonnol setelah pembatalan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan orde pole dari principal part terdepan.
- **Poin bahasan:** suku negatif terbatas; orde m; faktor.
- **Definisi & notasi:** f(z)=(z−a)^−m g(z),g(a)≠0 holomorf.
- **Rumus & prosedur:** isolasi faktor → cek g(a) → tentukan m.
- **Contoh & latihan:** sin z/z² mempunyai pole sederhana di 0.
- **Batas & asumsi:** m positif; residu dapat nol untuk pole orde lebih tinggi.
- **Keterkaitan:** Formula residu pole tinggi ada pada Bab 19C.

</details>

<details>
<summary><strong>D. Singularitas esensial</strong></summary>

**Catatan:** Terminologi dipilih agar beda klasifikasi lokal tetap jelas.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali principal part dengan tak hingga suku nonnol.
- **Poin bahasan:** exp(1/z); negatif tanpa batas; bukan pole.
- **Definisi & notasi:** e^(1/z)=Σ(n≥0)z^−n/n!.
- **Rumus & prosedur:** tulis seri → tunjukkan tiada batas pangkat negatif → klasifikasi.
- **Contoh & latihan:** 0 adalah singularitas esensial e^(1/z).
- **Batas & asumsi:** Tidak menyebutnya pole berorde tak hingga; Picard tidak dibuktikan/dijadikan materi inti.
- **Keterkaitan:** Residu e^(1/z) masih dapat dibaca pada Bab 19A.

</details>

<details>
<summary><strong>E. Orde quotient dan branch point yang bukan pole</strong></summary>

**Catatan:** Cut log tidak disulap menjadi satu pole hanya karena ada titik yang dikeluarkan.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan pembatalan nol dari kegagalan definisi tunggal di lingkungan.
- **Poin bahasan:** m−n; removable; log branch point.
- **Definisi & notasi:** f/g dengan orde m,n memiliki orde m−n sesudah perluasan lokal.
- **Rumus & prosedur:** faktorkan f,g → kurangi orde → cek domain berlubang penuh.
- **Contoh & latihan:** z³/z² memperluas ke z; Log z tidak holomorf tunggal pada disk berlubang penuh sekitar 0.
- **Batas & asumsi:** Klasifikasi isolated singularity memerlukan fungsi tunggal holomorf pada seluruh 0&lt;|z−a|&lt;r.
- **Keterkaitan:** Menghubungkan cabang Bab 9 dengan syarat residu Bab 19.

</details>

</details>

<details>
<summary><strong>Bab 19: Residu dan evaluasi kontur</strong></summary>

**Catatan:** Mengubah ekspansi lokal menjadi integral dengan hipotesis interior dan orientasi yang lengkap.

<details>
<summary><strong>A. Residu sebagai satu koefisien lokal</strong></summary>

**Catatan:** Residu nol bukan bukti holomorf di pusat.

**Brief:**
- **Tujuan:** Pembaca mampu membaca koefisien (z−a)^−1 tanpa menyamakan dengan orde pole.
- **Poin bahasan:** disk berlubang; c_−1; singularity.
- **Definisi & notasi:** Res(f,a)=c_−1 pada ekspansi lokal 0&lt;|z−a|&lt;r.
- **Rumus & prosedur:** pilih seri lokal → ambil pangkat −1 → klasifikasi terpisah.
- **Contoh & latihan:** Res(1/z²,0)=0, Res(e^(1/z),0)=1.
- **Batas & asumsi:** Seri annulus luar yang tidak mendekati a tidak mendefinisikan residu di a.
- **Keterkaitan:** Memakai Bab 17D dan klasifikasi Bab 18.

</details>

<details>
<summary><strong>B. Pole sederhana dan rumus quotient</strong></summary>

**Catatan:** Formula sederhana tidak boleh dipaksakan pada akar penyebut berulang.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung residu melalui pembatalan satu faktor.
- **Poin bahasan:** limit; p/q; q′ nonnol.
- **Definisi & notasi:** Res(p/q,a)=p(a)/q′(a) bila q(a)=0,q′(a)≠0.
- **Rumus & prosedur:** cek orde penyebut → hitung p(a),q′(a) → evaluasi.
- **Contoh & latihan:** Res(cot z,kπ)=1.
- **Batas & asumsi:** p,q holomorf dekat a; p(a)≠0 menjamin pole, bila p(a)=0 cek removable.
- **Keterkaitan:** Metode pole tinggi dipisahkan Bab 19C.

</details>

<details>
<summary><strong>C. Residu pole tinggi dari Taylor faktor regular</strong></summary>

**Catatan:** Membaca koefisien dapat lebih singkat daripada m−1 kali menurunkan quotient rumit.

**Brief:**
- **Tujuan:** Pembaca mampu memilih derivatif orde m−1 yang tepat.
- **Poin bahasan:** g=(z−a)^m f; factorial; coefficient.
- **Definisi & notasi:** Res(f,a)=g^(m−1)(a)/(m−1)!.
- **Rumus & prosedur:** tentukan orde pole m → regularisasi → ambil koefisien target.
- **Contoh & latihan:** f=e^z/z³ di 0 memberi residu 1/2.
- **Batas & asumsi:** m benar-benar orde pole; g holomorf di a.
- **Keterkaitan:** Menggunakan formula Cauchy turunan Bab 16B.

</details>

<details>
<summary><strong>D. Koreksi contoh residu melalui dua rute</strong></summary>

**Catatan:** Kesalahan angka rujukan tidak menghapus metode yang sah, tetapi hasilnya wajib diganti.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung ulang koefisien agar salah sumber tidak diwariskan.
- **Poin bahasan:** produk seri; eksponensial; koefisien z⁴.
- **Definisi & notasi:** sinh z·e^z=(e^(2z)−1)/2.
- **Rumus & prosedur:** ambil koefisien z⁴ dari identitas → cek produk seri.
- **Contoh & latihan:** Res(sinh(z)e^z/z⁵,0)=1/3 karena 1/6+1/6=1/3.
- **Batas & asumsi:** Bukan 5/24 yang muncul pada contoh sumber; contoh lokal harus diperiksa.
- **Keterkaitan:** Menggunakan Bab 8E dan manipulasi seri Bab 17E.

</details>

<details>
<summary><strong>E. Teorema residu untuk kurva sederhana</strong></summary>

**Catatan:** Jumlah residu nol tidak berarti integrand tak memiliki pole.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung integral dari semua singularitas interior.
- **Poin bahasan:** finitely many isolated singularities; positif; potongan.
- **Definisi & notasi:** ∮γ f dz=2πiΣRes(f,a_j).
- **Rumus & prosedur:** cek lingkungan kurva/interior kecuali titik terisolasi → potong kontur → jumlah koefisien lokal.
- **Contoh & latihan:** 1/[z(z²+1)] pada |z|=2 memberi residu 1,−1/2,−1/2 sehingga integral 0.
- **Batas & asumsi:** Tiada singularitas pada kontur; domain harus mencakup interior selain singularitas.
- **Keterkaitan:** Menggabungkan Bab 15E dan contoh kontur integratif Bab 22C.

</details>

</details>

<details>
<summary><strong>Bab 20: Transformasi Möbius sebagai pecahan linear</strong></summary>

**Catatan:** Menempatkan Möbius sebagai keluarga peta khusus Buku 10, bukan transformasi linear ruang vektor Buku 09.

<details>
<summary><strong>A. Definisi Möbius dan determinan koefisien</strong></summary>

**Catatan:** Kasus penyebut identik nol bahkan bukan fungsi pecahan finite yang sah.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan pecahan invertibel dari kasus degenerat.
- **Poin bahasan:** a,b,c,d; Δ; domain.
- **Definisi & notasi:** T(z)=(az+b)/(cz+d), Δ=ad−bc≠0.
- **Rumus & prosedur:** cek Δ → tentukan penyebut → tulis domain finite.
- **Contoh & latihan:** T(z)=(z−i)/(z+i) mempunyai Δ=2i.
- **Batas & asumsi:** Koefisien tidak semua bebas dari syarat; Δ=0 bukan Möbius.
- **Keterkaitan:** Menyiapkan inverse dan komposisi Bab 21.

</details>

<details>
<summary><strong>B. Pole, infinity dan bidang diperluas</strong></summary>

**Catatan:** Titik yang hilang pada citra finite dipulihkan ketika domain diperluas dinyatakan.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan nilai peta pada titik khusus.
- **Poin bahasan:** ℂ∪{∞}; −d/c; a/c.
- **Definisi & notasi:** jika c≠0, T(−d/c)=∞ dan T(∞)=a/c.
- **Rumus & prosedur:** pisahkan c=0/c≠0 → gunakan limit atau koordinat 1/z → evaluasi.
- **Contoh & latihan:** Cayley memberi T(−i)=∞ dan T(∞)=1.
- **Batas & asumsi:** ∞ bukan bilangan kompleks biasa untuk operasi aritmetika sembarang.
- **Keterkaitan:** Dipakai pada citra garis Bab 21D.

</details>

<details>
<summary><strong>C. Koefisien sampai faktor skalar</strong></summary>

**Catatan:** Informasi peta tidak mengunci satu representasi koefisien numerik.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan matriks berbeda dapat mewakili peta sama.
- **Poin bahasan:** projective coefficient; r≠0; matriks invertibel.
- **Definisi & notasi:** A dan rA memberi T_A=T_rA.
- **Rumus & prosedur:** kalikan numerator/denominator oleh r → cocokkan nilai finite → perluas titik khusus.
- **Contoh & latihan:** [1,−i;1,i] dan [2,−2i;2,2i] memberi Cayley sama.
- **Batas & asumsi:** r tak nol; bukan kesamaan literal dua matriks.
- **Keterkaitan:** Mengapa faktor det dapat diabaikan pada invers Bab 21B.

</details>

<details>
<summary><strong>D. Turunan Möbius dan konformal lokal</strong></summary>

**Catatan:** Konformal memerlukan derivatif nonnol; z² di 0 menunjukkan mengapa syarat itu penting.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan turunan tidak nol pada titik finite bukan pole.
- **Poin bahasan:** Δ; quotient derivative; skala lokal.
- **Definisi & notasi:** T′(z)=Δ/(cz+d)².
- **Rumus & prosedur:** gunakan aturan quotient → sederhanakan numerator → cek tak nol.
- **Contoh & latihan:** Cayley′(i)=−i/2.
- **Batas & asumsi:** Bekal Calculus kompleks Bab 12; di pole memakai chart pada bidang diperluas, bukan formula finite.
- **Keterkaitan:** Bentuk Jacobian Bab 13E memberi interpretasi skala/rotasi.

</details>

<details>
<summary><strong>E. Pecahan linear bukan linearitas vektor</strong></summary>

**Catatan:** Nama pecahan linear menunjuk bentuk numerator/denominator, bukan aksioma ruang vektor.

**Brief:**
- **Tujuan:** Pembaca mampu menolak kekeliruan karena kata linear pada nama Möbius.
- **Poin bahasan:** T(0); additivity; division.
- **Definisi & notasi:** peta linear V→V harus menjaga nol; Möbius umumnya tidak.
- **Rumus & prosedur:** uji nol → uji tambah bila perlu → bedakan kategori peta.
- **Contoh & latihan:** Cayley(0)=−1, sehingga bukan peta ℂ-linear maupun ℝ-linear.
- **Batas & asumsi:** Hanya kasus khusus T(z)=az linear kompleks; translasi b≠0 tidak.
- **Keterkaitan:** Merujuk definisi linearitas Buku 09, bukan mengulang pembangunannya.

</details>

</details>

<details>
<summary><strong>Bab 21: Komposisi, tiga titik, dan citra domain Möbius</strong></summary>

**Catatan:** Menggunakan aljabar matriks untuk peta spesifik sambil membatasi geometri pada verifikasi domain dan batas.

<details>
<summary><strong>A. Komposisi sesuai produk matriks</strong></summary>

**Catatan:** Ukuran matriks selalu cocok sehingga urutan harus dijaga lewat arti peta.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung T_A∘T_B dengan urutan benar.
- **Poin bahasan:** AB; numerator; denominator.
- **Definisi & notasi:** T_A(T_B(z))=T_AB(z).
- **Rumus & prosedur:** substitusi pecahan → gabungkan → cocokkan empat koefisien.
- **Contoh & latihan:** T(z)=z+1, S(z)=1/z memberi T∘S=(z+1)/z.
- **Batas & asumsi:** Urutan komposisi kanan lebih dahulu; perluasan ∞ menutup titik khusus.
- **Keterkaitan:** Memakai perkalian Buku 08 dan koefisien Bab 20C.

</details>

<details>
<summary><strong>B. Invers Möbius dari matriks koefisien</strong></summary>

**Catatan:** Membalik setiap entri matriks bukan cara mencari inverse peta.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh inverse fungsi dan titik khususnya.
- **Poin bahasan:** adjugat; faktor skalar; bijective.
- **Definisi & notasi:** T⁻¹(w)=(dw−b)/(−cw+a).
- **Rumus & prosedur:** selesaikan w=T(z) → bandingkan adjugat → cek dua komposisi.
- **Contoh & latihan:** Cayley⁻¹(w)=i(1+w)/(1−w).
- **Batas & asumsi:** Δ≠0; denominator inverse nol dipetakan ke ∞.
- **Keterkaitan:** Menggunakan Bab 20C dan menyiapkan peta tiga titik Bab 21C.

</details>

<details>
<summary><strong>C. Menentukan peta dari tiga pasangan titik</strong></summary>

**Catatan:** Setelah membangun peta, ketiga pasangan tetap diperiksa, bukan hanya dua.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Möbius melalui normalisasi ke 0,1,∞.
- **Poin bahasan:** tiga titik distinct; normalization; inverse.
- **Definisi & notasi:** N(z)=((z−z₁)(z₂−z₃))/((z−z₃)(z₂−z₁)).
- **Rumus & prosedur:** kirim triple asal ke 0,1,∞ → kirim triple target sama → komposisi inverse normalisasi target.
- **Contoh & latihan:** z₁=0,z₂=1,z₃=2 memberi N(z)=z/(2−z).
- **Batas & asumsi:** Tiga input dan tiga output masing-masing berbeda; jika ada ∞ gunakan limit formula.
- **Keterkaitan:** Memakai inverse Bab 21B dan mengantar tugas Bab 22D.

</details>

<details>
<summary><strong>D. Garis dan lingkaran sebagai citra yang diperiksa</strong></summary>

**Catatan:** Garis dapat berubah menjadi lingkaran, jadi tidak memisahkan dua jenis citra secara mutlak.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kapan citra berupa garis atau lingkaran tanpa kursus geometri tambahan.
- **Poin bahasan:** inversion; pole; tergeneralisasi circle.
- **Definisi & notasi:** substitusi inverse pada persamaan garis/lingkaran.
- **Rumus & prosedur:** gunakan w=1/z → ubah persamaan → periksa titik ∞.
- **Contoh & latihan:** Re z=1 dipetakan 1/z ke |w−1/2|=1/2 tanpa w=0 untuk z finite.
- **Batas & asumsi:** Klaim lingkaran lengkap memakai bidang diperluas; geometri mendalam milik cabang Geometri.
- **Keterkaitan:** Memakai titik khusus Bab 20B.

</details>

<details>
<summary><strong>E. Cayley dari setengah-bidang atas ke disk</strong></summary>

**Catatan:** Pengecekan satu titik tidak membuktikan seluruh interior dipetakan ke disk.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan citra interior serta menangani batas yang hilang.
- **Poin bahasan:** modulus quotient; y&gt;0; inverse.
- **Definisi & notasi:** |(z−i)/(z+i)|²=(x²+(y−1)²)/(x²+(y+1)²).
- **Rumus & prosedur:** bandingkan numerator/denominator → buktikan &lt;1 → gunakan inverse untuk onto.
- **Contoh & latihan:** i→0; real axis finite memberi lingkaran unit tanpa 1.
- **Batas & asumsi:** Pole −i di luar setengah-bidang atas; batas bukan bagian domain terbuka.
- **Keterkaitan:** Menyatukan Bab 2, Bab 20B dan inverse Bab 21B.

</details>

</details>

<details>
<summary><strong>Bab 22: Tugas integratif dan audit domain</strong></summary>

**Catatan:** Menguji hasil aljabar, pilihan cabang, syarat kontur dan Möbius tanpa memperluas ke aplikasi luar cakupan.

<details>
<summary><strong>A. Filter akar persatuan pada polinomial</strong></summary>

**Catatan:** Hasil berbasis evaluasi harus cocok dengan penjumlahan koefisien yang lolos.

**Brief:**
- **Tujuan:** Pembaca mampu mengekstrak jumlah koefisien kelas eksponen secara eksak.
- **Poin bahasan:** evaluasi; average; modulo.
- **Definisi & notasi:** ζ=e^(2πi/3), p(z)=1+2z+3z²+4z³+5z⁴; Sᵣ=Σ(j≡r mod 3)aⱼ untuk r=0,1,2.
- **Rumus & prosedur:** gunakan filter Bab 7E: Sᵣ=(1/3)Σ(k=0..2)ζ^(−rk)p(ζ^k) → hitung ketiga kelas → cek jumlahnya p(1).
- **Contoh & latihan:** (S₀,S₁,S₂)=(5,7,3) dan S₀+S₁+S₂=15=p(1).
- **Batas & asumsi:** Jumlah berhingga; faktor ζ^(−rk) diperlukan untuk kelas r≠0.
- **Keterkaitan:** Identitas dan contoh awal dimiliki Bab 7E; tugas ini mengintegrasikan Bab 3 dan Bab 5E untuk tiga kelas modulo 3.

</details>

<details>
<summary><strong>B. Audit akar dan log tanpa evaluasi di cut</strong></summary>

**Catatan:** Penyangkal yang melanggar domain sendiri bukan bukti yang dapat diterima.

**Brief:**
- **Tujuan:** Pembaca mampu memilih penyangkal yang tetap dalam domain cabang.
- **Poin bahasan:** z=e^(3πi/4); z²; principal.
- **Definisi & notasi:** √(z²)=e^(−πi/4)≠z.
- **Rumus & prosedur:** pastikan semua input di D utama → hitung fase → bandingkan.
- **Contoh & latihan:** Log(z²)=−πi/2 sedangkan 2Log z=3πi/2.
- **Batas & asumsi:** Tidak memakai Log analitik utama di −1 yang dikeluarkan dari domain.
- **Keterkaitan:** Menggabungkan Bab 9C–E dengan Bab 10E.

</details>

<details>
<summary><strong>C. Memilih metode kontur dari letak pole</strong></summary>

**Catatan:** Mengganti radius dapat mengubah metode, bukan hanya angka akhir.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi kasus Cauchy, residu, atau tidak sah.
- **Poin bahasan:** interior; boundary; orientasi.
- **Definisi & notasi:** f(z)=1/[z(z−1)].
- **Rumus & prosedur:** untuk radius 1/2,2,1 tentukan letak pole → pilih metode → hitung hanya yang sah.
- **Contoh & latihan:** radius 1/2 memberi −2πi, radius 2 memberi 0, radius 1 mengenai pole.
- **Batas & asumsi:** Kontur positif; kasus pole pada lintasan bukan integral biasa yang otomatis bernilai tertentu.
- **Keterkaitan:** Mengintegrasikan Bab 14–16 dan Bab 19E.

</details>

<details>
<summary><strong>D. Möbius dengan tiga titik dan verifikasi inverse</strong></summary>

**Catatan:** Kesepakatan tiga titik belum cukup ditulis sebagai jawaban tanpa fungsi yang sah.

**Brief:**
- **Tujuan:** Pembaca mampu membangun peta lalu menguji koefisien dan citra.
- **Poin bahasan:** triple; Δ; inverse; ∞.
- **Definisi & notasi:** N(z)=z/(2−z) mengirim 0,1,2 ke 0,1,∞.
- **Rumus & prosedur:** tentukan matriks [1,0;−1,2] → Δ=2 → inverse → cek.
- **Contoh & latihan:** N⁻¹(w)=2w/(1+w), dengan w=−1 dipetakan ∞.
- **Batas & asumsi:** Domain finite dan bidang diperluas dibedakan.
- **Keterkaitan:** Menggunakan Bab 20A–C dan Bab 21B–C.

</details>

<details>
<summary><strong>E. Audit pernyataan analitik yang terlalu luas</strong></summary>

**Catatan:** Koreksi wajib menyatakan alasan, bukan hanya memberi tanda salah.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti klaim salah dengan versi berhipotesis lengkap.
- **Poin bahasan:** derivative; conformal; residue; series.
- **Definisi & notasi:** holomorf tidak berarti derivatif tak nol atau integral loop nol di setiap domain.
- **Rumus & prosedur:** beri penyangkal → sebut hipotesis hilang → rumuskan ulang.
- **Contoh & latihan:** z² tidak konformal di 0; 1/z punya integral loop 2πi; 1/z² residu nol tetapi pole.
- **Batas & asumsi:** Satu contoh sah menolak klaim universal, bukan membuktikan versi baru.
- **Keterkaitan:** Merangkum batas Bab 12, Bab 15, Bab 18 dan Bab 20D.

</details>

<details>
<summary><strong>F. Prasyarat lintas buku dan batas aplikasi</strong></summary>

**Catatan:** Rujukan lintas buku harus menjaga fungsi tiap pembahasan, bukan menyalin bab asal.

**Brief:**
- **Tujuan:** Pembaca mampu merancang jalur baca tanpa mengulang materi pemilik cabang lain.
- **Poin bahasan:** Calculus; Geometri; Buku 11; matrices.
- **Definisi & notasi:** aljabar kompleks → analitik → Möbius; kompleks sebagai skalar untuk eigen.
- **Rumus & prosedur:** tandai kebutuhan limit/deret sebelum analitik → pisahkan penggunaan matriks dari teori spektral.
- **Contoh & latihan:** matriks [0,−1;1,0] mewakili perkalian i; nilai eigen ±i dibahas Buku 11.
- **Batas & asumsi:** Tidak membangun integral vektor real, PDE, FFT, SVD atau teori geometri kompleks mendalam.
- **Keterkaitan:** Menutup Buku 10 sebagai bekal medan dan konjugasi bagi Buku 11.

</details>

</details>
