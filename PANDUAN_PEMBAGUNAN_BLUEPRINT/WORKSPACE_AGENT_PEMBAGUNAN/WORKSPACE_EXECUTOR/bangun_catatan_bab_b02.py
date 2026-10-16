# -*- coding: utf-8 -*-
"""Membangun Catatan bab untuk Buku 02 lalu memasangnya ke calc_b2.json.

Berkas ini adalah padanan `bangun_catatan_bab.py` untuk Buku 02; berkas itu
sengaja tidak disunting karena naskah dan angka Buku 01 serta Buku 03 di
dalamnya sudah menjadi baseline laporan beberapa ronde. Nama berkas ini
disebut oleh `sahkan_struktur_b02.py` pada syarat (ii) T6-3, jadi rantai yang
berlaku untuk Buku 02 adalah:
    bangun_spec_b02.py; suntik_b02.py; bangun_catatan_bab_b02.py;
    bangun_catatan_subbab.py; suntik_b02.py

Bahannya disusun dari field `fokus`, `capaian`, dan `batas` tiap bab pada
spec, yang tetap tersimpan walaupun tidak dirender. Tiga ketentuan yang sama
dengan versi Buku 01 dan Buku 03 dijaga:
1. TANPA RUJUKAN. Catatan bab tidak memuat `Bab N buku ini`, `Subbab X di bab
   ini`, maupun `Buku NN`, supaya kuota R1 dan jumlah INFO tidak bergerak.
2. ISI LAMA UTUH. Spec dibandingkan sesudah field `catatan` dibuang dari
   keduanya; satu byte berbeda di luar `catatan` berarti penolakan.
3. TIDAK ADA ERROR BARU. Validasi sebelum dan sesudah wajib menunjukkan ERROR
   tidak bertambah dan WARN Catatan bab kosong menjadi nol.

Pemakaian:
    python3 bangun_catatan_bab_b02.py             # membangun dan menulis spec
    python3 bangun_catatan_bab_b02.py --dry-run   # memeriksa tanpa menulis
"""

from __future__ import annotations

import json
import os
import re
import sys
from copy import deepcopy

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))

