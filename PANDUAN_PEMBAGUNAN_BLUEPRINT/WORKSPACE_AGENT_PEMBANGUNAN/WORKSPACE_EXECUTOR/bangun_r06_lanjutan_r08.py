"""Repair R08 terisolasi. Artefak R07 adalah input immutable, bukan output.

Target produksi29–33 satu-satunya output tanpa akhiran _r08. Driver, fixture,
CLI dan builder R06/R07 diimpor hanya untuk pemeriksaan murni; tidak diedit.
"""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

import bangun_r06_lanjutan as old

W, D, ROOT = old.W, old.D, old.ROOT
BOOKS = old.BOOKS
SNAPSHOT = '1100d555657b3988b5fde0e9a150253d5bf1658f'
AUDITOR = '347ee5fb8b69f36a1e1d30ffb61eb5e555f4cbfc'
# Sama dengan GLUE Auditor ukur_prosedur_r07.py; bukan perubahan detector.
GLUE = re.compile(r'\b(?:hasil|adalah|ialah|memberi|memuat|menjadi|berada|pada|dari|dan|atau|'
                  r'dengan|jadi|maka|jika|sehingga|untuk|dalam|ini|itu|semua|tiap|setiap|'
                  r'hanya|juga|serta|oleh|bila|saat|karena|memaksa|membuat|mendapat|'
                  r'diperoleh|terdapat|yakni)(?=\d)')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def clean(value):
    if isinstance(value, str):
        return GLUE.sub(lambda m: m.group(0) + ' ', old.prose(value))
    if isinstance(value, list):
        return [clean(x) for x in value]
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    return value


def cards():
    out = {}
    for line in (D / 'cards_prioritas_r08.txt').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        uid, example, exercise, goal, definition, bounds, warning = line.split(' | ')
        assert uid not in out and re.fullmatch(r'B(?:29|3[0-3])-\d{2}[A-F]', uid)
        assert len(definition.split()) > 12
        out[uid] = dict(example=example, exercise=exercise, goal=goal,
                        definition=definition, bounds=bounds, warning=warning)
    return out


def specs():
    patch = clean(cards())
    seen = set()
    ss = []
    for n in BOOKS:
        # Do not call old build or overwrite its seeds/artifacts.
        s = clean(json.loads((D / f'spec_buku_{n}.json').read_text()))
        for c in s['chapters']:
            for u in c['units']:
                uid = u['id']
                if uid not in patch:
                    continue
                p = patch[uid]
                seen.add(uid)
                brief = u['brief']
                brief['Contoh & latihan'] = clean('Contoh: ' + p['example'] + ' Latihan: ' + p['exercise'])
                brief['Tujuan'] = 'Pembaca mampu ' + p['goal'][0].lower() + p['goal'][1:]
                # Definition first, followed by the preserved local symbols.
                brief['Definisi & notasi'] = p['definition'] + ' ' + brief['Definisi & notasi']
                brief['Batas & asumsi'] = p['bounds']
                u['note'] = p['warning']
                u['link_note'] = p['warning'].replace(';', ',')
                u['orientation'] = 'Penggunaan hasil: ' + p['goal'].rstrip('.') + '. Lanjutkan dengan ' + p['exercise'][0].lower() + p['exercise'][1:]
                parts = brief['Keterkaitan'].split('; ')
                assert len(parts) == 4
                brief['Keterkaitan'] = '; '.join(parts[:2] + ['Orientasi: ' + u['orientation'], 'Catatan: ' + u['link_note']])
            c['outcomes'] = [u['brief']['Tujuan'] for u in c['units']]
        s['metadata']['hasil_belajar'] = [c['outcomes'] for c in s['chapters']]
        s['metadata']['authoring'] = ('Perbaikan prioritas R08 per unit dari cards_prioritas_r08.txt. '
                                     'Sisa isi R07 dipertahankan, bukan klaim semua target mutu R08 tercapai. '
                                     'Normalisasi kata fungsi sebelum digit adalah whitespace, bukan amplifikasi isi.')
        ss.append(s)
    assert seen == set(patch)
    procedures = clean(json.loads((D / 'cards_prosedur_r08.json').read_text()))
    known = {u['id']: u for s in ss for c in s['chapters'] for u in c['units']}
    for uid, steps in procedures.items():
        assert uid in patch and len(steps) == 2
        assert all(len(step) > 90 and re.search(r'[=≤≥∧∨⊗∈⊆]', step) for step in steps)
        known[uid]['brief']['Rumus & prosedur'] = '1) ' + steps[0] + ' 2) ' + steps[1]
    old.check(ss)  # retain all24 anchors, reciprocal tools/users, scope and layout guards
    return ss


def graph_candidate(ss):
    graph = old.check(ss)
    graph.update(role='Legacy candidate edges, NOT a verified prerequisite graph. Orientasi is learning guidance, not additional prerequisite edges.',
                 edge_classification='UNREVIEWED_LEGACY_CANDIDATES',
                 verified_prerequisite_edge_count=None,
                 reading_order_review_status='NOT_COMPLETED',
                 unreviewed_legacy_edge_count=len(graph['edges']))
    return graph


def outputs(ss):
    paths = [ROOT / s['target'] for s in ss]
    paths += [D / f'{kind}_buku_{n}_r08.json' for n in BOOKS for kind in ('spec', 'export')]
    paths += [D / (name + '_r08.json') for name in (
        'graf_keterkaitan_r06_29_33', 'registry_contoh_r06_29_33',
        'hasil_pembangunan_r06_29_33', 'review_authoring_r06_29_33', 'sumber_pembangunan_r06_29_33')]
    return paths


