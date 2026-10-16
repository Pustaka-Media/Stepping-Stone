# -*- coding: utf-8 -*-
"""Membangun Catatan bab untuk Buku 04 lalu memasangnya ke calc_b4.json.

Berkas ini adalah padanan `bangun_catatan_bab.py` untuk Buku 04; berkas itu
sengaja tidak disunting karena naskah dan angka Buku 01 serta Buku 03 di
dalamnya sudah menjadi baseline laporan beberapa ronde. Nama berkas ini
disebut oleh `sahkan_struktur_b02.py` pada syarat (ii) T6-3, jadi rantai yang
berlaku untuk Buku 04 adalah:
    bangun_spec_b02.py; suntik_b02.py; bangun_catatan_bab_b04.py;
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
    python3 bangun_catatan_bab_b04.py             # membangun dan menulis spec
    python3 bangun_catatan_bab_b04.py --dry-run   # memeriksa tanpa menulis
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
# Catatan bab Buku 04, Turunan dan Aturan Diferensiasi. Nomor bab adalah kunci.
# Disusun dari fokus, capaian, dan batas tiap bab pada calc_b4.json.
# ---------------------------------------------------------------------------
CATATAN_B4 = {
    1: "Turunan diperkenalkan sebagai nilai limit hasil bagi beda hingga, yang sekaligus dibaca sebagai kemiringan garis singgung kurva pada satu titik dan sebagai laju perubahan sesaat sebuah besaran. Pembaca dilatih menyusun hasil bagi itu, mengambil limitnya pada satu titik, lalu memperluasnya menjadi fungsi turunan yang berlaku untuk banyak titik. Kasus batasnya adalah titik sudut tajam, tempat kemiringan dari kiri dan dari kanan tidak sama sehingga turunan tidak ada walaupun kurvanya bersambung.",
    2: "Definisi turunan dijalankan secara eksplisit pada fungsi pangkat dan fungsi akar, supaya pembaca melihat dari mana aturan pangkat berasal sebelum aturan itu dipakai sebagai jalan pintas. Perkalian sekawan dipakai untuk menghilangkan akar pada pembilang, dan fungsi kebalikan diturunkan dengan menyamakan penyebut. Kasus batasnya adalah pangkat berpenyebut genap pada titik ujung domain, tempat kemiringan membesar tanpa batas dan garis singgungnya tegak.",
    3: "Tiga aturan kerja utama diferensiasi dibangun di sini, yaitu turunan jumlah dan selisih, turunan hasil kali dua fungsi, dan turunan fungsi komposisi lewat aturan rantai beserta syarat fungsi luarnya. Pembaca dilatih menyebutkan fungsi luar dan fungsi dalam yang dipilihnya sebelum mengalikan kedua turunan itu. Kasus batasnya adalah komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya, sehingga aturan rantai gagal walaupun komposisinya terdefinisi.",
    4: "Turunan dipakai sebagai kemiringan untuk menyusun persamaan garis singgung sebuah kurva pada satu titik, dan garis normal diperoleh sebagai garis yang tegak lurus terhadap garis singgung itu. Pembaca dilatih menentukan titik tempat garis singgung mendatar serta mencari garis singgung yang ditarik dari satu titik di luar kurva. Kasus batasnya adalah titik yang garis singgungnya tegak atau tidak tunggal, yang persamaannya tidak dapat ditulis dalam bentuk kemiringan biasa.",
    5: "Aturan hasil bagi dua fungsi dibangun sebagai pasangan aturan hasil kali, lalu dijalankan pada fungsi rasional dengan perhatian khusus pada penyederhanaan dan pada titik yang hilang dari domainnya. Pembaca dilatih membandingkan hasil menurunkan secara langsung dengan menyederhanakan lebih dulu, yang sama pada domain asal tetapi berbeda keberlakuannya. Kasus batasnya adalah titik lubang terhapuskan, tempat fungsi asal tidak terdefinisi sehingga turunannya tidak ada.",
    6: "Keluarga fungsi transenden diturunkan di sini, yaitu sinus dan kosinus dengan kewajiban memakai radian, fungsi eksponensial basis e dan basis a, serta logaritma alami dan logaritma berbasis a. Pembaca dilatih menurunkan fungsi trigonometri lainnya lewat aturan hasil bagi dan menjelaskan faktor pengali yang muncul bila sudut diukur dalam derajat. Kasus batasnya adalah fungsi trigonometri yang memuat nilai mutlak pada titik nol sinusnya.",
    7: "Dua pemakaian turunan sebagai laju dibangun di sini, yaitu kemiringan kurva yang dinyatakan secara parametrik sebagai hasil bagi dua laju, dan hubungan laju dua besaran yang berubah bersama terhadap waktu. Pembaca dilatih menyusun persamaan pengikat sebuah model geometri, menurunkannya terhadap waktu, lalu menyelesaikan laju yang ditanyakan. Kasus batasnya adalah titik parametrik tempat laju mendatarnya nol, sehingga garis singgungnya tegak.",
    8: "Turunan diturunkan lagi secara berulang, notasi turunan tingkat tinggi ditetapkan, dan pola yang muncul pada keluarga pangkat, sinus, kosinus, serta eksponensial dibaca sebagai aturan tersendiri. Pembaca dilatih meramalkan turunan berikutnya dari pola yang sudah terlihat dan mengumpulkan suku sejenis sesudah penurunan bertingkat pada hasil kali. Kasus batasnya adalah fungsi yang terturunkan satu kali di mana-mana tetapi turunan keduanya berhenti ada pada satu titik.",
    9: "Relasi yang tidak menyelesaikan y sebagai fungsi eksplisit diturunkan terhadap x dengan memperlakukan y sebagai fungsi tersembunyi, sehingga kemiringan kurva implisit diperoleh tanpa menyelesaikan relasinya. Pembaca dilatih menyusun garis singgung dan garis normal kurva implisit serta menghitung turunan keduanya dengan mensubstitusikan kembali turunan pertama. Kasus batasnya adalah titik tempat penyebut turunan bernilai nol, yang garis singgungnya tegak.",
    10: "Turunan sebuah fungsi invers diperoleh dari turunan fungsi asalnya lewat hubungan kemiringan yang saling berkebalikan, lalu dijalankan pada fungsi trigonometri invers dan fungsi akar. Pembaca dilatih menghitung turunan invers pada satu titik tanpa menyusun rumus inversnya dan menyebutkan domain tempat hasilnya berlaku. Kasus batasnya adalah titik tempat turunan fungsi asal bernilai nol, yang membuat inversnya bergaris singgung tegak.",
    11: "Fungsi yang basis dan pangkatnya sama-sama peubah diturunkan dengan mengambil logaritma alami kedua ruas lebih dulu, dan teknik yang sama dipakai untuk menguraikan hasil kali serta hasil bagi yang rumit menjadi jumlah logaritma. Pembaca dilatih memutuskan kapan jalan logaritmik lebih hemat daripada aturan langsung dan membuktikan aturan pangkat untuk pangkat real. Kasus batasnya adalah basis yang tidak positif, tempat logaritma tidak terdefinisi.",
    12: "Syarat sebuah fungsi memiliki turunan pada satu titik ditelaah lewat turunan sepihak dari kiri dan kanan, dan dibuktikan bahwa keterdiferensialan mengharuskan kekontinuan, bukan sebaliknya. Pembaca dilatih memeriksa ketakterturunan dengan urutan tetap dan membedakan titik sudut, titik balik tajam, dan garis singgung tegak. Kasus batasnya adalah fungsi yang terturunkan pada satu titik tetapi fungsi turunannya berosilasi di sekitar titik itu.",
    13: "Turunan pada satu titik dipakai sebagai laju linear setempat, dengan diferensial sebagai perubahan linear pendekatan dan aproksimasi linear untuk menaksir nilai fungsi di dekat titik yang diketahui. Pembaca dilatih menaksir nilai akar dan pangkat tanpa kalkulator serta menyatakan arah taksiran dan besar galat pendekatannya. Kasus batasnya adalah aproksimasi yang dipakai jauh dari titik pusatnya, tempat galatnya tumbuh lebih cepat daripada jaraknya.",
    14: "Fungsi yang aturannya berubah antar-selang diturunkan cabang demi cabang, sedangkan titik sambungnya diperiksa tersendiri, dan fungsi nilai mutlak diturunkan lewat pembukaan tanda berdasarkan daerahnya. Pembaca dilatih menyatakan syarat turunan di titik sambung serta menurunkan fungsi tangga dan fungsi lantai dengan menyebut titik tempat turunannya tidak ada. Kasus batasnya adalah titik sambung yang kontinu tetapi turunannya meloncat.",
    15: "Dua teorema keberadaan untuk turunan dibaca maknanya secara geometris, yaitu teorema Rolle tentang garis singgung mendatar dan teorema nilai rata-rata tentang kemiringan rata-rata yang tercapai pada satu titik dalam. Pembaca dilatih memeriksa ketiga syaratnya sebelum memakainya dan mengikat perubahan sebuah fungsi dari batas laju turunannya. Kasus batasnya adalah fungsi yang gagal memenuhi satu syarat, sehingga jaminan keberadaan titik itu gugur.",
    16: "Seluruh aturan yang sudah dibangun dilatih sebagai keterampilan memilih, dengan membaca struktur terluar sebuah fungsi majemuk lebih dulu lalu menerapkan aturan yang sesuai dari luar ke dalam secara berurutan. Pembaca dilatih menyusun peta aturan sebelum menghitung, menggabungkan aturan hasil bagi dengan aturan rantai, dan menyederhanakan bentuk aljabarnya terlebih dahulu bila itu menghemat langkah. Kasus batasnya adalah tiga bentuk yang menyamar satu sama lain karena letak konstannya berbeda.",
    17: "Seluruh kelompok konsep wajib buku ini dilatih dalam satu bab penutup, tempat fungsi majemuk campuran diturunkan secara utuh lalu hasil turunannya diperiksa kewajarannya lewat tanda, titik uji, dan titik tempat turunan tidak ada. Pembaca juga dilatih mengerjakan soal gabungan yang mencampur pembacaan grafik, laju berkaitan, dan kurva parametrik dengan memilih alat yang sesuai untuk tiap bagiannya. Bab ini adalah sintesis keterampilan menurunkan, bukan tempat konsep baru diperkenalkan.",
}

TARGET = [("calc_b4.json", 4, CATATAN_B4)]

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
