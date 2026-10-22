from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PIPELINE_DIR = Path(__file__).resolve().parents[1]
EXECUTOR_DIR = PIPELINE_DIR.parent
sys.path.insert(0, str(PIPELINE_DIR))

builder_spec = importlib.util.spec_from_file_location(
    'r13_builder_permission_test', EXECUTOR_DIR / 'bangun_blueprint_rumpun07_r13.py')
builder = importlib.util.module_from_spec(builder_spec)
builder_spec.loader.exec_module(builder)
import blueprint_tools.__main__ as pipeline

DATA = EXECUTOR_DIR / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_07_TERAPAN_KOMPUTASI'
TARGET = pipeline.ROOT / pipeline.TARGET_DIR / 'Blueprint Buku 34.md'


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class PermissionGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outline, _new_sources, _old_sources, cls.refs = builder.load_inputs()
        cls.valid_original = json.loads((DATA / 'bekal_riset_buku_34.json').read_text(encoding='utf-8'))
        cls.spec_path = DATA / 'spec_buku_34_r13.json'

    def test_builder_rejects_false_and_missing_permission(self):
        for value in (False, None):
            original = copy.deepcopy(self.valid_original)
            if value is None:
                original.pop('izin_membangun', None)
            else:
                original['izin_membangun'] = value
            with self.subTest(permission=value):
                with self.assertRaisesRegex(PermissionError, 'BUILD_REFUSED'):
                    builder.make_spec(34, self.outline['books']['34'], original, self.refs)

    def test_builder_rejects_missing_or_wrong_operator_authorization(self):
        original = copy.deepcopy(self.valid_original)
        bad_ledgers = [
            {'authorization': 'full_with_research'},
            {'operator_authorization': {'decision_maker': 'Operator', 'choice': 'limited',
                                        'explicit': True, 'scope_books': [34, 35, 36, 37, 38],
                                        'date_status': 'NOT_VERIFIED'}},
            {'operator_authorization': {'decision_maker': 'Operator', 'choice': 'full_with_research',
                                        'explicit': True, 'scope_books': [34, 35],
                                        'decision_date': None, 'date_status': 'NOT_VERIFIED'}},
            {'operator_authorization': {'decision_maker': 'Operator', 'choice': 'full_with_research',
                                        'explicit': False, 'scope_books': [34, 35, 36, 37, 38],
                                        'decision_date': None, 'date_status': 'NOT_VERIFIED'}},
            {'operator_authorization': {'decision_maker': 'Operator', 'choice': 'full_with_research',
                                        'explicit': True, 'scope_books': [34, 35, 36, 37, 38],
                                        'decision_date': '2026-10-22', 'date_status': 'NOT_VERIFIED'}},
        ]
        with tempfile.TemporaryDirectory() as directory:
            ledger_path = Path(directory) / 'ledger.json'
            with patch.object(builder, 'SOURCE_INPUT', ledger_path):
                for ledger in bad_ledgers:
                    ledger_path.write_text(json.dumps(ledger), encoding='utf-8')
                    with self.subTest(ledger=ledger):
                        with self.assertRaisesRegex(PermissionError, 'BUILD_REFUSED'):
                            builder.make_spec(34, self.outline['books']['34'], original, self.refs)

    def test_pipeline_validator_rejects_false_and_missing_permission(self):
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            ledger = json.loads((DATA / 'sumber_pembangunan_r07_34_38.json').read_text(encoding='utf-8'))
            (data / 'sumber_pembangunan_r07_34_38.json').write_text(json.dumps(ledger), encoding='utf-8')
            original = copy.deepcopy(self.valid_original)
            spec = json.loads(self.spec_path.read_text(encoding='utf-8'))
            with patch.object(pipeline, 'DATA', data), patch.object(pipeline, 'SOURCE_LEDGER', data / 'sumber_pembangunan_r07_34_38.json'):
                for value in (False, None):
                    item = copy.deepcopy(original)
                    if value is None:
                        item.pop('izin_membangun', None)
                    else:
                        item['izin_membangun'] = value
                    (data / 'bekal_riset_buku_34.json').write_text(json.dumps(item), encoding='utf-8')
                    with self.subTest(permission=value):
                        with self.assertRaisesRegex(PermissionError, 'BUILD_REFUSED'):
                            pipeline.require_build_permission(item, 34)
                        with self.assertRaisesRegex(PermissionError, 'BUILD_REFUSED'):
                            pipeline.check_spec(spec)

    def test_validate_and_run_refuse_before_target_write(self):
        before = sha(TARGET)
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            (data / 'bekal_riset_buku_34.json').write_text(
                json.dumps({**self.valid_original, 'izin_membangun': False}), encoding='utf-8')
            ledger = json.loads((DATA / 'sumber_pembangunan_r07_34_38.json').read_text(encoding='utf-8'))
            ledger_path = data / 'sumber_pembangunan_r07_34_38.json'
            ledger_path.write_text(json.dumps(ledger), encoding='utf-8')
            with patch.object(pipeline, 'DATA', data), patch.object(pipeline, 'SOURCE_LEDGER', ledger_path):
                for operation in (pipeline.do_validate, pipeline.do_run):
                    with self.subTest(operation=operation.__name__):
                        with self.assertRaisesRegex(PermissionError, 'BUILD_REFUSED'):
                            operation(self.spec_path)
        self.assertEqual(sha(TARGET), before)


if __name__ == '__main__':
    unittest.main()
