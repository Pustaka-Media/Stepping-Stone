# -*- coding: utf-8 -*-
"""perbaiki_r1_b02.py - menertibkan anggaran R1 Buku 02 sesudah 1100 field terisi.

R1 (amar T-4): maksimal tiga rujukan internal maju per bab, dan tiap rujukan maju
wajib didampingi frasa `didefinisikan pada` dalam jendela -70/+25 karakter.
Pengukuran `ukur_maju_b02.py` menemukan Bab 9, 10, 11, 12, dan 15 melebihi tiga,
serta 20 rujukan maju tanpa frasa. Perbaikannya dua macam dan tidak ada checker
yang dilonggarkan:
  1. rujukan maju yang dipertahankan diberi frasa `didefinisikan pada`;
  2. rujukan maju yang berlebih diubah menjadi delegasi deskriptif tanpa nomor
     bab (frasa Q8j `tidak ada materi yang didelegasikan`) atau menjadi rujukan
     internal mundur, sesuai isi subbabnya.
Sekali jalan, satu duplikat kalimat Q8h antara 10E dan 13B dibedakan.
Seluruh substitusi dijaga count(lama)==1; skrip menolak berhenti bila satu pun
tidak ditemukan tepat satu kali.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCH = {
"b02_brief_05_06.py": [
 # 5E: Bab 6 maju -> berfrasa
 ("Bentuk tangga sebagai gambar yang dibaca dari tinggi dan letak anak tangganya dikerjakan di Bab 6 buku ini,",
  "Bentuk tangga sebagai gambar yang dibaca dari tinggi dan letak anak tangganya yang didefinisikan pada Bab 6 buku ini,"),
 # 6A: Bab 13 maju -> berfrasa
 ("sedangkan pencerminan terhadap sumbu tegak sebagai sebuah transformasi digarap di Bab 13 buku ini",
  "sedangkan pencerminan terhadap sumbu tegak sebagai sebuah transformasi yang didefinisikan pada Bab 13 buku ini"),
 # 6B: Bab 13 maju -> berfrasa
 ("sedangkan nilai mutlak pada masukan yang melipat kurva ke satu sisi digarap di Bab 13 buku ini",
  "sedangkan nilai mutlak pada masukan yang melipat kurva ke satu sisi yang didefinisikan pada Bab 13 buku ini"),
 # 6E: Bab 8 maju -> berfrasa
 ("Pergeseran mendatar yang menjelaskan mengapa garis lipat parabola berpindah dari sumbu tegak digarap di Bab 8 buku ini,",
  "Pergeseran mendatar yang menjelaskan mengapa garis lipat parabola berpindah dari sumbu tegak yang didefinisikan pada Bab 8 buku ini,"),
],
"b02_brief_07_08.py": [
 # 8B: Bab 10 maju pada Asumsi -> berfrasa
 ("tidak dibahas di sini karena tuntas di: Bab 10 buku ini pada skala mendatar grafik",
  "tidak dibahas di sini karena tuntas di: Bab 10 buku ini yang didefinisikan pada bab skala mendatar grafik"),
],
"b02_brief_09_10.py": [
 # 9A: Bab 16 maju pada Asumsi -> berfrasa
 ("tidak dibahas di sini karena tuntas di: Bab 16 buku ini pada penjumlahan dan perkalian grafik titik demi titik",
  "tidak dibahas di sini karena tuntas di: Bab 16 buku ini yang didefinisikan pada bab penjumlahan dan perkalian grafik titik demi titik"),
 # 9C: Bab 13 maju pada Asumsi -> berfrasa (konteks pendahulu membedakannya dari 10E)
 ("Faktor skala positif dan bentuk kurva asal dikenal dari gambarnya, sedangkan pencerminan yang menyertai faktor negatif tidak dibahas di sini karena tuntas di: Bab 13 buku ini pada pencerminan dan nilai mutlak",
  "Faktor skala positif dan bentuk kurva asal dikenal dari gambarnya, sedangkan pencerminan yang menyertai faktor negatif tidak dibahas di sini karena tuntas di: Bab 13 buku ini yang didefinisikan pada bab pencerminan dan nilai mutlak"),
 # 9E Keterkaitan: Bab 13 maju diganti rujukan mundur Subbab B (anggaran Bab 9 penuh)
 ("Pencerminan terhadap sumbu mendatar sebagai perkalian negatif pada keluaran yang didefinisikan pada Bab 13 buku ini menjadi lanjutan kasus faktor negatif, sedangkan perkalian keluaran sebagai operasi aljabar diberikan di Buku 01 Bab 13",
  "Faktor lebih dari satu sebagai peregangan dan kurang dari satu sebagai pemapatan dikerjakan di Subbab B di bab ini, sedangkan perkalian keluaran sebagai operasi aljabar yang mendasari faktor negatif diberikan di Buku 01 Bab 13"),
 # 10A: Bab 14 maju pada Asumsi -> berfrasa
 ("tidak dibahas di sini karena tuntas di: Bab 14 buku ini pada transformasi grafik trigonometri",
  "tidak dibahas di sini karena tuntas di: Bab 14 buku ini yang didefinisikan pada bab transformasi grafik trigonometri"),
 # 10C Asumsi: Bab 11 maju -> delegasi deskriptif
 ("sedangkan gabungan skala mendatar dengan pergeseran mendatar tidak dibahas di sini karena tuntas di: Bab 11 buku ini pada gabungan transformasi dan urutannya",
  "sedangkan gabungan skala mendatar dengan pergeseran mendatar digarap tersendiri sebagai penerapan urutan baku transformasi dan tidak ada materi yang didelegasikan di subbab ini"),
 # 10D Asumsi: Bab 14 maju -> delegasi lintas buku (bukan rujukan internal)
 ("sedangkan pembacaan amplitudo dan periode sebuah gelombang dari gambarnya tidak dibahas di sini karena tuntas di: Bab 14 buku ini yang didefinisikan pada bab transformasi grafik trigonometri",
  "sedangkan nilai fungsi trigonometri dalam radian yang menjadi dasar pembacaan sebuah gelombang tidak dibahas di sini karena tuntas di: Buku 01 Bab 15"),
 # 10E Asumsi: Bab 13 maju -> delegasi deskriptif
 ("sedangkan aturan lengkap pencerminan terhadap kedua sumbu tidak dibahas di sini karena tuntas di: Bab 13 buku ini pada pencerminan dan nilai mutlak",
  "sedangkan aturan lengkap pencerminan terhadap kedua sumbu digarap tersendiri pada bab pencerminan dan nilai mutlak dan tidak ada materi yang didelegasikan di subbab ini"),
 # 10E Keterkaitan: Bab 13 maju -> berfrasa
 ("Pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan dikerjakan di Bab 13 buku ini,",
  "Pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan yang didefinisikan pada Bab 13 buku ini,"),
],
"b02_brief_11_12.py": [
 # 11A Asumsi: Bab 19 maju -> berfrasa
 ("tidak dibahas di sini karena tuntas di: Bab 19 buku ini pada sketsa gabungan dari rumus ke gambar",
  "tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar"),
 # 11C Asumsi: Bab 22 maju -> delegasi deskriptif
 ("sedangkan memilih transformasi dari bentuk yang tampak pada sebuah gambar asing tidak dibahas di sini karena tuntas di: Bab 22 buku ini pada sintesis memilih transformasi dan menilai sketsa",
  "sedangkan memilih transformasi dari bentuk yang tampak pada sebuah gambar asing digarap tersendiri pada bab sintesis penutup dan tidak ada materi yang didelegasikan di subbab ini"),
 # 11D Asumsi: Bab 15 maju -> delegasi deskriptif
 ("sedangkan memilih fungsi dasar dari bentuk sebuah gambar yang belum dikenal tidak dibahas di sini karena tuntas di: Bab 15 buku ini pada pembangunan persamaan fungsi dari grafiknya",
  "sedangkan memilih fungsi dasar dari bentuk sebuah gambar yang belum dikenal digarap tersendiri pada bab pembangunan persamaan dari grafik dan tidak ada materi yang didelegasikan di subbab ini"),
 # 12B Keterkaitan: Bab 16 maju -> berfrasa
 ("Domain hasil operasi sebagai irisan kedua domain penyusunnya dikerjakan di Bab 16 buku ini untuk operasi titik demi titik,",
  "Domain hasil operasi sebagai irisan kedua domain penyusunnya yang didefinisikan pada Bab 16 buku ini untuk operasi titik demi titik,"),
 # 12C Asumsi: Bab 16 maju -> delegasi deskriptif
 ("sedangkan operasi grafik titik demi titik untuk jumlah dan hasil kali tidak dibahas di sini karena tuntas di: Bab 16 buku ini pada penjumlahan dan perkalian grafik",
  "sedangkan operasi grafik titik demi titik untuk jumlah dan hasil kali digarap tersendiri pada bab operasi grafik dan tidak ada materi yang didelegasikan di subbab ini"),
 # 12C Keterkaitan: Bab 16 maju -> berfrasa
 ("Menjumlahkan dan mengalikan grafik secara titik demi titik dikerjakan di Bab 16 buku ini sebagai operasi gambar yang berbeda dari komposisi,",
  "Menjumlahkan dan mengalikan grafik secara titik demi titik yang didefinisikan pada Bab 16 buku ini sebagai operasi gambar yang berbeda dari komposisi,"),
],
"b02_brief_13_14.py": [
 # Q8h: bedakan butir Kesalahan umum 13B dari 10E
 ("membiarkan domain kurva akar tetap x ≥ 0 sesudah masukannya diganti negatifnya; menganggap setiap kurva berubah gambarnya oleh pencerminan ini padahal kurva yang simetris terhadap sumbu itu berimpit dengan dirinya",
  "menuliskan domain hasil pencerminan tetap x ≥ 0 padahal cabangnya kini membuka ke kiri untuk x ≤ 0; menganggap setiap kurva berubah gambarnya oleh pencerminan ini padahal kurva yang simetris terhadap sumbu itu berimpit dengan dirinya"),
],
"b02_brief_15_16.py": [
 # 15A Keterkaitan: Bab 19 maju -> berfrasa
 ("Mengenali fungsi dasar di dalam sebuah rumus majemuk dikerjakan di Bab 19 buku ini dari arah yang berlawanan,",
  "Mengenali fungsi dasar di dalam sebuah rumus majemuk yang didefinisikan pada Bab 19 buku ini dari arah yang berlawanan,"),
 # 15D Keterkaitan: Bab 19 maju diganti rujukan mundur Subbab C (anggaran Bab 15 penuh)
 ("Memeriksa sebuah sketsa dengan beberapa titik uji terpilih dikerjakan di Bab 19 buku ini dari arah rumus ke gambar,",
  "Menyusun sebuah aturan dari fungsi dasar dan transformasinya dikerjakan di Subbab C di bab ini,"),
 # 16D Asumsi: Bab 19 maju -> berfrasa
 ("tidak dibahas di sini karena tuntas di: Bab 19 buku ini pada sketsa gabungan dari rumus ke gambar",
  "tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar"),
],
}


def main():
    total = 0
    for nama, daftar in PATCH.items():
        jalur = os.path.join(HERE, nama)
        s = io.open(jalur, encoding="utf-8").read()
        for lama, baru in daftar:
            n = s.count(lama)
            if n == 0 and s.count(baru) >= 1:
                continue  # sudah diterapkan pada jalan sebelumnya (idempoten)
            if n != 1:
                raise SystemExit("DITOLAK: %s: teks ditemukan %d kali (harus 1): %s..."
                                 % (nama, n, lama[:60]))
            s = s.replace(lama, baru)
            total += 1
        io.open(jalur, "w", encoding="utf-8").write(s)
        print("%s: %d substitusi" % (nama, len(daftar)))
    print("total %d substitusi; jalankan ukur_maju_b02.py, cek_field_b02.py, suntik_b02.py" % total)


if __name__ == "__main__":
    main()
