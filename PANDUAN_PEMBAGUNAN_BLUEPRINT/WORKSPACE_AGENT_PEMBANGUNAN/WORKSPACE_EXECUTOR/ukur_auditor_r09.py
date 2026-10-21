"""Rerun pinned Auditor scripts unchanged; transparent filename mapping for R09.

The R08 script has hardcoded old phases/counts and a hardcoded new-case count0.
Preserve these limitations and all failures, never treat its exit0 as PASS.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import bangun_perbaikan_r09 as b


def main():
    p=argparse.ArgumentParser();p.add_argument('snapshot');p.add_argument('--audit-dir',type=Path,default=Path('/home/user/audit_r08_indep'));a=p.parse_args()
    E=b.D/'bukti_r09';E.mkdir(exist_ok=True)
    commit=subprocess.check_output(['git','rev-parse',a.snapshot],text=True).strip()
    def archive(ref,name):
        folder=Path('/home/user')/name
        folder.mkdir(exist_ok=True)
        tarpath=Path('/home/user')/(name+'.tar')
        with tarpath.open('wb') as f:subprocess.run(['git','archive','--format=tar',ref],stdout=f,check=True,cwd=b.ROOT)
        with tarfile.open(tarpath) as f:
            # Compatibility with Python lacking extractall(filter=...). Only regular
            # files/directories from this local git archive may enter the scratch tree.
            for member in f.getmembers():
                dest=(folder/member.name).resolve()
                assert dest==folder.resolve() or folder.resolve() in dest.parents
                assert member.isfile() or member.isdir(),member.name
            f.extractall(folder)
        return folder
    view=archive(commit,'r09_audit_view')
    old=archive(b.prior.SNAPSHOT,'r09_reference_r07')
    base=archive('98916e31fca51c1ac65a6ed4c29106aeecd9f9ee','r09_reference_r06')
    commands=[]
    def run(name,args,output):
        script=a.audit_dir/'skrip'/name
        r=subprocess.run([sys.executable,'-B',str(script),*map(str,args)],text=True,capture_output=True,cwd=b.ROOT)
        (E/output).write_text(r.stdout+r.stderr)
        commands.append(dict(script=name,sha256=b.sha(script),arguments=list(map(str,args)),exit_code=r.returncode,
            raw=output,output_sha256=b.sha(E/output)))
        print(name,'exit',r.returncode,'raw',output)
        return r
    assert run('parse_r07.py',[commit],'parse_r09.json').returncode==0
    assert run('parse_r07.py',[b.prior.SNAPSHOT],'parse_r07_pembanding_r09.json').returncode==0
    assert run('parse_r07.py',[b.INPUT],'parse_r08_pembanding_r09.json').returncode==0
    run('cek_struktur_r07.py',[E/'parse_r09.json'],'cek_struktur_r09.txt')
    run('cek_graf_r07.py',[E/'parse_r09.json',b.D/'graf_keterkaitan_r06_29_33_r09.json'],'cek_graf_r09.txt')
    run('ukur_prosedur_r07.py',[E/'parse_r09.json'],'ukur_prosedur_r09.txt')
    run('ukur_restate_r07.py',[E/'parse_r09.json'],'ukur_restate_r09.txt')
    run('ukur_amplifikasi_r07.py',[E/'parse_r08_pembanding_r09.json',E/'parse_r09.json'],'amplifikasi_r08_ke_r09.txt')
    run('verifikasi_r07_69.py',[],'verifikasi_historis_r09.txt')
    # All writes below are to a scratch view, not the repo or the Auditor.
    vd=view/b.D.relative_to(b.ROOT);mapping={}
    for source in b.output_paths(b.specs()):
        if source.parent!=b.D:continue
        dest=vd/source.name.replace('_r09.json','_r08.json')
        shutil.copyfile(source,dest);mapping[str(dest.relative_to(view))]=str(source.relative_to(b.ROOT))
    (vd/'bukti_r08').mkdir(exist_ok=True)
    for source,dest in [(E/'parse_r09.json',vd/'bukti_r08/parse_r08.json'),(E/'hash_target_r09.json',vd/'bukti_r08/hash_target_r08.json')]:
        shutil.copyfile(source,dest);mapping[str(dest.relative_to(view))]=str(source.relative_to(b.ROOT))
    b.dump(E/'mapping_view_r09.json',dict(view=str(view),mapping=mapping,contents_edited=False,
        warning='R08 filenames only; no metadata values or thresholds altered. Not production artifacts.'))
    run('ukur_audit_r08.py',[view,old,E/'parse_r09.json',E/'parse_r07_pembanding_r09.json',E/'ukur_auditor_asli_r09.json'],'ukur_auditor_asli_r09.txt')
    run('cek_artefak_r08.py',[view,base,old,E/'parse_r09.json'],'cek_artefak_kontrak_r08_pada_view_r09.txt')
    b.dump(E/'manifest_auditor_r09.json',dict(snapshot=commit,auditor_commit=b.AUDITOR,
        role='Executor rerun, not independent audit',commands=commands,
        pinned_files={str(f.relative_to(a.audit_dir)):b.sha(f) for f in sorted(a.audit_dir.rglob('*')) if f.is_file()},
        limitations=['ukur_audit_r08 hardcodes registry.kasus_baru_untuk_contoh_authored=0; use new executed fixture proof for R09.',
        'phase/count/status assertions specific to R08 remain unchanged; inspect raw failures, not exit status alone.',
        'Mechanical relationship edits can make unchanged-unit count0 without completing substantive authoring.']))


if __name__=='__main__':main()
