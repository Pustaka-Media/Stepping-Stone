"""Regression Executor R08; tidak menjalankan driver historis yang menulis R07."""
from copy import deepcopy
import json
import re
import subprocess
import bangun_r06_lanjutan_r08 as b


def main():
    ss = b.validate()
    units = [u for s in ss for c in s['chapters'] for u in c['units']]
    steps = lambda u: re.split(r'\. 2\) ', u['brief']['Rumus & prosedur'].removeprefix('1) '))
    assert all(len(steps(u)) == 2 for u in units)
    allsteps = [x.rstrip('.') for u in units for x in steps(u)]
    assert len(allsteps) == len(set(allsteps)) == 1010
    assert not any(b.GLUE.search(v) for u in units for v in u['brief'].values())
    assert all('Contoh: ' in u['brief']['Contoh & latihan'] and ' Latihan: ' in u['brief']['Contoh & latihan']
               for u in units if u['id'] in b.cards())
    assert all(len(u['brief']['Contoh & latihan'].split()) > 6 for u in units)
    changed = subprocess.check_output(['git', 'diff', b.SNAPSHOT, '--name-only', '--diff-filter=MD'], cwd=b.ROOT, text=True).splitlines()
    assert set(changed) == {s['target'] for s in ss}, changed
    hashes = {str(p.relative_to(b.ROOT)): b.sha(p) for p in b.outputs(ss)}
    b.build()
    assert hashes == {str(p.relative_to(b.ROOT)): b.sha(p) for p in b.outputs(ss)}
    print('IDEMPOTENT_OUTPUTS', len(hashes))
    mutations = [
        ('empty_goal', lambda x: x[0]['chapters'][0]['units'][0]['brief'].__setitem__('Tujuan', '')),
        ('duplicate_goal', lambda x: x[0]['chapters'][0]['units'][1]['brief'].__setitem__('Tujuan', x[0]['chapters'][0]['units'][0]['brief']['Tujuan'])),
        ('bad_id', lambda x: x[0]['chapters'][0]['units'][0].__setitem__('id', 'B29-01Z')),
        ('missing_label', lambda x: x[0]['chapters'][0]['units'][0]['brief'].pop('Definisi & notasi')),
        ('scope_changed', lambda x: x[0].__setitem__('original_bounds', 'not authorized')),
        ('missing_source', lambda x: x[0]['chapters'][0]['evidence'].__setitem__('source_ids', ['UNKNOWN'])),
        ('critical_anchor', lambda x: x[0]['chapters'][2]['units'][2]['brief'].__setitem__('Poin bahasan', '• kalimat pertama; • kalimat kedua; • kalimat ketiga')),
        ('broken_backlink', lambda x: x[0]['chapters'][0]['units'][0].__setitem__('users', [])),
    ]
    for name, mutate in mutations:
        bad = deepcopy(ss)
        mutate(bad)
        try:
            b.old.check(bad)
        except (AssertionError, KeyError):
            print('MUTANT_REJECTED', name)
        else:
            raise AssertionError('accepted mutant ' + name)
    print('PASS1010unique;0glue;0short_examples;8new_mutants_rejected;historical56not_rerun')


if __name__ == '__main__':
    main()
