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
        self._run(self._spec("a.json", [make_book(1, [5] * 15), make_book(3, [5] * 15)]))
        self._run(self._spec("b.json", [make_book(2, [5] * 15, tag="x")]))
        nums = [n for n, _, _ in split_file(read(self.target)).segments]
        self.assertEqual(nums, [1, 2, 3])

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
        path = self._spec("nt.json", [make_book(1, [5] * 15)], file_title=None)
        self.assertEqual(self._run(path), 2)

    def test_export_then_run_reproduces_real_books_byte_identical(self):
        if not os.path.exists(REPO_ALJABAR):
            self.skipTest("Aljabar.md tidak ditemukan")
        shutil.copy(REPO_ALJABAR, self.target)
        spec = os.path.join(self.tmp, "b1415.json")
        self.assertEqual(PL.export_books(self.target, [14, 15], spec), 0)
        original = read(self.target)
        self.assertEqual(self._run(spec), 0, "\n".join(self.out))
        self.assertEqual(read(self.target), original)

    def test_legacy_errors_do_not_block_new_book(self):
        if not os.path.exists(REPO_ALJABAR):
            self.skipTest("Aljabar.md tidak ditemukan")
        shutil.copy(REPO_ALJABAR, self.target)
        spec = self._spec("baru.json", [make_book(25, [5] * 15, tag="baru")])
        self.assertEqual(self._run(spec), 0, "\n".join(self.out))
        self.assertIn("Buku 25", read(self.target))


if __name__ == "__main__":
    unittest.main()
