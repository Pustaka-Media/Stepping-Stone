# Bekal riset Buku 35 — Kriptografi Kunci Publik: RSA dan Keamanan Berbasis Faktorisasi

**Batas asli:** Batas: kriptografi kunci publik — RSA dan keamanan yang bertumpu pada faktorisasi. Kongruensi sebagai prasyarat beserta teori bilangan elementer menjadi milik cabang Teori Bilangan; protokol jaringan menjadi milik cabang Ilmu Komputer.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Contoh pendidikan bukan parameter kriptografi produksi.

## R07-B35-T01 — Correctness RSA mencakup pesan noninvertibel
- **Layak:** Mencegah pembuktian Euler yang diam-diam hanya berlaku di unit group.
- **Inti:** p≠q prime, n=pq, gcd(e,φ(n))=1, ed≡1 mod φ(n). Untuk setiap m∈Z/nZ, (m^e)^d=m; reduksi modulo p,q lalu CRT juga menangani p|m atau q|m.
- **Batas:** Contoh textbook, bukan kunci aman; m=0 ditangani eksplisit. Distinct primes esensial untuk rumus φ dan argumen ini.
- **Ide lokal:** p=11,q=17,n=187,e=7,d=23; cek semua 187 residues, termasuk m=0,11,17. Tunjukkan CRT lebih lengkap daripada hanya m^φ=1.
- **Miskonsepsi:** RSA gagal untuk pesan yang gcd(m,n)>1; φ(n)=n−1.
- **Pemilik/rujukan:** Kongruensi/CRT/Euclid dirujuk Teori Bilangan, bukan diulang sebagai kursus di Aljabar.
- **Sumber:** R07-S03; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B35-T02 — Faktorisasi membantu membalik RSA, tetapi raw RSA belum aman
- **Layak:** Memisahkan correctness, asumsi komputasi dan skema enkripsi.
- **Inti:** Mengetahui p,q memungkinkan hitung φ(n) lalu d. Raw map E(m)=m^e mod n deterministik dan memenuhi E(mr)=E(m)E(r) mod n; ini menunjukkan kelemahan textbook encryption.
- **Batas:** Tidak mengklaim RSA inversion ekuivalen factoring, atau factoring sulit sudah cukup untuk keamanan semua skema. Tidak memakai angka waktu historis sumber sebagai estimasi sekarang.
- **Ide lokal:** Pada n=187,e=7, bandingkan E(5)E(2) mod187 dengan E(10), dan dua enkripsi pesan sama. Derivasi algebra lokal, bukan pembacaan bukti security reduction.
- **Miskonsepsi:** Raw RSA adalah probabilistic secure encryption; sulit factoring berarti setiap penggunaan RSA aman.
- **Pemilik/rujukan:** Fokus reasoning aljabar dan batas keamanan; kriptanalisis terapan/protokol jaringan/implementasi bukan milik buku ini.
- **Sumber:** R07-S03, R07-S04; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B35-T03 — OAEP untuk encryption, PSS untuk signature
- **Layak:** Menutup jurang antara operasi eksponen dan skema dengan tujuan keamanan berbeda.
- **Inti:** Upstream pyca membedakan OAEP sebagai probabilistic encryption padding dan PSS sebagai signature scheme; OAEP tidak untuk signing, PSS tidak untuk encryption. Hash/encoding adalah bagian skema, bukan aksesori.
- **Batas:** Dokumentasi engineering, bukan bukti IND-CCA/EUF-CMA; model/proof OAEP dan PSS serta standar lengkap [PERLU VERIFIKASI]. Contoh kecil tidak menjalankan OAEP/PSS.
- **Ide lokal:** Buat peta public-encrypt/private-decrypt versus private-sign/public-verify; tandai mana operasi textbook dan mana memerlukan encoding/hash/randomness.
- **Miskonsepsi:** Signature hanya encryption dengan private key; mengganti nama padding tidak mengubah tujuan skema.
- **Pemilik/rujukan:** Tidak membuat deployment guide atau rekomendasi parameter produksi baru; gunakan library terawat, protokol milik CS.
- **Sumber:** R07-S04; lihat lingkup pada `sumber_riset_r07.json`.
