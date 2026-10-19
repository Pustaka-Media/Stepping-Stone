# Bekal riset Buku 14 — Homomorfisme Grup: Subgrup Normal, Hasil Bagi, dan Teorema Isomorfisme

**Batas asli:** Batas: homomorfisme, subgrup normal, hasil bagi grup, dan teorema isomorfisme. Konstruksi grup khusus serta klasifikasi di Buku 16; teori kategori belum memiliki buku pemilik dalam cabang ini.

**Status:** riset saja; bukan Bab/Sub Bab final. Klaim sumber sesuai lingkup ledger; ide contoh lokal bukan kutipan sumber.

## R03-B14-T01 — Mengapa normalitas diperlukan untuk perkalian koset
- **Layak:** Pembaca melihat kegagalan well-defined, bukan hanya definisi normal.
- **Inti:** N normal iff gNg^−1=N untuk semua g. Perkalian (aN)(bN)=abN bebas wakil bila N normal; tunjukkan letak normalitas dalam pemindahan faktor.
- **Batas:** N subgrup; pada grup nonabelian tidak cukup hanya memiliki koset.
- **Ide lokal:** Ide lokal S3, H=< (12) >, b=(13): wakil e dan (12) dari H menghasilkan bH dan (12)bH yang berbeda.
- **Miskonsepsi:** Semua subgrup dapat dijadikan grup hasil bagi.
- **Pemilik/rujukan:** Buku 12 pemilik koset; Buku 13 menyediakan komposisi permutasi.
- **Sumber:** R03-S05; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B14-T02 — Teorema isomorfisme pertama dengan kodomain yang tepat
- **Layak:** Menghindari penggantian image oleh seluruh kodomain.
- **Inti:** Untuk φ:G→K, G/kerφ≅imφ melalui g kerφ↦φ(g); periksa bebas wakil, homomorfisme, injektif, surjektif ke image.
- **Batas:** Tidak mengasumsikan φ surjektif ke K. Ker normal; peta isomorfisme harus ditulis, bukan sekadar kesamaan orde.
- **Ide lokal:** Ide lokal φ:Z12→Z4, [x]12↦[x]4; kernel={0,4,8}, image Z4. Bandingkan map nol ke Z4 yang tidak onto.
- **Miskonsepsi:** G/kerφ selalu isomorfik ke kodomain.
- **Pemilik/rujukan:** Analogi kernel/image Buku 09 hanya pengingat, bukan mengulang teori ruang vektor.
- **Sumber:** R03-S06; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B14-T03 — Hasil bagi bertingkat dan syarat rantai normal
- **Layak:** Tugas diagram yang konkret tanpa mengambil teori kategori.
- **Inti:** N⊆H, keduanya normal di G, memberi (G/N)/(H/N)≅G/H; korespondensi subgrup mensyaratkan subgrup atas mengandung N.
- **Batas:** Hasil yang dibaca berupa pernyataan; bukti umum masih [PERLU VERIFIKASI] bila hendak diklaim bersumber penuh.
- **Ide lokal:** Ide lokal G=Z24, N=<12>, H=<4>: orde G/N=12, H/N=3, hasil akhir Z4.
- **Miskonsepsi:** N normal di H dan H normal di G otomatis N normal di G.
- **Pemilik/rujukan:** Konstruksi/klasifikasi grup khusus milik Buku 16; teori kategori di luar penugasan.
- **Sumber:** R03-S06; lihat `sumber_riset_r03.json` untuk bagian terbaca.