def build():
    old.protected()
    ss = specs()
    graph = graph_candidate(ss)
    for s in ss:
        for kind in ('spec', 'export'):
            dump(D / f'{kind}_buku_{s["number"]}_r08.json', s)
        (ROOT / s['target']).write_text(old.render(s))
    dump(D / 'graf_keterkaitan_r06_29_33_r08.json', graph)
    # Values previously certified remain byte-identical, but are re-executed below.
    (D / 'registry_contoh_r06_29_33_r08.json').write_bytes((D / 'registry_contoh_r06_29_33.json').read_bytes())
    hashes = {str(s['number']): sha(ROOT / s['target']) for s in ss}
    common = dict(target_hashes=hashes, repair_phase='R08_EXECUTOR_PARSIAL_BELUM_AUDIT',
                  generator_sha256=sha(__file__), input_snapshot=SNAPSHOT,
                  audit_reference_commit=AUDITOR,
                  repair_cards_hashes={name: sha(D / name) for name in ('cards_prioritas_r08.txt', 'cards_prosedur_r08.json')},
                  verification_phases=[
                      {'phase': 'INPUT_R07_IMMUTABLE', 'commit': SNAPSHOT,
                       'artifacts': {name: sha(D / name) for name in (
                           'sumber_pembangunan_r06_29_33.json', 'review_authoring_r06_29_33.json',
                           'hasil_pembangunan_r06_29_33.json')}},
                      {'phase': 'R08_EXECUTOR_PARSIAL', 'mathematical_source_downloads': False,
                       'software_execution': 'Python exact fixture only, no Sage/GAP/Lean',
                       'content_support': 'Local authored examples; inherited source ledger records selective historical reading only.'}])
    for name in ('sumber_pembangunan_r06_29_33', 'review_authoring_r06_29_33', 'hasil_pembangunan_r06_29_33'):
        value = deepcopy(json.loads((D / (name + '.json')).read_text()))
        value.update(common)
        if name.startswith('review'):
            value['status'] = 'BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R08'
            value['repair_review'] = {'content_units_authored': len(cards()),
                'coverage_limit': 'Sixteen priority chapters, three named gaps, and remaining short-example units; not505 rewritten units.',
                'not_claimed': ['All1010 steps verified', 'Exhaustive overlap review', 'Independent audit'],
                'unresolved': ['Graph relevance and six root prerequisites', 'Unpatched examples and outcomes',
                               'Definitions/bounds and thin procedures outside priority units']}
            value['chapter_index'] = [dict(book=s['number'], chapter=i, title=c['title'],
                bounds=c['bounds'], units=[u['id'] for u in c['units']], evidence=c['evidence'])
                for s in ss for i, c in enumerate(s['chapters'], 1)]
        if name.startswith('hasil'):
            from fixture_r06_lanjutan import run
            cases = json.loads(json.dumps(run(), default=lambda f: {'numerator': f.numerator, 'denominator': f.denominator}))
            assert old.canonical_exact(cases) == json.loads((D / 'registry_contoh_r06_29_33_r08.json').read_text())['cases']
            value.update(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',
                         phase='PERBAIKAN_R08_PARSIAL_BUKU29_33', export_independent=False,
                         content_units_authored=len(cards()), protected_existing_files=old.protected())
            # Historical56 are preserved in immutable R07, not claimed as rerun R08.
            value['negative_mutants_rejected'] = ['empty_goal', 'duplicate_goal', 'bad_id',
                'missing_label', 'scope_changed', 'missing_source', 'critical_anchor', 'broken_backlink']
            value['negative_mutants_rejected_provenance'] = 'uji_perbaikan_r08.py; eight R08 guards; historical56 not rerun.'
            value['idempotent_files'] = len(outputs(ss))
            for s in ss:
                value['books'][str(s['number'])]['target_sha256'] = hashes[str(s['number'])]
        dump(D / (name + '_r08.json'), value)
    validate()


def validate():
    ss = specs()
    old.protected()
    graph = graph_candidate(ss)
    for s in ss:
        assert (ROOT / s['target']).read_text() == old.render(s)
        for kind in ('spec', 'export'):
            assert json.loads((D / f'{kind}_buku_{s["number"]}_r08.json').read_text()) == s
    assert json.loads((D / 'graf_keterkaitan_r06_29_33_r08.json').read_text()) == graph
    hashes = {str(s['number']): sha(ROOT / s['target']) for s in ss}
    for name in ('sumber_pembangunan_r06_29_33', 'review_authoring_r06_29_33', 'hasil_pembangunan_r06_29_33'):
        value = json.loads((D / (name + '_r08.json')).read_text())
        assert value['target_hashes'] == hashes and value['generator_sha256'] == sha(__file__)
    registry = json.loads((D / 'registry_contoh_r06_29_33_r08.json').read_text())
    assert len(registry['cases']) == 745 and all(c['actual'] == c['expected'] for c in registry['cases'])
    print('PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN; R08 parsial;', len(cards()), 'unit authored;1026protected;745registry; anchors24; graph1698')
    return ss


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['build', 'validate'])
    a = p.parse_args()
    (build if a.command == 'build' else validate)()