# ---------------------------------------------------------------------------
# Catatan bab Buku 02, Fungsi dan Transformasi Grafik. Nomor bab adalah kunci.
# Disusun dari fokus, capaian, dan batas tiap bab pada calc_b2.json.
# ---------------------------------------------------------------------------
CATATAN_B2 = {
    1: "Bab ini memindahkan sudut pandang pembaca dari sebuah fungsi sebagai aturan hitung menjadi sebuah fungsi sebagai himpunan titik pada bidang, sehingga tiap titik pada kurva dibaca sebagai catatan satu pasangan masukan dan keluaran. Pembaca dilatih mengubah aturan menjadi himpunan titik, menjelaskan arti tiap titik itu, dan menafsirkan bentuk keseluruhan kurva sebagai ringkasan perilaku fungsinya. Sebuah kurva yang gagal menjadi grafik fungsi dikenali dari ciri visualnya, termasuk kasus seluruh titik yang terletak pada satu garis tegak.",
    2: "Ketelitian membaca grafik diperlakukan sebagai keterampilan yang dapat dilatih, mulai dari menentukan skala sebuah sumbu dari dua titik yang bertanda, memperkirakan nilai di antara dua tanda, sampai menyatakan batas ketelitian gambar itu sendiri. Pembaca dilatih membaca satuan dan label sumbu sebelum menafsirkan nilai, serta memutuskan kapan sebuah gambar sudah tidak cukup dan hitungan wajib dipakai. Kasus batasnya adalah sumbu yang tiap bagiannya mewakili selisih nilai yang berbeda.",
    3: "Domain dan range dibaca sebagai bayangan sebuah kurva pada sumbu masukan dan pada sumbu keluaran, sehingga keduanya dapat dinyatakan dalam notasi selang tanpa menyelesaikan pertidaksamaan apa pun. Pembaca dilatih membedakan ujung yang diikutkan dari ujung yang ditinggalkan, menjelaskan mengapa sebagian nilai tidak tercapai, dan mengenali kurva yang domainnya berupa gabungan dua selang terpisah. Yang digarap hanyalah pembacaan dari gambar, bukan penentuan domain dari sebuah aturan aljabar.",
    4: "Sebuah fungsi disajikan dalam empat wajah, yaitu rumus, tabel, grafik, dan uraian kata, dan bab ini melatih perpindahan antar-wajah itu beserta kesadaran tentang informasi yang hilang pada tiap perpindahan. Pembaca dilatih mengubah tabel menjadi sketsa, mengubah uraian kata menjadi aturan hitung, dan memilih wajah yang paling hemat untuk sebuah pertanyaan tertentu. Kasus batasnya memperlihatkan bahwa satu tabel berhingga dapat diwakili oleh dua rumus yang berbeda di luar baris-barisnya.",
    5: "Fungsi sepotong dibaca sebagai daftar aturan yang masing-masing berlaku pada selangnya sendiri, dan bab ini melatih cara menggambar tiap bagian hanya pada selang kekuasaannya serta menandai ujung mana yang diikutkan. Pembaca juga dilatih menuliskan kembali aturan sepotong dari sebuah gambar yang diberikan. Fungsi lantai dihadirkan sebagai aturan sepotong dengan bagian yang tidak berhingga banyaknya, sehingga cara membacanya tidak berhenti pada daftar baris yang tertulis.",
    6: "Simetri sebuah kurva terhadap sumbu tegak, terhadap titik asal, dan terhadap garis tegak lain dipakai sebagai alat menghemat pekerjaan melukis, karena separuh kurva menentukan separuh sisanya. Pembaca dilatih mengenali simetri itu dari gambar, mencerminkan separuh kurva yang sudah dilukis, dan membaca tinggi serta letak tiap anak tangga pada sebuah grafik tangga. Sumbu lipat yang bukan sumbu koordinat dihadirkan sebagai kasus batas yang garisnya wajib dicari dari pasangan titiknya.",
    7: "Menambah sebuah konstanta pada keluaran memindahkan seluruh kurva sejauh konstanta itu ke arah tegak tanpa mengubah bentuknya sama sekali, dan bab ini melatih pembacaan arah serta besar perpindahan itu dari tanda konstantanya. Pembaca dilatih menggambar kurva hasil tanpa menghitung ulang titiknya dan membaca besar pergeseran dari dua gambar yang diberikan. Pada fungsi yang range-nya terbatas, pergeseran itu memindahkan seluruh selang nilainya tanpa memperlebar selang tersebut.",
    8: "Mengganti masukan dengan masukan yang dikurangi sebuah konstanta memindahkan kurva ke arah mendatar, dan bab ini menegaskan alasan arah perpindahan itu berlawanan dengan tanda yang tertulis di dalam kurung. Pembaca dilatih menggambar hasil pergeseran dari grafik dasarnya dan memakai pergeseran mendatar bersama pergeseran tegak pada satu kurva. Pada fungsi yang domainnya tidak utuh, lubang dan ujung domainnya ikut berpindah bersama kurvanya dan tidak boleh digambar tertutup.",
    9: "Mengalikan keluaran dengan sebuah faktor menjauhkan atau mendekatkan tiap titik kurva terhadap sumbu masukan, dan bab ini membedakan faktor yang lebih besar dari satu sebagai peregangan dari faktor yang lebih kecil sebagai pemapatan. Pembaca dilatih menggambar hasil skala tegak dari sebuah grafik dasar dan membaca faktornya dari dua gambar yang diberikan. Faktor nol dihadirkan sebagai kasus batas yang meratakan seluruh kurva menjadi sumbu masukan itu sendiri.",
    10: "Mengalikan masukan dengan sebuah faktor bekerja terbalik terhadap lebar kurva, dan bab ini menelusuri alasan faktor dua pada masukan memampatkan lebar menjadi separuhnya. Pembaca dilatih menggambar hasil skala mendatar dari grafik dasarnya serta membedakan skala mendatar dari skala tegak pada satu gambar hasil. Faktor negatif pada masukan dihadirkan sebagai kasus batas yang ternyata merupakan gabungan pemapatan dengan pencerminan terhadap sumbu keluaran.",
    11: "Beberapa transformasi yang diterapkan sekaligus memerlukan urutan yang disepakati, dan bab ini menetapkan urutan baku itu lalu memperlihatkan dua urutan yang memberi hasil berbeda beserta alasan perbedaannya. Pembaca dilatih menerapkan urutan baku pada sebuah grafik dasar dan menguraikan sebuah gambar menjadi daftar transformasinya. Dua transformasi yang menyentuh koordinat berbeda dihadirkan sebagai kasus batas yang ternyata dapat ditukar tanpa mengubah hasil.",
    12: "Komposisi diperlakukan sebagai penerapan dua aturan secara berurutan, dengan keluaran aturan pertama menjadi masukan aturan kedua, dan bab ini melatih pembacaannya dari grafik kedua penyusunnya. Domain komposisi ditentukan dari dua syarat yang berlaku berurutan, bukan dari satu domain saja. Pengulangan komposisi sebuah fungsi terhadap dirinya sendiri diikuti sebagai perjalanan nilai yang dapat menetap, menjauh, atau berosilasi, dan komposisi yang penyusunnya tidak satu-satu dihadirkan sebagai yang tidak dapat dibalik.",
    13: "Pencerminan terhadap kedua sumbu ditetapkan sebagai perkalian negatif pada keluaran dan sebagai penggantian tanda pada masukan, lalu dua peletakan nilai mutlak pada sebuah aturan dibedakan akibatnya pada gambar. Nilai mutlak pada keluaran melipat bagian kurva yang berada di bawah sumbu ke atas, sedangkan nilai mutlak pada masukan melipat bagian kanan kurva ke sisi kiri. Titik sudut tajam tempat dua bagian kurva bertemu dihadirkan sebagai ciri bentuk yang khas dari nilai mutlak.",
    14: "Grafik sinus dan kosinus ditransformasikan melalui tiga parameter yang masing-masing mengatur tinggi gelombang, lebar pengulangannya, dan letak awalnya, dan bab ini melatih pembacaan ketiga parameter itu dari sebuah gambar. Pembaca dilatih menyusun persamaan sebuah gelombang dari gambarnya dengan membaca garis tengah lebih dulu sebelum amplitudonya. Gelombang yang garis tengahnya berpindah dari sumbu masukan dihadirkan sebagai kasus batas yang mengubah cara amplitudo dibaca.",
    15: "Arah kerja bab ini terbalik dari menggambar, yaitu membaca sebuah gambar lalu menuliskan aturan yang menghasilkannya dengan memilih fungsi dasar beserta transformasinya. Titik kunci gambar dipakai sebagai penentu besar tiap transformasi, dan aturan yang diperoleh wajib diuji pada titik yang tidak dipakai saat menyusunnya. Dua aturan berbeda yang gambarnya sama pada sebuah selang terbatas dihadirkan untuk menegaskan bahwa persamaan dari gambar hanya sah pada selang tempat gambar itu diberikan.",
    16: "Operasi aljabar pada dua fungsi dibaca langsung dari kedua grafiknya dengan menjumlahkan dan mengalikan tinggi kedua kurva pada tiap masukan yang sama, tanpa menurunkan rumus apa pun. Domain hasil operasi ditetapkan sebagai irisan domain kedua penyusunnya, dan sketsa hasil operasi dibangun dari masukan-masukan yang menentukan bentuknya. Hasil kali dua kurva yang keduanya menuju nol pada titik yang sama dihadirkan sebagai kasus batas yang menyentuh sumbu tanpa berpindah tanda.",
    17: "Grafik yang nilainya berulang naik turun dibaca dari puncak, lembah, dan jarak antar-puncaknya, dan bab ini membedakan osilasi yang amplitudonya tetap dari yang amplitudonya mengecil maupun yang semakin rapat mendekati sebuah titik. Pembaca dilatih membaca kekerapan pengulangan dari sebuah gambar dan menyatakan dengan tegas kesimpulan apa saja yang tidak boleh ditarik dari gambar semacam itu. Bab ini adalah rujukan utama buku lain untuk pembacaan grafik berosilasi, jadi batas kesimpulannya dinyatakan berulang kali dengan sengaja.",
    18: "Dua cacat gambar yang wajib ditandai dengan benar dibakukan di sini, yaitu titik yang dikecualikan dengan lingkaran terbuka dan loncatan sebagai dua ujung kurva yang terpisah ke arah tegak. Pembaca dilatih membedakan lingkaran penuh dari lingkaran terbuka pada satu masukan yang sama dan membaca cacat pada sketsa yang dibuat orang lain. Sebuah grafik yang memuat lubang dan loncatan sekaligus pada dua masukan berbeda dihadirkan sebagai kasus batas yang menuntut dua lambang yang tidak tertukar.",
    19: "Satu alur kerja utuh mengubah sebuah rumus menjadi sketsa yang dapat dipercaya dengan mengenali fungsi dasarnya, menerapkan transformasinya menurut urutan baku, lalu menandai titik-titik kuncinya sebelum kurva dilukis. Sketsa yang selesai diperiksa dengan beberapa titik uji yang tidak dipakai saat menandainya. Rumus yang fungsi dasarnya tersamar oleh sebuah faktor sekutu dihadirkan sebagai kasus batas, karena sketsanya yang benar bergantung pada syarat yang menyertai penyederhanaannya.",
    20: "Sebuah gambar dipakai sebagai pemeriksa silang atas hasil numerik dan aljabar, dengan membayangkan bentuk yang diharapkan sebelum menghitung lalu memperkirakan tanda dan besaran hasilnya dari sketsa. Galat penyederhanaan yang mengubah bentuk grafik dikenali dengan membandingkan gambar sebelum dan sesudah langkah yang dicurigai. Batas gambar sebagai alat periksa dinyatakan dengan tegas, dan hasil hitungan yang benar tetapi gambarnya menyesatkan karena pemotongan sumbu dihadirkan sebagai penutupnya.",
    21: "Sebuah bentuk dasar beserta transformasinya dipilih agar cocok dengan sekumpulan titik pengamatan, dan kecocokan itu dinilai dari sisa yang tampak pada gambar tanpa menunggu ukuran yang lebih berat. Pembaca dilatih menentukan pergeseran dan skala dari titik-titik terpilih, menuliskan rentang data bersama aturan yang diperoleh, dan menolak memperumum aturan itu keluar dari rentang pengamatannya. Sebaran yang cocok pada satu rentang dan melenceng pada rentang lain dihadirkan sebagai alasan mempersempit keberlakuan.",
    22: "Seluruh alat buku ini disatukan dalam satu peta keputusan yang memilih transformasi dari bentuk yang tampak, menuliskan aturan sebuah grafik beserta syarat keberlakuannya, dan menelaah satu fungsi dari gambar sampai persamaan lalu kembali ke gambar. Sembilan sketsa keliru dihadirkan dengan titik kegagalan masing-masing yang berbeda supaya penilaian sebuah sketsa selalu menunjuk langkah yang gagal dan bukan sekadar menyatakan salah. Bab ini tidak menambah konsep baru, dan grafik yang seluruh transformasinya saling meniadakan dihadirkan sebagai kasus batas penutup.",
}

