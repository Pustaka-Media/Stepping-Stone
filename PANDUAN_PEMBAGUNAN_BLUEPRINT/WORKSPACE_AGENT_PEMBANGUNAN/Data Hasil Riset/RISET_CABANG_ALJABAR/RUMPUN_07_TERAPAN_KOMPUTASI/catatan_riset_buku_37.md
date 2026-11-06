# Bekal riset Buku 37 — Kriptografi Pasca-Kuantum Berbasis Kisi: SIS, LWE, dan Kandidat Modern

**Batas asli:** Batas: kandidat kriptografi berbasis kisi dan modul — SIS, LWE, dan alasan ketahanannya. Teori kisi murni di Buku 33; RSA serta kurva elips konvensional di Buku 35–36; analisis implementasi menjadi milik cabang Ilmu Komputer.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Contoh pendidikan bukan parameter kriptografi produksi.

## R07-B37-T01 — SIS mencari integer kernel yang pendek, bukan sekadar solusi kongruensi
- **Layak:** Syarat norm dan nonzero adalah inti problem, bukan dekorasi parameter.
- **Inti:** Model lokal SIS: A∈(Z/qZ)^(n×m), cari x∈Z^m nonzero dengan Ax=0 mod q dan ||x||≤β. Set integer-kernel adalah Euclidean lattice; q e_i selalu ada, sehingga β≥q memberi solusi trivial dalam norm2/infinity.
- **Batas:** Norm wajib eksplisit. Tiny instance bukan hardness evidence; rumusan teori SIS dan reduksi worst-case/average-case perlu buku/paper independen [PERLU VERIFIKASI]. Estimator source mendukung model norm/q-vectors, bukan semua theorem.
- **Ide lokal:** q=7,A=(1,2,3),x=(1,1,−1) memenuhi Ax=0 dan ||x||²=3. Bandingkan 7e1 norm7. Integer span/norm berbeda dari order-lattice meet/join Buku33.
- **Miskonsepsi:** Gaussian elimination modulo q otomatis memberi short integer vector; kisi kriptografi sama dengan kisi terurut Buku33.
- **Pemilik/rujukan:** Definisi minimum Euclidean lattice diperlukan sebagai konteks Buku37; tidak mengubah scope kanonik Buku33 atau membuka general lattice-reduction course.
- **Sumber:** R07-S08; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B37-T02 — LWE berbeda dari sistem linear tanpa noise
- **Layak:** Contoh kecil menampakkan mengapa eliminasi biasa tidak menyelesaikan model noisy.
- **Inti:** Sampel b_i=<a_i,s>+e_i mod q; noise mengikuti distribusi tertentu. Sage oracle mengimplementasikan a·s+D. Error dibaca sebagai small centered residue, bukan integer representatif selalu kecil 0..q−1.
- **Batas:** Tentukan q, dimensi, distribusi secret/noise dan jumlah sampel. Contoh fixed error hanya ilustrasi, bukan sampling secure. Reduksi hardness klasik/quantum dan module-LWE [PERLU VERIFIKASI].
- **Ide lokal:** q=17,s=(3,5),A rows (1,2),(4,1),(2,3),e=(1,−1,0) memberi b=(14,16,4). Solusi exact dua baris pertama (5,13) tidak memenuhi baris ketiga.
- **Miskonsepsi:** Tambahkan noise sembarang lalu sistem otomatis aman; residual16 mod17 selalu error besar; semua varian LWE/Ring/Module identik.
- **Pemilik/rujukan:** LWE algebra model milik Buku37; quantum algorithms dan implementasi polynomial arithmetic kripto lanjut tidak dibuka otomatis.
- **Sumber:** R07-S07; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B37-T03 — ML-KEM/FIPS203: standar KEM, bukan semua masih kandidat
- **Layak:** Mencegah naskah mewariskan tahap kompetisi sebagai status permanen.
- **Inti:** README upstream menunjuk FIPS203 /final; NIST ACVP registration menyebut ML-KEM, revision FIPS203, sets512/768/1024. Alur contoh keypair→Encaps(pk)=(ct,ss)→Decaps(sk,ct)=ss membedakan KEM dari signature atau enkripsi file langsung.
- **Batas:** Pembacaan metadata/README/source example, bukan PDF standar final/errata atau proof keamanan. Tidak menjamin aman selamanya/terhadap semua quantum attacks. Tidak menyamakan indeks512/768/1024 dengan bit panjang secret key.
- **Ide lokal:** Buat diagram tipe pk/sk/ct/shared secret dari example, soroti test-only RNG yang tidak boleh disalin untuk produksi. Tidak menjalankan KAT atau mengganti kode contoh menjadi implementasi sendiri.
- **Miskonsepsi:** Semua kandidat belum standardized; KEM adalah digital signature; lolos test vector membuktikan seluruh keamanan; formal verification library mengaudit seluruh sistem.
- **Pemilik/rujukan:** Judul/batas Blueprint tetap. Aljabar/role dan batas asumsi di Buku37; integrasi hybrid, networking dan side-channel implementation milik CS.
- **Sumber:** R07-S09, R07-S10, R07-S11; lihat lingkup pada `sumber_riset_r07.json`.
