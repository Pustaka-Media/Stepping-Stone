<h1>Wawancara Teknis: Array, String, dan Hash Map</h1>
<h2>Daftar Bab Buku 22</h2>
<p><strong>Batas Cakupan:</strong> Pola inti wawancara teknis untuk struktur data linear dan asosiatif: analisis BCR &amp; BUD, Hash Map/Set, Two Pointers, Sliding Window, Prefix Sum &amp; Difference Array, manipulasi array in-place, pola String &amp; pencocokan (KMP, Z-Algorithm, Rolling Hash), matriks 2D, Binary Search pada array dan ruang jawaban, Monotonic Stack/Deque, perancangan struktur data wawancara (LRU, LFU, RandomizedSet, Trie), serta studi kasus industri dan simulasi sprint 45 menit. TIDAK membahas teori Dynamic Programming (Buku 08 &amp; Buku 24), Tree/Graph/Rekursi (Buku 11 &amp; Buku 23), atau System Design terdistribusi (Buku 26).</p>
<details>
<summary><h2>Bab 1: Peta Wawancara Teknis & Kerangka Analisis Masalah</h2></summary>
<p><strong>Catatan:</strong> Membekali kandidat dengan alur berpikir sistematis, optimasi BUD, batas BCR, serta pemahaman kompleksitas amortisasi pada array dan string.</p>
<details>
<summary><h3>A. Anatomi Sesi Wawancara Coding (FAANG & Startup Teknologi Indonesia)</h3></summary>
<p><strong>Catatan:</strong> Memetakan alokasi waktu 45 menit wawancara teknis dari klarifikasi masalah hingga pengujian akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membagi waktu sesi wawancara 45 menit secara disiplin dan memahami kriteria penilaian pewawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Sesi 45 menit terbagi rata: 5 menit klarifikasi & contoh, 10 menit desain algoritma & kompleksitas, 20 menit implementasi bersih, 10 menit dry run & edge cases.</li><li>Pewawancara menilai empat pilar: pemecahan masalah, kemampuan coding, komunikasi teknis, dan verifikasi/testing.</li><li>Berpikir keras (thinking out loud) menjelaskan alasan pemilihan struktur data sebelum mengetik satu baris kode pun.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Wawancara coding adalah evaluasi sinkron selama 45–60 menit untuk mengukur kecakapan algoritmik, kejelasan kode, dan kolaborasi kandidat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran waktu ideal: T_total = 5' (klarifikasi) + 10' (desain) + 20' (kode) + 10' (uji) = 45 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan soal berbunyi 'Cari pasangan elemen berjumlah K'. Alih-alih langsung mengetik loop bersarang, kandidat bertanya: (1) apakah array sudah terurut?, (2) bolehkah ada bilangan negatif atau duplikat?, (3) apa yang dikembalikan jika tak ada pasangan? Tiga pertanyaan dalam 2 menit ini menentukan apakah solusi optimalnya Two Pointers O(1) ruang atau Hash Map O(N) ruang. Latihan: Susun 3 pertanyaan klarifikasi untuk soal 'Hapus karakter duplikat dalam string'.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: struktur sesi dan aspek penilaian coding interview; wawancara perilaku (behavioral) dan desain sistem (Buku 26) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi gerbang pembuka Buku 22 dan landasan disiplin menuju kerangka BUD di 1.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menulis kode pada menit pertama tanpa mengonfirmasi tipe masukan, batasan ukuran N, atau asumsi duplikat sehingga seluruh kode harus dirombak di menit ke-25.</p>
</details>
<details>
<summary><h3>B. Kerangka Kerja Sistematis: Clarify, Brute Force, Optimize (BUD), & BCR</h3></summary>
<p><strong>Catatan:</strong> Menggunakan teknik BUD (Bottlenecks, Unnecessary Work, Duplicated Work) dan Best Conceivable Runtime untuk menajamkan solusi naif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan algoritma brute force ke kompleksitas optimal menggunakan analisis BUD dan batas bawah BCR.</p>
<h4>Poin bahasan</h4>
<ul><li>Mulai dari solusi brute force yang jelas benar dan sebutkan kompleksitasnya secara jujur sebelum mengoptimasi.</li><li>Terapkan BUD: cari Bottleneck (bagian paling lambat), Unnecessary Work (perhitungan sia-sia), dan Duplicated Work (kerja berulang).</li><li>Bandingkan kompleksitas saat ini dengan Best Conceivable Runtime (BCR)—batas bawah teoretis berdasarkan ukuran input dan output.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Best Conceivable Runtime (BCR) adalah batas bawah waktu terbaik yang mungkin dicapai suatu masalah karena keharusan membaca input atau menulis output.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika masalah meminta membaca seluruh array berukuran N tanpa pra-syarat terurut, maka BCR ≥ Ω(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan dua array A dan B berukuran N = 10^5, hitung jumlah elemen yang sama. Brute force membandingkan semua pasangan membutuhkan O(N^2) = 10^10 operasi. Bottleneck-nya adalah pencarian elemen A[i] di B dalam O(N). Dengan mengindeks B ke dalam Hash Set (biaya O(N)), pencarian turun jadi O(1) per elemen sehingga total waktu menjadi O(N) — menyamai BCR Ω(N)! Latihan: Mengapa BCR masalah mencetak seluruh pasangan berjumlah K tetap bisa Ω(N^2) pada kasus terburuk?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: teknik BUD dan BCR untuk masalah array/string; teknik Base Case & Build untuk rekursi dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti alur sesi 1.A dan menjadi pola pikir utama sebelum memilih Hash Map di Bab 2. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Skiena, Algorithm Design Manual Ed. 3 (2020) §1.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengoptimasi lebih jauh ketika algoritma sudah mencapai BCR (misalnya mencoba membuat pencarian pada array tak terurut menjadi O(log N) tanpa pra-pemrosesan).</p>
</details>
<details>
<summary><h3>C. Trade-Off Memori vs Waktu & Pemilihan Bahasa Wawancara</h3></summary>
<p><strong>Catatan:</strong> Menimbang pertukaran antara ruang tambahan O(N) dan waktu eksekusi O(N) serta jebakan semantik bahasa pemrograman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi trade-off ruang-waktu dan menghindari jebakan performa bawaan Python, C++, Java, atau Go saat wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Pertukaran klasik: mengorbankan ruang O(N) untuk Hash Map menurunkan waktu pencarian O(N^2) menjadi O(N), atau sebaliknya memakai sorting O(N log N) untuk hemat ruang O(1).</li><li>Pilih satu bahasa yang paling dikuasai pustaka standarnya (misal Python collections.Counter/deque, C++ STL unordered_map, Java HashMap/ArrayDeque).</li><li>Waspadai operasi tersembunyi O(N) seperti slice array arr[i:j] di Python/Go atau penghapusan elemen awal list.pop(0) yang menggeser seluruh elemen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Space–time trade-off adalah keputusan rekayasa untuk mempercepat komputasi dengan menyimpan hasil sementara di memori (atau sebaliknya).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya slice arr[0:k] pada Python/Java: O(k) waktu dan O(k) ruang tambahan; gunakan indeks batas (l, r) agar O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada array N = 10^5, memanggil list.pop(0) di dalam loop while berukuran N memicu pergeseran N + (N-1) + ... + 1 ≈ 5×10^9 operasi (TLE!). Menggantinya dengan collections.deque.popleft() atau indeks pointer l += 1 menurunkan biaya total dari O(N^2) menjadi O(N). Latihan: Sebutkan perbedaan kompleksitas antara set di C++ (RB-Tree O(log N)) dan set di Python (Hash Table O(1) rata-rata)!</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis biaya operasi pustaka standar dalam konteks wawancara; manajemen memori tingkat OS di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan kesadaran biaya bahasa sebelum membahas Dynamic Array di 1.D dan StringBuilder di 1.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §1 & §5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII.</p>
<h4>Kesalahan umum</h4>
<p>Mengira operasi `in` pada Python `list` atau `std::vector` berjalan O(1) seperti `set`, padahal keduanya memindai linier O(N).</p>
</details>
<details>
<summary><h3>D. Kompleksitas Amortisasi pada Dynamic Array (ArrayList / vector / list)</h3></summary>
<p><strong>Catatan:</strong> Memahami alasan penambahan di akhir dynamic array rata-rata O(1) lewat penggandaan kapasitas geometrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan kompleksitas amortisasi O(1) untuk operasi append pada dynamic array dan kapan alokasi ulang terjadi.</p>
<h4>Poin bahasan</h4>
<ul><li>Dynamic array mengalokasikan kapasitas awal kecil, lalu menggandakan kapasitas (faktor 2× atau 1,5×) setiap kali penuh.</li><li>Ketika kapasitas penuh di ukuran 2^k, penyalinan ke blok baru memakan biaya 2^k; namun 2^k - 1 penyisipan sebelumnya berbiaya O(1).</li><li>Total biaya untuk N kali append adalah N + (1 + 2 + 4 + ... + N) &lt; 3N, sehingga rata-rata per operasi tetap O(1) amortisasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompleksitas amortisasi menjamin rata-rata biaya per operasi sepanjang urutan N operasi tetap rendah meskipun sesekali ada lonjakan O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Deret geometrik penyalinan: ∑_{i=0}^{⌊log2 N⌋} 2^i &lt; 2N; biaya amortisasi = (N + 2N) / N = 3 = O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika array dinamis berkapasitas awal 1 menerima 8 elemen berurutan, realokasi terjadi saat menyisipkan elemen ke-2 (salin 1), ke-3 (salin 2), dan ke-5 (salin 4). Total penyalinan = 1 + 2 + 4 = 7 elemen, ditambah 8 penulisan dasar = 15 operasi untuk 8 append (&lt; 2 operasi per append!). Sebaliknya, jika kapasitas hanya ditambah +10 secara tetap (bukan dikali 2), total biaya menjadi O(N^2). Latihan: Mengapa Python/C++ menumbuhkan kapasitas secara eksponensial (×1,5 atau ×2) alih-alih linier (+100)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis agregat penggandaan dynamic array; metode potensial formal telah dibahas pada Buku 01–06.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan mekanika dynamic array ke biaya penyusunan string di 1.E. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut operasi append pada dynamic array selalu O(1) worst-case tanpa membedakan kasus terburuk tunggal O(N) vs O(1) amortisasi.</p>
</details>
<details>
<summary><h3>E. Mengelola Konstruksi String Imutabel (StringBuilder vs Konkatenasi Naif O(N^2))</h3></summary>
<p><strong>Catatan:</strong> Mencegah jebakan kuadratik akibat penggabungan string berulang di dalam loop pada bahasa ber-string imutabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi konkatenasi string O(N^2) dan menggantinya dengan buffer list/StringBuilder O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Pada Java, Python, Go, dan C#, string bersifat imutabel: ekspresi s = s + ch selalu mengalokasikan objek string baru dan menyalin seluruh isi lama.</li><li>Jika loop sepanjang N menggabungkan 1 karakter per iterasi, total karakter yang disalin adalah 1 + 2 + ... + N = N(N+1)/2 = Θ(N^2).</li><li>Kumpulkan potongan ke dalam array/list dinamis (atau StringBuilder di Java / strings.Builder di Go) lalu gabung sekali di akhir dengan join dalam O(N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>String imutabel adalah tipe data teks yang isinya tidak dapat diubah di tempat setelah diciptakan sehingga modifikasi selalu menghasilkan salinan baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konkatenasi naif N langkah: ∑_{k=1}^{N} k = N(N+1)/2 = Θ(N^2); dengan buffer + join: Θ(N) waktu dan ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menggabungkan 50.000 kata berpanjang 5 karakter memakai `res += kata` pada Java atau Go menyalin ~250.000 × 50.000 / 2 ≈ 6,25×10^9 karakter (~beberapa detik). Memakai `StringBuilder` atau `''.join(daftar_kata)` hanya menyalin tepat 250.000 karakter sekali (&lt; 5 ms!). Latihan: Mengapa `s += c` pada C++ `std::string` tetap O(1) amortisasi sedangkan di Java `String` menjadi O(N^2)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: biaya konstruksi string di wawancara; algoritma pencocokan string dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dengan fondasi biaya string sebelum masuk ke Hash Map di Bab 2. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan operator `+=` untuk membangun string hasil di dalam loop wawancara Java/Python sambil mengklaim kompleksitasnya O(N).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Hash Map & Hash Set: Mekanika, Pencarian O(1), & Teknik Komplemen</h2></summary>
<p><strong>Catatan:</strong> Menguasai struktur data paling serbaguna di wawancara teknis untuk memangkas pencarian O(N) menjadi O(1) rata-rata.</p>
<details>
<summary><h3>A. Cara Kerja Hash Table: Fungsi Hash, Load Factor, & Resolusi Tabrakan</h3></summary>
<p><strong>Catatan:</strong> Memahami arsitektur internal Hash Table agar siap menjawab pertanyaan lanjutan pewawancara tentang kasus terburuk O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan konsep hashing, load factor α, chaining vs open addressing, serta kapan rehashing dipicu.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi hash memetakan kunci k ke indeks bucket h(k) mod M dalam waktu O(|k|).</li><li>Tabrakan (collision) diselesaikan lewat Separate Chaining (linked list/tree per bucket) atau Open Addressing (linear/quadratic probing).</li><li>Load factor α = N / M (jumlah elemen dibagi jumlah bucket); ketika α melewati ambang (misal 0,75), tabel di-rehash ke ukuran 2M.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Table adalah struktur data asosiatif yang menyimpan pasangan kunci-nilai dengan waktu akses rata-rata O(1) dan kasus terburuk O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Load factor α = n / m; waktu pencarian rata-rata dengan chaining adalah Θ(1 + α).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Hash Table berukuran M = 8 bucket dengan ambang α = 0,75 mampu menampung maksimal 8 × 0,75 = 6 kunci sebelum rehashing. Ketika kunci ke-7 masuk, kapasitas digandakan menjadi M = 16 dan ke-7 kunci dihitung ulang indeksnya dengan mod 16. Jika dua kunci sama-sama menghasilkan h(k) mod 8 = 3, keduanya disimpan di bucket ke-3 (chaining). Latihan: Mengapa Java 8 mengubah linked list pada bucket yang terlalu panjang (≥ 8 elemen) menjadi Red-Black Tree?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: mekanika konseptual Hash Table yang sering ditanyakan di wawancara; analisis fungsi hash kriptografis di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan fondasi Hash Table (Buku 02) ke pola pemecahan soal wawancara di 2.B–2.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §11.1–§11.4; McDowell, Cracking the Coding Interview Ed. 6 (2015) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menjawab bahwa lookup Hash Map selalu O(1) dalam segala kondisi tanpa menyebutkan syarat fungsi hash yang baik dan kemungkinan kasus terburuk O(N) akibat tabrakan.</p>
</details>
<details>
<summary><h3>B. Pola Komplemen (Two Sum, Pair Sum, & Subarray dengan Hash Set)</h3></summary>
<p><strong>Catatan:</strong> Mengubah pencarian pasangan (a + b = target) menjadi kueri O(1) atas nilai komplemen (target - a) yang sudah terlihat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan pola komplemen satu-lintasan (one-pass Hash Map) dan menghindari pemakaian indeks yang sama dua kali.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk mencari indeks (i, j) dengan nums[i] + nums[j] == target, simpan nilai → indeks di map seen saat iterasi berjalan.</li><li>Pada setiap elemen x = nums[i], hitung komplemen need = target - x; jika need ada di seen, kembalikan [seen[need], i].</li><li>Karena pengecekan dilakukan sebelum menyisipkan nums[i] ke seen, elemen pada indeks i tak akan pernah dipasangkan dengan dirinya sendiri.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola komplemen (complement lookup) mengganti pencarian pasangan bersarang O(N^2) menjadi satu sapuan O(N) dengan menyimpan riwayat elemen sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Two Sum satu-lintasan: O(N) waktu, O(N) ruang tambahan (mengalahkan sorting O(N log N) jika indeks asli wajib dipertahankan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Array nums = [2, 7, 11, 15], target = 9. i=0 (x=2): need = 9-2 = 7 (belum ada di seen) → simpan seen[2]=0. i=1 (x=7): need = 9-7 = 2 → ada di seen[2]=0! Langsung kembalikan [0, 1]. Uji kasus angka sama: nums = [3, 3], target = 6 → i=0 simpan seen[3]=0; i=1 cek need=3 (ada di 0) → kembalikan [0, 1] dengan aman. Latihan: Bagaimana jika target = 6 dan nums = [3, 2, 4]?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencarian pasangan tak terurut menggunakan Hash Map/Set; varian array terurut dibahas di Bab 3.A.</p>
<h4>Keterkaitan</h4>
<p>Penerapan langsung optimasi BUD (Bab 1.B) dan menjadi batu loncatan menuju Prefix Sum + Hash Map di Bab 5.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Skiena, Algorithm Design Manual Ed. 3 (2020) §3.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan seluruh elemen ke Hash Map terlebih dahulu lalu lupa mengecek seen[need] != i sehingga nums[i] = target/2 berpasangan dengan dirinya sendiri.</p>
</details>
<details>
<summary><h3>C. Penghitungan Frekuensi (Frequency Map) & Array Frekuensi Tetap O(1) Ruang</h3></summary>
<p><strong>Catatan:</strong> Memetakan kemunculan elemen dengan Hash Map atau array 26/128 elemen untuk verifikasi anagram dan mayoritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan Frequency Map secara efisien serta menekan kompleksitas ruang menjadi O(1) ketika alfabet terbatas.</p>
<h4>Poin bahasan</h4>
<ul><li>Frequency Map menghitung kemunculan tiap elemen dalam O(N) untuk membandingkan multiset tanpa mengurutkan O(N log N).</li><li>Untuk string huruf kecil ASCII ('a'–'z'), array int freq[26] memakai ruang konstan O(1) dan bebas overhead hashing.</li><li>Teknik satu-array (increment untuk string s, decrement untuk string t) langsung memeriksa apakah semua sel bernilai 0.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Frequency Map adalah pemetaan elemen ke bilangan cacah kemunculannya untuk merepresentasikan struktur multiset secara ringkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan dua string berpanjang N: Sorting O(N log N) vs Frequency Array[26] O(N) waktu dan O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji apakah 'anagram' dan 'nagaram' adalah anagram. Inisialisasi freq[26] = {0}. Pada indeks 0..6: 'a' (+1) dan 'n' (-1), dst. Setelah loop selesai, seluruh 26 sel bernilai 0 → benar anagram! Untuk N = 10^6, array[26] hanya memakai 104 byte memori (O(1)) dan berjalan 10× lebih cepat daripada sorting. Latihan: Kapan array[26] tidak cukup dan kita wajib memakai Hash Map?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penghitungan frekuensi standar; teknik pengelompokan berbasis kunci kanonik dibahas di 2.D.</p>
<h4>Keterkaitan</h4>
<p>Mendasari Window Frequency Counter di Bab 4.A dan 4.D serta Valid Anagram di Bab 7.C. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus entri map saat frekuensi turun ke 0 secara tidak konsisten sehingga perbandingan kesetaraan dua Hash Map `mapA == mapB` gagal karena kunci bernilai 0.</p>
</details>
<details>
<summary><h3>D. Pengelompokan Kunci Kanonik (Group Anagrams & Rabin-Fingerprint Kunci)</h3></summary>
<p><strong>Catatan:</strong> Merancang kunci hash yang invarian terhadap permutasi atau rotasi untuk mengelompokkan item ekuivalen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang kunci kanonik O(K) dan O(K log K) untuk mengelompokkan N item berpanjang maksimal K.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk mengelompokkan anagram, setiap kata harus dipetakan ke satu perwakilan kanonik yang identik bagi semua permutasinya.</li><li>Kunci berurutan (sorted string) membutuhkan O(N · K log K) waktu, sedangkan kunci tuple frekuensi 26-elemen ('#1#0#2...') hanya O(N · K).</li><li>Konsep kunci kanonik berlaku luas: selisih antar huruf berurutan untuk Group Shifted Strings, atau urutan terurut untuk subset.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kunci kanonik (canonical key) adalah representasi unik dan deterministik yang bernilai sama untuk seluruh objek dalam satu kelas ekuivalensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Group Anagrams pada N kata berpanjang rata-rata K: O(N · K log K) via sort kunci, atau O(N · K · 26) = O(NK) via tuple frekuensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Input ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']. Dengan kunci tuple frekuensi (atau string terurut): 'eat', 'tea', 'ate' ketiganya memetakan ke kunci 'aet' (atau tuple (1,0,0,0,1,...,1,...)), masuk ke satu bucket; 'tan' dan 'nat' ke 'ant'; 'bat' ke 'abt'. Hasil: 3 kelompok dalam satu kali sapuan! Latihan: Apa kunci kanonik yang tepat untuk mengelompokkan string hasil geser Caesar ('abc' dan 'bcd')?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan kunci kanonik untuk pengelompokan; Rolling Hash untuk pencarian substring dibahas di Bab 8.D.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Frequency Map (2.C) menjadi kunci komposit Hash Map sebelum membahas jebakan Hash Map di 2.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Laaksonen, Competitive Programmer's Handbook (2018) §4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai array/list mutable sebagai kunci dictionary di Python (memicu TypeError: unhashable type) alih-alih mengonversinya menjadi `tuple` atau `string`.</p>
</details>
<details>
<summary><h3>E. Jebakan Hash Map di Wawancara: Collision DoS, Tipe Mutable, & Overhead Memori</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi risiko tersembunyi di balik O(1) Hash Map dan cara mengantisipasinya di lingkungan produksi maupun kompetisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mengapa Hash Map bisa jatuh ke O(N) atau memakan memori besar serta cara memitigasinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada C++ `unordered_map` atau versi Hash Table lama, pola masukan deterministik (anti-hash test) dapat memaksa seluruh kunci ke 1 bucket → O(N^2) TLE.</li><li>Kunci Hash Map wajib bersifat imutabel dan memiliki `hash`/`equals` konsisten (mengubah objek setelah dimasukkan membuatnya tak terlacak).</li><li>Setiap entri Hash Map menyimpan pointer, hash code, dan overhead bucket (~32–64 byte/entri), jauh lebih boros daripada array datar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Collision DoS (Anti-Hash) adalah serangan masukan buatan yang sengaja memicu banyak tabrakan pada fungsi hash deterministik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika N = 10^5 elemen masuk ke satu bucket akibat tabrakan, N penyisipan menjadi ∑_{i=1}^N i ≈ 5×10^9 operasi = Θ(N^2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kontes atau wawancara C++, `unordered_map&lt;int, int&gt;` dengan kapasitas bucket pangkat 2 atau prima tetap dapat ditembus oleh kelipatan 107897 (atau 126271) sehingga 10^5 penyisipan memakan waktu &gt; 3 detik. Penambahan custom hash acak (seperti SplitMix64 dengan random salt berbasis waktu) mengembalikan waktu ke ~15 ms! Latihan: Mengapa Python `dict` dan Go `map` tahan terhadap anti-hash statis?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: jebakan praktis Hash Map; desain struktur data gabungan berbasis Hash Map (LRU/LFU) dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dengan kesadaran rekayasa sebelum beralih ke teknik pointer bebas-memori tambahan di Bab 3. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tipe `float` sebagai kunci Hash Map pada perhitungan geometri/keuangan tanpa pembulatan atau representasi rasional sehingga selisih presisi 1e-16 gagal cocok.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Teknik Two Pointers pada Array Terurut & Partisi In-Place</h2></summary>
<p><strong>Catatan:</strong> Menggunakan dua penunjuk indeks untuk memecahkan masalah pasangan, penghapusan duplikat, dan partisi dalam waktu O(N) dan ruang O(1).</p>
<details>
<summary><h3>A. Two Pointers Konvergen (Opposite Ends): Two Sum Terurut, Three Sum, & Container With Most Water</h3></summary>
<p><strong>Catatan:</strong> Menggerakkan pointer kiri l dan kanan r saling mendekat berdasarkan sifat monotonik penjumlahan atau luas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan kebenaran pemangkasan ruang pencarian O(N) pada Two Pointers konvergen dan menerapkannya pada 3Sum.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada array terurut menaik, jika arr[l] + arr[r] &lt; target, hanya menaikkan l yang bisa memperbesar jumlah; jika &gt; target, hanya menurunkan r.</li><li>Setiap langkah membuang satu baris atau kolom matriks pasangan sehingga l dan r bergerak maksimal N langkah total → O(N) waktu, O(1) ruang.</li><li>Untuk 3Sum (a + b + c == 0): urutkan array O(N log N), kunci elemen pertama i, lalu jalankan Two Pointers pada [i+1 .. N-1] sambil melewati nilai duplikat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Two Pointers konvergen menempatkan dua indeks di ujung berlawanan (l = 0, r = N - 1) dan mempersempit rentang hingga l ≥ r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Container With Most Water: luas(l, r) = (r - l) · min(h[l], h[r]); selalu geser ujung yang lebih pendek karena lebar pasti menyusut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array terurut [1, 2, 4, 6, 10], target = 8. Awal: l=0 (1), r=4 (10) → 1+10 = 11 &gt; 8 → geser r=3 (6). Cek l=0 (1), r=3 (6) → 1+6 = 7 &lt; 8 → geser l=1 (2). Cek l=1 (2), r=3 (6) → 2+6 = 8 == target! Selesai dalam 3 langkah dengan O(1) ruang tambahan (tanpa Hash Map). Latihan: Mengapa pada Container With Most Water menggeser dinding yang lebih tinggi tidak pernah menghasilkan luas lebih besar?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Two Pointers konvergen pada array terurut atau fungsi monotonik; varian jendela berjalan dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif hemat memori bagi Two Sum Hash Map (Bab 2.B) dan mendasari Trapping Rain Water O(1) di Bab 11.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.1; McDowell, Cracking the Coding Interview Ed. 6 (2015) §16.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melewati elemen duplikat pada 3Sum setelah menemukan solusi valid maupun pada loop luar i sehingga menghasilkan triplet kembar.</p>
</details>
<details>
<summary><h3>B. Two Pointers Searah (Fast–Slow): Menghapus Duplikat & Memindahkan Nol In-Place</h3></summary>
<p><strong>Catatan:</strong> Memisahkan penunjuk baca (fast) dan penunjuk tulis (slow) untuk memodifikasi array in-place dalam satu lintasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis pola writer–reader in-place untuk menyaring atau memampatkan elemen array tanpa alokasi array baru.</p>
<h4>Poin bahasan</h4>
<ul><li>Pointer slow menandai batas akhir wilayah hasil valid [0 .. slow-1], sedangkan pointer fast memindai seluruh array [0 .. N-1].</li><li>Untuk Remove Duplicates dari array terurut (boleh muncul maksimal k kali): terima nums[fast] jika slow &lt; k atau nums[fast] != nums[slow - k].</li><li>Untuk Move Zeroes ke belakang sambil menjaga urutan relatif elemen non-nol: tukar nums[slow] dengan nums[fast] tiap kali nums[fast] != 0.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola Fast–Slow (Writer–Reader) mempertahankan invarian bahwa semua elemen di sebelah kiri slow sudah bersih dan final.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas in-place: O(N) waktu (tepat 1 lintasan) dan O(1) ruang tambahan; stabilitas urutan relatif terjaga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hapus duplikat maksimal 1 kali pada nums = [1, 1, 2, 2, 3]. Awal: slow=1. fast=1 (1 == nums[0]) → lewati; fast=2 (2 != nums[0]) → nums[1]=2, slow=2; fast=3 (2 == nums[1]) → lewati; fast=4 (3 != nums[1]) → nums[2]=3, slow=3. Hasil valid sepanjang 3: [1, 2, 3]. Latihan: Bagaimana mengubah syarat perbandingan jika setiap angka diperbolehkan muncul maksimal 2 kali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemadatan array in-place; algoritma deteksi siklus Fast–Slow Floyd pada linked list/graf fungsional dibahas di Buku 11 & 23.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep pointer searah menuju partisi tiga arah di 3.C dan normalisasi spasi di Bab 7.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §1.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan nums[fast] dengan nums[fast - 1] alih-alih nums[slow - k] saat mengizinkan k duplikat, yang gagal karena nilai di indeks fast - 1 bisa saja sudah tertimpa.</p>
</details>
<details>
<summary><h3>C. Partisi Tiga Arah (Dutch National Flag) & Pengelompokan Paritas In-Place</h3></summary>
<p><strong>Catatan:</strong> Membagi array menjadi tiga wilayah nilai (&lt; pivot, == pivot, &gt; pivot) dalam satu lintasan O(N) dan ruang O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan algoritma Dutch National Flag (Sort Colors) dengan 3 pointer (low, mid, high) tanpa kesalahan swap.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat wilayah invarian: [0..low-1] bernilai 0, [low..mid-1] bernilai 1, [mid..high] belum diperiksa, dan [high+1..N-1] bernilai 2.</li><li>Jika nums[mid] == 0: swap(nums[low], nums[mid]), lalu majukan low++ DAN mid++ (karena elemen dari low pasti bernilai 1).</li><li>Jika nums[mid] == 1: cukup mid++. Jika nums[mid] == 2: swap(nums[mid], nums[high]), lalu turunkan high-- TANPA memajukan mid (elemen baru dari high belum diperiksa!).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dutch National Flag (Edsger Dijkstra) adalah algoritma partisi 3-arah in-place berwaktu linier O(N) dalam tepat satu sapuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap iterasi memajukan mid atau menurunkan high sebesar 1 sehingga total iterasi ≤ N dan total swap ≤ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Urutkan [2, 0, 2, 1, 1, 0]. Awal: low=0, mid=0, high=5. mid=0 (val 2) → swap dengan high=5 (0) → [0,0,2,1,1,2], high=4 (mid tetap 0!). mid=0 (val 0) → swap dengan low=0 → low=1, mid=1. mid=1 (val 0) → low=2, mid=2. mid=2 (val 2) → swap dengan high=4 (1) → [0,0,1,1,2,2], high=3. mid=2 (val 1) → mid=3. mid=3 (val 1) → mid=4 &gt; high → selesai! Hasil: [0, 0, 1, 1, 2, 2]. Latihan: Mengapa mid tidak boleh dimajukan saat menukar dengan high?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: partisi 3-arah satu-lintasan; penerapan partisi ini pada Quickselect dibahas di Bab 14.B.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan teknik pointer 3.B dan menjadi fondasi partisi Quickselect di Bab 14.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §7.</p>
<h4>Kesalahan umum</h4>
<p>Memajukan pointer mid setelah swap(nums[mid], nums[high]) sehingga angka 0 atau 2 yang datang dari posisi high terlewat dan tertinggal di wilayah tengah.</p>
</details>
<details>
<summary><h3>D. Penggabungan Dua Array Terurut dari Belakang (Merge Sorted Array O(1) Extra Space)</h3></summary>
<p><strong>Catatan:</strong> Mengisi ruang kosong di ekor array pertama dari indeks terbesar ke terkecil agar tidak menimpa elemen yang belum dibaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggabungkan dua array terurut ke dalam array pertama secara in-place dalam O(m + n) waktu dan O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Array A berkapasitas m + n memuat m elemen terurut di depan dan n slot kosong di belakang; array B memuat n elemen terurut.</li><li>Mengisi dari depan (indeks 0) akan menimpa elemen A yang belum diproses dan memaksa pergeseran O(m·n).</li><li>Mengisi mundur dari indeks tulis k = m + n - 1 menggunakan p1 = m - 1 dan p2 = n - 1 menjamin elemen terbesar langsung menempati posisi akhir yang aman.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Backward In-Place Merge adalah teknik penggabungan terurut yang menulis dari ujung kanan agar tidak menimpa data masukan di sisi kiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(m + n) waktu, O(1) ruang tambahan; loop berhenti segera setelah p2 &lt; 0 (sisa A sudah di tempat yang tepat).</p>
<h4>Contoh &amp; latihan</h4>
<p>A = [1, 3, 5, 0, 0, 0] (m=3), B = [2, 4, 6] (n=3). p1=2 (5), p2=2 (6), k=5 → tulis 6 (k=4, p2=1). p1=2 (5), p2=1 (4) → tulis 5 (k=3, p1=1). p1=1 (3), p2=1 (4) → tulis 4 (k=2, p2=0). p1=1 (3), p2=0 (2) → tulis 3 (k=1, p1=0). p1=0 (1), p2=0 (2) → tulis 2 (k=0, p2=-1). p2 &lt; 0 → selesai! A = [1, 2, 3, 4, 5, 6]. Latihan: Mengapa sisa elemen A tidak perlu disalin jika B habis lebih dulu?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penggabungan mundur ketika buffer akhir tersedia; penggabungan K array via Heap dibahas di Bab 14.E.</p>
<h4>Keterkaitan</h4>
<p>Pola pengisian mundur ini digunakan kembali secara langsung pada URLify / Replace-and-Remove di Bab 7.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1 & §10; Aziz dkk., Elements of Programming Interviews in Python (2016) §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyalin sisa array B ketika p1 habis lebih dulu (p1 &lt; 0 sementara p2 ≥ 0) sehingga nilai terkecil dari B hilang.</p>
</details>
<details>
<summary><h3>E. Invarian Loop & Pembuktian Ketepatan Pointer agar Bebas Off-by-One</h3></summary>
<p><strong>Catatan:</strong> Menetapkan makna pasti setiap batas indeks (inklusif vs setengah-terbuka) untuk mengeliminasi bug batas loop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan invarian loop sebelum menulis while loop dan menentukan syarat terminasi (l &lt; r vs l ≤ r) secara tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Tetapkan konvensi rentang sejak awal: inklusif [l, r] (terminasi saat l &gt; r atau l == r) vs setengah-terbuka [l, r) (terminasi saat l == r).</li><li>Jika solusi mencari pasangan dua elemen berbeda (seperti Two Sum atau Container), gunakan syarat l &lt; r (berhenti saat bertemu).</li><li>Jika solusi memproses setiap elemen tepat sekali termasuk titik temu (seperti Dutch National Flag atau membalik array / Squares of Sorted Array), periksa apakah l == r masih perlu diproses (l ≤ r).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian loop adalah pernyataan logika tentang wilayah pointer yang selalu bernilai benar sebelum, selama, dan tepat setelah loop berakhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Panjang rentang inklusif [l, r] = r - l + 1; panjang rentang setengah-terbuka [l, r) = r - l.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal Squares of a Sorted Array (misal [-4, -1, 0, 3, 10]), kita membandingkan |nums[l]| dan |nums[r]| lalu mengisi hasil dari k = N - 1 ke 0. Jika memakai `while l &lt; r`, elemen terakhir saat l == r (nilai 0) akan terlewat dan slot hasil[0] tetap 0 secara kebetulan atau salah bila elemen tengahnya 2! Memakai `while l ≤ r` memastikan seluruh N elemen terisi. Latihan: Kapan `while l &lt; r` wajib dipakai alih-alih `while l ≤ r`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: disiplin invarian pointer pada array/string; invarian Binary Search dibahas khusus di Bab 10.A.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan jaring pengaman formal sebelum beralih ke Sliding Window di Bab 4. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §5.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba-coba mengganti `&lt;` menjadi `≤` atau menambah `+1`/`-1` secara acak saat dry run gagal alih-alih memperbaiki definisi wilayah pointer.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Sliding Window Ukuran Tetap & Dinamis</h2></summary>
<p><strong>Catatan:</strong> Menguasai teknik jendela berjalan O(N) untuk masalah subarray dan substring kontinu beserta batas kegagalannya.</p>
<details>
<summary><h3>A. Sliding Window Ukuran Tetap: Jumlah/Rata-rata Maksimum & Anagram Substring</h3></summary>
<p><strong>Catatan:</strong> Mempertahankan jendela berpanjang konstan K dengan menambahkan elemen masuk di kanan dan membuang elemen keluar di kiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Sliding Window ukuran tetap dalam O(N) tanpa menghitung ulang seluruh isi jendela.</p>
<h4>Poin bahasan</h4>
<ul><li>Jendela ukuran tetap K memiliki batas [r - K + 1 .. r]; saat r ≥ K - 1, panjang jendela tepat K.</li><li>Setiap langkah menambah kontribusi nums[r] dan menghapus kontribusi nums[r - K] dalam O(1) (atau O(26) untuk anagram).</li><li>Untuk Find All Anagrams in a String, jaga array frekuensi jendela dan variabel `matches` (0..26) agar pengecekan tiap geser tetap O(1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sliding Window ukuran tetap memelihara agregat subarray/substring berpanjang tepat K secara inkremental sepanjang satu sapuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembaruan jendela jumlah: sum_baru = sum_lama + nums[r] - nums[r - K]; kompleksitas O(N) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari jumlah maksimum subarray berpanjang K = 3 pada [2, 1, 5, 1, 3, 2]. Awal (r=0..2): sum = 2+1+5 = 8 (maks=8). r=3: sum = 8 + 1 - 2 = 7. r=4: sum = 7 + 3 - 1 = 9 (maks=9!). r=5: sum = 9 + 2 - 5 = 6. Total 6 langkah → maksimum 9 pada [5, 1, 3]. Latihan: Bagaimana menjaga variabel `matches` pada Find All Anagrams agar tidak perlu memindai 26 huruf di setiap indeks?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: jendela ukuran tetap K; Sliding Window Maximum memakai Monotonic Deque dibahas di Bab 11.E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Frequency Array (Bab 2.C) dan mengawali pembahasan jendela dinamis di 4.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.2; McDowell, Cracking the Coding Interview Ed. 6 (2015) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser batas kiri jendela pada r == K - 1 sebelum memproses hasil jendela pertama sehingga jendela awal terlewat atau langsung menyusut.</p>
</details>
<details>
<summary><h3>B. Sliding Window Dinamis (Expand–Shrink): Substring Tanpa Karakter Berulang</h3></summary>
<p><strong>Catatan:</strong> Memperlebar batas kanan r untuk mengeksplorasi solusi dan menyusutkan batas kiri l saat kendala dilanggar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan pola Expand–Shrink O(N) serta optimasi lompat indeks terakhir (`last_seen`) untuk Longest Substring Without Repeating Characters.</p>
<h4>Poin bahasan</h4>
<ul><li>Pointer r maju memperluas jendela [l .. r] dan memperbarui status (frekuensi/jumlah) di setiap langkah.</li><li>Selama jendela melanggar aturan (misalnya ada karakter berulang freq[ch] &gt; 1), majukan l untuk membuang karakter kiri hingga valid kembali.</li><li>Optimasi lompat: simpan indeks kemunculan terakhir last[ch]; jika last[ch] ≥ l, langsung lompatkan l = last[ch] + 1 dalam O(1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sliding Window dinamis adalah dua pointer searah yang menjaga sifat validitas jendela secara monotonik (jika [l, r] valid, maka [l+1, r] juga valid).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena l dan r masing-masing bergerak maju maksimal N kali, total iterasi loop dalam + luar adalah ≤ 2N = O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari panjang substring terpanjang tanpa karakter berulang pada s = 'abcabcbb'. r=0 ('a'): [0..0] len 1; r=1 ('b'): len 2; r=2 ('c'): len 3. r=3 ('a'): last['a']=0 ≥ l(0) → lompat l = 0+1 = 1, jendela 'bca' len 3. r=4 ('b'): last['b']=1 ≥ l(1) → l=2, 'cab' len 3. r=5 ('c'): l=3, 'abc' len 3. r=6 ('b'): last['b']=4 ≥ l(3) → l=5, 'cb' len 2. r=7 ('b'): l=7, 'b' len 1. Maksimum = 3! Latihan: Mengapa syarat lompat harus mengecek `last[ch] ≥ l`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: jendela dinamis panjang maksimum; jendela panjang minimum dibahas di 4.D.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan 4.A menuju teknik At-Most-K di 4.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Laaksonen, Competitive Programmer's Handbook (2018) §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggerakkan l = last[ch] + 1 tanpa mengecek `last[ch] ≥ l`, sehingga l bisa mundur ke belakang saat bertemu karakter lama di luar jendela aktif.</p>
</details>
<details>
<summary><h3>C. Sliding Window dengan At-Most-K & Trik Exactly(K) = AtMost(K) - AtMost(K-1)</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah subarray yang memiliki tepat K elemen berbeda atau tepat K bilangan ganjil dengan mereduksinya ke batas atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan rumus Exactly(K) = AtMost(K) - AtMost(K-1) untuk masalah pencacahan subarray berbasis Sliding Window.</p>
<h4>Poin bahasan</h4>
<ul><li>Sliding Window standar kesulitan menghitung tepat K elemen berbeda secara langsung karena menggeser l tidak bersifat monotonik terhadap 'tepat K'.</li><li>Sebaliknya, menghitung jumlah subarray dengan ≤ K elemen berbeda sangat mudah: tiap jendela valid [l..r] menyumbang tepat (r - l + 1) subarray yang berakhir di r.</li><li>Oleh karena itu, jumlah subarray dengan tepat K elemen berbeda sama dengan AtMost(K) - AtMost(K - 1) dalam O(N) total.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Trik At-Most-K mengubah syarat kesamaan non-monotonik ('tepat K') menjadi selisih dua fungsi pencacahan monotonik ('paling banyak K').</p>
<h4>Rumus &amp; prosedur</h4>
<p>Exactly(K) = AtMost(K) - AtMost(K - 1); setiap langkah r pada AtMost(K) menambah (r - l + 1) ke total cacah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung subarray dengan tepat K = 2 angka berbeda pada [1, 2, 1, 2, 3]. AtMost(2): r=0(+1), r=1(+2), r=2(+3), r=3(+4), r=4(buang hingga [2,3] → +2) = 12. AtMost(1): r=0(+1), r=1(+1), r=2(+1), r=3(+1), r=4(+1) = 5. Maka Exactly(2) = 12 - 5 = 7 subarray! (Verifikasi: [1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2] → tepat 7!). Latihan: Apa yang terjadi pada rumus ini jika K = 0?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencacahan subarray dengan syarat monotonik non-negatif; untuk jumlah persis K pada bilangan negatif gunakan Prefix Sum + Hash Map (Bab 5.B).</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan 4.B dengan pola pencacahan dan membandingkannya dengan Prefix Sum + Hash Map di Bab 5.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghitung Exactly(K) dalam satu kali loop Sliding Window tanpa trik AtMost(K) - AtMost(K-1) sehingga kehilangan subarray di dalam jendela yang lebih pendek.</p>
</details>
<details>
<summary><h3>D. Minimum Window Substring: Pelacakan Counter have vs need dalam O(N)</h3></summary>
<p><strong>Catatan:</strong> Membalik pola maksimal menjadi minimal: memperluas kanan sampai syarat terpenuhi, lalu menyusutkan kiri semaksimal mungkin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Minimum Window Substring dalam O(|S| + |T|) memakai dua counter `have` dan `need`.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan frekuensi target T dalam `req` dan jumlah karakter unik yang harus dipenuhi dalam `need = len(req)`.</li><li>Saat jendela diperluas ke kanan, naikkan `have` hanya ketika frekuensi karakter ch di jendela tepat menyamai `req[ch]`.</li><li>Begitu `have == need`, catat panjang minimum lalu susutkan l dari kiri selama `have == need` (turunkan `have` saat frekuensi ch jatuh di bawah `req[ch]`).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimum Window Substring mencari substring terpendek dari S yang memuat seluruh karakter (termasuk multiplisitasnya) dari string target T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(|S| + |T|) waktu (pengecekan validitas O(1) via `have == need` alih-alih membandingkan seluruh isi Hash Map) dan O(|Σ|) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>S = 'ADOBECODEBANC', T = 'ABC' (need = 3). Ekspansi r mencapai indeks 5 ('ADOBEC'): have=3 == need → catat len 6 ('ADOBEC'). Susutkan l=1 ('DOBEC'): 'A' hilang → have=2. Lanjut r hingga indeks 10 ('DOBECODEBA'): have=3 → susutkan l hingga indeks 5 ('CODEBA', len 6). Lanjut r=12 ('C'): susutkan l hingga indeks 9 ('BANC', len 4!). Hasil terpendek = 'BANC'. Latihan: Mengapa kondisi penyusutan memakai `while have == need` alih-alih `while have &gt; need`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Minimum Window Substring dan varian sub-sequence window; string matching eksak KMP/Rabin-Karp dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Puncak pola Sliding Window dinamis sebelum mengevaluasi batas kegagalannya di 4.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; McDowell, Cracking the Coding Interview Ed. 6 (2015) §17.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa apakah jendela sudah valid dengan memindai seluruh isi peta target setiap iterasi sehingga kompleksitas naik menjadi O(|S| · |T|).</p>
</details>
<details>
<summary><h3>E. Batas Kegagalan Sliding Window pada Bilangan Negatif & Alternatifnya</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan syarat mutlak monotonisitas pada Sliding Window dan kapan kandidat harus beralih ke Prefix Sum + Hash Map atau Monotonic Deque.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali secara instan ketika soal subarray tidak dapat diselesaikan dengan Sliding Window biasa karena adanya elemen negatif.</p>
<h4>Poin bahasan</h4>
<ul><li>Sliding Window dinamis bergantung pada sifat monotonik: memperlebar jendela ke kanan selalu menaikkan/menjaga nilai, dan menyusutkan kiri selalu menurunkan/menjaga nilai.</li><li>Jika array memuat bilangan negatif, menambah elemen negatif dapat memperkecil jumlah sehingga jendela yang tampak terlalu besar bisa valid lagi nanti.</li><li>Alternatif wajib: gunakan Prefix Sum + Hash Map untuk target jumlah tepat K (Bab 5.B), atau Prefix Sum + Monotonic Deque untuk shortest subarray with sum ≥ K (Bab 11.E).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat monotonisitas jendela mensyaratkan fungsi evaluasi jendela f([l, r]) bergerak searah terhadap perluasan dan penyusutan batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kasus kontra: array [2, -1, 2], target ≥ 3. Jendela [2, -1] berjumlah 1 &lt; 3 (lanjut), [2, -1, 2] berjumlah 3 ≥ 3; jika ada [-2, 5], membuang 2 dari kiri bisa melanggar aturan penyusutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal: cari jumlah subarray yang jumlahnya tepat K = 3 pada array [1, -1, 3, 0]. Jika memakai Sliding Window: saat di [1, -1, 3] (sum=3), menyusutkan kiri membuang 1 → [-1, 3] (sum=2 &lt; 3), lalu r=3 menambah 0 → [-1, 3, 0] (sum=2), melewatkan [3, 0]! Dengan Prefix Sum + Hash Map (Bab 5.B), semua subarray termasuk [1, -1, 3], [3], [1, -1, 3, 0], dan [3, 0] terhitung tepat 4 buah! Latihan: Mengapa Sliding Window tetap sah pada array yang seluruh elemennya ≥ 0?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis kegagalan Sliding Window pada bilangan negatif; implementasi penggantinya dibahas di Bab 5 dan Bab 11.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung dari Bab 4 menuju Prefix Sum + Hash Map di Bab 5. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.2 & §9.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan Sliding Window pada soal 'Subarray Sum Equals K' ketika batasan masukan mengizinkan bilangan bulat negatif.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Prefix Sum, Difference Array, & Hash Map Akumulatif</h2></summary>
<p><strong>Catatan:</strong> Mengubah kueri rentang statis dan pencarian subarray berjumlah target (termasuk bilangan negatif) menjadi operasi O(1) dan O(N).</p>
<details>
<summary><h3>A. Prefix Sum 1D & Pengecekan Batas O(1) untuk Kueri Rentang Statis</h3></summary>
<p><strong>Catatan:</strong> Menyusun array jumlah awalan berukuran N + 1 dengan sentinel nol di indeks 0 agar rumus rentang seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun array Prefix Sum 1-indexed/sentinel-0 untuk menjawab Q kueri jumlah rentang dalam O(1) per kueri.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisikan pref[0] = 0 dan pref[i + 1] = pref[i] + nums[i] untuk i = 0 .. N - 1.</li><li>Jumlah subarray inklusif [l .. r] (0-indexed) selalu tepat sama dengan pref[r + 1] - pref[l] tanpa percabangan if l == 0.</li><li>Gunakan tipe integer 64-bit jika N ≤ 10^5 dan |nums[i]| ≤ 10^9 agar akumulasi hingga 10^14 tidak overflow.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Sum (jumlah kumulatif awalan) adalah array tambahan di mana elemen ke-i menyimpan jumlah seluruh elemen dari awal hingga posisi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>sum(l, r) = pref[r + 1] - pref[l]. Pra-komputasi: O(N); tiap kueri: O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Array nums = [3, -2, 5, 1]. Bangun pref = [0, 3, 1, 6, 7]. Kueri jumlah rentang [1 .. 3] (-2 + 5 + 1 = 4): pref[3 + 1] - pref[1] = pref[4] - pref[1] = 7 - 3 = 4! Kueri rentang [0 .. 2]: pref[3] - pref[0] = 6 - 0 = 6. Latihan: Mengapa Prefix Sum tidak efisien jika ada banyak pembaruan nilai elemen di tengah jalan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: array statis tanpa update titik; untuk pembaruan titik dinamis gunakan Fenwick/Segment Tree (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi Prefix Sum + Hash Map (5.B), Prefix Modulo (5.C), dan Prefix 2D (5.E). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §9.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.</p>
<h4>Kesalahan umum</h4>
<p>Membuat array pref berukuran N (tanpa sentinel 0 di awal) lalu lupa menangani kasus l == 0 sehingga membaca indeks -1.</p>
</details>
<details>
<summary><h3>B. Prefix Sum + Hash Map: Subarray Sum Equals K (Bilangan Negatif & Nol)</h3></summary>
<p><strong>Catatan:</strong> Memadukan jumlah kumulatif dengan Hash Map frekuensi prefiks untuk menghitung subarray berjumlah tepat K dalam O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Subarray Sum Equals K pada array sembarang (positif, nol, negatif) dalam O(N) waktu dan O(N) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Jumlah subarray (i..j] sama dengan pref[j] - pref[i] == K, yang ekuivalen dengan mencari berapa banyak pref[i] == pref[j] - K di masa lalu.</li><li>Inisialisasi Hash Map count = {0: 1} agar subarray yang dimulai tepat dari indeks 0 (pref[j] == K) ikut terhitung.</li><li>Di tiap indeks: tambahkan count.get(curr_sum - K, 0) ke jawaban LEBIH DULU, baru perbarui count[curr_sum] += 1.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Sum + Hash Map adalah generalisasi pola komplemen (Bab 2.B) pada domain jumlah kumulatif untuk menangani angka negatif dan nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>pref[j] - pref[i] = K ⇔ pref[i] = pref[j] - K; kompleksitas O(N) waktu dan O(N) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array [1, -1, 3, 0], K = 3. Awal: count={0:1}, curr=0, ans=0. i=0 (1): curr=1, cek 1-3=-2 (0) → count={0:1, 1:1}. i=1 (-1): curr=0, cek 0-3=-3 (0) → count={0:2, 1:1}. i=2 (3): curr=3, cek 3-3=0 → ada 2! ans=2, count={0:2, 1:1, 3:1}. i=3 (0): curr=3, cek 3-3=0 → ada 2! ans=4, count={0:2, 1:1, 3:2}. Total 4 subarray valid! Latihan: Apa yang salah jika kita menginisialisasi `count = {}` tanpa `{0: 1}`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencacahan atau panjang terpanjang subarray berjumlah K; jika ditanya subarray terpendek dengan sum ≥ K pada angka negatif, gunakan Monotonic Deque (Bab 11.E).</p>
<h4>Keterkaitan</h4>
<p>Menjawab batas kegagalan Sliding Window di Bab 4.E dan memadukan 2.B dengan 5.A. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Laaksonen, Competitive Programmer's Handbook (2018) §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui count[curr_sum] += 1 sebelum membaca count[curr_sum - K], yang membuat kasus K = 0 selalu menghitung subarray kosong dengan dirinya sendiri.</p>
</details>
<details>
<summary><h3>C. Prefix Sum Modulo & Keseimbangan Biner (Contiguous Array / Habis Dibagi K)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan transformasi nilai (+1/-1) dan sisa bagi modulo untuk mendeteksi keseimbangan atau kelipatan rentang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan masalah Contiguous Array (jumlah 0 dan 1 sama banyak) serta Subarray Sums Divisible by K dalam O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Contiguous Array: ubah setiap 0 menjadi -1 dan 1 tetap +1; subarray seimbang ⇔ jumlah rentang = 0 ⇔ dua posisi memiliki prefix sum sama.</li><li>Subarray habis dibagi K: pref[j] ≡ pref[i] (mod K) berarti selisihnya habis dibagi K.</li><li>Pada bahasa seperti C++/Java di mana sisa bagi bilangan negatif bisa negatif (-1 % 5 == -1), normalisasi dengan ((rem % K) + K) % K.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Normalisasi modulo prefix memetakan seluruh prefix sum ke kelas residu {0, 1, ..., K-1} untuk mendeteksi rentang kelipatan K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sisa ter-normalisasi: rem = ((curr_sum % K) + K) % K; untuk panjang terpanjang, simpan indeks PERTAMA kemunculan tiap sisa di Hash Map.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array biner [0, 1, 0, 1, 1] → ubah 0 menjadi -1: [-1, 1, -1, 1, 1]. Simpan first_idx = {0: -1}. i=0: sum=-1, first[-1]=0. i=1: sum=0 → sudah ada di -1 → panjang 1 - (-1) = 2! i=2: sum=-1 → sudah ada di 0 → panjang 2 - 0 = 2. i=3: sum=0 → panjang 3 - (-1) = 4! i=4: sum=1, first[1]=4. Panjang maksimum = 4 ([0, 1, 0, 1]). Latihan: Bagaimana mencari panjang subarray terpanjang yang jumlahnya habis dibagi 5 pada array [-3, 1, 2, -2, 5]?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: transformasi nilai biner dan kongruensi modulo satu-dimensi; teorema bilangan lanjut dibahas di Buku 12/25.</p>
<h4>Keterkaitan</h4>
<p>Varian khusus dari 5.B yang sering muncul di wawancara Google dan Meta. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Laaksonen, Competitive Programmer's Handbook (2018) §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa indeks kemunculan pertama pada Hash Map saat mencari panjang subarray terpanjang, padahal kita harus mempertahankan indeks paling awal agar panjang j - i maksimal.</p>
</details>
<details>
<summary><h3>D. Prefix Product Without Self (Left-Right Pass) dalam O(1) Ruang Tambahan</h3></summary>
<p><strong>Catatan:</strong> Menghitung hasil kali seluruh elemen kecuali indeks ke-i tanpa operator pembagian menggunakan dua sapuan kiri dan kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Product of Array Except Self dalam O(N) waktu dan O(1) ruang tambahan (di luar array output).</p>
<h4>Poin bahasan</h4>
<ul><li>Menggunakan pembagian total_product / nums[i] gagal total saat ada angka 0 di dalam array dan melanggar larangan pembagian.</li><li>Hasil untuk indeks i adalah (hasil kali semua elemen di kiri i) × (hasil kali semua elemen di kanan i).</li><li>Sapuan 1 (kiri ke kanan) mengisi array output `ans[i]` dengan prefix product; sapuan 2 (kanan ke kiri) mengalikan `ans[i]` dengan variabel tunggal `suffix`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Left–Right Pass adalah teknik dua sapuan berlawanan arah yang menggabungkan agregat prefiks dan sufiks ke dalam satu array keluaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>ans[i] = (∏_{j &lt; i} nums[j]) · (∏_{j &gt; i} nums[j]); kompleksitas O(N) waktu dan O(1) ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Input nums = [1, 2, 3, 4]. Sapuan kiri (pref=1): ans[0]=1 (pref=1), ans[1]=1 (pref=2), ans[2]=2 (pref=6), ans[3]=6 (pref=24) → ans = [1, 1, 2, 6]. Sapuan kanan (suff=1): i=3 ans[3]*=1 (6, suff=4); i=2 ans[2]*=4 (8, suff=12); i=1 ans[1]*=12 (12, suff=24); i=0 ans[0]*=24 (24). Hasil akhir: [24, 12, 8, 6]. Latihan: Bagaimana hasil pola ini jika array input adalah [-1, 1, 0, -3, 3]?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penggabungan prefiks-sufiks pada array 1D; teknik serupa untuk Trapping Rain Water dibahas di Bab 11.D.</p>
<h4>Keterkaitan</h4>
<p>Memperluas ide prefiks (5.A) ke kombinasi prefiks–sufiks tanpa pembagian. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §5.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan dua array tambahan `left[N]` dan `right[N]` padahal soal meminta optimalisasi ruang O(1) di luar array jawaban.</p>
</details>
<details>
<summary><h3>E. Difference Array untuk Pembaruan Rentang Batch & Prefix Sum 2D</h3></summary>
<p><strong>Catatan:</strong> Memproses ribuan pembaruan penjumlahan rentang [l, r] + val dalam O(1) per update serta mengekstrak jumlah submatriks 2D dalam O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan Difference Array untuk update rentang offline dan rumus inklusi-eksklusi pada Prefix Sum 2D.</p>
<h4>Poin bahasan</h4>
<ul><li>Difference Array diff[N+1]: untuk menambah val pada seluruh [l..r], cukup lakukan diff[l] += val dan diff[r + 1] -= val dalam O(1).</li><li>Setelah seluruh Q update selesai, jalankan satu kali prefix sum pada diff dalam O(N) untuk mendapatkan nilai akhir setiap indeks.</li><li>Prefix Sum 2D: P[r][c] = A[r-1][c-1] + P[r-1][c] + P[r][c-1] - P[r-1][c-1], dan jumlah submatriks memakai inklusi-eksklusi serupa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Difference Array adalah kebalikan dari Prefix Sum yang merekam selisih antar elemen bertetangga sehingga pembaruan rentang menjadi dua operasi titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah submatriks (r1, c1)..(r2, c2) (0-indexed, P 1-indexed): P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Array 5 elemen awal [0, 0, 0, 0, 0]. Update 1: tambah +10 pada [1..3] → diff[1]+=10, diff[4]-=10. Update 2: tambah +5 pada [2..4] → diff[2]+=5, diff[5]-=5. Isi diff[0..4] = [0, 10, 5, 0, -10]. Jalankan prefix sum: [0, 10, 15, 15, 5] — tepat dalam O(1) per update! Latihan: Mengapa pada rumus Prefix Sum 2D suku terakhir +P[r1][c1] harus ditambahkan kembali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pembaruan batch offline (Difference Array) dan kueri 2D statis; update-kueri interaktif online dibahas pada Segment Tree (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dengan menghubungkan Prefix Sum ke aplikasi interval (Bab 6.D) dan Matriks 2D (Bab 9). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §9.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalokasikan diff berukuran N + 1 sehingga akses diff[r + 1] saat r == N - 1 memicu IndexError.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Manipulasi Array In-Place, Siklik, & Interval Dasar</h2></summary>
<p><strong>Catatan:</strong> Menguasai trik manipulasi indeks in-place O(1) ruang, voting mayoritas, penggabungan interval, dan permutasi leksikografis.</p>
<details>
<summary><h3>A. Rotasi Array In-Place via Tiga Pembalikan (Three-Reversal Trick) O(1) Space</h3></summary>
<p><strong>Catatan:</strong> Menggeser array ke kanan sejauh K langkah dalam O(N) waktu dan O(1) memori tambahan lewat tiga kali operasi reverse.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merotasi array ke kiri atau ke kanan sejauh K langkah secara in-place menggunakan tiga pembalikan rentang.</p>
<h4>Poin bahasan</h4>
<ul><li>Selalu reduksi K = K % N terlebih dahulu agar K ≥ N atau K = 0 ditangani dengan aman.</li><li>Untuk rotasi ke kanan K langkah: (1) balik seluruh array [0..N-1], (2) balik K elemen pertama [0..K-1], (3) balik sisanya [K..N-1].</li><li>Metode ini lebih sederhana dan ramah cache dibanding metode Juggling Siklik (GCD(N, K)) dengan kompleksitas identik O(N) waktu, O(1) ruang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Three-Reversal Trick memanfaatkan sifat involusi pembalikan (reverse(reverse(A)) = A) untuk menukar dua blok berdampingan AB menjadi BA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(A^R B^R)^R = BA; kompleksitas tepat 2N pertukaran = O(N) waktu dan O(1) ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rotasi kanan K = 3 pada [1, 2, 3, 4, 5, 6, 7] (N=7): (1) balik semua → [7, 6, 5, 4, 3, 2, 1]; (2) balik 3 elemen depan [0..2] → [5, 6, 7, 4, 3, 2, 1]; (3) balik sisanya [3..6] → [5, 6, 7, 1, 2, 3, 4]. Cocok! Latihan: Bagaimana urutan tiga pembalikan jika diminta rotasi ke KIRI sejauh K langkah?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: rotasi array 1D in-place; rotasi matriks 2D 90° dibahas di Bab 9.B.</p>
<h4>Keterkaitan</h4>
<p>Pola pembalikan berpasangan ini dipakai langsung pada Reverse Words in a String di Bab 7.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5; Bentley, Programming Pearls Ed. 2 (1999) §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan K %= N sebelum memanggil reverse(0, K - 1) ketika K &gt; N sehingga terjadi akses indeks di luar batas array.</p>
</details>
<details>
<summary><h3>B. Cyclic Sort & Index-as-Hash-Map (First Missing Positive & Find All Duplicates)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan indeks array sendiri [0..N-1] sebagai tabel hash implisit untuk bilangan bulat dalam rentang 1..N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan First Missing Positive dalam O(N) waktu dan O(1) ruang dengan menempatkan angka v ke indeks v - 1.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk array berukuran N yang berisi angka dalam rentang 1..N, jawaban First Missing Positive pasti berada di [1 .. N + 1].</li><li>Teknik Cyclic Sort: selama 1 ≤ nums[i] ≤ N dan nums[i] != nums[nums[i] - 1], tukar nums[i] ke posisi rumahnya nums[i] - 1.</li><li>Setelah selesai, pindai dari i = 0..N-1; indeks pertama di mana nums[i] != i + 1 mengembalikan i + 1 (atau N + 1 jika semua cocok).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Index-as-Hash-Map memanfaatkan fakta bahwa setiap nilai valid v ∈ [1..N] memiliki slot unik pada indeks v - 1 di dalam array masukan itu sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap swap menempatkan minimal 1 angka ke posisi finalnya, sehingga total swap maksimal N dan total waktu O(N) dengan O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Input [3, 4, -1, 1] (N = 4). i=0 (val 3): tukar ke indeks 2 (-1) → [-1, 4, 3, 1]. i=0 (-1 ≤ 0, lewati). i=1 (val 4): tukar ke indeks 3 (1) → [-1, 1, 3, 4]. Sekarang di i=1 ada val 1! Tukar ke indeks 0 (-1) → [1, -1, 3, 4]. i=2 (val 3 == 2+1), i=3 (val 4 == 3+1). Pindai: indeks 1 tidak bernilai 2 → First Missing Positive = 2! Latihan: Mengapa syarat loop wajib memakai `nums[i] != nums[nums[i] - 1]` alih-alih `nums[i] != i + 1`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: modifikasi array in-place saat nilai berada di rentang 1..N; jika array read-only gunakan Floyd Cycle Detection (Find Duplicate Number).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan cara menghilangkan kebutuhan Hash Set (Bab 2) pada domain indeks terbatas 1..N. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §17.</p>
<h4>Kesalahan umum</h4>
<p>Memakai kondisi `while nums[i] != i + 1` tanpa memeriksa apakah elemen target sudah bernilai sama (`nums[i] != nums[nums[i] - 1]`), yang memicu infinite loop saat ada duplikat.</p>
</details>
<details>
<summary><h3>C. Mayoritas Elemen (Boyer–Moore Voting Algorithm) & Generalisasi N/3</h3></summary>
<p><strong>Catatan:</strong> Menemukan elemen dominan berfrekuensi &gt; ⌊N/2⌋ (atau &gt; ⌊N/3⌋) dalam satu lintasan tanpa Hash Map.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Boyer–Moore Voting Algorithm dalam O(N) waktu dan O(1) ruang serta memahami verifikasi pasca-voting.</p>
<h4>Poin bahasan</h4>
<ul><li>Ide inti: setiap pasangan dua elemen berbeda saling meniadakan (mengurangi count); elemen berfrekuensi &gt; N/2 pasti tersisa di akhir.</li><li>Pertahankan `cand` dan `count`: jika count == 0 pilih elemen saat ini sebagai `cand`; naikkan count bila sama, turunkan bila beda.</li><li>Untuk generalisasi &gt; ⌊N/3⌋, maksimal hanya ada 2 kandidat; gunakan dua pasang (cand1, cnt1) dan (cand2, cnt2) lalu wajib lakukan 1 sapuan verifikasi akhir.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Boyer–Moore Majority Vote Algorithm (1981) adalah algoritma streaming O(N) waktu dan O(1) ruang untuk menemukan elemen mayoritas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimal jumlah elemen dengan frekuensi &gt; ⌊N / k⌋ adalah k - 1 (untuk k=2 → 1 kandidat; untuk k=3 → 2 kandidat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Input [2, 2, 1, 1, 1, 2, 2] (N=7, mayoritas &gt; 3). i=0: cand=2, cnt=1; i=1: cnt=2; i=2: cnt=1; i=3: cnt=0; i=4: cand=1, cnt=1; i=5: cnt=0; i=6: cand=2, cnt=1. Hasil kandidat akhir = 2 (terbukti muncul 4 kali &gt; 3,5). Jika input tidak dijamin punya mayoritas (misal [1, 2, 3]), kandidat akhir adalah 3 sehingga sapuan verifikasi wajib dilakukan! Latihan: Mengapa pada versi N/3 kita harus mengecek `x == cand1` dan `x == cand2` sebelum mengecek `cnt1 == 0`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Boyer–Moore untuk N/2 dan N/3; generalisasi Heavy Hitters streaming (Misra–Gries) cukup disebut sebagai perluasan.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan masalah frekuensi tanpa Frequency Map (Bab 2.C) dalam ruang konstan O(1). Sumber: Boyer & Moore (1991), Automated Reasoning; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan kandidat hasil voting N/3 secara langsung tanpa memverifikasi ulang apakah kemunculan aslinya benar-benar &gt; ⌊N/3⌋.</p>
</details>
<details>
<summary><h3>D. Penggabungan & Penyisipan Interval (Merge Intervals & Meeting Rooms I/II)</h3></summary>
<p><strong>Catatan:</strong> Mengurutkan interval berdasarkan titik awal atau memisahkan garis waktu mulai–selesai untuk mendeteksi tumpang tindih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggabungkan interval bertumpang tindih dan menghitung jumlah ruang rapat minimum (overlap maksimum) dalam O(N log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Merge Intervals: urutkan interval berdasarkan `start` menaik; interval baru tumpang tindih dengan interval terakhir `res[-1]` jika `start ≤ res[-1].end`.</li><li>Insert Interval pada daftar yang sudah terurut: kumpulkan semua yang berakhir sebelum `new.start`, gabung semua yang tumpang tindih, lalu salin sisanya dalam O(N).</li><li>Meeting Rooms II (maksimum rapat serentak): urutkan array `starts` dan `ends` terpisah dengan two pointers, atau pakai Min-Heap waktu selesai.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua interval tertutup [a, b] dan [c, d] bertumpang tindih jika dan hanya jika max(a, c) ≤ min(b, d).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penggabungan dua interval tumpang tindih: [min(a, c), max(b, d)]; kompleksitas didominasi sorting O(N log N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Meeting Rooms II untuk jadwal [[0, 30], [5, 10], [15, 20]]. starts = [0, 5, 15], ends = [10, 20, 30]. i=0 (0 &lt; 10) → ruang=1 (j=0); i=1 (5 &lt; 10) → ruang=2 (j=0); i=2 (15 ≥ 10) → satu rapat selesai (j=1, tetap ruang=2). Maksimum ruang serentak = 2! Latihan: Bagaimana hasilnya untuk interval bersentuhan tepat di ujung seperti [[1, 4], [4, 5]] pada Merge Intervals vs Meeting Rooms?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: interval 1D statis pada wawancara; interval tree dinamis untuk kueri titik online mengacu ke Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Difference Array (Bab 5.E) untuk koordinat interval besar atau tak diskret. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §13; Laaksonen, Competitive Programmer's Handbook (2018) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menulis `res[-1].end = curr.end` saat menggabungkan interval tanpa mengambil `max(res[-1].end, curr.end)`, yang memotong interval ketika interval baru berada sepenuhnya di dalam interval lama (misal [1, 10] dan [2, 5]).</p>
</details>
<details>
<summary><h3>E. Next Permutation & Pembelian-Penjualan Saham (Greedy Array)</h3></summary>
<p><strong>Catatan:</strong> Menemukan permutasi leksikografis berikutnya secara in-place serta pola pelacakan nilai minimum sejauh ini (min_so_far).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan algoritma Next Permutation dalam O(N) dan Best Time to Buy and Sell Stock I & II.</p>
<h4>Poin bahasan</h4>
<ul><li>Next Permutation 3 langkah: (1) cari pivot i terbesar dari kanan di mana nums[i] &lt; nums[i+1]; (2) cari j terbesar di kanan i dengan nums[j] &gt; nums[i] lalu swap; (3) balik ekor [i+1 .. N-1].</li><li>Jika tidak ada pivot (array menurun penuh), langkah (3) langsung membalik seluruh array ke permutasi terkecil.</li><li>Buy & Sell Stock I (1 transaksi): lacak `min_price` sejauh ini dan maksimalkan `price - min_price`; Stock II (banyak transaksi): jumlahkan semua kenaikan positif `max(0, p[i] - p[i-1])`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Next Permutation mengubah susunan array secara in-place ke urutan leksikografis terkecil yang lebih besar daripada susunan saat ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Next Permutation & Stock I/II: O(N) waktu dan O(1) ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari Next Permutation dari [1, 3, 5, 4, 2]. (1) Dari kanan: 5&gt;4&gt;2 menurun, titik turun pertama adalah i=1 (nums[1]=3 &lt; 5). (2) Elemen paling kanan &gt; 3 di ekor [5, 4, 2] adalah j=3 (nums[3]=4). Tukar 3 dan 4 → [1, 4, 5, 3, 2]. (3) Balik ekor [5, 3, 2] menjadi [2, 3, 5] → hasil akhir [1, 4, 2, 3, 5]! Latihan: Mengapa ekor [i+1 .. N-1] selalu dijamin terurut menurun sebelum dibalik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: permutasi leksikografis dan transaksi saham rakus (Stock I/II); varian saham berkendala cooldown atau maksimal K transaksi menggunakan DP dibahas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 dengan menggabungkan pembalikan ekor (6.A) dan transisi ke pola String di Bab 7. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.6 & §5.10; Narayana Pandita / Knuth TAOCP Vol. 4A §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan ekor [i+1 .. N-1] dengan `sort()` O(N log N) pada Next Permutation padahal ekor tersebut sudah terurut menurun sehingga cukup `reverse()` O(N).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Pola Inti String: Palindrom, Anagram, & Pemrosesan Karakter</h2></summary>
<p><strong>Catatan:</strong> Menguasai manipulasi string paling sering diujikan: ekspansi palindrom, pembalikan kata, bijeksi pola, kompresi, dan parsing angka.</p>
<details>
<summary><h3>A. Pengecekan & Ekspansi Palindrom dari Pusat (Expand Around Center)</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi palindrom alfanumerik serta menemukan Longest Palindromic Substring tanpa tabel DP 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan ekspansi dari pusat untuk palindrom ganjil dan genap dalam O(N^2) waktu dan O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Valid Palindrome alfanumerik: gunakan Two Pointers dari kedua ujung, lewati karakter non-alfanumerik, dan bandingkan huruf kecil.</li><li>Untuk Longest Palindromic Substring, setiap string berpanjang N memiliki tepat 2N - 1 pusat potensial (N pusat ganjil di i dan N-1 pusat genap di antara i dan i+1).</li><li>Ekspansi dari pusat memakan ruang O(1), jauh lebih hemat memori daripada DP tabel O(N^2) yang dibahas di Buku 24.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Palindrom adalah string yang dibaca sama dari depan maupun belakang setelah mengabaikan atau menyertakan aturan tanda baca tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Expand Around Center: O(N^2) waktu, O(1) ruang tambahan (atau O(N) via algoritma Manacher).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari Longest Palindromic Substring pada s = 'babad'. Pusat ganjil i=1 ('a'): cek (0='b', 2='b') → sama! Cek (-1, 3) → stop, panjang 3 ('bab'). Pusat ganjil i=2 ('b'): cek (1='a', 3='a') → sama! Panjang 3 ('aba'). Pusat genap tak ada yang cocok. Hasil: 'bab' (panjang 3) dalam O(1) ruang! Latihan: Mengapa jumlah pusat palindrom untuk string berpanjang N adalah 2N - 1?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Two Pointers palindrom dan Expand Around Center; DP Palindromic Subsequence dibahas di Buku 24 dan algoritma Manacher O(N) disebut ringkas.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Two Pointers (Bab 3.A) pada string dan menghemat ruang dibanding DP Buku 24. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §6.5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §1.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa pusat ganjil expand(i, i) dan lupa memanggil expand(i, i + 1) sehingga palindrom berpanjang genap seperti 'cbbd' ('bb') terlewat.</p>
</details>
<details>
<summary><h3>B. Pembalikan Kata dalam Kalimat In-Place & Normalisasi Spasi (URLify / Trim)</h3></summary>
<p><strong>Catatan:</strong> Membalik urutan kata tanpa split() tambahan dan mengganti spasi secara mundur dalam array karakter berukuran cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membalik urutan kata dalam kalimat secara in-place O(1) ruang dan melakukan URLify dua-sapuan.</p>
<h4>Poin bahasan</h4>
<ul><li>Reverse Words in-place: (1) bersihkan spasi berlebih dengan pola writer–reader (Bab 3.B), (2) balik seluruh array karakter, (3) balik tiap kata satu per satu.</li><li>URLify (ganti ' ' menjadi '%20'): sapuan 1 hitung jumlah spasi untuk menentukan panjang akhir; sapuan 2 isi mundur dari ekor (pola Bab 3.D).</li><li>Teknik ini wajib dikuasai untuk bahasa dengan string/buffer mutable seperti C/C++ atau array karakter.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>In-Place Word Reversal menerapkan prinsip involusi ganda (membalik keseluruhan lalu membalik per segmen) untuk menukar urutan blok kata tak sama panjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Panjang akhir URLify = panjang_asli + 2 × jumlah_spasi; kompleksitas O(N) waktu, O(1) ruang tambahan pada char array.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalimat ['t','h','e',' ','s','k','y'] (7 char): (1) balik semua → ['y','k','s',' ','e','h','t']; (2) balik kata 1 ('yks' → 'sky') dan kata 2 ('eht' → 'the') → ['s','k','y',' ','t','h','e'] ('sky the')! Untuk URLify 'Mr John' (7 char, 1 spasi): panjang baru = 7 + 2(1) = 9, isi mundur dari indeks 8 menghasilkan 'Mr%20John'. Latihan: Apa yang terjadi jika URLify diisi dari depan ke belakang?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: manipulasi buffer karakter in-place; fungsi split/join tingkat tinggi dipakai bila ruang O(N) diizinkan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan pola Fast–Slow (Bab 3.B), Backward Merge (Bab 3.D), dan Three-Reversal (Bab 6.A). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §6.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalik kata terakhir setelah loop mencapai akhir string karena tidak ada spasi penutup di belakang kata terakhir.</p>
</details>
<details>
<summary><h3>C. Validasi Anagram, Isomorphic Strings, & Word Pattern (Bijection Map)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemetaan satu-ke-satu (bijeksi) dua arah antara dua string atau antara karakter pola dan daftar kata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan pengecekan Isomorphic Strings dan Word Pattern memakai dua peta pemetaan (bijection) agar bebas konflik.</p>
<h4>Poin bahasan</h4>
<ul><li>Satu Hash Map saja tidak cukup untuk menguji isomorfisme karena dua kunci berbeda (misal 'a' dan 'b') bisa saja memetakan ke nilai yang sama ('x').</li><li>Wajib gunakan dua peta (`s2t` dan `t2s`) atau simpan posisi kemunculan terakhir masing-masing karakter lalu pastikan keduanya identik.</li><li>Untuk Word Pattern, pastikan juga panjang pola sama dengan jumlah kata hasil pemisahan spasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua string s dan t bersifat isomorfik jika terdapat fungsi bijektif (satu-ke-satu dan pada) yang memetakan setiap karakter di s ke karakter di t.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validitas bijeksi: untuk tiap i, (s[i] ∈ s2t ⇒ s2t[s[i]] == t[i]) ∧ (t[i] ∈ t2s ⇒ t2s[t[i]] == s[i]); kompleksitas O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji s = 'badc', t = 'baba'. i=0: 'b'↔'b'. i=1: 'a'↔'a'. i=2: 'd' belum ada di s2t, tetapi 'b' sudah ada di t2s dan t2s['b'] = 'b' ≠ 'd'! Langsung kembalikan False. Jika hanya memakai 1 map `s2t`, i=2 akan salah mengizinkan 'd'→'b'. Latihan: Bagaimana cara mengecek Isomorphic Strings menggunakan satu array indeks kemunculan terakhir tanpa Hash Map?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemetaan karakter/kata bijektif; validasi anagram lanjutan dan pengelompokan merujuk Bab 2.C–2.D.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Frequency Map (Bab 2.C) ke pemetaan struktural dua arah. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa peta satu arah `s → t` sehingga pemetaan banyak-ke-satu lolos sebagai valid.</p>
</details>
<details>
<summary><h3>D. Kompresi String (Run-Length Encoding), Look-and-Say, & String Multiplication</h3></summary>
<p><strong>Catatan:</strong> Mengemas pengulangan karakter berurutan secara in-place dan mengalikan dua bilangan bulat raksasa dalam bentuk string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan String Compression in-place dan perkalian dua string angka berpanjang ribuan digit.</p>
<h4>Poin bahasan</h4>
<ul><li>Run-Length Encoding (RLE) in-place: pakai dua pointer baca-tulis; hanya tulis digit hitungan jika count &gt; 1 (misal ['a','a','b'] → ['a','2','b']).</li><li>Look-and-Say: baca blok karakter identik berturut-turut pada suku ke-n untuk membangun suku ke-(n+1) dengan StringBuilder.</li><li>Multiply Strings: hasil kali dua angka berpanjang M dan N memiliki maksimal M + N digit; simpan hasil perkalian digit `d1 * d2` ke `res[i + j + 1]` dan carry ke `res[i + j]`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Run-Length Encoding (RLE) mengganti rentetan karakter identik berurutan dengan pasangan (karakter, jumlah pengulangan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkalian digit `num1[i] × num2[j]` menyumbang ke posisi `p1 = i + j` (puluhan/carry) dan `p2 = i + j + 1` (satuan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalikan '123' × '45' (M=3, N=2 → array `res` ukuran 5 = [0,0,0,0,0]). i=2 ('3'), j=1 ('5'): 3×5=15 → p1=3, p2=4 → res=[0,0,0,1,5]. Setelah seluruh 6 pasangan digit dijumlahkan ke posisi masing-masing dan carry dirapikan, diperoleh [0, 5, 5, 3, 5] → buang nol di depan → '5535' (cocok dengan 123 × 45 = 5.535!). Latihan: Apa yang harus dilakukan jika salah satu string input adalah '0'?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: RLE, Look-and-Say, dan perkalian sekolah dasar O(MN); perkalian FFT/Karatsuba O(N log N) dibahas di Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan StringBuilder (Bab 1.E) dan pola writer–reader (Bab 3.B). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §5 & §6.</p>
<h4>Kesalahan umum</h4>
<p>Menulis angka hitungan &gt; 9 pada RLE sebagai satu karakter tunggal alih-alih memecahnya per digit ('1', '2' untuk 12).</p>
</details>
<details>
<summary><h3>E. Rotasi String, One-Edit-Away, & Konversi Integer–String (atoi Edge Cases)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa rotasi string dalam O(N), mendeteksi jarak edit maksimal 1, serta menangani overflow 32-bit pada string-to-integer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengecek rotasi string via s2 in (s1 + s1), One-Edit-Away dalam O(N) tanpa DP, dan mengimplementasikan myAtoi yang aman.</p>
<h4>Poin bahasan</h4>
<ul><li>String Rotation: string B adalah rotasi dari A jika dan hanya jika len(A) == len(B) dan B merupakan substring dari A + A.</li><li>One-Edit-Away (insert/remove/replace ≤ 1): jika |len(A) - len(B)| &gt; 1 langsung False; jalankan dua pointer dari depan dan izinkan maksimal 1 ketidaksamaan.</li><li>atoi: buang spasi depan, baca tanda +/-, akumulasi digit sambil mengecek batas INT_MAX (2^31 - 1 = 2147483647) dan INT_MIN (-2147483648) SEBELUM mengalikan 10.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak edit 1 (One-Edit-Away) berarti dua string dapat disamakan dengan paling banyak satu penyisipan, penghapusan, atau penggantian karakter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek overflow sebelum `res = res * 10 + d`: `res &gt; INT_MAX // 10` atau (`res == INT_MAX // 10` dan `d &gt; 7`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji rotasi: A = 'erbottlewat', B = 'waterbottle'. len(A)==len(B)==11. A + A = 'erbottlewaterbottlewat', dan 'waterbottle' muncul tepat di indeks 8..18 → True! Uji One-Edit-Away: 'pale' vs 'ple' → beda di indeks 1 ('a' vs 'l'), majukan hanya pointer string lebih panjang ('pale' → 'l'), sisa 'le' == 'le' → True! Latihan: Mengapa syarat `len(A) == len(B)` wajib dicek sebelum menguji `B in (A + A)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kasus khusus jarak edit ≤ 1 dan parsing integer; Edit Distance umum (Levenshtein) menggunakan DP 2D dibahas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menyambung trik rotasi (Bab 6.A) ke domain string dan menyiapkan validasi teks di 7.F. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan `res = res * 10 + digit` terlebih dahulu pada C++/Java lalu mengecek overflow setelah nilainya sudah wrap-around menjadi negatif.</p>
</details>
<details>
<summary><h3>F. Pola Validasi Angka, IP Address, & Pembersihan Teks di Wawancara</h3></summary>
<p><strong>Catatan:</strong> Merancang state machine sederhana atau aturan parsing deterministik untuk validasi format string ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memvalidasi IPv4/IPv6 dan string angka (Valid Number) dengan aturan batas yang bersih tanpa regex rumit.</p>
<h4>Poin bahasan</h4>
<ul><li>Validasi IPv4: harus terpecah tepat 4 segmen oleh '.', tiap segmen panjang 1..3 digit tanpa leading zero (kecuali '0'), dan nilai 0..255.</li><li>Validasi IPv6: harus terpecah tepat 8 segmen oleh ':', tiap segmen panjang 1..4 karakter heksadesimal (0-9, a-f, A-F).</li><li>Valid Number (e.g. '-12.3e+4'): lacak 3 flag boolean (`seen_digit`, `seen_dot`, `seen_exp`) dan pastikan tanda +/- hanya muncul di awal atau tepat setelah 'e'/'E'.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Finite State Validation memeriksa keabsahan sintaks string dalam satu sapuan O(N) berdasarkan transisi flag status yang diperbolehkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan IPv4 per segmen s: `1 ≤ len(s) ≤ 3`, semua digit, `(len(s) == 1 or s[0] != '0')`, dan `0 ≤ int(s) ≤ 255`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji Valid Number pada '1e': i=0 ('1') → seen_digit=True; i=1 ('e') → seen_exp=True, reset seen_digit=False! Setelah loop berakhir, return seen_digit → False (karena tak ada angka setelah 'e'!). Uji IPv4 '192.168.01.1': segmen ke-3 adalah '01' (len 2, diawali '0') → ditolak! Latihan: Mengapa banyak pewawancara melarang penggunaan `try-catch int()` atau `regex` pada soal Valid Number?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: validasi format standar wawancara tanpa bergantung pada engine regex; desain parser kompilator penuh di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dengan ketelitian parsing sebelum beralih ke pencocokan pola substring tingkat lanjut di Bab 8. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §6; Skiena, Algorithm Design Manual Ed. 3 (2020) §3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa me-reset `seen_digit = False` saat bertemu 'e' atau 'E' sehingga string cacat seperti '12e' lolos sebagai angka valid.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Pencarian Pola Substring: KMP, Z-Algorithm, & Rolling Hash</h2></summary>
<p><strong>Catatan:</strong> Memecahkan pencocokan pola dan pencarian substring berulang dalam waktu linier O(N + M) menggunakan LPS, Z-array, dan Rabin-Karp.</p>
<details>
<summary><h3>A. Pencocokan String Naif O(NM) vs Pengenalan Kapan Butuh Algoritma Linear</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kasus terburuk pencocokan naif pada teks berulang dan memutuskan kapan KMP/Rolling Hash diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kasus yang cukup diselesaikan pencocokan naif vs kasus wajib O(N + M) di wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencocokan naif menggeser pola P satu langkah setiap kali gagal, memicu waktu O(N · M) pada teks berulang (misal T='aaaa...ab', P='aa...ab').</li><li>Pada wawancara, jika M ≤ 100 dan N ≤ 10^4, solusi naif atau `find()` sering diterima sebagai tahap awal, namun untuk N, M ≥ 10^5 akan TLE.</li><li>Algoritma linier (KMP, Z-Algorithm, Rolling Hash) menghindari mundurnya pointer teks T dengan memanfaatkan struktur prefiks pola P.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>String Matching mencari seluruh indeks kemunculan pola P berpanjang M di dalam teks T berpanjang N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas terburuk naif: (N - M + 1) · M = Θ(NM); batas bawah optimal: Ω(N + M).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada teks T = 'aaaaaaaaab' (N = 10) dan pola P = 'aaab' (M = 4): pencocokan naif mencocokkan 'aaa' lalu gagal di 'b' pada setiap posisi i = 0..5, melakukan 6×4 + 4 = 28 perbandingan karakter. Jika N = 10^5 dan M = 5×10^4, jumlah perbandingan melonjak menjadi ~2,5×10^9 (TLE!). Latihan: Mengapa fungsi `str.find` di Python/C++ standar tetap berisiko kuadratik pada kasus tertentu jika tidak memakai Two-Way Algorithm?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis batas naif dan kriteria pemilihan algoritma linear; detail KMP dan Z-Algorithm dibahas di 8.B–8.C.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani soal manipulasi string dasar (Bab 7) menuju pencocokan pola O(N+M) di 8.B–8.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §32.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan slicing `T[i : i + M] == P` di Python dengan mengira kompleksitasnya O(1), padahal ia mengalokasikan slice O(M) di tiap indeks sehingga tetap O(NM).</p>
</details>
<details>
<summary><h3>B. Algoritma Knuth-Morris-Pratt (KMP): Tabel LPS / Prefix Function π dalam O(N+M)</h3></summary>
<p><strong>Catatan:</strong> Membangun tabel Longest Proper Prefix which is also Suffix (LPS) agar pointer teks T tidak pernah mundur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung array LPS (π) pola P dalam O(M) serta menggunakannya untuk mencari pola atau periode berulang string.</p>
<h4>Poin bahasan</h4>
<ul><li>lps[i] menyimpan panjang proper prefix terpanjang dari P[0..i] yang sekaligus menjadi suffix dari P[0..i].</li><li>Saat terjadi ketidakcocokan di posisi pola j &gt; 0, cukup lompat ke j = lps[j - 1] tanpa memundurkan pointer teks i.</li><li>Aplikasi bonus wawancara: string S tersusun dari pengulangan substring jika len = N - lps[N - 1] membagi habis N (dan lps[N - 1] &gt; 0).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi prefiks π[i] (atau lps[i]) menyatakan panjang awalan sejati terpanjang dari P[0..i] yang juga merupakan akhiran dari P[0..i].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas KMP: O(M) membangun tabel LPS + O(N) pemindaian teks = O(N + M) waktu dan O(M) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung LPS untuk P = 'ABABCABAB': lps[0]=0 ('A'), lps[1]=0 ('AB'), lps[2]=1 ('ABA'→'A'), lps[3]=2 ('ABAB'→'AB'), lps[4]=0 ('ABABC'), lps[5]=1 ('A'), lps[6]=2 ('AB'), lps[7]=3 ('ABA'), lps[8]=4 ('ABAB'). Pada S = 'ababab' (N=6), lps[5] = 4, periode = 6 - 4 = 2 membagi habis 6 → terbukti pengulangan 'ab' sebanyak 3 kali! Latihan: Mengapa saat membangun LPS kita memakai `while j &gt; 0 and P[i] != P[j]: j = lps[j - 1]`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: KMP dan deteksi pengulangan string (Repeated Substring Pattern); multi-pattern Aho–Corasick dibahas ringkas di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan pencocokan pola deterministik O(N+M) sebagai pembanding Z-Algorithm (8.C) dan Rabin-Karp (8.D). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §32.4; Laaksonen, Competitive Programmer's Handbook (2018) §26.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa saat P[i] != P[j] dan j &gt; 0, kita harus memakai `while` (bukan `if` tunggal) untuk menurunkan j = lps[j - 1] hingga cocok atau j == 0.</p>
</details>
<details>
<summary><h3>C. Z-Algorithm: Array Z untuk Pencocokan Pola & Deteksi Periode String</h3></summary>
<p><strong>Catatan:</strong> Menghitung panjang kecocokan terpanjang antara setiap akhiran S[i..] dan awalan S[0..] menggunakan Z-box [L, R].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonstruksi Z-array dalam O(N) dan menyelesaikan pencarian pola dengan trik penggabungan P + '#' + T.</p>
<h4>Poin bahasan</h4>
<ul><li>Z[i] adalah panjang Longest Common Prefix (LCP) antara string S dan akhiran S[i .. N-1] (untuk i ≥ 1).</li><li>Pertahankan Z-box [L, R] paling kanan yang diketahui cocok dengan prefiks S[0 .. R-L]; jika i ≤ R, inisialisasi Z[i] = min(R - i + 1, Z[i - L]) sebelum ekspansi.</li><li>Untuk mencari P di T: bangun S = P + '#' + T (dengan '#' tak ada di alfabet); setiap indeks i dengan Z[i] == len(P) adalah posisi cocok!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Z-Algorithm menghitung seluruh nilai LCP antara prefiks utama string dan setiap sufiksnya dalam waktu linier via pemanfaatan jendela [L, R].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(N + M) waktu dan ruang karena R hanya bergerak maju maksimal |S| kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung Z-array untuk S = 'aabxaab': Z[0]=0 (konvensi). i=1 ('a'): cocok 1 → Z[1]=1, box [1,1]. i=2 ('b'): Z[2]=0. i=3 ('x'): Z[3]=0. i=4 ('aab'): cocok 3 → Z[4]=3, box [4,6]. i=5: i ≤ 6 → Z[5] = min(6-5+1, Z[5-4]) = min(2, Z[1]) = 1! i=6: min(1, Z[2]) = 0. Hasil: [0, 1, 0, 0, 3, 1, 0]. Latihan: Bagaimana cara memakai Z-array untuk menentukan Shortest Palindrome dengan membalik S?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Z-array untuk pencocokan pola dan Shortest Palindrome; Suffix Array O(N log N) dibahas di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Alternatif KMP (8.B) yang lebih intuitif untuk kueri LCP prefiks. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §26.3; Gusfield, Algorithms on Strings, Trees, and Sequences (1997) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai karakter pemisah '#' yang ternyata muncul di dalam teks T sehingga Z[i] melampaui panjang P atau menyatukan dua segmen.</p>
</details>
<details>
<summary><h3>D. Polynomial Rolling Hash (Rabin-Karp): Pencarian Pola & Longest Duplicate Substring</h3></summary>
<p><strong>Catatan:</strong> Memetakan substring ke bilangan bulat modulo prima agar kesetaraan dua substring dapat diuji dalam O(1) setelah O(N) pra-komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung rolling hash jendela geser maupun prefix hash array untuk membandingkan sembarang substring dalam O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Polynomial Rolling Hash: H(S[0..k-1]) = (∑_{i=0}^{k-1} val(S[i]) · B^{k-1-i}) mod M, dengan basis B (misal 31 atau 131) dan modulo prima besar M (misal 10^9 + 7).</li><li>Saat jendela berpanjang L bergeser dari i ke i+1: H_baru = ((H_lama - val(S[i]) · B^{L-1}) · B + val(S[i+L])) mod M.</li><li>Digabung dengan Binary Search atas panjang L, Rolling Hash memecahkan Longest Duplicate Substring dalam O(N log N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rolling Hash adalah fungsi hash aljabar yang nilai jendela barunya dapat diperbarui dari nilai jendela sebelumnya dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prefix hash: h[i+1] = (h[i] · B + val(S[i])) mod M; hash rentang [l..r]: (h[r+1] - h[l] · B^{r-l+1}) mod M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan B = 10, M = 10^9 + 7, angka digit langsung ('1'→1, '2'→2, ...), teks '31415', L = 2. Awal '31': H = 3×10 + 1 = 31. Geser 1 langkah ke '14': buang '3'×10^1 → (31 - 30) = 1; kali 10 tambah 4 → 1×10 + 4 = 14! Setiap geser hanya 3 operasi aritmetika O(1). Latihan: Mengapa pada pemetaan huruf 'a'..'z' kita disarankan memakai 'a'→1 (bukan 'a'→0)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Rabin-Karp dan Longest Duplicate Substring; teori kriptografi hash di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Sliding Window (Bab 4.A) dengan aljabar modulo dan Binary Search (Bab 10.D). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §32.2; Laaksonen, Competitive Programmer's Handbook (2018) §26.2.</p>
<h4>Kesalahan umum</h4>
<p>Memetakan 'a' ke nilai 0 sehingga string 'a', 'aa', dan 'aaa' semuanya menghasilkan nilai hash 0 yang bertabrakan.</p>
</details>
<details>
<summary><h3>E. Mitigasi Tabrakan Hash (Double Hashing & Verifikasi Eksak) dalam Wawancara</h3></summary>
<p><strong>Catatan:</strong> Menghindari false positive akibat Birthday Paradox pada Rolling Hash dengan verifikasi karakter langsung atau dua pasang (B, M).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung probabilitas tabrakan hash (Birthday Paradox) dan mengimplementasikan Double Hashing.</p>
<h4>Poin bahasan</h4>
<ul><li>Dengan 1 modulo M = 10^9 + 7 dan K = 10^5 substring, ekspektasi jumlah tabrakan λ ≈ K^2 / (2M) ≈ 10^10 / (2·10^9) = 5, sehingga peluang terjadinya minimal satu tabrakan mencapai 1 - e^{-5} ≈ 99,3% (hampir pasti bertabrakan!).</li><li>Pada Rabin-Karp pencarian satu pola P, wajib lakukan verifikasi karakter eksak `T[i..i+M-1] == P` ketika hash cocok (peluang tabrakan per posisi hanya 1/M).</li><li>Pada Longest Duplicate Substring yang membandingkan 10^5 substring sekaligus, gunakan Double Hashing dengan dua pasang (B1, M1) dan (B2, M2) sehingga ruang hasil M1·M2 ≈ 10^18.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Double Hashing menggunakan sepasang nilai hash independen (h1, h2) dengan dua basis dan dua modulo prima besar berbeda untuk menekan peluang tabrakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peluang tabrakan di antara K item pada ruang M (Birthday Paradox): P ≈ K^2 / (2M). Untuk K=10^5, M=10^18 ⇒ P ≈ 5×10^{-9}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika soal meminta membandingkan 50.000 substring berpanjang 1.000 dan kita memakai satu hash 32-bit mod 10^9+7, K^2/(2M) = 2,5×10^9 / (2×10^9) &gt; 1 → sangat berisiko salah! Memakai pasangan (B1=131, M1=10^9+7) dan (B2=137, M2=10^9+9) sebagai tuple (h1, h2) menjaga keakuratan sekaligus tetap O(1) per geseran. Latihan: Mengapa pada C++/Java kita harus memakai tipe 64-bit saat mengalikan `h * B` sebelum `% M`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: mitigasi tabrakan pada Rolling Hash wawancara; teknik anti-hack basis acak di luar cakupan inti.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dengan keandalan produksi sebelum masuk ke manipulasi Matriks 2D di Bab 9. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §26.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §32.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan satu modulo 32-bit tanpa verifikasi eksak maupun Double Hashing saat membandingkan puluhan ribu substring sekaligus.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Matriks 2D sebagai Array Multidimensi</h2></summary>
<p><strong>Catatan:</strong> Menguasai penelusuran spiral, rotasi in-place, penandaan nol O(1) ruang, pencarian tangga terurut, dan encoding state bitwise.</p>
<details>
<summary><h3>A. Penelusuran Spiral (Spiral Matrix) & Diagonal Traversal Tanpa Bug Batas</h3></summary>
<p><strong>Catatan:</strong> Menggunakan empat batas menyusut (top, bottom, left, right) serta pemetaan kunci diagonal (r - c dan r + c).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis Spiral Matrix pada matriks persegi panjang M×N tanpa duplikasi elemen di baris/kolom tunggal terakhir.</p>
<h4>Poin bahasan</h4>
<ul><li>Spiral Matrix: pertahankan 4 batas `top=0, bottom=M-1, left=0, right=N-1` dengan loop `while top ≤ bottom and left ≤ right`.</li><li>Setelah menyapu ke kanan (`top++`) dan ke bawah (`right--`), WAJIB cek `if top ≤ bottom` sebelum menyapu ke kiri, dan `if left ≤ right` sebelum ke atas.</li><li>Diagonal Traversal: seluruh sel pada diagonal utama yang sama berbagi nilai `r - c`, sedangkan anti-diagonal yang sama berbagi `r + c`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Boundary Shrinking adalah teknik penelusuran matriks berlapis dari kulit terluar ke pusat dengan mempersempit 4 indeks pembatas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Spiral & Diagonal Traversal: tepat O(M · N) waktu dan O(1) ruang tambahan (di luar array output).</p>
<h4>Contoh &amp; latihan</h4>
<p>Matriks 1×3: [[1, 2, 3]] (top=0, bottom=0, left=0, right=2). Sapu kanan: ambil [1, 2, 3], lalu `top++` → top=1 &gt; bottom=0. Sapu bawah (range(1, 1) kosong), `right--` → right=1. Jika lupa mengecek `if top ≤ bottom` sebelum sapu kiri, loop akan mencetak [2, 1] lagi secara ganda! Latihan: Pada matriks 3×3, sel mana saja yang memiliki kunci anti-diagonal `r + c == 2`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: traversal terstruktur 2D tanpa algoritma graf; penelusuran pulau/komponen 2D via BFS/DFS dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Memperluas manipulasi indeks 1D (Bab 3 & 6) ke dimensi 2D sebelum rotasi matriks di 9.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.18; McDowell, Cracking the Coding Interview Ed. 6 (2015) §1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan penjaga `if top ≤ bottom` dan `if left ≤ right` pada dua arah terakhir sehingga matriks non-persegi (seperti 3×4 atau 1×5) mencetak elemen ganda.</p>
</details>
<details>
<summary><h3>B. Rotasi Matriks 90° In-Place (Transpose + Reverse)</h3></summary>
<p><strong>Catatan:</strong> Merotasi matriks N×N searah maupun berlawanan arah jarum jam dalam O(N^2) waktu dan O(1) ruang dengan dua operasi elementer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Rotate Image 90° searah maupun berlawanan jarum jam secara in-place.</p>
<h4>Poin bahasan</h4>
<ul><li>Rotasi 90° searah jarum jam (clockwise): (1) Transpose matriks (`swap(M[i][j], M[j][i])` untuk `j &gt; i`), lalu (2) balik setiap baris (`reverse(M[i])`).</li><li>Rotasi 90° berlawanan jarum jam (counter-clockwise): (1) Transpose matriks, lalu (2) balik setiap kolom (atau balik tiap baris dulu baru transpose).</li><li>Cara alternatif: rotasi 4-sel per lapisan luar ke dalam `M[i][j] ← M[N-1-j][i] ← ...`, tetapi Transpose + Reverse jauh lebih bebas bug indeks saat wawancara.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Transpose + Reverse mendekomposisi transformasi geometri rotasi 90° menjadi refleksi diagonal utama diikuti refleksi vertikal/horizontal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemetaan posisi clockwise 90°: `(r, c) → (c, N - 1 - r)`; kompleksitas O(N^2) waktu dan O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Matriks 2×2: [[1, 2], [3, 4]]. Langkah 1 Transpose (tukar M[0][1] dan M[1][0]): [[1, 3], [2, 4]]. Langkah 2 Balik tiap baris: [[3, 1], [4, 2]] — tepat terputar 90° searah jarum jam! Uji rumus: sel (0, 0)=1 pindah ke (0, 2-1-0)=(0, 1). Latihan: Mengapa loop transpose wajib memakai `for j in range(i + 1, N)` dan bukan `range(0, N)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: rotasi in-place matriks persegi N×N; rotasi matriks M×N menghasilkan matriks baru N×M dalam O(MN) ruang.</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi Three-Reversal Trick (Bab 6.A) ke matriks 2D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §5.19.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan transpose atas seluruh sel `(i, j)` dari `0..N-1` sehingga setiap elemen tertukar dua kali dan matriks kembali ke posisi awal.</p>
</details>
<details>
<summary><h3>C. Set Matrix Zeroes dalam O(1) Ruang Tambahan (Baris-0 & Kolom-0 sebagai Penanda)</h3></summary>
<p><strong>Catatan:</strong> Menghindari alokasi array penanda O(M + N) dengan meminjam baris pertama dan kolom pertama matriks sebagai flag.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Set Matrix Zeroes dalam O(MN) waktu dan O(1) ruang tanpa merusak status asli sel sudut M[0][0].</p>
<h4>Poin bahasan</h4>
<ul><li>Solusi O(M + N) menyimpan himpunan baris dan kolom yang bernilai 0; untuk O(1) ruang, gunakan `M[i][0]` dan `M[0][j]` sebagai penanda.</li><li>Karena sel pojok `M[0][0]` dipakai bersama oleh baris-0 dan kolom-0, pisahkan satu variabel boolean khusus `col0_zero` (atau `row0_zero`).</li><li>Sapuan 1 (maju): tandai baris-0, kolom-0, dan `col0_zero`; Sapuan 2 (isi bagian dalam `[1..M-1][1..N-1]` lebih dulu, baru baris-0 dan kolom-0 terakhir).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>In-Place Header Marking menggunakan baris dan kolom terluar matriks sendiri sebagai bitset penanda status tanpa memori tambahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(M · N) waktu, O(1) ruang tambahan (hanya 1–2 variabel boolean).</p>
<h4>Contoh &amp; latihan</h4>
<p>Matriks [[1, 1, 1], [1, 0, 1], [1, 1, 1]]. Sel (1, 1) == 0 → set penanda M[1][0] = 0 dan M[0][1] = 0, sedangkan `col0_zero = False` (karena M[i][0] awalnya 1 semua). Sapuan kedua mengisi bagian dalam: (1, 2) melihat M[1][0]==0 → jadi 0; (2, 1) melihat M[0][1]==0 → jadi 0; (2, 2) tetap 1. Baris-0 tidak nol (M[0][0]==1), kolom-0 tidak nol (`col0_zero==False`). Hasil: [[1,0,1],[0,0,0],[1,0,1]]. Latihan: Mengapa sapuan kedua tidak boleh menimpa baris-0 dan kolom-0 sebelum sel dalam selesai diisi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penandaan in-place pada matriks integer; jika nilai matriks terbatas (misal positif saja), nilai sentinel negatif juga bisa dipakai (namun rentan jika 0/negatif sah).</p>
<h4>Keterkaitan</h4>
<p>Penerapan ide Index-as-Hash-Map (Bab 6.B) pada struktur 2D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `M[0][0]` untuk menandai baris-0 sekaligus kolom-0 tanpa variabel terpisah sehingga nol di kolom-0 ikut menghapus seluruh baris-0.</p>
</details>
<details>
<summary><h3>D. Validasi Sudoku 9×9 & Pencarian pada Matriks Terurut Baris-Kolom (Staircase Search)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keabsahan papan Sudoku dalam satu sapuan dan mencari elemen pada matriks terurut per baris & kolom dalam O(M + N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan koordinat kotak 3×3 Sudoku dengan `(r // 3) * 3 + (c // 3)` serta menerapkan Staircase Search dari pojok kanan-atas.</p>
<h4>Poin bahasan</h4>
<ul><li>Valid Sudoku: cukup 1 kali sapuan atas 81 sel; tiap sel terisi diuji terhadap 3 set/bitmask: `rows[r]`, `cols[c]`, dan `boxes[(r // 3) * 3 + (c // 3)]`.</li><li>Staircase Search (Search a 2D Matrix II, tiap baris terurut & tiap kolom terurut): mulai dari pojok kanan-atas `(0, N - 1)` (atau kiri-bawah).</li><li>Di pojok kanan-atas: jika `val &gt; target` buang seluruh kolom (`c--`); jika `val &lt; target` buang seluruh baris (`r++`) → total maksimal M + N langkah!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Staircase Search adalah pencarian berjalan dari pojok saddle-point matriks terurut baris-kolom di mana dua arah gerak memiliki efek berlawanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks blok 3×3 Sudoku: `box_id = (r // 3) * 3 + (c // 3)`; Staircase Search: O(M + N) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari target = 15 pada matriks [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]. Mulai dari kanan-atas (0, 3)=11: 11 &lt; 15 → turun r=1 (12): 12 &lt; 15 → turun r=2 (16): 16 &gt; 15 → geser kiri c=2 (9): 9 &lt; 15 → turun r=3 (14): 14 &lt; 15 → turun r=4 (keluar batas) → False! Selesai dalam 5 perbandingan! Latihan: Mengapa Staircase Search gagal jika kita memulai dari pojok kiri-atas `(0, 0)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: validasi Sudoku dan pencarian matriks terurut baris-kolom; Sudoku Solver berbasis Backtracking dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pemetaan Hash/Bitmask (Bab 2) dan pemangkasan Two Pointers (Bab 3.A) ke matriks 2D. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.17 & §11; McDowell, Cracking the Coding Interview Ed. 6 (2015) §10.</p>
<h4>Kesalahan umum</h4>
<p>Memulai Staircase Search dari pojok kiri-atas (0, 0) atau kanan-bawah (M-1, N-1), di mana kedua tetangga sama-sama lebih besar atau sama-sama lebih kecil sehingga tak bisa memilih arah.</p>
</details>
<details>
<summary><h3>E. Game of Life In-Place Menggunakan State Encoding Bitwise</h3></summary>
<p><strong>Catatan:</strong> Menyimpan status lama dan status baru secara serentak dalam satu integer sel menggunakan bit ke-0 dan bit ke-1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memperbarui matriks keadaan secara serempak (simultaneous update) secara in-place O(1) ruang dengan state encoding.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembaruan papan serentak gagal jika nilai sel langsung ditimpa karena tetangga berikutnya membutuhkan nilai asli sebelum berubah.</li><li>Solusi 2-bit encoding: bit-0 (`cell & 1`) menyimpan status LAMA (0 atau 1), dan bit-1 (`cell &gt;&gt; 1`) menyimpan status BARU.</li><li>Selama sapuan 1, baca tetangga dengan `M[nr][nc] & 1` dan tulis status baru ke bit-1 (`M[r][c] |= 2`); pada sapuan 2, geser kanan `M[r][c] &gt;&gt;= 1`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bitwise State Encoding memanfaatkan bit-bit tak terpakai pada tipe integer sel untuk menyimpan transisi `(lama, baru)` dalam O(1) ruang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kode transisi 2-bit: 00 (0→0), 01 (1→0), 10 (0→1), 11 (1→1). Baca lama: `val & 1`; ekstrak baru: `val &gt;&gt; 1`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sel (r, c) bernilai awal 1 (hidup) memiliki 2 tetangga hidup (tetap hidup → status baru 1): set bit-1 menjadi `1 | 2 = 3` (biner `11`). Sel tetangga lain membaca `(3 & 1) == 1` sehingga tetap melihat status lama sel (r, c)! Jika suatu sel awalnya 0 (mati) dan punya tepat 3 tetangga hidup, ia menjadi `0 | 2 = 2` (biner `10`, terbaca lama `(2 & 1) == 0`). Setelah sapuan 2 (`&gt;&gt;= 1`), 3→1 dan 2→1. Latihan: Bagaimana solusi jika papan Game of Life berukuran tak hingga (sparse board)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: simultaneous update in-place pada matriks terbatas; papan tak hingga memakai Hash Set koordinat sel hidup (Bab 2).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dengan trik encoding in-place sebelum masuk ke Binary Search di Bab 10. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §5.</p>
<h4>Kesalahan umum</h4>
<p>Membaca langsung `M[nr][nc] == 1` saat menghitung tetangga hidup padahal sel yang sudah diproses kini bernilai 2 atau 3.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Binary Search pada Array Terurut & Ruang Jawaban</h2></summary>
<p><strong>Catatan:</strong> Menguasai Binary Search bebas bug batas, varian array terotasi, hingga Binary Search on Answer pada fungsi biaya monotonik.</p>
<details>
<summary><h3>A. Binary Search Klasik, Lower/Upper Bound, & Pencegahan Overflow (l + r) // 2</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan kebingungan batas `l ≤ r` vs `l &lt; r` dengan memilih satu template invarian yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Binary Search standar, Lower Bound (elemen pertama ≥ target), dan Upper Bound (&gt; target) tanpa infinite loop.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencegahan overflow 32-bit di C++/Java: selalu hitung `mid = l + (r - l) // 2` alih-alih `(l + r) // 2`.</li><li>Template Lower Bound (pertama yang memenuhi kondisi `check(mid)`): inisialisasi `l = 0, r = N` (atau `ans = N` pada [0..N-1]); jika `check(mid)` benar, simpan `ans = mid` dan geser `r = mid - 1`, else `l = mid + 1`.</li><li>Lower Bound mencari indeks pertama `nums[i] ≥ target`, sedangkan Upper Bound mencari indeks pertama `nums[i] &gt; target` (berguna untuk First and Last Position).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lower Bound adalah posisi paling kiri di array terurut di mana nilai target dapat disisipkan tanpa merusak keterurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(log N) waktu (maksimal ⌈log2(N + 1)⌉ perbandingan) dan O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari rentang posisi angka 8 pada [5, 7, 7, 8, 8, 10]. Lower Bound(8): indeks 3; Upper Bound(8): indeks 5 (posisi nilai 10). Maka rentang indeks angka 8 adalah `[3, 5 - 1] = [3, 4]` dan jumlah kemunculannya = `5 - 3 = 2`! Jika target = 6 (tak ada), Lower Bound(6) == Upper Bound(6) == 1 → kemunculan = 0 → kembalikan [-1, -1]. Latihan: Mengapa memakai `l = mid` pada loop `while l &lt; r` berisiko infinite loop saat `r = l + 1` jika `mid` dibulatkan ke bawah?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Binary Search 1D pada array terurut; varian array terotasi dibahas di 10.B.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan fondasi pencari batas O(log N) bagi Rolling Hash (Bab 8.D) dan Time-Based KV Store (Bab 12.E). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §3.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis `l = mid` bersama `mid = l + (r - l) // 2` pada `while l &lt; r`, yang langsung macet selamanya ketika tersisa 2 elemen (l=0, r=1 → mid=0 → l=0).</p>
</details>
<details>
<summary><h3>B. Rotated Sorted Array: Mencari Target & Nilai Minimum (Dengan/Tanpa Duplikat)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat bahwa membelah array terotasi di `mid` selalu menghasilkan minimal satu belahan yang terurut sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mencari elemen target dan nilai minimum pada Rotated Sorted Array dalam O(log N) serta menangani kasus duplikat.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada array terotasi tanpa duplikat, di setiap `mid`: jika `nums[l] ≤ nums[mid]` maka separuh kiri `[l..mid]` terurut; jika tidak, separuh kanan `[mid..r]` terurut.</li><li>Periksa apakah `target` berada di dalam rentang belahan yang terurut; jika ya, buang sisi lain; jika tidak, cari di sisi tak terurut.</li><li>Jika array boleh mengandung duplikat dan `nums[l] == nums[mid] == nums[r]`, kita tidak tahu sisi mana yang terurut sehingga cukup lakukan `l++` dan `r--` (worst-case O(N)).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rotated Sorted Array adalah array terurut yang digeser secara siklik sejumlah k posisi sehingga memiliki maksimal satu titik patahan (pivot).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tanpa duplikat: O(log N) dijamin; dengan duplikat: O(log N) rata-rata, O(N) kasus terburuk (misal [1, 1, 1, 0, 1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari target = 0 pada [4, 5, 6, 7, 0, 1, 2]. Awal l=0 (4), r=6 (2), mid=3 (7). Karena `4 ≤ 7`, sisi kiri [4, 5, 6, 7] terurut. Apakah `4 ≤ 0 &lt; 7`? Tidak! Maka buang kiri: l = 4 (0), r = 6 (2), mid = 5 (1). Sekarang `0 ≤ 1` → sisi kiri [0, 1] terurut, `0 ≤ 0 &lt; 1` → Ya! r = 4, mid = 4 → ketemu di indeks 4! Latihan: Mengapa syarat sisi kiri terurut memakai `≤` (`nums[l] ≤ nums[mid]`) alih-alih `&lt;`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencarian pada array dengan maksimal 1 rotasi; array bitonik/gunung dibahas di 10.C.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Binary Search 10.A ke struktur terurut sebagian. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §10; Aziz dkk., Elements of Programming Interviews in Python (2016) §11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai perbandingan ketat `nums[l] &lt; nums[mid]` yang salah saat `l == mid` (tersisa 2 elemen) sehingga melempar pencarian ke sisi kanan yang salah.</p>
</details>
<details>
<summary><h3>C. Peak Element, Search 2D Matrix, & Median of Two Sorted Arrays</h3></summary>
<p><strong>Catatan:</strong> Menggunakan gradien lokal untuk mencari puncak dan partisi biner O(log min(M, N)) untuk median dua array terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Find Peak Element, Search 2D Matrix I, serta merumuskan partisi median dua array terurut dalam O(log min(M, N)).</p>
<h4>Poin bahasan</h4>
<ul><li>Find Peak Element: bandingkan `nums[mid]` dengan `nums[mid + 1]`; jika `nums[mid] &lt; nums[mid + 1]`, pasti ada puncak di sebelah kanan (`l = mid + 1`), else di kiri termasuk mid (`r = mid`).</li><li>Search 2D Matrix I (baris terurut & elemen awal baris &gt; elemen akhir baris sebelumnya): petakan matriks M×N ke indeks 1D `0 .. M*N - 1` lewat `r = mid // N, c = mid % N`.</li><li>Median Two Sorted Arrays: cari titik potong `i` pada array lebih pendek A (sehingga `j = (M + N + 1) // 2 - i` pada B) yang memenuhi `A[i-1] ≤ B[j]` dan `B[j-1] ≤ A[i]`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partisi median membagi gabungan dua array terurut menjadi bagian kiri dan kanan berukuran sama tanpa menggabungkannya secara fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat partisi valid: `maxLeftA ≤ minRightB` dan `maxLeftB ≤ minRightA`; kompleksitas O(log min(M, N)) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari median dari A = [1, 3] (M=2) dan B = [2] (N=1), total kiri `half = (2+1+1)//2 = 2`. Coba potong A di `i = 1` ([1] | [3]), maka `j = 2 - 1 = 1` ([2] | []). Cek silang: `A[0]=1 ≤ B[1]=∞` (benar) dan `B[0]=2 ≤ A[1]=3` (benar!). Karena M + N = 3 ganjil, median = `max(A[0], B[0]) = max(1, 2) = 2`! Latihan: Mengapa kita selalu menjalankan Binary Search pada array yang lebih pendek?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: partisi O(log min(M, N)) dan pemetaan 1D matriks; Search 2D Matrix II (Staircase) sudah dibahas di Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Menyambung teknik batas 10.A ke optimasi partisi tingkat Hard sebelum Binary Search on Answer di 10.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9; Aziz dkk., Elements of Programming Interviews in Python (2016) §11.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan Binary Search pada array yang lebih panjang sehingga indeks `j = half - i` pada array pendek keluar batas (negatif atau &gt; N).</p>
</details>
<details>
<summary><h3>D. Binary Search on Answer (Koko Eating Bananas, Capacity To Ship Packages)</h3></summary>
<p><strong>Catatan:</strong> Mengalihkan Binary Search dari mencari indeks array ke mencari nilai jawaban optimal pada ruang bilangan bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali sinyal monotonisitas masalah optimasi ('nilai minimum yang masih layak') dan menulis fungsi kelayakan `feasible(x)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapan dipakai: soal meminta nilai minimum dari nilai maksimum (minimax) atau kecepatan/kapasitas terkecil dengan fungsi kelayakan monotonik `[False, False, ..., True, True]`.</li><li>Langkah baku: tentukan batas bawah `lo` dan batas atas `hi` yang pasti valid, tulis fungsi `can_finish(mid)` dalam O(N), lalu cari Lower Bound True dalam O(N log(hi - lo)).</li><li>Contoh klasik: Koko Eating Bananas (`lo = 1, hi = max(piles)`), Capacity to Ship Packages (`lo = max(weights), hi = sum(weights)`).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary Search on Answer mencari parameter jawaban optimal pada rentang nilai [lo, hi] menggunakan fungsi predikat kelayakan monotonik O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembulatan ke atas jumlah jam per tumpukan pada Koko: `ceil(p / k) = (p + k - 1) // k`; total waktu O(N log(hi - lo)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Koko menghadapi tumpukan `[3, 6, 7, 11]` dengan batas H = 8 jam. Rentang k: `lo = 1, hi = 11`. Coba `mid = 6`: jam = `⌈3/6⌉ + ⌈6/6⌉ + ⌈7/6⌉ + ⌈11/6⌉ = 1 + 1 + 2 + 2 = 6 ≤ 8` (layak → turunkan `hi = 6`). Coba `mid = 3`: `1 + 2 + 3 + 4 = 10 &gt; 8` (gagal → naikkan `lo = 4`). Akhirnya konvergen ke `k = 4` (`1 + 2 + 2 + 3 = 8 ≤ 8`). Total hanya 4 kali pemanggilan fungsi O(N)! Latihan: Mengapa pada Ship Packages batas bawah `lo` harus `max(weights)` bukan `1`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Binary Search on Answer bilangan bulat; varian kontinu pada bilangan riil dibahas ringkas pada Buku 07/25.</p>
<h4>Keterkaitan</h4>
<p>Digunakan bersama Rolling Hash di Bab 8.D (Longest Duplicate Substring) dan diperluas ke partisi sub-array di 10.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §3.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai floating point division `math.ceil(p / mid)` yang rawan kesalahan presisi untuk angka besar alih-alih integer `(p + mid - 1) // mid`.</p>
</details>
<details>
<summary><h3>E. Pola Split Array Largest Sum & Alokasi Sumber Daya Monotonik</h3></summary>
<p><strong>Catatan:</strong> Memecah array menjadi maksimal K sub-array kontinu sambil meminimalkan jumlah sub-array terbesar dengan cara rakus di dalam Binary Search.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Split Array Largest Sum / Painter's Partition dalam O(N log(sum)) dan membedakannya dari pendekatan DP O(K·N^2).</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah: bagi array non-negatif menjadi ≤ K sub-array kontinu sehingga jumlah sub-array maksimum sekecil mungkin.</li><li>Fungsi `can_split(limit)`: pindai array dari kiri; terus tambahkan elemen ke sub-array saat ini selama total ≤ `limit`, bila melebihi mulai sub-array baru. Layak jika jumlah potongan ≤ K.</li><li>Pendekatan Binary Search + Greedy O(N log S) jauh lebih cepat dan hemat memori daripada DP O(K · N^2) ketika N = 10^5.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Alokasi sumber daya monotonik menguji batas kapasitas `limit` secara rakus untuk memeriksa apakah beban kerja dapat dibagi ke maksimal K pekerja/partisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rentang pencarian: `[max(nums), sum(nums)]`; kompleksitas: O(N · log(∑ nums)) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Split `[7, 2, 5, 10, 8]` ke dalam K = 2 sub-array. Rentang: `lo = 10, hi = 32`. Uji `mid = 21`: [7+2+5=14] (+10 melebihi 21 → potong!) → [10+8=18] → butuh 2 potongan ≤ 2 (layak!). Uji `mid = 15`: [7+2+5=14] | [10] | [8] → butuh 3 potongan &gt; 2 (gagal!). Uji `mid = 18`: [7+2+5=14] | [10+8=18] → tepat 2 potongan! Hasil minimum = 18. Latihan: Mengapa solusi ini gagal jika array boleh memuat bilangan negatif?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: partisi array non-negatif dengan Binary Search on Answer; jika ada elemen negatif gunakan DP (Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 sebagai varian lanjutan dari 10.D sebelum masuk ke Stack dan Monotonic Stack di Bab 11. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §11; Laaksonen, Competitive Programmer's Handbook (2018) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Memulai jumlah potongan `pieces = 0` di dalam `can_split` dan lupa menghitung potongan terakhir yang sedang berjalan.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Stack & Monotonic Stack pada Array dan String</h2></summary>
<p><strong>Catatan:</strong> Menguasai struktur tumpukan LIFO untuk validasi kurung, kalkulator ekspresi, dan Monotonic Stack/Deque O(N).</p>
<details>
<summary><h3>A. Valid Parentheses, Skor Kurung, & Penghapusan Kurung Minimum</h3></summary>
<p><strong>Catatan:</strong> Menyeimbangkan pasangan kurung bersarang dan melacak indeks kurung tak berpasangan dengan stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Valid Parentheses serta Minimum Remove to Make Valid Parentheses dalam O(N) waktu dan ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Valid Parentheses: dorong kurung buka ke stack; saat bertemu kurung tutup, stack tidak boleh kosong dan puncaknya harus pasangan cocok.</li><li>Minimum Remove to Make Valid Parentheses: simpan INDEKS kurung buka '(' di stack; bila ')' bertemu stack kosong, tandai indeksnya untuk dihapus, dan di akhir hapus sisa indeks di stack.</li><li>Untuk 1 jenis kurung tanpa modifikasi string, pengecekan validitas cukup memakai 1 variabel integer `balance` dalam O(1) ruang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack pencocokan LIFO (Last-In First-Out) menjamin kurung buka yang paling akhir dibuka selalu ditutup lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Valid Parentheses & Min Remove: O(N) waktu, O(N) ruang (atau O(1) ruang dengan 2 sapuan untuk 1 jenis kurung).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji Min Remove pada `s = 'a)b(c)d)'`: i=1 (')', stack kosong) → tandai hapus indeks 1; i=3 ('(') → push 3; i=5 (')', stack=[3]) → pop 3 (cocok!); i=7 (')', stack kosong) → tandai hapus indeks 7. Bangun string selain indeks {1, 7}: `'ab(c)d'`. Latihan: Bagaimana menghitung Valid Parentheses hanya dengan `balance` tanpa stack jika hanya ada `'('` dan `')'`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: validasi dan perbaikan kurung berbasis stack; pembangkitan seluruh kombinasi kurung valid (Backtracking) dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan konstruksi StringBuilder (Bab 1.E) bersama Stack sebelum evaluasi ekspresi di 11.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §3; Aziz dkk., Elements of Programming Interviews in Python (2016) §8.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa apakah stack sudah kosong di akhir iterasi sehingga string seperti `'((('` dianggap valid.</p>
</details>
<details>
<summary><h3>B. Evaluasi Ekspresi Aritmetika (Basic Calculator) & Decode String</h3></summary>
<p><strong>Catatan:</strong> Menangani prioritas operator (`*`, `/` sebelum `+`, `-`) dan tanda kurung bersarang menggunakan stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Basic Calculator II (`+,-,*,/`) dan Decode String (`3[a2[c]]`) secara iteratif dalam O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Basic Calculator II (tanpa kurung): simpan `last_op = '+'` sebelumnya; saat bertemu operator baru atau akhir string, proses `last_op`: dorong `+num` atau `-num` ke stack, sedangkan `*` dan `/` langsung pop puncak stack, hitung, lalu dorong kembali!</li><li>Jika ada tanda kurung (Basic Calculator I/III), dorong `(hasil_sementara, tanda)` ke stack saat bertemu `'('` dan pop saat `')'`.</li><li>Decode String (`3[a2[c]]` → `'accaccacc'`): saat bertemu `'['`, dorong `(curr_str, curr_num)` ke stack dan reset keduanya; saat `']'`, pop lalu gabungkan `prev_str + prev_num * curr_str`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Deferred Stack Evaluation menunda penjumlahan dan pengurangan di stack sambil mengeksekusi perkalian/pembagian secara langsung agar urutan prioritas terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Basic Calculator: O(N) waktu, O(N) ruang (atau O(1) ruang dengan variabel `tail` pengganti stack pada versi tanpa kurung).</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung `'3+2*2'`. Awal: num=0, op='+', stack=[]. '3': num=3. '+': proses op='+' → push 3, op='+', num=0. '2': num=2. '*': proses op='+' → push 2, op='*', num=0. '2' (akhir): proses op='*' → pop 2, hitung 2*2=4, push 4. Jumlahkan seluruh isi stack: 3 + 4 = 7! Latihan: Mengapa pembagian integer pada angka negatif di Python (`-3 // 2 == -2`) berbeda dengan aturan pembulatan menuju nol (`int(-3 / 2) == -1`)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: evaluasi ekspresi aritmetika iteratif; pembangunan pohon ekspresi AST penuh di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Stack LIFO (11.A) ke parsing bersarang sebelum Monotonic Stack di 11.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §8; McDowell, Cracking the Coding Interview Ed. 6 (2015) §3 & §16.</p>
<h4>Kesalahan umum</h4>
<p>Memproses operator yang baru saja dibaca alih-alih operator sebelumnya (`last_op`) sehingga angka kedua dari operasi belum selesai dibaca.</p>
</details>
<details>
<summary><h3>C. Monotonic Stack: Next Greater Element & Daily Temperatures O(N)</h3></summary>
<p><strong>Catatan:</strong> Mempertahankan urutan menaik atau menurun di dalam stack untuk menemukan elemen lebih besar/kecil terdekat di kanan dalam O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kapan memakai Monotonic Decreasing Stack vs Increasing Stack dan membuktikan waktu liniernya.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk mencari Next Greater Element (elemen pertama di kanan yang lebih besar), pertahankan Monotonic Decreasing Stack berisi indeks yang belum menemukan pasangannya.</li><li>Saat elemen baru `x` lebih besar dari puncak stack `stack[-1]`, pop puncak tersebut dan catat `x` sebagai Next Greater-nya (berlaku untuk semua puncak &lt; x).</li><li>Karena setiap indeks didorong ke stack tepat 1 kali dan di-pop maksimal 1 kali, total operasi stack untuk seluruh array adalah ≤ 2N = O(N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Monotonic Stack adalah stack yang elemen-elemennya selalu terjaga dalam urutan monotonik (menaik atau menurun) dengan membuang elemen pelanggar saat push.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas amortisasi: setiap indeks masuk maksimal 1×, keluar maksimal 1× ⇒ Θ(N) waktu, O(N) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Daily Temperatures `[73, 74, 75, 71, 69, 72, 76, 73]`. i=0(73): push 0. i=1(74 &gt; 73): pop 0 → `ans[0] = 1-0 = 1`, push 1. i=2(75 &gt; 74): pop 1 → `ans[1] = 2-1 = 1`, push 2. i=3(71), i=4(69): keduanya ≤ 75 → stack=[2, 3, 4]. i=5(72): lebih besar dari 69 (pop 4 → ans[4]=1) dan 71 (pop 3 → ans[3]=2), stop di 75 → stack=[2, 5]. i=6(76): pop 5 (ans[5]=1) dan pop 2 (ans[2]=4), push 6. Sisa [6, 7] bernilai 0. Hasil: [1, 1, 4, 2, 1, 1, 0, 0]! Latihan: Jenis stack apa yang dipakai untuk mencari Next Smaller Element?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Monotonic Stack 1D standar dan varian sirkular (duplikasi 2N); penerapan 2D untuk histogram dan air hujan dibahas di 11.D.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan pola kunci O(N) yang mendasari Largest Rectangle in Histogram (11.D) dan Monotonic Deque (11.E). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §8.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan nilai elemen di dalam stack alih-alih indeksnya, padahal perhitungan jarak hari (`i - prev_idx`) membutuhkan indeks.</p>
</details>
<details>
<summary><h3>D. Largest Rectangle in Histogram & Trapping Rain Water (Stack vs Two Pointers)</h3></summary>
<p><strong>Catatan:</strong> Menghitung luas persegi panjang terbesar dengan mencari batas kiri-kanan lebih pendek terdekat dan membandingkannya dengan Two Pointers air hujan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Largest Rectangle in Histogram dalam O(N) via Monotonic Increasing Stack serta Trapping Rain Water via Two Pointers O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Largest Rectangle in Histogram: pertahankan Monotonic Increasing Stack; tiap kali tinggi `h[i]` lebih kecil dari puncak `h[top]`, pop `top` sebagai tinggi persegi panjang.</li><li>Batas kanan persegi panjang yang di-pop adalah `i`, dan batas kirinya adalah puncak baru `stack[-1]` setelah pop (atau -1 jika kosong), sehingga lebar = `i - left - 1`.</li><li>Trapping Rain Water: air di posisi i adalah `min(max_left, max_right) - h[i]`; dengan Two Pointers (`l, r`), sisi yang lebih pendek langsung menentukan batas minimum tanpa perlu stack atau array tambahan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas ekspansi maksimal batang ber-tinggi `h[top]` membentang dari indeks lebih pendek pertama di kiri hingga indeks lebih pendek pertama di kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lebar batang `top`: `width = i - stack[-1] - 1` (jika stack tak kosong) atau `i` (jika stack kosong). Kedua masalah berjalan dalam O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Histogram `[2, 1, 5, 6, 2, 3]` (tambahkan sentinel `0` di akhir agar seluruh stack kosong di akhir!). i=0(2): stack=[0]. i=1(1 &lt; 2): pop 0 (h=2, stack kosong → width=1 → luas=2); push 1. i=2(5), i=3(6): stack=[1, 2, 3]. i=4(2 &lt; 6): pop 3 (h=6, left=2 → width=4-2-1=1 → luas=6); lalu 2 &lt; 5: pop 2 (h=5, left=1 → width=4-1-1=2 → luas=10!). Maksimum = 10! Latihan: Mengapa menambahkan tinggi sentinel `0` di akhir array histogram menyederhanakan kode?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Histogram 1D dan Trapping Rain Water; Maximal Rectangle 2D hanya memanggil fungsi Histogram pada tiap baris akumulasi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Puncak aplikasi Monotonic Stack (11.C) yang juga menghubungkan kembali Two Pointers (Bab 3.A). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §18; McDowell, Cracking the Coding Interview Ed. 6 (2015) §17.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengosongkan sisa indeks di dalam stack setelah loop array histogram berakhir sehingga batang di ujung kanan tak pernah dihitung luasnya.</p>
</details>
<details>
<summary><h3>E. Monotonic Deque: Sliding Window Maximum dalam O(N)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan jendela geser ukuran K dengan deque menurun agar nilai maksimum (atau minimum) jendela selalu tersedia di ujung depan O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Sliding Window Maximum dalam O(N) menggunakan Monotonic Deque dan menerapkannya pada Shortest Subarray with Sum ≥ K.</p>
<h4>Poin bahasan</h4>
<ul><li>Pertahankan deque berisi indeks dengan nilai terurut menurun dari depan ke belakang.</li><li>Setiap langkah `r`: (1) buang indeks di depan jika sudah keluar jendela (`dq[0] ≤ r - K`); (2) buang elemen belakang yang `nums[dq[-1]] ≤ nums[r]`; (3) push `r` ke belakang; (4) `nums[dq[0]]` adalah maksimum jendela.</li><li>Pola yang sama berlaku pada Prefix Sum + Monotonic Increasing Deque untuk mencari Shortest Subarray with Sum ≥ K pada array yang memuat bilangan negatif!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Monotonic Deque adalah antrean berujung ganda yang mendukung penghapusan elemen kadaluarsa di depan dan penghapusan elemen inferior di belakang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Sliding Window Maximum: O(N) waktu dan O(K) ruang (lebih cepat daripada Max-Heap O(N log N)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari Sliding Window Maximum K = 3 pada `[1, 3, -1, -3, 5, 3]`. r=0(1): dq=[0]. r=1(3 &gt; 1): buang 0, dq=[1]. r=2(-1): dq=[1, 2] → maks `nums[1]=3`. r=3(-3): dq=[1, 2, 3] → maks `nums[1]=3`. r=4(5): buang 1 (keluar, dan &lt; 5), buang 3, 2 (&lt; 5) → dq=[4] → maks `nums[4]=5`. r=5(3): dq=[4, 5] → maks `nums[4]=5`. Hasil: [3, 3, 5, 5]. Latihan: Mengapa `nums[dq[-1]] ≤ nums[r]` aman membuang elemen lama di belakang?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Monotonic Deque O(N); perbandingan dengan Heap O(N log K) dan Sparse Table O(1) statis dibahas di Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan tantangan Sliding Window ukuran tetap (Bab 4.A) dan batas bilangan negatif (Bab 4.E). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §9.</p>
<h4>Kesalahan umum</h4>
<p>Membuang elemen keluar batas jendela dari belakang deque alih-alih dari depan `dq[0]`, atau menyimpan nilai alih-alih indeks sehingga tak tahu kapan elemen keluar jendela.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Hash Map Lanjutan & Perancangan Struktur Data Wawancara</h2></summary>
<p><strong>Catatan:</strong> Merancang struktur data komposit berkinerja O(1) yang paling sering ditanyakan pada wawancara Senior/Mid-Level.</p>
<details>
<summary><h3>A. Longest Consecutive Sequence O(N) dengan Start-of-Sequence Check</h3></summary>
<p><strong>Catatan:</strong> Menghindari sorting O(N log N) dengan memulai penghitungan hanya pada elemen yang merupakan awal suatu deret berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan mengapa pengecekan `!set.contains(x - 1)` menghasilkan kompleksitas waktu total O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Masukkan seluruh N angka ke dalam Hash Set dalam O(N) untuk lookup O(1) dan deduplikasi otomatis.</li><li>Iterasi setiap angka unik `x` di dalam Set: hanya mulai menghitung `x + 1, x + 2, ...` jika `x - 1` TIDAK ada di Set.</li><li>Karena setiap angka di dalam Set hanya dikunjungi maksimal 1 kali oleh loop dalam (oleh kepala deretnya saja), total waktu adalah O(N)!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Start-of-Sequence Filtering membatasi ekspansi deret hanya dari batas bawah tiap blok berurutan agar tidak mengulang pemindaian sub-deret.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(N) waktu (maksimal 2N pemeriksaan Hash Set) dan O(N) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Input `[100, 4, 200, 1, 3, 2]`. Set = {1, 2, 3, 4, 100, 200}. Cek 100: 99 tak ada → panjang 1. Cek 4: 3 ada → lewati! Cek 200: 199 tak ada → panjang 1. Cek 1: 0 tak ada → hitung 1→2→3→4 → panjang 4! Cek 3 & 2: keduanya punya pendahulu → lewati! Maksimum = 4. Latihan: Apa yang terjadi pada kompleksitas jika kita lupa memeriksa `if (x - 1) not in num_set`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Longest Consecutive Sequence statis; varian penyatuan komponen dinamis mengacu pada DSU (Buku 11 Bab 10.A).</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan kekuatan Hash Set (Bab 2) dalam mengalahkan batas sorting O(N log N). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Laaksonen, Competitive Programmer's Handbook (2018) §4.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan iterasi atas array asli `nums` (yang mungkin berisi 10^5 angka duplikat yang sama) alih-alih iterasi atas Hash Set unik `num_set`, sehingga pekerjaan berulang terjadi.</p>
</details>
<details>
<summary><h3>B. LRU Cache (Hash Map + Doubly Linked List) dalam O(1) Get & Put</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan akses acak O(1) dari Hash Map dan penghapusan/pemindahan O(1) dari Doubly Linked List dengan sentinel head & tail.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang dan mengimplementasikan LRU Cache kapasitas K dari nol dalam O(1) untuk `get` dan `put`.</p>
<h4>Poin bahasan</h4>
<ul><li>Hash Map `cache[key]` menyimpan pointer langsung ke node di dalam Doubly Linked List (DLL).</li><li>Gunakan dua node dummy sentinel `head` (paling baru / MRU) dan `tail` (paling lama / LRU) agar insert dan remove bebas kasus null.</li><li>`get(key)`: jika ada, pindahkan node ke tepat setelah `head` dan kembalikan nilai; `put(key, val)`: perbarui/sisipkan di depan `head`, dan jika `len &gt; capacity`, hapus `tail.prev` dari DLL maupun Hash Map.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Least Recently Used (LRU) Cache membuang entri yang paling lama tidak diakses ketika kapasitas penuh, dengan seluruh operasi berbiaya O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: `get(key)` = O(1), `put(key, val)` = O(1); ruang = O(capacity).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kapasitas = 2. `put(1, 10)` → DLL: [1]. `put(2, 20)` → DLL: [2, 1] (2 paling baru). `get(1)` → kembalikan 10, pindahkan 1 ke depan → DLL: [1, 2]. `put(3, 30)` → kapasitas penuh! Eviksi `tail.prev` yaitu kunci 2 dari DLL dan Map → DLL: [3, 1]. `get(2)` → -1. Latihan: Mengapa Singly Linked List tidak cukup untuk menghapus node tengah dalam O(1)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: desain LRU Cache single-threaded (plus catatan `OrderedDict` Python); sinkronisasi lock terdistribusi dibahas di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Pola struktur data desain paling populer di wawancara, yang diperluas ke LFU di 12.C. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §16; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menghapus kunci yang dieviksi dari Hash Map (hanya menghapus dari Doubly Linked List) atau lupa memperbarui posisi node menjadi MRU saat `put` memperbarui kunci yang sudah ada.</p>
</details>
<details>
<summary><h3>C. LFU Cache (Hash Map + Frequency Doubly Linked List)</h3></summary>
<p><strong>Catatan:</strong> Mengelola eviksi berdasarkan frekuensi akses terkecil dengan tie-breaker LRU di dalam tiap ember frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang LFU Cache dalam O(1) menggunakan dua Hash Map (`key_to_node` dan `freq_to_dll`) serta pelacak `min_freq`.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan dua Hash Map: `key_map[key] → Node(key, val, freq)` dan `freq_map[freq] → DoublyLinkedList`.</li><li>Pertahankan variabel `min_freq` yang selalu menunjuk frekuensi terkecil saat ini; saat `freq_map[min_freq]` menjadi kosong akibat kenaikan frekuensi node terakhirnya, naikkan `min_freq += 1`.</li><li>Saat kapasitas penuh pada `put` kunci baru: eviksi node paling lama (LRU) dari `freq_map[min_freq]`, sisipkan kunci baru di `freq_map[1]`, lalu reset `min_freq = 1`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Least Frequently Used (LFU) Cache membuang item berfrekuensi akses paling sedikit (dan paling lama tak dipakai jika seri) dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: `get` = O(1), `put` = O(1); pembaruan `min_freq` berjalan O(1) tanpa perlu Min-Heap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kapasitas = 2. `put(1,1)`: freq[1]=[1], min_freq=1. `put(2,2)`: freq[1]=[2,1], min_freq=1. `get(1)`: node 1 pindah dari freq[1] ke freq[2], min_freq tetap 1 (karena node 2 masih di freq[1]). `put(3,3)`: kapasitas penuh → eviksi dari `freq[min_freq=1]` yaitu node 2! Node 3 masuk ke freq[1], min_freq=1. `get(1)` tetap ada (freq 3), `get(2)` → -1. Latihan: Mengapa kita tidak bisa menghapus eviksi sebelum menyisipkan node baru saat `put` pada kunci yang SUDAH ada?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: LFU Cache O(1) dengan `freq_map`; variasi LFU dengan aging/windowing di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Peningkatan langsung dari LRU Cache (12.B) untuk menguji ketelitian manajemen pointer di level Senior. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Shah, Mitra, & Matani (2010), An O(1) algorithm for implementing the LFU cache eviction scheme.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan atau tidak mereset `min_freq = 1` saat menyisipkan kunci baru, atau lupa menaikkan `min_freq` ketika satu-satunya node di `min_freq` naik ke `min_freq + 1`.</p>
</details>
<details>
<summary><h3>D. Insert Delete GetRandom O(1) (Array Swap-with-Last + Index Map)</h3></summary>
<p><strong>Catatan:</strong> Menyatukan keacakan indeks seragam O(1) dari Dynamic Array dengan penghapusan cepat O(1) via penukaran elemen terakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan RandomizedSet (`insert`, `remove`, `getRandom`) dalam O(1) sejati tanpa lubang pada array.</p>
<h4>Poin bahasan</h4>
<ul><li>Dynamic array `vals` mendukung `getRandom()` seragam dalam O(1) lewat `vals[rand(0, len(vals) - 1)]`, tetapi `remove` di tengah array normalnya butuh O(N).</li><li>Gunakan Hash Map `idx_map[val] → indeks_di_vals` untuk menemukan posisi nilai yang akan dihapus dalam O(1).</li><li>Trik Swap-with-Last: timpa `vals[idx]` dengan elemen paling belakang `last = vals[-1]`, perbarui `idx_map[last] = idx`, lalu `vals.pop()` dan hapus `val` dari `idx_map`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Swap-with-Last Deletion menghapus elemen dari posisi tengah array dalam O(1) dengan mengorbankan urutan elemen demi mempertahankan kepadatan array.</p>
<h4>Rumus &amp; prosedur</h4>
<p>`insert`, `remove`, `getRandom` semuanya O(1) rata-rata; ruang total O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Awal `vals = [10, 20, 30]`, `idx_map = {10:0, 20:1, 30:2}`. Panggil `remove(10)`: `idx = 0`, `last = 30`. Timpa `vals[0] = 30`, perbarui `idx_map[30] = 0`, pop ujung belakang → `vals = [30, 20]`, hapus 10 dari map → `idx_map = {30:0, 20:1}`. Kini `getRandom()` memilih indeks 0 atau 1 secara seragam O(1)! Latihan: Bagaimana urutan pembaruan `idx_map` jika elemen yang dihapus kebetulan adalah elemen paling belakang itu sendiri?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: set nilai unik (`RandomizedSet`); varian mengizinkan duplikat memakai `idx_map[val] → HashSet of indices`.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan sinergi Dynamic Array (Bab 1.D) dan Hash Map (Bab 2) dalam desain struktur data. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; McDowell, Cracking the Coding Interview Ed. 6 (2015) §16.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus `val` dari `idx_map` sebelum memperbarui `idx_map[last] = idx` ketika `val == last`, yang membuat kunci yang sudah dihapus tertulis kembali ke map.</p>
</details>
<details>
<summary><h3>E. Time-Based Key-Value Store & Snapshot Array (Hash Map + Binary Search)</h3></summary>
<p><strong>Catatan:</strong> Menyimpan riwayat versi per kunci dalam daftar berurut waktu agar kueri titik waktu masa lalu berjalan dalam O(log V).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang struktur data berversi waktu menggunakan Hash Map berisi daftar pasangan `(timestamp, value)` terurut.</p>
<h4>Poin bahasan</h4>
<ul><li>TimeMap (`set(key, val, timestamp)`, `get(key, timestamp)`): karena `timestamp` pada `set` selalu meningkat monotonik, cukup append `(timestamp, val)` ke `store[key]` dalam O(1).</li><li>Pada `get(key, timestamp)`, jalankan Binary Search (Upper Bound - 1) pada `store[key]` untuk menemukan pasangan terbesar dengan `ts ≤ timestamp` dalam O(log V).</li><li>Snapshot Array: alih-alih menyalin seluruh array N elemen saat `snap()`, simpan riwayat `(snap_id, val)` hanya pada indeks yang dimodifikasi, lalu Binary Search saat `get(index, snap_id)`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Versioned Key-Value Store mencatat histori perubahan per kunci secara append-only untuk mendukung kueri perjalanan waktu (time-travel query).</p>
<h4>Rumus &amp; prosedur</h4>
<p>TimeMap: `set` = O(1), `get` = O(log V); Snapshot Array: `snap` = O(1), `set` = O(1), `get` = O(log S) dengan ruang hanya O(jumlah_set).</p>
<h4>Contoh &amp; latihan</h4>
<p>TimeMap: `set('foo', 'bar', 1)`, `set('foo', 'bar2', 4)`. Daftar `store['foo'] = [(1, 'bar'), (4, 'bar2')]`. Kueri `get('foo', 3)`: Binary Search mencari `ts ≤ 3` → menemukan indeks 0 (`ts=1`) → mengembalikan `'bar'`. Kueri `get('foo', 0)`: tidak ada `ts ≤ 0` → kembalikan `''`. Latihan: Mengapa Snapshot Array dengan `snap()` menyalin array penuh gagal jika N = 50.000 dan `snap()` dipanggil 50.000 kali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: riwayat append-only monotonik per kunci; struktur data persisten penuh (Persistent Segment Tree) di luar cakupan wawancara standar.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dengan menggabungkan Hash Map (Bab 2) dan Binary Search Upper Bound (Bab 10.A) sebelum masuk ke Trie di Bab 13. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §10; Aziz dkk., Elements of Programming Interviews in Python (2016) §11–§12.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pencarian linier mundur pada `store[key]` saat `get` (yang jatuh ke O(V) per kueri) alih-alih memanfaatkan sifat terurut timestamp dengan Binary Search O(log V).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Trie (Prefix Tree) & Pencarian String Skala Besar</h2></summary>
<p><strong>Catatan:</strong> Menguasai struktur pohon prefiks untuk autocomplete, pencocokan wildcard, kompresi kamus, dan XOR maksimum berbasis bit.</p>
<details>
<summary><h3>A. Implementasi Trie Dasar (insert, search, startsWith) & Trade-Off Array vs Map</h3></summary>
<p><strong>Catatan:</strong> Merancang node Trie dengan penanda akhir kata `is_end` serta menimbang array[26] melawan Hash Map anak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Trie dalam O(L) per operasi dan memilih representasi anak (array 26 vs Hash Map) sesuai ukuran alfabet.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap node Trie menyimpan koleksi anak `children` dan flag boolean `is_end` untuk membedakan prefiks ('app') dari kata utuh ('apple').</li><li>`insert` dan `search` berjalan dalam O(L) di mana L adalah panjang kata — independen terhadap jumlah kata N di kamus.</li><li>Array tetap[26] cepat diakses O(1) tanpa overhead hashing, tetapi boros memori jika Trie jarang (sparse) atau memakai Unicode; Hash Map lebih hemat untuk Unicode.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Trie (Prefix Tree) adalah pohon pencarian berakar yang menyimpan kumpulan string dengan berbagi simpul awalan yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas `insert`/`search`/`startsWith`: O(L) waktu; ruang terburuk O(N · L · |Σ|) (atau O(total karakter unik prefiks)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukkan 'app' dan 'apple' ke Trie: jalur a→p→p menandai `is_end = True` di 'p' kedua, lalu lanjut l→e menandai `is_end = True` di 'e'. Memanggil `startsWith('ap')` mengembalikan True; memanggil `search('ap')` mengembalikan False (karena `is_end == False`); memanggil `search('app')` mengembalikan True. Latihan: Mengapa Trie lebih hemat ruang daripada Hash Set ketika menyimpan 1 juta URL berprefiks sama?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Trie standar dan trade-off representasi node; Compressed Trie / Radix Tree disebut sebagai optimasi lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Hash Set (Bab 2) untuk kueri berbasis awalan sebelum ekstensi wildcard di 13.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4 & §17; Laaksonen, Competitive Programmer's Handbook (2018) §26.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa `node.is_end` pada akhir `search(word)` sehingga prefiks yang belum pernah dimasukkan sebagai kata utuh lolos sebagai True.</p>
</details>
<details>
<summary><h3>B. Wildcard Search (.) & Autocomplete / Search Suggestions System</h3></summary>
<p><strong>Catatan:</strong> Menangani karakter bebas `.` dengan percabangan DFS terbatas pada Trie serta menyarankan 3 kata leksikografis teratas per ketikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Search Suggestions System dan pencocokan wildcard `.` pada Trie.</p>
<h4>Poin bahasan</h4>
<ul><li>Wildcard `.` (Add and Search Word): jika karakter adalah huruf biasa, ikuti satu cabang; jika `.`, jelajahi seluruh anak yang ada di `node.children`.</li><li>Autocomplete / Search Suggestions (3 teratas): di setiap node Trie, simpan daftar terurut maksimal 3 kata terkecil (atau urutkan kamus lebih dulu lalu insert, dan cukup simpan 3 kata pertama yang melewati node!).</li><li>Dengan pra-pengurutan kamus + simpan top-3 di node, setiap ketikan karakter pengguna langsung menjawab dalam O(1)!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Top-K Prefix Caching pada Trie memprakomputasi K kandidat terbaik di setiap simpul awalan saat fase konstruksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Search Suggestions (K=3): konstruksi O(N log N + ∑ L_i), tiap kueri karakter O(1) waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamus diurutkan: ['mobile', 'moneypot', 'monitor', 'mouse', 'mousepad']. Saat insert berurutan, node 'm'→'o' hanya menyimpan 3 kata pertama yang melewatinya: ['mobile', 'moneypot', 'monitor'] ('mouse' ditolak karena sudah penuh 3!). Ketika pengguna mengetik 'mo', sistem langsung mengembalikan 3 saran tersebut tanpa traversal subtree! Latihan: Apa kompleksitas kasus terburuk `search('....')` pada Trie?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencocokan wildcard `.` dan saran autocomplete leksikografis/frekuensi; autocomplete berbasis ranking dinamis real-time dibahas di System Design (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Trie (13.A) ke fitur pencarian nyata sebelum kompresi prefiks di 13.C. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §17; Aziz dkk., Elements of Programming Interviews in Python (2016) §13.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan DFS penuh di setiap ketikan karakter tanpa menyimpan batas 3 saran di node sehingga kueri pada awalan pendek seperti 'a' memindai seluruh kamus.</p>
</details>
<details>
<summary><h3>C. Longest Word in Dictionary & Replace Words (Prefix Compression)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan jalur Trie untuk mengganti kata panjang dengan akar kata terpendeknya dan mencari kata terpanjang yang semua prefiksnya ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Replace Words dan Longest Word in Dictionary dalam O(∑ L_i) memakai Trie.</p>
<h4>Poin bahasan</h4>
<ul><li>Replace Words: masukkan seluruh akar kata (roots) ke Trie; untuk setiap kata di kalimat, telusuri Trie karakter demi karakter dan BERHENTI tepat di node pertama yang memiliki `is_end == True`.</li><li>Jika pencarian keluar jalur sebelum bertemu `is_end == True`, pertahankan kata asli.</li><li>Longest Word in Dictionary: masukkan semua kata ke Trie, lalu pastikan seluruh node di sepanjang jalur dari akar ke kata tersebut memiliki `is_end == True`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shortest Root Replacement memetakan setiap token teks ke prefiks valid terpendeknya di dalam kamus Trie.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Replace Words: O(∑ |root| + ∑ |word_kalimat|) waktu (jauh lebih cepat daripada menguji semua prefiks dengan slice).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamus akar: ['cat', 'bat', 'rat', 'cattle']. Kalimat: 'the cattle was rattled by the battery'. Untuk 'cattle': telusuri c→a→t (`is_end == True`!), langsung berhenti dan ganti menjadi 'cat' (tidak perlu lanjut ke 'cattle'!). Untuk 'rattled': r→a→t (`is_end == True`) → ganti 'rat'. Untuk 'the': 't' tak ada di akar Trie → tetap 'the'. Hasil: 'the cat was rat by the bat'! Latihan: Mengapa berhenti di `is_end` pertama otomatis menjamin akar terpendek?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: manipulasi kamus & kompresi prefiks 1D via Trie; pencarian kata pada papan grid 2D (Word Search II) dibahas pada topik Graph/Backtracking di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan masalah kamus string tanpa alokasi slice substring berulang. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; Laaksonen, Competitive Programmer's Handbook (2018) §26.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba semua akar kata di kamus terhadap setiap kata di kalimat dengan `word.startswith(root)` yang memakan waktu O(Kamus × Kalimat).</p>
</details>
<details>
<summary><h3>D. Bitwise Trie untuk Maximum XOR of Two Numbers in an Array</h3></summary>
<p><strong>Catatan:</strong> Memandang integer 32-bit sebagai string biner dari MSB ke LSB untuk memaksimalkan nilai XOR secara rakus dalam O(32·N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun Bitwise Trie (bit 30 ke 0) untuk mencari pasangan angka dengan XOR terbesar dalam waktu linier O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap integer tak-negatif 31-bit dipandang sebagai jalur biner berpanjang tetap 31 dari bit tertinggi (MSB, bit 30) ke bit terendah (LSB, bit 0).</li><li>Untuk memaksimalkan `x XOR y`, di setiap bit `b` dari `x`, kita secara rakus memilih cabang berlawanan `1 - b` di Trie jika tersedia.</li><li>Karena tinggi Bitwise Trie konstan (31 atau 32 tingkat), tiap `insert` dan `query_max_xor` berjalan dalam O(32) = O(1), total O(N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bitwise Trie (Binary Trie) menyimpan representasi biner bilangan bulat sehingga pencarian bitwise optimal dapat dilakukan dari MSB ke LSB.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(32 · N) = O(N) waktu dan ruang; bit ke-k menyumbang 2^k jika cabang berlawanan ada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari Max XOR pada `[3, 10, 5]` (4-bit: 3=`0011`, 10=`1010`, 5=`0101`). Setelah 3 dan 10 masuk Trie, kueri untuk `x = 5` (`0101`): bit-3 (`0`) cari `1` → ada jalur `1010`! Bit-2 (`1`) dari `10` adalah `0` (berlawanan!). Bit-1 (`0`) adalah `1` (berlawanan!). Bit-0 (`1`) adalah `0` (berlawanan!). Jadi `5 XOR 10 = 0101 XOR 1010 = 1111 = 15` (maksimum!). Latihan: Mengapa pencarian Bitwise Trie wajib dimulai dari MSB (bit tertinggi) bukan dari LSB?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Bitwise Trie untuk Max XOR array; kueri Max XOR dengan batas nilai offline (sorted queries) merupakan perluasan langsung pola ini.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani struktur Trie (13.A) ke trik manipulasi bit pada array integer. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §26; Skiena, Algorithm Design Manual Ed. 3 (2020) §3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai array 64-bit atau memulai dari bit tanda (bit 31) pada bilangan bertanda sehingga logika cabang salah jika ada bilangan negatif.</p>
</details>
<details>
<summary><h3>E. Kapan Memilih Hash Set Prefiks vs Trie di Sesi Wawancara 45 Menit</h3></summary>
<p><strong>Catatan:</strong> Menimbang kecepatan implementasi kode di wawancara terhadap efisiensi memori dan kueri prefiks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memutuskan secara cepat di menit ke-5 wawancara apakah cukup memakai Hash Set prefiks atau wajib membangun kelas TrieNode.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika soal hanya meminta pencocokan kata utuh tanpa `startsWith`, wildcard, atau berbagi prefiks → Hash Set selalu menang (3 baris kode).</li><li>Jika jumlah kata N kecil dan panjang kata L ≤ 20 dengan kueri prefiks sederhana, Hash Set berisi semua prefiks tetap lebih cepat ditulis, namun memakan ruang O(N · L^2).</li><li>Wajib pakai Trie ketika: (1) L panjang & banyak prefiks sama, (2) butuh pencocokan wildcard/urutan leksikografis, atau (3) melakukan Bitwise Max XOR.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Keputusan Trie vs Hash Set menyeimbangkan biaya overhead kelas `TrieNode` terhadap kompresi prefiks dan dukungan kueri terurut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menyimpan semua prefiks di Hash Set: ruang O(∑ L_i^2); Trie: ruang O(∑ L_i) di kasus terbaik dengan berbagi jalur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal Word Break atau Replace Words dengan kamus 1.000 kata berpanjang ≤ 15, Hash Set prefiks (atau langsung `word[:k] in root_set`) bisa selesai diketik dalam 2 menit dan berjalan cepat. Namun pada Autocomplete 100.000 kata atau Maximum XOR 10^5 angka, Hash Set tidak efisien untuk kueri rentang/bit sehingga Trie wajib dibangun. Latihan: Mengapa Hash Set tidak cocok untuk mencari kata yang berawalan `'pro'` secara leksikografis?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: heuristik pemilihan struktur data di bawah tekanan waktu 45 menit.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dengan perbandingan praktis terhadap Bab 2 sebelum masuk ke pengurutan khusus dan Heap di Bab 14. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4 & §7; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Menghabiskan 15 menit menulis kelas `TrieNode` lengkap untuk soal yang sebenarnya cukup diselesaikan dengan satu `HashSet` dalam 5 baris.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Pengurutan Khusus, Bucket Sort, & K-Top Elements pada Array</h2></summary>
<p><strong>Catatan:</strong> Menguasai pola seleksi Top-K, Quickselect O(N), custom comparator string, dan pengurutan linier tanpa perbandingan.</p>
<details>
<summary><h3>A. Top-K Frequent Elements: Min-Heap O(N log K) vs Bucket Sort O(N)</h3></summary>
<p><strong>Catatan:</strong> Mengeliminasi faktor log N sorting penuh saat mencari K elemen paling sering muncul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Top-K Frequent Elements dengan Min-Heap ukuran K dalam O(N log K) serta Bucket Sort frekuensi dalam O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1: bangun Frequency Map `freq[x]` dalam O(N) waktu.</li><li>Cara 1 (Min-Heap ukuran K): dorong `(freq, val)` ke Min-Heap; bila ukuran heap &gt; K, pop elemen terkecil sehingga K terbesar tetap bertahan dalam O(N log K).</li><li>Cara 2 (Bucket Sort O(N)): karena frekuensi maksimum elemen tak mungkin melebihi N, buat array `buckets[0..N]` lalu kumpulkan dari frekuensi N turun ke 1 hingga terkumpul K elemen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Frequency Bucket Sort mengelompokkan elemen unik ke dalam indeks array yang merepresentasikan jumlah kemunculannya (1..N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sorting penuh: O(N log N); Min-Heap ukuran K: O(N log K) waktu, O(N) ruang; Bucket Sort: O(N) waktu dan ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Input `[1, 1, 1, 2, 2, 3]` (N = 6), K = 2. Frequency Map: `{1:3, 2:2, 3:1}`. Isi `buckets` indeks 0..6: `buckets[1]=[3]`, `buckets[2]=[2]`, `buckets[3]=[1]`. Pindai mundur dari 6 ke 1: ambil dari `buckets[3]` → `[1]`, ambil dari `buckets[2]` → `[1, 2]` (sudah K=2 → berhenti!). Selesai dalam O(N) murni! Latihan: Mengapa untuk Top-K pada aliran data tak terbatas (data stream) kita memilih Min-Heap daripada Bucket Sort?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Top-K pada array statis; Top-K pada data stream dibahas sekilas di Bab 16.E.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Frequency Map (Bab 2.C) dengan teknik seleksi sebelum Quickselect di 14.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §10; Skiena, Algorithm Design Manual Ed. 3 (2020) §4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Max-Heap atas seluruh U elemen unik (O(N + K log N)) padahal Min-Heap berkapasitas K hanya butuh O(N log K) dan hemat memori.</p>
</details>
<details>
<summary><h3>B. Quickselect (Kth Largest Element) & Analisis O(N) Rata-Rata</h3></summary>
<p><strong>Catatan:</strong> Memilih elemen ke-K terbesar/terkecil tanpa mengurutkan seluruh array dengan hanya merekursi satu sisi partisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Quickselect dengan pivot acak dan memahami risiko degradasi O(N^2) pada banyak duplikat tanpa 3-way partition.</p>
<h4>Poin bahasan</h4>
<ul><li>Kth Largest Element sama dengan elemen di indeks `target = N - K` jika array terurut menaik.</li><li>Quickselect mempartisi array di sekitar pivot acak: jika indeks akhir pivot == target, selesai; jika tidak, lanjutkan HANYA pada satu belahan yang memuat target.</li><li>Dengan pivot acak, waktu harapan adalah N + N/2 + N/4 + ... = 2N = Θ(N); namun jika banyak elemen kembar, wajib pakai 3-way partition (Bab 3.C) agar tetap O(N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Quickselect (Hoare) adalah algoritma seleksi berbasis partisi yang membuang setengah ruang pencarian tanpa mengurutkan sisi yang tidak relevan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Quickselect dengan pivot acak & 3-way partition: Θ(N) rata-rata, O(1) ruang (versi iteratif).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari elemen terbesar ke-2 (`K = 2`, target indeks `6 - 2 = 4`) pada `[3, 2, 1, 5, 6, 4]`. Pilih pivot acak = `4`: elemen &lt; 4 di kiri `[3, 2, 1]`, pivot `4` di indeks 3, elemen &gt; 4 di kanan `[5, 6]`. Karena `3 &lt; 4`, buang sisi kiri dan cari hanya di `[5, 6]` (indeks 4..5)! Pilih pivot `5` → di indeks 4 == target! Hasil = 5. Latihan: Mengapa Quickselect standar Lomuto menjadi O(N^2) pada array berisi 10^5 angka `1` yang identik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Quickselect praktis dengan pivot acak; algoritma teoretis Median-of-Medians O(N) worst-case jarang dipakai di wawancara karena konstanta besar.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan partisi 3-arah Dutch National Flag (Bab 3.C) untuk mengamankan kasus duplikat. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §11.</p>
<h4>Kesalahan umum</h4>
<p>Memilih elemen pertama atau terakhir sebagai pivot tetap pada Quickselect sehingga input yang sudah terurut memicu O(N^2).</p>
</details>
<details>
<summary><h3>C. Custom Comparator pada String & Array (Largest Number & Reorder Log Files)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan relasi pengurutan khusus yang memenuhi syarat strict weak ordering untuk menyusun angka atau log.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis custom comparator transitif pada Largest Number dan Reorder Data in Log Files.</p>
<h4>Poin bahasan</h4>
<ul><li>Largest Number: diberikan `[3, 30, 34]`, bandingkan dua string `a` dan `b` lewat `a + b` vs `b + a` (karena `'3430' &gt; '3034'`, '34' ditaruh sebelum '30').</li><li>Jebakan Largest Number: jika seluruh angka bernilai 0 (`[0, 0]`), hasil penggabungan `'00'` wajib disederhanakan menjadi `'0'`.</li><li>Reorder Log Files: pisahkan log huruf (letter-logs) di depan log angka (digit-logs); urutkan letter-logs berdasarkan isi lalu identifier, sedangkan digit-logs mempertahankan urutan relatif asli (stable sort).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Strict Weak Ordering adalah syarat matematis fungsi pembanding (tak-refleksif, asimetris, transitif) agar algoritma sorting tidak berperilaku tak terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Relasi Largest Number: `a ≺ b ⇔ (a + b) &gt; (b + a)` terbukti transitif atas konkatenasi string digit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji `[3, 30, 34, 5, 9]`. Bandingkan `'3'` dan `'30'`: `'3' + '30' = '330' &gt; '303' = '30' + '3'` → `'3'` lebih dulu! Bandingkan `'3'` dan `'34'`: `'343' &gt; '334'` → `'34'` lebih dulu! Urutan akhir: `['9', '5', '34', '3', '30']` → `'9534330'`. Latihan: Mengapa Python 3 menghapus argumen `cmp=` dan menggantinya dengan `functools.cmp_to_key`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan comparator string/array di wawancara; implementasi algoritma sorting dasar dibahas di Buku 01–06.</p>
<h4>Keterkaitan</h4>
<p>Menyambung manipulasi string (Bab 7) dengan teknik sorting pustaka standar. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §3.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §13.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan panjang string atau karakter satu per satu dari depan pada Largest Number (yang salah menempatkan '30' sebelum '3' karena lebih panjang).</p>
</details>
<details>
<summary><h3>D. Counting Sort & Radix Sort pada Masalah Wawancara (Maximum Gap / H-Index)</h3></summary>
<p><strong>Catatan:</strong> Mencapai kompleksitas waktu O(N) pada domain nilai terbatas atau celah maksimum antar elemen terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan H-Index dalam O(N) menggunakan Counting Sort dan Maximum Gap dalam O(N) via Pigeonhole Bucket.</p>
<h4>Poin bahasan</h4>
<ul><li>H-Index: jumlah sitasi yang ≥ N cukup dikumpulkan ke dalam bucket `count[N]`, lalu pindai mundur dari `N` ke `0` sambil mengakumulasi total makalah hingga `total ≥ h` dalam O(N).</li><li>Maximum Gap (selisih terbesar antar elemen berurutan dalam array terurut, wajib O(N) waktu & ruang): gunakan Prinsip Sarang Merpati (Pigeonhole Principle).</li><li>Dengan N angka pada rentang `[min_val, max_val]`, selisih maksimum pasti ≥ `ceil((max - min) / (N - 1))`; buat ember selebar `gap_min` sehingga jawaban tak pernah berada di dalam satu ember yang sama (cukup simpan min & max tiap ember!).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pigeonhole Bucketing mempartisi rentang nilai ke dalam ember selebar batas bawah rata-rata sehingga selisih terbesar pasti terjadi antar-ember berurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran ember Maximum Gap: `b = max(1, (max_val - min_val) // (N - 1))`; jumlah ember = `(max_val - min_val) // b + 1`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Maximum Gap pada `[3, 6, 9, 1]` (N=4, min=1, max=9): `b = max(1, (9-1)//3) = 2`. Ember: [1..2]→(1,1), [3..4]→(3,3), [5..6]→(6,6), [7..8]→kosong, [9..10]→(9,9). Cek selisih `curr_min - prev_max` antar ember tak kosong: 3-1=2, 6-3=3, 9-6=3. Hasil = 3 dalam O(N)! Latihan: Mengapa kita hanya perlu menyimpan nilai minimum dan maksimum di setiap ember pada Maximum Gap?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Counting Sort & Pigeonhole Bucketing pada soal wawancara; Radix Sort bit-level penuh dibahas di Buku 02/06.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan cara menembus batas bawah comparison sort Ω(N log N) saat diminta O(N). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §8.2–§8.4; Aziz dkk., Elements of Programming Interviews in Python (2016) §13.</p>
<h4>Kesalahan umum</h4>
<p>Membuat array bucket berukuran `max_val - min_val` pada Maximum Gap yang langsung meledak memorinya saat `max_val = 10^9`.</p>
</details>
<details>
<summary><h3>E. Penggabungan K-Daftar Terurut (Merge K Sorted Arrays) via Min-Heap</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan K array atau stream terurut secara efisien dalam O(N log K) tanpa membandingkan K kepala secara linier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Merge K Sorted Arrays menggunakan Min-Heap berukuran K beserta perbandingan dengan Divide & Conquer.</p>
<h4>Poin bahasan</h4>
<ul><li>Masukkan elemen pertama `(val, list_idx, elem_idx)` dari masing-masing K array tak-kosong ke dalam Min-Heap.</li><li>Setiap langkah: pop elemen terkecil dari heap, masukkan ke hasil, lalu jika `elem_idx + 1 &lt; len(arrays[list_idx])`, dorong elemen berikutnya dari array yang sama.</li><li>Kompleksitas total adalah O(N log K) waktu (dengan N total elemen di semua K array) dan O(K) ruang heap.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>K-Way Merge menggunakan Min-Heap berkapasitas K untuk selalu memilih elemen terkecil di antara K daftar terurut secara serempak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Min-Heap K-Way Merge: O(N log K) waktu, O(K) ruang tambahan (alternatif Divide & Conquer berpasangan butuh O(N log K) waktu, O(1) ruang ekstra pada linked list).</p>
<h4>Contoh &amp; latihan</h4>
<p>Gabungkan `[[1, 4, 5], [1, 3, 4], [2, 6]]` (K = 3, N = 8). Heap awal: `[(1,0,0), (1,1,0), (2,2,0)]`. Pop `(1,0,0)` → hasil `[1]`, dorong `(4,0,1)`. Pop `(1,1,0)` → hasil `[1,1]`, dorong `(3,1,1)`. Pop `(2,2,0)` → hasil `[1,1,2]`, dorong `(6,2,1)`. Lanjut hingga kosong → `[1, 1, 2, 3, 4, 4, 5, 6]`. Latihan: Mengapa menggabungkan secara berurutan `merge(merge(A1, A2), A3)...` menjadi O(N · K) alih-alih O(N log K)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: K-Way Merge pada array/stream; struktur Linked List Node dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dengan aplikasi Min-Heap sebelum memasuki studi kasus industri Indonesia di Bab 15. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §10.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §4.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan seluruh N elemen ke dalam satu Min-Heap besar (memakan O(N log N) waktu dan O(N) ruang) alih-alih menjaga ukuran heap tetap ≤ K.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pola Soal Wawancara Perusahaan Teknologi Indonesia & Regional</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan pola abstrak Array, String, dan Hash Map ke dalam skenario bisnis nyata e-commerce, ride-hailing, dan fintech.</p>
<details>
<summary><h3>A. Studi Kasus E-Commerce (Deduplikasi SKU, Pencarian Promo Voucher, & Keranjang)</h3></summary>
<p><strong>Catatan:</strong> Memetakan fitur katalog produk dan aturan promo belanja ke Hash Map, Prefix Sum, dan Two Pointers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang solusi efisien untuk deduplikasi varian SKU, pencarian kombinasi voucher belanja, dan agregasi keranjang.</p>
<h4>Poin bahasan</h4>
<ul><li>Deduplikasi varian SKU produk: bangun kunci kanonik `(brand_norm, model_norm, sorted_attrs)` di Hash Map (Bab 2.D) untuk menggabungkan entri duplikat.</li><li>Kombinasi 2 voucher/item mendekati batas gratis ongkir target T: urutkan harga lalu pakai Two Pointers (Bab 3.A) untuk mencari jumlah terbesar ≤ T.</li><li>Validasi kuota promo per pengguna dalam satu checkout: simpan Frequency Map kategori keranjang dan hitung diskon inkremental dalam O(N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemodelan domain e-commerce mengubah aturan bisnis katalog dan promosi menjadi operasi himpunan, pencocokan kunci kanonik, dan optimasi rentang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Two-Sum Closest ≤ T pada keranjang N item: O(N log N) sorting + O(N) Two Pointers.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna memiliki daftar harga item `[12000, 25000, 35000, 48000]` dan butuh tepat 2 item dengan total maksimal mendekati gratis ongkir Rp60.000. Two Pointers: l=0 (12rb), r=3 (48rb) → 12rb+48rb = 60rb == target! Jika target Rp55.000: 12rb+48rb=60rb &gt; 55rb → r=2 (35rb) → 12rb+35rb=47rb (best=47rb) → l=1 (25rb) → 25rb+35rb=60rb &gt; 55rb → r=1 berhenti. Hasil optimal = Rp47.000! Latihan: Mengapa harga dalam Rupiah sebaiknya disimpan sebagai integer (bukan float)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: logika algoritma in-memory untuk wawancara backend/fullstack; skema basis data SQL/NoSQL di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 2.D dan Bab 3.A ke skenario wawancara startup e-commerce Indonesia. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §12.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan kombinasi voucher dengan brute-force O(N^2) atau memakai tipe float sehingga Rp0,1 + Rp0,2 gagal menyamai Rp0,3.</p>
</details>
<details>
<summary><h3>B. Studi Kasus Ride-Hailing & Logistik (Slot Waktu Kurir, Overlap Tarif, & Geohash Prefix)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan penjadwalan shift pengemudi, penggabungan tarif lonjakan, dan pencocokan zona prefiks string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan masalah slot pengiriman kurir ke Merge Intervals / Difference Array dan pencocokan zona ke Trie/Hash Prefix.</p>
<h4>Poin bahasan</h4>
<ul><li>Menghitung jumlah kurir aktif bersamaan di tiap jam dari log `(masuk, keluar)`: pakai Difference Array (Bab 5.E) untuk rentang detik/menit atau Sweep Line (Bab 6.D).</li><li>Menggabungkan slot ketersediaan pengemudi yang tumpang tindih: urutkan berdasarkan waktu mulai dan gabungkan seperti Merge Intervals.</li><li>Pencocokan zona layanan berbasis Geohash (misal `'qqguw...'`): gunakan Trie atau pencocokan prefiks terpanjang (Longest Prefix Match, Bab 13.C).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sweep Line 1D memproses titik awal (+1) dan titik akhir (-1) interval secara terurut waktu untuk melacak jumlah aktivitas serentak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika koordinat waktu adalah menit dalam sehari [0..1440], Difference Array berjalan dalam O(N + 1440) = O(N) tanpa sorting!</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga perjalanan kurir dalam menit: [10, 40], [25, 60], [50, 80]. Dengan Difference Array (atau Sweep Line titik (10,+1), (25,+1), (40,-1), (50,+1), (60,-1), (80,-1)): jumlah kurir aktif berturut-turut: t=10(1), t=25(2), t=40(1), t=50(2), t=60(1), t=80(0). Puncak beban bersamaan = 2 kurir! Latihan: Kapan Sweep Line O(N log N) lebih baik daripada Difference Array untuk log timestamp Unix milidetik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemodelan interval dan prefiks string zona; routing graf jalan raya penuh dibahas di Buku 11 Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Difference Array (Bab 5.E), Interval (Bab 6.D), dan Trie Prefix (Bab 13.C). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §6 & §9; Aziz dkk., Elements of Programming Interviews in Python (2016) §13.</p>
<h4>Kesalahan umum</h4>
<p>Membuat array Difference berukuran 10^9 untuk timestamp detik Unix alih-alih menggunakan sorting event titik Sweep Line O(N log N).</p>
</details>
<details>
<summary><h3>C. Studi Kasus Fintech & Pembayaran (Deteksi Transaksi Ganda, Idempotency, & Rate Limiter)</h3></summary>
<p><strong>Catatan:</strong> Merancang penyaring transaksi berulang dalam jendela waktu t detik serta Sliding Window Rate Limiter berbasis Deque/Queue.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Sliding Window Rate Limiter per pengguna dan deteksi transaksi duplikat dalam rentang waktu Δt.</p>
<h4>Poin bahasan</h4>
<ul><li>Deteksi transaksi ganda (Contains Duplicate II/III): simpan `last_seen[(user_id, amount)]` di Hash Map; jika `curr_ts - prev_ts ≤ Δt`, tandai sebagai duplikat.</li><li>Idempotency Key store: petakan `idempotency_key → (response, expire_ts)` dalam Hash Map ditambah antrean FIFO untuk membersihkan entri kedaluwarsa.</li><li>Sliding Window Log Rate Limiter (maksimal K permintaan dalam W detik): simpan `deque` timestamp per `user_id`; buang timestamp `&lt; now - W` dari depan, lalu cek `len(dq) &lt; K`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sliding Window Rate Limiter membatasi laju permintaan tepat pada rentang waktu bergerak [now - W, now] menggunakan antrean timestamp.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Rate Limiter per panggilan `allow(user, now)`: O(1) amortisasi waktu (tiap timestamp masuk dan keluar 1 kali) dan O(K) ruang per pengguna aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rate Limiter batas K = 3 permintaan per W = 10 detik untuk user 'U1'. Masuk `t=1`: dq=[1] (len 1 ≤ 3 → Allow). `t=4`: dq=[1, 4] (Allow). `t=8`: dq=[1, 4, 8] (Allow). `t=9`: buang &lt; -1 (tak ada), len==3 → Reject! `t=12`: buang timestamp ≤ 2 (`1` dibuang!) → dq=[4, 8], len=2 &lt; 3 → push 12 → dq=[4, 8, 12] (Allow!). Latihan: Apa batas selisih `now - W` jika jendela 10 detik didefinisikan inklusif `[now - 9, now]` vs setengah-terbuka `(now - 10, now]`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: algoritma in-memory Rate Limiter & deteksi duplikat untuk wawancara coding; implementasi Redis terdistribusi dibahas di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Hash Map + Deque (Bab 2 & Bab 11.E) serta pola TimeMap (Bab 12.E). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §12; McDowell, Cracking the Coding Interview Ed. 6 (2015) §16.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Fixed Window Counter yang mengizinkan lonjakan 2×K permintaan di perbatasan menit (misal 3 request di t=59s dan 3 request di t=60s).</p>
</details>
<details>
<summary><h3>D. Normalisasi Data Teks Nusantara & Penanganan Unicode/UTF-8 pada String</h3></summary>
<p><strong>Catatan:</strong> Menangani perbedaan panjang byte UTF-8 vs jumlah karakter (rune/code point) dan normalisasi alamat/nama Indonesia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghindari bug indeks UTF-8 multibyte serta merancang pembersihan teks alamat/nama sebelum pencocokan string.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada UTF-8, karakter ASCII memakan 1 byte sedangkan emoji atau karakter beraksen memakan 2–4 byte; `len(s)` di Go/C++ menghitung byte, sedangkan di Python 3 menghitung code point.</li><li>Mengindeks byte mentah di tengah karakter multibyte memicu hasil korup atau panic; gunakan iterator rune (`[]rune` di Go) atau `unicodedata` di Python.</li><li>Normalisasi alamat/nama Nusantara (misal `'Jl. Sudirman No. 5'` vs `'jalan sudirman nomor 5'`): lakukan case-folding, hapus tanda baca, perluas singkatan standar lewat Hash Map lookup, dan rapikan spasi ganda.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Code point Unicode adalah identitas karakter abstrak, sedangkan UTF-8 adalah penyandian panjang-variabel 1–4 byte atas code point tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembalikan string UTF-8 yang benar harus membalik urutan code point (atau grapheme cluster), bukan membalik array byte mentah.</p>
<h4>Contoh &amp; latihan</h4>
<p>String `'Café'` berpanjang 4 karakter, tetapi dalam UTF-8 huruf `'é'` (`U+00E9`) disandikan sebagai 2 byte (`0xC3 0xA9`), sehingga panjang byte-nya adalah 5! Jika kode C++/Go membalik 5 byte mentah secara langsung, dua byte `'é'` tertukar posisinya dan menjadi urutan UTF-8 tidak valid. Mengonversi ke array rune/code point `[C, a, f, é]` lalu membaliknya menghasilkan `'éfaC'` yang valid. Latihan: Bagaimana merancang kamus singkatan alamat (`{'jl': 'jalan', 'no': 'nomor', 'kel': 'kelurahan'}`) agar tetap O(N)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kesadaran UTF-8 dan normalisasi teks praktis; algoritma pencocokan fuzzy NLP/embedding dibahas di Bidang Kecerdasan Buatan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemrosesan karakter (Bab 7) untuk konteks aplikasi nyata di Indonesia. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §6; The Unicode Consortium, The Unicode Standard (2023); Pike, Strings, bytes, runes and characters in Go, The Go Blog (2013).</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan array frekuensi tetap `freq[128]` atau `freq[256]` untuk masukan teks pengguna bebas tanpa memvalidasi apakah input hanya ASCII.</p>
</details>
<details>
<summary><h3>E. Menulis Kode Bersih, Modular, & Mudah Diuji dalam Batas Waktu 45 Menit</h3></summary>
<p><strong>Catatan:</strong> Menerapkan penamaan variabel deskriptif, fungsi pembantu (helper), dan early return agar kode wawancara mudah dibaca pewawancara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun struktur kode wawancara yang rapi, modular, dan bebas duplikasi logika dalam waktu &lt; 20 menit.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan nama variabel bermakna (`left`, `right`, `window_sum`, `char_freq`) alih-alih huruf tunggal acak (`a`, `b`, `x`, `tmp`) yang sulit dilacak saat dry run.</li><li>Pecah sub-tugas berulang ke dalam fungsi pembantu kecil (misal `expand_palindrome(l, r)` atau `is_valid(r, c)`) agar fungsi utama tetap ringkas.</li><li>Gunakan *early return* untuk kasus dasar (`if not nums: return 0`) agar tingkat indentasi kode tetap dangkal dan mudah dibaca.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Clean Interview Code adalah kode yang langsung menunjukkan maksud algoritmiknya dengan minimal percabangan bersarang dan nama simbol yang jelas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan praktis: usahakan setiap fungsi wawancara maksimal ~25–35 baris dengan maksimal 2–3 tingkat indentasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal Valid Palindrome atau Longest Palindromic Substring, menulis logika loop `while l ≥ 0 and r &lt; n and s[l] == s[r]` dua kali (sekali untuk pusat ganjil, sekali untuk genap) menggandakan peluang bug off-by-one. Mengekstrak `def expand(l, r) -&gt; tuple[int, int]` memangkas kode separuh dan memudahkan pengujian! Latihan: Refaktor pola `can_split` dari Bab 10.E menjadi fungsi helper terpisah dari loop Binary Search-nya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kebersihan kode di lingkungan wawancara coding; prinsip arsitektur perangkat lunak skala besar dibahas di rumpun RPL.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dan menyiapkan transisi menuju teknik debugging dan pengujian di Bab 16. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Martin, Clean Code (2008) §2–§3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis seluruh logika kompleks dalam satu fungsi raksasa 70 baris penuh variabel `i, j, k, l, m` sehingga pewawancara kehilangan alur saat membaca.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Strategi Debugging, Edge Cases, & Komunikasi Wawancara</h2></summary>
<p><strong>Catatan:</strong> Menguasai daftar periksa kasus tepi, teknik dry run di papan tulis, cara merespons petunjuk, dan pertanyaan lanjutan skala besar.</p>
<details>
<summary><h3>A. Daftar Periksa Edge Cases Wajib Array & String</h3></summary>
<p><strong>Catatan:</strong> Mengaudit setiap solusi wawancara terhadap enam kategori masukan ekstrem sebelum menyatakan kode selesai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi dan menguji seluruh kasus tepi utama (kosong, 1 elemen, duplikat, negatif, batas tipe, tak ada solusi) secara sistematis.</p>
<h4>Poin bahasan</h4>
<ul><li>Ukuran ekstrem: array/string kosong (`[]`, `''`), panjang 1 (`[x]`), atau panjang 2.</li><li>Nilai ekstrem: seluruh elemen sama/duplikat (`[5, 5, 5]`), seluruhnya negatif, memuat nol, atau nilai batas `INT_MIN` / `INT_MAX`.</li><li>Kondisi batas jawaban: tidak ada solusi yang valid, atau seluruh array merupakan satu jawaban utuh (misal tidak ada pengurangan pada Sliding Window).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Edge Case Audit adalah pemeriksaan sistematis atas masukan batas yang sering memicu pembagian nol, indeks -1, atau perulangan tak terbatas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>6 Kategori Uji Wajib: `{kosong, tunggal, semua sama, terurut/terbalik, negatif/nol, batas tipe/tak ada hasil}`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan kode mencari rata-rata maksimum subarray berpanjang K. Jika diuji dengan `nums = [5]`, `K = 1` → aman. Bagaimana jika `nums = [-1, -2, -3]`, `K = 2`? Jika variabel `max_sum` diinisialisasi dengan `0` (bukan `-infinity` atau jumlah jendela pertama!), kode salah mengembalikan `0` alih-alih `-1,5`! Latihan: Sebutkan 3 edge case wajib untuk soal `Merge Intervals`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: audit edge case pada struktur linear & Hash Map; edge case pointer null pada Tree/Graph dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis catatan kesalahan umum dari Bab 1–14 ke dalam satu daftar periksa sebelum dry run di 16.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menginisialisasi variabel pelacak nilai maksimum (`best_max = 0`) pada soal yang mengizinkan seluruh angka masukan bernilai negatif.</p>
</details>
<details>
<summary><h3>B. Teknik Dry Run (Trace Tabel Variabel) di Papan Tulis / Dokumen Teks</h3></summary>
<p><strong>Catatan:</strong> Menelusuri eksekusi kode baris demi baris memakai tabel status variabel nyata untuk menemukan bug sebelum menekan Run.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan dry run terstruktur dengan contoh kecil (berukuran 3–5 elemen) dan menemukan bug logika sendiri.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilih contoh uji non-trivial berukuran kecil (3–5 elemen, jangan terlalu kecil seperti 1 elemen dan jangan terlalu besar seperti 10 elemen).</li><li>Tulis tabel kolom berisi variabel kunci (`i, l, r, curr_sum, map, ans`) dan perbarui nilainya secara jujur sesuai kode yang tertulis—bukan sesuai yang Anda harapkan!</li><li>Periksa kondisi terminasi loop (iterasi terakhir) dan nilai kembalian tepat setelah loop keluar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dry Run (Hand Tracing) adalah simulasi manual eksekusi kode pada masukan uji konkret untuk memverifikasi alur kontrol dan state memori.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran contoh ideal dry run: 3 ≤ N ≤ 5 (cukup memicu minimal 1 kali setiap cabang `if/else` dan `while`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat melakukan dry run Binary Search pada `[2, 5, 8]`, target `5`: tulis kolom `l | r | mid | nums[mid]`. Baris 1: `0 | 2 | 1 | 5 == 5 → return 1`. Lalu uji kasus tak ketemu target `6`: Baris 1: `0 | 2 | 1 | 5 &lt; 6 → l=2`; Baris 2: `2 | 2 | 2 | 8 &gt; 6 → r=1`; Baris 3: `l(2) &gt; r(1)` loop berhenti → return `-1`. Dalam 30 detik, kedua jalur kode terverifikasi! Latihan: Lakukan dry run tabel untuk `Remove Duplicates` pada `[1, 1, 2]`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: teknik verifikasi manual di wawancara; unit testing otomatis penuh dengan pytest/JUnit di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi daftar periksa edge case (16.A) dan mendasari rubrik evaluasi di Bab 17.E. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan dry run sambil membaca 'niat di kepala' dan melewatkan baris kondisi yang sebenarnya salah ketik (misal `l &lt; r` padahal seharusnya `l ≤ r`).</p>
</details>
<details>
<summary><h3>C. Mengatasi Kebuntuan Saat Wawancara & Merespons Petunjuk Pewawancara</h3></summary>
<p><strong>Catatan:</strong> Menggunakan pemicu pola sistematis saat buntu dan berkolaborasi aktif ketika pewawancara memberikan petunjuk (hint).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu keluar dari kebuntuan dengan teknik Data Structure Brainstorm dan menindaklanjuti petunjuk pewawancara secara efektif.</p>
<h4>Poin bahasan</h4>
<ul><li>Saat buntu: (1) coba kasus kecil manual (Do It Yourself), (2) lakukan Data Structure Brainstorm (coba Hash Map → Sorting/Two Pointers → Heap → Stack → Trie), (3) lihat apakah bisa menukar ruang untuk waktu.</li><li>Jika pewawancara memberi petunjuk (misal 'Apakah urutan elemen penting?'), anggap itu sinyal emas untuk langsung mengeksplorasi sorting atau Hash Map—jangan diabaikan!</li><li>Tetap komunikasikan apa yang sedang dicoba agar pewawancara bisa memandu jika arahnya melenceng.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Data Structure Brainstorm adalah pemindaian terstruktur atas daftar struktur data inti untuk mencocokkan operasi bottleneck masalah dengan struktur tercepatnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan cek cepat saat buntu: `Hash Map (O(1) lookup) → Sort + Two Pointers/Binary Search (O(N log N)) → Monotonic Stack/Deque → Prefix Sum`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kandidat buntu mencari panjang subarray berjumlah K pada angka negatif. Pewawancara bertanya: 'Bagaimana jika Anda sudah tahu jumlah dari indeks 0 sampai j?' Kandidat langsung menangkap petunjuk tersebut, menyadari `sum(i..j) = pref[j] - pref[i]`, lalu memadukannya dengan Hash Map untuk menyelesaikannya dalam O(N)! Latihan: Jika pewawancara bertanya 'Bisakah ini diselesaikan tanpa memori tambahan O(N)?', pola apa yang patut dicoba pertama kali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: strategi pemecahan masalah kolaboratif selama wawancara live.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kerangka BUD (Bab 1.B) ke strategi komunikasi di 16.D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Terlalu lama diam berpikir dalam hati (&gt; 2 menit tanpa bicara) atau bersikeras mempertahankan ide awal yang keliru meskipun pewawancara sudah memberi petunjuk arah lain.</p>
</details>
<details>
<summary><h3>D. Menjelaskan Kompleksitas Waktu & Ruang secara Akurat</h3></summary>
<p><strong>Catatan:</strong> Menghindari kesalahan umum seperti mencampuradukkan N dan K, melupakan panjang string L, atau menghitung memori output secara keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mempresentasikan analisis Big-O waktu dan ruang secara presisi termasuk membedakan auxiliary space vs total space.</p>
<h4>Poin bahasan</h4>
<ul><li>Selalu definisikan simbol variabelnya (misal N = jumlah kata, K = panjang rata-rata kata, M = ukuran alfabet) sebelum menyebut `O(N · K)`.</li><li>Jangan lupakan biaya tersembunyi: membandingkan atau meng-hash string berpanjang K memakan waktu O(K), bukan O(1)!</li><li>Bedakan *auxiliary space* (memori tambahan di luar input & output) dari *total space* (misal hasil output sebesar O(N) vs ruang kerja O(1)).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Auxiliary Space adalah memori kerja ekstra yang dialokasikan algoritma di luar ukuran data masukan dan struktur keluaran wajib.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh presisi Group Anagrams: N kata, maks panjang K → O(N · K log K) waktu jika sort kunci, O(N · K) ruang untuk menyimpan hasil & map.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal mencari semua anagram di kamus N kata berpanjang L: menyebut kompleksitasnya 'O(N log N)' adalah KELIRU karena melupakan faktor panjang string L (mengurutkan tiap kata butuh O(L log L) dan memasukkan ke Hash Map butuh O(L))! Jawaban akuratnya adalah O(N · L log L) atau O(N · L) dengan kunci frekuensi 26. Latihan: Berapa kompleksitas waktu dan ruang tambahan sebenarnya dari algoritma Rotasi Array Three-Reversal?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: akurasi pelaporan Big-O pada masalah Array/String/Hash Map.</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan aspek komunikasi teknis sebelum membahas skenario lanjutan (follow-up) skala besar di 16.E. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VI; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §3.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut kompleksitas operasi perbandingan string atau salinan array di dalam loop sebagai O(1).</p>
</details>
<details>
<summary><h3>E. Pertanyaan Lanjutan (Follow-Up) Klasik: Data Stream, Skala 100 GB, & Multithreading</h3></summary>
<p><strong>Catatan:</strong> Menjawab pertanyaan penutup wawancara Senior tentang bagaimana solusi bekerja bila data tidak muat di RAM atau datang sebagai stream.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengadaptasi solusi Array/String/Hash Map ke skenario data stream tak terbatas atau file raksasa 100 GB (External Memory).</p>
<h4>Poin bahasan</h4>
<ul><li>Data tidak muat di RAM (misal file log 100 GB, RAM 4 GB): gunakan External Merge Sort atau partisi Hash Sharding ke B berkas disk (`hash(key) % B`), lalu proses tiap berkas secara independen.</li><li>Data Stream tak berujung (misal Median / Top-K / Rate Limiter): hindari menyimpan seluruh riwayat; pakai Min/Max-Heap ukuran tetap, Reservoir Sampling, atau struktur probabilistik (Bloom Filter / Count-Min Sketch).</li><li>Akses konkuren (multithreading): jelaskan kebutuhan Read-Write Lock atau Striping Lock per bucket/shard pada LRU Cache.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Sharding ke Disk mempartisi himpunan data raksasa ke B berkas terpisah berdasarkan nilai hash kunci sehingga kunci identik pasti jatuh ke berkas yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan membagi file 100 GB ke B = 100 partisi lewat `hash(url) % 100`, tiap partisi berukuran ~1 GB dan muat di RAM 4 GB!</p>
<h4>Contoh &amp; latihan</h4>
<p>Follow-up klasik: 'Bagaimana mencari Top-100 kata paling sering dari log pencarian 500 GB?' Solusi: (1) Alirkan file dan partisi tiap kata ke 500 file sementara memakai `hash(word) % 500` (~1 GB/file); (2) Di tiap file, hitung frekuensi memakai Hash Map dan simpan Top-100 ke Min-Heap lokal; (3) Gabungkan ke-500 hasil lokal dengan 500-way merge atau Heap akhir untuk mendapat Top-100 global! Latihan: Mengapa Hash Sharding lebih unggul daripada memotong file secara berurutan per 1 GB untuk tugas deduplikasi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola konseptual follow-up coding interview; arsitektur terdistribusi penuh (Kafka/Cassandra) dibahas di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dan menjadi jembatan langsung menuju Perancangan Sistem di Buku 26. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §9 & §16; Aziz dkk., Elements of Programming Interviews in Python (2016) §20–§21.</p>
<h4>Kesalahan umum</h4>
<p>Menjawab 'tinggal pakai server dengan RAM 500 GB' alih-alih menunjukkan teknik External Sorting, Hash Sharding, atau Streaming.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Bank Latihan Terstruktur & Simulasi Sprint 45 Menit</h2></summary>
<p><strong>Catatan:</strong> Menyediakan 4 paket simulasi bertingkat (Easy hingga Hard) beserta rubrik evaluasi mandiri kesiapan wawancara.</p>
<details>
<summary><h3>A. Paket Sprint 1 (Easy–Medium): Hash Map & Two Pointers (5 Soal Terpilih)</h3></summary>
<p><strong>Catatan:</strong> Latihan kecepatan dasar (target 10–15 menit/soal) untuk mengukuhkan pola komplemen, frekuensi, dan dua pointer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan soal fundamental Hash Map dan Two Pointers dengan bersih tanpa kesalahan indeks.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1: Two Sum (target O(N) one-pass Hash Map) & Two Sum II Terurut (target O(1) ruang).</li><li>Soal 2: Group Anagrams (kunci kanonik frekuensi 26 huruf dalam O(NK)).</li><li>Soal 3: Valid Palindrome & Move Zeroes (Two Pointers konvergen dan searah O(1) ruang).</li><li>Soal 4: Container With Most Water (pemangkasan dua ujung O(N)).</li><li>Soal 5: 3Sum (sorting + Two Pointers sambil melewati duplikat dalam O(N^2)).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Paket Sprint 1 menguji penguasaan mekanik dasar sebelum melangkah ke jendela geser dan prefiks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target waktu Sprint 1: 5 soal selesai tuntas termasuk dry run dalam ≤ 60 menit (rata-rata 12 menit/soal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi cepat Soal 5 (3Sum) pada `[-1, 0, 1, 2, -1, -4]`: urutkan jadi `[-4, -1, -1, 0, 1, 2]`. i=0(-4): l=1(-1), r=5(2) → -4+(-1)+2=-3 &lt; 0. i=1(-1): l=2(-1), r=5(2) → 0! Catat `[-1, -1, 2]`. Geser l=3(0), r=4(1) → -1+0+1=0! Catat `[-1, 0, 1]`. i=2(-1): sama dengan `nums[1]` → lewati! Hasil: `[[-1, -1, 2], [-1, 0, 1]]`. Latihan: Uji kode 3Sum Anda pada masukan `[0, 0, 0, 0]`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: latihan terkurasi pola Bab 2 dan Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menguji langsung materi Bab 2 dan Bab 3 sebelum Paket Sprint 2 di 17.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §1; Aziz dkk., Elements of Programming Interviews in Python (2016) §5 & §12.</p>
<h4>Kesalahan umum</h4>
<p>Terburu-buru menganggap 3Sum selesai tanpa menguji masukan seluruhnya nol `[0, 0, 0, 0]` atau array panjang &lt; 3.</p>
</details>
<details>
<summary><h3>B. Paket Sprint 2 (Medium): Sliding Window & Prefix Sum (5 Soal Terpilih)</h3></summary>
<p><strong>Catatan:</strong> Melatih ketepatan batas jendela geser, transformasi +1/-1, dan penggabungan interval.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih secara tepat antara Sliding Window dan Prefix Sum + Hash Map dalam simulasi 45 menit.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1: Longest Substring Without Repeating Characters (Expand–Shrink / lompat `last_seen` O(N)).</li><li>Soal 2: Permutation in String / Find All Anagrams (jendela ukuran tetap + counter `matches`).</li><li>Soal 3: Subarray Sum Equals K (Prefix Sum + Hash Map untuk angka negatif).</li><li>Soal 4: Product of Array Except Self (Left–Right Pass O(1) ruang tambahan).</li><li>Soal 5: Merge Intervals & Insert Interval (sorting dan batas `max(end)`).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Paket Sprint 2 menguji kemampuan mengenali sinyal monotonisitas jendela vs kebutuhan tabel akumulatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target waktu Sprint 2: 2 soal Medium dalam 45 menit (standar sesi wawancara perusahaan teknologi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi Soal 2 pada `s1 = 'ab'`, `s2 = 'eidbaooo'`: jendela tetap ukuran 2 pada `s2`. `'ei'` (tak cocok), `'id'` (tak cocok), `'db'` (tak cocok), `'ba'` (frekuensi `{a:1, b:1}` == `s1` → True!). Dengan menjaga variabel `matches` 26 huruf, setiap geseran hanya memperbarui 2 karakter dalam O(1). Latihan: Kerjakan Soal 3 dan Soal 4 berurutan dalam satu sesi 40 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: latihan terkurasi pola Bab 4, 5, dan 6.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Bab 4–6 sebelum tantangan Medium–Hard di 17.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8–§9; Aziz dkk., Elements of Programming Interviews in Python (2016) §12–§13.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memakai Sliding Window pada Soal 3 (Subarray Sum Equals K) yang mengizinkan elemen negatif.</p>
</details>
<details>
<summary><h3>C. Paket Sprint 3 (Medium–Hard): Monotonic Stack, Binary Search on Answer, & LRU (5 Soal Terpilih)</h3></summary>
<p><strong>Catatan:</strong> Menguji pola tumpukan monotonik, optimasi ruang jawaban biner, dan implementasi desain struktur data O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuntaskan soal Medium–Hard dalam batas waktu 45 menit termasuk pengujian edge case.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1: Daily Temperatures / Next Greater Element II (Monotonic Decreasing Stack + indeks sirkular).</li><li>Soal 2: Trapping Rain Water (Two Pointers O(1) ruang atau Stack).</li><li>Soal 3: Search in Rotated Sorted Array & Koko Eating Bananas (Binary Search indeks vs ruang jawaban).</li><li>Soal 4: LRU Cache (Hash Map + Doubly Linked List sentinel head/tail O(1)).</li><li>Soal 5: Insert Delete GetRandom O(1) (Array Swap-with-Last + Index Map).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Paket Sprint 3 menyimulasikan tingkat kesulitan wawancara tingkat Mid-Level hingga Senior di FAANG dan unicorn regional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target waktu Sprint 3: 1 soal desain (LRU) atau 1 soal Hard dalam 45 menit penuh beserta analisis kompleksitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi cepat Soal 1 varian sirkular pada `[1, 2, 1]`: iterasi indeks `i` dari `0` sampai `2*N - 1` (`0..5`) memakai `idx = i % N`. i=0(1): stack=[0]. i=1(2 &gt; 1): pop 0 → `ans[0]=2`, push 1. i=2(1): stack=[1, 2]. i=3(1): stack=[1, 2]. i=4(2 &gt; 1): pop 2 → `ans[2]=2`! Sisa stack=[1] bernilai `-1`. Hasil: `[2, -1, 2]`. Latihan: Implementasikan LRU Cache dari nol dalam &lt; 20 menit tanpa melihat catatan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: latihan terkurasi pola Bab 10, 11, dan 12.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Bab 10–12 sebelum tantangan tingkat Hard di 17.D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §10 & §16; Aziz dkk., Elements of Programming Interviews in Python (2016) §8 & §11–§12.</p>
<h4>Kesalahan umum</h4>
<p>Menghabiskan seluruh 45 menit hanya untuk menulis Doubly Linked List pada LRU Cache karena tidak memakai dummy sentinel `head` dan `tail`.</p>
</details>
<details>
<summary><h3>D. Paket Sprint 4 (Hard): Minimum Window, Rolling Hash/KMP, & Median 2 Array (5 Soal Terpilih)</h3></summary>
<p><strong>Catatan:</strong> Menguji ketahanan kandidat pada soal bertaraf Hard yang menuntut kombinasi dua teknik sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memecahkan soal Hard bertempo tinggi dalam 45 menit dengan invarian yang terbukti benar.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1: Minimum Window Substring (Sliding Window dengan `have == need` dalam O(|S| + |T|)).</li><li>Soal 2: Sliding Window Maximum (Monotonic Deque dalam O(N)).</li><li>Soal 3: Largest Rectangle in Histogram (Monotonic Increasing Stack dengan sentinel 0).</li><li>Soal 4: Shortest Palindrome / Longest Duplicate Substring (KMP/Z-Algorithm atau Binary Search + Double Rolling Hash).</li><li>Soal 5: Median of Two Sorted Arrays (Binary Search partisi O(log min(M, N))).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Paket Sprint 4 adalah simulasi babak akhir (onsite / bar raiser) untuk menguji ketenangan, ketelitian indeks, dan optimasi batas bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target waktu Sprint 4: 1 soal Hard tuntas dalam 45 menit (5' klarifikasi, 15' desain + bukti, 15' kode, 10' dry run & edge cases).</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi Soal 4 (Shortest Palindrome: tambah huruf minimal di depan `s = 'aacecaaa'`): balik `rev = 'aaacecaa'`, gabungkan `t = s + '#' + rev = 'aacecaaa#aaacecaa'`. Hitung nilai LPS terakhir (Bab 8.B): `lps[-1] = 7` (yaitu `'aacecaa'`). Maka cukup ambil sisa belakang `rev[:len(s) - 7] = 'a'` lalu tempel di depan `s` → `'aaacecaaa'`! Latihan: Jalankan uji batas pada `Median of Two Sorted Arrays` saat salah satu array kosong `[]`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: latihan terkurasi pola Hard dari Bab 4, 8, 10, dan 11.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh teknik tingkat lanjut Buku 22 sebelum rubrik evaluasi mandiri di 17.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9 & §32; Aziz dkk., Elements of Programming Interviews in Python (2016) §11–§12.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba langsung mengetik kode Median of Two Sorted Arrays tanpa menggambar kondisi batas `maxLeftA ≤ minRightB` dan penanganan elemen ganjil vs genap.</p>
</details>
<details>
<summary><h3>E. Rubrik Evaluasi Mandiri Kode Wawancara</h3></summary>
<p><strong>Catatan:</strong> Menilai hasil latihan sprint secara objektif berdasarkan empat dimensi yang digunakan komite rekrutmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengaudit rekaman latihan sendiri secara jujur untuk mengidentifikasi titik lemah sebelum wawancara nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Dimensi 1 — Pemecahan Masalah (Problem Solving): apakah klarifikasi dilakukan di awal dan optimasi BUD/BCR tercapai?</li><li>Dimensi 2 — Ketepatan & Efisiensi Kode: apakah kode bebas bug indeks saat dry run dan mencapai kompleksitas waktu/ruang optimal?</li><li>Dimensi 3 — Kebersihan & Struktur: apakah penamaan variabel jelas, modular, dan bebas duplikasi?</li><li>Dimensi 4 — Pengujian & Komunikasi: apakah kandidat menemukan edge cases sendiri sebelum diminta pewawancara?</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rubrik Evaluasi Mandiri memetakan performa latihan ke skala penilaian standar wawancara teknis (No Hire, Lean Hire, Hire, Strong Hire).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kesiapan minimal sebelum wawancara nyata: konsisten menyelesaikan 2 soal Medium dalam 45 menit dengan ≤ 1 bug minor yang ditemukan sendiri saat dry run.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pada Sprint 2 kandidat berhasil menemukan solusi O(N) untuk Subarray Sum Equals K, tetapi lupa inisialisasi `count = {0: 1}` dan baru menyadarinya saat melakukan dry run `[3, 4], K=7` lalu langsung memperbaikinya sebelum menekan Run, penilaian tetap berada di level **Hire / Strong Hire** karena kemampuan verifikasi mandiri terbukti! Sebaliknya, kode yang baru ketahuan gagal setelah pewawancara menunjukkan kasus kosong turun ke Lean Hire. Latihan: Catat 3 pola kesalahan yang paling sering muncul di sprint Anda minggu ini.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: evaluasi diri pasca-latihan; strategi negosiasi tawaran kerja di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dan mengantar ke peta sintesis akhir di Bab 18. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur kesiapan hanya dari jumlah soal yang pernah dibaca solusinya, bukan dari kemampuan mengetik ulang dan melakukan dry run bersih tanpa bantuan.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Peta Pemilihan Pola & Jembatan ke Buku Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh pola Array, String, dan Hash Map dalam pohon keputusan cepat, matriks kompleksitas, serta jembatan ke Buku 23.</p>
<details>
<summary><h3>A. Pohon Keputusan Pemilihan Pola Array & String</h3></summary>
<p><strong>Catatan:</strong> Memetakan ciri-ciri soal Array dan String dalam 30 detik ke pola optimalnya (Two Pointers, Sliding Window, Prefix Sum, atau Binary Search).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan soal Array/String baru ke pola penyelesaian yang tepat hanya dari kata kunci dan batasan masukan.</p>
<h4>Poin bahasan</h4>
<ul><li>Array sudah terurut (atau boleh diurutkan) & mencari pasangan/triplet/titik potong → Two Pointers O(N) atau Binary Search O(log N).</li><li>Subarray/substring kontinu terpanjang/terpendek dengan semua elemen ≥ 0 → Sliding Window O(N).</li><li>Subarray kontinu dengan target jumlah TEPAT K atau mengandung bilangan negatif → Prefix Sum + Hash Map O(N) (atau Monotonic Deque jika sum ≥ K).</li><li>Mencari nilai kapasitas/kecepatan minimum yang layak (minimax) → Binary Search on Answer O(N log R); pencocokan pola substring → KMP / Z-Algorithm / Rolling Hash.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon keputusan pola adalah panduan cabang biner untuk menghubungkan kata kunci soal dengan teknik algoritmik tercepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan cepat subarray: `semua ≥ 0 & panjang opt → Sliding Window`; `ada negatif & tepat K → Prefix Sum + Hash Map`; `rentang kueri statis → Prefix Sum`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal baru: 'Diberikan array biaya tugas dan jumlah hari D, cari kapasitas kerja harian minimum agar semua tugas selesai dalam D hari.' Kata kunci: 'kapasitas minimum' dan sifat monotonik (jika kapasitas C cukup, C+1 pasti cukup) → langsung pilih **Binary Search on Answer** (Bab 10.D) dalam O(N log S), tanpa ragu mencoba Sliding Window! Latihan: Pola apa yang dipilih jika diminta 'jumlah subarray dengan tepat 3 angka ganjil'?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pohon keputusan untuk pola linear Bab 1–14; pola Tree, Graph, dan Rekursi dipetakan di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 3, 4, 5, 8, dan 10 sebelum pohon keputusan struktur data di 18.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Laaksonen, Competitive Programmer's Handbook (2018) §3 & §8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Sliding Window untuk soal yang mengandung bilangan negatif atau memakai Binary Search pada array tak terurut yang tak punya sifat monotonik.</p>
</details>
<details>
<summary><h3>B. Pohon Keputusan Struktur Data Pendukung (Hash Map vs Stack vs Trie vs Heap)</h3></summary>
<p><strong>Catatan:</strong> Memilih struktur data pendamping paling ringkas saat array/string membutuhkan akses cepat, pelacakan urutan, atau kompresi prefiks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memutuskan antara Hash Map/Set, Monotonic Stack/Deque, Trie, dan Heap dalam desain solusi wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Butuh lookup komplemen, frekuensi, atau deduplikasi O(1) → Hash Map / Hash Set (atau array[26] jika huruf kecil ASCII).</li><li>Butuh elemen lebih besar/kecil terdekat di kiri/kanan atau maksimum jendela geser → Monotonic Stack / Monotonic Deque O(N).</li><li>Butuh pencarian prefiks, wildcard, atau XOR biner maksimum → Trie / Bitwise Trie O(L).</li><li>Butuh Top-K elemen atau menggabungkan K daftar terurut → Min/Max-Heap O(N log K) (atau Bucket Sort O(N) untuk Top-K frekuensi).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan struktur data pendukung mencocokkan operasi dominan (lookup, ekstrem terdekat, prefiks, atau Top-K) dengan struktur berbiaya terendah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan O(1) Cache: `LRU = Hash Map + DLL`; `LFU = Hash Map + Freq DLL`; `RandomizedSet = Array + Index Map`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal baru: 'Untuk setiap harga saham harian, hitung berapa hari berturut-turut sebelumnya yang harganya ≤ harga hari ini (Stock Span).' Kebutuhan inti: mencari elemen lebih besar terdekat di sebelah kiri → langsung pilih **Monotonic Decreasing Stack** (Bab 11.C) yang berjalan dalam O(N) murni! Latihan: Struktur data apa yang dipilih jika diminta mendesain struktur `insert`, `remove`, dan `getRandom` dalam O(1)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemilihan struktur data linear & asosiatif Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 2, 11, 12, 13, dan 14 menuju tabel ringkas kompleksitas di 18.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §8–§13; Skiena, Algorithm Design Manual Ed. 3 (2020) §3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Heap O(N log N) untuk masalah Next Greater Element atau Sliding Window Maximum yang sebenarnya punya solusi O(N) via Monotonic Stack/Deque.</p>
</details>
<details>
<summary><h3>C. Matriks Ringkas Kompleksitas Waktu & Ruang 25 Pola Inti Buku 22</h3></summary>
<p><strong>Catatan:</strong> Menyajikan referensi cepat kompleksitas waktu, ruang tambahan, dan syarat prasyarat dari seluruh pola utama Buku 22.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi apakah kompleksitas solusi yang diusulkan sudah menyamai batas optimal (BCR) sebelum menulis kode.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelas O(N) waktu & O(1) ruang: Two Pointers, Sliding Window tetap, Three-Reversal Rotation, Cyclic Sort, Boyer–Moore Voting, Expand-Palindrome O(N^2)/O(1), Staircase Search O(M+N).</li><li>Kelas O(N) waktu & O(N) ruang: Hash Map Komplemen, Prefix Sum + Hash Map, Sliding Window Dinamis/Min Window, Monotonic Stack/Deque, Longest Consecutive Sequence, Bucket Sort Top-K.</li><li>Kelas O(N log N) / O(N log K) / O(log N): Sort + Merge Intervals, Binary Search & Median O(log min(M,N)), Binary Search on Answer O(N log R), Merge K Lists O(N log K), KMP/Z O(N+M).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks kompleksitas adalah lembar rujukan cepat untuk memastikan kecocokan antara batasan ukuran masukan N dan target waktu eksekusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Panduan batas N pada wawancara: `N ≤ 10^6 → wajib O(N) atau O(N log N)`; `N ≤ 10^3 → O(N^2) masih aman`; `N ≤ 20 → eksponensial/backtracking`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pewawancara menyebut panjang array `N = 10^5` untuk soal Maximum Subarray / Subarray Sum Equals K, matriks langsung menolak solusi O(N^2) (10^10 operasi) dan mengarahkan ke Prefix Sum + Hash Map O(N) (10^5 operasi). Sebaliknya jika diminta ruang O(1) pada array terurut `N = 10^5`, matriks mengarahkan ke Two Pointers atau Binary Search. Latihan: Sebutkan 3 algoritma dalam matriks ini yang berjalan dalam O(N) waktu dan O(1) ruang tambahan!</p>
<h4>Batas Cakupan</h4>
<p>Fokus: referensi cepat kompleksitas pola Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan ringkasan komprehensif seluruh Bab 1–17. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VI; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §3.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor panjang string K atau jumlah bucket alfabet |Σ| saat membaca kompleksitas tabel ringkas.</p>
</details>
<details>
<summary><h3>D. Peta Kesalahan Umum Paling Fatal di Wawancara FAANG & Startup</h3></summary>
<p><strong>Catatan:</strong> Merangkum kesalahan berulang yang paling sering menyebabkan penolakan kandidat meskipun ide utamanya sudah benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghindari kesalahan fatal implementasi dan komunikasi selama sesi wawancara langsung.</p>
<h4>Poin bahasan</h4>
<ul><li>Langsung mengetik tanpa klarifikasi asumsi (negatif, duplikat, terurut, Unicode, kasus kosong).</li><li>Mengubah ukuran array atau melakukan konkatenasi string `s += c` / slicing `arr[i:j]` di dalam loop tanpa menyadari biaya O(N^2).</li><li>Menggunakan Sliding Window pada array bermuatan bilangan negatif, atau lupa inisialisasi `{0: 1}` pada Prefix Sum + Hash Map.</li><li>Terjebak infinite loop Binary Search (`l = mid` pada `l &lt; r`), lupa reset `visited`/`is_end` pada Trie, atau lupa menyalin sisa array pada Merge.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fatal Interview Pitfalls adalah kelompok bug diam (silent bugs) dan kelalaian komunikasi yang menurunkan skor teknis di bawah ambang lulus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>4 Pilar Anti-Gagal: `Klarifikasi dulu → Sebutkan Brute Force & BCR → Dry Run tabel sebelum Run → Audit 6 Edge Cases`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada wawancara live, kandidat sering menulis `mid = (l + r) // 2` dan `l = mid` saat mencari indeks terakhir, lalu kode hang saat diuji pada `[1, 2]`. Dengan membiasakan template Lower/Upper Bound (Bab 10.A) serta dry run 2-elemen (Bab 16.B), jebakan ini hilang sepenuhnya. Latihan: Tinjau ulang catatan kesalahan umum di Bab 4.E, 5.B, dan 10.A lalu buat checklist pribadi Anda.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: rangkuman jebakan teknis lintas bab Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis seluruh bagian `Kesalahan umum` dari Bab 1–17. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VII; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan 'kode saya sudah selesai' tepat setelah baris terakhir diketik tanpa melakukan dry run maupun pengecekan kasus tepi.</p>
</details>
<details>
<summary><h3>E. Jembatan menuju Buku 23 (Wawancara Teknis: Tree, Graph, dan Rekursi)</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan struktur data linear Buku 22 dengan struktur non-linear (Tree, Graph) dan rekursi/backtracking di Buku 23.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melihat bagaimana pola Array/String/Hash Map Buku 22 menjadi blok bangunan bagi soal Tree, Graph, dan Rekursi di Buku 23.</p>
<h4>Poin bahasan</h4>
<ul><li>Banyak soal Tree dan Graph di Buku 23 langsung memakai pola Buku 22: Prefix Sum + Hash Map pada Path Sum III di Binary Tree, Level Order BFS dengan Deque, serta Two Pointers / Sliding Window pada hasil inorder BST.</li><li>Trie (Bab 13) berpadu dengan DFS Backtracking di Buku 23 untuk menyelesaikan Word Search II pada papan grid 2D.</li><li>Setelah menguasai struktur linear (Buku 22), langkah estafet berikutnya adalah menaklukkan rekursi pohon, validasi BST, penelusuran graf BFS/DFS, dan backtracking di Buku 23.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Transisi Linear-ke-Hierarkis memindahkan pola traversal indeks satu dimensi ke traversal rekursif dan antrean pada struktur bercabang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Path Sum III (Tree) = DFS + Prefix Sum Hash Map `{0: 1}` (Bab 5.B) + Backtrack hapus `curr_sum` saat naik!</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal terkenal *Path Sum III* (cari jumlah jalur dari atas ke bawah di Binary Tree yang berjumlah K), intinya persis sama dengan *Subarray Sum Equals K* (Bab 5.B): simpan `count[curr_sum]` di Hash Map sepanjang jalur dari akar ke node saat ini, tambahkan `count[curr_sum - K]`, lalu kurangi `count[curr_sum] -= 1` saat DFS kembali naik ke induk! Latihan: Bagaimana memadukan `Trie` (Bab 13.A) dengan DFS grid untuk mencari seluruh kata kamus di papan huruf 4×4?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: jembatan konseptual menuju Buku 23; pembahasan penuh Tree, Graph, dan Backtracking berada di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menutup Blueprint Buku 22 dan mengantar estafet langsung menuju Blueprint Buku 23 (Wawancara Teknis: Tree, Graph, dan Rekursi). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4 & §8; Aziz dkk., Elements of Programming Interviews in Python (2016) §9 & §15–§16.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap topik Array/Hash Map terpisah dari Tree/Graph, padahal hampir separuh soal Tree/Graph wawancara mengandalkan Hash Map, Prefix Sum, dan Deque dari Buku 22.</p>
</details>
</details>