TARGET = [("calc_b2.json", 2, CATATAN_B2)]

CJK = re.compile(r"[\u3000-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
RUJUK_BAB = re.compile(r"Bab\s+\d+\s+buku\s+ini", re.IGNORECASE)
RUJUK_SUB = re.compile(r"Subbab\s+[A-Z]\s+di\s+bab\s+ini", re.IGNORECASE)
RUJUK_BUKU = re.compile(r"Buku\s+\d+", re.IGNORECASE)
DESIMAL = re.compile(r"\d\s*[.,]\s*\d")
LARANGAN = ("\u2026", "...", "$", "\\", "](", "<b>", "<i>", "<br")


def periksa_teks(nomor: int, teks: str, galat: list) -> None:
    di = f"Bab {nomor}"
    if "\n" in teks:
        galat.append(f"{di}: memuat baris baru, Catatan harus satu baris")
    if len(teks.strip()) < 25:
        galat.append(f"{di}: terlalu pendek ({len(teks.strip())} < 25 karakter)")
    for frag in LARANGAN:
        if frag in teks:
            galat.append(f"{di}: memuat fragmen terlarang {frag!r}")
    if CJK.search(teks):
        galat.append(f"{di}: memuat karakter CJK")
    if DESIMAL.search(teks):
        galat.append(f"{di}: memuat angka bertitik desimal")
    if RUJUK_BAB.search(teks):
        galat.append(f"{di}: memuat rujukan 'Bab N buku ini' yang menggerus kuota R1")
    if RUJUK_SUB.search(teks):
        galat.append(f"{di}: memuat rujukan 'Subbab X di bab ini'")
    if RUJUK_BUKU.search(teks):
        galat.append(f"{di}: memuat rujukan lintas buku yang akan menambah INFO")


def tanpa_catatan(spec: dict) -> dict:
    s = deepcopy(spec)
    for buku in s.get("books", []):
        for bab in buku.get("bab", []):
            bab.pop("catatan", None)
            for sub in bab.get("subbab", []):
                sub.pop("catatan", None)
    return s


def ringkas(issues) -> tuple:
    from blueprint_tools import validate

    n_err = len(validate.errors(issues))
    n_warn = sum(1 for i in issues if i.level == validate.WARN)
    return n_err, n_warn, len(issues) - n_err - n_warn


def warn_catatan_bab(issues) -> int:
    return sum(1 for i in issues if "Catatan bab" in str(i) and "belum diisi" in str(i))


def error_catatan(issues) -> list:
    from blueprint_tools import validate

    return [i for i in issues
            if i.level == validate.ERROR and "Catatan bab" in str(i)]


def _dump_ke_str(bp, dump_spec) -> str:
    import tempfile

    fd, jalur = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    try:
        dump_spec(bp, jalur)
        return open(jalur, encoding="utf-8").read()
    finally:
        os.remove(jalur)


def main() -> int:
    dry = "--dry-run" in sys.argv
    sys.path.insert(0, TOOLS)
    from blueprint_tools.model import dump_spec, load_spec
    from blueprint_tools.validate import check_spec

    print("=" * 74)
    print("BANGUN CATATAN BAB - BUKU 02" + ("  [DRY-RUN]" if dry else ""))
    print("=" * 74)

    galat = []
    for nama, nomor, peta in TARGET:
        if sorted(peta) != list(range(1, len(peta) + 1)):
            galat.append(f"{nama}: nomor bab tidak berurutan 1..{len(peta)}")
        seen = {}
        for nb, teks in peta.items():
            periksa_teks(nb, teks, galat)
            seen.setdefault(teks.strip(), []).append(nb)
        for teks, locs in seen.items():
            if len(locs) > 1:
                galat.append(f"{nama}: Catatan bab tidak unik pada {locs}")
    if galat:
        print(f"\nDITOLAK, {len(galat)} galat pada naskah Catatan:")
        for g in galat:
            print("   -", g)
        return 1
    total = sum(len(p) for _, _, p in TARGET)
    panjang = [len(t) for _, _, p in TARGET for t in p.values()]
    print(f"Uji mandiri naskah : {total} paragraf lolos, panjang min {min(panjang)}, "
          f"maks {max(panjang)}, rata-rata {sum(panjang)//len(panjang)} karakter")

    n_tulis = n_lewat = 0
    for nama, nomor, peta in TARGET:
        jalur = os.path.join(HERE, nama)
        asal = json.load(open(jalur, encoding="utf-8"))
        bp = load_spec(jalur)
        buku = bp.books[0]
        if buku.number != nomor:
            print(f"\n{nama}: DITOLAK, nomor buku {buku.number} bukan {nomor}")
            return 1
        if len(buku.bab) != len(peta):
            print(f"\n{nama}: DITOLAK, spec memuat {len(buku.bab)} bab "
                  f"sedangkan naskah memuat {len(peta)} Catatan")
            return 1

        issues0 = check_spec(bp)
        e0, w0, i0 = ringkas(issues0)
        c0 = warn_catatan_bab(issues0)

        baru = 0
        for bab in buku.bab:
            teks = peta[bab.number]
            if (bab.catatan or "").strip() == teks.strip():
                continue
            bab.catatan = teks
            baru += 1

        issues1 = check_spec(bp)
        e1, w1, i1 = ringkas(issues1)
        c1 = warn_catatan_bab(issues1)
        err_baru = error_catatan(issues1)
        uji_utuh = (tanpa_catatan(asal)
                    == tanpa_catatan(json.loads(_dump_ke_str(bp, dump_spec))))

        print(f"\n{nama} (Buku {nomor:02d}, {len(buku.bab)} bab)")
        print(f"   Catatan bab dipasang    : {baru} baru, {len(peta) - baru} sudah terpasang")
        print(f"   validasi sebelum        : {e0} ERROR, {w0} WARN, {i0} INFO "
              f"(WARN Catatan bab kosong: {c0})")
        print(f"   validasi sesudah        : {e1} ERROR, {w1} WARN, {i1} INFO "
              f"(WARN Catatan bab kosong: {c1})")
        print(f"   ERROR pada Catatan bab  : {len(err_baru)}")
        print(f"   isi lama utuh           : {'YA' if uji_utuh else 'TIDAK'}")

        if not uji_utuh:
            print("   DITOLAK: isi spec berubah di luar field catatan")
            return 1
        if err_baru or e1 > e0:
            print("   DITOLAK: ada ERROR baru sesudah pemasangan Catatan")
            for e in err_baru[:10]:
                print("      ", e)
            return 1
        if baru == 0:
            n_lewat += 1
            print("   SUDAH TERPASANG: tidak ada yang ditulis")
            continue
        if dry:
            n_tulis += 1
            print("   DRY-RUN: spec tidak ditulis")
            continue
        dump_spec(bp, jalur)
        n_tulis += 1
        print(f"   DITULIS: {nama}")

    print("\n" + "=" * 74)
    print(f"spec ditulis / akan ditulis : {n_tulis}")
    print(f"spec sudah terpasang        : {n_lewat}")
    if dry:
        print("DRY-RUN: tidak ada berkas yang ditulis.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
