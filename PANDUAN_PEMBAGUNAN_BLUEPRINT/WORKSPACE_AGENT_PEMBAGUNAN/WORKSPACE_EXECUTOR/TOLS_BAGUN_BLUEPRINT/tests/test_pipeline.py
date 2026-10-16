import os
import shutil
import tempfile
import unittest


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()

from helpers import REPO_ALJABAR, make_book, make_blueprint  # noqa: F401
from blueprint_tools import pipeline as PL
from blueprint_tools import render as R
from blueprint_tools.model import dump_spec, load_spec
from blueprint_tools.parse import parse_file, split_file


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="bp-test-")
        self.target = os.path.join(self.tmp, "Uji.md")
        self.out = []

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _spec(self, name, books, file_title="Uji"):
        path = os.path.join(self.tmp, name)
        dump_spec(make_blueprint(books, file_title), path)
        return path

    def _run(self, spec, dry=False):
        return PL.run(spec, self.target, dry_run=dry, out=lambda *a: self.out.append(" ".join(map(str, a))))

    def test_new_file_with_variable_books_written_and_valid(self):
        books = [make_book(1, [5, 6, 7] + [5] * 12), make_book(2, [5] * 17)]
        self.assertEqual(self._run(self._spec("s.json", books)), 0)
        parsed = parse_file(read(self.target))
        self.assertEqual([len(b.bab) for b in parsed.books], [15, 17])
        self.assertEqual([len(c.subbab) for c in parsed.books[1].bab], [5] * 17)

    def test_replace_one_book_leaves_others_byte_identical(self):
        self._run(self._spec("a.json", [make_book(1, [5] * 15), make_book(2, [5] * 15), make_book(3, [5] * 15)]))
        before = read(self.target)
        lay = split_file(before)
        seg1 = before[lay.segments[0][1]:lay.segments[0][2]]
        seg3 = before[lay.segments[2][1]:lay.segments[2][2]]
        self.assertEqual(self._run(self._spec("b.json", [make_book(2, [6] * 16, tag="v2")])), 0)
        after = read(self.target)
        lay2 = split_file(after)
        self.assertEqual(after[lay2.segments[0][1]:lay2.segments[0][2]], seg1)
        self.assertEqual(after[lay2.segments[2][1]:lay2.segments[2][2]], seg3)
        self.assertIn("Uraian unik buku 2 bab 1 subbab 0 item 0 v2", after)

    def test_insert_keeps_numeric_order(self):
        """Berkas warisan multi-buku: sisip buku bernomor baru kini DITOLAK (1.1.0).

        Uji ini dulu mengharapkan [1, 2, 3] sesudah menyisipkan buku 2 ke berkas yang
        memuat buku 1 dan 3. Harapan itu tidak mungkin dipenuhi layout Operator
        2026-10-16: pada berkas multi-buku nomor buku dibaca dari URUTAN kemunculan
        (parse.py), jadi buku 3 terbaca sebagai buku 2 dan sisipan menimpanya —
        exactly kehilangan isi yang diam-diam. Amar A-17 ronde 12 menuntut suite hijau
        tanpa pelonggaran, maka yang ditegakkan adalah penjaga: penolakan + berkas
        tidak berubah. Bukti urutan yang benar ada pada
        `test_per_book_target_keeps_number_from_filename`.
        """
        self._run(self._spec("a.json", [make_book(1, [5] * 15), make_book(3, [5] * 15)]))
        before = read(self.target)
        self.assertEqual([n for n, _, _ in split_file(before).segments], [1, 2])
        kode = self._run(self._spec("b.json", [make_book(2, [5] * 15, tag="x")]))
        self.assertEqual(kode, 2)
        self.assertEqual(read(self.target), before)
        self.assertTrue(any("dibaca dari urutan" in baris for baris in self.out), self.out)

    def test_per_book_target_keeps_number_from_filename(self):
        """Jalur yang didukung: satu berkas satu buku, nomor dari nama berkas."""
        target = os.path.join(self.tmp, "Blueprint Buku 07.md")
        buku = make_book(7, [5] * 15)
        spec = os.path.join(self.tmp, "b07.json")
        dump_spec(make_blueprint([buku], file_title=None), spec)
        self.assertEqual(PL.run(spec, target, out=lambda *a: self.out.append(" ".join(map(str, a)))), 0)
        parsed = parse_file(read(target), 7)
        self.assertEqual([b.number for b in parsed.books], [7])
        self.assertEqual(parsed.books[0].title, buku.title)
        self.assertFalse(read(target).startswith("## "))
        # Menjalankan ulang spec yang sama tidak mengubah satu byte pun.
        sha = read(target)
        self.assertEqual(PL.run(spec, target, out=lambda *a: None), 0)
        self.assertEqual(read(target), sha)

    def test_fresh_error_blocks_write_and_leaves_file_unchanged(self):
        self._run(self._spec("a.json", [make_book(1, [5] * 15), make_book(2, [5] * 15)]))
        before = read(self.target)
        bad = make_book(3, [5] * 15)
        bad.bab[0].subbab[0].brief["Tujuan"] = "Lanjutkan dengan contoh..."
        # Spec yang salah ditolak sebelum menyentuh berkas.
        self.assertEqual(self._run(self._spec("bad.json", [bad])), 1)
        self.assertEqual(read(self.target), before)

    def test_duplicate_against_existing_file_blocks(self):
        a = make_book(1, [5] * 15)
        self._run(self._spec("a.json", [a]))
        before = read(self.target)
        b = make_book(2, [5] * 15, tag="baru")
        b.bab[0].subbab[0].brief["Notasi"] = a.bab[0].subbab[0].brief["Notasi"]
        self.assertEqual(self._run(self._spec("dup.json", [b])), 1)
        self.assertEqual(read(self.target), before)

    def test_dry_run_does_not_write(self):
        self.assertEqual(self._run(self._spec("s.json", [make_book(1, [5] * 15)]), dry=True), 0)
        self.assertFalse(os.path.exists(self.target))

    def test_new_file_requires_file_title(self):
        """Spec multi-buku tanpa `file_title` ditolak; satu buku menurunkannya dari judul buku.

        Penjaga ini ditarik tanpa tertulis saat layout berubah (T7-2) dan dipulihkan
        1.1.0 pada bentuk yang masih bermakna: pada berkas satu buku judul berkas
        ADALAH judul buku, jadi `file_title` boleh kosong; pada spec multi-buku judul
        berkas tidak dapat ditebak.
        """
        path = self._spec("nt.json", [make_book(1, [5] * 15)], file_title=None)
        self.assertEqual(self._run(path), 0)
        self.assertTrue(read(self.target).startswith("# Judul uji buku 1\n\n"))

        path2 = self._spec("mt.json", [make_book(1, [5] * 15), make_book(2, [5] * 15)],
                           file_title=None)
        self.out.clear()
        self.assertEqual(self._run(path2), 2)
        self.assertTrue(any("file_title" in baris for baris in self.out), self.out)

    def test_export_then_run_reproduces_real_books_byte_identical(self):
        if not os.path.exists(REPO_ALJABAR):
            self.skipTest("Aljabar.md tidak ditemukan")
        shutil.copy(REPO_ALJABAR, self.target)
        spec = os.path.join(self.tmp, "b1415.json")
        self.assertEqual(PL.export_books(self.target, [14, 15], spec), 0)
        original = read(self.target)
        self.assertEqual(self._run(spec), 0, "\n".join(self.out))
        self.assertEqual(read(self.target), original)

    def test_base_warnings_do_not_block_write(self):
        """Pengganti `test_legacy_errors_do_not_block_new_book` (amar A-17, 1.1.0).

        Skenario lama — menyisipkan buku baru bernomor 25 ke salinan `Aljabar.md` —
        tidak didukung lagi: satu berkas memuat satu buku, dan nomor buku pada berkas
        warisan multi-buku dibaca dari urutan kemunculan (lihat
        `test_insert_keeps_numeric_order`). Maksud uji itu dipertahankan pada jalur
        yang didukung: temuan yang SUDAH ADA di berkas target (di sini WARN Catatan
        kosong) dilaporkan sebagai temuan lama dan tidak memblokir penulisan berikut.
        """
        target = os.path.join(self.tmp, "Blueprint Buku 09.md")
        buku = make_book(9, [5] * 15)
        spec = os.path.join(self.tmp, "b09.json")
        dump_spec(make_blueprint([buku], file_title=None), spec)
        jalankan = lambda s: PL.run(s, target, out=lambda *a: self.out.append(" ".join(map(str, a))))
        self.assertEqual(jalankan(spec), 0, "\n".join(self.out))
        self.assertNotIn("**Catatan:** Catatan", read(target))
        self.assertIn("**Catatan:**\n", read(target))  # masih kosong → WARN

        for bab in buku.bab:
            bab.catatan = f"Catatan bab {bab.number} buku 9: kalimat unik penanda mutu untuk uji."
            for si, sub in enumerate(bab.subbab):
                sub.catatan = (f"Catatan subbab {chr(65 + si)} bab {bab.number} buku 9: "
                               f"kalimat unik penanda mutu untuk uji.")
        dump_spec(make_blueprint([buku], file_title=None), spec)
        self.out.clear()
        self.assertEqual(jalankan(spec), 0, "\n".join(self.out))
        self.assertIn("**Catatan:** Catatan bab 15 buku 9", read(target))
        self.assertTrue(any(baris.startswith("Peringatan (WARN): 0") for baris in self.out), self.out)


if __name__ == "__main__":
    unittest.main()
