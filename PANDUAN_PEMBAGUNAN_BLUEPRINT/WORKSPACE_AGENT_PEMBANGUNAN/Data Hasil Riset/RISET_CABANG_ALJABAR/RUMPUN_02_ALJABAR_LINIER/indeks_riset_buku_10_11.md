# Pintu masuk riset bersama Buku 10–11

## Status dan izin

**Riwayat putaran riset: dicatat lalu berhenti menunggu persetujuan.** Persetujuan pembangunan berikutnya kini telah diberikan; Buku 10–11 sudah dibangun dari catatan ini. Status aktif mengikuti `peta_pembangunan_r02.json` dan serah-terima `instruksi_audit_seluruh_r02.md`. Pernyataan tidak membangun di bawah menjelaskan putaran riset saat itu, bukan status target saat ini. Tidak ada pembangunan Blueprint, Brief, authoring produksi atau spec Buku 10–11 pada putaran ini. Tidak memulai rumpun/topik berikutnya. PR tetap tidak digabungkan.

Aturan kerja aktif: `../../README_RISET_PARALEL.md`, bagian “Aturan aktif Operator”. Indeks cabang lama tetap arsip, bukan bukti pembacaan penuh.

## Baca sesuai kebutuhan

| Buku | Catatan baca utama | Indeks terstruktur | Prioritas |
|---|---|---|---|
| 10 | `catatan_riset_buku_10.md` | `bekal_riset_buku_10.json` | Aljabar kompleks, polar/de Moivre, akar persatuan; jalur analitik dan Möbius sesuai batas asli |
| 11 | `catatan_riset_buku_11.md` | `bekal_riset_buku_11.json` | Eigenbasis, medan/multiplisitas, polinomial matriks, generalized eigenspace/Jordan, spektral simetris/Hermitian |

Cari `B10-T…` atau `B11-T…` untuk satu topik. Setiap kartu memuat alasan layak, inti/metode, hipotesis, ide contoh, miskonsepsi dan sumber. Baca `sumber_riset.json` R02-S26–S36 untuk URL, lingkup pembacaan dan koreksi. Data riset terdahulu tetap dipertahankan.

## Jalur dan batas yang harus dibawa saat pembangunan nanti

- Buku 10 tidak boleh dipersempit menjadi aritmetika/polar: batas aslinya juga memiliki analisis fungsi kompleks serta Möbius. Jalur dasar tidak memerlukan kalkulus; sebelum jalur analitik, nyatakan bekal limit, turunan, turunan parsial, integral parametrik dan deret dari Calculus. Tidak membangun ulang teori Calculus real.
- Peta urutan Buku 10: aritmetika → polar/Euler → pangkat/akar → akar persatuan → cabang Log/pangkat → holomorfi/CR → kontur/Cauchy → seri/singularitas/residu → Möbius. Ini urutan dependensi, **bukan Bab final**. Möbius dapat diperkenalkan aljabarnya lebih awal sebelum interpretasi konformal.
- Geometri bidang kompleks hanya alat bantu secukupnya; pembahasan geometri mendalam dirujuk ke cabang Geometri. Riemann mapping theorem, Picard, Dirichlet, aliran fluida, transformasi Laplace dan kelanjutan analitik tidak dipilih sebagai inti hanya karena ada di daftar kuliah MIT.
- Buku 11 memakai matriks/determinan Buku 08 dan basis/peta/inner product real Buku 09; skalar kompleks serta konjugasi dari Buku 10. Tambahkan definisi inner product kompleks dan adjoint secara terbatas sebelum Hermitian, dengan konvensi linearitas yang konsisten.
- Peta urutan Buku 11: eigen/kernel → karakteristik/multiplisitas → eigenbasis → field real/kompleks → aplikasi pangkat → invariant/generalized eigenspace → Jordan → Cayley–Hamilton/minimal polynomial → teorema spektral. Penempatan Cayley–Hamilton bisa setelah Jordan bila mengikuti bukti S36; jangan memakai CH membuktikan Jordan lalu Jordan membuktikan CH secara melingkar.
- Bentuk kanonik wajib tidak hilang: Jordan pada polinomial split merupakan target yang tepat. Bentuk rasional/invariant factors tidak diriset sebagai kewajiban dan tidak perlu ditambahkan tanpa alasan/izin. Teorema normal kompleks hanya pengayaan singkat; inti spektral simetris real/Hermitian.
- Pangkat matriks, rekursi diskret dan bentuk kuadrat kecil dipilih sebagai aplikasi. ODE, teori rantai Markov penuh, PCA, least squares, SVD, pseudoinverse, sensitivitas eigen dan algoritme numerik produksi tidak diambil alih dari cabang terkait.

## Cara memakai catatan tanpa riset internet ulang

Setelah ada persetujuan pembangunan, pilih kartu sesuai tujuan buku, pecah menjadi struktur Bab/Sub Bab yang memenuhi pedoman, lalu isi Brief dari inti/metode, syarat, contoh dan jejak sumber kartu. Metadata sumber tetap terstruktur; bukan tambahan label tampilan. Pengembangan bukti elementer lokal harus ditandai sebagai pengembangan, bukan diklaim kutipan sumber.

Bekal bukti: akar persatuan dari jumlah geometri hingga; CR cukup dari diferensiabilitas real C1; formula Cauchy/residu dengan hipotesis kontur yang lengkap; eigenbasis dari AP=PD; polinomial minimal lewat pembagian polinomial; kenaikan nullitas dari kontribusi min(k,s) tiap blok; bentuk kuadrat dari basis ortonormal. Contoh perlu dihitung dan dimasukkan fixture produksi pada fase pembangunan nanti, bukan menganggap bekal ini sudah audit menyeluruh.

Pembacaan sebagian tetap sebagian. Kartu tidak mengklaim bukti lengkap Laurent atau sambungan Theorem 8 Nelson sudah terambil penuh. Gunakan pengembangan lokal yang sah dari definisi/teorema yang dinyatakan. Jika pembangunan membutuhkan klaim di luar bekal ini, tandai celah dan minta izin riset tambahan; jangan kembali ke pola mencari internet per Sub Bab secara rutin.

## Koreksi sumber penting

Ledger menyimpan koreksi modulus, jumlah akar untuk nol, radius akar kelima, Euler, nonzero derivative untuk konformal, titik ∞ pada Cayley, terminologi essential, singularitas removable dan orientasi matriks eigen. Contoh residu MIT 8.15 yang tercetak/terekstrak sebagai 5/24 tidak dipakai; koefisien z⁴ dari sinh(z)e^z adalah 1/3. Ini koreksi contoh, bukan alasan membuang seluruh sumber.

URL ILA `symmetric-matrices.html` menghasilkan 404; tidak dijadikan rujukan. S36 digunakan untuk spektral. Halaman resource MIT hanya dipakai menemukan PDF; lingkup sumber dalam ledger merujuk chunk PDF yang benar-benar dibaca.

## Pemeriksaan dan tindak lanjut

`validasi_riset_10_11.py` memeriksa kelengkapan kartu, referensi sumber, contoh terpilih dan target Blueprint tetap sama dengan commit sebelum riset. Hasil di `hasil_validasi_riset_10_11.json`. Ini validasi catatan, bukan gerbang produksi buku atau audit independen.

**Riwayat gerbang:** pembangunan Buku 10/11 menunggu persetujuan, yang kemudian telah diberikan. **Tindakan aktif berikutnya:** audit seluruh rumpun; riset topik selanjutnya tetap memerlukan penugasan. Tidak ada proses latar atau pembangunan otomatis yang dijadwalkan.
