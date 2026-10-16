# -*- coding: utf-8 -*-
"""bangun_topik_sintesis.py - sidecar topik wajib untuk pemeriksaan Q8g (amar A-12).

Dipakai: python3 bangun_topik_sintesis.py [nomor buku ...]   (baku: 1 2 3)
Keluaran: topik_sintesis_b0<n>.json untuk setiap buku yang diminta.

MENGAPA BERKAS INI ADA
    Laporan audit enam lensa ronde 12 T2-2 mencatat Q8g ("bab sintesis meliput kelompok
    topik wajib") tidak punya penegak mesin di berkas mana pun, dan amar A-12 memerintahkan
    sidecar `topik_sintesis_b0N.json`. Auditor juga menyatakan (bagian 12 keterbatasan
    butir 4) bahwa daftar itu wajib disalin dari sumber normatif, bukan dari laporan audit,
    dan menyebut `PANDUAN_PEMBAGUNAN_BLUEPRINT.md` sebagai sumbernya.

    Pengukuran Eksekutor: panduan TIDAK memuat daftar kelompok topik, tidak menyebut
    "kelompok topik", dan tidak menyebut "bab sintesis" (diperiksa dengan grep atas
    `topik`, `17`, `kelompok`, `sintesis`). Sumber normatif yang benar-benar ada di repo
    adalah spec produksi sendiri: `META[Cakupan]` tiap buku memuat "Daftar kelompok konsep
    wajib buku ini" bernomor (Buku 01: 24 butir, Buku 03: 17 butir), dan bab sintesis
    dikenali dari judulnya yang diawali kata `Sintesis`. Selisih alamat sumber ini
    dilaporkan ke Auditor, tidak diputuskan sendiri.

    Karena itu sidecar ini DIBANGKITKAN DARI SPEC, tidak ditulis tangan dan tidak dikarang:
    setiap butir menyalin teks kelompok konsep apa adanya beserta nomor butirnya, dan
    berkas keluaran menyebut lokasi sumbernya. Buku yang `META[Cakupan]`-nya tidak memuat
    daftar bernomor (Buku 02 saat ini) dicatat apa adanya dengan `bentuk: "daftar koma"`
    supaya tidak ada daftar yang dikarang untuk menutupi kekosongan.

    Buku tanpa bab sintesis dicatat `bab_sintesis: null`, dan `cek_sendiri.py` melaporkan
    Q8g sebagai TIDAK BERLAKU untuk buku itu (bukan sebagai lulus).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PENANDA_DAFTAR = "Daftar kelompok konsep wajib buku ini:"
RX_BUTIR = re.compile(r"\((\d+)\)\s*([^;()]+)")


def bangun(nomor):
    jalur = os.path.join(HERE, f"calc_b{nomor}.json")
    if not os.path.exists(jalur):
        print(f"  [LEWAT] calc_b{nomor}.json tidak ada")
        return None
    spec = json.load(open(jalur, encoding="utf-8"))
    buku = next((b for b in spec["books"] if b["number"] == nomor), None)
    if buku is None:
        print(f"  [LEWAT] Buku {nomor:02d} tidak ada di calc_b{nomor}.json")
        return None

    cakupan = buku.get("meta", {}).get("Cakupan", "")
    topik, bentuk = [], "tidak ada"
    if PENANDA_DAFTAR in cakupan:
        ekor = cakupan.split(PENANDA_DAFTAR, 1)[1]
        for m in RX_BUTIR.finditer(ekor):
            topik.append({"nomor": int(m.group(1)), "teks": m.group(2).strip().rstrip(".")})
        bentuk = "daftar bernomor di META[Cakupan]"
    else:
        # Tidak ada daftar bernomor: pecah enumerasi koma apa adanya, tanpa mengarang.
        for potong in re.split(r",\s*|\s+serta\s+", cakupan.strip().rstrip(".")):
            potong = potong.strip()
            if len(potong) > 12:
                topik.append({"nomor": len(topik) + 1, "teks": potong})
        bentuk = "daftar koma di META[Cakupan] (tidak bernomor di spec)"

    bab_sintesis = next((b["number"] for b in buku["bab"]
                         if b["title"].lower().startswith("sintesis")), None)

    sidecar = {
        "buku": nomor,
        "dibangun_oleh": "bangun_topik_sintesis.py (amar A-12, laporan audit ronde 12 T2-2)",
        "sumber": f"calc_b{nomor}.json META[Cakupan]; bab sintesis dikenali dari judul berawalan 'Sintesis'",
        "catatan_sumber": ("PANDUAN_PEMBAGUNAN_BLUEPRINT.md tidak memuat daftar kelompok topik "
                           "maupun istilah 'bab sintesis' (diukur dengan grep); selisih alamat "
                           "sumber ini dilaporkan ke Auditor, tidak diputuskan Eksekutor."),
        "bentuk_daftar": bentuk,
        "bab_sintesis": bab_sintesis,
        "judul_bab_sintesis": next((b["title"] for b in buku["bab"] if b["number"] == bab_sintesis),
                                   None) if bab_sintesis else None,
        "jumlah_topik": len(topik),
        "topik": topik,
    }
    keluar = os.path.join(HERE, f"topik_sintesis_b{nomor:02d}.json")
    json.dump(sidecar, open(keluar, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"  {os.path.basename(keluar)}: {len(topik)} topik ({bentuk}), "
          f"bab sintesis {bab_sintesis if bab_sintesis else 'TIDAK ADA'}")
    return keluar


def main():
    args = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    print("=" * 74)
    print("SIDECAR TOPIK WAJIB UNTUK Q8g (amar A-12)")
    print("=" * 74)
    for n in args:
        bangun(n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
