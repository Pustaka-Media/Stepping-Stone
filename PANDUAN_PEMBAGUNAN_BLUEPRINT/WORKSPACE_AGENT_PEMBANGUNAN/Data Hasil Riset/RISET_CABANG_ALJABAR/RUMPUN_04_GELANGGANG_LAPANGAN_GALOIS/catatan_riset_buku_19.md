# Bekal riset Buku 19 — Domain Integral dan Unik Faktorisasi: Domain Euclid, PID, dan Teorema Bézout

**Batas asli:** Batas: domain integral, domain Euclid, PID, dan unik faktorisasi beserta teorema Bézout. Faktorisasi polinomial elementer di Buku 05; teori bilangan di atasnya menjadi milik cabang Teori Bilangan.

**Status:** riset selektif, bukan Blueprint/Brief final; pembuktian tidak otomatis terverifikasi oleh contoh.

## R04-B19-T01 — Euclid di Gaussian integers melalui norma
- **Layak:** Algoritme familiar mendapat alasan geometris-aljabar yang baru.
- **Inti:** Gunakan N(a+bi)=a²+b²; pilih Gaussian integer dekat rasio kompleks sehingga sisa memiliki norma lebih kecil. ED⇒PID⇒UFD.
- **Batas:** Rantai implikasi tidak dibalik tanpa bukti. Norma Euclid pada Z[i] perlu argumen pembulatan umum, bukan satu contoh.
- **Ide lokal:** Ide lokal (7+5i)=(3+i)(3+i)+(−1−i); norma sisa 2<10.
- **Miskonsepsi:** Norma sisa berarti modulus bukan kuadrat; semua UFD adalah Euclidean.
- **Pemilik/rujukan:** Aljabar kompleks Buku 10 prasyarat; teori bilangan Gaussian mendalam bukan cakupan buku.
- **Sumber:** R04-S02; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B19-T02 — Bézout bergantung ring koefisien
- **Layak:** Membandingkan satu pasangan polinomial pada dua medan.
- **Inti:** Di F[x], gcd monik ditulis uf+vg. Untuk f=x²+1,g=x+1 di Q[x], 1=(1/2)f−(1/2)(x−1)g.
- **Batas:** F field; gcd unik hanya setelah monik. Di F2, f=(x+1)² sehingga gcd berubah menjadi x+1.
- **Ide lokal:** Ide lokal cek identitas koefisien di Q dan faktorisasi ulang mod 2.
- **Miskonsepsi:** Gcd=1 berarti koefisien Bézout tersedia dalam ring apa pun; hasil tidak bergantung medan.
- **Pemilik/rujukan:** Buku 05 memiliki faktorisasi elementer; di sini alasan struktural Euclid/PID.
- **Sumber:** R04-S02, R04-S03; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B19-T03 — UFD yang bukan PID melalui ideal (2,x)
- **Layak:** Tandingan pendek menjaga peta struktur tidak menjadi kesetaraan palsu.
- **Inti:** Z[x] UFD, tetapi ideal (2,x) tidak principal: pembagi bersama 2 dan x harus unit, sementara ideal proper sebab nilai konstanta setiap anggotanya genap.
- **Batas:** Argumen ideal nonprincipal adalah derivasi lokal dari definisi; bukan klaim contoh persis dikutip dari sumber.
- **Ide lokal:** Ide lokal anggap (2,x)=(d), turunkan d unit dan 1∈(2,x), lalu kontradiksi konstanta genap.
- **Miskonsepsi:** UFD⇒PID; irreducible selalu prime pada semua domain.
- **Pemilik/rujukan:** Pemakaian definisi ideal Buku 18; tidak membuka Noetherian atau dekomposisi primer Buku 24.
- **Sumber:** R04-S02; bagian terbaca pada `sumber_riset_r04.json`.
